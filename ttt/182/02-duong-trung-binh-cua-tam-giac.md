---
layout: ttt_article
title: "Đường trung bình của tam giác"
issue: "182"
section: "Dành cho học sinh lớp 6 & 7"
author: "Thái Nhật Phượng (GV. THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
pages: "2–3"
order: 20
---

*Một số bài toán hình học lớp 7 có sử dụng các kiến thức về đường trung bình của tam giác. Các em học sinh giỏi lớp 7 phải chứng minh bổ đề đó trước khi sử dụng. Bài viết này trình bày các kiến thức về đường trung bình của tam giác và một số bài toán vận dụng.*

**Định nghĩa.** *Đường trung bình của tam giác là đoạn thẳng nối trung điểm hai cạnh của tam giác đó.*

**Bổ đề.** Đường trung bình của tam giác song song và bằng nửa cạnh thứ ba của tam giác đó.

**Chứng minh.** Xét tam giác $$ABC$$ có $$M, N$$ thứ tự là trung điểm của $$AB, AC$$. Ta sẽ chứng minh $$MN \parallel BC$$ và $$MN = \frac{BC}{2}$$.

*Cách 1.* Vẽ $$MN' \parallel BC$$ ($$N'$$ thuộc $$AC$$), vẽ $$N'D \parallel AB$$ ($$D$$ thuộc $$BC$$).

<figure class="ttt-figure">
  <img src="/public/ttt/182/figures/02-duong-trung-binh-cua-tam-giac-fig1.svg" alt="Hình vẽ minh họa Cách 1 chứng minh Bổ đề đường trung bình của tam giác" />
  <figcaption>Hình vẽ Cách 1</figcaption>
</figure>

Ta có $$\triangle BDN' = \triangle N'MB$$ (g.c.g).

Suy ra $$DN' = MB = MA$$ và $$BD = N'M$$. (1)

Từ đó có $$\triangle AMN' = \triangle N'DC$$ (g.c.g).

Suy ra $$MN' = DC$$ và $$N'A = N'C$$. (2)

Do đó $$N'$$ trùng với $$N$$, từ đó $$MN \parallel BC$$.

Từ (1) và (2) suy ra $$BD = MN = DC$$ hay $$MN = \frac{BC}{2}$$.

*Cách 2.* Trên tia đối của tia $$NM$$ lấy điểm $$D$$ sao cho $$ND = NM$$.

<figure class="ttt-figure">
  <img src="/public/ttt/182/figures/02-duong-trung-binh-cua-tam-giac-fig2.svg" alt="Hình vẽ minh họa Cách 2 chứng minh Bổ đề đường trung bình của tam giác" />
  <figcaption>Hình vẽ Cách 2</figcaption>
</figure>

Ta có $$\triangle CND = \triangle ANM$$ (c.g.c).

Suy ra $$CD = AM = BM$$ và $$\widehat{NCD} = \widehat{A}$$.

Do đó $$AB \parallel CD$$.

Ta lại có $$\triangle BMC = \triangle DCM$$ (c.g.c).

Suy ra $$BC = DM$$ và $$\widehat{MCB} = \widehat{NMC}$$.

Do đó $$MN \parallel BC$$ và $$MN = \frac{BC}{2}$$.

*Cách 3.* Kẻ $$AH, BI, CK$$ cùng vuông góc với $$MN$$ ($$H, I, K$$ đều thuộc $$MN$$).

<figure class="ttt-figure">
  <img src="/public/ttt/182/figures/02-duong-trung-binh-cua-tam-giac-fig3.svg" alt="Hình vẽ minh họa Cách 3 chứng minh Bổ đề đường trung bình của tam giác" />
  <figcaption>Hình vẽ Cách 3</figcaption>
</figure>

Dễ dàng chứng minh $$\triangle BIM = \triangle AHM$$; $$\triangle AHN = \triangle CKN$$.

Suy ra $$BI = AH = CK$$ và $$IM = HM$$; $$HN = KN$$.

Do đó $$MN = \frac{BC}{2}$$. Từ đó $$\triangle BIK = \triangle KCB$$.

Suy ra $$\widehat{BKI} = \widehat{KBC}$$ và $$IK = BC$$.

Do đó $$MN \parallel BC$$.

*Cách 4.* Gọi $$H, D, E$$ thứ tự là hình chiếu vuông góc của $$A, M, N$$ trên $$BC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/182/figures/02-duong-trung-binh-cua-tam-giac-fig4.svg" alt="Hình vẽ minh họa Cách 4 chứng minh Bổ đề đường trung bình của tam giác" />
  <figcaption>Hình vẽ Cách 4</figcaption>
</figure>

Gọi $$M, N$$ thứ tự là trung điểm của cạnh huyền các tam giác vuông $$AHB, AHC$$ thì $$MH = MA = MB$$; $$NH = NA = NC$$.

Suy ra $$MN$$ là đường trung trực của $$AH$$, từ đó $$MN \perp AH$$.

Mà $$BC \perp AH$$. Do đó $$MN \parallel BC$$.

Các tam giác cân $$BMH, CNH$$ có $$MD \perp BH$$; $$NE \perp HC$$ nên $$DB = DH$$; $$EH = EC$$.

Suy ra $$DE = \frac{BC}{2}$$.

Mặt khác $$\triangle DMN = \triangle NED$$ (g.c.g).

Do đó $$MN = ED = \frac{BC}{2}$$.

**Bài toán 1.** Cho tam giác nhọn $$ABC$$ có đường trung tuyến $$AM$$, đường cao $$BH$$. Qua $$A$$ kẻ đường thẳng vuông góc với $$AM$$ cắt $$BH$$ tại $$D$$. Trên tia đối của tia $$AD$$ lấy điểm $$E$$ sao cho $$AE = AD$$. Chứng minh rằng $$CE \perp AB$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/182/figures/02-duong-trung-binh-cua-tam-giac-fig5.svg" alt="Hình vẽ minh họa Bài toán 1" />
  <figcaption>Hình vẽ Bài toán 1</figcaption>
</figure>

Trên tia đối của tia $$AB$$ lấy điểm $$F$$ sao cho $$AF = AB$$. Theo Bổ đề thì $$AM$$ là đường trung bình của $$\triangle BCF$$ nên $$AM \parallel CF$$, mà $$EA \perp AM$$ nên $$EA \perp CF$$. (1)

Ta có $$\triangle AEF = \triangle ADB$$ (c.g.c).

Suy ra $$\widehat{AEF} = \widehat{ADB}$$.

Do đó $$EF \parallel BD$$, mà $$CA \perp BD$$ nên $$CA \perp EF$$. (2)

Từ (1) và (2) suy ra $$A$$ là trực tâm của tam giác $$CEF$$.

Vậy $$FA \perp CE$$ hay $$CE \perp AB$$.

**Bài toán 2.** Cho tam giác $$ABC$$ vuông tại $$A$$. Vẽ tam giác đều $$ABD$$ ($$C$$ và $$D$$ nằm khác phía đối với $$AB$$). Gọi $$H$$ là hình chiếu của $$C$$ trên $$BD$$, $$M$$ là trung điểm của $$BC$$. Hãy so sánh $$CH$$ và $$DM$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/182/figures/02-duong-trung-binh-cua-tam-giac-fig6.svg" alt="Hình vẽ minh họa Bài toán 2" />
  <figcaption>Hình vẽ Bài toán 2</figcaption>
</figure>

Gọi $$K$$ là trung điểm của $$BH$$, kết hợp với $$M$$ là trung điểm của $$BC$$, theo Bổ đề, ta có $$MK$$ là đường trung bình của $$\triangle BHC$$, do đó $$MK \parallel CH$$ và $$MK = \frac{CH}{2}$$. (1)

Mà $$CH \perp DH$$ nên $$MK \perp DH$$.

Vì $$\triangle ABC$$ vuông tại $$A$$ có $$MB = MC$$ nên $$MA = MB$$.

Do đó $$\triangle MAD = \triangle MBD$$ (c.c.c).

Suy ra $$\widehat{ADM} = \widehat{BDM}$$.

Vì $$\triangle MKD$$ vuông tại $$K$$ có $$\widehat{KDM} = 30^\circ$$ nên $$MK = \frac{DM}{2}$$. (2)

Từ (1) và (2) suy ra $$CH = DM$$.

## Bài tập vận dụng

**Bài 1.** Cho $$\triangle ABC$$ ($$AB < AC$$). Trên cạnh $$AB, AC$$ thứ tự lấy các điểm $$D, E$$ sao cho $$BD = CE$$. Gọi $$M, N$$ thứ tự là trung điểm của $$DE, BC$$. Chứng minh rằng $$MN$$ song song với tia phân giác của góc $$BAC$$.

**Bài 2.** Cho $$\triangle ABC$$ có $$BC = 2AB$$. Lấy điểm $$D$$ trên cạnh $$BC$$ sao cho $$BD = \frac{AB}{2}$$. Chứng minh rằng $$AC = 2AD$$.

**Bài 3.** Cho $$\triangle ABC$$. Gọi $$M, N$$ thứ tự là trung điểm của $$AB, AC$$. Gọi $$D, E$$ thứ tự là trung điểm của $$MB, NC$$. Đường thẳng qua $$D$$ vuông góc với $$BN$$ cắt đường thẳng qua $$E$$ vuông góc với $$CM$$ tại $$F$$. Chứng minh rằng $$\triangle BFC$$ cân.
