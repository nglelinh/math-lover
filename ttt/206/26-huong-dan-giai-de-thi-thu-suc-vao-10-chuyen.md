---
layout: ttt_article
title: "Hướng dẫn giải đề thi Thử sức trước kì thi vào 10 THPT chuyên (Năm học 2020 - 2021)"
issue: "206"
order: 260
pages: "26–27"
section: "Thử sức trước kì thi vào 10 THPT chuyên"
author: "TTT"
---

*Năm học 2020 – 2021 — Môn thi: Toán*  
*(Đề đăng trên TTT2 số 204+205)*

**Bài 1.**

1) Ta có

$$\begin{aligned}
abc &= \left(x + \frac{1}{x}\right)\left(y + \frac{1}{y}\right)\left(xy + \frac{1}{xy}\right) \\
&= \left(xy + \frac{1}{xy} + \frac{x}{y} + \frac{y}{x}\right)\left(xy + \frac{1}{xy}\right) \\
&= (xy)^2 + \frac{1}{(xy)^2} + x^2 + \frac{1}{x^2} + y^2 + \frac{1}{y^2} + 2 \\
&= \left(x^2 + \frac{1}{x^2} + 2\right) + \left(y^2 + \frac{1}{y^2} + 2\right) + \left((xy)^2 + \frac{1}{(xy)^2} + 2\right) - 4 \\
&= \left(x + \frac{1}{x}\right)^2 + \left(y + \frac{1}{y}\right)^2 + \left(xy + \frac{1}{xy}\right)^2 - 4 \\
&= a^2 + b^2 + c^2 - 4.
\end{aligned}$$

Do đó $$M = a^2 + b^2 + c^2 - abc = 4$$.

2) $$(2x + y)^3 + 2019y^3 = x^3 y^3 \Leftrightarrow (2x + y)^3 = y^3(x^3 - 2019)$$.

- Nếu $$2x + y = 0$$ thì $$y = 0$$ hoặc $$x^3 - 2019 = 0$$ (không tồn tại $$x$$ nguyên) nên $$y = 0 \Rightarrow x = 0$$.
- Nếu $$2x + y \ne 0$$ mà $$(2x + y)^3 = y^3(x^3 - 2019)$$. Suy ra $$x^3 - 2019$$ phải là lập phương của một số nguyên.

Đặt $$x^3 - 2019 = z^3 \Leftrightarrow (x - z)^3 + 3xz(x - z) = 2019$$.

Ta có $$3xz(x - z) \;\vdots\; 3$$, $$2019 \;\vdots\; 3$$ nên $$(x - z)^3 \;\vdots\; 3$$. Suy ra $$(x - z) \;\vdots\; 3$$.

Do đó $$[(x - z)^3 + 3xz(x - z)] \;\vdots\; 9$$ mà $$2019$$ không chia hết cho $$9$$ nên không tồn tại số nguyên $$x, y$$ thỏa mãn $$2x + y \ne 0$$.

Vậy phương trình có nghiệm nguyên $$(x; y) = (0; 0)$$.

**Bài 2.**

1) Ta có

$$\begin{cases} (x - 2y)(y^2 - 4y) = -2 \\ x - y^2 + 2y = -3 \end{cases} \Leftrightarrow \begin{cases} (y^2 - 4y)(2y - x) = 2 \\ (y^2 - 4y) + (2y - x) = 3. \end{cases}$$

Đặt $$\begin{cases} u = y^2 - 4y \\ v = 2y - x. \end{cases}$$

Ta có $$\begin{cases} uv = 2 \\ u + v = 3 \end{cases} \Rightarrow \begin{cases} u = 1 \\ v = 2 \end{cases}$$ hoặc $$\begin{cases} u = 2 \\ v = 1. \end{cases}$$

- Với $$\begin{cases} u = 1 \\ v = 2 \end{cases} \Rightarrow \begin{cases} y^2 - 4y = 1 \\ 2y - x = 2 \end{cases} \Leftrightarrow \begin{cases} x = 2 + 2\sqrt{5} \\ y = 2 + \sqrt{5} \end{cases}$$ hoặc $$\begin{cases} x = 2 - 2\sqrt{5} \\ y = 2 - \sqrt{5}. \end{cases}$$
- Với $$\begin{cases} u = 2 \\ v = 1 \end{cases} \Rightarrow \begin{cases} y^2 - 4y = 2 \\ 2y - x = 1 \end{cases} \Leftrightarrow \begin{cases} x = 3 + 2\sqrt{6} \\ y = 2 + \sqrt{6} \end{cases}$$ hoặc $$\begin{cases} x = 3 - 2\sqrt{6} \\ y = 2 - \sqrt{6}. \end{cases}$$

2) $$\Delta = (2m + 4)^2 + 17 > 0$$. Theo định lí Vi-ét ta có

$$\begin{cases} x_1 + x_2 = -2m + 1 \\ x_1 x_2 = -5m - 8 \end{cases} \Rightarrow 5x_1 + 5x_2 - 2x_1 x_2 = 21 \quad (1).$$

Theo giả thiết $$x_1 - x_2 = x_1^2 \Leftrightarrow x_2 = x_1 - x_1^2 \quad (2)$$.

Từ $$(1)$$ và $$(2)$$ ta có

$$2x_1^3 - 7x_1^2 + 10x_1 - 21 = 0 \Leftrightarrow x_1 = 3 \Rightarrow x_2 = x_1 - x_1^2 = -6.$$

**Bài 3.**

1) Ta có

$$\begin{aligned}
\sqrt{1 - \frac{1}{ab}} &= \sqrt{\frac{a^3 b^3(ab - 1)}{a^4 b^4}} = \sqrt{\frac{a^4 b^4 - a^3 b^3}{a^4 b^4}} \\
&= \sqrt{\frac{\left(\frac{a^3 + b^3}{2}\right)^2 - a^3 b^3}{a^4 b^4}} = \sqrt{\frac{a^6 + b^6 - 2a^3 b^3}{4a^4 b^4}} \\
&= \sqrt{\frac{(a^3 - b^3)^2}{4a^4 b^4}} = \frac{\lvert a^3 - b^3 \rvert}{2a^2 b^2}
\end{aligned}$$

là một số hữu tỉ.

2)

<figure class="ttt-figure">
  <img src="/public/ttt/206/figures/huong-dan-giai-de-thi-thu-suc-vao-10-chuyen-fig1.svg" alt="Hình vẽ bài 3 ý 2">
  <figcaption>Hình vẽ bài 3.2.</figcaption>
</figure>

Trên tia đối của tia $$CA$$ lấy điểm $$E$$ sao cho $$CE = AB$$.

Xét $$\triangle CDE$$ và $$\triangle BDA$$ có $$EC = AB$$, $$\widehat{ECD} = \widehat{ABD}$$ (vì tứ giác $$ABDC$$ nội tiếp), $$CD = BD$$ (vì $$AD$$ là phân giác của $$\widehat{BAC}$$).

Suy ra $$\triangle CDE = \triangle BDA$$ (c.g.c) nên $$DE = DA$$.

Tam giác $$ADE$$ có $$AE < AD + DE \Leftrightarrow AB + AC < AD + AD = 2AD$$.

**Bài 4.**

<figure class="ttt-figure">
  <img src="/public/ttt/206/figures/huong-dan-giai-de-thi-thu-suc-vao-10-chuyen-fig2.svg" alt="Hình vẽ bài 4 đường tròn tâm O và cát tuyến AMN">
  <figcaption>Hình vẽ bài 4.</figcaption>
</figure>

Gọi $$H$$ là giao điểm của $$OA$$ và $$BC$$, khi đó $$H$$ cố định.

Ta có $$AM \cdot AN = AH \cdot AO = AB^2$$.

Suy ra $$\triangle AMH \sim \triangle AON$$ (c.g.c) nên $$\widehat{AHM} = \widehat{ANO}$$.

Từ đó ta có tứ giác $$MNOH$$ nội tiếp.

Do $$I$$ là tâm của đường tròn ngoại tiếp tam giác $$OMN$$ nên $$IH = IO$$. Vậy $$I$$ nằm trên đường thẳng cố định là đường trung trực của đoạn thẳng $$HO$$.

Ta lại có $$\widehat{AHM} = \widehat{ANO} = \widehat{OMN} = \widehat{OHN}$$.

Suy ra $$\widehat{BHM} = \widehat{BHN}$$ dẫn đến $$BC$$ là phân giác của góc $$MHN$$.

$$\widehat{EMN} = \frac{1}{2}\widehat{EON} = \frac{1}{2}\widehat{HMN}$$ dẫn đến $$ME$$ là phân giác của góc $$HMN$$.

Tương tự $$ND$$ là phân giác của góc $$HNM$$.

Từ đó suy ra $$BC, DN, ME$$ là ba đường phân giác của tam giác $$HMN$$ nên chúng đồng quy.

**Bài 5.**

1) Ta có

$$ab \le \frac{a^2 + b^2}{2} \le \frac{a^2 + b^2 + c^2}{2} = 1 \Rightarrow ab - 1 \le 0.$$

Do đó

$$\begin{aligned}
M^2 &= [(a + b) \cdot 1 + c(1 - ab)]^2 \\
&\le [(a + b)^2 + c^2][1^2 + (1 - ab)^2] \\
&= (2 + 2ab)(a^2 b^2 - 2ab + 2) = 2a^3 b^3 - 2a^2 b^2 + 4 \\
&= 2a^2 b^2(ab - 1) + 4 \le 4 \Rightarrow -2 \le M \le 2.
\end{aligned}$$

Vậy giá trị nhỏ nhất của $$M$$ là $$-2$$ chẳng hạn khi $$(a; b; c) = (-1; -1; 0)$$, giá trị lớn nhất của $$M$$ là $$2$$ chẳng hạn khi $$(a; b; c) = (1; 1; 0)$$.

2) Kẻ các đường kính của đường tròn song song với cạnh $$AB$$ của hình vuông $$ABCD$$. Chiếu các đường kính này trên cạnh $$AB$$.

<figure class="ttt-figure">
  <img src="/public/ttt/206/figures/huong-dan-giai-de-thi-thu-suc-vao-10-chuyen-fig3.svg" alt="Hình vẽ bài 5 ý 2 chiếu đường kính lên cạnh AB">
  <figcaption>Hình vẽ bài 5.2.</figcaption>
</figure>

Tổng độ dài các đường kính bằng

$$2019 \times \frac{1}{2} = 1009,5.$$

Do đó tổng độ dài các hình chiếu cũng bằng $$1009,5$$.

Mặt khác $$AB = 1$$ nên tồn tại một điểm, chẳng hạn điểm $$T$$ thuộc cạnh $$AB$$ và thuộc ít nhất $$1010$$ hình chiếu.

Đường vuông góc với $$AB$$ tại $$T$$ giao với ít nhất $$1010$$ đường tròn.
