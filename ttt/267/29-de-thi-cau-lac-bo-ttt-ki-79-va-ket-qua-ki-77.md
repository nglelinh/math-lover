---
layout: ttt_article
title: "Đề thi Câu lạc bộ TTT Kì 79 và Kết quả Kì 77"
issue: "267"
section: "Câu lạc bộ Toán Tuổi thơ"
author: "Nguyễn Đức Tấn, Đỗ Đức Thành (dịch), Nguyễn Quang Tuấn"
pages: "29"
order: 290
permalink: /ttt/267/29-de-thi-cau-lac-bo-ttt-ki-79-va-ket-qua-ki-77/
---

## Đề thi Câu lạc bộ TTT — Kì 79

*NGUYỄN ĐỨC TẤN*

**CLB1.** Given two numbers $$a$$ and $$b$$ such that $$a^2 + b^2 = 1$$ and $$a^4 + b^4 = \dfrac{1}{2}$$. Calculate the value of the following expression $$M = a^{10} + b^{10}$$.

**CLB2.** Given non-negative numbers $$a, b, c$$ and $$d$$ that can change in values such that $$a + b + c + d \le 4$$, find the maximum value of the expression $$P = 2a + 3b^2 + 4c^3 + 5d^4$$.

**CLB3.** Given positive number $$x$$ such that $$x + \dfrac{1}{x}$$ is an integer, $$x^3 + \dfrac{1}{x^3}$$ is a prime number. Show that $$x^{2025} + \dfrac{1}{x^{2025}}$$ is also a prime number.

**CLB4.** Given positive integers $$x$$ and $$y$$ such that $$\dfrac{x^2 + y^2 - x}{xy}$$ is an integer. Show that $$x$$ is a square number.

**CLB5.** Given trapezoid $$ABCD$$ ($$AB \parallel CD$$). Point $$M$$ is inside $$ABCD$$. Draw parallelograms $$AMDE, BMCF$$. Show that the length of segment $$EF$$ does not depend on the location of point $$M$$.

*ĐỖ ĐỨC THÀNH (dịch)*

## Kết quả Kì 77 *(TTT2 số 264+265)*

**CLB1.** Ta có

$$
\begin{aligned}
M &= \frac{(a^2 - c^2) + (c^2 - b^2)}{(c + a)(c + b)} + \frac{(b^2 - a^2) + (a^2 - c^2)}{(a + b)(a + c)} + \frac{(c^2 - b^2) + (b^2 - a^2)}{(b + c)(b + a)} \\
&= \frac{a - c}{c + b} + \frac{c - b}{c + a} + \frac{b - a}{a + c} + \frac{a - c}{a + b} + \frac{c - b}{b + a} + \frac{b - a}{b + c} \\
&= 2\left(\frac{a}{a + b} + \frac{b}{b + c} + \frac{c}{c + a}\right) - 3 = 2 \cdot 2025 - 3 = 4047.
\end{aligned}
$$

**CLB2.** Từ $$2^x - 2^y = 1984$$ ta có $$x > y$$ nên $$x - y \in \mathbb{N}^*$$. Khi đó $$2^y(2^{x - y} - 1) = 2^6 \cdot 31$$.

Do $$2^{x - y} - 1$$ là số lẻ nên $$2^y = 2^6,\; 2^{x - y} - 1 = 31$$, suy ra $$x = 11,\; y = 6$$.

**CLB3.** Ta có

$$
\begin{aligned}
P &= \frac{1}{(a^2 + b^2) + (b^2 + 1) + 2} + \frac{1}{(b^2 + c^2) + (c^2 + 1) + 2} + \frac{1}{(c^2 + a^2) + (a^2 + 1) + 2} \\
&\le \frac{1}{2}\left(\frac{1}{ab + b + 1} + \frac{1}{bc + c + 1} + \frac{1}{ca + a + 1}\right) = \frac{1}{2}.
\end{aligned}
$$

Vậy giá trị lớn nhất của $$P$$ là $$\dfrac{1}{2}$$, đạt được tại $$a = b = c = 1$$.

**CLB4.** Giả sử $$x \ge y \ge z \ge t$$, khi đó $$\lvert x - y \rvert + \lvert y - z \rvert + \lvert z - t \rvert + \lvert t - x \rvert = 2(x - t)$$ là số chẵn. Do đó không tồn tại các số nguyên $$x, y, z, t$$ để $$\lvert x - y \rvert + \lvert y - z \rvert + \lvert z - t \rvert + \lvert t - x \rvert = 2025$$.

**CLB5.**

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/29-de-thi-cau-lac-bo-ttt-ki-79-va-ket-qua-ki-77-fig1.svg" alt="Hình vẽ minh họa CLB5 Kì 77" />
  <figcaption>Hình vẽ CLB5: Các điểm \(A, B, C, D\) cùng các đường vuông góc \(BE, CF, AH\) và giao điểm \(K\).</figcaption>
</figure>

Vẽ $$AH$$ vuông góc với $$CD$$ tại $$H$$. Gọi $$K$$ là giao điểm của $$AH$$ và $$CF$$ thì $$K$$ là trực tâm của tam giác $$ACD$$ nên $$DK \perp AC$$, dẫn đến $$DK \parallel AB$$. Kết hợp với $$AK \parallel BD$$ thì tứ giác $$ABDK$$ là hình bình hành, suy ra $$AB = DK$$.

Từ đó $$\triangle AEB = \triangle DFK$$ (cạnh huyền - góc nhọn), suy ra $$AE = DF$$, dẫn đến $$AF = DE$$.

**Nhận xét.** Các bạn sau có lời giải tốt, được thưởng kì này: *Nguyễn Thế Minh, Vũ Cường Thịnh*, 7A1, THCS Nguyễn Đăng Đạo, TP. Bắc Ninh; *Lê Nguyễn Ngọc Diệp*, 8A1, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**.

*NGUYỄN QUANG TUẤN*
