---
layout: ttt_article
title: "Bất đẳng thức trên các hệ số của phương trình bậc hai"
issue: "267"
order: 50
pages: "5–6"
section: "Giải toán thế nào?"
author: "Nguyễn Thanh Giang (Trường THPT chuyên Hưng Yên)"
permalink: /ttt/267/05-bat-dang-thuc-tren-cac-he-so-cua-phuong-trinh-bac-hai/
---

Bài viết này giới thiệu với các bạn một số bài toán chứng minh bất đẳng thức và tìm cực trị các biểu thức chứa hệ số của phương trình bậc hai.

**Ví dụ 1.** Biết $$a, b$$ là các số thực thay đổi sao cho phương trình $$x^2 - 2ax + 2a^2 + b^2 - 5 = 0$$ có nghiệm. Chứng minh rằng

$$P = (a + 1)(b + 1) \ge -2.$$

**Lời giải.** Ta viết phương trình đã cho dưới dạng $$(x - a)^2 = 5 - a^2 - b^2$$. Phương trình này có nghiệm khi $$5 - a^2 - b^2 \ge 0 \Leftrightarrow a^2 + b^2 \le 5$$.

Ta có

$$2P + a^2 + b^2 = a^2 + b^2 + 2ab + 2a + 2b + 2 = (a + b + 1)^2 + 1 \ge 1.$$

Do đó $$2P \ge 1 - (a^2 + b^2) \ge 1 - 5 = -4 \Rightarrow P \ge -2$$.

**Ví dụ 2.** Biết phương trình $$ax^2 + bx + c = 0$$ với $$b > a > 0$$ có nhiều nhất một nghiệm. Tìm giá trị nhỏ nhất của biểu thức

$$P = \frac{a + b + c}{b - a}.$$

**Lời giải.** Phương trình $$ax^2 + bx + c = 0$$ có nhiều nhất một nghiệm nên $$b^2 - 4ac \le 0$$.

Kết hợp với $$b > a > 0$$ ta có $$c \ge \dfrac{b^2}{4a}$$. Khi đó

$$\begin{aligned}
P = \frac{a + b + c}{b - a} &\ge \frac{a + b + \dfrac{b^2}{4a}}{b - a} = \frac{4a^2 + 4ab + b^2}{4a(b - a)} \\
&= \frac{(16a^2 - 8ab + b^2) + 12a(b - a)}{4a(b - a)} = \frac{(4a - b)^2}{4a(b - a)} + 3 \ge 3.
\end{aligned}$$

Dấu đẳng thức xảy ra khi $$b = c = 4a$$.

Vậy giá trị nhỏ nhất của $$P$$ là 3.

**Ví dụ 3.** Biết phương trình $$ax^2 + bx + c = 0$$ ($$a \ne 0$$) vô nghiệm. Chứng minh rằng

$$\frac{5a - 3b + 3c}{a - b + c} > 1.$$

**Lời giải.** Theo giả thiết ta có $$b^2 - 4ac < 0$$ suy ra $$ac > \dfrac{b^2}{4}$$.

Bất đẳng thức cần chứng minh tương đương với

$$\frac{5a - 3b + 3c}{a - b + c} - 1 > 0 \quad \text{hay} \quad \frac{2a - b + c}{a - b + c} > 0.$$

Ta có

$$\begin{aligned}
(2a - b + c)(a - b + c) &= a(a - b + c) + (a - b + c)^2 \\
&= a^2 - ab + ac + (a - b + c)^2 \\
&> a^2 - ab + \frac{b^2}{4} + (a - b + c)^2 \\
&= \left(a - \frac{b}{2}\right)^2 + (a - b + c)^2 \ge 0.
\end{aligned}$$

Suy ra $$\dfrac{2a - b + c}{a - b + c} > 0$$.

**Ví dụ 4.** Biết phương trình $$ax^2 + bx + c = 0$$ ($$a \ne 0$$) có hai nghiệm $$m, n$$ thỏa mãn $$0 \le m \le n \le 1$$. Tìm giá trị lớn nhất của biểu thức

$$Q = \frac{5a^2 - 6ab + b^2}{2a^2 - 2ab + ac}.$$

**Lời giải.** Theo định lí Viète ta có $$m + n = -\dfrac{b}{a}$$, $$mn = \dfrac{c}{a}$$.

Do đó

$$Q = \frac{5a^2 - 6ab + b^2}{2a^2 - 2ab + ac} = \frac{5 - \dfrac{6b}{a} + \dfrac{b^2}{a^2}}{2 - \dfrac{2b}{a} + \dfrac{c}{a}} = \frac{5 + 6(m + n) + (m + n)^2}{2 + 2(m + n) + mn}.$$

Từ giả thiết $$0 \le m \le n \le 1$$ ta có

$$(m + n)^2 = m^2 + 2mn + n^2 \le 3mn + 1.$$

Do đó

$$Q \le \frac{5 + 6(m + n) + 3mn + 1}{2 + 2(m + n) + mn} = 3.$$

Dấu đẳng thức xảy ra khi $$m^2 = mn, n^2 = 1$$ hay $$m = n = 1$$ hoặc $$m = 0, n = 1$$. Suy ra $$2a = -b = 2c \ne 0$$ hoặc $$b = -a \ne 0, c = 0$$.

Vậy giá trị lớn nhất của $$Q$$ là 3.

**Ví dụ 5.** Biết phương trình $$x^2 + bx + c = 0$$ có hai nghiệm dương $$x_1, x_2$$ thỏa mãn $$x_1 x_2 \ge 1$$. Tìm giá trị nhỏ nhất của

$$P = \frac{3b^2 - 4c + b + 2}{b^2 + 1}.$$

**Lời giải.** Từ giả thiết và theo định lí Viète ta có $$x_1 + x_2 = -b > 0$$, suy ra $$b < 0$$.

Do $$x_1 x_2 \ge 1$$ nên $$b^2 = (x_1 + x_2)^2 \ge 4x_1 x_2 \ge 4$$, suy ra $$b \le -2$$.

Mặt khác, phương trình có hai nghiệm nên $$\Delta = b^2 - 4c \ge 0$$, suy ra $$b^2 \ge 4c$$.

Khi đó

$$P = \frac{3b^2 - 4c + b + 2}{b^2 + 1} \ge \frac{2b^2 + b + 2}{b^2 + 1}.$$

Với dự đoán giá trị nhỏ nhất của $$P$$ đạt được khi $$b = -2$$ lúc đó $$P = \dfrac{8}{5}$$ nên ta xét

$$\frac{2b^2 + b + 2}{b^2 + 1} - \frac{8}{5} = \frac{2b^2 + 5b + 2}{5(b^2 + 1)} = \frac{(b + 2)(2b + 1)}{5(b^2 + 1)} \ge 0$$

với $$b \le -2$$.

Dấu đẳng thức xảy ra khi $$b = -2, c = 1$$.

Vậy giá trị nhỏ nhất của $$P$$ là $$\dfrac{8}{5}$$.

**Ví dụ 6.** Biết phương trình $$ax^2 + bx + c = 0$$ ($$a \ne 0$$) có hai nghiệm $$x_1, x_2$$ thỏa mãn $$0 \le x_1 \le x_2 \le 1$$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức

$$P = \frac{(a - b)(2a - c)}{a(a - b + c)}.$$

**Lời giải.** Ta có

$$\begin{aligned}
P = \frac{2a^2 - 2ab - ac + bc}{a^2 - ab + ac} &= \frac{2 - \dfrac{2b}{a} - \dfrac{c}{a} + \dfrac{bc}{a^2}}{1 - \dfrac{b}{a} + \dfrac{c}{a}} \\
&= \frac{2 + 2(x_1 + x_2) - x_1 x_2 - x_1 x_2(x_1 + x_2)}{1 + x_1 + x_2 + x_1 x_2} \\
&= 2 - \frac{x_1 x_2(3 + x_1 + x_2)}{1 + x_1 + x_2 + x_1 x_2} \le 2.
\end{aligned}$$

Dấu đẳng thức xảy ra khi $$x_1 = 0, x_2 = -\dfrac{b}{a}$$. Khi đó $$0 \le \dfrac{-b}{a} \le 1, c = 0$$.

Vậy giá trị lớn nhất của $$P$$ là 2.

Do $$0 \le x_1 \le x_2 \le 1$$ nên

$$x_1 + x_2 \ge x_1^2 + x_2^2 \ge 2x_1 x_2 \quad \text{và} \quad 0 \le x_1 + x_2 \le 2 \Rightarrow -x_1 x_2(x_1 + x_2) \ge -2x_1 x_2.$$

Do đó

$$\begin{aligned}
P &= \frac{2 + 2(x_1 + x_2) - x_1 x_2 - x_1 x_2(x_1 + x_2)}{1 + x_1 + x_2 + x_1 x_2} \\
&\ge \frac{2 + 4x_1 x_2 - x_1 x_2 - 2x_1 x_2}{1 + x_1 + x_2 + x_1 x_2} = \frac{4(2 + x_1 x_2)}{4(1 + x_1 + x_2 + x_1 x_2)} \\
&= \frac{(3 - x_1)(3 - x_2) - 1 + 3(x_1 + x_2 + x_1 x_2)}{4(1 + x_1 + x_2 + x_1 x_2)} \\
&\ge \frac{2 \cdot 2 - 1 + 3(x_1 + x_2 + x_1 x_2)}{4(1 + x_1 + x_2 + x_1 x_2)} = \frac{3}{4}.
\end{aligned}$$

Dấu đẳng thức xảy ra khi $$x_1 = x_2 = 1$$. Khi đó $$a = c = -\dfrac{b}{2}$$. Vậy giá trị nhỏ nhất của $$P$$ là $$\dfrac{3}{4}$$.
