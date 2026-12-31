---
layout: ttt_article
title: "Sử dụng điều kiện có nghiệm của phương trình bậc hai để giải hệ phương trình"
issue: "194"
order: 120
pages: "12–13"
section: "Vượt vũ môn"
author: "Trịnh Phong Quang (GV. THCS Quảng Lạc, Nho Quan, Ninh Bình)"
---

*Phương trình bậc hai một ẩn $$ax^2 + bx + c = 0$$ ($$a \ne 0$$) có nghiệm khi $$\Delta \ge 0$$. Sau đây là một số bài toán giải hệ phương trình có sử dụng điều kiện có nghiệm của phương trình bậc hai để tìm ra khoảng giá trị của một ẩn.*

**Bài toán 1.** Giải hệ phương trình

$$
\left\{\begin{array}{l} (x^2 + 1)y = 4x \\ x^2 - 2x - y^3 = -9. \end{array}\right.
$$

**Lời giải.** Hệ đã cho tương đương với

$$
\left\{\begin{array}{ll} yx^2 - 4x + y = 0 & (1) \\ x^2 - 2x - y^3 + 9 = 0. & (2) \end{array}\right.
$$

- Nếu $$y = 0$$ thì từ $$(1)$$ suy ra $$x = 0$$, thay vào $$(2)$$ không thỏa mãn.
- Nếu $$y \ne 0$$, ta coi các phương trình $$(1)$$ và $$(2)$$ của hệ là phương trình bậc hai ẩn $$x$$.

Để phương trình $$(1)$$ và $$(2)$$ có nghiệm $$x$$ thì

$$
\left\{\begin{array}{l} \Delta'_1 = 4 - y^2 \ge 0 \\ \Delta'_2 = y^3 - 8 \ge 0 \end{array}\right. \Leftrightarrow \left\{\begin{array}{l} -2 \le y \le 2 \\ y \ge 2 \end{array}\right. \Leftrightarrow y = 2.
$$

Thay $$y = 2$$ vào $$(1)$$ và $$(2)$$ ta được

$$
\left\{\begin{array}{l} 2x^2 - 4x + 2 = 0 \\ x^2 - 2x + 1 = 0 \end{array}\right. \Leftrightarrow x = 1.
$$

Vậy hệ phương trình có nghiệm $$(x; y) = (1; 2)$$.

**Bài toán 2.** Giải hệ phương trình

$$
\left\{\begin{array}{l} x^2 + y^2 + z^2 + 2xy - xz - zy = 3 \\ x^2 + y^2 - 2xy - xz + zy = -1. \end{array}\right.
$$

**Lời giải.** Hệ phương trình tương đương với

$$
\left\{\begin{array}{l} (x + y)^2 - z(x + y) + z^2 - 3 = 0 \\ (x - y)^2 - z(x - y) + 1 = 0. \end{array}\right.
$$

Đặt $$\left\{\begin{array}{l} u = x + y \\ v = x - y \end{array}\right.$$, khi đó $$x = \dfrac{u + v}{2}$$; $$y = \dfrac{u - v}{2}$$.

Ta có

$$
\left\{\begin{array}{ll} u^2 - zu + z^2 - 3 = 0 & (1) \\ v^2 - zv + 1 = 0. & (2) \end{array}\right.
$$

Phương trình $$(1)$$, $$(2)$$ là phương trình bậc hai ẩn $$u$$ và ẩn $$v$$ có nghiệm khi

$$
\left\{\begin{array}{l} \Delta_1 \ge 0 \\ \Delta_2 \ge 0 \end{array}\right. \Leftrightarrow \left\{\begin{array}{l} z^2 \le 4 \\ z^2 \ge 4 \end{array}\right. \Leftrightarrow z^2 = 4 \Leftrightarrow z = \pm 2.
$$

- **TH1.** $$z = 2$$ thay vào $$(1)$$ và $$(2)$$ ta được

  $$
  \left\{\begin{array}{l} u^2 - 2u + 1 = 0 \\ v^2 - 2v + 1 = 0 \end{array}\right. \Leftrightarrow \left\{\begin{array}{l} (u - 1)^2 = 0 \\ (v - 1)^2 = 0 \end{array}\right. \Leftrightarrow u = v = 1 \Leftrightarrow \left\{\begin{array}{l} x = 1 \\ y = 0. \end{array}\right.
  $$

- **TH2.** $$z = -2$$, thay vào $$(1)$$, $$(2)$$ ta được

  $$
  \left\{\begin{array}{l} u^2 + 2u + 1 = 0 \\ v^2 + 2v + 1 = 0 \end{array}\right. \Leftrightarrow \left\{\begin{array}{l} (u + 1)^2 = 0 \\ (v + 1)^2 = 0 \end{array}\right. \Leftrightarrow u = v = -1 \Leftrightarrow \left\{\begin{array}{l} x = -1 \\ y = 0. \end{array}\right.
  $$

Vậy hệ phương trình có nghiệm $$(x; y; z)$$ là $$(1; 0; 2)$$, $$(-1; 0; -2)$$.

**Bài toán 3.** Giải hệ phương trình

$$
\left\{\begin{array}{ll} x^2y^2 - 2y + x^2 = 0 & (1) \\ x^3 + 2y^2 - 4y = -3. & (2) \end{array}\right.
$$

**Lời giải.**

- Nếu $$x = 0$$ thì từ $$(1)$$ suy ra $$y = 0$$, thay vào $$(2)$$ không thỏa mãn.
- Nếu $$x \ne 0$$, ta coi phương trình $$(1)$$ là phương trình bậc hai ẩn $$y$$.

Để phương trình $$(1)$$ có nghiệm thì

$$
\Delta' = 1 - x^4 \ge 0 \Leftrightarrow x^4 \le 1 \Leftrightarrow -1 \le x \le 1. \tag{3}
$$

Từ $$(2)$$ ta có

$$
x^3 = -3 - 2y^2 + 4y = -1 - 2(y - 1)^2 \le -1 \Rightarrow x \le -1. \tag{4}
$$

Từ $$(3)$$ và $$(4)$$ ta có $$x = -1$$.

Với $$x = -1$$ thay vào $$(1)$$ và $$(2)$$ ta được $$y = 1$$.

Vậy hệ phương trình có nghiệm $$(x, y) = (-1; 1)$$.

**Bài toán 4.** Giải hệ phương trình

$$
\left\{\begin{array}{ll} y + 2 = (3 - x)^3 & (1) \\ (2z - y)(y + 2) = 9 + 4y & (2) \\ x^2 + z^2 = 4x & (3) \\ z \ge 0. & (4) \end{array}\right.
$$

**Lời giải.** Từ phương trình $$(2)$$ ta có

$$
y^2 + 2y(3 - z) + 9 - 4z = 0. \tag{5}
$$

Ta coi phương trình $$(5)$$ là phương trình bậc hai ẩn $$y$$. Để phương trình có nghiệm thì

$$
\Delta'_5 = (3 - z)^2 - (9 - 4z) = z^2 - 2z \ge 0 \Leftrightarrow \left[\begin{array}{l} z \ge 2 \\ z \le 0. \end{array}\right.
$$

Mặt khác từ phương trình $$(3)$$ ta có

$$
x^2 - 4x + z^2 = 0. \tag{6}
$$

Ta coi phương trình $$(6)$$ là phương trình bậc hai ẩn $$x$$. Để phương trình này có nghiệm thì

$$
\Delta'_6 = 4 - z^2 \ge 0 \Leftrightarrow -2 \le z \le 2.
$$

Do đó $$z = 0$$ hoặc $$z = 2$$.

- **TH1.** $$z = 0$$, thay vào hệ phương trình ta có

  $$
  \left\{\begin{array}{l} y + 2 = (3 - x)^3 \\ y^2 + 6y + 9 = 0 \\ x(x - 4) = 0 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} \left\{\begin{array}{l} x = 0 \\ y + 2 = (3 - x)^3 \\ y^2 + 6y + 9 = 0 \end{array}\right. \quad \text{(I)} \\[10pt] \left\{\begin{array}{l} x = 4 \\ y + 2 = (3 - x)^3 \\ y^2 + 6y + 9 = 0 \end{array}\right. \quad \text{(II)} \end{array}\right.
  $$

  Hệ phương trình (I) vô nghiệm.

  $$
  \text{(II)} \Leftrightarrow \left\{\begin{array}{l} x = 4 \\ y + 2 = (3 - x)^3 \\ y^2 + 6y + 9 = 0 \end{array}\right. \Leftrightarrow \left\{\begin{array}{l} x = 4 \\ y + 2 = -1 \\ (y + 3)^2 = 0 \end{array}\right. \Leftrightarrow \left\{\begin{array}{l} x = 4 \\ y = -3. \end{array}\right.
  $$

- **TH2.** $$z = 2$$, thay vào hệ phương trình ta có

  $$
  \left\{\begin{array}{l} y + 2 = (3 - x)^3 \\ y^2 + 2y + 1 = 0 \\ x^2 - 4x + 4 = 0 \end{array}\right. \Leftrightarrow \left\{\begin{array}{l} x = 2 \\ y = -1. \end{array}\right.
  $$

Vậy hệ phương trình có nghiệm $$(x; y; z)$$ là $$(4; -3; 0)$$, $$(2; -1; 2)$$.

**Bài toán 5.** Giải hệ phương trình

$$
\left\{\begin{array}{ll} x^4 + y^2 = \dfrac{698}{81} & (1) \\ x^2 + y^2 + xy - 3x - 4y + 4 = 0. & (2) \end{array}\right.
$$

**Lời giải.** Ta có

$$
(2) \Leftrightarrow x^2 + (y - 3)x + (y - 2)^2 = 0. \tag{3}
$$

Ta coi phương trình $$(3)$$ là phương trình bậc hai ẩn $$x$$. Để phương trình $$(3)$$ có nghiệm thì

$$
\Delta_3 = (y - 3)^2 - 4(y - 2)^2 \ge 0 \Leftrightarrow -3y^2 + 10y - 7 \ge 0 \Leftrightarrow 1 \le y \le \frac{7}{3}.
$$

Mặt khác phương trình $$(2)$$ được viết lại như sau

$$
y^2 + (x - 4)y + x^2 - 3x + 4 = 0. \tag{4}
$$

Ta coi phương trình $$(4)$$ là phương trình bậc hai ẩn $$y$$. Để phương trình $$(4)$$ có nghiệm thì

$$
\Delta_4 = (x - 4)^2 - 4(x^2 - 3x + 4) \ge 0 \Leftrightarrow -3x^2 + 4x \ge 0 \Leftrightarrow 0 \le x \le \frac{4}{3}.
$$

Do đó $$x^4 + y^2 \le \dfrac{256}{81} + \dfrac{49}{9} = \dfrac{697}{81} < \dfrac{698}{81}$$ (Mâu thuẫn với $$(1)$$).

Vậy hệ phương trình đã cho vô nghiệm.

**Bài toán 6.** Giải hệ phương trình

$$
\left\{\begin{array}{l} x^2 + y^2 + z^2 = 1 \\ x^2 + y^2 - 2xy + 2yz - 2zx + 1 = 0. \end{array}\right.
$$

**Lời giải.** Hệ phương trình tương đương với

$$
\left\{\begin{array}{ll} x^2 + y^2 + z^2 = 1 & (1) \\ (x - y)^2 - 2z(x - y) + 1 = 0. & (2) \end{array}\right.
$$

Từ phương trình $$(1)$$ của hệ ta có

$$
z^2 \le 1 \Leftrightarrow \lvert z \rvert \le 1. \tag{3}
$$

Ta coi phương trình $$(2)$$ là phương trình bậc hai có ẩn là $$(x - y)$$. Để phương trình này có nghiệm thì

$$
\Delta'_2 = z^2 - 1 \ge 0 \Leftrightarrow z^2 \ge 1 \Leftrightarrow \lvert z \rvert \ge 1. \tag{4}
$$

Từ $$(3)$$ và $$(4)$$ suy ra $$\lvert z \rvert = 1 \Leftrightarrow z = \pm 1$$.

- **TH1.** $$z = 1$$ ta có $$x = 1, y = 0$$ hoặc $$x = 0, y = -1$$.
- **TH2.** $$z = -1$$ ta có $$x = -1, y = 0$$ hoặc $$x = 0, y = 1$$.

Vậy hệ phương trình có nghiệm $$(x; y; z)$$ là $$(1; 0; 1)$$; $$(0; -1; 1)$$; $$(-1; 0; -1)$$; $$(0; 1; -1)$$.
