---
layout: ttt_article
title: "Đề thi Câu lạc bộ TTT — Kì 17 và Kết quả Kì 15 (TTT2 số 182)"
issue: "184"
section: "Câu lạc bộ Toán Tuổi thơ"
author: "Nguyễn Đức Tấn, Dương Thu Trang"
pages: "30"
order: 300
---

**NGUYỄN ĐỨC TẤN**  
**DƯƠNG THU TRANG** *(dịch)*

**CLB1.** Let $$a, b, c$$ be integers and their product is a prime number. $$c$$ is the greatest among these numbers. Find the minimum value of $$a + b$$.

**CLB2.** Given 5 positive integers $$a, b, c, d, e$$ such that $$a^b = b^c = c^d = d^e = e^a$$. Prove that $$b^a = c^b = d^c = e^d = a^e$$.

**CLB3.** Find $$a, b, c$$ such that

$$\frac{a^2}{20} + \frac{b^4}{11} + \frac{c^6}{2016} = \frac{a^2 + b^4 + c^6}{2017}.$$

**CLB4.** Given $$a, b, c$$ such that $$a \ge 5,\ b \ge 6,\ c \ge 7$$ and $$a^2 + b^2 + c^2 = 125$$. Find the minimum value of $$M = a + b + c$$.

**CLB5.** Let $$ABC$$ be a right triangle with $$\widehat{A} = 90^\circ$$ and altitude $$AH$$. $$AH = 24\text{ cm}$$, $$BC = 50\text{ cm}$$. Find the length of $$BH$$.

## Kết quả Kì 15 (TTT2 số 182)

**CLB1.** Ta có $$2x^2 = y^2 - 13$$ nên $$y$$ là số lẻ, đặt $$y = 2m + 1\ (m \in \mathbb{Z})$$, từ đó $$x^2 = 2m(m + 1) - 6$$.

Suy ra $$2n^2 = m(m + 1) - 3$$ (điều này không xảy ra vì vế trái là số chẵn và vế phải là số lẻ).

Vậy không tồn tại các số nguyên $$x, y$$ thỏa mãn đề bài.

**CLB2.** $$3xy^2 - x^3 = 297$$. (1) $$3x^2 y - y^3 = -54$$. (2)

Suy ra $$(3xy^2 - x^3)^2 = 297^2;\ (3x^2 y - y^3)^2 = (-54)^2$$.

Cộng theo vế 2 đẳng thức trên và rút gọn được

$$x^6 + 3x^4 y^2 + 3x^2 y^4 + y^6 = 91125$$

$$\Rightarrow (x^2 + y^2)^3 = 45^3 \Rightarrow x^2 + y^2 = 45 \Rightarrow y^2 = 45 - x^2. \quad (3)$$

Thay vào (1) ta được $$3x(45 - x^2) - x^3 = 297$$

$$\Rightarrow 4x^3 - 135x + 297 = 0 \quad (4) \Leftrightarrow x_1 = 3;\ x_{2,3} = \frac{-3 \pm 6\sqrt{3}}{2}.$$

Vì $$3x^2 y - y^3 = -54 < 0$$ nên $$3x^2 y < y^3$$ và $$y$$ khác $$0$$.

- Nếu $$y > 0$$ thì $$3x^2 < y^2$$, từ đó $$4x^2 < x^2 + y^2 = 45$$, suy ra $$\lvert x \rvert < \dfrac{\sqrt{45}}{2} \Rightarrow x = 3 \Rightarrow y = 6 \Rightarrow A = 243$$.
- Nếu $$y < 0$$ thì $$3x^2 > y^2$$, từ đó $$4x^2 > x^2 + y^2 = 45$$, suy ra $$\lvert x \rvert > \dfrac{\sqrt{45}}{2} \Rightarrow x = \dfrac{\pm 6\sqrt{3} - 3}{2}$$.
  - Nếu $$x_1 = \dfrac{6\sqrt{3} - 3}{2}$$ thì $$y_1 = -\dfrac{6 + 3\sqrt{3}}{2}$$;
  - Nếu $$x_2 = \dfrac{-6\sqrt{3} - 3}{2}$$ thì $$y_2 = \dfrac{3\sqrt{3} - 6}{2}$$.

Từ (2), (3) có $$4y^3 - 135y - 54 = 0$$. Từ đó và (4) có $$4A = 135(x + y) - 243$$. (5)

Thay $$(x_1;\ y_1)$$ và $$(x_2;\ y_2)$$ vào (5) tính được $$A$$.

**CLB3.** Ta có $$2a + ab + \dfrac{a}{b} = 1575$$.

Đặt $$a = bc\ (c \in \mathbb{N}^*)$$. Suy ra $$2bc + b^2 c + c = 1575$$

$$\Rightarrow c(b^2 + 2b + 1) = 1575$$

$$\Rightarrow c(b + 1)^2 = 7 \cdot (3 \cdot 5)^2 = (7 \cdot 3^2) \cdot 5^2 = (7 \cdot 5^2) \cdot 3^2.$$

Xảy ra các trường hợp sau:

- **TH1.** $$c = 7,\ b = 14$$ thì $$a = 98$$.
- **TH2.** $$c = 63,\ b = 4$$ thì $$a = 252$$.
- **TH3.** $$c = 175,\ b = 2$$ thì $$a = 350$$.

**CLB4.** Ta có

$$(\sqrt{a} + \sqrt{b})^2 \le 2(a + b) \Rightarrow \sqrt{a} + \sqrt{b} \le \sqrt{2(a + b)} \Rightarrow \sqrt{ca} + \sqrt{cb} \le \sqrt{2c(a + b)}. \quad (1)$$

Chứng minh tương tự rồi cộng theo vế các bất đẳng thức đó ta được

$$2(\sqrt{ab} + \sqrt{bc} + \sqrt{ca}) \le \sqrt{2a(b + c)} + \sqrt{2b(c + a)} + \sqrt{2c(a + b)}.$$

Suy ra $$A \ge \sqrt{2}$$. Đẳng thức xảy ra khi $$a = b = c$$.

Vậy $$\min A = \sqrt{2}$$ khi $$a = b = c$$.

**CLB5.**

<figure class="ttt-figure">
  <img src="/public/ttt/184/figures/cau-lac-bo-ttt-ki-17-fig1.svg" alt="Tam giác ABC với các điểm M, N, P trên các cạnh chia tỉ lệ 1/3 và diện tích các miền a, b, c, d, e, f, h">
  <figcaption>Hình vẽ minh họa CLB5.</figcaption>
</figure>

Gọi $$a, b, c, d, e, f, h$$ là diện tích các hình như hình vẽ và $$S_{ABC} = S$$. Vì $$\dfrac{MB}{AB} = \dfrac{NC}{BC} = \dfrac{AP}{CA} = \dfrac{1}{3}$$ nên

$$a + d + h = \frac{S}{3};\quad a + b + c = \frac{S}{3};\quad c + f + h = \frac{S}{3}.$$

Suy ra $$(a + c + h) + (a + b + c + d + f + h) = S$$

$$\Rightarrow (a + c + h) + S - e = S \Rightarrow a + c + h = e.$$

Suy ra đpcm.

**Nhận xét.** Có một số bạn có lời giải đúng nhưng không ghi đầy đủ địa chỉ. Chỉ có một bạn có lời giải tốt, được thưởng kì này: *Nguyễn Thu Hiền*, 8A3, THCS Thị trấn Kỳ Sơn, Kỳ Sơn, **Hòa Bình**.

**NGUYỄN NGỌC HÂN**
