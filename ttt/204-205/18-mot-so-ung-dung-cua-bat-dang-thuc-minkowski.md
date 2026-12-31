---
layout: ttt_article
title: "Một số ứng dụng của bất đẳng thức Minkowski"
issue: "204-205"
order: 180
pages: "18–20"
section: "Học ra sao?"
author: "Bùi Minh Trung (Trường THCS Mỹ Long Nam, Cầu Ngang, Trà Vinh)"
---

**Bất đẳng thức Minkowski:** Cho hai dãy số thực $$(a_1, a_2, \dots, a_n)$$ và $$(b_1, b_2, \dots, b_n)$$ thì ta luôn có

$$
\sqrt{a_1^2 + b_1^2} + \sqrt{a_2^2 + b_2^2} + \dots + \sqrt{a_n^2 + b_n^2} \ge \sqrt{(a_1 + a_2 + \dots + a_n)^2 + (b_1 + b_2 + \dots + b_n)^2}.
$$

Nếu $$b_1, b_2, \dots, b_n$$ khác $$0$$ thì đẳng thức xảy ra khi $$\dfrac{a_1}{b_1} = \dfrac{a_2}{b_2} = \dots = \dfrac{a_n}{b_n}$$. Bất đẳng thức này có thể chứng minh bằng hình học nhờ công thức tính khoảng cách giữa hai điểm trên mặt phẳng tọa độ. Dưới đây là một số ứng dụng của bất đẳng thức trên.

## 1. Sử dụng bất đẳng thức Minkowski để giải phương trình

**Bài toán 1.** Giải phương trình

$$
\sqrt{x^2 + 12x + 61} + \sqrt{x^2 - 14x + 113} = \sqrt{338}. \tag{1}
$$

**Lời giải.** ĐKXĐ:

$$
\left\{\begin{array}{l} x^2 + 12x + 61 \ge 0 \\ x^2 - 14x + 113 \ge 0 \end{array}\right. \Leftrightarrow \left\{\begin{array}{l} (x + 6)^2 + 25 \ge 0 \\ (x - 7)^2 + 64 \ge 0. \end{array}\right.
$$

Do đó phương trình xác định với mọi số thực $$x$$.

Phương trình đã cho tương đương với

$$
\sqrt{(x + 6)^2 + 5^2} + \sqrt{(7 - x)^2 + 8^2} = \sqrt{338}.
$$

Áp dụng bất đẳng thức Minkowski ta được

$$
\text{VT}(1) = \sqrt{(x + 6)^2 + 5^2} + \sqrt{(7 - x)^2 + 8^2} \ge \sqrt{(x + 6 + 7 - x)^2 + (5 + 8)^2} = \sqrt{338} = \text{VP}(1).
$$

Đẳng thức xảy ra khi $$(x + 6) \cdot 8 = 5(7 - x) \Leftrightarrow x = -1$$.

Do đó $$x = -1$$ là nghiệm duy nhất của phương trình.

**Bài toán 2.** Giải phương trình

$$
\sqrt{8x^2 - 16x + 10} + \sqrt{2x^2 - 4x + 4} = \sqrt{7 - x^2 + 2x}. \tag{1}
$$

**Lời giải.** ĐKXĐ:

$$
\left\{\begin{array}{l} 8x^2 - 16x + 10 \ge 0 \\ 2x^2 - 4x + 4 \ge 0 \\ 7 - x^2 + 2x \ge 0 \end{array}\right. \Leftrightarrow \left\{\begin{array}{l} 8(x - 1)^2 + 2 \ge 0 \\ 2(x - 1)^2 + 2 \ge 0 \\ (x - 1)^2 \le 8 \end{array}\right. \Leftrightarrow 1 - 2\sqrt{2} \le x \le 1 + 2\sqrt{2}.
$$

Phương trình $$(1)$$ tương đương với

$$
\sqrt{(2x - 1)^2 + (3 - 2x)^2} + \sqrt{(2 - x)^2 + x^2} = \sqrt{8 - (x - 1)^2}. \tag{2}
$$

Áp dụng bất đẳng thức Minkowski ta được

$$
\begin{aligned}
\sqrt{(2x - 1)^2 + (3 - 2x)^2} + \sqrt{(2 - x)^2 + x^2} &\ge \sqrt{(2x - 1 + 2 - x)^2 + (3 - 2x + x)^2} \\
&= \sqrt{2x^2 - 4x + 10} = \sqrt{2(x - 1)^2 + 8} \ge \sqrt{8}. \tag{3}
\end{aligned}
$$

Từ $$(2)$$ và $$(3)$$ ta có

$$
\sqrt{8 - (x - 1)^2} \ge \sqrt{8} \Leftrightarrow 8 - (x - 1)^2 \ge 8 \Leftrightarrow (x - 1)^2 \le 0.
$$

Đẳng thức xảy ra khi và chỉ khi

$$
\left\{\begin{array}{l} x - 1 = 0 \\ (2x - 1)x = (3 - 2x)(2 - x) \end{array}\right. \Leftrightarrow \left\{\begin{array}{l} x = 1 \\ 2x^2 - x = 2x^2 - 7x + 6 \end{array}\right. \Leftrightarrow x = 1
$$

(Thỏa mãn ĐKXĐ).

Vậy $$x = 1$$ là nghiệm duy nhất của phương trình.

## 2. Sử dụng bất đẳng thức Minkowski để giải hệ phương trình

**Bài toán 3.** Giải hệ phương trình

$$
\left\{\begin{array}{l} x^2 + xy + y^2 = 12 \\ \sqrt{x^2 - x + 1} + \sqrt{y^2 - y + 1} = 2\sqrt{3}. \end{array}\right.
$$

**Lời giải.** Áp dụng bất đẳng thức Minkowski ta có

$$
\begin{aligned}
\sqrt{x^2 - x + 1} + \sqrt{y^2 - y + 1} &= \sqrt{\left(1 - \frac{x}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}x\right)^2} + \sqrt{\left(\frac{y}{2} - 1\right)^2 + \left(\frac{\sqrt{3}}{2}y\right)^2} \\
&\ge \sqrt{\left(1 - \frac{x}{2} + \frac{y}{2} - 1\right)^2 + \left(\frac{\sqrt{3}x}{2} + \frac{\sqrt{3}y}{2}\right)^2} \\
&= \sqrt{x^2 + xy + y^2} = \sqrt{12} = 2\sqrt{3}.
\end{aligned}
$$

Đẳng thức xảy ra khi $$x = y = 2$$.

Vậy nghiệm của hệ là $$(x;\, y) = (2;\, 2)$$.

**Bài toán 4.** Giải hệ phương trình

$$
\left\{\begin{array}{l} \sqrt{x^2 + y^2} + \sqrt{\dfrac{1}{x^2} + \dfrac{1}{y^2}} = \dfrac{5\sqrt{2}}{2} \\ x - \sqrt{y - 2} = 2. \end{array}\right.
$$

**Lời giải.** ĐKXĐ: $$x \ge 2$$; $$y \ge 2$$.

Ta có

$$
x + \frac{1}{x} = \frac{x}{4} + \frac{1}{x} + \frac{3x}{4} \ge 2\sqrt{\frac{x}{4} \cdot \frac{1}{x}} + \frac{3 \cdot 2}{4} = \frac{5}{2}.
$$

Tương tự $$y + \dfrac{1}{y} \ge \dfrac{5}{2}$$.

Áp dụng bất đẳng thức Minkowski ta có

$$
\sqrt{x^2 + y^2} + \sqrt{\frac{1}{x^2} + \frac{1}{y^2}} \ge \sqrt{\left(x + \frac{1}{x}\right)^2 + \left(y + \frac{1}{y}\right)^2} \ge \sqrt{\left(\frac{5}{2}\right)^2 + \left(\frac{5}{2}\right)^2} = \frac{5\sqrt{2}}{2}.
$$

Đẳng thức xảy ra khi $$x = y = 2$$. Thay vào phương trình thứ hai thấy thỏa mãn.

Vậy nghiệm của hệ là $$(x;\, y) = (2;\, 2)$$.

## 3. Sử dụng bất đẳng thức Minkowski để chứng minh bất đẳng thức

**Bài toán 5.** Cho $$x, y, z$$ là các số thực dương. Chứng minh rằng

$$
\sqrt{x^2 - xy + y^2} + \sqrt{y^2 - yz + z^2} \ge \sqrt{z^2 + zx + x^2}.
$$

**Lời giải.** Áp dụng bất đẳng thức Minkowski ta có

$$
\begin{aligned}
\sqrt{x^2 - xy + y^2} + \sqrt{y^2 - yz + z^2} &= \sqrt{\left(\frac{\sqrt{3}}{2}x\right)^2 + \left(\frac{x}{2} - y\right)^2} + \sqrt{\left(\frac{\sqrt{3}}{2}z\right)^2 + \left(y - \frac{z}{2}\right)^2} \\
&\ge \sqrt{\left(\frac{\sqrt{3}}{2}x + \frac{\sqrt{3}}{2}z\right)^2 + \left(\frac{x}{2} - \frac{z}{2}\right)^2} \\
&= \sqrt{z^2 + zx + x^2}.
\end{aligned}
$$

**Bài toán 6.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$ab + bc + ca = abc$$. Chứng minh rằng

$$
\frac{\sqrt{b^2 + 2a^2}}{ab} + \frac{\sqrt{c^2 + 2b^2}}{bc} + \frac{\sqrt{a^2 + 2c^2}}{ca} \ge \sqrt{3}.
$$

**Lời giải.** Từ giả thiết ta suy ra $$\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = 1$$.

Áp dụng bất đẳng thức Minkowski ta có

$$
\begin{aligned}
\frac{\sqrt{b^2 + 2a^2}}{ab} + \frac{\sqrt{c^2 + 2b^2}}{bc} + \frac{\sqrt{a^2 + 2c^2}}{ca} &= \sqrt{\frac{1}{a^2} + \frac{2}{b^2}} + \sqrt{\frac{1}{b^2} + \frac{2}{c^2}} + \sqrt{\frac{1}{c^2} + \frac{2}{a^2}} \\
&\ge \sqrt{\left(\frac{1}{a} + \frac{1}{b}\right)^2 + \left(\frac{\sqrt{2}}{b} + \frac{\sqrt{2}}{c}\right)^2} + \sqrt{\frac{1}{c^2} + \frac{2}{a^2}} \\
&\ge \sqrt{\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right)^2 + \left(\frac{\sqrt{2}}{a} + \frac{\sqrt{2}}{b} + \frac{\sqrt{2}}{c}\right)^2} \\
&= \sqrt{3}\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) = \sqrt{3} \cdot 1 = \sqrt{3}.
\end{aligned}
$$

Đẳng thức xảy ra khi $$a = b = c = 3$$.

**Bài toán 7.** Cho $$x, y, z$$ là các số thực dương và $$x + y + z \le 1$$. Chứng minh rằng

$$
P = \sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}} \ge \sqrt{82}.
$$

**Lời giải.** Áp dụng bất đẳng thức Minkowski ta có

$$
P = \sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}} \ge \sqrt{(x + y + z)^2 + \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2}. \tag{1}
$$

Mặt khác áp dụng bất đẳng thức AM-GM ta có

$$
\begin{aligned}
(x + y + z)^2 + \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2 &= 81(x + y + z)^2 + \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2 - 80(x + y + z)^2 \\
&\ge 2\sqrt{81(x + y + z)^2 \cdot \left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right)^2} - 80 \cdot 1 \\
&= 2 \cdot 9(x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) - 80 \\
&\ge 2 \cdot 9 \cdot 9 - 80 = 82.
\end{aligned}
$$

Thay vào $$(1)$$ ta được

$$
P = \sqrt{x^2 + \frac{1}{x^2}} + \sqrt{y^2 + \frac{1}{y^2}} + \sqrt{z^2 + \frac{1}{z^2}} \ge \sqrt{82}.
$$

Đẳng thức xảy ra khi $$x = y = z = \dfrac{1}{3}$$.

## 4. Sử dụng bất đẳng thức Minkowski để tìm cực trị của một biểu thức đại số

**Bài toán 8.** Tìm giá trị nhỏ nhất của biểu thức $$P = 2\sqrt{9x^2 - 6x + 2} + 3\sqrt{4x^2 + 4x + 2}$$.

**Lời giải.** Áp dụng bất đẳng thức Minkowski ta có

$$
\begin{aligned}
P &= 2\sqrt{9x^2 - 6x + 2} + 3\sqrt{4x^2 + 4x + 2} \\
&= \sqrt{(2 - 6x)^2 + 2^2} + \sqrt{(6x + 3)^2 + 3^2} \\
&\ge \sqrt{(2 - 6x + 6x + 3)^2 + (2 + 3)^2} = 5\sqrt{2}.
\end{aligned}
$$

Đẳng thức xảy ra khi $$\dfrac{2 - 6x}{6x + 3} = \dfrac{2}{3} \Leftrightarrow x = 0$$.

Vậy $$P_{\min} = 5\sqrt{2}$$ khi $$x = 0$$.

**Bài toán 9.** Cho $$a, b, c$$ là các số thực bất kì. Tìm giá trị nhỏ nhất của biểu thức

$$
P = \sqrt{a^2 + (1 - b)^2} + \sqrt{b^2 + (1 - c)^2} + \sqrt{c^2 + (1 - a)^2}.
$$

**Lời giải.** Áp dụng bất đẳng thức Minkowski ta có

$$
P = \sqrt{a^2 + (1 - b)^2} + \sqrt{b^2 + (1 - c)^2} + \sqrt{c^2 + (1 - a)^2} \ge \sqrt{(a + b + c)^2 + (3 - a - b - c)^2}.
$$

Mặt khác ta có

$$
(a + b + c)^2 + (3 - a - b - c)^2 = 2(a + b + c)^2 - 6(a + b + c) + 9 = 2\left(a + b + c - \frac{3}{2}\right)^2 + \frac{9}{2} \ge \frac{9}{2}.
$$

Đẳng thức xảy ra khi $$a = b = c = \dfrac{1}{2}$$.

Vậy $$P_{\min} = \dfrac{3\sqrt{2}}{2}$$ khi $$a = b = c = \dfrac{1}{2}$$.

**Bài toán 10.** Cho $$a, b$$ là các số thực thỏa mãn $$(a + 2)(b + 2) = \dfrac{25}{4}$$. Tìm giá trị nhỏ nhất của biểu thức $$F = \sqrt{1 + a^4} + \sqrt{1 + b^4}$$.

**Lời giải.** Theo giả thiết ta có

$$
(a + 2)(b + 2) = \frac{25}{4} \Leftrightarrow ab + 2a + 2b = \frac{9}{4}.
$$

Ta lại có $$\dfrac{a^2 + b^2}{2} \ge ab$$; $$2a^2 + \dfrac{1}{2} \ge 2a$$; $$2b^2 + \dfrac{1}{2} \ge 2b$$.

Cộng vế với vế các bất đẳng thức trên ta có

$$
\frac{a^2 + b^2}{2} + 2a^2 + 2b^2 + 1 \ge ab + 2a + 2b = \frac{9}{4} \Rightarrow \frac{5a^2}{2} + \frac{5b^2}{2} \ge \frac{5}{4} \Rightarrow a^2 + b^2 \ge \frac{1}{2}.
$$

Áp dụng bất đẳng thức Minkowski ta có

$$
F = \sqrt{1 + a^4} + \sqrt{1 + b^4} = \sqrt{1^2 + (a^2)^2} + \sqrt{1^2 + (b^2)^2} \ge \sqrt{(1 + 1)^2 + (a^2 + b^2)^2} \ge \sqrt{4 + \left(\frac{1}{2}\right)^2} = \frac{\sqrt{17}}{2}.
$$

Đẳng thức xảy ra khi $$a = b = \dfrac{1}{2}$$.

Vậy $$F_{\min} = \dfrac{\sqrt{17}}{2}$$ khi $$a = b = \dfrac{1}{2}$$.
