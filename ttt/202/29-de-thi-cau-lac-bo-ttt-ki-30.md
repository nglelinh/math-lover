---
layout: ttt_article
title: "Đề thi Câu lạc bộ TTT — Kì 30 & Kết quả Kì 28 (TTT2 số 199)"
issue: "202"
order: 290
pages: "29, 6"
section: "Câu lạc bộ Toán Tuổi thơ"
author: "Võ Xuân Minh, Đỗ Đức Thành (dịch)"
---

## Đề thi Câu lạc bộ TTT — Kì 30

*Võ Xuân Minh — Đỗ Đức Thành (dịch)*

**CLB1.** Find the integers $$x$$ and $$y$$ such that $$x^4 + 3^y = 28562$$.

**CLB2.** Find $$x$$ and $$y$$ satisfying

$$
\begin{cases}
x^4 + y^4 = 8(x^2 - xy + y^2) \\
x + y = 4.
\end{cases}
$$

**CLB3.** Given real numbers $$x$$, $$y$$ and $$z$$ such that

$$
\frac{x}{3} + \frac{y}{4} - \frac{z}{6} = \frac{x}{4} - \frac{y}{8} + \frac{z}{6} = 1.
$$

Find the value of the expression $$M = 3x + 6y - 5z$$.

**CLB4.** Given the expression

$$
S = \frac{a^2(a - 1) + bc}{(a - b)(a - c)} + \frac{b^2(b - 1) + ca}{(b - c)(b - a)} + \frac{c^2(c - 1) + ab}{(c - a)(c - b)}.
$$

Where $$a$$, $$b$$ and $$c$$ are pair-sely different. Prove that the value of $$S$$ is always an integer.

**CLB5.** Given right angle $$xAy$$. Points $$B, C$$ can move along rays $$Ax$$ and $$Ay$$ respectively with the condition that $$AB + BC + CA = 1$$. Find the minimum and the maximum value of the length of segment $$BC$$.

## Kết quả Kì 28 (TTT2 số 199)

**CLB1.** Điều kiện $$a, b, a + 3b$$ khác $$0$$.

$$
\frac{1}{a} - \frac{3}{b} = \frac{-14}{a + 3b} \Rightarrow b(a + 3b) - 3a(a + 3b) = -14ab \Rightarrow 3a^2 - 6ab - 3b^2 = 0
$$

$$
\Rightarrow \frac{a}{b} - 2 - \frac{b}{a} = 0 \Rightarrow \frac{a}{b} - \frac{b}{a} = 2.
$$

Do đó

$$
M = \frac{a^3}{b^3} - \frac{b^3}{a^3} = \left(\frac{a}{b} - \frac{b}{a}\right)^3 + 3\frac{a}{b} \cdot \frac{b}{a} \cdot \left(\frac{a}{b} - \frac{b}{a}\right) = 2^3 + 3 \cdot 2 = 14.
$$

**CLB2.**

- $$n = 1$$ thì $$2^n - 1 = 1$$ không là số nguyên tố.
- $$n = 2$$ thì $$2^n - 1 = 3$$ và $$2^n + 1 = 5$$ là các số nguyên tố.
- $$n \ge 3$$ thì $$2^n - 1$$, $$2^n$$, $$2^n + 1$$ là ba số tự nhiên liên tiếp nên có một số chia hết cho $$3$$. Mà $$2^n$$ không chia hết cho $$3$$. Do đó $$2^n - 1$$ hoặc $$2^n + 1$$ chia hết cho $$3$$. Mặt khác, do $$n \ge 3$$ nên $$2^n - 1$$ và $$2^n + 1$$ đều lớn hơn $$3$$. Khi đó, $$2^n - 1$$ hoặc $$2^n + 1$$ là hợp số.

Vậy chỉ có $$n = 2$$ thì $$2^n - 1$$ và $$2^n + 1$$ đồng thời là số nguyên tố.

**CLB3.**

- Với $$n = 2k$$ ($$k \in \mathbb{N}^*$$) thì

$$
\left[\frac{n}{2}\right] + \left[\frac{n + 1}{2}\right] = [k] + \left[k + \frac{1}{2}\right] = k + k = 2k = n.
$$

- Với $$n = 2k + 1$$ ($$k \in \mathbb{N}$$) thì

$$
\left[\frac{n}{2}\right] + \left[\frac{n + 1}{2}\right] = \left[k + \frac{1}{2}\right] + [k + 1] = k + k + 1 = 2k + 1 = n.
$$

Vậy $$\left[\dfrac{n}{2}\right] + \left[\dfrac{n + 1}{2}\right] = n$$.

**CLB4.** Từ $$(x - y)^2 \ge 0 \Rightarrow xy \le \left(\dfrac{x + y}{2}\right)^2$$ ta có

$$
(a + b - c)(b + c - a) \le \left(\frac{a + b - c + b + c - a}{2}\right)^2 = b^2. \quad (1)
$$

$$
(b + c - a)(c + a - b) \le \left(\frac{b + c - a + c + a - b}{2}\right)^2 = c^2. \quad (2)
$$

$$
(c + a - b)(a + b - c) \le \left(\frac{c + a - b + a + b - c}{2}\right)^2 = a^2. \quad (3)
$$

Mặt khác, do $$a, b, c$$ là ba cạnh của tam giác nên $$a + b - c > 0$$, $$b + c - a > 0$$ và $$c + a - b > 0$$. Khi đó, nhân vế với vế của (1), (2) và (3) ta có

$$
[(a + b - c)(b + c - a)(c + a - b)]^2 \le (abc)^2 \Rightarrow (a + b - c)(b + c - a)(c + a - b) \le abc.
$$

*(Xem tiếp trang 6)*
