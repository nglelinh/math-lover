---
layout: ttt_article
title: "Mở rộng một số bài toán trong kì thi vào lớp 10 THPT, năm 2025"
issue: "272-273"
section: "Giải toán thế nào?"
author: "Nguyễn Viết Chương (Hà Tĩnh)"
pages: "15–18"
order: 150
month: 11
year: 2025
lang: vi
permalink: /ttt/272-273/15-mo-rong-mot-so-bai-toan-trong-ki-thi-vao-lop-10-thpt-nam-2025/
---

**NGUYỄN VIẾT CHƯƠNG** *(Hà Tĩnh)*

Trong kì thi tuyển sinh năm 2025, có rất nhiều bài toán hay với những ý tưởng đẹp. Bài viết này tác giả xin tổng hợp lại một số bài toán và hướng mở rộng cho các bài toán đó.

**Bài toán 1.** Cho tam giác $$ABC$$ ($$AB < AC$$) nội tiếp đường tròn $$(O)$$. Tiếp tuyến tại $$A$$ của đường tròn $$(O)$$ cắt $$BC$$ tại $$D$$. Từ điểm $$E$$ trên $$AD$$ kẻ đường thẳng song song với $$AC$$, đường thẳng này cắt đường thẳng qua $$A$$ và vuông góc với $$OD$$ tại $$F$$. Chứng minh rằng đường thẳng $$AB$$ đi qua trung điểm của đoạn thẳng $$EF$$.

**Lời giải.** Gọi $$H$$, $$R$$ theo thứ tự là giao điểm của $$AF$$ với $$OD$$ và đường tròn $$(O)$$, $$K$$ là giao điểm của $$AB$$ với $$EF$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/mo-rong-mot-so-bai-toan-trong-ki-thi-vao-lop-10-thpt-nam-2025-fig1.svg" alt="Hình minh họa Bài toán 1">
  <figcaption>Hình 1 — Minh họa Bài toán 1.</figcaption>
</figure>

Ta có $$OH \cdot OD = OA^2 = OC^2$$, suy ra các tam giác $$OHC$$ và $$OCD$$ đồng dạng nên $$\widehat{OHC} = \widehat{OCD}$$.

Từ đó ta có

$$
\widehat{HAC} + \widehat{HCA} = \widehat{RHC} = 90^\circ - \widehat{OHC} = 90^\circ - \widehat{OCD} = 90^\circ - \dfrac{180^\circ - \widehat{BOC}}{2} = \dfrac{\widehat{BOC}}{2} = \widehat{BAC} = \widehat{BAH} + \widehat{HAC},
$$

suy ra $$\widehat{HCA} = \widehat{BAH}$$. Kết hợp với $$\widehat{HAC} = \widehat{AFK}$$ (do $$EF \parallel AC$$), suy ra các tam giác $$HAC$$ và $$KFA$$ đồng dạng nên

$$
\dfrac{HA}{KF} = \dfrac{AC}{FA}. \quad (1)
$$

Lại do các tam giác $$ACR$$ và $$FAE$$ đồng dạng nên

$$
\dfrac{AC}{FA} = \dfrac{AR}{FE}. \quad (2)
$$

Từ (1) và (2) suy ra $$\dfrac{HA}{KF} = \dfrac{AR}{FE} = \dfrac{2HA}{FE}$$, suy ra $$FE = 2KF$$, dẫn đến $$KE = KF$$.

**Nhận xét.** Mấu chốt của bài toán là khai thác yếu tố tiếp tuyến và song song để nhận ra hai cặp tam giác đồng dạng, từ đó liên hệ tỉ số $$AR : AH = 2 : 1$$. Việc chứng minh trung điểm trở nên tự nhiên nhờ cấu trúc đồng dạng này.

**Bài toán 2.** Cho tứ giác $$ABCD$$ nội tiếp đường tròn $$(O)$$. Tiếp tuyến tại $$C$$ của đường tròn $$(O)$$ cắt đường thẳng $$AB$$ tại điểm $$M$$. Đường thẳng $$MD$$ cắt đường tròn $$(O)$$ tại điểm $$N$$ ($$N$$ khác $$D$$). Gọi $$I$$ là giao điểm của $$AC$$ và $$BD$$. Chứng minh rằng $$AN$$, $$BC$$, $$IM$$ đồng quy.

**Lời giải.** Gọi $$K$$, $$L$$ theo thứ tự là giao điểm của $$IM$$ với $$BC$$ và đường tròn $$(AID)$$. Ta đi chứng minh ba điểm $$A$$, $$K$$, $$N$$ thẳng hàng.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/mo-rong-mot-so-bai-toan-trong-ki-thi-vao-lop-10-thpt-nam-2025-fig2.svg" alt="Hình minh họa Bài toán 2">
  <figcaption>Hình 2 — Minh họa Bài toán 2.</figcaption>
</figure>

Ta có $$\widehat{ALK} = \widehat{ALI} = \widehat{ADI} = \widehat{ADB} = \widehat{ACB} = \widehat{ACK}$$, suy ra tứ giác $$ALCK$$ nội tiếp nên $$\widehat{KAC} = \widehat{KLC}$$. (1)

Lại có $$\widehat{MLD} = \widehat{ILD} = \widehat{IAD} = \widehat{CAD} = \widehat{DCx}$$, suy ra tứ giác $$MLDC$$ nội tiếp nên $$\widehat{MLC} = \widehat{MDC} = \widehat{NDC} = \widehat{NAC}$$. (2)

Từ (1) và (2) suy ra $$\widehat{KAC} = \widehat{NAC}$$ nên tia $$AK$$ trùng với tia $$AN$$, tức ba điểm $$A$$, $$K$$, $$N$$ thẳng hàng.

**Nhận xét.** Điểm mở đầu quan trọng là tìm ra hai tứ giác nội tiếp $$ALCK$$ và $$MLDC$$. Khai thác các góc bằng nhau trong hai tứ giác này giúp chứng minh ba điểm $$A$$, $$K$$, $$N$$ thẳng hàng - một ý tưởng quen thuộc kiểu Pascan rút gọn.

**Bài toán 3.** Cho hình bình hành $$ABCD$$ có điểm $$P$$ thuộc cạnh $$AB$$ ($$P$$ khác $$A$$ và $$B$$). Gọi $$J$$, $$L$$ theo thứ tự là tâm đường tròn nội tiếp các tam giác $$PAD$$ và $$PBC$$. Gọi $$H$$, $$K$$ theo thứ tự là trực tâm của các tam giác $$PJD$$ và $$PLC$$. Đường tròn nội tiếp của tam giác $$PCD$$ tiếp xúc với $$CD$$ tại $$E$$. Lấy điểm $$F$$ thuộc đoạn $$CD$$ sao cho $$CF = DE$$. Chứng minh rằng tam giác $$HFK$$ vuông tại $$F$$.

**Lời giải.** Ta kí hiệu các điểm như hình vẽ.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/mo-rong-mot-so-bai-toan-trong-ki-thi-vao-lop-10-thpt-nam-2025-fig3.svg" alt="Hình minh họa Bài toán 3">
  <figcaption>Hình 3 — Minh họa Bài toán 3.</figcaption>
</figure>

Ta có $$\widehat{MPD} = \dfrac{1}{2}\widehat{APD} = \dfrac{1}{2}\widehat{PDC} = \widehat{PDI}$$, suy ra $$MP \parallel DI$$, kéo theo $$DI \perp DH$$.

Tương tự ta cũng có $$CI \perp CK$$.

Gọi $$Q$$ là giao điểm của $$DH$$ và $$CK$$ thì $$Q$$ là tâm đường tròn bàng tiếp góc $$P$$ của tam giác $$PCD$$.

Gọi $$X$$, $$Y$$, $$F'$$ theo thứ tự là hình chiếu vuông góc của $$Q$$ trên $$PD$$, $$PC$$, $$CD$$, khi đó ta có

$$
CF' = CY = PY - PC = PX - PC = PD + DF' - PC = PD + CD - CF' - PC.
$$

Suy ra $$CF' = \dfrac{PD + CD - PC}{2} = DE = CF$$ nên $$F' \equiv F$$.

Các tam giác $$DFQ$$ và $$DMP$$ đồng dạng nên $$\dfrac{DF}{DM} = \dfrac{DQ}{DP}$$, kết hợp với $$\widehat{MDF} = \widehat{PDQ}$$ suy ra các tam giác $$MDF$$ và $$PDQ$$ đồng dạng, dẫn đến $$\widehat{DMF} = \widehat{DPQ} = \dfrac{1}{2}\widehat{DPC}$$.

Tương tự ta cũng có $$\widehat{CNF} = \dfrac{1}{2}\widehat{DPC}$$.

Do đó $$\widehat{DMF} = \widehat{CNF}$$, kéo theo $$\widehat{HMF} = \widehat{KNF}$$. (1)

Các tam giác $$MDF$$ và $$PDQ$$ đồng dạng nên $$\widehat{DFM} = \widehat{DQP}$$.

Tứ giác $$DICQ$$ nội tiếp nên $$\widehat{DQP} = \widehat{DCI}$$.

Do đó $$\widehat{DFM} = \widehat{DCI}$$, suy ra $$MF \parallel IC \parallel PN$$.

Tương tự thì $$NF \parallel PM$$.

Từ đó suy ra tứ giác $$MPNF$$ là hình bình hành nên $$PN = MF$$, $$MP = FN$$.

Lại có

$$
\widehat{PKN} = \widehat{LPC} + \widehat{LCP} = \dfrac{1}{2}\widehat{BPC} + \dfrac{1}{2}\widehat{BCP} = \dfrac{1}{2}\widehat{BCD} = \dfrac{1}{2}(180^\circ - \widehat{ADC}) = 90^\circ - \dfrac{1}{2}\widehat{ADC} = 90^\circ - \widehat{JDI} = \widehat{JPH},
$$

suy ra các tam giác $$HMP$$ và $$PNK$$ đồng dạng nên $$\dfrac{HM}{PN} = \dfrac{MP}{NK}$$ hay $$\dfrac{HM}{MF} = \dfrac{FN}{NK}$$. (2)

Từ (1) và (2) suy ra các tam giác $$HMF$$ và $$FNK$$ đồng dạng nên $$\widehat{MHF} = \widehat{NFK}$$.

Từ đó ta có $$\widehat{HFK} = \widehat{MFN} - \widehat{MFH} - \widehat{NFK} = \widehat{MPN} - \widehat{MFH} - \widehat{MHF} = \widehat{tMF} - \widehat{DMF} = \widehat{tMD} = 90^\circ$$.

Điều đó có nghĩa là tam giác $$HFK$$ vuông tại $$F$$.

**Nhận xét.** Cách nhìn quyết định là nhận ra $$Q$$ là tâm đường tròn bàng tiếp và $$F$$ là hình chiếu của $$Q$$ trên $$CD$$. Từ đó suy ra $$MPNF$$ là hình bình hành và các tam giác $$HMF$$, $$FNK$$ đồng dạng, dẫn đến vuông góc tại $$F$$.

**Bài toán 4.** Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$. Một đường tròn $$(J)$$ bất kì đi qua $$B$$, $$C$$ cắt $$AC$$, $$AB$$ lần lượt tại $$E$$, $$F$$. Gọi $$P$$, $$Q$$ theo thứ tự là các điểm đối xứng với $$O$$ qua $$CF$$, $$BE$$. Các điểm $$M$$, $$N$$ theo thứ tự là trung điểm của $$BC$$, $$PQ$$. Chứng minh rằng $$MN$$ vuông góc với $$EF$$.

**Lời giải.** Gọi $$G$$ là giao điểm của $$OQ$$ và $$BE$$, $$H$$ là giao điểm của $$OP$$ và $$CF$$; $$K$$, $$L$$ theo thứ tự là giao điểm thứ hai của đường tròn $$(O)$$ với $$BE$$, $$CF$$; $$I$$ là trung điểm của $$KL$$, $$J$$ là trung điểm của $$GH$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/mo-rong-mot-so-bai-toan-trong-ki-thi-vao-lop-10-thpt-nam-2025-fig4.svg" alt="Hình minh họa Bài toán 4">
  <figcaption>Hình 4 — Minh họa Bài toán 4.</figcaption>
</figure>

Ta có $$IG = \dfrac{1}{2}LB = HM$$ và $$IG \parallel LB \parallel HM$$ nên tứ giác $$IGMH$$ là hình bình hành, suy ra $$J$$ là trung điểm của $$IM$$.

Tứ giác $$GNHO$$ là hình bình hành nên $$J$$ là trung điểm của $$ON$$.

Từ đó suy ra tứ giác $$INMO$$ cũng là hình bình hành, do đó $$MN \parallel OI$$. (1)

Mặt khác, $$\widehat{EFC} = \widehat{EBC} = \widehat{KBC} = \widehat{KLC}$$ nên $$KL \parallel EF$$.

Chú ý rằng $$OI \perp KL$$ nên $$OI \perp EF$$. (2)

Từ (1) và (2) suy ra $$MN$$ vuông góc với $$EF$$.

**Nhận xét.** Bài toán dựa trên việc phát hiện các trung điểm để dựng nên chuỗi các hình bình hành. Từ các quan hệ song song $$MN \parallel OI$$ và vuông góc $$OI \perp EF$$, suy ra $$MN \perp EF$$ — một kết quả hình học gọn gàng.

**Bài toán 5.** Cho tam giác $$ABC$$ nhọn không cân nội tiếp đường tròn $$(O)$$. Trên các cạnh $$AC$$, $$AB$$ lần lượt lấy các điểm $$E$$, $$F$$ sao cho $$AE = AF$$. Lấy điểm $$H$$ trên cạnh $$BC$$ và điểm $$K$$ trên cung $$BC$$ không chứa $$A$$ sao cho $$\widehat{BAH} = \widehat{CAK}$$. $$KB$$, $$KC$$ cắt $$EF$$ theo thứ tự tại $$N$$, $$M$$. Các điểm $$J$$, $$L$$ thuộc $$BC$$ sao cho $$NJ \parallel AH \parallel ML$$. Gọi $$S$$ là giao điểm của $$JF$$ và $$LE$$, $$T$$ là điểm đối xứng với $$S$$ qua $$EF$$. Chứng minh ba điểm $$A$$, $$T$$, $$K$$ thẳng hàng.

**Lời giải.** Kẻ $$SD$$ và $$KG$$ song song với $$AH$$ ($$D$$ thuộc $$EF$$, $$G$$ thuộc $$BC$$). Qua $$K$$, kẻ đường thẳng song song với $$EF$$ cắt $$AB$$, $$AC$$ theo thứ tự tại $$P$$, $$Q$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/mo-rong-mot-so-bai-toan-trong-ki-thi-vao-lop-10-thpt-nam-2025-fig5.svg" alt="Hình minh họa Bài toán 5">
  <figcaption>Hình 5 — Minh họa Bài toán 5.</figcaption>
</figure>

Ta có $$\dfrac{FD}{FN} = \dfrac{SD}{NJ}$$, $$\dfrac{ED}{EM} = \dfrac{SD}{ML}$$, suy ra

$$
\dfrac{FD}{ED} = \dfrac{FN}{NJ} \cdot \dfrac{ML}{EM} = \dfrac{FN}{NB} \cdot \dfrac{NB}{NJ} \cdot \dfrac{ML}{MC} \cdot \dfrac{MC}{EM} = \dfrac{PK}{KB} \cdot \dfrac{KB}{KG} \cdot \dfrac{KG}{KC} \cdot \dfrac{KC}{KQ} = \dfrac{PK}{KQ}.
$$

Do đó ba điểm $$A$$, $$D$$, $$K$$ thẳng hàng.

Kẻ $$FR$$ song song với $$SE$$ ($$R$$ thuộc $$AH$$) và gọi $$X$$ là giao điểm của $$AH$$ với $$EF$$.

Dễ thấy các tam giác $$FXR$$ và $$EDS$$ đồng dạng nên $$\dfrac{FR}{ES} = \dfrac{FX}{ED} = 1$$, suy ra $$FR = ES$$, dẫn tới tứ giác $$FSER$$ là hình bình hành.

Gọi $$I$$ là trung điểm của $$EF$$ thì $$S$$ đối xứng với $$R$$ qua $$I$$, mà $$T$$ đối xứng với $$S$$ qua $$EF$$ nên $$T$$ đối xứng với $$R$$ qua $$AI$$, suy ra $$T$$ thuộc $$AK$$ hay ba điểm $$A$$, $$T$$, $$K$$ thẳng hàng.

**Nhận xét.** Tư duy chủ đạo là dựng hình bình hành $$FSER$$ để khai thác tính đối xứng do giả thiết $$AE = AF$$. Nhờ đó, điểm $$T$$ là điểm đối xứng của $$S$$ qua $$EF$$ nằm trên đường thẳng $$AK$$, hoàn tất chứng minh ba điểm thẳng hàng.
