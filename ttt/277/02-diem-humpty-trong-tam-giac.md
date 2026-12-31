---
layout: ttt_article
title: "Điểm Humpty trong tam giác"
slug: "02-diem-humpty-trong-tam-giac"
issue: "277"
month: 3
year: 2026
section: "Giải toán thế nào?"
author: "Nguyễn Văn Thanh (Trường THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
pages: "2-7"
order: 2
lang: vi
permalink: /ttt/277/02-diem-humpty-trong-tam-giac/
---

Khi nhắc đến tam giác, chúng ta sẽ liên tưởng ngay tới các điểm đặc biệt như trọng tâm, trực tâm, tâm đường tròn ngoại tiếp tam giác. Bên cạnh đó, trong tam giác còn có một điểm cũng khá đặc biệt nhưng ít được nhắc đến, đó là *điểm Humpty*. Trong bài viết này, tác giả xin gửi đến bạn đọc một số tính chất đẹp cùng với các bài toán khai thác thú vị xoay quanh điểm Humpty.

## Định nghĩa và các tính chất cơ bản

**Định nghĩa.** Cho tam giác $$ABC$$. Gọi $$w_1$$ là đường tròn đi qua $$A, B$$ và tiếp xúc với $$BC$$; $$w_2$$ là đường tròn đi qua $$A, C$$ và tiếp xúc với $$BC$$. Hai đường tròn $$w_1$$ và $$w_2$$ cắt nhau tại điểm thứ hai là $$K$$ ($$K$$ khác $$A$$). Khi đó $$K$$ được gọi là *điểm Humpty* ứng với đỉnh $$A$$ của tam giác $$ABC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/277/figures/diem-humpty-fig1.svg" alt="Định nghĩa điểm Humpty K ứng với đỉnh A của tam giác ABC">
  <figcaption>Hình 1. Điểm Humpty \(K\) ứng với đỉnh \(A\) của tam giác \(ABC\).</figcaption>
</figure>

Sau đây chúng ta sẽ đến với một số tính chất cơ bản của điểm Humpty. Cho tam giác $$ABC$$ nhọn không cân, có các đường cao $$BE, CF$$ cắt nhau tại $$H$$. Gọi $$K$$ là điểm Humpty ứng với đỉnh $$A$$, $$M$$ là trung điểm cạnh $$BC$$ và $$N$$ là điểm đối xứng với $$K$$ qua $$BC$$.

**Tính chất 1.** Ba điểm $$A, K, M$$ thẳng hàng.

**Chứng minh.** Gọi $$w_1$$ là đường tròn đi qua $$A, B$$ và tiếp xúc với $$BC$$; $$w_2$$ là đường tròn đi qua $$A, C$$ và tiếp xúc với $$BC$$; $$M'$$ là giao điểm của $$AK$$ với $$BC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/277/figures/diem-humpty-fig2.svg" alt="Chứng minh ba điểm A, K, M thẳng hàng">
  <figcaption>Hình 2. Minh họa Tính chất 1: ba điểm \(A, K, M\) thẳng hàng.</figcaption>
</figure>

Do $$BC$$ là tiếp tuyến chung của hai đường tròn $$w_1$$ và $$w_2$$ nên ta có $$M'B^2 = M'K \cdot M'A = M'C^2$$ dẫn đến $$M'B = M'C$$, suy ra $$M' \equiv M$$ tức ba điểm $$A, K, M$$ thẳng hàng.

**Tính chất 2.** Các tứ giác $$AEKF, BMKF, CMKE, BHKC$$ nội tiếp.

<figure class="ttt-figure">
  <img src="/public/ttt/277/figures/diem-humpty-fig3.svg" alt="Các tứ giác AEKF, BMKF, CMKE, BHKC nội tiếp">
  <figcaption>Hình 3. Minh họa Tính chất 2: bốn tứ giác nội tiếp liên quan đến điểm Humpty \(K\).</figcaption>
</figure>

**Chứng minh.** Do $$FM$$ là đường trung tuyến của tam giác $$BFC$$ vuông tại $$F$$ nên $$FM^2 = MB^2 = MK \cdot MA$$, suy ra $$FM$$ là tiếp tuyến của đường tròn ngoại tiếp tam giác $$AFK$$. Từ đó $$\widehat{KFM} = \widehat{KAB} = \widehat{KBM}$$, dẫn đến tứ giác $$BMKF$$ nội tiếp. Chứng minh tương tự, tứ giác $$CMKE$$ nội tiếp. Từ đó ta có $$\widehat{AFK} = \widehat{KMB} = \widehat{KEC}$$, suy ra tứ giác $$AEKF$$ nội tiếp. Lại có $$\widehat{BKC} = 180^\circ - (\widehat{KBC} + \widehat{KCB}) = 180^\circ - \widehat{BAC} = \widehat{BHC}$$, suy ra tứ giác $$BHKC$$ nội tiếp.

**Tính chất 3.** Tứ giác $$ABNC$$ nội tiếp và $$\widehat{BAN} = \widehat{CAK}$$.

**Chứng minh.** Do $$N$$ là điểm đối xứng với $$K$$ qua $$BC$$ nên $$\triangle BNC = \triangle BKC$$ và $$\widehat{BNC} = \widehat{BKC}$$. Mà theo tính chất 2, tứ giác $$BHKC$$ nội tiếp nên $$\widehat{BNC} = \widehat{BKC} = \widehat{BHC} = 180^\circ - \widehat{BAC}$$. Suy ra tứ giác $$ABNC$$ nội tiếp. Từ đó $$\widehat{NAC} = \widehat{NBC} = \widehat{KBC} = \widehat{BAK}$$ hay $$\widehat{NAK} + \widehat{CAK} = \widehat{BAN} + \widehat{NAK}$$, dẫn đến $$\widehat{BAN} = \widehat{CAK}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/277/figures/diem-humpty-fig4.svg" alt="Tứ giác ABNC nội tiếp và góc BAN bằng góc CAK">
  <figcaption>Hình 4. Minh họa Tính chất 3: tứ giác \(ABNC\) nội tiếp và \(\widehat{BAN} = \widehat{CAK}\).</figcaption>
</figure>

Điểm Humpty còn có nhiều tính chất đẹp khác nữa, bạn đọc có thể tìm hiểu thêm. Bây giờ chúng ta sẽ đến với một số bài toán vận dụng sau.

## Một số bài toán vận dụng

**Bài toán 1.** Cho tam giác $$ABC$$ nhọn không cân nội tiếp đường tròn $$(O)$$, có các đường cao $$AD, BE, CF$$ đồng quy tại trực tâm $$H$$. Gọi $$M, T$$ lần lượt là trung điểm của $$BC$$ và $$EF$$. Đường thẳng $$AT$$ cắt lại đường tròn $$(O)$$ tại điểm $$N$$. Đường thẳng $$AM$$ cắt lại đường tròn ngoại tiếp tam giác $$AEF$$ tại điểm $$K$$. Chứng minh rằng:

a) $$\widehat{BAN} = \widehat{CAM}$$.

b) $$AO$$ là tiếp tuyến của đường tròn ngoại tiếp tam giác $$AKN$$.

**Lời giải.**

a) Do $$AT, AM$$ theo thứ tự là trung tuyến của các tam giác $$AFE$$ và $$ACB$$, mà các tam giác $$AFE$$ và $$ACB$$ đồng dạng nên các tam giác $$AFT$$ và $$ACM$$ đồng dạng, suy ra $$\widehat{BAN} = \widehat{CAM}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/277/figures/diem-humpty-fig5.svg" alt="Hình vẽ Bài toán 1">
  <figcaption>Hình 5. Minh họa Bài toán 1.</figcaption>
</figure>

b) Dễ thấy $$K$$ là điểm Humpty ứng với đỉnh $$A$$ của tam giác $$ABC$$. Do $$\widehat{BAN} = \widehat{CAM}$$ nên theo tính chất 3 thì $$N$$ là điểm đối xứng với $$K$$ qua $$BC$$, suy ra $$KN \parallel AH$$ nên $$\widehat{ANK} = \widehat{DAN}$$. Gọi $$J$$ là trung điểm của cạnh $$AC$$. Xét tam giác $$ADB$$ vuông tại $$D$$ và tam giác $$AJO$$ vuông tại $$J$$, có $$\widehat{ABD} = \frac{1}{2}\widehat{AOC} = \widehat{AOJ}$$, suy ra các tam giác $$ADB$$ và $$AJO$$ đồng dạng nên $$\widehat{BAD} = \widehat{CAO}$$. Do đó

$$\widehat{ANK} = \widehat{DAN} = \widehat{BAN} - \widehat{BAD} = \widehat{CAM} - \widehat{CAO} = \widehat{MAO} = \widehat{KAO}.$$

Từ đây suy ra $$AO$$ là tiếp tuyến của đường tròn ngoại tiếp tam giác $$AKN$$.

**Bài toán 2.** Cho tam giác $$ABC$$ nhọn không cân có các đường cao $$BE, CF$$ cắt nhau tại $$H$$. Gọi $$I$$ là tâm đường tròn đường kính $$AH$$. Đường phân giác trong góc $$BAC$$ cắt lại đường tròn $$(I)$$ tại điểm $$D$$. Đường thẳng $$ID$$ cắt $$BC$$ tại điểm $$M$$.

a) Chứng minh rằng đường tròn $$(I)$$, đường tròn ngoại tiếp các tam giác $$FBM$$ và $$ECM$$ cùng đi qua một điểm, ta gọi điểm đó là $$K$$.

b) Gọi $$N$$ là trung điểm của $$EF$$. Chứng minh rằng tứ giác $$AINK$$ nội tiếp.

**Lời giải.**

a) Do $$AD$$ là đường phân giác trong góc $$BAC$$ nên $$D$$ là điểm chính giữa cung $$EF$$ của đường tròn $$(I)$$, suy ra $$ID \perp EF$$. Lại có tứ giác $$BCEF$$ nội tiếp đường tròn đường kính $$BC$$ nên $$EF$$ là dây cung chung của đường tròn $$(I)$$ và đường tròn đường kính $$BC$$. Từ đó suy ra đường thẳng $$ID$$ đi qua tâm của đường tròn đường kính $$BC$$, hay $$M$$ chính là trung điểm của $$BC$$. Theo tính chất 2, ta có đường tròn $$(I)$$, đường tròn ngoại tiếp các tam giác $$FBM$$ và $$ECM$$ cùng đi qua một điểm $$K$$ cũng chính là điểm Humpty ứng với đỉnh $$A$$ của tam giác $$ABC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/277/figures/diem-humpty-fig6.svg" alt="Hình vẽ Bài toán 2">
  <figcaption>Hình 6. Minh họa Bài toán 2.</figcaption>
</figure>

b) Do $$K$$ là điểm Humpty ứng với đỉnh $$A$$ nên theo tính chất 1, ta có ba điểm $$A, K, M$$ thẳng hàng và $$MB^2 = MC^2 = MF^2 = ME^2 = MK \cdot MA$$. Từ đó $$MF, ME$$ là hai tiếp tuyến của đường tròn $$(I)$$. Khi đó tam giác $$IEM$$ vuông tại $$E$$ có đường cao $$EN$$ nên $$ME^2 = MN \cdot MI$$. Do đó ta có $$MK \cdot MA = MN \cdot MI$$, suy ra tứ giác $$AINK$$ nội tiếp.

**Bài toán 3.** Cho tam giác $$ABC$$ nhọn không cân có các đường cao $$AD, BE, CF$$. Hai đường tròn đi qua hai điểm $$A, F$$ và tiếp xúc với đường thẳng $$BC$$ tại $$P, Q$$ sao cho $$B$$ nằm giữa $$C$$ và $$Q$$. Chứng minh rằng:

a) Tam giác $$APQ$$ và tam giác $$ABC$$ có cùng trực tâm.

b) Giao điểm của hai đường thẳng $$PE$$ và $$QF$$ nằm trên đường tròn ngoại tiếp tam giác $$AEF$$.

**Lời giải.**

a) Theo giả thiết ta có $$F$$ là điểm Humpty ứng với đỉnh $$A$$ của tam giác $$APQ$$. Theo tính chất 1, suy ra $$B$$ là trung điểm của $$PQ$$. Gọi $$H$$ là trực tâm của tam giác $$APQ$$. Theo tính chất 2, điểm $$F$$ nằm trên đường tròn đường kính $$AH$$ nên $$HF \perp AB$$, dẫn đến điểm $$H$$ thuộc đường thẳng $$CF$$. Mặt khác, $$AH \perp BC$$ nên rõ ràng $$H$$ là trực tâm của tam giác $$ABC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/277/figures/diem-humpty-fig7.svg" alt="Hình vẽ Bài toán 3">
  <figcaption>Hình 7. Minh họa Bài toán 3.</figcaption>
</figure>

b) Kẻ đường kính $$AK$$ của đường tròn ngoại tiếp tam giác $$APQ$$. Ta có $$QH \parallel KP$$ (cùng vuông góc với $$AP$$) và $$PH \parallel KQ$$ (cùng vuông góc với $$AQ$$), suy ra tứ giác $$PHQK$$ là hình bình hành nên $$KH$$ đi qua trung điểm $$B$$ của $$PQ$$, dẫn đến bốn điểm $$K, B, H, E$$ thẳng hàng, đồng thời $$\widehat{AEK} = 90^\circ$$ nên điểm $$E$$ thuộc đường tròn ngoại tiếp tam giác $$APQ$$.

Gọi $$T$$ là giao điểm của $$PE$$ và $$QF$$, ta có

$$\widehat{AFT} = \widehat{FQA} + \widehat{FAQ} = \widehat{FQA} + \widehat{FQP} = \widehat{AQP} = 180^\circ - \widehat{AEP} = 180^\circ - \widehat{AET},$$

suy ra tứ giác $$AFTE$$ nội tiếp, tức $$T$$ nằm trên đường tròn ngoại tiếp tam giác $$AEF$$.

**Bài toán 4.** Cho tam giác $$ABC$$ nhọn không cân có các đường cao $$AD, BE, CF$$ đồng quy tại trực tâm $$H$$. Gọi $$P, N$$ lần lượt là điểm đối xứng với $$H, E$$ qua đường thẳng $$BC$$. Giả sử đường tròn ngoại tiếp tam giác $$AFP$$ cắt đường thẳng $$BC$$ tại hai điểm phân biệt $$X, Y$$. Chứng minh rằng:

a) $$C$$ là trung điểm của $$XY$$.

b) Ba điểm $$F, D, N$$ thẳng hàng.

**Lời giải.**

a) Do $$P$$ đối xứng với $$H$$ qua $$BC$$ nên tam giác $$XPH$$ cân tại $$X$$, suy ra $$\widehat{XHP} = \widehat{XPH} = \widehat{XYA}$$.

Do đó $$\widehat{XYA} + \widehat{HXY} = \widehat{XHP} + \widehat{HXY} = 90^\circ$$, dẫn đến $$XH \perp AY$$. Kết hợp với $$AH \perp XY$$ ta được $$H$$ là trực tâm tam giác $$AXY$$.

Mặt khác, các tứ giác $$AEHF$$ và $$AFXY$$ nội tiếp nên $$BH \cdot BE = BF \cdot BA = BX \cdot BY$$, dẫn đến tứ giác $$XHEY$$ nội tiếp.

Như vậy, $$E$$ chính là giao điểm của đường tròn đường kính $$AH$$ và đường tròn ngoại tiếp tam giác $$XHY$$. Theo tính chất 2 thì $$E$$ là điểm Humpty ứng với đỉnh $$A$$ của tam giác $$AXY$$ nên $$AE$$ đi qua trung điểm của đoạn thẳng $$XY$$, tức $$C$$ là trung điểm của $$XY$$.

<figure class="ttt-figure">
  <img src="/public/ttt/277/figures/diem-humpty-fig8.svg" alt="Hình vẽ Bài toán 4">
  <figcaption>Hình 8. Minh họa Bài toán 4.</figcaption>
</figure>

b) Do $$E$$ là điểm Humpty ứng với đỉnh $$A$$ của tam giác $$AXY$$ nên theo tính chất 3, ta có $$\widehat{YAC} = \widehat{XAN} = \widehat{XFN}$$.

Mặt khác, ta có

$$\widehat{XFD} = \widehat{XFA} - \widehat{DFA} = (180^\circ - \widehat{AYX}) - (180^\circ - \widehat{ACD}) = \widehat{ACD} - \widehat{AYX} = \widehat{YAC}.$$

Do đó $$\widehat{XFN} = \widehat{XFD}$$, suy ra ba điểm $$F, D, N$$ thẳng hàng.

**Bài toán 5.** Cho hai đường tròn $$(O_1)$$ và $$(O_2)$$ cắt nhau tại hai điểm phân biệt $$A, B$$. Một tiếp tuyến chung của hai đường tròn tiếp xúc với $$(O_1)$$ tại $$C$$ và tiếp xúc với $$(O_2)$$ tại $$D$$, đồng thời các điểm $$B, C, D$$ nằm cùng phía có bờ là $$O_1O_2$$. Các tiếp tuyến tại $$C$$ và $$D$$ của đường tròn $$(O)$$ ngoại tiếp tam giác $$ACD$$ cắt nhau tại $$S$$. Qua $$S$$ kẻ đường thẳng song song với tiếp tuyến tại $$A$$ của đường tròn $$(O)$$, đường thẳng này cắt $$AC$$ tại $$P$$ và cắt $$AD$$ tại $$Q$$.

a) Chứng minh rằng $$S$$ là tâm của đường tròn ngoại tiếp tứ giác $$CDQP$$.

b) Gọi $$H$$ là điểm đối xứng của $$B$$ qua đường thẳng $$CD$$. Chứng minh rằng ba điểm $$A, S, H$$ thẳng hàng.

<figure class="ttt-figure">
  <img src="/public/ttt/277/figures/diem-humpty-fig9.svg" alt="Hình vẽ Bài toán 5">
  <figcaption>Hình 9. Minh họa Bài toán 5.</figcaption>
</figure>

**Lời giải.**

a) Gọi $$At$$ là tiếp tuyến tại $$A$$ của đường tròn $$(O)$$. Do $$At \parallel PQ$$ nên ta có $$\widehat{CPS} = \widehat{CAt} = \widehat{ADC} = \widehat{SCP}$$, suy ra tam giác $$SPC$$ cân tại $$S$$.

Chứng minh tương tự, tam giác $$SQD$$ cũng cân tại $$S$$.

Kết hợp với $$S$$ là giao điểm của các tiếp tuyến tại $$C$$ và $$D$$ của đường tròn $$(O)$$ ta được $$SP = SC = SD = SQ$$, suy ra $$S$$ là tâm của đường tròn ngoại tiếp tứ giác $$CDQP$$.

b) Ta thấy $$B$$ là điểm Humpty ứng với đỉnh $$A$$ của tam giác $$ACD$$, theo tính chất 1 thì đường thẳng $$AB$$ đi qua trung điểm $$M$$ của đoạn $$CD$$. Lại do $$H$$ là điểm đối xứng của $$B$$ qua đường thẳng $$CD$$, theo tính chất 3 thì $$\widehat{PAH} = \widehat{DAM}$$ (1).

Do $$AS, AM$$ theo thứ tự là trung tuyến của các tam giác $$PAQ$$ và $$DAC$$, mà hai tam giác này đồng dạng nên các tam giác $$PAS$$ và $$DAM$$ đồng dạng, suy ra $$\widehat{PAS} = \widehat{DAM}$$ (2).

Từ (1) và (2) suy ra $$\widehat{PAH} = \widehat{PAS}$$, suy ra ba điểm $$A, S, H$$ thẳng hàng.

**Bài toán 6.** Cho hai đường tròn $$(O)$$ và $$(O')$$ cắt nhau tại hai điểm phân biệt $$A, B$$. Một tiếp tuyến chung của hai đường tròn tiếp xúc với $$(O)$$ tại $$C$$ và tiếp xúc với $$(O')$$ tại $$D$$, đồng thời $$B, C, D$$ nằm cùng phía có bờ là $$OO'$$. Gọi $$E$$ là giao điểm của hai đường thẳng $$BC$$ và $$AD$$, $$F$$ là giao điểm của hai đường thẳng $$BD$$ và $$AC$$, $$G$$ là giao điểm của hai đường thẳng $$EF$$ và $$AB$$, $$H$$ là hình chiếu vuông góc của $$G$$ lên $$CD$$. Chứng minh rằng:

a) $$EF$$ song song với $$CD$$.

b) $$\widehat{CAB} = \widehat{DAH}$$.

**Lời giải.**

a) Ta có

$$\widehat{EBD} = \widehat{BCD} + \widehat{BDC} = \widehat{CAB} + \widehat{BAD} = \widehat{FAE},$$

suy ra tứ giác $$AEBF$$ nội tiếp nên ta có $$\widehat{FEC} = \widehat{CAB} = \widehat{ECD}$$, dẫn đến $$EF \parallel CD$$.

<figure class="ttt-figure">
  <img src="/public/ttt/277/figures/diem-humpty-fig10.svg" alt="Hình vẽ Bài toán 6">
  <figcaption>Hình 10. Minh họa Bài toán 6.</figcaption>
</figure>

b) Ta thấy $$B$$ là điểm Humpty ứng với đỉnh $$A$$ của tam giác $$ACD$$, theo tính chất 1 thì đường thẳng $$AB$$ đi qua trung điểm $$M$$ của đoạn $$CD$$. Qua điểm $$B$$ kẻ đường thẳng vuông góc với $$CD$$ tại $$N$$, đồng thời cắt $$AH$$ tại $$J$$. Theo định lí Menelaus trong tam giác $$ACM$$ với cát tuyến $$FBD$$ ta có $$\frac{FC}{FA} \cdot \frac{BA}{BM} \cdot \frac{DM}{DC} = 1$$ hay

$$\frac{FC}{FA} = \frac{2BM}{BA}. \qquad (1)$$

Do $$FG \parallel CM$$ nên theo định lí Thales ta có

$$\frac{FC}{FA} = \frac{GM}{GA}. \qquad (2)$$

Từ (1) và (2) ta có $$\frac{GM}{GA} = \frac{2BM}{BA}$$ hay $$\frac{AG}{AB} = \frac{GM}{2BM}$$.

Do $$GH \parallel BJ$$ nên theo định lí Thales ta có $$\frac{AG}{AB} = \frac{GH}{BJ}$$ và $$\frac{GM}{BM} = \frac{GH}{BN}$$. Từ đó ta có $$\frac{GH}{BJ} = \frac{GH}{2BN}$$, suy ra $$BJ = 2BN$$ nên $$J$$ đối xứng với $$B$$ qua $$CD$$. Theo tính chất 3 ta có $$\widehat{CAJ} = \widehat{DAB}$$, dẫn đến $$\widehat{CAB} = \widehat{DAH}$$.

## Bài tập tự luyện

Trên đây là một số khai thác nhỏ về điểm Humpty trong tam giác. Sau cùng, chúng ta cùng đến với một số bài tập tự luyện.

**Bài 1.** Cho tam giác $$ABC$$ nhọn không cân nội tiếp đường tròn $$(O)$$ có các đường cao $$BE, CF$$ cắt nhau tại trực tâm $$H$$. Gọi $$D$$ là trung điểm của $$BC$$, $$P$$ là giao điểm của tia $$DA$$ với đường tròn ngoại tiếp tam giác $$HBC$$. $$BP$$ cắt $$AC$$ tại $$U$$, $$CP$$ cắt $$AB$$ tại $$V$$. $$X$$ là giao điểm thứ hai của $$BC$$ với đường tròn ngoại tiếp tam giác $$PUC$$.

a) Chứng minh rằng tam giác $$XUV$$ cân.

b) Tia $$DH$$ cắt đường tròn $$(O)$$ tại $$G$$, $$AG$$ cắt $$BC$$ tại $$S$$. Chứng minh rằng ba điểm $$S, H, P$$ thẳng hàng.

**Bài 2.** Cho tam giác $$ABC$$ ($$AB < AC$$) nhọn, không cân nội tiếp đường tròn $$(O)$$. Các đường cao $$AD, BE, CF$$ cắt nhau tại $$H$$. Gọi $$M$$ là trung điểm cạnh $$BC$$. Đường tròn $$(J)$$ ngoại tiếp tam giác $$AEF$$ cắt đường tròn $$(O)$$ tại điểm thứ hai là $$K$$. Đường thẳng $$AM$$ cắt đường tròn $$(J)$$ tại điểm thứ hai là $$Q$$. $$AK$$ cắt $$BC$$ tại $$L$$. Chứng minh rằng:

a) Tứ giác $$LBQE$$ nội tiếp.

b) Các đường thẳng $$KF, EA, BC$$ đồng quy.

**Bài 3.** Cho đường tròn $$(O)$$ và dây $$BC$$ cố định, điểm $$A$$ thay đổi trên cung lớn $$BC$$ của đường tròn $$(O)$$. Gọi $$D$$ là trung điểm của $$BC$$ và $$BE, CF$$ là các đường cao của tam giác $$ABC$$. Hai đường tròn ngoại tiếp tam giác $$DBF$$ và tam giác $$DCE$$ cắt nhau tại điểm thứ hai là $$K$$.

a) Chứng minh rằng $$K$$ luôn thuộc một đường tròn cố định.

b) Lấy $$T$$ trên đường tròn $$(O)$$ sao cho $$KT \perp BC$$ và $$A, T$$ khác phía với $$BC$$. Các đường thẳng $$AB, BT$$ cắt lại đường tròn ngoại tiếp tam giác $$AKT$$ tại điểm thứ hai lần lượt là $$M, N$$. Gọi $$I$$ là trung điểm $$MN$$. Chứng minh rằng $$D$$ thuộc đường tròn ngoại tiếp tam giác $$ATI$$.
