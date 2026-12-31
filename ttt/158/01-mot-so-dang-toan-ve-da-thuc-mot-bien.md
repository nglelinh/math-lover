---
layout: ttt_article
title: "Một số dạng toán về đa thức một biến"
issue: "158"
order: 1
pages: "2–3"
section: "Dành cho học sinh lớp 6 & 7"
author: "Võ Xuân Minh (GV. THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
---

*Các dạng toán về đa thức một biến khá phong phú. Sau đây là một số dạng toán về đa thức một biến thường gặp phù hợp với nội dung kiến thức lớp 7.*

## 1. Tính giá trị của đa thức

**Ví dụ 1.**
a) Cho đa thức $$g(x) = 2x^2 + 3x - 9$$. Tính $$g(-3)$$.
b) Cho $$f(x) = x^2 + bx + c$$. Biết $$f(2) = 7$$. Tính $$f(-1) + f(5)$$.

**Lời giải.**
a) $$g(-3) = 2 \cdot (-3)^2 + 3 \cdot (-3) - 9 = 0$$.

b) Ta có $$f(2) = 2^2 + 2b + c = 7 \Leftrightarrow 2b + c = 3$$.

$$f(-1) + f(5) = (1 - b + c) + (25 + 5b + c) = 26 + 2(2b + c) = 26 + 2 \cdot 3 = 32.$$

## 2. Cộng, trừ, nhân đa thức

**Ví dụ 2.** Cho $$A = 2x^2 - 4x + 3$$ và $$B = x^2 + 4x$$. Thực hiện phép tính $$A - 2B$$ và $$A \cdot B$$.

**Lời giải.**

$$A - 2B = 2x^2 - 4x + 3 - 2(x^2 + 4x) = -12x + 3.$$

$$\begin{aligned}
A \cdot B &= (2x^2 - 4x + 3)(x^2 + 4x) \\
&= 2x^2(x^2 + 4x) - 4x(x^2 + 4x) + 3(x^2 + 4x) \\
&= 2x^4 + 4x^3 - 13x^2 + 12x.
\end{aligned}$$

## 3. Chứng minh một số là nghiệm của đa thức

**Ví dụ 3.**
a) Cho $$f(x) = ax^2 + bx + c$$, chứng minh rằng nếu $$b = a + c$$ thì $$f(x)$$ có một nghiệm là $$-1$$.
b) Chứng minh rằng nếu $$x_0$$ là nghiệm của $$f(x) = ax + b$$ ($$a \neq 0, b \neq 0$$) thì $$\dfrac{1}{x_0}$$ là nghiệm của $$g(x) = bx + a$$.
c) Cho $$f(x) = x^3 + ax^2 - abx + ab^2 + b^3$$. Chứng minh rằng $$-a - b$$ là một nghiệm của $$f(x)$$.

**Lời giải.**
a) $$f(-1) = a(-1)^2 + b(-1) + c = a - b + c = 0$$ (vì $$b = a + c$$). Vậy $$x = -1$$ là nghiệm của $$f(x)$$.

b) Ta có $$f(x_0) = ax_0 + b = 0 \Rightarrow x_0 = -\dfrac{b}{a}$$.

$$g\left(\frac{1}{x_0}\right) = b \cdot \frac{1}{x_0} + a = b \cdot \left(-\frac{a}{b}\right) + a = -a + a = 0.$$

Vậy $$\dfrac{1}{x_0}$$ là nghiệm của $$g(x)$$.

c) Ta có $$f(x) = x^2(x + a) - abx + b^2(a + b)$$.

$$\begin{aligned}
f(-a - b) &= (-a - b)^2(-b) - ab(-a - b) + b^2(a + b) \\
&= -b(a + b)^2 + ab(a + b) + b^2(a + b) \\
&= (a + b)\left[-b(a + b) + ab + b^2\right] = (a + b) \cdot 0 = 0.
\end{aligned}$$

Vậy $$-a - b$$ là một nghiệm của $$f(x)$$.

## 4. Tìm nghiệm của đa thức

**Ví dụ 4.**
a) Tìm nghiệm của đa thức $$x^2 - 5x + 6$$.
b) Tìm một nghiệm của đa thức $$A(x) = x^3 + ax^2 + bx + c$$ biết $$a - 2b + 4c = \dfrac{1}{2}$$.

**Lời giải.**
a)

$$\begin{aligned}
x^2 - 5x + 6 = 0 &\Leftrightarrow x^2 - 2x - 3x + 6 = 0 \\
&\Leftrightarrow x(x - 2) - 3(x - 2) = 0 \Leftrightarrow (x - 2)(x - 3) = 0 \\
&\Leftrightarrow x - 2 = 0 \text{ hoặc } x - 3 = 0 \Leftrightarrow x = 2 \text{ hoặc } x = 3.
\end{aligned}$$

Vậy đa thức $$x^2 - 5x + 6$$ có các nghiệm là $$x = 2$$, $$x = 3$$.

b) Ta có

$$a - 2b + 4c = \frac{1}{2} \Leftrightarrow a - 2b + 4c - \frac{1}{2} = 0$$

$$\Leftrightarrow \left(-\frac{1}{2}\right)^3 + \left(-\frac{1}{2}\right)^2 a + \left(-\frac{1}{2}\right) b + c = 0 \Rightarrow A\left(-\frac{1}{2}\right) = 0.$$

Vậy $$-\dfrac{1}{2}$$ là một nghiệm của $$A(x)$$.

## 5. Chứng minh đa thức không có nghiệm

**Ví dụ 5.** Chứng minh rằng đa thức $$B(x) = -x^2 + 6x - 10$$ không có nghiệm.

**Lời giải.**

$$\begin{aligned}
B(x) &= -(x^2 - 6x + 9) - 1 = -(x^2 - 3x - 3x + 9) - 1 \\
&= -\left[x(x - 3) - 3(x - 3)\right] - 1 = -(x - 3)^2 - 1 < 0 \quad \text{với mọi } x.
\end{aligned}$$

Vậy $$B(x)$$ không có nghiệm.

## 6. Xác định đa thức

**Ví dụ 6.1.** Xác định đa thức bậc hai $$f(x)$$ thỏa mãn $$f(-1) = 10$$, $$f(0) = 5$$, $$f(2) = 1$$.

**Lời giải.** Vì đa thức cần tìm là bậc $$2$$ nên ta đặt $$f(x) = ax^2 + bx + c$$ ($$a \neq 0$$).

Theo bài ra ta có $$f(0) = c = 5$$.

$$f(-1) = a - b + c = 10$$; $$f(2) = 4a + 2b + c = 1$$.

Suy ra được $$a = 1$$, $$b = -4$$, $$c = 5$$.

Vậy $$f(x) = x^2 - 4x + 5$$.

**Ví dụ 6.2.** Tìm đa thức $$g(x)$$ với $$x \in \mathbb{N}$$ biết $$g(1) = 1$$ và $$g(x) = 2g(x - 1) - 1$$.

**Lời giải.** Ta có $$g(1) = 2g(0) - 1 \Rightarrow g(0) = 1$$.

Giả sử $$g(n) = 1$$ thì $$g(n + 1) = 2g(n) - 1 = 2 \cdot 1 - 1 = 1$$.

Vậy theo nguyên lí quy nạp toán học $$g(x) = 1$$ với mọi $$x \in \mathbb{N}$$.

**Ví dụ 6.3.** Xác định đa thức $$h(x)$$ biết rằng với mọi $$x$$ thì $$h(x + 1) = 3x - 2$$.

**Lời giải.** Đặt $$y = x + 1 \Rightarrow x = y - 1$$.

Từ giả thiết suy ra $$h(y) = 3(y - 1) - 2 = 3y - 5$$.

Vậy $$h(x) = 3x - 5$$.

## 7. Chứng minh tính chất của đa thức thỏa mãn điều kiện cho trước

**Ví dụ 7.1.** Chứng minh rằng nếu $$f(x) = ax + b$$ có hai nghiệm phân biệt $$x_1$$ và $$x_2$$ thì $$a = b = 0$$.

**Lời giải.** Vì $$x_1, x_2$$ là nghiệm nên $$ax_1 + b = 0$$ và $$ax_2 + b = 0$$.

Suy ra $$(ax_1 + b) - (ax_2 + b) = 0 \Rightarrow a(x_1 - x_2) = 0 \Rightarrow a = 0$$ (vì $$x_1 \neq x_2$$). Kết hợp với $$ax_1 + b = 0 \Rightarrow b = 0$$.

**Ví dụ 7.2.** Chứng minh rằng nếu đa thức $$p(x) = ax + b$$ ($$a \neq 0$$) có nghiệm $$x_1$$ thì $$p(x) = a(x - x_1)$$.

**Lời giải.** Vì $$x_1$$ là nghiệm của $$p(x)$$ nên $$p(x_1) = ax_1 + b = 0$$.

$$\Rightarrow x_1 = -\frac{b}{a} \Rightarrow p(x) = a\left(x + \frac{b}{a}\right) = a(x - x_1).$$

## 8. Tìm tham số thỏa mãn điều kiện cho trước

**Ví dụ 8.** Cho $$h(x) = x^2 - mx + 3$$.
a) Tìm $$m$$ để $$h(x)$$ có nghiệm là $$-1$$.
b) Với $$m$$ vừa tìm được, tìm nghiệm thứ hai khác $$-1$$ của $$h(x)$$.

**Lời giải.**
a) Vì $$h(x)$$ có nghiệm là $$-1$$ nên ta có

$$h(-1) = 0 \Leftrightarrow 1 + m + 3 = 0 \Leftrightarrow m = -4.$$

b) Gọi $$a$$ là nghiệm của $$h(x)$$ ($$a \neq -1$$) thì

$$\begin{aligned}
h(a) = 0 &\Leftrightarrow a^2 + 4a + 3 = 0 \Leftrightarrow (a^2 + 3a) + (a + 3) = 0 \\
&\Leftrightarrow a(a + 3) + (a + 3) = 0 \Leftrightarrow (a + 1)(a + 3) = 0 \\
&\Rightarrow a + 3 = 0 \text{ (vì } a \neq -1\text{)} \Leftrightarrow a = -3.
\end{aligned}$$

## 9. Chứng minh đẳng thức, bất đẳng thức

**Ví dụ 9.1.** Chứng minh rằng $$x^3 - 8 = (x - 2)(x^2 + 2x + 4)$$.

**Lời giải.** Rút gọn vế phải của đẳng thức ta có

$$(x - 2)(x^2 + 2x + 4) = x^3 - 2x^2 + 2x^2 - 4x + 4x - 8 = x^3 - 8.$$

**Ví dụ 9.2.** Chứng minh rằng $$2x^2 - 8x + 9 > 0$$ với mọi $$x$$.

**Lời giải.**

$$\begin{aligned}
2x^2 - 8x + 9 &= 2(x^2 - 4x + 4) + 1 \\
&= 2(x^2 - 2x - 2x + 4) + 1 \\
&= 2\left[x(x - 2) - 2(x - 2)\right] + 1 \\
&= 2(x - 2)^2 + 1 \ge 1 > 0 \quad \text{với mọi } x.
\end{aligned}$$

## 10. Tìm giá trị nhỏ nhất, lớn nhất của đa thức

**Ví dụ 10.1.** Tìm giá trị nhỏ nhất của $$A = x^2 + 3x + 1$$.

**Lời giải.** Biến đổi $$A$$ ta được

$$\begin{aligned}
A &= x^2 + \frac{3}{2}x + \frac{3}{2}x + \frac{9}{4} - \frac{5}{4} \\
&= x\left(x + \frac{3}{2}\right) + \frac{3}{2}\left(x + \frac{3}{2}\right) - \frac{5}{4} \\
&= \left(x + \frac{3}{2}\right)^2 - \frac{5}{4} \ge -\frac{5}{4}.
\end{aligned}$$

Đẳng thức xảy ra khi $$x + \dfrac{3}{2} = 0 \Leftrightarrow x = -\dfrac{3}{2}$$.

Vậy $$\min A = -\dfrac{5}{4}$$ khi $$x = -\dfrac{3}{2}$$.

**Ví dụ 10.2.** Tìm giá trị lớn nhất của $$B = -x^2 + 8x + 2$$.

**Lời giải.** Biến đổi $$B$$ ta được

$$\begin{aligned}
B &= -(x^2 - 4x - 4x + 16) + 18 \\
&= -\left[x(x - 4) - 4(x - 4)\right] + 18 \\
&= -(x - 4)^2 + 18 \le 18.
\end{aligned}$$

Đẳng thức xảy ra khi $$x - 4 = 0 \Leftrightarrow x = 4$$.

Vậy $$\max B = 18$$ khi $$x = 4$$.

## 11. Tính tổng các số tự nhiên

**Ví dụ 11.** Cho đa thức $$f(x) = x^2 + k$$.
a) Tìm đa thức $$f(x) - f(x - 1)$$;
b) Áp dụng câu a hãy tính tổng $$S = 1 + 3 + 5 + \dots + (2n - 1)$$.

**Lời giải.**
a)

$$\begin{aligned}
f(x) - f(x - 1) &= (x^2 + k) - \left[(x - 1)^2 + k\right] \\
&= x^2 - (x - 1)(x - 1) = x^2 - x^2 + x + x - 1 = 2x - 1. \quad (*)
\end{aligned}$$

b) Thay $$x$$ lần lượt bằng $$1, 2, 3, \dots, n$$ vào $$(*)$$ ta được

$$\begin{aligned}
f(1) - f(0) &= 1; \\
f(2) - f(1) &= 3; \\
f(3) - f(2) &= 5; \\
&\dots \\
f(n) - f(n - 1) &= 2n - 1.
\end{aligned}$$

Cộng theo vế của các đẳng thức trên ta được

$$f(n) - f(0) = 1 + 3 + 5 + \dots + 2n - 1 = S.$$

Suy ra $$S = (n^2 + k) - (0 + k) = n^2$$.
