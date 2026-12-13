---
layout: ttt_article
title: "Ứng dụng của một hằng đẳng thức"
issue: "188-189"
section: "Học ra sao"
author: "Trần Văn Hưng (GV. THCS Yên Thanh, Thanh Lộc, Can Lộc, Hà Tĩnh)"
pages: "15–16"
order: 150
---

Khi giải toán, việc sử dụng các hằng đẳng thức một cách hợp lí giúp ta tìm ra lời giải ngắn gọn cho nhiều bài toán.

- Ta có hằng đẳng thức

$$a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca).$$

- **Nhận xét:**
  - Nếu $$a^3 + b^3 + c^3 - 3abc = 0$$ thì $$a + b + c = 0$$ hoặc $$a = b = c$$.
  - Nếu $$a + b + c = 0$$ hoặc $$a = b = c$$ thì $$a^3 + b^3 + c^3 - 3abc = 0$$.

*Bạn đọc tự chứng minh hằng đẳng thức và hai nhận xét trên. Bài viết này chúng tôi xin giới thiệu một số bài toán vận dụng hằng đẳng thức trên.*

**Bài toán 1.** Cho các số thực $$a, b, c$$ khác $$0$$ thỏa mãn $$a^3 + b^3 + c^3 = 3abc$$. Tính giá trị của biểu thức

$$M = \left(1 + \frac{a}{b}\right)\left(1 + \frac{b}{c}\right)\left(1 + \frac{c}{a}\right).$$

**Lời giải.** Vì $$a^3 + b^3 + c^3 = 3abc$$ nên $$a + b + c = 0$$ hoặc $$a = b = c$$.

- Nếu $$a + b + c = 0$$ thì

$$M = \left(1 + \frac{a}{b}\right)\left(1 + \frac{b}{c}\right)\left(1 + \frac{c}{a}\right) = \frac{a + b}{b} \cdot \frac{b + c}{c} \cdot \frac{c + a}{a} = \frac{(-c)}{b} \cdot \frac{(-a)}{c} \cdot \frac{(-b)}{a} = -1.$$

- Nếu $$a = b = c$$ thì $$M = (1 + 1)(1 + 1)(1 + 1) = 8$$.

**Bài toán 2.** Giải hệ phương trình

$$\begin{cases} x^3 + y^3 = 6xy - 8 \\ 2x + y = 1. \end{cases}$$

**Lời giải.** Ta có

$$x^3 + y^3 = 6xy - 8 \Leftrightarrow x^3 + y^3 + 2^3 - 3 \cdot x \cdot y \cdot 2 = 0 \Leftrightarrow \left[\begin{aligned} x + y + 2 &= 0 \\ x = y &= 2. \end{aligned}\right.$$

- Nếu $$x + y + 2 = 0$$ thì ta có

$$\begin{cases} x + y + 2 = 0 \\ 2x + y = 1 \end{cases} \Leftrightarrow \begin{cases} x = 3 \\ y = -5. \end{cases}$$

- Nếu $$x = y = 2$$ (không thoả mãn).

Vậy hệ phương trình có nghiệm $$(x; y) = (3; -5)$$.

**Bài toán 3.** Giải phương trình

$$27(x - 3)^3 = 8(x - 2)^3 + (x - 5)^3.$$

**Lời giải.** Phương trình đã cho tương đương với

$$(3x - 9)^3 + (4 - 2x)^3 + (5 - x)^3 = 0. \quad (1)$$

Ta có $$(3x - 9) + (4 - 2x) + (5 - x) = 0$$. (2)

Từ (1) và (2) suy ra $$3(3x - 9)(4 - 2x)(5 - x) = 0$$.

Suy ra $$x = 3$$ hoặc $$x = 2$$ hoặc $$x = 5$$.

Vậy tập nghiệm của phương trình đã cho là $$S = \{2;\; 3;\; 5\}$$.

**Bài toán 4.** Cho các số thực $$a, b, c$$ phân biệt khác $$0$$ thỏa mãn $$a + b + c = 0$$. Tính giá trị của biểu thức

$$P = \left(\frac{b - c}{a} + \frac{c - a}{b} + \frac{a - b}{c}\right)\left(\frac{a}{b - c} + \frac{b}{c - a} + \frac{c}{a - b}\right).$$

**Lời giải.** Ta đặt $$M = \frac{b - c}{a} + \frac{c - a}{b} + \frac{a - b}{c}$$.

Khi đó

$$M \cdot \frac{a}{b - c} = 1 + \frac{a}{b - c}\left(\frac{c - a}{b} + \frac{a - b}{c}\right) = 1 + \frac{a}{b - c} \cdot \frac{c^2 - ca + ba - b^2}{bc} = 1 + \frac{2a^2}{bc} = 1 + \frac{2a^3}{abc}.$$

Tương tự ta có

$$M \cdot \frac{b}{c - a} = 1 + \frac{2b^3}{abc} \quad \text{và} \quad M \cdot \frac{c}{a - b} = 1 + \frac{2c^3}{abc}.$$

Do đó

$$P = 3 + \frac{2(a^3 + b^3 + c^3)}{abc}.$$

Vì $$a + b + c = 0$$ nên $$a^3 + b^3 + c^3 = 3abc$$.

Suy ra $$P = 9$$.

**Bài toán 5.** Giả sử bộ ba số $$\frac{a}{b - c};\; \frac{b}{c - a};\; \frac{c}{a - b}$$ là nghiệm của phương trình

$$\frac{x^2}{yz} + \frac{y^2}{zx} + \frac{z^2}{xy} = 3.$$

Chứng minh bộ ba số $$\frac{a}{(b - c)^2};\; \frac{b}{(c - a)^2};\; \frac{c}{(a - b)^2}$$ cũng là nghiệm của phương trình đó.

**Lời giải.** Ta có

$$\frac{x^2}{yz} + \frac{y^2}{zx} + \frac{z^2}{xy} = 3 \Leftrightarrow x^3 + y^3 + z^3 - 3xyz = 0.$$

Do đó $$x = y = z$$ hoặc $$x + y + z = 0$$.

Vì nghiệm của phương trình đã cho là bộ ba số khác $$0$$ nên các số $$a, b, c$$ là ba số khác nhau và khác $$0$$.

- Nếu $$\frac{a}{b - c} = \frac{b}{c - a} = \frac{c}{a - b} = k \ne 0$$

$$\Rightarrow a = k(b - c),\; b = k(c - a),\; c = k(a - b).$$

Suy ra $$a + b + c = 0 \Leftrightarrow a + b = -c$$.

Từ

$$\frac{a}{b - c} = \frac{b}{c - a} \Leftrightarrow \frac{a}{b + a + b} = \frac{b}{-a - b - a} \Leftrightarrow (a + b)^2 + a^2 + b^2 = 0 \Leftrightarrow a = b = 0 \Rightarrow a = b = c = 0 \text{ (loại).}$$

- Nếu $$\frac{a}{b - c} + \frac{b}{c - a} + \frac{c}{a - b} = 0$$

$$\Rightarrow \frac{a}{b - c} = \frac{b}{a - c} + \frac{c}{b - a} = \frac{b(b - a) + c(a - c)}{(c - a)(a - b)}$$

$$\Rightarrow \frac{a}{(b - c)^2} = \frac{b^2 - ba + ca - c^2}{(a - b)(b - c)(c - a)}. \quad (1)$$

Tương tự ta có

$$\frac{b}{(c - a)^2} = \frac{c^2 - cb + ab - a^2}{(a - b)(b - c)(c - a)}. \quad (2)$$

$$\frac{c}{(a - b)^2} = \frac{a^2 - ac + bc - b^2}{(a - b)(b - c)(c - a)}. \quad (3)$$

Từ (1), (2), (3) suy ra

$$\frac{a}{(b - c)^2} + \frac{b}{(c - a)^2} + \frac{c}{(a - b)^2} = 0.$$

Đặt $$m = \frac{a}{(b - c)^2};\; n = \frac{b}{(c - a)^2};\; p = \frac{c}{(a - b)^2}$$ thì $$m + n + p = 0$$, suy ra $$m^3 + n^3 + p^3 = 3mnp$$

$$\Rightarrow \frac{m^2}{np} + \frac{n^2}{mp} + \frac{p^2}{mn} = 3.$$

Vậy bộ ba số $$\frac{a}{(b - c)^2};\; \frac{b}{(c - a)^2};\; \frac{c}{(a - b)^2}$$ cũng là nghiệm của phương trình đã cho.

## Bài tập vận dụng

**Bài 1.** Tính giá trị của các biểu thức

a) $$M = \frac{(a + b + c)^3}{a^3 + b^3 + c^3}$$, với $$a, b, c$$ là các số thực thỏa mãn $$a^3 + b^3 + c^3 - 3abc = 0$$ và $$a + b + c \ne 0$$.

b) $$N = \left(1 + \frac{a}{b}\right)\left(1 + \frac{b}{c}\right)\left(1 + \frac{c}{a}\right)$$, với $$a, b, c$$ là các số thực khác $$0$$ thỏa mãn $$a^3 b^3 + b^3 c^3 + c^3 a^3 = 3a^2 b^2 c^2$$.

**Bài 2.** Cho $$\frac{1}{x + y} + \frac{1}{y + z} + \frac{1}{z + x} = 0$$. Tính giá trị của biểu thức

$$P = \frac{(y + z)(z + x)}{(x + y)^2} + \frac{(x + y)(z + x)}{(z + y)^2} + \frac{(y + x)(z + y)}{(x + z)^2}.$$

**Bài 3.** Cho $$a, b, c$$ là các số nguyên thỏa mãn $$a + b + c = (a - b)(b - c)(c - a)$$. Chứng minh rằng $$(a - b)^3 + (b - c)^3 + (c - a)^3$$ chia hết cho $$81$$.

**Bài 4.** Giải hệ phương trình

a)

$$\begin{cases} x^3 + 27y^3 = 27xy - 27 \\ x + y = 4; \end{cases}$$

b)

$$\begin{cases} x + y + z = 0 \\ x^2 + y^2 + z^2 = 6 \\ x^3 + y^3 + z^3 = 6. \end{cases}$$
