---
layout: ttt_article
title: "Một số bài toán cực trị hình học trong đề thi chọn học sinh giỏi năm học 2025-2026"
issue: "280"
month: 5
year: 2026
lang: vi
section: "Dạy - Học (Chương trình Giáo dục Phổ thông mới - Chương trình 2018)"
author: "Vũ Nguyên Duy (Trường THPT chuyên Huỳnh Mẫn Đạt, An Giang)"
pages: "10-13"
order: 10
permalink: /ttt/280/10-mot-so-bai-toan-cuc-tri-hinh-hoc-trong-de-thi-chon-hsg-2025-2026/
---

### Bài toán 1

Cho hình thang $$ABCD$$ vuông tại $$A$$ và $$B$$. $$E$$ là điểm cố định trên cạnh $$AB$$ ($$E$$ khác $$A, B$$), $$M$$ và $$N$$ lần lượt thay đổi trên tia $$AD$$ và $$BC$$ sao cho $$\widehat{MEN} = 90^\circ$$. Tìm vị trí của điểm $$M$$ trên $$AD$$ và điểm $$N$$ trên $$BC$$ sao cho diện tích tam giác $$MEN$$ nhỏ nhất.

<figure class="ttt-figure">
  <img src="/public/ttt/280/figures/10-mot-so-bai-toan-cuc-tri-hinh-hoc-fig1.svg" alt="Hình minh họa Bài toán 1">
  <figcaption>Hình 1: Hình thang vuông \(ABCD\) với \(\widehat{MEN} = 90^\circ\) và \(\widehat{MEA} = \widehat{ENB} = \alpha\).</figcaption>
</figure>

**Phân tích.** Ở đây ta thấy $$\widehat{A} = \widehat{B} = \widehat{MEN} = 90^\circ$$ nên $$\widehat{MEA} = \widehat{ENB}$$. Mặt khác, $$E$$ cố định trên $$AB$$ nên $$EB, EA$$ không đổi. Chú ý đẳng thức lượng giác $$\sin^2\alpha + \cos^2\alpha = 1$$.

**Lời giải.** Dễ thấy $$\widehat{MEA} = \widehat{ENB}$$ (do cùng phụ với góc $$NEB$$). Đặt $$\widehat{MEA} = \widehat{ENB} = \alpha$$ ta có

$$S_{MEN} = \frac{1}{2}EM \cdot EN = \frac{1}{2} \cdot \frac{EA}{\cos\alpha} \cdot \frac{EB}{\sin\alpha} \ge \frac{EA \cdot EB}{\sin^2\alpha + \cos^2\alpha} = EA \cdot EB$$

(không đổi do $$A, B, E$$ cố định).

Đẳng thức xảy ra khi $$\sin\alpha = \cos\alpha \Leftrightarrow \alpha = 45^\circ$$, khi đó $$AM = AE$$ và $$BN = BE$$.

Vậy giá trị nhỏ nhất của $$S_{MEN}$$ bằng $$EA \cdot EB$$ khi $$AM = AE$$ và $$BN = BE$$.

### Bài toán 2

Cho hình vuông $$ABCD$$ cạnh bằng $$a$$. Điểm $$M$$ di động trên tia $$BC$$ ($$M$$ khác $$B$$). Hai tia $$AM$$ và $$DC$$ cắt nhau tại $$N$$. Tìm vị trí của điểm $$M$$ để tích $$AM \cdot AN$$ đạt giá trị nhỏ nhất.

**Lời giải.** Đặt $$\widehat{BAM} = \widehat{AND} = \alpha$$.

<figure class="ttt-figure">
  <img src="/public/ttt/280/figures/10-mot-so-bai-toan-cuc-tri-hinh-hoc-fig2.svg" alt="Hình minh họa Bài toán 2">
  <figcaption>Hình 2: Hình vuông \(ABCD\) với \(\widehat{BAM} = \widehat{AND} = \alpha\).</figcaption>
</figure>

Ta có

$$AM \cdot AN = \frac{AB}{\cos\alpha} \cdot \frac{AD}{\sin\alpha} \ge \frac{a^2}{\dfrac{1}{2}(\sin^2\alpha + \cos^2\alpha)} = 2a^2.$$

$$AM \cdot AN = 2a^2$$ khi $$\sin\alpha = \cos\alpha \Leftrightarrow \alpha = 45^\circ$$, khi đó $$M \equiv N \equiv C$$.

Vậy $$AM \cdot AN$$ nhỏ nhất bằng $$2a^2$$ khi $$M \equiv C$$.

### Bài toán 3

Một cái bục có mặt cắt là hình vuông $$ABCD$$ độ dài cạnh bằng $$1\text{ mét}$$ được kê sát vào bức tường. Một người muốn đặt cái thang một đầu ở mặt đất tại điểm $$M$$ và đầu kia tại điểm $$N$$ trên tường sao cho thang đó tựa vào vị trí đỉnh $$C$$ của bục. Chiều dài của thang ngắn nhất bằng bao nhiêu mét để có thể làm được điều này?

<figure class="ttt-figure">
  <img src="/public/ttt/280/figures/10-mot-so-bai-toan-cuc-tri-hinh-hoc-fig3.svg" alt="Hình minh họa Bài toán 3">
  <figcaption>Hình 3: Chiếc thang \(MN\) tựa vào đỉnh \(C\) của bục hình vuông \(ABCD\) sát tường.</figcaption>
</figure>

**Lời giải.** Đặt $$AM = x, AN = y$$ ($$x, y > 0$$).

Theo định lí Thales, ta có $$\dfrac{AD}{AM} = \dfrac{NC}{NM}$$ và $$\dfrac{AB}{AN} = \dfrac{MC}{MN}$$.

Cộng theo vế hai đẳng thức trên, ta được

$$\frac{AD}{AM} + \frac{AB}{AN} = \frac{NC + MC}{NM} \text{ hay } \frac{1}{x} + \frac{1}{y} = 1.$$

Ta có $$1 = \dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x + y}$$, suy ra $$x + y \ge 4$$.

Do đó $$MN^2 = x^2 + y^2 \ge \dfrac{1}{2}(x + y)^2 \ge 8$$, suy ra $$MN \ge 2\sqrt{2}$$.

$$MN = 2\sqrt{2}$$ khi $$x = y = 2$$.

Vậy chiều dài ngắn nhất của thang là $$2\sqrt{2}$$ khi $$AM = AN = 2\text{ m}$$.

### Bài toán 4

Hai bể cá hình tròn lần lượt có tâm $$A$$, bán kính $$r_1 = 10\text{ m}$$ và tâm $$B$$, bán kính $$r_2 = 20\text{ m}$$, $$AB = 60\text{ m}$$, ở gần một con kênh có bờ là một đường thẳng $$d$$ song song với $$AB$$. Khoảng cách từ $$A, B$$ đến bờ kênh là $$40\text{ m}$$. Người ta cần chọn một vị trí $$M$$ trên bờ kênh để lắp máy bơm nước đến hai bể. Các ống dẫn nước $$MN, MP$$ là các đoạn thẳng nối từ $$M$$ đến mép bể. Hỏi tổng độ dài hai ống dẫn nước nhỏ nhất là bao nhiêu (biết rằng chênh lệch về độ cao của các bể so với bờ kênh là không đáng kể). *(Trích đề thi chọn học sinh giỏi tỉnh Thanh Hóa)*

<figure class="ttt-figure">
  <img src="/public/ttt/280/figures/10-mot-so-bai-toan-cuc-tri-hinh-hoc-fig4.svg" alt="Hình minh họa đề Bài toán 4">
  <figcaption>Hình 4: Hai bể cá tròn tâm \(A, B\) cách bờ kênh \(d\) một khoảng \(40\text{ m}\).</figcaption>
</figure>

**Lời giải.** Dựng đường tròn tâm $$C$$ đối xứng với đường tròn tâm $$A$$ qua đường thẳng $$d$$. Gọi $$N'$$ là điểm đối xứng với $$N$$ qua đường thẳng $$d$$. Khi đó $$N' \in (C)$$, $$MN = MN'$$.

Gọi $$E, F$$ lần lượt là giao điểm của $$BC$$ với đường tròn $$(B), (C)$$.

<figure class="ttt-figure">
  <img src="/public/ttt/280/figures/10-mot-so-bai-toan-cuc-tri-hinh-hoc-fig5.svg" alt="Hình minh họa lời giải Bài toán 4">
  <figcaption>Hình 5: Dựng đường tròn tâm \(C\) đối xứng với \((A)\) qua \(d\).</figcaption>
</figure>

Ta có

$$MN' + N'C = MN' + r_1 \ge MC, \qquad MP + BP = MP + r_2 \ge MB.$$

Suy ra $$MN' + MP + r_1 + r_2 \ge MC + MB \ge BC$$ hay $$MN + MP + r_1 + r_2 \ge r_1 + r_2 + EF$$, suy ra $$MN + MP \ge EF$$.

Dấu đẳng thức xảy ra khi $$M$$ là giao điểm của $$BC$$ với đường thẳng $$d$$, $$N$$ là điểm đối xứng của $$F$$ qua đường thẳng $$d$$. $$M$$ là trung điểm của $$HK$$ nên $$MH = MK = 30\text{ (m)}$$, $$MC = MB = 50\text{ (m)}$$.

Tổng độ dài hai ống nước là:

$$EF = (MC - r_1) + (MB - r_2) = 70\text{ (m)}.$$

Vậy tổng độ dài hai ống nước nhỏ nhất bằng $$70\text{ m}$$.

### Bài toán 5

Gia đình ông Minh muốn thiết kế tiểu cảnh cho khu vườn hình vuông $$ABCD$$ có cạnh dài $$10\text{ mét}$$ theo phương án sau: xác định trung điểm $$M, N$$ của các cạnh $$AB, CD$$, vẽ đường tròn đường kính $$MN$$ và hai đường tròn tiếp xúc ngoài với nhau, đồng thời tiếp xúc trong với đường tròn đường kính $$MN$$ tại $$M, N$$ (như hình vẽ). Tại bốn góc của khu vườn, ông Minh lát gạch; phần không tô màu dùng để trồng cỏ và phần còn lại dùng để trồng hoa.

a) Tính diện tích phần lát gạch.

b) Biết mỗi mét vuông trồng cỏ chi phí hết $$120$$ nghìn đồng, mỗi mét vuông trồng hoa chi phí hết $$280$$ nghìn đồng. Tính tổng chi phí (nghìn đồng) cho khu vườn trồng hoa và cỏ trong trường hợp diện tích trồng cỏ là lớn nhất (lấy $$\pi = 3,14$$). *(Trích đề thi chọn học sinh giỏi tỉnh Ninh Bình)*

<figure class="ttt-figure">
  <img src="/public/ttt/280/figures/10-mot-so-bai-toan-cuc-tri-hinh-hoc-fig6.svg" alt="Hình minh họa Bài toán 5">
  <figcaption>Hình 6: Sơ đồ thiết kế khu vườn hình vuông \(ABCD\) cạnh \(10\text{ m}\).</figcaption>
</figure>

**Lời giải.**

a) Diện tích khu vườn hình vuông là $$10^2 = 100\text{ (m}^2\text{)}$$.

Diện tích hình tròn lớn (trồng cỏ và hoa) là $$\pi \cdot 5^2 = 78,5\text{ (m}^2\text{)}$$.

Từ đó suy ra diện tích phần lát gạch là $$100 - 78,5 = 21,5\text{ (m}^2\text{)}$$.

b) Gọi bán kính của hai hình tròn trồng hoa là $$x, y\text{ (m)}$$ ($$0 < x, y < 5$$).

Ta có $$2x + 2y = MN = 10$$ nên $$x + y = 5$$.

Diện tích phần trồng hoa là $$\pi(x^2 + y^2)$$.

Diện tích phần trồng cỏ là $$25\pi - \pi(x^2 + y^2)$$.

Ta có $$x^2 + y^2 \ge \dfrac{1}{2}(x + y)^2 = \dfrac{25}{2}$$.

Do đó $$25\pi - \pi(x^2 + y^2) \le \dfrac{25}{2}\pi = 39,25$$.

Diện tích phần trồng cỏ lớn nhất là $$39,25\text{ (m}^2\text{)}$$ khi $$x = y = 2,5\text{ (m)}$$.

Tổng chi phí khi diện tích trồng cỏ lớn nhất là

$$39,25 \cdot 120 + 39,25 \cdot 280 = 15\,700\text{ (nghìn đồng)}.$$

### Bài toán 6

Công ty quảng cáo Y cần thiết kế một khối trang trí hình hộp chữ nhật: mỗi cạnh của hình hộp chữ nhật về phía ngoài gắn một thanh trang trí có độ dài bằng độ dài cạnh đó, với giá thành $$g$$ (đơn vị: triệu đồng) của một thanh dài $$l$$ (đơn vị: mét) tỉ lệ thuận với bình phương độ dài của nó, tính theo công thức: $$g = \dfrac{1}{4}l^2$$. Tất cả phần không gian bên trong của hình hộp chữ nhật đã cho được chế tạo bằng vật liệu trong suốt, với giá thành $$2$$ triệu đồng cho $$1\text{ m}^3$$. Biết rằng tổng chi phí để chế tạo cả khối là $$1$$ triệu đồng. Hỏi tổng độ dài của tất cả các thanh trang trí lớn nhất là bao nhiêu? *(Trích đề thi chọn học sinh giỏi tỉnh Phú Thọ)*

**Lời giải.** Gọi $$x, y, z$$ (đơn vị mét), ($$x, y, z > 0$$) là độ dài của chiều dài, chiều rộng và chiều cao của khối trang trí.

Vì hình hộp chữ nhật có $$4$$ cạnh là chiều dài, $$4$$ cạnh là chiều rộng và $$4$$ cạnh là chiều cao nên tổng giá thành để trang trí các cạnh là

$$S = 4\left(\frac{1}{4}x^2\right) + 4\left(\frac{1}{4}y^2\right) + 4\left(\frac{1}{4}z^2\right) = x^2 + y^2 + z^2\text{ (triệu đồng)}.$$

Giá thành để trang trí không gian bên trong là $$P = 2xyz$$ (triệu đồng).

Suy ra tổng giá thành để trang trí là

$$S + P = x^2 + y^2 + z^2 + 2xyz = 1\text{ (triệu đồng)}.$$

Ta cần tìm giá trị lớn nhất của biểu thức $$Q = 4(x + y + z)$$.

Từ hệ thức $$x^2 + y^2 + z^2 + 2xyz = 1$$, suy ra

$$1 - x^2 = y^2 + z^2 + 2xyz \ge 2yz + 2xyz = 2yz(1 + x),$$

dẫn đến $$1 - x \ge 2yz$$, suy ra $$x < 1$$.

Tương tự, ta cũng có $$y, z < 1$$.

Vì trong ba số $$x - \dfrac{1}{2}, y - \dfrac{1}{2}, z - \dfrac{1}{2}$$ có ít nhất hai số cùng không âm hoặc không dương, giả sử hai số này là $$y - \dfrac{1}{2}, z - \dfrac{1}{2}$$ thì ta có $$\left(y - \dfrac{1}{2}\right)\left(z - \dfrac{1}{2}\right) \ge 0$$ hay $$yz \ge \dfrac{1}{2}(y + z) - \dfrac{1}{4}$$. Do đó

$$1 - x \ge 2yz \ge 2\left(\frac{1}{2}(y + z) - \frac{1}{4}\right) = y + z - \frac{1}{2}$$

hay $$x + y + z \le \dfrac{3}{2}$$.

Suy ra $$Q = 4(x + y + z) \le 6$$.

Dấu đẳng thức xảy ra khi $$x = y = z = \dfrac{1}{2}$$.

Vậy tổng độ dài của tất cả các thanh trang trí lớn nhất là $$6\text{ mét}$$ khi chiều dài, chiều rộng và chiều cao đều có độ dài bằng $$0,5\text{ mét}$$.

### Bài toán 7

Một ô cửa được thiết kế hình ngũ giác có chu vi bằng $$4\text{ mét}$$, phía dưới là hình chữ nhật, phía trên là một tam giác đều. Tìm chiều dài cạnh tam giác đều để ô cửa nhận được nhiều ánh sáng nhất. *(Trích đề thi chọn học sinh giỏi tỉnh Sơn La)*

<figure class="ttt-figure">
  <img src="/public/ttt/280/figures/10-mot-so-bai-toan-cuc-tri-hinh-hoc-fig7.svg" alt="Hình minh họa Bài toán 7">
  <figcaption>Hình 7: Ô cửa hình ngũ giác gồm hình chữ nhật và tam giác đều cạnh \(x\).</figcaption>
</figure>

**Lời giải.** Gọi $$x\text{ (m)}$$ là chiều dài cạnh của tam giác đều.

Chu vi ô cửa bao gồm ba cạnh hình chữ nhật và hai cạnh tam giác đều và có độ dài bằng $$4\text{ m}$$ nên độ dài cạnh còn lại của hình chữ nhật là $$\dfrac{4 - 3x}{2}$$.

Diện tích ô cửa là

$$S = x\left(\frac{4 - 3x}{2}\right) + \frac{x^2\sqrt{3}}{4} = \left(\frac{\sqrt{3} - 6}{4}\right)x^2 + 2x.$$

Đặt $$k = \dfrac{6 - \sqrt{3}}{4} > 0$$ thì

$$S = -kx^2 + 2x = -k\left(x - \frac{1}{k}\right)^2 + \frac{1}{k} \le \frac{1}{k} = \frac{4}{6 - \sqrt{3}} = \frac{24 + 4\sqrt{3}}{33}.$$

Dấu đẳng thức xảy ra khi $$x = \dfrac{24 + 4\sqrt{3}}{33}$$.

### Bài toán 8

Một khu sân trường hình chữ nhật được thiết kế làm khu sân chơi bãi tập có kích thước theo bản vẽ như trong hình. Nhà trường có thiết kế hai khu vệ sinh dành cho giáo viên và học sinh ở hai vị trí $$C$$ và $$H$$. Trên cạnh $$SE$$, người ta muốn chọn một vị trí $$M$$ để khoan giếng cấp nước cho hai khu vệ sinh. Hỏi đoạn đường ống ngắn nhất để dẫn nước từ $$M$$ đến hai khu vệ sinh là bao nhiêu mét?

<figure class="ttt-figure">
  <img src="/public/ttt/280/figures/10-mot-so-bai-toan-cuc-tri-hinh-hoc-fig8.svg" alt="Hình minh họa đề Bài toán 8">
  <figcaption>Hình 8: Bản vẽ sân trường hình chữ nhật \(SEHF\) với hai vị trí \(C\) và \(H\).</figcaption>
</figure>

**Lời giải 1.** Đặt $$SM = x$$, $$0 < x < 120$$.

Sử dụng bất đẳng thức Minkowski, ta có

$$\begin{aligned}
MC + MH &= \sqrt{x^2 + 35^2} + \sqrt{(120 - x)^2 + 80^2} \\
&\ge \sqrt{(x + 120 - x)^2 + (35 + 80)^2} \\
&= \sqrt{120^2 + 115^2} \approx 166.
\end{aligned}$$

Dấu đẳng thức xảy ra khi $$80x = 35(120 - x)$$ hay $$x = \dfrac{840}{23}$$.

Vậy đoạn đường ống ngắn nhất bằng $$166\text{ m}$$.

**Lời giải 2.** Gọi $$K$$ là điểm đối xứng của $$C$$ qua $$SE$$, khi đó $$SK = SC = 35\text{ m}$$ và $$MK = MC$$ (theo tính chất đối xứng).

<figure class="ttt-figure">
  <img src="/public/ttt/280/figures/10-mot-so-bai-toan-cuc-tri-hinh-hoc-fig9.svg" alt="Hình minh họa Lời giải 2 Bài toán 8">
  <figcaption>Hình 9: Lấy điểm \(K\) đối xứng với \(C\) qua \(SE\).</figcaption>
</figure>

Ta có

$$MC + MH = MK + MH \ge KH = \sqrt{(KS + SC + CF)^2 + FH^2} = \sqrt{(35 + 35 + 45)^2 + 120^2} \approx 166.$$

Dấu đẳng thức xảy ra khi $$M$$ là giao điểm của $$KH$$ và $$SE$$.

Vậy đoạn đường ống ngắn nhất bằng $$166\text{ m}$$.

**Nhận xét.** Lời giải 1 mang tính đại số hóa, giúp trình bày bài toán một cách chặt chẽ và nhanh gọn. Trong đó ta đã sử dụng bất đẳng thức Minkowski, với các số thực $$a, b, c, d$$ ta có $$\sqrt{a^2 + b^2} + \sqrt{c^2 + d^2} \ge \sqrt{(a + c)^2 + (b + d)^2}$$, dấu đẳng thức xảy ra khi $$ad = bc$$. Lời giải 2 dùng phép đối xứng trục rất quen thuộc ở một số bài toán. Phương pháp đối xứng trục mang tính trực quan, giúp học sinh dễ dàng thấy được đường đi ngắn nhất thông qua hình vẽ và giải quyết nhanh bằng định lí Pythagore.
