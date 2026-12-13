---
layout: ttt_article
title: "Toán học với mã số, mã vạch — Mã vạch EAN 8 (Kì 7)"
slug: "16-toan-quanh-ta-ma-vach-ean-8"
section: "Toán quanh ta"
author: "TS. Nguyễn Đăng Quang"
issue: 117
month: 11
year: 2012
magazine_pages: "20–21"
lang: vi
permalink: /ttt/117/16-toan-quanh-ta-ma-vach-ean-8/
---

Giới thiệu cấu trúc và cách tính số kiểm tra của **mã vạch EAN 8** (dành cho các sản phẩm kích thước nhỏ):

- **Cấu trúc:** 2 hoặc 3 số đầu là mã quốc gia (`893` là Việt Nam), 5 hoặc 4 số tiếp theo là mã sản phẩm được quản lí độc lập trong CSDL của GS1, số cuối cùng là số kiểm tra.
- **Tính số kiểm tra:** Lấy các chữ số ở vị trí lẻ nhân với `3`, vị trí chẵn nhân với `1`, cộng lại rồi lấy `10` trừ đi số dư khi chia tổng cho `10` (ví dụ `4234567` cho tổng `69`, số kiểm tra là `1` -> `42345671`).
