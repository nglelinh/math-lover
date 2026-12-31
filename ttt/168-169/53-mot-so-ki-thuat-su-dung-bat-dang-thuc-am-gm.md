---
layout: ttt_article
title: "Một số kĩ thuật sử dụng bất đẳng thức AM-GM"
slug: "53-mot-so-ki-thuat-su-dung-bat-dang-thuc-am-gm"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Tạ Ngọc Minh (Thị trấn Triệu Sơn, Triệu Sơn, Thanh Hóa)"
issue: "168-169"
month: 2
year: 2017
magazine_pages: "53"
lang: vi
permalink: /ttt/168-169/53-mot-so-ki-thuat-su-dung-bat-dang-thuc-am-gm/
---

*Trong bài viết này chúng tôi xin giới thiệu một số bài toán khi chứng minh có sử dụng bất đẳng thức AM-GM và cách áp dụng.*

- **Bất đẳng thức AM-GM:** Với các số không âm $$a, b, c$$ thì:
  - $$a + b \ge 2\sqrt{ab}$$. Dấu bằng xảy ra khi $$a = b$$.
  - $$a + b + c \ge 3\sqrt[3]{abc}$$. Dấu bằng xảy ra khi $$a = b = c$$.

**Bài toán 1.** Cho các số dương $$a, b, c$$ thỏa mãn $$a + b + c = 6$$. Tìm giá trị lớn nhất của biểu thức

$$P = \sqrt[3]{a + b} + \sqrt[3]{b + c} + \sqrt[3]{c + a}.$$

- **Phân tích.** *Vì có căn bậc ba nên ta nghĩ đến dùng bất đẳng thức AM-GM với 3 số, dự đoán giá trị lớn nhất đạt được khi $$a = b = c = 2$$. Khi đó $$a + b = b + c = c + a = 4$$.*

**Lời giải.** Áp dụng bất đẳng thức AM-GM ta có

$$\sqrt[3]{a + b} = \frac{\sqrt[3]{4 \cdot 4 \cdot (a + b)}}{2\sqrt[3]{2}} \le \frac{4 + 4 + (a + b)}{6\sqrt[3]{2}} = \frac{8 + (a + b)}{6\sqrt[3]{2}}.$$

Tương tự ta có

$$\sqrt[3]{b + c} \le \frac{8 + (b + c)}{6\sqrt[3]{2}}; \qquad \sqrt[3]{c + a} \le \frac{8 + (c + a)}{6\sqrt[3]{2}}.$$

Cộng theo vế các bất đẳng thức trên ta được

$$P \le \frac{24 + 2(a + b + c)}{6\sqrt[3]{2}} = 3\sqrt[3]{4}.$$

Dấu bằng xảy ra khi $$a = b = c = 2$$.

Vậy $$\max P = 3\sqrt[3]{4}$$ khi $$a = b = c = 2$$.

**Bài toán 2.** Cho các số dương $$a, b, c$$ thỏa mãn $$a^2b^2 + b^2c^2 + c^2a^2 = 12$$. Tìm giá trị lớn nhất của biểu thức

$$Q = \sqrt[3]{ab^2c^3} + \sqrt[3]{bc^2a^3} + \sqrt[3]{ca^2b^3}.$$

- **Phân tích.** *Ta dự đoán $$Q$$ đạt giá trị lớn nhất khi $$a = b = c = \sqrt{2}$$.*

**Lời giải.** Áp dụng bất đẳng thức AM-GM ta có

$$\sqrt[3]{ab^2c^3} = c\sqrt[3]{ab^2} \le c \cdot \frac{a + b + b}{3} = c \cdot \frac{a + 2b}{3}.$$

Tương tự

$$\sqrt[3]{bc^2a^3} \le a \cdot \frac{b + 2c}{3}; \qquad \sqrt[3]{ca^2b^3} \le b \cdot \frac{c + 2a}{3}.$$

Cộng theo vế các bất đẳng thức trên ta được

$$\begin{aligned}
Q &\le ab + bc + ca = \frac{2ab}{2} + \frac{2bc}{2} + \frac{2ca}{2} \\
&\le \frac{4 + a^2b^2}{4} + \frac{4 + b^2c^2}{4} + \frac{4 + c^2a^2}{4} \\
&= \frac{12 + a^2b^2 + b^2c^2 + c^2a^2}{4} = 6.
\end{aligned}$$

Dấu bằng xảy ra khi $$a = b = c = \sqrt{2}$$.

Vậy $$\max Q = 6$$ khi $$a = b = c = \sqrt{2}$$.

**Bài toán 3.** Cho các số thực $$a, b, c$$ thỏa mãn $$a^2 + b^2 + c^2 = 48$$ với $$a, b, c \in [1; 4]$$. Tìm giá trị nhỏ nhất của biểu thức $$A = (2a + 2b - c)^3 + (2b + 2c - a)^3 + (2c + 2a - b)^3$$.

**Lời giải.** Đặt $$x = 2a + 2b - c$$; $$y = 2b + 2c - a$$; $$z = 2c + 2a - b$$.

Suy ra $$x^2 + y^2 + z^2 = 9(a^2 + b^2 + c^2) = 9 \cdot 48 = 432$$.

Vì $$a, b, c \in [1; 4]$$ nên $$x, y, z > 0$$.

Áp dụng bất đẳng thức AM-GM ta có

$$2x^3 + 12^3 = x^3 + x^3 + 12^3 \ge 3\sqrt[3]{x^3 \cdot x^3 \cdot 12^3} = 36x^2.$$

Tương tự $$2y^3 + 12^3 \ge 36y^2$$; $$2z^3 + 12^3 \ge 36z^2$$.

Cộng theo vế các bất đẳng thức trên ta được

$$2A \ge 36(x^2 + y^2 + z^2) - 3 \cdot 12^3 = 36 \cdot 432 - 3 \cdot 12^3 = 10368 \Rightarrow A \ge 5184.$$

Dấu bằng xảy ra khi $$x = y = z = 12$$ hay $$a = b = c = 4$$.

Vậy $$\min A = 5184$$ khi $$a = b = c = 4$$.

**Bài toán 4.** Cho các số dương $$x, y, z$$ thỏa mãn $$x + y + z + 2 = xyz$$. Chứng minh rằng

$$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} \ge \frac{3}{2}.$$

**Lời giải.** Đặt $$a = \dfrac{1}{x}$$, $$b = \dfrac{1}{y}$$, $$c = \dfrac{1}{z}$$.

Bài toán trở thành: Cho $$a, b, c$$ dương thỏa mãn $$ab + bc + ca + 2abc = 1$$. Chứng minh rằng $$a + b + c \ge \dfrac{3}{2}$$.

Ta có $$(a - b)^2 + (b - c)^2 + (c - a)^2 \ge 0$$ nên

$$(a + b + c)^2 \ge 3(ab + bc + ca).$$

Áp dụng bất đẳng thức AM-GM ta có

$$
\left(\frac{a + b + c}{3}\right)^3 \ge abc
$$

$$
\Rightarrow \frac{(a + b + c)^2}{3} + 2\left(\frac{a + b + c}{3}\right)^3 \ge ab + bc + ca + 2abc = 1
$$

$$
\Leftrightarrow \frac{1}{27}\left(a + b + c - \frac{3}{2}\right)\left[2(a + b + c)^2 + 12(a + b + c) + 18\right] \ge 0
$$

$$
\Leftrightarrow a + b + c \ge \frac{3}{2}.
$$

Dấu bằng xảy ra khi

$$
a = b = c = \frac{1}{2} \Leftrightarrow x = y = z = 2.
$$

**Bài toán 5.** Cho các số dương $$a, b, c$$ thỏa mãn $$a^2 + b^2 + c^2 + (a + b + c)^2 \le 4$$. Chứng minh rằng

$$
\frac{ab + 1}{(a + b)^2} + \frac{bc + 1}{(b + c)^2} + \frac{ca + 1}{(c + a)^2} \ge 3.
$$

**Lời giải.** Ta có

$$
a^2 + b^2 + c^2 + (a + b + c)^2 \le 4 \Leftrightarrow a^2 + b^2 + c^2 + ab + bc + ca \le 2.
$$

Do đó

$$
\begin{aligned}
\frac{ab + 1}{(a + b)^2} &= \frac{1}{2} \cdot \frac{2ab + 2}{(a + b)^2} \\
&\ge \frac{1}{2} \cdot \frac{2ab + a^2 + b^2 + c^2 + ab + bc + ca}{(a + b)^2} \\
&= \frac{1}{2} \cdot \frac{(a + b)^2 + (c + a)(c + b)}{(a + b)^2} = \frac{1}{2} + \frac{(c + a)(c + b)}{2(a + b)^2}. \tag{1}
\end{aligned}
$$

Chứng minh tương tự ta được

$$
\frac{bc + 1}{(b + c)^2} \ge \frac{1}{2} + \frac{(a + b)(a + c)}{2(b + c)^2}; \tag{2}
$$

$$
\frac{ca + 1}{(c + a)^2} \ge \frac{1}{2} + \frac{(b + a)(b + c)}{2(a + c)^2}. \tag{3}
$$

Cộng theo vế của (1), (2), (3) ta được

$$
\frac{ab + 1}{(a + b)^2} + \frac{bc + 1}{(b + c)^2} + \frac{ca + 1}{(c + a)^2} \ge \frac{3}{2} + \frac{(c + a)(c + b)}{2(a + b)^2} + \frac{(a + b)(a + c)}{2(b + c)^2} + \frac{(b + a)(b + c)}{2(a + c)^2}. \tag{4}
$$

Áp dụng bất đẳng thức AM-GM ta có

$$
\frac{(c + a)(c + b)}{(a + b)^2} + \frac{(a + b)(a + c)}{(b + c)^2} + \frac{(b + a)(b + c)}{(a + c)^2} \ge 3\sqrt[3]{\frac{(c + a)(c + b)}{(a + b)^2} \cdot \frac{(a + b)(a + c)}{(b + c)^2} \cdot \frac{(b + a)(b + c)}{(a + c)^2}} = 3. \tag{5}
$$

Từ (4), (5) suy ra đpcm.

Dấu bằng xảy ra khi $$a = b = c = \frac{1}{\sqrt{3}}$$.

**Bài toán 6.** Cho các số dương $$a, b, c$$ thỏa mãn $$abc = 1$$. Chứng minh rằng

$$
(a^2 + b^2 + c^2)^3 \ge 9(a^3 + b^3 + c^3).
$$

- **Phân tích.** Ta sẽ đưa bất đẳng thức cần chứng minh về hai vế cùng bậc

$$
(a^2 + b^2 + c^2)^3 \ge 9abc(a^3 + b^3 + c^3).
$$

**Lời giải.** Áp dụng bất đẳng thức AM-GM ta có

$$
\begin{aligned}
9abc(a^3 + b^3 + c^3) &= 27 ab \cdot ac \cdot \frac{a^3 + b^3 + c^3}{3a} \\
&\le \left(ab + ac + \frac{a^3 + b^3 + c^3}{3a}\right)^3 \\
&= \left(ab + bc + ca + \frac{a^3 + b^3 + c^3 - 3abc}{3a}\right)^3 \\
&= \left(ab + bc + ca + \frac{(a + b + c)(a^2 + b^2 + c^2 - ab - ac - bc)}{3a}\right)^3.
\end{aligned}
$$

Ta sẽ chứng minh

$$
ab + bc + ca + \frac{(a + b + c)(a^2 + b^2 + c^2 - ab - ac - bc)}{3a} \le a^2 + b^2 + c^2. \tag{1}
$$

Ta có

$$
(1) \Leftrightarrow (a^2 + b^2 + c^2 - ab - ac - bc)\left(\frac{2a - b - c}{3a}\right) \ge 0. \tag{2}
$$

Ta lại có

$$
a^2 + b^2 + c^2 - ab - ac - bc = \frac{(a - b)^2 + (b - c)^2 + (c - a)^2}{2} \ge 0.
$$

Do đó nếu giả sử $$a = \max\{a, b, c\}$$ thì (2) luôn đúng.

Suy ra đpcm.

Dấu bằng xảy ra khi $$a = b = c = 1$$.

**Bài toán 7.** Cho các số dương $$a, b, c$$ thỏa mãn $$a + b + c = 3$$. Chứng minh rằng

$$
\frac{a}{1 + b^2} + \frac{b}{1 + c^2} + \frac{c}{1 + a^2} \ge \frac{3}{2}.
$$

- **Phân tích.** Nếu áp dụng ngay bất đẳng thức AM-GM thì $$\frac{a}{1 + b^2} + \frac{b}{1 + c^2} + \frac{c}{1 + a^2} \le \frac{a}{2b} + \frac{b}{2c} + \frac{c}{2a}$$. Mà vế phải của bất đẳng thức này không nhỏ hơn $$\frac{3}{2}$$ nên ta nghĩ đến kĩ thuật dùng bất đẳng thức AM-GM ngược dấu như sau

$$
-\frac{1}{1 + a^2} \ge -\frac{1}{2a}.
$$

**Lời giải.** Áp dụng bất đẳng thức AM-GM ta có

$$
\frac{a}{1 + b^2} = \frac{a(1 + b^2) - ab^2}{1 + b^2} = a - \frac{ab^2}{1 + b^2} \ge a - \frac{ab^2}{2b} = a - \frac{ab}{2}.
$$

Chứng minh tương tự ta được

$$
\frac{b}{1 + c^2} \ge b - \frac{bc}{2}; \quad \frac{c}{1 + a^2} \ge c - \frac{ac}{2}.
$$

Cộng theo vế các bất đẳng thức trên ta được

$$
\frac{a}{1 + b^2} + \frac{b}{1 + c^2} + \frac{c}{1 + a^2} \ge a + b + c - \frac{ab + bc + ca}{2} = 3 - \frac{ab + bc + ca}{2}. \tag{1}
$$

Ta lại có

$$
\frac{ab + bc + ca}{2} \le \frac{(a + b + c)^2}{2 \cdot 3} = \frac{3^2}{2 \cdot 3} = \frac{3}{2}. \tag{2}
$$

Từ (1), (2) suy ra đpcm.

Dấu bằng xảy ra khi $$a = b = c = 1$$.

**Bài toán 8.** Cho các số dương $$x, y, z$$ thỏa mãn $$x + y + z = 3$$. Tìm giá trị nhỏ nhất của biểu thức

$$
P = \frac{x^2}{x + y^2} + \frac{y^2}{y + z^2} + \frac{z^2}{z + x^2}.
$$

**Lời giải.** Áp dụng bất đẳng thức AM-GM ta có

$$
\frac{x^2}{x + y^2} = \frac{x(x + y^2) - xy^2}{x + y^2} = x - \frac{xy^2}{x + y^2} \ge x - \frac{xy^2}{2\sqrt{xy^2}} = x - \frac{y\sqrt{x}}{2}. \tag{1}
$$

Tương tự

$$
\frac{y^2}{y + z^2} \ge y - \frac{z\sqrt{y}}{2}; \tag{2}
$$

$$
\frac{z^2}{z + x^2} \ge z - \frac{x\sqrt{z}}{2}. \tag{3}
$$

Cộng theo vế của (1), (2) và (3) ta có

$$
P = \frac{x^2}{x + y^2} + \frac{y^2}{y + z^2} + \frac{z^2}{z + x^2} \ge (x + y + z) - \frac{y\sqrt{x} + z\sqrt{y} + x\sqrt{z}}{2} = 3 - \frac{y\sqrt{x} + z\sqrt{y} + x\sqrt{z}}{2}. \tag{*}
$$

Áp dụng bất đẳng thức AM-GM ta có

$$
y\sqrt{x} = \sqrt{xy \cdot y} \le \frac{xy + y}{2}. \tag{4}
$$

Tương tự ta có

$$
z\sqrt{y} \le \frac{yz + z}{2}; \tag{5}
$$

$$
x\sqrt{z} \le \frac{xz + x}{2}. \tag{6}
$$

Cộng theo vế của (4), (5), (6) ta có

$$
\begin{aligned}
y\sqrt{x} + z\sqrt{y} + x\sqrt{z} &\le \frac{(x + y + z) + (xy + yz + zx)}{2} \\
&= \frac{3 + (xy + yz + zx)}{2} = \frac{9 + 3(xy + yz + zx)}{6} \\
&\le \frac{9 + (x + y + z)^2}{6} = \frac{9 + 3^2}{6} = 3. \tag{7}
\end{aligned}
$$

Từ (\*) và (7) suy ra $$P \ge 3 - \frac{3}{2} = \frac{3}{2}$$.

Dấu bằng xảy ra khi $$x = y = z = 1$$.

Vậy $$\min P = \frac{3}{2}$$ khi $$x = y = z = 1$$.

## Bài tập

**Bài 1.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$a^2 + b^2 + c^2 = 3$$. Tìm giá trị lớn nhất của biểu thức

$$
P = \frac{a^3}{\sqrt{b^2 + 3}} + \frac{b^3}{\sqrt{c^2 + 3}} + \frac{c^3}{\sqrt{a^2 + 3}}.
$$

**Bài 2.** Cho các số dương $$x, y, z$$ thỏa mãn $$x + y + z = xyz$$. Chứng minh rằng

$$
(x + y + z)xyz \ge 4(xy + yz + zx).
$$

**Bài 3.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$a + b + c = 3abc$$. Tìm giá trị lớn nhất của biểu thức

$$
Q = \frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}.
$$

**Bài 4.** Cho các số thực dương $$a, b, c, d$$ thỏa mãn $$a + b + c + d = 3$$. Tìm giá trị lớn nhất của biểu thức

$$
A = \frac{a}{1 + b^2} + \frac{b}{1 + c^2} + \frac{c}{1 + d^2} + \frac{d}{1 + a^2}.
$$

**Bài 5.** Cho các số thực dương $$a, b, c, d$$ thỏa mãn $$a + b + c + d = 4$$. Tìm giá trị lớn nhất của biểu thức

$$
B = \frac{a}{1 + b^2c} + \frac{b}{1 + c^2d} + \frac{c}{1 + d^2a} + \frac{d}{1 + a^2b}.
$$

**Bài 6.** Cho các số dương $$x, y, z$$. Tìm giá trị lớn nhất của biểu thức

$$
M = \frac{\sqrt{yz}}{x + 2\sqrt{yz}} + \frac{\sqrt{zx}}{y + 2\sqrt{zx}} + \frac{\sqrt{xy}}{z + 2\sqrt{xy}}.
$$
