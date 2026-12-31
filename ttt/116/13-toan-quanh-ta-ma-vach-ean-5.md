---
layout: ttt_article
title: "Toán học với mã số, mã vạch — Mã vạch EAN 5 (Kì 6)"
slug: "13-toan-quanh-ta-ma-vach-ean-5"
section: "Toán quanh ta"
author: "TS. Nguyễn Đăng Quang"
issue: 116
month: 10
year: 2012
magazine_pages: "20–21"
lang: vi
permalink: /ttt/116/13-toan-quanh-ta-ma-vach-ean-5/
---

Giải thích cách mã hóa **mã vạch EAN 5** (gồm 5 chữ số, thường dùng làm mã phụ ghi giá sách cạnh mã ISBN):

- **Bảng mã L và G:** Mỗi chữ số `0–9` được mã hóa bằng dãy 7 bit (`0` là vạch trắng, `1` là vạch đen).
- **Tính số kiểm tra (Số KT):** Nhân các chữ số vị trí lẻ (1, 3, 5) với `3` và vị trí chẵn (2, 4) với `9`, cộng lại rồi chia `10` lấy dư (ví dụ `11111` cho tổng `27`, số KT là `7`, tương ứng cấu trúc `LGLGL`).
- **Quy ước tiền tệ (NACS Trade):** Chữ số đầu `5` biểu thị USD (ví dụ `54495` là `44,95 USD`), `6` là CAD, `4` là NZD, `3` là AUD, `0` & `1` là GBP.
