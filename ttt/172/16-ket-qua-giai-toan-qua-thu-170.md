---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 170)"
issue: "172"
section: "Giải toán qua thư"
author: "Phùng Kim Dung"
pages: "16–19"
order: 160
---

**Bài 1(170).** Hình tròn $$M$$ biểu diễn tập hợp của tất cả các số dạng $$2m$$, hình tròn $$N$$ biểu diễn tất cả các số dạng $$n^2$$, hình tròn $$P$$ biểu diễn tất cả các số dạng $$10^k$$, trong đó $$m, n, k$$ là các số nguyên dương. Số nào trong các số sau thuộc vào vùng tô đậm.

<figure class="ttt-figure">
  <img src="/public/ttt/172/figures/ket-qua-giai-toan-qua-thu-170-fig1.svg" alt="Biểu đồ Venn gồm 3 hình tròn M, N, P với phần giao chung của cả ba hình tròn được tô đậm">
  <figcaption>Biểu đồ Venn ba tập hợp \(M, N, P\) với vùng giao chung tô đậm.</figcaption>
</figure>

A. $$2$$ &emsp; B. $$4$$ &emsp; C. $$10$$ &emsp; D. $$25$$ &emsp; E. $$100$$

**Lời giải.** Số thuộc tập hợp $$M$$ là số chẵn, số thuộc tập hợp $$N$$ là số chính phương, số thuộc tập hợp $$P$$ là số lũy thừa của $$10$$. Số thuộc vùng gạch chéo phải thỏa mãn cả $$3$$ tính chất trên nên số đó là $$100$$. Đáp án là E.

**Nhận xét.** Đây là bài toán phù hợp với chương trình lớp 6 nên rất nhiều bạn tham gia giải và giải đúng. Các bạn sau trình bày đẹp hơn cả: *Nguyễn Thị Diễm Quỳnh*, 6A3, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Trọng Đức*, 7C, THCS Cao Xuân Huy, Diễn Châu, **Nghệ An**; *Hoàng Vũ Nghị*, 7C, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Lê Đức Chính*, 6B, THCS Nhữ Bá Sỹ, thị trấn Bút Sơn, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Huỳnh Ngọc Anh*, 6A, *Võ Linh Kiều*, 7B, THCS Nguyễn Chí Thanh, Hòa Xuân, Đông Hòa, **Phú Yên**; *Nguyễn Thảo Linh*, 7A1, THCS Hồng Bàng, Q. Hồng Bàng, **Hải Phòng**; *Vũ Thị Thanh Hiền*, 6A1, THCS chất lượng cao Mai Sơn, **Sơn La**.

**PHÙNG KIM DUNG**

---

**Bài 2(170).** Cho tam giác $$ABC$$ cân tại $$A$$. Dựng tam giác đều $$ABD$$ và dựng tam giác $$ACE$$ vuông cân tại $$A$$ ($$D$$ thuộc nửa mặt phẳng bờ $$AB$$ không chứa $$C$$ và $$E$$ thuộc nửa mặt phẳng bờ $$AC$$ không chứa $$B$$). Gọi $$O$$ là giao điểm của $$BE$$ và $$CD$$. Tính số đo góc $$BOC$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/172/figures/ket-qua-giai-toan-qua-thu-170-fig2.svg" alt="Hình vẽ Bài 2(170): tam giác cân ABC, tam giác đều ABD, tam giác vuông cân ACE, giao điểm O của BE và CD">
  <figcaption>Hình vẽ minh họa Bài 2(170), trường hợp \(0^\circ < \widehat{BAC} < 90^\circ\).</figcaption>
</figure>

- **TH1.** $$0^\circ < \widehat{BAC} < 90^\circ$$.

Gọi $$H$$ là trung điểm của $$BC$$; $$I, K$$ thứ tự là giao điểm của $$AH$$ với $$BE$$ và $$CD$$. Ta có $$\triangle KBC$$ cân tại $$K$$ nên $$\widehat{KBC} = \widehat{KCB} \Rightarrow \widehat{ABK} = \widehat{ACK}$$.

Mặt khác $$\triangle ACD$$ cân tại $$A$$ nên $$\widehat{ADK} = \widehat{ACK} \Rightarrow \widehat{ADK} = \widehat{ABK}$$.

Xét $$\triangle BDK$$ có $$\widehat{DBK} + \widehat{BDK} + \widehat{BKD} = 180^\circ$$

$$\Rightarrow 60^\circ + \widehat{ABK} + \widehat{BDK} + \widehat{BKD} = 180^\circ \Rightarrow \widehat{BKD} = 60^\circ.$$

Ta lại có $$\widehat{BKD} = \widehat{KBC} + \widehat{KCB} = 2\widehat{KCB} \Rightarrow \widehat{KCB} = 30^\circ$$. (1)

Vì $$\triangle ABE$$ cân tại $$A$$ nên $$\widehat{AEB} = \widehat{ABE} = \widehat{ACI}$$.

Do đó $$\widehat{CIE} = \widehat{CAE} = 90^\circ \Rightarrow \widehat{IBC} = 45^\circ$$. (2)

Từ (1) và (2) suy ra $$\widehat{BOC} = 180^\circ - \widehat{IBC} - \widehat{KCB} = 180^\circ - 45^\circ - 30^\circ = 105^\circ$$.

- **TH2.** $$\widehat{BAC} = 90^\circ$$ ($$B, O, A, E$$ thẳng hàng). *(Bạn đọc tự vẽ hình).*

Khi đó $$\widehat{DAC} = 90^\circ + 60^\circ = 150^\circ$$.

Suy ra $$\widehat{ADC} = \widehat{ACD} = \dfrac{180^\circ - 150^\circ}{2} = 15^\circ$$

$$\Rightarrow \widehat{BOC} = \widehat{OEC} + \widehat{OCE} = \widehat{OEC} + \widehat{OCA} + \widehat{ACE} = 45^\circ + 15^\circ + 45^\circ = 105^\circ.$$

- **TH3.** $$90^\circ < \widehat{BAC} < 180^\circ$$.

Lập luận tương tự TH1 ta có $$\widehat{BOC} = 105^\circ$$.

**Nhận xét.** Hầu hết các lời giải gửi về tòa soạn đều chỉ xét TH1. Các bạn sau có lời giải tốt: *Lê Tất Hoan*, 7D, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Mạnh Bình, Nguyễn Minh Tiến*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Huy Hoàng*, 7B, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Võ Linh Kiều*, 7B, THCS Nguyễn Chí Thanh, Đông Hòa, **Phú Yên**; *Nguyễn Thanh Hương*, 7$$^1$$, THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, **Khánh Hòa**; *Trần Phương Trâu*, 7A7, THCS Thốt Nốt, Q. Thốt Nốt, **Cần Thơ**.

*Hồ Quang Vinh*

### Bài 3(170)

Giải phương trình

$$x^3 + 3x^2 + 3x + 2 + \sqrt[3]{x^3 - 8x - 8} = 0. \quad (1)$$

*Lời giải.* Nhận xét thấy

$$2(x^3 + 3x^2 + 3x + 2) = (x^3 - 8x - 8) + (x^3 + 6x^2 + 12x + 8) + 2(x + 2) = (x^3 - 8x - 8) + (x + 2)^3 + 2(x + 2).$$

Đặt $$a = \sqrt[3]{x^3 - 8x - 8}$$ và $$b = x + 2$$.

Nhân hai vế của phương trình $$(1)$$ với $$2$$ và đặt ẩn số phụ ta được

$$a^3 + b^3 + 2b + 2a = 0. \quad (2)$$

Từ $$(2)$$ suy ra

$$(a + b)(a^2 - ab + b^2) + 2(a + b) = 0 \Rightarrow (a + b)(a^2 - ab + b^2 + 2) = 0. \quad (3)$$

Vì $$4(a^2 - ab + b^2 + 2) = 4a^2 - 4ab + b^2 + 3b^2 + 8 = (2a - b)^2 + 3b^2 + 8 > 0$$ nên từ phương trình $$(3)$$ suy ra $$a + b = 0$$

$$\begin{aligned}
\Rightarrow b = -a &\Rightarrow b^3 = -a^3 \\
&\Rightarrow x^3 + 6x^2 + 12x + 8 = -x^3 + 8x + 8 \\
&\Rightarrow 2x^3 + 6x^2 + 4x = 0 \\
&\Rightarrow 2x(x^2 + 3x + 2) = 0 \Rightarrow 2x(x + 1)(x + 2) = 0.
\end{aligned}$$

Từ đó phương trình $$(2)$$ có nghiệm $$x = 0$$, $$x = -1$$, $$x = -2$$.

Thử lại thì cả ba số $$0, -1, -2$$ đều thỏa mãn phương trình $$(1)$$.

Vậy phương trình $$(1)$$ có ba nghiệm là $$x = 0$$, $$x = -1$$, $$x = -2$$.

**Nhận xét.** Một số bạn giải dài hơn do không đặt ẩn phụ như trên. Một số bạn chia cho biểu thức mà chưa loại trừ trường hợp biểu thức đó có thể nhận giá trị bằng không. Các bạn sau có lời giải ngắn gọn: *Bùi Xuân Dưỡng*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Đình Quân, Chu Tuấn Nghĩa, Phan Thị Thảo Ngân*, 9C, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Nguyễn An Na, Lê Thị Hằng Nhi, Trần Thị Kim Oanh*, 8A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Đàm Ngọc Hiếu*, 9H, THCS Trần Hưng Đạo, Đông Hòa, **Phú Yên**.

*Nguyễn Việt Hải*

### Bài 4(170)

Cho $$a, b, c$$ là độ dài ba cạnh của một tam giác có tổng độ dài ba đường trung tuyến bằng $$1$$. Chứng minh rằng

$$\frac{4}{9} \le a^2 + b^2 + c^2 < \frac{2}{3}.$$

*Lời giải.* Giả sử tam giác $$ABC$$ có $$BC = a$$, $$CA = b$$, $$AB = c$$ và $$AM, BN, CP$$ là các đường trung tuyến thỏa mãn $$AM + BN + CP = 1$$.

Ta có đẳng thức

$$AM^2 + BN^2 + CP^2 = \frac{3}{4}(a^2 + b^2 + c^2)$$

*(bạn đọc có thể đọc chứng minh trên TTT2 số 119, tháng 1.2013).*

Theo bất đẳng thức tam giác, ta có $$AM < BN + CP$$, suy ra $$AM^2 < AM \cdot BN + AM \cdot CP$$.

Do đó

$$AM^2 + BN^2 + CP^2 < 2(AM \cdot BN + BN \cdot CP + CP \cdot AM)$$

hay

$$2(AM^2 + BN^2 + CP^2) < (AM + BN + CP)^2 = 1$$

$$\Rightarrow 2 \cdot \frac{3}{4}(a^2 + b^2 + c^2) < 1 \Rightarrow a^2 + b^2 + c^2 < \frac{2}{3}. \quad (1)$$

Mặt khác, ta lại có

$$\frac{3}{4}(a^2 + b^2 + c^2) = AM^2 + BN^2 + CP^2 \ge \frac{(AM + BN + CP)^2}{3} = \frac{1}{3} \Rightarrow a^2 + b^2 + c^2 \ge \frac{4}{9}. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\frac{4}{9} \le a^2 + b^2 + c^2 < \frac{2}{3}$$.

Đẳng thức xảy ra khi $$AM = BN = CP$$ hay $$ABC$$ là tam giác đều.

**Nhận xét.** Đây là bài toán khó nên ít bạn tham gia giải bài. Các bạn sau có lời giải tốt: *Bùi Bích Thảo*, 9B, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Vũ Hải Sơn*, 8A, THCS Kiến Quốc, Kiến Thụy, **Hải Phòng**; *Đàm Ngọc Hiếu*, 9H, THCS Trần Hưng Đạo, Đông Hòa, **Phú Yên**.

*Cao Văn Dũng*

### Bài 5(170)

Một hình hộp chữ nhật có độ dài các cạnh là các số tự nhiên đo theo xăng-ti-mét và có thể tích là $$25102015\text{ cm}^3$$. Hỏi có thể tìm được ba hình vuông với tổng diện tích là $$25102015\text{ cm}^2$$ và độ dài cạnh của chúng bằng độ dài các cạnh khác nhau của hình hộp chữ nhật đã cho hay không?

*Lời giải.* Gọi các cạnh của hình hộp chữ nhật là $$a, b, c\text{ (cm)}$$ ($$a, b, c \in \mathbb{N}^*$$).

Vì thể tích của hình hộp chữ nhật là $$25102015\text{ cm}^3$$ nên $$a \cdot b \cdot c = 25102015$$.

Mà $$25102015$$ là số lẻ nên $$a, b, c$$ đều là các số lẻ.

Suy ra $$a^2, b^2, c^2$$ chia cho $$8$$ đều dư $$1$$. Do đó $$a^2 + b^2 + c^2$$ chia cho $$8$$ dư $$3$$. $$(1)$$

Giả sử tồn tại $$a, b, c$$ thỏa mãn $$a^2 + b^2 + c^2 = 25102015$$.

Mà $$25102015$$ chia cho $$8$$ dư $$7$$ nên $$a^2 + b^2 + c^2$$ chia cho $$8$$ dư $$7$$ (mâu thuẫn với $$(1)$$).

Do đó điều giả sử là sai. Vậy không thể tìm được ba hình vuông thỏa mãn yêu cầu đề bài.

**Nhận xét.** Có nhiều học sinh gửi bài đến tòa soạn, trong đó có nhiều học sinh lớp 6, 7, 8 có lời giải đúng. Các lời giải chủ yếu sử dụng đồng dư, tính chất số chính phương lẻ chia 8 luôn có dư 1 hay số chính phương chia 3 dư 0 hoặc 1. Các bạn sau có lời giải tốt và ngắn gọn: *Nguyễn Hữu Trung Kiên, Vũ Linh Chi, Nguyễn Thu Hiền*, 9A3; *Nguyễn Thị Khánh Linh*, 8A2; *Nguyễn Chí Công*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Đình Quân, Phan Thị Thảo Ngân, Chu Tuấn Nghĩa*, 9C, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Trần Quang Tài*, 8A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Đàm Quang Anh*, 8E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Khắc Minh Nghĩa*, 6B, THPT chuyên Hà Nội - Amsterdam, Q. Cầu Giấy, **Hà Nội**.

*Trịnh Hoài Dương*

### Bài 6(170)

Cho tam giác $$ABC$$ với $$J$$ là giao điểm của các đường phân giác trong $$BB_1$$ và $$CC_1$$. Đường thẳng $$B_1C_1$$ cắt đường tròn ngoại tiếp tam giác $$ABC$$ tại $$M$$ và $$N$$. Gọi $$R$$ và $$r$$ thứ tự là bán kính đường tròn ngoại tiếp các tam giác $$ABC$$ và $$MNJ$$. Tính tỉ số $$\frac{r}{R}$$.

*Lời giải.* Trong lời giải này, kí hiệu $$R[XYZ]$$ chỉ bán kính đường tròn ngoại tiếp tam giác $$XYZ$$.

Gọi $$B_0, C_0$$ theo thứ tự là giao điểm thứ hai của $$BJ, CJ$$ và đường tròn ngoại tiếp tam giác $$ABC$$; $$B_2, C_2$$ theo thứ tự là giao điểm của $$BJ, CJ$$ và đường thẳng qua $$A$$ vuông góc với $$AJ$$. Giả sử $$M$$ thuộc cung nhỏ $$\widehat{AC}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/172/figures/cont-19-fig1.svg" alt="Hình vẽ lời giải Bài 6(170) với tam giác ABC, tâm nội tiếp J và hai đường tròn ngoại tiếp">
  <figcaption>Hình vẽ lời giải Bài 6(170)</figcaption>
</figure>

Ta có $$\widehat{AB_0C_0} = \widehat{ACC_0} = \widehat{BCC_0} = \widehat{BB_0C_0} = \widehat{JB_0C_0}$$.

Tương tự $$\widehat{AC_0B_0} = \widehat{JC_0B_0}$$.

Suy ra $$\triangle AB_0C_0 = \triangle JB_0C_0$$ (g.c.g).

Do đó $$B_0C_0$$ là trung trực của $$AJ$$, từ đó $$B_0C_0 \perp AJ$$.

Kết hợp với $$B_2C_2 \perp AJ$$, suy ra $$B_0C_0 \parallel B_2C_2$$.

Vậy $$B_0C_0$$ là đường trung bình của tam giác $$JB_2C_2$$.

Do đó $$2R = 2R[AB_0C_0] = 2R[JB_0C_0] = R[JB_2C_2]$$. $$(1)$$

Vì $$B_0C_0 \parallel B_2C_2$$ nên $$\widehat{AB_2J} = \widehat{C_0B_0B} = \widehat{C_0CB} = \widehat{ACJ}$$.

Do đó tứ giác $$AJCB_2$$ nội tiếp. Suy ra $$B_1J \cdot B_1B_2 = B_1A \cdot B_1C$$.

Kết hợp với $$B_1A \cdot B_1C = B_1M \cdot B_1N$$ suy ra $$B_1J \cdot B_1B_2 = B_1M \cdot B_1N$$.

Do đó tứ giác $$B_2MJN$$ nội tiếp. Tương tự tứ giác $$C_2NJM$$ nội tiếp.

Suy ra ngũ giác $$B_2MJNC_2$$ nội tiếp.

Do đó $$r = R[JMN] = R[JB_2C_2]$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\frac{r}{R} = 2$$.

**Nhận xét.** Bài toán này khó, không có bạn nào có lời giải đúng.

*Nguyễn Minh Hà*

---

### Được thưởng kì này — Thi giải toán qua thư

*Lê Tất Hoan*, 7D, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Lê Đức Chính*, 6B, THCS Nhữ Bá Sỹ, thị trấn Bút Sơn, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Huỳnh Ngọc Anh*, 6A, THCS Nguyễn Chí Thanh, Hòa Xuân, Đông Hòa; *Đàm Ngọc Hiếu*, 9H, THCS Trần Hưng Đạo, Đông Hòa, **Phú Yên**; *Vũ Hải Sơn*, 8A, THCS Kiến Quốc, Kiến Thụy, **Hải Phòng**; *Nguyễn Mạnh Bình, Nguyễn Minh Tiến*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Vũ Thị Thanh Hiền*, 6A1, THCS chất lượng cao Mai Sơn, **Sơn La**; *Nguyễn Thanh Hương*, 7$$^1$$, THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, **Khánh Hòa**; *Trần Phương Trâu*, 7A7, THCS Thốt Nốt, Q. Thốt Nốt, **Cần Thơ**; *Bùi Xuân Dưỡng*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Đình Quân, Phan Thị Thảo Ngân, Chu Tuấn Nghĩa*, 9C, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Trần Thị Kim Oanh*, 8A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Khắc Minh Nghĩa*, 6B, THPT chuyên Hà Nội - Amsterdam, Q. Cầu Giấy, **Hà Nội**.
