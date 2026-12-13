---
layout: ttt_article
title: "Kết quả: Câu lạc bộ Toán Tuổi thơ (TTT2 số 157)"
slug: "51-ket-qua-cau-lac-bo-toan-tuoi-tho"
section: "Kết quả"
author: "Nguyễn Hiệp"
issue: "159-160"
month: "05+06"
year: 2016
magazine_pages: "51"
lang: vi
permalink: /ttt/159-160/51-ket-qua-cau-lac-bo-toan-tuoi-tho/
---

**CLB1.** Ta có $$M = 1 + \dfrac{52}{1963 - x}$$ (ĐKXĐ $$x \ne 1963$$).

- Xét $$x > 1963 \Rightarrow 1963 - x < 0$$. Do đó $$M < 1$$. (1)
- Xét $$x < 1963 \Rightarrow x \le 1962$$ (vì $$x \in \mathbb{Z}$$) $$\Rightarrow 1963 - x \ge 1$$. Do đó $$M \le 53$$. (2)

Từ (1), (2) thì $$M \le 53$$, $$\forall x \in \mathbb{Z}$$.

Đẳng thức xảy ra khi và chỉ khi $$x = 1962$$.

Vậy $$M$$ có giá trị lớn nhất là $$53$$ khi $$x = 1962$$.

**CLB2.** Đặt $$d = \text{ƯCLN}(a, b)$$ thì $$a = dx$$, $$b = dy$$, với $$x, y$$ nguyên dương và $$\text{ƯCLN}(x, y) = 1$$.

Ta có $$a^2 + b^2 = d^2(x^2 + y^2)$$ chia hết cho $$ab = d^2xy$$.

Từ đó $$x^2 + y^2 \mathrel{\vdots} xy \Rightarrow x^2 + y^2 \mathrel{\vdots} x$$ và $$x^2 + y^2 \mathrel{\vdots} y \Rightarrow y^2 \mathrel{\vdots} x$$ và $$x^2 \mathrel{\vdots} y$$ mà $$\text{ƯCLN}(x, y) = 1$$ nên $$x = y = 1$$.

Do đó $$a = b$$. Vậy $$P = 2$$.

**CLB3.** Ta có

$$
\begin{aligned}
1 + a^2b^2 &= abc(a + b + c) + a^2b^2 \\
&= ab[ca + c(b + c) + ab] \\
&= ab[a(b + c) + c(b + c)] \\
&= ab(a + c)(b + c).
\end{aligned}
$$

Tương tự $$1 + b^2c^2 = bc(a + b)(a + c)$$ và $$1 + c^2a^2 = ca(a + b)(b + c)$$.

Do đó

$$
Q = \frac{c^2(a + b)^2 ab(a + c)(b + c)}{bc(a + b)(a + c) ca(a + b)(b + c)} = 1.
$$

**CLB4.** Ta có $$T = n^2 - 2015n + 8$$ là tổng các chữ số của số tự nhiên $$n$$ nên $$0 \le T \le n$$.

Dễ thấy $$n > 1 \Rightarrow T > 0 \Rightarrow (n - 1)(n - 2014) > T > 0 \Rightarrow n > 2014$$. (1)

Mặt khác $$T \le n \Rightarrow n^2 - 2016n + 8 \le 0 \Rightarrow n^2 - 2016n < 0 \Rightarrow n(n - 2016) < 0 \Rightarrow n < 2016$$. (2)

Từ (1), (2) và $$n \in \mathbb{N} \Rightarrow n = 2015$$.

Thử lại $$n = 2015$$ có tổng các chữ số là $$2 + 0 + 1 + 5 = 8$$ và $$n^2 - 2015n + 8 = 8$$, thỏa mãn.

Vậy $$n = 2015$$.

**CLB5.** Gọi $$K$$ là trung điểm của $$AE$$.

<figure class="ttt-figure"><img src="/public/ttt/159-160/figures/p51-fig1.svg" alt="Hình vẽ bài CLB5 — Kết quả Câu lạc bộ Toán Tuổi thơ"><figcaption>Hình vẽ bài CLB5.</figcaption></figure>

Ta có $$\triangle ABD = \triangle ACE$$ (g.c.g) $$\Rightarrow S_{ABD} = S_{ACE}$$. (1)

Ta có $$\triangle ADN = \triangle ADK$$ (c.g.c) $$\Rightarrow S_{ADN} = S_{ADK}$$. (2)

Vì $$AK = \dfrac{1}{2}AE \Rightarrow S_{ADK} = \dfrac{1}{2}S_{ADE}$$. (3)

Từ (1), (2), (3) suy ra

$$
S_{ABD} + S_{ADN} = \frac{1}{2}(S_{ABD} + S_{ACE}) + \frac{1}{2}S_{ADE} = \frac{1}{2}(S_{ABD} + S_{ACE} + S_{ADE}) = \frac{1}{2}S.
$$

**Nhận xét.** Các bạn sau có lời giải tốt được thưởng kì này: *Lê Ngọc Hoa, Trần Bình Minh, Nguyễn Công Huấn*, 8E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Khắc Thái Bình*, 8B, THCS Nguyễn Thượng Hiền, Ứng Hòa, **Hà Nội**; *Nguyễn Tuệ An*, 7C, THCS Bạch Liêu, Yên Thành, **Nghệ An**.

<p class="ttt-author">NGUYỄN HIỆP</p>
