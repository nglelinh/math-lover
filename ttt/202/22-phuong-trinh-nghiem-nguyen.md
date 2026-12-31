---
layout: ttt_article
title: "Phương trình nghiệm nguyên"
slug: "phuong-trinh-nghiem-nguyen"
issue: "202"
order: 220
pages: "22-24"
section: "Dành cho các nhà toán học nhỏ"
author: "Lê Anh Tuấn"
lang: vi
permalink: /ttt/202/phuong-trinh-nghiem-nguyen/
---

*Lê Anh Tuấn (Quỳnh Lưu, Nghệ An)*

Phương trình nghiệm nguyên là một chuyên đề hay và quan trọng với học sinh giỏi bởi các kiến thức để giải quyết bài toán này rất phong phú. Những kiến thức nào thường được sử dụng để giải phương trình nghiệm nguyên?

## 1. Đưa biểu thức chứa ẩn về dạng tích

**Bài toán 1.** Tìm các nghiệm nguyên của phương trình:

$$y^3 - x^3 = 91.$$

*Lời giải.* Phương trình tương đương với $$(y - x)(y^2 + xy + x^2) = 91$$.

Do $$y^2 + xy + x^2 = \left(y + \frac{x}{2}\right)^2 + \frac{3x^2}{4} \ge 0$$ nên $$y - x$$ và $$y^2 + xy + x^2$$ đều là các ước nguyên dương của $$91$$. Ta xét $$4$$ trường hợp:

- **Trường hợp 1:** $$y - x = 1$$ và $$y^2 + xy + x^2 = 91$$. Thay $$y = x + 1$$ vào phương trình thứ hai ta được $$3x^2 + 3x - 90 = 0 \Leftrightarrow x^2 + x - 30 = 0 \Leftrightarrow (x - 5)(x + 6) = 0$$. Suy ra $$(x; y) \in \{(-6; -5); (5; 6)\}$$.
- **Trường hợp 2:** $$y - x = 91$$ và $$y^2 + xy + x^2 = 1$$. Từ $$y^2 + xy + x^2 = (y - x)^2 + 3xy = 1$$ ta thấy không có nghiệm nguyên vì $$y - x = 91$$ kéo theo $$3xy = 1 - 91^2$$ không thỏa mãn (hoặc giải trực tiếp phương trình bậc hai vô nghiệm).
- **Trường hợp 3:** $$y - x = 7$$ và $$y^2 + xy + x^2 = 13$$. Thay $$y = x + 7$$ vào phương trình thứ hai ta được $$3x^2 + 21x + 36 = 0 \Leftrightarrow x^2 + 7x + 12 = 0 \Leftrightarrow (x + 3)(x + 4) = 0$$. Suy ra $$(x; y) \in \{(-3; 4); (-4; 3)\}$$.
- **Trường hợp 4:** $$y - x = 13$$ và $$y^2 + xy + x^2 = 7$$. Giải tương tự thấy phương trình vô nghiệm.

Vậy tập nghiệm nguyên của phương trình là $$\{(-6; -5); (5; 6); (-3; 4); (-4; 3)\}$$.

**Bài toán 2.** Tìm các nghiệm nguyên của phương trình:

$$x^2 + 4x + 1 = y^4.$$

*Lời giải.* Phương trình tương đương với:

$$(x + 2)^2 - y^4 = 3 \Leftrightarrow (x + 2 - y^2)(x + 2 + y^2) = 3.$$

Vì $$y^2 \ge 0$$ nên $$x + 2 + y^2 \ge x + 2 - y^2$$. Ta xét hai hệ phương trình:

- $$x + 2 - y^2 = -3$$ và $$x + 2 + y^2 = -1$$, giải ra được $$x = -4$$ và $$y^2 = 1 \Rightarrow y = \pm 1$$.
- $$x + 2 - y^2 = 1$$ và $$x + 2 + y^2 = 3$$, giải ra được $$x = 0$$ và $$y^2 = 1 \Rightarrow y = \pm 1$$.

Vậy tập nghiệm nguyên của phương trình là $$\{(-4; 1); (-4; -1); (0; 1); (0; -1)\}$$.

**Bài toán 3.** Tìm các nghiệm nguyên của phương trình:

$$x^2 = y(y + 1)(y + 2)(y + 3).$$

*Lời giải.* Viết lại phương trình dưới dạng:

$$x^2 = (y^2 + 3y)(y^2 + 3y + 2).$$

Đặt $$t = y^2 + 3y$$ ($$t \in \mathbb{Z}$$), phương trình trở thành:

$$x^2 = t(t + 2) \Leftrightarrow (t + 1)^2 - x^2 = 1 \Leftrightarrow (t + 1 - x)(t + 1 + x) = 1.$$

Do đó $$t + 1 - x = t + 1 + x = \pm 1$$, suy ra $$x = 0$$ và $$t + 1 = \pm 1$$.

- Nếu $$t + 1 = 1 \Rightarrow t = 0 \Rightarrow y^2 + 3y = 0 \Rightarrow y \in \{0; -3\}$$.
- Nếu $$t + 1 = -1 \Rightarrow t = -2 \Rightarrow y^2 + 3y + 2 = 0 \Rightarrow y \in \{-1; -2\}$$.

Vậy tập nghiệm nguyên của phương trình là $$\{(0; 0); (0; -1); (0; -2); (0; -3)\}$$.

**Bài toán 4.** Tìm các nghiệm nguyên không âm của phương trình:

$$(y + 1)^4 + y^4 = (x + 1)^2 + x^2.$$

*Lời giải.* Khai triển và thu gọn hai vế, ta có:

$$(y + 1)^4 + y^4 = 2y^4 + 4y^3 + 6y^2 + 4y + 1,$$

$$(x + 1)^2 + x^2 = 2x^2 + 2x + 1.$$

Do đó phương trình tương đương với:

$$y^4 + 2y^3 + 3y^2 + 2y = x^2 + x \Leftrightarrow (y^2 + y + 1)^2 = x^2 + x + 1.$$

Đặt $$t = y^2 + y + 1 \ge 1$$, nhân hai vế với $$4$$ ta được:

$$4t^2 = 4x^2 + 4x + 4 \Leftrightarrow (2t)^2 - (2x + 1)^2 = 3 \Leftrightarrow (2t - 2x - 1)(2t + 2x + 1) = 3.$$

Vì $$x \ge 0$$ và $$t \ge 1$$ nên $$2t + 2x + 1 \ge 3$$. Do đó chỉ có một trường hợp:

$$2t + 2x + 1 = 3 \quad \text{và} \quad 2t - 2x - 1 = 1.$$

Giải hệ trên ta được $$t = 1$$ và $$x = 0$$. Từ $$y^2 + y + 1 = 1$$ với $$y \ge 0$$ suy ra $$y = 0$$.

Vậy phương trình có nghiệm nguyên không âm duy nhất $$(x; y) = (0; 0)$$.

## 2. Sử dụng tính chia hết

**Bài toán 5.** Chứng minh rằng phương trình sau không có nghiệm nguyên:

$$x^2 + 4y^2 = 2019.$$

*Lời giải.* Với mọi số nguyên $$x$$, ta có $$x^2 \equiv 0$$ hoặc $$1 \pmod{4}$$, còn $$4y^2 \equiv 0 \pmod{4}$$. Do đó vế trái chia cho $$4$$ chỉ có thể dư $$0$$ hoặc $$1$$. Trong khi đó $$2019 \equiv 3 \pmod{4}$$, nên phương trình đã cho vô nghiệm nguyên.

**Bài toán 6.** Chứng minh rằng phương trình sau không có nghiệm nguyên:

$$x(x + 1)(x + 2)(x + 3) + y(y + 1)(y + 2)(y + 3) = 2019.$$

*Lời giải.* Tích của bốn số nguyên liên tiếp luôn chia hết cho $$4$$ nên vế trái chia hết cho $$4$$. Trong khi đó $$2019$$ không chia hết cho $$4$$. Vậy phương trình đã cho không có nghiệm nguyên.

**Bài toán 7.** Chứng minh rằng phương trình sau không có nghiệm nguyên:

$$x^2 - 2y^2 = 5.$$

*Lời giải.* Giả sử phương trình có nghiệm nguyên $$(x; y)$$. Vì $$2y^2$$ chẵn và $$5$$ lẻ nên $$x^2$$ lẻ, suy ra $$x$$ lẻ. Đặt $$x = 2k + 1$$ ($$k \in \mathbb{Z}$$), thay vào phương trình ta được:

$$(2k + 1)^2 - 2y^2 = 5 \Leftrightarrow 4k^2 + 4k + 1 - 2y^2 = 5 \Leftrightarrow 2k(k + 1) - y^2 = 2.$$

Suy ra $$y^2$$ chẵn nên $$y$$ chẵn. Đặt $$y = 2t$$ ($$t \in \mathbb{Z}$$), ta có:

$$2k(k + 1) - 4t^2 = 2 \Leftrightarrow k(k + 1) = 2t^2 + 1.$$

Điều này vô lí vì vế trái là tích hai số nguyên liên tiếp nên chẵn, còn vế phải lẻ. Vậy phương trình vô nghiệm nguyên.

**Bài toán 8.** Tìm các nghiệm nguyên của phương trình:

$$6x^2 + 5y^2 = 74.$$

*Lời giải.* Nhận thấy nếu $$(x_0; y_0)$$ là nghiệm thì $$(\pm x_0; \pm y_0)$$ cũng là nghiệm, nên ta chỉ cần tìm các nghiệm nguyên không âm. Viết lại phương trình:

$$6(x^2 - 4) = 5(10 - y^2).$$

Vì $$(6; 5) = 1$$ nên $$x^2 - 4 \vdots 5 \Rightarrow x^2 + 1 \vdots 5$$. Mặt khác, $$6x^2 \le 74 \Rightarrow 0 \le x^2 < \frac{74}{6} = 12\frac{1}{3}$$.

Từ đó $$x^2 \in \{4; 9\}$$:

- Với $$x^2 = 4$$ thì $$y^2 = 10$$ (loại vì $$10$$ không là số chính phương).
- Với $$x^2 = 9$$ thì $$y^2 = 4$$, suy ra $$x = \pm 3$$ và $$y = \pm 2$$.

Vậy tập nghiệm nguyên của phương trình là $$\{(3; 2); (3; -2); (-3; 2); (-3; -2)\}$$.

**Bài toán 9.** Tìm các nghiệm nguyên của phương trình:

$$xy^2 + 2xy - 243y + x = 0.$$

*Lời giải.* Viết lại phương trình dưới dạng:

$$x(y + 1)^2 = 243y.$$

- Nếu $$y = -1$$ thì $$0 = -243$$ (vô lí).
- Nếu $$y \ne -1$$ thì $$x = \frac{243y}{(y + 1)^2}$$.

Vì $$(y; y + 1) = 1$$ nên $$(y; (y + 1)^2) = 1$$. Để $$x \in \mathbb{Z}$$ thì $$243 \vdots (y + 1)^2$$. Do $$243 = 3^5$$ nên $$(y + 1)^2 \in \{1; 3^2; 3^4\}$$, tức là $$y + 1 \in \{\pm 1; \pm 3; \pm 9\}$$.

Thay từng giá trị của $$y$$ vào $$x = \frac{243y}{(y + 1)^2}$$, ta tìm được tất cả các nghiệm nguyên $$(x; y)$$ của phương trình là:

$$(0; 0),\ (-486; -2),\ (54; 2),\ (-108; -4),\ (24; 8),\ (-30; -10).$$

**Bài toán 10.** Tìm các nghiệm nguyên của phương trình:

$$y = \frac{x^2 - x + 3}{x + 2}.$$

*Lời giải.* Với $$x \ne -2$$, ta thực hiện phép chia đa thức:

$$y = \frac{x^2 - x + 3}{x + 2} = x - 3 + \frac{9}{x + 2}.$$

Để $$y \in \mathbb{Z}$$ thì $$9 \vdots (x + 2)$$, tức là $$x + 2 \in \{\pm 1; \pm 3; \pm 9\}$$, tương đương với $$x \in \{-1; -3; 1; -5; 7; -11\}$$.

Thay từng giá trị của $$x$$ để tính $$y$$ tương ứng, ta được các nghiệm nguyên $$(x; y)$$ là:

$$(-1; 5),\ (-3; -15),\ (1; 1),\ (-5; -11),\ (7; 5),\ (-11; -15).$$

## 3. Sắp thứ tự các ẩn

**Bài toán 11.** Tìm các nghiệm nguyên dương của phương trình:

$$x + y + z = xyz.$$

*Lời giải.* Do vai trò của $$x, y, z$$ như nhau, không mất tính tổng quát, giả sử $$x \ge y \ge z \ge 1$$. Khi đó:

$$xyz = x + y + z \le 3x \Rightarrow yz \le 3.$$

Vì $$y \ge z \ge 1$$ nên ta xét các trường hợp:

- Nếu $$yz = 1$$ thì $$y = z = 1$$, thay vào phương trình được $$x + 2 = x$$ (vô lí).
- Nếu $$yz = 2$$ thì $$y = 2, z = 1$$, thay vào phương trình được $$x + 3 = 2x \Rightarrow x = 3$$.
- Nếu $$yz = 3$$ thì $$y = 3, z = 1$$, thay vào phương trình được $$x + 4 = 3x \Rightarrow x = 2$$ (mâu thuẫn với $$x \ge y$$).

Vậy nghiệm nguyên dương của phương trình là các hoán vị của bộ $$(1; 2; 3)$$.

**Bài toán 12.** Tìm các nghiệm nguyên dương của phương trình:

$$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = 2.$$

*Lời giải.* Không mất tính tổng quát, giả sử $$x \ge y \ge z \ge 1$$. Khi đó:

$$2 = \frac{1}{x} + \frac{1}{y} + \frac{1}{z} \le \frac{3}{z} \Rightarrow z \le \frac{3}{2} \Rightarrow z = 1.$$

Thay $$z = 1$$ vào phương trình, ta được:

$$\frac{1}{x} + \frac{1}{y} = 1 \le \frac{2}{y} \Rightarrow y \le 2.$$

- Nếu $$y = 1$$ thì $$\frac{1}{x} = 0$$ (vô lí).
- Nếu $$y = 2$$ thì $$\frac{1}{x} = \frac{1}{2} \Rightarrow x = 2$$.

Vậy nghiệm nguyên dương của phương trình là các hoán vị của bộ $$(1; 2; 2)$$.

**Bài toán 13.** Tìm các nghiệm nguyên dương của phương trình:

$$\frac{1}{x} + \frac{1}{y} = \frac{1}{3}. \qquad (1)$$

*Lời giải.* Không mất tính tổng quát, giả sử $$x \ge y \ge 1$$.

Từ $$(1)$$ ta có $$\frac{1}{y} < \frac{1}{3} \Rightarrow y > 3$$ (2).

Mặt khác, vì $$x \ge y$$ nên $$\frac{1}{3} = \frac{1}{x} + \frac{1}{y} \le \frac{2}{y} \Rightarrow y \le 6$$ (3).

Từ $$(2)$$ và $$(3)$$ suy ra $$4 \le y \le 6$$. Thử lần lượt $$y \in \{4; 5; 6\}$$:

- Với $$y = 4$$ thì $$\frac{1}{x} = \frac{1}{3} - \frac{1}{4} = \frac{1}{12} \Rightarrow x = 12$$.
- Với $$y = 5$$ thì $$\frac{1}{x} = \frac{1}{3} - \frac{1}{5} = \frac{2}{15}$$ (loại vì $$x \notin \mathbb{Z}$$).
- Với $$y = 6$$ thì $$\frac{1}{x} = \frac{1}{3} - \frac{1}{6} = \frac{1}{6} \Rightarrow x = 6$$.

Bỏ điều kiện sắp thứ tự, ta có tất cả các nghiệm nguyên dương của phương trình là $$(x; y) \in \{(4; 12); (12; 4); (6; 6)\}$$.

## Bài tập vận dụng

**Bài 1.** Tìm nghiệm nguyên của các phương trình sau:

a) $$x^2 - 4xy = 23$$;

b) $$3x - 3y + 2 = 0$$.

**Bài 2.** Tìm nghiệm nguyên dương của các phương trình sau:

a) $$4xy - 3(x + y) = 59$$;

b) $$5(xy + yz + zx) = 4xyz$$.

**Bài 3.** Chứng minh rằng các phương trình sau không có nghiệm nguyên:

a) $$x^3 + y^3 + z^3 = x + y + z + 2020$$;

b) $$19x^2 + 28y^2 = 729$$;

c) $$x^2 + 4y^2 + 9z^2 = 2015$$.

*(Kì sau đăng tiếp)*
