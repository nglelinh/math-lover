---
layout: ttt_article
title: "Sử dụng phương pháp trục căn thức để giải phương trình, bất phương trình, hệ phương trình"
slug: "22-su-dung-phuong-phap-truc-can-thuc-de-giai-phuong-trinh-bat-phuong-trinh-he-phuong-trinh"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Kiều Quang Cường"
issue: 166
order: 220
pages: "22–23"
magazine_pages: "22–23"
month: 12
year: 2016
lang: vi
permalink: /ttt/166/22-su-dung-phuong-phap-truc-can-thuc-de-giai-phuong-trinh-bat-phuong-trinh-he-phuong-trinh/
---

*KIỀU QUANG CƯỜNG (GV. THPT Thanh Ba, Thanh Ba, Phú Thọ)*

*Trong kì thi học sinh giỏi lớp 9 THCS, thi tuyển sinh vào lớp 10 THPT và THPT chuyên thường xuất hiện một số bài toán về giải phương trình, bất phương trình và hệ phương trình mà cách giải phải dùng đến phép trục căn thức ở tử số để làm xuất hiện nhân tử chung. Để các bạn học sinh được làm quen với dạng toán này chúng tôi xin đưa ra một số ví dụ minh họa.*

### 1. Phương trình

**Ví dụ 1.** Giải phương trình

$$
2x^2 - x - 3 = \sqrt{2 - x}. \quad (1)
$$

**Lời giải.** ĐKXĐ $$x \le 2$$. $$(2)$$

Ta có

$$
\begin{aligned}
(1) &\Leftrightarrow 2(x^2 - x - 1) + x - 1 - \sqrt{2 - x} = 0 \\
&\Leftrightarrow 2(x^2 - x - 1) + \frac{x^2 - x - 1}{x - 1 + \sqrt{2 - x}} = 0 \\
&\Leftrightarrow (x^2 - x - 1)\left[2 + \frac{1}{x - 1 + \sqrt{2 - x}}\right] = 0.
\end{aligned}
$$

Từ $$(1)$$ suy ra

$$
2x^2 - x - 3 = (x + 1)(2x - 3) \ge 0 \Leftrightarrow \left[\begin{array}{l} x \le -1 \\ x \ge \dfrac{3}{2} \end{array}\right. \quad (3)
$$

Với $$x$$ thỏa mãn $$(2)$$ và $$(3)$$ thì $$2 + \dfrac{1}{x - 1 + \sqrt{2 - x}} > 0$$.

Do đó phương trình đã cho tương đương với $$x^2 - x - 1 = 0 \Leftrightarrow x = \dfrac{1 \pm \sqrt{5}}{2}$$.

Kết hợp với $$(2)$$ và $$(3)$$ thì phương trình có nghiệm là $$x = \dfrac{1 + \sqrt{5}}{2}$$.

**Ví dụ 2.** Giải phương trình

$$
\sqrt{3x + 1} - \sqrt{6 - x} + 3x^2 - 14x - 8 = 0. \quad (1)
$$

**Lời giải.** ĐKXĐ $$-\dfrac{1}{3} \le x \le 6$$. $$(2)$$

Ta có

$$
\begin{aligned}
(1) &\Leftrightarrow \sqrt{3x + 1} - 4 + 1 - \sqrt{6 - x} + 3x^2 - 14x - 5 = 0 \\
&\Leftrightarrow \frac{3(x - 5)}{\sqrt{3x + 1} + 4} + \frac{x - 5}{1 + \sqrt{6 - x}} + (x - 5)(3x + 1) = 0 \\
&\Leftrightarrow (x - 5)\left[\frac{3}{\sqrt{3x + 1} + 4} + \frac{1}{1 + \sqrt{6 - x}} + 3x + 1\right] = 0.
\end{aligned}
$$

Vì $$-\dfrac{1}{3} \le x \le 6$$ nên

$$
\frac{3}{\sqrt{3x + 1} + 4} + \frac{1}{1 + \sqrt{6 - x}} + 3x + 1 > 0.
$$

Phương trình có nghiệm duy nhất $$x = 5$$.

**Ví dụ 3.** Giải phương trình

$$
\sqrt[3]{x^2} - 2\sqrt[3]{x} - (x - 4)\sqrt{x - 7} - 3x + 28 = 0. \quad (1)
$$

**Lời giải.** ĐKXĐ $$x \ge 7$$.

Ta có

$$
\begin{aligned}
(1) &\Leftrightarrow \sqrt[3]{x}(\sqrt[3]{x} - 2) - (x - 4)(\sqrt{x - 7} - 1) - (4x - 32) = 0 \\
&\Leftrightarrow \sqrt[3]{x} \cdot \frac{x - 8}{\sqrt[3]{x^2} + 2\sqrt[3]{x} + 4} - (x - 4)\frac{x - 8}{\sqrt{x - 7} + 1} - 4(x - 8) = 0 \\
&\Leftrightarrow (x - 8)\left[\frac{\sqrt[3]{x}}{\sqrt[3]{x^2} + 2\sqrt[3]{x} + 4} - \frac{x - 4}{\sqrt{x - 7} + 1} - 4\right] = 0.
\end{aligned}
$$

Với $$x \ge 7$$ thì

$$
A = \frac{\sqrt[3]{x}}{\sqrt[3]{x^2} + 2\sqrt[3]{x} + 4} - \frac{x - 4}{\sqrt{x - 7} + 1} - 4 < 1 - 0 - 4 = -3 < 0.
$$

Do đó phương trình có nghiệm là $$x = 8$$.

### 2. Bất phương trình

**Ví dụ 4.** Giải bất phương trình

$$
\sqrt{x + 2} + \sqrt{x + 7} \ge x^2 + 2x - 3. \quad (1)
$$

**Lời giải.** ĐKXĐ $$x \ge -2$$.

Ta có

$$
\begin{aligned}
(1) &\Leftrightarrow \sqrt{x + 2} - 2 + \sqrt{x + 7} - 3 \ge x^2 + 2x - 8 \\
&\Leftrightarrow (x - 2)\left[\frac{1}{\sqrt{x + 2} + 2} + \frac{1}{\sqrt{x + 7} + 3} - x - 4\right] \ge 0.
\end{aligned}
$$

Do $$x \ge -2$$ nên

$$
\frac{1}{\sqrt{x + 2} + 2} + \frac{1}{\sqrt{x + 7} + 3} - (x + 2) - 2 < 0.
$$

Vậy bất phương trình có nghiệm $$-2 \le x \le 2$$.

**Ví dụ 5.** Giải bất phương trình

$$
3\sqrt{x + 2} + \sqrt{2x + 5} \le x^3 + 5x^2 - 2x - 15. \quad (1)
$$

**Lời giải.** ĐKXĐ $$x \ge -2$$.

- Xét $$x = -2$$, thay vào $$(1)$$ thỏa mãn.
- Xét $$x > -2$$, ta có

$$
\begin{aligned}
(1) &\Leftrightarrow 3(\sqrt{x + 2} - 2) + \sqrt{2x + 5} - 3 \le x^3 + 5x^2 - 2x - 24 \\
&\Leftrightarrow \frac{3(x - 2)}{\sqrt{x + 2} + 2} + \frac{2(x - 2)}{\sqrt{2x + 5} + 3} \le (x - 2)(x^2 + 7x + 12) \\
&\Leftrightarrow (x - 2)\left[\frac{3}{\sqrt{x + 2} + 2} + \frac{2}{\sqrt{2x + 5} + 3} - (x + 3)(x + 4)\right] \le 0.
\end{aligned}
$$

Do $$x + 2 > 0$$ nên

$$
\frac{3}{\sqrt{x + 2} + 2} + \frac{2}{\sqrt{2x + 5} + 3} - (x + 3)(x + 4) < \frac{3}{2} + \frac{2}{4} - 1 \cdot 2 = 0.
$$

Bất phương trình có nghiệm là $$x = -2$$, $$x \ge 2$$.

**Ví dụ 6.** Giải bất phương trình

$$
(x + 1)\sqrt{x + 2} + (x + 6)\sqrt{x + 7} \ge x^2 + 7x + 12. \quad (1)
$$

**Lời giải.** ĐKXĐ $$x \ge -2$$. Ta có

$$
\begin{aligned}
&(x + 1)(\sqrt{x + 2} - 2) + (x + 6)(\sqrt{x + 7} - 3) - (x^2 + 2x - 8) \ge 0 \\
&\Leftrightarrow (x - 2)\left[\frac{x + 1}{\sqrt{x + 2} + 2} + \frac{x + 6}{\sqrt{x + 7} + 3} - x - 4\right] \ge 0.
\end{aligned}
$$

Vì $$x \ge -2$$ nên

$$
\left(\frac{x + 1}{\sqrt{x + 2} + 2} - \frac{x + 2}{2}\right) + \left(\frac{x + 6}{\sqrt{x + 7} + 3} - \frac{x + 6}{2}\right) < 0.
$$

Vậy bất phương trình có nghiệm $$-2 \le x \le 2$$.

### 3. Hệ phương trình

**Ví dụ 7.** Giải hệ phương trình

$$
\begin{cases}
\sqrt{x(9 - y^2)} + y\sqrt{9 - x} = 9 \quad (1) \\
y^3 - 2y - 2 = 2\sqrt{x - 4} \quad (2)
\end{cases}
$$

**Lời giải.** ĐKXĐ $$4 \le x \le 9$$, $$-3 \le y \le 3$$.

Ta có

$$
\sqrt{x(9 - y^2)} + y\sqrt{9 - x} \le \frac{x + 9 - y^2}{2} + \frac{y^2 + 9 - x}{2} = 9.
$$

Suy ra

$$
(1) \Leftrightarrow \begin{cases} x = 9 - y^2 \\ y \ge 0 \end{cases} \quad (3)
$$

Thay $$(3)$$ vào $$(2)$$ ta được

$$
y^3 - 2y - 4 + 2\left(1 - \sqrt{5 - y^2}\right) = 0 \Leftrightarrow (y - 2)\left[y^2 + 2y + 2 + \frac{2(y + 2)}{1 + \sqrt{5 - y^2}}\right] = 0.
$$

Vì $$y \ge 0$$ nên $$y^2 + 2y + 2 + \dfrac{2(y + 2)}{1 + \sqrt{5 - y^2}} > 0$$, từ đó $$y - 2 = 0$$ hay $$y = 2$$. Suy ra $$x = 5$$.

Kết hợp với ĐKXĐ thì hệ phương trình có nghiệm $$(x; y) = (5; 2)$$.

**Ví dụ 8.** Giải hệ phương trình

$$
\begin{cases}
y^3 - (1 + 3x)y^2 + 3xy - 3x + y = 0 \quad (1) \\
x^2 + 9x + 20 = 2\sqrt{y + 10} \quad (2)
\end{cases}
$$

**Lời giải.** ĐKXĐ $$y \ge -10$$.

Ta có $$(1) \Leftrightarrow (y - 3x)(y^2 - y + 1) = 0 \Leftrightarrow y = 3x$$.

Thay vào $$(2)$$ ta được

$$
\begin{aligned}
x^2 + 9x + 18 &= 2\sqrt{3x + 10} - 2 \\
\Leftrightarrow (x + 3)(x + 6) &= \frac{6(x + 3)}{\sqrt{3x + 10} + 1} \\
\Leftrightarrow (x + 3)\left(x + 6 - \frac{6}{\sqrt{3x + 10} + 1}\right) &= 0.
\end{aligned}
$$

- Xét $$x + 3 = 0 \Leftrightarrow x = -3$$ thì $$y = -9$$.
- Xét $$x + 6 = \dfrac{6}{\sqrt{3x + 10} + 1}$$. $$(3)$$
  - Nếu $$x > -3$$ thì $$\dfrac{6}{\sqrt{3x + 10} + 1} < 3 < x + 6$$, suy ra $$(3)$$ vô nghiệm.
  - Nếu $$-\dfrac{10}{3} \le x \le -3$$ thì $$\dfrac{6}{\sqrt{3x + 10} + 1} > 3 \ge x + 6$$, suy ra $$(3)$$ vô nghiệm.

Vậy hệ phương trình có nghiệm duy nhất $$(x; y) = (-3; -9)$$.

### Bài tập

**Bài 1.** Giải phương trình

a) $$\sqrt{2x - 1} - \sqrt{9 - x} + 2x^2 - 9x - 6 = 0$$;

b) $$\sqrt{x - 2} + \sqrt{4 - x} = 2x^2 - 5x - 1$$.

**Bài 2.** Giải hệ phương trình

$$
\begin{cases}
x^3 + y^3 + 7xy(x + y) = 8xy\sqrt{2(x^2 + y^2)} \\
\sqrt{x} - \sqrt{2y - 3} = 6 - 2y.
\end{cases}
$$
