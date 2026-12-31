---
layout: ttt_article
title: "Đề thi Câu lạc bộ TTT — Kì 32"
slug: "de-thi-cau-lac-bo-ttt-ki-32"
issue: "204-205"
month: "02+03"
year: 2020
order: 480
pages: "48"
magazine_pages: "48"
section: "Câu lạc bộ Toán Tuổi Thơ"
author: "Thái Nhật Phượng, Đỗ Đức Thành (dịch), Nguyễn Quang Tuấn"
lang: vi
permalink: /ttt/204-205/de-thi-cau-lac-bo-ttt-ki-32/
---

## Kì 32

**THÁI NHẬT PHƯỢNG**

**CLB1.** Find the natural number $$a$$ such that it has exactly 4 factors and three of the factors add up to $$a$$.

**CLB2.** Given number $$x < 0$$ such that

$$x^4 - 23x^2 + 1 = 0.$$

Find the value of $$\frac{x^{18} + 1}{x^9}$$.

**CLB3.** Solve the following equation

$$6x^4 - 5x^3 - 5x - 6 = 0.$$

**CLB4.** Given that $$a + b + c = a^2 + b^2 + c^2 = 1$$ and $$\frac{x}{a} = \frac{y}{b} = \frac{z}{c}$$ ($$a, b, c \neq 0$$).

Show that $$(x + y + z)^2 = x^2 + y^2 + z^2$$.

**CLB5.** Given right triangle $$ABC$$ (right angle $$A$$ and $$AB < AC$$), $$BM$$ is the median line. Point $$D$$ is on $$AC$$ such that $$\angle ABD = \angle CBM$$. Draw $$DE$$ perpendicular to $$BC$$ at $$E$$. Prove that

$$\frac{DA}{DE} = \frac{BA}{BC}.$$

**ĐỖ ĐỨC THÀNH** *(dịch)*

## Kết quả Kì 30 (TTT2 số 202)

**CLB1.** Vì $$x^4 \in \mathbb{Z}$$ nên $$3^y \in \mathbb{Z}$$. Do đó $$y \in \mathbb{N}$$.

- Nếu $$y = 0$$ thì $$x^4 = 28561 = 13^4 \Leftrightarrow x = 13$$ hoặc $$x = -13$$.
- Nếu $$y > 0$$ thì $$3^y$$ chia hết cho $$3$$. Vì $$28562$$ chia $$3$$ dư $$2$$ nên $$x^4$$ chia $$3$$ dư $$2$$. Mặt khác $$x^4$$ là số chính phương nên $$x^4$$ chia $$3$$ dư $$0$$ hoặc $$1$$ (mâu thuẫn). Vậy $$(x; y) \in \{(13; 0); (-13; 0)\}$$.

**CLB2.** Ta có

$$(x - y)^2(x^2 + xy + y^2) \ge 0$$

$$\Leftrightarrow (x - y)(x^3 - y^3) \ge 0 \Leftrightarrow x^4 + y^4 \ge x^3 y + xy^3$$

$$\Leftrightarrow 2(x^4 + y^4) \ge x^4 + x^3 y + y^4 + xy^3$$

$$\Leftrightarrow 2(x^4 + y^4) \ge (x + y)^2(x^2 - xy + y^2)$$

$$\Leftrightarrow x^4 + y^4 \ge 8(x^2 - xy + y^2) \quad (\text{Do } x + y = 4).$$

Đẳng thức xảy ra khi và chỉ khi $$x = y = 2$$.

**CLB3.** Ta có

$$\frac{x}{3} + \frac{y}{4} - \frac{z}{6} = 1 \Leftrightarrow 12x + 9y - 6z = 36. \qquad (1)$$

$$\frac{x}{3} - \frac{y}{8} + \frac{z}{6} = 1 \Leftrightarrow 6x - 3y + 4z = 24. \qquad (2)$$

Trừ vế với vế $$(1)$$ cho $$(2)$$ ta được

$$6x + 12y - 10z = 12 \Leftrightarrow 3x + 6y - 5z = 6.$$

Vậy $$M = 6$$.

**CLB4.** Ta có

$$\begin{aligned}
(a - b)(b - c)(c - a)S &= (c - b)(a^3 - a^2 + bc) + (a - c)(b^3 - b^2 + ca) + (b - a)(c^3 - c^2 + ab) \\
&= (c - b)(a^3 - a^2 + bc) + (a - c)(b^3 - b^2 + ca) + [(b - c) + (c - a)](c^3 - c^2 + ab) \\
&= (b - c)(c^3 - c^2 + ab - a^3 + a^2 - bc) + (c - a)(c^3 - c^2 + ab - b^3 + b^2 - ca) \\
&= (b - c)(c - a)(c^2 + ca + a^2 - b - c - a) - (b - c)(c - a)(b^2 + bc + c^2 - b - c - a) \\
&= (b - c)(c - a)(a^2 - b^2 + ca - bc) \\
&= (a - b)(b - c)(c - a)(a + b + c).
\end{aligned}$$

$$\Rightarrow S = a + b + c \in \mathbb{Z}.$$

**CLB5.** Ta có $$BC \le AB + AC = 1 - BC$$.

Suy ra $$BC \le \frac{1}{2}$$. Vậy $$BC$$ lớn nhất bằng $$\frac{1}{2}$$ khi $$B$$ trùng $$A$$ hoặc $$C$$ trùng $$A$$.

Lại có

$$BC^2 = AB^2 + AC^2 \ge \frac{1}{2}(AB + AC)^2$$

$$\Leftrightarrow 2BC^2 \ge (1 - BC)^2 \Leftrightarrow \sqrt{2}BC \ge 1 - BC \Rightarrow BC \ge \sqrt{2} - 1.$$

Vậy $$BC$$ nhỏ nhất bằng $$\sqrt{2} - 1$$ khi $$AB = AC = \frac{2 - \sqrt{2}}{2}$$.

**Nhận xét.** Các bạn có lời giải tốt và được thưởng kì này là: *Trần Trung Phúc*, 8A4, THCS Ngô Gia Tự, Hồng Bàng, **Hải Phòng**; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Nguyễn Thanh Tuấn*, 8G; *Ngô Thị An Bình*, 8E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**.

**NGUYỄN QUANG TUẤN**
