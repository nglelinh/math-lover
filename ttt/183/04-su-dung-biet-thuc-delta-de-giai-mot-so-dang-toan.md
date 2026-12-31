---
layout: ttt_article
title: "Sử dụng biệt thức Delta để giải một số dạng toán"
issue: "183"
section: "Học ra sao? Giải toán thế nào?"
author: "Hà Văn Nhân (GV. THCS Hoằng Xuân, Hoằng Hóa, Thanh Hóa)"
pages: "4-6"
order: 40
---

Bài viết này giới thiệu cùng bạn đọc cách sử dụng biệt thức delta $$\Delta = b^2 - 4ac$$ của phương trình $$ax^2 + bx + c = 0$$ (với $$a \ne 0$$) vào giải một số dạng toán.

Phương trình đã cho có nghiệm khi $$\Delta = b^2 - 4ac \ge 0$$ hoặc $$\Delta' = b'^2 - ac \ge 0$$, trong đó $$b = 2b'$$.

## 1. Giải phương trình, hệ phương trình nhiều ẩn

*Ta viết phương trình $$f(x; y) = 0$$ dưới dạng phương trình bậc hai với ẩn $$x$$ hoặc ẩn $$y$$, khi đó ẩn còn lại là tham số.*

**Bài 1.** Giải phương trình:

$$
5y^2 - 6xy + 2x^2 + 2x - 2y + 1 = 0. \quad (1)
$$

**Lời giải.** Xét phương trình ẩn $$y$$ sau

$$
(1) \Leftrightarrow 5y^2 - 2(3x + 1)y + 2x^2 + 2x + 1 = 0. \quad (2)
$$

$$\Delta' = (3x + 1)^2 - 5(2x^2 + 2x + 1) = -(x + 2)^2 \le 0$$ nên $$(2)$$ có nghiệm khi $$x + 2 = 0 \Rightarrow x = -2$$, thay vào $$(1)$$ được $$y = -1$$.

Vậy phương trình có nghiệm là: $$x = -2; \; y = -1$$.

**Bài 2.** Giải hệ phương trình:

$$
\begin{cases}
x^2 + 4y^2 + x - 4xy - 2y - 2 = 0 & (3) \\
4x^2 + 4xy + y^2 - 2x - y - 56 = 0. & (4)
\end{cases}
$$

**Lời giải.**

$$(3) \Leftrightarrow x^2 + (1 - 4y)x + 4y^2 - 2y - 2 = 0$$, đây là phương trình bậc hai đối với $$x$$.

Ta có: $$\Delta = (1 - 4y)^2 - 4(4y^2 - 2y - 2) = 9$$

$$
\Rightarrow \left[\begin{array}{l}
x_1 = 2y - 2 \\
x_2 = 2y + 1
\end{array}\right.
$$

Tương tự: Đối với phương trình $$(4)$$ có

$$
4x^2 + 2(2y - 1)x + y^2 - y - 56 = 0
$$

$$
\Rightarrow \Delta' = (2y - 1)^2 - 4(y^2 - y - 56) = 4y^2 - 4y + 1 - 4y^2 + 4y + 224 = 225 = 15^2
$$

$$
\Rightarrow \left[\begin{array}{l}
x_3 = \dfrac{-y - 7}{2} \\
x_4 = \dfrac{8 - y}{2}
\end{array}\right.
$$

Để $$(x; y)$$ là nghiệm của hệ thì: $$(x_1; x_2) = (x_3; x_4)$$ hoặc $$(x_1; x_2) = (x_4; x_3)$$.

Giải ra ta có nghiệm của hệ là: $$(x; y) = (2,8; 2,4); \; (-3,2; -0,6); \; (3,4; 1,2); \; (-2,6; -1,8)$$.

**Bài 3.** Tìm nghiệm của hệ phương trình:

$$
\begin{cases}
x^2 + 4y^2 + x - 4xy - 2y - 2 = 0 \\
x^2 + 2y^2 + 2xy - 4y - 2x + 2 = 0.
\end{cases}
$$

**Lời giải.** Giải tương tự như bài toán 2, ta có nghiệm của hệ là: $$x = 0; \; y = 1$$ hoặc $$x = 3; \; y = 1$$.

## 2. Phương trình nghiệm nguyên

Để phương trình với hệ số nguyên có nghiệm nguyên ta cần có thêm điều kiện sau:

$$
\begin{cases}
\Delta \ge 0 \\
\Delta = k^2 \quad (k \in \mathbb{N})
\end{cases}
$$

**Bài 4.** Tìm nghiệm nguyên của phương trình:

$$
2x^2 + xy + y^2 - 4 = 0. \quad (1)
$$

**Lời giải.** Để phương trình $$(1)$$ có nghiệm thì:

$$
\Delta = y^2 - 8(y^2 - 4) = -7y^2 + 32 \ge 0 \Rightarrow 7y^2 \le 32 \Rightarrow y^2 \le 4.
$$

Vì $$y \in \mathbb{Z}$$ nên $$y \in \{0; \pm 1; \pm 2\}$$.

- Với $$y = -2$$ thay vào $$(1)$$ ta được $$2x^2 - 2x = 0 \Rightarrow 2x(x - 1) = 0 \Rightarrow x = 0$$ hoặc $$x = 1$$.
- Với $$y = -1 \Rightarrow x = -1$$ hoặc $$x = \dfrac{3}{2}$$ (loại).
- Với $$y = 0 \Rightarrow x = \pm\sqrt{2}$$ (loại).
- Với $$y = 1 \Rightarrow x = 1$$ hoặc $$x = -\dfrac{3}{2}$$ (loại).
- Với $$y = 2 \Rightarrow x = 0$$ hoặc $$x = -1$$.

Vậy nghiệm nguyên của phương trình là: $$(x; y) = (0; -2); \; (1; -2); \; (-1; -1); \; (1; 1); \; (0; 2)$$.

**Bài 5.** Tìm nghiệm nguyên của phương trình:

$$
x^2 + 2x - 4y^2 + 9 = 0. \quad (2)
$$

**Lời giải.** Để phương trình $$(2)$$ có nghiệm thì:

$$
\Delta' = 1 + 4y^2 - 9 = 4y^2 - 8 = k^2 \text{ với } k \ge 0
$$

$$
\Rightarrow 4y^2 - k^2 = 8 \Rightarrow (2y - k)(2y + k) = 8.
$$

Vì $$2y - k; \; 2y + k$$ có cùng tính chẵn lẻ, mà $$(2y - k)(2y + k) = 8$$ nên $$2y - k$$ và $$2y + k$$ cùng chẵn

$$
\Rightarrow \begin{cases} 2y - k = 2 \\ 2y + k = 4 \end{cases} \Rightarrow \begin{cases} y = \dfrac{3}{2} \text{ (loại)} \\ k = 1 \end{cases}
$$

hoặc

$$
\begin{cases} 2y - k = -4 \\ 2y + k = -2 \end{cases} \Rightarrow \begin{cases} y = \dfrac{-3}{2} \text{ (loại)} \\ k = 1 \end{cases}
$$

Vậy phương trình đã cho không có nghiệm nguyên.

**Bài 6.** Giải phương trình:

$$
5y^2 - 6xy + 2x^2 + 2x - 2y + 2 = 0.
$$

**Lời giải.** Ta có:

$$
5y^2 - 6xy + 2x^2 + 2x - 2y + 2 = 0 \quad (3)
$$

$$
\Leftrightarrow 5y^2 - 2(3x + 1)y + 2x^2 + 2x + 2 = 0
$$

$$
\Rightarrow \Delta' = (3x + 1)^2 - 5(2x^2 + 2x + 2) = 9x^2 + 6x + 1 - 10x^2 - 10x - 10 = -x^2 - 4x - 9 = -(x + 2)^2 - 5 < 0.
$$

Vì $$\Delta' < 0$$ nên phương trình $$(3)$$ vô nghiệm.

## 3. Chứng minh bất đẳng thức

Xét tam thức bậc hai:

$$
f(x) = ax^2 + bx + c \; (a \ne 0) \Rightarrow \frac{f(x)}{a} = x^2 + \frac{b}{a}x + \frac{c}{a} = \left(x + \frac{b}{2a}\right)^2 - \frac{b^2 - 4ac}{4a^2} = \left(x + \frac{b}{2a}\right)^2 - \frac{\Delta}{4a^2}.
$$

- Nếu $$\Delta < 0$$ thì $$\dfrac{f(x)}{a} > 0 \Rightarrow f(x)$$ luôn cùng dấu với hệ số $$a$$.
- Nếu $$\Delta = 0$$ thì $$\dfrac{f(x)}{a} = \left(x + \dfrac{b}{2a}\right)^2 \ge 0 \Rightarrow f(x)$$ luôn cùng dấu với hệ số $$a$$ (trừ $$x = \dfrac{-b}{2a}$$).
- Nếu $$\Delta > 0$$ thì $$\dfrac{f(x)}{a} = (x - x_1)(x - x_2)$$; (giả sử $$x_1 < x_2$$) $$\Rightarrow f(x)$$ trái dấu với hệ số $$a$$ nếu $$x_1 < x < x_2$$; $$f(x)$$ cùng dấu với hệ số $$a$$ nếu $$x > x_1$$ hoặc $$x > x_2$$.

**Bài 7.** Chứng minh bất đẳng thức:

$$
5y^2 - 6xy + 2x^2 + 2x - 2y + 2 > 0, \quad \forall x; y.
$$

**Lời giải.** Vận dụng kết quả bài toán 6, ta có:

$$
f(y) = 5y^2 - 2(3x + 1)y + 2x^2 + 2x + 2 = 0
$$

$$
\Rightarrow \Delta' = (3x + 1)^2 - 5(2x^2 + 2x + 2) = -x^2 - 4x - 9 = -(x + 2)^2 - 5 < 0, \; \forall x
$$

$$\Rightarrow f(x, y) > 0, \; \forall x; y$$.

**Bài 8.** Cho $$a, b, c$$ là độ dài ba cạnh của tam giác $$ABC$$. Chứng minh rằng: $$2a^2 + b^2 + c^2 - 2a(b + c) \ge 0$$. Đẳng thức xảy ra khi nào?

**Lời giải.** Xét tam thức bậc hai theo $$a$$.

$$
f(a) = 2a^2 - 2(b + c)a + b^2 + c^2.
$$

Ta có hệ số của $$a^2$$ là 2 và

$$
\Delta' = b^2 + 2bc + c^2 - 2(b^2 + c^2) = -(b - c)^2 \le 0.
$$

Nếu $$\Delta' = 0$$ thì $$-(b - c)^2 = 0 \Rightarrow b = c$$, nên tam thức bậc hai $$f(a)$$ có nghiệm. Vậy

$$
f(a) = 2a^2 - 2(b + c)a + b^2 + c^2 \ge 0 \quad \forall a, b, c
$$

Đẳng thức xảy ra khi $$a = b = c \Leftrightarrow \triangle ABC$$ đều.

**Bài 9.** Chứng minh bất đẳng thức:

$$
x^2 + 5y^2 + 2z^2 - 4xy - 2yz - 2z + 1 \ge 0,
$$

với mọi $$x, y, z$$.

**Lời giải.** Xét tam thức bậc hai theo $$x$$.

$$
f(x) = x^2 - 4xy + 5y^2 + 2z^2 - 2yz - 2z + 1
$$

có

$$
\Delta' = 4y^2 - 5y^2 - 2z^2 + 2yz + 2z - 1 = -(y - z)^2 - (z - 1)^2 \le 0
$$

$$\Rightarrow f(x) \ge 0$$, với mọi $$x, y, z$$.

**Bài 10.** Cho đẳng thức:

$$
x^2 - x + y^2 - y = xy. \quad (1)
$$

Chứng minh rằng $$(y - 1)^2 \le \dfrac{4}{3}$$; $$(x - 1)^2 \le \dfrac{4}{3}$$.

**Lời giải.** Xét tam thức bậc hai theo $$x$$.

$$
x^2 - (y + 1)x + (y^2 - y) = 0. \quad (2)
$$

$$
\Delta = (y + 1)^2 - 4(y^2 - y) = -3y^2 + 6y + 1 \ge 0
$$

$$
\Rightarrow 3y^2 - 6y - 1 \le 0 \Rightarrow 3y^2 - 6y + 3 \le 4 \Rightarrow 3(y - 1)^2 \le 4 \Rightarrow (y - 1)^2 \le \frac{4}{3}.
$$

Tương tự nếu ta tính $$y$$ theo $$x$$ thì từ $$(1)$$ dẫn đến phương trình bậc hai đối với $$y$$.

Tương tự như trên ta cũng có: $$(x - 1)^2 \le \dfrac{4}{3}$$.

## 4. Tìm giá trị lớn nhất, giá trị nhỏ nhất, miền giá trị của hàm số

*Giả sử cho trước hàm số $$y = f(x)$$, xét phương trình: $$f(x) = a$$. Phương trình này có nghiệm khi $$a$$ thuộc về dạng tam thức bậc hai, mà công cụ để giải chính lại là biệt thức delta.*

**Bài 11.** Tìm giá trị nhỏ nhất của biểu thức $$A = x^2 + 5y^2 + 2z^2 - 4xy - 2yz - 2z + 1$$.

**Lời giải.** Từ các bước giải của toán 9, ta có thể dễ dàng tìm ra kết quả bài này: $$\operatorname{Min} A = 0$$ khi $$x = 2; \; y = z = 1$$.

**Bài 12.** Tìm giá trị nhỏ nhất, giá trị lớn nhất của biểu thức $$A = \dfrac{x^2 - x + 1}{x^2 + x + 1}$$.

**Lời giải.**

Ta thấy $$x^2 + x + 1 = \left(x + \dfrac{1}{2}\right)^2 + \dfrac{3}{4} > 0 \; \forall x$$.

Vì $$A = \dfrac{x^2 - x + 1}{x^2 + x + 1}$$ nên

$$
(A - 1)x^2 + (A + 1)x + (A - 1) = 0. \quad (1)
$$

- Nếu $$A = 1$$ thì phương trình $$(1)$$ có dạng $$2x = 0 \Rightarrow x = 0$$.
- Nếu $$A \ne 1$$ thì $$(1)$$ là phương trình bậc hai ẩn $$x$$.

Để $$(1)$$ có nghiệm thì điều kiện cần và đủ là:

$$
\Delta = (A + 1)^2 - 4(A - 1)^2 \ge 0 \Rightarrow (3A - 1)(A - 3) \le 0 \Rightarrow \frac{1}{3} \le A \le 3 \; (A \ne 1).
$$

Với $$A = \dfrac{1}{3}$$ hoặc $$A = 3$$ thì $$x = -1$$.

Kết hợp các trường hợp trên ta có: $$\min A = \dfrac{1}{3}$$ khi $$x = 1$$; $$\max A = 3$$ khi $$x = -1$$.

Bài toán này cho ta một cách giải để tìm miền giá trị của hàm số $$y = \dfrac{x^2 - x + 1}{x^2 + x + 1}$$, đó là $$\left[\dfrac{1}{3}; 3\right]$$.

**Bài 13.** Tìm miền giá trị của hàm số $$y = \dfrac{x}{x^2 + 1}$$.

**Lời giải.** Ta thấy $$x^2 + 1 > 0 \; \forall x$$.

Đặt $$\dfrac{x}{x^2 + 1} = a$$, khi đó $$ax^2 - x + a = 0$$. $$(2)$$

- Nếu $$a = 0$$ thì $$(2)$$ có nghiệm là $$x = 0$$.
- Nếu $$a \ne 0$$, ta xét phương trình bậc hai $$ax^2 - x + a = 0$$ đối với $$x$$, phương trình này có nghiệm khi:

$$
\Delta = 1 - 4a^2 = (1 - 2a)(1 + 2a) \ge 0 \Rightarrow \frac{-1}{2} \le a \le \frac{1}{2}.
$$

Vậy miền giá trị của $$A$$ là $$\left[-\dfrac{1}{2}; \dfrac{1}{2}\right]$$.

## Bài tập tự luyện

**Bài 1.** Tìm nghiệm nguyên của phương trình: $$4xy - y + 4x - 2 = 9x^2$$.

**Bài 2.** Chứng minh bất đẳng thức: $$\dfrac{a^2}{4} + b^2 + c^2 \ge ab - ac + 2bc$$.

**Bài 3.** Tìm giá trị nhỏ nhất, giá trị lớn nhất của $$A = \dfrac{x^2 - xy + y^2}{x^2 + xy + y^2}$$.
