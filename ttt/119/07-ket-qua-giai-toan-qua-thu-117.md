---
layout: ttt_article
title: "Kết quả Thi giải toán qua thư (TTT2 số 117)"
slug: "07-ket-qua-giai-toan-qua-thu-117"
section: "Kết quả Giải toán qua thư"
author: "Nguyễn Anh Dũng, Nguyễn Ngọc Hân, Hoàng Trọng Hảo, Cao Văn Dũng, Nguyễn Minh Hà"
issue: 119
month: 1
year: 2013
magazine_pages: "12–14"
lang: vi
permalink: /ttt/119/07-ket-qua-giai-toan-qua-thu-117/
---

**Bài 1(117).** Tìm chữ số tận cùng của $$A = 1 + 2^5 + 3^5 + \dots + 2012^5 - 5(1 + 2^3 + 3^3 + \dots + 2012^3)$$.

**Lời giải.** *(Nguyễn Anh Dũng)* Ta có $$n^5 - 5n^3 + 4n = n(n^4 - 5n^2 + 4) = (n - 2)(n - 1)n(n + 1)(n + 2)$$ là tích của $$5$$ số tự nhiên liên tiếp nên luôn chia hết cho $$10$$ (có tận cùng bằng $$0$$). Do đó:

$$A = (1^5 - 5\cdot 1^3 + 4\cdot 1) + (2^5 - 5\cdot 2^3 + 4\cdot 2) + \dots + (2012^5 - 5\cdot 2012^3 + 4\cdot 2012) - 4(1 + 2 + \dots + 2012) = B - C,$$

với $$B$$ có tận cùng bằng $$0$$. Vì $$C = 4\cdot \dfrac{2012 \cdot 2013}{2} = 2\cdot 2013 \cdot 2012$$ có chữ số tận cùng bằng $$2$$ nên $$A$$ có chữ số tận cùng bằng $$8$$.

---

**Bài 2(117).** Cho $$a, b, c$$ là các số thực dương thỏa mãn $$a^3 + b^3 + c^3 = (a+b-c)^3 + (a-b+c)^3 + (-a+b+c)^3$$. Chứng minh rằng $$a = b = c$$.

**Lời giải.** *(Nguyễn Ngọc Hân)* Khai triển vế phải và rút gọn ta được:

$$a^3 + b^3 + c^3 = a^3 + b^3 + c^3 + 3a^2b + 3ab^2 + 3a^2c + 3c^2a + 3b^2c + 3c^2b - 18abc$$

$$\iff a^2b + ab^2 + a^2c + c^2a + b^2c + c^2b - 6abc = 0 \iff a(b - c)^2 + b(a - c)^2 + c(a - b)^2 = 0.$$

Vì $$a, b, c > 0$$ nên đẳng thức xảy ra khi và chỉ khi $$a = b = c$$.

---

**Bài 3(117).** Tìm $$m$$ để hệ phương trình sau có nghiệm duy nhất:

$$\begin{cases}x^2 - 2(m+3)x + m^2 + 6m + 5 = 0 \quad (1) \\ x^4 - 10x^2 + 9 < 0. \quad (2)\end{cases}$$

**Lời giải.** *(Hoàng Trọng Hảo)* Đặt $$x^2 = t \ge 0$$. Bất phương trình $$(2)$$ trở thành $$t^2 - 10t + 9 < 0 \iff 1 < t < 9 \iff -3 < x < -1$$ hoặc $$1 < x < 3$$ (3).

Phương trình $$(1)$$ tương đương $$(x - m - 1)(x - m - 5) = 0 \iff x_1 = m + 1$$ hoặc $$x_2 = m + 5$$.

Vì $$x_2 - x_1 = 4$$ (lớn hơn độ dài mỗi khoảng nghiệm trong $$(3)$$), hệ có nghiệm duy nhất khi và chỉ khi có đúng một trong hai nghiệm $$x_1, x_2$$ thỏa mãn $$(3)$$:

$$1 < m + 1 < 3 \quad \text{hoặc} \quad -3 < m + 5 < -1 \iff 0 < m < 2 \quad \text{hoặc} \quad -8 < m < -6.$$

---

**Bài 4(117).** Cho $$a, b, c > 0$$. Chứng minh rằng

$$\sqrt{\frac{2a}{a+b}} + \sqrt{\frac{2b}{b+c}} + \sqrt{\frac{2c}{c+a}} \ge \frac{(a+b+c)^2}{a^2+b^2+c^2}.$$

**Lời giải.** *(Cao Văn Dũng)* Áp dụng bất đẳng thức Côsi cho mẫu số:

$$\sqrt{\frac{2a}{a+b}} = \frac{2a}{\sqrt{2a(a+b)}} \ge \frac{4a}{3a+b} = \frac{4a^2}{3a^2 + ab}.$$

Tương tự cho hai số hạng còn lại rồi cộng theo vế và áp dụng bất đẳng thức Bunhiacốpxki:

$$\sum \sqrt{\frac{2a}{a+b}} \ge 4\sum \frac{a^2}{3a^2 + ab} \ge \frac{4(a+b+c)^2}{3(a^2+b^2+c^2) + ab + bc + ca} \ge \frac{(a+b+c)^2}{a^2+b^2+c^2}$$

(vì $$ab + bc + ca \le a^2 + b^2 + c^2$$). Dấu bằng xảy ra khi $$a = b = c$$.

---

**Bài 5(117).** Cho tam giác $$ABC$$ và điểm $$M$$ nằm trong tam giác. Gọi $$H, K, L$$ theo thứ tự là hình chiếu vuông góc của $$M$$ trên $$BC, CA, AB$$. Các đường thẳng $$h, k, l$$ theo thứ tự qua $$A, B, C$$ và vuông góc với $$KL, LH, HK$$. Chứng minh rằng $$h, k, l$$ đồng quy.

![Bài 5 Giải toán qua thư 117](/public/ttt/119/figures/fig-07-gtqt-b5.svg)

**Lời giải.** *(Nguyễn Minh Hà)* Gọi $$A_1, B_1, C_1$$ thứ tự là điểm đối xứng của $$M$$ qua $$BC, CA, AB$$. Khi đó $$K, L$$ là trung điểm của $$MB_1, MC_1$$ nên $$KL \parallel B_1C_1$$, suy ra $$h \perp B_1C_1$$. Mặt khác $$AB_1 = AM = AC_1$$ nên $$h$$ là đường trung trực của đoạn $$B_1C_1$$. Tương tự $$k, l$$ là đường trung trực của $$C_1A_1, A_1B_1$$. Vì $$A_1, B_1, C_1$$ không thẳng hàng nên $$h, k, l$$ đồng quy. *(Lời giải ngắn gọn nhất: Lê Văn Thịnh, 9A, THCS Gia Bình, Bắc Ninh).*

---

**Bài 6(117).** Cho tam giác $$ABC$$ vuông cân tại $$A$$, đường phân giác trong $$BE$$. Chứng minh rằng $$CE = 2r$$, với $$r$$ là bán kính đường tròn nội tiếp tam giác $$ABC$$.

![Bài 6 Giải toán qua thư 117](/public/ttt/119/figures/fig-07-gtqt-b6.svg)

**Lời giải.** Gọi $$I$$ là tâm đường tròn nội tiếp $$\triangle ABC$$. Kẻ $$AH \perp BC$$. Ta có $$IH = r$$ và $$\widehat{AIE} = \frac{1}{2}(\widehat{A} + \widehat{B}) = 45^\circ + \frac{1}{2}\widehat{B} = \widehat{AEI}$$, suy ra $$\triangle AIE$$ cân tại $$A$$ nên $$AI = AE$$. Áp dụng tính chất đường phân giác trong $$\triangle ABH$$ và $$\triangle BAC$$:

$$\frac{IH}{IA} = \frac{BH}{BA}, \qquad \frac{EC}{EA} = \frac{BC}{BA}.$$

Vì $$\triangle ABC$$ vuông cân tại $$A$$ nên $$BC = 2BH$$, suy ra $$EC = 2IH = 2r$$.
