#!/usr/bin/env python3
"""Tải toàn bộ Tạp chí Toán Tuổi Thơ 2 được liệt kê trên Google Sites của thầy Lê Trung Kiên.

Trang nguồn: https://sites.google.com/site/letrungkienmath/tap-chi-toan-tuoi-tho-2
Mỗi số là một link Google Drive dạng /file/d/<id>/view (một số link cũ có thêm resourcekey).
Script quét trang (và các trang con cùng nhánh nếu có), rồi tải từng file về thư mục output.

Ví dụ:
    python3 tools/toan-tuoi-tho/download.py --dry-run
    python3 tools/toan-tuoi-tho/download.py --limit 3
    python3 tools/toan-tuoi-tho/download.py --out ~/Downloads/TTT2
"""
from __future__ import annotations

import argparse
import html
import re
import sys
import time
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import parse_qs, urljoin, urlparse

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:  # pragma: no cover
    sys.exit("Thiếu thư viện. Cài: pip install requests beautifulsoup4 (tuỳ chọn: gdown)")

SOURCE_URL = "https://sites.google.com/site/letrungkienmath/tap-chi-toan-tuoi-tho-2"
DEFAULT_OUT = Path(__file__).resolve().parent / "downloads"
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")

# Chữ ký file hợp lệ (PDF, ZIP, RAR, 7z, DjVu)
MAGIC = {b"%PDF": ".pdf", b"PK\x03\x04": ".zip", b"Rar!": ".rar",
         b"7z\xbc\xaf": ".7z", b"AT&T": ".djvu"}


@dataclass
class Issue:
    title: str
    file_id: str | None
    folder_id: str | None
    resourcekey: str | None
    url: str
    issue: str | None = None
    year: str | None = None

    @property
    def stem(self) -> str:
        if self.issue:
            s = f"TTT2_so{self.issue}"
            if self.year:
                s = f"TTT2_{self.year}_so{self.issue}"
            return s
        return "TTT2_" + slug(self.title)[:80] + "_" + (self.file_id or self.folder_id or "x")[:8]


def slug(text: str) -> str:
    t = unicodedata.normalize("NFD", text).replace("đ", "d").replace("Đ", "D")
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^A-Za-z0-9]+", "_", t).strip("_")


def parse_title(title: str) -> tuple[str | None, str | None]:
    """'... số 147+148 tháng 5+6 năm 2015' -> ('147-148', '2015')."""
    t = title.replace("\xa0", " ")
    m = re.search(r"số\s*([\d\s]+(?:\s*(?:\+|&|và|-)\s*[\d\s]+)*)", t, re.I)
    issue = None
    if m:
        part = re.split(r"tháng|năm", m.group(1), flags=re.I)[0]
        nums = [re.sub(r"\s+", "", n) for n in re.split(r"\+|&|và|-", part)]
        nums = [n for n in nums if n.isdigit()]
        if nums:
            issue = "-".join(nums)
    y = re.search(r"năm\s*(\d{4})\b", t, re.I)
    return issue, (y.group(1) if y else None)


def drive_ids(href: str) -> tuple[str | None, str | None, str | None]:
    href = html.unescape(href)
    # Google Sites đôi khi bọc link qua google.com/url?q=...
    p = urlparse(href)
    if p.netloc.endswith("google.com") and p.path == "/url":
        q = parse_qs(p.query).get("q")
        if q:
            href = q[0]
            p = urlparse(href)
    if "drive.google.com" not in p.netloc and "docs.google.com" not in p.netloc:
        return None, None, None
    qs = parse_qs(p.query)
    rk = (qs.get("resourcekey") or [None])[0]
    m = re.search(r"/file/d/([\w-]+)", p.path)
    if m:
        return m.group(1), None, rk
    m = re.search(r"/folders/([\w-]+)", p.path)
    if m:
        return None, m.group(1), rk
    if "id" in qs:
        if "folder" in p.path or "embeddedfolderview" in p.path:
            return None, qs["id"][0], rk
        return qs["id"][0], None, rk
    return None, None, None


def get(session: requests.Session, url: str, retries: int, **kw) -> requests.Response:
    last = None
    for i in range(retries):
        try:
            r = session.get(url, timeout=60, **kw)
            if r.status_code in (429, 500, 502, 503, 504):
                raise requests.HTTPError(f"HTTP {r.status_code}")
            return r
        except requests.RequestException as e:
            last = e
            wait = 3 * (2 ** i)
            print(f"    thử lại sau {wait}s ({e})")
            time.sleep(wait)
    raise RuntimeError(f"Không tải được {url}: {last}")


def scrape(session: requests.Session, start: str, retries: int, delay: float) -> list[Issue]:
    seen_pages, queue, issues, seen_ids = set(), [start], [], set()
    base_path = urlparse(start).path.rstrip("/")
    while queue:
        page = queue.pop(0)
        if page in seen_pages:
            continue
        seen_pages.add(page)
        print(f"Quét trang: {page}")
        soup = BeautifulSoup(get(session, page, retries).text, "html.parser")
        for a in soup.find_all("a", href=True):
            href = a["href"]
            fid, did, rk = drive_ids(href)
            if fid or did:
                key = fid or did
                if key in seen_ids:
                    continue
                seen_ids.add(key)
                title = re.sub(r"\s+", " ", a.get_text("", strip=True).replace("\xa0", " ")) or key
                issue, year = parse_title(title)
                issues.append(Issue(title, fid, did, rk, html.unescape(href), issue, year))
                continue
            # Trang con cùng nhánh (vd. .../tap-chi-toan-tuoi-tho-2/nam-2020)
            full = urljoin(page, href).split("#")[0]
            if urlparse(full).path.startswith(base_path + "/") and full not in seen_pages:
                queue.append(full)
        # Thư mục Drive nhúng (iframe embeddedfolderview)
        for fr in soup.find_all("iframe", src=True):
            fid, did, rk = drive_ids(fr["src"])
            if did and did not in seen_ids:
                seen_ids.add(did)
                issues.append(Issue(f"folder {did}", None, did, rk, fr["src"]))
        if queue:
            time.sleep(delay)
    return issues


def sniff_ext(path: Path) -> str | None:
    with open(path, "rb") as f:
        head = f.read(8)
    for magic, ext in MAGIC.items():
        if head.startswith(magic):
            return ext
    return None


def download_file(session, it: Issue, out: Path, retries: int) -> Path:
    params = {"id": it.file_id, "export": "download", "confirm": "t"}
    if it.resourcekey:
        params["resourcekey"] = it.resourcekey
    headers = {}
    if it.resourcekey:
        headers["X-Goog-Drive-Resource-Keys"] = f"{it.file_id}/{it.resourcekey}"
    url = "https://drive.usercontent.google.com/download"
    r = get(session, url, retries, params=params, headers=headers, stream=True)
    ctype = r.headers.get("Content-Type", "")
    if r.status_code != 200 or "text/html" in ctype:
        # Trang cảnh báo virus / cần quyền: thử lấy form xác nhận
        text = r.text
        m = re.search(r'name="uuid" value="([^"]+)"', text)
        if m:
            params["uuid"] = m.group(1)
            r = get(session, url, retries, params=params, headers=headers, stream=True)
            ctype = r.headers.get("Content-Type", "")
        if r.status_code != 200 or "text/html" in ctype:
            raise RuntimeError(f"Drive trả về HTML/HTTP {r.status_code} (có thể cần quyền truy cập)")
    orig = None
    cd = r.headers.get("Content-Disposition", "")
    m = re.search(r"filename\*=UTF-8''([^;]+)", cd) or re.search(r'filename="([^"]+)"', cd)
    if m:
        from urllib.parse import unquote
        orig = unquote(m.group(1))
    tmp = out / (it.stem + ".part")
    with open(tmp, "wb") as f:
        for chunk in r.iter_content(1 << 16):
            f.write(chunk)
    ext = sniff_ext(tmp) or (Path(orig).suffix.lower() if orig else None)
    if not ext:
        tmp.unlink(missing_ok=True)
        raise RuntimeError("File tải về không phải PDF/ZIP/RAR hợp lệ")
    dest = out / (it.stem + ext)
    tmp.rename(dest)
    return dest


def download_folder(it: Issue, out: Path) -> Path:
    try:
        import gdown
    except ImportError:
        raise RuntimeError("Link là thư mục Drive, cần cài gdown: pip install gdown")
    dest = out / it.stem
    dest.mkdir(parents=True, exist_ok=True)
    url = f"https://drive.google.com/drive/folders/{it.folder_id}"
    if it.resourcekey:
        url += f"?resourcekey={it.resourcekey}"
    res = gdown.download_folder(url, output=str(dest), quiet=False, remaining_ok=True, resume=True)
    if not res:
        raise RuntimeError("gdown không tải được thư mục")
    return dest


def existing(out: Path, it: Issue) -> Path | None:
    for p in out.glob(it.stem + ".*"):
        if p.suffix != ".part" and p.stat().st_size > 0:
            return p
    d = out / it.stem
    if it.folder_id and d.is_dir() and any(d.iterdir()):
        return d
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description="Tải Tạp chí Toán Tuổi Thơ 2 từ Google Sites/Drive")
    ap.add_argument("--url", default=SOURCE_URL, help="Trang nguồn (mặc định: trang của thầy Lê Trung Kiên)")
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT, help=f"Thư mục lưu (mặc định: {DEFAULT_OUT})")
    ap.add_argument("--dry-run", action="store_true", help="Chỉ liệt kê, không tải")
    ap.add_argument("--limit", type=int, default=0, help="Chỉ tải N số đầu tiên (0 = tất cả)")
    ap.add_argument("--delay", type=float, default=3.0, help="Số giây nghỉ giữa các lần tải (mặc định 3)")
    ap.add_argument("--retries", type=int, default=4, help="Số lần thử lại khi lỗi mạng")
    args = ap.parse_args()

    s = requests.Session()
    s.headers["User-Agent"] = UA
    issues = scrape(s, args.url, args.retries, args.delay)
    print(f"\nTìm thấy {len(issues)} link "
          f"({sum(1 for i in issues if i.file_id)} file, {sum(1 for i in issues if i.folder_id)} thư mục)\n")
    if args.limit:
        issues = issues[: args.limit]

    args.out.mkdir(parents=True, exist_ok=True)
    ok, skipped, failed = 0, 0, []
    for n, it in enumerate(issues, 1):
        label = f"[{n}/{len(issues)}] {it.stem}  ←  {it.title}"
        if args.dry_run:
            print(label + f"\n        {it.url}")
            continue
        have = existing(args.out, it)
        if have:
            print(label + f"  (đã có: {have.name}, bỏ qua)")
            skipped += 1
            continue
        print(label)
        try:
            dest = download_folder(it, args.out) if it.folder_id else download_file(s, it, args.out, args.retries)
            size = dest.stat().st_size if dest.is_file() else 0
            print(f"    OK → {dest.name} ({size/1e6:.1f} MB)")
            ok += 1
        except Exception as e:  # noqa: BLE001
            print(f"    LỖI: {e}")
            failed.append((it, str(e)))
        time.sleep(args.delay)

    if args.dry_run:
        print(f"\n(dry-run) Sẽ tải {len(issues)} mục vào {args.out}")
        return 0
    print(f"\nTổng kết: {ok} tải mới, {skipped} đã có sẵn, {len(failed)} lỗi. Thư mục: {args.out}")
    for it, err in failed:
        print(f"  - {it.title}: {err}\n    {it.url}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
