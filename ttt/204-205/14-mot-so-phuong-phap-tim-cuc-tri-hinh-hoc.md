---
layout: ttt_article
title: "Một số phương pháp tìm cực trị hình học"
issue: "204-205"
order: 140
pages: "14–17"
section: "Học ra sao?"
author: "Trương Quang An (Nghĩa Thắng, Tư Nghĩa, Quảng Ngãi)"
---

*Bài viết giới thiệu một số phương pháp tìm cực trị thường gặp trong các bài toán hình học phẳng.*

## 1. Vận dụng quan hệ giữa độ dài đường xiên và đường vuông góc

**Bài toán 1.** Cho hình vuông $$ABCD$$. Trên các cạnh $$AB, BC, CD, DA$$ lần lượt lấy các điểm $$E, F, G, H$$ sao cho $$AE = BF = CG = DH$$. Xác định vị trí của $$E, F, G, H$$ để tứ giác $$EFGH$$ có chu vi nhỏ nhất.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/204-205/figures/14-mot-so-phuong-phap-tim-cuc-tri-hinh-hoc-fig1.svg" alt="Hình minh họa Bài toán 1: Hình vuông ABCD, hình vuông nội tiếp EFGH, tâm O và đường cao OK"><figcaption>Hình vuông \(ABCD\), tứ giác \(EFGH\), tâm \(O\) và \(OK \perp AB\).</figcaption></figure>

Xét bốn tam giác vuông $$\triangle HAE, \triangle EBF, \triangle FCG, \triangle GDH$$: chúng bằng nhau theo trường hợp c.g.c, nên $$HE = EF = FG = GH$$ và $$\widehat{AHE} = \widehat{BEF}$$.

Suy ra $$\widehat{BEF} + \widehat{AEH} = \widehat{AHE} + \widehat{AEH} = 90^\circ$$, do đó tứ giác $$EFGH$$ là hình vuông.

Gọi $$O$$ là giao điểm của $$AC$$ và $$EG$$. Vì $$AE = CG$$ và $$AE \parallel CG$$ nên $$AECG$$ là hình bình hành; suy ra $$O$$ là trung điểm của cả $$AC$$ và $$EG$$, tức là tâm chung của hai hình vuông $$ABCD$$ và $$EFGH$$.

Tam giác $$HOE$$ vuông cân tại $$O$$ nên $$HE = \sqrt{2}\,OE$$, suy ra chu vi tứ giác $$EFGH$$ bằng $$4HE = 4\sqrt{2}\,OE$$. Do đó chu vi $$EFGH$$ nhỏ nhất khi và chỉ khi $$OE$$ nhỏ nhất.

Kẻ $$OK \perp AB$$ ($$K \in AB$$). Theo quan hệ giữa đường vuông góc và đường xiên ta có $$OE \ge OK$$ (với $$OK$$ không đổi), dấu bằng xảy ra khi và chỉ khi $$E \equiv K$$.

Vậy chu vi tứ giác $$EFGH$$ nhỏ nhất khi và chỉ khi $$E, F, G, H$$ lần lượt là trung điểm của các cạnh $$AB, BC, CD, DA$$.

**Bài toán 2.** Cho đoạn thẳng $$AB = 2a$$. Vẽ về một phía của $$AB$$ các tia $$Ax, By$$ cùng vuông góc với $$AB$$. Qua trung điểm $$M$$ của $$AB$$ kẻ hai đường thẳng thay đổi vuông góc với nhau, cắt $$Ax$$ và $$By$$ theo thứ tự tại $$C$$ và $$D$$. Xác định vị trí của $$C, D$$ để tam giác $$MCD$$ có diện tích nhỏ nhất.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/204-205/figures/14-mot-so-phuong-phap-tim-cuc-tri-hinh-hoc-fig2.svg" alt="Hình minh họa Bài toán 2: Đoạn AB = 2a, trung điểm M, tia Ax, By vuông góc AB, MC vuông góc MD"><figcaption>Hình minh họa Bài toán 2 với \(MH \perp CD\) và \(K = CM \cap DB\).</figcaption></figure>

Gọi $$K$$ là giao điểm của $$CM$$ và $$DB$$. Ta có $$\triangle MAC = \triangle MBK$$ (g.c.g) nên $$MC = MK$$.

Tam giác $$DCK$$ có đường cao $$DM$$ đồng thời là trung tuyến nên cân tại $$D$$, suy ra $$\widehat{CDM} = \widehat{KDM}$$.

Kẻ $$MH \perp CD$$ ($$H \in CD$$). Vì $$M$$ thuộc tia phân giác của $$\widehat{CDK}$$ nên $$MH = MB = a$$.

Khi đó

$$
S_{MCD} = \frac{1}{2} CD \cdot MH \ge \frac{1}{2} AB \cdot MH = \frac{1}{2} \cdot 2a \cdot a = a^2.
$$

Đẳng thức xảy ra khi $$CD \perp Ax$$, tức là $$\widehat{AMC} = 45^\circ$$ và $$\widehat{BMD} = 45^\circ$$.

Vậy tam giác $$MCD$$ có diện tích nhỏ nhất khi $$C \in Ax$$, $$D \in By$$ sao cho $$AC = BD = a$$.

**Bài toán 3.** Cho tam giác $$ABC$$ có góc $$B$$ tù, điểm $$D$$ di chuyển trên cạnh $$BC$$. Xác định vị trí của $$D$$ sao cho tổng khoảng cách từ $$B$$ và từ $$C$$ đến đường thẳng $$AD$$ đạt giá trị lớn nhất.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/204-205/figures/14-mot-so-phuong-phap-tim-cuc-tri-hinh-hoc-fig3.svg" alt="Hình minh họa Bài toán 3: Tam giác ABC tù tại B, đường cao AH, hình chiếu E và F của B, C lên AD"><figcaption>Tam giác \(ABC\) có góc \(B\) tù, \(AH \perp BC\), \(BE \perp AD\) và \(CF \perp AD\).</figcaption></figure>

Gọi $$E, F$$ lần lượt là hình chiếu vuông góc của $$B, C$$ trên đường thẳng $$AD$$. Từ $$S_{ABD} + S_{ACD} = S_{ABC}$$ ta có

$$
\frac{1}{2} AD \cdot BE + \frac{1}{2} AD \cdot CF = S_{ABC} \Rightarrow BE + CF = \frac{2S_{ABC}}{AD}.
$$

Do đó $$BE + CF$$ lớn nhất khi và chỉ khi đường xiên $$AD$$ nhỏ nhất, hay hình chiếu $$HD$$ của $$AD$$ trên $$BC$$ (với $$AH \perp BC$$) là nhỏ nhất.

Vì $$\widehat{ABD} > 90^\circ$$ nên $$HD \ge HB$$; đẳng thức xảy ra khi và chỉ khi $$D \equiv B$$.

Vậy khi $$D$$ trùng với $$B$$ thì tổng các khoảng cách từ $$B$$ và $$C$$ đến đường thẳng $$AD$$ lớn nhất.

## 2. Quan hệ giữa độ dài đoạn thẳng và độ dài đường gấp khúc

**Bài toán 4.** Cho tam giác nhọn $$ABC$$. Dựng tam giác $$MNP$$ nội tiếp tam giác $$ABC$$ ($$M \in AB$$, $$N \in BC$$, $$P \in AC$$) sao cho tam giác $$MNP$$ có chu vi nhỏ nhất.

**Lời giải.** Dựng các điểm $$E, F$$ lần lượt đối xứng với $$N$$ qua $$AB$$ và $$AC$$ (Hình a).

<figure class="ttt-figure"><img src="/public/ttt/204-205/figures/14-mot-so-phuong-phap-tim-cuc-tri-hinh-hoc-fig4.svg" alt="Hình a Bài toán 4: Tam giác ABC với điểm N trên BC và các điểm đối xứng E, F qua AB, AC"><figcaption>Hình a: Các điểm đối xứng \(E, F\) của \(N\) qua \(AB, AC\).</figcaption></figure>

Chu vi tam giác $$MNP$$ là $$NM + MP + PN = EM + MP + PF \ge EF$$. Ta xét khi nào đoạn thẳng $$EF$$ nhỏ nhất.

Ta có $$\widehat{EAF} = 2\widehat{A}_1 + 2\widehat{A}_2 = 2\widehat{BAC}$$.

Vì $$\triangle EAF$$ cân tại $$A$$ với góc ở đỉnh không đổi nên cạnh đáy $$EF$$ nhỏ nhất khi và chỉ khi cạnh bên $$AE$$ nhỏ nhất, hay $$AN$$ nhỏ nhất, tức là $$N$$ là hình chiếu vuông góc của $$A$$ trên cạnh $$BC$$ (Hình b).

<figure class="ttt-figure"><img src="/public/ttt/204-205/figures/14-mot-so-phuong-phap-tim-cuc-tri-hinh-hoc-fig5.svg" alt="Hình b Bài toán 4: Trường hợp M, N, P là chân ba đường cao của tam giác ABC"><figcaption>Hình b: Khi \(M, N, P\) là chân ba đường cao của tam giác \(ABC\).</figcaption></figure>

Xét tam giác $$MNP$$ có $$MB$$ là đường phân giác ngoài của góc $$NMP$$, $$PC$$ là đường phân giác ngoài của góc $$NPM$$, mà $$MB$$ cắt $$PC$$ tại $$A$$ nên $$NA$$ là tia phân giác trong của góc $$MNP$$.

Vì $$AN \perp NC$$ nên $$NC$$ là đường phân giác ngoài của góc $$MNP$$, kết hợp $$PC$$ là đường phân giác ngoài của góc $$MPN$$ và $$NC \cap PC = \{C\}$$ suy ra $$MC$$ là tia phân giác trong của góc $$NMP$$, do đó $$MB \perp MC$$. Tương tự ta có $$PC \perp PB$$.

Vậy chu vi tam giác $$MNP$$ nhỏ nhất khi $$M, N, P$$ là chân ba đường cao của tam giác $$ABC$$.

**Bài toán 5.** Cho hai điểm $$A, B$$ nằm cùng một nửa mặt phẳng bờ là đường thẳng $$d$$. Hai điểm $$M, N$$ thuộc $$d$$ có độ dài $$MN = a$$ không đổi. Xác định vị trí của $$M, N$$ để đường gấp khúc $$AMNB$$ có độ dài nhỏ nhất.

**Lời giải.** Dựng hình bình hành $$BNMB'$$ thì $$BB' = MN = a$$ (không đổi) nên điểm $$B'$$ cố định. Gọi $$A'$$ là điểm đối xứng với $$A$$ qua đường thẳng $$d$$ thì $$A'$$ cố định và $$A'M = AM$$.

<figure class="ttt-figure"><img src="/public/ttt/204-205/figures/14-mot-so-phuong-phap-tim-cuc-tri-hinh-hoc-fig6.svg" alt="Hình minh họa Bài toán 5: Đường thẳng d, đối xứng A' của A, hình bình hành BNMB' và điểm tối ưu M1, N1"><figcaption>Dựng hình bình hành \(BNMB'\) và điểm đối xứng \(A'\) của \(A\) qua \(d\).</figcaption></figure>

Ta có

$$
AM + MN + NB = A'M + MN + MB' = (A'M + MB') + MN \ge A'B' + a \text{ (không đổi)}.
$$

Đẳng thức xảy ra khi và chỉ khi $$M$$ trùng với $$M_1$$ (giao điểm của $$A'B'$$ với đường thẳng $$d$$) và $$N$$ trùng với $$N_1$$ ($$M_1N_1 = a$$, $$N_1 \in d$$).

## 3. Quan hệ giữa độ dài dây cung và đường kính đường tròn

**Bài toán 6.** Cho nửa đường tròn $$(O; R)$$ đường kính $$AB$$ và điểm $$M$$ di động trên nửa đường tròn đó. Qua $$M$$ kẻ tiếp tuyến với nửa đường tròn; gọi $$D, C$$ lần lượt là hình chiếu vuông góc của $$A, B$$ trên tiếp tuyến ấy. Xác định vị trí của $$M$$ để diện tích tứ giác $$ABCD$$ đạt giá trị lớn nhất.

**Lời giải.** Vì $$AD \perp DC$$ và $$BC \perp DC$$ nên $$AD \parallel BC$$, suy ra $$ABCD$$ là hình thang vuông.

Do $$OM \perp DC$$ nên $$OM \parallel AD$$, mà $$O$$ là trung điểm của $$AB$$ nên $$OM$$ là đường trung bình của hình thang $$ABCD$$. Từ đó

$$
S_{ABCD} = \frac{AD + BC}{2} \cdot DC = OM \cdot DC.
$$

<figure class="ttt-figure"><img src="/public/ttt/204-205/figures/14-mot-so-phuong-phap-tim-cuc-tri-hinh-hoc-fig7.svg" alt="Hình minh họa Bài toán 6: Nửa đường tròn (O; R), tiếp tuyến DC tại M và đường cao AE vuông góc BC"><figcaption>Nửa đường tròn \((O; R)\), hình thang vuông \(ABCD\) và \(AE \perp BC\).</figcaption></figure>

Vẽ $$AE \perp BC$$ thì $$\widehat{ADC} = \widehat{DCE} = \widehat{AEC} = 90^\circ$$ nên tứ giác $$ADCE$$ là hình chữ nhật, suy ra $$DC = EA$$.

Lại có $$\widehat{AEB} = 90^\circ$$ nên $$E$$ thuộc nửa đường tròn $$(O)$$ đường kính $$AB$$. Do đó

$$
S_{ABCD} = AE \cdot OM \le AB \cdot OM = 2R \cdot R = 2R^2 \text{ (không đổi)}.
$$

Đẳng thức xảy ra khi và chỉ khi $$AE$$ là đường kính của $$(O; R)$$, tức là $$OM \perp AB$$ tại $$O$$, hay $$M$$ là điểm chính giữa của cung $$AB$$.

**Bài toán 7.** Cho đường tròn $$(O; R)$$ và dây cung cố định $$BC$$ ($$BC \ne 2R$$). Điểm $$A$$ di chuyển trên cung lớn $$BC$$. Xác định vị trí của $$A$$ sao cho chu vi tam giác $$ABC$$ đạt giá trị lớn nhất.

**Lời giải.** Trên tia đối của tia $$AB$$ lấy điểm $$D$$ sao cho $$AD = AC$$. Tam giác $$ADC$$ cân tại $$A$$ nên

$$
\widehat{BDC} = \frac{\widehat{BAC}}{2} = \frac{1}{4}\operatorname{sđ}\overset{\frown}{BC} = \alpha \text{ (không đổi)}.
$$

Vì $$BC$$ cố định nên $$D$$ di động trên cung chứa góc $$\alpha$$ dựng trên đoạn thẳng $$BC$$.

<figure class="ttt-figure"><img src="/public/ttt/204-205/figures/14-mot-so-phuong-phap-tim-cuc-tri-hinh-hoc-fig8.svg" alt="Hình minh họa Bài toán 7: Đường tròn (O; R), dây BC cố định, điểm A trên cung lớn BC và điểm D trên tia đối AB với AD = AC"><figcaption>Dựng điểm \(D\) trên tia đối của tia \(AB\) sao cho \(AD = AC\).</figcaption></figure>

Gọi $$P_{ABC}$$ là chu vi tam giác $$ABC$$. Ta có $$P_{ABC} = AB + AC + BC$$ (với $$BC$$ không đổi) lớn nhất khi và chỉ khi $$AB + AC = AB + AD = BD$$ lớn nhất, tức là $$BD$$ là đường kính của cung chứa góc nói trên.

Khi đó $$\widehat{BCD} = 90^\circ = \widehat{ACB} + \widehat{ACD} = \widehat{ABC} + \widehat{ADC}$$.

Mà $$\widehat{ACD} = \widehat{ADC}$$ (do $$AC = AD$$) nên $$\widehat{ABC} = \widehat{ACB} \Leftrightarrow \operatorname{sđ}\overset{\frown}{AB} = \operatorname{sđ}\overset{\frown}{AC}$$.

Vậy $$A$$ là điểm chính giữa của cung lớn $$BC$$.

## 4. Sử dụng bất đẳng thức đại số

**Bài toán 8.** Cho điểm $$M$$ di động trên nửa đường tròn $$(O; R)$$ đường kính $$AB$$. Xác định vị trí điểm $$M$$ để $$MA + \sqrt{3}\,MB$$ đạt giá trị lớn nhất.

**Lời giải.** Tam giác $$AMB$$ có $$\widehat{AMB} = 90^\circ$$ nên theo định lí Pythagoras ta có $$MA^2 + MB^2 = AB^2 = 4R^2$$.

<figure class="ttt-figure"><img src="/public/ttt/204-205/figures/14-mot-so-phuong-phap-tim-cuc-tri-hinh-hoc-fig9.svg" alt="Hình minh họa Bài toán 8: Nửa đường tròn (O; R) đường kính AB và điểm M di động trên nửa đường tròn"><figcaption>Điểm \(M\) di động trên nửa đường tròn \((O; R)\) đường kính \(AB\).</figcaption></figure>

Áp dụng bất đẳng thức Bunyakovsky ta có

$$
MA + \sqrt{3}\,MB = \lvert MA + \sqrt{3}\,MB \rvert \le \sqrt{(1 + 3)(MA^2 + MB^2)} = \sqrt{4 \cdot 4R^2} = 4R.
$$

Đẳng thức xảy ra khi và chỉ khi $$\dfrac{MA}{MB} = \dfrac{1}{\sqrt{3}} = \tan 30^\circ \Leftrightarrow \widehat{ABM} = 30^\circ$$.

Vậy $$MA + \sqrt{3}\,MB$$ đạt giá trị lớn nhất bằng $$4R$$ khi $$M$$ thuộc cung $$AB$$ sao cho $$\operatorname{sđ}\overset{\frown}{MA} = 60^\circ$$.

**Bài toán 9.** Cho điểm $$M$$ di động trên đoạn thẳng $$AB$$ có độ dài $$a$$ không đổi. Trên cùng một nửa mặt phẳng bờ chứa $$AB$$, vẽ các tam giác đều $$AMC$$ và $$BMD$$. Xác định vị trí của $$M$$ để tổng diện tích hai tam giác $$AMC$$ và $$BMD$$ là nhỏ nhất.

**Lời giải.** Đặt $$MA = x$$, $$MB = y$$. Ta có $$S_{AMC} = \dfrac{x^2\sqrt{3}}{4}$$, $$S_{BMD} = \dfrac{y^2\sqrt{3}}{4}$$.

<figure class="ttt-figure"><img src="/public/ttt/204-205/figures/14-mot-so-phuong-phap-tim-cuc-tri-hinh-hoc-fig10.svg" alt="Hình minh họa Bài toán 9: Đoạn AB với điểm M và hai tam giác đều AMC, BMD"><figcaption>Hai tam giác đều \(AMC\) và \(BMD\) dựng trên đoạn \(AB\).</figcaption></figure>

Do đó

$$
S_{AMC} + S_{BMD} = \frac{\sqrt{3}}{4}(x^2 + y^2) \ge \frac{\sqrt{3}}{4} \cdot \frac{(x + y)^2}{2} = \frac{\sqrt{3}}{8}a^2.
$$

Đẳng thức xảy ra khi và chỉ khi $$x = y$$, tức là $$M$$ là trung điểm của $$AB$$.

Vậy $$S_{AMC} + S_{BMD}$$ nhỏ nhất bằng $$\dfrac{\sqrt{3}}{8}a^2$$ khi $$M$$ là trung điểm của đoạn thẳng $$AB$$.

**Bài toán 10.** Cho hình vuông $$ABCD$$ có cạnh bằng $$12\text{ cm}$$, $$E$$ là trung điểm của $$CD$$, điểm $$F$$ thuộc cạnh $$BC$$ sao cho $$CF = 4\text{ cm}$$. Các điểm $$G$$ và $$H$$ theo thứ tự di chuyển trên các cạnh $$AB$$ và $$AD$$ sao cho $$GH \parallel EF$$. Xác định vị trí của điểm $$G$$ để tứ giác $$EFGH$$ có diện tích lớn nhất và tính diện tích lớn nhất đó.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/204-205/figures/14-mot-so-phuong-phap-tim-cuc-tri-hinh-hoc-fig11.svg" alt="Hình minh họa Bài toán 10: Hình vuông ABCD cạnh 12 cm, tứ giác EFGH có GH song song EF"><figcaption>Hình vuông \(ABCD\) cạnh \(12\text{ cm}\) và tứ giác \(EFGH\) có \(GH \parallel EF\).</figcaption></figure>

Đặt $$BG = x$$ thì $$AG = 12 - x$$. Vì $$EF \parallel GH$$ nên $$\triangle GAH \backsim \triangle ECF$$ (g.g), suy ra

$$
\frac{AH}{CF} = \frac{AG}{CE} \Leftrightarrow \frac{AH}{4} = \frac{12 - x}{6} \Rightarrow AH = 8 - \frac{2}{3}x \Rightarrow DH = AD - AH = 4 + \frac{2}{3}x.
$$

Ta có

$$
\begin{aligned}
S_{EFGH} &= S_{ABCD} - S_{AGH} - S_{BFG} - S_{CEF} - S_{DHE} \\
&= 144 - \frac{1}{2}\left(8 - \frac{2}{3}x\right)(12 - x) - 4x - 12 - (12 + 2x) \\
&= 144 - 48 + 8x - \frac{1}{3}x^2 - 6x - 24 \\
&= -\frac{1}{3}x^2 + 2x + 72 = -\frac{1}{3}(x - 3)^2 + 75 \le 75.
\end{aligned}
$$

Đẳng thức xảy ra khi và chỉ khi $$x = 3$$, hay điểm $$G$$ nằm trên cạnh $$AB$$ sao cho $$BG = 3\text{ cm}$$.

Vậy tứ giác $$EFGH$$ có diện tích lớn nhất bằng $$75\text{ cm}^2$$.

## Bài tập tự luyện

**Bài 1.** Cho tam giác $$ABC$$ cân ($$AB = AC$$). Lấy điểm $$D$$ trên cạnh $$BC$$ ($$D$$ khác $$B, C$$). Gọi $$r_1, r_2$$ lần lượt là bán kính đường tròn nội tiếp các tam giác $$ABD$$ và $$ACD$$. Xác định vị trí của $$D$$ để tích $$r_1 r_2$$ đạt giá trị lớn nhất.

**Bài 2.** Cho hình vuông $$ABCD$$ có $$AB = 6\text{ m}$$, điểm $$E$$ nằm trên cạnh $$AB$$ sao cho $$AE = 2\text{ m}$$. Xác định vị trí điểm $$F$$ trên cạnh $$BC$$ sao cho hình thang $$EFGH$$ ($$G$$ thuộc cạnh $$CD$$, $$H$$ thuộc cạnh $$AD$$ và $$EH \parallel GF \parallel BD$$) có diện tích lớn nhất. Tính diện tích lớn nhất đó.
