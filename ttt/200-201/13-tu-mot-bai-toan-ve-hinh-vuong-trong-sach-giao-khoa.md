---
layout: ttt_article
title: "Từ một bài toán về hình vuông trong sách giáo khoa"
issue: "200-201"
section: "Học ra sao?"
author: "Đoàn Quốc Việt (GV. THCS Nguyễn Bỉnh Khiêm, Vĩnh Bảo, Hải Phòng)"
pages: "13-14"
order: 130
---

*Bài viết này sẽ khai thác một bài toán hình học trong sách giáo khoa lớp 9. Trước hết ta xét bài toán sau:*

**Bài toán 1.** Cho hình vuông $$ABCD$$. Gọi $$I$$ là một điểm nằm giữa $$A$$ và $$B$$. Tia $$DI$$ và $$CB$$ cắt nhau tại $$K$$. Kẻ đường thẳng $$d$$ qua $$D$$ vuông góc với $$DI$$. Đường thẳng $$d$$ cắt $$BC$$ tại $$L$$. Chứng minh rằng

a) Tam giác $$DIL$$ là một tam giác cân.

b) Tổng $$\frac{1}{DI^2} + \frac{1}{DK^2}$$ không đổi khi $$I$$ thay đổi trên cạnh $$BC$$.

*(Bài 9, SGK toán 9 tập 1 trang 70)*

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/200-201/figures/tu-mot-bai-toan-ve-hinh-vuong-trong-sach-giao-khoa-fig1.svg" alt="Hình vẽ Bài toán 1 — Hình vuông ABCD với điểm I trên AB và đường thẳng d qua D vuông góc DI">
  <figcaption>Hình vẽ Bài toán 1: Hình vuông \(ABCD\), \(d \perp DI\) cắt \(BC\) tại \(L\).</figcaption>
</figure>

a) Xét hai tam giác $$ADI$$ và tam giác $$CDL$$ có

$$\widehat{DAI} = \widehat{DCL} (= 90^\circ);\quad AD = CD;\quad \widehat{ADI} = \widehat{CDL} \text{ (cùng phụ với } \widehat{CDI}\text{)}.$$

Suy ra $$\triangle ADI = \triangle CDL$$ (g.c.g).

Do đó $$DI = DL$$.

Suy ra $$\triangle DIL$$ cân tại $$D$$.

b) Áp dụng hệ thức về cạnh và đường cao trong tam giác $$DLK$$ vuông tại $$D$$ ta có

$$\frac{1}{DI^2} + \frac{1}{DK^2} = \frac{1}{DL^2} + \frac{1}{DK^2} = \frac{1}{DC^2}.$$

Vậy $$\frac{1}{DI^2} + \frac{1}{DK^2}$$ không đổi khi $$I$$ thay đổi trên cạnh $$BC$$.

**Nhận xét.** *Điểm $$C$$ và điểm $$D$$ có vai trò như nhau nên nếu kẻ đường thẳng $$d$$ đi qua $$C$$ ta cũng được hệ thức tương tự. Từ đó ta có bài toán sau:*

**Bài toán 2.** Cho tam giác $$ABC$$ vuông tại $$A$$ ($$AC > AB = a$$). Trên cạnh $$AC$$ lấy điểm $$B'$$ sao cho $$AB' = AB$$. Từ $$B'$$ kẻ đường thẳng song song với $$AB$$ cắt $$BC$$ tại $$D$$. Từ $$B$$ kẻ đường thẳng song song với $$AC$$ cắt $$AD$$ tại $$E$$. Chứng minh rằng

$$\frac{1}{AD^2} + \frac{1}{AE^2} = \frac{1}{BD^2} + \frac{1}{BC^2}.$$

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/200-201/figures/tu-mot-bai-toan-ve-hinh-vuong-trong-sach-giao-khoa-fig2.svg" alt="Hình vẽ Bài toán 2 — Tam giác vuông ABC với hình vuông ABC'B' và các điểm D, E">
  <figcaption>Hình vẽ Bài toán 2: Dựng hình vuông \(ABC'B'\) cạnh \(a\).</figcaption>
</figure>

Gọi $$C'$$ là giao điểm của $$B'D$$ và $$BE$$.

Ta có tứ giác $$ABC'B'$$ là hình vuông cạnh $$a$$. Theo bài toán 1 thì

$$\frac{1}{AD^2} + \frac{1}{AE^2} = \frac{1}{a^2};\quad \frac{1}{BD^2} + \frac{1}{BC^2} = \frac{1}{a^2}.$$

Suy ra $$\frac{1}{AD^2} + \frac{1}{AE^2} = \frac{1}{BD^2} + \frac{1}{BC^2}$$.

**Nhận xét.** *Trong bài toán 1 nếu thay hình vuông $$ABCD$$ bằng hình chữ nhật thì ta có bài toán sau:*

**Bài toán 3.** Cho hình chữ nhật $$ABCD$$ có $$AB = k \cdot AD$$ ($$k$$ là số dương cho trước). Qua $$A$$ kẻ đường thẳng $$d$$ bất kì cắt $$BC$$ tại $$M$$ và cắt $$CD$$ tại $$I$$. Chứng minh rằng $$\frac{1}{AM^2} + \frac{1}{(k \cdot AI)^2}$$ không đổi khi đường thẳng $$d$$ thay đổi đi qua $$A$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/200-201/figures/tu-mot-bai-toan-ve-hinh-vuong-trong-sach-giao-khoa-fig3.svg" alt="Hình vẽ Bài toán 3 — Hình chữ nhật ABCD với đường thẳng qua A cắt BC tại M, CD tại I và AE vuông góc AM">
  <figcaption>Hình vẽ Bài toán 3: Kẻ \(AE \perp AM\) (\(E \in DC\)).</figcaption>
</figure>

Kẻ $$AE$$ vuông góc với $$AM$$ ($$E \in DC$$).

Ta dễ dàng chứng minh $$\triangle ABM \sim \triangle ADE$$ (g.g).

Suy ra $$\frac{AM}{AE} = \frac{AB}{AD} = k \Rightarrow AM = k \cdot AE$$.

Do đó

$$\frac{1}{AM^2} + \frac{1}{(k \cdot AI)^2} = \frac{1}{(k \cdot AE)^2} + \frac{1}{(k \cdot AI)^2} = \frac{1}{k^2 \cdot AD^2}.$$

Vậy $$\frac{1}{AM^2} + \frac{1}{(k \cdot AI)^2}$$ không đổi.

**Nhận xét.** *Trong bài toán 1 nếu đường thẳng $$d$$ bất kì, không đi qua đỉnh của hình vuông và cắt hai cạnh và phần kéo dài hai cạnh còn lại của hình vuông thì ta có bài toán sau:*

**Bài toán 4.** Cho hình vuông $$ABCD$$ cạnh $$a$$. Trên đoạn $$AD$$ lấy điểm $$F$$ sao cho $$AD = k \cdot FD$$ ($$k$$ là số dương cho trước, $$k > 1$$). Từ $$F$$ kẻ đường thẳng $$d$$ bất kì cắt cạnh $$BC$$ tại $$M$$ và cắt đường thẳng $$CD$$ tại $$I$$. Chứng minh rằng $$\frac{1}{FM^2} + \frac{1}{(k \cdot FI)^2}$$ không đổi khi đường thẳng $$d$$ thay đổi đi qua $$F$$.

**Lời giải.** Kẻ $$FE \perp BC$$ ($$E \in BC$$) thì tứ giác $$CDFE$$ là hình chữ nhật.

<figure class="ttt-figure">
  <img src="/public/ttt/200-201/figures/tu-mot-bai-toan-ve-hinh-vuong-trong-sach-giao-khoa-fig4.svg" alt="Hình vẽ Bài toán 4 — Hình vuông ABCD với điểm F trên AD, FE vuông góc BC, FMI cắt BC tại M và CD tại I">
  <figcaption>Hình vẽ Bài toán 4: Hình chữ nhật \(CDFE\) trong hình vuông \(ABCD\).</figcaption>
</figure>

Theo bài toán 3 ta có

$$\frac{1}{FM^2} + \frac{1}{(k \cdot FI)^2} = \frac{1}{k^2 \cdot FD^2} = \frac{1}{k^2 \cdot \left(\frac{a}{k}\right)^2} = \frac{1}{a^2}.$$

Vậy $$\frac{1}{FM^2} + \frac{1}{(k \cdot FI)^2}$$ không đổi khi đường thẳng $$d$$ thay đổi đi qua $$F$$.

**Nhận xét.** *Từ bài toán 4 ta có bài toán sau:*

**Bài toán 5.** Cho hình vuông $$ABCD$$ cạnh $$a$$ không đổi. Trên hai cạnh $$CD$$ và $$DA$$ lần lượt lấy các điểm $$E$$ và $$F$$ sao cho $$EC = \frac{a}{m}$$; $$FD = \frac{a}{n}$$ ($$m, n$$ là các số cho trước lớn hơn 1). Từ $$F$$ kẻ đường thẳng bất kì cắt $$BC$$ tại $$M$$ và cắt $$CD$$ tại $$I$$. Từ $$E$$ kẻ đường thẳng bất kì cắt $$AB$$ tại $$N$$ và cắt $$BC$$ tại $$K$$. Chứng minh rằng

$$\frac{1}{FM^2} + \frac{1}{(n \cdot FI)^2} = \frac{1}{EN^2} + \frac{1}{(m \cdot EK)^2}.$$

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/200-201/figures/tu-mot-bai-toan-ve-hinh-vuong-trong-sach-giao-khoa-fig5.svg" alt="Hình vẽ Bài toán 5 — Hình vuông ABCD với hai đường thẳng FMI và ENK">
  <figcaption>Hình vẽ Bài toán 5: Hai cát tuyến \(FMI\) và \(ENK\) của hình vuông \(ABCD\).</figcaption>
</figure>

Theo bài toán 4 ta có

$$\frac{1}{FM^2} + \frac{1}{(n \cdot FI)^2} = \frac{1}{a^2};\quad \frac{1}{EN^2} + \frac{1}{(m \cdot EK)^2} = \frac{1}{a^2}.$$

Suy ra $$\frac{1}{FM^2} + \frac{1}{(n \cdot FI)^2} = \frac{1}{EN^2} + \frac{1}{(m \cdot EK)^2}$$.

Các bạn hãy tiếp tục khai thác để được các bài toán hay nhé.
