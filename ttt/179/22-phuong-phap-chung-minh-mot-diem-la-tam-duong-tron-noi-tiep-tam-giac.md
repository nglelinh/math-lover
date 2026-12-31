---
layout: ttt_article
title: "Phương pháp chứng minh một điểm là tâm đường tròn nội tiếp tam giác"
slug: "phuong-phap-chung-minh-mot-diem-la-tam-duong-tron-noi-tiep-tam-giac"
issue: "179"
order: 220
pages: "22-24"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Lê Viết Ân"
lang: vi
permalink: /ttt/179/phuong-phap-chung-minh-mot-diem-la-tam-duong-tron-noi-tiep-tam-giac/
---

*LÊ VIẾT ÂN (Phú Thượng, Phú Vang, Thừa Thiên - Huế)*

## 1. Phương pháp chứng minh trực tiếp

*Để chứng minh một điểm là tâm đường tròn nội tiếp tam giác, ta chứng minh điểm đó là giao điểm của hai đường phân giác trong của tam giác.*

**Bài toán 1.** Cho tam giác $$ABC$$ với $$AB < AC$$, đường tròn nội tiếp tam giác có tâm $$I$$ và tiếp xúc với $$BC, CA$$ và $$AB$$ thứ tự tại $$D, E$$ và $$F$$. Tia $$AI$$ cắt các đường thẳng $$DE$$ và $$DF$$ thứ tự tại $$X$$ và $$Y$$. Gọi $$Z$$ là chân đường vuông góc hạ từ $$A$$ xuống $$BC$$. Chứng minh rằng $$D$$ là tâm đường tròn nội tiếp của tam giác $$XYZ$$. *(Problem 5 of Middle European Mathematical Olympiad 2014)*

*Lời giải.*

<figure class="ttt-figure">
  <img src="/public/ttt/179/figures/phuong-phap-chung-minh-mot-diem-la-tam-duong-tron-noi-tiep-tam-giac-fig1.svg" alt="Hình vẽ Bài toán 1 - MEMO 2014">
  <figcaption>Hình vẽ minh họa Bài toán 1 (MEMO 2014).</figcaption>
</figure>

Theo tính chất tiếp tuyến cắt nhau, ta có $$CD = CE$$, từ đó tam giác $$CDE$$ cân tại $$C$$. Suy ra

$$\widehat{CED} = 90^\circ - \frac{\widehat{DCE}}{2} = 90^\circ - \frac{\widehat{ACB}}{2} = \frac{\widehat{BAC} + \widehat{ABC}}{2}.$$

Do đó

$$\widehat{AXE} = \widehat{CEX} - \widehat{EAX} = \widehat{CED} - \frac{\widehat{BAC}}{2} = \frac{\widehat{ABC}}{2} = \widehat{IBD}$$

$$\Rightarrow \widehat{IBD} + \widehat{IXD} = \widehat{IBD} + (180^\circ - \widehat{AXE}) = 180^\circ.$$

Suy ra tứ giác $$BDXI$$ nội tiếp, từ đó $$\widehat{BXI} = \widehat{BDI} = 90^\circ$$.

Tương tự $$\widehat{CYI} = 90^\circ$$.

Do đó $$\widehat{AXB} = \widehat{AZB} \ (= 90^\circ)$$ nên tứ giác $$ABZX$$ nội tiếp khi $$Z$$ nằm giữa $$B$$ và $$D$$ (nếu khác xét tương tự).

Do đó $$\widehat{DZX} = \widehat{BAX} = \widehat{CAY} = \widehat{CZY} = \widehat{DZY}$$.

Suy ra $$ZD$$ là phân giác của $$\widehat{XZY}$$. (1)

Chứng minh tương tự ta được $$YD$$ là phân giác của $$\widehat{XYZ}$$. (2)

Từ (1) và (2) suy ra $$D$$ là tâm đường tròn nội tiếp tam giác $$XYZ$$.

**Bài toán 2.** Cho tam giác $$ABC$$. Các đường phân giác ngoài và phân giác trong tại đỉnh $$A$$ của tam giác thứ tự cắt $$BC$$ tại $$D$$ và $$E$$. Giả sử $$F$$ là một điểm thuộc đoạn thẳng $$BC$$. Đường tròn ngoại tiếp tam giác $$ADF$$ thứ tự cắt $$AB$$ và $$AC$$ tại $$I$$ và $$J$$ ($$J$$ thuộc $$AC$$). Gọi $$N$$ là trung điểm của $$IJ$$ và $$H$$ là hình chiếu của $$E$$ trên $$DN$$. Chứng minh rằng $$E$$ là tâm đường tròn nội tiếp của tam giác $$AHF$$. *(Problem 3 of European Mathematical Cup, Junior Category, 2014)*

*Lời giải.*

<figure class="ttt-figure">
  <img src="/public/ttt/179/figures/phuong-phap-chung-minh-mot-diem-la-tam-duong-tron-noi-tiep-tam-giac-fig2.svg" alt="Hình vẽ Bài toán 2 - EMC Junior 2014">
  <figcaption>Hình vẽ minh họa Bài toán 2 (EMC Junior 2014).</figcaption>
</figure>

Vì đường phân giác ngoài tại đỉnh $$A$$ của $$\triangle ABC$$ cắt $$BC$$ tại $$D$$ nên $$AB \ne AC$$. Không mất tính tổng quát, giả sử $$AB < AC$$.

Gọi $$(O)$$ là đường tròn ngoại tiếp $$\triangle ADF$$. Ta có $$\widehat{DAE} = 90^\circ$$.

Do đó

$$\widehat{JAD} = \widehat{CAD} = \widehat{DAE} + \widehat{EAC} = 90^\circ + \frac{\widehat{BAC}}{2}.$$

Từ đó

$$\widehat{DIJ} = 180^\circ - \widehat{JAD} = 180^\circ - \left(90^\circ + \frac{\widehat{BAC}}{2}\right) = 90^\circ - \frac{\widehat{BAC}}{2} = \widehat{DAE} - \widehat{BAE} = \widehat{DAB} = \widehat{DAI} = \widehat{DJI}.$$

Suy ra $$\triangle DIJ$$ cân tại $$D$$ nên $$DI = DJ$$. Mà $$N$$ là trung điểm của $$IJ$$ nên $$DN$$ là đường trung trực của $$IJ$$, suy ra $$O$$ thuộc $$DN$$.

Đường thẳng $$DN$$ cắt lại đường tròn $$(O)$$ tại $$X$$ thì $$DX$$ là đường kính của đường tròn $$(O)$$ nên $$\widehat{DAX} = 90^\circ = \widehat{DAE}$$.

Suy ra ba điểm $$A, E, X$$ thẳng hàng.

Từ đây suy ra $$\widehat{EFX} = \widehat{DFX} = 90^\circ = \widehat{EHX}$$ và $$\widehat{DAE} = \widehat{EHD} = 90^\circ$$ nên các tứ giác $$EFXH$$ và $$ADHE$$ nội tiếp.

Vì các tứ giác $$EFXH, ADXF$$ và $$ADHE$$ nội tiếp nên $$\widehat{AHE} = \widehat{ADE} = \widehat{AXF} = \widehat{EHF}$$, do đó $$HE$$ là tia phân giác của $$\widehat{AHF}$$. (1)

Mặt khác $$\widehat{EFH} = \widehat{EXH} = \widehat{AXD} = \widehat{AFD}$$ nên $$EF$$ là tia phân giác của $$\widehat{AFH}$$. (2)

Từ (1), (2) suy ra $$E$$ là tâm đường tròn nội tiếp của tam giác $$AHF$$.

## 2. Phương pháp chứng minh gián tiếp

- **Bổ đề 1.** Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$. Gọi $$P$$ là trung điểm của $$\widehat{BC}$$ không chứa điểm $$A$$. Điểm $$I$$ nằm trong đoạn $$AP$$ sao cho $$PI = PB$$. Khi đó $$I$$ là tâm đường tròn nội tiếp của tam giác $$ABC$$.
- **Bổ đề 2.** Nếu $$I$$ là tâm đường tròn nội tiếp tam giác $$ABC$$ thì $$\widehat{BIC} = 90^\circ + \frac{\widehat{BAC}}{2}$$.
- **Bổ đề 3.** Cho tam giác $$ABC$$. Điểm $$I$$ nằm trong tam giác $$ABC$$ sao cho $$\widehat{BIC} = 90^\circ + \frac{\widehat{BAC}}{2}$$ và $$AI$$ là tia phân giác của $$\widehat{BAC}$$. Khi đó $$I$$ là tâm đường tròn nội tiếp của tam giác $$ABC$$.

*Bạn đọc tự chứng minh các bổ đề trên.*

**Bài toán 3.** Giả sử $$BC$$ là một đường kính của đường tròn $$(O)$$. Gọi $$A$$ là một điểm trên $$(O)$$ sao cho $$\widehat{AOB} < 120^\circ$$. Gọi $$D$$ là trung điểm của cung $$AB$$ không chứa điểm $$C$$. Đường thẳng qua $$O$$ song song với $$DA$$ cắt $$AC$$ tại $$I$$. Đường trung trực của $$OA$$ cắt đường tròn $$(O)$$ tại $$E$$ và $$F$$. Chứng minh rằng $$I$$ là tâm đường tròn nội tiếp của tam giác $$CEF$$. *(Problem 2, IMO 2002)*

*Lời giải.*

<figure class="ttt-figure">
  <img src="/public/ttt/179/figures/phuong-phap-chung-minh-mot-diem-la-tam-duong-tron-noi-tiep-tam-giac-fig3.svg" alt="Hình vẽ Bài toán 3 - IMO 2002">
  <figcaption>Hình vẽ minh họa Bài toán 3 (IMO 2002).</figcaption>
</figure>

Không mất tính tổng quát, ta giả sử $$E$$ và $$C$$ nằm cùng phía đối với $$OA$$ thì khi đó điểm $$F$$ và $$C$$ nằm khác phía đối với $$OA$$.

Từ giả thiết $$\widehat{AOB} < 120^\circ$$, suy ra $$\widehat{AOC} > 60^\circ$$.

Mà $$EA = EO = OA = OF = FA$$ nên $$A$$ là trung điểm của $$\widehat{EF}$$ và $$OAE, OAF$$ là các tam giác đều.

Suy ra $$\widehat{AOE} = 60^\circ < \widehat{AOC}$$ và $$\widehat{AOF} = 60^\circ > \frac{1}{2}\widehat{AOB} = \widehat{AOD}$$ nên tia $$OE$$ nằm giữa hai tia $$OA$$ và $$OC$$, tia $$OD$$ nằm giữa hai tia $$OA$$ và $$OF$$.

Suy ra $$E$$ thuộc $$\widehat{AC}$$ không chứa điểm $$B$$, còn $$F$$ thuộc $$\widehat{AC}$$ chứa điểm $$B$$ nên tia $$CA$$ nằm giữa hai tia $$CE$$ và $$CF$$.

Ta có $$DO$$ là trung trực của $$AB$$ nên $$DO \perp AB$$, và do $$BC$$ là đường kính của $$(O)$$ nên $$AC \perp AB$$.

Từ đó $$DO \parallel AI$$. Chú ý rằng $$AD \parallel OI$$ nên $$\widehat{OIA} = \widehat{ODA} = \widehat{OAD} = \widehat{AOI}$$.

Suy ra tam giác $$AOI$$ cân tại $$A$$, từ đó $$AI = AO \Rightarrow AI = AE = AF$$.

Theo bổ đề 1 thì $$I$$ là tâm đường tròn nội tiếp tam giác $$CEF$$.

**Bài toán 4.** Hai đường tròn $$(O_1)$$ và $$(O_2)$$ tiếp xúc ngoài với nhau tại $$I$$ và cùng tiếp xúc trong với đường tròn $$(O)$$. Tiếp tuyến chung của $$(O_1)$$ và $$(O_2)$$ tại $$I$$ cắt $$(O)$$ tại $$A$$. Một tiếp tuyến của $$(O_1)$$ và $$(O_2)$$ không đi qua $$I$$ cắt $$(O)$$ tại $$B$$ và $$C$$ sao cho $$A$$ và $$I$$ nằm cùng phía đối với đường thẳng $$BC$$. Chứng minh rằng $$I$$ là tâm đường tròn nội tiếp của tam giác $$ABC$$. *(IMO Shortlist 1992)*

*Lời giải.*

<figure class="ttt-figure">
  <img src="/public/ttt/179/figures/phuong-phap-chung-minh-mot-diem-la-tam-duong-tron-noi-tiep-tam-giac-fig4.svg" alt="Hình vẽ Bài toán 4 - IMO Shortlist 1992">
  <figcaption>Hình vẽ minh họa Bài toán 4 (IMO Shortlist 1992).</figcaption>
</figure>

Trường hợp $$O, O_1, O_2$$ cùng nằm trên một nửa mặt phẳng bờ $$BC$$.

Gọi tiếp điểm của $$(O_1)$$ với $$BC$$ là $$E$$ thì ta có $$O_1E \perp BC$$. Gọi tiếp điểm của $$(O_1)$$ với $$(O)$$ là $$M$$, ta có $$O, O_1, M$$ thẳng hàng.

Gọi $$P$$ là điểm chính giữa $$\widehat{BC}$$ của đường tròn $$(O)$$ không chứa $$A$$. Ta có $$OP \perp BC$$.

Từ đó $$O_1E \parallel OP$$.

Mặt khác $$\frac{MO_1}{MO} = \frac{O_1E}{OP}$$ nên $$M, E, P$$ thẳng hàng.

Tương tự $$(O_2)$$ tiếp xúc với $$BC$$ và $$(O)$$ lần lượt tại $$F, N$$ thì $$N, F, P$$ thẳng hàng.

Ta có $$\widehat{PEF} = \widehat{BEM} = \frac{1}{2}\widehat{EO_1M} = \frac{1}{2}\widehat{POM} = \widehat{PNM}$$.

Tương tự có $$\widehat{PFE} = \widehat{PMN}$$.

Suy ra $$\triangle PEF \sim \triangle PNM$$ (g.g), từ đó $$\frac{PE}{PF} = \frac{PN}{PM}$$.

Do đó $$PE \cdot PM = PF \cdot PN$$. (1)

Giả sử $$PI$$ cắt $$(O_1), (O_2)$$ thứ tự tại $$I_1, I_2$$.

Ta có $$PE \cdot PM = PI \cdot PI_1$$; (2) $$PF \cdot PN = PI \cdot PI_2$$. (3)

Từ (1), (2) và (3) suy ra $$PI_1 = PI_2$$.

Do đó $$I_1 \equiv I_2 \equiv I$$, hay $$PI$$ là tiếp tuyến chung tại $$I$$ của $$(O_1)$$ và $$(O_2)$$.

Suy ra $$A, I, P$$ thẳng hàng.

Ta lại có $$PI^2 = PE \cdot PM = PF \cdot PN$$. (4)

Mặt khác $$P$$ là điểm chính giữa $$\widehat{BC}$$ nên $$\widehat{PBE} = \widehat{PBC} = \widehat{PCB} = \widehat{PMB}$$.

Suy ra $$\triangle PBE \sim \triangle PMB$$, từ đó $$PB^2 = PE \cdot PM$$. (5)

Từ (4) và (5) suy ra $$PI = PB$$.

Theo bổ đề 1 thì $$I$$ là tâm đường tròn nội tiếp tam giác $$ABC$$.

Trường hợp $$O_1, O_2$$ nằm khác phía với $$O$$ so với đường thẳng $$BC$$ chứng minh tương tự.

**Bài toán 5.** Cho tam giác $$ABC$$ với $$AB = AC$$ và $$D$$ là trung điểm của $$AC$$. Đường phân giác trong của $$\widehat{BAC}$$ cắt đường tròn ngoại tiếp của tam giác $$BCD$$ tại điểm $$E$$ thuộc miền trong tam giác $$ABC$$. Đường thẳng $$BD$$ cắt đường tròn ngoại tiếp tam giác $$ABE$$ tại $$F$$. $$AF$$ cắt $$BE$$ tại $$I$$ và $$CI$$ cắt $$BD$$ tại $$K$$. Chứng minh rằng $$I$$ là tâm đường tròn nội tiếp tam giác $$KAB$$. *(IMO Shortlist 2011)*

*Lời giải.*

<figure class="ttt-figure">
  <img src="/public/ttt/179/figures/phuong-phap-chung-minh-mot-diem-la-tam-duong-tron-noi-tiep-tam-giac-fig5.svg" alt="Hình vẽ Bài toán 5 - IMO Shortlist 2011">
  <figcaption>Hình vẽ minh họa Bài toán 5 (IMO Shortlist 2011).</figcaption>
</figure>

Gọi $$M, N$$ theo thứ tự là trung điểm của $$BC, CI$$.

Vì $$AB = AC$$ và $$AE$$ là tia phân giác của $$\widehat{BAC}$$ nên ba điểm $$A, E, M$$ thẳng hàng.

Ta có $$\widehat{ACB} = 90^\circ - \frac{\widehat{BAC}}{2}$$.

$$\Rightarrow \widehat{BED} = 180^\circ - \widehat{BCD} = 180^\circ - \widehat{ACB} = 90^\circ + \frac{\widehat{BAC}}{2}.$$

Theo Bổ đề 3, ta có $$E$$ là tâm đường tròn nội tiếp của tam giác $$ABD$$.

Suy ra $$BI$$ trùng với $$BE$$ là tia phân giác của $$\widehat{ABK}$$. (1)

Ta có $$\widehat{EAF} = \widehat{EBF} = \widehat{EBA} = \widehat{EFA}$$ và $$\widehat{DAE} = \widehat{BAE} = 180^\circ - \widehat{BFE} = \widehat{DFE}$$.

Suy ra $$\widehat{DAF} = \widehat{DFA}$$, từ đó tam giác $$DAF$$ cân tại $$D$$. (2)

Theo tính chất đường trung bình của tam giác thì $$ND \parallel AI$$ và $$MN \parallel BE$$ nên từ (1), (2) và Bổ đề 3 ta có

$$\widehat{DNM} = \widehat{AIB} = \widehat{AEI} + \widehat{IAE} = \widehat{AEB} + \widehat{FAE}$$

$$= \left(90^\circ + \frac{\widehat{ADB}}{2}\right) + (\widehat{FAD} - \widehat{DAE}) = 90^\circ + \left(\frac{\widehat{ADF}}{2} + \widehat{FAD}\right) - \widehat{DAE} = 90^\circ + 90^\circ - \widehat{DAM} = 180^\circ - \widehat{DAM}.$$

Suy ra tứ giác $$ADNM$$ nội tiếp.

Do đó $$\widehat{DAN} = \widehat{DMN} = \widehat{ABI} = \widehat{AFE} = \widehat{EAF} = \widehat{EAI}$$. (3)

Do $$MN \parallel BE$$ nên $$\widehat{ADN} = 180^\circ - \widehat{AMN} = 180^\circ - \widehat{IEM} = \widehat{AEI}$$. (4)

Từ (3) và (4) suy ra $$\triangle ADN \sim \triangle AEI$$ (g.g).

Từ đó suy ra $$\triangle AIN \sim \triangle AED$$ (c.g.c).

Chú ý rằng $$E$$ là tâm đường tròn nội tiếp $$\triangle ABD$$ nên

$$\widehat{AIK} = \widehat{AIN} = \widehat{AED} = 90^\circ + \frac{\widehat{ABD}}{2} = 90^\circ + \frac{\widehat{ABK}}{2}.$$

Kết hợp với (1) và Bổ đề 3, suy ra $$I$$ là tâm đường tròn nội tiếp tam giác $$KAB$$.

## Bài tập

**Bài 1.** Cho tam giác nhọn $$ABC$$ nội tiếp đường tròn $$(O)$$. Kẻ $$AI \parallel BC$$ với $$I$$ thuộc $$(O)$$. Đường thẳng qua $$A$$ song song với $$OB$$ cắt $$IB$$ tại $$K$$, đường thẳng qua $$A$$ song song với $$OC$$ cắt $$IC$$ tại $$L$$. Chứng minh rằng $$I$$ là tâm đường tròn nội tiếp tam giác $$AKL$$.

**Bài 2.** Cho tam giác nhọn $$ABC$$ với các đường cao $$AD, BE, CF$$ cắt nhau tại trực tâm $$H$$. Chứng minh rằng $$H$$ là tâm đường tròn nội tiếp tam giác $$DEF$$.

**Bài 3.** Cho tam giác nhọn $$ABC$$ nội tiếp trong đường tròn $$(O)$$. $$H$$ là trực tâm. Gọi $$AH, BH, CH$$ theo thứ tự cắt lại $$(O)$$ tại $$D, E, F$$. Chứng minh rằng $$H$$ là tâm đường tròn nội tiếp tam giác $$DEF$$. *(Lưu ý: bản in ghi nhầm là tam giác $$ABC$$.)*

**Bài 4.** Giả sử các cạnh $$BC, CA, AB$$ theo thứ tự tiếp xúc với đường tròn $$(I)$$ nội tiếp của tam giác $$ABC$$ tại $$D, E, F$$. Đường thẳng $$EF$$ thứ tự cắt $$BI, CI$$ tại $$P, Q$$. Chứng minh rằng $$I$$ là tâm đường tròn nội tiếp tam giác $$DPQ$$.
