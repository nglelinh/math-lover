---
layout: ttt_article
title: "Sử dụng một tính chất quen thuộc để giải toán"
issue: "269-270"
month: 9
year: 2025
lang: vi
section: "Giải toán thế nào?"
author: "Trần Thanh Hưng (Trường THCS Võ Trứ, Đắk Lắk)"
pages: "37-42"
order: 37
permalink: /ttt/269-270/37-su-dung-mot-tinh-chat-quen-thuoc-de-giai-toan/
---

Trong quá trình học và giải toán, rất có thể chúng ta đã gặp tính chất sau: Cho tam giác $$ABC$$ có $$M$$ là trung điểm $$BC$$. Trên đường thẳng $$AM$$ lấy điểm $$O$$ ($$O$$ khác $$A$$ và $$M$$). Tia $$BO$$ cắt $$AC$$ tại $$E$$, tia $$CO$$ cắt $$AB$$ tại $$F$$. Khi đó $$EF$$ song song với $$BC$$.

**Chứng minh.** Lấy điểm $$N$$ đối xứng với $$O$$ qua $$M$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/37-su-dung-mot-tinh-chat-quen-thuoc-de-giai-toan-fig1.svg" alt="Hình minh họa tính chất mở đầu">
  <figcaption>Hình 1: Chứng minh \(EF \parallel BC\) bằng cách lấy \(N\) đối xứng với \(O\) qua \(M\).</figcaption>
</figure>

Dễ thấy tứ giác $$BOCN$$ là hình bình hành nên $$OE \parallel NC$$ và $$OF \parallel NB$$. Từ đó áp dụng định lí Thales ta có

$$\frac{AE}{AC} = \frac{AO}{AN} = \frac{AF}{AB}.$$

Từ đây suy ra $$EF$$ song song với $$BC$$.

Tính chất trên giúp ta phân tích, định hướng và giải một số bài toán khá thuận lợi. Sau đây là một số bài toán áp dụng.

### Bài toán 1

Cho tam giác $$ABC$$ vuông tại $$A$$ có $$\widehat{B} \neq 60^\circ$$. Tia phân giác của góc $$B$$ cắt đường trung tuyến $$AD$$ tại $$E$$, tia $$CE$$ cắt $$AB$$ tại $$F$$. Trên tia $$AD$$ lấy điểm $$G$$ sao cho $$AG = AB$$. Gọi $$H$$ là giao điểm của $$BC$$ và $$FG$$. Chứng minh rằng $$FE \cdot FC = FH \cdot FG$$.

**Lời giải.** Kéo dài $$BE$$ cắt $$AC$$ tại $$I$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/37-su-dung-mot-tinh-chat-quen-thuoc-de-giai-toan-fig2.svg" alt="Hình minh họa Bài toán 1">
  <figcaption>Hình 2: Hình vẽ minh họa Bài toán 1 với \(IF \parallel BC\).</figcaption>
</figure>

Theo tính chất mở đầu thì $$IF \parallel BC$$ nên ta có $$\dfrac{FA}{FB} = \dfrac{IA}{IC}$$.

Lại do $$BI$$ là phân giác của góc $$ABC$$ nên theo tính chất đường phân giác ta có $$\dfrac{IA}{IC} = \dfrac{BA}{BC}$$.

Do đó $$\dfrac{FA}{FB} = \dfrac{BA}{BC}$$ hay $$\dfrac{FA}{BA} = \dfrac{FB}{BC}$$.

Theo giả thiết $$AG = AB$$ nên $$\dfrac{FA}{AG} = \dfrac{FB}{BC}$$.

Kết hợp với $$\widehat{FAG} = \widehat{FBC}$$, suy ra các tam giác $$FAG$$ và $$FBC$$ đồng dạng nên $$\widehat{AGF} = \widehat{BCF}$$. Từ đó suy ra các tam giác $$EGF$$ và $$HCF$$ đồng dạng nên

$$\frac{FE}{FH} = \frac{FG}{FC} \Rightarrow FE \cdot FC = FH \cdot FG.$$

### Bài toán 2

Cho tam giác $$ABC$$ có đường cao $$AD$$, đường phân giác $$BE$$, đường trung tuyến $$CF$$ đồng quy. Chứng minh rằng tam giác $$ABC$$ vuông tại $$A$$ khi và chỉ khi $$AB = CD$$. Khi đó hãy tính tỉ số $$\dfrac{CB}{AB}$$.

**Lời giải.** Theo tính chất mở đầu ta có $$DE \parallel AB$$ và $$\widehat{DEB} = \widehat{ABE} = \widehat{DBE}$$, $$DB = DE$$, $$\widehat{ABD} = \widehat{CDE}$$.

Khi tam giác $$ABC$$ vuông tại $$A$$ thì do $$DE \parallel AB$$ nên $$\widehat{DEC} = 90^\circ$$.

Từ đó suy ra $$\triangle ADB = \triangle CED$$ (g.c.g) nên $$AB = CD$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/37-su-dung-mot-tinh-chat-quen-thuoc-de-giai-toan-fig3.svg" alt="Hình minh họa Bài toán 2">
  <figcaption>Hình 3: Tam giác \(ABC\) có đường cao \(AD\), phân giác \(BE\), trung tuyến \(CF\) đồng quy tại \(G\).</figcaption>
</figure>

Khi $$AB = DC$$ thì $$\triangle ADB = \triangle CED$$ (c.g.c) nên $$\widehat{DEC} = \widehat{BDA} = 90^\circ$$, suy ra $$\widehat{BAC} = 90^\circ$$ hay tam giác $$ABC$$ vuông tại $$A$$.

Xét tam giác $$ABC$$ vuông tại $$A$$ có $$AD$$ là đường cao và $$AB = CD$$ ta có $$CA^2 = CD \cdot CB$$ hay $$CB^2 - AB^2 = AB \cdot CB$$ hay

$$\left(\frac{CB}{AB}\right)^2 - \frac{CB}{AB} - 1 = 0 \Rightarrow \frac{CB}{AB} = \frac{1 + \sqrt{5}}{2}.$$

Tỉ số $$\dfrac{1 + \sqrt{5}}{2}$$ gọi là tỉ số vàng, được ứng dụng nhiều trong kiến trúc và nghệ thuật.

### Bài toán 3

Cho tam giác $$ABC$$ vuông tại $$A$$. Gọi $$D$$ là trung điểm của $$AB$$, $$H$$ là hình chiếu vuông góc của $$A$$ trên $$CD$$. Chứng minh rằng đường thẳng qua $$A$$ và vuông góc với $$BH$$ đi qua trung điểm của đoạn $$CH$$.

**Phân tích.** Ta thấy các tam giác $$AHC$$ và $$DAC$$ đồng dạng nên $$\dfrac{HC}{HA} = \dfrac{AC}{AD}$$. Ta phải chứng minh $$\dfrac{HK}{HA} = \dfrac{AC}{2AD} = \dfrac{AC}{AB}$$. Để có đẳng thức này ta nghĩ đến các tam giác $$AHK$$ và $$BAC$$ đồng dạng, tức cần chứng minh $$\widehat{AKH} = \widehat{ACB}$$. Mà $$\widehat{AKH} = \widehat{AHE}$$ nên dẫn đến việc chứng minh $$\widehat{ACB} = \widehat{AHE}$$. Tính chất mở đầu giúp ta chứng minh hai góc này bằng nhau rất dễ dàng.

**Lời giải.** Kéo dài $$AH$$ cắt $$BC$$ tại $$F$$, $$BH$$ cắt $$AC$$ tại $$I$$. Gọi $$K$$ là giao điểm của đường thẳng qua $$A$$ vuông góc với $$BH$$ với $$CH$$, $$E$$ là giao điểm của $$AK$$ và $$BH$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/37-su-dung-mot-tinh-chat-quen-thuoc-de-giai-toan-fig4.svg" alt="Hình minh họa Bài toán 3">
  <figcaption>Hình 4: Hình vẽ minh họa Bài toán 3 với \(FI \parallel AB\).</figcaption>
</figure>

Vì $$FI \parallel AB$$ nên $$FI \perp AC$$, suy ra các tam giác $$AHC$$ và $$AIF$$ đồng dạng nên ta có $$\dfrac{AH}{AI} = \dfrac{AC}{AF}$$.

Từ đây suy ra các tam giác $$AHI$$ và $$ACF$$ đồng dạng nên $$\widehat{AHE} = \widehat{ACB}$$, dẫn đến $$\widehat{AKH} = \widehat{ACB}$$. Do đó các tam giác $$AHK$$ và $$BAC$$ đồng dạng nên

$$\frac{HK}{HA} = \frac{AC}{AB}. \quad (1)$$

Mặt khác tam giác $$ADC$$ vuông tại $$A$$ có $$AH$$ là đường cao nên

$$\frac{HA}{HC} = \frac{AD}{AC}. \quad (2)$$

Nhân theo vế $$(1)$$ và $$(2)$$ ta được

$$\frac{HK}{HC} = \frac{AD}{AB} = \frac{1}{2} \Rightarrow HC = 2HK,$$

suy ra $$K$$ là trung điểm của $$HC$$.

### Bài toán 4

Cho tam giác $$ABC$$ vuông tại $$A$$ ($$AB < AC$$) có $$M$$ là trung điểm của $$BC$$. Trên cạnh $$AC$$ lấy điểm $$D$$ sao cho $$DB = DC$$. Lấy $$D'$$ đối xứng với $$D$$ qua $$A$$. Hai đường thẳng $$MA$$ và $$BD'$$ cắt nhau tại $$E$$. Chứng minh rằng $$BE = CA$$.

**Phân tích.** Kéo dài $$BA$$ cắt $$EC$$ tại $$F$$. Ta có $$FD' \parallel BC$$ nên $$\dfrac{AD'}{AC} = \dfrac{FD'}{BC} = \dfrac{ED'}{EB}$$.

Từ đẳng thức này, để có $$BE = CA$$ thì ta phải có $$AD' = ED'$$ hay tam giác $$AD'E$$ cân tại $$D'$$.

**Lời giải.** Tam giác $$AMC$$ cân tại $$M$$ nên $$\widehat{MCA} = \widehat{MAC}$$.

Tam giác $$BDC$$ cân tại $$D$$ nên $$\widehat{BDD'} = 2\widehat{ACM} = 2\widehat{MAC} = 2\widehat{D'AE}$$.

Tam giác $$BDD'$$ cân tại $$B$$ nên $$\widehat{BD'D} = \widehat{BDD'} = 2\widehat{D'AE}$$, suy ra $$AD' = ED'$$. (1)

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/37-su-dung-mot-tinh-chat-quen-thuoc-de-giai-toan-fig5.svg" alt="Hình minh họa Bài toán 4">
  <figcaption>Hình 5: Hình vẽ minh họa Bài toán 4 với \(FD' \parallel BC\).</figcaption>
</figure>

Kéo dài $$BA$$ cắt $$EC$$ tại $$F$$. Ta có $$FD' \parallel BC$$

$$\Rightarrow \frac{AD'}{AC} = \frac{FD'}{BC} = \frac{ED'}{EB}. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ ta có $$BE = CA$$.

### Bài toán 5

Cho tam giác $$ABC$$ vuông tại $$A$$, đường cao $$AH$$. Gọi $$M$$ là trung điểm của $$AC$$, $$N$$ là trung điểm của $$HC$$, $$K$$ là hình chiếu vuông góc của $$A$$ trên $$BM$$. Tia $$CK$$ cắt $$AB$$ tại $$E$$. Chứng minh $$EH$$ song song với $$AN$$.

**Phân tích.** Để có $$EH \parallel AN$$ ta cần chứng minh $$\dfrac{BE}{BA} = \dfrac{BH}{BN}$$.

Kéo dài $$AK$$ cắt $$BC$$ tại $$I$$, gọi $$F$$ là giao điểm của $$AH$$ và $$BM$$. Ta có $$EI \parallel AC$$ nên $$\dfrac{BE}{BA} = \dfrac{BI}{BC}$$.

Lại có $$MN \parallel FH$$ nên $$\dfrac{BH}{BN} = \dfrac{BF}{BM}$$.

Do đó ta phải có $$\dfrac{BI}{BC} = \dfrac{BF}{BM}$$ tức cần phải chỉ ra ba điểm $$E, I, F$$ thẳng hàng. Điều này đúng vì $$F$$ là trực tâm của tam giác $$ABI$$.

**Lời giải.** Gọi $$I$$ là giao điểm của $$AK$$ và $$BC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/37-su-dung-mot-tinh-chat-quen-thuoc-de-giai-toan-fig6.svg" alt="Hình minh họa Bài toán 5">
  <figcaption>Hình 6: Hình vẽ minh họa Bài toán 5, chứng minh \(EH \parallel AN\).</figcaption>
</figure>

Ta có $$EI \parallel AC$$ nên $$\dfrac{BE}{BA} = \dfrac{BI}{BC}$$. (1)

Gọi $$F$$ là giao điểm của $$AH$$ và $$BM$$. Vì $$F$$ là trực tâm của tam giác $$ABI$$ nên $$I, E, F$$ thẳng hàng.

Do đó ta có $$\dfrac{BI}{BC} = \dfrac{BF}{BM}$$. (2)

Vì $$MN$$ là đường trung bình của tam giác $$AHC$$ nên $$MN \parallel AH$$, suy ra $$\dfrac{BF}{BM} = \dfrac{BH}{BN}$$. (3)

Từ $$(1), (2), (3)$$ ta có $$\dfrac{BE}{BA} = \dfrac{BH}{BN}$$, suy ra $$EH$$ song song với $$AN$$.

### Bài toán 6

Cho $$M$$ là một điểm nằm trên đoạn thẳng $$BC$$ ($$M$$ khác $$B$$ và $$C$$). Trên đường thẳng $$a$$ qua $$M$$ và vuông góc với $$BC$$ lấy điểm $$A$$. Đường trung tuyến $$BE$$ của tam giác $$ABC$$ cắt đường thẳng $$a$$ tại $$G$$. Gọi $$H$$ là trực tâm tam giác $$ABC$$. Chứng minh rằng đường thẳng $$d$$ đi qua $$H$$ và vuông góc với đường thẳng $$BG$$ luôn cắt $$BC$$ tại một điểm cố định khi điểm $$A$$ di động trên đường thẳng $$a$$.

**Phân tích.** Vì ba điểm $$B, M, C$$ cố định nên để có $$D$$ cố định thì tỉ số $$\dfrac{DM}{DC}$$ không đổi. Kéo dài tia $$CG$$ cắt $$AB$$ tại $$F$$. Vì $$G$$ nằm trên trung tuyến $$BE$$ nên ta có $$FM \parallel AC$$, suy ra

$$\frac{GM}{GA} = \frac{FM}{AC} = \frac{BM}{BC}$$

không đổi. Để có $$\dfrac{DM}{DC} = \dfrac{GM}{GA}$$ ta đi chứng minh $$GD$$ song song với $$AC$$.

**Lời giải.** Gọi $$D$$ là giao điểm của đường thẳng $$d$$ với đoạn $$BC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/37-su-dung-mot-tinh-chat-quen-thuoc-de-giai-toan-fig7.svg" alt="Hình minh họa Bài toán 6">
  <figcaption>Hình 7: Hình vẽ minh họa Bài toán 6, chứng minh điểm \(D\) cố định trên \(BC\).</figcaption>
</figure>

Dễ thấy $$H$$ là trực tâm của tam giác $$GBD$$ nên $$BH \perp GD$$.

Lại do $$H$$ là trực tâm của tam giác $$ABC$$ nên $$BH \perp AC$$.

Từ đó suy ra $$GD \parallel AC$$ nên $$\dfrac{DM}{DC} = \dfrac{GM}{GA}$$. (1)

Kéo dài $$CG$$ cắt $$AB$$ tại $$F$$ thì $$FM \parallel AC$$ nên $$\dfrac{GM}{GA} = \dfrac{FM}{AC} = \dfrac{BM}{BC}$$. (2)

Từ $$(1)$$ và $$(2)$$ suy ra $$\dfrac{DM}{DC} = \dfrac{BM}{BC}$$ (không đổi).

Vì $$M, C$$ cố định mà $$\dfrac{DM}{DC}$$ không đổi nên điểm $$D$$ cố định. Từ đây ta có điều phải chứng minh.

### Bài toán 7

Cho tam giác $$ABC$$ vuông tại $$A$$ có đường trung tuyến $$BO$$ cắt đường cao $$AH$$ tại $$D$$. Đường tròn đường kính $$AC$$ cắt đường thẳng $$CD$$ tại $$E$$. Chứng minh rằng $$\widehat{BEH} = 90^\circ$$.

**Lời giải 1.** Gọi $$F$$ là giao điểm của $$CE$$ và $$AB$$ thì $$FH \parallel AC$$ nên $$FH \perp AB$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/37-su-dung-mot-tinh-chat-quen-thuoc-de-giai-toan-fig8.svg" alt="Hình minh họa Bài toán 7 — Lời giải 1">
  <figcaption>Hình 8: Hình vẽ minh họa Bài toán 7 — Lời giải 1.</figcaption>
</figure>

Lại có $$\widehat{HEC} = \widehat{HAC} = \widehat{HBA}$$, suy ra tứ giác $$FEHB$$ nội tiếp, dẫn đến $$\widehat{BEH} = \widehat{BFH} = 90^\circ$$.

**Lời giải 2.** Gọi $$I$$ là hình chiếu vuông góc của $$A$$ trên $$BO$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/37-su-dung-mot-tinh-chat-quen-thuoc-de-giai-toan-fig9.svg" alt="Hình minh họa Bài toán 7 — Lời giải 2">
  <figcaption>Hình 9: Hình vẽ minh họa Bài toán 7 — Lời giải 2.</figcaption>
</figure>

Ta có $$OC^2 = OA^2 = OI \cdot OB \Rightarrow \dfrac{OC}{OI} = \dfrac{OB}{OC}$$.

Do đó các tam giác $$OCI$$ và $$OBC$$ đồng dạng nên $$\widehat{OCI} = \widehat{OBC}$$. (1)

Các tam giác $$DIA$$ và $$DHB$$ đồng dạng nên $$\dfrac{DI}{DH} = \dfrac{DA}{DB}$$. (2)

Các tam giác $$DCH$$ và $$DAE$$ đồng dạng nên $$\dfrac{DH}{DC} = \dfrac{DE}{DA}$$. (3)

Nhân theo vế $$(2)$$ và $$(3)$$ ta được $$\dfrac{DI}{DC} = \dfrac{DE}{DB}$$, suy ra các tam giác $$DIC$$ và $$DEB$$ đồng dạng nên $$\widehat{ICD} = \widehat{EBD}$$. (4)

Từ $$(1)$$ và $$(4)$$ ta có $$\widehat{OCE} = \widehat{EBC}$$, suy ra $$\widehat{AHE} = \widehat{EBC}$$.

Do đó $$\widehat{EBH} + \widehat{EHB} = \widehat{AHE} + \widehat{EHB} = 90^\circ \Rightarrow \widehat{BEH} = 90^\circ$$.

**Nhận xét.** Từ hai lời giải của bài toán trên cho thấy, lời giải 1 dễ dàng hơn trong việc định hướng, phân tích tìm lời giải. Lời giải 2 cũng khá hay nhưng việc vẽ thêm điểm $$I$$ và tìm hướng giải phức tạp hơn. Từ đây ta thấy ưu thế của tính chất ta đang áp dụng.

### Bài toán 8

Cho $$AB$$ là một dây cung khác đường kính của đường tròn $$(O)$$. $$C$$ là một điểm nằm trên cung nhỏ $$AB$$. Tiếp tuyến tại $$A$$ của đường tròn $$(O)$$ cắt tia $$BC$$ tại $$D$$. Lấy điểm $$E$$ đối xứng với $$A$$ qua $$D$$. Đường thẳng $$EC$$ cắt đường tròn $$(O)$$ tại điểm thứ hai $$F$$. Chứng minh rằng $$BE + BF \ge 2BA$$. Xác định vị trí điểm $$C$$ để đẳng thức xảy ra.

**Phân tích.** Từ bất đẳng thức cần chứng minh ta liên tưởng đến bất đẳng thức quen thuộc $$BE + BF \ge 2\sqrt{BE \cdot BF}$$. Dẫn đến việc chứng minh $$BA^2 = BE \cdot BF$$. Từ hệ thức này ta phải nghĩ đến việc chứng minh các tam giác $$ABE$$ và $$FBA$$ đồng dạng. Hai tam giác này có $$\widehat{BAE} = \widehat{BFA}$$. Việc còn lại là phải chứng minh $$\widehat{ABE} = \widehat{FBA}$$. Để chứng minh điều này ta kéo dài $$AC$$ cắt $$BE$$ tại $$I$$. Gọi $$K$$ là giao điểm của $$CF$$ và $$AB$$ ta có $$IK \parallel AE$$. Đến đây công việc còn lại dễ dàng hơn.

**Lời giải.** Kéo dài $$AC$$ cắt $$BE$$ tại $$I$$. Gọi $$K$$ là giao điểm của $$CF$$ và $$AB$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/37-su-dung-mot-tinh-chat-quen-thuoc-de-giai-toan-fig10.svg" alt="Hình minh họa Bài toán 8">
  <figcaption>Hình 10: Hình vẽ minh họa Bài toán 8 với \(IK \parallel AE\).</figcaption>
</figure>

Ta có $$IK \parallel AE$$ nên $$\widehat{KIA} = \widehat{EAI} = \widehat{ABC}$$, suy ra tứ giác $$BICK$$ nội tiếp nên $$\widehat{ABE} = \widehat{FCA} = \widehat{FBA}$$.

Kết hợp với $$\widehat{BAE} = \widehat{BFA}$$ ta được các tam giác $$ABE$$ và $$FBA$$ đồng dạng, suy ra

$$\frac{BA}{BF} = \frac{BE}{BA} \Rightarrow BA^2 = BE \cdot BF.$$

Từ đó ta có $$BE + BF \ge 2\sqrt{BE \cdot BF} = 2BA$$.

Dấu đẳng thức xảy ra khi $$BE = BF \Leftrightarrow \widehat{BEF} = \widehat{BFE} = \widehat{BAC}$$ hay $$\widehat{BEK} = \widehat{BAI}$$ hay hình thang $$AEIK$$ nội tiếp, suy ra $$AEIK$$ là hình thang cân. Suy ra tam giác $$BAE$$ cân tại $$B$$. Vậy dấu đẳng thức xảy ra khi $$C$$ là giao điểm của trung tuyến $$BD$$ của tam giác $$ABE$$ cân tại $$B$$ với đường tròn $$(O)$$.

### Bài toán 9

Cho tam giác $$ABC$$ cân tại $$A$$. Kẻ tia $$Bx$$ vuông góc với $$BA$$. Gọi $$D$$ là điểm đối xứng với $$C$$ qua $$Bx$$, $$E$$ là trung điểm của cạnh $$AB$$, $$F$$ là giao điểm của $$CE$$ và $$AD$$. Chứng minh tứ giác $$BDCF$$ nội tiếp.

**Phân tích.** Kéo dài tia $$BF$$ cắt $$AC$$ tại $$M$$, gọi $$N$$ là giao điểm của $$AD$$ và $$BC$$, ta đi chứng minh các tam giác $$MBC$$ và $$NDC$$ đồng dạng để suy ra $$\widehat{FBC} = \widehat{FDC}$$.

Với $$MN \parallel AB \parallel CD$$ ta dễ dàng suy ra được $$\widehat{NCD} = \widehat{MCB}$$ và $$\dfrac{CM}{CN} = \dfrac{CB}{CD}$$.

**Lời giải.** Gọi $$N$$ là giao điểm của $$AD$$ và $$BC$$, $$M$$ là giao điểm của $$BF$$ và $$AC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/37-su-dung-mot-tinh-chat-quen-thuoc-de-giai-toan-fig11.svg" alt="Hình minh họa Bài toán 9">
  <figcaption>Hình 11: Hình vẽ minh họa Bài toán 9, chứng minh tứ giác \(BDCF\) nội tiếp.</figcaption>
</figure>

Vì $$MN \parallel AB$$ nên các tam giác $$MNC$$ và $$ABC$$ đồng dạng.

Vì $$CD \parallel AB$$ nên $$\widehat{BCD} = \widehat{ABC}$$, suy ra các tam giác cân $$ABC$$ và $$BCD$$ đồng dạng.

Do đó các tam giác $$MCN$$ và $$BCD$$ đồng dạng nên ta có $$\dfrac{CM}{CB} = \dfrac{CN}{CD}$$.

Từ đó suy ra các tam giác $$MCB$$ và $$NCD$$ đồng dạng nên $$\widehat{FBC} = \widehat{FDC}$$, suy ra tứ giác $$BDCF$$ nội tiếp.

### Bài toán 10

Cho đường tròn tâm $$O$$, đường kính $$AB$$. $$P$$ là một điểm trên tiếp tuyến tại $$B$$ của đường tròn $$(O)$$ ($$P$$ khác $$B$$). Đường thẳng $$AP$$ cắt đường tròn $$(O)$$ tại $$C$$ khác $$A$$. $$D$$ là điểm đối xứng của $$C$$ qua $$O$$. Đường thẳng $$DP$$ cắt đường tròn $$(O)$$ tại điểm thứ hai $$E$$. Chứng minh rằng $$AE, BC, PO$$ đồng quy tại $$M$$. *(Trích đề VMO năm 2011)*

**Phân tích.** Gọi $$M$$ là giao điểm của $$PO$$ và $$CB$$. Kéo dài tia $$AM$$ cắt $$PD$$ tại $$E'$$, cắt $$PB$$ tại $$F$$. Ta đi chứng minh $$E'$$ thuộc $$(O)$$. Khi đó phải có $$E'C \perp E'D$$. Nhờ tính chất mở đầu ta thấy được $$CF \perp FP$$. Đến đây ta phải chứng minh tứ giác $$CE'FP$$ nội tiếp, để có điều này ta lại nghĩ đến $$\widehat{CPE'} = \widehat{CFE'}$$ hay $$\widehat{APD} = \widehat{BAF}$$. Do đó ta cần chứng minh các tam giác $$APD$$ và $$BAF$$ đồng dạng.

**Lời giải.** Gọi $$M$$ là giao điểm của $$PO$$ và $$CB$$. Kéo dài tia $$AM$$ cắt $$PD$$ tại $$E'$$, cắt $$PB$$ tại $$F$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/37-su-dung-mot-tinh-chat-quen-thuoc-de-giai-toan-fig12.svg" alt="Hình minh họa Bài toán 10">
  <figcaption>Hình 12: Hình vẽ minh họa Bài toán 10 (VMO 2011), chứng minh \(AE, BC, PO\) đồng quy tại \(M\).</figcaption>
</figure>

Áp dụng tính chất mở đầu vào tam giác $$APB$$ có trung tuyến $$PO$$ ta có $$CF \parallel AB$$ nên $$CF \perp PB$$.

Dễ thấy các tam giác $$BFC, BCP, ACB, ABP$$ đồng dạng nên ta có $$\dfrac{BF}{BC} = \dfrac{BC}{BP} = \dfrac{AB}{AP}$$, suy ra $$\dfrac{BF}{AB} = \dfrac{BC}{AP} = \dfrac{AD}{AP}$$ (do tứ giác $$ACBD$$ là hình chữ nhật), dẫn đến các tam giác $$APD$$ và $$BAF$$ đồng dạng, suy ra $$\widehat{APD} = \widehat{BAF}$$, dẫn đến $$\widehat{CPE'} = \widehat{CFE'}$$ nên tứ giác $$CPFE'$$ nội tiếp, suy ra $$\widehat{CE'P} = \widehat{CFP} = 90^\circ$$.

Từ đó suy ra tứ giác $$ACE'D$$ nội tiếp hay $$E' \in (O)$$ do đó $$E$$ và $$E'$$ trùng nhau. Vậy $$AE$$ đi qua $$M$$ hay $$AE, BC, PO$$ đồng quy tại $$M$$.

### Bài tập tương tự

**Bài 1.** Cho tam giác $$ABC$$ vuông tại $$A$$, đường cao $$AD$$. Gọi $$E$$ là trung điểm của $$AB$$. Trên đoạn $$AD$$ lấy điểm $$F$$ ($$F$$ khác $$A$$ và $$D$$), $$BF$$ và $$AC$$ cắt nhau tại $$G$$. Chứng minh rằng $$CF$$ vuông góc với $$AG$$. *(Nguyên bản in: "$$F$$ khác $$A$$ và $$B$$, $$BF$$ và $$AD$$ cắt nhau tại $$G$$".)*

**Bài 2.** Cho tam giác $$ABC$$ vuông cân tại $$A$$. Gọi $$D$$ là trung điểm của cạnh $$AB$$, $$E$$ là hình chiếu vuông góc của điểm $$A$$ trên cạnh $$CD$$. Chứng minh rằng $$EB^2 = EA \cdot EC$$.

**Bài 3.** Cho tam giác $$ABC$$ có $$AD$$ là đường trung tuyến. Gọi $$M$$ là trung điểm của $$AD$$. Các tia $$BM$$ và $$CM$$ lần lượt cắt $$AC, AB$$ tại $$E$$ và $$F$$. Chứng minh rằng

$$\frac{ME}{BM - ME} + \frac{MF}{CM - MF} = 1.$$

**Bài 4.** Cho tam giác $$ABC$$ có đường trung tuyến $$AM$$ cắt phân giác $$BD$$ tại $$E$$. Chứng minh rằng

$$\frac{EB}{ED} - \frac{BC}{BA} = 1.$$

**Bài 5.** Cho tam giác $$ABC$$ có đường trung tuyến $$AD$$, đường phân giác $$BE$$ và đường cao $$CF$$ đồng quy tại $$G$$. Đường thẳng qua $$B$$ và vuông góc với $$BC$$ cắt đường thẳng $$CF$$ tại $$I$$. Chứng minh rằng $$AI$$ song song với $$BE$$.

**Bài 6.** Cho tam giác $$ABC$$ vuông tại $$A$$ có $$AM$$ là đường trung tuyến và $$AH$$ là đường cao. Trên tia đối của tia $$AM$$ lấy điểm $$I$$. Gọi $$D, E$$ lần lượt là hình chiếu vuông góc của $$H$$ trên các đường thẳng $$AB, AC$$. Các tia $$HD$$ và $$HE$$ theo thứ tự cắt $$IB, IC$$ tại $$F, G$$. Chứng minh rằng $$IM$$ vuông góc với $$FG$$.
