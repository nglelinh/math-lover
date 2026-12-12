---
layout: ttt_article
title: "Một số kĩ thuật biến đổi biểu thức có chứa căn bậc hai"
slug: "03-bien-doi-bieu-thuc-can-bac-hai"
section: "Học ra sao? Giải toán thế nào?"
author: "Phạm Trung Kiên (GV. THCS Hồ Tùng Mậu, Ân Thi, Hưng Yên)"
issue: 152
month: 10
year: 2015
magazine_pages: "3–4"
lang: vi
permalink: /ttt/152/03-bien-doi-bieu-thuc-can-bac-hai/
---

*Khi giải các bài toán có liên quan đến căn bậc hai trong các đề thi vào THPT, THPT chuyên hoặc đề thi học sinh giỏi toán lớp 9 nhiều học sinh còn lúng túng khi biến đổi biểu thức chứa căn bậc hai. Trong bài viết này chúng tôi trình bày một số kĩ thuật biến đổi biểu thức chứa căn bậc hai.*

## 1. Sử dụng hằng đẳng thức $$\sqrt{A^2} = \lvert A \rvert$$

**Ví dụ 1.** Rút gọn

$$A = \sqrt{1008 - \sqrt{2015}} - \sqrt{1008 + \sqrt{2015}}.$$

**Lời giải.** Ta có

$$\begin{aligned}
A \cdot \sqrt{2} &= \sqrt{2} \cdot \left(\sqrt{1008 - \sqrt{2015}} - \sqrt{1008 + \sqrt{2015}}\right) \\
&= \sqrt{2016 - 2\sqrt{2015}} - \sqrt{2016 + 2\sqrt{2015}} \\
&= \sqrt{(\sqrt{2015} - 1)^2} - \sqrt{(\sqrt{2015} + 1)^2} \\
&= \lvert \sqrt{2015} - 1 \rvert - (\sqrt{2015} + 1) = -2 \\
\Rightarrow A &= \dfrac{-2}{\sqrt{2}} = -\sqrt{2}.
\end{aligned}$$

**Ví dụ 2.** Rút gọn

$$B = \sqrt{3 + \sqrt{5}} - \sqrt{3 - \sqrt{5}} - \sqrt{2}.$$

**Lời giải.** Ta có

$$\begin{aligned}
B \cdot \sqrt{2} &= \left(\sqrt{3 + \sqrt{5}} - \sqrt{3 - \sqrt{5}} - \sqrt{2}\right) \cdot \sqrt{2} \\
&= \sqrt{6 + 2\sqrt{5}} - \sqrt{6 - 2\sqrt{5}} - 2 \\
&= \sqrt{(\sqrt{5} + 1)^2} - \sqrt{(\sqrt{5} - 1)^2} - 2 \\
&= \sqrt{5} + 1 - \lvert \sqrt{5} - 1 \rvert - 2 = 0 \\
\Rightarrow B &= 0.
\end{aligned}$$

## 2. Bình phương hai vế để làm mất dấu căn

**Ví dụ 3.** Chứng minh rằng số $$x_0 = \sqrt{2 + \sqrt{2 + \sqrt{3}}} - \sqrt{6 - 3\sqrt{2 + \sqrt{3}}}$$ là một nghiệm của phương trình $$x^4 - 16x^2 + 32 = 0$$.

**Lời giải.** Ta có

$$\begin{aligned}
x_0^2 &= 8 - 2\sqrt{2 + \sqrt{3}} - 2\sqrt{3(2 - \sqrt{3})} \\
\Rightarrow \dfrac{8 - x_0^2}{2} &= \sqrt{2 + \sqrt{3}} + \sqrt{3(2 - \sqrt{3})}. \qquad (1)
\end{aligned}$$

Bình phương hai vế của $$(1)$$ ta có

$$\begin{aligned}
\left(\dfrac{8 - x_0^2}{2}\right)^2 &= 2 + \sqrt{3} + 3(2 - \sqrt{3}) + 2\sqrt{3(4 - 3)} = 8 \\
\Rightarrow 64 - 16x_0^2 + x_0^4 &= 32 \Rightarrow x_0^4 - 16x_0^2 + 32 = 0.
\end{aligned}$$

## 3. Sử dụng biểu thức liên hợp

**Ví dụ 4.** Cho các số $$x, y$$ thỏa mãn

$$(x + \sqrt{x^2 + 2016})(y + \sqrt{y^2 + 2016}) = 2016.$$

Tính giá trị của biểu thức $$P = x^{2015} + y^{2015} + 2016(x + y) + 1$$.

**Lời giải.** Ta có

$$(x + \sqrt{x^2 + 2016})(y + \sqrt{y^2 + 2016}) = 2016. \qquad (*)$$

$$\begin{aligned}
&\Rightarrow (x + \sqrt{x^2 + 2016})(y + \sqrt{y^2 + 2016})(y - \sqrt{y^2 + 2016}) = 2016(y - \sqrt{y^2 + 2016}) \\
&\Rightarrow (x + \sqrt{x^2 + 2016})(y^2 - y^2 - 2016) = 2016(y - \sqrt{y^2 + 2016}) \\
&\Rightarrow x + y = \sqrt{y^2 + 2016} - \sqrt{x^2 + 2016}. \qquad (1)
\end{aligned}$$

Tương tự ta có

$$x + y = \sqrt{x^2 + 2016} - \sqrt{y^2 + 2016}. \qquad (2)$$

Cộng theo vế của $$(1)$$ và $$(2)$$ ta được $$2(x + y) = 0$$, suy ra $$x = -y$$.

Do đó

$$P = x^{2015} + y^{2015} + 2016(x + y) + 1 = x^{2015} + (-x)^{2015} + 2016 \cdot 0 + 1 = 1.$$

**Ví dụ 5.** Cho các số thực $$x, y$$ thỏa mãn điều kiện $$\sqrt{x + 3} - y^3 = \sqrt{y + 3} - x^3$$.

Tìm giá trị lớn nhất của biểu thức $$P = x^2 - 3xy + 6x - y^2 + 2013$$.

**Lời giải.** ĐKXĐ $$x \ge -3$$; $$y \ge -3$$.

- Nếu $$x = y = -3$$ thì $$P = (-3)^2 - 3(-3)(-3) + 6(-3) - (-3)^2 + 2013 = 1968$$.
- Nếu $$x \ge -3$$; $$y \ge -3$$ và $$x, y$$ không đồng thời bằng $$-3$$. Ta có

$$\begin{aligned}
&\sqrt{x + 3} - y^3 = \sqrt{y + 3} - x^3 \\
&\Leftrightarrow (\sqrt{x + 3} - \sqrt{y + 3}) + (x^3 - y^3) = 0 \\
&\Leftrightarrow \dfrac{x - y}{\sqrt{x + 3} + \sqrt{y + 3}} + (x - y)(x^2 + xy + y^2) = 0 \\
&\Leftrightarrow (x - y)\left(\dfrac{1}{\sqrt{x + 3} + \sqrt{y + 3}} + x^2 + xy + y^2\right) = 0 \\
&\Leftrightarrow x - y = 0 \Leftrightarrow x = y.
\end{aligned}$$

Vì $$x \ge -3$$; $$y \ge -3$$ nên

$$\dfrac{1}{\sqrt{x + 3} + \sqrt{y + 3}} + x^2 + xy + y^2 > 0.$$

Do đó

$$\begin{aligned}
P &= x^2 - 3xy + 6x - y^2 + 2013 \\
&= -3x^2 + 6x + 2013 = -3(x^2 - 2x + 1) + 2016 \\
&= 2016 - 3(x - 1)^2 \le 2016.
\end{aligned}$$

Dấu bằng xảy ra khi $$x = y = 1$$ (thỏa mãn ĐKXĐ).

Vậy $$\max P = 2016$$ khi $$x = y = 1$$.

**Ví dụ 6.** Giải phương trình

$$\sqrt[3]{x - 8} + \sqrt{x + 7} + x^3 - 8x^2 - 8x - 14 = 0.$$

**Lời giải.** ĐKXĐ $$x \ge -7$$.

Phương trình tương đương với

$$\begin{aligned}
&\Leftrightarrow (\sqrt[3]{x - 8} - 1) + (\sqrt{x + 7} - 4) + x^3 - 8x^2 - 8x - 9 = 0 \\
&\Leftrightarrow \dfrac{x - 9}{\sqrt[3]{(x - 8)^2} + \sqrt[3]{x - 8} + 1} + \dfrac{x - 9}{\sqrt{x + 7} + 4} + (x - 9)(x^2 + x + 1) = 0 \\
&\Leftrightarrow (x - 9)\left(\dfrac{1}{\sqrt[3]{(x - 8)^2} + \sqrt[3]{x - 8} + 1} + \dfrac{1}{\sqrt{x + 7} + 4} + x^2 + x + 1\right) = 0 \\
&\Leftrightarrow x - 9 = 0 \quad \left(\text{Vì } x \ge -7 \text{ nên } \dfrac{1}{\sqrt[3]{(x - 8)^2} + \sqrt[3]{x - 8} + 1} + \dfrac{1}{\sqrt{x + 7} + 4} + x^2 + x + 1 > 0\right) \\
&\Leftrightarrow x = 9 \quad (\text{thỏa mãn ĐKXĐ}).
\end{aligned}$$

Vậy phương trình có nghiệm duy nhất $$x = 9$$.

## Bài tập

**Bài 1.** Rút gọn

$$A = \dfrac{2 + \sqrt{3}}{\sqrt{2} + \sqrt{2 + \sqrt{3}}} + \dfrac{2 - \sqrt{3}}{\sqrt{2} - \sqrt{2 - \sqrt{3}}}.$$

**Bài 2.** Cho $$x = \sqrt{2 + \sqrt{3}} - \sqrt{\dfrac{\sqrt[3]{6\sqrt{3} - 10}}{\sqrt{3} + 1}}$$. Tính giá trị của biểu thức $$A = (x^4 + x^3 - x^2 - 2x - 1)^{2015}$$.

**Bài 3.** So sánh (không dùng máy tính) $$A = \sqrt{2016} - \sqrt{2015}$$ và $$B = \sqrt{2015} - \sqrt{2014}$$.

**Bài 4.** So sánh $$A = \dfrac{23 - 2\sqrt{19}}{3}$$ và $$B = \sqrt{27}$$.

**Bài 5.** Chứng minh rằng

$$C = \dfrac{1}{2\sqrt{1}} + \dfrac{1}{3\sqrt{2}} + \dfrac{1}{4\sqrt{3}} + \dots + \dfrac{1}{2016\sqrt{2015}} < 2.$$
