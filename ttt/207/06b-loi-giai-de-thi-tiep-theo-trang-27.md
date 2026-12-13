---
layout: ttt_article
title: "Lời giải đề thi (Tiếp theo trang 27)"
issue: "207"
order: 65
pages: "6"
section: "Lời giải đề thi"
author: ""
---

*(Tiếp theo trang 27)*

**Bài 5.** Giả sử sau $$k$$ bước, mỗi hộp đều có $$n$$ viên bi. Khi đó, tổng số bi trong tất cả các hộp là $$15n$$.

Gọi $$2^{m_i}$$ là số viên bi nhiều nhất được bỏ vào một hộp nào đó ở bước thứ $$i$$ ($$1 \le i \le k$$).

Gọi $$m$$ là số lớn nhất trong các số $$m_1, m_2, \dots, m_k$$. Khi đó, ở mỗi bước, số viên bi được bỏ vào tất cả các hộp không vượt quá $$2^m + 2^{m-1} + \dots + 2^1 + 2^0 = 2^{m+1} - 1$$.

Suy ra, sau $$k$$ bước, số viên bi trong tất cả các hộp không vượt quá $$k(2^{m+1} - 1)$$.

Do đó $$15n \le k(2^{m+1} - 1) < k \cdot 2^{m+1}$$.

Mặt khác, vì $$n$$ là tổng số viên bi trong mỗi hộp nên $$n \ge 2^m$$.

Suy ra $$15 \cdot 2^m \le 15n < k \cdot 2^{m+1}$$ hay $$k > 7{,}5$$.

Vì $$k$$ là số nguyên dương nên $$k \ge 8$$. Do đó, cần không ít hơn 8 bước để số bi trong tất cả các hộp đều bằng nhau.

Mặt khác ta có thể thực hiện 8 bước bỏ bi vào các hộp như sau:

- **Bước 1:** $$1,\ 2,\ 2^2,\ 2^3,\ 2^4,\ 2^5,\ 2^6,\ 2^7,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0$$.
- **Bước 2:** $$1,\ 2,\ 2^2,\ 2^3,\ 2^4,\ 2^5,\ 2^6,\ 0,\ 2^7,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0$$. Khi đó số bi trong mỗi hộp lần lượt là $$2,\ 2^2,\ 2^3,\ 2^4,\ 2^5,\ 2^6,\ 2^7,\ 2^7,\ 2^7,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0$$.
- **Bước 3:** $$2,\ 2^2,\ 2^3,\ 2^4,\ 2^5,\ 2^6,\ 0,\ 0,\ 0,\ 2^7,\ 0,\ 0,\ 0,\ 0,\ 0$$. Khi đó số bi trong mỗi hộp lần lượt là $$2^2,\ 2^3,\ 2^4,\ 2^5,\ 2^6,\ 2^7,\ 2^7,\ 2^7,\ 2^7,\ 2^7,\ 0,\ 0,\ 0,\ 0,\ 0$$.
- $$\dots$$
- **Bước 8:** $$2^6,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 0,\ 2^7$$. Khi đó số bi trong mỗi hộp lần lượt là $$2^7,\ 2^7,\ 2^7,\ 2^7,\ 2^7,\ 2^7,\ 2^7,\ 2^7,\ 2^7,\ 2^7,\ 2^7,\ 2^7,\ 2^7,\ 2^7,\ 2^7$$.

Vậy $$k_{\min} = 8$$.
