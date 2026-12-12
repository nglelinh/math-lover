---
layout: ttt_article
title: "Đưa khó về dễ, đưa lạ về quen trong chứng minh hình học"
slug: "22-dua-kho-ve-de-dua-la-ve-quen-trong-chung-minh-hinh-hoc"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "NGND. Vũ Hữu Bình"
issue: 190
month: 12
year: 2018
magazine_pages: "22–23, 7"
lang: vi
permalink: /ttt/190/22-dua-kho-ve-de-dua-la-ve-quen-trong-chung-minh-hinh-hoc/
---

Chứng minh hình học tựa như "bắc chiếc cầu" nối từ giả thiết đến kết luận của bài toán. Tuy nhiên việc này không dễ dàng, đôi khi ta không biết bắt đầu từ đâu và định hướng chứng minh như thế nào. "Đưa khó về dễ, đưa lạ về quen" là một phương châm luôn cần thường xuyên áp dụng.

*Đưa trường hợp lạ về quen*
*Giúp bài toán khó trở nên dễ dàng*
*Đổi thay cách nghĩ, cách làm*
*Vượt qua thử thách, ta càng lớn lên.*

*Sau đây là các phương pháp giúp ta đưa một bài toán từ lạ về quen.*

## 1. Xét trường hợp đặc biệt để định hướng chứng minh

**Bài toán 1.** Cho tam giác $$ABC$$ cân tại $$A$$, điểm $$M$$ di chuyển trên cạnh $$AC$$. Qua $$M$$ kẻ đường thẳng vuông góc với $$BC$$, đường thẳng này cắt $$BC$$ và tia đối của tia $$AB$$ lần lượt tại $$D$$ và $$E$$. Chứng minh rằng tổng $$DM + DE$$ có giá trị không đổi.

<figure class="ttt-figure"><img src="/public/ttt/190/figures/p22-fig1.svg" alt="Tam giác cân ABC tại A, M trên AC, đường thẳng qua M vuông góc BC cắt BC tại D và tia đối AB tại E"><figcaption>Hình minh họa Bài toán 1: Kẻ \(AH \perp BC\) và \(AK \perp ME\).</figcaption></figure>

- **Phân tích.** *Để dự đoán giá trị của tổng $$DM + DE$$, ta xét vị trí đặc biệt của điểm $$M$$, khi $$M \equiv A$$ thì $$E \equiv A, \, D \equiv H$$ ($$H$$ là hình chiếu vuông góc của $$A$$ trên $$BC$$). Như vậy $$DM + DE = HA + HA = 2AH$$.*

*Lời giải.* Kẻ $$AH \perp BC$$ ($$H \in BC$$).

Suy ra $$ED \parallel AH$$, do đó ta có

$$\widehat{AEK} = \widehat{BAH} \text{ (hai góc đồng vị)} \quad (1)$$

$$\widehat{AMK} = \widehat{CAH} \text{ (hai góc so le trong)}. \quad (2)$$

Mà $$\widehat{BAH} = \widehat{CAH}$$. $$(3)$$

Từ $$(1), (2)$$ và $$(3)$$ suy ra $$\widehat{AMK} = \widehat{AEK}$$.

Suy ra $$\triangle AEM$$ cân tại $$A$$.

Kẻ $$AK \perp ME$$ ($$K \in ME$$) $$\Rightarrow MK = KE$$.

Ta có tứ giác $$AHDK$$ là hình chữ nhật nên $$AH = DK$$.

Do đó $$DM + DE = (DK - MK) + (DK + KE) = 2DK = 2AH$$.

Vậy tổng $$DM + DE = 2AH$$ có giá trị không đổi khi $$M$$ di chuyển trên đoạn thẳng $$AC$$.

**Bài toán 2.** Cho góc $$xOy$$ khác góc bẹt, các điểm $$A$$ và $$B$$ theo thứ tự chuyển động trên các tia $$Ox$$ và $$Oy$$ sao cho $$OA + OB = a$$ (không đổi). Chứng minh rằng đường trung trực $$d$$ của $$AB$$ luôn đi qua một điểm cố định.

<figure class="ttt-figure"><img src="/public/ttt/190/figures/p22-fig2.svg" alt="Góc xOy với A trên Ox, B trên Oy, C trên Ox sao cho OC = a, đường trung trực d của AB cắt đường trung trực OC tại I"><figcaption>Hình minh họa Bài toán 2: Đường trung trực \(d\) của \(AB\) đi qua điểm cố định \(I\).</figcaption></figure>

- **Phân tích.** *Điều khó khăn của bài toán là ta chưa biết điểm cố định là điểm nào. Xét vị trí đặc biệt của điểm $$B$$ là $$B \equiv O$$, gọi $$C \in Ox$$ sao cho $$OC = a$$, khi đó $$A \equiv C$$. Khi điểm $$B$$ không trùng điểm $$O$$, đường trung trực của $$OC$$ cắt đường trung trực của $$AB$$ ở $$I$$, ta sẽ chứng minh $$I$$ là điểm cố định.*

*Lời giải.* Gọi $$C$$ là điểm trên tia $$Ox$$ sao cho $$OC = a$$, khi đó $$C$$ là điểm cố định.

Đường trung trực của đoạn thẳng $$OC$$ cắt đường trung trực của $$AB$$ ở $$I$$.

Ta có $$AC = a - OA = OB$$, $$IO = IC$$, $$IB = IA$$.

Suy ra $$\triangle IBO = \triangle IAC$$ (c.c.c)

$$\Rightarrow \widehat{BOI} = \widehat{ACI} = \widehat{IOC}.$$

Vậy đường trung trực của đoạn thẳng $$AB$$ đi qua điểm cố định $$I$$, trong đó $$I$$ là giao điểm của đường trung trực đoạn thẳng $$OC$$ với tia phân giác của $$\widehat{xOy}$$.

## 2. Đưa bài toán đang giải về bài toán quen thuộc

**Bài toán 3.** Cho tam giác nhọn $$ABC$$ nội tiếp đường tròn $$(O)$$, $$\widehat{A} = 60^\circ$$. Gọi $$I$$ là tâm đường tròn nội tiếp và $$H$$ là trực tâm của tam giác $$ABC$$. Chứng minh rằng $$IH = IO$$.

<figure class="ttt-figure"><img src="/public/ttt/190/figures/p23-fig1.svg" alt="Tam giác nhọn ABC nội tiếp (O) với góc A = 60 độ, tâm nội tiếp I, trực tâm H, K = AI cắt (O), D = OK cắt BC"><figcaption>Hình minh họa Bài toán 3: Tam giác nhọn \(ABC\) nội tiếp \((O)\) có \(\widehat{A} = 60^\circ\).</figcaption></figure>

- **Phân tích.** *Ta sẽ chứng minh $$\triangle HAI = \triangle OAI$$. Ta cần chứng minh $$HA = OA$$. Ta nhớ lại bài toán quen thuộc sau: Trong tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$, $$H$$ là trực tâm của $$\triangle ABC$$. Khi đó độ dài đoạn $$AH$$ gấp đôi khoảng cách từ $$O$$ đến $$BC$$. Bạn đọc tự chứng minh bài toán trên. Dựa vào kết quả bài toán quen thuộc vừa nêu, ta có lời giải cho bài toán ban đầu.*

*Lời giải.* Gọi $$K$$ là giao điểm của $$AI$$ và đường tròn $$(O)$$.

Ta có $$\overset{\frown}{KB} = \overset{\frown}{KC}$$ nên $$OK \perp BC$$.

Ta lại có $$AH \perp BC$$ nên

$$OK \parallel AH \Rightarrow \widehat{HAK} = \widehat{AKO} = \widehat{KAO}. \quad (1)$$

Gọi $$D$$ là giao điểm của $$OK$$ và $$BC$$.

Vì $$\widehat{BAC} = 60^\circ$$ nên $$\widehat{BOC} = 120^\circ$$.

Suy ra $$\widehat{COD} = 60^\circ \Rightarrow OC = 2OD$$.

Theo kết quả của bài toán nêu trên, ta có

$$AH = 2OD = OC = OA. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\triangle HAI = \triangle OAI$$ (c.g.c).

Suy ra $$IH = IO$$.

## 3. Đưa bài toán đang giải về nhiều bài toán nhỏ

**Bài toán 4.** Cho đoạn thẳng $$AB = a$$. Vẽ về một phía của $$AB$$ các tia $$Ax, By$$ vuông góc với $$AB$$. Điểm $$C$$ di chuyển trên tia $$Ax$$, điểm $$D$$ di chuyển trên tia $$By$$ sao cho $$BC$$ vuông góc với $$AD$$ tại $$O$$. Tìm giá trị nhỏ nhất của tổng diện tích hai tam giác $$AOC$$ và $$BOD$$.

<figure class="ttt-figure"><img src="/public/ttt/190/figures/p23-fig2.svg" alt="Đoạn thẳng AB, hai tia Ax và By vuông góc AB, BC vuông góc AD tại O, OH vuông góc AB, M là trung điểm AB"><figcaption>Hình minh họa Bài toán 4: \(BC \perp AD\) tại \(O\), \(OH \perp AB\) và \(M\) là trung điểm của \(AB\).</figcaption></figure>

- **Phân tích.** Đặt $$S_{AOC} = S_1, \, S_{BOD} = S_2$$. Ta nghĩ đến biểu thị $$S_1 + S_2 = \frac{1}{2}AC \cdot h_1 + \frac{1}{2}BD \cdot h_2$$ ($$h_1, h_2$$ lần lượt là độ dài đường cao kẻ từ $$O$$ tới $$AC$$ và $$BD$$).

Tuy nhiên hướng đi này gặp bế tắc.

Từ đó ta nghĩ tới việc tìm liên hệ giữa $$S_1, S_2$$ với các diện tích của hình khác.

Đặt $$S_{AOB} = S_3, \, S_{COD} = S_4, \, S_{ABDC} = S$$.

Ta thấy $$S_3 = S_4$$ nên $$S_1 + S_2 = S - 2S_3$$, khi đó ta dự đoán rằng bài toán xảy ra đồng thời $$S$$ đạt giá trị nhỏ nhất và $$S_3$$ đạt giá trị lớn nhất.

Ta giải hai bài toán nhỏ sau:

*Bài 1. Tìm giá trị lớn nhất của $$S_3$$.*

*Bài 2. Tìm giá trị nhỏ nhất của $$S$$.*

*Lời giải.* Gọi $$H$$ là hình chiếu vuông góc của $$O$$ trên $$AB$$, $$M$$ là trung điểm của $$AB$$.

*(Xem tiếp trang 11)*

*(Tiếp theo trang 23 — đăng trên trang 7)*

Ta có

$$S_3 = \frac{1}{2}AB \cdot OH \le \frac{1}{2}AB \cdot OM = \frac{1}{2}a \cdot \frac{a}{2} = \frac{a^2}{4}. \quad (1)$$

Đẳng thức xảy ra khi $$H \equiv M$$

$$\Leftrightarrow \triangle AOB \text{ vuông cân tại } O$$

$$\Leftrightarrow \text{Tứ giác } ABCD \text{ là hình vuông}$$

$$\Leftrightarrow AC = BD = a.$$

Gọi $$I, K$$ lần lượt là trung điểm của $$AC, BD$$.

Ta có $$\widehat{DOK} = \widehat{ODK} = \widehat{OBA} = \widehat{IAO} = \widehat{IOA}$$

$$\Rightarrow \widehat{COI} + \widehat{COD} + \widehat{DOK} = \widehat{IOA} + \widehat{COI} + \widehat{COD} = 180^\circ.$$

Suy ra $$I, O, K$$ thẳng hàng

$$\Rightarrow AC + BD = 2(OI + OK) = 2IK \ge 2AB = 2a.$$

Ta lại có $$S = \frac{1}{2}(AC + BD) \cdot AB$$.

Do đó $$S \ge \frac{1}{2} \cdot 2a \cdot a = a^2$$. (2)

Đẳng thức xảy ra khi $$IK \parallel AB$$

$$\Leftrightarrow H \equiv M$$

$$\Leftrightarrow AC = BD = a.$$

Từ (1) và (2) suy ra $$S_1 + S_2 = S - 2S_3 \ge \frac{a^2}{2}$$.

Đẳng thức xảy ra khi $$AC = BD$$.

Vậy tổng diện tích hai tam giác $$AOC$$ và $$BOD$$ nhỏ nhất là $$\frac{a^2}{2}$$ khi $$AC = BD = a$$.

*(Kì sau đăng tiếp)*
