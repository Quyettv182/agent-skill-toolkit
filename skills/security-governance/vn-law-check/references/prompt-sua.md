# Thư viện prompt sửa

Các prompt để kèm dưới mỗi mục 🔴 trong báo cáo (xem `mau-bao-cao.md`) và các prompt sửa độc lập cho lỗi lớn. Người dùng copy nguyên khối, dán vào công cụ vibe code (Lovable, Bolt, v0, Cursor, Claude...). Chỗ trong ngoặc vuông là phần báo cáo (hoặc người dùng) điền vào bằng file:dòng, tên dịch vụ, câu trích thật.

Đây là thư viện prompt sửa, không phải lối audit độc lập: việc rà soát luôn đi qua triage và checklist của skill, không dùng các prompt này thay quy trình.

## 1. Prompt sửa nhanh theo từng lỗi 🔴

Báo cáo kèm sẵn các prompt này dưới mỗi mục 🔴, đã điền file và dòng thật.

<!-- fix-id: form-consent -->
### Form thu dữ liệu chưa có link chính sách, mục đích, ô đồng ý

```text
Form ở [file:dòng] đang thu thông tin cá nhân mà chưa nói thu để làm gì. Thêm ngay trên nút gửi: một câu nêu rõ thu dữ liệu gì, để làm gì, link tới trang chính sách bảo mật, và một ô đồng ý KHÔNG tích sẵn, chưa tích thì không gửi được. Nếu form có thêm mục đích gửi khuyến mãi thì thêm ô thứ hai riêng, không bắt buộc. Khi gửi thành công, lưu thời điểm đồng ý, mục đích và phiên bản chính sách. Không sửa chỗ khác.
```

<!-- fix-id: prechecked -->
### Ô đồng ý được tích sẵn

```text
Ô đồng ý ở [file:dòng] đang được tích sẵn. Bỏ checked, defaultChecked hoặc state khởi tạo bằng true để ô luôn trống khi mở form; người dùng phải tự tích. Nếu ô này gộp nhiều mục đích (ví dụ vừa đặt hàng vừa nhận khuyến mãi) thì tách thành hai ô, ô khuyến mãi không bắt buộc. Không sửa chỗ khác.
```

<!-- fix-id: implied-consent -->
### Câu "tiếp tục sử dụng là đồng ý"

```text
Ở [file:dòng] có câu coi việc tiếp tục dùng trang là đồng ý: "[trích câu]". Xóa câu này. Chỗ nào app thu dữ liệu (form, banner cookie) thì xin đồng ý rõ ràng bằng ô hoặc nút bấm, không suy ra từ việc người dùng im lặng hay tiếp tục dùng. Không sửa chỗ khác.
```

<!-- fix-id: tracking-before-consent -->
### Script theo dõi chạy trước khi người dùng đồng ý

```text
[Tên dịch vụ, ví dụ Google Analytics, Facebook Pixel] đang chạy ngay khi mở trang ([file:dòng]). Gỡ script này khỏi chỗ tự chạy (layout, <head>, index.html) và chỉ nạp sau khi người dùng bấm "Đồng ý" trên banner cookie. Chưa có banner thì tạo một banner có hai nút "Từ chối" và "Đồng ý" to bằng nhau, lưu lựa chọn trong localStorage, có nút "Cài đặt cookie" ở footer để đổi lại. Từ chối vẫn dùng được app. Làm xong, chỉ tôi cách kiểm tra trong DevTools tab Network.
```

<!-- fix-id: tracking-after-reject -->
### Bấm "Từ chối" vẫn gửi dữ liệu

```text
Sau khi bấm "Từ chối" trên banner cookie, trang vẫn gửi dữ liệu tới [tên dịch vụ]. Sửa để khi người dùng từ chối, không nạp hoặc dừng hẳn các script theo dõi không thiết yếu (kể cả các tag trong Google Tag Manager; nếu dùng Consent Mode thì giữ "denied"). Người dùng đang đồng ý mà đổi sang từ chối thì tải lại trang để dừng script đã nạp. Không sửa chỗ khác.
```

<!-- fix-id: outdated-pdp-citation -->
### Chính sách bảo mật dẫn Nghị định 13/2023

```text
Trang chính sách ở [file:dòng] còn dẫn Nghị định 13/2023/NĐ-CP, văn bản đã hết hiệu lực từ 01/01/2026. Thay căn cứ bằng Luật Bảo vệ dữ liệu cá nhân 91/2025/QH15 và Nghị định 356/2025/NĐ-CP. Rà lại mục quyền của người dùng và thời hạn trả lời yêu cầu: xác nhận trong 2 ngày làm việc; xem, sửa trong 10 ngày; rút đồng ý, hạn chế trong 15 ngày; xóa trong 20 ngày. Thông tin nào không chắc thì để [ĐIỀN: ...], không tự nghĩ ra.
```

<!-- fix-id: outdated-ecommerce-citation -->
### Chính sách dẫn văn bản thương mại điện tử đã hết hiệu lực

```text
Trang [tên trang] ở [file:dòng] còn dẫn Nghị định 52/2013/NĐ-CP hoặc 85/2021/NĐ-CP. Thay căn cứ bằng Luật Thương mại điện tử 122/2025/QH15 và Nghị định 248/2026/NĐ-CP. Chỉ sửa phần căn cứ, giữ nguyên nội dung khác và báo tôi những câu cần người làm luật xem lại.
```

<!-- fix-id: ai-disclosure -->
### Chatbot không ghi rõ là AI

```text
Khung chat ở [file:dòng] đang đặt tên, ảnh như người thật mà không ghi là AI. Thêm dòng "Trợ lý AI" ở đầu khung chat và trong lời chào đầu tiên, đổi tên, ảnh đại diện để người dùng không tưởng là nhân viên thật. Nếu có nút chuyển sang người thật thì ghi rõ khi nào là người thật trả lời. Không sửa chỗ khác.
```

> Căn cứ của từng lỗi xem ở checklist tương ứng (chủ yếu `01-du-lieu-ca-nhan.md` và `07-minh-bach-ai.md`). Lỗi 🔴 khác không có trong danh sách này thì báo cáo tự viết prompt sửa theo cùng kiểu: nói rõ file, dòng, việc cần làm, và "không sửa chỗ khác".

## 2. Banner cookie: chỉ bật Google Analytics, Pixel sau khi đồng ý

```text
Thêm banner cookie cho app này theo các yêu cầu sau. Làm bằng code của chính dự án, không cài thêm dịch vụ trả phí.

1. Tìm mọi script theo dõi đang có (Google Analytics, gtag, Google Tag Manager, Facebook Pixel, TikTok Pixel, Hotjar, Clarity, PostHog, Mixpanel, Amplitude...). Gỡ chúng khỏi layout, <head>, _document, index.html để chúng KHÔNG tự chạy khi mở trang.
2. Tạo component CookieBanner hiện ở cuối màn hình khi người dùng chưa chọn. Nội dung: "Chúng tôi dùng cookie thống kê và quảng cáo ([liệt kê đúng các dịch vụ tìm thấy ở bước 1]) nếu bạn đồng ý." kèm link tới trang chính sách bảo mật.
3. Hai nút "Từ chối" và "Đồng ý" to bằng nhau, cùng kiểu, không giấu nút từ chối, không tô nổi một nút.
4. Chỉ khi bấm "Đồng ý" mới nạp các script ở bước 1. Với Next.js App Router dùng next/script trong một client component, chỉ render khi đã đồng ý. Nếu dự án dùng Google Tag Manager thì bật Consent Mode với mặc định "denied" cho analytics_storage, ad_storage, ad_user_data, ad_personalization, và chỉ chuyển sang "granted" khi bấm "Đồng ý".
5. Lưu lựa chọn vào localStorage với khóa "cookie_consent_v1" (giá trị "accept" hoặc "reject") kèm thời điểm chọn. Bọc mọi lần đọc ghi localStorage trong try/catch.
6. Thêm nút "Cài đặt cookie" ở footer để mở lại banner. Nếu người dùng đổi từ đồng ý sang từ chối thì tải lại trang để dừng các script đã nạp.
7. Từ chối vẫn dùng được mọi chức năng chính của app.
8. Nếu dự án có Supabase và đã có bảng consents (xem prompt ô đồng ý ở mục 3), ghi thêm một dòng mỗi lần người dùng chọn: purpose "analytics", granted true hoặc false, policy_version, source "cookie-banner". Chưa có bảng thì bỏ qua bước này.

Làm xong, liệt kê các file đã sửa và cách tôi tự kiểm tra: mở trang ở cửa sổ ẩn danh, mở DevTools tab Network, xác nhận chưa có request tới google-analytics.com, googletagmanager.com, facebook.net trước khi bấm "Đồng ý".
```

> Căn cứ: điểm d khoản 4 Điều 9 và khoản 8 Điều 28 Luật 91/2025/QH15; điểm l khoản 1 Điều 4 Nghị định 356/2025/NĐ-CP (dữ liệu theo dõi hành vi trên mạng là dữ liệu nhạy cảm).

## 3. Ô đồng ý không tích sẵn và lưu thời điểm đồng ý

Bảng Supabase mẫu để lưu bằng chứng đồng ý. Chạy trong Supabase, mục SQL Editor:

```sql
-- Mỗi lần người dùng đồng ý hoặc rút lại đồng ý là một dòng mới (không sửa, không xóa dòng cũ).
create table if not exists public.consents (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users (id) on delete cascade,
  subject text,                 -- email hoặc số điện thoại nếu người dùng chưa đăng nhập
  purpose text not null,        -- ví dụ: 'signup', 'order', 'marketing', 'analytics'
  granted boolean not null,     -- true: đồng ý, false: rút lại
  policy_version text not null, -- khớp "Phiên bản" ở đầu trang chính sách
  source text not null,         -- tên form, ví dụ 'signup-form'
  created_at timestamptz not null default now()
);

alter table public.consents enable row level security;

-- Người dùng đã đăng nhập chỉ ghi và xem bản ghi của chính mình.
create policy "consents_insert_own" on public.consents
  for insert to authenticated with check (user_id = auth.uid());
create policy "consents_select_own" on public.consents
  for select to authenticated using (user_id = auth.uid());
```

Form của khách chưa đăng nhập (đặt hàng, nhận tin) thì ghi bảng này từ server (API route, Server Action hoặc Edge Function dùng service role), không mở quyền ghi cho người lạ từ trình duyệt.

```text
Sửa mọi form thu dữ liệu mới trong app (đăng ký, nhận tin, liên hệ, đặt hàng, thanh toán) theo các yêu cầu sau. Không đụng tới form đăng nhập, quên mật khẩu, tìm kiếm.

1. Mỗi form có một ô đồng ý KHÔNG tích sẵn: không có checked, defaultChecked, hay state khởi tạo bằng true. Nút gửi bị khóa (hoặc báo lỗi) cho tới khi người dùng tự tích.
2. Câu cạnh ô nói rõ thu gì, để làm gì, có link tới trang chính sách. Ví dụ: "Tôi đồng ý để [Tên app] dùng email và số điện thoại để [mục đích thật của form], theo chính sách bảo mật." Viết đúng mục đích thật của từng form, không viết chung chung.
3. Form có thêm mục đích phụ như gửi tin khuyến mãi thì thêm ô thứ hai riêng, không bắt buộc, cũng không tích sẵn. Không gộp khuyến mãi vào ô chính.
4. Bỏ mọi câu kiểu "tiếp tục sử dụng là đồng ý" hay "bằng việc đăng ký bạn đồng ý với mọi điều khoản".
5. Khi gửi form thành công, ghi vào bảng public.consents của Supabase một dòng cho mỗi mục đích đã tích: user_id (nếu đã đăng nhập), subject (email hoặc SĐT nếu chưa đăng nhập), purpose, granted = true, policy_version (lấy từ một hằng số dùng chung, ví dụ POLICY_VERSION = "1.0"), source = tên form. Form của khách chưa đăng nhập thì ghi từ server bằng service role, không ghi từ trình duyệt.
6. Dự án dùng Firebase thay vì Supabase thì tạo collection "consents" với các trường tương tự và ghi bằng Cloud Function hoặc từ client với rule chỉ cho người dùng ghi bản ghi của chính mình.
7. Trong trang tài khoản, thêm chỗ để người dùng tắt nhận khuyến mãi. Tắt thì ghi thêm một dòng granted = false, không xóa dòng cũ.

Làm xong, liệt kê các form đã sửa và cho tôi xem một dòng mẫu sẽ được ghi vào bảng consents.
```

> Căn cứ: khoản 3 Điều 6 Nghị định 356/2025/NĐ-CP (không tích sẵn); điểm a, b, d khoản 4 Điều 9 Luật 91/2025/QH15 (từng mục đích, im lặng không phải là đồng ý); khoản 1, 2 Điều 6 Nghị định 356/2025/NĐ-CP (kiểm chứng được sự đồng ý); Điều 10 Luật 91/2025/QH15 (rút lại đồng ý).

## 4. Nút xóa tài khoản (app có đăng nhập)

```text
Thêm chức năng xóa tài khoản cho app này.

1. Trong trang tài khoản (hoặc cài đặt), thêm nút "Xóa tài khoản" màu đỏ, đặt ở cuối trang, dễ tìm.
2. Bấm vào thì hiện hộp xác nhận nói rõ: xóa những dữ liệu nào, dữ liệu nào phải giữ lại và vì sao (nếu có, ví dụ dữ liệu giao dịch mà quy định khác bắt lưu; hỏi tôi trước khi giữ lại bất kỳ thứ gì), thao tác không hoàn tác được. Người dùng gõ chữ "XOA" hoặc email của mình để xác nhận.
3. Supabase: tạo Edge Function (hoặc API route chạy ở server) dùng service role để:
   - kiểm tra người gọi đúng là chủ tài khoản (đọc JWT, không tin user_id gửi lên từ client),
   - xóa hoặc ẩn danh các dòng của người dùng trong mọi bảng có user_id, xóa file của họ trong Supabase Storage,
   - cuối cùng gọi auth.admin.deleteUser(user_id).
   Tuyệt đối không đưa service role key xuống trình duyệt.
4. Firebase: dùng Cloud Function có xác thực để xóa dữ liệu Firestore và Storage của người dùng rồi gọi admin.auth().deleteUser(uid).
5. Nếu app đã gửi dữ liệu người dùng cho dịch vụ khác (email marketing, CRM, analytics có định danh), gọi API xóa của dịch vụ đó nếu có; không có thì liệt kê cho tôi để xử lý tay.
6. Xóa xong thì đăng xuất, đưa về trang chủ, hiện thông báo đã xóa.
7. Cập nhật trang chính sách bảo mật: người dùng tự xóa được trong trang tài khoản, hoặc gửi yêu cầu qua email; yêu cầu gửi qua email được xử lý trong 20 ngày.

Làm xong, liệt kê các bảng và dịch vụ đã được xử lý khi xóa, và những chỗ còn phải làm tay.
```

> Căn cứ: Điều 14 Luật 91/2025/QH15 (quyền yêu cầu xóa dữ liệu; khoản 2 nêu các trường hợp được từ chối, khi đó phải báo cho người dùng); khoản 4 Điều 5 Nghị định 356/2025/NĐ-CP (xóa trong 20 ngày, 30 ngày nếu cần bên thứ ba cùng xóa).
