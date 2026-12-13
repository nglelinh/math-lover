---
layout: ttt_article
title: "Mã số sách Quốc tế (ISBN) và mã số tạp chí Quốc tế (ISSN)"
slug: "13-toan-quanh-ta-ma-so-issn"
section: "Toán quanh ta"
author: "TS. Nguyễn Đăng Quang"
issue: 109
month: 3
year: 2012
magazine_pages: "20–21"
lang: vi
permalink: /ttt/109/13-toan-quanh-ta-ma-so-issn/
---

Bài viết giải thích ý nghĩa toán học đằng sau các dãy mã số xuất bản phẩm quốc tế, đặc biệt là mã **ISSN** gồm 8 chữ số (ví dụ mã của Toán Tuổi Thơ 2 là `1859-2740`):

- Bảy chữ số đầu $$d_1 d_2 d_3 d_4 d_5 d_6 d_7$$ là mã định danh của tạp chí.
- Chữ số thứ tám $$d_8$$ là **chữ số kiểm tra** (có thể nhận giá trị từ `0` đến `9`, hoặc `X` nếu bằng `10`), được tính theo phép đồng dư modulo 11 với bộ trọng số giảm dần từ `8` đến `2`:

$$\sum_{i=1}^{7} (9 - i) d_i + d_8 \equiv 0 \pmod{11}.$$

- Với `ISSN 1859-2740`: $$8(1) + 7(8) + 6(5) + 5(9) + 4(2) + 3(7) + 2(4) = 8 + 56 + 30 + 45 + 8 + 21 + 8 = 176$$. Vì $$176 = 11 \times 16$$ chia hết cho $$11$$, chữ số kiểm tra là $$0$$.
