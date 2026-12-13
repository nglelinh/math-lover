---
layout: ttt_article
title: "Về một mô hình quen thuộc"
issue: "267"
order: 20
pages: "2–4"
section: "Giải toán thế nào?"
author: "Trịnh Bá Hiếu (Trường THCS Lê Hồng Phong, Hưng Nguyên, Nghệ An)"
permalink: /ttt/267/02-ve-mot-mo-hinh-quen-thuoc/
---

Trong quá trình học hình học phẳng, chắc hẳn ta đã bắt gặp một mô hình quen thuộc như sau: Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$. Trên các đường thẳng $$AB, AC$$ lần lượt lấy các điểm $$F, E$$. Gọi $$R$$ là giao điểm của đường tròn ngoại tiếp tam giác $$AEF$$ và đường tròn $$(O)$$. Khi đó ta có một số tính chất quen thuộc:

1. Các tam giác $$RFB$$ và $$REC$$ đồng dạng.
2. Các tam giác $$RFE$$ và $$RBC$$ đồng dạng.

**Chứng minh.**

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/02-ve-mot-mo-hinh-quen-thuoc-fig1.svg" alt="Hình vẽ mô hình tam giác ABC nội tiếp (O) và đường tròn (AEF)" />
  <figcaption>Hình 1 — Mô hình cơ bản với đường tròn ngoại tiếp \(\triangle AEF\) cắt \((O)\) tại \(R\)</figcaption>
</figure>

1. Tứ giác $$AEFR$$ nội tiếp nên $$\widehat{AFR} = \widehat{AER}$$, suy ra $$\widehat{RFB} = \widehat{REC}$$.

Tứ giác $$ARBC$$ nội tiếp nên $$\widehat{RBF} = \widehat{RCE}$$.

Suy ra các tam giác $$RFB$$ và $$REC$$ đồng dạng.

2. Ta có $$\widehat{REF} = \widehat{RAF} = \widehat{RCB}$$, $$\widehat{FRE} = \widehat{FAE} = \widehat{BRC}$$, suy ra các tam giác $$RFE$$ và $$RBC$$ đồng dạng.

*Trong bài viết này, ta sẽ nghiên cứu các trường hợp đặc biệt của hai điểm $$E, F$$ qua một số bài toán.*

### 1. Mô hình trực tâm

Khi $$E, F$$ lần lượt là chân đường cao hạ từ đỉnh $$B, C$$ trong tam giác $$ABC$$.

**Bài toán 1.** Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$. Các đường cao $$AD, BE, CF$$ cắt nhau tại $$H$$. Gọi $$R$$ là giao điểm của đường tròn ngoại tiếp tam giác $$AEF$$ và đường tròn $$(O)$$, $$M$$ là trung điểm của $$BC$$. Đường thẳng $$EF$$ cắt $$BC$$ tại $$L$$. Chứng minh rằng:

a) Ba điểm $$R, H, M$$ thẳng hàng.

b) Các tứ giác $$RLBF$$ và $$RLCE$$ nội tiếp.

c) $$H$$ là trực tâm của tam giác $$ALM$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/02-ve-mot-mo-hinh-quen-thuoc-fig2.svg" alt="Hình vẽ Bài toán 1 — Mô hình trực tâm" />
  <figcaption>Hình 2 — Bài toán 1</figcaption>
</figure>

a) Vẽ đường kính $$AS$$ của đường tròn $$(O)$$. Khi đó tứ giác $$BHCS$$ là hình bình hành nên $$SH$$ đi qua trung điểm $$M$$ của $$BC$$.

Lại do $$R$$ thuộc đường tròn đường kính $$AH$$ và đường tròn đường kính $$AS$$ nên $$\widehat{ARH} = \widehat{ARS}$$, suy ra ba điểm $$R, H, S$$ thẳng hàng.

Từ đó suy ra ba điểm $$R, H, M$$ thẳng hàng.

b) Các tứ giác $$ARFE$$ và $$ARBC$$ nội tiếp nên ta có

$$\widehat{CRE} = \widehat{ARC} - \widehat{ARE} = \widehat{ABC} - \widehat{AFE} = \widehat{BFL} + \widehat{BLF} - \widehat{BFL} = \widehat{BLF},$$

suy ra tứ giác $$RLCE$$ nội tiếp.

Chứng minh tương tự ta có tứ giác $$RLBF$$ nội tiếp.

c) Các tứ giác $$ARFE, BCEF, RLCE$$ nội tiếp nên ta có

$$\widehat{LRE} + \widehat{ARE} = \widehat{LRE} + \widehat{AFE} = \widehat{LRE} + \widehat{ACB} = 180^\circ,$$

suy ra ba điểm $$L, R, A$$ thẳng hàng.

Tam giác $$ALM$$ có các đường cao $$AD$$ và $$MR$$ cắt nhau tại $$H$$ nên $$H$$ là trực tâm của tam giác $$ALM$$.

**Bài toán 2.** Cho tam giác $$ABC$$ nhọn ($$AB < BC$$) nội tiếp đường tròn $$(O)$$. Gọi $$H$$ là trực tâm của tam giác $$ABC$$ và $$O'$$ là điểm đối xứng với $$O$$ qua $$BC$$. Đường thẳng đi qua điểm $$H$$ vuông góc với $$HO'$$ cắt $$AB$$ tại $$M$$, cắt $$AC$$ tại $$N$$. Gọi $$I$$ là tâm đường tròn ngoại tiếp tam giác $$AMN$$.

a) Chứng minh $$O'$$ là tâm của đường tròn ngoại tiếp tam giác $$BHC$$.

b) Chứng minh ba điểm $$A, H, I$$ thẳng hàng.

c) Gọi $$P$$ là giao điểm thứ hai của đường thẳng $$AH$$ và đường tròn $$(O)$$. Đường thẳng $$OP$$ cắt đường thẳng $$BC$$ tại điểm $$Q$$. Gọi $$R$$ là giao điểm thứ hai của đường tròn ngoại tiếp tam giác $$AMN$$ và đường tròn $$(O)$$. Chứng minh đường thẳng $$QR$$ song song với đường thẳng $$OI$$.

*(Trích đề thi chọn học sinh giỏi TP. Hà Nội, năm học 2023-2024)*

Lời giải bài toán này đã được đăng trên TTT2 số 254. Dưới đây là một cách giải khác cho ý c.

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/02-ve-mot-mo-hinh-quen-thuoc-fig3.svg" alt="Hình vẽ Bài toán 2" />
  <figcaption>Hình 3 — Bài toán 2</figcaption>
</figure>

Vẽ đường kính $$AK$$ của đường tròn $$(I)$$ và đường kính $$AS$$ của đường tròn $$(O)$$.

Ta có $$\widehat{ARK} = \widehat{ARS} = 90^\circ$$ nên ba điểm $$R, K, S$$ thẳng hàng.

Dễ thấy $$OI$$ là đường trung bình của tam giác $$AKS$$ nên $$KS \parallel OI$$.

Ta cần chứng minh $$KQ \parallel OI$$.

Theo ý a, b thì tứ giác $$BMNC$$ nội tiếp nên $$\widehat{AMN} = \widehat{ACB} = \widehat{APB}$$, suy ra tứ giác $$BMHP$$ nội tiếp nên $$\widehat{ABH} = \widehat{APM}$$.

Khi đó

$$\widehat{IMN} = \frac{180^\circ - \widehat{MIN}}{2} = 90^\circ - \widehat{BAC} = \widehat{ABH} = \widehat{APM}.$$

Suy ra các tam giác $$IMH$$ và $$IPM$$ đồng dạng nên ta có $$IP \cdot IH = IM^2$$.

Từ $$P$$ vẽ tiếp tuyến $$PT$$ đến đường tròn $$(I)$$.

Ta có $$IP \cdot IH = IM^2 = IT^2$$ nên $$TH \perp AP$$.

Từ đó $$PH \cdot PI = PT^2 = PK \cdot PA \Rightarrow \dfrac{PK}{PI} = \dfrac{PH}{PA}$$.

Do $$P$$ đối xứng với $$H$$ qua $$BC$$ và $$OA = OP$$ nên $$\widehat{QHP} = \widehat{QPH} = \widehat{OAP}$$, suy ra $$HQ \parallel AO$$ nên $$\dfrac{PH}{PA} = \dfrac{PQ}{PO}$$.

Do đó $$\dfrac{PK}{PI} = \dfrac{PQ}{PO}$$, theo định lí Thales đảo ta được $$KQ \parallel OI$$.

### 2. Mô hình tâm nội tiếp

Khi $$E, F$$ lần lượt là chân đường cao hạ từ tâm đường tròn nội tiếp tam giác $$ABC$$ xuống $$AC, AB$$.

**Bài toán 3.** Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$. Đường tròn nội tiếp $$(I)$$ tiếp xúc với ba cạnh $$BC, CA, AB$$ lần lượt tại $$D, E, F$$. Gọi $$R$$ là giao điểm của đường tròn ngoại tiếp tam giác $$AEF$$ và đường tròn $$(O)$$.

a) Chứng minh rằng $$RD$$ là phân giác của góc $$BRC$$.

b) Gọi $$L$$ là giao điểm của $$IR$$ và $$EF$$. Chứng minh rằng $$LD$$ là phân giác của góc $$BLC$$ và $$DL$$ vuông góc với $$EF$$.

c) Gọi $$T$$ là giao điểm của $$DI$$ và đường tròn ngoại tiếp tam giác $$AEF$$ ($$T$$ khác $$I$$). Chứng minh rằng $$RT$$ đi qua điểm chính giữa cung lớn $$BC$$ của đường tròn $$(O)$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/02-ve-mot-mo-hinh-quen-thuoc-fig4.svg" alt="Hình vẽ Bài toán 3 — Mô hình tâm nội tiếp" />
  <figcaption>Hình 4 — Bài toán 3</figcaption>
</figure>

a) Các tam giác $$RFB$$ và $$REC$$ đồng dạng nên $$\dfrac{RB}{RC} = \dfrac{BF}{CE} = \dfrac{DB}{DC}$$. Theo tính chất đường phân giác đảo ta có $$RD$$ là phân giác của góc $$BRC$$.

b) Xét đường tròn $$(AEF)$$ ta thấy $$IE = IF$$ nên $$RI$$ là phân giác của góc $$ERF$$. Theo tính chất đường phân giác ta có $$\dfrac{FL}{EL} = \dfrac{RF}{RE} = \dfrac{FB}{EC}$$. Kết hợp với $$\widehat{BFL} = \widehat{CEL}$$, suy ra các tam giác $$BFL$$ và $$CEL$$ đồng dạng. Do đó $$\widehat{FLB} = \widehat{ELC}$$ và $$\dfrac{LB}{LC} = \dfrac{BF}{CE} = \dfrac{DB}{DC}$$. Theo tính chất đường phân giác đảo ta có $$LD$$ là phân giác của góc $$BLC$$. Từ đó, do $$\widehat{FLB} = \widehat{ELC}$$ ta suy ra $$DL$$ vuông góc với $$EF$$.

c) Vì $$RD$$ là phân giác của góc $$BRC$$ nên ta cần chứng minh $$\widehat{DRT} = 90^\circ$$.

Ta có $$\widehat{DRC} = \dfrac{\widehat{BRC}}{2} = \dfrac{\widehat{BAC}}{2}$$.

$$\widehat{CRE} = \widehat{ARC} - \widehat{ARE} = \widehat{ABC} - \widehat{AFE} = \widehat{ABC} - 90^\circ + \frac{\widehat{BAC}}{2}.$$

Tứ giác $$CDIE$$ nội tiếp nên $$\widehat{TRE} = \widehat{TIE} = \widehat{ACB}$$.

Từ đó ta có

$$\widehat{DRT} = \widehat{DRC} + \widehat{CRE} + \widehat{TRE} = \frac{\widehat{BAC}}{2} + \widehat{ABC} - 90^\circ + \frac{\widehat{BAC}}{2} + \widehat{ACB} = 90^\circ.$$

### Một số bài toán tương tự

**Bài 1.** Cho tam giác $$ABC$$ nhọn nội tiếp đường tròn $$(O)$$. Gọi $$D$$ là một điểm nằm trên đường cao hạ từ $$A$$ của tam giác $$ABC$$. Đường tròn đường kính $$AD$$ cắt $$AC, AB, (O)$$ theo thứ tự tại $$E, F, G$$. Gọi $$T$$ là giao điểm của $$AO$$ và $$EF$$. Giả sử đường tròn $$(O)$$ cắt đường tròn ngoại tiếp tam giác $$GTO$$ tại $$X$$ khác $$G$$. Chứng minh rằng $$AX, DG, EF$$ đồng quy.

**Bài 2.** Cho tam giác $$ABC$$ nhọn, trên đoạn thẳng $$BC$$ lấy hai điểm $$D, E$$ khác $$B, C$$ sao cho $$DE = \dfrac{BC}{2}$$. Các đường thẳng qua $$D$$ và $$E$$ vuông góc với $$BC$$ cắt $$AB, AC$$ lần lượt tại $$M, N$$.

a) Chứng minh rằng đường tròn ngoại tiếp tam giác $$AMN$$ đi qua tâm đường tròn ngoại tiếp tam giác $$ABC$$.

b) Với $$D, E$$ di chuyển trên $$BC$$ sao cho $$DE = k \cdot BC$$ ($$0 < k < 1$$), chứng minh đường tròn ngoại tiếp tam giác $$AMN$$ luôn đi qua một điểm cố định.

**Bài 3.** Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$, $$AD$$ là đường cao. Đường phân giác trong của góc $$BAC$$ cắt $$BC$$ tại $$K$$. Gọi $$E, F$$ theo thứ tự là hình chiếu vuông góc của $$K$$ trên $$AB, AC$$ và $$H$$ là trực tâm của tam giác $$DEF$$. Chứng minh rằng ba điểm $$O, K, H$$ thẳng hàng.
