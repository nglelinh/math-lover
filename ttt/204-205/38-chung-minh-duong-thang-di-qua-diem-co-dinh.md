---
layout: ttt_article
title: "Chứng minh đường thẳng đi qua điểm cố định"
issue: "204-205"
order: 380
pages: "38-42"
section: "Giải toán thế nào?"
author: "Nguyễn Xuân Cảnh (Trường THCS Lý Tự Trọng, Bình Xuyên, Vĩnh Phúc)"
---

Trong các bài toán hình học thì dạng toán chứng minh đường thẳng đi qua điểm cố định là một trong những dạng bài khó, hay gặp trong các đề thi học sinh giỏi cấp tỉnh và thi vào trường THPT chuyên.

Để chứng minh đường thẳng đi qua điểm cố định ta thường đi theo các bước sau:

- *Tìm hiểu nội dung bài toán*: Trong bước này cần xác định rõ yếu tố cố định, quan hệ giữa các yếu tố không đổi với các yếu tố thay đổi, tìm mối quan hệ giữa các yếu tố đó.
- *Dự đoán điểm cố định*: Dựa vào những vị trí đặc biệt của yếu tố chuyển động để dự đoán điểm cố định bằng cách lấy một vài vị trí đặc biệt cộng với các đặc điểm bất biến khác như tính chất đối xứng, song song, thẳng hàng...
- *Tìm tòi hướng giải*: Từ việc dự đoán điểm cố định, tìm mối quan hệ giữa điểm đó với các yếu tố chuyển động, yếu tố cố định và yếu tố không đổi.

*Dưới đây là một số bài toán chứng minh đường thẳng đi qua điểm cố định.*

## Bài toán 1

Cho tam giác $$ABC$$, $$M$$ là một điểm nằm trong tam giác. Lần lượt vẽ các hình bình hành $$BMCD$$, $$AMDE$$. Chứng minh rằng khi $$M$$ di động thì đường thẳng $$ME$$ luôn đi qua một điểm cố định.

*Phân tích.* Trước hết thử hai vị trí của $$M$$ là trọng tâm và trực tâm của tam giác $$ABC$$. Từ đó ta dự đoán $$ME$$ luôn đi qua trọng tâm $$G$$ của tam giác $$ABC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/204-205/figures/38-chung-minh-duong-thang-di-qua-diem-co-dinh-fig1.svg" alt="Hình vẽ Bài toán 1">
  <figcaption>Hình vẽ minh họa Bài toán 1 với trọng tâm \(G\) của tam giác \(ABC\).</figcaption>
</figure>

**Lời giải.** Gọi $$N$$ là trung điểm của $$BC$$ khi đó $$N$$ cố định. Vì $$BMCD$$ là hình bình hành nên $$N$$ cũng là trung điểm của $$MD$$. Do đó $$AN$$ là đường trung tuyến của tam giác $$AMD$$.

Vì $$AMDE$$ là hình bình hành nên $$ME$$ cắt $$AD$$ tại trung điểm $$P$$ của mỗi đường nên $$MP$$ là đường trung tuyến của tam giác $$AMD$$.

Tam giác $$AMD$$ có hai đường trung tuyến $$AN$$ và $$MP$$ cắt nhau tại $$G$$ nên $$G$$ là trọng tâm của tam giác $$AMD$$, suy ra $$AG = \frac{2}{3}AN$$.

Do $$A$$, $$N$$ cố định nên $$G$$ cố định.

Vậy $$ME$$ luôn đi qua điểm cố định là trọng tâm $$G$$ của tam giác $$ABC$$.

**Nhận xét.** Với bài toán trên ta cũng có thể chứng minh theo hướng lấy $$G$$ là trọng tâm của tam giác $$ABC$$ (khi đó $$G$$ cố định) rồi chứng minh $$M$$, $$G$$, $$E$$ thẳng hàng.

## Bài toán 2

Cho hai điểm cố định $$B$$ và $$C$$. Một điểm $$A$$ thay đổi trên một trong hai nửa mặt phẳng bờ $$BC$$ sao cho $$A$$, $$B$$, $$C$$ không thẳng hàng. Dựng hai tam giác vuông cân $$ADB$$ và $$ACE$$ với $$DA = DB$$; $$EA = EC$$ sao cho điểm $$D$$ và $$C$$ nằm khác phía đối với đường thẳng $$AB$$, $$E$$ và $$B$$ nằm khác phía đối với đường thẳng $$AC$$. Gọi $$M$$ là trung điểm của $$DE$$. Chứng minh rằng đường thẳng $$AM$$ luôn đi qua một điểm cố định.

*Phân tích.* Xét trường hợp đặc biệt đó là tam giác $$ABC$$ vuông cân tại $$A$$, khi đó $$A$$, $$D$$, $$E$$ thẳng hàng và $$M$$ trùng với $$A$$, tức là $$AM$$ đi qua điểm cố định là đỉnh của tam giác vuông cân với đáy $$BC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/204-205/figures/38-chung-minh-duong-thang-di-qua-diem-co-dinh-fig2.svg" alt="Hình vẽ Bài toán 2">
  <figcaption>Hình vẽ minh họa Bài toán 2 với hình bình hành \(ADNE\).</figcaption>
</figure>

**Lời giải.** Dựng hình bình hành $$ADNE$$ và gọi $$H$$ là giao điểm của $$DN$$ với $$CE$$.

Theo tính chất hình bình hành ta có $$A$$, $$M$$, $$N$$ thẳng hàng.

Xét $$\Delta BDN$$ và $$\Delta NEC$$ có $$BD = NE \ (= AD)$$,

$$\widehat{BDN} = 90^\circ - \widehat{ADN} = 90^\circ - \widehat{AEN} = \widehat{NEC},$$

$$DN = EC \ (= AE)$$ nên $$\Delta BDN = \Delta NEC$$ (c.g.c).

Suy ra $$NB = NC$$ (1); $$\widehat{DNB} = \widehat{ECN}$$.

Lại có $$DH \parallel AE$$ và $$\widehat{AEC} = 90^\circ \Rightarrow \widehat{NHC} = 90^\circ$$.

Do đó $$\widehat{DNB} + \widehat{HNC} = \widehat{HCN} + \widehat{HNC} = 90^\circ \Rightarrow \widehat{BNC} = 90^\circ$$ (2).

Từ (1) và (2) ta được tam giác $$BNC$$ vuông cân tại $$N$$ do đó $$N$$ cố định.

Vậy $$AM$$ luôn đi qua điểm $$N$$ cố định.

## Bài toán 3

Cho đường tròn $$(O; R)$$ và dây $$AB$$ cố định. $$C$$ là một điểm chuyển động trên cung lớn $$AB$$. Gọi $$M$$ là trung điểm của $$AC$$. Chứng minh rằng đường thẳng kẻ qua $$M$$ và vuông góc với $$BC$$ luôn đi qua một điểm cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/204-205/figures/38-chung-minh-duong-thang-di-qua-diem-co-dinh-fig3.svg" alt="Hình vẽ Bài toán 3">
  <figcaption>Hình vẽ minh họa Bài toán 3 với đường kính \(BD\).</figcaption>
</figure>

**Lời giải.** Vẽ đường kính $$BD$$, do $$B$$ cố định nên $$D$$ cố định.

Giả sử đường thẳng kẻ qua $$M$$ và vuông góc với $$BC$$ cắt $$AD$$ tại $$I$$. Ta có $$\widehat{BCD} = 90^\circ$$ (góc nội tiếp chắn nửa đường tròn đường kính $$BD$$).

Do đó $$MI \parallel CD$$.

Xét $$\Delta ACD$$ có $$MA = MC$$, $$MI \parallel CD$$.

Suy ra $$I$$ là trung điểm của $$AD$$ cố định hay đường thẳng kẻ qua $$M$$ và vuông góc với $$BC$$ đi qua $$I$$ cố định.

## Bài toán 4

Cho tam giác $$ABC$$ và hai điểm $$M$$, $$N$$ thứ tự chuyển động trên hai tia $$BA$$, $$CA$$ sao cho $$BM = CN$$. Chứng minh rằng đường trung trực của $$MN$$ luôn đi qua một điểm cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/204-205/figures/38-chung-minh-duong-thang-di-qua-diem-co-dinh-fig4.svg" alt="Hình vẽ Bài toán 4">
  <figcaption>Hình vẽ minh họa Bài toán 4 với điểm cố định \(I\) trên đường tròn ngoại tiếp tam giác \(ABC\).</figcaption>
</figure>

*Phân tích.* Khi $$M \equiv B$$ thì $$N \equiv C$$. Do đó đường trung trực của $$MN$$ là trung trực của $$BC$$. Vậy điểm cố định nằm trên đường trung trực của $$BC$$.

Giả sử $$AB < AC$$, khi $$M$$ trùng với $$A$$ thì $$N$$ trùng với $$K$$ ($$K \in AC$$, $$CK = AB$$). Trung trực của $$AK$$ cắt trung trực của $$BC$$ tại $$I$$, chứng tỏ rằng $$I$$ nằm trên đường tròn ngoại tiếp tam giác $$ABC$$.

**Lời giải.** Gọi $$I$$ là giao điểm của các đường trung trực của $$BC$$ và $$MN$$.

Xét $$\Delta IMB$$ và $$\Delta INC$$ có $$BM = CN$$ (gt), $$IM = IN$$, $$IB = IC$$ (vì $$I$$ thuộc trung trực của $$MN$$ và $$BC$$).

Do đó $$\Delta IMB = \Delta INC$$ (c.c.c). Suy ra $$\widehat{MBI} = \widehat{NCI}$$.

Xét tứ giác $$ABCI$$ có $$\widehat{MBI} = \widehat{NCI}$$ nên tứ giác $$ABCI$$ nội tiếp hay $$I$$ thuộc đường tròn ngoại tiếp tam giác $$ABC$$.

Mà đường trung trực của $$BC$$ cố định nên $$I$$ cố định.

Vậy trung trực của $$MN$$ đi qua $$I$$ cố định.

**Nhận xét.** Ta cũng có thể giải bài toán theo cách: Lấy $$I$$ là giao điểm của đường trung trực cạnh $$BC$$ với đường tròn ngoại tiếp tam giác $$ABC$$, rồi chứng minh $$I$$ thuộc đường trung trực của $$MN$$ theo hướng chứng minh $$MI = NI$$.

## Bài toán 5

Cho đường tròn tâm $$O$$, dây $$AB$$. Điểm $$M$$ di chuyển trên cung lớn $$AB$$. Các đường cao $$AE$$, $$BF$$ của tam giác $$ABM$$ cắt nhau ở $$H$$. Đường tròn tâm $$H$$ bán kính $$HM$$ cắt $$MA$$, $$MB$$ theo thứ tự ở $$C$$, $$D$$.

a) Chứng minh rằng đường thẳng kẻ từ $$M$$ vuông góc với $$CD$$ luôn đi qua một điểm cố định.

b) Chứng minh rằng đường thẳng kẻ từ $$H$$ và vuông góc với $$CD$$ cũng đi qua một điểm cố định.

*Phân tích.*

a) Ta thấy ngay đường thẳng kẻ qua $$M$$ và vuông góc với $$CD$$ đi qua điểm $$O$$.

b) Xét hai vị trí đặc biệt của $$M$$, đó là $$M$$ ở vị trí sao cho $$MA$$, $$MB$$ lần lượt là đường kính thì ta xác định được vị trí của điểm $$K$$. Khi đó ta thấy tứ giác $$MHOK$$ là hình bình hành đồng thời $$MH$$ có độ dài không đổi suy ra $$K$$ cố định.

<figure class="ttt-figure">
  <img src="/public/ttt/204-205/figures/38-chung-minh-duong-thang-di-qua-diem-co-dinh-fig5.svg" alt="Hình vẽ Bài toán 5">
  <figcaption>Hình vẽ minh họa Bài toán 5 với tiếp tuyến \(Mx\) và hình bình hành \(MHKO\).</figcaption>
</figure>

**Lời giải.**

a) Kẻ tiếp tuyến $$Mx$$ với đường tròn $$(O)$$ thì $$\widehat{xMO} = 90^\circ$$.

Ta có $$\widehat{xMB} = \widehat{MAB}$$ (cùng chắn cung $$MB$$ của đường tròn tâm $$O$$).

Lại có $$\widehat{AEB} = \widehat{AFB} = 90^\circ$$ nên tứ giác $$ABEF$$ nội tiếp đường tròn đường kính $$AB$$.

Suy ra $$\widehat{MEF} = \widehat{MAB}$$. Do đó $$\widehat{MEF} = \widehat{xMB}$$.

Mà hai góc này ở vị trí so le trong nên $$Mx \parallel EF$$.

Lại có $$\widehat{xMO} = 90^\circ$$. Suy ra $$OM \perp EF$$ (1).

Ta có $$H$$ là tâm đường tròn ngoại tiếp tam giác $$MCD$$. $$HE \perp MD$$ nên $$E$$ là trung điểm $$MD$$. Tương tự $$F$$ là trung điểm $$MC$$.

Suy ra $$EF$$ là đường trung bình tam giác $$MCD$$ hay $$EF \parallel CD$$ (2).

Từ (1) và (2) suy ra $$OM \perp CD$$.

Do đó đường thẳng đi qua $$M$$ và vuông góc với $$CD$$ đi qua điểm cố định $$O$$.

b) Gọi $$K$$ là điểm đối xứng với $$O$$ qua $$AB$$, ta có $$OK \perp AB$$ tại trung điểm $$I$$ của $$AB$$. Mà $$MH \perp AB$$ suy ra $$MH \parallel OK$$.

Gọi $$N$$ là hình chiếu vuông góc của $$O$$ trên $$MB$$ thì $$BN = MN$$.

Vì $$OI \parallel MH$$ (cùng vuông góc với $$AB$$), $$IN \parallel AB$$ nên $$\widehat{OIN} = \widehat{HMA}$$ (góc có cạnh tương ứng song song), tương tự $$\widehat{ONI} = \widehat{HAM}$$.

Từ đó suy ra $$\Delta OIN \sim \Delta HMA$$ (g.g).

Do đó

$$\frac{OI}{HM} = \frac{IN}{AM} = \frac{1}{2} \Rightarrow MH = 2OI = OK.$$

Vậy tứ giác $$MHKO$$ là hình bình hành. Suy ra $$HK \parallel OM$$, mà $$OM \perp CD$$, nên $$HK \perp CD$$.

Do $$O$$, $$AB$$ cho trước, nên $$K$$ là điểm cố định.

Vậy đường thẳng kẻ từ $$H$$ vuông góc $$CD$$ đi qua điểm $$K$$ cố định.

**Nhận xét.** Với phần b ta cũng có thể chứng minh theo cách: Gọi $$K$$ là giao điểm của đường thẳng kẻ qua $$H$$ vuông góc với $$CD$$ và đường thẳng kẻ qua $$O$$ vuông góc với $$BC$$, rồi chứng minh $$K$$ cố định.

## Bài toán 6

Cho góc vuông $$xOy$$, điểm $$A$$ cố định trên $$Ox$$, điểm $$B$$ di chuyển trên $$Oy$$. Đường tròn tâm $$I$$ nội tiếp tam giác $$ABO$$ tiếp xúc với $$AB$$, $$BO$$ theo thứ tự ở $$M$$, $$N$$. Chứng minh rằng đường thẳng $$MN$$ luôn đi qua một điểm cố định.

*Phân tích.* Vì $$\Delta BMN$$ cân do đó khi $$B \equiv O$$ thì $$\widehat{MNB} = 45^\circ$$ nên điểm cố định phải nằm trên phân giác của góc $$xOy$$.

Khi $$B$$ cách $$O$$ rất xa thì bán kính đường tròn $$(I)$$ gần bằng $$\frac{OA}{2}$$ khi đó $$MN$$ là đường thẳng song song với $$Ox$$ và cách $$Ox$$ một khoảng bằng $$\frac{OA}{2}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/204-205/figures/38-chung-minh-duong-thang-di-qua-diem-co-dinh-fig6.svg" alt="Hình vẽ Bài toán 6">
  <figcaption>Hình vẽ minh họa Bài toán 6 với phân giác \(Om\) của góc \(xOy\).</figcaption>
</figure>

**Lời giải.** Giả sử phân giác $$Om$$ của góc $$xOy$$ cắt $$MN$$ tại $$F$$.

Vì $$\Delta BMN$$ cân do đó $$\widehat{ONM} = 90^\circ + \frac{\widehat{B}}{2}$$.

Lại có $$\widehat{AIO} = 90^\circ + \frac{\widehat{B}}{2}$$.

Suy ra $$\widehat{ONM} = \widehat{AIO}$$.

Từ đó ta có $$\Delta AIO \sim \Delta FNO$$ (g.g)

$$\Rightarrow \frac{OF}{OA} = \frac{ON}{OI} = \cos \widehat{ION} = \cos 45^\circ = \frac{1}{\sqrt{2}}$$

$$\Rightarrow OF = \frac{OA}{\sqrt{2}} \text{ không đổi.}$$

## Bài toán 7

Cho hình vuông $$ABCD$$ có tâm $$O$$. Vẽ đường thẳng $$(d)$$ quay quanh $$O$$ cắt $$AD$$, $$BC$$ theo thứ tự tại $$E$$, $$F$$. Từ $$E$$, $$F$$ lần lượt vẽ các đường thẳng song song với $$BD$$, $$CA$$ chúng cắt nhau tại $$I$$. Qua $$I$$ vẽ đường thẳng $$(m)$$ vuông góc với $$EF$$. Chứng minh đường thẳng $$(m)$$ luôn đi qua một điểm cố định khi $$(d)$$ quay quanh $$O$$.

*Phân tích.* Khi $$E \equiv A$$ thì $$HI$$ qua $$A$$ và vuông góc với $$AC$$.

Khi $$E \equiv D$$ thì $$HI$$ qua $$B$$ và vuông góc với $$BD$$.

Do tính chất đối xứng của hình vẽ nên điểm cố định nằm trên đường trung trực của $$AB$$. Dự đoán điểm cố định $$K$$ nằm trên đường tròn đường kính $$AB$$.

<figure class="ttt-figure">
  <img src="/public/ttt/204-205/figures/38-chung-minh-duong-thang-di-qua-diem-co-dinh-fig7.svg" alt="Hình vẽ Bài toán 7">
  <figcaption>Hình vẽ minh họa Bài toán 7 với đường tròn đường kính \(AB\).</figcaption>
</figure>

**Lời giải.** Dễ thấy $$I$$ thuộc $$AB$$. Gọi $$H$$ là giao điểm của đường thẳng $$(m)$$ và $$EF$$.

Ta có $$\widehat{IHE} + \widehat{IAE} = 180^\circ$$ nên tứ giác $$IHEA$$ nội tiếp.

Suy ra $$\widehat{IHA} = \widehat{IEA} = \widehat{BDA} = 45^\circ$$.

Tương tự $$\widehat{IHF} + \widehat{IBF} = 180^\circ$$ nên tứ giác $$IHFB$$ nội tiếp.

Suy ra $$\widehat{IHB} = \widehat{IFB} = \widehat{ACB} = 45^\circ$$.

Vẽ đường tròn đường kính $$AB$$, ta có $$\widehat{BHA} = \widehat{IHA} + \widehat{IHB} = 90^\circ$$ nên $$H$$ thuộc đường tròn đường kính $$AB$$.

Gọi $$K$$ là giao điểm của $$HI$$ với đường tròn đường kính $$AB$$ ta có:

$$\text{sđ }\overset{\frown}{KA} = 2\widehat{KHA} = 2\widehat{IHA} = 90^\circ.$$

Do $$K$$ thuộc đường tròn đường kính $$AB$$ và số đo cung $$KA$$ bằng $$90^\circ$$ nên $$K$$ cố định hay đường thẳng $$(m)$$ đi qua $$K$$ cố định.

## Bài toán 8

Cho đường thẳng $$(d)$$ nằm ngoài đường tròn $$(O)$$. $$I$$ là điểm di động trên $$(d)$$. Đường tròn đường kính $$OI$$ cắt $$(O)$$ tại $$M$$, $$N$$. Chứng minh đường thẳng $$MN$$ luôn đi qua một điểm cố định.

*Phân tích.* Do $$M$$, $$N$$ đối xứng với nhau qua $$OI$$ nên điểm cố định nằm trên đường thẳng qua $$O$$ và vuông góc với $$(d)$$.

<figure class="ttt-figure">
  <img src="/public/ttt/204-205/figures/38-chung-minh-duong-thang-di-qua-diem-co-dinh-fig8.svg" alt="Hình vẽ Bài toán 8">
  <figcaption>Hình vẽ minh họa Bài toán 8 với đường tròn đường kính \(OI\).</figcaption>
</figure>

**Lời giải.** Kẻ $$OH$$ vuông góc với $$(d)$$ tại $$H$$, $$OH$$ cắt $$MN$$ tại $$P$$. Gọi $$Q$$ là giao điểm của $$MN$$ và $$OI$$.

Xét $$\Delta OQP$$ và $$\Delta OHI$$ có góc $$O$$ chung, $$\widehat{OQP} = \widehat{OHI} = 90^\circ$$.

Suy ra $$\Delta OQP \sim \Delta OHI$$ (g.g).

Do đó

$$\frac{OP}{OI} = \frac{OQ}{OH} \Rightarrow OP \cdot OH = OQ \cdot OI.$$

Lại có tam giác $$OMI$$ vuông tại $$M$$ và có đường cao $$MQ$$ nên $$OM^2 = OQ \cdot OI$$.

Từ đó ta có

$$OP \cdot OH = OM^2 \Rightarrow OP = \frac{OM^2}{OH}$$

(không đổi do $$O$$, $$H$$ cố định và $$OM$$ là bán kính của $$(O)$$ không đổi).

Vậy $$P$$ cố định, do đó $$MN$$ đi qua $$P$$ cố định.

## Bài tập tự luyện

**Bài 1.** Cho góc vuông $$xOy$$. $$A$$, $$B$$ theo thứ tự chuyển động trên $$Ox$$, $$Oy$$ sao cho $$OA + OB = a$$ ($$a$$ là độ dài cho trước). Gọi $$G$$ là trọng tâm của tam giác $$OAB$$. Chứng minh rằng đường thẳng qua $$G$$ và vuông góc với $$AB$$ luôn đi qua một điểm cố định.

**Bài 2.** Cho đường tròn tâm $$(O)$$. Từ điểm $$A$$ cố định ở ngoài $$(O)$$ kẻ tiếp tuyến $$AB$$, $$AC$$ tới $$(O)$$ ($$B$$, $$C$$ là tiếp điểm). Lấy điểm $$M$$ trên cung nhỏ $$BC$$. Gọi $$D$$, $$E$$, $$F$$ theo thứ tự là hình chiếu vuông góc của $$M$$ trên $$BC$$, $$AC$$, $$AB$$. $$MB$$ cắt $$DF$$ tại $$P$$, $$MC$$ cắt $$DE$$ tại $$Q$$. Chứng minh rằng khi $$M$$ di chuyển trên cung nhỏ $$BC$$ thì đường thẳng nối giao điểm của hai đường tròn ngoại tiếp các tam giác $$MPF$$ và $$MQE$$ luôn đi qua một điểm cố định.

**Bài 3.** Cho đoạn thẳng $$AB$$ và một điểm $$M$$ bất kì trên đoạn thẳng ấy. Từ $$M$$ vẽ tia $$Mx$$ vuông góc với $$AB$$. Trên tia $$Mx$$ lấy hai điểm $$C$$, $$D$$ sao cho $$MC = MA$$, $$MD = MB$$. Đường tròn $$(O_1)$$ qua ba điểm $$A$$, $$M$$, $$C$$ và đường tròn $$(O_2)$$ qua ba điểm $$B$$, $$M$$, $$D$$ cắt nhau tại điểm thứ hai $$N$$. Chứng minh rằng đường thẳng $$MN$$ luôn đi qua một điểm cố định khi $$M$$ di động trên $$AB$$.
