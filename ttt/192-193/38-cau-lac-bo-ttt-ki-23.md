---
layout: ttt_article
title: "Đề thi Câu lạc bộ TTT — Kì 23 và Kết quả Kì 21 (TTT2 số 190)"
issue: "192-193"
section: "Câu lạc bộ Toán Tuổi thơ"
author: "Thái Nhật Phượng, Thiều Quang Tùng"
pages: "38"
order: 380
---

**ĐỀ THI CÂU LẠC BỘ TTT — Kì 23**  
**THÁI NHẬT PHƯỢNG** — **ĐỖ ĐỨC THÀNH** *(dịch)*

**CLB1.** Given that $$p, q$$ are prime numbers both greater than $$3$$ and $$p - q = 10$$. What is the remainder when $$(p + q)$$ divided by $$24$$?

**CLB2.** Find the positive values of $$a$$ and $$b$$ so that $$a^3 + b^3 = \dfrac{1}{4}$$ and $$(a + b)$$ is an integer.

**CLB3.** Solve the equation $$x^4 + 8x + 8 = 0$$.

**CLB4.** Given that $$a = \dfrac{xy}{1 - y},\ b = \dfrac{y}{xy - 1},\ c = \dfrac{1}{y(1 - x)}$$ (where $$x \neq 1,\ y \neq 0,\ y \neq 1,\ xy \neq 1$$). Show that $$(ab + bc + ca)$$ does not depend on $$x, y, z$$.

**CLB5.** Given a quadrilateral $$ABCD$$ with $$E$$ being on side $$CD$$ and $$AE \parallel BC,\ BE \parallel AD$$. Show that $$2S_{ABE} \le S_{ADE} + S_{BCE}$$.

## Kết quả Kì 21 (TTT2 số 190)

**CLB1.** Ta có:

$$
\begin{aligned}
M &= \left(1 + \frac{7}{9}\right)\left(1 + \frac{7}{20}\right)\left(1 + \frac{7}{33}\right)\cdots\left(1 + \frac{7}{10800}\right) \\
&= \frac{16}{9} \cdot \frac{27}{20} \cdot \frac{40}{33} \cdots \frac{10807}{10800} = \frac{16 \cdot 27 \cdot 40 \cdots 10807}{9 \cdot 20 \cdot 33 \cdots 10800} \\
&= \frac{(2 \cdot 8)(3 \cdot 9)(4 \cdot 10)\cdots(101 \cdot 107)}{(1 \cdot 9)(2 \cdot 10)(3 \cdot 11)\cdots(100 \cdot 108)} = \frac{101 \cdot 8}{1 \cdot 108} = 7\frac{13}{27}.
\end{aligned}
$$

**CLB2.** Ta có:

$$
(a^3 - 3ab^2)^2 + (b^3 - 3a^2 b)^2 = a^6 + 3a^4 b^2 + 3a^2 b^4 + b^6 = (a^2 + b^2)^3.
$$

Do đó $$(b^3 - 3a^2 b)^2 = (a^2 + b^2)^3 - (a^3 - 3ab^2)^2 = 2197 - 81 = 2116$$.

Vậy $$\lvert b^3 - 3a^2 b \rvert = \sqrt{2116} = 46$$.

**CLB3.** Ta có:

$$
\begin{aligned}
38x^3 = x^2 + 3x + 3 &\Leftrightarrow 342x^3 = 9x^2 + 27x + 27 \\
&\Leftrightarrow 343x^3 = x^3 + 9x^2 + 27x + 27 \\
&\Leftrightarrow (7x)^3 = (x + 3)^3 \Leftrightarrow 7x = x + 3 \Leftrightarrow x = \frac{1}{2}.
\end{aligned}
$$

**CLB4.** Gọi 3 số cần tìm là $$x, y, z$$ ($$x, y, z \in \mathbb{N}^*,\ x \ge y \ge z$$). Theo đầu bài ta có $$xyz = x + y + z + 9$$. Nếu $$z \ge 3$$ thì

$$
xyz \ge x \cdot 3 \cdot 3 = 6x + 3x \ge 18 + 3x \ge 18 + x + y + z > x + y + z + 9.
$$

Vậy $$z \le 2$$. Mà $$z \in \mathbb{N}^*$$, nên $$z = 1$$ hoặc $$z = 2$$.

- Xét $$z = 1$$ ta có $$xy = x + y + 10 \Leftrightarrow xy - x - y + 1 = 11 \Leftrightarrow (x - 1)(y - 1) = 11$$. Do vậy $$x = 12,\ y = 2$$.
- Xét $$z = 2$$ ta có $$2xy = x + y + 11 \Leftrightarrow 4xy - 2x - 2y + 1 = 23 \Leftrightarrow (2x - 1)(2y - 1) = 23$$. Không có $$x, y \in \mathbb{N}^*$$ với $$x \ge y \ge z$$ thỏa mãn bài toán trong trường hợp này.

Vậy ba số nguyên dương cần tìm là $$12;\ 2;\ 1$$.

**CLB5.**

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/cau-lac-bo-ttt-ki-23-fig1.svg" alt="Hình vuông ABCD với trung điểm E của CD, điểm M trên đường trung trực của AB và giao điểm N của EM với AB">
  <figcaption>Hình vẽ minh họa bài CLB5 (Kì 21).</figcaption>
</figure>

Gọi $$N$$ là giao điểm của $$EM$$ và $$AB$$. Xét $$\triangle DAE$$ và $$\triangle CBE$$ có $$AD = BC$$, $$\widehat{ADE} = \widehat{BCE}\ (= 90^\circ)$$, $$DE = CE$$. Do đó $$\triangle DAE = \triangle CBE$$ (c.g.c) $$\Rightarrow EA = EB$$. Mà $$MA = MB$$ nên $$E, M$$ cùng thuộc đường trung trực của $$AB$$. Suy ra $$MN \perp AB$$, $$AN = BN = \dfrac{AB}{2} = 8\text{ (cm)}$$, $$NE = AD = 16\text{ (cm)}$$.

$$\triangle NAM$$ vuông tại $$N \Rightarrow AN^2 + MN^2 = AM^2$$. Mà $$MN = NE - ME = 16 - MA$$.

Do đó $$8^2 + (16 - MA)^2 = MA^2 \Rightarrow MA = 10\text{ (cm)}$$.

**Nhận xét.** Các bạn sau có lời giải tốt và được thưởng kì này là: *Nguyễn Hưng Phát, Trần Ngọc Khiêm*, 9B, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Trần Công Hưng, Lương Khánh Toàn*, 9A4, THCS Giấy Phong Châu, Phù Ninh, **Phú Thọ**; *Trần Anh Vũ*, 8A, THCS Hợp Tiến, Nam Sách, **Hải Dương**.

**THIỀU QUANG TÙNG**
