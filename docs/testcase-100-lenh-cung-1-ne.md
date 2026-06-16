# Test case: Gửi 100 lệnh tới 100 NE (per_Gnb0001–per_Gnb0100)

## Mục tiêu

Xác minh hệ thống EMS xử lý được **100 lệnh** gửi tới **100 Network Element** (`per_Gnb0001` → `per_Gnb0100`) và **tất cả đều thành công**.

## Tiền điều kiện

- Đăng nhập EMS với quyền thực thi lệnh (ví dụ: `super_admin`).
- Các NE `per_Gnb0001` … `per_Gnb0100` tồn tại, **online**, có thể kết nối.
- Chọn đủ **100 NE** tương ứng trên UI (hoặc chọn toàn bộ site nếu chỉ có 100 NE).
- Site Name khớp với NE (ví dụ: `5G Access - 5GA_Site_01`).

## Dữ liệu test

| Tham số | Giá trị | Ghi chú |
|---------|---------|---------|
| Site Name | `5G Access - 5GA_Site_01` | Theo site thực tế |
| NE list | `per_Gnb0001` … `per_Gnb0100` | 4 chữ số, zero-pad |
| Lệnh | `SHW CELL` | Lệnh read-only, an toàn cho stress test |
| Số lệnh | `100` | Mỗi dòng 1 NE khác nhau |

## Script sử dụng

File: `scripts/tc_100_commands_same_ne.txt`

Mỗi dòng theo format template:

```text
SHW CELL: ne = per_Gnb0001;
SHW CELL: ne = per_Gnb0002;
...
SHW CELL: ne = per_Gnb0100;
```

### Tạo lại script

```bash
python3 scripts/generate_100_commands.py \
  --ne-prefix per_Gnb \
  --start 1 \
  --end 100 \
  --pad 4 \
  --command "SHW CELL" \
  -o scripts/tc_100_commands_same_ne.txt
```

Chế độ 1 NE lặp 100 lần (test case cũ):

```bash
python3 scripts/generate_100_commands.py \
  --ne "per_Gnb0001" \
  --command "SHW CELL" \
  --count 100 \
  -o scripts/tc_100_commands_one_ne.txt
```

## Các bước thực hiện

1. Vào **Configuration Management** → **Command**.
2. Chọn **Site Name** đúng site chứa NE.
3. **Type Command**: `ALL` (hoặc loại tương ứng).
4. **NE**: chọn **100 NE** `per_Gnb0001` … `per_Gnb0100`.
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

**TC-EMS-CMD-100-002** — Gửi 100 lệnh `SHW CELL` tới 100 NE (`per_Gnb0001`–`per_Gnb0100`), kỳ vọng 100/100 thành công.
