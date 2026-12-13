---
layout: ttt_article
title: "Một số dạng toán về số nguyên tố"
issue: "147-148"
order: 520
pages: "52–53"
section: "Dành cho học sinh lớp 6 & 7"
author: "Lưu Lý Tưởng (GV. THCS Văn Lang, TP. Việt Trì, Phú Thọ)"
---

*Các bài tập về số nguyên tố, hợp số rất phong phú và đa dạng. Trong bài viết này chúng tôi sẽ giới thiệu một số dạng toán điển hình về số nguyên tố, hợp số.*

## Dạng 1. Sử dụng các tính chất của phép chia số nguyên

- i) Trong $$n$$ số nguyên liên tiếp có một và chỉ một số chia hết cho $$n$$.
- ii) Mọi số nguyên tố lớn hơn $$2$$ đều có dạng $$4n \pm 1$$.
- iii) Mọi số nguyên tố lớn hơn $$3$$ đều có dạng $$6n \pm 1$$.

**Bài toán 1.** Cho $$p$$ là số nguyên tố và một trong các số $$8p + 1$$ và $$8p - 1$$ cũng là số nguyên tố, hỏi số thứ ba là số nguyên tố hay hợp số?

**Lời giải.**

- Với $$p = 3$$ ta có $$8p + 1 = 25$$ là hợp số, còn $$8p - 1 = 23$$ là số nguyên tố.
- Với $$p \ne 3$$ ta có $$8p - 1, 8p, 8p + 1$$ là $$3$$ số nguyên liên tiếp nên có một số chia hết cho $$3$$. Do $$p$$ là nguyên tố khác $$3$$ nên $$(8p, 3) = 1$$, do đó $$8p - 1$$ hoặc $$8p + 1$$ chia hết cho $$3$$ và lớn hơn $$3$$. Vậy số thứ ba là hợp số.

**Bài toán 2.** Hai số $$2^n - 1$$ và $$2^n + 1$$ ($$n \in \mathbb{N}, n > 2$$) có thể đồng thời là số nguyên tố được không? Tại sao?

**Lời giải.** Trong $$3$$ số nguyên liên tiếp $$2^n - 1, 2^n$$ và $$2^n + 1$$ có một số chia hết cho $$3$$, mà $$2^n$$ không chia hết cho $$3$$.

Do đó $$2^n - 1$$ hoặc $$2^n + 1$$ chia hết cho $$3$$ và lớn hơn $$3$$. Vậy $$2^n - 1$$ và $$2^n + 1$$ không đồng thời là số nguyên tố.

**Bài toán 3.** Chứng minh rằng nếu $$p$$ và $$p + 2$$ là hai số nguyên tố lớn hơn $$3$$ thì tổng của chúng chia hết cho $$12$$.

**Lời giải.** Ta có: $$p + (p + 2) = 2(p + 1)$$.

Vì $$p$$ là số nguyên tố lớn hơn $$3$$ nên $$p$$ là số nguyên tố lẻ, suy ra $$p + 1 \;\vdots\; 2 \Rightarrow 2(p + 1) \;\vdots\; 4$$. (1)

Vì $$p, p + 1$$ và $$p + 2$$ là $$3$$ số nguyên liên tiếp nên có một số chia hết cho $$3$$.

Mà $$p$$ và $$p + 2$$ không chia hết cho $$3$$ nên $$p + 1 \;\vdots\; 3 \Rightarrow 2(p + 1) \;\vdots\; 3$$. (2)

Từ (1) và (2) suy ra $$2(p + 1) \;\vdots\; 12$$ (vì $$(3, 4) = 1$$).

**Bài toán 4.** Tìm các số tự nhiên $$k$$ để dãy số $$k + 1, k + 2, k + 3, \dots, k + 10$$ chứa nhiều số nguyên tố nhất.

**Lời giải.**

- Với $$k = 0$$ ta có dãy số $$1, 2, 3, \dots, 10$$ chứa $$4$$ số nguyên tố là $$2, 3, 5$$ và $$7$$.
- Với $$k = 1$$ ta có dãy số $$2, 3, 4, \dots, 11$$ chứa $$5$$ số nguyên tố là $$2, 3, 5, 7$$ và $$11$$.
- Với $$k = 2$$ ta có dãy số $$3, 4, 5, \dots, 12$$ chứa $$4$$ số nguyên tố là $$3, 5, 7$$ và $$11$$.
- Với $$k \ge 3$$ thì dãy số $$k + 1, k + 2, k + 3, \dots, k + 10$$ chứa $$5$$ số lẻ liên tiếp lớn hơn $$3$$, trong đó có một số chia hết cho $$3$$. Mà $$5$$ số chẵn trong dãy số trên là hợp số. Vậy trong dãy số trên có ít hơn $$5$$ số nguyên tố.

Vậy $$k = 1$$ thì dãy số $$k + 1, k + 2, k + 3, \dots, k + 10$$ chứa nhiều số nguyên tố nhất.

**Bài toán 5.** Tìm tất cả các số nguyên tố $$p$$ để $$2^p + p^2$$ là số nguyên tố.

**Lời giải.**

- Với $$p = 2$$ ta có $$2^p + p^2 = 2^2 + 2^2 = 4$$ không là số nguyên tố.
- Với $$p = 3$$ ta có $$2^p + p^2 = 2^3 + 3^2 = 17$$ là số nguyên tố.
- Với $$p > 3$$ ta có $$2^p + p^2 = (p^2 - 1) + (2^p + 1)$$. Vì $$p > 3$$ nên $$p$$ không chia hết cho $$3$$ và $$p$$ là số lẻ. Do đó $$p^2 - 1 \;\vdots\; 3$$ và $$2^p + 1 \;\vdots\; 3 \Rightarrow 2^p + p^2 \;\vdots\; 3$$ và $$2^p + p^2 > 3$$. Do đó $$2^p + p^2$$ là hợp số.

Vậy $$p = 3$$.

## Dạng 2. Áp dụng định lí Fermat

**Định lí Fermat.** Cho $$p$$ là số nguyên tố và $$a$$ là số nguyên sao cho $$(a, p) = 1$$ thì $$a^{p - 1} \equiv 1 \pmod{p}$$.

**Bài toán 6.** Tìm số nguyên tố $$p$$ sao cho $$2^p + 1$$ chia hết cho $$p$$.

**Lời giải.** Giả sử $$p$$ là số nguyên tố thỏa mãn $$2^p + 1 \;\vdots\; p$$.

Theo định lí Fermat ta có $$2^p \equiv 2 \pmod{p}$$.

Suy ra $$2^p - 2 \;\vdots\; p$$.

Do đó $$3 = (2^p + 1) - (2^p - 2) \;\vdots\; p$$, suy ra $$p = 3$$.

Với $$p = 3$$ ta có $$2^p + 1 = 9 \;\vdots\; 3$$ (thỏa mãn).

**Bài toán 7.** Tìm bảy số nguyên tố sao cho tích của các số đó bằng tổng các lũy thừa bậc sáu của bảy số đó.

**Lời giải.** Gọi bảy số nguyên tố đó là $$p_1, p_2, p_3, \dots, p_7$$.

Ta có

$$p_1 p_2 p_3 p_4 p_5 p_6 p_7 = p_1^6 + p_2^6 + p_3^6 + p_4^6 + p_5^6 + p_6^6 + p_7^6. \qquad (*)$$

Giả sử trong bảy số nguyên tố trên có $$k$$ số khác $$7$$ với $$0 \le k \le 7$$.

- Nếu $$k = 0$$, tức là cả bảy số trên đều bằng $$7$$. Ta có $$7 \cdot 7 \cdot 7 \cdot 7 \cdot 7 \cdot 7 \cdot 7 = 7^6 + 7^6 + 7^6 + 7^6 + 7^6 + 7^6 + 7^6$$ thỏa mãn $$(*)$$.
- Nếu $$k = 7$$, tức là cả bảy số trên đều là số nguyên tố khác $$7$$ thì vế trái của $$(*)$$ không chia hết cho $$7$$, còn vế phải của $$(*)$$ chia hết cho $$7$$ (theo định lí Fermat): vô lí.
- Nếu $$0 < k < 7$$ thì vế trái của $$(*)$$ chia hết cho $$7$$ còn vế phải không chia hết cho $$7$$: vô lí.

Vậy bảy số nguyên tố cần tìm đều bằng $$7$$.

## Bài tập

**Bài 1.** Tìm số nguyên tố $$p$$ sao cho $$p + 10$$ và $$p + 14$$ đều là số nguyên tố.

**Bài 2.** a) Tìm $$3$$ số lẻ liên tiếp đều là các số nguyên tố.
b) Tìm số nguyên tố $$p$$ sao cho $$p$$ vừa là tổng vừa là hiệu của hai số nguyên tố.

**Bài 3.** Ta gọi $$p, q$$ là hai số nguyên tố liên tiếp, nếu giữa $$p$$ và $$q$$ không có số nguyên tố nào khác. Tìm $$3$$ số nguyên tố liên tiếp $$p, q, r$$ sao cho $$p^2 + q^2 + r^2$$ cũng là số nguyên tố.

**Bài 4.** Tìm $$3$$ số nguyên tố $$p, q, r$$ sao cho $$p^q + q^p = r$$.

**Bài 5.** Tìm tất cả các bộ ba số nguyên tố $$a, b, c$$ sao cho $$abc < ab + bc + ca$$.

**Bài 6.** Cho $$p$$ là số nguyên tố lớn hơn $$2$$. Chứng minh rằng có vô số số tự nhiên $$n$$ thỏa mãn $$n \cdot 2^n - 1$$ chia hết cho $$p$$.

**Bài 7.** Cho $$p$$ là số nguyên tố, chứng minh rằng số $$2^p - 1$$ chỉ có ước nguyên tố có dạng $$2pk + 1$$.

**Bài 8.** Giả sử $$p$$ là số nguyên tố lẻ và $$m = \dfrac{9^p - 1}{8}$$. Chứng minh rằng $$m$$ là hợp số lẻ không chia hết cho $$3$$ và $$3^{m - 1} \equiv 1 \pmod{m}$$.

*(Kì sau đăng tiếp)*
