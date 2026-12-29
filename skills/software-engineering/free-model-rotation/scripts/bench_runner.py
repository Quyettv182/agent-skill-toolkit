#!/usr/bin/env python3
"""Micro-bench tuần cho free-model-rotation: 3 task cố định, chấm khách quan.

Khung đo theo SKILL.md mục "Bench vi mô hằng tuần": task không đổi văn bản,
tối đa 512 token đầu ra/task, trần ~60 lượt gọi nhỏ/tuần toàn hệ.
Chỉ gọi tuyến trong config cá nhân (ngoài thư mục skill); tuyến đánh dấu
"dead" bị bỏ qua và ghi trạng thái. Gặp 429/quota thì dừng tuyến đó ngay,
không thử lại, không bao giờ chuyển sang model trả phí.

Dùng: bench_runner.py --config <bench-config.json> --history <history.jsonl> --raw-dir <dir>
Config: {"routes": [{"name": ..., "kind": "agy"|"codex", "model": ...,
                     "status": "alive"|"dead", "note": ...}]}
"""
import argparse, json, re, statistics, subprocess, sys, tempfile, time
from datetime import datetime, timezone
from pathlib import Path

# Task bench dùng số liệu hư cấu trung tính — không bao giờ nhúng số liệu
# kinh doanh thật của người dùng vào đây (public core phải sạch personal).
TASKS = [
    {
        "id": "trich-xuat-so",
        "prompt": (
            "Hoá đơn: 4 hộp bút giá 42 nghìn đồng mỗi hộp, phí giao hàng "
            "15 nghìn đồng, giảm giá 10%. Hãy liệt kê mọi con số xuất hiện "
            "trong câu hoá đơn này, mỗi số một dòng, không thêm chữ nào khác."
        ),
        "expect_numbers": ["4", "42", "15", "10"],
    },
    {
        "id": "toan-loi-van",
        "prompt": (
            "Một kho có 640 thùng loại A và 385 thùng loại B. "
            "Tuần này xuất đi 25 thùng loại A và 9 thùng loại B. "
            "Hỏi tổng số thùng còn lại là bao nhiêu? Chỉ trả lời một con số."
        ),
        "expect_number": "991",
    },
    {
        "id": "tom-tat-json",
        "prompt": (
            "Tóm tắt đoạn sau thành JSON đúng schema "
            '{"chu_de": "<chuỗi>", "so_lieu": [<các con số trong đoạn>]}. '
            "Chỉ trả JSON, không kèm giải thích.\n"
            "Đoạn: Thư viện đón 1280 lượt khách trong tháng, trong đó "
            "96 lượt đăng ký thẻ mới và 12 lượt gia hạn."
        ),
        "expect_json_fields": ["chu_de", "so_lieu"],
        "expect_json_numbers": [1280, 96, 12],
    },
]

QUOTA_MARKERS = ("429", "rate limit", "quota", "resource_exhausted", "too many requests")
CALL_TIMEOUT_S = 240


def norm_numbers(text):
    return re.findall(r"\d[\d.,]*", text.replace(".", "").replace(",", ""))


def grade(task, text):
    if not text or not text.strip():
        return False, "rỗng"
    if "expect_numbers" in task:
        found = norm_numbers(text)
        missing = [n for n in task["expect_numbers"] if n not in found]
        return (not missing), ("thiếu " + ",".join(missing) if missing else "đủ số")
    if "expect_number" in task:
        found = norm_numbers(text)
        return (task["expect_number"] in found), f"số tìm thấy: {found[:5]}"
    if "expect_json_fields" in task:
        m = re.search(r"\{.*\}", text, re.S)
        if not m:
            return False, "không có JSON"
        try:
            obj = json.loads(m.group(0))
        except json.JSONDecodeError as e:
            return False, f"JSON hỏng: {e.msg}"
        for f in task["expect_json_fields"]:
            if f not in obj:
                return False, f"thiếu trường {f}"
        nums = [int(re.sub(r"\D", "", str(x)) or -1) for x in obj.get("so_lieu", [])]
        missing = [n for n in task["expect_json_numbers"] if n not in nums]
        return (not missing), ("thiếu số " + ",".join(map(str, missing)) if missing else "đủ trường+số")
    return False, "task không có tiêu chí"


def call_route(route, prompt):
    """Trả (text, error). error chứa 'QUOTA' nếu chạm giới hạn."""
    kind = route["kind"]
    try:
        if kind == "agy":
            cmd = ["agy", "-p", prompt, "--model", route["model"],
                   "--print-timeout", f"{CALL_TIMEOUT_S}s"]
            r = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=CALL_TIMEOUT_S + 30)
            out, err = r.stdout, r.stderr
        elif kind == "codex":
            with tempfile.NamedTemporaryFile("r+", suffix=".txt") as f:
                cmd = ["codex", "exec", "--sandbox", "read-only",
                       "--skip-git-repo-check", "-o", f.name, prompt]
                r = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL, timeout=CALL_TIMEOUT_S + 30)
                f.seek(0)
                out, err = f.read(), r.stderr
        else:
            return "", f"kind không hỗ trợ: {kind}"
    except subprocess.TimeoutExpired:
        return "", "timeout"
    blob = (out + "\n" + err).lower()
    if any(m in blob for m in QUOTA_MARKERS) and not out.strip():
        return "", "QUOTA: " + (err.strip()[:200] or out.strip()[:200])
    if r.returncode != 0 and not out.strip():
        return "", f"exit {r.returncode}: {err.strip()[:200]}"
    return out, ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--history", required=True)
    ap.add_argument("--raw-dir", required=True)
    args = ap.parse_args()

    cfg = json.loads(Path(args.config).read_text(encoding="utf-8"))
    routes = cfg["routes"]
    calls_planned = sum(len(TASKS) for r in routes if r.get("status") == "alive")
    if calls_planned > 60:
        print(f"Vượt trần 60 lượt gọi/tuần ({calls_planned}); dừng.", file=sys.stderr)
        return 2

    now = datetime.now(timezone.utc).astimezone()
    run = {"date": now.isoformat(timespec="seconds"), "routes": {}}
    raw = {"date": run["date"], "results": []}

    for route in routes:
        name = route["name"]
        if route.get("status") != "alive":
            run["routes"][name] = {"status": route.get("status", "unknown"),
                                   "note": route.get("note", ""), "passed": None}
            continue
        results, latencies, errors = [], [], 0
        stopped = ""
        for task in TASKS:
            if stopped:
                results.append({"task": task["id"], "passed": False, "detail": f"bỏ qua: {stopped}"})
                continue
            t0 = time.monotonic()
            text, error = call_route(route, task["prompt"])
            lat = round(time.monotonic() - t0, 1)
            if error:
                errors += 1
                results.append({"task": task["id"], "passed": False, "detail": error, "latency_s": lat})
                raw["results"].append({"route": name, "task": task["id"], "error": error, "text": text})
                if error.startswith("QUOTA"):
                    stopped = "chạm quota/429 — dừng tuyến, không thử lại"
                continue
            passed, detail = grade(task, text)
            latencies.append(lat)
            results.append({"task": task["id"], "passed": passed, "detail": detail, "latency_s": lat})
            raw["results"].append({"route": name, "task": task["id"], "passed": passed, "text": text})
        run["routes"][name] = {
            "status": "alive", "model": route.get("model", ""),
            "passed": sum(1 for r in results if r["passed"]), "total": len(TASKS),
            "median_latency_s": statistics.median(latencies) if latencies else None,
            "errors": errors, "stopped": stopped, "tasks": results,
        }

    raw_path = Path(args.raw_dir) / f"bench-{now.strftime('%Y-%m-%d-%H%M')}.json"
    raw_path.parent.mkdir(parents=True, exist_ok=True)
    raw_path.write_text(json.dumps(raw, ensure_ascii=False, indent=2), encoding="utf-8")
    run["raw_file"] = str(raw_path)
    with open(args.history, "a", encoding="utf-8") as f:
        f.write(json.dumps(run, ensure_ascii=False) + "\n")
    print(json.dumps(run, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
