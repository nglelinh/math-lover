---
layout: ttt_article
title: "Gấp giấy"
issue: "147-148"
order: 400
pages: "40–41"
section: "Lịch sử Toán học"
author: "Hoàng Trọng Hảo"
---

## 1. Gấp giấy để chia đôi một đoạn thẳng

Từ một mảnh giấy hình vuông, ta có thể gấp đôi mảnh giấy này bằng cách đặt vừa khít mép giấy. Với mảnh giấy hình vuông $$ABCD$$, ta đặt $$2$$ đỉnh $$A, B$$ trùng nhau và $$C, D$$ trùng nhau rồi vuốt phẳng giấy sẽ tạo ra nếp gấp $$MN$$, với $$M, N$$ tương ứng là trung điểm $$AB$$ và $$CD$$ (hình vẽ).

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/gap-giay-fig1.svg" alt="Hình vuông ABCD với trung điểm M trên AB và N trên CD">
  <figcaption>Chia đôi cạnh hình vuông \(ABCD\).</figcaption>
</figure>

Như thế, ta đã chia một cạnh của hình vuông thành hai phần bằng nhau.

Nếu coi chiều dài cạnh hình vuông là $$1$$ đơn vị thì ta vừa tạo ra bốn đoạn thẳng có chiều dài bằng $$\frac{1}{2}$$ là $$AM, BM, CN$$ và $$DN$$.

Bây giờ, ta sẽ tìm cách gấp giấy để có thể tạo ra những đoạn thẳng có chiều dài bằng $$\frac{1}{3}, \frac{1}{4}\dots$$

## 2. Gấp giấy để chia ba một đoạn thẳng

Ta đặt hai điểm $$D$$ và $$M$$ trùng nhau. Nếp gấp sẽ cắt cạnh $$AD$$ tại $$P$$ và $$BC$$ tại $$Q, R$$ (hình vẽ).

Đặt $$AP = x$$, $$BQ = y$$ (với $$0 < x, y < 1$$).

Xét tam giác $$AMP$$ vuông tại $$A$$ có $$AM = \frac{1}{2}$$, $$AP = x$$ và $$PM = PD = 1 - x$$.

Theo định lí Pythagore ta có

$$AM^2 + AP^2 = PM^2 \Leftrightarrow \frac{1}{4} + x^2 = (1 - x)^2 \Leftrightarrow \frac{1}{4} + x^2 = 1 - 2x + x^2 \Leftrightarrow x = \frac{3}{8}.$$

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/gap-giay-fig2.svg" alt="Gấp đỉnh D trùng trung điểm M của AB để chia ba đoạn thẳng">
  <figcaption>Gấp đỉnh \(D\) trùng trung điểm \(M\) của \(AB\).</figcaption>
</figure>

Ta thấy $$\widehat{BMQ} = 90^\circ - \widehat{AMP} = \widehat{APM}$$.

Suy ra $$\triangle APM \sim \triangle BMQ$$ (g.g).

Do đó

$$\frac{AP}{AM} = \frac{BM}{BQ} \Leftrightarrow AP \cdot BQ = AM \cdot BM \Leftrightarrow \frac{3}{8} \cdot y = \frac{1}{4} \Leftrightarrow y = \frac{2}{3}.$$

Bây giờ, nếu ta trải phẳng tờ giấy về vị trí ban đầu là hình vuông thì $$CQ = BC - y = \frac{1}{3}$$.

## 3. Gấp giấy để chia một đoạn thẳng thành nhiều phần

Kazuo Haga, một giáo sư người Nhật Bản đã nghỉ hưu đưa ra phương pháp gấp giấy như sau: Giả sử sau một số bước, ta đã gấp được đoạn thẳng trên một cạnh, giả sử trên cạnh $$AB$$ là $$AM = k = \frac{1}{N}$$ (ta đã gấp được với $$N = 2, 3$$ như trên).

Bây giờ ta thực hiện lặp lại quá trình gấp giấy, với $$D, M$$ trùng nhau.

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/gap-giay-fig3.svg" alt="Phương pháp gấp giấy Kazuo Haga tổng quát với AM = k">
  <figcaption>Phương pháp gấp giấy tổng quát của Kazuo Haga.</figcaption>
</figure>

Bằng lập luận tương tự, ta có

$$x^2 + k^2 = (1 - x)^2 \Leftrightarrow x = \frac{1 - k^2}{2};$$

$$xy = k(1 - k) \Leftrightarrow \frac{1 - k^2}{2} \cdot y = k(1 - k) \Leftrightarrow y = \frac{2k}{1 + k}.$$

Đến đây, ta lại trải phẳng tờ giấy về vị trí ban đầu là hình vuông. Ta gấp giấy sao cho $$B$$ trùng $$Q$$ thì nếp gấp trên cạnh $$BC$$ là $$T$$. Ta được

$$BT = \frac{y}{2} = \frac{k}{1 + k} = \frac{\dfrac{1}{N}}{1 + \dfrac{1}{N}} = \frac{1}{N + 1}.$$

Nghĩa là ta đã dựng được một đoạn thẳng bằng $$\frac{1}{N + 1}$$ trên đoạn thẳng $$BC$$.

Theo nguyên lí quy nạp, bằng việc gấp giấy, ta có thể gấp được tất cả các đoạn thẳng bằng $$\frac{1}{N}$$, với $$N$$ là số nguyên dương bất kì, $$N > 1$$.

## 4. Một số bài toán gấp giấy

**Bài toán 1.** Một mảnh giấy hình chữ nhật có chiều dài là $$12\text{ cm}$$ và chiều rộng là $$8\text{ cm}$$. Người ta gấp giấy theo nếp gấp là đoạn thẳng $$AB$$, với $$AE = 8\text{ cm}$$. Sau đó gấp giấy tại $$C$$ dọc theo đường thẳng $$AB$$ để được hình dưới. Tính diện tích phần tô đậm.

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/gap-giay-fig4.svg" alt="Mảnh giấy hình chữ nhật 12 cm x 8 cm gấp theo nếp AB">
  <figcaption>Mảnh giấy hình chữ nhật ban đầu (Bài toán 1).</figcaption>
</figure>

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/gap-giay-fig5.svg" alt="Hình sau khi gấp mảnh giấy hình chữ nhật với phần tô đậm BEFD">
  <figcaption>Hình sau khi gấp (Bài toán 1).</figcaption>
</figure>

**Lời giải.** Ta thấy các tam giác $$EAB, DBC, ECF, DAF$$ vuông cân tương ứng tại $$E, D, E, D$$. Từ đó $$EB = EA = 8\text{ cm}$$, $$EC = EF = 4\text{ cm} \Rightarrow AF = 4\text{ cm}$$.

Từ định lí Pythagore ta có $$AF^2 = 2DF^2$$.

Suy ra

$$S_{BEFD} = S_{EAB} - S_{ADF} = \frac{1}{2} \cdot BE^2 - \frac{1}{2} \cdot DF^2 = \frac{1}{2} \cdot BE^2 - \frac{1}{4} \cdot AF^2 = 32 - 4 = 28 \text{ (cm}^2\text{)}.$$

**Bài toán 2.** Cho mảnh giấy hình tam giác $$ABC$$. Người ta gấp mảnh giấy theo đoạn thẳng $$DE$$ như hình vẽ. Biết diện tích tam giác $$ABC$$ gấp đôi diện tích phần sau khi gấp giấy $$ADECFGH$$. Diện tích phần tô đậm là $$10\text{ cm}^2$$. Tính diện tích tam giác $$ABC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/gap-giay-fig6.svg" alt="Tam giác ABC gấp theo đoạn thẳng DE với phần chồng tô đậm">
  <figcaption>Hình vẽ Bài toán 2.</figcaption>
</figure>

*(Xem tiếp trang 47)*

*(Tiếp theo trang 41)*

**Lời giải.** So sánh diện tích, ta thấy $$S_{ABC} - S_{ADECFGH} = S$$, với $$S$$ là diện tích phần tô đậm.

Mà $$S_{ABC} = 2S_{ADECFGH}$$ nên $$S_{ABC} = 3S = 30\text{ (cm}^2\text{)}$$.

**Bài toán 3.** Một mảnh giấy hình chữ nhật $$ABCD$$ được gấp theo nếp gấp là đường chéo $$AC$$ như hình vẽ. Biết $$AB = 8\text{ cm}$$, $$BC = 4\text{ cm}$$. Tính diện tích phần tô đậm.

<figure class="ttt-figure"><img src="/public/ttt/147-148/figures/gap-giay-fig1.svg" alt="Hình chữ nhật ABCD gấp theo đường chéo AC, tạo ra tam giác AEC được tô đậm"><figcaption>Hình minh họa Bài toán 3: gấp hình chữ nhật \(ABCD\) theo đường chéo \(AC\).</figcaption></figure>

**Lời giải.** Đặt $$BE = x\text{ (cm)}$$, $$0 < x < 8$$.

Ta có $$EC = EA = 8 - x$$.

Theo định lí Pythagore ta có

$$EB^2 + BC^2 = EC^2 \Leftrightarrow x^2 + 16 = (8 - x)^2 \Leftrightarrow x = 3.$$

Vậy $$S_{BEC} = BE \cdot BC : 2 = 5 \cdot 4 : 2 = 10\text{ (cm}^2\text{)}$$.

**Bài toán 4.** Cho tứ giác $$ABCD$$ có $$AB = BC = CD = 4\text{ cm}$$ và $$\angle ABC = 90^\circ$$, $$\angle BCD = 150^\circ$$.

a) Tính số đo các góc $$A, D$$.
b) Tính diện tích tứ giác $$ABCD$$.

**Nhận xét.** Bạn đọc tự giải bài toán này theo gợi ý của hình vẽ. Để giải nhanh câu a), ta gấp giấy bằng cách đặt $$A$$ trùng $$C$$, nếp gấp là $$BE$$. Tương tự, đặt $$D$$ trùng $$B$$ thì nếp gấp là $$CE$$.

<figure class="ttt-figure"><img src="/public/ttt/147-148/figures/gap-giay-fig2.svg" alt="Tứ giác ABCD có AB = BC = CD = 4 cm, góc B bằng 90 độ, góc C bằng 150 độ với các nếp gấp BE và CE"><figcaption>Hình minh họa Bài toán 4: các nếp gấp \(BE\) và \(CE\) trên tứ giác \(ABCD\).</figcaption></figure>

Từ đó $$\angle A = \angle ECB = 75^\circ$$, $$\angle D = \angle EBC = 45^\circ$$.
