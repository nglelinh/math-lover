---
layout: ttt_article
title: "Đề thi Câu lạc bộ TTT — Kì 24 & Kết quả Kì 22 (TTT2 số 191)"
issue: "194"
order: 290
pages: "29"
section: "Câu lạc bộ Toán Tuổi Thơ"
author: "Nguyễn Đức Tấn (Dịch tiếng Anh: Đỗ Đức Thành)"
---

## Đề thi Câu lạc bộ TTT — Kì 24

**CLB1.** Given three numbers $$a, b, c$$ satisfying

$$
\dfrac{a - b}{a + b} + \dfrac{b - c}{b + c} + \dfrac{c - a}{c + a} = 2019.
$$

Find the value of the following expression:

$$
M = \dfrac{a^2 - b^2}{(a + c)(b + c)} + \dfrac{b^2 - c^2}{(b + a)(c + a)} + \dfrac{c^2 - a^2}{(c + b)(a + b)}.
$$

**CLB2.** The difference between the areas of two squares whose side lengths are positive integers (in cm) is $$101\ \text{cm}^2$$. Find the perimeter of each square.

**CLB3.** Given that $$x, y$$ are rational numbers satisfying:

$$
(x^2 + 9y^2 - 2)(x + 3y)^2 + (3xy - 1)^2 = -12xy.
$$

Show that $$3xy + 1$$ is the square of a rational number.

**CLB4.** Given $$3$$ real numbers $$a, b, c$$ satisfying $$\lvert a + b + c \rvert \le 1$$, $$\lvert a - b - c \rvert \le 1$$, $$\lvert c \rvert \le 1$$. Find the maximum value of the expression:

$$
M = a^2 + \dfrac{19}{5}b^2.
$$

**CLB5.** Given quadrilateral $$ABCD$$ with $$AC$$ perpendicular to $$BD$$. $$E$$ and $$H$$ are the midpoints of $$AB$$ and $$DA$$ respectively. Draw $$EG$$ perpendicular to $$CD$$ with $$G$$ being the point of intersection and $$HF$$ perpendicular to $$BC$$ with $$F$$ being the point of intersection. Prove that line segments $$EG, HF$$ and $$AC$$ are concurrent.

<p class="ttt-author">NGUYỄN ĐỨC TẤN — ĐỖ ĐỨC THÀNH (dịch)</p>

## Kết quả Kì 22 (TTT2 số 191)

**CLB1.** Từ $$a + b + c = \dfrac{1}{abc} \Rightarrow abc(a + b + c) = 1$$.

Do đó

$$
1 + a^2b^2 = abc(a + b + c) + a^2b^2 = ab[c(a + b + c) + ab] = ab(a + c)(b + c).
$$

Tương tự ta có $$1 + b^2c^2 = bc(b + a)(c + a)$$; $$1 + c^2a^2 = ca(c + b)(a + b)$$.

Do đó

$$
M = \dfrac{ab(a + c)(b + c)bc(b + a)(c + a)}{b^2(c + a)^2 ca(c + b)(a + b)} = 1.
$$

**CLB2.** Với $$a, b > 0, a < b, a, b \in \mathbb{N}^*$$ ta có

$$
\dfrac{1}{a^2 + b^2} < \dfrac{1}{2ab} \le \dfrac{1}{2}\left(\dfrac{1}{a} - \dfrac{1}{b}\right).
$$

Do đó

$$
\begin{aligned}
\dfrac{1}{5} + \dfrac{1}{13} + \dfrac{1}{25} + \ldots + \dfrac{1}{2018^2 + 2019^2}
&= \dfrac{1}{5} + \dfrac{1}{2^2 + 3^2} + \dfrac{1}{3^2 + 4^2} + \ldots + \dfrac{1}{2018^2 + 2019^2} \\
&< \dfrac{1}{5} + \dfrac{1}{2}\left(\dfrac{1}{2} - \dfrac{1}{3} + \dfrac{1}{3} - \dfrac{1}{4} + \ldots + \dfrac{1}{2018} - \dfrac{1}{2019}\right) < \dfrac{9}{20}.
\end{aligned}
$$

**CLB3.** ĐKXĐ: $$x \neq -5, x \neq -4, x \neq -3, x \neq -\dfrac{8}{3}$$.

$$
\begin{aligned}
&\dfrac{1}{x + 5} + \dfrac{1}{(x + 4)(x + 5)} + \dfrac{1}{(x + 3)(x + 4)} + \dfrac{1}{(x + 3)(3x + 8)} = \dfrac{3}{2} \\
&\Leftrightarrow \dfrac{1}{x + 4} + \dfrac{1}{(x + 3)(x + 4)} + \dfrac{1}{(x + 3)(3x + 8)} = \dfrac{3}{2} \\
&\Leftrightarrow \dfrac{3(x + 3)}{(x + 3)(3x + 8)} = \dfrac{3}{2} \Leftrightarrow 3x + 8 = 2 \Leftrightarrow x = -2.
\end{aligned}
$$

Vậy $$x = -2$$.

**CLB4.** Gọi $$4$$ số cần tìm là $$a, b, c, d$$ trong đó $$a \le b \le c \le d$$.

Đặt $$S = a + b + c + d$$. Theo đầu bài ta có

$$
a = (b + c + d)^2 \ge 0 \Rightarrow a \ge 0 \Rightarrow 0 \le a \le b \le c \le d.
$$

Suy ra

$$
(b + c + d)^2 \le (c + d + a)^2 \le (d + a + b)^2 \le (a + b + c)^2 \le (b + c + d)^2 \Rightarrow a = b = c = d.
$$

Khi đó

$$
a = (a + a + a)^2 \Leftrightarrow 9a^2 - a = 0 \Leftrightarrow a(9a - 1) = 0 \Leftrightarrow \left[\begin{aligned} a &= 0 \\ a &= \dfrac{1}{9}. \end{aligned}\right.
$$

Vậy $$a = b = c = d = 0$$ hoặc $$a = b = c = d = \dfrac{1}{9}$$.

**CLB5.**

<figure class="ttt-figure"><img src="/public/ttt/194/figures/29-de-thi-clb-ttt-ki-24-va-ket-qua-ki-22-fig1.svg" alt="Tứ giác ABCD với điểm E trên cạnh DC, các đoạn EA, EB và đường chéo AC"><figcaption>Hình minh họa CLB5 Kì 22.</figcaption></figure>

Gọi $$E$$ là giao điểm của tia phân giác góc $$A$$ và tia phân giác góc $$B$$.

Ta có $$\widehat{BAE} = \dfrac{\widehat{A}}{2} = 70^\circ$$ và $$\widehat{ABE} = \dfrac{\widehat{B}}{2} = 50^\circ$$.

Mà $$\widehat{BAE} + \widehat{ABE} + \widehat{AEB} = 180^\circ \Rightarrow \widehat{AEB} = 60^\circ$$.

*(Xem tiếp trang 6)*
