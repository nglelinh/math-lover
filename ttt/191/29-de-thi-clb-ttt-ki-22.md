---
layout: ttt_article
title: "Đề thi Câu lạc bộ TTT Kì 22 & Kết quả Kì 20 (TTT2 số 188+189)"
slug: "29-de-thi-clb-ttt-ki-22"
section: "Câu lạc bộ Toán Tuổi thơ"
author: "Nguyễn Đức Tấn, Đỗ Đức Thành (dịch)"
issue: 191
month: 1
year: 2019
magazine_pages: "29, 15"
lang: vi
permalink: /ttt/191/29-de-thi-clb-ttt-ki-22/
---

## Đề thi Câu lạc bộ TTT — Kì 22

*NGUYỄN ĐỨC TẤN · ĐỖ ĐỨC THÀNH (dịch)*

**CLB1.** Given three numbers $$a, b, c$$ satisfying $$a + b + c = \dfrac{1}{abc}$$. Find the value of the following expression

$$
M = \dfrac{(1 + a^2b^2)(1 + b^2c^2)}{b^2(c + a)^2(1 + c^2a^2)}.
$$

**CLB2.** Prove that

$$
\dfrac{1}{5} + \dfrac{1}{13} + \dfrac{1}{25} + \dots + \dfrac{1}{2018^2 + 2019^2} < \dfrac{9}{20}.
$$

**CLB3.** Find $$x$$ when

$$
\dfrac{1}{x + 5} + \dfrac{1}{(x + 4)(x + 5)} + \dfrac{1}{(x + 3)(x + 4)} + \dfrac{1}{(x + 3)(3x + 8)} = \dfrac{3}{2}.
$$

**CLB4.** Find four numbers such that each one of them is exactly equal to the square of the sum of the other numbers.

**CLB5.** Quadrilateral $$ABCD$$ with $$\angle A = 140^\circ;\; \angle B = 100^\circ$$, $$AB = BC = DA$$. What is the measure of $$\angle ACD$$?

## Kết quả Kì 20 (TTT2 số 188+189)

**CLB1.** Vì $$a + b + c = \dfrac{1}{abc}$$ nên $$abc(a + b + c) = 1$$.

$$\Rightarrow 1 + b^2c^2 = abc(a + b + c) + b^2c^2 = bc(a + b)(a + c)$$.

$$1 + a^2c^2 = ac(b + a)(b + c);\quad 1 + a^2b^2 = ab(c + a)(c + b)$$.

Vậy

$$
\dfrac{(1 + b^2c^2)(1 + a^2c^2)}{c^2 + a^2b^2c^2} = \dfrac{(1 + b^2c^2)(1 + a^2c^2)}{c^2(1 + a^2b^2)} = (a + b)^2
$$

là số chính phương (do $$a + b$$ là số nguyên).

**CLB2.** Đặt $$P(x) = ax(x - 1) + bx + c$$.

Khi đó $$20 = P(0) = c \Rightarrow c = 20$$.

$$11 = P(1) = b + c = b + 20 \Rightarrow b = -9$$.

$$2017 = P(2) = 2a + 2b + c = 2a + 2 \Rightarrow a = \dfrac{2015}{2}$$.

Vậy

$$
P(x) = \dfrac{2015}{2}x(x - 1) - 9x + 20 = \dfrac{2015}{2}x^2 - \dfrac{2033}{2}x + 20.
$$

**CLB3.**

- Nếu $$n = 0$$ thì $$n^2 - 2n + 15 = 15$$, $$7^n = 1$$. Có $$15 \vdots 1 \Rightarrow n = 0$$ (nhận).
- Nếu $$n = 1$$ thì $$n^2 - 2n + 15 = 14$$, $$7^n = 7$$. Có $$14 \vdots 7 \Rightarrow n = 1$$ (nhận).
- Nếu $$n \in \mathbb{N},\; n \ge 2 \Rightarrow 7^n \vdots 49 \Rightarrow n^2 - 2n + 15 = [(n - 1)^2 + 14] \vdots 49 \Rightarrow [(n - 1)^2 + 14] \vdots 7$$.

$$(n - 1)^2 \vdots 7 \Rightarrow (n - 1) \vdots 7 \Rightarrow (n - 1)^2 \vdots 49 \Rightarrow [(n - 1)^2 + 14]$$ không chia hết cho $$49$$ (mâu thuẫn).

Vậy $$n = 0;\; n = 1$$.

**CLB4.** Vì mỗi số trên đường tròn bằng giá trị tuyệt đối của hiệu hai số đứng liền trước nó theo chiều quay của kim đồng hồ nên tất cả $$24$$ số đều không âm. Gọi $$a$$ là số lớn nhất trong $$24$$ số đó. Kí hiệu $$24$$ số ngược chiều kim đồng hồ bắt đầu từ số $$a$$ là $$t_1, t_2, t_3, \dots, t_{24}$$.

Khi đó $$a = t_1 = \lvert t_2 - t_3 \rvert$$, mà $$0 \le t_2, t_3 \le a$$ nên hoặc $$t_2 = a, t_3 = 0$$ hoặc $$t_2 = 0, t_3 = a$$.

- Nếu $$t_1 = t_2 = a$$ thì $$t_3 = 0,\; t_4 = t_5 = a,\; t_6 = 0,\; t_7 = t_8 = a, \dots$$
- Nếu $$t_1 = a,\; t_2 = 0$$ thì $$t_3 = t_4 = a,\; t_5 = 0,\; t_6 = t_7 = a, \dots$$

Như vậy, cả hai trường hợp, $$24$$ số trên đường tròn sẽ lặp lại theo chu kì $$a, a, 0$$ hoặc $$a, 0, a$$. Do đó ta có $$32 = 16a + 8 \cdot 0 \Leftrightarrow a = 2$$.

Vậy trên đường tròn có $$16$$ số $$2$$ và $$8$$ số $$0$$ được sắp xếp theo thứ tự các số lặp lại theo chu kì $$2, 2, 0$$ hoặc $$2, 0, 2$$.

**CLB5.**

<figure class="ttt-figure"><img src="/public/ttt/191/figures/p29-fig1.svg" alt="Tam giác ABC vuông tại A với đường cao AH vuông góc BC"><figcaption>Hình minh họa CLB5: tam giác vuông \(ABC\) tại \(A\) với đường cao \(AH\).</figcaption></figure>

*(Xem tiếp trang 15)*

## Kết quả Kì 20 (TTT2 số 188+189) *(Tiếp theo trang 29)*

a) Có $$AH \cdot BC = 2S_{ABC} = AB \cdot AC$$.

Mà $$\triangle ABC$$ vuông tại $$A$$ nên $$AB^2 + AC^2 = BC^2$$.

$$
\Rightarrow \frac{1}{AB^2} + \frac{1}{AC^2} = \frac{AB^2 + AC^2}{AB^2 \cdot AC^2} = \frac{BC^2}{AH^2 \cdot BC^2} = \frac{1}{AH^2}.
$$

b) Có $$AH \perp BC \Rightarrow AB > AH, AC > AH$$. Do đó

$$
\frac{1}{AB^5} + \frac{1}{AC^5} = \frac{1}{AB^3} \cdot \frac{1}{AB^2} + \frac{1}{AC^3} \cdot \frac{1}{AC^2} < \frac{1}{AH^3} \cdot \frac{1}{AB^2} + \frac{1}{AH^3} \cdot \frac{1}{AC^2} = \frac{1}{AH^3}\left(\frac{1}{AB^2} + \frac{1}{AC^2}\right) = \frac{1}{AH^5}.
$$

**Nhận xét.** Hai bạn được thưởng kì này là: *Ngô Thị An Bình*, 7E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Dương Hồng Sơn*, 8C1, THCS Archimedes Academy, **Hà Nội**.

<p class="ttt-author">THIỀU QUANG TÙNG</p>
