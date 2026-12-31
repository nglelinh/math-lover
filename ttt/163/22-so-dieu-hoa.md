---
layout: ttt_article
title: "Số điều hòa"
slug: so-dieu-hoa
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "ThS. Kiều Đình Minh (GV. THPT Chuyên Hùng Vương, Phú Thọ)"
issue: 163
month: 10
year: 2016
magazine_pages: "22–23"
lang: vi
permalink: /ttt/163/so-dieu-hoa/
---

*Với mỗi số nguyên dương $$n$$, tổng $$H_n = 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}$$ được gọi là số điều hòa thứ $$n$$. Dãy $$\{H_n\}$$ được gọi là dãy số điều hòa (hay dãy điều hòa).*

*Bài viết này chúng tôi sẽ trình bày một số kết quả cơ bản về số điều hòa cũng như các bài toán liên quan mà chúng ta thường gặp trong các kì thi Olympic.*

**Bài toán 1.** *(Đồng nhất thức Catalan)*

Chứng minh rằng với mọi $$n \in \mathbb{N}^*$$, thì

$$1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots - \frac{1}{2n} = \frac{1}{n + 1} + \frac{1}{n + 2} + \dots + \frac{1}{2n}.$$

**Lời giải.** Biến đổi vế trái ta có

$$\begin{aligned}
1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots - \frac{1}{2n} &= \left(1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{2n}\right) - 2\left(\frac{1}{2} + \frac{1}{4} + \dots + \frac{1}{2n}\right) \\
&= \left(1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{2n}\right) - \left(1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}\right) \\
&= \frac{1}{n + 1} + \frac{1}{n + 2} + \dots + \frac{1}{2n}.
\end{aligned}$$

**Nhận xét.** *Đây là đồng nhất thức khá đơn giản, tuy nhiên lại có nhiều ứng dụng khi giải toán. Chúng ta sẽ bắt gặp điều này trong phần sau.*

**Bài toán 2.** Với $$n \in \mathbb{N}^*$$, cho

$$H_n = 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}; \qquad T_n = H_1 + H_2 + \dots + H_n; \qquad U_n = \frac{T_1}{2} + \frac{T_2}{3} + \dots + \frac{T_n}{n + 1}.$$

Chứng minh rằng $$T_n = (n + 1)H_{n + 1} - (n + 1)$$; $$U_n = (n + 2)H_{n + 1} - (2n + 2)$$.

**Lời giải.** Ta có

$$\begin{aligned}
T_n &= 1 + \left(1 + \frac{1}{2}\right) + \left(1 + \frac{1}{2} + \frac{1}{3}\right) + \dots + \left(1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}\right) \\
&= \frac{n}{1} + \frac{n - 1}{2} + \frac{n - 2}{3} + \dots + \frac{1}{n} \\
&= \left(\frac{n + 1}{1} - 1\right) + \left(\frac{n + 1}{2} - 1\right) + \dots + \left(\frac{n + 1}{n} - 1\right) \\
&= (n + 1)\left(\frac{1}{1} + \frac{1}{2} + \dots + \frac{1}{n}\right) - n \\
&= (n + 1)H_n - n = (n + 1)H_{n + 1} - (n + 1).
\end{aligned}$$

Suy ra

$$\begin{aligned}
U_n &= \frac{T_1}{2} + \frac{T_2}{3} + \dots + \frac{T_n}{n + 1} = (H_2 - 1) + (H_3 - 1) + \dots + (H_{n + 1} - 1) \\
&= H_2 + H_3 + \dots + H_{n + 1} - n = -H_1 + T_n + H_{n + 1} - n \\
&= (n + 2)H_{n + 1} - (2n + 2).
\end{aligned}$$

**Bài toán 3.** *(Canada MO 1998, Albania BMO TST 2014)*

Cho $$n \in \mathbb{N}$$, $$n \ge 2$$. Chứng minh rằng

$$\frac{1}{n + 1}\left(1 + \frac{1}{3} + \dots + \frac{1}{2n - 1}\right) > \frac{1}{n}\left(\frac{1}{2} + \frac{1}{4} + \dots + \frac{1}{2n}\right).$$

**Lời giải.** Bất đẳng thức cần chứng minh tương đương với

$$n\left(1 + \frac{1}{3} + \dots + \frac{1}{2n - 1}\right) > (n + 1)\left(\frac{1}{2} + \frac{1}{4} + \dots + \frac{1}{2n}\right). \quad (*)$$

Ta sẽ chứng minh $$(*)$$ bằng quy nạp.

Thật vậy với $$n = 2$$ thì $$(*)$$ trở thành $$\frac{8}{3} > \frac{9}{4}$$ (đúng).

Giả sử $$(*)$$ đúng với $$n = k \ge 2$$, tức là

$$k\left(1 + \frac{1}{3} + \dots + \frac{1}{2k - 1}\right) > (k + 1)\left(\frac{1}{2} + \frac{1}{4} + \dots + \frac{1}{2k}\right).$$

Với $$k \ge 2$$, ta có

$$\begin{aligned}
\left(1 + \frac{1}{3} + \dots + \frac{1}{2k - 1}\right) + \frac{k + 1}{2k + 1} &= \left(\frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{2k - 1}\right) + \frac{1}{2} + \frac{k + 1}{2k + 1} \\
&> \left(\frac{1}{2} + \frac{1}{4} + \dots + \frac{1}{2k}\right) + \frac{1}{2} + \frac{k + 1}{2k + 1} \\
&> \left(\frac{1}{2} + \frac{1}{4} + \dots + \frac{1}{2k}\right) + \frac{k + 1}{2k + 2} + \frac{1}{2k + 1} \\
&> \left(\frac{1}{2} + \frac{1}{4} + \dots + \frac{1}{2k}\right) + \frac{k + 2}{2k + 2}.
\end{aligned}$$

Do đó

$$\begin{aligned}
(k + 1)\left(1 + \frac{1}{3} + \dots + \frac{1}{2k - 1} + \frac{1}{2k + 1}\right) &= k\left(1 + \frac{1}{3} + \dots + \frac{1}{2k - 1}\right) + \left(1 + \frac{1}{3} + \dots + \frac{1}{2k - 1}\right) + \frac{k + 1}{2k + 1} \\
&> k\left(1 + \frac{1}{3} + \dots + \frac{1}{2k - 1}\right) + \left(\frac{1}{2} + \frac{1}{4} + \dots + \frac{1}{2k}\right) + \frac{k + 2}{2k + 2} \\
&> (k + 1)\left(\frac{1}{2} + \frac{1}{4} + \dots + \frac{1}{2k}\right) + \left(\frac{1}{2} + \frac{1}{4} + \dots + \frac{1}{2k}\right) + \frac{k + 2}{2k + 2} \\
&= (k + 2)\left(\frac{1}{2} + \frac{1}{4} + \dots + \frac{1}{2k + 2}\right).
\end{aligned}$$

Theo nguyên lí quy nạp thì $$(*)$$ đúng với mọi $$n \in \mathbb{N}$$, $$n \ge 2$$.

**Bài toán 4.** *(Brazil MO 1983)*

Chứng minh rằng $$H_n = 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}$$ không là số nguyên với mọi $$n \in \mathbb{N}$$, $$n > 1$$.

**Lời giải.** Gọi $$k$$ là số tự nhiên thỏa mãn $$2^k \le n < 2^{k + 1}$$ và $$M$$ là tích tất cả các số lẻ không vượt quá $$n$$.

Ta có

$$H_n = 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{2^k} + \dots + \frac{1}{n} \Rightarrow 2^{k - 1} M H_n = 2^{k - 1}M + 2^{k - 2}M + 2^{k - 1} \cdot \frac{M}{3} + \dots + \frac{M}{2} + \dots + \frac{2^{k - 1}M}{n} \notin \mathbb{Z}$$

(vì $$\frac{M}{2}$$ không nguyên).

Vậy $$H_n = 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{n}$$ không phải số nguyên.

**Bài toán 5.** *(IMO 1979)* Cho $$p, q \in \mathbb{N}$$ sao cho

$$\frac{p}{q} = 1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots - \frac{1}{1318} + \frac{1}{1319}.$$

Chứng minh rằng $$p$$ chia hết cho 1979.

**Lời giải.** Áp dụng đồng nhất thức Catalan ta có

$$\begin{aligned}
\frac{p}{q} &= \frac{1}{660} + \frac{1}{661} + \dots + \frac{1}{1318} + \frac{1}{1319} \\
&= \frac{1}{2}\left(\frac{1}{660} + \frac{1}{661} + \dots + \frac{1}{1319} + \frac{1}{660} + \dots + \frac{1}{1319}\right) \\
&= \frac{1}{2}\left[\left(\frac{1}{660} + \frac{1}{1319}\right) + \left(\frac{1}{661} + \frac{1}{1318}\right) + \dots + \left(\frac{1}{1319} + \frac{1}{660}\right)\right] \\
&= \frac{1}{2}\left[\frac{1979}{660 \cdot 1319} + \frac{1979}{661 \cdot 1318} + \dots + \frac{1979}{1319 \cdot 660}\right] = 1979 \cdot \frac{A}{B}.
\end{aligned}$$

Trong đó $$B$$ là tích của các số nguyên không vượt quá 1319. Mà 1979 là số nguyên tố.

Vậy $$p$$ chia hết cho 1979.

### Bài tập vận dụng

**Bài 1.** *(IMO SL 1989)* Chứng minh rằng

$$1 + \frac{1}{2} - \frac{2}{3} + \frac{1}{4} + \frac{1}{5} - \frac{2}{6} + \dots + \frac{1}{478} + \frac{1}{479} - \frac{2}{480} = 2\sum_{k = 0}^{159} \frac{641}{(161 + k)(480 - k)}.$$

**Bài 2.** *(IMO SL 1970)* Với $$n$$ nguyên dương chẵn chứng minh rằng

$$1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots - \frac{1}{n} = 2\left(\frac{1}{n + 2} + \frac{1}{n + 4} + \frac{1}{n + 6} + \dots + \frac{1}{2n}\right).$$

**Bài 3.** *(Canada MO 1973)* Chứng minh rằng

$$n + H_1 + H_2 + H_3 + \dots + H_{n - 1} = nH_n, \quad \forall n \ge 2.$$

**Bài 4.** *(Rom Math Magazine, July 1998)* Cho

$$A = \frac{1}{1 \cdot 2} + \frac{1}{3 \cdot 4} + \frac{1}{5 \cdot 6} + \dots + \frac{1}{2011 \cdot 2012}, \qquad B = \frac{1}{1007 \cdot 2012} + \frac{1}{1008 \cdot 2011} + \frac{1}{1009 \cdot 2010} + \dots + \frac{1}{2012 \cdot 1007}.$$

Tính $$\frac{A}{B}$$.

**Bài 5.** Chứng minh rằng

a) $$\frac{1}{2^m + 1} + \frac{1}{2^m + 2} + \frac{1}{2^m + 3} + \dots + \frac{1}{2^{m + 1}} \ge \frac{1}{2}$$, $$\forall m \in \mathbb{N}^*$$.

b) $$1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{2^k} \ge 1 + \frac{k}{2}$$, $$\forall k \in \mathbb{N}$$.

c) $$1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{2k} > \frac{2}{3}$$, $$\forall k \in \mathbb{N}$$.

d) $$\frac{k}{2} < 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{2^k - 1} < k$$, $$\forall k \in \mathbb{N}^*$$.

e) $$\frac{1}{k + 1} + \frac{1}{k + 2} + \frac{1}{k + 3} + \dots + \frac{1}{2k} > \frac{13}{24}$$, $$\forall k \in \mathbb{N}^*$$.

f) $$\frac{1}{k + 1} + \frac{1}{k + 2} + \frac{1}{k + 3} + \dots + \frac{1}{3k + 1} > 1$$, $$\forall k \in \mathbb{N}^*$$.

g) $$\frac{1}{2} < \frac{1}{3k + 1} + \frac{1}{3k + 2} + \frac{1}{3k + 3} + \dots + \frac{1}{5k + 1} < \frac{2}{3}$$, $$\forall k \in \mathbb{N}^*$$.

**Bài 6.** *(APMO 1997)* Cho

$$S = 1 + \frac{1}{1 + \frac{1}{3}} + \frac{1}{1 + \frac{1}{3} + \frac{1}{6}} + \dots + \frac{1}{1 + \frac{1}{3} + \frac{1}{6} + \dots + \frac{1}{1993006}}.$$

Ở đây các mẫu số chứa tổng riêng của dãy các nghịch đảo của số tam giác. Chứng minh rằng $$S > 1001$$.

**Bài 7.** *(ITOT, Junior A - Level, Fall 2013)* Số $$1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \dots + \frac{1}{2n - 1} - \frac{1}{2n}$$ được biểu diễn dưới dạng một phân số tối giản. Giả sử $$3n + 1$$ là một số nguyên tố. Chứng minh rằng tử số của phân số này là bội của $$3n + 1$$.
