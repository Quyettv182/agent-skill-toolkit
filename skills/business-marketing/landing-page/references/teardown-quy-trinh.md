# Teardown — quy trình mổ một landing page đang chạy

**Nạp khi** chạy chế độ TEARDOWN. Teardown dùng chính bộ nguyên tắc kiến trúc của SKILL.md làm thước chấm, áp lên các quyết định đã có trên một trang live. Đầu ra là kế hoạch sửa **xếp theo đòn bẩy**, không phải danh sách lỗi theo thứ tự cuộn trang.

## Bước 1 — Thu bằng chứng

Đọc trang thật và ghi lại, theo đúng thứ tự section: toàn bộ văn bản, các trường form, link điều hướng và link footer, mọi CTA kèm nhãn của chúng, tiêu đề và mô tả meta. Ưu tiên bản render/ảnh chụp điện thoại; không lấy được thì làm từ copy được dán và **nói thẳng trong báo cáo**: "lượt mổ này đứng trên copy dán, không chấm được hiển thị, popup và tốc độ" — và hạ độ chắc của mọi kết luận liên quan tương ứng. Ghi vào `ghi-chu-trang.md`: ngày đọc, đường bằng chứng (trang live/bản render/copy dán), và phần không kiểm được. Một dòng duy nhất trong báo cáo, bằng lời thường: "Đã đọc trang live ngày …" hoặc "Làm việc từ copy được dán".

Nếu đối tượng là trang đích của quảng cáo: lấy nguyên văn câu quảng cáo bằng các đường miễn phí (chủ doanh nghiệp dán từ tài khoản quảng cáo; Meta Ad Library; Google Ads Transparency Center tra theo nhà quảng cáo/tên miền). Không có câu quảng cáo thì promise match không chấm được — ghi là không kiểm được, không tự suy diễn lời hứa từ nội dung trang.

## Bước 2 — Chốt việc của trang trước khi chấm

Hỏi nguồn traffic của trang nếu chưa rõ (quảng cáo nào, từ khoá nào, kênh nào đổ về). Một trang "thất bại" rất thường là **sai việc của trang so với nguồn traffic của nó** — trang chủ đầy đủ bị dùng làm trang đích cho ba nhóm quảng cáo hứa ba điều khác nhau là ví dụ kinh điển — và phát hiện ở tầng này đứng trên mọi sửa chữa cấp section. Nếu phải suy đoán việc của trang thay vì hỏi được, ghi rõ đó là suy đoán trong báo cáo.

## Bước 3 — Chấm từng section

Theo thứ tự kiểm sau, mỗi mục cho kết luận đạt / chưa đạt / không kiểm được kèm bằng chứng trích nguyên văn:

1. **Bài kiểm 5 giây ở màn hình đầu:** đây là gì, cho ai, làm gì tiếp theo — người lạ có trả lời được cả ba chỉ từ headline + dòng phụ + CTA không?
2. **Promise match** (khi trang nhận traffic quảng cáo): câu quảng cáo nguyên văn có xuất hiện trên màn hình đầu không. Trượt ở đây nặng ngang headline sai.
3. **Trang địa phương:** chạy checklist màn hình đầu VN (`checklist-man-hinh-dau-vn.md`) trên ảnh chụp điện thoại nếu lấy được.
4. **Từng section:** section này đang làm việc gì; có đúng một việc không; có thuộc bộ giữ của loại trang này không (bảng ở `bang-section-va-khung-trang.md`); bằng chứng có đặt cạnh lời hứa của nó không, hay bị nhốt trong section testimonial riêng.
5. **Đếm ma sát:** số trường form, số bước, số CTA cạnh tranh, số link thoát — đối chiếu với việc của trang thật sự cần. Nếu trang này do chính mình kiến trúc trước đó, đối chiếu thêm với ngân sách ma sát đã ghi trong `kien-truc-trang.md`.
6. **Chất lượng copy:** không tự chế thước mới — gửi các dòng yếu về thước của `direct-response-copy` (neo hiệu chuẩn của nó) và chỉ báo lại *các dòng yếu kèm hướng chúng nên trở thành gì*, đặt trong kế hoạch đã xếp hạng. Chấm copy là một lăng kính trong teardown, không phải đầu ra chính.

## Bước 4 — Viết kế hoạch sửa xếp theo đòn bẩy

Ghi vào `teardown.md`, thứ tự cố định sau (đổi thứ tự phải có lý do ghi rõ):

1. **Thứ bậc thông điệp** — headline/màn hình đầu sai thì chặn mọi sửa chữa khác, vì khách không bao giờ tới được section đã sửa.
2. **Chọn section** — cắt section thừa, thêm section thiếu, đảo thứ tự.
3. **Vị trí bằng chứng** — dời bằng chứng về cạnh lời hứa của nó, đưa bằng chứng mạnh nhất lên gần CTA đầu.
4. **Ma sát** — bỏ trường, gộp bước, dẹp CTA cạnh tranh và lối thoát.
5. **Trau chuốt câu chữ** — cuối cùng, và trỏ về `direct-response-copy` để thực thi.

Mỗi mục trong kế hoạch gồm bốn phần: **thay đổi gì** (cụ thể tới mức người dựng làm được không cần hỏi lại), **vì sao** (nguyên tắc nào trong SKILL.md/references bị vi phạm, kèm bằng chứng trên trang), **nên trở thành gì** (chữ/phần tử đích, hoặc tiêu chí để `direct-response-copy` viết), và **ước lượng công sức**. Kết thúc kế hoạch bằng đề xuất thực thi: chuyển sang chế độ KIẾN TRÚC + bàn giao dựng nếu cấu trúc là vấn đề chính; chuyển về `direct-response-copy` trước nếu copy tự nó chấm kém (kiến trúc lại một trang mà copy hỏng là phí lượt dựng).

## Khung báo cáo mẫu

```markdown
# TEARDOWN: <tên trang / URL>
<ngày> · trang đích của <nguồn traffic> · đứng trên <trang live / copy dán>

**Sửa trước:** <một thay đổi duy nhất> — <lý do một câu: vì sao nó chặn mọi thứ khác>.

**Kế hoạch theo đòn bẩy:**

| # | Thay đổi | Vì sao (nguyên tắc + bằng chứng) | Nên trở thành | Công sức |
|---|---|---|---|---|
| 1 | … | … | … | … |

**Số đếm ma sát hiện tại:** <trường form> trường · <bước> bước · <CTA cạnh tranh> CTA · <link thoát> link thoát
**Việc của trang (đã chốt/suy đoán):** …

**Nguồn và giả định:** <tối đa 10 dòng: đọc trang ngày nào bằng đường nào, câu quảng cáo lấy từ đâu, phần không kiểm được, điều cần chủ doanh nghiệp xác nhận>
```

Độ dài tham chiếu ~1.200–2.500 từ cho một teardown đủ dữ kiện; ngắn hơn khi chỉ có copy dán. Giữ danh sách mục ở mức người làm thực thi được trong một đợt sửa — một kế hoạch 20 mục không được sửa mục nào cũng là một dạng thất bại của teardown.
