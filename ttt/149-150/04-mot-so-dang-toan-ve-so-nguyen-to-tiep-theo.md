---
layout: ttt_article
title: "Một số dạng toán về số nguyên tố (Tiếp theo kì trước)"
issue: "149-150"
order: 40
pages: "4–5"
section: "Dành cho học sinh lớp 6 & 7"
author: "Lưu Lý Tưởng (GV. THCS Văn Lang, TP. Việt Trì, Phú Thọ)"
---

## Dạng 3. Phương pháp phân tích

**Chú ý.** Nếu $$a > b > 0$$ và $$ab$$ là số nguyên tố thì $$b = 1$$ và $$a$$ là số nguyên tố.

**Bài toán 8.** Tìm $$n \in \mathbb{N}$$ thỏa mãn $$n^4 + 4$$ là số nguyên tố.

**Lời giải.** Ta có

$$
n^4 + 4 = (n^4 + 4n^2 + 4) - 4n^2 = (n^2 + 2)^2 - (2n)^2 = (n^2 + 2 - 2n)(n^2 + 2 + 2n).
$$

Vì $$n^2 + 2 + 2n > n^2 + 2 - 2n = (n - 1)^2 + 1 > 0$$ nên $$n^4 + 4$$ là số nguyên tố thì $$n^2 + 2 - 2n = 1 \Leftrightarrow n = 1$$.

Thử lại với $$n = 1$$ thì $$n^4 + 4 = 5$$ là số nguyên tố.

Vậy $$n = 1$$.

**Bài toán 9.** Tìm các số nguyên tố $$p$$ để $$13p + 1$$ là lập phương của một số tự nhiên.

**Lời giải.**

- Giả sử $$13p + 1 = n^3$$ ($$n \in \mathbb{N}$$). Vì $$p \ge 2$$ nên $$n \ge 3$$.

Ta có $$13p = n^3 - 1 = (n - 1)(n^2 + n + 1)$$.

Do $$13$$ và $$p$$ là các số nguyên tố và $$n^2 + n + 1 > n - 1 > 1$$ nên $$n - 1 = 13$$ hoặc $$n - 1 = p$$.

- Với $$n - 1 = 13$$ thì $$n = 14$$. Khi đó $$13p = n^3 - 1 = 2743$$ nên $$p = 211$$ là số nguyên tố.
- Với $$n - 1 = p$$ thì $$n^2 + n + 1 = 13$$ nên $$n = 3$$. Khi đó $$p = 2$$ là số nguyên tố.

Vậy $$p \in \{2;\ 211\}$$.

**Bài toán 10.** Tìm tất cả các số có hai chữ số $$\overline{ab}$$ sao cho $$\frac{ab}{\lvert a - b \rvert}$$ là số nguyên tố.

**Lời giải.** Vì $$a, b$$ có vai trò như nhau nên có thể giả sử $$a > b$$.

Giả sử $$\frac{ab}{\lvert a - b \rvert} = \frac{ab}{a - b} = p$$ (với $$p$$ là số nguyên tố). (1)

Suy ra $$ab \vdots p$$, từ đó $$a \vdots p$$ hoặc $$b \vdots p$$.

Do đó $$p \in \{2;\ 3;\ 5;\ 7\}$$.

Từ (1) ta có

$$
ab = ap - bp \Leftrightarrow (a + p)(p - b) = p^2 \Leftrightarrow \begin{cases} a + p = p^2 \\ p - b = 1 \end{cases} \Leftrightarrow \begin{cases} a = p^2 - p \\ b = p - 1. \end{cases}
$$

- Với $$p = 2$$ ta có $$\overline{ab} = 21$$ hoặc $$\overline{ab} = 12$$.
- Với $$p = 3$$ ta có $$\overline{ab} = 62$$ hoặc $$\overline{ab} = 26$$.
- Với $$p = 5$$ và $$p = 7$$ thì $$a > 9$$ (loại).

Vậy các số $$\overline{ab}$$ cần tìm là $$12,\ 21,\ 26,\ 62$$.

**Bài toán 11.** Cho các số $$p = b^c + a$$, $$q = a^b + c$$, $$r = c^a + b$$ là các số nguyên tố ($$a, b, c \in \mathbb{N}^*$$). Chứng minh rằng trong ba số $$p, q, r$$ có ít nhất hai số bằng nhau.

**Lời giải.** Trong ba số $$a, b, c$$ có ít nhất hai số cùng tính chẵn lẻ.

Giả sử $$a, b$$ cùng chẵn hoặc cùng lẻ, khi đó $$p = b^c + a$$ là số nguyên tố chẵn nên $$p = 2$$.

Suy ra $$a = b = 1$$; $$q = c + 1$$ và $$r = c + 1$$ nên $$q = r$$.

**Bài toán 12.** Tìm 3 số nguyên tố biết rằng một trong ba số đó bằng hiệu các lập phương của hai số kia.

**Lời giải.** Gọi ba số nguyên tố cần tìm là $$a, b, c$$.

Giả sử $$c = a^3 - b^3 = (a - b)(a^2 + ab + b^2)$$.

Vì $$c$$ là số nguyên tố và $$a^2 + ab + b^2 > a - b > 0$$ nên $$a - b = 1$$, do đó $$a, b$$ khác tính chẵn lẻ.

Suy ra $$a = 3, b = 2$$, từ đó $$c = 27 - 8 = 19$$.

Vậy ba số nguyên tố phải tìm là $$2, 3$$ và $$19$$.

**Bài toán 13.** Tìm một số có ba chữ số, biết rằng nếu tăng chữ số hàng trăm lên $$n$$ đơn vị, giảm các chữ số hàng chục và hàng đơn vị đi $$n$$ đơn vị thì sẽ được một số có ba chữ số gấp $$n$$ lần số ban đầu. Tìm số đó và $$n$$.

**Lời giải.** Gọi số cần tìm là $$\overline{abc}$$ ($$a, b, c$$ là các chữ số, $$a \ne 0$$).

Ta có $$\overline{(a + n)(b - n)(c - n)} = n \cdot \overline{abc}$$

$$
\begin{aligned}
&\Rightarrow 100(a + n) + 10(b - n) + (c - n) = n(100a + 10b + c) \\
&\Rightarrow 100a + 100n + 10b - 10n + c - n = 100an + 10bn + cn \\
&\Rightarrow 100(n - 1)a + 10(n - 1)b + c(n - 1) = 89n \\
&\Rightarrow (n - 1)(100a + 10b + c) = 89n.
\end{aligned}
$$

Suy ra $$89n \vdots n - 1$$, mà $$(89, n - 1) = 1$$ nên $$n \vdots n - 1$$.

Do đó $$n = 2$$.

Suy ra $$\overline{abc} = 178$$.

Vậy số cần tìm là $$178$$.

## Dạng 4. Các bài toán chứng minh hai số nguyên tố cùng nhau

Vận dụng tính chất: Hai số nguyên tố cùng nhau là hai số có ước chung lớn nhất bằng 1. Nói cách khác chúng chỉ có ước chung duy nhất bằng 1.

**Bài toán 14.** Chứng minh rằng

a) Hai số tự nhiên liên tiếp (khác 0) là hai số nguyên tố cùng nhau.

b) Hai số nguyên lẻ liên tiếp là hai số nguyên tố cùng nhau.

c) $$2n + 1$$ và $$3n + 1$$ ($$n \in \mathbb{N}$$) là hai số nguyên tố cùng nhau.

**Lời giải.**

a) Gọi $$d = (n, n + 1)$$ thì $$(n + 1) - n = 1 \vdots d$$ nên $$d = 1$$.

Vậy $$n$$ và $$n + 1$$ là hai số nguyên tố cùng nhau.

b) Gọi $$d = (2n + 1, 2n + 3)$$ thì $$(2n + 3) - (2n + 1) = 2 \vdots d$$, mà $$d$$ là số lẻ nên $$d = 1$$. Suy ra đpcm.

c) Gọi $$d = (2n + 1, 3n + 1)$$ thì $$3(2n + 1) - 2(3n + 1) = 1 \vdots d$$ nên $$d = 1$$. Suy ra đpcm.

**Bài toán 15.** Cho $$a$$ và $$b$$ là hai số nguyên tố cùng nhau. Chứng minh rằng hai số sau cũng là hai số nguyên tố cùng nhau

a) $$a$$ và $$a + b$$.

b) $$a^{2015}$$ và $$a + b$$.

c) $$ab^2$$ và $$a + b$$.

**Lời giải.**

a) Gọi $$d = (a, a + b)$$ thì $$(a + b) - a = b \vdots d$$. Mà $$a \vdots d$$ nên $$d \in \text{ƯC}(a, b)$$.

Do đó $$d = 1$$ (vì $$a, b$$ là hai số nguyên tố cùng nhau).

Vậy $$(a, a + b) = 1$$.

b) Giả sử $$a^{2015}$$ và $$a + b$$ cùng chia hết cho số nguyên tố $$p$$ thì $$a$$ chia hết cho $$p$$, do đó $$b$$ cũng chia hết cho $$p$$. Như vậy $$a$$ và $$b$$ cùng chia hết cho số nguyên tố $$p$$ (trái với $$(a, b) = 1$$).

Do đó điều giả sử là sai.

Vậy $$a^{2015}$$ và $$a + b$$ là hai số nguyên tố cùng nhau.

c) Giả sử $$ab^2$$ và $$a + b$$ cùng chia hết cho số nguyên tố $$p$$ thì $$a \vdots p$$ hoặc $$b^2 \vdots p$$.

Suy ra $$a \vdots p$$ hoặc $$b \vdots p$$. Từ đó $$b \vdots p$$ hoặc $$a \vdots p$$ (trái với $$(a, b) = 1$$).

Do đó điều giả sử là sai.

Vậy $$(ab^2, a + b) = 1$$.

**Bài toán 16.** Tìm số tự nhiên $$n$$ để các số $$9n + 24$$ và $$3n + 4$$ là các số nguyên tố cùng nhau.

**Lời giải.** Giả sử $$9n + 24$$ và $$3n + 4$$ cùng chia hết cho số nguyên tố $$d$$ thì $$9n + 24 - 3(3n + 4) = 12 \vdots d$$, từ đó $$d \in \{2;\ 3\}$$.

Do đó để $$(9n + 24, 3n + 4) = 1$$ thì $$d \ne 2$$ và $$d \ne 3$$.

Hiển nhiên $$d \ne 3$$ vì $$3n + 4$$ không chia hết cho 3.

Để $$d \ne 2$$ phải có ít nhất một trong hai số $$9n + 4$$ và $$3n + 4$$ không chia hết cho 2.

Ta thấy

- $$9n + 4$$ là số lẻ $$\Leftrightarrow 9n$$ lẻ $$\Leftrightarrow n$$ lẻ,
- $$3n + 4$$ là số lẻ $$\Leftrightarrow 3n$$ lẻ $$\Leftrightarrow n$$ lẻ.

Vậy điều kiện để $$(9n + 4, 3n + 4) = 1$$ là $$n$$ là số nguyên lẻ.

## Bài tập

**Bài 1.** Tìm $$n \in \mathbb{N}$$ thỏa mãn $$n^{2003} + n^{2002} + 1$$ là số nguyên tố.

**Bài 2.** Tìm các số nguyên tố $$p$$ để $$2p + 1$$ là lập phương của một số tự nhiên.

**Bài 3.** Tìm tất cả các số nguyên $$x, y$$ thỏa mãn $$x^2 - 2y^2 = 1$$.

**Bài 4.** Tìm các số nguyên tố $$x, y, z$$ thỏa mãn $$x^y + 1 = z$$.

**Bài 5.** Chứng minh rằng nếu $$1 + 2^n + 4^n$$ ($$n \in \mathbb{N}$$) là số nguyên tố thì $$n = 3^k$$ với $$k \in \mathbb{N}$$.

**Bài 6.** Cho $$a, b, c, d \in \mathbb{N}$$ thỏa mãn $$ab = cd$$. Chứng minh rằng $$A = a^n + b^n + c^n + d^n$$ là hợp số với mọi $$n \in \mathbb{N}^*$$.

**Bài 7.** Tìm tất cả các số nguyên tố $$p$$ thỏa mãn $$p = \frac{n(n + 1)}{2} - 1$$ ($$n \in \mathbb{N}^*$$).

**Bài 8.** Tìm số nguyên tố $$p$$ biết rằng $$p + 2$$ và $$p + 4$$ cũng là số nguyên tố.
