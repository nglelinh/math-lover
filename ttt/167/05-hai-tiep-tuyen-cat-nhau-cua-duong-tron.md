---
layout: ttt_article
title: "Hai tiếp tuyến cắt nhau của đường tròn"
slug: hai-tiep-tuyen-cat-nhau-cua-duong-tron
section: "Học ra sao? Giải toán thế nào?"
author: "Phạm Văn Bình (Phó Hiệu trưởng THCS Chất lượng cao Vũ Hữu, Bình Giang, Hải Dương)"
issue: 167
month: 1
year: 2017
order: 50
pages: "5"
magazine_pages: "5"
lang: vi
permalink: /ttt/167/hai-tiep-tuyen-cat-nhau-cua-duong-tron/
---

*Trong sách giáo khoa Hình học 9 có một bài toán đơn giản mà hay, từ bài toán này ta có thể sáng tạo ra nhiều bài toán thú vị khác.*

**Bài toán 1.** Từ điểm $$A$$ nằm bên ngoài đường tròn $$(O)$$, kẻ các tiếp tuyến $$AB$$, $$AC$$ với đường tròn ($$B, C$$ là các tiếp điểm). Qua điểm $$M$$ thuộc cung nhỏ $$BC$$ kẻ tiếp tuyến với $$(O)$$ cắt các tiếp tuyến $$AB$$, $$AC$$ theo thứ tự tại $$D$$ và $$E$$. Chứng minh rằng chu vi tam giác $$ADE$$ bằng $$2AB$$.

<figure class="ttt-figure">
  <img src="/public/ttt/167/figures/hai-tiep-tuyen-cat-nhau-cua-duong-tron-fig1.svg" alt="Đường tròn (O) với hai tiếp tuyến AB, AC và tiếp tuyến DE tại M">
  <figcaption>Hình minh họa Bài toán 1: hai tiếp tuyến \(AB, AC\) và tiếp tuyến \(DE\) tại \(M\).</figcaption>
</figure>

**Lời giải.**

Vì $$AB, AC$$ là hai tiếp tuyến của $$(O)$$ nên $$AB = AC$$.

Vì $$DB, DM$$ là hai tiếp tuyến của $$(O)$$ nên $$DB = DM$$.

Vì $$EC, EM$$ là hai tiếp tuyến của $$(O)$$ nên $$EC = EM$$.

Do vậy:

$$AD + DE + AE = AD + DM + ME + AE = AD + DB + CE + AE = AB + AC = 2AB$$

không đổi.

**Nhận xét.** *Góc $$A$$ trong bài toán 1 không đổi, chu vi tam giác $$ADE$$ không đổi. Đảo lại ta có bài toán sau.*

**Bài toán 2.** Cho góc $$xOy$$ nhỏ hơn $$180^\circ$$. Lấy $$A, B$$ thứ tự là hai điểm thay đổi trên $$Ox, Oy$$. Chứng minh rằng $$AB$$ luôn tiếp xúc với một đường tròn cố định khi $$A, B$$ thay đổi sao cho chu vi tam giác $$OAB$$ bằng $$2a$$ không đổi.

<figure class="ttt-figure">
  <img src="/public/ttt/167/figures/hai-tiep-tuyen-cat-nhau-cua-duong-tron-fig2.svg" alt="Góc xOy với đoạn AB có chu vi tam giác OAB không đổi và đường tròn bàng tiếp (C; CE)">
  <figcaption>Hình minh họa Bài toán 2: đường tròn \((C; CE)\) cố định luôn tiếp xúc với \(AB\).</figcaption>
</figure>

**Lời giải.** Gọi $$2$$ tia phân giác của góc $$xAB$$ và góc $$yBA$$ là $$At$$ và $$Bz$$.

Ta có:

$$2(\widehat{tAB} + \widehat{zBA}) = 2\widehat{tAB} + 2\widehat{zBA} = \widehat{xAB} + \widehat{yBA}$$

$$= \widehat{ABO} + \widehat{AOB} + \widehat{BAO} + \widehat{AOB} = 180^\circ + \widehat{AOB} < 2 \cdot 180^\circ$$

$$\Rightarrow \widehat{tAB} + \widehat{zBA} < 180^\circ.$$

Do đó hai tia $$At$$ và $$Bz$$ cắt nhau tại $$C$$.

Kẻ $$CM \perp AB$$ tại $$M$$, $$CE \perp Ax$$ tại $$E$$, $$CF \perp By$$ tại $$F$$.

Dễ thấy $$CE = CM = CF$$ và $$AE = AM$$, $$BF = BM$$, $$OE = OF$$.

Từ đó:

$$OA + OB + AB = OA + OB + MA + MB = OA + OB + AE + BF = OE + OF = 2OE = 2OF = 2a.$$

Suy ra $$OE = OF = a$$ không đổi nên $$E$$ và $$F$$ cố định.

Từ đó $$C$$ cố định và $$CM = CE$$ không đổi.

Vậy $$AB$$ luôn tiếp xúc với đường tròn $$(C; CE)$$ cố định.

**Nhận xét.** *Góc $$\widehat{A}$$ trong bài toán 1 không đổi, $$\widehat{DOE} = \frac{180^\circ - \widehat{BAC}}{2}$$ không đổi. Đảo lại ta có bài toán sau.*

**Bài toán 3.** Cho góc $$xOy$$ nhỏ hơn $$180^\circ$$ và tia phân giác của nó là $$Oz$$. Lấy điểm $$M$$ thuộc tia $$Oz$$ và $$E, F$$ thứ tự thuộc các tia $$Ox, Oy$$. Chứng minh rằng $$EF$$ luôn tiếp xúc với một đường tròn cố định khi $$E, F$$ thay đổi sao cho $$2\widehat{EMF} = 180^\circ - \widehat{xOy}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/167/figures/hai-tiep-tuyen-cat-nhau-cua-duong-tron-fig3.svg" alt="Góc xOy có tia phân giác Oz, điểm M cố định và đoạn EF luôn tiếp xúc với đường tròn (M; MH)">
  <figcaption>Hình minh họa Bài toán 3: đường tròn \((M; MH)\) cố định luôn tiếp xúc với \(EF\).</figcaption>
</figure>

**Lời giải.**

Đường thẳng qua $$M$$ vuông góc với $$MO$$ cắt $$Ox$$ tại $$A$$, cắt $$Oy$$ tại $$B$$. Dễ thấy $$\triangle OAB$$ cân tại $$O$$ nên có:

$$\widehat{OAB} = \widehat{OBA} = \frac{180^\circ - \widehat{xOy}}{2} = \widehat{EMF}$$

và

$$MA = MB = \frac{AB}{2}.$$

Kẻ $$MH \perp OA$$, $$MK \perp EF$$ thì $$MH$$ cố định.

Ta có $$\widehat{AMF} = \widehat{MBF} + \widehat{MFB} = \widehat{AME} + \widehat{EMF}$$ và $$\widehat{OBA} = \widehat{EMF}$$ nên $$\widehat{AME} = \widehat{MFB}$$.

$$\Rightarrow \triangle AME \sim \triangle BFM \text{ (g.g)}$$

$$\Rightarrow \frac{AE}{BM} = \frac{ME}{FM} \Rightarrow \frac{AE}{MA} = \frac{ME}{MF}$$

$$\Rightarrow \triangle AME \sim \triangle MFE \text{ (c.g.c)} \Rightarrow \widehat{MEA} = \widehat{FEM}.$$

Suy ra $$MH = MK$$; vì $$MH$$ không đổi nên $$MK$$ không đổi.

Vậy $$EF$$ luôn tiếp xúc với đường tròn $$(M; MH)$$ cố định.
