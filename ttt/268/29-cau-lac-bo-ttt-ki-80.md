---
layout: ttt_article
title: "Câu lạc bộ Toán Tuổi Thơ — Kì 80"
issue: "268"
section: "Câu lạc bộ Toán Tuổi Thơ"
author: "Nguyễn Đức Tấn, Đỗ Đức Thành (dịch), Nguyễn Quang Tuấn"
pages: "29-30"
permalink: /ttt/268/29-cau-lac-bo-ttt-ki-80/
---

## Đề thi Kì 80

*Nguyễn Đức Tấn — Đỗ Đức Thành (dịch)*

**CLB1.** Given different numbers $$a, b$$ and $$c$$ such that $$a + b + c = 0$$. Find the value of the expression

$$
M = \frac{a^4}{a^4 - (b^2 - c^2)^2} + \frac{b^4}{b^4 - (c^2 - a^2)^2} + \frac{c^4}{c^4 - (a^2 - b^2)^2}.
$$

**CLB2.** Solve the equation

$$
\left(x - 1 + \frac{5}{x - 1}\right)^2 = 12\left(x - 4 + \frac{5}{x - 1}\right).
$$

**CLB3.** Given different positive integers $$a, b$$ and $$c$$ such that $$ab + bc + ca \ge 29999$$. Find the minimum value of the expression $$P = a^3 + b^3 + c^3 - 3abc$$.

**CLB4.** Find all prime numbers $$p$$ such that $$p^4 + p^3 + 1$$ is a square number.

**CLB5.** Given a parallelogram $$ABCD$$. Point $$M$$ and $$N$$ are on side $$AB, BC$$ respectively such that $$AN = CM$$. Point $$K$$ is the intersection point of $$AN$$ and $$CM$$. Show that $$KD$$ is the angle bisector of angle $$\angle AKC$$.

## Kết quả Kì 78 (TTT2 số 266)

**CLB1.** Do $$n$$ là số nguyên dương chẵn nên $$n = 2k,\ k \in \mathbb{Z}_+$$. Khi đó

$$
3^n + 63 = 3^{2k} + 63 = 9^k + 63 = 9(9^{k-1} + 7) \mathrel{\vdots} 9.
$$

Lại có

$$
3^n + 63 = (3^{2k} - 1) + 64 = (9^k - 1) + 64 \mathrel{\vdots} 8 \quad (\text{do } 9^k - 1 \mathrel{\vdots} 9 - 1 = 8).
$$

Từ $$3^n + 63 \mathrel{\vdots} 9,\ 3^n + 63 \mathrel{\vdots} 8,\ (8, 9) = 1$$, suy ra $$3^n + 63 \mathrel{\vdots} 72$$.

**CLB2.** Đưa phương trình đã cho về dạng

$$
\left(\frac{x - a - b}{c} - 1\right) + \left(\frac{x - b - c}{a} - 1\right) + \left(\frac{x - c - a}{b} - 1\right) = 0
$$

hay $$(x - a - b - c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) = 0$$, suy ra $$x = a + b + c$$ (do $$a, b, c$$ là các hằng số dương).

**CLB3.** Giả sử $$\lvert x_1 - x_2 \rvert = \lvert x_2 - x_3 \rvert = \dots = \lvert x_{2025} - x_1 \rvert = k > 0$$.

Nếu $$n$$ số trong 2025 số $$x_1 - x_2,\ x_2 - x_3,\ \dots,\ x_{2025} - x_1$$ bằng $$k$$ và $$2025 - n$$ số còn lại bằng $$-k$$, trong đó $$0 \le n \le 2025$$ thì ta có

$$
0 = (x_1 - x_2) + (x_2 - x_3) + \dots + (x_{2025} - x_1) = nk + (2025 - n)(-k) = k(2n - 2025) \quad (\text{vô lí}).
$$

Do đó $$\lvert x_1 - x_2 \rvert = \lvert x_2 - x_3 \rvert = \dots = \lvert x_{2025} - x_1 \rvert = 0$$.

Suy ra $$x_1 = x_2 = x_3 = \dots = x_{2025} = 1$$.

**CLB4.** Dựng tam giác đều $$ADE$$ ($$B, E$$ cùng phía so với đường thẳng $$AD$$).

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/cau-lac-bo-ttt-ki-80-fig1.svg" alt="Hình vẽ CLB4 kì 78" />
  <figcaption>Hình vẽ CLB4: Tam giác đều \(ADE\) với các góc \(40^\circ\) và \(\alpha = \widehat{CBD}\).</figcaption>
</figure>

Từ $$\triangle ACB = \triangle BAE$$ (c.g.c) ta có $$AB = BE,\ \widehat{BAE} = \widehat{BEA} = 40^\circ,\ \widehat{ABE} = 100^\circ$$.

Ta thấy $$BD$$ là đường trung trực của $$AE$$ nên $$\widehat{ABD} = \widehat{EBD} = 50^\circ = 40^\circ + \widehat{DBC}$$, suy ra $$\widehat{DBC} = 10^\circ$$.

**CLB5.** Ta chỉ ra một tam giác có ba đỉnh với tọa độ như sau là tam giác nguyên: $$O(0; 0),\ A(12; 16),\ B(12; 9)$$. Chu vi tam giác $$OAB$$ này bằng 42.

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/cau-lac-bo-ttt-ki-80-fig2.svg" alt="Hình vẽ CLB5 kì 78" />
  <figcaption>Hình vẽ CLB5: Tam giác nguyên \(OAB\) với \(O(0; 0),\ A(12; 16),\ B(12; 9)\) có chu vi bằng 42.</figcaption>
</figure>

**Nhận xét.** Các bạn sau đưa ra lời giải đúng, được thưởng kì này: *Nguyễn Thế Minh*, 7A1, THCS Nguyễn Đăng Đạo, TP. Bắc Ninh, **Bắc Ninh**; *Nguyễn Tất Han*, 9C, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

*NGUYỄN QUANG TUẤN*
