# Test case: Gửi 100 lệnh trên cùng 1 NE

## Mục tiêu

Xác minh hệ thống EMS xử lý được **100 lệnh liên tiếp** gửi tới **cùng một Network Element (NE)** và **tất cả đều thành công**.

## Tiền điều kiện

- Đăng nhập EMS với quyền thực thi lệnh (ví dụ: `super_admin`).
- NE đích **online**, có thể kết nối (không timeout).
- Chỉ chọn **1 NE** trong dropdown NE (không chọn bulk 750 NE).
- Site Name khớp với NE (ví dụ: `5G Access - 5GA_Site_01`).

## Dữ liệu test

| Tham số | Giá trị mẫu | Ghi chú |
|---------|-------------|---------|
| Site Name | `5G Access - 5GA_Site_01` | Theo site thực tế |
| NE | `172.16.31.212` hoặc `per_Gnb0173` | Thay bằng NE thật của bạn |
| Lệnh | `SHW CELL` | Lệnh read-only, an toàn cho stress test |
| Số lần lặp | `100` | |

## Script sử dụng

File: `scripts/tc_100_commands_same_ne.txt`

Mỗi dòng theo format template:

```text
SHW CELL: ne = 172.16.31.212;
```

Tổng cộng **100 dòng** giống nhau, cùng target NE.

### Tạo lại script với NE khác

```bash
python3 scripts/generate_100_commands.py \
  --ne "per_Gnb0173" \
  --command "SHW CELL" \
  --count 100 \
  -o scripts/tc_100_commands_same_ne.txt
```

Ví dụ lệnh khác:

```bash
python3 scripts/generate_100_commands.py \
  --ne "gHI02207" \
  --command "SHW BININFO" \
  --extra "CardType= CU" \
  --count 100 \
  -o scripts/tc_100_bininfo_same_ne.txt
```

## Các bước thực hiện

1. Vào **Configuration Management** → **Command**.
2. Chọn **Site Name** đúng site chứa NE.
3. **Type Command**: `ALL` (hoặc loại tương ứng).
4. **NE**: chọn **đúng 1 NE** cần test (ví dụ `per_Gnb0173`).
5. Bấm **Script** → import/paste nội dung `tc_100_commands_same_ne.txt`.
6. (Tuỳ chọn) Tick **Output to file** nếu cần lưu log.
7. Chạy script và chờ **Status: Executed done**.

## Kết quả mong đợi (Expected)

| Chỉ số | Expected |
|--------|----------|
| Invalid | `0` |
| Sent | `100 / 100` |
| Response | `100 / 100` |
| Error | `0 / 100` |
| Status | `Executed done` |
| Console | Mỗi lệnh có `RETCODE = 0` (hoặc thông báo thành công tương đương), **không** có `Response is timeout!` |

## Tiêu chí Pass / Fail

- **PASS**: Sent = 100, Response = 100, Error = 0, không timeout.
- **FAIL**: Bất kỳ lệnh nào timeout, RETCODE lỗi, hoặc Error > 0.

## Lưu ý khi debug (từ log mẫu timeout)

Ảnh log lỗi cho thấy khi chọn **750 NE** và gửi `SHW CELL:;` (không chỉ định `ne`), tất cả đều timeout. Để test case này đúng:

1. **Chỉ chọn 1 NE** trên UI trước khi chạy script.
2. Script phải có `ne = <target>` trên **mỗi dòng** (theo template).
3. Dùng lệnh read-only (`SHW CELL`) trước khi test lệnh tác động (`RST SW`).
4. Nếu vẫn timeout: kiểm tra kết nối NE, firewall, agent EMS tới NE.

## ID test case

**TC-EMS-CMD-100-001** — Gửi 100 lệnh `SHW CELL` tới cùng 1 NE, kỳ vọng 100/100 thành công.
