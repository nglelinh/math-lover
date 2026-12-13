---
layout: ttt_article
title: "Đề thi Câu lạc bộ TTT — Kì 14 và Kết quả (TTT2 số 178)"
issue: "180-181"
section: "Câu lạc bộ Toán Tuổi thơ"
author: "Nguyễn Đức Tấn, Dương Thu Trang"
pages: "18"
order: 180
---

**NGUYỄN ĐỨC TẤN**  
**DƯƠNG THU TRANG** *(dịch)*

**CLB1.** Given the polynomial $$P(x) = 20ax^{11} + bx + 2018$$ ($$a, b$$ are constant) and $$P(1963) = 2017$$, find $$P(-1963)$$.

**CLB2.** $$a, b, c$$ are non-zero real numbers such that $$a + b + c = 0$$, find the value of the following expression:

$$M = \frac{(b^2 - c^2)^2}{a^4 - (b^2 - c^2)^2} + \frac{(c^2 - a^2)^2}{b^4 - (c^2 - a^2)^2} + \frac{(a^2 - b^2)^2}{c^4 - (a^2 - b^2)^2}.$$

**CLB3.** Let $$A = 1^1 + 2^2 + 3^3 + \dots + 99^{99} + 100^{100}$$, prove that $$A$$ has $$201$$ digits and its two digits at the end of the left hand are $$10$$.

**CLB4.** Given $$a, b, c, d$$ such that $$a^2 + b^2 + c^2 + d^2 = 2018$$. Find the minimum value of $$M = (a + 8)(b + 8) - cd$$.

**CLB5.** Given a right triangle $$ABC$$ with $$\angle A = 90^\circ$$. $$H$$ is on $$BC$$. Draw $$HD$$ perpendicular to $$AB$$ at $$D$$, $$HE$$ perpendicular to $$AC$$ at $$E$$. $$M$$ is on $$DE$$ such that $$MD < ME$$. Draw $$AN$$ perpendicular to $$HM$$ at $$N$$. Prove that:

a) $$\angle DNE = 90^\circ$$.

b) $$AD \cdot BD + AE \cdot CE = BH \cdot CH$$.

## Kết quả (TTT2 số 178): Câu lạc bộ Toán Tuổi thơ

**1.** Ta có

$$S = (2 - 1)2^2 + (3 - 1)3^2 + \dots + (n - 1)n^2 = (1^3 + 2^3 + \dots + n^3) - (1^2 + 2^2 + \dots + n^2)$$

$$= \left[\frac{n(n + 1)}{2}\right]^2 - \frac{n(n + 1)(2n + 1)}{6} = \frac{n(n + 1)(n - 1)(3n + 2)}{12}.$$

**2.** Điều kiện $$x \neq 0,\ x \neq -1$$.

Ta có $$(1 - x^2)(x^2 + 1) + x^2 = 2x^2(x + 1)$$

$$\Leftrightarrow x^4 + 2x^3 + x^2 - 1 = 0 \Leftrightarrow (x^2 + x)^2 - 1 = 0$$

$$\Leftrightarrow (x^2 + x + 1)(x^2 + x - 1) = 0$$

$$\Leftrightarrow x^2 + x - 1 = 0 \Leftrightarrow x = \frac{-1 \pm \sqrt{5}}{2}$$

$$\left(\text{Vì } x^2 + x + 1 = \left(x + \frac{1}{2}\right)^2 + \frac{3}{4} > 0\right).$$

**3.** Ta có $$\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 0 \Rightarrow xy + yz + zx = 0$$.

Kết hợp với $$(x + y + z)^2 = 1$$, ta có $$x^2 + y^2 + z^2 = 1$$

$$\Rightarrow (x + y + z)(x^2 + y^2 + z^2) = 1$$

$$\Rightarrow x^3 + y^3 + z^3 + xy(x + y) + yz(y + z) + zx(z + x) = 1$$

$$\Rightarrow x^3 + y^3 + z^3 + xy(1 - z) + yz(1 - x) + zx(1 - y) = 1$$

$$\Rightarrow x^3 + y^3 + z^3 - 3xyz = 1.$$

**4.** Ta có $$\dfrac{h_a}{3} = \dfrac{h_b}{4} = \dfrac{h_c}{5}$$ và $$2S = a h_a = b h_b = c h_c$$.

Suy ra $$3a \cdot \dfrac{h_a}{3} = 4b \cdot \dfrac{h_b}{4} = 5c \cdot \dfrac{h_c}{5}$$

$$\Rightarrow 3a = 4b = 5c \Rightarrow \frac{a}{20} = \frac{b}{15} = \frac{c}{12} = k$$

$$\Rightarrow a = 20k,\ b = 15k,\ c = 12k.$$

Suy ra $$a^2 = 400k^2$$ và $$b^2 + c^2 = 369k^2$$.

Do đó $$a^2 > b^2 + c^2$$.

Vậy tam giác đã cho là tam giác tù.

**5.**

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/cau-lac-bo-ttt-ki-14-fig1.svg" alt="Tam giác ABC với đường thẳng EF song song với BC và đoạn thẳng CE">
  <figcaption>Hình vẽ minh họa Bài 5.</figcaption>
</figure>

Ta có $$\dfrac{S_{CEF}}{S_{AEF}} = \dfrac{CF}{AF}$$, $$\dfrac{S_{AEF}}{S_{ABC}} = \dfrac{AF^2}{AC^2}$$.

Suy ra

$$\frac{S_{CEF}}{S_{ABC}} = \frac{CF \cdot AF}{AC^2} \le \frac{\left(\dfrac{CF + AF}{2}\right)^2}{AC^2} = \frac{1}{4}.$$

Do đó $$S_{CEF} \le \dfrac{1}{4} S_{ABC}$$.

**Nhận xét.** Các bạn sau có lời giải đúng được thưởng kì này: *Nguyễn Đại Dương*, 8A; *Hà Minh Hiếu*, 8F, THCS Trần Mai Ninh, TP. Thanh Hóa, **Thanh Hóa**; *Nguyễn Thu Hiền*, 8A3, THCS Thị trấn Kỳ Sơn, Kỳ Sơn, **Hòa Bình**.

**NGUYỄN NGỌC HÂN**
