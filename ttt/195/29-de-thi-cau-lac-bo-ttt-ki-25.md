---
layout: ttt_article
title: "Đề thi Câu lạc bộ TTT — Kì 25 & Kết quả Kì 23 (TTT2 số 192+193)"
issue: "195"
order: 290
pages: "29"
section: "Câu lạc bộ Toán Tuổi thơ"
author: "Nguyễn Đức Tấn, Đỗ Đức Thành (dịch), Thiều Quang Tùng"
---

## Đề thi Câu lạc bộ TTT — Kì 25

*Nguyễn Đức Tấn — Đỗ Đức Thành (dịch)*

**CLB1.** Given $$2$$ non-zero rational numbers $$a, b$$ satisfying: $$a^2 + b^2 = ab(a + b + 1)$$.

Prove that: $$\dfrac{1}{a^3} + \dfrac{1}{b^3}$$ is square of rational number.

**CLB2.** Given natural numbers $$x, y$$ satisfying: $$2019x^2 + x = 2020y^2 + y$$. Prove that $$2019(x + y) + 1$$ is a square number.

**CLB3.** Given real numbers $$a, b$$ satisfying: $$a + b \ge 2$$. Prove that $$a^4 + b^4 \ge a^2 + b^2$$.

**CLB4.** Find the minimum value of the following expression:

$$
M = \lvert x - 1 \rvert + 2\lvert x - 2 \rvert + 3\lvert x - 3 \rvert + 4\lvert x - 4 \rvert + 5\lvert x - 5 \rvert.
$$

**CLB5.** Given a parallelogram $$ABCD$$. The line passing through point $$C$$, perpendicular to $$CD$$ intersects the line passing through point $$A$$, perpendicular to $$BD$$ at $$E$$. The line passing through point $$B$$, perpendicular to $$AB$$ intersects the perpendicular bisector of $$AC$$ at $$F$$. Let $$K$$ be the intersection of $$EF$$ and $$BC$$. Prove that $$KE = 2KF$$.

## Kết quả Kì 23 (TTT2 số 192+193)

**CLB1.** Vì $$q$$ là số nguyên tố lớn hơn $$3$$ nên $$q$$ có dạng $$3k + 1$$ hoặc $$3k + 2$$ ($$k \in \mathbb{N}^*$$).

- Nếu $$q = 3k + 2$$ thì $$p = 3k + 12 = 3(k + 4) \mathrel{\vdots} 3$$, mà $$p > 3$$ nên $$p$$ là hợp số (loại).
- Nếu $$q = 3k + 1$$ thì $$p = 3k + 11$$. Do $$p$$ nguyên tố lớn hơn $$3$$ nên $$p$$ lẻ, do đó $$k$$ chẵn.

$$\Rightarrow p + q = 6k + 12 \mathrel{\vdots} 12 \Rightarrow p + q = 12m$$ ($$m \in \mathbb{N}^*$$).

- Nếu $$m$$ chẵn thì $$p + q \mathrel{\vdots} 24$$ (Ví dụ $$p = 17, q = 7$$ thì $$p - q = 10$$ và $$p + q = 24$$ chia hết cho $$24$$).
- Nếu $$m$$ lẻ thì $$m = 2n + 1 \Rightarrow p + q = 24n + 12$$ chia cho $$24$$ dư $$12$$ (Ví dụ $$p = 47$$ và $$q = 37$$ thì $$p - q = 10$$ và $$p + q = 84$$ chia $$24$$ dư $$12$$).

Vậy $$p + q$$ chia $$24$$ dư $$0$$ hoặc $$12$$.

**CLB2.** Vì $$a$$ và $$b$$ là các số dương nên $$a + b > 0$$.

Mặt khác,

$$
a^3 + b^3 - a^2b - ab^2 = (a + b)(a - b)^2 \ge 0 \Rightarrow a^3 + b^3 \ge a^2b + ab^2
$$

$$
\Rightarrow 4(a^3 + b^3) \ge a^3 + b^3 + 3(a^2b + ab^2) = (a + b)^3 \Rightarrow 0 < a + b \le 1.
$$

Kết hợp với $$a + b \in \mathbb{Z} \Rightarrow a + b = 1$$.

Vậy có

$$
\begin{cases}
a + b = 1 \\
a^3 + b^3 = \dfrac{1}{4}
\end{cases}
\Leftrightarrow
\begin{cases}
a + b = 1 \\
(a + b)^3 - 3ab(a + b) = \dfrac{1}{4}
\end{cases}
\Leftrightarrow
\begin{cases}
a + b = 1 \\
ab = \dfrac{1}{4}
\end{cases}
\Leftrightarrow a = b = \frac{1}{2}.
$$

**CLB3.**

$$
x^4 + 8x + 8 = 0 \Leftrightarrow (x^2 - 2)^2 + 4(x + 1)^2 = 0 \Leftrightarrow \begin{cases} x^2 - 2 = 0 \\ x + 1 = 0 \end{cases} \Leftrightarrow \begin{cases} x^2 - 2 = 0 \\ x = -1 \end{cases} \Rightarrow x \in \varnothing.
$$

Vậy phương trình vô nghiệm.

**CLB4.** Ta có

$$
\begin{aligned}
ab + bc + ca &= \frac{xy^2}{(1 - y)(xy - 1)} + \frac{1}{(xy - 1)(1 - x)} + \frac{x}{(1 - y)(1 - x)} \\
&= \frac{xy^2(1 - x) + (1 - y) + x(xy - 1)}{(1 - x)(1 - y)(xy - 1)} \\
&= \frac{y(xy - 1) - (x^2y^2 - 1) + x(xy - 1)}{(1 - x)(1 - y)(xy - 1)} \\
&= \frac{(xy - 1)(y - xy - 1 + x)}{(1 - x)(1 - y)(xy - 1)} = \frac{(1 - x)(y - 1)}{(1 - x)(1 - y)} = -1.
\end{aligned}
$$

**CLB5.**

<figure class="ttt-figure"><img src="/public/ttt/195/figures/29-de-thi-cau-lac-bo-ttt-ki-25-fig1.svg" alt="Hình vẽ bài CLB5 với AE song song BC và BE song song AD"><figcaption>Hình vẽ bài CLB5 (\(AE \parallel BC\), \(BE \parallel AD\)).</figcaption></figure>

Vì $$AE \parallel BC$$, $$BE \parallel AD$$ nên $$\dfrac{S_{BCE}}{S_{ABE}} = \dfrac{BC}{AE}$$ và $$\dfrac{S_{ADE}}{S_{ABE}} = \dfrac{AD}{BE}$$.

Ta có $$\triangle ADE \sim \triangle BEC$$ (g - g) $$\Rightarrow AD \cdot BC = AE \cdot BE$$. Từ đó

$$
\frac{S_{ADE} + S_{BCE}}{S_{ABE}} = \frac{AD}{BE} + \frac{BC}{AE} \ge 2\sqrt{\frac{AD}{BE} \cdot \frac{BC}{AE}} = 2 \Rightarrow S_{ADE} + S_{BCE} \ge 2S_{ABE}.
$$

**Nhận xét.** Các bạn có lời giải tốt và được thưởng kì này là: *Kim Ngọc Yến Nhi*, 9A3, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Hưng Phát*, 9B, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Ngô Thị An Bình*, 7E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Thu Hiền*, 9A3, THCS Thị trấn Kỳ Sơn, Kỳ Sơn, **Hòa Bình**.

<p class="ttt-author">THIỀU QUANG TÙNG</p>
