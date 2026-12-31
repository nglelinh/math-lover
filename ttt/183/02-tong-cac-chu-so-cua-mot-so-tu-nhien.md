---
layout: ttt_article
title: "Tổng các chữ số của một số tự nhiên"
issue: "183"
section: "Dành cho học sinh lớp 6 & 7"
author: "Nguyễn Ngọc Hùng (GV. THCS Hoàng Xuân Hãn, Đức Thọ, Hà Tĩnh)"
pages: "2-3"
order: 20
---

Cho số tự nhiên $$n$$, ta gọi $$S(n)$$ là tổng các chữ số của $$n$$ viết trong hệ thập phân. Dễ thấy $$0 \le S(n) \le n$$.

**Bài toán 1.** Chứng minh rằng $$n - S(n) \mathrel{\vdots} 9$$.

**Lời giải.** Giả sử $$n = \overline{a_m a_{m-1} \ldots a_1 a_0}$$ ($$n$$ có $$m + 1$$ chữ số), khi đó $$S(n) = a_m + a_{m-1} + \ldots + a_1 + a_0$$.

Ta có

$$
n = a_m \cdot 10^m + a_{m-1} \cdot 10^{m-1} + \ldots + a_1 \cdot 10 + a_0
$$

$$
= \underbrace{99\ldots9}_{m} \cdot a_m + \underbrace{99\ldots9}_{m-1} \cdot a_{m-1} + \ldots + 9 \cdot a_1 + (a_m + a_{m-1} + \ldots + a_0).
$$

Đặt $$\underbrace{99\ldots9}_{m} \cdot a_m + \underbrace{99\ldots9}_{m-1} \cdot a_{m-1} + \ldots + 9 \cdot a_1 = 9k$$

$$\Rightarrow n = 9k + S(n) \Rightarrow n - S(n) \mathrel{\vdots} 9$$.

**Bài toán 2.** Tìm số tự nhiên $$n$$ sao cho $$S(n) = n^2 - 2018n + 11$$.

**Lời giải.**

- Nếu $$n = 0$$ thì không thỏa mãn.
- Nếu $$1 \le n \le 2017$$ thì

$$
S(n) = n^2 - 2018n + 11 < n^2 - 2018n + 2017.
$$

Mà $$n^2 - 2018n + 2017 = (n - 1)(n - 2017) \le 0$$, (loại).

- Nếu $$n = 2018$$ thì $$S(n) = 11$$, thỏa mãn.
- Nếu $$n > 2018$$ thì

$$
n - 2018 \ge 1 \Rightarrow n^2 - 2018n \ge n
$$

$$
\Rightarrow n^2 - 2018n + 11 > n^2 - 2018n
$$

$$\Rightarrow S(n) > n$$ (loại). Vậy $$n = 2018$$.

**Bài toán 3.** Tìm số tự nhiên $$n$$ biết $$n + S(n) = 2017$$.

**Lời giải.** Từ giả thiết ta thấy $$n$$ có nhiều nhất 4 chữ số $$\Rightarrow S(n) \le 4 \cdot 9 = 36$$.

Do đó $$n = 2017 - S(n) \ge 2017 - 36 = 1981$$.

Suy ra $$1981 \le n \le 2016$$.

- Xét $$1981 \le n \le 1999$$.

Đặt $$n = \overline{19ab}$$ với $$0 \le a, b \le 9$$.

Ta có

$$
n + S(n) = 2017 \Rightarrow \overline{19ab} + 1 + 9 + a + b = 2017
$$

$$
\Rightarrow 11a = 107 - 2b \ge 107 - 2 \cdot 9 = 89 \Rightarrow 11a \ge 89.
$$

Do đó $$a = 9$$, suy ra $$b = 4$$, khi đó $$n = 1994$$, thỏa mãn.

- Xét $$2000 \le n \le 2016$$.

Đặt $$n = \overline{20cd}$$ với $$0 \le c, d \le 9$$.

Ta có

$$
n + S(n) = 2017 \Rightarrow \overline{20cd} + 2 + 0 + c + d = 2017
$$

$$
\Rightarrow 11c = 15 - 2d \le 15.
$$

Do đó $$c = 1$$, suy ra $$d = 2$$, khi đó $$n = 2012$$, thỏa mãn.

Vậy $$n = 1994$$ và $$n = 2012$$ thỏa mãn bài toán.

**Bài toán 4.** Tìm số nguyên dương $$n$$ nhỏ nhất sao cho $$S(n) \cdot S(n + 1) = 87$$.

**Lời giải.** Xét $$n = 10b + a$$ với $$a < 9$$, suy ra $$S(n) = a + S(b)$$. Do đó $$S(n + 1) = S(n) + 1$$.

Suy ra $$S(n + 1) \cdot S(n) = 87 \Leftrightarrow (S(n) + 1) \cdot S(n) = 3 \cdot 29$$ không có nghiệm nguyên dương.

Xét $$n = 10^{k+1} \cdot b + 10^k \cdot a + \underbrace{\overline{999\ldots99}}_{k \text{ chữ số}}$$ với $$a < 9$$, $$k \in \mathbb{N}^*$$ thì $$n + 1 = 10^{k+1} \cdot b + 10^k \cdot (a + 1)$$.

Suy ra

$$
S(n) - S(n + 1) = (S(b) + a + 9k) - (S(b) + a + 1) = 9k - 1.
$$

Ta tìm $$n$$ nguyên dương nhỏ nhất thỏa mãn $$S(n + 1) \cdot S(n) = 87$$ và $$S(n) - S(n + 1) = 9k - 1$$.

Ta có $$87 = 87 \cdot 1 = 29 \cdot 3$$.

- Nếu $$S(n) = 87$$ thì $$S(n + 1) = 1$$.

Khi đó $$S(n) - S(n + 1) = 86 = 9k - 1$$, loại.

- Nếu $$S(n) = 29$$ thì $$S(n + 1) = 3$$.

Khi đó $$S(n) - S(n + 1) = 26 = 9k - 1$$, suy ra $$k = 3$$.

Vậy số $$n$$ nhỏ nhất thỏa mãn là $$n = 2999$$.

**Bài toán 5.** Gọi $$x$$ là tổng các chữ số của số $$a = 3^{2018} + 2015$$. Gọi $$y$$ là tổng các chữ số của số $$x$$ và gọi $$z$$ là tổng các chữ số của số $$y$$. Tìm $$z$$.

**Lời giải.** Ta có $$a$$ chia cho 9 dư 8, do đó $$x, y, z$$ chia cho 9 cũng dư 8.

Vì $$a = 9^{1009} + 2015 < 10^{1009} + 2015$$ nên $$a$$ có không quá 1010 chữ số.

Do đó $$x \le 9 \cdot 1010 = 9090$$, nên $$y < 9 \cdot 4 = 36$$.

Suy ra $$z < 3 + 9 = 12$$.

Từ đó ta có $$z = 8$$.

**Bài toán 6.** Tìm số tự nhiên $$n$$ sao cho $$n + S(n) + S[S(n)] = 60$$.

**Lời giải.** Vì $$S(n) \ge 1$$ nên $$n \le 59 \Rightarrow S(n) \le 14 \Rightarrow S[S(n)] \le 9$$.

Do đó $$n = 60 - S(n) - S[S(n)] \ge 60 - 14 - 9 = 37$$. Vậy $$37 \le n \le 59$$. $$(1)$$

Từ Bài toán 1 có $$n - S(n) = 9k$$ và $$S(n) - S[S(n)] = 9h$$ nên $$60 = n + (n - 9k) + (n - 9k - 9h)$$

$$\Rightarrow 6 + 9 \cdot 6 = 3n - 9(2k + h)$$

$$\Rightarrow (n - 2) \mathrel{\vdots} 3$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$n \in \{38, 41, 44, 47, 50, 53, 56, 59\}$$. Thử lại ta có $$n = 44, n = 47, n = 50$$ thỏa mãn bài toán.

**Bài toán 7.** Tìm số tự nhiên $$n$$ sao cho lũy thừa bậc 5 của tổng các chữ số của $$n$$ bằng $$n^2$$.

**Lời giải.** Giả sử số cần tìm $$n$$ có $$k$$ chữ số và $$S$$ là tổng các chữ số đó.

Ta có $$S^5 = n^2$$ với $$S \le 9k$$ và $$n \ge 10^{k-1}$$

$$\Rightarrow 9^5 k^5 \ge S^5 = n^2 \ge 10^{2k-2}$$. $$(1)$$

Đặt $$u_k = \dfrac{9^5 k^5}{10^{2k-2}}$$ với $$k \in \mathbb{N}$$.

Ta có

$$
\frac{9^5(k + 1)^5}{9^5 \cdot k^5} = \frac{(k + 1)^5}{k^5} \le 2^5 < 10^2 = \frac{10^{2(k+1)-2}}{10^{2k-2}}
$$

với mọi $$k \in \mathbb{N}$$. Suy ra $$u_{k+1} < u_k$$.

Vì $$u_6 < 1$$ nên ta có $$9^5 k^5 < 10^{2k-2}$$ với mọi $$k \ge 6$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$k \le 5 \Rightarrow S \le 9 \cdot 5 = 45$$.

Mặt khác từ $$S^5 = n^2$$ suy ra $$S$$ phải là số chính phương. Vậy $$S$$ có thể là $$1, 4, 9, 16, 25, 36$$. Thử trực tiếp chỉ đúng khi $$S = 1$$ và $$S = 9$$ ứng với $$n = 1$$ và $$n = 243$$.

## Bài tập vận dụng

**Bài 1.** Kí hiệu $$S(n)$$ là tổng các chữ số của $$n$$. Tìm số nguyên dương $$n$$ sao cho

a) $$S(n) = n^2 - 2019n + 12$$;

b) $$n - S(n) = 2018$$;

c) $$2n + 3S(n) = 122$$;

d) $$3n + 2S(n - 3) = 6007$$ ($$n \ge 4$$);

e) $$n + S(n) + S[S(n)] = 2018$$.

**Bài 2.** Cho $$A = 2^{9^{2018}}$$. Gọi $$B$$ là tổng các chữ số của $$A$$, $$C$$ là tổng các chữ số của $$B$$, $$D$$ là tổng các chữ số của $$C$$, $$E$$ là tổng các chữ số của $$D$$. Tính $$E$$.

**Bài 3.** Tìm các số tự nhiên $$x$$ có hai chữ số sao cho nếu $$x$$ có tổng các chữ số là $$m$$ thì các số $$2x^2$$; $$3x^3$$ có tổng các chữ số lần lượt là $$2m^2$$; $$3m^3$$.

**Bài 4.** Tồn tại hay không số tự nhiên $$n$$ sao cho $$S(n) = m$$; $$S(n^2) = m^2$$.

**Bài 5.** Với mỗi số tự nhiên $$n$$, chứng minh rằng tồn tại vô hạn số tự nhiên $$m$$ sao cho $$S(nm) \le 2S(m)$$.
