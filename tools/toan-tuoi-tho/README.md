# Tải Tạp chí Toán Tuổi Thơ 2

Script `download.py` tải toàn bộ các số **Toán Tuổi Thơ 2** được liệt kê trên trang
<https://sites.google.com/site/letrungkienmath/tap-chi-toan-tuoi-tho-2>.
Mỗi số trên trang là một link Google Drive. Script quét trang (kể cả trang con cùng nhánh nếu có)
rồi tải từng file về máy.

## Cài đặt

```bash
pip install requests beautifulsoup4   # bắt buộc
pip install gdown                     # tuỳ chọn, chỉ cần nếu trang có link thư mục Drive
```

## Cách dùng (chạy từ thư mục gốc repo math-lover)

```bash
# Xem trước danh sách sẽ tải
python3 tools/toan-tuoi-tho/download.py --dry-run

# Tải thử 3 số đầu
python3 tools/toan-tuoi-tho/download.py --limit 3

# Tải tất cả (mặc định lưu vào tools/toan-tuoi-tho/downloads/)
python3 tools/toan-tuoi-tho/download.py

# Lưu vào thư mục khác
python3 tools/toan-tuoi-tho/download.py --out ~/Downloads/ToanTuoiTho2
```

Tuỳ chọn khác: `--delay 3` (giây nghỉ giữa các file), `--retries 4`, `--url <trang khác>`.

## Ghi chú

- Tên file: `TTT2_<năm>_so<số>.pdf` (vd. `TTT2_2015_so147-148.pdf`); số nào trên trang không ghi năm thì là `TTT2_so<số>.pdf`.
- Chạy lại được: file đã có thì bỏ qua, nên nếu bị ngắt giữa chừng chỉ cần chạy lại lệnh.
- Script kiểm tra file tải về đúng là PDF/ZIP/RAR, không lưu trang lỗi HTML.
- Cuối cùng in tổng kết số file tải thành công, bỏ qua, và lỗi (kèm link để kiểm tra tay).
- Thư mục `downloads/` đã nằm trong `.gitignore`: **không commit PDF vào repo**.
