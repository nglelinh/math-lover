---
layout: ttt_article
title: "Suy nghĩ từ một bài toán thi học sinh giỏi"
issue: "176-177"
section: "Bạn đọc phát hiện"
author: "Trương Quang An (GV. THCS Nghĩa Thắng, Tư Nghĩa, Quảng Ngãi)"
pages: "41–42"
order: 41
---

*Trong đề thi học sinh giỏi lớp 9 tỉnh Vĩnh Phúc, năm học 2016–2017 có bài toán sau.*

**Bài toán 1.** Cho các số dương $$a, b, c$$ thỏa mãn $$ab + bc + ca = abc$$. Chứng minh rằng

$$
(a + b - c - 1)(b + c - a - 1)(c + a - b - 1) \le 8.
$$

*Trước hết ta xét bài toán quen thuộc sau:*

**Bài toán 2.** Cho các số dương $$x, y, z$$ thỏa mãn $$xyz = 1$$. Tìm giá trị lớn nhất của biểu thức

$$
P = \frac{1}{x^3 + y^3 + 1} + \frac{1}{y^3 + z^3 + 1} + \frac{1}{x^3 + z^3 + 1}.
$$

**Lời giải.** Ta có $$(x - y)^2 \ge 0 \Rightarrow x^2 + y^2 \ge 2xy$$.

Do đó

$$
x^3 + y^3 + 1 = (x + y)(x^2 - xy + y^2) + xyz \ge (x + y)(2xy - xy) + xyz = xy(x + y + z). \quad (1)
$$

Chứng minh tương tự ta có

$$
y^3 + z^3 + 1 \ge yz(x + y + z). \quad (2)
$$

$$
z^3 + x^3 + 1 \ge xz(x + y + z). \quad (3)
$$

Cộng theo vế của $$(1)$$, $$(2)$$ và $$(3)$$ ta được

$$
P \le \frac{1}{xy(x + y + z)} + \frac{1}{yz(x + y + z)} + \frac{1}{xz(x + y + z)} = \frac{x + y + z}{xyz(x + y + z)} = \frac{1}{xyz} = 1.
$$

Vậy $$\max P = 1$$ khi $$x = y = z = 1$$.

**Bài toán 3.** Cho các số dương $$a, b, c$$ thỏa mãn $$abc = 1$$. Tìm giá trị lớn nhất của biểu thức

$$
P = \frac{1}{a + b + 1} + \frac{1}{b + c + 1} + \frac{1}{c + a + 1}.
$$

**Hướng dẫn.** Ta đặt $$a = x^3$$; $$b = y^3$$; $$c = z^3$$ thì $$xyz = 1$$. Khi đó bài toán 3 đưa về bài toán 2.

## Trở lại bài toán 1

### Cách 1

Đặt

$$
\begin{cases} a + b - c - 1 = 2z^3 \\ c + b - a - 1 = 2x^3 \\ a + c - b - 1 = 2y^3 \end{cases} \Rightarrow \begin{cases} a = y^3 + z^3 + 1 \\ b = x^3 + z^3 + 1 \\ c = y^3 + x^3 + 1 \end{cases}
$$

Ta có

$$
ab + bc + ca = abc \Rightarrow \frac{1}{a} + \frac{1}{b} + \frac{1}{c} = 1
$$

$$
\Rightarrow \frac{1}{y^3 + z^3 + 1} + \frac{1}{x^3 + z^3 + 1} + \frac{1}{y^3 + x^3 + 1} = 1.
$$

Ta lại có

$$
(a + b - c - 1)(b + c - a - 1)(c + a - b - 1) \le 8 \Leftrightarrow x^3y^3z^3 \le 1 \Leftrightarrow xyz \le 1. \quad (*)
$$

Vì $$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} = 1$$ nên $$a; b; c > 1$$.

Mặt khác

$$
\begin{cases} x^3 + y^3 = c - 1 > 0 \\ z^3 + y^3 = a - 1 > 0 \\ x^3 + z^3 = b - 1 > 0 \end{cases}
$$

Do đó trong 3 số $$x, y, z$$ có không quá 1 số nhỏ hơn 0.

- Nếu trong 3 số $$x, y, z$$ có 1 số âm và hai số còn lại dương thì bất đẳng thức $$(*)$$ đúng.
- Nếu $$x, y, z > 0$$, giả sử $$xyz > 1$$ thì

$$
xyz(x + y) + z > x + y + z. \quad (4)
$$

Mặt khác

$$
xy(x + y) + 1 \le x^3 + y^3 + 1 \Rightarrow z\left[xy(x + y) + 1\right] \le z(x^3 + y^3 + 1)
$$

$$
\Rightarrow xyz(x + y) + z < z(x^3 + y^3 + 1). \quad (5)
$$

Từ $$(4)$$ và $$(5)$$ suy ra

$$
z(x^3 + y^3 + 1) > x + y + z \Rightarrow \frac{1}{x^3 + y^3 + 1} < \frac{z}{x + y + z}. \quad (6)
$$

Chứng minh tương tự ta được

$$
\frac{1}{x^3 + z^3 + 1} < \frac{y}{x + y + z}, \quad (7)
$$

$$
\frac{1}{y^3 + z^3 + 1} < \frac{x}{x + y + z}. \quad (8)
$$

Từ $$(6)$$, $$(7)$$ và $$(8)$$ suy ra

$$
1 = \frac{1}{y^3 + z^3 + 1} + \frac{1}{x^3 + z^3 + 1} + \frac{1}{y^3 + x^3 + 1} < \frac{x}{x + y + z} + \frac{y}{x + y + z} + \frac{z}{x + y + z} = 1.
$$

Do đó điều giả sử là sai.

Vậy $$(a + b - c - 1)(b + c - a - 1)(c + a - b - 1) \le 8$$.

Đẳng thức xảy ra khi $$a = b = c = 3$$.

**Nhận xét.** *Qua bài toán trên chúng ta thấy mối liên hệ giữa các bài toán với nhau. Nhiều khi ta tìm được lời giải dựa vào lời giải của các bài toán quen thuộc khác.*

### Cách 2

Đặt

$$
\begin{cases} a - 1 = x \\ b - 1 = y \\ c - 1 = z \end{cases} \Rightarrow x, y, z > 0.
$$

Ta có

$$
ab + bc + ac = abc \Rightarrow (x + 1)(y + 1) + (z + 1)(y + 1) + (x + 1)(z + 1) = (x + 1)(y + 1)(z + 1)
$$

$$
\Rightarrow x + y + z + 2 = xyz. \quad (9)
$$

Theo bất đẳng thức AM-GM ta có

$$
abc = ab + bc + ac \ge 3\sqrt[3]{(abc)^2} \Rightarrow (abc)^3 \ge 27(abc)^2 \Rightarrow abc \ge 27.
$$

Do đó

$$
x + y + z = (a - 1) + (b - 1) + (c - 1) = (a + b + c) - 3 \ge 3\sqrt[3]{abc} - 3 \ge 3\sqrt[3]{27} - 3 = 6. \quad (10)
$$

Mặt khác từ $$(9)$$ và $$(10)$$ suy ra $$x + y + z \ge 6$$

$$
\Rightarrow xyz = (x + y + z) + 2 \le \frac{4(x + y + z)}{3} \Rightarrow \frac{xyz}{x + y + z} \le \frac{4}{3}.
$$

Ta sẽ chứng minh

$$
\frac{xyz}{x + y + z}\sqrt{\frac{27xyz}{x + y + z}} \ge (x + y - z)(z + y - x)(x + z - y)
$$

$$
\Leftrightarrow 27x^3y^3z^3 \ge (x + y + z)^3(x + y - z)^2(z + y - x)^2(x + z - y)^2. \quad (11)
$$

Đặt $$m = x + y - z$$; $$n = z + y - x$$; $$p = x + z - y$$.

Ta có $$m + p = 2x$$; $$n + m = 2y$$; $$p + n = 2z$$.

Bất đẳng thức $$(11)$$ viết lại thành

$$
27(m + n)^3(n + p)^3(m + p)^3 \ge 512m^2n^2p^2(m + n + p)^3. \quad (13)
$$

Theo bất đẳng thức AM-GM ta có

$$
m^2n + m^2p + mn^2 + n^2p + mp^2 + np^2 \ge 6mnp
$$

$$
\Rightarrow 9(m + n)(n + p)(m + p) \ge 8(m + n + p)(mn + np + mp). \quad (14)
$$

$$
(mn + np + mp)^3 \ge 27m^2n^2p^2. \quad (15)
$$

Từ $$(15)$$ suy ra

$$
(m + n + p)^3(mn + np + mp)^3 \ge 27m^2n^2p^2(m + n + p)^3. \quad (16)
$$

Từ $$(14)$$ và $$(16)$$ suy ra $$(13)$$ đúng.

Vậy $$(a + b - c - 1)(b + c - a - 1)(c + a - b - 1) \le 8$$.

Đẳng thức xảy ra khi $$a = b = c = 3$$.
