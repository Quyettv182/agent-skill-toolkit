# Phương pháp quét tín hiệu

Đây là phương pháp của script quét tín hiệu ở upstream, viết lại thành văn bản để agent tự áp bằng đọc/grep trực tiếp. **Không có script đi kèm skill này và không được gọi chạy script của upstream.** Kết quả quét tín hiệu chỉ là *gợi ý kèm bằng chứng* để phân loại ở bước triage (xem `00-phan-loai.md`): agent vẫn phải xem lại từng bằng chứng trước khi kết luận, và vì không có script tất định nên báo cáo bắt buộc ghi mục "độ phủ" (đã xem những file/trang nào).

## Phạm vi quét

- Chỉ quét file code/cấu hình: HTML/HTM, JS/MJS/CJS/JSX/TS/TSX, Vue, Svelte, Astro, PHP, Python, Ruby/ERB, Liquid, Twig, JSON, TOML, YAML/YML, `.env.example`, Dart, Kotlin, Java, Swift, Objective-C, Gradle, `AndroidManifest.xml`, `Info.plist`, `Podfile`.
- Bỏ qua: thư mục thư viện và build output (`node_modules`, `.git`, `dist`, `build`, `out`, `.next`, `.nuxt`, `.svelte-kit`, `vendor`, `coverage`, `Pods`, `.dart_tool`, `.gradle`, `DerivedData`, `.expo`) và file `package-lock.json`, `*.lock`, `*.min.js`.
- Bằng chứng ghi dạng `file:dòng:đoạn khớp`, cắt mỗi đoạn tối đa 160 ký tự, khử trùng lặp. Với file JS đã minify (cả file trên một dòng), chỉ in đoạn khớp chứ không in cả dòng.
- Mỗi tín hiệu giữ tối đa 3 bằng chứng (riêng tín hiệu quyền app giữ tối đa 10).

## Nhận diện mobile app trước

Ba tín hiệu PERMISSIONS, SDK_TRACKING, ADS_SDK chỉ xét khi thấy dấu hiệu app thật, để tránh bắt nhầm thư viện web (Mixpanel, Amplitude...). Nhận diện nền tảng qua file đặc trưng:

- `pubspec.yaml` → Flutter
- `package.json` có `"react-native"` → React Native; có `"expo"` → Expo
- `AndroidManifest.xml` → Android
- `Info.plist` hoặc file `*.xcodeproj` → iOS

## Các nhóm tín hiệu

Mỗi nhóm: tìm gì, và ý nghĩa khi kết luận. Mẫu tìm gồm cả dạng đã compile của React (`jsx("form"`, `createElement("form"`) vì site React/Next chỉ lộ form trong file JS.

1. **FORM** — có thu thập dữ liệu qua form: thẻ `<form>`, điểm cuối của dịch vụ form (formspree.io, getform.io, `data-netlify=`, Google Forms), trường nhập `type="email"`, trên app là `keyboardType` email-address/phone-pad, `textContentType` emailAddress/telephoneNumber, `TextInputType.emailAddress/phone`.
2. **TRACKING** — có script/SDK theo dõi: `gtag(`, googletagmanager.com, google-analytics.com, `fbq(`, connect.facebook.net, analytics.tiktok.com, clarity.ms, hotjar, cdn.segment.com, plausible.io, umami, Mixpanel (cdn.mxpnl.com, api.mixpanel.com), Amplitude (cdn.amplitude.com, api/api2.amplitude.com).
3. **COMMERCE** — có bán hàng: add-to-cart/addToCart, đường dẫn `/checkout`, `/cart`, chữ "giỏ hàng", "thêm vào giỏ", "mua ngay", "đặt hàng", "thanh toán", cổng thanh toán vnpay, momo, zalopay, stripe, paypal, woocommerce, shopify.
4. **AUTH** — có tài khoản người dùng: đường dẫn `/login`, `/register`, `/signin`, `/signup`, sign-in, "đăng nhập", thư viện next-auth/nextauth, firebase/auth, supabase.auth, passport, @clerk, auth0.
5. **MARKETPLACE** — có người bán bên thứ ba: multi-vendor, seller/vendor dashboard, seller register/signup/onboard, "người bán", "kênh người bán", "đăng ký bán hàng".
6. **AI** — có tính năng AI/chatbot: api.openai.com, gói "openai", @anthropic-ai, api.anthropic.com, @ai-sdk, generativelanguage.googleapis (Gemini), @google/generative-ai, dialogflow, langchain, "chatbot".
7. **PERMISSIONS** (chỉ app) — quyền nhạy cảm trong AndroidManifest/Info.plist: vị trí (ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION, ACCESS_BACKGROUND_LOCATION, NSLocation...UsageDescription), danh bạ (READ_CONTACTS, NSContactsUsageDescription), camera, micro/ghi âm, SMS (READ_SMS, RECEIVE_SMS), nhật ký cuộc gọi, trạng thái điện thoại, media (READ_MEDIA_IMAGES/VIDEO, READ_EXTERNAL_STORAGE, NSPhotoLibrary...), cảm biến cơ thể, nhận diện hoạt động, sức khỏe (NSHealthShare/HealthUpdate...), nhận diện giọng nói, motion, UserTracking.
8. **SDK_TRACKING** (chỉ app) — SDK đo lường/attribution trong app: firebase_analytics, @react-native-firebase/analytics, FirebaseAnalytics, react-native-fbsdk, facebook_app_events, FBSDKCoreKit, com.facebook.android, appsflyer, adjust (react-native-adjust, com.adjust.sdk), branch (react-native-branch, io.branch), mixpanel, amplitude, @segment/analytics-react-native, AppTrackingTransparency và các gói tracking-transparency.
9. **ADS_SDK** (chỉ app) — SDK quảng cáo: google_mobile_ads, react-native-google-mobile-ads, play-services-ads, Google-Mobile-Ads-SDK, GoogleMobileAds, applovin, unity-ads/unity_ads, ironsource, admob.
10. **FOREIGN_HOST** — dấu hiệu host/dịch vụ nước ngoài: amazonaws.com, cloudfront.net, firebaseio.com, firebase.json, "firebase", firebase/firestore, vercel, netlify, wrangler, cloudflare, herokuapp, fly.io, render.com, azurewebsites. Không thấy trong code thì tìm tiếp: file cấu hình hosting ở tối đa 2 cấp thư mục (`vercel.json`, `netlify.toml`, `firebase.json`, `wrangler.toml`, `fly.toml`, `render.yaml`, `app.yaml`); ở chế độ URL thì đọc response header của trang chủ (server, via, x-vercel-id, cf-ray, x-amz-cf-id, x-nf-request-id, x-served-by, x-github-request-id, x-powered-by) lọc lấy các giá trị vercel/cloudflare/cloudfront/amazon/netlify/firebase/github/fly/render/heroku/azure/google.

## Logic TRACKING_CONSENT (tracking chạy ngay hay chờ đồng ý)

Chỉ áp khi có tín hiệu TRACKING. Chỉ đọc code nên đây là *dấu hiệu*, không thay được việc mở trình duyệt kiểm tra hành vi thật.

- **static** — có thẻ `<script src="...tracker...">` viết thẳng trong HTML (src trỏ googletagmanager.com, google-analytics.com, connect.facebook.net, analytics.tiktok.com, clarity.ms, hotjar, cdn.segment.com): script chạy ngay khi tải trang, trước khi người dùng đồng ý. Cách đọc thẻ: đọc trọn thẻ mở kể cả khi `src` và `type` nằm ở các dòng khác nhau, vẫn giữ file:dòng gốc. **Ngoại lệ:** thẻ có `type="text/plain"` không tính — đó là cách các thư viện đồng ý dùng để chặn script tới khi người dùng bấm đồng ý.
- **gated** — không có script viết thẳng, nhưng có dấu hiệu cơ chế đồng ý: thư viện/banner quản lý đồng ý (cookiebot, onetrust, cookieyes, cookie-script.com, klaro, iubenda, osano, termly, complianz, cookieconsent), Consent Mode của Google (`gtag('consent'`, `ad_storage: 'denied'`), thuộc tính `data-cookieconsent`, `data-category="analytics|marketing"`, biến/trạng thái kiểu cookie_consent, consent_given/granted/accepted, chữ "đồng ý cookie", "chấp nhận cookie". Kết luận ở mức "có dấu hiệu chỉ nạp sau khi đồng ý; cần mở trình duyệt xác nhận" (xem checklist 01 mục C).
- **unknown** — có tracking nhưng không thấy cả hai dấu hiệu trên: ghi "cần kiểm tra thủ công".
- Nếu vừa có script viết thẳng vừa có thư viện đồng ý: vẫn ghi static, kèm lưu ý một số thư viện có tính năng tự chặn script (auto-blocking) — mở trình duyệt kiểm tra trước khi kết luận.

## Tín hiệu phụ thuộc ngữ cảnh

- **ACCOUNT_DELETE** — chỉ kiểm khi đã nhận diện là app và có tín hiệu AUTH: tìm delete-account/deleteAccount/deleteUser, "xóa tài khoản", "xoá tài khoản", account-deletion. App có đăng nhập mà không thấy chức năng này thì ghi rõ để đối chiếu checklist 09 mục C.
- **MOBILE_APP** — có/không theo phần nhận diện nền tảng ở trên.

## Ánh xạ tín hiệu sang mức gợi ý

Bảng mức chuẩn nằm ở `00-phan-loai.md`; logic gợi ý từ tổ hợp tín hiệu như sau:

- Có AUTH và MARKETPLACE → gợi ý mức 3 (nền tảng/SaaS quy mô).
- Có COMMERCE → gợi ý mức 2 (bán hàng/TMĐT).
- Có một trong FORM, TRACKING, AUTH, AI, PERMISSIONS, SDK_TRACKING, ADS_SDK → gợi ý mức 1 (thu thập nhẹ). Riêng chatbot AI nhận tin nhắn tự do của người dùng và gửi tới bên thứ ba được coi là có thu thập dữ liệu.
- Không có tín hiệu nào → gợi ý mức 0 (tĩnh hoàn toàn).

Ghi kèm khi áp dụng: có AI thì thêm checklist 07 bất kể mức; là mobile app thì thêm checklist 09 (hiện ở tầng B, trong quarantine) bất kể mức; có FOREIGN_HOST và mức từ 1 trở lên và có lưu dữ liệu cá nhân thì xem checklist 01 mục D — site mức 0 không lưu dữ liệu cá nhân nên nhúng CDN/host nước ngoài không phát sinh nghĩa vụ chuyển dữ liệu.

## Chế độ quét qua URL (khi không có source code)

Thay cho việc tải trang bằng cơ chế của upstream, dùng đường lấy trang nhà đã có (trình duyệt/Hyperbrowser) theo cùng phạm vi:

- Tải trang chủ, giữ lại response header để nhận diện hosting.
- Tải tối đa 15 trang cùng tên miền được link từ trang chủ mà URL có gợi ý: chinh-sach, bao-mat, privacy, policy, dieu-khoan, terms, lien-he, contact, san-pham, product, cart, gio-hang, checkout, thanh-toan, login, dang-nhap, signin, register, dang-ky, signup. Sau redirect (HTTP→HTTPS, www...), lấy origin thật của trang chủ làm gốc; không nhận link sang tên miền khác, kể cả tên miền có cùng tiền tố.
- Tải tối đa 20 file JavaScript cùng tên miền (gồm file JS của từng trang đã tải, không chỉ trang chủ) — site React/Next/Vue thường chỉ lộ form và tracking trong file JS.
- Chỉ tải những gì ai mở trình duyệt cũng thấy, bằng các request GET tới chính website đó; không gửi dữ liệu đi đâu khác.
- Giới hạn phải ghi trong báo cáo: quét qua URL không thấy được code phía server (chatbot gọi AI qua server, nơi lưu dữ liệu), nên cần xem thêm trực tiếp trên trang, ví dụ có khung chat nào không.
