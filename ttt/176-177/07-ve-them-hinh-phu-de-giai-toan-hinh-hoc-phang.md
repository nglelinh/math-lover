---
layout: ttt_article
title: "Vẽ thêm hình phụ để giải toán hình học phẳng"
issue: "176-177"
section: "Học ra sao? Giải toán thế nào?"
author: "Hà Văn Nhân (GV. THCS Hoằng Xuân, Hoằng Hóa, Thanh Hóa)"
pages: "7-10"
order: 70
---

*Trong bài viết này tôi xin giới thiệu một số phương pháp để giải toán hình học bằng cách vẽ thêm yếu tố phụ.*

## 1. Vẽ thêm trung điểm, vẽ thêm đoạn thẳng bằng đoạn thẳng cho trước

**Bài toán 1.** Cho tam giác $$ABC$$ có $$BC = 2AB$$, $$M$$ là trung điểm của $$BC$$, $$D$$ là trung điểm của $$BM$$. Chứng minh rằng $$AD = \frac{1}{2} AC$$.

*Lời giải.*

**Cách 1.**

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/ve-them-hinh-phu-de-giai-toan-hinh-hoc-phang-fig1.svg" alt="Bài toán 1 Cách 1 — Lấy trung điểm F của AC">
  <figcaption>Hình vẽ Bài toán 1 — Cách 1</figcaption>
</figure>

Gọi $$F$$ là trung điểm của $$AC$$. $$\Rightarrow FC = \frac{1}{2} AC$$. $$(1)$$

Ta có $$FM = \frac{1}{2} AB = BD$$; $$MC = AB$$.

Do đó $$\triangle ADB = \triangle CFM$$ (c.g.c). $$(2)$$

Từ $$(1)$$ và $$(2)$$ $$\Rightarrow AD = FC = \frac{1}{2} AC$$ (đpcm).

*Nhận xét.* Nhờ vẽ thêm trung điểm $$F$$ của $$AC$$ mà ta tạo nên tam giác mới và dựa vào tính chất đường trung bình của tam giác để chứng minh $$\triangle ADB = \triangle CFM$$, từ đó dẫn đến $$AD = \frac{1}{2} AC$$ thông qua đoạn thẳng trung gian $$FC$$. Giờ ta đặt vấn đề, nếu không vẽ thêm trung điểm của $$AC$$ mà vẽ thêm trung điểm của $$AB$$ thì sao?

**Cách 2.**

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/ve-them-hinh-phu-de-giai-toan-hinh-hoc-phang-fig2.svg" alt="Bài toán 1 Cách 2 — Lấy trung điểm F của AB">
  <figcaption>Hình vẽ Bài toán 1 — Cách 2</figcaption>
</figure>

Gọi $$F$$ là trung điểm của $$AB$$. $$\Rightarrow MF = \frac{1}{2} AC$$. $$(1)$$

Ta có $$\triangle ADB = \triangle MFB$$ (c.g.c) $$\Rightarrow AD = MF$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ $$\Rightarrow AD = \frac{1}{2} AC$$ (đpcm).

*Nhận xét.* Ta cũng có thể vẽ thêm đoạn thẳng bằng đoạn thẳng cho trước.

**Cách 3.**

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/ve-them-hinh-phu-de-giai-toan-hinh-hoc-phang-fig3.svg" alt="Bài toán 1 Cách 3 — Lấy K đối xứng với A qua D">
  <figcaption>Hình vẽ Bài toán 1 — Cách 3</figcaption>
</figure>

Trên tia đối của tia $$DA$$ lấy điểm $$K$$ sao cho $$D$$ là trung điểm của $$AK$$.

Ta có $$AK = 2AD$$ $$(1)$$; tứ giác $$ABKM$$ là hình bình hành.

Suy ra $$\triangle ABK = \triangle CMA$$ (c.g.c) $$\Rightarrow AK = CA$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ $$\Rightarrow 2AD = AC \Rightarrow AD = \frac{1}{2} AC$$ (đpcm).

**Cách 4.** Trên tia đối của tia $$AB$$ lấy điểm $$K$$ sao cho $$A$$ là trung điểm của $$BK$$.

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/ve-them-hinh-phu-de-giai-toan-hinh-hoc-phang-fig4.svg" alt="Bài toán 1 Cách 4 — Lấy K đối xứng với B qua A">
  <figcaption>Hình vẽ Bài toán 1 — Cách 4</figcaption>
</figure>

Khi đó $$AD$$ là đường trung bình của $$\triangle BMK$$, suy ra $$MK = 2AD$$. $$(1)$$

Ta có $$\triangle AMK = \triangle MAC$$ (c.g.c) $$\Rightarrow MK = AC$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ $$\Rightarrow 2AD = AC \Rightarrow AD = \frac{1}{2} AC$$ (đpcm).

## 2. Vẽ thêm đường vuông góc

**Bài toán 2.** Cho $$M$$ là một điểm bất kì thuộc miền trong của hình chữ nhật $$ABCD$$. Chứng minh rằng

$$MA^2 + MC^2 = MB^2 + MD^2.$$

*Nhận xét.* Từ đẳng thức cần chứng minh ta liên hệ đến định lí Pythagore. Vì vậy vẽ đường phụ qua $$M$$ vuông góc với $$AB$$ tại $$E$$ và cắt $$DC$$ tại $$F$$. Ta có $$MF \perp DC$$. Từ đó tạo ra các tam giác vuông $$EAM, FMC, EBM, FMD$$ và hai hình chữ nhật $$AEFD, EBCF$$. Dựa vào định lí Pythagore ta có các hệ thức sẽ giúp ta tìm ra lời giải của bài toán.

*Lời giải.*

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/ve-them-hinh-phu-de-giai-toan-hinh-hoc-phang-fig5.svg" alt="Hình chữ nhật ABCD với điểm M bên trong và đường vuông góc EF qua M">
  <figcaption>Hình vẽ Bài toán 2</figcaption>
</figure>

Từ $$M$$ kẻ $$ME \perp AB$$, $$E \in AB$$, $$EM$$ cắt $$DC$$ tại $$F$$.

Tứ giác $$AEFD$$ là hình chữ nhật nên $$EA = FD$$. Tứ giác $$EBCF$$ là hình chữ nhật nên $$EB = FC$$.

Áp dụng định lí Pythagore vào các tam giác vuông $$EAM, FMC, EBM, FMD$$ ta có:

$$MA^2 = EM^2 + EA^2; \quad MC^2 = FM^2 + FC^2; \quad MB^2 = EM^2 + EB^2; \quad MD^2 = FM^2 + FD^2.$$

Do đó $$MA^2 + MC^2 = EM^2 + EA^2 + FM^2 + FC^2$$; $$MB^2 + MD^2 = EM^2 + EB^2 + FM^2 + FD^2$$.

Mà $$EA = FD$$; $$FC = EB$$. Suy ra $$MA^2 + MC^2 = MB^2 + MD^2$$.

*Chúng ta hãy nghĩ xem trường hợp $$M$$ nằm ngoài hình chữ nhật thì hệ thức trên có còn đúng không?*

**Bài toán 3.** Cho $$\triangle ABC$$ cân tại $$A$$, gọi $$I$$ là giao điểm của các đường phân giác trong của tam giác. Biết $$IA = 2\sqrt{5}\text{ cm}$$, $$IB = 3\text{ cm}$$. Tính độ dài $$AB$$.

*Lời giải.* Từ $$A$$ kẻ đường vuông góc với $$AB$$ cắt $$BI$$ tại $$K$$.

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/ve-them-hinh-phu-de-giai-toan-hinh-hoc-phang-fig6.svg" alt="Tam giác ABC cân tại A với tâm nội tiếp I, AK vuông góc AB cắt BI tại K và AH vuông góc BK">
  <figcaption>Hình vẽ Bài toán 3</figcaption>
</figure>

Ta có $$\widehat{B_2} + \widehat{I_2} = \widehat{B_1} + \widehat{I_1} = 90^\circ$$.

Lại có $$\widehat{B_2} + \widehat{K_1} = 90^\circ$$. Từ đó suy ra $$\widehat{K_1} = \widehat{I_2}$$.

Vậy $$\triangle AIK$$ cân tại $$A$$. Nên $$AK = AI = 2\sqrt{5}\text{ cm}$$.

Kẻ $$AH \perp BK$$ ($$H \in BK$$). Đặt $$HK = x \Rightarrow HI = x$$ và $$BK = 2x + 3$$.

Vì $$\triangle ABK$$ vuông tại $$A$$ nên

$$AK^2 = HK \cdot BK \Leftrightarrow (2\sqrt{5})^2 = x(2x + 3) \Leftrightarrow 2x^2 + 3x - 20 = 0 \Leftrightarrow x_1 = 2,5; \ x_2 = -4.$$

Vì $$\triangle ABK$$ vuông tại $$A$$ nên

$$AB^2 = BH \cdot BK = 5,5(5 + 3) = 44 \Rightarrow AB = 2\sqrt{11}\text{ (cm)}.$$

*Nhận xét.* Nhờ tạo ra tam giác vuông và đưa đoạn thẳng cần tính $$AB$$ trở thành một cạnh của tam giác vuông để tính độ dài các cạnh của nó. Từ đó tính được độ dài $$AB$$. Thông qua hệ thức lượng trong tam giác vuông, lập được mối liên hệ giữa độ dài đã biết với độ dài cần tính giúp ta giải được bài toán.

*Chú ý.* Cần biết kết hợp và sử dụng kiến thức đại số vào giải các bài toán hình học.

**Bài toán 4.** Cho đường tròn $$(O; R)$$, hai dây cung $$AB$$ và $$CD$$ ($$AB > CD$$). Hai đường thẳng $$AB$$ và $$CD$$ cắt nhau tại $$M$$. Chứng minh rằng

$$MA + MB > MC + MD. \quad (1)$$

*Nhận xét.* Vì $$AB > CD$$ nên để chứng minh $$(1)$$ ta nghĩ đến đường phụ $$OH \perp AB$$ và $$OK \perp CD$$ ($$H \in AB, K \in CD$$).

*Lời giải.* Kẻ $$OH \perp AB$$, $$OK \perp CD$$ ($$H \in AB, K \in CD$$).

Vì $$AB > CD$$ nên $$OH < OK$$ và $$BH > DK$$.

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/ve-them-hinh-phu-de-giai-toan-hinh-hoc-phang-fig7.svg" alt="Đường tròn (O; R) với hai dây AB > CD cắt nhau ngoài đường tròn tại M">
  <figcaption>Hình vẽ Bài toán 4</figcaption>
</figure>

Áp dụng định lí Pythagore vào hai tam giác vuông $$MHO$$ và $$MKO$$ ta được $$MH > MK$$.

Lại có $$MA + MB = MH + HA + MB = 2MH$$. Tương tự ta có $$MC + MD = 2MK$$.

Suy ra $$MA + MB > MC + MD$$.

## 3. Kẻ đường thẳng song song

**Bài toán 5.** Gọi $$M, N$$ lần lượt là trung điểm của hai đoạn thẳng cắt nhau $$AC$$ và $$BD$$. Đường thẳng $$MN$$ cắt $$BC$$ và $$AD$$ lần lượt ở $$P$$ và $$Q$$. Chứng minh rằng

$$\frac{PB}{PC} = \frac{QD}{QA}.$$

*Lời giải.*

**Cách 1.** Từ $$B$$ và $$D$$ kẻ các đường thẳng song song với $$AC$$ cắt $$MN$$ lần lượt tại $$E$$ và $$F$$.

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/ve-them-hinh-phu-de-giai-toan-hinh-hoc-phang-fig8.svg" alt="Bài toán 5 Cách 1 — Kẻ BE và DF song song với AC">
  <figcaption>Hình vẽ Bài toán 5 — Cách 1</figcaption>
</figure>

Ta có $$\triangle PBE \sim \triangle PCM \Rightarrow \frac{PB}{PC} = \frac{BE}{CM}$$. $$(1)$$

Ta có $$\triangle QDF \sim \triangle QAM \Rightarrow \frac{QD}{QA} = \frac{DF}{AM}$$. $$(2)$$

$$\triangle NBE = \triangle NDF$$ (g.c.g) $$\Rightarrow BE = DF$$. $$(3)$$

Mặt khác $$CM = AM$$. $$(4)$$

Từ $$(1), (2), (3)$$ và $$(4)$$ $$\Rightarrow \frac{PB}{PC} = \frac{QD}{QA}$$ (đpcm).

*Nhận xét.* Nhờ vẽ thêm các đường thẳng song song mà trong hình vẽ xuất hiện các cặp đoạn thẳng tỉ lệ với các cặp đoạn thẳng được nêu trong đề bài. Phương pháp vẽ đường thẳng song song là phương pháp thường dùng để vận dụng định lí Thales, tam giác đồng dạng trong chứng minh hệ thức của các đoạn thẳng. Vì $$AC$$ và $$BD$$ có vai trò như nhau nên ta cũng có thể vẽ các đường thẳng song song với $$BD$$ từ $$A$$ và $$C$$ *(hình vẽ)* và chứng minh tương tự như cách 1.

**Cách 2.** Từ $$A$$ và $$C$$ kẻ các đường thẳng song song với $$BD$$, cắt $$MN$$ lần lượt tại $$F$$ và $$E$$. *(Bạn đọc tự chứng minh)*

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/ve-them-hinh-phu-de-giai-toan-hinh-hoc-phang-fig9.svg" alt="Bài toán 5 Cách 2 — Kẻ từ A và C song song với BD">
  <figcaption>Hình vẽ Bài toán 5 — Cách 2</figcaption>
</figure>

**Bài toán 6.** Cho hình thang $$ABCD$$ ($$AB \parallel DC$$) có đường cao $$BH$$ bằng $$4\text{ cm}$$, đường chéo $$BD = 5\text{ cm}$$, hai đường chéo $$AC$$ và $$BD$$ vuông góc với nhau. Tính diện tích hình thang $$ABCD$$.

*Nhận xét.* Vì hình thang $$ABCD$$ có hai đường chéo vuông góc nên để tính diện tích hình thang ta chỉ cần tính độ dài $$AC$$. Nhận thấy rằng đường phụ $$BE \parallel AC$$, $$E \in DC$$ sẽ giúp ta tính được $$AC$$.

*Lời giải.*

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/ve-them-hinh-phu-de-giai-toan-hinh-hoc-phang-fig10.svg" alt="Hình thang ABCD có AC vuông góc BD và đường phụ BE song song AC">
  <figcaption>Hình vẽ Bài toán 6</figcaption>
</figure>

Từ $$B$$ kẻ $$BE$$ song song với $$AC$$ ($$E \in DC$$). $$\Rightarrow$$ Tứ giác $$ABEC$$ là hình bình hành. $$\Rightarrow AC = BE$$ và tam giác $$BDE$$ vuông tại $$B$$.

Do đó ta có

$$\frac{1}{BH^2} = \frac{1}{BD^2} + \frac{1}{BE^2} \Rightarrow BE = \sqrt{\frac{BD^2 \cdot BH^2}{BD^2 - BH^2}} = \frac{20}{3}\text{ (cm)} \Rightarrow AC = BE = \frac{20}{3}\text{ (cm)}.$$

Vậy $$S_{ABCD} = \frac{1}{2} AC \cdot BD = \frac{50}{3}\text{ (cm}^2\text{)}$$.

## 4. Vẽ thêm đường phân giác

**Bài toán 7.** Cho tam giác $$ABC$$ nhọn, nội tiếp trong đường tròn $$(O; R)$$, $$AH$$ là đường cao. Chứng minh rằng $$\widehat{BAC}$$ và $$\widehat{HAO}$$ có cùng một tia phân giác.

*Lời giải.* Vẽ tia phân giác $$Ax$$ của $$\widehat{HAO}$$, vẽ đường kính $$AD$$ của đường tròn $$(O; R)$$.

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/ve-them-hinh-phu-de-giai-toan-hinh-hoc-phang-fig11.svg" alt="Tam giác nhọn ABC nội tiếp (O; R) với đường cao AH, đường kính AD và tia phân giác Ax">
  <figcaption>Hình vẽ Bài toán 7</figcaption>
</figure>

Ta sẽ chứng minh $$\widehat{BAH} = \widehat{DAC}$$.

Có $$\widehat{ACD} = 90^\circ$$ (góc nội tiếp chắn nửa đường tròn) $$\Rightarrow \widehat{DAC} + \widehat{ADC} = 90^\circ$$. $$(1)$$

Trong tam giác vuông $$AHB$$ có $$\widehat{BAH} + \widehat{ABH} = 90^\circ$$. $$(2)$$

Lại có $$\widehat{ABC} = \widehat{ADC}$$ (góc nội tiếp cùng chắn cung $$AC$$) hay $$\widehat{ABH} = \widehat{ADC}$$. $$(3)$$

Từ $$(1), (2), (3)$$ $$\Rightarrow \widehat{BAH} = \widehat{DAC}$$.

Vậy $$\widehat{BAC}$$ và $$\widehat{HAO}$$ có cùng một tia phân giác $$Ax$$.

## 5. Vẽ thêm đường kính của đường tròn

Trong một số bài toán hình học về đường tròn, nhiều khi vẽ đường phụ là đường kính của đường tròn làm xuất hiện yếu tố mới, từ đó tìm được lời giải dễ dàng hơn.

**Bài toán 8.** Cho tam giác $$ABC$$ có $$BC = a, AC = b, AB = c$$ nội tiếp đường tròn $$(O; R)$$, $$AH$$ là đường cao của tam giác $$ABC$$, $$AH = h_a$$. Chứng minh rằng $$bc = 2Rh_a$$.

*Lời giải.*

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/ve-them-hinh-phu-de-giai-toan-hinh-hoc-phang-fig12.svg" alt="Tam giác ABC nội tiếp đường tròn (O; R) với đường cao AH và đường kính AD">
  <figcaption>Hình vẽ Bài toán 8</figcaption>
</figure>

Vẽ đường kính $$AD$$ của đường tròn $$(O; R)$$.

Xét $$\triangle HBA$$ và $$\triangle CDA$$ có:

- $$\widehat{AHB} = \widehat{ACD} = 90^\circ$$.
- $$\widehat{ABH} = \widehat{ADC}$$ (góc nội tiếp cùng chắn cung $$AC$$).

Do đó $$\triangle HBA \sim \triangle CDA$$ (g.g) $$\Rightarrow \frac{AH}{AC} = \frac{AB}{AD} \Rightarrow AB \cdot AC = AD \cdot AH$$.

Vậy $$bc = 2Rh_a$$ (đpcm).

## Bài tập

**Bài 1.** Cho $$\triangle ABC$$ có $$AC > AB$$. Các điểm $$D$$ và $$E$$ theo thứ tự nằm trên các cạnh $$AB$$ và $$AC$$ sao cho $$BD = CE$$. Chứng minh rằng khi các điểm $$D, E$$ thay đổi vị trí (vẫn thỏa mãn điều kiện trên) thì đường trung trực của $$DE$$ luôn đi qua điểm cố định.

**Bài 2.** Cho $$\triangle ABC$$ vuông cân đỉnh $$A$$, $$M$$ là một điểm thuộc cạnh $$BC$$. Chứng minh rằng $$2MA^2 = MB^2 + MC^2$$.
