# Hợp đồng lệnh CLI cho agent (agent CLI contract)

> Chắt lọc 2026-12-15 từ skill `cli-creator` của openai/skills (OpenAI, Apache-2.0,
> commit `49f948fa`), viết lại bằng lời nhà. Hồ sơ:
> `được lưu kèm trong thư viện cá nhân
> Dùng khi đóng gói một workflow/API thành CLI bền vững cho agent gọi lặp lại —
> không dùng cho script một lần trong repo, việc đó cứ viết script tại chỗ.

## Nguyên tắc gốc

CLI là tầng lệnh của agent: biến một dịch vụ/app/API/nguồn log thành các lệnh
shell chạy lặp lại được từ bất kỳ thư mục nào. Ưu tiên các nguyên tử ghép được
(discover → resolve → read → draft/write hẹp) hơn một lệnh ôm cả cuộc điều tra.
Chỉ phơi lệnh `request` tổng quát là chưa đủ — việc lặp lại phải có động từ cấp cao.
Tên lệnh ngắn, thân thiện shell; kiểm tra tên đã tồn tại trên PATH trước khi dựng.

## Bề mặt lệnh chuẩn

- `--help` viết cho một phiên agent tương lai chỉ có binary và một việc mơ hồ:
  trả lời được discover được container nào, đọc được đối tượng nào, resolve được
  ID nào, tải/tải lên file gì, có lệnh ghi nào, raw escape hatch ở đâu.
- `doctor --json`: kiểm config, auth, phiên bản, khả năng chạm endpoint, bước
  setup còn thiếu. Phải chạy được cả khi chưa có auth — báo thiếu auth thay vì
  crash. Không bao giờ in token đầy đủ; chỉ báo có/không, loại nguồn auth
  (`flag`/`env`/`config`/mặc định nhà cung cấp/thiếu) và bước còn thiếu. CLI chạy
  được offline/fixture thì `doctor` phải nói rõ chế độ đó.
- `init` lưu config cục bộ khi auth chỉ bằng env gây khó.
- **Discovery**: tìm container cấp cao (account, project, workspace, repo, queue).
- **Resolve**: biến tên/URL/slug/permalink đầu vào của người thành ID ổn định,
  để lệnh sau không phải tìm rộng lại. Đã có ID ổn định thì không bắt agent tìm lại.
- **Read**: lấy đúng đối tượng, list/search bộ sưu tập; list phân trang có
  `--limit` bị chặn, cursor/offset, hoặc mặc định ghi rõ; trả `next_cursor`
  hoặc trường phân trang thật của nhà cung cấp.
- **Write hẹp**: mỗi lệnh một hành động có tên (create/update/delete/upload/
  schedule/retry/comment/draft), nhận ID tài nguyên hẹp nhất, hỗ trợ
  `--dry-run`/`draft`/`preview` trước khi ghi thật nếu dịch vụ cho phép. Không
  giấu lệnh ghi trong động từ rộng kiểu `fix`/`debug`/`auto`.
- **Raw escape hatch**: `request`/`api`/`tool-call` — cửa sửa chữa, không phải
  giao diện chính. Vẫn dùng auth/base URL/parse JSON/redaction/error handling
  đã cấu hình. Đọc thô thì dễ; ghi thô là ghi thật — không giấu
  POST/PUT/PATCH/DELETE sau lệnh "debug", không chạy raw write lên dịch vụ thật
  nếu người dùng chưa yêu cầu đúng lần ghi đó.

Thứ tự dựng bề mặt: discover → resolve → read → context quanh một điểm neo.
Danh từ sản phẩm trước, động từ sau (`accounts list`, `messages search`);
nhất quán một phong cách, không trộn trừ khi từ vựng sản phẩm bắt buộc.

## Đầu ra máy đọc được

- `--json` ở mọi nơi agent sẽ parse hoặc pipe: JSON chỉ ra stdout, tiến độ và
  chẩn đoán ra stderr. Hình dạng success/error ổn định, ghi trong README của
  CLI kèm một ví dụ cho mỗi họ lệnh; chính sách JSON ghi rõ là pass-through của
  API hay envelope của CLI. Lỗi dưới `--json` phải máy đọc được và không chứa
  credential.
- Redact token, cookie, secret khách hàng, header riêng tư, payload không liên quan.
- Tải xuống/xuất file: ghi dưới `--out` người dùng chỉ định; JSON trả đường dẫn,
  số byte nếu rẻ, URL/ID nguồn và lệnh tiếp theo.
- Exit code: 0 khi thành công kể cả kết quả rỗng; khác 0 khi lỗi auth, đầu vào
  sai, mạng, parse, API, hoặc tải lên/xuống dở dang.
- Chỉ thêm lọc/templating (`--json field1,field2`, `--jq`) khi người dùng thật
  sự cần; JSON ổn định + lệnh đọc hẹp là nền.

## Auth và config

Thứ tự ưu tiên nhàm chán trước: (1) biến môi trường theo tên chuẩn của dịch vụ;
(2) config người dùng ở đường dẫn đơn giản ghi rõ; (3) flag token chỉ cho test
một lần rõ ràng — flag rò vào shell history và process listing. Với web app nội
bộ lấy từ DevTools: viết ghi chú endpoint đã khử nhạy cảm trước khi code
(resource, method/path, header cần, cơ chế auth, CSRF, body, trường ID phản hồi,
phân trang, lỗi, một mẫu phản hồi đã redact); không commit cookie/bearer
token/secret/payload production sao chép. Ảnh chụp màn hình chỉ để suy workflow
và từ vựng giao diện, không phải bằng chứng API nếu không kèm request/export/
tài liệu/fixture.

## Quy trình dựng và kiểm chứng

1. Đọc nguồn vừa đủ để kê resource, auth, phân trang, ID, luồng file/media,
   rate limit, hành động ghi nguy hiểm; có OpenAPI thì đọc trước khi đặt tên lệnh.
2. Phác bề mặt lệnh trước khi code: tên binary, discovery, resolve, read, write,
   raw escape hatch, auth/config, đường cài PATH.
3. Dựng `doctor`, discovery, resolve, read, một đường ghi draft/dry-run hẹp nếu
   được yêu cầu, và raw escape hatch. Cài lên PATH để gọi theo tên từ ngoài
   thư mục nguồn.
4. Smoke test từ thư mục khác (repo khác hoặc `/tmp`), không chỉ qua wrapper
   của package manager: `command -v <tool>`, `<tool> --help`,
   `<tool> --json doctor`. Chạy format, typecheck/build, unit test cho request
   builder và pagination/body builder, `doctor` không auth, help, và ít nhất
   một fixture/dry-run/lượt đọc thật chỉ-đọc. Ghi thật để lấy tự tin thì hỏi
   trước và làm đảo ngược được hoặc chỉ draft.
5. Nguồn là script/shell history có sẵn: tách invocation đang chạy thành pha
   thật (setup, discovery, download/export, transform/index, draft, upload,
   poll, live write), giữ nguyên flag/đường dẫn/biến môi trường người dùng đang
   dựa vào, rồi bọc các pha lặp lại bằng ID ổn định, JSON bị chặn, đầu ra file.
6. Luồng media/artifact/presigned upload: test từng pha riêng (tạo upload,
   chuyển byte, poll trạng thái, gắn ID kết quả). Fixture để ở đường dẫn dự
   đoán được và CLI tìm thấy sau khi cài; smoke test từ `/tmp` để bắt binary
   chỉ chạy trong thư mục nguồn.
7. CLI hướng log: tách trích đoạn xác định khỏi diễn giải của model — lệnh phát
   tên file, số dòng hoặc khoảng byte, rule khớp, trích ngắn.

Chọn runtime ít gây ngạc nhiên nhất theo máy và nguồn sẵn có; không chọn ngôn
ngữ thêm ma sát setup trừ khi cải thiện CLI rõ rệt. Thiếu toolchain thì chọn
phương án đã cài kế tiếp hoặc xin phê duyệt riêng để cài — không tự cài.
Nêu lựa chọn trong một câu kèm lý do trước khi dựng khung.

## Companion skill đi kèm

CLI chạy được rồi thì viết skill nhỏ đi kèm, theo thứ tự phiên agent tương lai
sẽ dùng CLI chứ không phải tour tính năng: cách kiểm lệnh đã cài, lệnh chạy
đầu tiên, cấu hình auth, lệnh discovery tìm ID thường dùng, đường đọc an toàn,
đường draft/write dự định, raw escape hatch, điều không làm khi chưa được
người dùng phê duyệt rõ, ba ví dụ lệnh sao chép được. Chi tiết API để trong tài
liệu CLI hoặc reference; skill tập trung vào thứ tự, an toàn, ví dụ sẽ chạy thật.
