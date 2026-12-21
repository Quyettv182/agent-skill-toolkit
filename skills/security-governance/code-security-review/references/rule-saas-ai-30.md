## Rule 30 — AUTH-SESSION-LIFECYCLE · Trần: HIGH · CWE-613, CWE-294, CWE-308, CWE-672 · OWASP A07:2021, API2:2023

> Chi tiết thực thi của rule 30: kiểm chứng từng bước, mẫu tìm kiếm, ví dụ flag/không flag, hướng sửa. Ý định, mức nghiêm trọng, khi nào không tạo finding, đối chiếu và thuật ngữ nằm ở `rule-saas-ai.md` — đọc file đó trước để quyết định rule/mức. Mẫu tìm kiếm chỉ là gợi ý tìm ứng viên, không chạy nguyên văn, không phải bằng chứng. Đọc kèm `phuong-phap.md` (L1–L4, kỷ luật finding).

### Cách kiểm chứng (theo thứ tự)

1. **Luồng đăng nhập**: mỗi bước phát token gì, bước sau kiểm gì. Token trung gian có `aud` / loại riêng, `jti` dùng một lần không? Thử: gửi nó vào API thường, gửi lại lần hai.
2. **Middleware xác thực**: sau khi verify chữ ký có tra DB (phiên còn sống, tài khoản hoạt động) không? Vai lấy từ claim hay DB?
3. **Sự kiện phải thu hồi**: đăng xuất, reset mật khẩu, khoá, cho nghỉ, gỡ tích hợp. Mỗi sự kiện có xoá phiên, refresh token, API key, kết nối app không?
4. **Quyền được duyệt riêng**: khoá của bảng quyền là gì (`client_id` + user hay id của lần kết nối)? Kết nối lại có tạo dòng mới chưa duyệt không?
5. **Cột chụp**: grep `approver_id`, `assignee_id`. Liệt kê mọi thao tác đổi **nguồn** của nó (đổi trưởng nhóm, cho nghỉ, đổi phòng cha). Thao tác nào không tính lại?
6. **Thao tác nhạy**: handler có đòi mật khẩu hiện tại / mã 2FA / mốc xác thực gần đây không?
7. Finding theo mẫu: "Sau khi \<sự kiện\>, \<ai\> vẫn cầm \<gì\>, dùng để \<làm gì\>".

### Mẫu tìm kiếm (gợi ý)

```
# Token trung gian, phát token
(mfa|2fa|pre_?auth|challenge|pending|temp)_?[Tt]oken|login_?ticket
jwt\.(sign|encode|NewWithClaims)|create_access_token|jti|token_type

# Middleware và thu hồi
(jwt\.verify|ParseWithClaims|jwt\.decode)      # sau đó có tra DB không?
claims\.(Role|role|IsAdmin|scope)|payload\.role
logout|revoke|invalidate|token_version|denylist|sessions?\.(delete|destroy)
(deactivate|suspend|offboard|remove_?member|lock_?user|(reset|change)_?[Pp]assword)   # có huỷ phiên / token?

# Quyền theo ứng dụng, cột chụp, thao tác nhạy
client_id|integration_id|grant|elevated|reactivate|reinstate
approver_id|assignee_id|reviewer_id|manager_id
(disable|remove)_?(2fa|mfa|totp)|change_?email|create_?api_?key|reauth|confirm_?password
```

### Ví dụ

**Flag:**

```go
// Bước 1 phát token cùng khoá ký, cùng claim với access token; không jti, không aud → HIGH
func (s *Auth) PasswordStep(u User) string {
    return sign(jwt.MapClaims{"sub": u.ID, "exp": time.Now().Add(10 * time.Minute).Unix()}, s.key)
}
// Middleware API chỉ verify chữ ký + exp → token bước 1 gọi được mọi API, bỏ qua 2FA
```

```typescript
// Cho nghỉ: chỉ đổi cờ. Middleware tin claim, access token hạn 7 ngày → HIGH
async function offboard(userId: string) { await db.user.update({ where: { id: userId }, data: { active: false } }); }
export const auth = (req, _res, next) => { req.user = jwt.verify(bearer(req), KEY); next(); };
```

```php
// Reset mật khẩu không huỷ phiên / token khác → HIGH
$user->password = Hash::make($request->password);
$user->save();
```

```python
# Người duyệt chụp lúc gửi; đổi trưởng nhóm không cập nhật → người cũ vẫn duyệt → HIGH
def approve(request, req_id):
    r = LeaveRequest.objects.get(id=req_id)
    if r.approver_id != request.user.id: raise PermissionDenied
```

**Không flag:**

```go
// Mỗi request dựng lại người gọi từ DB
sess, err := s.sessions.GetActive(ctx, claims.SessionID)   // phiên bị xoá khi đăng xuất / cho nghỉ
member, err := s.members.GetActive(ctx, sess.UserID, sess.OrgID)   // vai lấy từ DB
```

"JWT hạn 30 ngày" trong app không có chức năng khoá tài khoản, không nêu được ai cầm token → hardening note, không finding.

### Hướng sửa

Chỉ đề xuất, không tự áp (nhóm quyền: sửa máy dễ khoá nhầm người dùng thật).

1. Token trung gian: `aud` / loại riêng, khoá ký dẫn xuất riêng, `jti` dùng một lần (ghi DB), hạn vài phút; API thường từ chối loại này.
2. Mỗi request dựng lại người gọi từ DB (phiên còn sống, tài khoản hoạt động, còn là thành viên); vai từ DB, không từ claim.
3. Một hàm "thu hồi mọi thứ của người này" (phiên, refresh token, API key, kết nối app, lời mời đã gửi), gọi ở mọi sự kiện: đăng xuất tất cả, reset mật khẩu, khoá, cho nghỉ.
4. Quyền được duyệt riêng khoá theo lần cấp phép (dòng kết nối); kết nối mới phải duyệt lại. Mở lại tài khoản = vào mới về quyền.
5. Cột chụp người xử lý: mọi thao tác đổi nguồn gọi chung hàm "tính lại + chuyển + báo" trong cùng transaction; hoặc kiểm quyền duyệt theo cơ cấu lúc duyệt.
6. Thao tác nhạy đòi mật khẩu hiện tại hoặc 2FA trong N phút gần nhất.
7. Scope kiểm trước mọi nhánh; mỗi lệnh khai mức đọc / ghi.
