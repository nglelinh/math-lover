---
layout: ttt_article
title: "Phương trình nghiệm nguyên (Tiếp theo kì trước)"
issue: "203"
order: 220
pages: "22–24"
section: "Dành cho các nhà toán học nhỏ"
author: "Lê Anh Tuấn (Quỳnh Lưu, Nghệ An)"
---

*(Tiếp theo kì trước)*

## 4. Tìm tập giá trị của một ẩn

*Cho phương trình $$F(x; y) = 0$$ thì tập giá trị của $$x$$ là các giá trị của $$x$$ để tồn tại $$y$$ thỏa mãn $$F(x; y) = 0$$. Tương tự tập giá trị của $$y$$ là các giá trị của $$y$$ để tồn tại $$x$$ thỏa mãn $$F(x; y) = 0$$.*

**Bài toán 14.** Tìm các số nguyên $$x, y$$ thỏa mãn $$x^2 + y^2 - xy = 3$$.

**Lời giải.** Phương trình đã cho tương đương với

$$x^2 - yx + (y^2 - 3) = 0. \qquad (1)$$

Coi phương trình (1) là phương trình bậc hai ẩn $$x$$ có nghiệm khi

$$\Delta \ge 0 \Leftrightarrow -3y^2 + 12 \ge 0 \Leftrightarrow -2 \le y \le 2.$$

Vì $$y$$ là số nguyên nên $$y \in \{\pm 2; \pm 1; 0\}$$.

Từ đó ta tìm được các nghiệm nguyên của phương trình là $$(x, y) \in \{(1; 2); (-1; -2); (-1; 1); (2; 1); (1; -1); (-2; -1)\}$$.

**Bài toán 15.** Tìm các số nguyên $$x, y$$ thỏa mãn $$2y + 1 = \sqrt{3 - 2x - x^2}$$. (1)

**Lời giải.** Vì $$2y + 1 = \sqrt{4 - (x + 1)^2}$$ nên

$$0 \le 2y + 1 \le 2 \Leftrightarrow -\dfrac{1}{2} \le y \le \dfrac{1}{2}.$$

Mà $$y$$ là số nguyên nên $$y = 0$$.

Thay $$y = 0$$ vào (1) ta có $$1 = \sqrt{4 - (x + 1)^2} \Leftrightarrow (x + 1)^2 = 3 \Leftrightarrow x = -1 \pm \sqrt{3}$$ (loại).

Vậy phương trình đã cho không có nghiệm nguyên.

**Bài toán 16.** Tìm các số nguyên $$x, y$$ thỏa mãn $$(x + 1)(x + y) = 2y(x - y)$$. (1)

**Lời giải.** Phương trình (1) tương đương với

$$x^2 - (y - 1)x + 2y^2 + y = 0. \qquad (2)$$

Phương trình (2) là phương trình bậc hai ẩn $$x$$ có nghiệm khi

$$\Delta = (y - 1)^2 - 4(2y^2 + y) \ge 0 \Leftrightarrow -7y^2 - 6y + 1 \ge 0 \Leftrightarrow -1 \le y \le \dfrac{1}{7}.$$

Từ đó suy ra $$y \in \{-1; 0\}$$.

- Nếu $$y = -1$$ thì $$x^2 + 2x + 1 = 0 \Leftrightarrow x = -1$$.
- Nếu $$y = 0$$ thì $$x^2 + x = 0 \Leftrightarrow x = 0$$ hoặc $$x = -1$$.

Phương trình có các nghiệm nguyên là $$(x; y) \in \{(-1; -1); (0; 0); (-1; 0)\}$$.

## 5. Sử dụng bất đẳng thức

*Trong một số bài toán giải phương trình nghiệm nguyên ta chứng minh được vế này lớn hơn hoặc bằng vế kia của phương trình, khi đó nghiệm nguyên của phương trình là các giá trị nguyên của biến để hai vế bằng nhau; có một số bài lại sử dụng bất đẳng thức để tìm miền giá trị của biến sau đó thử chọn.*

**Bài toán 17.** Tìm nghiệm nguyên dương của phương trình $$(x^2 + y^2)(x^2 + 1) = 4x^2 y$$.

**Lời giải.** Áp dụng bất đẳng thức AM-GM cho hai số dương ta có

$$(x^2 + y^2)(x^2 + 1) \ge 2xy \cdot 2x = 4x^2 y.$$

Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} x = y \\ x = 1 \end{cases} \Leftrightarrow x = y = 1.$$

Vậy phương trình có nghiệm nguyên dương $$(x; y) = (1; 1)$$.

**Bài toán 18.** Tìm các nghiệm nguyên dương của phương trình $$\dfrac{x}{y} + \dfrac{y}{x} = \dfrac{4}{z}$$. (1)

**Lời giải.** Áp dụng bất đẳng thức AM-GM ta có $$\dfrac{4}{z} = \dfrac{x}{y} + \dfrac{y}{x} \ge 2 \Rightarrow z \le 2$$.

Suy ra $$z = 1$$ hoặc $$z = 2$$.

- Nếu $$z = 1$$, thay vào (1) ta có $$\dfrac{x}{y} + \dfrac{y}{x} = 4$$. (2)

  Đặt $$t = \dfrac{x}{y}$$ thì (2) trở thành

  $$t + \dfrac{1}{t} = 4 \Rightarrow t^2 - 4t + 1 = 0 \Rightarrow t = 2 \pm \sqrt{3} \quad \text{(loại)}.$$

- Nếu $$z = 2$$, thay vào (1) ta có

  $$\dfrac{x}{y} + \dfrac{y}{x} = 2 \Rightarrow x = y = 1.$$

Vậy phương trình có nghiệm nguyên dương duy nhất là $$(x, y, z) = (1, 1, 2)$$.

**Bài toán 19.** Chứng minh rằng phương trình sau không có nghiệm nguyên dương

$$x^{17} + y^{17} = 19^{17}. \qquad (1)$$

**Lời giải.** Giả sử tồn tại các số nguyên dương $$x, y$$ thỏa mãn (1), dễ suy ra $$1 \le x \le y < 19$$.

Ta có $$x^{17} + y^{17} = 19^{17} \ge (y + 1)^{17} > y^{17} + 17y^{16} > y^{17} + 17x^{16}$$.

Suy ra $$x > 17$$.

Do đó $$x = y = 18$$.

Thử lại, $$x = y = 18$$ không thỏa mãn.

Vậy phương trình đã cho không có nghiệm nguyên dương.

**Bài toán 20.** Tìm nghiệm nguyên của phương trình $$(x^2 + 4y^2 + 28)^2 = 17(x^4 + y^4 + 14y^2 + 49)$$.

**Lời giải.** Áp dụng bất đẳng thức Bunyakovsky ta có

$$17(x^4 + y^4 + 14y^2 + 49) = \left[x^4 + (y^2 + 7)^2\right]\left[1^2 + 4^2\right] \ge \left[x^2 \cdot 1 + 4 \cdot (y^2 + 7)\right]^2 = (x^2 + 4y^2 + 28)^2.$$

Đẳng thức xảy ra khi

$$\dfrac{x^2}{1} = \dfrac{y^2 + 7}{4} \Leftrightarrow 4x^2 = y^2 + 7.$$

Từ đó ta tìm được phương trình có nghiệm nguyên $$(x; y) = (2; 3)$$.

## 6. Nguyên lí kẹp

Với các số nguyên dương $$n, k$$ thì:

- Nếu $$n < k < n + 2$$ thì $$k = n + 1$$.
- Nếu $$n(n + 1) < k(k + 1) < (n + 2)(n + 3)$$ thì $$k = n + 1$$.
- Nếu $$n^2 < k^2 < (n + 2)^2$$ thì $$k = n + 1$$.
- Nếu $$n^3 < k^3 < (n + 2)^3$$ thì $$k = n + 1$$.

**Bài toán 21.** Tìm nghiệm nguyên của phương trình $$(x + 1)^4 - (x - 1)^4 = y^3$$.

**Lời giải.** Ta có

$$(x + 1)^4 - (x - 1)^4 = y^3 \Leftrightarrow 4x(2x^2 + 2) = y^3 \Leftrightarrow 8x^3 + 8x = y^3.$$

- Nếu $$x \ge 1$$:

  $$8x^3 < 8x^3 + 8x < (2x + 1)^3 = 8x^3 + 12x^2 + 6x + 1 \quad \text{(Do } 12x^2 - 2x + 1 > 0\text{)}.$$

  Hay $$(2x)^3 < y^3 < (2x + 1)^3$$ (không tồn tại số nguyên $$y$$ thỏa mãn).

- Nếu $$x \le -1$$, chứng minh tương tự suy ra $$y$$ không tồn tại.
- Nếu $$x = 0 \Rightarrow y = 0$$.

Vậy phương trình có nghiệm nguyên $$(x; y) = (0; 0)$$.

**Bài toán 22.** Tìm nghiệm nguyên của phương trình $$x^4 - y^4 = 3y^2 + 1$$.

**Lời giải.** Ta có

$$x^4 - y^4 = 3y^2 + 1 \Leftrightarrow x^4 = y^4 + 3y^2 + 1.$$

Mà $$(y^2 + 1)^2 \le y^4 + 3y^2 + 1 < (y^2 + 2)^2 \Rightarrow y^4 + 3y^2 + 1 = (y^2 + 1)^2 \Leftrightarrow y = 0$$.

Từ đó $$x^4 = 1 \Leftrightarrow x = \pm 1$$.

Vậy phương trình có nghiệm nguyên $$(x; y) \in \{(1; 0); (-1; 0)\}$$.

**Bài toán 23.** Tìm số nguyên $$x$$ để $$P = x^4 + 2x^3 + 2x^2 + x + 3$$ là một số chính phương.

**Lời giải.** Đặt $$P = y^2$$, $$y \in \mathbb{N}$$.

Ta có

$$y^2 = x^4 + 2x^3 + 2x^2 + x + 3 = (x^2 + x)^2 + (x^2 + x + 3) > (x^2 + x)^2.$$

Lại có

$$y^2 = x^4 + 2x^3 + 2x^2 + x + 3 = (x^2 + x)^2 + 4(x^2 + x) + 4 - 3x^2 - 3x - 1 < (x^2 + x + 2)^2.$$

Do đó $$(x^2 + x)^2 < y^2 < (x^2 + x + 2)^2$$.

Suy ra $$y^2 = (x^2 + x + 1)^2$$.

Từ đó ta có

$$(x^2 + x + 1)^2 = x^4 + 2x^3 + 2x^2 + x + 3 \Leftrightarrow x^2 + x - 2 = 0 \Leftrightarrow \left[\begin{aligned} x &= -2 \\ x &= 1. \end{aligned}\right.$$

Thay $$x = -2; x = 1$$ vào biểu thức $$P$$ đều cho $$P = 9$$ là một số chính phương.

Vậy $$x = -2$$ và $$x = 1$$ thỏa mãn đề bài toán.

## 7. Phương pháp cực hạn

*Khi giả sử phương trình có nghiệm nguyên nào đó mà có thể dẫn đến giá trị của ẩn chia hết cho mọi lũy thừa của một số khác $$0$$ thì giá trị đó chỉ có thể là $$0$$.*

**Bài toán 24.** Tìm nghiệm nguyên của phương trình $$x^2 + y^2 = 3z^2$$. (1)

**Lời giải.** Nếu $$x$$ không chia hết cho $$3$$ thì $$x^2 \equiv 1 \pmod{3} \Rightarrow y^2 \equiv 2 \pmod{3}$$: vô lí.

Do đó $$x$$ chia hết cho $$3$$ nên $$x = 3x_1$$ ($$x_1 \in \mathbb{Z}$$). Thay vào (1) ta có

$$9x_1^2 + y^2 = 3z^2. \qquad (2)$$

Suy ra $$y$$ chia hết cho $$3$$ nên $$y = 3y_1$$ với ($$y_1 \in \mathbb{Z}$$). Thay vào (2) ta có

$$9x_1^2 + 9y_1^2 = 3z^2 \Leftrightarrow 3x_1^2 + 3y_1^2 = z^2. \qquad (3)$$

Do đó $$z$$ chia hết cho $$3$$ nên $$z = 3z_1$$ ($$z_1 \in \mathbb{Z}$$). Thay vào (3) ta có

$$3x_1^2 + 3y_1^2 = 9z_1^2 \Leftrightarrow x_1^2 + y_1^2 = 3z_1^2$$

nên $$(x_1; y_1; z_1)$$ là nghiệm. Tiếp tục quá trình này ta thấy nếu $$(x_0; y_0; z_0)$$ là nghiệm thì $$\left(\dfrac{x_0}{3^k}; \dfrac{y_0}{3^k}; \dfrac{z_0}{3^k}\right)$$ cũng là nghiệm của phương trình với mọi số tự nhiên $$k$$.

Do đó phương trình chỉ có nghiệm nguyên là $$(x, y, z) = (0; 0; 0)$$.

**Bài toán 25.** Tìm nghiệm nguyên của phương trình $$8x^4 + 4y^4 + 2z^4 = t^4$$.

**Lời giải.** Giả sử $$(x_0, y_0, z_0, t_0)$$ là một nghiệm của phương trình thì

$$8x_0^4 + 4y_0^4 + 2z_0^4 = t_0^4 \Rightarrow t_0 \;\vdots\; 2 \Rightarrow t_0 = 2t_1 \quad (t_1 \in \mathbb{Z}).$$

Ta được $$4x_0^4 + 2y_0^4 + z_0^4 = 8t_1^4 \Rightarrow z_0 \;\vdots\; 2 \Rightarrow z_0 = 2z_1$$ ($$z_1 \in \mathbb{Z}$$).

Ta được $$2x_0^4 + y_0^4 + 8z_1^4 = 4t_1^4 \Rightarrow y_0 \;\vdots\; 2 \Rightarrow y_0 = 2y_1$$ ($$y_1 \in \mathbb{Z}$$).

Ta được $$x_0^4 + 8y_1^4 + 4z_1^4 = 2t_1^4 \Rightarrow x_0 \;\vdots\; 2 \Rightarrow x_0 = 2x_1$$ ($$x_1 \in \mathbb{Z}$$).

Ta được $$8x_1^4 + 4y_1^4 + 2z_1^4 = t_1^4$$.

Suy ra $$(x_1, y_1, z_1, t_1)$$ cũng là nghiệm nguyên của phương trình.

Tương tự $$\left(\dfrac{x_0}{2^k}, \dfrac{y_0}{2^k}, \dfrac{z_0}{2^k}, \dfrac{t_0}{2^k}\right)$$ cũng là nghiệm nguyên của phương trình với mọi số tự nhiên $$k$$.

Do đó phương trình chỉ có nghiệm nguyên là $$(x, y, z, t) = (0; 0; 0; 0)$$.

*Chắc chắn còn nhiều phương pháp để giải phương trình nghiệm nguyên và còn nhiều bài tập hấp dẫn khác. Mong các bạn tiếp tục trao đổi vấn đề này. Mời các bạn giải một số bài tập sau:*

## Bài tập

**Bài 1.** Giải các phương trình nghiệm nguyên

a) $$2y^2 x + x + y + 1 = x^2 + 2y^2 + xy$$.
b) $$y^3 - x^3 = 2x + 1$$.
c) $$x^3 + 2y^3 = 4z^3$$.

**Bài 2.** Tìm các số nguyên dương đôi một khác nhau $$x, y, z$$ thỏa mãn $$x^3 + y^3 + z^3 = (x + y + z)^2$$.

**Bài 3.** Tìm các số nguyên $$m$$ để phương trình $$x^2 - mx + m^2 - 3 = 0$$ có nghiệm nguyên. Tìm nghiệm nguyên ứng với các giá trị của $$m$$ vừa tìm được.
