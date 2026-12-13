---
layout: ttt_article
title: "Bất đẳng thức và cực trị trong đề thi tuyển sinh lớp 10 chuyên năm học 2019 - 2020"
issue: "200-201"
section: "Vượt vũ môn"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
pages: "50-53"
order: 500
---

Bất đẳng thức và cực trị đại số là vấn đề hay và khó, thường gặp trong các kì thi chọn học sinh giỏi lớp 9 và thi vào lớp 10 chuyên toán THPT. Bài viết này chúng tôi xin được giới thiệu cùng bạn đọc một số bài toán bất đẳng thức và cực trị đại số qua kì thi tuyển sinh vào lớp 10 chuyên toán năm học 2019 - 2020.

**Bài toán 1.** Cho các số dương $$x, y, z$$ thỏa mãn $$xyz = \frac{1}{2}$$. Chứng minh rằng

$$
\frac{yz}{x^2(y + z)} + \frac{zx}{y^2(z + x)} + \frac{xy}{z^2(x + y)} \ge xy + yz + zx.
$$

*(Đề thi vào lớp 10 chuyên toán, tỉnh Bình Thuận)*

**Lời giải.** Áp dụng bất đẳng thức AM-GM cho hai số dương ta có

$$
\frac{yz}{x^2(y + z)} + \frac{y + z}{4yz} \ge 2\sqrt{\frac{yz}{x^2(y + z)} \cdot \frac{y + z}{4yz}}
$$

$$
\Leftrightarrow \frac{yz}{x^2(y + z)} + \frac{1}{4}\left(\frac{1}{y} + \frac{1}{z}\right) \ge \frac{1}{x}. \quad (1)
$$

Tương tự

$$
\frac{zx}{y^2(z + x)} + \frac{1}{4}\left(\frac{1}{z} + \frac{1}{x}\right) \ge \frac{1}{y}. \quad (2)
$$

$$
\frac{xy}{z^2(x + y)} + \frac{1}{4}\left(\frac{1}{x} + \frac{1}{y}\right) \ge \frac{1}{z}. \quad (3)
$$

Cộng vế với vế (1); (2); (3) ta được

$$
\frac{yz}{x^2(y + z)} + \frac{zx}{y^2(z + x)} + \frac{xy}{z^2(x + y)} \ge \frac{1}{2}\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) = xyz\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) = xy + yz + zx.
$$

**Bài toán 2.** Cho $$a, b, c$$ là các số thực dương thỏa mãn $$ab + bc + ca = 1$$. Chứng minh rằng

$$
a\sqrt{b^2 + 1} + b\sqrt{c^2 + 1} + c\sqrt{a^2 + 1} \ge 2.
$$

*(Đề thi vào 10 chuyên toán, tỉnh Phú Yên)*

**Lời giải.** Áp dụng các bất đẳng thức quen thuộc $$x^2 + y^2 \ge 2xy$$; $$a^2 + b^2 + c^2 \ge ab + bc + ca$$.

Ta có

$$
\begin{aligned}
\left(a\sqrt{b^2 + 1} + b\sqrt{c^2 + 1} + c\sqrt{a^2 + 1}\right)^2 &= a^2(b^2 + 1) + b^2(c^2 + 1) + c^2(a^2 + 1) \\
&\quad + 2\left(ab\sqrt{(b^2 + 1)(c^2 + 1)} + bc\sqrt{(c^2 + 1)(a^2 + 1)} + ca\sqrt{(b^2 + 1)(a^2 + 1)}\right) \\
&= a^2b^2 + b^2c^2 + c^2a^2 + a^2 + b^2 + c^2 \\
&\quad + 2\left(ab\sqrt{b^2c^2 + b^2 + c^2 + 1} + bc\sqrt{c^2a^2 + c^2 + a^2 + 1} + ca\sqrt{b^2a^2 + b^2 + a^2 + 1}\right) \\
&\ge a^2b^2 + b^2c^2 + c^2a^2 + a^2 + b^2 + c^2 \\
&\quad + 2\left(ab\sqrt{b^2c^2 + 2bc + 1} + bc\sqrt{c^2a^2 + 2ca + 1} + ca\sqrt{b^2a^2 + 2ab + 1}\right) \\
&= a^2b^2 + b^2c^2 + c^2a^2 + a^2 + b^2 + c^2 + 2\left[ab(bc + 1) + bc(ca + 1) + ca(ab + 1)\right] \\
&= (ab + bc + ca)^2 + (a^2 + b^2 + c^2) + 2(ab + bc + ca) \\
&\ge (ab + bc + ca)^2 + 3(ab + bc + ca) = 1^2 + 3 \cdot 1 = 4.
\end{aligned}
$$

Do đó $$a\sqrt{b^2 + 1} + b\sqrt{c^2 + 1} + c\sqrt{a^2 + 1} \ge 2$$.

Đẳng thức xảy ra khi $$a = b = c = \frac{\sqrt{3}}{3}$$.

**Bài toán 3.** Cho $$a, b, c$$ là các số thực thỏa mãn điều kiện $$a + b + c = 10$$. Tìm giá trị nhỏ nhất của $$M = a^2 + b^2 + c^2$$.

*(Đề thi vào 10 chuyên toán, tỉnh Lâm Đồng)*

**Lời giải.** Ta có

$$
\left(a - \frac{10}{3}\right)^2 + \left(b - \frac{10}{3}\right)^2 + \left(c - \frac{10}{3}\right)^2 \ge 0
$$

$$
\Leftrightarrow a^2 + b^2 + c^2 \ge \frac{20}{3}(a + b + c) - \frac{100}{3} = \frac{20}{3} \cdot 10 - \frac{100}{3} = \frac{100}{3}.
$$

Do đó $$M = a^2 + b^2 + c^2 \ge \frac{100}{3}$$.

Đẳng thức xảy ra khi $$a = b = c = \frac{10}{3}$$.

**Bài toán 4.** Cho các số thực $$a, b, c$$ thỏa mãn $$\lvert a \rvert \le 1; \lvert b \rvert \le 1; \lvert c \rvert \le 1; a + b + c = 0$$. Chứng minh rằng $$a^{2018} + b^{2019} + c^{2020} \le 2$$.

*(Đề thi vào 10 chuyên toán, tỉnh Quảng Ninh)*

**Lời giải.** Ta có $$\lvert a \rvert \le 1; \lvert b \rvert \le 1; \lvert c \rvert \le 1$$.

Suy ra

$$
(a + 1)(b + 1)(c + 1) + (1 - a)(1 - b)(1 - c) \ge 0 \Leftrightarrow -2(ab + bc + ca) \le 2.
$$

Do đó

$$
a^2 + b^2 + c^2 = (a + b + c)^2 - 2(ab + bc + ca) \le 2.
$$

Mặt khác theo giả thiết thì $$\lvert a \rvert \le 1; \lvert b \rvert \le 1; \lvert c \rvert \le 1$$.

Suy ra $$a^{2018} \le a^2; b^{2019} \le b^2; c^{2020} \le c^2$$.

Do đó $$a^{2018} + b^{2019} + c^{2020} \le a^2 + b^2 + c^2 \le 2$$.

Đẳng thức xảy ra khi $$a = 0; b = 1; c = -1$$.

**Bài toán 5.** Chứng minh rằng

$$
(x + y + z)^3 + 9xyz \ge 4(x + y + z)(xy + yz + zx),
$$

với $$x, y, z$$ là các số thực không âm.

*(Đề thi vào 10 chuyên toán, tỉnh Tây Ninh)*

**Lời giải.** Do vai trò $$x, y, z$$ như nhau, không mất tính tổng quát, giả sử $$x \ge y \ge z \ge 0$$.

Ta có

$$
\begin{aligned}
(x + y + z)^3 + 9xyz \ge 4(x + y + z)(xy + yz + zx) &\Leftrightarrow x^3 + y^3 + z^3 + 3xyz - x^2y - x^2z - y^2x - y^2z - z^2x - z^2y \ge 0 \\
&\Leftrightarrow x(x - y)(x - z) + y(y - x)(y - z) + z(z - x)(z - y) \ge 0 \\
&\Leftrightarrow z(z - x)(z - y) + (x - y)\left[x(x - z) - y(y - z)\right] \ge 0
\end{aligned}
$$

(luôn đúng do $$x \ge y \ge z \ge 0$$).

Suy ra đpcm.

Đẳng thức xảy ra khi $$x = y = z$$ hoặc hai trong ba số bằng nhau, số còn lại bằng $$0$$.

**Bài toán 6.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$abc = 1$$. Tìm giá trị nhỏ nhất của biểu thức

$$
P = \frac{(1 + a)^2 + b^2 + 5}{ab + a + 4} + \frac{(1 + b)^2 + c^2 + 5}{bc + b + 4} + \frac{(1 + c)^2 + a^2 + 5}{ca + c + 4}.
$$

*(Đề thi vào 10 chuyên toán, tỉnh Quảng Nam)*

**Lời giải.** Áp dụng các bất đẳng thức $$x^2 + y^2 \ge 2xy$$, $$\frac{1}{x} + \frac{1}{y} \ge \frac{4}{x + y}$$, với $$x > 0, y > 0$$ ta có

$$
\begin{aligned}
P &= \frac{a^2 + b^2 + 2a + 6}{ab + a + 4} + \frac{b^2 + c^2 + 2b + 6}{bc + b + 4} + \frac{c^2 + a^2 + 2c + 6}{ca + c + 4} \\
&\ge \frac{2ab + 2a + 6}{ab + a + 4} + \frac{2bc + 2b + 6}{bc + b + 4} + \frac{2ca + 2c + 6}{ca + c + 4} \\
&= 6 - \frac{1}{2}\left[\frac{4}{(ab + a + 1) + 3} + \frac{4}{(bc + b + 1) + 3} + \frac{4}{(ca + c + 1) + 3}\right] \\
&\ge 6 - \frac{1}{2}\left[\frac{1}{ab + a + 1} + \frac{1}{3} + \frac{1}{bc + b + 1} + \frac{1}{3} + \frac{1}{ca + c + 1} + \frac{1}{3}\right] \\
&= 6 - \frac{1}{2}\left[\left(\frac{1}{ab + a + 1} + \frac{1}{bc + b + 1} + \frac{1}{ca + c + 1}\right) + 1\right] \\
&= 6 - \frac{1}{2}\left[\left(\frac{1}{ab + a + 1} + \frac{a}{1 + ab + a} + \frac{ab}{a + 1 + ab}\right) + 1\right] \\
&= 6 - \frac{1}{2}(1 + 1) = 6 - 1 = 5.
\end{aligned}
$$

Vậy $$P_{\min} = 5$$ khi $$a = b = c = 1$$.

**Nhận xét.** Từ giả thiết $$abc = 1$$, ta chứng minh được $$\frac{1}{ab + a + 1} + \frac{1}{bc + b + 1} + \frac{1}{ca + c + 1} = 1$$. Hơn nữa, ta cũng dự đoán $$P$$ đạt giá trị nhỏ nhất là 5 khi $$a = b = c = 1$$ từ đó giúp ta có được lời giải.

**Bài toán 7.** Cho các số thực dương $$x, y, z$$ thỏa mãn $$x + y + z = 2019xyz$$. Chứng minh rằng

$$
T = \frac{x^2 + 1 + \sqrt{2019x^2 + 1}}{x} + \frac{y^2 + 1 + \sqrt{2019y^2 + 1}}{y} + \frac{z^2 + 1 + \sqrt{2019z^2 + 1}}{z} \le 2019 \cdot 2020xyz.
$$

*(Đề thi vào 10 chuyên toán, tỉnh Nam Định)*

**Lời giải.** Ta có $$x + y + z = 2019xyz \Rightarrow 2019x^2 = \frac{x^2 + xy + xz}{yz}$$.

Do đó

$$
2019x^2 + 1 = \frac{x^2 + xy + yz + zx}{yz} = \frac{(x + y)(x + z)}{yz} = \left(\frac{x}{y} + 1\right)\left(\frac{x}{z} + 1\right)
$$

$$
\Rightarrow \frac{x^2 + 1 + \sqrt{2019x^2 + 1}}{x} \le \frac{x^2 + 1 + \frac{1}{2}\left(\frac{x}{y} + 1 + \frac{x}{z} + 1\right)}{x} = x + \frac{2}{x} + \frac{1}{2}\left(\frac{1}{y} + \frac{1}{z}\right). \quad (1)
$$

Tương tự ta có

$$
\frac{y^2 + 1 + \sqrt{2019y^2 + 1}}{y} \le y + \frac{2}{y} + \frac{1}{2}\left(\frac{1}{z} + \frac{1}{x}\right); \quad (2)
$$

$$
\frac{z^2 + 1 + \sqrt{2019z^2 + 1}}{z} \le z + \frac{2}{z} + \frac{1}{2}\left(\frac{1}{x} + \frac{1}{y}\right). \quad (3)
$$

Từ (1), (2) và (3) suy ra

$$
T = \frac{x^2 + 1 + \sqrt{2019x^2 + 1}}{x} + \frac{y^2 + 1 + \sqrt{2019y^2 + 1}}{y} + \frac{z^2 + 1 + \sqrt{2019z^2 + 1}}{z} \le x + y + z + 3\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right).
$$

Mặt khác $$3(xy + yz + zx) \le (x + y + z)^2$$. Suy ra

$$
3\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) = \frac{3(xy + yz + zx)}{xyz} = \frac{2019 \cdot 3(xy + yz + zx)}{2019xyz} \le \frac{2019(x + y + z)^2}{x + y + z} = 2019(x + y + z).
$$

Do đó $$T \le 2020(x + y + z) = 2020 \cdot 2019xyz$$.

**Nhận xét.** Từ giả thiết $$x + y + z = 2019xyz$$. Suy ra

$$
\sqrt{2019x^2 + 1} = \sqrt{\left(\frac{x}{y} + 1\right)\left(\frac{x}{z} + 1\right)} \le \frac{1}{2}\left(\frac{x}{y} + \frac{x}{z} + 1\right)
$$

Kết hợp với $$(x + y + z)^2 \ge 3(xy + yz + zx)$$ giúp ta có lời giải.

**Bài toán 8.** Cho $$x, y, z$$ là các số thực thuộc đoạn $$[0; 2]$$ thỏa mãn điều kiện $$x + y + z = 3$$.

a) Chứng minh rằng $$x^2 + y^2 + z^2 < 6$$.

b) Tìm giá trị lớn nhất của biểu thức $$x^3 + y^3 + z^3 - 3xyz$$.

*(Đề thi vào 10 chuyên toán, TP. Hồ Chí Minh)*

**Lời giải.**

a) Ta có $$x, y, z \in [0; 2]$$

$$
\Rightarrow x(2 - x) + y(2 - y) + z(2 - z) \ge 0 \Rightarrow x^2 + y^2 + z^2 \le 2(x + y + z) \le 2 \cdot 3 = 6.
$$

Đẳng thức xảy ra khi $$x, y, z \in \{0; 2\}$$ và $$x + y + z = 3$$ (không thỏa mãn).

Suy ra $$x^2 + y^2 + z^2 < 6$$.

b) Ta có $$x, y, z \in [0; 2]$$

$$
\Rightarrow (2 - x)(2 - y)(2 - z) + xyz \ge 0 \Rightarrow 8 - 4(x + y + z) + 2(xy + yz + zx) \ge 0
$$

$$
\Rightarrow xy + yz + zx \ge 2(x + y + z) - 4 = 2 \cdot 3 - 4 = 2
$$

$$
\begin{aligned}
\Rightarrow P &= x^3 + y^3 + z^3 - 3xyz = (x + y + z)(x^2 + y^2 + z^2 - xy - yz - zx) \\
&= (x + y + z)\left[(x + y + z)^2 - 3(xy + yz + zx)\right] = 3\left[3^2 - 3(xy + yz + zx)\right] \le 9.
\end{aligned}
$$

Đẳng thức xảy ra khi $$(x; y; z) = (0; 1; 2)$$ và các hoán vị.

**Nhận xét.** *Lời giải bài toán trên đã áp dụng hằng đẳng thức $$x^3 + y^3 + z^3 - 3xyz = (x + y + z)(x^2 + y^2 + z^2 - xy - yz - zx)$$.*

**Bài toán 9.** Cho $$a, b$$ là hai số thực phân biệt thỏa mãn điều kiện $$a^4 - 4a = b^4 - 4b$$.

a) Chứng minh rằng $$0 < a + b < 2$$.

b) Biết rằng $$a^4 - 4a = b^4 - 4b = k > 0$$. Chứng minh rằng $$-\sqrt{k} < ab < 0$$.

*(Đề thi tuyển sinh vào lớp 10 chuyên toán, trường PTNK-ĐHQG Hồ Chí Minh)*

**Lời giải.**

a) Ta có

$$
a^4 - 4a = b^4 - 4b \Rightarrow 0 = a^4 - b^4 - 4a + 4b = (a - b)\left[(a + b)(a^2 + b^2) - 4\right].
$$

Vì $$a \ne b$$ nên $$(a + b)(a^2 + b^2) = 4$$.

Ta lại có $$a + b > 0$$ và $$a^2 + b^2 > \frac{(a + b)^2}{2}$$

$$
\Rightarrow 4 = (a + b)(a^2 + b^2) > \frac{(a + b)^3}{2} \Rightarrow (a + b)^3 < 8 \Rightarrow 0 < a + b < 2.
$$

b) Theo chứng minh trên ta có $$a^4 - 4a = b^4 - 4b = k$$

$$
\begin{aligned}
&\Rightarrow a^4 + b^4 - 4(a + b) = 2k \Leftrightarrow a^4 + b^4 - (a + b)^2(a^2 + b^2) = 2k \\
&\Leftrightarrow -ab(a^2 + ab + b^2) = k \Leftrightarrow -ab\left[\left(a + \frac{b}{2}\right)^2 + \frac{3}{4}b^2\right] = k.
\end{aligned}
$$

Mà $$k > 0$$, $$\left(a + \frac{b}{2}\right)^2 + \frac{3}{4}b^2 > 0 \Rightarrow ab < 0$$.

Ta có $$(a + b)^2 > 0 \Rightarrow a^2 + ab + b^2 > -ab$$.

Mà $$ab < 0 \Rightarrow -ab(a^2 + ab + b^2) > a^2b^2 \Rightarrow k > a^2b^2 \Rightarrow \sqrt{k} > \lvert ab \rvert = -ab \Rightarrow -\sqrt{k} < ab < 0$$.

**Bài toán 10.** Cho các số thực $$x, y$$ thay đổi. Tìm giá trị nhỏ nhất của biểu thức

$$
P = xy(x - 2)(y + 6) + 13x^2 + 4y^2 - 26x + 24y + 46.
$$

*(Đề thi tuyển sinh vào lớp 10 THPT chuyên Đại học Sư phạm Hà Nội)*

**Lời giải.** Đặt $$a = (x - 1)^2 = x^2 - 2x + 1$$, $$b = (y + 3)^2 = y^2 + 6y + 9$$. Ta có $$a \ge 0$$ và $$b \ge 0$$.

Suy ra

$$
\begin{aligned}
P &= (x^2 - 2x)(y^2 + 6y) + 13(x^2 - 2x + 1) + 4(y^2 + 6y + 9) - 3 \\
&= (a - 1)(b - 9) + 13a + 4b - 3 = ab + 4a + 3b + 6 \ge 6.
\end{aligned}
$$

Đẳng thức xảy ra khi $$a = b = 0 \Leftrightarrow x = 1$$ và $$y = -3$$.

Vậy $$P_{\min} = 6$$ khi $$x = 1$$ và $$y = -3$$.

**Bài toán 11.** Với $$x, y$$ là các số thực dương thỏa mãn điều kiện $$4x^2 + 4y^2 + 17xy + 5x + 5y \ge 1$$. Tìm giá trị nhỏ nhất của biểu thức

$$
P = 17x^2 + 17y^2 + 16xy.
$$

*(Đề thi tuyển sinh vào lớp 10 trường THPT chuyên KHTN ĐHQG Hà Nội)*

**Lời giải.** Đặt $$t = x + y$$, ta có $$xy \le \frac{(x + y)^2}{4} = \frac{t^2}{4}$$.

Do đó

$$
1 \le 4x^2 + 4y^2 + 17xy + 5x + 5y = 4(x + y)^2 + 9xy + 5(x + y) \le 4t^2 + \frac{9t^2}{4} + 5t
$$

$$
\Rightarrow \frac{25}{4}t^2 + 5t \ge 1 \Leftrightarrow \left(\frac{5}{2}t + 1\right)^2 \ge 2 \Leftrightarrow \frac{5}{2}t + 1 \ge \sqrt{2} \Leftrightarrow t \ge \frac{2}{5}(\sqrt{2} - 1).
$$

$$
\Rightarrow P = 17(x + y)^2 - 18xy \ge 17t^2 - 18 \cdot \frac{t^2}{4} = \frac{25}{2}t^2 \ge \frac{25}{2}\left[\frac{2}{5}(\sqrt{2} - 1)\right]^2 = 6 - 4\sqrt{2}.
$$

Đẳng thức xảy ra khi $$x = y = \frac{\sqrt{2} - 1}{5}$$.

Vậy giá trị nhỏ nhất của $$P = 6 - 4\sqrt{2}$$ khi $$x = y = \frac{\sqrt{2} - 1}{5}$$.

**Nhận xét.** Từ ý tưởng đặt $$t = x + y$$ ta có được $$xy \le \frac{t^2}{4}$$, từ đó kết hợp với giả thiết ta có $$t \ge \frac{2}{5}(\sqrt{2} - 1)$$, từ đó có được $$P \ge 6 - 4\sqrt{2}$$.

### Bài toán 12

**Đề bài.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \le 3$$. Tìm giá trị lớn nhất của biểu thức

$$P = \dfrac{1}{\sqrt{a^2 - ab + 3b^2 + 1}} + \dfrac{1}{\sqrt{b^2 - bc + 3c^2 + 1}} + \dfrac{1}{\sqrt{c^2 - ca + 3a^2 + 1}}.$$

*(Đề thi tuyển sinh lớp 10 chuyên toán, trường THPT chuyên Lê Quý Đôn, tỉnh Bà Rịa - Vũng Tàu)*

**Lời giải.** Ta sẽ chứng minh

$$A = \sqrt{a^2 - ab + 3b^2 + 1} \ge \dfrac{1}{4}(a + 5b + 2) \quad \text{với } a, b > 0. \quad (1)$$

Thật vậy

$$\begin{aligned}
A = \sqrt{a^2 - ab + 3b^2 + 1} \ge \dfrac{1}{4}(a + 5b + 2) &\Leftrightarrow a^2 - ab + 3b^2 + 1 \ge \dfrac{1}{16}(a + 5b + 2)^2 \\
&\Leftrightarrow 13(a - b)^2 + 10(b - 1)^2 + 2(a - 1)^2 \ge 0 \quad (\text{luôn đúng}).
\end{aligned}$$

Suy ra $$(1)$$ luôn đúng.

Kết hợp với $$\dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x + y}$$ (với $$x, y > 0$$).

Ta có

$$\begin{aligned}
P &\le \dfrac{4}{a + 5b + 2} + \dfrac{4}{b + 5c + 2} + \dfrac{4}{c + 5a + 2} \\
&\le \dfrac{1}{a + b + 2} + \dfrac{1}{4b} + \dfrac{1}{b + c + 2} + \dfrac{1}{4c} + \dfrac{1}{c + a + 2} + \dfrac{1}{4a} \\
&\le \dfrac{1}{4}\left(\dfrac{1}{a + b} + \dfrac{1}{2} + \dfrac{1}{b + c} + \dfrac{1}{2} + \dfrac{1}{c + a} + \dfrac{1}{2}\right) + \dfrac{1}{4}\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \\
&\le \dfrac{1}{16}\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{b} + \dfrac{1}{c} + \dfrac{1}{c} + \dfrac{1}{a}\right) + \dfrac{3}{8} + \dfrac{1}{4}\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) \\
&= \dfrac{3}{8}\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right) + \dfrac{3}{8} \le \dfrac{3}{8} \cdot 3 + \dfrac{3}{8} = \dfrac{3}{2}.
\end{aligned}$$

Đẳng thức xảy ra khi $$a = b = c = 1$$.

Vậy $$P_{\max} = \dfrac{3}{2}$$ khi $$a = b = c = 1$$.

**Bình luận:** Chìa khóa của bài toán là bất đẳng thức $$\sqrt{a^2 - ab + 3b^2 + 1} \ge \dfrac{1}{4}(a + 5b + 2)$$ với mọi $$a, b > 0$$.

### Bài toán 13

**Đề bài.** Cho hai số dương $$x, y$$ thỏa mãn điều kiện

$$2(x^3 + y^3) + 6xy(x + y - 2) = (x + y)^2(xy + 4).$$

Tìm giá trị nhỏ nhất của biểu thức

$$T = \dfrac{1}{2}\left(\dfrac{x}{y} + \dfrac{y}{x} + 1\right).$$

*(Đề thi tuyển sinh vào lớp 10 chuyên toán, tỉnh Tiền Giang)*

**Lời giải.** Đặt $$s = x + y$$, $$p = xy$$ ($$s, p > 0$$).

Ta có

$$T = \dfrac{1}{2}\left(\dfrac{x}{y} + \dfrac{y}{x} + 1\right) = \dfrac{1}{2}\left(\dfrac{x^2 + y^2}{xy} + 1\right) = \dfrac{1}{2}\left(\dfrac{s^2 - 2p}{p} + 1\right) = \dfrac{s^2 - p}{2p}$$

$$\Rightarrow 2pT = s^2 - p \Rightarrow p = \dfrac{s^2}{2T + 1}.$$

Mặt khác

$$\begin{aligned}
2(x^3 + y^3) + 6xy(x + y - 2) = (x + y)^2(xy + 4) &\Leftrightarrow 2(s^3 - 3sp) + 6p(s - 2) = s^2(p + 4) \\
&\Leftrightarrow 2s^3 - 12p = s^2(p + 4) \\
&\Leftrightarrow 2s^3 - 12 \cdot \dfrac{s^2}{2T + 1} = s^2\left(\dfrac{s^2}{2T + 1} + 4\right) \\
&\Leftrightarrow s^2 - 2(2T + 1)s + 8T + 16 = 0. \quad (*)
\end{aligned}$$

Phương trình $$(*)$$ là phương trình bậc hai ẩn $$s$$ có nghiệm khi

$$\Delta' = (2T + 1)^2 - 8T - 16 \ge 0 \Leftrightarrow 4T^2 - 4T - 15 \ge 0 \Leftrightarrow (2T - 1)^2 \ge 16 \Rightarrow 2T - 1 \ge 4 \Leftrightarrow T \ge \dfrac{5}{2}.$$

Đẳng thức xảy ra khi $$s = 6$$ và $$p = 6$$.

Từ đó tìm được $$(x; y) = (3 + \sqrt{3}; 3 - \sqrt{3})$$; $$(3 - \sqrt{3}; 3 + \sqrt{3})$$.

Vậy giá trị nhỏ nhất của $$T$$ là $$\dfrac{5}{2}$$ khi chẳng hạn $$(x; y) = (3 + \sqrt{3}; 3 - \sqrt{3})$$.

**Nhận xét.** Ý tưởng của lời giải trên là đặt ẩn phụ, sau đó tìm điều kiện có nghiệm của phương trình bậc hai để suy ra $$T \ge \dfrac{5}{2}$$.
