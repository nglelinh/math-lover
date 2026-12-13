---
layout: ttt_article
title: "Chứng minh đường thẳng, đường tròn luôn đi qua điểm cố định"
issue: "182"
section: "Học ra sao? Giải toán thế nào?"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
pages: "4–6"
order: 40
---

*Bài toán chứng minh một đường thẳng hay một đường tròn luôn đi qua một điểm cố định là dạng toán hay và khó thường xuất hiện trong đề thi chọn học sinh giỏi các lớp 8 và 9, thi vào lớp 10 các trường THPT. Bài viết này sẽ giúp các bạn nắm rõ hơn phương pháp giải dạng toán này.*

**Phương pháp dự đoán điểm cố định.** *Để giải dạng toán này ta cần dự đoán được điểm cố định mà đường thẳng hoặc đường tròn đang xét luôn đi qua. Muốn dự đoán được điểm cố định ta cần vẽ ít nhất hai vị trí của đường thẳng hoặc đường tròn đó. Sau đây chúng ta xét một số bài toán minh họa.*

**Bài toán 1.** Cho tam giác $$ABC$$ ($$AB < AC$$) nội tiếp đường tròn $$(O)$$. Gọi $$M$$ (khác $$A, C$$) là điểm trên cung $$BC$$ (có chứa $$A$$) của đường tròn $$(O)$$. Các tia $$BA, CM$$ cắt nhau tại $$D$$, các tia $$MA, CB$$ cắt nhau tại $$E$$. Gọi $$N$$ là giao điểm của đường tròn ngoại tiếp tam giác $$CDE$$ và đường tròn $$(O)$$ ($$N$$ khác $$C$$). Gọi $$K$$ là trung điểm của $$DE$$. Chứng minh rằng đường thẳng $$NK$$ luôn đi qua một điểm cố định khi $$M$$ di động trên cung $$BC$$ có chứa $$A$$.

**Hướng dẫn.** *Ta vẽ hai vị trí của điểm $$M$$ và nhận thấy $$NK$$ luôn đi qua điểm cố định $$A$$.*

**Lời giải.** Xét $$M$$ thuộc cung $$AC$$ (xét tương tự khi $$M$$ thuộc cung $$AB$$).

<figure class="ttt-figure">
  <img src="/public/ttt/182/figures/04-chung-minh-duong-thang-duong-tron-luon-di-qua-diem-co-dinh-fig1.svg" alt="Hình vẽ Bài toán 1: đường tròn (O) và đường tròn ngoại tiếp tam giác CDE" />
  <figcaption>Hình vẽ Bài toán 1</figcaption>
</figure>

Gọi $$T$$ là giao điểm của $$NA$$ và $$DE$$. Ta có $$\widehat{TAD} = \widehat{BAN}$$ (đối đỉnh); $$\widehat{TDN} = \widehat{NCE}$$ ($$= \widehat{BAN}$$).

Suy ra $$\widehat{TAD} = \widehat{TDN}$$.

Do đó $$\triangle TAD \backsim \triangle TDN$$ (g.g).

Suy ra $$\frac{TA}{TD} = \frac{TD}{TN} \Rightarrow TA \cdot TN = TD^2$$.

Mặt khác $$\widehat{TAE} = \widehat{MAN}$$ (đối đỉnh); $$\widehat{TEN} = \widehat{MAN}$$ (cùng bù với $$\widehat{DCN}$$).

Suy ra $$\widehat{TAE} = \widehat{TEN}$$.

Do đó $$\triangle TAE \backsim \triangle TEN$$ (g.g).

Suy ra $$\frac{TA}{TE} = \frac{TE}{TN} \Rightarrow TA \cdot TN = TE^2$$.

Ta có $$TD^2 = TA \cdot TN = TE^2$$.

Suy ra $$TD = TE$$, từ đó $$T$$ và $$K$$ trùng nhau.

Do đó $$N, K, A$$ thẳng hàng.

Vậy đường thẳng $$NK$$ luôn đi qua điểm $$A$$ cố định.

**Bài toán 2.** Cho tam giác $$ABC$$ ($$\widehat{A} < 90^\circ$$) cân tại $$A$$ nội tiếp đường tròn $$(O; R)$$. Gọi $$M$$ (khác $$B$$) là điểm trên cung $$AB$$ không chứa điểm $$C$$. Vẽ $$BD$$ vuông góc với $$MC$$ tại $$D$$. Vẽ $$CE$$ vuông góc với $$MB$$ tại $$E$$. Gọi $$K$$ là giao điểm của $$BD$$ và $$CE$$. Chứng minh rằng đường phân giác của góc $$CKD$$ luôn đi qua một điểm cố định khi điểm $$M$$ di động trên cung $$AB$$ không chứa điểm $$C$$.

**Hướng dẫn.** *Ta vẽ hai vị trí của $$M$$ và dự đoán đường phân giác của góc $$CKD$$ luôn đi qua một điểm cố định $$H$$ là trực tâm tam giác $$ABC$$.*

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/182/figures/04-chung-minh-duong-thang-duong-tron-luon-di-qua-diem-co-dinh-fig2.svg" alt="Hình vẽ Bài toán 2: tam giác cân ABC nội tiếp (O), trực tâm H, đường kính BN" />
  <figcaption>Hình vẽ Bài toán 2</figcaption>
</figure>

Gọi $$H$$ là trực tâm của tam giác $$ABC$$.

Vẽ đường kính $$BN$$ của đường tròn $$(O)$$.

Dễ thấy $$MK \parallel AH \parallel NC$$, $$MN \parallel CK$$ và $$AN \parallel CH$$ nên các tứ giác $$MNCK, ANCH$$ là các hình bình hành.

Suy ra $$MK = NC = AH$$.

Do đó tứ giác $$MAHK$$ là hình bình hành.

Suy ra $$\widehat{AMK} + \widehat{MKH} = 180^\circ$$.

Mà $$\widehat{DMK} + \widehat{MKD} = 90^\circ$$ nên $$\widehat{AMC} + \widehat{DKH} = 90^\circ$$.

Ta có $$\widehat{AMC} + \widehat{BAH} = \widehat{ABC} + \widehat{BAH} = 90^\circ$$.

Do đó $$\widehat{DKH} = \widehat{BAH} = \frac{\widehat{BAC}}{2}$$.

Mà $$\widehat{DKC} = \widehat{BMC} = \widehat{BAC}$$.

Từ đó ta có $$\widehat{DKH} = \frac{\widehat{DKC}}{2}$$.

Suy ra $$KH$$ là tia phân giác của góc $$CKD$$.

Vậy đường phân giác của góc $$CKD$$ luôn đi qua một điểm cố định $$H$$.

**Bài toán 3.** Cho hai đường tròn $$(O)$$ và $$(O')$$ cắt nhau tại $$A$$ và $$B$$. Đường thẳng $$d$$ đi qua $$A$$ cắt các đường tròn $$(O)$$ và $$(O')$$ thứ tự tại $$C$$ và $$D$$ ($$A$$ nằm giữa $$C$$ và $$D$$). Chứng minh rằng đường trung trực của đoạn thẳng $$CD$$ luôn đi qua một điểm cố định khi đường thẳng $$d$$ di động nhưng luôn đi qua $$A$$.

**Hướng dẫn.** *Vẽ thêm đường thẳng $$d'$$ vuông góc với $$AB$$ tại $$A$$, $$d'$$ cắt các đường tròn $$(O)$$ và $$(O')$$ thứ tự tại $$C'$$ và $$D'$$. Các đường trung trực của $$CD$$ và $$C'D'$$ cắt nhau tại $$K$$. Ta dự đoán $$\widehat{ABK} = 90^\circ$$. Từ đó ta phát hiện được điểm cố định là trung điểm $$K$$ của $$MN$$ với $$AM$$ và $$AN$$ thứ tự là đường kính các đường tròn $$(O)$$ và $$(O')$$.*

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/182/figures/04-chung-minh-duong-thang-duong-tron-luon-di-qua-diem-co-dinh-fig3.svg" alt="Hình vẽ Bài toán 3: hai đường tròn (O) và (O') cắt nhau tại A và B" />
  <figcaption>Hình vẽ Bài toán 3</figcaption>
</figure>

Vẽ đường kính $$AM$$ của đường tròn $$(O)$$ và đường kính $$AN$$ của đường tròn $$(O')$$.

Ta có $$M, N$$ cố định và $$\widehat{ACM} = 90^\circ$$; $$\widehat{ADN} = 90^\circ$$ nên $$CM \parallel DN$$.

Ta có tứ giác $$CDNM$$ là hình thang vuông.

Gọi $$I, K$$ thứ tự là trung điểm của $$CD, MN$$. Khi đó $$IK$$ là đường trung bình của hình thang $$CDNM$$ và $$K$$ cố định.

Vì $$IK \parallel CM \parallel DN$$ và $$MC \perp CD$$ nên $$IK \perp CD$$.

Do đó $$IK$$ là đường trung trực của $$CD$$.

Vậy đường trung trực của $$CD$$ luôn đi qua điểm cố định $$K$$ là trung điểm của $$MN$$.

**Bài toán 4.** Cho đoạn thẳng $$BC$$ cố định. Lấy điểm $$A$$ sao cho tam giác $$ABC$$ nhọn và $$AB \ne AC$$. Đường tròn $$(O)$$ đường kính $$BC$$ cắt các cạnh $$AB, AC$$ thứ tự tại $$D, E$$. Gọi $$M$$ là giao điểm các tia phân giác của các góc $$BAC$$ và $$DOE$$. Đường tròn ngoại tiếp tam giác $$BDM$$ cắt cạnh $$BC$$ tại $$N$$. Chứng minh rằng đường tròn ngoại tiếp tam giác $$EMN$$ luôn đi qua một điểm cố định khi điểm $$A$$ di động sao cho $$\triangle ABC$$ nhọn.

**Hướng dẫn.** *Vẽ hai vị trí của $$A$$ ta dự đoán đường tròn ngoại tiếp tam giác $$EMN$$ đi qua điểm $$C$$.*

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/182/figures/04-chung-minh-duong-thang-duong-tron-luon-di-qua-diem-co-dinh-fig4.svg" alt="Hình vẽ Bài toán 4: nửa đường tròn đường kính BC, tam giác ABC nhọn" />
  <figcaption>Hình vẽ Bài toán 4</figcaption>
</figure>

Trên cạnh $$AB$$ lấy điểm $$K$$ sao cho $$AK = AE$$.

Ta có $$\triangle AKM = \triangle AEM$$ (c.g.c).

Suy ra $$MK = ME$$, $$\widehat{AKM} = \widehat{AEM}$$.

Ta lại có $$\triangle OMD = \triangle OME$$ (c.g.c).

Suy ra $$MD = ME$$.

Do đó $$MK = ME = MD$$.

Suy ra tam giác $$MDK$$ cân tại $$M$$.

Do đó $$\widehat{MKD} = \widehat{MDA}$$.

Suy ra $$\widehat{MDA} + \widehat{AEM} = \widehat{MKD} + \widehat{AKM} = 180^\circ$$.

Từ đó suy ra tứ giác $$EMDA$$ nội tiếp.

Do đó $$\widehat{MNC} + \widehat{MEC} = \widehat{MDB} + \widehat{MDA} = 180^\circ$$.

Vậy đường tròn ngoại tiếp tam giác $$EMN$$ luôn đi qua điểm cố định $$C$$.

**Bài toán 5.** Cho tam giác $$ABC$$ cân tại $$A$$ ($$\widehat{BAC} > 90^\circ$$). $$T$$ là điểm trên tia đối của tia $$AC$$. Đường thẳng qua $$T$$ song song với $$AB$$ cắt $$BC$$ tại $$M$$, đường thẳng qua $$M$$ song song với $$AC$$ cắt $$AB$$ tại $$N$$. Chứng minh rằng đường tròn ngoại tiếp tam giác $$TAN$$ luôn đi qua một điểm cố định khác $$A$$ khi điểm $$T$$ di động trên tia đối của tia $$AC$$.

**Hướng dẫn.** *Vẽ thêm một điểm $$T'$$ trên tia đối của tia $$AC$$ ($$T'$$ khác $$T$$), tiếp tục vẽ các điểm $$M', N'$$, ta thấy đường tròn ngoại tiếp các tam giác $$TAN$$ và $$T'A'N'$$ cắt nhau tại $$A$$ và $$O$$ ($$O$$ là tâm đường tròn ngoại tiếp tam giác $$ABC$$).*

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/182/figures/04-chung-minh-duong-thang-duong-tron-luon-di-qua-diem-co-dinh-fig5.svg" alt="Hình vẽ Bài toán 5: tam giác cân ABC tù ở A, tâm ngoại tiếp O" />
  <figcaption>Hình vẽ Bài toán 5</figcaption>
</figure>

Gọi $$O$$ là tâm đường tròn ngoại tiếp tam giác $$ABC$$ khi đó $$O$$ cố định.

Từ $$AB = AC$$ và $$OB = OA = OC$$ suy ra $$\widehat{OBA} = \widehat{OAB} = \widehat{OAC} = \widehat{OCA}$$.

Mặt khác $$\widehat{OBN} + \widehat{OBA} = 180^\circ = \widehat{OAC} + \widehat{OAT}$$.

Do đó $$\widehat{OBN} = \widehat{OAT}$$.

Ta có $$\widehat{NMB} = \widehat{ACB}$$ (vì $$MN \parallel AC$$), $$\widehat{NBM} = \widehat{ABC}$$ (đối đỉnh) và $$\widehat{ABC} = \widehat{ACB}$$ nên $$\widehat{NMB} = \widehat{NBM}$$.

Do đó $$\triangle NBM$$ cân tại $$N$$, từ đó $$NB = NM$$.

Vì tứ giác $$MTAN$$ là hình bình hành nên $$TA = NM = NB$$.

Xét $$\triangle OBN$$ và $$\triangle OAT$$ có $$OB = OA$$, $$\widehat{OBN} = \widehat{OAT}$$; $$NB = TA$$.

Suy ra $$\triangle OBN = \triangle OAT$$ (c.g.c).

Do đó $$\widehat{ONA} = \widehat{OTA}$$.

Suy ra tứ giác $$TAON$$ nội tiếp.

Vậy đường tròn ngoại tiếp tam giác $$TAN$$ luôn đi qua điểm $$O$$ cố định khác $$A$$.

**Bài toán 6.** Cho tam giác $$ABC$$ và đường thẳng $$d$$ không song song và không cắt các cạnh của tam giác. Đường tròn $$(O)$$ đi qua $$B$$ và $$C$$, cắt đường thẳng $$d$$ tại $$D$$ và $$E$$. Chứng minh rằng đường tròn ngoại tiếp tam giác $$ADE$$ luôn đi qua một điểm cố định khi đường tròn $$(O)$$ di động luôn đi qua $$B$$ và $$C$$.

**Hướng dẫn.** *Vẽ thêm đường tròn $$(O')$$ đi qua $$B, C$$ ($$O'$$ khác $$O$$) cắt đường thẳng $$d$$ tại $$D', E'$$. Vẽ đường tròn ngoại tiếp tam giác $$AD'E'$$. Đường tròn này cắt đường tròn ngoại tiếp tam giác $$ADE$$ tại $$N$$, ta dự đoán $$N$$ thuộc $$MA$$ ($$M$$ là giao điểm của $$BC$$ và $$d$$).*

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/182/figures/04-chung-minh-duong-thang-duong-tron-luon-di-qua-diem-co-dinh-fig6.svg" alt="Hình vẽ Bài toán 6: tam giác ABC, đường tròn (O) qua B, C cắt d tại D, E" />
  <figcaption>Hình vẽ Bài toán 6</figcaption>
</figure>

Gọi $$M$$ là giao điểm của $$BC$$ và $$d$$, ta có $$M$$ cố định.

Xét $$\triangle MCE$$ và $$\triangle MDB$$ có $$\widehat{CME}$$ chung; $$\widehat{MCE} = \widehat{MDB}$$.

Do đó $$\triangle MCE \backsim \triangle MDB$$ (g.g).

Suy ra $$\frac{MC}{MD} = \frac{ME}{MB} \Rightarrow ME \cdot MD = MB \cdot MC$$. (1)

Gọi $$N$$ là giao điểm của $$MA$$ và đường tròn ngoại tiếp tam giác $$ADE$$.

Chứng minh tương tự: $$ME \cdot MD = MN \cdot MA$$. (2)

Từ (1) và (2) suy ra $$MN \cdot MA = MC \cdot MB$$.

Suy ra $$MN = \frac{MC \cdot MB}{MA}$$ không đổi.

Do đó điểm $$N$$ cố định.

Vậy đường tròn ngoại tiếp tam giác $$ADE$$ luôn đi qua một điểm cố định $$N$$ khác $$A$$.

## Bài tập vận dụng

**Bài 1.** Cho đường tròn $$(O)$$. Vẽ hai đường kính $$AB, CD$$. Tiếp tuyến của đường tròn tại $$B$$ cắt $$AC$$ ở $$M$$. $$MD$$ cắt đường tròn $$(O)$$ tại $$E$$ ($$E$$ khác $$D$$). $$AE$$ cắt $$BC$$ tại $$N$$. Chứng minh rằng đường thẳng $$MN$$ luôn đi qua một điểm cố định khi hai đường kính $$AB, CD$$ thay đổi.

**Bài 2.** Cho đường tròn $$(O)$$ và điểm $$A$$ cố định nằm ngoài đường tròn $$(O)$$. Đường kính $$BC$$ không đi qua $$A$$. Chứng minh rằng đường tròn ngoại tiếp tam giác $$ABC$$ luôn đi qua một điểm cố định khi $$BC$$ di động luôn đi qua $$O$$.
