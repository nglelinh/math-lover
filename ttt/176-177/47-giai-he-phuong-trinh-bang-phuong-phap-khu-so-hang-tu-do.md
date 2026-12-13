---
layout: ttt_article
title: "Giải hệ phương trình bằng phương pháp khử số hạng tự do"
issue: "176-177"
section: "Dành cho các nhà toán học nhỏ"
author: "Nguyễn Trọng Thọ (GV. THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh)"
pages: "47–48"
order: 47
---

Hệ phương trình là dạng toán thường xuất hiện trong các kì thi học sinh giỏi, thi vào các trường THPT và các trường THPT chuyên. Có nhiều phương pháp để giải hệ phương trình, trong đó phương pháp khử số hạng tự do để tìm hệ thức liên hệ giữa các biến thường xuyên được sử dụng. Sau đây là một số bài toán minh họa.

**Bài toán 1.** Giải hệ phương trình

$$\begin{cases}
x^2 - xy + y^2 = 1 \\
x^2 + xy + 2y^2 = 4.
\end{cases}$$

*(Đề thi tuyển sinh vào THPT chuyên KHTN Hà Nội, năm học 2014 – 2015).*

**Lời giải.** Ta có

$$\begin{cases}
x^2 - xy + y^2 = 1 \quad (1) \\
x^2 + xy + 2y^2 = 4
\end{cases}
\Leftrightarrow
\begin{cases}
4x^2 - 4xy + 4y^2 = 4 \quad (2) \\
x^2 + xy + 2y^2 = 4 \quad (3)
\end{cases}$$

Trừ theo vế của $$(2)$$ cho $$(3)$$ ta được

$$\begin{aligned}
3x^2 - 5xy + 2y^2 &= 0 \\
\Leftrightarrow 3x^2 - 3xy - 2xy + 2y^2 &= 0 \\
\Leftrightarrow 3x(x - y) - 2y(x - y) &= 0 \\
\Leftrightarrow (x - y)(3x - 2y) &= 0
\end{aligned}$$

$$\Leftrightarrow \left[\begin{array}{l}
x - y = 0 \\
3x - 2y = 0
\end{array}\right.
\Leftrightarrow \left[\begin{array}{l}
x = y \\
x = \frac{2}{3}y
\end{array}\right.$$

- Với $$x = y$$, thay vào $$(1)$$ ta được

$$x^2 = 1 \Leftrightarrow \left[\begin{array}{l}
x = 1 \Rightarrow y = 1 \\
x = -1 \Rightarrow y = -1
\end{array}\right. \quad (\text{thoả mãn}).$$

- Với $$x = \frac{2}{3}y$$, thay vào $$(1)$$ ta được

$$y^2 = \frac{9}{7} \Leftrightarrow \left[\begin{array}{l}
y = \frac{3\sqrt{7}}{7} \Rightarrow x = \frac{2\sqrt{7}}{7} \\
y = \frac{-3\sqrt{7}}{7} \Rightarrow x = \frac{-2\sqrt{7}}{7}
\end{array}\right. \quad (\text{thoả mãn}).$$

Vậy hệ phương trình có các nghiệm $$(x; y)$$ là $$(1; 1); (-1; -1); \left(\frac{2\sqrt{7}}{7}; \frac{3\sqrt{7}}{7}\right); \left(-\frac{2\sqrt{7}}{7}; -\frac{3\sqrt{7}}{7}\right)$$.

**Bài toán 2.** Giải hệ phương trình

$$\begin{cases}
x^2 + y^2 + 3 = 4x \\
x^3 + 12x + y^3 = 6x^2 + 9
\end{cases}$$

*(Đề thi chọn HSG Toán 9, tỉnh Hà Tĩnh năm học 2012 – 2013).*

**Lời giải.** Ta có

$$\begin{cases}
x^2 + y^2 + 3 = 4x \quad (1) \\
x^3 + 12x + y^3 = 6x^2 + 9
\end{cases}
\Leftrightarrow
\begin{cases}
3x^2 + 3y^2 + 9 = 12x \quad (2) \\
x^3 + 12x + y^3 = 6x^2 + 9 \quad (3)
\end{cases}$$

Cộng theo vế của $$(2)$$ và $$(3)$$ ta được

$$\begin{aligned}
(3x^2 + 3y^2 + 9) + (x^3 + 12x + y^3) &= 12x + (6x^2 + 9) \\
\Leftrightarrow x^3 + y^3 - 3x^2 + 3y^2 &= 0 \\
\Leftrightarrow (x + y)(x^2 - xy + y^2 - 3x + 3y) &= 0
\end{aligned}$$

$$\Leftrightarrow \left[\begin{array}{l}
x = -y \\
x^2 - xy + y^2 - 3x + 3y = 0.
\end{array}\right.$$

- Với $$x = -y$$ thay vào $$(1)$$ ta được

$$2y^2 + 4y + 3 = 0 \Leftrightarrow 2(y + 1)^2 + 1 = 0 \quad (\text{vô nghiệm}).$$

- Với $$x^2 - xy + y^2 - 3x + 3y = 0 \quad (4)$$.
  Trừ theo vế của $$(1)$$ cho $$(4)$$ ta được

$$xy - x - 3y + 3 = 0 \Leftrightarrow (x - 3)(y - 1) = 0$$

$$\Leftrightarrow \left[\begin{array}{l}
x = 3 \Rightarrow y = 0 \\
y = 1 \Rightarrow x = 2
\end{array}\right. \quad (\text{thoả mãn}).$$

Vậy hệ phương trình có các nghiệm $$(x; y)$$ là $$(3; 0); (2; 1)$$.

**Bài toán 3.** Giải hệ phương trình

$$\begin{cases}
2(1 + x\sqrt{y})^2 = 9y\sqrt{x} \quad (1) \\
2(1 + y\sqrt{x})^2 = 9x\sqrt{y}. \quad (2)
\end{cases}$$

*(Đề thi tuyển sinh trường PTNK, ĐHQG TP. Hồ Chí Minh, năm học 2014 – 2015)*

**Lời giải.** ĐKXĐ $$x \ge 0, \ y \ge 0$$.

Trừ theo vế của $$(1)$$ và $$(2)$$ ta có

$$\begin{aligned}
2(1 + x\sqrt{y})^2 - 2(1 + y\sqrt{x})^2 &= 9y\sqrt{x} - 9x\sqrt{y} \\
\Leftrightarrow 2x^2y - 2xy^2 + 11x\sqrt{y} - 11y\sqrt{x} &= 0 \\
\Leftrightarrow \sqrt{xy}(\sqrt{x} - \sqrt{y})(2x\sqrt{y} + 2y\sqrt{x} + 11) &= 0
\end{aligned}$$

$$\Leftrightarrow \left[\begin{array}{l}
x = 0 \quad (\text{không thoả mãn}) \\
y = 0 \quad (\text{không thoả mãn}) \\
x = y \\
2x\sqrt{y} + 2y\sqrt{x} + 11 = 0 \quad (\text{vô nghiệm, do } x, y > 0)
\end{array}\right.$$

- Với $$x = y$$ thay vào $$(1)$$ ta được hệ phương trình có nghiệm $$(x; y)$$ là $$\left(\sqrt[3]{4}; \sqrt[3]{4}\right); \left(\sqrt[3]{\frac{1}{4}}; \sqrt[3]{\frac{1}{4}}\right)$$.

**Bài toán 4.** Giải hệ phương trình

$$\begin{cases}
x^2 - x + xy = 2 \\
3x^2 - x + 3xy + y = 4
\end{cases}$$

*(Đề thi tuyển sinh THPT chuyên Đại học Vinh, năm học 2014 – 2015)*

**Lời giải.** Ta có

$$\begin{cases}
x^2 - x + xy = 2 \quad (1) \\
3x^2 - x + 3xy + y = 4
\end{cases}
\Leftrightarrow
\begin{cases}
2x^2 - 2x + 2xy = 4 \quad (2) \\
3x^2 - x + 3xy + y = 4 \quad (3)
\end{cases}$$

Trừ theo vế của $$(3)$$ cho $$(2)$$ ta được

$$(3x^2 - x + 3xy + y) - (2x^2 - 2x + 2xy) = 0$$

$$\Leftrightarrow x^2 + x + xy + y = 0 \Leftrightarrow (x + y)(x + 1) = 0$$

$$\Leftrightarrow \left[\begin{array}{l}
x = -1 \\
x = -y
\end{array}\right.$$

- Với $$x = -1$$, thay vào $$(1)$$ ta được $$y = 0$$ (thoả mãn).
- Với $$x = -y$$, thay vào phương trình thứ nhất của hệ ta được $$y = 2$$, suy ra $$x = -2$$ (thoả mãn).

Vậy, hệ phương trình đã cho có nghiệm $$(x; y)$$ là $$(-1; 0); (-2; 2)$$.

**Bài toán 5.** Giải hệ phương trình

$$\begin{cases}
3y = \frac{y^2 + 2}{x^2} \\
3x = \frac{x^2 + 2}{y^2}.
\end{cases}$$

**Lời giải.** Từ hai phương trình của hệ ta suy ra $$x > 0$$ và $$y > 0$$.

Ta có

$$\begin{cases}
3y = \frac{y^2 + 2}{x^2} \\
3x = \frac{x^2 + 2}{y^2}
\end{cases}
\Leftrightarrow
\begin{cases}
3x^2y = y^2 + 2 \quad (1) \\
3xy^2 = x^2 + 2 \quad (2)
\end{cases}$$

Trừ theo vế của $$(1)$$ cho $$(2)$$ ta được

$$\begin{aligned}
3x^2y - 3xy^2 + x^2 - y^2 &= 0 \\
\Leftrightarrow 3xy(x - y) + (x - y)(x + y) &= 0 \\
\Leftrightarrow (x - y)(3xy + x + y) &= 0
\end{aligned}$$

$$\Leftrightarrow \left[\begin{array}{l}
x = y \\
3xy + x + y = 0
\end{array}\right.$$

- Với $$x = y$$ thay vào $$(1)$$ ta được

$$3x^3 = x^2 + 2 \Leftrightarrow 3x^3 - x^2 - 2 = 0$$

$$\Leftrightarrow (x - 1)\left[3\left(x + \frac{1}{3}\right)^2 + \frac{5}{3}\right] = 0$$

$$\Leftrightarrow x = 1 \Rightarrow y = 1 \quad (\text{thoả mãn}).$$

- Với $$3xy + x + y = 0$$ (loại vì $$x, y > 0$$).

Vậy hệ phương trình đã cho có nghiệm $$(x; y)$$ là $$(1; 1)$$.

## Bài tập

**Bài 1.** Giải hệ phương trình

$$\begin{cases}
x^2 + y + x^3y + xy^2 + xy = -\frac{5}{4} \\
x^4 + y^2 + xy(1 + 2x) = -\frac{5}{4}.
\end{cases}$$

**Bài 2.** Giải hệ phương trình

$$\begin{cases}
\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = 2 \\
\frac{2}{xy} - \frac{1}{z^2} = 4.
\end{cases}$$

*(Đề thi chọn HSG Toán 9, TP. Hồ Chí Minh, năm học 2004 – 2005)*

**Bài 3.** Giải hệ phương trình

$$\begin{cases}
2 + 3x = \frac{8}{y^3} \\
x^3 - 2 = \frac{6}{y}.
\end{cases}$$

*(Đề thi tuyển sinh THPT chuyên Phan Bội Châu tỉnh Nghệ An, năm học 2009 – 2010)*
