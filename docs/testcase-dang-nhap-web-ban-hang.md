# Luồng Testcase Đăng Nhập — Web Bán Hàng

## 1. Mục đích

Tài liệu mô tả các testcase kiểm thử chức năng **Đăng nhập** trên website bán hàng, bao gồm luồng chính, các trường hợp lỗi, bảo mật và trải nghiệm người dùng.

## 2. Phạm vi

| Hạng mục | Mô tả |
|----------|-------|
| **Chức năng** | Đăng nhập bằng email/số điện thoại + mật khẩu |
| **Nền tảng** | Web (Chrome, Firefox, Safari, Edge) |
| **Vai trò** | Khách hàng (Customer) |
| **Ngoài phạm vi** | Đăng nhập Admin, OAuth bên thứ ba (nếu chưa triển khai) |

## 3. Giao diện trang đăng nhập

<img src="images/login-page-mockup.png" alt="Giao diện trang đăng nhập web bán hàng" width="600" />

**Các thành phần chính:**

- Ô nhập **Email / Số điện thoại**
- Ô nhập **Mật khẩu** (có nút hiện/ẩn)
- Checkbox **Ghi nhớ đăng nhập**
- Nút **Đăng nhập**
- Liên kết **Quên mật khẩu?**
- Liên kết **Đăng ký tài khoản mới**

## 4. Sơ đồ luồng đăng nhập

<img src="images/login-flow-diagram.png" alt="Sơ đồ luồng đăng nhập" width="700" />

```mermaid
flowchart TD
    A[Bắt đầu] --> B[Mở trang Đăng nhập]
    B --> C[Nhập Email/SĐT và Mật khẩu]
    C --> D{Validate phía client}
    D -->|Lỗi định dạng| E[Hiển thị lỗi tại field]
    E --> C
    D -->|Hợp lệ| F[Gửi request API]
    F --> G{Server xác thực}
    G -->|Thành công| H[Lưu session/token]
    H --> I[Chuyển hướng Trang chủ / Giỏ hàng]
    G -->|Sai thông tin| J[Hiển thị thông báo lỗi]
    G -->|Tài khoản khóa| K[Hiển thị thông báo khóa]
    J --> C
    K --> L[Kết thúc]
    I --> M[Kết thúc — Đăng nhập thành công]
```

## 5. Danh sách Testcase

### 5.1. Nhóm TC-01: Luồng chính (Happy Path)

| ID | Tên testcase | Tiền điều kiện | Các bước thực hiện | Dữ liệu test | Kết quả mong đợi |
|----|--------------|----------------|---------------------|--------------|------------------|
| TC-01-01 | Đăng nhập thành công bằng email | Tài khoản đã kích hoạt, chưa đăng nhập | 1. Truy cập `/login`<br>2. Nhập email hợp lệ<br>3. Nhập mật khẩu đúng<br>4. Bấm **Đăng nhập** | Email: `user@example.com`<br>Password: `Abc@123456` | Chuyển về trang chủ; hiển thị tên người dùng trên header; session được tạo |
| TC-01-02 | Đăng nhập thành công bằng SĐT | Tài khoản đã kích hoạt | 1. Truy cập `/login`<br>2. Nhập SĐT hợp lệ<br>3. Nhập mật khẩu đúng<br>4. Bấm **Đăng nhập** | SĐT: `0912345678`<br>Password: `Abc@123456` | Đăng nhập thành công, redirect đúng |
| TC-01-03 | Đăng nhập và quay lại trang trước | Đang ở trang Giỏ hàng, chưa đăng nhập | 1. Bấm **Thanh toán** → redirect `/login?redirect=/cart`<br>2. Đăng nhập thành công | Email + password hợp lệ | Sau đăng nhập, quay về `/cart` (không về trang chủ) |
| TC-01-04 | Ghi nhớ đăng nhập | Trình duyệt cho phép cookie | 1. Tick **Ghi nhớ đăng nhập**<br>2. Đăng nhập thành công<br>3. Đóng trình duyệt, mở lại | Email + password hợp lệ | Vẫn đăng nhập sau khi mở lại trình duyệt (trong thời hạn token) |

### 5.2. Nhóm TC-02: Validation phía Client

| ID | Tên testcase | Các bước thực hiện | Dữ liệu test | Kết quả mong đợi |
|----|--------------|---------------------|--------------|------------------|
| TC-02-01 | Email trống | Bỏ trống email, nhập password, bấm Đăng nhập | Email: *(trống)*<br>Password: `Abc@123456` | Hiển thị: *"Vui lòng nhập email hoặc số điện thoại"*; không gọi API |
| TC-02-02 | Mật khẩu trống | Nhập email, bỏ trống password, bấm Đăng nhập | Email: `user@example.com`<br>Password: *(trống)* | Hiển thị: *"Vui lòng nhập mật khẩu"* |
| TC-02-03 | Cả hai trường trống | Bấm Đăng nhập khi chưa nhập gì | Cả hai trống | Hiển thị lỗi tại cả hai field |
| TC-02-04 | Email sai định dạng | Nhập email không hợp lệ | Email: `user@`<br>Password: `Abc@123456` | Hiển thị: *"Email không hợp lệ"* |
| TC-02-05 | SĐT sai định dạng | Nhập SĐT không đúng 10 số | SĐT: `123`<br>Password: `Abc@123456` | Hiển thị: *"Số điện thoại không hợp lệ"* |
| TC-02-06 | Mật khẩu quá ngắn | Nhập mật khẩu < 6 ký tự | Password: `123` | Hiển thị lỗi độ dài mật khẩu (nếu validate client) |

### 5.3. Nhóm TC-03: Xác thực phía Server

<img src="images/login-error-states.png" alt="Các trạng thái lỗi khi đăng nhập" width="700" />

| ID | Tên testcase | Tiền điều kiện | Các bước thực hiện | Dữ liệu test | Kết quả mong đợi |
|----|--------------|----------------|---------------------|--------------|------------------|
| TC-03-01 | Sai mật khẩu | Tài khoản tồn tại | Nhập email đúng, mật khẩu sai, bấm Đăng nhập | Email đúng<br>Password: `WrongPass1!` | Thông báo: *"Email hoặc mật khẩu không đúng"*; **không** tiết lộ field nào sai |
| TC-03-02 | Email chưa đăng ký | — | Nhập email chưa tồn tại trong hệ thống | Email: `notexist@example.com` | Cùng thông báo chung (bảo mật), không phân biệt email tồn tại hay không |
| TC-03-03 | Tài khoản chưa kích hoạt | Đăng ký nhưng chưa verify email | Đăng nhập với tài khoản chưa kích hoạt | Tài khoản pending | Thông báo: *"Vui lòng xác thực email trước khi đăng nhập"* + link gửi lại email |
| TC-03-04 | Tài khoản bị khóa | Admin đã khóa tài khoản | Đăng nhập với tài khoản bị khóa | Tài khoản locked | Thông báo: *"Tài khoản đã bị khóa. Liên hệ hỗ trợ."* |
| TC-03-05 | Vượt số lần đăng nhập sai | Đã sai mật khẩu 4 lần | Sai mật khẩu lần thứ 5 | — | Khóa tạm thời 15 phút hoặc yêu cầu CAPTCHA |

### 5.4. Nhóm TC-04: UI/UX

| ID | Tên testcase | Các bước thực hiện | Kết quả mong đợi |
|----|--------------|---------------------|------------------|
| TC-04-01 | Hiện/ẩn mật khẩu | Bấm icon mắt trên ô mật khẩu | Chuyển đổi giữa `type="password"` và `type="text"` |
| TC-04-02 | Loading khi submit | Bấm Đăng nhập với dữ liệu hợp lệ | Nút hiển thị spinner/disabled; không cho submit lần 2 |
| TC-04-03 | Enter để submit | Nhập xong, nhấn phím Enter | Form được submit như bấm nút |
| TC-04-04 | Responsive mobile | Mở trang trên viewport 375px | Form hiển thị đầy đủ, không bị cắt, nút đủ lớn để bấm |
| TC-04-05 | Tab navigation | Dùng phím Tab di chuyển giữa các field | Thứ tự focus đúng: Email → Password → Checkbox → Button |

### 5.5. Nhóm TC-05: Liên kết & Điều hướng

| ID | Tên testcase | Các bước thực hiện | Kết quả mong đợi |
|----|--------------|---------------------|------------------|
| TC-05-01 | Quên mật khẩu | Bấm **Quên mật khẩu?** | Chuyển đến `/forgot-password` |
| TC-05-02 | Đăng ký mới | Bấm **Đăng ký** | Chuyển đến `/register` |
| TC-05-03 | Đã đăng nhập truy cập `/login` | Đăng nhập trước, sau đó vào `/login` | Redirect về trang chủ hoặc dashboard |
| TC-05-04 | Logo về trang chủ | Bấm logo trên header | Chuyển về `/` |

### 5.6. Nhóm TC-06: Bảo mật

| ID | Tên testcase | Các bước thực hiện | Kết quả mong đợi |
|----|--------------|---------------------|------------------|
| TC-06-01 | Mật khẩu không hiển thị dạng plain text | Quan sát ô mật khẩu khi nhập | Ký tự được che (••••) |
| TC-06-02 | Không lưu password trong URL | Đăng nhập thành công | URL không chứa tham số password |
| TC-06-03 | HTTPS bắt buộc | Truy cập `http://` | Redirect sang `https://` |
| TC-06-04 | Session timeout | Đăng nhập, không hoạt động > 30 phút | Tự động đăng xuất, redirect `/login` |
| TC-06-05 | Đăng xuất xóa session | Đăng xuất | Token/session bị vô hiệu; không truy cập được trang bảo vệ |

## 6. Ma trận ưu tiên

| Mức | Testcase | Lý do |
|-----|----------|-------|
| **P0 — Bắt buộc** | TC-01-01, TC-02-01~03, TC-03-01, TC-03-02 | Luồng cốt lõi, ảnh hưởng trực tiếp doanh thu |
| **P1 — Quan trọng** | TC-01-03, TC-03-04, TC-03-05, TC-06-* | Bảo mật và trải nghiệm mua hàng |
| **P2 — Nên có** | TC-04-*, TC-05-*, TC-01-04 | Cải thiện UX, không chặn luồng chính |

## 7. Dữ liệu test mẫu

```
# Tài khoản hợp lệ
email_valid     = user@example.com
phone_valid     = 0912345678
password_valid  = Abc@123456

# Tài khoản đặc biệt
account_locked      = locked@example.com
account_unverified  = pending@example.com
account_not_exist   = notexist@example.com

# Mật khẩu sai
password_wrong  = WrongPass1!
```

## 8. Checklist trước khi release

- [ ] TC-01-01 pass trên Chrome, Firefox, Safari
- [ ] Không tiết lộ thông tin nhạy cảm trong thông báo lỗi
- [ ] Rate limiting hoạt động sau N lần sai
- [ ] Redirect sau login đúng với query `?redirect=`
- [ ] Cookie `HttpOnly`, `Secure` được set đúng
- [ ] Không có lỗi console khi submit form
