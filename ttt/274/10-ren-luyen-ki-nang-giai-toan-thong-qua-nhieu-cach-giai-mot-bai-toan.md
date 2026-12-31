---
layout: ttt_article
title: "Rèn luyện kĩ năng giải toán thông qua nhiều cách giải một bài toán"
issue: "274"
month: 12
year: 2025
lang: vi
section: "Dạy - Học (Chương trình Giáo dục Phổ thông mới - Chương trình 2018)"
author: "Trần Quốc Luật, Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
pages: "10-13"
order: 10
permalink: /ttt/274/10-ren-luyen-ki-nang-giai-toan-thong-qua-nhieu-cach-giai-mot-bai-toan/
---

Trong đề thi học sinh giỏi môn Toán 9, Thành phố Hồ Chí Minh năm học 2022-2023 có một bài toán thú vị như sau: Cho tam giác nhọn $$ABC$$ có $$\widehat{A} = 2\widehat{B}$$. Chứng minh $$a^2 = b^2 + bc$$ với $$a = BC, b = CA, c = AB$$.

Trong bài viết này, chúng tôi sẽ đưa ra các cách tiếp cận để giải bài toán trên, qua đó hi vọng bạn đọc có thể học hỏi được nhiều ý tưởng suy nghĩ, tiếp cận trong việc tìm tòi lời giải của bài toán hình học.

### Cách 1

Trên tia đối của tia $$AC$$ lấy điểm $$D$$ sao cho $$AD = AB$$.

<figure class="ttt-figure">
  <img src="/public/ttt/274/figures/10-ren-luyen-ki-nang-giai-toan-fig1.svg" alt="Hình minh họa Cách 1">
  <figcaption>Hình 1: Lấy điểm \(D\) trên tia đối của tia \(AC\) sao cho \(AD = AB\).</figcaption>
</figure>

Tam giác $$ABD$$ cân tại $$A$$ nên ta có $$2\widehat{D} = \widehat{CAB} = 2\widehat{ABC}$$ hay $$\widehat{D} = \widehat{ABC}$$. Từ đó các tam giác $$CAB$$ và $$CBD$$ đồng dạng nên

$$CB^2 = CA \cdot CD = CA(CA + AD) = CA^2 + CA \cdot AD$$

hay $$a^2 = b^2 + bc$$.

### Cách 2

Trên tia đối của tia $$AB$$ lấy điểm $$E$$ sao cho $$AE = AC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/274/figures/10-ren-luyen-ki-nang-giai-toan-fig2.svg" alt="Hình minh họa Cách 2">
  <figcaption>Hình 2: Lấy điểm \(E\) trên tia đối của tia \(AB\) sao cho \(AE = AC\).</figcaption>
</figure>

Tam giác $$ACE$$ cân tại $$A$$ nên ta có $$2\widehat{E} = \widehat{CAB} = 2\widehat{B}$$ hay $$\widehat{E} = \widehat{B}$$. Từ đó $$EC = BC$$, các tam giác $$BCE$$ và $$CAE$$ đồng dạng nên

$$EC^2 = EA \cdot EB = EA(EA + AB)$$

hay

$$BC^2 = AC(AC + AB) = AC^2 + AC \cdot AB = b^2 + bc.$$

### Cách 3

Vẽ $$AF$$ là tia phân giác của góc $$BAC$$ ($$F \in BC$$). Khi đó $$\widehat{FAB} = \widehat{FAC} = \widehat{B} = \dfrac{1}{2}\widehat{BAC}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/274/figures/10-ren-luyen-ki-nang-giai-toan-fig3.svg" alt="Hình minh họa Cách 3">
  <figcaption>Hình 3: Vẽ tia phân giác \(AF\) của góc \(BAC\) (\(F \in BC\)).</figcaption>
</figure>

Do đó các tam giác $$CBA$$ và $$CAF$$ đồng dạng nên $$\dfrac{CB}{CA} = \dfrac{CA}{CF}$$, suy ra $$CF = \dfrac{CA^2}{CB} = \dfrac{b^2}{a}$$.

Mặt khác ta cũng có $$\dfrac{BA}{AF} = \dfrac{CA}{CF}$$, suy ra

$$BF = AF = CF \cdot \frac{BA}{CA} = \frac{b^2}{a} \cdot \frac{c}{b} = \frac{bc}{a}.$$

Từ đó ta có

$$a = CF + FB = \frac{b^2}{a} + \frac{bc}{a} = \frac{b^2 + bc}{a},$$

suy ra $$a^2 = b^2 + bc$$.

### Cách 4

Vẽ $$AF$$ là tia phân giác của góc $$BAC$$ ($$F \in BC$$).

Theo cách 3 ta có các tam giác $$CBA$$ và $$CAF$$ đồng dạng nên

$$\frac{BC}{AC} = \frac{CA}{CF} = \frac{BA}{AF} = \frac{BA}{BF} = \frac{CA + BA}{CF + BF}$$

hay $$\dfrac{a}{b} = \dfrac{b + c}{a}$$, suy ra $$a^2 = b^2 + bc$$.

### Cách 5

Trên đoạn $$AB$$ lấy điểm $$G$$ sao cho $$GC = CA$$.

<figure class="ttt-figure">
  <img src="/public/ttt/274/figures/10-ren-luyen-ki-nang-giai-toan-fig4.svg" alt="Hình minh họa Cách 5">
  <figcaption>Hình 4: Lấy \(G \in AB\) sao cho \(GC = CA\) và kẻ \(CH \perp AB\).</figcaption>
</figure>

Khi đó $$\widehat{CGA} = \widehat{A} = 2\widehat{B}$$, suy ra tam giác $$BGC$$ cân tại $$G$$ nên $$GB = GC = AC$$.

Suy ra $$AG = AB - GB = AB - AC = c - b$$.

Kẻ $$CH \perp AB$$ ($$H \in AB$$) ta có

$$BC^2 - BH^2 = CH^2 = GC^2 - HG^2$$

hay

$$BC^2 - (BG + HG)^2 = AC^2 - \left(\frac{AG}{2}\right)^2$$

hay

$$\begin{aligned}
a^2 &= b^2 - \left(\frac{c - b}{2}\right)^2 + \left(b + \frac{c - b}{2}\right)^2 \\
&= b^2 - \frac{b^2 - 2bc + c^2}{4} + \frac{b^2 + 2bc + c^2}{4} = b^2 + bc.
\end{aligned}$$

### Công thức tính độ dài đường phân giác trong của tam giác

Cho tam giác $$XYZ$$ có phân giác trong là $$XD$$. Khi đó $$DX^2 = XY \cdot XZ - DY \cdot DZ$$.

**Chứng minh.** Trên tia đối của tia $$DX$$ lấy điểm $$E$$ sao cho $$\widehat{DZE} = \widehat{DXY}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/274/figures/10-ren-luyen-ki-nang-giai-toan-fig5.svg" alt="Hình minh họa công thức tính độ dài đường phân giác trong">
  <figcaption>Hình 5: Chứng minh công thức \(DX^2 = XY \cdot XZ - DY \cdot DZ\).</figcaption>
</figure>

Các tam giác $$DZE$$ và $$DXY$$ đồng dạng nên $$\dfrac{DZ}{DX} = \dfrac{DE}{DY}$$, suy ra $$DY \cdot DZ = DX \cdot DE$$.

Các tam giác $$XDY$$ và $$XZE$$ đồng dạng nên $$\dfrac{XD}{XZ} = \dfrac{XY}{XE}$$, suy ra $$XD \cdot XE = XY \cdot XZ$$.

Từ đó ta có

$$DX^2 + DY \cdot DZ = DX^2 + DX \cdot DE = DX(DX + DE) = XD \cdot XE = XY \cdot XZ.$$

Suy ra $$DX^2 = XY \cdot XZ - DY \cdot DZ$$.

Từ công thức trên, chúng ta có thêm một số cách sau:

### Cách 6

Trên tia đối của tia $$AC$$ lấy điểm $$D$$ sao cho $$AD = AB$$ (xem Hình 1).

Tam giác $$ABD$$ cân tại $$A$$ nên ta có $$\widehat{CAB} = 2\widehat{ABC} = 2\widehat{D}$$ hay $$\widehat{ABC} = \widehat{D} = \widehat{ABD}$$, suy ra $$BA$$ là phân giác của tam giác $$CBD$$ nên ta có $$\dfrac{BC}{AC} = \dfrac{BD}{AD}$$, suy ra $$BD = BC \cdot \dfrac{AD}{AC} = \dfrac{ac}{b}$$.

Áp dụng công thức độ dài đường phân giác trong ở trên ta được $$BA^2 = BC \cdot BD - AC \cdot AD$$ hay

$$c^2 = \frac{a^2 c}{b} - bc = \frac{a^2 c - b^2 c}{b}.$$

Từ đây do $$c \neq 0$$ ta suy ra được $$a^2 = b^2 + bc$$.

### Cách 7

Vẽ $$AF$$ là tia phân giác của góc $$BAC$$ ($$F \in BC$$) (xem Hình 3). Khi đó $$\widehat{FAB} = \widehat{FAC} = \widehat{B} = \dfrac{1}{2}\widehat{BAC}$$.

Áp dụng công thức độ dài đường phân giác trong ở trên ta được $$FA^2 = AB \cdot AC - FB \cdot FC$$ hay $$FB^2 + FB \cdot FC = AB \cdot AC$$, suy ra

$$FB = \frac{AB \cdot AC}{FB + FC} = \frac{bc}{a}. \quad (1)$$

Các tam giác $$CAF$$ và $$CBA$$ đồng dạng nên $$\dfrac{CF}{CA} = \dfrac{CA}{CB}$$, suy ra $$CF = \dfrac{CA^2}{CB} = \dfrac{b^2}{a}$$, kéo theo

$$BF = BC - CF = a - \frac{b^2}{a} = \frac{a^2 - b^2}{a}. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\dfrac{bc}{a} = \dfrac{a^2 - b^2}{a}$$, dẫn đến $$a^2 = b^2 + bc$$.

### Cách 8

Trên tia đối của tia $$CA$$ lấy điểm $$K$$ sao cho $$\widehat{CBK} = \widehat{CBA}$$. Khi đó $$\widehat{ABK} = \widehat{KAB} = \widehat{CAB}$$.

Đặt $$CK = x$$. Do tam giác $$ABK$$ cân tại $$K$$ nên $$KB = KA = AC + CK = b + x$$.

<figure class="ttt-figure">
  <img src="/public/ttt/274/figures/10-ren-luyen-ki-nang-giai-toan-fig6.svg" alt="Hình minh họa Cách 8">
  <figcaption>Hình 6: Lấy \(K\) trên tia đối của tia \(CA\) sao cho \(\widehat{CBK} = \widehat{CBA}\).</figcaption>
</figure>

Ta có $$BC$$ là phân giác của góc $$KBA$$ nên

$$\frac{BK}{KC} = \frac{BA}{AC} \text{ hay } \frac{b + x}{x} = \frac{c}{b} \Rightarrow x = \frac{b^2}{c - b}.$$

Lại có $$BC^2 = AB \cdot BK - AC \cdot CK$$ hay

$$a^2 = c\left(b + \frac{b^2}{c - b}\right) - b \cdot \frac{b^2}{c - b} = bc + \frac{b^2}{c - b}(c - b) = b^2 + bc.$$

### Cách 9

Vẽ $$AF$$ là tia phân giác của góc $$BAC$$ ($$F \in BC$$). Khi đó $$\widehat{FAB} = \widehat{FAC} = \widehat{ABC} = \dfrac{1}{2}\widehat{BAC}$$.

Gọi $$I$$ là giao điểm của $$AF$$ và đường tròn ngoại tiếp tam giác $$ABC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/274/figures/10-ren-luyen-ki-nang-giai-toan-fig7.svg" alt="Hình minh họa Cách 9 và Cách 10">
  <figcaption>Hình 7: Giao điểm \(I\) của tia phân giác \(AF\) với đường tròn ngoại tiếp tam giác \(ABC\).</figcaption>
</figure>

Ta có $$\widehat{AIC} = \widehat{ABC} = \widehat{CAI}$$ nên tam giác $$ACI$$ cân tại $$C$$ và có $$CI = AC$$.

Tương tự ta cũng có $$CI = BI$$. Do đó $$IC = IB = AC$$.

Lại do $$\widehat{CIA} = \widehat{IAB}$$ mà hai góc này ở vị trí so le trong nên $$IC \parallel AB$$. Do đó tứ giác $$ABIC$$ là hình thang.

Lại do $$\widehat{IBA} = \widehat{IBC} + \widehat{CBA} = \widehat{CAI} + \widehat{IAB} = \widehat{CAB}$$ nên tứ giác $$ABIC$$ là hình thang cân, suy ra $$AI = BC$$.

Áp dụng định lí Ptoleme ta được

$$BC \cdot AI = AB \cdot CI + AC \cdot BI$$

hay $$BC \cdot BC = AB \cdot AC + AC \cdot AC$$ hay $$a^2 = b^2 + bc$$.

### Cách 10

Vẽ $$AF$$ là tia phân giác của góc $$BAC$$ ($$F \in BC$$). Khi đó $$\widehat{FAB} = \widehat{FAC} = \widehat{ABC} = \dfrac{1}{2}\widehat{BAC}$$.

Gọi $$I$$ là giao điểm của $$AF$$ và đường tròn ngoại tiếp tam giác $$ABC$$ (xem Hình 7).

Dễ thấy các tam giác $$ACF$$ và $$AIB$$ đồng dạng nên $$\dfrac{AF}{AB} = \dfrac{AC}{AI}$$, suy ra $$BF = AF = \dfrac{AB \cdot AC}{AI}$$.

Theo cách 9 có $$AI = BC$$ nên $$BF = \dfrac{AB \cdot AC}{BC} = \dfrac{bc}{a}$$.

Suy ra $$CF = CB - BF = a - \dfrac{bc}{a} = \dfrac{a^2 - bc}{a}$$.

Lại do $$AF$$ là phân giác của góc $$BAC$$ nên

$$\frac{BF}{AB} = \frac{CF}{AC} \text{ hay } \frac{bc}{a} : c = \frac{a^2 - bc}{a} : b \text{ hay } a^2 = b^2 + bc.$$
