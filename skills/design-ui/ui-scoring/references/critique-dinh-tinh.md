# Critique định tính — hai đánh giá độc lập, chế độ KHÔNG-ĐIỂM

> **Credits:** Phương pháp viết lại từ `skill/reference/critique.md` + `skill/reference/critique-rubric.md` của pbakaus/impeccable (Apache-2.0)

File này là lớp **phán đoán thiết kế tổng thể** của skill: hierarchy, cấu trúc thông tin, hành trình cảm xúc, độ khớp với sản phẩm — những thứ lượt đếm tell và đo cứng trong SKILL.md không kết luận được. Nó chạy ở **chế độ không-điểm**, cùng tiền lệ với `references/mobile-tells.md`.

## Ràng buộc cứng — đọc trước khi chạy

- **Không công bố thang Nielsen 0–4.** Bản gốc chấm 10 heuristics theo 0–4 và cộng thành tổng /40; nhà **không** lấy thang đó dưới bất kỳ dạng công bố nào — không điểm từng heuristic, không tổng, không dải xếp hạng suy từ chúng.
- **Không quy đổi sang /100.** Critique không sinh ra con số nào để cộng, trừ hay ánh xạ vào thang /100 của SKILL.md. Khi người dùng xin "điểm" thì chạy quy trình chuẩn của SKILL.md, không chạy file này (xem mục phân biệt ở SKILL.md).
- Nếu trong lúc làm Assessment A cần một thứ tự ưu tiên nội bộ giữa các finding, được phép dùng mức nghiêm trọng P0–P3 (P0 chặn việc, P1 nặng, P2 nhẹ, P3 trau chuốt) và ghi rõ trong báo cáo: *"thứ tự này chỉ để xếp finding trong lượt critique, không phải điểm và không đổi sang /100"*.
- Đầu ra là: verdict về tính đặc thù thiết kế (design specificity), danh sách finding có vị trí + cách sửa, red flag theo persona, câu hỏi gợi mở, và mục "chưa kiểm được". Không có cổng PASS/HOLD từ file này — cổng chỉ thuộc quy trình /100.

## Hai đánh giá độc lập — kỷ luật vận hành

Critique gồm hai đánh giá phải **độc lập** với nhau:

- **Assessment A — phán đoán:** đánh giá thuần bằng mắt và lý lẽ thiết kế (mục A dưới đây). Không được xem finding của detector/bộ dò trước khi A xong — bằng chứng máy là neo (anchor) kéo phán đoán lệch theo nó.
- **Assessment B — bằng chứng:** finding từ rà soát theo `references/detect-rules.md` và `references/slop-floor.md` trên bản render/DOM, cộng quan sát trình duyệt (ảnh chụp 1440px và 390px, trạng thái, tương tác thử được).

**Cách chạy chuẩn:** A và B chạy bằng **hai subagent cô lập, không thấy output của nhau**. A phải hoàn thành và được ghi lại **trước khi** finding của B vào ngữ cảnh tổng hợp. Tổng hợp là việc của agent chính: đối chiếu hai phía, ghi rõ chỗ hai phía đồng ý, chỗ B bắt được điều A bỏ sót, và chỗ finding của B là dương tính giả (false positive) sau khi đối chiếu với DESIGN.md và phán quyết "giữ".

**Chạy suy biến (degraded):** khi không spawn được subagent (không có công cụ subagent, người dùng từ chối, hoặc lượt chạy được uỷ thác/chỉ-đọc), chạy tuần tự trong một ngữ cảnh theo đúng thứ tự: làm A trọn vẹn và ghi lại trước, rồi mới làm B, rồi tổng hợp. Báo cáo **bắt buộc mở đầu bằng banner**:

```
⚠️ DEGRADED: single-context (<lý do cụ thể>)
```

Suy biến mà không có banner là critique thất bại — không được im lặng hạ chuẩn. Lý do ghi cụ thể: "không có công cụ subagent", "người dùng từ chối subagent", "lượt chạy uỷ thác chỉ-đọc", kèm theo hệ quả: tính độc lập giữa A và B chỉ còn giữ được bằng thứ tự, không còn bằng cô lập ngữ cảnh.

**Nền native (app iOS/Android):** Assessment B của bản gốc dựa trên detector web nên không áp; chạy A một mình là phương pháp đầy đủ cho native, không phải suy biến, không cần banner — nhưng vẫn không-điểm, theo cùng kỷ luật với `references/mobile-tells.md`.

## Assessment A — phán đoán thiết kế

Đọc mã liên quan (nếu có) và nhìn bản render thật. Đánh giá như một giám đốc thiết kế, theo bốn mảng:

### 1. Tính đặc thù thiết kế (design specificity) — phán quyết mở đầu

Trang này được làm riêng cho sản phẩm này, hay một sản phẩm không liên quan dùng nguyên cũng được? Xét: tính nhất quán tổng thể, sự giống khuôn mẫu theo ngành, các lựa chọn "của ai cũng được", và cơ hội tính cách sản phẩm đã bị bỏ lỡ. Phán quyết này làm **trước** và độc lập với mọi finding máy.

### 2. Nielsen 10 heuristics — dùng làm khung soi, không làm thang điểm

Đi qua cả 10, mỗi heuristic ghi nhận định + finding cụ thể (nếu có), không ghi số:

1. **Visibility of System Status** — người dùng có luôn biết hệ đang làm gì không (đang tải, đã lưu, tiến độ, vị trí hiện tại)?
2. **Match Between System and Real World** — ngôn ngữ của người dùng hay thuật ngữ kỹ thuật rò ra ngoài; thứ tự thông tin có tự nhiên không?
3. **User Control and Freedom** — có lối thoát khẩn cấp, undo, huỷ, quay lại ở mọi luồng chính và ca biên không?
4. **Consistency and Standards** — cùng một việc có cùng một cách làm/cách gọi trên toàn trang không; có theo quy ước nền tảng không?
5. **Error Prevention** — thiết kế có chặn lỗi trước (ràng buộc nhập, mặc định khôn, xác nhận việc phá huỷ) hay chỉ báo lỗi sau?
6. **Recognition Rather Than Recall** — lựa chọn có hiện ra để nhận biết, hay bắt người dùng nhớ đường đi/lệnh/nhãn icon không chữ?
7. **Flexibility and Efficiency of Use** — có đường tắt cho người dùng thạo (phím tắt, thao tác hàng loạt) mà không làm rối người mới không? Trên bề mặt thuyết phục/trưng bày (landing, portfolio) heuristic này có thể không áp — ghi "không áp" kèm lý do, không ép nhận định.
8. **Aesthetic and Minimalist Design** — mọi phần tử có kiếm được chỗ của nó không; có nhiễu trang trí tranh sự chú ý với nội dung chính không?
9. **Help Users Recognize, Diagnose, and Recover from Errors** — lỗi có nói bằng ngôn ngữ thường, chỉ đúng chỗ sai, gợi bước hồi phục, và giữ lại việc người dùng đã nhập không?
10. **Help and Documentation** — trợ giúp có tìm được, đúng việc, ngắn gọn, ngay trong ngữ cảnh không? Trên bề mặt thuyết phục/trưng bày, heuristic này cũng có thể không áp — ghi rõ như heuristic 7.

### 3. Tải nhận thức (cognitive load)

Kiểm 8 mục; mỗi mục hỏng là một finding:

- **Một trọng tâm:** việc chính hoàn thành được mà không bị phần tử khác tranh chú ý không?
- **Chia块 (chunking):** thông tin chia thành nhóm tiêu hoá được (≤4 mục mỗi nhóm)?
- **Nhóm theo nghĩa:** thứ liên quan có đứng gần nhau/chung nền/chung viền không?
- **Thứ bậc thị giác:** nhìn một cái biết ngay cái gì quan trọng nhất không?
- **Một việc một lúc:** người dùng tập trung vào một quyết định trước khi sang quyết định kế tiếp được không?
- **Ít lựa chọn:** tại mỗi điểm quyết định có ≤4 lựa chọn nhìn thấy không? (Quy tắc trí nhớ làm việc: ≤4 mục thì vừa; 5–7 là căng; 8+ là quá tải — đếm nút hành động, mục điều hướng cấp cao, lựa chọn tại điểm quyết định.)
- **Trí nhớ làm việc:** có phải nhớ thông tin từ màn hình trước để hành động ở màn hình này không?
- **Tiết lộ dần (progressive disclosure):** độ phức tạp chỉ hiện khi cần không?

Đồng thời soi các mẫu vi phạm quen thuộc: tường lựa chọn (wall of options), cầu trí nhớ giữa các bước (memory bridge), điều hướng giấu (hidden navigation), rào thuật ngữ (jargon barrier), sàn nhiễu thị giác (mọi thứ cùng một trọng lượng), mẫu không nhất quán, bắt đa nhiệm, và bắt nhảy ngữ cảnh giữa màn hình/tab/modal để gom đủ thông tin cho một quyết định.

### 4. Hành trình cảm xúc (emotional journey)

Đi theo đường người dùng thật đi: điểm đỉnh (peak) ở đâu, điểm trũng (valley) ở đâu, và kết thúc để lại cảm giác gì (peak-end rule: người ta nhớ đỉnh và đoạn kết, không nhớ trung bình). Chú ý riêng các khoảnh khắc stakes cao (thanh toán, xoá, gửi đi, cam kết): ở đó có trấn an, xác nhận, đường lui không — hay người dùng bị bỏ một mình đúng lúc lo nhất?

### 5. Persona red flags

Chọn 2–3 persona hợp nhất với loại bề mặt theo bảng dưới đây, cộng 1–2 persona riêng của project suy từ mục người dùng trong DESIGN.md/tài liệu sản phẩm của project **khi tài liệu đó mô tả người dùng thật** (không bịa persona khi không có ngữ cảnh). Mỗi persona đi qua hành động chính và chỉ ghi red flag cụ thể — nêu đúng phần tử/tương tác hỏng, không viết mô tả persona chung chung.

| Persona | Hồ sơ ngắn | Red flag điển hình cần săn |
|---|---|---|
| Alex — người dùng thạo, sốt ruột | Bỏ qua mọi hướng dẫn, tìm phím tắt, làm hàng loạt | Onboarding ép buộc không bỏ qua được; không điều hướng bàn phím cho việc chính; animation chậm không tắt được; việc từng-cái-một ở nơi thao tác hàng loạt là tự nhiên; xác nhận thừa cho hành động rủi ro thấp |
| Jordan — người mới lần đầu | Đọc kỹ mọi chữ, ngập ngừng trước thứ lạ | Điều hướng chỉ-icon không nhãn; thuật ngữ không giải thích; không thấy trợ giúp; bước tiếp theo mơ hồ sau khi làm xong một việc; không xác nhận hành động đã thành công |
| Sam — phụ thuộc khả năng tiếp cận | Trình đọc màn hình/bàn phím, có thể phóng to 200% | Tương tác chỉ-bấm không có đường bàn phím; focus không nhìn thấy; nghĩa truyền bằng màu đơn thuần; ô nhập/nút không nhãn; hành động giới hạn thời gian không gia hạn được |
| Riley — người thử phá biên | Thử dữ liệu cực đoan, quay lại/làm mới giữa luồng | Tính năng trông chạy mà lặng lẽ sai; lỗi để giao diện ở trạng thái hỏng; trạng thái rỗng không hướng dẫn; mất dữ liệu khi làm mới/quay lại; cùng một tương tác hành xử khác nhau ở hai nơi |
| Casey — người dùng mobile bị phân tâm | Một tay, một ngón cái, hay bị ngắt giữa chừng | Hành động chính ở đỉnh màn hình ngoài tầm ngón cái; mất trạng thái khi quay lại; bắt gõ nhiều ở nơi chọn được; vùng chạm dưới 44px hoặc sát nhau |

Chọn persona theo bề mặt: landing/marketing → Jordan, Riley, Casey; dashboard/admin → Alex, Sam; thương mại/thanh toán → Casey, Riley, Jordan; onboarding → Jordan, Casey; dữ liệu dày/phân tích → Alex, Sam; form/wizard → Jordan, Sam, Casey.

**Đầu ra của A:** phán quyết tính đặc thù thiết kế; nhận định theo 10 heuristics (không số); kết quả checklist tải nhận thức kèm các điểm quyết định có >4 lựa chọn; hành trình cảm xúc (đỉnh/trũng/đoạn kết); 2–3 điểm đang tốt, nêu rõ vì sao tốt; toàn bộ finding — mỗi finding một mục riêng, đánh mã F1, F2…, kèm mức P0–P3, heuristic liên quan, vị trí, điều gì sai, cách sửa; red flag theo persona; và vài câu hỏi gợi mở (provocative questions) có thể mở ra phương án tốt hơn.

## Assessment B — bằng chứng

- Rà theo `references/detect-rules.md` (gồm các họ bổ sung 2026-12-08) và `references/slop-floor.md`: hit chỉ thành finding sau khi xác minh trên bản render/DOM, đúng kỷ luật của skill — B không có quyền hạ chuẩn xác minh vì nó là "phía bằng chứng".
- Quan sát trình duyệt trên bản render thật ở 1440px và 390px: ảnh chụp, trạng thái (tải/rỗng/lỗi/focus), thử tương tác chính nếu công cụ cho phép.
- B không kết luận thay A về hierarchy/hành trình cảm xúc/tính đặc thù — đó là đất của A. B trả: danh sách finding kèm vị trí và bằng chứng, số lượng theo họ, các hit bị loại là dương tính giả kèm lý do, và các bước kiểm bị bỏ qua/thất bại kèm lý do cụ thể.
- Không render được thì B ghi thẳng là không có bằng chứng render — critique khi đó chỉ còn A trên mã/ảnh được cung cấp, và báo cáo phải nói rõ giới hạn này trong "chưa kiểm được".

## Tổng hợp và hình dáng báo cáo

Tổng hợp **không** phải nối hai bản vào nhau. Cấu trúc báo cáo:

1. **Dòng provenance mở đầu (bắt buộc):** `Method: dual-agent (A: <định danh agent A> · B: <định danh agent B>)`, hoặc banner `⚠️ DEGRADED: single-context (<lý do>)`, hoặc `Method: design review only (detector not applicable, native platform)` cho native.
2. **Phán quyết tính đặc thù thiết kế:** phía LLM (A) và phía bằng chứng (B) để cạnh nhau; ghi rõ B bắt được gì A sót, và finding nào của B là dương tính giả.
3. **Ấn tượng tổng thể:** một đoạn ngắn — cái gì chạy, cái gì không, cơ hội lớn nhất.
4. **Điểm đang tốt:** 2–3 điểm cụ thể.
5. **Vấn đề ưu tiên:** 3–5 vấn đề tác động lớn nhất, xếp theo P và tác động; mỗi vấn đề ghi: là gì, vì sao quan trọng với người dùng, sửa cụ thể thế nào.
6. **Persona red flags:** theo từng persona đã chọn.
7. **Quan sát nhỏ** và **câu hỏi gợi mở**.
8. **Toàn bộ finding:** bảng một dòng mỗi finding (mã, mức P, heuristic/họ, vị trí, là gì, cách sửa) + câu ghi rõ kỷ luật không-điểm ở mục ràng buộc cứng.
9. **Chưa kiểm được:** mọi thứ lượt này không xác minh được, nói thẳng.

Giọng báo cáo: thẳng, cụ thể, nêu đúng tên phần tử ("nút Gửi ở cuối form bước 2"), nói cả điều sai lẫn vì sao nó quan trọng, và cách sửa cụ thể — không "cân nhắc khám phá thêm". Ưu tiên tàn nhẫn: nếu mọi thứ đều quan trọng thì không gì quan trọng cả.

## Điểm agent hay đoán sai (riêng cho file này)

- Cộng điểm heuristic của A thành một tổng, hay lén quy đổi nhận định định tính thành /100 để "có một con số" — cả hai đều phá luật một-thang-duy-nhất của nhà.
- Cho B xem finding của A (hoặc ngược lại) trước khi cả hai xong — mất tính độc lập, critique còn lại chỉ là một lượt nhìn có hai tên.
- Chạy suy biến mà bỏ banner DEGRADED, hoặc viết banner chung chung không nêu lý do cụ thể.
- Viết red flag persona kiểu chung chung ("người mới có thể bối rối") thay vì nêu đúng phần tử và tương tác hỏng cho persona đó.
