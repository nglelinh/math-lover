---
layout: ttt_article
title: "Kết quả giải toán qua thư (TTT2 số 156)"
issue: "158"
order: 120
pages: "12–14"
section: "Kết quả giải toán qua thư"
author: "Phùng Kim Dung, Hồ Quang Vinh, Nguyễn Anh Dũng, Cao Văn Dũng, Trịnh Hoài Dương, Nguyễn Minh Hà"
---

## Bài 1(156)

**Đề bài.** Cho $$2015$$ số nguyên dương $$a_1, a_2, a_3, \dots, a_{2016}$$ thỏa mãn

$$
\frac{1}{a_1} + \frac{1}{a_2} + \frac{1}{a_3} + \dots + \frac{1}{a_{2016}} = 300.
$$

Chứng minh rằng tồn tại ít nhất hai số trong $$2016$$ số đã cho bằng nhau.

**Lời giải.** Giả sử trong $$2016$$ số đã cho không có hai số nào bằng nhau, không mất tính tổng quát ta giả sử $$a_1 < a_2 < a_3 < \dots < a_{2016}$$.

Vì $$a_1, a_2, a_3, \dots, a_{2016}$$ đều là số nguyên dương nên ta suy ra $$a_1 \ge 1;\; a_2 \ge 2;\; a_3 \ge 3;\; \dots;\; a_{2016} \ge 2016$$.

Suy ra

$$
\begin{aligned}
\frac{1}{a_1} + \frac{1}{a_2} + \frac{1}{a_3} + \dots + \frac{1}{a_{2016}} &< 1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{2016} \\
&= 1 + \left(\frac{1}{2} + \frac{1}{3}\right) + \left(\frac{1}{4} + \frac{1}{5} + \frac{1}{6} + \frac{1}{7}\right) + \dots + \left(\frac{1}{1024} + \frac{1}{1025} + \frac{1}{1026} + \dots + \frac{1}{2016}\right) \\
&< 1 + \frac{1}{2} \cdot 2 + \frac{1}{2^2} \cdot 2^2 + \frac{1}{2^3} \cdot 2^3 + \dots + \frac{1}{2^{10}} \cdot 2^{10} = 11 < 300.
\end{aligned}
$$

Mâu thuẫn với giả thiết.

Do đó điều giả sử là sai.

Vậy trong $$2016$$ số đã cho phải có ít nhất $$2$$ số bằng nhau.

**Nhận xét.** Bài toán khá đẹp, phương pháp giải cũng không xa lạ với học sinh giỏi toán nên có khá nhiều em giải và giải đúng. Tuy nhiên nhiều em còn làm vắn tắt hoặc đánh giá chưa khéo.

Xin kể tên một số bạn có lời giải tốt: *Nguyễn Đức Hiếu*, 7C10, *Vũ Minh Bảo Khánh*, 7C10, *Lê Quang Huy*, 7C10, THCS Trần Phú, Lê Chân, **Hải Phòng**; *Ngô Đức Hoàng*, *Trần Nhật Hoa*, *Trần Phương Thảo*, *Nguyễn Thị Thùy Trang*, 6A, *Thiều Thị Hạnh Nguyên*, *Lê Thị Phương Linh*, 6B, THCS Xuân Diệu, Can Lộc, **Hà Tĩnh**; *Nguyễn Hồng Khánh Lâm*, 6L, THCS Hà Huy Tập, TP. Vinh, **Nghệ An**.

*PHÙNG KIM DUNG*

## Bài 2(156)

**Đề bài.** Cho tam giác $$ABC$$ có $$\widehat{A} = 40^\circ$$, $$\widehat{C} = 30^\circ$$. Trên cạnh $$AC$$ lấy điểm $$D$$ sao cho $$CD = AB$$. Tính số đo $$\widehat{ABD}$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/158/figures/ket-qua-giai-toan-qua-thu-156-fig1.svg" alt="Hình vẽ Bài 2(156): tam giác ABC với tam giác đều AEC và điểm F trên tia đối tia AC sao cho AF = AB, điểm D trên AC sao cho CD = AB"><figcaption>Hình minh họa lời giải Bài 2(156).</figcaption></figure>

Trên nửa mặt phẳng bờ $$AC$$ chứa $$B$$ dựng tam giác đều $$AEC$$. Xét hai tam giác $$BAC$$ và $$BEC$$ có $$BC$$ chung, $$EC = AC$$, $$\widehat{BCA} = \widehat{BCE}$$ ($$= 30^\circ$$) nên $$\triangle BAC = \triangle BEC$$ (c.g.c) $$\Rightarrow AB = EB$$ và $$\widehat{ABC} = \widehat{EBC} = 110^\circ$$ (theo giả thiết).

Từ đó $$\widehat{ABE} = 360^\circ - 110^\circ - 110^\circ = 140^\circ \Rightarrow \widehat{BAE} = \widehat{BEA} = 20^\circ$$.

Trên tia đối của tia $$AC$$ lấy điểm $$F$$ sao cho $$AF = AB$$. Xét hai tam giác cân $$AFB$$ và $$BAE$$ có $$AB$$ chung, $$\widehat{FAB} = \widehat{ABE} = 140^\circ$$, $$FA = EB$$

$$\Rightarrow \triangle AFB = \triangle BEA \text{ (c.g.c)} \Rightarrow FB = EA = AC = FD.$$

Từ đó $$\triangle FBD$$ cân tại $$F$$, dẫn đến

$$
\widehat{FBD} = \frac{180^\circ - \widehat{AFB}}{2} = \frac{180^\circ - 20^\circ}{2} = 80^\circ.
$$

Ta có $$\widehat{ABD} = \widehat{FBD} - \widehat{FBA} = 80^\circ - 20^\circ = 60^\circ$$.

**Nhận xét.** Xin nêu tên một số bạn có lời giải gọn hơn cả: *Nguyễn Đức Tân*, *Tạ Hoàng Hải*, *Nguyễn Quốc Thứ*, *Nguyễn Trung Hiếu*, *Phạm Thùy Linh*, *Nguyễn Quang Huy*, *Vũ Ngọc Ánh*, *Ngô Bình Minh*, *Triệu Hồng Ngọc*, *Nguyễn Thu Hương*, *Trần Tiến Đạt*, *Cao Đức Học*, *Nguyễn Việt Thu*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Lê Quang Huy*, *Nguyễn Đức Hiếu*, *Nguyễn Duy Phúc*, 7C10, THCS Trần Phú, Lê Chân, **Hải Phòng**; *Nguyễn Tiến Phong*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Lê Xuân Hoàng*, 6A, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**.

*HỒ QUANG VINH*

## Bài 3(156)

**Đề bài.** Cho các số nguyên dương $$a, b$$ thỏa mãn $$ab + 1$$ là số chính phương. Chứng minh rằng tồn tại số nguyên dương $$c$$ sao cho $$ac + 1$$ và $$bc + 1$$ đều là số chính phương.

**Lời giải.** Giả sử $$ab + 1 = n^2$$ ($$n \in \mathbb{N}$$).

Chọn $$c = a + b + 2n$$.

Ta có

$$
\begin{aligned}
ac + 1 &= a(a + b + 2n) + 1 = a^2 + 2na + ab + 1 \\
&= a^2 + 2na + n^2 = (a + n)^2.
\end{aligned}
$$

$$
\begin{aligned}
bc + 1 &= b(a + b + 2n) + 1 = b^2 + 2nb + ab + 1 \\
&= b^2 + 2nb + n^2 = (b + n)^2.
\end{aligned}
$$

Vậy $$ac + 1$$ và $$bc + 1$$ đều là số chính phương.

**Nhận xét.** Có nhiều bạn hiểu đề không đúng. Các bạn chọn $$c = b$$ thì $$ac + 1$$ là số chính phương và chọn $$c = a$$ thì $$bc + 1$$ là số chính phương. Như vậy không đúng yêu cầu bài toán.

Lưu ý rằng phải chỉ ra một giá trị của $$c$$, sao cho cả hai số $$ac + 1$$ và $$bc + 1$$ đều là số chính phương. Cách chọn $$c$$ như trong bài giải có thể không phải là duy nhất.

Các bạn sau đây có bài giải tốt: *Đỗ Thúy Hồng*, 8A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Trần Đình Hoàng*, 6C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**.

*NGUYỄN ANH DŨNG*

## Bài 4(156)

**Đề bài.** Cho các số dương $$a, b, c$$ thỏa mãn $$abc = 1$$. Chứng minh rằng:

$$
\frac{a}{b} + \frac{b}{c} + \frac{c}{a} + 3\left(\frac{b}{a} + \frac{a}{c} + \frac{c}{b}\right) \ge 2\left(a + b + c + \frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right).
$$

**Lời giải.** Áp dụng bất đẳng thức AM-GM ta có

$$
\frac{a}{c} + \frac{a}{c} + \frac{b}{a} \ge 3\sqrt[3]{\frac{ab}{c^2}} = 3\sqrt[3]{\frac{abc}{c^3}} = \frac{3}{c}. \tag{1}
$$

Chứng minh tương tự ta cũng có

$$
\frac{c}{b} + \frac{c}{b} + \frac{a}{c} \ge \frac{3}{b}, \tag{2}
$$

$$
\frac{b}{a} + \frac{b}{a} + \frac{c}{b} \ge \frac{3}{a}. \tag{3}
$$

Cộng theo vế của (1), (2), (3) ta được

$$
3\left(\frac{b}{a} + \frac{a}{c} + \frac{c}{b}\right) \ge 3\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right). \tag{4}
$$

Mặt khác, do $$abc = 1$$ nên theo bất đẳng thức AM-GM ta có

$$
\begin{aligned}
\frac{a}{b} + \frac{b}{c} + \frac{c}{a} + \frac{1}{a} + \frac{1}{b} + \frac{1}{c} &= \left(\frac{a}{b} + ab\right) + \left(\frac{b}{c} + bc\right) + \left(\frac{c}{a} + ca\right) \\
&\ge 2a + 2b + 2c. \tag{5}
\end{aligned}
$$

Từ (4) và (5) suy ra đpcm.

Đẳng thức xảy ra khi $$a = b = c = 1$$.

**Nhận xét.** Có nhiều bạn tham gia giải bài và có lời giải đúng. Các bạn sau đây có lời giải đúng và ngắn gọn: *Lê Ngọc Hoa*, *Chu Văn Việt*, 8E1, *Lê Anh Dũng*, *Kim Thị Hồng Lĩnh*, *Nguyễn Hoài Phương*, *Phùng Thị Xuân Thuỷ*, 9E1, *Nguyễn Công Kiên*, 9B, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Kim Ngân*, 9A1, THCS và THPT Hai Bà Trưng, TX. Phúc Yên, **Vĩnh Phúc**; *Đặng Thị Hoài Anh*, 9B, THCS Nguyễn Thượng Hiền, Ứng Hoà, **Hà Nội**; *Trần Quốc Lập*, *Trần Thị Thu Huyền*, 9A3, THCS Lâm Thao, Lâm Thao, *Nguyễn Sơn Lâm*, 9A4, THCS Giấy Phong Châu, Phù Ninh, *Phạm Trần Khánh Linh*, 8A, THCS Hùng Vương, Phú Thọ, **Phú Thọ**.

*CAO VĂN DŨNG*

## Bài 5(156)

**Đề bài.** Có thể xếp $$9$$ hình vuông gồm $$4$$ ô vuông nhỏ (hình 1) và $$7$$ hình thước thợ gồm $$4$$ ô vuông nhỏ (hình 2) để phủ kín bàn cờ $$8 \times 8$$ ô vuông nhỏ hay không?

<figure class="ttt-figure"><img src="/public/ttt/158/figures/ket-qua-giai-toan-qua-thu-156-fig2.svg" alt="Hình 1 là hình vuông 2x2 gồm 4 ô vuông nhỏ; Hình 2 là hình thước thợ chữ L gồm 4 ô vuông nhỏ"><figcaption>Hình 1 và Hình 2 trong đề Bài 5(156).</figcaption></figure>

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/158/figures/ket-qua-giai-toan-qua-thu-156-fig3.svg" alt="Bàn cờ 8x8 tô màu các cột trắng, đen xen kẽ từ cột 1 đến cột 8"><figcaption>Cách tô màu bàn cờ \(8 \times 8\) theo các cột trắng, đen xen kẽ.</figcaption></figure>

Ta tô màu các cột trắng, đen xen kẽ nhau như sau: các cột $$1, 3, 5, 7$$ tô trắng; các cột $$2, 4, 6, 8$$ tô đen.

Mỗi hình vuông kích thước $$2 \times 2$$ (hình 1) luôn phủ kín $$4$$ ô vuông kích thước $$1 \times 1$$, trong đó có $$2$$ ô đen và $$2$$ ô trắng. Mỗi hình thước thợ (hình 2) luôn phủ kín $$4$$ ô vuông kích thước $$1 \times 1$$, trong đó có $$3$$ ô đen và $$1$$ ô trắng, hoặc $$1$$ ô đen và $$3$$ ô trắng. Như vậy, $$9$$ hình vuông kích thước $$2 \times 2$$ (hình 1) và $$7$$ hình thước thợ (hình 2) luôn phủ kín một số lẻ ô đen kích thước $$1 \times 1$$. Mà với cách tô màu như trên thì có $$32$$ ô vuông kích thước $$1 \times 1$$ được tô đen là một số chẵn.

Vậy ta không thể dùng các hình đã cho để phủ kín bàn cờ $$8 \times 8$$.

**Nhận xét.** Hầu hết các bạn gửi bài về tòa soạn giải đúng. Các bạn sau đây có lời giải tốt: *Lê Xuân Hoàng*, 6A, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Phương Anh*, 9H, THCS Cầu Giấy, Cầu Giấy, **Hà Nội**; *Đỗ Thúy Hồng*, 8A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Văn Huấn*, *Nguyễn Công Kiên*, 9B; *Nguyễn Hoài Phương*, *Kim Thị Hồng Lĩnh*, 9E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**.

*TRỊNH HOÀI DƯƠNG*

## Bài 6(156)

**Đề bài.** Cho tam giác $$ABC$$ ($$\widehat{A} > 90^\circ$$) nội tiếp đường tròn $$(O)$$, $$H$$ là trực tâm của tam giác $$ABC$$. $$M$$ là điểm chuyển động trên cung nhỏ $$BC$$. Gọi $$D$$ là giao điểm của $$BM$$ và $$CH$$, $$E$$ là giao điểm của $$CM$$ và $$BH$$. Chứng minh rằng trung điểm của đoạn thẳng $$DE$$ nằm trên một đường thẳng cố định.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/158/figures/ket-qua-giai-toan-qua-thu-156-fig4.svg" alt="Hình vẽ Bài 6(156): đường tròn (O) ngoại tiếp tam giác tù ABC, trực tâm H, điểm M trên cung nhỏ BC, các giao điểm D, E, P, Q, K và trung điểm I của DE"><figcaption>Hình minh họa lời giải Bài 6(156).</figcaption></figure>

Gọi $$P, Q$$ theo thứ tự là giao điểm của $$BH$$ và $$CA$$, của $$CH$$ và $$BA$$. Lấy $$K$$ thuộc $$PQ$$ sao cho $$DK \parallel PE$$. Vì $$DK \parallel PE$$ nên, theo định lí Thales ta có

$$
\frac{DK}{DQ} = \frac{HP}{HQ}. \tag{1}
$$

Vì $$H$$ là trực tâm của $$\triangle ABC$$ và $$M$$ thuộc cung $$BC$$ của đường tròn $$(O)$$ nên

$$
\widehat{CPE} = \widehat{CPH} = 90^\circ = \widehat{BQH} = \widehat{BQD};
$$

$$
\widehat{PCE} = \widehat{ACM} = \widehat{ABM} = \widehat{QBD}.
$$

Do đó $$\triangle CPH \backsim \triangle BQH$$; $$\triangle CPE \backsim \triangle BQD$$. (2)

Từ (1) và (2) suy ra

$$
\frac{DK}{PE} = \frac{DK}{DQ} \cdot \frac{DQ}{PE} = \frac{HP}{HQ} \cdot \frac{BQ}{CP} = \frac{CP}{BQ} \cdot \frac{BQ}{CP} = 1.
$$

Điều đó có nghĩa là $$DK = PE$$.

Vậy $$PEKD$$ là hình bình hành. Gọi $$I$$ là trung điểm của $$DE$$ thì $$I$$ thuộc $$PK$$, mà $$K$$ thuộc $$PQ$$, suy ra $$I$$ thuộc đường thẳng cố định $$PQ$$.

**Nhận xét.** Các bạn sau có lời giải đúng: *Trần Quốc Lập*, *Trần Thị Thu Huyền*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Lê Ngọc Hoa*, 8E1, THCS Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Minh Nghĩa*, 9B, THCS Nguyễn Thượng Hiền, Ứng Hoà, **Hà Nội**.

*NGUYỄN MINH HÀ*

## Được thưởng kì này — Thi giải toán qua thư

*(Tài trợ bởi Văn phòng phẩm Hồng Hà)* *Lê Quang Huy*, *Nguyễn Đức Hiếu*, *Nguyễn Duy Phúc*, 7C10, THCS Trần Phú, Lê Chân, **Hải Phòng**; *Trần Đình Hoàng*, 6C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Lê Xuân Hoàng*, 6A, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Trần Quốc Lập*, *Trần Thị Thu Huyền*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Đỗ Thúy Hồng*, 8A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Lê Ngọc Hoa*, 8E1; *Kim Thị Hồng Lĩnh*, *Nguyễn Hoài Phương*, 9E1; *Nguyễn Công Kiên*, 9B, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Minh Nghĩa*, 9B, THCS Nguyễn Thượng Hiền, Ứng Hòa, **Hà Nội**.

> Từ số tháng 9 năm 2015, Công ty Cổ phần Dịch vụ Giáo dục Việt Nam sẽ tặng các khóa học trực tuyến trên website `hocmai.vn` cho các bạn học sinh được thưởng trong các chuyên mục và các bạn học sinh được khen trong chuyên mục Kết quả thi giải toán qua thư. Các bạn học sinh sau khi nhận được mã cung cấp thì đăng kí tại địa chỉ `thcs.hocmai.vn/toantuoitho` (Xin liên hệ SĐT 0966464644 để được giải đáp).
