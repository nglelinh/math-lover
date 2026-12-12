---
layout: ttt_article
title: "Lời giải đề thi chọn đội tuyển dự thi Olympic Toán quốc tế Hồng Kông năm 2014 (Vòng 1)"
slug: "08-loi-giai-olympic-hong-kong-2014-vong-1"
section: "Nhìn ra thế giới"
author: "ThS. Phùng Kim Dung (Tổ trưởng tổ Toán trường THPT chuyên Hà Nội - Amsterdam, sưu tầm, dịch và giới thiệu)"
issue: 151
month: 9
year: 2015
magazine_pages: "8"
lang: vi
permalink: /ttt/151/08-loi-giai-olympic-hong-kong-2014-vong-1/
---

**1.** Ta có

$$\begin{aligned}
A &= x^3 - y^3 - 36xy = (x - y)(x^2 + xy + y^2) - 36xy \\
&= 12(x^2 + xy + y^2) - 36xy = 12(x^2 + xy + y^2 - 3xy) \\
&= 12(x - y)^2 = 12^3 = 1728.
\end{aligned}$$

**2.** Áp dụng bất đẳng thức $$\lvert x \rvert + \lvert y \rvert \ge \lvert x + y \rvert$$ ta có

$$\begin{aligned}
2M &= 2\lvert x + 1 \rvert + 4\lvert x - 5 \rvert + 2\lvert 2x - 7 \rvert + \lvert x - 11 \rvert \\
&= \lvert 2x + 2 \rvert + \lvert 11 - x \rvert + \lvert 20 - 4x \rvert + \left\lvert 3x - \dfrac{21}{2} \right\rvert + \left\lvert x - \dfrac{7}{2} \right\rvert \\
&\ge \lvert 2x + 2 + 11 - x \rvert + \left\lvert 20 - 4x + 3x - \dfrac{21}{2} \right\rvert + \left\lvert x - \dfrac{7}{2} \right\rvert \\
&= \lvert x + 13 \rvert + \left\lvert \dfrac{19}{2} - x \right\rvert + \left\lvert x - \dfrac{7}{2} \right\rvert \\
&\ge \left\lvert x + 13 + \dfrac{19}{2} - x \right\rvert + 0 = \dfrac{45}{2}.
\end{aligned}$$

Dấu "=" xảy ra khi $$x = \dfrac{7}{2}$$.

Vậy $$\min M = \dfrac{45}{4}$$ khi $$x = \dfrac{7}{2}$$.

**3.** Vì $$x^2 + y^2 - 4x - 4y + 8 = (x - 2)^2 + (y - 2)^2$$ và $$x^2 - 8x + 17 = (x - 4)^2 + 1$$ nên ta gọi $$A(0, 0)$$, $$B(2, y)$$, $$C(x, 2)$$ và $$D(4, 3)$$. Khi đó $$M = AB + BC + CD \ge AD$$. Dấu bằng xảy ra khi $$B$$ thuộc đoạn $$AC$$ và $$C$$ thuộc đoạn $$AD$$.

Vậy

$$\min M = \sqrt{(4 - 0)^2 + (3 - 0)^2} = 5 \Leftrightarrow \begin{cases} x = \dfrac{8}{3} \\ y = \dfrac{3}{2}. \end{cases}$$

**4.** Từ $$0 = f(f(0)) = f(b) = ab + b = (a + 1)b$$, ta có $$a = -1$$ hoặc $$b = 0$$.

Nếu $$b = 0$$ thì $$f(x) = ax$$, ta có $$9 = f(f(f(4))) = f(f(4a)) = f(4a^2) = 4a^3$$ (loại).

Do đó $$a = -1$$. Khi đó $$f(x) = -x + b$$, ta có $$f(f(x)) = -(-x + b) + b = x$$.

Suy ra $$f(f(f(f(x)))) = f(f(x)) = x$$ với mọi $$x$$.

Vậy

$$f(f(f(f(1)))) + f(f(f(f(2)))) + f(f(f(f(3)))) + \dots + f(f(f(f(2014)))) = 1 + 2 + 3 + \dots + 2014 = \dfrac{2014 \times 2015}{2} = 2029105.$$

**5.**

<figure class="ttt-figure"><img src="/public/ttt/151/figures/p08-fig1.svg" alt="Đường tròn tâm O với các dây cung song song độ dài 24, AB và 32"><figcaption>Hình vẽ minh họa Bài 5: đường tròn tâm \(O\) với hai dây cung song song dài \(24\) và \(32\) cách \(O\) các khoảng \(x, y\).</figcaption></figure>

Gọi $$r$$ là bán kính đường tròn, gọi $$x$$ và $$y$$ là khoảng cách từ tâm $$O$$ của đường tròn đến các dây cung. Vì đoạn thẳng nối từ tâm đường tròn đến các dây cung vuông góc với dây cung đó nên áp dụng định lí Pytago ta có

$$\left(\dfrac{24}{2}\right)^2 + x^2 = r^2 \Rightarrow 12^2 + x^2 = r^2.$$

Tương tự ta có $$16^2 + y^2 = r^2$$.

Do đó $$16^2 + y^2 = 12^2 + x^2$$.

Suy ra $$(x - y)(x + y) = x^2 - y^2 = 112$$. Ta chia làm hai trường hợp sau:

- Nếu hai dây cung đã cho thuộc cùng một phía so với điểm $$O$$ thì $$x - y = 14$$, khi đó $$x + y = 8$$, suy ra $$y = -3$$ (loại).
- Nếu hai dây cung đã cho không thuộc cùng một phía so với điểm $$O$$ thì $$x + y = 14$$, khi đó $$x - y = 8$$, suy ra $$x = 11$$ và $$y = 3$$.

Suy ra $$r = \sqrt{265}$$. Gọi dây cung cần tìm độ dài là $$AB$$. Khoảng cách từ tâm $$O$$ đến dây cung $$AB$$ là

$$OH = 11 - \dfrac{14}{2} = 4.$$

Vậy

$$AB = 2 \times \sqrt{\sqrt{265}^2 - 4^2} = 2\sqrt{249}.$$

*(Kì sau đăng tiếp)*
