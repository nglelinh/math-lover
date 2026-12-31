---
layout: ttt_article
title: "Chọn tham số để giải toán"
slug: "11-chon-tham-so-de-giai-toan"
section: "Học ra sao, giải toán thế nào"
author: "Thái Nhật Phượng (GV. THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
issue: "176-177"
month: 11
year: 2017
pages: "11-12"
order: 110
lang: vi
permalink: /ttt/176-177/11-chon-tham-so-de-giai-toan/
---

*Bài viết này chúng ta sẽ xét một số dạng toán đại số giải bằng cách đưa về dạng phương trình hoặc bất phương trình chứa tham số.*

## Bài toán 1

Chứng minh rằng với mọi số nguyên $$n$$ thì $$n^2 - n + 1$$ không chia hết cho $$9$$.

**Lời giải.** Giả sử $$n^2 - n + 1 \;\vdots\; 9 \Leftrightarrow n^2 - n + 1 = 9k$$ ($$k \in \mathbb{Z}$$).

Suy ra $$n^2 - n + 1 - 9k = 0$$. $$(1)$$

Phương trình $$(1)$$ là phương trình bậc hai ẩn $$n$$ với tham số $$k$$.

Ta có $$\Delta = 36k - 3$$.

Ta thấy $$\Delta$$ chia hết cho $$3$$ và không chia hết cho $$9$$. Suy ra $$\Delta$$ không là số chính phương. Do đó phương trình $$(1)$$ không có nghiệm nguyên. Suy ra điều giả sử là sai.

Vậy $$n^2 - n + 1$$ không chia hết cho $$9$$ với mọi số nguyên $$n$$.

## Bài toán 2

Giải phương trình nghiệm nguyên

$$\frac{x^2 + xy + y^2}{x + y} = \frac{39}{7}. \quad (1)$$

**Lời giải.** ĐKXĐ: $$x \ne -y$$.

Từ $$(1) \Rightarrow 39(x + y) = 7(x^2 + xy + y^2) \;\vdots\; 7$$. $$(2)$$

Mặt khác $$x^2 + xy + y^2 = \left(x + \frac{y}{2}\right)^2 + \frac{3y^2}{4} \ge 0$$.

Đặt $$x + y = 7t$$ ($$t \in \mathbb{N}^*$$).

Thay $$y = 7t - x$$ vào $$(2)$$ ta được

$$x^2 + x(7t - x) + (7t - x)^2 = 39t \Leftrightarrow x^2 - 7tx + 49t^2 - 39t = 0. \quad (3)$$

Phương trình $$(3)$$ là phương trình bậc hai ẩn $$x$$ với tham số $$t$$ có nghiệm khi

$$\Delta = (-7t)^2 - 4(49t^2 - 39t) \ge 0 \Leftrightarrow -147t^2 + 156t \ge 0 \Leftrightarrow 0 \le t \le \frac{52}{49} \Rightarrow \left[\begin{array}{l} t = 0 \\ t = 1. \end{array}\right.$$

Vì $$t \ne 0$$ nên $$t = 1$$.

$$\Rightarrow x^2 - 7x + 10 = 0 \Leftrightarrow (x - 2)(x - 5) = 0 \Leftrightarrow \left[\begin{array}{l} x = 2 \Rightarrow y = 5 \\ x = 5 \Rightarrow y = 2. \end{array}\right.$$

Vậy phương trình có nghiệm nguyên $$(x, y)$$ là $$(2, 5);\; (5, 2)$$.

## Bài toán 3

Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức

$$A = \frac{2x - 1}{x^2 - 2x + 3}.$$

**Lời giải.** Vì $$x^2 - 2x + 3 = (x - 1)^2 + 2 > 0$$ nên $$A$$ xác định với mọi số thực $$x$$.

Ta có

$$A = \frac{2x - 1}{x^2 - 2x + 3} \Leftrightarrow Ax^2 - 2(A + 1)x + 3A + 1 = 0. \quad (1)$$

- Nếu $$A = 0$$ thì $$x = \frac{1}{2}$$.
- Nếu $$A \ne 0$$ thì $$(1)$$ là phương trình bậc hai ẩn $$x$$ có nghiệm khi

$$\Delta' = (A + 1)^2 - A(3A + 1) \ge 0 \Leftrightarrow -2A^2 + A + 1 \ge 0 \Leftrightarrow (1 - A)(1 + 2A) \ge 0 \Leftrightarrow -\frac{1}{2} \le A \le 1.$$

Vậy $$\min A = -\frac{1}{2}$$ khi $$x = -1$$; $$\max A = 1$$ khi $$x = 2$$.

## Bài toán 4

Tìm giá trị lớn nhất và giá trị nhỏ nhất của $$m = x + 3y$$ với $$x, y$$ là các số thực thỏa mãn

$$5x^2 + 5y^2 - 5x - 15y + 8 \le 0. \quad (1)$$

**Lời giải.** Ta có $$m = x + 3y \Rightarrow x = m - 3y$$, thay vào $$(1)$$ ta có

$$5(m - 3y)^2 + 5y^2 - 5(m - 3y) - 15y + 8 \le 0 \Leftrightarrow 50y^2 - 30my + 5m^2 - 5m + 8 \le 0. \quad (2)$$

Vế trái của $$(2)$$ là tam thức bậc hai của $$y$$ với tham số $$m$$ có nghiệm. Ta có $$\Delta' = -25m^2 + 250m - 400$$.

- Nếu $$\Delta' < 0$$ thì $$50y^2 - 30my + 5m^2 - 5m + 8 > 0\;\forall y$$ (loại).
- Nếu $$\Delta' = -25m^2 + 250m - 400 \ge 0 \Leftrightarrow m^2 - 10m + 16 \le 0 \Leftrightarrow (m - 2)(m - 8) \le 0 \Leftrightarrow 2 \le m \le 8$$.
  - Với $$m = 2$$, thay vào $$(2)$$ ta được $$y = \frac{3}{5} \Rightarrow x = \frac{1}{5}$$.
  - Với $$m = 8$$, thay vào $$(2)$$ ta được $$y = \frac{12}{5} \Rightarrow x = \frac{4}{5}$$.

Vậy giá trị nhỏ nhất của $$m$$ là $$2$$ khi $$x = \frac{1}{5}, y = \frac{3}{5}$$.  
Giá trị lớn nhất của $$m$$ là $$8$$ khi $$x = \frac{4}{5}, y = \frac{12}{5}$$.

## Bài toán 5

Giải phương trình

$$x^2 + 3x + 1 = (x + 3)\sqrt{x^2 + 1}. \quad (1)$$

**Lời giải.** Đặt $$t = \sqrt{x^2 + 1} \ge 1$$, phương trình $$(1)$$ trở thành

$$t^2 - (x + 3)t + 3x = 0 \Leftrightarrow \left[\begin{array}{l} t = x \\ t = 3 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} \sqrt{x^2 + 1} = x & (2) \\ \sqrt{x^2 + 1} = 3. & (3) \end{array}\right.$$

Ta có $$\sqrt{x^2 + 1} > \sqrt{x^2} = \lvert x \rvert \ge x$$ nên phương trình $$(2)$$ vô nghiệm.

Ta có $$(3) \Leftrightarrow x = \pm 2\sqrt{2}$$.

Vậy phương trình có nghiệm là $$x = \pm 2\sqrt{2}$$.

## Bài toán 6

Giải bất phương trình

$$\sqrt{9x^2 + 16} \ge 2\sqrt{2x + 4} + 4\sqrt{2 - x}. \quad (1)$$

**Lời giải.** ĐKXĐ: $$-2 \le x \le 2$$.

Vì hai vế của $$(1)$$ đều dương nên bình phương hai vế của $$(1)$$ rồi rút gọn ta được

$$9x^2 + 8x - 32 - 16\sqrt{-2x^2 + 8} \ge 0. \quad (2)$$

Đặt $$t = 2\sqrt{-2x^2 + 8} \ge 0 \Rightarrow t^2 = -8x^2 + 32$$.

Bất phương trình $$(2)$$ trở thành

$$-t^2 - 8t + x^2 + 8x \ge 0 \Leftrightarrow (t - x)(t + x + 8) \le 0 \Leftrightarrow -x - 8 \le t \le x$$

$$\Leftrightarrow -x - 8 \le 2\sqrt{-2x^2 + 8} \le x \Leftrightarrow \begin{cases} x \ge 0 \\ x^2 \ge \dfrac{32}{9}. \end{cases}$$

Kết hợp với ĐKXĐ thì bất phương trình có nghiệm là $$\frac{4\sqrt{2}}{3} \le x \le 2$$.

## Bài toán 7

Tồn tại hay không đa thức $$P(x)$$ có bậc là $$n$$ ($$n \in \mathbb{N}^*$$) thỏa mãn điều kiện $$P(x^2 - 6) \;\vdots\; P(x)$$?

**Lời giải.** Xét đa thức $$P(x) = (x + m)^n$$ ($$m \in \mathbb{R}$$).

Ta có

$$P(x^2 - 6) = (x^2 - 6 + m)^n = \left[(x + m)^2 - 2m(x + m) + m^2 + m - 6\right]^n.$$

Nếu $$m$$ thỏa mãn $$m^2 + m - 6 = 0$$ $$(1)$$ thì

$$P(x^2 - 6) = \left[(x + m)^2 - 2m(x + m)\right]^n \;\vdots\; (x + m)^n.$$

Suy ra $$P(x^2 - 6) \;\vdots\; P(x)$$.

Giải $$(1)$$ ta được $$m = -3$$ hoặc $$m = 2$$.

Vậy tồn tại đa thức $$P(x)$$ có bậc $$n$$ thỏa mãn điều kiện đề bài.

## Bài toán 8

Tìm $$m$$ để phương trình sau có nghiệm

$$x^3(1 + x) = 2(m + x)(2m + x). \quad (1)$$

**Lời giải.** Ta có

$$(1) \Leftrightarrow 4m^2 + 6xm - x^4 - x^3 + 2x^2 = 0. \quad (2)$$

Phương trình $$(2)$$ là phương trình bậc hai ẩn $$m$$ với tham số $$x$$.

Giải $$(2)$$ ta được

$$m = -\frac{1}{2}x^2 - x \quad \text{hoặc} \quad m = \frac{1}{2}x^2 - \frac{1}{2}x.$$

Do đó phương trình $$(1)$$ có nghiệm khi ít nhất một trong hai phương trình sau có nghiệm:

$$x^2 + 2x + 2m = 0 \quad (3)$$

$$x^2 - x - 2m = 0. \quad (4)$$

Phương trình $$(3)$$ có nghiệm khi $$\Delta'_3 = 1^2 - 2m = 1 - 2m \ge 0 \Leftrightarrow m \le \frac{1}{2}$$.

Phương trình $$(4)$$ có nghiệm khi $$\Delta_4 = (-1)^2 - 4 \cdot 1 \cdot (-2m) = 1 + 8m \ge 0 \Leftrightarrow m \ge -\frac{1}{8}$$.

Vậy phương trình $$(1)$$ có nghiệm với mọi $$m$$.

## Bài tập

**Bài 1.** Giải các phương trình sau:

a) $$(1 - x)\sqrt{x^2 + 2x - 1} = \frac{x^2 - 2x - 1}{2}$$;

b) $$2\sqrt{x - 2} = 7x - x^2 - 10$$;

c) $$(x^2 - x + 1)^4 - 6x^2(x^2 - x + 1)^2 + 5x^4 = 0$$.
