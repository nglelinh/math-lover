---
layout: ttt_article
title: "Không cần vẽ thêm yếu tố phụ"
slug: "46-khong-can-ve-them-yeu-to-phu"
section: "Bạn đọc phát hiện"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
issue: "168-169"
month: 2
year: 2017
magazine_pages: "46–47"
lang: vi
permalink: /ttt/168-169/46-khong-can-ve-them-yeu-to-phu/
---

*Trong nhiều sách tham khảo, khi giải một số bài toán hình học đã vẽ thêm yếu tố phụ, nhưng học sinh thường không biết tại sao lại vẽ yếu tố phụ đó. Bây giờ chúng ta thử tìm tòi các cách giải bài toán đó mà không cần vẽ thêm yếu tố phụ (tuy nhiên không kể việc cố ý vẽ thêm yếu tố phụ nhằm mục đích nào đó). Chúng ta xét một số ví dụ.*

**Bài toán 1 (Lớp 7).** Cho tam giác $$ABC$$ vuông tại $$A$$ với đường cao $$AH$$. Chứng minh rằng $$AH + BC > AB + AC$$.

**Lời giải.**

*Cách 1. (Lời giải trong một cuốn sách tham khảo lớp 7)*

Vẽ đường phân giác $$AD$$ của tam giác $$AHC$$. Hạ $$DE \perp AC$$.

<figure class="ttt-figure"><img src="/public/ttt/168-169/figures/46-khong-can-ve-them-yeu-to-phu-fig1.svg" alt="Tam giác vuông ABC đường cao AH, phân giác AD của tam giác AHC và DE vuông góc AC"><figcaption>Minh họa Bài toán 1 (Cách 1): vẽ phân giác \(AD\) của \(\triangle AHC\) và hạ \(DE \perp AC\).</figcaption></figure>

Ta có $$\widehat{BAD} + \widehat{DAE} = \widehat{BDA} + \widehat{HAD}$$ ($$= 90^\circ$$) và $$\widehat{DAE} = \widehat{HAD}$$ nên $$\widehat{BAD} = \widehat{BDA}$$.

Suy ra tam giác $$ABD$$ cân tại $$B$$, từ đó $$AB = BD$$.

Vì $$\triangle HAD = \triangle EAD$$ (cạnh huyền – góc nhọn) nên $$AH = AE$$.

Mà $$DE \perp CE$$ nên $$CD > EC$$.

Do đó $$AH + BC = AH + CD + BD > AE + EC + AB = AB + AC$$.

*Cách 2. (Không vẽ thêm hình phụ)*

Ta có $$AB < BC$$, $$AC < BC$$, $$AH < AB$$ và $$AH \cdot BC = AB \cdot AC$$ ($$= 2S_{ABC}$$).

Suy ra

$$1 < \frac{AB}{AH} = \frac{BC}{AC} = \frac{BC - AB}{AC - AH}.$$

Do đó $$BC - AB > AC - AH$$.

Vậy $$AH + BC > AB + AC$$.

**Nhận xét.** *Cách 2 giúp ta chứng minh được $$AH^n + BC^n > AB^n + AC^n$$ (với $$n \in \mathbb{N}^*$$) mà cách 1 không làm được.*

**Bài toán 2 (Lớp 8).** Cho tam giác nhọn $$ABC$$ với trực tâm $$H$$. Gọi $$M$$ là trung điểm của $$BC$$. Đường thẳng vuông góc với $$HM$$ tại $$H$$ cắt $$AB, AC$$ thứ tự tại $$D, E$$. Chứng minh rằng $$HD = HE$$.

**Lời giải.**

*Cách 1. (Lời giải trong một cuốn sách tham khảo lớp 8)*

Qua $$C$$ vẽ đường thẳng song song với $$DE$$ cắt $$AH, AB$$ thứ tự tại $$K, F$$.

<figure class="ttt-figure"><img src="/public/ttt/168-169/figures/46-khong-can-ve-them-yeu-to-phu-fig2.svg" alt="Tam giác nhọn ABC có trực tâm H, trung điểm M của BC, DE vuông góc HM và đường thẳng qua C song song DE cắt AH, AB tại K, F"><figcaption>Minh họa Bài toán 2 (Cách 1): qua \(C\) kẻ đường thẳng song song với \(DE\) cắt \(AH, AB\) tại \(K, F\).</figcaption></figure>

Vì $$HM \perp KC$$ nên $$M$$ là trực tâm của tam giác $$HKC$$, suy ra $$KM \perp CH$$.

Mà $$FB \perp CH$$ nên $$BF \parallel MK$$. Theo tính chất đường trung bình trong tam giác có $$KF = KC$$.

Vì $$\triangle AFK$$ có $$DH \parallel FK$$ nên $$\dfrac{HD}{KF} = \dfrac{AH}{AK}$$.

Vì $$\triangle ACK$$ có $$HE \parallel KC$$ nên $$\dfrac{HE}{KC} = \dfrac{AH}{AK}$$.

Do đó $$HD = HE$$.

*Cách 2. (Không vẽ thêm hình phụ)*

Xét $$\triangle HAD$$ và $$\triangle MCH$$ có góc vuông và $$\widehat{HAD} = \widehat{MCH}$$ ($$= 90^\circ - \widehat{ABC}$$).

Suy ra $$\triangle HAD \sim \triangle MCH$$ (g.g) $$\Rightarrow \dfrac{HD}{MH} = \dfrac{AH}{CM}$$.

Tương tự $$\triangle HAE \sim \triangle MBH$$ (g.g) $$\Rightarrow \dfrac{HE}{MH} = \dfrac{AH}{BM}$$.

Mà $$BM = CM$$. Do đó $$\dfrac{HD}{MH} = \dfrac{HE}{MH}$$.

Vậy $$HD = HE$$.

**Bài toán 3 (Lớp 9).** Cho tam giác $$ABC$$ không cân nội tiếp đường tròn $$(O)$$, $$AD$$ là đường cao của tam giác $$ABC$$. Vẽ $$BE$$ vuông góc với $$OA$$ tại $$E$$, $$CF$$ vuông góc với $$OA$$ tại $$F$$. Chứng minh rằng $$M$$ là tâm đường tròn ngoại tiếp tam giác $$DEF$$.

**Lời giải.**

*Cách 1. Vẽ thêm yếu tố phụ.*

Gọi $$I$$ là giao điểm của $$AO$$ với đường tròn $$(O)$$, $$H$$ và $$K$$ lần lượt là trung điểm của $$EF$$ và $$AB$$.

<figure class="ttt-figure"><img src="/public/ttt/168-169/figures/46-khong-can-ve-them-yeu-to-phu-fig3.svg" alt="Tam giác ABC nội tiếp đường tròn (O), đường cao AD, BE và CF vuông góc OA, đường kính AI và các trung điểm M, H, K"><figcaption>Minh họa Bài toán 3 (Cách 1): gọi \(I\) là giao điểm của \(AO\) với \((O)\), \(H\) và \(K\) là trung điểm của \(EF\) và \(AB\).</figcaption></figure>

Vì $$BE \parallel CF$$, $$MB = MC$$, $$HE = HF$$ nên $$MH \parallel BE \parallel CF$$.

Suy ra $$MH \perp EF$$.

Do đó $$ME = MF$$. $$(1)$$

Mặt khác $$KM \parallel AC$$ (vì $$KM$$ là đường trung bình của tam giác $$ABC$$).

Ta lại có $$IC \perp AC$$ nên $$KM \perp IC$$.

Tứ giác $$ABDE$$ nội tiếp nên $$\widehat{EDC} = \widehat{BAE} = \widehat{BCI}$$.

Suy ra $$DE \parallel IC$$.

Do đó $$DE \perp KM$$.

Mà $$KE = KD$$ $$\left(= \dfrac{AB}{2}\right)$$.

Suy ra $$KM$$ là đường trung trực của $$DE$$.

Do đó $$MD = ME$$. $$(2)$$

Từ $$(1)$$, $$(2)$$ suy ra $$MD = ME = MF$$.

Vậy $$M$$ là tâm đường tròn ngoại tiếp tam giác $$DEF$$.

*Cách 2. Không vẽ thêm yếu tố phụ.*

<figure class="ttt-figure"><img src="/public/ttt/168-169/figures/46-khong-can-ve-them-yeu-to-phu-fig4.svg" alt="Tam giác ABC nội tiếp đường tròn (O) với đường cao AD, BE và CF vuông góc OA, trung điểm M của BC"><figcaption>Minh họa Bài toán 3 (Cách 2): chứng minh trực tiếp không vẽ thêm yếu tố phụ.</figcaption></figure>

Vì $$M$$ là trung điểm của $$BC$$ nên $$OM \perp BC$$.

Các tứ giác $$ADFC$$, $$BMEO$$, $$OMFC$$ nội tiếp nên $$\widehat{CMF} = \widehat{COF}$$; $$\widehat{CAF} = \widehat{CDF}$$.

Mà $$\widehat{CAF} = \dfrac{1}{2}\widehat{COF}$$ nên $$\widehat{CDF} = \dfrac{1}{2}\widehat{CMF}$$.

Suy ra $$\widehat{CDF} = \widehat{MFD}$$.

Do đó tam giác $$MDF$$ cân tại $$M$$, từ đó $$MD = MF$$.

Tương tự tam giác $$MDE$$ cân tại $$M$$ nên $$MD = ME$$.

Suy ra $$MD = MF = ME$$.

Vậy $$M$$ là tâm đường tròn ngoại tiếp tam giác $$DEF$$.

**Bài toán 4 (Lớp 9).** Cho tam giác $$ABC$$ nhọn có các đường cao $$AD, BE, CF$$ cắt nhau tại $$H$$. Gọi $$K$$ là trung điểm của $$AH$$ và $$I$$ là giao điểm của $$EF$$ và $$AH$$. Chứng minh rằng $$I$$ là trực tâm của tam giác $$KBC$$.
