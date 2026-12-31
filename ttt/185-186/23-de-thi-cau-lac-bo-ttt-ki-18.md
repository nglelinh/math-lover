---
layout: ttt_article
title: "Đề thi Câu lạc bộ TTT — Kì 18 & Kết quả Kì 16 (TTT2 số 183)"
issue: "185-186"
section: "Câu lạc bộ Toán Tuổi Thơ"
author: "Nguyễn Đức Tấn, Dương Thu Trang (dịch), Nguyễn Ngọc Hân"
pages: "23"
order: 23
---

## Đề thi Câu lạc bộ TTT — Kì 18

*Nguyễn Đức Tấn — Dương Thu Trang (dịch)*

**CLB1.** Given $$a, b, c$$ such that $$a^3 + b^3 + c^3 = a + b + c = 0$$. Find the value of $$M = abc$$.

**CLB2.** Let $$a, b, c, d$$ be the integers such that $$\lvert a - b \rvert + \lvert b - c \rvert + \lvert c - d \rvert + \lvert d - a \rvert = a^{2018} + 2019$$. Find the remainder when $$a^{12}$$ divided by 16.

**CLB3.** The total ages of father and son is 49. In 3 years' time, son's age is 37.5% of father's age. How many years ago such that father's age is 3.5 times son's age?

**CLB4.** Let $$ABCD$$ be a square with side of 12 cm. $$E$$ is on $$AD$$ such that $$DE = 7\text{ cm}$$. Find the position of $$M$$ on diagonal $$AC$$ such that the sum of $$MD + ME$$ is smallest. Find this smallest value.

**CLB5.** $$ABC$$ is a equilateral triangle with $$D$$ on $$AC$$ such that $$CD = \frac{1}{3}AC$$. The perpendicular bisector of $$BD$$ intersects $$AB, BC$$ at $$E, F$$ respectively. Find the ratio $$\frac{S_{ADE}}{S_{CDF}}$$.

## Kết quả Kì 16 (TTT2 số 183)

**CLB1.** Ta có $$pq = (2r^2 + 4) \;\vdots\; 2$$. Suy ra $$p = 2$$ hoặc $$q = 2$$.

- Xét $$p = 2$$, ta có $$q - r^2 = 2 \Leftrightarrow q = r^2 + 2$$.
  - Nếu $$r = 3$$ thì $$q = 11$$ là số nguyên tố.
  - Nếu $$r \ne 3$$ thì $$r^2$$ chia cho 3 dư 1. Suy ra $$q = (r^2 + 2) \;\vdots\; 3$$. Mà $$r^2 + 2 > 3$$ nên $$q$$ là hợp số.
- Xét $$q = 2$$, làm tương tự ta cũng có $$p = 11$$.

Vậy $$p = 2; q = 11; r = 3$$ hoặc $$p = 11; q = 2; r = 3$$.

**CLB2.** Ta có $$(a + b + c)(ab + bc + ca) = abc$$.

$$\Leftrightarrow (a + b)(ab + bc + ca) + c^2(a + b) = 0 \Leftrightarrow (a + b)(ab + bc + ca + c^2) = 0 \Leftrightarrow (a + b)(b + c)(c + a) = 0$$

$$\Leftrightarrow a + b = 0 \text{ hoặc } b + c = 0 \text{ hoặc } c + a = 0.$$

- Nếu $$a + b = 0$$, từ đó $$a = -b$$. Suy ra $$(a + b + c)^{2017} = a^{2017} + b^{2017} + c^{2017}$$. Do đó $$M = 1$$.
- Nếu $$b + c = 0$$ hoặc $$c + a = 0$$, làm tương tự ta được $$M = 1$$.

**CLB3.** Ta có

$$\left(1 - \frac{2}{2 \cdot 3}\right)\left(1 - \frac{2}{3 \cdot 4}\right)\cdots\left(1 - \frac{2}{n \cdot (n + 1)}\right) = \frac{2017}{6045}$$

$$\Rightarrow \frac{1 \cdot 4}{2 \cdot 3} \cdot \frac{2 \cdot 5}{3 \cdot 4} \cdot \frac{3 \cdot 6}{4 \cdot 5} \cdots \frac{(n - 1)(n + 2)}{n(n + 1)} = \frac{2017}{6045}$$

$$\Rightarrow \frac{1 \cdot 2 \cdot 3 \cdots (n - 1)}{2 \cdot 3 \cdots n} \cdot \frac{4 \cdot 5 \cdots (n + 2)}{3 \cdot 4 \cdots (n + 1)} = \frac{2017}{6045} \Rightarrow \frac{n + 2}{3n} = \frac{2017}{6045} \Rightarrow n = 2015.$$

**CLB4.** Ta có

$$\frac{ab + 1}{b} = \frac{bc + 1}{c} = \frac{ca + 1}{a} \Rightarrow a + \frac{1}{b} = b + \frac{1}{c} = c + \frac{1}{a}.$$

Do đó:

$$a - b = \frac{1}{c} - \frac{1}{b} = \frac{b - c}{bc}; \qquad b - c = \frac{1}{a} - \frac{1}{c} = \frac{c - a}{ac}; \qquad c - a = \frac{1}{b} - \frac{1}{a} = \frac{a - b}{ab}.$$

$$\Rightarrow (a - b)(b - c)(c - a) = \frac{(a - b)(b - c)(c - a)}{a^2b^2c^2}.$$

Mà $$abc \ne 1$$. Suy ra $$a = b$$ hoặc $$b = c$$ hoặc $$c = a$$. Do đó $$a = b = c$$.

**CLB5.**

- **TH1.** $$E$$ nằm trong tam giác $$ABC$$.

<figure class="ttt-figure">
<img src="/public/ttt/185-186/figures/23-de-thi-cau-lac-bo-ttt-ki-18-fig1.svg" alt="Hình vẽ CLB5 Trường hợp 1: E nằm trong tam giác ABC của hình vuông ABCD">
<figcaption>CLB5 — Trường hợp 1: điểm \(E\) nằm trong tam giác \(ABC\).</figcaption>
</figure>

Ta có $$\widehat{ADC} = \widehat{EDF} \; (= 90^\circ) \Rightarrow \widehat{ADE} = \widehat{CDF}$$.

Vì $$\triangle DAE = \triangle DCF$$ (c.g.c) nên $$\widehat{AED} = \widehat{CFD}$$.

Ta có:

$$\widehat{AED} + \widehat{FEC} = \widehat{AEC} - \widehat{DFE} = 140^\circ - 45^\circ = 95^\circ$$

$$\Rightarrow \widehat{CFD} + \widehat{FEC} = \widehat{DFE} + \widehat{EFC} + \widehat{FEC} = 95^\circ$$

$$\Rightarrow \widehat{EFC} + \widehat{FEC} = 95^\circ - \widehat{DFE} = 50^\circ \Rightarrow \widehat{ECF} = 180^\circ - 50^\circ = 130^\circ.$$

- **TH2.** $$E$$ nằm trong tam giác $$ADC$$. Làm tương tự như trên ta được $$\widehat{ECF} = 50^\circ$$.

<figure class="ttt-figure">
<img src="/public/ttt/185-186/figures/23-de-thi-cau-lac-bo-ttt-ki-18-fig2.svg" alt="Hình vẽ CLB5 Trường hợp 2: E nằm trong tam giác ADC của hình vuông ABCD">
<figcaption>CLB5 — Trường hợp 2: điểm \(E\) nằm trong tam giác \(ADC\).</figcaption>
</figure>

**Nhận xét.** Các bạn sau có lời giải tốt được thưởng kì này: *Hoàng Vũ Nghị*, 8E, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Thị Diệu Linh*, 8I, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Trần Trọng Quang Huy*, 8A, THCS Trần Huy Liệu, Vụ Bản, **Nam Định**; *Nguyễn Thu Hiền*, 8A3, THCS Thị trấn Kỳ Sơn, Kỳ Sơn, **Hòa Bình**.

*Nguyễn Ngọc Hân*
