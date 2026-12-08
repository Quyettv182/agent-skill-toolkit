# Vòng sửa — sửa theo finding, có cổng duyệt hướng cho ca nặng

> **Credits:** Viết lại từ `reference/treatment.md` của erkamyaman/unslop-anything (MIT, © Erkam Yaman)

Skill chính chỉ báo cáo. File này là vòng riêng, **chỉ bắt đầu khi người dùng yêu cầu sửa** — và chỉ sửa đúng thứ finding nêu tên. Sửa xong luôn quay về Bước 1 của SKILL.md chấm lại, báo điểm mới cạnh điểm cũ.

## 1. Phân ca trước khi sửa

Đọc báo cáo chấm một cách trung thực và gọi ca trước khi lên kế hoạch. Ngưỡng dưới đây neo vào thang /100 của nhà:

- **Nặng:** kết luận HOLD **và** (điểm < 55 **hoặc** có tell Must fix ở ≥ 3 cột). Chạy đủ quy trình: hướng 5 dòng có cổng duyệt (mục 2), sửa theo thứ tự (mục 3), tự kiểm + người chấm mới (mục 6–7).
- **Nhẹ:** có finding nhưng chưa tới ngưỡng nặng. Chỉ sửa đúng finding; giữ nguyên bảng màu, kiểu chữ, bố cục, hình ảnh. Ý tưởng lớn hơn finding thì ghi vào báo cáo thành đề xuất, không tự biến thành thay đổi.
- **Khoẻ:** PASS và không còn Must fix. Nói thẳng là khoẻ. Đề xuất tối đa 2–3 tinh chỉnh nhỏ kèm giá trị cụ thể, chỉ làm khi người dùng đồng ý. **Không bao giờ sửa một màn hình khoẻ chỉ để nó khác đi.**

## 2. Hướng 5 dòng cho ca nặng — cổng duyệt hướng

Ca nặng: viết 5 dòng ngắn **trước khi chạm vào bất cứ thứ gì**, suy từ sản phẩm làm gì và ai dùng nó — không bao giờ suy từ thứ đang thịnh hành. Trình 5 dòng này **cùng báo cáo chấm** và **chờ người dùng trả lời trước lần sửa đầu tiên**: đổi hướng sau khi đã sửa nghĩa là làm lại từ đầu. Bỏ qua việc chờ chỉ khi người dùng đã nói cứ làm. Ca nhẹ: hướng là thương hiệu hiện có, không viết hướng mới.

1. **Sản phẩm:** nó làm gì và cho ai, một câu nói thường.
2. **Bối cảnh dùng:** người ta dùng ở đâu, thế nào — một tay trên tàu, cả ngày ở bàn làm việc, mỗi tháng một lần vào mùa thuế. Dòng này quyết định mật độ, cỡ vùng chạm, tương phản.
3. **Tính cách:** hai ba từ cụ thể, kiểu "chính xác, điềm tĩnh, hơi khô" hoặc "nhanh, thân thiện, ồn". **Cấm** các từ rỗng "clean, modern, premium, minimal, sleek" — chúng mô tả được mọi mẫu sẵn nên không mô tả gì cả.
4. **Điểm sáng:** một hai chỗ duy nhất trên màn hình được nhận màu và sự chăm chút, chọn từ nội dung — vùng cần chú ý, biểu đồ trả lời câu hỏi chính. Mọi thứ còn lại giữ yên tĩnh.
5. **Chi tiết ký danh:** một chi tiết nhỏ chỉ sản phẩm này mới có, dùng nhất quán. Một, không phải năm.

Nếu sản phẩm có thương hiệu thật, hướng xây quanh thương hiệu đó. Nếu DESIGN.md của project đã ghi các quyết định này, hướng là trích và áp dụng chúng, không viết chồng lên.

**Mục hỏi trước, ở mọi ca** (không riêng ca nặng): đổi cấu trúc điều hướng, đổi bản sắc hình ảnh của sản phẩm, dời/bỏ/định nghĩa lại một control quen thuộc, thêm một thư viện phụ thuộc mới. Các mục này chờ người dùng trả lời dù finding có rõ đến đâu.

## 3. Thứ tự sửa

1. **Token trước:** vai trò màu, thang kiểu chữ, thang khoảng cách, bán kính bo, độ cao (elevation), chuyển động.
2. **Component dùng chung:** nút, hàng danh sách, thẻ, tiêu đề, trạng thái rỗng và lỗi.
3. **Từng màn hình/trang**, theo mức: Must fix trước, rồi Worth fixing.

Trong một màn hình, đi theo pass và làm xong một pass trên toàn màn hình mới sang pass sau. Khoảng cách trước, vì mọi thứ đọc khác đi khi nhịp đã đúng. Copy trước kiểu chữ, vì độ dài của tiêu đề quyết định cỡ của nó. Chuyển động cuối cùng, vì nó phải khớp với một màn hình đã chạy tốt khi không có nó.

1. Khoảng cách: một thang nhỏ; thứ liên quan gần nhau hơn thứ không liên quan; hàng cùng loại cao bằng nhau.
2. Màu: vai trò ngữ nghĩa, một nhấn, màu chỉ ở nơi nó mang nghĩa.
3. Icon: một bộ, một cỡ, một nét, màu của chữ; emoji và icon trang trí ra khỏi giao diện.
4. Copy: danh từ và động từ của chính sản phẩm; lỗi có nguyên nhân và bước tiếp theo; không hype, không tuyên bố bịa.
5. Kiểu chữ: style của nền tảng hoặc một thang duy nhất, hai độ đậm, sentence case, số liệu dùng chữ số tabular.
6. Bố cục: nội dung trước, cấu trúc native, một hành động chính.
7. Chi tiết trạng thái: trạng thái ấn, focus, disabled, loading, rỗng, lỗi, offline.
8. Chuyển động: thứ giải thích một thay đổi thì giữ; thứ lặp vô hạn hoặc trang trí thì bỏ.

## 4. Thang chi phí sửa — sửa rẻ trước

Khi một fix cần đụng mã, lấy **nấc đầu tiên làm được việc** trong thang này: (1) **xoá bỏ** hẳn; (2) dùng phần tử nền tảng có sẵn (nút/link/dialog/select thật của nền tảng); (3) dùng lại token project đã có; (4) sửa giá trị; (5) cuối cùng mới thêm token hoặc wrapper mới. Xoá trước khi thêm: phần lớn màn hình tốt lên nhờ mất bớt container, màu, chú thích và copy. **Một fix thêm mã ở chỗ xoá được là một finding của chính vòng sửa** — ghi lại như vậy khi tự kiểm.

## 5. Luật của vòng sửa

- Ưu tiên **undo** thay hộp thoại xác nhận cho hành động đảo ngược được; hộp thoại canh một việc undo được là một finding, "Hoàn tác" trong snackbar/toast có hẹn giờ là cách sửa.
- **Không dời, bỏ hay định nghĩa lại control, cử chỉ, URL quen thuộc** khi chưa hỏi — người dùng đã học vị trí của chúng; đây là luật nhận từ mảng ma sát người dùng của upstream.
- Giữ nguyên logic nghiệp vụ, luồng dữ liệu và analytics.
- Không bịa metric, trích dẫn, logo hay testimonial. Một tuyên bố không có thật: hỏi người dùng; không phải thật thì xoá và liệt kê trong báo cáo.
- Nội dung placeholder thì **đánh dấu là placeholder**, không đánh bóng cho giống thật.
- Giữ phạm vi thay đổi (diff) trong đúng các màn hình đã thống nhất và mã dùng chung mà chúng cần.
- **Không tráo một mặc định bằng một mặc định khác:** sửa một màn hình gradient tím thành thẻ trắng viền xám + một nhấn xanh + icon trong ô tô màu là chưa sửa xong — rà lại ảnh "sau" theo mục "mặc định mới" trong `references/tells-bo-sung-web.md` trước khi giao.

## 6. Tự kiểm trước khi giao

Trả lời mỗi câu một dòng trong bản tóm tắt vòng sửa:

1. Che logo: màn hình "sau" có thuộc về một sản phẩm không liên quan được không?
2. Phép thử hàng xóm: đối thủ cùng ngành có ra đúng màn hình này từ cùng một yêu cầu không? Nếu có, đã đổi quyết định nào, quyết định nào?
3. Số container/viền/nền tô màu có giảm không?
4. Mọi màu còn lại trên màn hình có mang nghĩa không?
5. Control của việc chính có còn nguyên chỗ, còn với tới được không (một ngón cái, một phím Tab)?
6. Đã rà lại các finding gốc theo đặc tả và chấm lại chưa — hit nào còn giữ, vì sao?
7. Việc chưa kiểm được là gì — nói thẳng. Một lượt kiểm chưa chạy không phải một lượt đạt.

## 7. Người chấm mới nhìn ảnh "sau" — cổng bằng chứng, ma trận fidelity, disposition

Mục này là bản hợp nhất: giao thức người chấm mới dưới đây **thay và chặt hơn** mọi cách mô tả lượt nhìn "sau" ở các bản trước của file này — không chạy hai cơ chế song song. Người chấm mới là một agent phụ fresh-context (không biết ngữ cảnh cũ, không biết nỗ lực đã bỏ ra), chỉ nhận: mô tả sản phẩm một dòng, ảnh chụp "trước/sau", hướng đã duyệt (mục 2) và DESIGN.md của project nếu có. Người chấm mới **không sửa gì** — nó trả phán quyết, vòng sửa áp dụng.

### 7.0 Cổng bằng chứng — trước mọi phán quyết

Trước khi nhìn vào nội dung, người chấm mới kiểm **tính hợp lệ của chính ảnh chụp**:

- Đủ bộ ảnh bắt buộc chưa: web là desktop (1440px) và mobile (390px); thiếu một cỡ là thiếu bằng chứng cho cỡ đó.
- Mỗi ảnh có hợp lệ không: không vùng đen/trống bất thường, nội dung khớp tên file/trạng thái nó tuyên bố (ảnh "hero" mà chụp trúng section khác là không hợp lệ), đầu trang nhìn thấy ở ảnh tuyên bố là toàn trang, kích thước hợp lý với viewport đã khai.

Ảnh thiếu hoặc không hợp lệ → disposition là **`recapture`** và **dừng tại đây**: liệt kê từng file thiếu/hỏng và một ảnh hợp lệ của nó phải cho thấy gì, rồi chụp lại và chấm lại từ đầu. Không dựng phán quyết nào trên bằng chứng hỏng — một verdict suy từ ảnh hỏng là biến sự hỏng thành giấy phép duyệt. Lượt chụp lại vì `recapture` không tính vào ngân sách lượt nhìn ở cuối mục này.

### 7.1 Ma trận fidelity theo phần tử

Khi project có mốc đối chiếu (hướng đã duyệt, DESIGN.md, hoặc ảnh "trước" của chính vòng sửa), người chấm mới phân loại từng phần tử nổi bật (salient element): **match** (khớp), **adaptation** (thích nghi có chấp nhận được — chỉ tính khi nêu được lý do bắt buộc: câu trả lời của người dùng, nhu cầu tiếp cận, hay sự thật của sản phẩm; lệch không có lý do nêu được là defect), **missing** (thiếu), **contradicted** (ngược với mốc), **added** (thêm vào không ai duyệt). Ba hàng sau đây **bắt buộc** có trong mọi ma trận:

- **TYPE:** tính cách của chữ hiển thị — độ nén, bề ngang, độ đậm, tương phản nét, kết thúc nét (terminals) — so với mốc. Một mặt chữ khác tính cách là `contradicted` dù bố cục khớp hết.
- **MATERIAL:** phần tử mốc thể hiện bằng vật liệu vẽ/sơn/kết cấu/chiều sâu/ảnh chụp mà bản dựng trả bằng CSS phẳng hoặc vector sạch → `contradicted`, bất kể vị trí đúng. Vật liệu giả (CSS bevel/emboss, hiệu ứng giả kim loại/phấn đứng thay vật liệu trang không hề render) cũng là `contradicted` ngay trên mặt. Khi không có mốc ảnh: xét theo thế giới vật liệu mà hướng/DESIGN.md đã cam kết.
- **GROUND:** giá trị và nhiệt độ của nền trang so với mốc — lấy mẫu pixel hai phía khi công cụ cho phép, không phán bằng trí nhớ; đọc kết quả ròng trên màn hình khi có lớp kết cấu phủ lên màu nền. Hướng săn cụ thể: nền trôi về **kem ấm trên nền sáng** hoặc **xanh-đen slate trên nền tối** so với mốc là `contradicted`. Khi hướng/DESIGN.md không nêu màu nền nào làm mốc thì hàng này ghi thẳng "không có mốc GROUND" thay vì bịa một chuẩn để chấm.

Phần tử ký danh (signature element) bị thiếu, topology bị đổi, hoặc nội dung thêm không duyệt → lỗi fidelity, xếp trên mọi lỗi craft trong danh sách sửa. Khi MATERIAL bị `contradicted` ở phần tử tập trung (focal element) hoặc contradiction là tình trạng chung của cả trang: fix đầu tiên không phải danh sách vá mà là **chỉ thị rebuild** — nêu vùng phải dựng lại theo mốc và asset phải sản xuất; vá từng điểm trên một trang đã bị bác là biến lời bác thành giấy duyệt. Fix nào cần sản xuất asset thì nói thẳng "sản xuất: \<vùng\> thành asset raster", không nói như một chỉnh style để vòng sửa trả lời bằng CSS. Ngoại lệ: vòng sửa không có đầu sinh ảnh và khoảng trống chỉ asset raster mới lấp được → ghi một dòng vào mục trần (ceiling) "sản xuất \<vùng\> thành asset raster khi có đầu sinh ảnh", chấm phần vẽ bằng mã như mã, chỉ ra lệnh các fix mã làm được.

### 7.2 Disposition 4 từ — đầu ra của lượt verdict

Dòng đầu tiên người chấm mới trả về là đúng một trong bốn từ này, không bịa từ thứ năm, không làm mềm:

- **`recapture`** — cổng bằng chứng (7.0) không qua.
- **`rebuild`** — điều kiện chỉ thị rebuild ở 7.1 đã kích hoạt.
- **`fix`** — còn finding vật chất (material) chưa xử lý.
- **`ship`** — chỉ khi không còn finding vật chất nào và ma trận không còn hàng `missing`/`contradicted`.

Disposition suy từ ma trận và danh sách finding, không suy từ cảm giác hay từ công sức đã bỏ ra. Ai báo cáo kết quả vòng sửa phải trích disposition **nguyên văn**, không có quyền làm mềm nó. `ship` ở lượt verdict (7.3) chỉ phủ các fix đã được chấm, không phủ toàn bộ bề mặt — nói đúng như vậy khi báo cáo.

### 7.3 Lượt verdict — chấm fix trên ảnh chụp lại

Sau khi vòng sửa áp dụng các fix, người chấm mới (cùng một người chấm của lượt verdict đầu, vẫn fresh với ngữ cảnh sửa) nhận ảnh chụp lại **đúng các file ảnh đã đọc ở lượt trước** và chuyển sang chế độ chấm, không săn lỗi mới:

- Mỗi finding vật chất của lượt trước một dòng: **resolved** (đã xử lý), **partial** (mới xử một phần), hoặc **unresolved** (chưa xử lý) — chỉ theo điều ảnh chụp lại cho thấy thật; lời kể "đã sửa" của vòng sửa không phải bằng chứng, fix không thấy được trên ảnh là unresolved.
- **Fix trả lời cơ học mà chất lượng được nêu vẫn vắng = partial.** Ví dụ: finding nói chữ thiếu tính cách, fix chỉ dời vị trí/nới khoảng mà tính cách chữ vẫn như cũ → partial, không phải resolved.
- Nêu **tối đa 3 regression mới** mà chính đợt fix gây ra, xét theo cùng luật ma trận — ngoài ra không săn thêm, không mở check mới.
- Ảnh chụp lại hỏng → quay về `recapture` như 7.0. Đợt sửa là rebuild theo chỉ thị, hoặc người dùng đưa ảnh chụp của chính họ mâu thuẫn với verdict trước → không chấm nữa mà làm **lượt review đầy đủ mới**, với ảnh của người dùng là bằng chứng chính.
- Cuối lượt verdict: tính lại disposition theo 7.2 trên những gì còn mở. Finding vật chất còn partial/unresolved thì không bao giờ ra `ship`.

Ngân sách cố định của cả mục 7 giữ nguyên: **một lượt nhìn gộp, một lượt sửa gộp theo kết quả nhìn, một lượt verdict** — không lặp vô hạn. Nếu không khởi được người chấm mới, nói thẳng điều đó trong bản tóm tắt thay vì bỏ qua lặng lẽ, và disposition khi đó do agent chính tự ghi kèm ghi chú "không có người chấm mới".

## 8. "Giữ" trong vòng sửa

Tell được giữ phải có lý do ghi vào báo cáo chấm — và ghi vào `DESIGN.md` của project nếu đó là quyết định đứng (thương hiệu, nhu cầu người dùng, ràng buộc nền tảng). Tell giữ không có lý do ghi lại không phải "giữ"; nó là finding chưa xử lý. Vòng sửa không được sửa mù vào phần thương hiệu sở hữu đã được phán quyết "giữ" ở Bước 2.
