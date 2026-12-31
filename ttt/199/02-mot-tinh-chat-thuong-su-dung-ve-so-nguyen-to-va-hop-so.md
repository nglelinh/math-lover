---
layout: ttt_article
title: "Một tính chất thường sử dụng trong các bài toán về số nguyên tố và hợp số"
issue: "199"
order: 20
pages: "2–3"
section: "Giải toán thế nào?"
author: "Lê Xuân Dương (GV. THCS Lý Thường Kiệt, Yên Mỹ, Hưng Yên)"
---

*Trong khá nhiều bài toán về số nguyên tố và hợp số, có một tính chất thường được sử dụng:*

**Tính chất.** Trong $$n$$ số nguyên liên tiếp tồn tại duy nhất một số chia hết cho $$n$$.

**Chứng minh.** Xét $$n$$ số nguyên liên tiếp $$a + 1, a + 2, \dots, a + n$$.

Giả sử trong $$n$$ số trên có hai số $$a + m$$, $$a + p$$ cùng số dư khi chia cho $$n$$ với $$1 \le m < p \le n$$.

Suy ra $$(a + p) - (a + m) \vdots n \Rightarrow (p - m) \vdots n$$.

Mà $$0 < p - m < n$$.

Suy ra $$p - m = 0 \Rightarrow p = m$$ (mâu thuẫn với điều giả sử).

Do đó điều giả sử là sai.

Suy ra $$n$$ số đã cho chia cho $$n$$ ta được $$n$$ số dư khác nhau đôi một nên có số dư bằng $$0$$.

Vậy trong $$n$$ số nguyên liên tiếp tồn tại duy nhất một số chia hết cho $$n$$ (đpcm).

Từ tính chất trên suy ra tích của $$n$$ số nguyên liên tiếp luôn chia hết cho $$n$$.

*Sau đây là một số bài toán sử dụng tính chất trên để giải:*

**Bài toán 1.** Chứng minh rằng $$2^n + 1$$ và $$2^n - 1$$ không đồng thời là số nguyên tố với mọi số tự nhiên $$n$$ lớn hơn $$2$$.

**Lời giải.** Ta thấy $$2^n - 1, 2^n, 2^n + 1$$ là ba số tự nhiên liên tiếp nên trong ba số đó tồn tại một số chia hết cho $$3$$.

Vì $$2^n$$ không chia hết cho $$3$$ nên một trong hai số $$2^n + 1$$ và $$2^n - 1$$ chia hết cho $$3$$.

Do $$n > 2$$ nên $$2^n + 1$$ và $$2^n - 1$$ đều lớn hơn $$3$$ nên một trong hai số trên là hợp số (đpcm).

**Bài toán 2.** Cho $$p$$ và $$8p^2 + 1$$ là hai số nguyên tố ($$p > 3$$). Chứng minh rằng $$8p^2 - 1$$ là hợp số.

**Lời giải.** Vì $$p$$ và $$8p^2 + 1$$ là các số nguyên tố lớn hơn $$3$$ nên $$8p^2 + 1$$ và $$p$$ cùng không chia hết cho $$3$$.

Dễ thấy $$8p^2$$ không chia hết cho $$3$$.

Vì $$8p^2 - 1, 8p^2, 8p^2 + 1$$ là ba số tự nhiên liên tiếp nên luôn có một số chia hết cho $$3$$.

Do $$8p^2, 8p^2 + 1$$ không chia hết cho $$3$$ nên $$8p^2 - 1$$ chia hết cho $$3$$.

Mà $$8p^2 - 1 > 3$$ nên $$8p^2 - 1$$ là hợp số.

**Bài toán 3.** Cho $$p$$ là số nguyên tố lớn hơn $$3$$, biết $$8p + 1$$ là số nguyên tố. Chứng minh rằng $$4p + 1$$ là hợp số.

**Lời giải.** Vì $$p$$ là số nguyên tố lớn hơn $$3$$ nên $$p$$ và $$8p + 1$$ cùng không chia hết cho $$3$$.

Suy ra $$8p$$ không chia hết cho $$3$$.

Mà $$8p, 8p + 1, 8p + 2$$ là ba số tự nhiên liên tiếp nên luôn có một số chia hết cho $$3$$.

Vì $$8p, 8p + 1$$ không chia hết cho $$3$$ nên $$8p + 2$$ sẽ chia hết cho $$3$$.

Khi đó $$2(4p + 1)$$ chia hết cho $$3$$.

Suy ra $$4p + 1$$ chia hết cho $$3$$ (vì $$(2, 3) = 1$$).

Mà $$4p + 1 > 3$$ nên $$4p + 1$$ là hợp số.

**Bài toán 4.** Chứng minh rằng nếu $$n$$ và $$n^2 + 2$$ là các số nguyên tố thì $$n^3 + 2$$ cũng là số nguyên tố.

**Lời giải.** Vì $$n$$ và $$n^2 + 2$$ là các số nguyên tố cùng tính chẵn lẻ và $$n^2 + 2 > n$$ nên $$n$$ và $$n^2 + 2$$ đều là số nguyên tố lẻ.

- Nếu $$n = 3$$ thì $$n^2 + 2 = 11$$, $$n^3 + 2 = 29$$ cũng là các số nguyên tố (thỏa mãn).
- Nếu $$n > 3$$.

Do $$n$$ là số nguyên tố nên $$n$$ không chia hết cho $$3$$.

Mặt khác $$(n - 1)n(n + 1)$$ là tích của ba số nguyên liên tiếp nên luôn chia hết cho $$3$$.

Mà $$n$$ không chia hết cho $$3$$.

Suy ra $$(n - 1)(n + 1)$$ chia hết cho $$3$$.

Do đó $$n^2 - 1$$ chia hết cho $$3$$.

Suy ra $$\left[(n^2 - 1) + 3\right] \vdots 3 \Leftrightarrow n^2 + 2 \vdots 3$$.

Mà $$n^2 + 2 > 3$$ nên $$n^2 + 2$$ là hợp số (mâu thuẫn với đề bài).

Suy ra $$n > 3$$ không thỏa mãn.

Vậy $$n^3 + 2$$ là số nguyên tố.

**Bài toán 5.** Chứng minh rằng nếu $$p$$ và $$p + 2$$ là hai số nguyên tố lớn hơn $$3$$ thì tổng của chúng chia hết cho $$12$$.

**Lời giải.** Ta thấy $$p, p + 1, p + 2$$ là ba số tự nhiên liên tiếp nên luôn có một số chia hết cho $$3$$.

Mà $$p, p + 2$$ không chia hết cho $$3$$ nên $$p + 1 \vdots 3$$.

Ta lại có $$p + p + 2 = 2p + 2 = 2(p + 1) \vdots 3$$.

Mà $$p$$ là số nguyên tố lớn hơn $$3$$ nên $$p + 1$$ là số chẵn, từ đó $$2(p + 1) \vdots 4$$.

Mà $$(3; 4) = 1$$.

Vậy $$2(p + 1) \vdots 12$$ (đpcm).

**Bài toán 6.** Tìm số nguyên tố $$p$$ để các số $$p + 10$$ và $$p + 14$$ cũng là số nguyên tố.

**Lời giải.**

- Nếu $$p = 3$$ thì $$p + 10 = 13$$; $$p + 14 = 17$$ là các số nguyên tố.
- Nếu $$p > 3$$ và $$p$$ là số nguyên tố thì $$p$$ không chia hết cho $$3$$.

Ta thấy $$p, p + 1, p + 2$$ là ba số tự nhiên liên tiếp nên luôn có một số chia hết cho $$3$$.

Suy ra trong ba số $$p$$, $$p + 10 = p + 1 + 9$$, $$p + 14 = p + 2 + 12$$ luôn có một số chia hết cho $$3$$.

Suy ra trong hai số $$p + 10, p + 14$$ có một số chia hết cho $$3$$.

Do đó $$p + 10$$ hoặc $$p + 14$$ là hợp số (mâu thuẫn với đề bài).

Vậy $$p = 3$$.

## Bài tập vận dụng

**Bài 1.** Cho $$p, 8p + 1$$ là các số nguyên tố ($$p > 3$$). Chứng minh rằng $$8p - 1$$ là hợp số.

**Bài 2.** Tìm số nguyên tố $$p$$ để $$p + 2$$ và $$p + 16$$ cũng là số nguyên tố.

**Bài 3.** Cho số tự nhiên $$n$$ không chia hết cho $$3$$ và $$n > 2$$. Chứng minh rằng $$n^2 - 1$$ và $$n^2 + 1$$ không đồng thời là số nguyên tố.

**Bài 4.** Tìm số nguyên tố $$p$$ để $$p + 6, p + 8, p + 12, p + 14$$ là các số nguyên tố.
