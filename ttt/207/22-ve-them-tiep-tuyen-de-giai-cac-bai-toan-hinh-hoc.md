---
layout: ttt_article
title: "Vẽ thêm tiếp tuyến để giải các bài toán hình học"
issue: "207"
slug: "ve-them-tiep-tuyen-de-giai-cac-bai-toan-hinh-hoc"
section: "Giải toán thế nào?"
author: "TS. Lê Quốc Hán"
pages: "22–24"
magazine_pages: "22–24"
order: 220
month: 4
year: 2020
lang: vi
permalink: /ttt/207/ve-them-tiep-tuyen-de-giai-cac-bai-toan-hinh-hoc/
---

*Trường Đại học Vinh, Nghệ An*

Tiếp tuyến của đường tròn có những tính chất liên quan đến yếu tố cạnh và góc. Vì vậy với một số bài toán hình học, việc vẽ thêm tiếp tuyến thích hợp có thể giúp chúng ta giải bài toán đơn giản hơn.

## 1. Vẽ thêm một tiếp tuyến

**Bài toán 1.** Cho tam giác $$ABC$$ nội tiếp đường tròn tâm $$O$$. Vẽ các đường cao $$BH$$ và $$CK$$ của tam giác $$ABC$$. Chứng minh $$OA$$ vuông góc với $$HK$$.

**Lời giải.** Kẻ tiếp tuyến $$xy$$ với đường tròn $$(O)$$ tại $$A$$. Khi đó ta có $$OA \perp xy$$. $$(1)$$

<figure class="ttt-figure">
  <img src="/public/ttt/207/figures/22-ve-them-tiep-tuyen-de-giai-cac-bai-toan-hinh-hoc-fig1.svg" alt="Tam giác ABC nội tiếp đường tròn (O), đường cao BH, CK và tiếp tuyến xy tại A" loading="lazy">
  <figcaption>Hình vẽ Bài toán 1: Tiếp tuyến \(xy\) với đường tròn \((O)\) tại \(A\).</figcaption>
</figure>

Ta có $$\widehat{xAB} = \widehat{ACB}$$ (cùng chắn cung nhỏ $$AB$$).

Mặt khác $$\widehat{BKC} = \widehat{BHC} = 90^\circ$$ nên tứ giác $$BKHC$$ nội tiếp. Suy ra $$\widehat{AKH} = \widehat{ACB}$$.

Từ đó $$\widehat{xAB} = \widehat{AKH}$$ nên $$xy \parallel HK$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$OA \perp HK$$.

**Bài toán 2.** Từ điểm $$A$$ ở bên ngoài đường tròn $$(O)$$, kẻ các tiếp tuyến $$AB$$, $$AC$$ với đường tròn ($$B$$, $$C$$ là các tiếp điểm). Gọi $$BD$$ là dây của đường tròn song song với $$AC$$, $$E$$ là giao điểm thứ hai của $$AD$$ với đường tròn, $$I$$ là giao điểm của $$BE$$ và $$AC$$. Chứng minh rằng $$I$$ là trung điểm của $$AC$$.

**Lời giải.** Kẻ tiếp tuyến với $$(O)$$ tại $$D$$, tiếp tuyến đó cắt $$AC$$ ở $$M$$.

Ta có $$BD \parallel AM$$ và $$\widehat{DBA} = \widehat{BDM}$$ (cùng chắn cung $$BD$$) nên tứ giác $$ABDM$$ là hình thang cân. Suy ra $$\widehat{BAI} = \widehat{DMA}$$ và $$C$$ là trung điểm của $$AM$$.

<figure class="ttt-figure">
  <img src="/public/ttt/207/figures/22-ve-them-tiep-tuyen-de-giai-cac-bai-toan-hinh-hoc-fig2.svg" alt="Các tiếp tuyến AB, AC, dây BD song song AC, tiếp tuyến tại D cắt AC ở M" loading="lazy">
  <figcaption>Hình vẽ Bài toán 2: Kẻ tiếp tuyến tại \(D\) cắt \(AC\) tại \(M\), \(K\) là trung điểm \(AD\).</figcaption>
</figure>

Gọi $$K$$ là trung điểm của $$AD$$, ta có $$CK$$ là đường trung bình của tam giác $$ADM$$ nên

$$CK = \frac{MD}{2} = \frac{AB}{2} = \frac{AC}{2}. \quad (1)$$

Xét $$\triangle ABI$$ và $$\triangle CAK$$ có $$AB = CA$$, $$\widehat{ABI} = \widehat{CAK}$$ ($$= \widehat{BDA}$$), $$\widehat{BAI} = \widehat{ACK}$$ ($$= \widehat{DMA}$$).

Do đó $$\triangle ABI = \triangle CAK$$ (g.c.g) $$\Rightarrow AI = CK$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$AI = \frac{AC}{2}$$ hay $$AI = IC$$.

**Bài toán 3.** Cho $$AB$$ và $$CD$$ là hai dây song song với nhau của một đường tròn tâm $$O$$. $$M$$ là một điểm di động trên đường tròn đó. Dây $$MD$$ cắt $$AB$$ tại $$E$$. Gọi $$I$$ là tâm đường tròn ngoại tiếp tam giác $$CME$$. Tìm tập hợp các điểm $$I$$.

<figure class="ttt-figure">
  <img src="/public/ttt/207/figures/22-ve-them-tiep-tuyen-de-giai-cac-bai-toan-hinh-hoc-fig3.svg" alt="Hai dây song song AB và CD trong đường tròn (O), tiếp tuyến xy tại C cắt AB ở H" loading="lazy">
  <figcaption>Hình vẽ Bài toán 3: Kẻ tiếp tuyến \(xy\) với \((O)\) tại \(C\) cắt \(AB\) ở \(H\).</figcaption>
</figure>

**Lời giải.** Xét trường hợp $$M$$ trên cung nhỏ $$AB$$ (trường hợp còn lại chứng minh tương tự).

Kẻ tiếp tuyến $$xy$$ với đường tròn $$(O)$$ tại $$C$$.

Gọi $$H$$ là giao điểm của $$xy$$ với đường thẳng $$AB$$.

Khi đó $$H$$ cố định.

Vì $$AB \parallel CD$$ nên $$\widehat{xCD} = \widehat{CHE}$$ (đồng vị).

Mặt khác $$\widehat{xCD} = \widehat{CME}$$ (cùng chắn cung $$CD$$).

Suy ra $$\widehat{CHE} = \widehat{CME}$$.

Từ đó ta có tứ giác $$CHME$$ nội tiếp. Vậy đường tròn tâm $$I$$ ngoại tiếp $$\triangle CME$$ luôn đi qua điểm $$H$$ cố định. Vì $$IC = IH$$ và $$C$$, $$H$$ cố định nên $$I$$ nằm trên đường trung trực của đoạn thẳng $$CH$$.

## 2. Vẽ thêm hai tiếp tuyến

**Bài toán 4.** Cho điểm $$A$$ cố định nằm ngoài đường tròn tâm $$O$$. $$BC$$ là đường kính thay đổi của $$(O)$$. Tìm tập hợp các điểm $$H$$ là trực tâm của tam giác $$ABC$$ khi đường kính $$BC$$ thay đổi.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/207/figures/22-ve-them-tiep-tuyen-de-giai-cac-bai-toan-hinh-hoc-fig4.svg" alt="Đường tròn (O) đường kính BC, tiếp tuyến AM, AN và trực tâm H của tam giác ABC" loading="lazy">
  <figcaption>Hình vẽ Bài toán 4: Kẻ hai tiếp tuyến \(AM\), \(AN\) với đường tròn \((O)\).</figcaption>
</figure>

Gọi $$AD$$, $$BE$$, $$CF$$ là các đường cao của tam giác $$ABC$$.

Kẻ hai tiếp tuyến $$AM$$, $$AN$$ với đường tròn tâm $$O$$ ($$M$$, $$N$$ là các tiếp điểm).

Ta có $$\widehat{AMO} = \widehat{ADO} = \widehat{ANO} = 90^\circ$$ nên $$A$$, $$M$$, $$D$$, $$O$$, $$N$$ cùng thuộc đường tròn đường kính $$AO$$. Suy ra $$\widehat{ANM} = \widehat{AMN} = \widehat{ADN}$$. $$(1)$$

Lại có tứ giác $$CDHE$$ nội tiếp nên

$$AH \cdot AD = AC \cdot AE = AN^2.$$

Suy ra $$\frac{AH}{AN} = \frac{AN}{AD}$$.

Do đó $$\triangle ANH \backsim \triangle ADN$$ (c.g.c).

Suy ra $$\widehat{ANH} = \widehat{ADN}$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\widehat{ANM} = \widehat{ANH}$$ nên $$H \in MN$$.

Nếu tam giác $$ABC$$ vuông tại $$B$$ thì $$H \equiv M$$, tam giác $$ABC$$ vuông tại $$C$$ thì $$H \equiv N$$.

Vậy trực tâm $$H$$ của tam giác $$ABC$$ luôn nằm trên đoạn thẳng $$MN$$ cố định khi $$BC$$ thay đổi.

**Bài toán 5.** Từ một điểm $$S$$ cố định ngoài đường tròn $$(O; R)$$. Kẻ cát tuyến $$SCD$$ tới đường tròn. Gọi $$T$$ là giao điểm của hai tiếp tuyến của $$(O; R)$$ tại $$C$$ và $$D$$. Chứng minh rằng $$T$$ luôn nằm trên một đường thẳng cố định khi cát tuyến $$SCD$$ quay quanh $$S$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/207/figures/22-ve-them-tiep-tuyen-de-giai-cac-bai-toan-hinh-hoc-fig5.svg" alt="Điểm S ngoài đường tròn (O), hai tiếp tuyến SA, SB, cát tuyến SCD và giao điểm T của hai tiếp tuyến tại C, D" loading="lazy">
  <figcaption>Hình vẽ Bài toán 5: Kẻ hai tiếp tuyến \(SA\), \(SB\) và \(OH \perp CD\) cắt \(AB\) tại \(T'\).</figcaption>
</figure>

Kẻ hai tiếp tuyến $$SA$$, $$SB$$ tới đường tròn $$(O; R)$$ ($$A$$, $$B$$ là các tiếp điểm).

Do $$S$$ cố định nên $$A$$, $$B$$ cố định.

Qua $$O$$ kẻ đường thẳng vuông góc với $$CD$$ tại $$H$$ và cắt đường thẳng $$AB$$ tại $$T'$$.

Gọi $$K$$ là giao điểm của $$SO$$ và $$AB$$.

Theo tính chất tiếp tuyến ta có $$SO \perp AB$$ nên tứ giác $$SKHT'$$ nội tiếp đường tròn đường kính $$ST'$$.

Suy ra $$OH \cdot OT' = OK \cdot OS = OB^2 = OC^2 = OD^2$$.

Do đó $$T'C \perp OC$$, $$T'D \perp OD$$.

Suy ra $$T' \equiv T$$. Từ đó $$A$$, $$B$$, $$T$$ thẳng hàng nên $$T$$ luôn nằm trên một đường thẳng cố định $$AB$$.

## 3. Vẽ thêm tiếp tuyến chung

Nếu bài toán liên quan đến hai đường tròn tiếp xúc nhau, việc vẽ thêm tiếp tuyến chung sẽ cho lời giải đơn giản hơn.

**Bài toán 6.** Cho hai đường tròn $$(O)$$ và $$(O')$$ tiếp xúc ngoài với nhau tại $$A$$. Qua $$A$$ vẽ hai đường thẳng tùy ý cắt đường tròn $$(O)$$ tại $$B$$, $$C$$ và cắt đường tròn $$(O')$$ tại $$D$$, $$E$$. Chứng minh rằng $$BC$$ song song với $$DE$$.

**Lời giải.** Kẻ tiếp tuyến chung $$xAy$$.

Ta có $$\widehat{ABC} = \widehat{yAC}$$ (cùng chắn cung nhỏ $$AC$$ của $$(O)$$).

$$\widehat{yAC} = \widehat{xAE}$$ (hai góc đối đỉnh).

$$\widehat{xAE} = \widehat{ADE}$$ (cùng chắn cung nhỏ $$AE$$ của $$(O')$$).

<figure class="ttt-figure">
  <img src="/public/ttt/207/figures/22-ve-them-tiep-tuyen-de-giai-cac-bai-toan-hinh-hoc-fig6.svg" alt="Hai đường tròn (O) và (O') tiếp xúc ngoài tại A với tiếp tuyến chung xAy" loading="lazy">
  <figcaption>Hình vẽ Bài toán 6: Kẻ tiếp tuyến chung \(xAy\) tại tiếp điểm \(A\).</figcaption>
</figure>

Từ đó suy ra $$\widehat{ABC} = \widehat{ADE}$$ mà hai góc này ở vị trí so le trong nên $$BC \parallel DE$$.

**Bài toán 7.** Cho hai đường tròn $$(O; R)$$ và $$(O'; r)$$ tiếp xúc ngoài với nhau tại $$A$$. Vẽ tiếp tuyến chung ngoài $$BC$$ ($$B$$ thuộc $$(O)$$, $$C$$ thuộc $$(O')$$). Chứng minh hệ thức $$\frac{AB}{AC} = \sqrt{\frac{R}{r}}$$.

**Lời giải.** Kẻ tiếp tuyến chung $$xAy$$. Gọi $$I$$ là giao điểm của $$xAy$$ với $$BC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/207/figures/22-ve-them-tiep-tuyen-de-giai-cac-bai-toan-hinh-hoc-fig7.svg" alt="Hai đường tròn (O; R) và (O'; r) tiếp xúc ngoài tại A, tiếp tuyến chung ngoài BC và tiếp tuyến chung xAy cắt BC tại I" loading="lazy">
  <figcaption>Hình vẽ Bài toán 7: Tiếp tuyến chung \(xAy\) cắt tiếp tuyến chung ngoài \(BC\) tại \(I\).</figcaption>
</figure>

Theo tính chất tiếp tuyến ta có $$IB = IA = IC$$ nên tam giác $$ABC$$ vuông tại $$A$$.

Vì $$IO \perp IO'$$ (phân giác của hai góc kề bù) nên tam giác $$IOO'$$ vuông tại $$I$$ với đường cao $$IA$$.

Suy ra $$IA^2 = OA \cdot O'A = Rr$$.

Do đó $$BC = 2IA = 2\sqrt{Rr}$$.

Gọi $$D$$ là giao điểm của đường thẳng $$CA$$ với $$(O; R)$$. Khi đó $$\widehat{DAB} = 90^\circ$$ nên $$B$$, $$O$$, $$D$$ thẳng hàng. Trong tam giác $$CBD$$ vuông tại $$B$$ có

$$\frac{1}{BA^2} = \frac{1}{BD^2} + \frac{1}{BC^2} = \frac{1}{4R^2} + \frac{1}{4Rr} = \frac{R + r}{4R^2 r}.$$

Suy ra $$AB = \frac{2R\sqrt{r}}{\sqrt{R + r}}$$. Tương tự $$AC = \frac{2r\sqrt{R}}{\sqrt{R + r}}$$.

Từ đó $$\frac{AB}{AC} = \sqrt{\frac{R}{r}}$$.

**Bài toán 8.** Cho tam giác đều $$ABC$$ nội tiếp đường tròn $$(O; R)$$ và điểm $$M$$ bất kì trên cung nhỏ $$BC$$ ($$M$$ khác $$B$$, $$M$$ khác $$C$$). Đường tròn $$(O'; R')$$ tiếp xúc trong với $$(O; R)$$ tại $$M$$. Các đoạn thẳng $$MA$$, $$MB$$, $$MC$$ theo thứ tự cắt $$(O'; R')$$ tại các điểm thứ hai $$D$$, $$E$$, $$F$$. Từ $$A$$, $$B$$, $$C$$ kẻ các tiếp tuyến $$AI$$, $$BJ$$, $$CK$$ với $$(O'; R')$$ ($$I$$, $$J$$, $$K$$ là các tiếp điểm). Chứng minh rằng $$AI = BJ + CK$$.

**Lời giải.** Kẻ tiếp tuyến chung $$xMy$$ của $$(O)$$ và $$(O')$$.

<figure class="ttt-figure">
  <img src="/public/ttt/207/figures/22-ve-them-tiep-tuyen-de-giai-cac-bai-toan-hinh-hoc-fig8.svg" alt="Tam giác đều ABC nội tiếp (O), đường tròn (O') tiếp xúc trong với (O) tại M và tiếp tuyến chung xMy" loading="lazy">
  <figcaption>Hình vẽ Bài toán 8: Tiếp tuyến chung \(xMy\) của hai đường tròn \((O)\) và \((O')\) tại \(M\).</figcaption>
</figure>

Khi đó $$\widehat{MAB} = \widehat{xMB} = \widehat{xME} = \widehat{MDE}$$.

Do đó $$AB \parallel DE$$.

Suy ra $$\frac{BE}{AD} = \frac{BM}{AM}$$.

Từ đó

$$\frac{BJ^2}{AI^2} = \frac{BE \cdot BM}{AD \cdot AM} = \frac{BM^2}{AM^2} \Rightarrow \frac{BJ}{AI} = \frac{BM}{AM}.$$

Tương tự $$\frac{CK}{AI} = \frac{CM}{AM}$$. Vì tam giác $$ABC$$ là tam giác đều nên $$MA = MB + MC$$.

Từ đó ta có

$$\frac{BJ}{AI} + \frac{CK}{AI} = \frac{BM + CM}{AM} = 1.$$

Suy ra $$AI = BJ + CK$$.

## Bài tập tự luyện

**Bài 1.** Từ điểm $$A$$ nằm bên ngoài đường tròn $$(O)$$ đường kính $$BC$$ kẻ các tiếp tuyến $$AM$$, $$AN$$ với đường tròn $$(O)$$ ($$M$$, $$N$$ là các tiếp điểm). Gọi $$H$$ là trực tâm của tam giác $$ABC$$. Xác định vị trí $$BC$$ để $$HM = HN$$.

**Bài 2.** Cho đường tròn $$(O)$$ đường kính $$BC$$ và hai điểm $$M$$, $$N$$ nằm trên $$BC$$ và đối xứng nhau qua $$O$$. $$A$$ là một điểm tùy ý trên $$(O)$$. Các đường thẳng $$AM$$, $$AN$$, $$AO$$ cắt đường tròn $$(O)$$ tại các điểm thứ hai $$D$$, $$E$$, $$H$$. Các đường thẳng $$BC$$, $$DE$$ cắt nhau tại $$F$$. Chứng minh rằng $$FH$$ là tiếp tuyến của đường tròn $$(O)$$.

**Bài 3.** Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O; R)$$. Gọi $$(O')$$ là đường tròn tiếp xúc trong với đường tròn $$(O; R)$$ và tiếp xúc với hai cạnh $$AB$$, $$AC$$. Tính bán kính đường tròn $$(O')$$ theo $$R$$.
