#!/usr/bin/env python3
"""
Tiền xử lý 1 file PDF scan Toán Tuổi Thơ (TTT):
- Tách từng trang thành PNG sạch (cắt bỏ dải watermark URL ở mép trên nếu có)
- Cắt sẵn cột trái / cột phải vào tools/ttt/work/<số>/ (đã được gitignore).
- Hỗ trợ cả PDF ảnh nhúng (pypdf) và fallback sang pdftoppm nếu trang không có ảnh nhúng đơn.

Cách dùng:
  python3 tools/ttt/preprocess.py /tmp/ttt_downloads/TTT2_2015_so146.pdf --issue 146
"""
import argparse
import subprocess
from pathlib import Path
from PIL import Image
import pypdf


def main():
    parser = argparse.ArgumentParser(description="Tách trang & cột từ file PDF scan Toán Tuổi Thơ")
    parser.add_argument("pdf_path", type=Path, help="Đường dẫn tới file PDF cục bộ")
    parser.add_argument("--issue", required=True, help="Số báo (vd: 146 hoặc 147-148)")
    parser.add_argument("--top-crop", type=int, default=26, help="Số pixel cắt mép trên để bỏ watermark")
    parser.add_argument("--out-dir", type=Path, default=None, help="Thư mục xuất (mặc định tools/ttt/work/<số>)")
    args = parser.parse_args()

    out_dir = args.out_dir or (Path(__file__).parent / "work" / str(args.issue))
    pages_dir = out_dir / "pages"
    cols_dir = out_dir / "columns"
    pages_dir.mkdir(parents=True, exist_ok=True)
    cols_dir.mkdir(parents=True, exist_ok=True)

    reader = pypdf.PdfReader(str(args.pdf_path))
    n_pages = len(reader.pages)
    print(f"PDF có {n_pages} trang. Xuất vào {out_dir}...")

    fallback_needed = []
    for i, page in enumerate(reader.pages, 1):
        imgs = list(page.images)
        if len(imgs) == 1:
            im = imgs[0].image.convert("RGB")
            w, h = im.size
            crop_y = min(args.top_crop, h // 10) if args.top_crop > 0 else 0
            clean = im.crop((0, crop_y, w, h))
            clean.save(pages_dir / f"p{i:02d}.png")
            cw, ch = clean.size
            clean.crop((0, 0, cw // 2 + 25, ch)).save(cols_dir / f"p{i:02d}_L.png")
            clean.crop((cw // 2 - 25, 0, cw, ch)).save(cols_dir / f"p{i:02d}_R.png")
        else:
            fallback_needed.append(i)

    if fallback_needed:
        print(f"  {len(fallback_needed)} trang cần render bằng pdftoppm...")
        tmp_prefix = out_dir / "_ppm"
        for i in fallback_needed:
            subprocess.run(
                ["pdftoppm", "-png", "-r", "180", "-f", str(i), "-l", str(i), str(args.pdf_path), str(tmp_prefix)],
                check=True,
            )
            matches = sorted(out_dir.glob("_ppm-*.png"))
            if matches:
                im = Image.open(matches[0]).convert("RGB")
                w, h = im.size
                crop_y = min(args.top_crop, h // 10) if args.top_crop > 0 else 0
                clean = im.crop((0, crop_y, w, h))
                clean.save(pages_dir / f"p{i:02d}.png")
                cw, ch = clean.size
                clean.crop((0, 0, cw // 2 + 25, ch)).save(cols_dir / f"p{i:02d}_L.png")
                clean.crop((cw // 2 - 25, 0, cw, ch)).save(cols_dir / f"p{i:02d}_R.png")
                for m in matches:
                    m.unlink()

    print("Hoàn tất tách trang và cột.")


if __name__ == "__main__":
    main()
