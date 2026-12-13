---
layout: ttt_article
title: "Sử dụng tính chẵn lẻ để giải một số bài toán số học"
slug: su-dung-tinh-chan-le-de-giai-mot-so-bai-toan-so-hoc
section: "Học ra sao?"
author: "Nguyễn Ngọc Hùng (GV. THCS Hoàng Xuân Hãn, Đức Thọ, Hà Tĩnh)"
issue: "197-198"
month: 9
year: 2019
order: 470
pages: "47-48"
magazine_pages: "47-48"
lang: vi
permalink: /ttt/197-198/su-dung-tinh-chan-le-de-giai-mot-so-bai-toan-so-hoc/
---

*Khi giải các bài toán số học nếu biết vận dụng khéo léo tính chẵn lẻ, ta sẽ tìm được lời giải ngắn gọn của các bài toán đó. Sau đây ta xét một số bài toán minh họa.*

## Bài toán 1

Tìm các số nguyên $$a, b, c, d$$ thỏa mãn:

$$
\lvert a - b \rvert + \lvert b - c \rvert + \lvert c - d \rvert + \lvert d - a \rvert = 2019. \quad (1)
$$

**Lời giải.** Ta thấy với mọi số nguyên $$x$$ thì $$\lvert x \rvert + x = 0$$ khi $$x < 0$$ và $$\lvert x \rvert + x = 2x$$ khi $$x \ge 0$$. Do đó $$\lvert x \rvert + x$$ luôn là một số chẵn.

Giả sử tồn tại các số nguyên $$a, b, c, d$$ thỏa mãn (1). Suy ra:

$$
2019 = \lvert a - b \rvert + \lvert b - c \rvert + \lvert c - d \rvert + \lvert d - a \rvert
$$

$$
= (\lvert a - b \rvert + a - b) + (\lvert b - c \rvert + b - c) + (\lvert c - d \rvert + c - d) + (\lvert d - a \rvert + d - a)
$$

là một số chẵn (vô lí).

Vậy không tồn tại các số nguyên $$a, b, c, d$$ thỏa mãn (1).

## Bài toán 2

Tìm các cặp số nguyên $$(x; y)$$ thỏa mãn $$10^x + 144y = 2017$$.

**Lời giải.** Ta có $$10^x + 144y = 2017 \Leftrightarrow 10^x = 2017 - 144y$$.

Suy ra $$10^x$$ là số nguyên, từ đó $$x \in \mathbb{N}$$.

Khi đó $$10^x = 2017 - 144y$$ là một số lẻ, suy ra $$x = 0$$. Từ đó $$y = 14$$.

Vậy $$(x; y) = (0; 14)$$.

## Bài toán 3

Tồn tại hay không số nguyên $$x$$ thỏa mãn $$(x - 3)^2 + (x - 2)^2 + \lvert x - 1 \rvert + x = 1001$$?

**Lời giải.** Vì $$x - 3, x - 2, x - 1, x$$ là 4 số nguyên liên tiếp nên có 2 số chẵn, 2 số lẻ. Do đó $$(x - 3)^2 + (x - 2)^2 + \lvert x - 1 \rvert + x$$ luôn là một số chẵn. Mà $$1001$$ là số lẻ.

Vậy không tồn tại số nguyên $$x$$ thỏa mãn bài toán.

## Bài toán 4

Cho biểu thức $$A = 2(1^2 + 2^2 + 3^2 + \dots + 2017^2)$$. Hỏi $$A$$ có là bình phương của một số nguyên hay không?

**Lời giải.** Đặt

$$
B = 1^2 + 2^2 + 3^2 + \dots + 2017^2 = (2^2 + 4^2 + \dots + 2016^2) + (1^2 + 3^2 + \dots + 2017^2).
$$

Số các số hạng của tổng $$1^2 + 3^2 + \dots + 2017^2$$ là $$(2017 - 1) : 2 + 1 = 1009$$ là số lẻ.

Do đó $$B$$ là số lẻ, từ đó $$A$$ chia hết cho $$2$$ và $$A$$ không chia hết cho $$4$$.

Vậy $$A$$ không thể là bình phương của một số nguyên.

## Bài toán 5

Có tồn tại hay không các số tự nhiên $$m$$ và $$n$$ thỏa mãn

$$
\frac{1}{4}(m - n)(m + n)\left[1 + (-1)^{m+n}\right] = 501?
$$

**Lời giải.** Đặt $$A = \frac{1}{4}(m - n)(m + n)\left[1 + (-1)^{m+n}\right]$$.

Ta có $$(m - n) + (m + n) = 2m$$ là số chẵn nên $$m - n$$ và $$m + n$$ có cùng tính chẵn lẻ.

- Nếu $$m + n$$ là số lẻ thì $$1 + (-1)^{m+n} = 0 \Rightarrow A = 0$$.
- Nếu $$m + n$$ là số chẵn thì $$m - n$$ là số chẵn và $$1 + (-1)^{m+n} = 2 \Rightarrow m - n = 2k$$ và $$m + n = 2h$$ với $$k \in \mathbb{Z}, h \in \mathbb{N}$$. Suy ra $$A = \frac{1}{4} \cdot 2k \cdot 2h \cdot 2 = 2kh$$ là số chẵn.

Do đó $$A \ne 501$$. Vậy không tồn tại các số tự nhiên $$m$$ và $$n$$ thỏa mãn bài toán.

## Bài toán 6

Tìm các số nguyên dương $$x$$ và $$y$$ thỏa mãn $$2^x + (x^2 + 1)(y^2 - 6y + 8) = 0$$ (1).

**Lời giải.** Từ (1) suy ra:

$$
1 - (y^2 - 6y + 9) = \frac{2^x}{x^2 + 1} > 0 \Rightarrow (y - 3)^2 < 1 \Rightarrow (y - 3)^2 = 0 \Rightarrow y = 3.
$$

Thay $$y = 3$$ vào (1) ta được:

$$
2^x = x^2 + 1 \Leftrightarrow 2^x - 2 = x^2 - 1 \Leftrightarrow 2^x - 2 = (x - 1)(x + 1). \quad (2)
$$

Do $$x$$ là số nguyên dương nên từ (2) suy ra $$x$$ là số lẻ. Do đó $$(x - 1)(x + 1)$$ chia hết cho $$4$$, hay $$2^x - 2 = 2(2^{x-1} - 1) \vdots 4 \Rightarrow (2^{x-1} - 1) \vdots 2$$.

Suy ra $$2^{x-1}$$ là số lẻ, từ đó $$x - 1 = 0$$ hay $$x = 1$$.

Vậy $$(x; y) = (1; 3)$$.

## Bài toán 7

Có tồn tại hay không số nguyên dương $$n$$ thỏa mãn $$2^{n+1} - 1$$ và $$2^{n-1}(2^n - 1)$$ đều là lập phương của các số nguyên?

**Lời giải.** Giả sử $$2^{n+1} - 1 = a^3$$ ($$a \in \mathbb{N}$$).

Từ đó $$a > 1$$ và $$a^2 - a = a(a - 1)$$ là một số chẵn. Suy ra $$a^2 - a + 1$$ là một số lẻ. Vì $$a > 1$$ nên $$a^2 - a + 1 \ge 3$$.

Do đó $$2^{n+1} = a^3 + 1 = (a + 1)(a^2 - a + 1)$$ (vô lí vì vế trái chỉ có ước nguyên tố là $$2$$, vế phải có ước nguyên tố lẻ khác $$2$$).

Vậy không tồn tại $$n$$ thỏa mãn bài toán.

## Bài toán 8

Tìm các số nguyên $$x, y$$ thỏa mãn $$(2x + 5y + 1)(2^{\lvert x \rvert} + x^2 + x + y) = 105$$ (1).

**Lời giải.** Vì $$105$$ là số lẻ nên $$2x + 5y + 1$$ là số lẻ. Suy ra $$y$$ là số chẵn, mà $$x^2 + x = x(x + 1)$$ là số chẵn nên $$2^{\lvert x \rvert}$$ là số lẻ hay $$x = 0$$.

Thay $$x = 0$$ vào (1) được $$(5y + 1)(y + 1) = 105 \Rightarrow y = 4$$ vì $$y \in \mathbb{Z}$$.

Vậy $$(x; y) = (0; 4)$$.

## Bài toán 9

Tìm các số nguyên tố $$x, y$$ thỏa mãn $$x^2 - 6y^2 = 1$$.

**Lời giải.** Ta có $$x^2 - 6y^2 = 1 \Rightarrow x^2 - 1 = 6y^2 \Leftrightarrow (x - 1)(x + 1) = 6y^2$$.

Vì $$6y^2 \vdots 2 \Rightarrow (x - 1)(x + 1) \vdots 2$$. Mà $$x - 1 + x + 1 = 2x$$ là số chẵn nên $$x - 1$$ và $$x + 1$$ cùng tính chẵn lẻ. Do đó $$x - 1$$ và $$x + 1$$ là hai số chẵn liên tiếp.

Suy ra $$(x - 1)(x + 1) \vdots 4 \Rightarrow 6y^2 \vdots 4 \Rightarrow 3y^2 \vdots 2 \Rightarrow y^2 \vdots 2 \Rightarrow y \vdots 2$$.

Do đó $$y = 2$$, suy ra $$x = 5$$.

Vậy $$x = 5$$ và $$y = 2$$.

## Bài tập vận dụng

**Bài 1.** *(Toán Tuổi Thơ 2 — Số 135+136)* Với mỗi số nguyên dương $$a$$, kí hiệu $$S(a)$$ là số chữ số của $$a$$. Tìm số nguyên dương $$n$$ để $$S(5^n) - S(2^n)$$ là số chẵn.

**Bài 2.** *(Toán Tuổi Thơ 2 — Số 155)* Tìm các số nguyên dương $$a, b, c$$ thỏa mãn đồng thời các điều kiện sau:

i) $$ab + b - a! = 1$$;

ii) $$cb + c - b! = 1$$;

iii) $$a^2 - 2b^2 + 2a - 4b = 2$$.

**Bài 3.** Tìm các số nguyên dương $$x, y$$ thỏa mãn $$3^x + 1 = (y + 1)^2$$.

**Bài 4.** Tìm các cặp số nguyên $$(x; y)$$ thỏa mãn $$x^3 + x^2y + xy^2 + y^3 = 2001$$.

**Bài 5.** *(Toán Tuổi Thơ 2 — Số 127)* Giả sử viết số $$2001$$ thành tổng của $$m$$ số nguyên dương chẵn khác nhau và $$n$$ số nguyên dương lẻ khác nhau. Tìm giá trị lớn nhất của $$A = 5m + 2n$$.

**Bài 6.** *(Toán Tuổi Thơ 2 — Số 93)* Cho $$2010$$ số tự nhiên, trong đó $$10$$ số bất kì có tích là một số chẵn. Hỏi trong $$2010$$ số đó có ít nhất bao nhiêu số chẵn?

**Bài 7.** Số $$8008$$ có các chữ số đều chẵn đồng thời số $$8008 \times 3 = 24024$$ cũng có các chữ số đều chẵn. Hỏi có tất cả bao nhiêu số tự nhiên $$x$$ có bốn chữ số thỏa mãn tính chất tất cả các chữ số của hai số $$x$$ và $$3x$$ đều chẵn?

**Bài 8.** *(Toán Tuổi Thơ 2 — Số 58)* Có tồn tại hay không ba số nguyên $$x, y, z$$ thỏa mãn $$x^2 + y^2 + z^2 = 2007^3$$?
