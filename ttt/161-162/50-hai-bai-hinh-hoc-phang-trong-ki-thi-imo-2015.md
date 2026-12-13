---
layout: ttt_article
title: "Hai bài hình học phẳng trong kì thi IMO 2015"
slug: "hai-bai-hinh-hoc-phang-trong-ki-thi-imo-2015"
issue: "161-162"
month: 9
year: 2016
order: 500
pages: "50–51"
magazine_pages: "50–51"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Nguyễn Bá Đang (Hà Nội)"
lang: vi
permalink: /ttt/161-162/hai-bai-hinh-hoc-phang-trong-ki-thi-imo-2015/
---

*Bài viết này chúng tôi xin giới thiệu lời giải hai bài hình học phẳng trong kì thi IMO 2015 chỉ dùng kiến thức ở Trung học cơ sở.*

**Bài toán 1.** Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$, đường tròn $$(A)$$ cắt cạnh $$BC$$ tại $$D$$ và $$E$$ ($$B, D, E, C$$ theo thứ tự đó trên đường thẳng $$BC$$) và cắt đường tròn $$(O)$$ tại $$F$$ và $$G$$ ($$F, B, C, G$$ theo thứ tự đó trên đường tròn). Đường tròn ngoại tiếp $$\triangle FBD$$ cắt cạnh $$AB$$ tại $$K$$, đường tròn ngoại tiếp $$\triangle ECG$$ cắt cạnh $$AC$$ tại $$L$$. Các đường thẳng $$FK$$ và $$GL$$ cắt nhau tại $$X$$. Chứng minh rằng $$X$$ nằm trên đường thẳng $$AO$$. *(Hy Lạp đề nghị)*

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/161-162/figures/hai-bai-hinh-hoc-phang-trong-ki-thi-imo-2015-fig1.svg" alt="Hình vẽ Bài toán 1 IMO 2015: Tam giác ABC nội tiếp đường tròn (O) và giao điểm X nằm trên AO">
  <figcaption>Hình vẽ Bài toán 1 (IMO 2015)</figcaption>
</figure>

Ta có tứ giác $$FDEG$$ nội tiếp và $$AF = AG$$.

Suy ra $$\widehat{GEC} = 180^\circ - \widehat{GED} = \widehat{GFD}$$.

Gọi $$I$$ là giao điểm của $$FG$$ và $$AC$$.

Xét đường tròn $$(O)$$ ta có

$$\widehat{AIF} = \frac{1}{2}(\text{sđ }\widehat{AF} + \text{sđ }\widehat{GC}) = \frac{1}{2}(\text{sđ }\widehat{AG} + \text{sđ }\widehat{GC}) = \frac{1}{2}\text{sđ }\widehat{AC} = \widehat{ABC}. \qquad (1)$$

Vì các tứ giác $$BFKD$$ và $$ECGL$$ nội tiếp nên $$\widehat{ABC} = \widehat{KFD}$$; $$\widehat{GLC} = \widehat{GEC}$$.

Từ $$(1)$$ ta có

$$\widehat{LGF} = \widehat{LGI} = \widehat{LIF} - \widehat{GLC} = \widehat{ABC} - \widehat{GEC} = \widehat{ABC} - \widehat{GFD}$$

$$\Rightarrow \widehat{LGF} = \widehat{ABC} - (\widehat{KFD} - \widehat{KFG}) = \widehat{ABC} - \widehat{KBD} + \widehat{KFG} = \widehat{KFG}.$$

Suy ra $$\triangle XFG$$ cân tại $$X$$, mà $$\triangle AFG$$ cân tại $$A$$.

Do đó $$A, X, O$$ thẳng hàng.

Vậy $$X$$ thuộc đường thẳng $$AO$$.

**Bình luận.** *Bài này là bài dễ của ngày thi thứ hai, chỉ cần sử dụng kiến thức về góc nội tiếp và tứ giác nội tiếp, không cần vẽ thêm các đường phụ.*

**Bài toán 2.** Cho tam giác nhọn $$ABC$$ ($$AB > AC$$). Gọi $$(O)$$ là đường tròn ngoại tiếp tam giác, $$H$$ là trực tâm tam giác, $$F$$ là hình chiếu vuông góc của $$A$$ trên $$BC$$, $$M$$ là trung điểm $$BC$$, $$Q$$ và $$K$$ trên $$(O)$$ thỏa mãn $$\widehat{HQA} = 90^\circ$$ và $$\widehat{HKQ} = 90^\circ$$ ($$A, B, C, K, Q$$ trên $$(O)$$ theo thứ tự đó). Chứng minh rằng đường tròn $$(HKQ)$$ và đường tròn $$(MFK)$$ tiếp xúc với nhau. *(Ukraine đề nghị)*

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/161-162/figures/hai-bai-hinh-hoc-phang-trong-ki-thi-imo-2015-fig2.svg" alt="Hình vẽ Bài toán 2 IMO 2015: Đường tròn (HKQ) và đường tròn (MFK) tiếp xúc nhau">
  <figcaption>Hình vẽ Bài toán 2 (IMO 2015)</figcaption>
</figure>

Kéo dài $$AO$$ cắt đường tròn $$(O)$$ tại $$D$$, $$AH$$ kéo dài cắt đường tròn $$(O)$$ tại $$E$$. Suy ra $$AD$$ là đường kính của đường tròn $$(O)$$, từ đó $$\widehat{AQD} = 90^\circ$$.

Mà $$\widehat{AQH} = 90^\circ$$. Suy ra $$D, H, Q$$ thẳng hàng.

Gọi $$G$$ là giao điểm của $$QD$$ và $$BC$$, vì $$\triangle ABC$$ nhọn nên $$H$$ và $$E$$ đối xứng với nhau qua $$BC$$.

Do đó $$FH = FE$$, từ đó $$HC = CE$$.

Ta có $$AF \perp BC$$ và $$DE \perp AE$$ nên $$DE \parallel BC$$, từ đó $$BD = CE = CH$$, suy ra $$\triangle GBD = \triangle GCH$$.

Vì $$GB = GC$$ nên $$G \equiv M$$, suy ra $$Q, H, M, D$$ thẳng hàng. Kẻ đường kính $$QP$$ của đường tròn $$(O)$$, ta có $$\widehat{PKQ} = 90^\circ$$. Mặt khác $$\widehat{HKQ} = 90^\circ$$.

Suy ra $$P, H, K$$ thẳng hàng.

Xét đường tròn $$(O)$$ ta có

$$\widehat{PKE} = \widehat{PQE} = \widehat{OQE} = 90^\circ - \frac{1}{2}\widehat{QOE} = 90^\circ - \widehat{QBE}.$$

$$\widehat{QMC} = \widehat{EMC} = \frac{1}{2}(\text{sđ }\widehat{QC} + \text{sđ }\widehat{BD}) = \frac{1}{2}(\text{sđ }\widehat{QC} + \text{sđ }\widehat{CE}) = \frac{1}{2}\text{sđ }\widehat{QE} = \widehat{QBE}.$$

Mặt khác

$$\widehat{MHE} = 90^\circ - \widehat{QMC} = 90^\circ - \widehat{QBE} \Rightarrow \widehat{PKE} = \widehat{MHE}.$$

Suy ra $$DQ$$ là tiếp tuyến của đường tròn ngoại tiếp $$\triangle KHE$$ tại $$H$$.

Gọi $$I$$ là giao điểm của đường thẳng vuông góc với $$HQ$$ tại $$H$$ và đường thẳng $$BC$$.

Vì các đường trung trực của $$HK$$ và $$HE$$ cắt nhau tại $$I$$ trên $$BC$$ nên $$IK = IH = IE$$, từ đó $$I$$ là tâm đường tròn ngoại tiếp $$\triangle KHE$$.

Ta có $$IF \cdot IM = IH^2 = IK^2$$ (vì $$IH \perp HG$$ và $$HF \perp IG$$), suy ra $$IK$$ là tiếp tuyến đường tròn ngoại tiếp $$\triangle MFK$$. Mặt khác $$IH$$ là tiếp tuyến của đường tròn ngoại tiếp $$\triangle HKQ$$ có đường kính $$QH$$, suy ra $$IK$$ là tiếp tuyến của đường tròn ngoại tiếp $$\triangle HKQ$$.

Vậy đường tròn $$(HKQ)$$ và đường tròn $$(MFK)$$ tiếp xúc nhau.

**Bình luận.** *Bài này được ban tổ chức xếp là bài khó của ngày thi thứ nhất, phổ điểm cho thấy các thí sinh đạt điểm rất thấp ở bài này. Để giải quyết bài toán này ta tìm một đường thẳng tiếp xúc với cả hai đường tròn làm cầu nối để chứng minh hai đường tròn tiếp xúc với nhau.*
