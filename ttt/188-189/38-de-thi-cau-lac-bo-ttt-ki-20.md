---
layout: ttt_article
title: "Đề thi Câu lạc bộ TTT — Kì 20 và Kết quả Kì 18 (TTT2 số 185+186)"
issue: "188-189"
section: "Câu lạc bộ Toán Tuổi thơ"
author: "Nguyễn Đức Tấn; Dương Thu Trang (dịch); Thiều Quang Tùng"
pages: "38"
order: 380
---

## Đề thi Câu lạc bộ TTT — Kì 20

*NGUYỄN ĐỨC TẤN — DƯƠNG THU TRANG (dịch)*

**CLB1.** Let $$a, b, c$$ be non-zero real numbers such that $$a + b + c = \dfrac{1}{abc}$$ and $$a + b$$ is integer. Prove that $$\dfrac{(1 + b^2 c^2)(1 + a^2 c^2)}{c^2 + a^2 b^2 c^2}$$ is a square number.

**CLB2.** Find the quadratic polynomial such $$P(x)$$ such that $$P(0) = 20$$, $$P(1) = 11$$, $$P(2) = 2017$$.

**CLB3.** Find all whole number $$n$$ such that $$n^2 - 2n + 15$$ is divisible by $$7^n$$.

**CLB4.** There are 24 numbers in a circle, each number is equal the absolute value of the difference between 2 preceding numbers with clockwise direction. The total sum is 32. Find these numbers.

**CLB5.** Let $$ABC$$ be a right-angled triangle at $$A$$ with altitude $$AH$$. Prove that

a) $$\dfrac{1}{AB^2} + \dfrac{1}{AC^2} = \dfrac{1}{AH^2}$$; &emsp; b) $$\dfrac{1}{AB^5} + \dfrac{1}{AC^5} < \dfrac{1}{AH^5}$$.

## Đọc lại cho đúng

Trong lời giải bài CLB1 số 187, TTT đã có lời giải chưa chính xác, mong bạn đọc thông cảm. Sau đây là lời giải đúng.

Xét $$a = -p, b = -1, c = 1$$ với $$p$$ là số nguyên tố, là bộ ba số nguyên thỏa mãn đề bài.

Khi đó $$a + b = -(p + 1)$$ không đạt giá trị nhỏ nhất vì không có số nguyên tố lớn nhất.

## Kết quả Kì 18 (TTT2 số 185+186)

**CLB1.** Từ $$a + b + c = 0 \Rightarrow a + b = -c$$

$$\Rightarrow (a + b)^3 = (-c)^3 \Rightarrow a^3 + b^3 + 3ab(a + b) = -c^3$$.

$$\Rightarrow 3abc = a^3 + b^3 + c^3 = 0 \Rightarrow abc = 0$$.

**CLB2.** Ta có

$$
\lvert x \rvert + x = \begin{cases} 2x, & \text{với } x \ge 0 \\ 0, & \text{với } x < 0 \end{cases} \Rightarrow \lvert x \rvert + x \mathrel{\vdots} 2, \; \forall x \in \mathbb{Z}.
$$

Áp dụng ta có

$$
\lvert a - b \rvert + \lvert b - c \rvert + \lvert c - d \rvert + \lvert d - a \rvert = (\lvert a - b \rvert + a - b) + (\lvert b - c \rvert + b - c) + (\lvert c - d \rvert + c - d) + (\lvert d - a \rvert + d - a)
$$

chia hết cho 2 với mọi số nguyên $$a, b, c, d$$.

Do đó $$a^{2018} + 2019 = \lvert a - b \rvert + \lvert b - c \rvert + \lvert c - d \rvert + \lvert d - a \rvert$$ chia hết cho 2. Từ đó $$a^{2018}$$ chia 2 dư 1

$$\Rightarrow a$$ chia 2 dư 1, do đó $$a$$ lẻ $$\Rightarrow a^2$$ chia 8 dư 1

$$\Rightarrow a^6 - 1$$ chia hết cho 8 và $$a^6 + 1$$ chia hết cho 2.

Vậy $$a^{12} = a^{12} - 1 + 1 = (a^6 - 1)(a^6 + 1) + 1$$ chia 16 dư 1.

**CLB3.** Gọi tuổi của con hiện nay là $$x$$ ($$x \in \mathbb{N}^*, x < 49$$), khi đó tuổi của cha là $$49 - x$$.

Sau 3 năm nữa, tuổi con bằng $$37,5\%$$ tuổi cha nên

$$
x + 3 = 0,375(49 - x + 3) \Leftrightarrow x = 12 \text{ (thỏa mãn)}.
$$

Do đó hiện nay con 12 tuổi, cha 37 tuổi.

Giả sử trước đây $$y$$ năm tuổi cha bằng 3,5 lần tuổi con ($$y \in \mathbb{N}^*, y < 12$$).

Ta có phương trình

$$
37 - y = 3,5(12 - y) \Leftrightarrow y = 2 \text{ (thỏa mãn)}.
$$

Vậy cách đây 2 năm tuổi của cha bằng 3,5 lần tuổi con.

**CLB4.** *(Hình 1).* Ta có

$$AE = AD - DE = 12 - 7 = 5$$ (cm).

Tam giác $$ABE$$ vuông tại $$A$$ nên ta có

$$BE^2 = AB^2 + AE^2 = 169 \Rightarrow BE = 13$$ (cm).

Ta có $$ABCD$$ là hình vuông nên $$BD$$ là đường trung trực của đoạn thẳng $$AC$$.

Do đó $$BM = DM$$

$$\Rightarrow MD + ME = MB + ME \ge BE = 13$$ (cm).

Vậy $$MD + ME$$ nhỏ nhất khi $$B, M, E$$ thẳng hàng.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/38-de-thi-cau-lac-bo-ttt-ki-20-fig1.svg" alt="Hình 1 lời giải CLB4">
  <figcaption>Hình 1</figcaption>
</figure>

**CLB5.** *(Hình 2).*

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/38-de-thi-cau-lac-bo-ttt-ki-20-fig2.svg" alt="Hình 2 lời giải CLB5">
  <figcaption>Hình 2</figcaption>
</figure>

Vì $$EF$$ là đường trung trực của đoạn thẳng $$BD$$ nên ta có

$$DE = BE = AB - AE$$, $$DF = BF$$, $$\widehat{EDF} = \widehat{EBF} = 60^\circ$$.

Ta có $$\widehat{ADF} = \widehat{BCA} + \widehat{DFC}$$ (góc ngoài tam giác $$DFC$$) $$\Rightarrow 60^\circ + \widehat{ADE} = 60^\circ + \widehat{DFC} \Rightarrow \widehat{DFC} = \widehat{ADE}$$.

Từ đó $$\triangle ADE \sim \triangle CFD$$ (g.g) $$\Rightarrow \dfrac{AD}{CF} = \dfrac{DE}{FD} = \dfrac{AE}{CD}$$.

Không mất tổng quát, giả sử $$AB = BC = CA = 3$$.

Do đó

$$
\frac{2}{CF} = \frac{3 - AE}{BF} = \frac{AE}{1} = \frac{2 + 3 - AE + AE}{CF + BF + 1} = \frac{5}{4}.
$$

$$
\Rightarrow AE = \frac{5}{4} \Rightarrow CF = \frac{8}{5} \Rightarrow \frac{S_{ADE}}{S_{CFD}} = \left(\frac{AD}{CF}\right)^2 = \frac{25}{16}.
$$

**Nhận xét.** Không có bạn nào giải đúng kì này.

**THIỀU QUANG TÙNG**
