"""Plan, install and restore Agent Skills from the current checkout."""
from __future__ import annotations

import argparse
import contextlib
import difflib
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import stat
import sys
import unicodedata
import uuid
from dataclasses import dataclass

CATALOG = Path(__file__).resolve().parent / "skills"
AGENTS = ("claude", "antigravity", "codex")
ALIASES = {"go_to_market": "go-to-market"}
PREFIX = "q-toolkit-"
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
UNSAFE = re.compile(r'[<>:"/\\|?*\x00-\x1f]|[. ]$|^(CON|PRN|AUX|NUL|COM[1-9¹²³]|LPT[1-9¹²³])(?:[.]|$)', re.I)


class InstallerError(Exception):
    pass


def portable_key(name):
    return unicodedata.normalize("NFC", name.rstrip(". ")).casefold()


def require_component(name):
    if not name or UNSAFE.search(name):
        raise InstallerError(f"Nonportable path component: {name!r}")


def kind(path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return "missing"
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise InstallerError(f"Symbolic links and junctions are unsupported: {path}")
    if stat.S_ISREG(info.st_mode):
        return "file"
    if stat.S_ISDIR(info.st_mode):
        return "directory"
    raise InstallerError(f"Unsupported file type: {path}")


def field(lines, key):
    for index, line in enumerate(lines):
        if re.match(rf"^{key}\s*:", line):
            end = index + 1
            while end < len(lines) and lines[end].startswith((" ", "\t")):
                end += 1
            return slice(index, end)
    return slice(len(lines), len(lines))


def read_description(lines):
    selected = lines[field(lines, "description")]
    if not selected:
        return ""
    value = selected[0].split(":", 1)[1].strip()
    if value.startswith('"'):
        return json.loads(value)
    if value.startswith("'") and value.endswith("'"):
        return value[1:-1].replace("''", "'")
    continuation = [line.strip() for line in selected[1:]]
    if value in ("|", "|-", "|+"):
        return "\n".join(continuation)
    if value in (">", ">-", ">+"):
        return " ".join(continuation)
    return " ".join([value.partition(" #")[0], *continuation]).strip()


def render_doc(folder, name):
    path = folder / "SKILL.md"
    text = path.read_bytes().decode("utf-8-sig")
    newline = "\r\n" if text.startswith("---\r\n") or ("\r\n" in text and "\n" not in text.replace("\r\n", "")) else "\n"
    lines = text.splitlines(keepends=True)
    metadata = []
    if lines and lines[0].rstrip("\r\n") == "---":
        end = next((i for i in range(1, len(lines)) if lines[i].rstrip("\r\n") == "---"), None)
        if end is None:
            raise InstallerError(f"Unclosed frontmatter: {path}")
        metadata, lines = lines[1:end], lines[end + 1:]
    details = read_description(metadata)
    sidecar = folder / "skill.yaml"
    if not details and kind(sidecar) == "file":
        details = read_description(sidecar.read_text(encoding="utf-8-sig").splitlines())
    details = details.strip()
    if not details:
        raise InstallerError(f"Missing skill description: {path}")
    if len(details) > 1024:
        details = details[:1021].rsplit(" ", 1)[0].rstrip() + "..."
    for key, value in (("name", name), ("description", details)):
        metadata[field(metadata, key)] = [f"{key}: {json.dumps(value, ensure_ascii=False)}{newline}"]
    return (f"---{newline}" + "".join(metadata) + f"---{newline}" + "".join(lines)).encode("utf-8")


@dataclass(frozen=True)
class Skill:
    folder: Path
    name: str
    document: bytes


@dataclass(frozen=True)
class Edit:
    skill: Skill
    root: Path
    old: dict | None
    new: dict

    @property
    def path(self):
        return self.root / self.skill.name

    @property
    def action(self):
        if self.old is None:
            return "NEW"
        return "SAME" if self.old == self.new else "CONFLICT"


def select_skills(args):
    selected = []
    names = {}
    filter_name = ALIASES.get(args.skill, args.skill)
    for category in sorted(CATALOG.iterdir()):
        if kind(category) != "directory" or (args.category and category.name != args.category):
            continue
        for folder in sorted(category.iterdir()):
            if kind(folder) != "directory" or kind(folder / "SKILL.md") != "file":
                continue
            name = folder.name
            if args.prefix and not name.startswith(args.prefix):
                name = args.prefix + name
            if filter_name and filter_name not in (name, folder.name):
                continue
            if len(name) > 64 or not SLUG.fullmatch(name):
                raise InstallerError(f"Invalid Agent Skills name: {name}")
            require_component(name)
            if name in names:
                raise InstallerError(f"Duplicate installation name {name}: {names[name]} and {folder}")
            names[name] = folder
            selected.append(Skill(folder, name, render_doc(folder, name)))
    if not selected:
        raise InstallerError("No skills match the selected filters.")
    return selected


def state_dir(root):
    return root.with_name(f".{root.name}.skill-toolkit")


def validate_roots(roots, catalog=None):
    paths = [path for root in roots for path in (root, state_dir(root))]
    if catalog:
        paths.append(catalog)
    for i, path in enumerate(paths):
        if any(path == other or path in other.parents or other in path.parents for other in paths[:i]):
            raise InstallerError(f"Installation, backup, or source paths overlap: {path}")
        if kind(path) == "file":
            raise InstallerError(f"Expected a directory: {path}")


def destinations(args):
    targets = AGENTS if args.agent == "all" else (args.agent,)
    parent = Path(args.project).expanduser() if args.project else Path.home()
    relative = parent if args.project else Path.cwd()
    default = {
        "claude": (parent / ".claude/skills",),
        "antigravity": (parent / ".agents/skills",) if args.project else (
            parent / ".gemini/config/skills", parent / ".gemini/antigravity/skills",
        ),
        "codex": (parent / ".agents/skills",),
    }
    if args.legacy_codex_path:
        home = os.environ.get("CODEX_HOME") if not args.project else None
        codex = Path(home).expanduser() if home else parent / ".codex"
        default["codex"] = (codex / "skills",)
    custom = {}
    for override in args.dest:
        agent, sep, value = override.partition("=")
        agent = "antigravity" if agent == "agy" else agent
        if not sep or agent not in targets or not value.strip():
            raise InstallerError(f"Expected --dest AGENT=PATH for a selected agent: {override!r}")
        path = Path(value).expanduser()
        if path.anchor and not path.is_absolute():
            raise InstallerError(f"Use a full Windows path or a relative path: {value!r}")
        custom.setdefault(agent, []).append(relative / path)
    roots = []
    for agent in targets:
        for path in custom.get(agent, default[agent]):
            require_component(path.name)
            canonical = path.parent.resolve() / path.name
            if canonical not in roots:
                roots.append(canonical)
    validate_roots(roots, CATALOG)
    return roots


def inventory(folder, document=None):
    if kind(folder) == "missing":
        return None
    if kind(folder) != "directory":
        raise InstallerError(f"Expected a skill directory: {folder}")
    out = {}

    def scan(directory):
        keys = set()
        for path in sorted(directory.iterdir()):
            require_component(path.name)
            key = portable_key(path.name)
            if key in keys:
                raise InstallerError(f"Conflicting names within {directory}: {path.name}")
            keys.add(key)
            rel = path.relative_to(folder).as_posix()
            if kind(path) == "directory":
                out[rel] = None
                scan(path)
            else:
                data = document if rel == "SKILL.md" and document is not None else path.read_bytes()
                mode = path.stat().st_mode & 0o777 if os.name != "nt" else None
                out[rel] = (hashlib.sha256(data).hexdigest(), len(data), mode)

    scan(folder)
    return out


def fingerprint(snapshot):
    if snapshot is not None:
        return hashlib.sha256(json.dumps(snapshot, sort_keys=True).encode()).hexdigest()
    return None


def plan(roots, skills):
    source = [(skill, inventory(skill.folder, skill.document)) for skill in skills]
    edits, legacy = [], set()
    for root in roots:
        siblings = {}
        if root.is_dir():
            for child in root.iterdir():
                siblings.setdefault(portable_key(child.name), []).append(child)
        for skill, new in source:
            occupied = siblings.get(portable_key(skill.name), [])
            if occupied and [p.name for p in occupied] != [skill.name]:
                raise InstallerError(f"Case or Unicode name collision for {root / skill.name}")
            possible_old = [skill.folder.name] + [n for n, current in ALIASES.items() if current == skill.folder.name]
            for name in possible_old:
                if portable_key(name) != portable_key(skill.name):
                    legacy.update(siblings.get(portable_key(name), []))
            edits.append(Edit(skill, root, inventory(root / skill.name), new))
    return edits, legacy


def show_diff(edit, rel, old, new):
    if not old and not new or old and new and old[0] == new[0]:
        return
    if any(entry and entry[1] > 256 * 1024 for entry in (old, new)):
        print("      [content diff omitted for files larger than 256 KiB]")
        return
    before = (edit.path / rel).read_bytes() if old else b""
    after = edit.skill.document if rel == "SKILL.md" else (
        (edit.skill.folder / rel).read_bytes() if new else b""
    )
    try:
        a, b = before.decode("utf-8"), after.decode("utf-8")
    except UnicodeDecodeError:
        print("      [non-UTF-8 or binary data]")
        return
    if any(not c.isprintable() and c not in "\r\n\t" for c in a + b):
        print("      [binary data or control characters]")
        return
    lines = list(difflib.unified_diff(
        a.splitlines(), b.splitlines(), f"installed/{rel}" if old else "/dev/null",
        f"proposed/{rel}" if new else "/dev/null", lineterm="",
    ))
    for line in lines:
        print("      " + line)
    if not lines and a != b:
        print("      [line-ending change]")


def detail(tree, key):
    if key not in tree:
        return "absent"
    item = tree[key]
    if item is None:
        return "directory"
    return f"{item[1]} B" + (f", mode {item[2]:03o}" if item[2] is not None else "")


def show_plan(edits, legacy, args):
    counts = {"NEW": 0, "SAME": 0, "CONFLICT": 0}
    print("DRY-RUN" if args.dry_run else "INSTALL PLAN")
    for edit in edits:
        counts[edit.action] += 1
        print(f"  {edit.action} [{edit.skill.folder.parent.name}] {edit.skill.folder.name} -> {edit.path}")
        if not args.dry_run:
            continue
        old, new = edit.old or {}, edit.new
        for rel in sorted(old.keys() | new.keys()):
            if rel in old and rel in new and old[rel] == new[rel]:
                continue
            action = "ADD" if rel not in old else "DELETE" if rel not in new else "MODIFY"
            print(f"    {action} {rel!r} ({detail(old, rel)} -> {detail(new, rel)})")
            if args.diff:
                show_diff(edit, rel, old.get(rel), new.get(rel))
    for path in sorted(legacy):
        print(f"  LEGACY {path} (existing installation retained)")
    print("  " + " | ".join(f"{label}={count}" for label, count in counts.items()))


@contextlib.contextmanager
def lock_roots(roots):
    with contextlib.ExitStack() as stack:
        for root in sorted(set(roots)):
            state = state_dir(root)
            state.mkdir(mode=0o700, parents=True, exist_ok=True)
            if kind(state) != "directory":
                raise InstallerError(f"Invalid state directory: {state}")
            ignore = state / ".gitignore"
            with contextlib.suppress(FileExistsError):
                with ignore.open("x", encoding="utf-8") as stream:
                    stream.write("*\n")
            lock = state / "lock"
            kind(lock)
            handle = stack.enter_context(lock.open("a+b"))
            try:
                if os.name == "nt":
                    import msvcrt
                    handle.seek(0)
                    msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
                else:
                    import fcntl
                    fcntl.flock(handle.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            except OSError as error:
                raise InstallerError(f"Could not lock {root}: {error}") from error
        yield


def transaction_paths(entry, txid):
    current = Path(entry["root"]) / entry["name"]
    tx = state_dir(current.parent) / txid
    old, staged = tx / "old", tx / "new"
    if any(kind(path) != "directory" for path in (tx, old, staged)):
        raise InstallerError(f"Incomplete transaction directory: {tx}")
    return current, old / current.name, staged / current.name


def restore(entries, txid, preview):
    moves = []
    for entry in reversed(entries):
        live, old, staged = transaction_paths(entry, txid)
        previous, replacement = entry["old"], entry["new"]
        current, backup, waiting = (fingerprint(inventory(path)) for path in (live, old, staged))
        if (current, backup, waiting) == (previous, None, replacement):
            continue
        if (current, backup, waiting) == (replacement, previous, None):
            moves.append((live, staged))
        elif previous is None or (current, backup, waiting) != (None, previous, replacement):
            raise InstallerError(f"Installed files or backup changed since this transaction: {live}")
        if previous is not None:
            moves.append((old, live))
    for source, dest in moves:
        print(f"  {'DRY-RUN ' if preview else ''}RESTORE {source} -> {dest}")
        if not preview:
            source.rename(dest)
    if not moves:
        print("No changes to restore.")


def install(edits):
    identifier = uuid.uuid4().hex
    entries = []
    states = {}
    try:
        for edit in edits:
            if edit.root not in states:
                tx = state_dir(edit.root) / identifier
                tx.mkdir(mode=0o700)
                states[edit.root] = tx
                (tx / "old").mkdir()
                (tx / "new").mkdir()
            entry = {"root": str(edit.root), "name": edit.skill.name,
                     "old": fingerprint(edit.old), "new": fingerprint(edit.new)}
            _, _, staged = transaction_paths(entry, identifier)
            shutil.copytree(edit.skill.folder, staged, symlinks=True)
            doc = staged / "SKILL.md"
            if kind(doc) != "file":
                raise InstallerError(f"Source changed while staging: {edit.skill.folder}")
            mode = stat.S_IMODE(doc.stat().st_mode)
            doc.chmod(mode | stat.S_IWUSR)
            doc.write_bytes(edit.skill.document)
            doc.chmod(mode)
            if inventory(staged) != edit.new:
                raise InstallerError(f"Source changed while staging: {edit.skill.folder}")
            entries.append(entry)
        receipt = next(iter(states.values())) / "receipt.json"
        with receipt.open("x", encoding="utf-8") as stream:
            json.dump({"id": identifier, "entries": entries}, stream, indent=2)
            stream.flush()
            os.fsync(stream.fileno())
    except (InstallerError, OSError, KeyboardInterrupt):
        for tx in states.values():
            shutil.rmtree(tx, ignore_errors=True)
        raise

    print(f"Rollback receipt: {receipt}", flush=True)
    started = []
    try:
        for entry in entries:
            live, backup, staged = transaction_paths(entry, identifier)
            live.parent.mkdir(exist_ok=True)
            if fingerprint(inventory(live)) != entry["old"]:
                raise InstallerError(f"Destination changed while staging: {live}")
            started.append(entry)
            if entry["old"] is not None:
                live.rename(backup)
            staged.rename(live)
            print(f"  INSTALLED {live}")
    except (InstallerError, OSError, KeyboardInterrupt):
        try:
            restore(started, identifier, preview=False)
        except (InstallerError, OSError, KeyboardInterrupt) as error:
            print(f"Automatic restore stopped. Retry using {receipt}. {error}", file=sys.stderr)
        raise


def rollback(receipt, preview):
    path = receipt.expanduser().absolute()
    if path.name != "receipt.json" or kind(path.parent.parent) != "directory" or kind(path.parent) != "directory" or kind(path) != "file":
        raise InstallerError("Use a receipt.json produced by this installer.")
    record = json.loads(path.read_text(encoding="utf-8"))
    identifier, entries = record["id"], record["entries"]
    if not isinstance(entries, list) or not entries or identifier != path.parent.name or not re.fullmatch("[0-9a-f]{32}", identifier):
        raise InstallerError("Invalid rollback receipt.")
    roots, keys = [], set()
    for entry in entries:
        root, name = Path(entry["root"]), entry["name"]
        require_component(name)
        if not root.is_absolute() or root.parent.resolve() != root.parent or (root, portable_key(name)) in keys:
            raise InstallerError(f"Invalid target in rollback receipt: {root / name}")
        roots.append(root)
        keys.add((root, portable_key(name)))
    if state_dir(roots[0]) != path.parent.parent:
        raise InstallerError("Receipt is outside its transaction directory.")
    validate_roots(list(dict.fromkeys(roots)), CATALOG)
    with contextlib.nullcontext() if preview else lock_roots(roots):
        restore(entries, identifier, preview)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("agent", nargs="?", choices=(*AGENTS, "agy", "all"))
    parser.add_argument("--project", metavar="PATH", help="Select a project installation.")
    parser.add_argument("--dest", action="append", default=[], metavar="AGENT=PATH", help="Override a selected agent's destination. Repeatable.")
    parser.add_argument("--legacy-codex-path", action="store_true", help="Use the older Codex .codex/skills path.")
    parser.add_argument("--category", help="Select a catalog category.")
    parser.add_argument("--skill", help="Select a source or installed skill name.")
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--prefix", default=PREFIX, help="Set the name prefix. Include the trailing hyphen.")
    scope.add_argument("--no-prefix", action="store_const", const="", dest="prefix", help="Keep the catalog skill name.")
    parser.add_argument("--list", action="store_true", help="List selected skills by category.")
    parser.add_argument("--dry-run", action="store_true", help="Preview file changes without writing.")
    parser.add_argument("--diff", action="store_true", help="Include a UTF-8 unified diff. Implies --dry-run.")
    parser.add_argument("--force", action="store_true", help="Replace conflicts after creating backups.")
    parser.add_argument("--rollback", type=Path, metavar="RECEIPT", help="Restore a previous installation.")
    args = parser.parse_args()
    if args.rollback:
        if any((args.agent, args.project, args.dest, args.category, args.skill, args.list, args.diff,
                args.force, args.legacy_codex_path, args.prefix != PREFIX)):
            parser.error("--rollback accepts only --dry-run.")
        rollback(args.rollback, args.dry_run)
        return 0
    if args.prefix and not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*-", args.prefix):
        parser.error("Use a prefix like q-toolkit-.")
    args.agent = "antigravity" if args.agent == "agy" else args.agent or "all"
    args.dry_run = args.dry_run or args.diff
    skills = select_skills(args)
    if args.list:
        for skill in skills:
            print(f"[{skill.folder.parent.name}] {skill.folder.name} -> {skill.name}")
        return 0
    roots = destinations(args)
    edits, legacy = plan(roots, skills)
    show_plan(edits, legacy, args)
    if not args.force and any(edit.action == "CONFLICT" for edit in edits):
        print("Conflicts found. Inspect --diff and use --force to approve replacement.", file=sys.stderr)
        return 2
    changes = [edit for edit in edits if edit.action != "SAME"]
    if not args.dry_run and changes:
        with lock_roots(roots):
            if plan(roots, skills) != (edits, legacy):
                raise InstallerError("The plan changed while acquiring locks. Run another dry-run.")
            install(changes)
    return 0


if __name__ == "__main__":
    if sys.version_info < (3, 10):
        sys.exit("Python 3.10 or later is required.")
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
    except (InstallerError, OSError, ValueError, TypeError, KeyError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)
