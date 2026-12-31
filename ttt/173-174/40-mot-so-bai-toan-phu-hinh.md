---
layout: ttt_article
title: "Một số bài toán phủ hình"
issue: "173-174"
section: "Bài toán phủ hình"
author: "Nhóm học sinh HOMC 2017 (GV hướng dẫn: Nguyễn Văn Lợi)"
pages: "40-41"
order: 400
---

*Sau cuộc thi HOMC 2017, được sự động viên và giám sát của thầy Nguyễn Văn Lợi, nhóm học sinh chúng tôi gồm: Lê Trần Duy Anh, Phạm Hoàng Duy (THPT Archimedes, Hà Nội), Nguyễn Quốc Anh (THCS Lê Lợi, Hà Đông), Nguyễn Đức Anh Duy (THPT Nguyễn Siêu, Hà Nội), Phạm Cả Đạt, Lê Quang Khải (THPT Amsterdam, Hà Nội), Hoàng Phạm Việt Khôi (THPT Chu Văn An, Hà Nội), Bùi Tiến Dũng (THCS Cầu Giấy, Hà Nội), tổ chức học tập thể. Đề tài chính xuất phát từ mấy bài toán thú vị trong cuộc thi HOMC 2017, đó là các bài toán ghép một số hình hình học (có thể chờm lên nhau, có thể thêm điều kiện nào đó) sao cho phủ kín được một hình khác.*

## Bài toán 1 (Câu 11 đề Junior HOMC 2017)

**Đề bài.** Cho một hình vuông $$S$$ kích thước $$7 \times 7$$ (cm). Chứng minh rằng có thể phủ được hình $$S$$ bằng 8 hình vuông $$V$$ kích thước $$3 \times 3$$ (cm).

<figure class="ttt-figure">
  <img src="/public/ttt/173-174/figures/40-mot-so-bai-toan-phu-hinh-fig1.svg" alt="Hình 1: Phủ hình vuông 7x7 bằng 8 hình vuông 3x3">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Đầu tiên ta xếp bốn hình vuông $$3 \times 3$$ vào bốn góc của hình vuông $$S$$ với tâm $$Q$$ (Hình 1). Phần chưa bị phủ có dạng một hình chữ thập với $$BC = 1$$ (cm). Bốn hình vuông còn lại ghép thành một hình vuông $$P$$ tâm $$Q$$ có cạnh dài $$6$$ (cm), rồi xoay góc $$45^\circ$$ và xếp như ở hình 1 thì hình vuông $$P$$ phủ kín hình chữ thập, do đó 8 hình vuông $$V$$ kích thước $$3 \times 3$$ (cm) phủ kín hình vuông $$S$$.

Để chứng minh chính xác hơn, ta tính

$$
EQ = EG + GQ = \frac{3\sqrt{2}}{2} + \frac{1\sqrt{2}}{2} = 2\sqrt{2} < 2 \cdot 1,42 = 2,84 < 3 \text{ (cm)}.
$$

Điều này chứng tỏ hình vuông tâm $$Q$$ có các cạnh đi qua $$A, E, B, C$$ nằm hoàn toàn trong hình vuông $$P$$ tạo bởi 4 hình vuông $$3 \times 3$$ (cm), tức là 8 hình vuông $$V$$ kích thước $$3 \times 3$$ (cm) phủ được hoàn toàn hình vuông $$S$$ kích thước $$7 \times 7$$ (cm).

*Qua lời giải bài toán 1, một câu hỏi rất tự nhiên xuất hiện trong bài toán 2 như sau.*

## Bài toán 2

**Đề bài.** Cho hình vuông $$S$$ kích thước $$7 \times 7$$ (cm). Với cách sắp xếp 8 hình vuông kích thước $$a \times a$$ (cm) như trên, hãy tìm giá trị nhỏ nhất của $$a$$ để 8 hình vuông kích thước $$a \times a$$ (cm) có thể phủ kín hình vuông $$S$$?

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/173-174/figures/40-mot-so-bai-toan-phu-hinh-fig2.svg" alt="Hình 2: Tìm giá trị nhỏ nhất của a">
  <figcaption>Hình 2</figcaption>
</figure>

Đặt $$AG = BG = a$$. Từ hình 2 ta có $$BC = 7 - 2a$$ nên

$$
a = EQ = EG + GQ = \frac{BG\sqrt{2}}{2} + \frac{(7 - 2a)\sqrt{2}}{2}.
$$

$$
\Leftrightarrow a(2 + \sqrt{2}) = 7\sqrt{2}.
$$

$$
\Leftrightarrow a(2 + \sqrt{2})(2 - \sqrt{2}) = 7\sqrt{2}(2 - \sqrt{2}).
$$

$$
\Leftrightarrow a = 7(\sqrt{2} - 1) \text{ (cm)}.
$$

Lúc đó $$a < 7 \cdot 0,41422 < 2,9 < 3$$ (cm) và 8 hình vuông kích thước $$a \times a$$ (cm) phủ được hình vuông $$S$$ kích thước $$7 \times 7$$ (cm).

Cũng trong kì thi này đối với hệ Senior có bài toán phủ hình vuông $$7 \times 7$$ (cm) bằng 8 hình vuông $$3 \times 3$$ (cm) với điều kiện chặt chẽ hơn, tình hình khác hẳn. Đây chính là khía cạnh "nhiều nhưng không đủ mạnh" mà PGS. TSKH Nguyễn Minh Tuấn đã nhắc tới trong bài tổng kết cuộc thi.

## Bài toán 3 (Câu 15 đề Senior HOMC 2017)

**Đề bài.** Có thể phủ kín hình vuông $$ABCD$$ kích thước $$7 \times 7$$ (cm) bởi 8 hình vuông $$V$$ kích thước $$3 \times 3$$ (cm) hay không với điều kiện các cạnh của hình vuông $$V$$ phải song song, hoặc vuông góc, hoặc trùng khít với cạnh hình vuông $$ABCD$$?

**Lời giải.** Xem hình 3.

<figure class="ttt-figure">
  <img src="/public/ttt/173-174/figures/40-mot-so-bai-toan-phu-hinh-fig3.svg" alt="Hình 3: Lưới 7x7 với 9 điểm A, E, B, H, Q, F, D, G, C">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi tâm hình vuông $$ABCD$$ là $$Q$$ và 4 trung điểm các cạnh $$AB, BC, CD, DA$$ thứ tự là $$E, F, G, H$$. Lúc đó 4 hình vuông $$HAEQ, EBFQ, FCGQ, GDHQ$$ có độ dài các cạnh đều bằng $$3,5$$ (cm).

Các hình vuông con $$V$$ có các cạnh phải song song, hoặc vuông góc, hoặc trùng khít với các cạnh của hình vuông $$ABCD$$ nên mỗi hình vuông con đó chỉ chứa được nhiều nhất 1 điểm trong 9 điểm $$A, E, B, H, Q, F, D, G, C$$. Chỉ có 8 hình vuông $$V$$ nên ít nhất có 1 điểm không bị phủ. Vậy không thể phủ hình vuông $$ABCD$$ kích thước $$7 \times 7$$ bằng 8 hình vuông $$3 \times 3$$ theo điều kiện đề bài.

Tương tự cách chứng minh trên ta có lời giải của một bài toán cắt hình cách đây không lâu trên mạng *Forum toán* mang tên *Bài toán hay-Lời giải đẹp*.

## Bài toán 4

**Đề bài.** Một hình vuông $$S$$ kích thước $$11 \times 11$$ (cm) với các đoạn thẳng kẻ vuông góc với các cạnh tạo thành $$11 \times 11$$ ô vuông nhỏ. Tính số hình chữ nhật $$3 \times 4$$ (cm) tối đa có thể cắt ra được từ hình vuông $$S$$, với điều kiện các đường cắt phải nằm trên các đường kẻ của hình vuông $$S$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/173-174/figures/40-mot-so-bai-toan-phu-hinh-fig4.svg" alt="Hình 4: Tô màu 9 ô vuông con trên lưới 11x11">
  <figcaption>Hình 4</figcaption>
</figure>

<figure class="ttt-figure">
  <img src="/public/ttt/173-174/figures/40-mot-so-bai-toan-phu-hinh-fig5.svg" alt="Hình 5: Một cách cắt hình vuông 11x11 thành 9 hình chữ nhật 3x4">
  <figcaption>Hình 5</figcaption>
</figure>

Ta tô màu 9 ô vuông con như ở hình 4. Hai ô vuông con cách nhau $$2$$ cm, mỗi ô vuông con cách cạnh của hình vuông lớn $$S$$ là $$2$$ cm. Từ cách tô màu đó, mỗi hình chữ nhật $$3 \times 4$$ dù ở vị trí nào cũng chứa ít nhất 1 ô bị tô màu. Như thế số hình chữ nhật $$3 \times 4$$ được cắt ra không thể nhiều hơn 9 hình. Ví dụ ở hình 5 chỉ ra một cách cắt hình $$S$$ thành 9 hình chữ nhật $$3 \times 4$$ (cm).

Hãy xét bài toán tương tự khi cắt hình vuông $$S$$ kích thước $$11 \times 11$$ (cm) thành các hình chữ nhật $$2 \times 3$$ (cm). Khi tính diện tích ta thấy: Hình vuông $$S$$ có diện tích $$121 = 6 \cdot 20 + 1$$ ($$\text{cm}^2$$) có thể cắt ra thành 20 hình chữ nhật nhỏ diện tích $$2 \times 3 = 6$$ ($$\text{cm}^2$$) và thừa $$1$$ ($$\text{cm}^2$$). Ở hình 6 và hình 7 chỉ ra hai cách cắt hình vuông $$S$$ thành 20 hình chữ nhật $$2 \times 3$$ ($$\text{cm}^2$$) mà một ô vuông con bị thừa nằm ở hai vị trí khác nhau.

<figure class="ttt-figure">
  <img src="/public/ttt/173-174/figures/40-mot-so-bai-toan-phu-hinh-fig6.svg" alt="Hình 6: Cắt hình vuông 11x11 thành 20 hình chữ nhật 2x3 thừa ô tâm">
  <figcaption>Hình 6</figcaption>
</figure>

<figure class="ttt-figure">
  <img src="/public/ttt/173-174/figures/40-mot-so-bai-toan-phu-hinh-fig7.svg" alt="Hình 7: Cắt hình vuông 11x11 thành 20 hình chữ nhật 2x3 thừa ô góc trong">
  <figcaption>Hình 7</figcaption>
</figure>

## Bài tập

**Bài 1.** Hãy chỉ ra rằng từ hình vuông $$S$$ kích thước $$11 \times 11$$ (cm) có thể cắt được 20 hình chữ nhật kích thước $$2 \times 3$$ (cm) khi và chỉ khi ô vuông bị thừa là một trong chín ô vuông đã tô màu ở hình 4.
