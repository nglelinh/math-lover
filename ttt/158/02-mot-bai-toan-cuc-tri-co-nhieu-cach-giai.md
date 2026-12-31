---
layout: ttt_article
title: "Một bài toán cực trị có nhiều cách giải"
issue: "158"
order: 2
pages: "4"
section: "Bạn đọc phát hiện"
author: "Nguyễn Duy Thái (GV. THCS Nam Hồng, TX. Hồng Lĩnh, Hà Tĩnh)"
---

*Trong đề thi tuyển sinh vào lớp 10 năm học 2015 – 2016 tỉnh Hà Tĩnh có bài toán tìm cực trị, mà không có nhiều thí sinh giải được. Tôi xin nêu kĩ thuật phân tích để tìm nhiều cách giải cho bài toán này.*

**Bài toán.** Cho các số thực $$a, b, c$$ thỏa mãn $$a^2 + b^2 + c^2 = 1$$. Tìm giá trị nhỏ nhất của biểu thức $$F = ab + bc + 2ac$$.

**Phân tích.** Từ $$a^2 + b^2 + c^2 = 1$$ có $$-1 \le a, b, c \le 1$$.

- Xét $$b = \pm 1 \Rightarrow b^2 = 1 \Rightarrow a^2 + c^2 = 0 \Rightarrow a = c = 0 \Rightarrow F = 0$$.
- Xét $$b = 0 \Rightarrow a^2 + c^2 = 1$$ và $$F = 2ac$$.

Ta có $$2ac \ge -(a^2 + c^2)$$

$$\Rightarrow ac \ge -\frac{a^2 + c^2}{2} = -\frac{1}{2} \Rightarrow F \ge -1.$$

Dấu bằng xảy ra khi $$a = -c$$ và $$a^2 + c^2 = 1 \Leftrightarrow a = -c = \pm\dfrac{\sqrt{2}}{2}$$.

*Từ định hướng trên ta có các cách giải sau:*

**Cách 1.** Vì $$a^2 + b^2 + c^2 = 1$$ nên

$$\begin{aligned}
F &= ab + bc + 2ac = a^2 + b^2 + c^2 + ab + bc + 2ca - 1 \\
&= \left[(a^2 + 2ac + c^2) + b(a + c) + \frac{b^2}{4}\right] + 3 \cdot \frac{b^2}{4} - 1 \\
&= \left[(a + c)^2 + b(a + c) + \frac{b^2}{4}\right] + 3 \cdot \frac{b^2}{4} - 1 \\
&= \left(a + c + \frac{b}{2}\right)^2 + 3 \cdot \frac{b^2}{4} - 1 \ge -1 \\
\Rightarrow F &\ge -1.
\end{aligned}$$

Dấu đẳng thức xảy ra khi $$b = 0$$ và $$a = -c = \pm\dfrac{\sqrt{2}}{2}$$.

Vậy $$\min F = -1$$.

**Cách 2.** Ta có $$(a + b + c)^2 \ge 0$$ $$(1)$$, $$(a + c)^2 \ge 0$$ $$(2)$$ và $$b^2 \ge 0$$ $$(3)$$.

Cộng vế theo vế $$(1)$$, $$(2)$$ và $$(3)$$ ta có

$$\begin{aligned}
(a + b + c)^2 + (a + c)^2 + b^2 &\ge 0 \\
\Leftrightarrow a^2 + b^2 + c^2 + 2(ab + bc + ca) + a^2 + 2ac + c^2 + b^2 &\ge 0 \\
\Leftrightarrow 2(a^2 + b^2 + c^2) + 2(ab + bc + 2ca) &\ge 0 \\
\Leftrightarrow (a^2 + b^2 + c^2) + (ab + bc + 2ca) &\ge 0 \\
\Leftrightarrow ab + bc + 2ca &\ge -(a^2 + b^2 + c^2) = -1.
\end{aligned}$$

Do đó $$F \ge -1$$.

**Cách 3.** Ta có

$$(a + b + c)^2 \ge 0 \Rightarrow ab + bc + ca \ge -\frac{a^2 + b^2 + c^2}{2} = -\frac{1}{2}. \quad (4)$$

$$(a + c)^2 \ge 0 \Rightarrow ca \ge -\frac{a^2 + c^2}{2} = \frac{b^2 - 1}{2} \ge -\frac{1}{2}. \quad (5)$$

Cộng theo vế của $$(4)$$ và $$(5)$$ ta được $$F \ge -1$$.

**Cách 4.** Ta có $$1 = a^2 + b^2 + c^2 \Leftrightarrow 2 = 2(a^2 + b^2 + c^2)$$

$$\begin{aligned}
\Rightarrow 2F + 2 &= 2(ab + bc + 2ca) + 2(a^2 + b^2 + c^2) \\
&= (a + b + c)^2 + (a + c)^2 + b^2 \ge 0 \\
\Rightarrow F &\ge -1.
\end{aligned}$$

**Cách 5.** Xét

$$\begin{aligned}
F + 1 &= ab + bc + 2ac + a^2 + b^2 + c^2 \\
\Leftrightarrow F + 1 &= (a + c)^2 + b(a + c) + b^2 \\
\Leftrightarrow (a + c)^2 + b(a + c) + b^2 - F - 1 &= 0. \quad (6)
\end{aligned}$$

Ta coi $$(6)$$ là phương trình bậc hai có ẩn là $$t = (a + c)$$.

Để phương trình $$(6)$$ có nghiệm thì

$$\Delta = b^2 - 4 \cdot 1 \cdot (b^2 - F - 1) \ge 0 \Rightarrow F \ge -1 + \frac{3}{4}b^2 \ge -1.$$

**Cách 6.** Ta có

$$\begin{aligned}
F &= ab + bc + 2ac = a^2 + b^2 + c^2 + ab + bc + 2ca - 1 \\
&= \left[(a^2 + 2ca + c^2) + b(a + c) + b^2\right] - 1 = (a + c)^2 + b(a + c) + b^2 - 1 \\
&= \frac{3}{4}(a + b + c)^2 + \frac{1}{4}(a - b + c)^2 - 1 \ge -1.
\end{aligned}$$

Trong các cách 2, 3, 4, 5 và 6 dấu bằng xảy ra chẳng hạn khi $$b = 0$$, $$a = -c = \pm\dfrac{\sqrt{2}}{2}$$.

*Các bạn hãy tìm thêm các cách giải khác nhé.*

## Bài tập vận dụng

**Bài 1.** Cho các số thực $$a, b, c$$ thỏa mãn $$a^2 + b^2 + c^2 = 1$$. Tìm giá trị lớn nhất của biểu thức $$F = ab + bc + 2ac$$.

**Bài 2.** Cho các số thực $$a, b, c$$ thỏa mãn $$a^2 + b^2 + c^2 = 2016$$. Tìm giá trị nhỏ nhất của biểu thức:
a) $$P = ab + 2bc + ac$$;
b) $$Q = 2ab + bc + ac$$;
c) $$R = 2ab - bc - ac$$.
