---
layout: ttt_article
title: "Một góc nhìn về bài hình học VMO 2015"
slug: "mot-goc-nhin-ve-bai-hinh-hoc-vmo-2015"
issue: "147-148"
order: 60
pages: "6-7"
section: "Học ra sao? Giải toán thế nào?"
author: "Nguyễn Bá Đang"
lang: vi
permalink: /ttt/147-148/mot-goc-nhin-ve-bai-hinh-hoc-vmo-2015/
---

*Nguyễn Bá Đang (Hà Nội)*

*Kì thi học sinh giỏi toán quốc gia (VMO) năm 2015, khác với năm trước chỉ có một bài hình học phẳng. Bài toán này không quá khó, tuy nhiên việc vẽ hình rất rắc rối. Chúng ta sẽ phân tích các bài toán quen thuộc trong chương trình lớp 8 và lớp 9 để đi đến lời giải bài toán trên.*

**Bài toán 1.** Cho đường tròn $$(O)$$ và dây $$AB$$, hai điểm $$M, N$$ trên $$AB$$. Dựng đường tròn qua $$M$$ và $$N$$ đồng thời tiếp xúc với đường tròn $$(O)$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/mot-goc-nhin-ve-bai-hinh-hoc-vmo-2015-fig1.svg" alt="Hình vẽ dựng đường tròn qua M, N tiếp xúc với đường tròn (O)">
  <figcaption>Hình vẽ minh họa Bài toán 1: hai đường tròn \((O_1)\) và \((O_2)\) qua \(M, N\) tiếp xúc với \((O)\).</figcaption>
</figure>

*Phân tích.* Giả sử đường tròn $$(O_1)$$ qua $$M$$ và $$N$$ đồng thời tiếp xúc với đường tròn $$(O)$$ tại $$P$$. Từ $$P$$ kẻ tiếp tuyến với $$(O)$$ cắt $$AB$$ tại $$S$$.

Ta có $$\widehat{SPA} = \widehat{PBA}$$ nên $$\triangle SPA \sim \triangle SBP$$ (g.g)

$$\Rightarrow \frac{SP}{SA} = \frac{SB}{SP} \Rightarrow SP^2 = SA \cdot SB.$$

Tương tự $$SP^2 = SM \cdot SN \Rightarrow SA \cdot SB = SM \cdot SN$$

$$\Rightarrow SA(SA + AB) = (SA + AM)(SA + AN)$$

$$\Rightarrow SA(AB - AM - AN) = AM \cdot AN \Rightarrow SA = \frac{AM \cdot AN}{MB - AN}.$$

Do đó ta xác định được điểm $$S$$. Từ đó xác định được điểm $$P$$. Mà đường tròn $$(O_1)$$ đi qua $$M, N$$. Suy ra $$O_1$$ là giao điểm của đường trung trực của $$MN$$ với $$PO$$.

*Cách dựng.*

- Dựng điểm $$S$$ trên tia đối của tia $$AB$$ sao cho $$SA = \frac{AN \cdot AM}{MB - AN}$$.
- Dựng đường tròn đường kính $$SO$$ cắt đường tròn $$(O)$$ tại $$P$$.
- Dựng đoạn thẳng $$PO$$.
- Dựng đường vuông với $$MN$$ tại trung điểm $$I$$ của $$MN$$ cắt $$PO$$ tại $$O_1$$.
- Dựng đường tròn $$(O_1, O_1P)$$ là đường tròn cần dựng.

*Chứng minh.* Bạn đọc tự chứng minh.

*Biện luận.*

- Đường tròn đường kính $$SO$$ cắt đường tròn $$(O)$$ tại $$P$$ và $$Q$$.
- Bài toán có hai nghiệm hình.

**Bài toán 2.** Cho đường tròn $$(O)$$ có dây $$AB$$. Hai điểm $$M, N$$ thay đổi trên đoạn thẳng $$AB$$, đường tròn $$(O_1)$$ đi qua $$M, N$$ đồng thời tiếp xúc với đường tròn $$(O)$$ tại $$P$$. Chứng minh rằng phân giác của $$\widehat{MPN}$$ luôn đi qua một điểm cố định.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/mot-goc-nhin-ve-bai-hinh-hoc-vmo-2015-fig2.svg" alt="Hình vẽ minh họa Bài toán 2 với điểm E là điểm chính giữa cung AB">
  <figcaption>Hình vẽ minh họa Bài toán 2: đường phân giác \(PE\) của \(\widehat{MPN}\) đi qua điểm cố định \(E\).</figcaption>
</figure>

Gọi $$E$$ là điểm giữa của $$\wideparen{AB}$$. Ta có $$\wideparen{AE} = \wideparen{EB}$$ nên $$\widehat{APE} = \widehat{EPB}$$. Suy ra $$PE$$ là phân giác của $$\widehat{APB}$$.

Dựng tiếp tuyến của $$(O)$$ tại $$P$$ cắt $$AB$$ tại $$S$$. Suy ra $$SP$$ là tiếp tuyến chung của các đường tròn $$(O)$$ và $$(O_1)$$.

Do đó $$\widehat{PBA} = \widehat{SPA}$$ và $$\widehat{SPM} = \widehat{PNM}$$.

Ta lại có:

$$\widehat{BPN} = \widehat{PNM} - \widehat{PBA} = \widehat{SPM} - \widehat{SPA} = \widehat{APM} \Rightarrow \widehat{NPE} = \widehat{MPE}.$$

Suy ra $$PE$$ là phân giác của $$\widehat{MPN}$$. Vậy đường phân giác của $$\widehat{MPN}$$ luôn đi qua điểm cố định $$E$$.

**Bài toán 3.** Cho đường tròn $$(O)$$ và hai điểm $$B, C$$ cố định trên $$(O)$$ ($$BC$$ không là đường kính). Một điểm $$A$$ thay đổi trên $$(O)$$ sao cho tam giác $$ABC$$ nhọn. $$E$$ và $$F$$ lần lượt là chân đường cao kẻ từ $$B$$ và $$C$$ của $$\triangle ABC$$. Đường tròn $$(I)$$ thay đổi đi qua $$E, F$$.

a) Giả sử $$(I)$$ tiếp xúc với $$BC$$ tại $$D$$. Chứng minh rằng $$\frac{DB}{DC} = \sqrt{\frac{\cot B}{\cot C}}$$.

b) Giả sử $$(I)$$ cắt cạnh $$BC$$ tại $$M, N$$. Gọi $$H$$ là trực tâm của tam giác $$ABC$$ và $$P, Q$$ là giao điểm của đường tròn $$(I)$$ với đường tròn ngoại tiếp tam giác $$HBC$$. Đường tròn $$(K)$$ qua $$P, Q$$ tiếp xúc với $$(O)$$ tại $$T$$ ($$T$$ và $$A$$ cùng thuộc nửa mặt phẳng bờ $$PQ$$). Chứng minh rằng đường phân giác trong của $$\widehat{MTN}$$ đi qua một điểm cố định. *(VMO 2015)*

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/mot-goc-nhin-ve-bai-hinh-hoc-vmo-2015-fig3.svg" alt="Hình vẽ minh họa Bài toán 3 câu a">
  <figcaption>Hình vẽ minh họa Bài toán 3a: đường tròn \((I)\) qua \(E, F\) tiếp xúc với \(BC\) tại \(D\).</figcaption>
</figure>

a) Gọi $$K$$ và $$G$$ là giao điểm của $$BE$$ và $$CF$$ với đường tròn $$(I)$$.

Ta có $$BD^2 = BK \cdot BE$$ và $$CD^2 = CG \cdot CF$$.

Vì $$E, F, K, G$$ thuộc đường tròn $$(I)$$ nên $$\widehat{FKE} = \widehat{FGE} \Rightarrow \widehat{BKF} = \widehat{CGE}$$.

Mà $$BE \perp AC, CF \perp AB \Rightarrow \widehat{FBK} = \widehat{ECG} \Rightarrow \triangle BKF \sim \triangle CGE$$ (g.g)

$$\Rightarrow \frac{BK}{BF} = \frac{CG}{CE} \Rightarrow BK \cdot CE = CG \cdot BF.$$

Do đó:

$$\frac{DB^2}{DC^2} = \frac{BK \cdot BE}{CG \cdot CF} = \frac{BF \cdot BE}{CE \cdot CF} = \frac{\cot B}{\cot C}.$$

Suy ra $$\frac{DB}{DC} = \sqrt{\frac{\cot B}{\cot C}}$$.

b)

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/mot-goc-nhin-ve-bai-hinh-hoc-vmo-2015-fig4.svg" alt="Hình vẽ minh họa Bài toán 3 câu b">
  <figcaption>Hình vẽ minh họa Bài toán 3b (VMO 2015): phân giác trong của \(\widehat{MTN}\) đi qua điểm cố định \(L\).</figcaption>
</figure>

Gọi $$S$$ là giao điểm của $$PQ$$ và $$BC$$. Ta có $$SM \cdot SN = SP \cdot SQ$$.

Ta có $$ST^2 = SP \cdot SQ \Rightarrow ST^2 = SM \cdot SN$$.

Áp dụng kết quả bài toán 2 ta suy ra đường phân giác của $$\widehat{MTN}$$ luôn đi qua điểm cố định $$L$$ là trung điểm của $$\wideparen{BC}$$.
