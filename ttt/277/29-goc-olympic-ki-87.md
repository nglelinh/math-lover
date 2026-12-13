---
layout: ttt_article
title: "Góc Olympic — Kì 87 & Kết quả Kì 85 (TTT2 số 275)"
issue: "277"
month: 3
year: 2026
lang: vi
section: "Góc Olympic"
author: "Nguyễn Đức Tấn; Nguyễn Quang Tuấn"
pages: "29-30"
order: 29
permalink: /ttt/277/29-goc-olympic-ki-87/
---

### Kì 87

*NGUYỄN ĐỨC TẤN*

**Bài 1.** Cho các số thực $$a, b, c$$ thỏa mãn $$\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = -6$$, $$\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2} = 30$$. Tính giá trị của biểu thức $$M = \dfrac{abc}{a + b + c}$$.

**Bài 2.** Với số thực $$x \ge 2$$, tìm giá trị nhỏ nhất của biểu thức $$A = x^3 - 7x^2 + 15x + 2026$$.

**Bài 3.** Cho hai số nguyên $$x, y$$ thỏa mãn $$x > y > 0$$ và $$x^3 - 7y^3$$ chia hết cho $$x + y$$. Chứng minh rằng $$x + y$$ không là số nguyên tố.

**Bài 4.** Tìm tất cả các số nguyên tố $$p$$ để $$4p + 41$$ là số chính phương.

**Bài 5.** Cho hình bình hành $$ABCD$$. Một đường thẳng $$d$$ cắt các đoạn thẳng $$AB, AD, AC$$ lần lượt tại $$E, F, G$$. Chứng minh rằng

$$\frac{AC}{AG} - \frac{AD}{AF} = \frac{AB}{AE}.$$

### Kết quả Kì 85 (TTT2 số 275)

**Bài 1.** Từ $$x^2 - x = y^2 - y$$ biến đổi ta được $$(x - y)(x + y - 1) = 0$$, suy ra $$x = y$$ hoặc $$x + y = 1$$.

Nếu $$x = y$$ thì $$M = 0$$.

Nếu $$x + y = 1$$ thì

$$\begin{aligned}
M &= \frac{(x - y)(x^2 + xy + y^2)}{xy - 1} + x - y \\
&= \frac{(x - y)\left[(x + y)^2 - xy\right]}{xy - 1} + x - y \\
&= \frac{(x - y)(1 - xy)}{xy - 1} + x - y = 0.
\end{aligned}$$

**Bài 2.** Đặt $$x = ab + bc + ca$$ thì ta có $$x \le a^2 + b^2 + c^2 \le 2$$.

Ta có

$$\begin{aligned}
(a^3 + b^3 + c^3 - 3abc)^2 &= (a + b + c)^2(a^2 + b^2 + c^2 - ab - bc - ca)^2 \\
&\le (2 + 2x)(2 - x)^2 = 2x^3 - 6x^2 + 8 \\
&= 2x^2(x - 3) + 8 \le 8 \text{ (do } x \le 2\text{)}.
\end{aligned}$$

Từ đó suy ra $$\lvert a^3 + b^3 + c^3 - 3abc \rvert \le 2\sqrt{2}$$.

Dấu đẳng thức xảy ra khi $$(a, b, c)$$ là hoán vị của $$(\sqrt{2}, 0, 0)$$.

**Bài 3.** Do $$5x^2 + 23xy + 5y^2$$ chia hết cho $$1089 = 9 \cdot 121$$ nên $$5(x - y)^2 + 33xy$$ chia hết cho $$9$$, suy ra $$x - y \vdots 3$$, kéo theo $$5(x - y)^2 \vdots 9$$.

Suy ra $$33xy \vdots 9$$ nên $$xy \vdots 3$$.

Từ $$x - y \vdots 3$$, $$xy \vdots 3$$, suy ra $$x \vdots 3, y \vdots 3$$ nên $$xy \vdots 9$$.

Chứng minh tương tự ta được $$xy \vdots 121$$.

Mà $$(9, 121) = 1$$ nên $$xy$$ chia hết cho $$1089$$.

**Bài 4.** Nếu $$100$$ người này đều quen nhau thì chọn ra $$4$$ người bất kì xếp vào bàn tròn đều thỏa mãn mỗi người ngồi giữa hai người quen nhau.

Nếu tồn tại hai người không quen nhau, giả sử là $$A$$ và $$B$$. Khi đó trong $$98$$ người còn lại thì $$A$$ quen với ít nhất $$50$$ người, $$B$$ quen với ít nhất $$50$$ người nên có ít nhất $$50 + 50 - 98 = 2$$ người quen với cả $$A$$ và $$B$$. Gọi hai người đó là $$C$$ và $$D$$, ta xếp $$A$$ và $$B$$ ngồi cạnh nhau, $$C$$ và $$D$$ ngồi hai chỗ còn lại thì mỗi người ngồi giữa hai người quen nhau.

**Bài 5.** Cho hình vuông $$ABCD$$. Gọi $$E$$ là trung điểm của cạnh $$BC$$, $$F$$ là hình chiếu vuông góc của $$D$$ trên $$AE$$, $$G$$ là trung điểm của $$DF$$, $$I$$ là giao điểm của $$BF$$ và $$CG$$. Tính số đo của góc $$BIC$$.

*Lời giải.* Gọi $$K$$ là giao điểm của $$AB$$ và $$DF$$, $$H$$ là hình chiếu vuông góc của $$B$$ trên $$AE$$.

<figure class="ttt-figure">
  <img src="/public/ttt/277/figures/29-goc-olympic-ki-85-fig1.svg" alt="Hình minh họa Bài 5 Góc Olympic Kì 85">
  <figcaption>Hình vẽ minh họa Bài 5 (Kết quả Kì 85): tính số đo góc \(\widehat{BIC} = 45^\circ\).</figcaption>
</figure>

$$\triangle ADK = \triangle BAE$$ (g.c.g) nên $$AK = BE = BK$$.

Mặt khác $$FK \parallel BH$$ nên $$AF = HF$$.

$$\triangle BHE = \triangle AFK$$ (cạnh huyền-góc nhọn) nên $$BH = AF = HF$$, suy ra $$\widehat{BFH} = 45^\circ$$.

$$\triangle DFA = \triangle AHB$$ (cạnh huyền-góc nhọn) nên $$DF = AH = 2BH$$, suy ra $$DG = BH$$.

$$\triangle CGD = \triangle AHB$$ (c.g.c) nên $$\widehat{CGD} = 90^\circ$$, suy ra $$CG \parallel AE$$.

Từ đó ta có $$\widehat{BIC} = \widehat{BFH} = 45^\circ$$.

**Nhận xét.** *Các bạn sau có lời giải tốt, được thưởng kì này: Nguyễn Thế Minh*, 8A1, THCS Nguyễn Đăng Đạo, Kinh Bắc; *Lê Nguyễn Ngọc Diệp*, 9A1, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**.

*NGUYỄN QUANG TUẤN*
