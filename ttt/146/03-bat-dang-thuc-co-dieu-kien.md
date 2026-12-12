---
layout: ttt_article
title: "Bất đẳng thức có điều kiện"
slug: "03-bat-dang-thuc-co-dieu-kien"
section: "Học ra sao? Giải toán thế nào?"
author: "Nguyễn Thu Thủy (HS. 9A5 THCS Nguyễn Đăng Đạo, TP. Bắc Ninh, Bắc Ninh)"
issue: 146
month: 4
year: 2015
magazine_pages: "6–7"
lang: vi
permalink: /ttt/146/03-bat-dang-thuc-co-dieu-kien/
---

*Bất đẳng thức và cực trị là dạng toán thường xuất hiện trong các kì thi học sinh giỏi, thi vào THPT, thi vào Cao đẳng và Đại học. Trong quá trình học toán tôi đã gặp những bài toán hay với những lời giải rất thú vị. Sau đây chúng ta sẽ cùng giải một số bài bất đẳng thức có điều kiện thường gặp.*

**Bài toán 1.** Cho $$a \ge 3$$, tìm giá trị nhỏ nhất của $$P = a + \dfrac{1}{a}$$.

**Lời giải.** Ta dự đoán $$P$$ đạt giá trị nhỏ nhất khi $$a = 3$$. Từ đó ta có lời giải sau.

Vì $$a \ge 3$$ và áp dụng bất đẳng thức AM-GM ta có

$$
P = a + \frac{1}{a} = a + \frac{9}{a} - \frac{8}{a} \ge 2\sqrt{a \cdot \frac{9}{a}} - \frac{8}{a} \ge 6 - \frac{8}{3} = \frac{10}{3}.
$$

Dấu "$$=$$" xảy ra khi $$a = 3$$.

Vậy $$\operatorname{Min} P = \dfrac{10}{3}$$ khi $$a = 3$$.

**Bài toán 2.** Cho $$x, y, z > 0$$ thỏa mãn $$xyz = 1$$. Chứng minh rằng

$$
P = \frac{\sqrt{1 + x^3 + y^3}}{xy} + \frac{\sqrt{1 + y^3 + z^3}}{yz} + \frac{\sqrt{1 + z^3 + x^3}}{zx} \ge 3\sqrt{3}.
$$

**Lời giải.** Áp dụng bất đẳng thức AM-GM ta có

$$
1 + x^3 + y^3 \ge 3\sqrt[3]{1 \cdot x^3 \cdot y^3} = 3xy
$$

$$
\Rightarrow \frac{\sqrt{1 + x^3 + y^3}}{xy} \ge \frac{\sqrt{3xy}}{xy} = \frac{\sqrt{3}}{\sqrt{xy}}.
$$

Chứng minh tương tự rồi cộng theo vế các bất đẳng thức đó ta được

$$
\begin{aligned}
P &\ge \sqrt{3}\left(\frac{1}{\sqrt{xy}} + \frac{1}{\sqrt{yz}} + \frac{1}{\sqrt{zx}}\right) \\
&= \sqrt{3}\,\frac{\sqrt{x} + \sqrt{y} + \sqrt{z}}{\sqrt{xyz}} = \sqrt{3}\left(\sqrt{x} + \sqrt{y} + \sqrt{z}\right) \\
&\ge \sqrt{3}\cdot 3\sqrt[3]{\sqrt{x}\cdot\sqrt{y}\cdot\sqrt{z}} = 3\sqrt{3}.
\end{aligned}
$$

**Bài toán 3.** Cho $$a, b, c > 0$$ thỏa mãn $$a + b + c \ge 6$$. Tìm giá trị nhỏ nhất của

$$
P = 5a + 6b + 7c + \frac{1}{a} + \frac{8}{b} + \frac{27}{c}.
$$

**Lời giải.** Vì $$a + b + c \ge 6$$ nên áp dụng bất đẳng thức AM-GM ta có

$$
\begin{aligned}
P &= \left(a + \frac{1}{a}\right) + \left(2b + \frac{8}{b}\right) + \left(3c + \frac{27}{c}\right) \\
&\quad {}+ 4(a + b + c) \ge 2 + 8 + 18 + 4\cdot 6 = 24.
\end{aligned}
$$

Dấu "$$=$$" xảy ra khi $$a = 1, b = 2, c = 3$$.

Vậy $$\operatorname{Min} P = 24$$ khi $$a = 1, b = 2, c = 3$$. *(Ghi chú bản in: tổng đúng ở dòng trên là $$2 + 8 + 18 + 24 = 52$$.)*

**Bài toán 4.** Cho các số thực $$a, b, c \in [0, 1]$$. Chứng minh rằng

$$
2(a^3 + b^3 + c^3) \le 3 + a^2b + b^2c + c^2a.
$$

**Lời giải.** Vì $$a, b, c \in [0, 1]$$ nên

$$
\begin{aligned}
&(1 - a^2)(1 - b) + (1 - b^2)(1 - c) + (1 - c^2)(1 - a) \ge 0 \\
&\Leftrightarrow 3 + (a^2b + b^2c + c^2a) - (a^2 + b^2 + c^2) - (a + b + c) \ge 0 \\
&\Leftrightarrow 3 + a^2b + b^2c + c^2a \ge a^2 + b^2 + c^2 + a + b + c.
\end{aligned}
$$

Mà $$a, b, c \in [0, 1]$$ nên

$$
a^2 + b^2 + c^2 + a + b + c \ge 2(a^3 + b^3 + c^3).
$$

Suy ra đpcm.

## Bài tập áp dụng

*Chúng mình cùng tìm hướng giải các bài tập sau nhé*

**Bài 1.** Cho các số thực $$x, y, z$$ thỏa mãn $$x^2 + y^2 + z^2 = 2$$. Chứng minh rằng $$x + y + z \le xyz + 2$$.

**Bài 2.** Cho $$x, y$$ thỏa mãn $$x, y \ge 0$$ và $$x^2 + y^2 = 1$$. Tìm giá trị lớn nhất, giá trị nhỏ nhất của $$P = x^3 + y^3$$.

**Bài 3.** Cho các số thực $$x, y$$ khác $$0$$ thỏa mãn $$(x + y)xy = x^2 - xy + y^2$$. Tìm giá trị lớn nhất của $$A = \dfrac{1}{x^3} + \dfrac{1}{y^3}$$.

**Bài 4.** Các số thực $$a, b, c \in [-1, 2]$$ thỏa mãn $$a^2 + b^2 + c^2 = 6$$. Chứng minh rằng $$a + b + c \ge 0$$.

**Bài 5.** Cho các số thực dương $$x, y$$ thỏa mãn $$\dfrac{2}{x} + \dfrac{3}{y} = 6$$. Tìm giá trị nhỏ nhất của $$P = x + y$$.

**Bài 6.** Cho $$a, b > 0$$ và $$a + b \le 1$$. Tìm giá trị nhỏ nhất của $$S = ab + \dfrac{1}{ab}$$.

**Bài 7.** Cho các số thực $$x, y$$ thỏa mãn $$x^2 + y^2 = 25$$. Chứng minh rằng $$\lvert 3x + 4y \rvert \le 25$$.

**Bài 8.** Cho $$x, y, z > 0$$ thỏa mãn $$4x + 9y + 16z = 49$$. Tìm giá trị nhỏ nhất của $$T = \dfrac{1}{x} + \dfrac{25}{y} + \dfrac{64}{z}$$.
