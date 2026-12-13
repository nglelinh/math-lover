---
layout: ttt_article
title: "Chứng minh một tam giác là tam giác vuông"
issue: "188-189"
order: 30
pages: "3–4"
section: "Giải toán thế nào?"
author: "Thái Nhật Phượng (GV. THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
---

*Trong quá trình giải toán, để chứng minh một tam giác là tam giác vuông, ta thường dùng các cách sau:*

- *Cách 1. Chứng minh tam giác đó có một góc vuông.*
- *Cách 2. Chứng minh hai đường thẳng chứa hai cạnh của tam giác đó vuông góc với nhau.*
- *Cách 3. Chứng minh tam giác đã cho có bình phương một cạnh bằng tổng bình phương của hai cạnh còn lại. (Định lí Pythagoras đảo)*
- *Cách 4. Chứng minh tam giác đã cho có đường trung tuyến ứng với một cạnh bằng nửa cạnh đó.*

*Sau đây là một số bài tập vận dụng:*

**Bài toán 1.** Cho $$\triangle ABC$$ có $$\widehat{ABC} = \widehat{ACB} = 30^\circ$$. Trên tia đối của tia $$AC$$ lấy điểm $$D$$ sao cho $$AD = AC$$. Lấy điểm $$E$$ thuộc cạnh $$CD$$ sao cho $$\widehat{DBE} = 30^\circ$$. Chứng minh rằng $$\triangle AEB$$ là tam giác vuông.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/03-chung-minh-mot-tam-giac-la-tam-giac-vuong-fig1.svg" alt="Hình vẽ Bài toán 1" />
  <figcaption>Hình 1 — Bài toán 1</figcaption>
</figure>

Ta có $$\widehat{ABC} = \widehat{ACB} = 30^\circ$$ và $$AD = AC$$ nên

$$AB = AC = AD = \frac{CD}{2}.$$

Suy ra $$\triangle CBD$$ vuông tại $$B$$

$$\Rightarrow \widehat{CBE} = \widehat{CBD} - \widehat{DBE} = 90^\circ - 30^\circ = 60^\circ$$

$$\Rightarrow \widehat{BEC} = 180^\circ - \widehat{CBE} - \widehat{C} = 180^\circ - 60^\circ - 30^\circ = 90^\circ.$$

Vậy $$\triangle AEB$$ vuông tại $$E$$.

**Bài toán 2.** Cho $$\triangle ABC$$, $$H$$ là hình chiếu vuông góc của $$A$$ trên $$BC$$, $$M$$ là trung điểm của $$BC$$. Biết rằng $$\widehat{BAH} = \widehat{HAM} = \widehat{MAC}$$. Chứng minh rằng $$\triangle ABC$$ vuông tại $$A$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/03-chung-minh-mot-tam-giac-la-tam-giac-vuong-fig2.svg" alt="Hình vẽ Bài toán 2" />
  <figcaption>Hình 2 — Bài toán 2</figcaption>
</figure>

Ta thấy $$\triangle BAM$$ có $$\widehat{A_1} = \widehat{A_2}$$ và $$AH \perp BM$$ nên $$\triangle BAM$$ cân tại $$A$$ và $$HB = HM = \dfrac{MB}{2} = \dfrac{MC}{2}$$.

Kẻ $$MK \perp AC$$ ($$K \in AC$$).

Ta có $$\triangle MKA = \triangle MHA$$ (cạnh huyền - góc nhọn) suy ra $$MK = MH = \dfrac{MC}{2}$$.

Do đó tam giác vuông $$MKC$$ có một cạnh góc vuông bằng nửa cạnh huyền nên $$\triangle MKC$$ là nửa tam giác đều.

Suy ra $$\widehat{C} = 30^\circ \Rightarrow \widehat{HAC} = 90^\circ - 30^\circ = 60^\circ \Rightarrow \widehat{A_3} = \widehat{A_2} = \widehat{A_1} = 30^\circ \Rightarrow \widehat{BAC} = 90^\circ$$.

Vậy $$\triangle ABC$$ vuông tại $$A$$.

**Bài toán 3.** Cho $$\triangle ABC$$ vuông tại $$A$$, $$BD$$ là đường phân giác trong của $$\widehat{ABC}$$ ($$D$$ thuộc $$AC$$). Trên cạnh $$BC$$ lấy điểm $$E$$ sao cho $$BE = BA$$.

a) Chứng minh rằng $$\triangle DEC$$ là tam giác vuông.

b) Gọi $$I$$ là giao điểm của $$AE$$ và $$BD$$. Chứng minh rằng $$\triangle AIB$$ là tam giác vuông.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/03-chung-minh-mot-tam-giac-la-tam-giac-vuong-fig3.svg" alt="Hình vẽ Bài toán 3" />
  <figcaption>Hình 3 — Bài toán 3</figcaption>
</figure>

a) Xét $$\triangle BED$$ và $$\triangle BAD$$ có $$BE = BA$$, $$BD$$ là cạnh chung, $$\widehat{B_1} = \widehat{B_2}$$.

Suy ra $$\triangle BED = \triangle BAD$$ (c.g.c). (1)

Do đó $$\widehat{BED} = \widehat{BAD} = 90^\circ \Rightarrow \widehat{DEC} = 90^\circ$$.

Vậy $$\triangle DEC$$ vuông tại $$E$$.

b) Từ (1) suy ra $$ED = AD$$, kết hợp với $$BE = BA$$ suy ra $$BD$$ là đường trung trực của $$AE$$.

Do đó $$BI \perp AI$$ hay $$\triangle AIB$$ vuông tại $$I$$.

**Bài toán 4.** Cho $$\triangle ABC$$ vuông tại $$A$$, $$H$$ là hình chiếu vuông góc của $$A$$ trên $$BC$$. Lấy điểm $$D$$ nằm giữa $$A$$ và $$H$$. Trên tia đối của tia $$HA$$ lấy điểm $$E$$ sao cho $$HE = AD$$. Lấy điểm $$F$$ thuộc cạnh $$AC$$ sao cho $$DF \parallel BC$$. Chứng minh rằng $$\triangle BEF$$ vuông tại $$E$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/03-chung-minh-mot-tam-giac-la-tam-giac-vuong-fig4.svg" alt="Hình vẽ Bài toán 4" />
  <figcaption>Hình 4 — Bài toán 4</figcaption>
</figure>

Theo đề bài ta có $$DF \parallel BC$$ và $$AH \perp BC$$ nên $$AD \perp DF$$.

Ta lại có $$HE = AD \Rightarrow AH = DE$$.

Áp dụng định lí Pythagoras ta được

$$EB^2 + EF^2 = HB^2 + HE^2 + DF^2 + DE^2 = AB^2 - AH^2 + AD^2 + AF^2 - AD^2 + AH^2 = AB^2 + AF^2 = BF^2.$$

Theo định lí Pythagoras đảo thì $$\triangle BEF$$ vuông tại $$E$$.

**Bài toán 5.** Cho $$\triangle ABC$$ cân tại $$A$$, $$BD$$ là đường phân giác trong của $$\widehat{ABC}$$. Trên tia $$BA$$ lấy điểm $$E$$ sao cho $$BE = 2CD$$. Chứng minh rằng $$\triangle BDE$$ là tam giác vuông.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/03-chung-minh-mot-tam-giac-la-tam-giac-vuong-fig5.svg" alt="Hình vẽ Bài toán 5" />
  <figcaption>Hình 5 — Bài toán 5</figcaption>
</figure>

Gọi $$F$$ là trung điểm của $$BE$$, ta có

$$BF = \frac{BE}{2} = CD.$$

Ta lại có $$AB = AC$$ nên $$AF = AD$$.

Do đó $$\triangle AFD$$ cân tại $$A$$.

Suy ra $$\widehat{AFD} = \dfrac{180^\circ - \widehat{A}}{2} = \widehat{ABC} \Rightarrow DF \parallel BC$$

$$\Rightarrow \widehat{D_1} = \widehat{B_1} = \widehat{B_2} \Rightarrow \triangle BFD \text{ cân tại } F \Rightarrow FB = FD.$$

Trong $$\triangle BDE$$ có $$FB = FD = FE = \dfrac{BE}{2}$$.

Do đó $$\triangle BDE$$ vuông tại $$D$$.

### Bài tập vận dụng

**Bài 1.** Cho $$\triangle ABC$$ vuông tại $$A$$, $$H$$ là hình chiếu vuông góc của $$A$$ trên $$BC$$. Gọi $$M$$, $$N$$ lần lượt là trung điểm của $$AB$$ và $$AC$$.

a) Chứng minh rằng $$\triangle MHN$$ là tam giác vuông.

b) Gọi $$I$$ là giao điểm của $$AH$$ và $$MN$$. Chứng minh rằng $$\triangle AIN$$ là tam giác vuông.

**Bài 2.** Cho $$\triangle ABC$$, $$\widehat{B} < 90^\circ$$, $$H$$ là hình chiếu vuông góc của $$A$$ trên $$BC$$. Biết $$AB = 30\text{ cm}$$, $$AC = 40\text{ cm}$$, $$BH = 18\text{ cm}$$. Chứng minh rằng $$\triangle ABC$$ là tam giác vuông.
