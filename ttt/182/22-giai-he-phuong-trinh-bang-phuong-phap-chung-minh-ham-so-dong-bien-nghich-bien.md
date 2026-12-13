---
layout: ttt_article
title: "Giải hệ phương trình bằng phương pháp chứng minh hàm số đồng biến, nghịch biến"
issue: "182"
section: "Dành cho các nhà toán học nhỏ"
author: "Nguyễn Văn Thịnh (Đường Đào Sư Tích, P. Ngô Quyền, TP. Bắc Giang)"
pages: "22"
order: 220
---

*Xét hàm số $$y = f(x)$$ xác định với $$\forall x \in (a; b)$$, $$x_1, x_2 \in (a; b)$$.*

- *Nếu $$x_1 \le x_2$$ mà $$f(x_1) \le f(x_2)$$ thì hàm số $$f(x)$$ là hàm số đồng biến trong $$(a; b)$$.*
- *Nếu $$x_1 \le x_2$$ mà $$f(x_1) \ge f(x_2)$$ thì hàm số $$f(x)$$ là hàm số nghịch biến trong $$(a; b)$$.*
- ***Mệnh đề.** Nếu hàm số $$y = f(x)$$ đồng biến hoặc nghịch biến trong $$(a; b)$$ và $$f(x_1) = f(x_2)$$ thì $$x_1 = x_2$$.*

*Một phương pháp giải hệ phương trình hai ẩn là sử dụng mệnh đề trên để chuyển về giải phương trình một ẩn.*

*Sau đây là một số bài toán minh họa.*

**Bài toán 1.** Giải hệ phương trình

$$\begin{cases} (4x^2 + 1)x + (y - 3)\sqrt{5 - 2y} = 0 \quad (1) \\ 4x^2 + y^2 + 2\sqrt{3 - 4x} = 7 \quad (2) \end{cases}$$

**Lời giải.** ĐKXĐ: $$x \le \frac{3}{4};\; y \le \frac{5}{2}$$. Ta có

$$\begin{aligned}
(1) &\Leftrightarrow (4x^2 + 1)2x = (5 - 2y + 1)\sqrt{5 - 2y} \\
&\Leftrightarrow \left[(2x)^2 + 1\right] \cdot 2x = \left[(\sqrt{5 - 2y})^2 + 1\right]\sqrt{5 - 2y}. \quad (3)
\end{aligned}$$

Xét hàm số $$f(t) = (t^2 + 1)t = t^3 + t$$, với mọi số thực $$t_1, t_2$$ và $$t_1 \le t_2$$ thì

$$\begin{aligned}
f(t_1) - f(t_2) &= (t_1^3 + t_1) - (t_2^3 + t_2) \\
&= (t_1^3 - t_2^3) + (t_1 - t_2) \\
&= (t_1 - t_2)(t_1^2 + t_1 t_2 + t_2^2 + 1) \le 0.
\end{aligned}$$

Suy ra $$f(t_1) \le f(t_2)$$.

Do đó hàm số $$y = f(x)$$ đồng biến trên $$\mathbb{R}$$.

Áp dụng mệnh đề vào $$(3)$$ ta được $$f(u) = f(v)$$ nên $$u = v$$.

Do đó $$2x = \sqrt{5 - 2y} \Rightarrow y = \frac{5 - 4x^2}{2},\; x \ge 0$$.

Từ $$x \le \frac{3}{4}$$, suy ra $$2y = 5 - 4x^2 > 0$$.

Thay vào $$(2)$$ ta được

$$\begin{aligned}
&4x^2 + \left(\frac{5 - 4x^2}{2}\right)^2 + 2\sqrt{3 - 4x} - 7 = 0 \\
&\Leftrightarrow 4x^4 - 6x^2 - \frac{3}{4} + 2\sqrt{3 - 4x} = 0 \\
&\Leftrightarrow 4x^4 - 6x^2 + \frac{5}{4} + 2(\sqrt{3 - 4x} - 1) = 0 \\
&\Leftrightarrow \frac{(2x - 1)(2x + 1)(4x^2 - 5)}{4} + \frac{4(1 - 2x)}{\sqrt{3 - 4x} + 1} = 0 \\
&\Leftrightarrow (1 - 2x)\left[\frac{(2x + 1)(5 - 4x^2)}{4} + \frac{4}{\sqrt{3 - 4x} + 1}\right] = 0 \\
&\Leftrightarrow 1 - 2x = 0 \Leftrightarrow x = \frac{1}{2} \Rightarrow y = 2.
\end{aligned}$$

Thử lại thấy đúng.

Vậy hệ phương trình có nghiệm $$(x; y)$$ là $$\left(\frac{1}{2}; 2\right)$$.

**Bài toán 2.** Giải hệ phương trình

$$\begin{cases} \sqrt{x + 1} + \sqrt{7 - y} = 4 \quad (1) \\ \sqrt{y + 1} + \sqrt{7 - x} = 4 \quad (2) \end{cases}$$

**Lời giải.** ĐKXĐ: $$-1 \le x \le 7,\; -1 \le y \le 7$$.

Từ $$(1)$$, $$(2)$$ suy ra

$$\begin{aligned}
\sqrt{x + 1} + \sqrt{7 - y} &= \sqrt{y + 1} + \sqrt{7 - x} \\
\Leftrightarrow \sqrt{x + 1} - \sqrt{7 - x} &= \sqrt{y + 1} - \sqrt{7 - y}. \quad (3)
\end{aligned}$$

Xét hàm số $$f(t) = \sqrt{t + 1} - \sqrt{7 - t}$$ với $$-1 \le t \le 7$$.

Với mọi số thực $$t_1, t_2$$ và $$-1 \le t_1 \le t_2 \le 7$$ thì

$$\begin{aligned}
f(t_1) - f(t_2) &= (\sqrt{t_1 + 1} - \sqrt{7 - t_1}) - (\sqrt{t_2 + 1} - \sqrt{7 - t_2}) \\
&= (\sqrt{t_1 + 1} - \sqrt{t_2 + 1}) - (\sqrt{7 - t_1} - \sqrt{7 - t_2}) \\
&= \frac{t_1 - t_2}{\sqrt{t_1 + 1} + \sqrt{t_2 + 1}} + \frac{t_1 - t_2}{\sqrt{7 - t_1} + \sqrt{7 - t_2}} \\
&= (t_1 - t_2)\left(\frac{1}{\sqrt{t_1 + 1} + \sqrt{t_2 + 1}} + \frac{1}{\sqrt{7 - t_1} + \sqrt{7 - t_2}}\right) \le 0
\end{aligned}$$

$$\Rightarrow f(t_1) \le f(t_2)$$.

Suy ra hàm số $$y = f(t)$$ đồng biến khi $$-1 \le t \le 7$$.

Áp dụng mệnh đề vào (3) suy ra $$f(u) = f(v)$$ nên $$u = v$$.

Do đó

$$
\sqrt{x + 1} + \sqrt{7 - x} = 4 \Leftrightarrow \sqrt{(x + 1)(7 - x)} = 4 \Leftrightarrow (x - 3)^2 = 0 \Leftrightarrow x = 3 \Rightarrow y = 3.
$$

Thử lại thấy đúng.

Vậy hệ phương trình có nghiệm $$(x; y)$$ là $$(3; 3)$$.

**Bài toán 3.** Giải hệ phương trình

$$
\begin{cases}
x^3 - y^3 + 3y^2 - 3x - 2 = 0 \quad (1) \\
x^2 + \sqrt{1 - x^2} - 3\sqrt{2y - y^2} + 2 = 0 \quad (2)
\end{cases}
$$

**Lời giải.** ĐKXĐ: $$\lvert x \rvert \le 1; \lvert y - 1 \rvert \le 1$$.

Ta có

$$
(1) \Leftrightarrow x^3 - 3x - 2 = (y - 1)^3 - 3(y - 1) - 2. \quad (3)
$$

Xét hàm số $$f(t) = t^3 - 3t - 2$$ với $$\lvert t \rvert \le 1$$.

Với mọi số thực $$t_1, t_2$$ và $$-1 \le t_1 \le t_2 \le 1$$ thì

$$
\begin{aligned}
f(t_1) - f(t_2) &= (t_1^3 - 3t_1 - 2) - (t_2^3 - 3t_2 - 2) \\
&= (t_1^3 - t_2^3) - 3(t_1 - t_2) \\
&= (t_1 - t_2)(t_1^2 + t_1 t_2 + t_2^2 - 3) \ge 0
\end{aligned}
$$

$$\Rightarrow f(t_1) \ge f(t_2)$$.

Suy ra hàm số $$y = f(t)$$ nghịch biến khi $$-1 \le t \le 1$$.

Áp dụng mệnh đề vào (3) suy ra $$f(x) = f(y - 1)$$, từ đó $$x = y - 1$$.

Thay vào (2) ta được

$$
\begin{aligned}
&x^2 + \sqrt{1 - x^2} - 3\sqrt{1 - x^2} + 2 = 0 \\
&\Leftrightarrow x^2 - 2\sqrt{1 - x^2} + 2 = 0 \\
&\Leftrightarrow (1 - x^2) + 2\sqrt{1 - x^2} + 1 = 4 \\
&\Leftrightarrow (\sqrt{1 - x^2} + 1)^2 = 4 \\
&\Leftrightarrow x = 0 \Rightarrow y = 1.
\end{aligned}
$$

Thử lại thấy đúng.

Vậy hệ phương trình có nghiệm $$(x; y)$$ là $$(0; 1)$$.

**Bài toán 4.** Giải hệ phương trình

$$
\begin{cases}
\sqrt{x + 1} + \sqrt[4]{x - 1} - \sqrt{y^4 + 2} = y \quad (1) \\
x^2 + 2x(y - 1) + y^2 - 6y + 1 = 0 \quad (2)
\end{cases}
$$

**Lời giải.** ĐKXĐ: $$\lvert x \rvert \ge 1$$.

Từ (2) suy ra $$4y = (x + y - 1)^2$$ nên $$y \ge 0$$.

Đặt $$z = \sqrt[4]{x - 1}$$ ($$z \ge 0$$) thì từ (1) suy ra

$$
\sqrt{z^4 + 2} + z = \sqrt{y^4 + 2} + y. \quad (3)
$$

Xét hàm số $$f(t) = \sqrt{t^4 + 2} + t, t \ge 0$$.

Với mọi số thực $$t_1, t_2$$ và $$0 \le t_1 \le t_2$$ thì

$$
\begin{aligned}
f(t_1) - f(t_2) &= (\sqrt{t_1^4 + 2} + t_1) - (\sqrt{t_2^4 + 2} + t_2) \\
&= (t_1 - t_2) + (\sqrt{t_1^4 + 2} - \sqrt{t_2^4 + 2}) \\
&= (t_1 - t_2) + \frac{t_1^4 - t_2^4}{\sqrt{t_1^4 + 2} + \sqrt{t_2^4 + 2}} \\
&= (t_1 - t_2)\left(1 + \frac{(t_1 + t_2)(t_1^2 + t_2^2)}{\sqrt{t_1^4 + 2} + \sqrt{t_2^4 + 2}}\right) \le 0
\end{aligned}
$$

$$\Rightarrow f(t_1) \ge f(t_2)$$. *(Lưu ý: bản in ghi nhầm $$\ge$$ và "nghịch biến", đúng ra là $$f(t_1) \le f(t_2)$$ và đồng biến.)*

Suy ra hàm số $$y = f(t)$$ nghịch biến khi $$t \ge 0$$.

Áp dụng mệnh đề vào (3) suy ra $$f(z) = f(y)$$, từ đó $$z = y$$.

Tức là $$y = \sqrt[4]{x - 1} \Rightarrow x = y^4 + 1$$.

Thay vào (2) ta được

$$
(y^4 + 1)^2 + 2(y^4 + 1)(y - 1) + y^2 - 6y + 1 = 0 \Leftrightarrow y(y^7 + 2y^4 + y - 4) = 0
$$

- Nếu $$y = 0$$ thì $$x = 1$$.
- Nếu $$y^7 + 2y^4 + y - 4 = (y - 1)(y^6 + y^5 + y^4 + 3y^3 + 3y^2 + 3y + 4) = 0$$ thì $$y = 1 \Rightarrow x = 2$$.

Thử lại thấy đúng.

Vậy hệ phương trình có nghiệm $$(x; y)$$ là $$(1; 0); (2; 1)$$.

*Các bạn hãy thực hành giải các bài tập sau nhé.*

**Bài 1.** Giải hệ phương trình

$$
\begin{cases}
x^3 - 3y^2 - 9x + 22 = y^3 + 3y^2 - 9y \\
x^2 + y^2 - x + y = \frac{1}{2}.
\end{cases}
$$

**Bài 2.** Giải hệ phương trình

$$
\begin{cases}
(53 - 5x)\sqrt{10 - x} + (5y - 48)\sqrt{9 - y} = 0 \\
\sqrt{2x - y + 6} + x^2 = \sqrt{-2x + y + 11} + 2x + 66.
\end{cases}
$$

**Bài 3.** Giải hệ phương trình

$$
\begin{cases}
(1 - y)\sqrt{x - y} + x = 2 + (x - y - 1)\sqrt{y} \\
2x^2 - 3x + 6y + 1 = 2\sqrt{x - 2y} - \sqrt{4x - 5y - 3}.
\end{cases}
$$

**Bài 4.** Giải hệ phương trình

$$
\begin{cases}
(y - x)(x^2 + xy + y^2 - 1) + 1 = (x - y) - 3y(1 + y) \\
\sqrt{x^2 + 15} - \sqrt{y^2 + 2y + 9} = 3x - 2.
\end{cases}
$$
