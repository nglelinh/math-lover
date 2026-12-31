---
layout: ttt_article
title: "Hướng dẫn giải... (Tiếp theo trang 55)"
issue: "197-198"
section: "Hướng dẫn giải"
author: ""
pages: "38"
order: 380
---

*(Tiếp theo trang 55)*

**Câu 9.** Áp dụng bất đẳng thức $$\sqrt{x} + \sqrt{y} \le \sqrt{2(x + y)}$$ và bất đẳng thức AM-GM ta có

$$
\begin{aligned}
\sqrt{\frac{a^2 + 1}{2}} - \sqrt{a} &= \frac{\dfrac{a^2 + 1}{2} - a}{\sqrt{\dfrac{a^2 + 1}{2}} + \sqrt{a}} \ge \frac{1}{2} \cdot \frac{(a - 1)^2}{\sqrt{2\left(\dfrac{a^2 + 1}{2} + a\right)}} \\
&= \frac{1}{2} \cdot \frac{(a - 1)^2}{a + 1} = \frac{1}{2}\left(a - 3 + \frac{4}{a + 1}\right).
\end{aligned}
$$

Chứng minh tương tự rồi cộng theo vế các bất đẳng thức ta có:

$$
\begin{aligned}
&\sqrt{\frac{a^2 + 1}{2}} - \sqrt{a} + \sqrt{\frac{b^2 + 1}{2}} - \sqrt{b} + \sqrt{\frac{c^2 + 1}{2}} - \sqrt{c} \\
&\quad + \sqrt{\frac{d^2 + 1}{2}} - \sqrt{d} \ge \frac{1}{2}(a + b + c + d) - 6 \\
&\quad + 2\left(\frac{1}{a + 1} + \frac{1}{b + 1} + \frac{1}{c + 1} + \frac{1}{d + 1}\right) \\
&= \frac{1}{2}(a + b + c + d) - 2 = 2\left[\frac{1}{4}(a + b + c + d) - 1\right] \\
&= 2\left[\frac{1}{4}(a + 1) + \frac{a}{a + 1} + \frac{1}{4}(b + 1) + \frac{b}{b + 1}\right. \\
&\quad \left. + \frac{1}{4}(c + 1) + \frac{c}{c + 1} + \frac{1}{4}(d + 1) + \frac{d}{d + 1} - 4\right] \\
&\ge 2\cdot(\sqrt{a} + \sqrt{b} + \sqrt{c} + \sqrt{d} - 4) \\
&= 2\cdot(\sqrt{a} + \sqrt{b} + \sqrt{c} + \sqrt{d}) - 8.
\end{aligned}
$$

Suy ra điều phải chứng minh.

**Câu 10.** Gọi $$S_1$$ là tổng các số trên ô trắng thuộc hàng lẻ, cột lẻ. Gọi $$S_2$$ là tổng các số trên ô đen thuộc hàng lẻ, cột chẵn. Gọi $$S_3$$ là tổng các số trên ô đen thuộc hàng chẵn, cột lẻ. Gọi $$S_4$$ là tổng các số trên ô trắng thuộc hàng chẵn, cột chẵn.

$$\Rightarrow S_1,\; S_2,\; S_3,\; S_4$$ là các số nguyên dương.

Tổng các số ở hàng lẻ bằng

$$
S_1 + S_2 \equiv 981 \equiv 1 \pmod{2}.
$$

Tổng các số ở cột chẵn bằng

$$
S_2 + S_4 \equiv 1010 \equiv 1 \pmod{2}.
$$

Suy ra $$S_1 + S_4 \equiv 1 \pmod{2}$$.

Mà số các số $$1$$ trong các ô trắng chính là tổng $$S_1 + S_4$$.

Do đó có một số lẻ số $$1$$ trong các ô trắng.
