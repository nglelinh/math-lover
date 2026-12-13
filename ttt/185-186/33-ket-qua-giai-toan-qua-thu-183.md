---
layout: ttt_article
title: "Kết quả Giải toán qua thư — Số 183"
issue: "185-186"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung, Hồ Quang Vinh, Bùi Mạnh Tùng, Cao Văn Dũng, Trịnh Hoài Dương, Nguyễn Minh Hà"
pages: "33–35"
order: 33
---

## Bài 1(183)

Với mỗi số nguyên dương $$a$$, kí hiệu $$S(a)$$ là tổng tất cả các chữ số của số $$a$$. Hãy tìm giá trị nhỏ nhất của $$S(4020n)$$ với $$n$$ là số nguyên dương.

**Lời giải.** Ta có $$4020 \vdots 3 \Rightarrow 4020n \vdots 3 \Rightarrow S(4020n) \vdots 3 \Rightarrow S(4020n) \in \{3;\ 6;\ 9;\ 12;\ \dots\}$$.

Ta nhận thấy với $$n = 5$$ thì $$4020 \cdot n = 4020 \cdot 5 = 20100$$. Mà $$S(20100) = 3$$.

Vậy giá trị nhỏ nhất của $$S(4020n)$$ là $$3$$ tương ứng với $$n = 5$$.

**Nhận xét.** Bài toán sử dụng dấu hiệu “một số chia hết cho 3 thì tổng các chữ số của nó cũng chia hết cho 3”. Xin được khen bạn đã có lời giải đúng: *Vũ Minh Nguyệt*, 6E, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**.

*PHÙNG KIM DUNG*

## Bài 2(183)

Cho tam giác $$ABC$$ với $$AB < AC$$, đường cao $$AH$$, trung tuyến $$AM$$. Biết rằng $$\widehat{BAH} = \widehat{HAM} = \widehat{MAC}$$. Chứng minh rằng tam giác $$ABC$$ là tam giác vuông.

**Lời giải.** Ta có $$\triangle ABH = \triangle AMH$$ (g.c.g).

Suy ra $$HB = HM = \frac{1}{2}MB$$.

Kẻ $$MN \perp AC$$ ($$N \in AC$$). Khi đó ta có $$\triangle ANM = \triangle AHM$$.

Suy ra $$MN = MH = \frac{1}{2}MB = \frac{1}{2}MC$$.

<figure class="ttt-figure">
<img src="/public/ttt/185-186/figures/33-ket-qua-giai-toan-qua-thu-183-fig1.svg" alt="Hình vẽ tam giác ABC với đường cao AH, trung tuyến AM và MN vuông góc AC">
<figcaption>Hình minh họa lời giải Bài 2(183).</figcaption>
</figure>

Trong tam giác vuông $$MNC$$ có

$$MN = \frac{1}{2}MC \Rightarrow \widehat{NCM} = 30^\circ \Rightarrow \widehat{HAC} = 90^\circ - \widehat{ACH} = 90^\circ - 30^\circ = 60^\circ.$$

Do đó

$$\widehat{MAN} = \widehat{MAH} = \widehat{HAB} = \frac{1}{2} \cdot 60^\circ = 30^\circ.$$

Suy ra $$\widehat{BAC} = 90^\circ \Rightarrow \triangle ABC$$ vuông tại $$A$$.

**Nhận xét.** Tam giác vuông $$ABC$$ có $$\widehat{ACB} = 30^\circ$$, $$\widehat{ABC} = 60^\circ$$ nói trên còn được gọi là nửa tam giác đều. Số bài giải gửi về tòa soạn tương đối nhiều. Các bạn sau có lời giải gọn hơn cả: *Lê Đăng Quang*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Hán Vũ Long*, *Trần Anh Vũ*, *Phùng Đăng Dương*, 7C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Nguyễn Thanh Tiến*, *Nguyễn Thị Hiền Diệu*, *Lê Minh Long*, *Nguyễn Quang Đức*, *Trịnh Duy Đạt*, *Lê Đức Chính*, 7B, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Phạm Ngọc Trinh*, *Trần Phương Mai*, 7B, THCS Hồ Xuân Hương, Quỳnh Lưu; *Trần Thiên Ngân*, *Lưu Bảo Phúc*, *Phạm Thị Khánh Huyền*, *Bùi Đoàn Hà Trang*, *Trần Trọng Huy*, 7A, THCS Cao Xuân Huy, Diễn Châu; *Nguyễn Lê Hưng*, *Đinh Thị Việt Hà*, *Trần Tùng Chi*, *Nguyễn Trần Khánh Huyền*, *Võ Văn Hải*, 7D, THCS Đặng Thai Mai, TP. Vinh; *Phùng Lê Anh Đức*, 7A1, THCS Hải Hòa, thị xã Cửa Lò, **Nghệ An**; *Hồ Xuân Hiệp*, 7A, THCS Lê Bình, Hương Sơn, **Hà Tĩnh**.

*HỒ QUANG VINH*

## Bài 3(183)

Giải hệ phương trình

$$\begin{cases} 4\sqrt{3x + 4y} + \sqrt{8 - x + y} = 23 \\ 3\sqrt{8 - x + y} - 2\sqrt{38 + 6x - 13y} = 5. \end{cases}$$

**Lời giải.** ĐKXĐ: $$3x + 4y \ge 0$$; $$8 - x + y \ge 0$$; $$38 + 6x - 13y \ge 0$$.

Đặt $$a = \sqrt{3x + 4y}$$; $$b = \sqrt{8 - x + y}$$; $$c = \sqrt{38 + 6x - 13y}$$; $$a, b, c \ge 0$$.

Hệ phương trình đã cho trở thành:

$$\begin{cases} 4a = 23 - b & (1) \\ 2c = 3b - 5 & (2) \\ a^2 + 9b^2 + c^2 = 110 & (3) \end{cases}$$

Thay $$(1)$$ và $$(2)$$ vào $$(3)$$ ta được

$$\left(\frac{23 - b}{4}\right)^2 + 9b^2 + \left(\frac{3b - 5}{2}\right)^2 = 110$$

$$\Leftrightarrow 181b^2 - 166b - 1131 = 0$$

$$\Leftrightarrow b = 3 \text{ (thỏa mãn) hoặc } b = \frac{-377}{181} \text{ (loại)}.$$

Từ đó giải được $$a = 5$$.

Vậy hệ phương trình có nghiệm duy nhất $$(x; y) = (3; 4)$$.

**Nhận xét.** Sau khi tìm ra mối liên hệ giữa ba căn thức, bài toán được giải bằng phương pháp thế quen thuộc. Hai bạn sau có lời giải tốt: *Nguyễn Thị Quỳnh Chi*, 8A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Thu Hiền*, 8A3, THCS Thị trấn Kỳ Sơn, Kỳ Sơn, **Hòa Bình**.

*BÙI MẠNH TÙNG*

## Bài 4(183)

Cho $$a, b, c$$ là các số thực dương. Chứng minh rằng

$$\frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a} \ge \frac{1}{\sqrt{2}}\left(\sqrt{a^2 + b^2} + \sqrt{b^2 + c^2} + \sqrt{c^2 + a^2}\right).$$

Đẳng thức xảy ra khi nào?

**Lời giải.** Sử dụng bất đẳng thức AM-GM ta có

$$\frac{a^2 + b^2}{b} + 2b \ge 2\sqrt{2(a^2 + b^2)} \quad \text{hay} \quad \frac{a^2}{b} \ge 2\sqrt{2}\sqrt{a^2 + b^2} - 3b.$$

Do đó, với chú ý rằng $$\frac{1}{\sqrt{2}}\sqrt{x^2 + y^2} \ge \frac{1}{2}(x + y)$$, ta có

$$\frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a} \ge 2\sqrt{2}\left(\sqrt{a^2 + b^2} + \sqrt{b^2 + c^2} + \sqrt{c^2 + a^2}\right) - 3(a + b + c)$$

$$= \frac{1}{\sqrt{2}}\left(\sqrt{a^2 + b^2} + \sqrt{b^2 + c^2} + \sqrt{c^2 + a^2}\right) + \frac{3}{\sqrt{2}}\left(\sqrt{a^2 + b^2} + \sqrt{b^2 + c^2} + \sqrt{c^2 + a^2}\right) - 3(a + b + c)$$

$$\ge \frac{1}{\sqrt{2}}\left(\sqrt{a^2 + b^2} + \sqrt{b^2 + c^2} + \sqrt{c^2 + a^2}\right) + 3(a + b + c) - 3(a + b + c)$$

$$= \frac{1}{\sqrt{2}}\left(\sqrt{a^2 + b^2} + \sqrt{b^2 + c^2} + \sqrt{c^2 + a^2}\right).$$

Đẳng thức xảy ra khi và chỉ khi $$a = b = c$$.

**Nhận xét.** Các bạn sau có lời giải đúng cho bài toán: *Nguyễn Thu Hiền*, 8A3, THCS Thị Trấn Kỳ Sơn, Kỳ Sơn, **Hòa Bình**; *Ngô Bảo An*, *Nguyễn Lê Tùng Dương*, 9A0, THCS Nguyễn Trường Tộ, Đống Đa, **Hà Nội**; *Trần Cao Bảo Châu*, 7A, THCS Trần Hưng Đạo, Buôn Ma Thuột, **Đắk Lắk**; *Trương Ngọc Tâm*, 8D, THCS Nhữ Bá Sỹ, thị trấn Bút Sơn, Hoằng Hóa, **Thanh Hóa**; *Huỳnh Nguyên Phúc*, 9A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**; *Phùng Đăng Dương*, 7C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Trần Phương Mai*, 7B, THCS Hồ Xuân Hương, Quỳnh Lưu, **Nghệ An**.

*CAO VĂN DŨNG*

## Bài 5(183)

Hai người chơi hai quân cờ $$S$$ (sói) và $$T$$ (thỏ) trên một bàn cờ như trong hình vẽ. Người A luôn dùng quân $$S$$, người B luôn dùng quân $$T$$. Mỗi bước đi được đẩy một quân cờ ở một đỉnh ô vuông của bàn cờ theo cạnh của ô vuông đến đỉnh ô vuông gần nhất. Bắt đầu là người A đẩy quân cờ $$S$$ đi một bước, sau đó lần lượt đến người B đẩy quân cờ $$T$$ một bước và cứ lần lượt như thế. Người A thắng nếu sau không quá 20 bước quân cờ $$S$$ gặp được quân cờ $$T$$ tại cùng một ô. Hỏi rằng A thắng hay không nếu:

a) $$S$$ bắt đầu ở ô 1, còn $$T$$ bắt đầu ở ô 2.  
b) $$S$$ bắt đầu ở ô 1, còn $$T$$ bắt đầu ở ô 3.

<figure class="ttt-figure">
<img src="/public/ttt/185-186/figures/33-ket-qua-giai-toan-qua-thu-183-fig2.svg" alt="Bàn cờ 12 đỉnh với các vị trí 1, 2, 3 của Bài 5(183)">
<figcaption>Bàn cờ đề bài Bài 5(183).</figcaption>
</figure>

**Lời giải.** Trước hết, ta đánh số thứ tự các ô như hình vẽ.

<figure class="ttt-figure">
<img src="/public/ttt/185-186/figures/33-ket-qua-giai-toan-qua-thu-183-fig3.svg" alt="Bàn cờ đánh số từ 1 đến 12 cho lời giải câu a Bài 5(183)">
<figcaption>Đánh số thứ tự các ô từ 1 đến 12 (câu a).</figcaption>
</figure>

a) Người A luôn thắng sau không nhiều hơn 7 nước đi của cả 2 người chơi A và B nếu A đi theo thuật toán sau:

- Nước đi thứ 1: Người A di chuyển quân cờ $$S$$ từ ô số 1 sang ô số 12.
- Nước đi thứ 2: Người B di chuyển quân cờ $$T$$ đến ô số 5 hoặc 11.
- Nước đi thứ 3: Người A sẽ di chuyển quân cờ $$S$$ đến vị trí ô số 3 sau khi người B di chuyển đến ô số 5, hoặc di chuyển $$S$$ đến ô số 7 nếu B đã đi đến ô số 11.
- Nước đi thứ 4: Sau nước đi thứ 3 của người A thì hai quân cờ $$S$$ và $$T$$ ở hai vị trí ô đối diện nhau của một ô vuông đơn vị nên ở nước đi thứ 4 này, người B đi đến các ô số 4, 6 (hoặc 6, 10) thì kiểu gì thì cũng bị người A chiến thắng ở nước đi thứ 5 vì quân cờ $$S$$ đang ở ô 3 (hoặc ô số 5). Do đó người B buộc phải di chuyển quân cờ $$T$$ về ô số 2 ban đầu.
- Nước đi thứ 5: Người A di chuyển quân cờ $$S$$ về ô số 6.
- Nước đi thứ 6: Người B di chuyển quân cờ $$T$$ về ô số 5 hoặc 11.
- Nước đi thứ 7: Người A di chuyển quân cờ $$S$$ tới ô mà quân cờ $$T$$ đang đứng ở đó và chiến thắng.

<figure class="ttt-figure">
<img src="/public/ttt/185-186/figures/33-ket-qua-giai-toan-qua-thu-183-fig4.svg" alt="Bàn cờ tô nhãn chẵn C và lẻ L cho lời giải câu b Bài 5(183)">
<figcaption>Đánh dấu ô chẵn (C) và ô lẻ (L) cho lời giải câu b.</figcaption>
</figure>

b) Người A không thể thắng nếu người B chơi với thuật toán giữ vị trí quân cờ $$T$$ cách 2 nước đi so với vị trí quân cờ $$S$$. Trên bàn cờ, ô có số chẵn ghi là C, ô có số lẻ ghi là L. Vì ban đầu quân cờ $$S$$ và $$T$$ tương ứng ở ô số 1 và số 3 có khoảng cách là 2 nước đi và có số ô cùng là số lẻ (L) nên người B chơi chiến thuật đi quân cờ $$T$$ tới ô có số cùng tính chẵn lẻ với vị trí quân cờ $$S$$ ở nước đi ngay trước đó và không được tự đi vào ô mà quân cờ $$S$$ đang đứng. Khi đó khoảng cách giữa hai quân cờ $$S$$ và $$T$$ sau nước đi của người B luôn là 2 nước đi nên người A không thể thắng (dù sau hơn 20 nước đi).

**Nhận xét.** Đây là bài toán khá thú vị, tương đối khó và là loại hình mới với học sinh THCS ở Việt Nam nên tuy có nhiều bạn gửi bài đến tòa soạn, nhưng rất tiếc là hầu hết các bạn đều giải sai. Có duy nhất bạn *Hoàng Tuấn Dũng*, 7A1, THCS Minh Khai, TP. Hà Giang, **Hà Giang** có lời giải tốt.

*TRỊNH HOÀI DƯƠNG*

## Bài 6(183)

Cho tam giác $$ABC$$ ngoại tiếp đường tròn tâm $$I$$. Gọi $$D$$ là tiếp điểm của $$(I)$$ và $$BC$$. Đường thẳng qua $$D$$ vuông góc với $$AD$$ cắt $$IB$$, $$IC$$ theo thứ tự tại $$M$$ và $$N$$. Chứng minh rằng tam giác $$AMN$$ cân tại $$A$$.

**Lời giải.** Đường tròn $$(I)$$ tiếp xúc với $$AB$$, $$AC$$ tương ứng tại $$F$$, $$E$$.

Gọi $$K$$ là giao điểm của $$BI$$ và $$DE$$, $$L$$ là giao điểm của $$CI$$ và $$DF$$.

<figure class="ttt-figure">
<img src="/public/ttt/185-186/figures/33-ket-qua-giai-toan-qua-thu-183-fig5.svg" alt="Hình vẽ tam giác ABC ngoại tiếp đường tròn (I) với các điểm D, E, F, K, L, M, N">
<figcaption>Hình minh họa lời giải Bài 6(183).</figcaption>
</figure>

Giả sử $$L$$ nằm trong đoạn $$DF$$ và $$K$$ nằm trong đoạn $$DE$$. Các trường hợp khác chứng minh tương tự.

Dễ thấy

$$\widehat{AIK} = \widehat{IAB} + \widehat{IBA} = \frac{\widehat{BAC}}{2} + \frac{\widehat{ABC}}{2} = 90^\circ - \frac{\widehat{ACB}}{2} = \widehat{CED} = 180^\circ - \widehat{AEK};$$

$$\widehat{AIL} = \widehat{IAC} + \widehat{ICA} = \frac{\widehat{BAC}}{2} + \frac{\widehat{ACB}}{2} = 90^\circ - \frac{\widehat{ABC}}{2} = \widehat{BFD} = 180^\circ - \widehat{AFL}.$$

Do đó các tứ giác $$AEKI$$, $$AFLI$$ nội tiếp. $$(1)$$

Vậy $$\widehat{AKM} = \widehat{AKI} = \widehat{AEI} = 90^\circ = \widehat{AFI} = \widehat{ALI} = \widehat{ALN}$$.

Kết hợp với $$AD \perp MN$$, suy ra các tứ giác $$AKDM$$, $$ALDN$$ nội tiếp. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra

$$\widehat{DAM} = \widehat{DKM} = 180^\circ - \widehat{EKI} = \widehat{EAI} = \widehat{CAI} = \widehat{BAI} = \widehat{FAI} = 180^\circ - \widehat{FLI} = \widehat{DLI} = \widehat{DLN} = \widehat{DAN}.$$

Từ đó, chú ý rằng $$AD \perp MN$$, suy ra tam giác $$AMN$$ cân tại $$A$$.

**Nhận xét.** Không có bạn nào giải đúng bài này.

*NGUYỄN MINH HÀ*
