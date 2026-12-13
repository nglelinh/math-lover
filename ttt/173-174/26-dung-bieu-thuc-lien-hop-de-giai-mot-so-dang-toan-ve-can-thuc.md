---
layout: ttt_article
title: "Dùng biểu thức liên hợp để giải một số dạng toán về căn thức"
issue: "173-174"
slug: "dung-bieu-thuc-lien-hop-de-giai-mot-so-dang-toan-ve-can-thuc"
section: "Học ra sao? Giải toán thế nào?"
author: "Bùi Kim Vũ"
pages: "26–28"
magazine_pages: "26–28"
order: 260
month: 9
year: 2017
lang: vi
permalink: /ttt/173-174/dung-bieu-thuc-lien-hop-de-giai-mot-so-dang-toan-ve-can-thuc/
---

*BÙI KIM VŨ (GV. THCS Hồ Tùng Mậu, Ân Thi, Hưng Yên)*

*Trong các kì thi học sinh giỏi và thi vào lớp 10 nếu chúng ta vận dụng kiến thức về biểu thức liên hợp một cách hợp lí và sáng tạo sẽ giúp giải được nhiều bài toán hay và khó về căn thức.*

### Dạng 1. Ứng dụng biểu thức liên hợp để tính giá trị của biểu thức

**Ví dụ 1.** Tính giá trị của biểu thức sau

$$
A = \sqrt{8 + \sqrt{40 + 8\sqrt{5}}} + \sqrt{8 - \sqrt{40 + 8\sqrt{5}}}
$$

**Lời giải.** Ta có

$$
\begin{aligned}
A^2 &= 8 + \sqrt{40 + 8\sqrt{5}} + 8 - \sqrt{40 + 8\sqrt{5}} + 2\sqrt{\left(8 + \sqrt{40 + 8\sqrt{5}}\right)\left(8 - \sqrt{40 + 8\sqrt{5}}\right)} \\
&= 16 + 2\sqrt{24 - 8\sqrt{5}} = 16 + 2\sqrt{(2 - 2\sqrt{5})^2} \\
&= 12 + 4\sqrt{5} = 2(6 + 2\sqrt{5}) = 2(\sqrt{5} + 1)^2.
\end{aligned}
$$

$$\Rightarrow A = (\sqrt{5} + 1)\sqrt{2}$$ (vì $$A > 0$$).

**Ví dụ 2.** Tính giá trị của biểu thức sau

$$
B = \frac{1}{1 + \sqrt{2}} + \frac{1}{\sqrt{2} + \sqrt{3}} + \dots + \frac{1}{\sqrt{2014} + \sqrt{2015}}.
$$

**Lời giải.** Ta có

$$
\frac{1}{\sqrt{k} + \sqrt{k + 1}} = \frac{\sqrt{k + 1} - \sqrt{k}}{(\sqrt{k} + \sqrt{k + 1})(\sqrt{k + 1} - \sqrt{k})} = \sqrt{k + 1} - \sqrt{k}, \quad k \in \mathbb{N}^*.
$$

Áp dụng đẳng thức trên lần lượt với $$k = 1, 2, \dots, 2014$$ ta được

$$
B = \sqrt{2} - 1 + \sqrt{3} - \sqrt{2} + \dots + \sqrt{2015} - \sqrt{2014} = \sqrt{2015} - 1.
$$

### Dạng 2. Dùng biểu thức liên hợp để rút gọn biểu thức

**Ví dụ 3.** Rút gọn biểu thức

$$
A = \frac{1}{\sqrt{2 + \sqrt{3}}} - \sqrt{2 + \sqrt{3}}.
$$

**Lời giải.** Ta có

$$
\begin{aligned}
A &= \frac{1}{\sqrt{2 + \sqrt{3}}} - \sqrt{2 + \sqrt{3}} \\
&= \frac{\sqrt{2 - \sqrt{3}}}{\sqrt{(2 + \sqrt{3})(2 - \sqrt{3})}} - \sqrt{2 + \sqrt{3}} = \sqrt{2 - \sqrt{3}} - \sqrt{2 + \sqrt{3}}.
\end{aligned}
$$

$$\Rightarrow A^2 = 2 \Rightarrow A = -\sqrt{2}$$ (vì $$A < 0$$).

### Dạng 3. Ứng dụng biểu thức liên hợp để chứng minh bất đẳng thức

**Ví dụ 4.** Cho

$$
A = \frac{1}{2\sqrt{1} + 1\sqrt{2}} + \frac{1}{3\sqrt{2} + 2\sqrt{3}} + \dots + \frac{1}{925\sqrt{924} + 924\sqrt{925}}.
$$

Chứng minh rằng $$A < \frac{30}{31}$$.

**Lời giải.** Ta có

$$
\begin{aligned}
\frac{1}{(k + 1)\sqrt{k} + k\sqrt{k + 1}} &= \frac{1}{(\sqrt{k} + \sqrt{k + 1})\sqrt{k(k + 1)}} \\
&= \frac{\sqrt{k + 1} - \sqrt{k}}{\sqrt{k} \cdot \sqrt{k + 1}} = \frac{1}{\sqrt{k}} - \frac{1}{\sqrt{k + 1}} \quad \forall k \in \mathbb{N}^*.
\end{aligned}
$$

Áp dụng đẳng thức trên lần lượt với $$k = 1, 2, \dots, 924$$, ta được

$$
\begin{aligned}
A &= \frac{1}{\sqrt{1}} - \frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}} - \frac{1}{\sqrt{3}} + \dots + \frac{1}{\sqrt{924}} - \frac{1}{\sqrt{925}} \\
&= 1 - \frac{1}{\sqrt{925}} < 1 - \frac{1}{\sqrt{961}} = 1 - \frac{1}{31} = \frac{30}{31}.
\end{aligned}
$$

Vậy $$A < \frac{30}{31}$$.

### Dạng 4. Ứng dụng biểu thức liên hợp để giải phương trình, bất phương trình vô tỷ

**Ví dụ 5.** Giải phương trình

$$
\sqrt{2x + 5} - \sqrt{6 - x} + 2x^2 + x - 11 = 0 \quad (1)
$$

**Lời giải.** Điều kiện $$-\frac{5}{2} \le x \le 6$$.

Phương trình (1)

$$
\begin{aligned}
&\Leftrightarrow \sqrt{2x + 5} - 3 + 2 - \sqrt{6 - x} + 2x^2 + x - 10 = 0 \\
&\Leftrightarrow \frac{(\sqrt{2x + 5} + 3)(\sqrt{2x + 5} - 3)}{\sqrt{2x + 5} + 3} + \frac{(2 - \sqrt{6 - x})(2 + \sqrt{6 - x})}{2 + \sqrt{6 - x}} + 2x^2 + x - 10 = 0 \\
&\Leftrightarrow \frac{2(x - 2)}{\sqrt{2x + 5} + 3} + \frac{x - 2}{2 + \sqrt{6 - x}} + (x - 2)(2x + 5) = 0 \\
&\Leftrightarrow (x - 2)\left(\frac{2}{\sqrt{2x + 5} + 3} + \frac{1}{2 + \sqrt{6 - x}} + 2x + 5\right) = 0 \quad (*)
\end{aligned}
$$

Do $$-\frac{5}{2} \le x \le 6$$ nên

$$
\frac{2}{\sqrt{2x + 5} + 3} + \frac{1}{2 + \sqrt{6 - x}} + 2x + 5 > 0.
$$

Từ đó $$(*) \Leftrightarrow x = 2$$ (thỏa mãn điều kiện).

Vậy phương trình có nghiệm duy nhất là $$x = 2$$.

**Ví dụ 6.** Giải phương trình

$$
4(x + 1)^2 = (2x + 10)(1 - \sqrt{2x + 3})^2 \quad (2)
$$

**Lời giải.** Điều kiện $$x \ge -\frac{3}{2}$$.

$$
\begin{aligned}
(2) &\Leftrightarrow 4(x + 1)^2(1 + \sqrt{2x + 3})^2 = (2x + 10)(1 - \sqrt{2x + 3})^2(1 + \sqrt{2x + 3})^2 \\
&\Leftrightarrow 4(x + 1)^2(1 + \sqrt{2x + 3})^2 = (2x + 10)(1 - 2x - 3)^2 \\
&\Leftrightarrow 4(x + 1)^2\left[(1 + \sqrt{2x + 3})^2 - (2x + 10)\right] = 0 \\
&\Leftrightarrow \left[\begin{array}{l} x = -1 \\ \sqrt{2x + 3} = 3 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = -1 \\ x = 3. \end{array}\right. \quad (\text{thỏa mãn})
\end{aligned}
$$

Vậy phương trình có hai nghiệm $$x = -1$$ và $$x = 3$$.

**Ví dụ 7.** Giải bất phương trình

$$
\frac{9x^2}{(2 - \sqrt{4 + 3x})^2} > 5x + 12. \quad (3)
$$

**Lời giải.** Điều kiện $$x \ge -\frac{4}{3}$$ và $$x \ne 0$$.

$$
\begin{aligned}
(3) &\Leftrightarrow \frac{9x^2}{(\sqrt{4 + 3x} - 2)^2} > 5x + 12 \\
&\Leftrightarrow \left[\frac{3x(\sqrt{4 + 3x} + 2)}{(\sqrt{4 + 3x} - 2)(\sqrt{4 + 3x} + 2)}\right]^2 > 5x + 12 \\
&\Leftrightarrow \left[\frac{3x(\sqrt{4 + 3x} + 2)}{4 + 3x - 4}\right]^2 > 5x + 12 \\
&\Leftrightarrow (\sqrt{4 + 3x} + 2)^2 > 5x + 12 \\
&\Leftrightarrow x(x + 1) < 0 \quad (*)
\end{aligned}
$$

Vì $$x + 1 > x$$ nên

$$
(*) \Leftrightarrow \begin{cases} x + 1 > 0 \\ x < 0 \end{cases} \Leftrightarrow -1 < x < 0.
$$

Kết hợp điều kiện ta được nghiệm của bất phương trình đã cho là $$-1 < x < 0$$.

**Ví dụ 8.** Giải bất phương trình

$$
\sqrt{10x + 1} + \sqrt{3x - 5} \ge \sqrt{9x + 4} + \sqrt{2x - 2}. \quad (3)
$$

**Lời giải.** Điều kiện $$x \ge \frac{5}{3}$$.

$$
\begin{aligned}
(3) &\Leftrightarrow \frac{(\sqrt{10x + 1} - \sqrt{9x + 4})(\sqrt{10x + 1} + \sqrt{9x + 4})}{\sqrt{10x + 1} + \sqrt{9x + 4}} + \frac{(\sqrt{3x - 5} - \sqrt{2x - 2})(\sqrt{3x - 5} + \sqrt{2x - 2})}{\sqrt{3x - 5} + \sqrt{2x - 2}} \ge 0 \\
&\Leftrightarrow \left(\frac{x - 3}{\sqrt{10x + 1} + \sqrt{9x + 4}} + \frac{x - 3}{\sqrt{3x - 5} + \sqrt{2x - 2}}\right) \ge 0 \\
&\Leftrightarrow (x - 3)\left[\frac{1}{\sqrt{10x + 1} + \sqrt{9x + 4}} + \frac{1}{\sqrt{3x - 5} + \sqrt{2x - 2}}\right] \ge 0 \\
&\Leftrightarrow x \ge 3
\end{aligned}
$$

(vì $$\frac{1}{\sqrt{10x + 1} + \sqrt{9x + 4}} + \frac{1}{\sqrt{3x - 5} + \sqrt{2x - 2}} > 0, \forall x \ge \frac{5}{3}$$).

Kết hợp với điều kiện ta được nghiệm của bất phương trình đã cho là $$x \ge 3$$.

### Dạng 5. Giải hệ phương trình vô tỷ

**Ví dụ 9.** Giải hệ phương trình sau

$$
\begin{cases}
\sqrt{x + 1} + \sqrt{y - 7} = 4 \quad (1) \\
\sqrt{y + 1} + \sqrt{x - 7} = 4 \quad (2)
\end{cases}
$$

**Lời giải.** Điều kiện $$x \ge 7; y \ge 7$$. Từ hệ phương trình đã cho ta suy ra

$$
\begin{aligned}
&\sqrt{x + 1} - \sqrt{x - 7} = \sqrt{y + 1} - \sqrt{y - 7} \\
&\Leftrightarrow \frac{(\sqrt{x + 1} - \sqrt{x - 7})(\sqrt{x + 1} + \sqrt{x - 7})}{\sqrt{x + 1} + \sqrt{x - 7}} = \frac{(\sqrt{y + 1} - \sqrt{y - 7})(\sqrt{y + 1} + \sqrt{y - 7})}{\sqrt{y + 1} + \sqrt{y - 7}} \\
&\Leftrightarrow \frac{8}{\sqrt{x + 1} + \sqrt{x - 7}} = \frac{8}{\sqrt{y + 1} + \sqrt{y - 7}} \\
&\Leftrightarrow \sqrt{x + 1} + \sqrt{x - 7} = \sqrt{y + 1} + \sqrt{y - 7}
\end{aligned}
$$

- Nếu $$x > y \ge 7$$ thì $$\sqrt{x + 1} + \sqrt{x - 7} > \sqrt{y + 1} + \sqrt{y - 7}$$.
- Nếu $$y > x \ge 7$$ thì $$\sqrt{x + 1} + \sqrt{x - 7} < \sqrt{y + 1} + \sqrt{y - 7}$$.

Từ đó suy ra $$x = y \ge 7$$. Thay vào phương trình (1) ta được $$\sqrt{x + 1} + \sqrt{x - 7} = 4$$.

$$
\begin{aligned}
&\Leftrightarrow x + 1 + x - 7 + 2\sqrt{(x + 1)(x - 7)} = 16 \\
&\Leftrightarrow \sqrt{(x + 1)(x - 7)} = 11 - x \\
&\Leftrightarrow \begin{cases} 11 - x \ge 0 \\ (x + 1)(x - 7) = (11 - x)^2 \end{cases} \Leftrightarrow \begin{cases} x \le 11 \\ x = 8 \end{cases} \Leftrightarrow x = 8.
\end{aligned}
$$

Vậy hệ có nghiệm $$(x; y) = (8; 8)$$.

**Ví dụ 10.** Giải hệ phương trình sau

$$
\begin{cases}
\sqrt{2x + 3} + x^2 + 2x = \sqrt{2y - 1} + y^2 - 2y \quad (1) \\
\sqrt{x - 2} + \sqrt{y - 1} = 3 \quad (2)
\end{cases}
$$

**Lời giải.** Điều kiện $$x \ge 2; y \ge 1$$

$$
\begin{aligned}
(1) &\Leftrightarrow \sqrt{2x + 3} - \sqrt{2y - 1} + x^2 + 2x - y^2 + 2y = 0 \\
&\Leftrightarrow \frac{(\sqrt{2x + 3} - \sqrt{2y - 1})(\sqrt{2x + 3} + \sqrt{2y - 1})}{\sqrt{2x + 3} + \sqrt{2y - 1}} + (x^2 - xy + 2x) + (xy - y^2 + 2y) = 0 \\
&\Leftrightarrow \frac{2(x - y + 2)}{\sqrt{2x + 3} + \sqrt{2y - 1}} + x(x - y + 2) + y(x - y + 2) = 0 \\
&\Leftrightarrow (x - y + 2)\left(\frac{2}{\sqrt{2x + 3} + \sqrt{2y - 1}} + x + y\right) = 0 \quad (*)
\end{aligned}
$$

Vì $$x \ge 2; y \ge 1$$ nên $$\frac{2}{\sqrt{2x + 3} + \sqrt{2y - 1}} + x + y > 0$$.

Do đó $$(*) \Leftrightarrow y = x + 2$$. Thế vào (2) ta được

$$
\begin{aligned}
&\sqrt{x - 2} + \sqrt{x + 1} = 3 \Leftrightarrow \sqrt{x^2 - x - 2} = 5 - x \\
&\Leftrightarrow \begin{cases} 5 - x \ge 0 \\ x^2 - x - 2 = (5 - x)^2 \end{cases} \Leftrightarrow \begin{cases} x \le 5 \\ 9x = 27 \end{cases} \Leftrightarrow x = 3.
\end{aligned}
$$

Từ đó suy ra $$y = 5$$.

Vậy hệ phương trình có nghiệm $$(x; y) = (3; 5)$$.

### Bài tập

**Bài 1.** Với mọi số nguyên dương $$n$$, chứng minh rằng

a) $$\frac{1}{\sqrt{1} + \sqrt{2}} + \frac{1}{\sqrt{3} + \sqrt{4}} + \dots + \frac{1}{\sqrt{2n - 1} + \sqrt{2n}} > \frac{\sqrt{2n + 1} - 1}{2}$$.

b) $$\frac{1}{\sqrt{1} + \sqrt{2}} + \frac{1}{\sqrt{3} + \sqrt{4}} + \dots + \frac{1}{\sqrt{2n + 1} + \sqrt{2n + 2}} < \frac{\sqrt{2n + 2}}{2}$$.

**Bài 2.** Giải các phương trình sau

a) $$\sqrt{3x - 2} + (x - 6)\sqrt{3x + 2} = 4$$.

b) $$\sqrt{\frac{6}{3 - x}} + \sqrt{\frac{8}{2 - x}} = 6$$.

c) $$\sqrt{x^2 + 12} + 5 = 3x + \sqrt{x^2 + 5}$$.

**Bài 3.** Giải hệ phương trình sau

a)

$$
\begin{cases}
\sqrt{x + 5} + \sqrt{y - 2} = 7 \\
\sqrt{x - 2} + \sqrt{y + 5} = 7.
\end{cases}
$$

b)

$$
\begin{cases}
(x + \sqrt{x^2 + 1})(y + \sqrt{y^2 + 1}) = 1 \\
3x^2 - 15y + 2\sqrt{y^2 + 5x + 1} = 2.
\end{cases}
$$
