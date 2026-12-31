---
layout: ttt_article
title: "Định lí bốn điểm và ứng dụng"
slug: "dinh-li-bon-diem-va-ung-dung"
issue: "269-270"
month: 9
year: 2025
section: "Dành cho các nhà toán học nhỏ"
author: "Hoàng Việt Dũng (Trường THCS Đặng Thai Mai, Nghệ An); Phan Thị Vân (Trường THCS Bạch Liêu, Nghệ An)"
pages: "2-7"
order: 2
lang: vi
permalink: /ttt/269-270/02-dinh-li-bon-diem-va-ung-dung/
---

*HOÀNG VIỆT DŨNG (Trường THCS Đặng Thai Mai, Nghệ An)*
*PHAN THỊ VÂN (Trường THCS Bạch Liêu, Nghệ An)*

**Định lí bốn điểm:** Cho bốn điểm $$A, B, C, D$$. Khi đó

$$AC \perp BD \Leftrightarrow AB^2 - AD^2 = CB^2 - CD^2.$$

**Chứng minh.**

*Phần thuận:*

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/dinh-li-bon-diem-fig1.svg" alt="Hình chứng minh phần thuận Định lí bốn điểm">
  <figcaption>Hình chứng minh phần thuận: \(AC \perp BD\) tại \(O\).</figcaption>
</figure>

Nếu $$AC \perp BD$$ tại $$O$$ thì

$$AB^2 - AD^2 = (OA^2 + OB^2) - (OA^2 + OD^2) = OB^2 - OD^2 = (OB^2 + OC^2) - (OD^2 + OC^2) = CB^2 - CD^2.$$

*Phần đảo:* Gọi $$H, K$$ lần lượt là hình chiếu vuông góc của $$A, C$$ lên $$BD$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/dinh-li-bon-diem-fig2.svg" alt="Hình chứng minh phần đảo Định lí bốn điểm">
  <figcaption>Hình chứng minh phần đảo: \(H, K\) là hình chiếu của \(A, C\) lên \(BD\).</figcaption>
</figure>

Ta có:

$$AB^2 - AD^2 = BH^2 - DH^2 = BD(BH - DH) = BD(BD - 2DH),$$

$$CB^2 - CD^2 = BK^2 - DK^2 = BD(BK - DK) = BD(BD - 2DK).$$

Do $$AB^2 - AD^2 = CB^2 - CD^2$$ nên ta suy ra $$DH = DK$$, dẫn đến $$H \equiv K$$ nên $$AC \perp BD$$.

Định lí bốn điểm tỏ ra rất hiệu quả khi chứng minh hai đường thẳng vuông góc và các dạng toán liên quan. Sau đây là một số bài toán áp dụng.

## Bài toán 1

**Đề bài.** Cho tam giác $$ABC$$ có $$M$$ là trung điểm của $$BC$$. Qua $$B, C$$ kẻ $$d$$ và $$d'$$ vuông góc với $$BC$$. Qua $$M$$ kẻ đường thẳng vuông góc với $$AB, AC$$ cắt $$d, d'$$ lần lượt tại $$D$$ và $$E$$. Chứng minh $$AM$$ vuông góc với $$DE$$.

**Hướng dẫn.**

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/dinh-li-bon-diem-fig3.svg" alt="Hình vẽ Bài toán 1">
  <figcaption>Hình minh họa Bài toán 1.</figcaption>
</figure>

Do $$AB \perp MD$$ và $$AC \perp ME$$ nên ta có:

$$DA^2 - DB^2 = MA^2 - MB^2 = MA^2 - MC^2 = EA^2 - EC^2$$

$$\Rightarrow AD^2 - AE^2 = DB^2 - EC^2 = (MD^2 - MB^2) - (ME^2 - MC^2) = MD^2 - ME^2.$$

Theo định lí bốn điểm suy ra $$AM \perp DE$$.

**Nhận xét.** Bài toán trên áp dụng cả hai chiều của định lí bốn điểm. Khi biến đổi ta cần sử dụng các cạnh bằng nhau để làm trung gian.

## Bài toán 2

**Đề bài.** Cho hình chữ nhật $$ABCD$$ có $$AB > AD$$. Trên cạnh $$CD$$ lấy $$E$$ sao cho $$AE = AB$$. Đường thẳng vuông góc với $$AE$$ tại $$E$$ cắt đường thẳng $$AD$$ tại $$F$$. Chứng minh $$AC$$ vuông góc với $$BF$$.

**Hướng dẫn.**

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/dinh-li-bon-diem-fig4.svg" alt="Hình vẽ Bài toán 2">
  <figcaption>Hình minh họa Bài toán 2.</figcaption>
</figure>

**Cách 1.** Ta có:

$$FC^2 - FE^2 = AC^2 - AE^2 = AC^2 - AB^2 = BC^2$$

$$\Rightarrow FC^2 - BC^2 = FE^2 = FA^2 - AE^2 = FA^2 - AB^2 \Rightarrow AC \perp BF.$$

**Cách 2.** Ta có $$AB^2 = AE^2 = AD \cdot AF$$ dẫn đến các tam giác $$AFB$$ và $$ABD$$ đồng dạng, suy ra $$\widehat{AFB} = \widehat{ABD} = \widehat{BAC} \Rightarrow AC \perp BF$$.

**Nhận xét.** Cách 1 sử dụng định lí bốn điểm nên hướng đi mang tính nhất quán. Cách 2 cần linh hoạt trong việc chọn cặp tam giác đồng dạng.

## Bài toán 3

**Đề bài.** Cho tam giác $$ABC$$ cân tại $$A$$. Điểm $$O$$ thỏa mãn $$\widehat{ABO} = \widehat{ACO} = 90^\circ$$, điểm $$K$$ đối xứng với $$C$$ qua $$O$$. Qua $$K$$ kẻ đường thẳng vuông góc với $$KC$$, cắt $$BC$$ tại $$I$$. Chứng minh $$AK \perp OI$$.

**Hướng dẫn.**

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/dinh-li-bon-diem-fig5.svg" alt="Hình vẽ Bài toán 3">
  <figcaption>Hình minh họa Bài toán 3.</figcaption>
</figure>

**Cách 1.**

$$AI^2 - AC^2 = OI^2 - OC^2 = OI^2 - OK^2 = IK^2 \Rightarrow AI^2 - IK^2 = AC^2.$$

Ta lại có $$OA^2 - OK^2 = OA^2 - OC^2 = AC^2$$.

Do đó $$AI^2 - IK^2 = OA^2 - OK^2 \Rightarrow AK \perp OI$$.

**Cách 2.** Kẻ $$KH$$ vuông góc với $$OI$$ tại $$H$$, ta có $$OH \cdot OI = OK^2 = OB^2 = OM \cdot OA$$, suy ra tứ giác $$AMHI$$ nội tiếp nên $$AH \perp OI$$. Từ đó suy ra $$AK \perp OI$$.

## Bài toán 4

**Đề bài.** Cho tam giác $$ABC$$ có $$AB < AC$$, $$I$$ là giao điểm ba đường phân giác trong. Gọi $$D, E, F$$ lần lượt là hình chiếu vuông góc của $$I$$ trên $$BC, AC, AB$$; $$EF$$ cắt $$BC$$ ở $$M$$. Chứng minh $$IM$$ vuông góc với $$AD$$.

**Hướng dẫn.**

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/dinh-li-bon-diem-fig6.svg" alt="Hình vẽ Bài toán 4">
  <figcaption>Hình minh họa Bài toán 4.</figcaption>
</figure>

$$AM^2 - AE^2 = IM^2 - IE^2 = IM^2 - ID^2 = MD^2$$

$$\Rightarrow AM^2 - MD^2 = AE^2 = IA^2 - ID^2 \Rightarrow IM \perp AD.$$

## Bài toán 5 (1995-USSR)

**Đề bài.** Cho tứ giác lồi $$ABCD$$ thỏa mãn $$AB = AD$$ và $$\widehat{ABC} = \widehat{ADC} = 90^\circ$$. Điểm $$F, E$$ lần lượt nằm trên các đường thẳng $$BC$$ và $$CD$$ sao cho $$DF$$ vuông góc với $$AE$$. Chứng minh $$AF$$ vuông góc với $$BE$$.

**Hướng dẫn.**

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/dinh-li-bon-diem-fig7.svg" alt="Hình vẽ Bài toán 5">
  <figcaption>Hình minh họa Bài toán 5.</figcaption>
</figure>

Từ $$AE \perp DF$$, ta có $$AD^2 - AF^2 = ED^2 - EF^2 \Rightarrow EF^2 = ED^2 + AF^2 - AD^2$$.

Do đó:

$$FB^2 - FE^2 = FA^2 - AB^2 - FE^2 = FA^2 - AB^2 - (ED^2 + AF^2 - AD^2)$$

$$= -AB^2 - DE^2 + AD^2 = -DE^2 = AD^2 - AE^2 = AB^2 - AE^2,$$

suy ra $$AF \perp BE$$.

## Bài toán 6

**Đề bài.** Cho tam giác $$ABC$$ cân tại $$A$$. Điểm $$P$$ nằm trên tia đối của tia $$CB$$, các điểm $$X, Y$$ lần lượt nằm trên tia $$BA$$ và $$AC$$ sao cho $$PX \parallel AC$$ và $$PY \parallel AB$$. Đường thẳng đi qua $$A$$ và vuông góc với $$BC$$ cắt đường thẳng đi qua $$C$$ vuông góc với $$AC$$ ở $$T$$. Chứng minh $$XY$$ vuông góc với $$PT$$.

**Hướng dẫn.**

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/dinh-li-bon-diem-fig8.svg" alt="Hình vẽ Bài toán 6">
  <figcaption>Hình minh họa Bài toán 6.</figcaption>
</figure>

Dễ thấy $$AX = PY = CY$$, $$BT = CT$$, $$AB \perp BT$$ nên ta có:

$$TX^2 + AX^2 = TB^2 + BX^2 + AX^2 = TC^2 + AY^2 + CY^2 = TY^2 + AY^2$$

$$\Rightarrow TX^2 - TY^2 = AY^2 - AX^2 = PX^2 - PY^2 \Rightarrow XY \perp PT.$$

## Bài toán 7

**Đề bài.** Cho tam giác $$ABC$$ vuông tại $$A$$, phân giác $$BE, CF$$ cắt nhau ở $$I$$. Gọi $$D$$ là hình chiếu vuông góc của $$I$$ trên $$BC$$. Chứng minh $$AD$$ vuông góc với $$EF$$.

**Hướng dẫn.** Gọi $$M, N$$ lần lượt là hình chiếu vuông góc của $$F, E$$ trên $$BC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/dinh-li-bon-diem-fig9.svg" alt="Hình vẽ Bài toán 7">
  <figcaption>Hình minh họa Bài toán 7.</figcaption>
</figure>

Do $$BE$$ là đường phân giác của tam giác $$ABC$$ nên $$AE = NE$$ và $$AB = NB$$, suy ra $$\triangle ABI = \triangle NBI$$ (c.g.c), suy ra $$AI = NI$$.

Tương tự ta cũng có $$AF = MF$$, $$AI = MI$$. Do đó $$NI = MI$$.

Kết hợp với $$ID \perp MN$$, suy ra $$DM = DN$$.

Khi đó:

$$AE^2 - AF^2 = NE^2 - MF^2 = (DE^2 - DN^2) - (DF^2 - DM^2) = DE^2 - DF^2 \Rightarrow AD \perp EF.$$

## Bài toán 8

**Đề bài.** Từ điểm $$M$$ nằm ngoài đường tròn $$(O)$$, vẽ các tiếp tuyến $$MA, MB$$ với đường tròn $$(O)$$ ($$A, B$$ là các tiếp điểm). Điểm $$T$$ thuộc cung nhỏ $$AB$$. Tiếp tuyến với $$(O)$$ tại $$T$$ cắt $$MA$$ tại $$C$$, $$AT$$ cắt $$MB$$ tại $$D$$. Chứng minh $$OD$$ vuông góc với $$BC$$.

**Hướng dẫn.**

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/dinh-li-bon-diem-fig10.svg" alt="Hình vẽ Bài toán 8">
  <figcaption>Hình minh họa Bài toán 8.</figcaption>
</figure>

Dễ thấy $$AD \perp OC$$ nên ta có:

$$OB^2 - CA^2 = OA^2 - CA^2 = OD^2 - CD^2.$$

Do đó:

$$OB^2 - OC^2 = AC^2 + OD^2 - CD^2 - OC^2 = OD^2 - CD^2 - OA^2 = OD^2 - OB^2 - CD^2 = DB^2 - DC^2 \Rightarrow OD \perp BC.$$

## Bài toán 9

**Đề bài.** Từ điểm $$M$$ nằm ngoài đường tròn $$(O)$$, vẽ các tiếp tuyến $$MA, MB$$ với đường tròn $$(O)$$ ($$A, B$$ là các tiếp điểm). Lấy $$C, D$$ nằm trên các đoạn thẳng $$MA, MB$$ sao cho $$CD$$ tiếp xúc với đường tròn $$(O)$$ tại $$N$$, $$BN$$ cắt $$AM$$ tại $$E$$. Chứng minh $$OE$$ vuông góc với $$AD$$.

**Hướng dẫn.**

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/dinh-li-bon-diem-fig11.svg" alt="Hình vẽ Bài toán 9">
  <figcaption>Hình minh họa Bài toán 9.</figcaption>
</figure>

$$OA^2 = OB^2 \Leftrightarrow OE^2 - EA^2 = OD^2 - DB^2 \Leftrightarrow OE^2 + DB^2 = EA^2 + OD^2$$

$$\Leftrightarrow DE^2 + OB^2 = EA^2 + OD^2 \Leftrightarrow DE^2 + OA^2 = EA^2 + OD^2 \Rightarrow OE \perp AD.$$

## Bài toán 10

**Đề bài.** Từ điểm $$A$$ nằm ngoài đường tròn $$(O)$$, vẽ các tiếp tuyến $$AM, AN$$ với đường tròn $$(O)$$ ($$M, N$$ là các tiếp điểm). Kẻ đường kính $$MI$$ của $$(O)$$. Tiếp tuyến với đường tròn $$(O)$$ tại $$I$$ cắt $$MN$$ ở $$K$$. Chứng minh $$AI$$ vuông góc với $$OK$$.

**Hướng dẫn.**

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/dinh-li-bon-diem-fig12.svg" alt="Hình vẽ Bài toán 10">
  <figcaption>Hình minh họa Bài toán 10.</figcaption>
</figure>

$$OA^2 - OI^2 = OA^2 - OM^2 = AM^2,$$

$$AK^2 - KI^2 = OK^2 + MA^2 - MO^2 - KI^2 = MA^2.$$

Do đó $$OA^2 - OI^2 = KA^2 - KI^2 \Rightarrow AI \perp OK$$.

## Bài toán 11 (2017-Canada)

**Đề bài.** Cho hình bình hành $$ABCD$$. Các điểm $$P$$ và $$Q$$ nằm trong hình bình hành $$ABCD$$ sao cho các tam giác $$ABP$$ và $$BCQ$$ là các tam giác đều. Chứng minh rằng giao điểm của đường thẳng qua $$P$$ vuông góc với $$PD$$ và đường thẳng qua $$Q$$ vuông góc với $$DQ$$, nằm trên đường thẳng chứa đường cao kẻ từ đỉnh $$B$$ của tam giác $$ABC$$.

**Hướng dẫn.**

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/dinh-li-bon-diem-fig13.svg" alt="Hình vẽ Bài toán 11">
  <figcaption>Hình minh họa Bài toán 11.</figcaption>
</figure>

Dễ thấy $$AD = BQ = CQ$$, $$AP = BP = CD$$, $$\widehat{DAP} = \widehat{QBP} = \widehat{QCD}$$, suy ra $$\triangle DAP = \triangle QBP = \triangle QCD$$, dẫn đến $$DP = QP = QD$$.

Gọi giao điểm của đường thẳng qua $$P$$ vuông góc với $$PD$$ và đường thẳng qua $$Q$$ vuông góc với $$DQ$$ là $$R$$ thì ta có $$RP = RQ$$. (1)

Gọi $$P', A'$$ theo thứ tự là hình chiếu của $$A$$ trên $$PR, PD$$. Gọi $$Q', C'$$ theo thứ tự là hình chiếu của $$C$$ trên $$QR, QD$$.

Từ $$\triangle DAP = \triangle QCD$$, ta có $$AA' = CC'$$ hay $$PP' = QQ'$$. (2)

Từ $$PR \perp AP'$$ áp dụng định lí bốn điểm ta có

$$AP^2 - AR^2 = PP'^2 - RP'^2 = PR(PP' + RP') = PR(2PP' - PR). \quad (3)$$

Tương tự:

$$CQ^2 - CR^2 = QR(2QQ' - QR). \quad (4)$$

Từ (1), (2), (3), (4) ta có:

$$AP^2 - AR^2 = CQ^2 - CR^2 \Leftrightarrow AB^2 - AR^2 = BC^2 - CR^2 \Rightarrow BR \perp AC.$$

Từ đó ta có điều phải chứng minh.

## Bài toán 12 (1997-USA)

**Đề bài.** Cho tam giác $$ABC$$. Dựng các tam giác cân $$BCD$$, $$CAE$$ và $$ABF$$ nằm bên ngoài tam giác $$ABC$$ và $$BC, CA, AB$$ lần lượt là các cạnh đáy. Chứng minh rằng các đường thẳng qua $$A, B, C$$ và vuông góc với $$EF, FD, DE$$ theo thứ tự đó thì đồng quy.

**Hướng dẫn.** Gọi $$O$$ là giao điểm của đường thẳng qua $$A$$ vuông góc $$EF$$ với đường thẳng qua $$B$$ vuông góc $$FD$$. Ta cần chứng minh $$CO \perp DE$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/dinh-li-bon-diem-fig14.svg" alt="Hình vẽ Bài toán 12">
  <figcaption>Hình minh họa Bài toán 12.</figcaption>
</figure>

$$OE^2 - OD^2 = (OF^2 + AE^2 - AF^2) - (BD^2 + OF^2 - BF^2) = AE^2 - BD^2 + BF^2 - AF^2 = CE^2 - CD^2$$

$$\Rightarrow OC \perp DE.$$

## Bài toán 13

**Đề bài.** Cho hai đường tròn $$(O)$$ và $$(O')$$ ngoài nhau. $$MN, PQ$$ là các tiếp tuyến chung trong, $$BC$$ là tiếp tuyến chung ngoài. Chứng minh rằng trung điểm của các đoạn thẳng $$MN, PQ, BC$$ thẳng hàng.

**Hướng dẫn.** Gọi $$I, K, L$$ lần lượt là trung điểm của các đoạn thẳng $$BC, MN, PQ$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/dinh-li-bon-diem-fig15.svg" alt="Hình vẽ Bài toán 13">
  <figcaption>Hình minh họa Bài toán 13.</figcaption>
</figure>

Ta có:

$$OI^2 - O'I^2 = BI^2 + OB^2 - IC^2 - O'C^2 = OB^2 - O'C^2,$$

$$OK^2 - O'K^2 = OM^2 + KM^2 - O'N^2 - KN^2 = OM^2 - O'N^2.$$

Từ đó $$OI^2 - O'I^2 = OK^2 - O'K^2 \Rightarrow IK \perp OO'$$.

Chứng minh tương tự ta thu được $$IL \perp OO'$$.

Từ đó suy ra ba điểm $$I, L, K$$ thẳng hàng.

## Bài toán 14

**Đề bài.** Cho tam giác $$ABC$$ có các đường cao $$AD, BE, CF$$ cắt nhau tại $$H$$. Gọi $$M$$ là trung điểm của $$AH$$; $$P, Q$$ lần lượt là trung điểm của $$ME, MF$$. Tiếp tuyến tại $$B, C$$ của đường tròn tâm $$O$$ đường kính $$BC$$ cắt $$PQ$$ lần lượt tại $$K, L$$. Chứng minh rằng:

a) $$KB = KM$$.

b) $$\widehat{KML} = 2\widehat{BMC}$$.

**Hướng dẫn.**

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/dinh-li-bon-diem-fig16.svg" alt="Hình vẽ Bài toán 14">
  <figcaption>Hình minh họa Bài toán 14.</figcaption>
</figure>

a) Do $$ME = MF$$, $$OE = OF$$ nên $$OM$$ là trung trực của đoạn thẳng $$EF$$, suy ra $$OM \perp EF$$.

Do $$PQ$$ là đường trung bình của tam giác $$MEF$$ nên $$PQ \parallel EF$$.

Từ đó suy ra $$OM \perp PK$$, do đó ta có:

$$OK^2 - MK^2 = OP^2 - MP^2 = OP^2 - EP^2 = OE^2 = OB^2 = OK^2 - BK^2 \Rightarrow MK = BK.$$

b) Do $$MK = BK$$ nên $$\widehat{KMB} = \widehat{KBM} = \widehat{BMD}$$, suy ra $$MB$$ là phân giác của góc $$KMD$$.

Tương tự $$MC$$ cũng là phân giác của góc $$LMD$$.

Từ đó suy ra $$\widehat{KML} = 2\widehat{BMC}$$.
