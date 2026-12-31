---
layout: ttt_article
title: "Đề thi Câu lạc bộ TTT — Kì 28 & Kết quả Kì 26 (TTT2 số 196)"
issue: "199"
order: 290
pages: "29"
section: "Câu lạc bộ Toán Tuổi Thơ"
author: "Nguyễn Đức Tấn, Thiều Quang Tùng (Dịch tiếng Anh: Đỗ Đức Thành)"
---

## Đề thi Câu lạc bộ TTT — Kì 28

**CLB1.** Given two real numbers $$a$$ and $$b$$ such that $$\dfrac{1}{a} - \dfrac{3}{b} = \dfrac{-14}{a + 3b}$$. Find the value of the expression

$$
M = \dfrac{a^3}{b^3} - \dfrac{b^3}{a^3}.
$$

**CLB2.** Find all the values of a positive integer $$n$$ such that $$2^n - 1$$ and $$2^n + 1$$ are all prime numbers.

**CLB3.** Calculate

$$
A = \left[\dfrac{n}{2}\right] + \left[\dfrac{n + 1}{2}\right].
$$

Where $$[x]$$ denotes the greatest integer not exceeding $$x$$.

**CLB4.** Let $$a, b$$ and $$c$$ be the lengths of the sides of a triangle. Show that

$$
(a + b - c)(b + c - a)(c + a - b) \le abc.
$$

**CLB5.** Given triangle $$ABC$$. Line $$m$$ parallel to $$BC$$ meets $$AB, AC$$ at $$D$$ and $$E$$ respectively. Let $$M$$ be the meeting point of $$BE$$ and $$CD$$ and $$AM$$ meets $$DE$$ at $$N$$. Prove that $$N$$ is the midpoint of $$DE$$.

<p class="ttt-author">NGUYỄN ĐỨC TẤN — ĐỖ ĐỨC THÀNH (dịch)</p>

## Kết quả Kì 26 (TTT2 số 196)

**CLB1.** Đặt $$p^2 + a^2 = b^2 \Rightarrow p^2 = b^2 - a^2 = (b - a)(b + a)$$. Vì $$p$$ là số nguyên tố nên $$b + a = p^2$$ và $$b - a = 1$$.

$$\Rightarrow b = \dfrac{p^2 + 1}{2}$$ và $$a = \dfrac{p^2 - 1}{2} \Rightarrow 2a = p^2 - 1$$.

Từ đó có $$8(p + a + 1) = 8p + 8a + 8 = 8p + 4(p^2 - 1) + 8 = (2p + 2)^2$$ là số chính phương.

**CLB2.** $$A = \dfrac{(2n + 1)(n - 1)}{(3n + 1)(n - 1)} = \dfrac{2n + 1}{3n + 1}$$ (vì $$n \neq 1$$).

Đặt $$d = (2n + 1; 3n + 1)$$.

$$\Rightarrow 1 = [3 \times (2n + 1) - 2 \times (3n + 1)] \ \vdots \ d \Rightarrow d = 1$$.

Mà $$3n + 1 \neq 1$$ (do $$n \neq 0$$). Do đó giá trị của $$A$$ không là số nguyên.

**CLB3.** Ta có $$(x + y)^2 \le 2(x^2 + y^2) = 2 \cdot 9 \Rightarrow -3\sqrt{2} \le x + y \le 3\sqrt{2}$$.

Mặt khác $$2xy = (x + y)^2 - (x^2 + y^2) = (x + y)^2 - 9 = (x + y + 3)(x + y - 3)$$.

$$
\Rightarrow B = \dfrac{xy}{x + y + 3} = \dfrac{x + y - 3}{2} \Rightarrow \dfrac{-3\sqrt{2} - 3}{2} \le B \le \dfrac{3\sqrt{2} - 3}{2}.
$$

Vậy $$B_{\min} = \dfrac{-3\sqrt{2} - 3}{2}$$ khi $$x = y = \dfrac{-3\sqrt{2}}{2}$$.

$$B_{\max} = \dfrac{3\sqrt{2} - 3}{2}$$ khi $$x = y = \dfrac{3\sqrt{2}}{2}$$.

**CLB4.** Nhận xét: $$a^3 + b^3 + c^3 = 3abc$$ thì $$a + b + c = 0$$ hoặc $$a = b = c$$.

Ta có

$$
x^3 + 64y^3 - 24xy = -8 \Rightarrow x^3 + (4y)^3 + 2^3 = 3 \cdot x \cdot (4y) \cdot 2 \Rightarrow x + 4y + 2 = 0 \text{ hoặc } x = 4y = 2.
$$

- Nếu $$x + 4y + 2 = 0$$ thì $$C = \dfrac{x}{2} + 2y = -1$$.
- Nếu $$x = 4y = 2$$ thì $$x = 2$$ và $$y = \dfrac{1}{2}$$. Khi đó $$C = \dfrac{x}{2} + y = 2$$.

Vậy $$C = -1$$ hoặc $$C = 2$$.

**CLB5.**

<figure class="ttt-figure"><img src="/public/ttt/199/figures/29-de-thi-clb-ttt-ki-28-va-ket-qua-ki-26-fig1.svg" alt="Tam giác vuông ACD tại A có đường cao AH, trung điểm M của CH và trung điểm I của AH"><figcaption>Hình minh họa CLB5 Kì 26.</figcaption></figure>

Gọi $$I$$ là trung điểm của $$AH$$.

Ta có $$\triangle ACH \sim \triangle BAH$$ (g.g).

Mà $$MC = MH$$ và $$IA = IH$$ nên $$\triangle ACM \sim \triangle BAI \Rightarrow \widehat{CAM} = \widehat{ABI}$$.

Vì $$BI$$ là đường trung bình của $$\triangle AHD$$ nên $$IB \parallel HD$$, suy ra $$\widehat{ABI} = \widehat{D}$$.

Mặt khác $$\widehat{CAM} + \widehat{MAD} = 90^\circ$$.

Suy ra $$\widehat{D} + \widehat{MAD} = 90^\circ \Rightarrow DH \perp AM$$.

**Nhận xét.** Kì này không bạn nào có lời giải đúng, phần thưởng xin gác lại kì sau.

<p class="ttt-author">THIỀU QUANG TÙNG</p>
