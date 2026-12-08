# Tell mobile — audit trên thành phẩm, chế độ KHÔNG-ĐIỂM

> **Credits:** Viết lại rút gọn từ `reference/tells.md` (§3, §4), `reference/ios.md`, `reference/android.md`, `reference/stacks.md` của erkamyaman/unslop-anything (MIT, © Erkam Yaman)

## Ràng buộc cứng — đọc trước khi dùng file này

- File này **không ra điểm /100 và không có cổng PASS/HOLD cho mobile.** Lý do: luật trung thực của skill là "không render được thì không có điểm", và quy trình của nhà không có hạ tầng render/chụp app native. Bất kỳ con số nào gán cho một app từ file này đều là bịa.
- **Đầu vào hợp lệ:** ảnh chụp màn hình app do người dùng cung cấp, hoặc mã nguồn app.
- **Đầu ra:** danh sách finding theo hai mức (tương đương Must fix / Worth fixing) kèm vị trí, và mục "chưa kiểm được". Không tổng hợp thành con số, không xếp dải.
- Việc mở thang điểm cho mobile (khi nhà có lượt chấm app thật trên thiết bị/mô phỏng được duyệt riêng) là quyết định riêng ở thời điểm đó — không mở trong file này.
- Phân công: file này là **audit tell trên thành phẩm**. Checklist rà soát UI app/native lúc *dựng và giao* nằm ở `ui-ux-pro-max` (`references/pro-rules.md`) — cùng quan hệ dựng/đo như ở web, không phải hai bản của một danh sách.

## 1. "Website trong điện thoại" — app mang cấu trúc web

Nhóm tell đặc trưng nhất của app sinh máy: bê nguyên cấu trúc của website vào điện thoại.

- Menu hamburger thay tab bar cho vài đích chính (dạng quy tắc: `drawer-nav`) — các đích quan trọng nhất bị giấu sau một lần chạm.
- Hero marketing, lưới tính năng, hoặc footer nằm trong app.
- Breadcrumb, bảng rộng, hoặc control phụ thuộc hover (dạng quy tắc: `hover-only`).
- Nút back và thanh điều hướng tự dựng làm mất cử chỉ quay lại của hệ (dạng quy tắc: `back-gesture`). Tab bar tự dựng thì xét trên thứ bậc, nhãn và trạng thái ấn — không phạt chỉ vì nó tự dựng.
- Modal căn giữa cho việc đáng lẽ là một sheet hoặc một màn hình đẩy (push).
- Liên kết chữ nhỏ xíu làm cách hành động chính.
- Form dài trên một màn hình, không có thứ tự ô hợp lý và không đúng kiểu nhập liệu.

## 2. Tương tác và trạng thái trên mobile

- Không có trạng thái ấn (pressed state) trên thứ chạm được.
- Chỉ có đường vui vẻ (happy path): thiếu trạng thái loading, rỗng, lỗi, offline.
- Một spinner cho mọi thứ, kể cả nội dung đã biết hình dạng (đáng lẽ là skeleton).
- Bàn phím che ô đang nhập (dạng quy tắc: `keyboard-cover`), sai kiểu bàn phím, không có nút submit trên bàn phím, không có cách gạt bàn phím đi dễ dàng.
- Nội dung lọt dưới notch, Dynamic Island, home indicator hoặc thanh hệ thống (dạng quy tắc: `safe-area-off`).
- Vuốt quay lại (iOS) hoặc predictive back (Android) bị hỏng (dạng quy tắc: `back-gesture`).
- Danh sách dài không có kéo-để-làm-mới ở nơi độ tươi của dữ liệu quan trọng.
- Mọi phần tử fade/trượt vào khi màn hình hiện (dạng quy tắc: `entrance-everywhere`), hoặc chuyển động chặn thao tác nhập.
- Chuyển động theo thói quen: `transition-all`, thẻ phóng to khi hover, chấm/huy hiệu pulse nảy vô hạn (các dạng quy tắc tương ứng ở detect-rules.md).
- Haptic (rung phản hồi) gắn vào mọi thứ, hoặc không có ở những khoảnh khắc cần xác nhận.
- Chiều cao cố định hoặc cỡ chữ cố định làm nội dung bị cắt khi người dùng phóng to chữ (dạng quy tắc: `fixed-text-size`).

## 3. Năm quy tắc native của bộ dò — dạng đặc tả

Rà bằng mắt trên ảnh chụp hoặc mã nguồn; mức ghi ở đây chỉ để xếp thứ tự xử lý trong danh sách finding, không quy thành điểm.

| id | Mẫu nhận diện | Mức tương đương |
|---|---|---|
| `back-gesture` | Cử chỉ quay lại của hệ bị tắt, bị giấu, hoặc xử lý theo cách đã lỗi thời (ví dụ `WillPopScope` trong Flutter thay vì `PopScope`; chặn Back không kèm lý do mất dữ liệu) | Must fix |
| `drawer-nav` | Menu hamburger/drawer giấu các đích chính sau một lần chạm, trên nền tảng mobile | Must fix — nhưng là mục **hỏi trước** khi sửa: 3–5 đích ngang hàng thì dùng tab; drawer chỉ giữ cho rất nhiều đích hoặc rail trên màn hình lớn |
| `hover-only` | Hành vi hover trong app chạm — không ai hover trên điện thoại | Worth fixing |
| `safe-area-off` | Vùng an toàn bị bỏ qua: nội dung/control nằm dưới notch hoặc home indicator. Bỏ qua vùng an toàn cho **nền** thì hợp lệ | Worth fixing |
| `keyboard-cover` | Màn hình có ô nhập mà không xử lý bàn phím (không KeyboardAvoidingView / automaticallyAdjustKeyboardInsets / imePadding tương đương) | Worth fixing |

Hai quy tắc nữa của bộ dò áp cho mobile, đã có đặc tả ở `references/detect-rules.md`: `template-theme` (màu seed mẫu của project — Flutter `Colors.deepPurple`, Android `Purple40` — còn nguyên làm theme) và `fixed-text-size` (cỡ chữ cháy cứng không theo cỡ chữ hệ thống). Riêng `unvirtualized-list` (danh sách dài không ảo hoá): trên mobile cũng chỉ ghi vào "chưa kiểm được" — hiệu năng phải đo thật trên thiết bị mới kết luận được.

## 4. Tell riêng theo stack

**React Native / Expo**

- `TouchableOpacity` khắp nơi với hiệu ứng mờ mặc định và không có trạng thái ấn nào khác; nên là `Pressable` với style ấn thật.
- `Alert.alert` dùng cho mọi lỗi, thành công và xác nhận.
- Một `SafeAreaView` duy nhất ở gốc làm header/tab bar bị đệm đôi hoặc lọt dưới notch.
- Tab bar/stack bằng JS dựng lại bản native và mất cảm giác native.
- Tàn dư mẫu Expo: tint mặc định, `ParallaxScrollView` và `HelloWave` của màn hình khởi tạo, `ThemedText` mà phía sau không có thang chữ thật.

**Flutter**

- Widget Material trên iOS ở nơi có constructor `.adaptive` hoặc tương đương Cupertino.
- `Colors.deepPurple` vẫn là màu seed từ `flutter create` (dạng quy tắc: `template-theme`).
- `WillPopScope` — đã lỗi thời và làm hỏng predictive back; dùng `PopScope`.
- `TextScaler` cố định hoặc kẹp thang chữ để né tràn, thay vì sửa bố cục.

**Ionic / Capacitor**

- Ép `mode="md"` trên iOS hoặc `mode="ios"` trên Android mà không có lý do thương hiệu.
- CSS kiểu desktop: trạng thái hover, max-width rộng, lưới nhiều cột trên điện thoại.
- Thiếu `viewport-fit=cover` và safe-area insets, làm header nằm dưới notch.

**Compose / SwiftUI**

- Màn hình preview đầy dữ liệu bịa được giao thành trạng thái rỗng thật.
- Một `Card` hoặc nền `RoundedRectangle` bo góc trên mọi hàng thay vì một danh sách.

## 5. Kỳ vọng nền tảng — mốc để phán xét

**iOS / iPadOS.** Câu hỏi cho mọi màn hình: người dùng iPhone mười năm có tin nó không, hay khựng lại ở một control "suýt đúng"?

- Tab bar cho 2–5 mục cấp cao nhất; tab là *nơi chốn*, không bao giờ là hành động. Không hamburger cho các đích chính.
- Navigation stack để đi sâu; tiêu đề lớn ở màn hình cấp cao, thu nhỏ khi cuộn; sheet cho việc ngắn khép kín, full-screen cover chỉ cho luồng nhập vai.
- Vuốt từ cạnh để quay lại luôn hoạt động; nút back tự dựng không được đánh đổi cử chỉ này.
- Control hệ thống trước control tự dựng: `Toggle`, `Picker`, segmented control, `Stepper`, `Menu`, context menu, swipe actions. Icon bằng SF Symbols ở đúng weight/scale của style chữ; không trộn bộ icon web vào.
- Chữ theo Dynamic Type (text styles `.largeTitle`–`.caption2`); font tuỳ chỉnh phải scale theo (`relativeTo:`, `UIFontMetrics`). Màu ngữ nghĩa (`label`, `secondaryLabel`, `systemBackground`, `separator`, tint) — hex thô vỡ ở dark mode và tăng tương phản. Một tint duy nhất cho phần tử tương tác.
- Vật liệu hệ thống sau bars và sheets; bề mặt nội dung giữ opaque.
- Reduce Motion thay trượt/parallax bằng crossfade. Haptics qua `.sensoryFeedback`/`UIFeedbackGenerator` cho xác nhận và đổi lựa chọn, không phải mọi lần chạm.
- Nội dung cài đặt (settings) thuộc về `List` nhóm inset, không phải chồng thẻ.

**Android.** Câu hỏi tương tự: người dùng Android lâu năm có tin nó không, hay vấp phải một app iPhone mặc trang phục Material?

- Navigation bar cho 3–5 đích chính trên điện thoại; navigation rail hoặc drawer cố định trên cửa sổ rộng. Không kéo giãn bố cục điện thoại qua tablet.
- System Back luôn hoạt động, predictive back cho xem trước nơi sẽ đến. Chỉ chặn Back để canh mất dữ liệu thật, bằng `OnBackPressedCallback`/`BackHandler`, không dùng `onBackPressed`.
- Edge-to-edge kèm window insets (status bar, navigation bar, cutout, IME — `WindowInsets.safeDrawing`, `Modifier.imePadding()`). Top app bar cho ngữ cảnh màn hình. Một FAB duy nhất khi màn hình có đúng một hành động chính rõ ràng.
- Component Material 3: nút filled/tonal/outlined/text, chips, switches, snackbars, bottom sheets; dialog chỉ cho quyết định buộc phải ngắt. Snackbar cho phản hồi thoáng qua, kèm hành động khi undo có nghĩa.
- Icon bằng Material Symbols, một style xuyên suốt. Không switch, action sheet hay chevron quay lại kiểu iOS trên Android.
- Thang chữ Material, cỡ theo `sp` để theo cỡ chữ người dùng. Vai trò màu (`primary`, `onPrimary`, `surface`, `surfaceContainer`, `outline`, `error`), không hex thô trong component. Dynamic color khi hợp thương hiệu, kèm scheme tĩnh dự phòng. Dark theme được thiết kế, không phải đảo ngược.
- Nếu `Color.kt` còn giữ `Purple40`/`Purple80` của mẫu project, app chưa có quyết định màu nào (dạng quy tắc: `template-theme`).
- Chuyển động Material (container transform, shared axis, fade through); tôn trọng "Remove animations". Haptics qua `HapticFeedbackConstants`/`LocalHapticFeedback` cho xác nhận và nhấn giữ.

**Đa nền tảng (cross-platform):** mỗi nền tảng đích vẫn được hưởng kỳ vọng của chính nó — dùng chung thương hiệu, không dùng chung mọi control. Bảng building block theo stack (điều hướng, danh sách/làm mới, sheet, điểm hoàn thiện) ở bản gốc `stacks.md` phía quarantine; khi audit một stack cụ thể, đối chiếu trực tiếp với kỳ vọng iOS/Android ở trên cho các nền tảng app phát hành tới.

## 6. Cách kiểm khi không có bản render

- Ảnh chụp do người dùng cung cấp: kiểm trên đúng ảnh đó, và ghi vào "chưa kiểm được" mọi thứ ảnh không cho thấy (trạng thái khác, cỡ chữ lớn nhất, dark mode nếu không có ảnh).
- Kiểm ở **cỡ chữ lớn nhất** của hệ khi có điều kiện (ảnh hoặc thiết bị): nội dung có bị cắt, chồng, mất control không — đây là đường xác minh của `fixed-text-size`.
- Một điện thoại nhỏ (cỡ SE) là mốc bắt buộc nếu có ảnh/thiết bị; iPad/tablet hoặc foldable nếu app hỗ trợ.
- Trình mô phỏng/emulator đủ cho bố cục; cử chỉ, haptics và hiệu năng cần thiết bị thật. Báo cáo phải nói rõ đã kiểm trên cái gì.
- Không có ảnh, không có mã: không có finding — nói thẳng là chưa kiểm được, như luật trung thực của skill chính.
