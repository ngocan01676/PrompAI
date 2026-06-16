# Test case: Gửi 100 lệnh trên cùng 1 NE

## Mục tiêu

Xác minh hệ thống EMS xử lý được **100 lệnh liên tiếp** gửi tới **cùng một Network Element (NE)** và **tất cả đều thành công**.

## Tiền điều kiện

- Đăng nhập EMS với quyền thực thi lệnh (ví dụ: `super_admin`).
- NE đích **online**, có thể kết nối (không timeout).
- Chỉ chọn **1 NE** trong dropdown NE (ví dụ `per_Gnb0001`).
- Site Name khớp với NE (ví dụ: `5G Access - 5GA_Site_01`).

## Dữ liệu test

| Tham số | Giá trị mẫu | Ghi chú |
|---------|-------------|---------|
| Site Name | `5G Access - 5GA_Site_01` | Theo site thực tế |
| NE | `per_Gnb0001` | Cùng 1 NE cho cả 100 lệnh |
| Lệnh | `SHW CELL` | Lệnh read-only, an toàn cho stress test |
| Số lần lặp | `100` | |

## Script sử dụng

File: `scripts/tc_100_commands_same_ne.txt`

100 dòng **giống nhau**, cùng target NE:

```text
SHW CELL: ne = per_Gnb0001;
SHW CELL: ne = per_Gnb0001;
...
SHW CELL: ne = per_Gnb0001;
```

### Tạo lại script với NE khác

```bash
python3 scripts/generate_100_commands.py \
  --ne "per_Gnb0001" \
  --command "SHW CELL" \
  --count 100 \
  -o scripts/tc_100_commands_same_ne.txt
```

Đổi sang NE khác trong dải `per_Gnb0001`–`per_Gnb0100`:

```bash
python3 scripts/generate_100_commands.py \
  --ne "per_Gnb0050" \
  --command "SHW CELL" \
  --count 100 \
  -o scripts/tc_100_commands_same_ne.txt
```

## Các bước thực hiện

1. Vào **Configuration Management** → **Command**.
2. Chọn **Site Name** đúng site chứa NE.
3. **Type Command**: `ALL` (hoặc loại tương ứng).
4. **NE**: chọn **đúng 1 NE** cần test (ví dụ `per_Gnb0001`).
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
| Console | Mỗi lệnh có `RETCODE = 0`, **không** có `Response is timeout!` |

## Tiêu chí Pass / Fail

- **PASS**: Sent = 100, Response = 100, Error = 0, không timeout.
- **FAIL**: Bất kỳ lệnh nào timeout, RETCODE lỗi, hoặc Error > 0.

## ID test case

**TC-EMS-CMD-100-001** — Gửi 100 lệnh `SHW CELL` tới cùng 1 NE (`per_Gnb0001`), kỳ vọng 100/100 thành công.
