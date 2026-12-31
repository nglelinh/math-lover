---
layout: ttt_article
title: "Tứ giác nội tiếp có hai đường chéo vuông góc"
issue: "180-181"
month: 2
year: 2018
lang: vi
section: "Bạn đọc phát hiện"
author: "Vũ Công Minh (GV. THCS Hồng Bàng, Hải Phòng)"
pages: "39-40"
order: 390
slug: "39-tu-giac-noi-tiep-co-hai-duong-cheo-vuong-goc"
permalink: /ttt/180-181/39-tu-giac-noi-tiep-co-hai-duong-cheo-vuong-goc/
---

*Chúng ta đã biết tới đường thẳng Euler của tam giác. Đó là đường thẳng đi qua ba điểm là trọng tâm $$G$$; trực tâm $$H$$ và tâm đường tròn ngoại tiếp $$O$$ của tam giác đó. Vậy đối với tứ giác thì sao? Bài viết này đề cập tới một phát hiện đẹp về một đường thẳng liên quan tới tứ giác nội tiếp có hai đường chéo vuông góc. Trước hết ta có bài toán xuất phát sau.*

### Bài toán 1

**Đề bài.** Cho tứ giác $$ABCD$$ có hai đường chéo vuông góc với nhau tại $$I$$. Kẻ $$IM$$ vuông góc với $$AB$$ tại $$M$$; $$IN$$ vuông góc với $$AD$$ tại $$N$$. Tia $$MI$$ cắt $$CD$$ tại $$P$$, tia $$NI$$ cắt $$CB$$ tại $$Q$$. Chứng minh rằng $$PQ$$ song song với $$BD$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/39-tu-giac-noi-tiep-co-hai-duong-cheo-vuong-goc-fig1.svg" alt="Hình vẽ Bài toán 1: Tứ giác ABCD có AC vuông góc BD tại I" />
  <figcaption>Tứ giác \(ABCD\) có hai đường chéo \(AC \perp BD\) tại \(I\) và đường thẳng qua \(C\) song song với \(BD\).</figcaption>
</figure>

Qua $$C$$ kẻ đường thẳng song song với $$BD$$ cắt $$IP$$ và $$IQ$$ lần lượt tại $$E$$ và $$F$$.

Từ đó

$$\dfrac{QB}{QC} = \dfrac{BI}{CF}; \qquad \dfrac{PD}{PC} = \dfrac{DI}{CE}. \quad (1)$$

Ta có $$\widehat{ABI} = \widehat{AIM} = \widehat{CIE}$$ và $$\widehat{ADI} = \widehat{AIN} = \widehat{CIF}$$.

Do đó

- $$\triangle ICE \backsim \triangle BIA$$ (g.g) nên $$\dfrac{IC}{BI} = \dfrac{CE}{IA}$$ hay $$BI \cdot CE = IC \cdot IA$$. $$(2)$$
- $$\triangle ICF \backsim \triangle DIA$$ (g.g) nên $$\dfrac{IC}{DI} = \dfrac{CF}{IA}$$ hay $$DI \cdot CF = IC \cdot IA$$. $$(3)$$

Từ $$(2)$$ và $$(3)$$ suy ra $$BI \cdot CE = DI \cdot CF$$ hay

$$\dfrac{BI}{CF} = \dfrac{DI}{CE}. \quad (4)$$

Từ $$(1)$$, $$(4)$$ ta có $$\dfrac{QB}{QC} = \dfrac{PD}{PC}$$.

Từ đó $$PQ \parallel BD$$.

**Nhận xét.** Vì $$PQ \parallel BD$$ nên $$\widehat{MPQ} = \widehat{MIB}$$ (đồng vị). Mặt khác $$\widehat{MIB} = \widehat{MAI}$$ (cùng phụ với $$\widehat{MBI}$$) và tứ giác $$AMIN$$ nội tiếp nên $$\widehat{MAI} = \widehat{MNI}$$. Do vậy $$\widehat{MNI} = \widehat{MPQ}$$. Từ đó tứ giác $$MNPQ$$ nội tiếp một đường tròn.

Bây giờ ta đi xác định tâm đường tròn ngoại tiếp tứ giác $$MNPQ$$.

Đường thẳng qua $$I$$ vuông góc với $$CD$$ tại $$P'$$ và cắt $$AB$$ tại $$M'$$. Đường thẳng qua $$I$$ vuông góc với $$CB$$ tại $$Q'$$ và cắt $$AD$$ tại $$N'$$.

Theo chứng minh trên ta có tứ giác $$M'N'P'Q'$$ nội tiếp một đường tròn.

Từ kết quả ở trên ta có $$PQ \parallel BD \parallel N'M'$$ và $$N'P \parallel AC \parallel M'Q$$. Mặt khác $$AC \perp BD$$ nên tứ giác $$M'N'PQ$$ là hình chữ nhật. Vậy $$N'Q = M'P$$. Gọi $$J$$ là giao điểm của hai đường chéo $$M'P$$ và $$N'Q$$ thì $$J$$ là trung điểm của $$M'P$$ và $$N'Q$$.

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/39-tu-giac-noi-tiep-co-hai-duong-cheo-vuong-goc-fig2.svg" alt="Hình vẽ đường tròn 8 điểm tâm J" />
  <figcaption>Tám điểm \(M, N, P, Q, M', N', P', Q'\) cùng nằm trên đường tròn tâm \(J\).</figcaption>
</figure>

Thấy rằng $$4$$ điểm $$N, N', Q, Q'$$ cùng nằm trên đường tròn tâm $$J$$ bán kính $$\dfrac{N'Q}{2}$$; $$4$$ điểm $$M, M', P, P'$$ nằm trên đường tròn tâm $$J$$ bán kính $$\dfrac{M'P}{2}$$. Do đó $$8$$ điểm $$M, N, P, Q, M', N', P', Q'$$ nằm trên một đường tròn tâm $$J$$. Vậy $$MNPQ$$ nội tiếp đường tròn tâm $$J$$ bán kính $$\dfrac{N'Q}{2}$$.

Một vấn đề đặt ra, nếu tứ giác $$ABCD$$ ban đầu nội tiếp trong một đường tròn ta có kết quả gì đặc biệt? Một trong những kết quả đó được trình bày dưới đây.

### Bài toán 2

**Đề bài.** Cho tứ giác $$ABCD$$ có hai đường chéo vuông góc tại $$I$$ và nội tiếp đường tròn tâm $$O$$. Đường thẳng qua $$I$$ vuông góc với $$AB$$ tại $$M$$ và cắt $$CD$$ tại $$P$$. Đường thẳng qua $$I$$ vuông góc với $$AD$$ tại $$N$$ và cắt $$BC$$ tại $$Q$$. Gọi $$J$$ là tâm đường tròn đi qua bốn điểm $$M, N, P, Q$$. Chứng minh rằng ba điểm $$O, J, I$$ thẳng hàng và $$JO = JI$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/39-tu-giac-noi-tiep-co-hai-duong-cheo-vuong-goc-fig3.svg" alt="Hình vẽ Bài toán 2: O, J, I thẳng hàng và JO = JI" />
  <figcaption>Tứ giác nội tiếp \(ABCD\) có \(AC \perp BD\) tại \(I\), chứng minh \(O, J, I\) thẳng hàng và \(JO = JI\).</figcaption>
</figure>

Theo nhận xét ở trên ta có tâm $$J$$ của đường tròn đi qua bốn điểm $$M, N, P, Q$$ là trung điểm của $$N'Q$$.

Mặt khác, do tứ giác $$ABCD$$ nội tiếp nên ta có $$\widehat{ADB} = \widehat{ACB}$$. Mà $$\widehat{ACB} = \widehat{BIQ'} = \widehat{N'ID}$$. Từ đó $$\widehat{ADB} = \widehat{N'ID}$$. Vậy $$\triangle N'DI$$ cân tại $$N'$$, suy ra $$N'$$ là trung điểm của $$AD$$. Chứng minh tương tự ta có $$Q$$ là trung điểm của $$BC$$. Do đó $$ON' \perp AD$$ và $$OQ \perp BC$$.

Tứ giác $$IN'OQ$$ là hình bình hành nên ta có $$O, J, I$$ thẳng hàng và $$JO = JI$$.

Tương tự ta có $$M'$$ và $$P$$ lần lượt là trung điểm của $$AB$$ và $$CD$$. Do vậy đường tròn tâm $$J$$ bán kính $$JQ$$ đi qua trung điểm các cạnh của tứ giác $$ABCD$$.

Sau đây ta xét bài toán ứng dụng những kết quả ở trên.

### Bài toán 3

**Đề bài.** Cho tam giác $$ABC$$ nhọn nội tiếp đường tròn tâm $$O$$. Kẻ đường cao $$AI$$. Gọi $$M$$ và $$N$$ thứ tự là trung điểm của $$AB$$ và $$AC$$. $$J$$ là trung điểm của $$OI$$. Chứng minh rằng $$JM = JN$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/39-tu-giac-noi-tiep-co-hai-duong-cheo-vuong-goc-fig4.svg" alt="Hình vẽ Bài toán 3: Tam giác ABC nội tiếp (O) với đường cao AI cắt (O) tại D" />
  <figcaption>Tam giác nhọn \(ABC\) nội tiếp \((O)\), đường cao \(AI\) kéo dài cắt \((O)\) tại \(D\).</figcaption>
</figure>

Tia $$AI$$ cắt đường tròn $$(O)$$ ở $$D$$. Ta có tứ giác $$ABDC$$ có hai đường chéo $$AD$$ và $$BC$$ vuông góc với nhau tại $$I$$ và nội tiếp đường tròn tâm $$O$$. Theo kết quả bài toán 2 thì trung điểm $$J$$ của $$OI$$ cách đều trung điểm các cạnh của tứ giác $$ABDC$$. Do đó ta có $$JM = JN$$.

*Cuối cùng, các bạn hãy áp dụng kết quả ở trên để giải các bài tập sau:*

### Bài toán 4

Cho hình bình hành $$ABCD$$ có $$\widehat{A} < 90^\circ$$. Trên các cạnh $$DA$$ và $$DC$$ lấy các điểm $$P$$ và $$Q$$ theo thứ tự sao cho $$\widehat{PBQ} = 90^\circ$$ và $$\widehat{ABP} = \widehat{CBQ}$$. Đường thẳng vuông góc với $$AD$$ tại $$A$$ cắt $$BQ$$ tại $$E$$, đường thẳng vuông góc với $$CD$$ tại $$C$$ cắt $$BP$$ tại $$F$$.

a) Chứng minh rằng $$DE = DF$$.

b) Gọi $$I$$ là hình chiếu của $$B$$ lên $$EF$$. Chứng minh rằng $$AI \perp IC$$.

### Bài toán 5

Cho tam giác $$ABC$$ nhọn nội tiếp đường tròn tâm $$O$$. Kẻ đường cao $$BI$$. Qua $$I$$ kẻ $$IH$$ và $$IK$$ thứ tự vuông góc với $$AB$$ và $$BC$$ ($$H \in AB$$; $$K \in BC$$). Gọi $$J$$ là trung điểm của $$OI$$. Chứng minh rằng $$JH = JK$$.

### Bài toán 6

Cho đường tròn $$(O)$$. Hai dây cung $$AB$$ và $$CD$$ vuông góc với nhau tại $$I$$. Chứng minh rằng đường thẳng đi qua trung điểm của $$AC$$ và $$BD$$ đi qua trung điểm của $$OI$$.
