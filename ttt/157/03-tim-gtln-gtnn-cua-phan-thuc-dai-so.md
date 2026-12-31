---
layout: ttt_article
title: "Tìm giá trị lớn nhất, giá trị nhỏ nhất của phân thức đại số"
issue: "157"
order: 30
pages: "3–4"
section: "Học ra sao? Giải toán thế nào?"
author: "Hoàng Văn Long (GV. THCS Lê Quý Đôn, TP. Hải Dương, Hải Dương)"
---

Với các bạn học sinh lớp 8 việc tìm giá trị lớn nhất, giá trị nhỏ nhất của biểu thức đại số là bài toán không đơn giản. Qua bài viết này chúng tôi muốn đưa ra một phương pháp tìm giá trị lớn nhất, giá trị nhỏ nhất của phân thức đại số có dạng

$$M = \frac{ax^3 + bx^2 + cx + d}{ex^2 + gx + h}.$$

**Bài toán 1.** Tìm giá trị lớn nhất của phân thức

$$A = \frac{3x + 1}{2x^2 - x + 3}.$$

**Lời giải.** Ta có

$$\begin{aligned}
A &= \frac{3x + 1}{2x^2 - x + 3} = \frac{2x^2 - x + 3 - 2x^2 + 4x - 2}{2x^2 - x + 3} \\
&= \frac{(2x^2 - x + 3) - 2(x^2 - 2x + 1)}{2x^2 - x + 3} \\
&= 1 - \frac{2(x - 1)^2}{2x^2 - x + 3} = 1 - \frac{2(x - 1)^2}{2\left(x^2 - \frac{1}{2}x + \frac{1}{16}\right) + \frac{23}{8}} \\
&= 1 - \frac{2(x - 1)^2}{2\left(x - \frac{1}{4}\right)^2 + \frac{23}{8}} \le 1.
\end{aligned}$$

Vì $$\begin{cases} (x - 1)^2 \ge 0 \ \forall x \\ \left(x - \frac{1}{4}\right)^2 \ge 0 \ \forall x \end{cases} \Rightarrow \frac{2(x - 1)^2}{2\left(x - \frac{1}{4}\right)^2 + \frac{23}{8}} \ge 0 \ \forall x$$.

Dấu "=" xảy ra khi $$x = 1$$.

Vậy $$\max A = 1$$ khi $$x = 1$$.

**Phân tích.** Vấn đề đặt ra là làm thế nào để tìm ra cách giải như trên.

Ta để ý mẫu thức của phân thức trên

$$2x^2 - x + 3 = 2\left(x^2 - \frac{1}{2}x + \frac{1}{16}\right) + \frac{23}{8} = 2\left(x - \frac{1}{4}\right)^2 + \frac{23}{8} > 0 \ \forall x.$$

Do đó ta nghĩ đến cách tách

$$A = \frac{3x + 1}{2x^2 - x + 3} = \frac{a(2x^2 - x + 3) + b(x - c)^2}{2x^2 - x + 3} = a + \frac{b(x - c)^2}{2x^2 - x + 3}.$$

Ta cần tìm các hệ số $$a, b, c$$ thỏa mãn

$$3x + 1 = a(2x^2 - x + 3) + b(x - c)^2 \ \forall x \Leftrightarrow 3x + 1 = (2a + b)x^2 - (a + 2bc)x + (3a + bc^2) \ \forall x.$$

Đồng nhất hệ số hai đa thức trên ta được

$$\begin{cases} 2a + b = 0 \\ -(a + 2bc) = 3 \\ 3a + bc^2 = 1 \end{cases} \Leftrightarrow \begin{cases} 2a + b = 0 \\ 2a + b - 2(a + 2bc) = 6 \\ 3(2a + b) - 2(3a + bc^2) = -2 \end{cases} \Leftrightarrow \begin{cases} 2a + b = 0 \\ b(1 - 4c) = 6 \\ b(3 - 2c^2) = -2. \end{cases} \quad (*)$$

Suy ra

$$\frac{1 - 4c}{3 - 2c^2} = -3 \Rightarrow 1 - 4c = 6c^2 - 9 \Leftrightarrow (c - 1)(6c + 10) = 0 \Leftrightarrow \left[\begin{aligned} c &= 1 \\ c &= -\frac{5}{3}. \end{aligned}\right.$$

- Với $$c = 1$$ thay vào $$(*)$$ ta được $$b = -2$$; $$a = 1$$.
- Với $$c = -\frac{5}{3}$$ thay vào $$(*)$$ ta được $$b = \frac{18}{23}$$; $$a = \frac{-9}{23}$$.

Hai bộ số $$(a; b; c)$$ cho ta hai cách tách tử thức để giải quyết hai bài toán tìm giá trị lớn nhất và giá trị nhỏ nhất của phân thức $$A$$.

**Bài toán 2.** Tìm giá trị lớn nhất, giá trị nhỏ nhất của phân thức $$B = \frac{4x^2 - 4x + 12}{x^2 + 2x + 2}$$.

**Phân tích.** Ta có

$$B = \frac{4x^2 - 4x + 12}{x^2 + 2x + 2} = 4 + \frac{-12x + 4}{x^2 + 2x + 2}.$$

Ta sẽ tìm giá trị lớn nhất của $$C = \frac{-12x + 4}{x^2 + 2x + 2}$$.

Vì $$x = 0$$ thì $$C = 2$$ nên giá trị lớn nhất của $$C$$ là số dương. Giả sử giá trị lớn nhất của $$C$$ là $$\frac{1}{k}$$ với $$k > 0$$.

Ta sẽ tìm $$k$$ để

$$\begin{aligned}
C = \frac{-12x + 4}{x^2 + 2x + 2} \le \frac{1}{k} \ \forall x &\Leftrightarrow \frac{-12x + 4}{x^2 + 2x + 2} - \frac{1}{k} \le 0 \ \forall x \\
&\Leftrightarrow k(-12x + 4) - (x^2 + 2x + 2) \le 0 \ \forall x \\
&\Leftrightarrow x^2 + 2x(6k + 1) + 2 - 4k \ge 0 \ \forall x \\
&\Leftrightarrow [x^2 + 2x(6k + 1) + (6k + 1)^2] + 2 - 4k - (6k + 1)^2 \ge 0 \ \forall x \\
&\Leftrightarrow (x + 6k + 1)^2 - 36k^2 - 16k + 1 \ge 0 \ \forall x
\end{aligned}$$

(vì $$k(x^2 + 2x + 2) > 0 \ \forall x$$).

Ta sẽ chọn $$k$$ thỏa mãn $$-36k^2 - 16k + 1 = 0$$.

Suy ra $$k = \frac{-1}{2}$$ (loại) hoặc $$k = \frac{1}{18}$$.

**Lời giải.** Ta có

$$B = \frac{4x^2 - 4x + 12}{x^2 + 2x + 2} = 4 + \frac{-12x + 4}{x^2 + 2x + 2} = 4 + \frac{-2(x^2 + 2x + 2) + 2x^2 - 8x + 8}{x^2 + 2x + 2} = 2 + \frac{2(x - 2)^2}{(x + 1)^2 + 1} \ge 2.$$

Vì $$\begin{cases} (x - 2)^2 \ge 0 \ \forall x \\ (x + 1)^2 \ge 0 \ \forall x \end{cases} \Rightarrow \frac{2(x - 2)^2}{(x + 1)^2 + 1} \ge 0 \ \forall x$$.

Dấu "=" xảy ra khi $$x = 2$$.

Vậy $$\min B = 2$$ khi $$x = 2$$.

**Bài toán 3.** Cho phân thức $$M = \frac{x^2 + 7x + 28}{x - 1}$$.

a) Tìm giá trị nhỏ nhất của $$M$$ với $$x > 1$$;

b) Tìm giá trị lớn nhất của $$M$$ với $$x < 1$$.

*Hướng dẫn.* Ta nghĩ đến cách tách tử thức như sau:

$$M = \frac{x^2 + 7x + 28}{x - 1} = \frac{a(x - 1) + b(x - c)^2}{x - 1} = a + \frac{b(x - c)^2}{x - 1}.$$

**Bài toán 4.** Cho $$x > 0$$, tìm giá trị nhỏ nhất của phân thức $$S = \frac{x^3 + x^2 + x + 3}{x}$$.

*Hướng dẫn.* Ta tách

$$S = \frac{x^3 + x^2 + x + 3}{x} = \frac{(x + a)(x + b)^2 + cx}{x} = c + \frac{(x + a)(x + b)^2}{x}.$$

**Bài toán 5.** Cho $$x > 0$$, tìm giá trị nhỏ nhất của biểu thức $$A = \frac{x^3 - 3x^2 + 5x + 4}{x}$$.

*Hướng dẫn.* Ta tách

$$\begin{aligned}
A &= \frac{x^3 - 3x^2 + 5x + 4}{x} = x^2 - 3x + 5 + \frac{4}{x} \\
&= x^2 - (3 + k^2)x + 5 + k^2 x + \frac{4}{x} \\
&= x^2 - 2\frac{3 + k^2}{2}x + \left(\frac{3 + k^2}{2}\right)^2 + 5 - \left(\frac{3 + k^2}{2}\right)^2 + \left(k^2 x + \frac{4}{x}\right) \\
&= \left(x - \frac{3 + k^2}{2}\right)^2 + \frac{k^2 x^2 + 4xk + 4}{x} + 5 - \left(\frac{3 + k^2}{2}\right)^2 - 4k \\
&= \left(x - \frac{3 + k^2}{2}\right)^2 + \frac{(kx + 2)^2}{x} + 5 - \left(\frac{3 + k^2}{2}\right)^2 - 4k.
\end{aligned}$$

Ta sẽ tìm $$k$$ sao cho $$\frac{3 + k^2}{2} = -\frac{2}{k}$$.

**Bài toán 6.** Cho $$x > 2$$ tìm giá trị nhỏ nhất của phân thức $$S = \frac{x^3 - 9x^2 + 28x - 24}{x - 2}$$.

*Hướng dẫn.* Đặt $$t = x - 2$$.

### Bài tập vận dụng

**Bài 1.** Tìm giá trị lớn nhất, giá trị nhỏ nhất của

$$A = \frac{2x + 1}{x^2 + 2x + 10}; \qquad B = \frac{x + 2}{x^2 + 2x + 3}; \qquad C = \frac{3x^2 + 11x + 12}{x^2 + 3x + 4}; \qquad D = \frac{36x^2 - 4x + 21}{x^2 + x + 1}.$$

**Bài 2.** Cho $$x > 1$$. Tìm giá trị nhỏ nhất của $$E = \frac{3x^2 - 7x + 31}{x - 1}$$.

**Bài 3.** Cho $$x > -1$$. Tìm giá trị nhỏ nhất của $$G = \frac{18x^3 - 53x^2 + 2x + 82}{x + 1}$$.
