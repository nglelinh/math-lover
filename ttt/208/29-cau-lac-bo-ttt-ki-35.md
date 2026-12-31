---
layout: ttt_article
title: "Câu lạc bộ Toán Tuổi Thơ — Kì 35"
issue: "208"
section: "Câu lạc bộ Toán Tuổi Thơ"
author: "Võ Xuân Minh, Đỗ Đức Thành (dịch), Nguyễn Quang Tuấn"
pages: "29"
order: 290
---

## Đề thi Kì 35

**CLB1.** Find the sum of all the odd numbers from 1 to 1000 that are neither divisible by 5 nor divisible by 9.

**CLB2.** Solve the following equation for integer solutions $$x^2 + y^2 + 2(x + y) = 2021$$.

**CLB3.** Find $$a$$ and $$b$$ such that $$(a - 1)^3 + (b + 1)^3 = 9,\ a^2 + 2b^2 = 3a$$.

**CLB4.** Given 3 positive real numbers $$x, y$$ and $$z$$ such that $$x + y + z = 1$$. Find the minimum value of the expression

$$
A = \frac{x^2 y^2}{z^2} + \frac{y^2 z^2}{x^2} + \frac{z^2 x^2}{y^2}.
$$

**CLB5.** Given trapezium $$ABCD$$ ($$AB \parallel CD$$) where $$AB = 3.5,\ CD = 16,\ AC = AD = 10$$. Prove that $$AD$$ is perpendicular to $$BC$$.

*Võ Xuân Minh (Đỗ Đức Thành dịch)*

## Kết quả Kì 33 (TTT2 số 206)

**CLB1.**

$$
1^3 + 2^3 + 3^3 + 6^3 + 9^3 + \dots + 57^3 = 1 + 8 + 3^3 \cdot (1^3 + 2^3 + 3^3 + \dots + 19^3) = 9 + 27 \cdot 36100 = 974709.
$$

**CLB2.** Do $$a, b, c$$ khác 0 nên ta có

$$
\frac{a + b}{ab} = \frac{b + c}{bc} = \frac{c + a}{ca} \Rightarrow \frac{1}{b} + \frac{1}{a} = \frac{1}{c} + \frac{1}{b} = \frac{1}{a} + \frac{1}{c} \Rightarrow \frac{1}{a} = \frac{1}{b} = \frac{1}{c} \Rightarrow a = b = c.
$$

Do đó $$M = \frac{a \cdot a^2 \cdot a^3}{a^6 + a^6 + a^6} = \frac{a^6}{3a^6} = \frac{1}{3}$$.

**CLB3.** Gọi số cần tìm là $$n = 2a^2 = 3b^3$$ ($$a, b \in \mathbb{N}^*$$).

Ta có $$2a^2 \mathrel{\vdots} 3 \Rightarrow a \mathrel{\vdots} 3 \Rightarrow a^2 \mathrel{\vdots} 9$$.

Lại có $$3b^3 \mathrel{\vdots} 2 \Rightarrow b^3 \mathrel{\vdots} 2 \Rightarrow b \mathrel{\vdots} 2$$.

Mà $$3b^3 \mathrel{\vdots} a^2 \Rightarrow 3b^3 \mathrel{\vdots} 9 \Rightarrow b^3 \mathrel{\vdots} 3 \Rightarrow b \mathrel{\vdots} 3$$.

Từ đó ta có $$b \mathrel{\vdots} 6$$. Do $$b$$ là số tự nhiên nhỏ nhất nên xét $$b = 6$$. Khi đó ta có $$2a^2 = 3 \cdot 6^3 \Rightarrow a = 18$$.

Vậy số cần tìm là $$n = 2 \cdot 18^2 = 3 \cdot 6^3 = 648$$.

**CLB4.**

<figure class="ttt-figure">
  <img src="/public/ttt/208/figures/cau-lac-bo-ttt-ki-35-fig1.svg" alt="Hình vẽ CLB4 kì 33" />
  <figcaption>Hình vẽ CLB4: Hình thang \(ABCD\) với \(AE \parallel BD\) và đường cao \(AH\).</figcaption>
</figure>

Qua $$A$$ vẽ đường thẳng song song với $$BD$$ cắt $$CD$$ tại $$E$$. Ta có $$ABDE$$ là hình bình hành, $$\widehat{EAC} = 90^\circ$$ nên tam giác $$ACE$$ vuông cân tại $$A$$.

Suy ra $$AH = \frac{EC}{2} = \frac{ED + CD}{2} = \frac{AB + CD}{2}$$.

Từ đó ta có $$S_{ABCD} = \frac{(AB + CD) \cdot AH}{2} = AH^2 = 16\text{ (cm}^2\text{)}$$.

**CLB5.**

<figure class="ttt-figure">
  <img src="/public/ttt/208/figures/cau-lac-bo-ttt-ki-35-fig2.svg" alt="Hình vẽ CLB5 kì 33" />
  <figcaption>Hình vẽ CLB5: Tứ giác \(ABCD\) với \(AH \perp EF\), \(CM \perp EF\).</figcaption>
</figure>

Vẽ $$AH$$ vuông góc với $$EF$$ tại $$H$$, $$AH$$ cắt $$BD$$ tại $$K$$. Vẽ $$CM$$ vuông góc với $$EF$$ tại $$M$$, $$CM$$ cắt $$BD$$ tại $$N$$. Ta có $$AH > KH = MN = CM$$.

$$
S_{ABCD} = S_{ABC} + S_{ACD} = 2S_{AECF} < 4S_{AEF} \le 2AE \cdot AF \le 2 \cdot \frac{1}{4}(AE + AF)^2 = \frac{1}{2}(AE + AF)^2.
$$

**Nhận xét.** Các bạn sau có lời giải tốt được thưởng kì này: *Phan Thùy Trâm*, 7C, THCS Bạch Liêu, Yên Thành; *Nguyễn Công An*, 8C, THCS Lý Nhật Quang, Đô Lương; *Ngô Thị An Bình*, 8E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Trần Trung Phúc*, 8A4, THCS Ngô Gia Tự, Hồng Bàng, **Hải Phòng**.

*Nguyễn Quang Tuấn*
