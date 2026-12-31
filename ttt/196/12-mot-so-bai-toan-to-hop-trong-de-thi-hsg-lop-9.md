---
layout: ttt_article
title: "Một số bài toán tổ hợp trong các đề thi chọn học sinh giỏi Toán lớp 9"
issue: "196"
order: 120
pages: "12–13"
section: "Vượt vũ môn"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
---

*Trong các kì thi chọn học sinh giỏi toán lớp 9, thi vào lớp 10 THPT chuyên toán của một số địa phương, các thí sinh thường gặp các bài toán tổ hợp. Dạng toán này khá khó vì không có phương pháp chung để giải, các thí sinh cần biết vận dụng các kiến thức như: phương pháp phản chứng, nguyên lí Dirichlet, nguyên lí cực hạn, nguyên tắc bất biến... Bài viết này xin giới thiệu một số bài toán tổ hợp trong một số đề thi.*

**Bài toán 1.** Cho hình vuông $$ABCD$$ và $$2018$$ đường thẳng thỏa mãn hai điều kiện sau:

i) Mỗi đường thẳng đều cắt hai cạnh đối của hình vuông.

ii) Mỗi đường thẳng đều chia hình vuông thành hai phần có tỉ số diện tích là $$\dfrac{1}{3}$$.

Chứng minh rằng trong $$2018$$ đường thẳng đó có ít nhất $$505$$ đường thẳng đồng quy.

*(Đề thi chọn HSG lớp 9, tỉnh Vĩnh Phúc, năm học 2017 – 2018)*

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/196/figures/mot-so-bai-toan-to-hop-trong-de-thi-hsg-lop-9-fig1.svg" alt="Hình vuông ABCD với các trung điểm E, F, G, H, đường thẳng MN cắt FH tại I và các điểm L, K, T"><figcaption>Hình minh họa Bài toán 1: hình vuông \(ABCD\) với bốn điểm \(I, K, L, T\) chia các đường trung bình theo tỉ lệ \(1 : 3\).</figcaption></figure>

Xét hình vuông $$ABCD$$ có $$E, F, G, H$$ lần lượt là trung điểm của các cạnh $$AB, BC, CD, DA$$. Giả sử đường thẳng $$d$$ cắt các cạnh $$AB, CD$$ lần lượt tại $$M, N$$ và cắt $$FH$$ tại $$I$$ sao cho

$$
\dfrac{S_{AMND}}{S_{BMNC}} = \dfrac{1}{3}. \quad (1)
$$

Ta lại có $$HI, FI$$ thứ tự là các đường trung bình của các hình thang $$AMND, BMNC$$ nên

$$
HI = \dfrac{AM + DN}{2},\qquad FI = \dfrac{BM + CN}{2}. \quad (2)
$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\dfrac{AD(AM + DN)}{AD(BM + CN)} = \dfrac{1}{3}$$.

Do đó $$\dfrac{HI}{FI} = \dfrac{1}{3}$$.

Như vậy mỗi đường thẳng trong $$2018$$ đường thẳng đã cho chia đường trung bình của hình vuông theo tỉ lệ là $$1 : 3$$.

Có bốn điểm là $$I, L, K, T$$ thỏa mãn tính chất trên. Ta có $$2018$$ đường thẳng, mỗi đường thẳng đi qua ít nhất một điểm trong bốn điểm đó. Mà $$2018 : 4 = 504$$ (dư $$2$$).

Do đó theo nguyên lí Dirichlet thì tồn tại ít nhất $$504 + 1 = 505$$ đường thẳng đồng quy.

**Bài toán 2.** Trên bàn có $$100$$ tấm thẻ được đánh số từ $$1$$ đến $$100$$. Hai người $$A, B$$ lần lượt mỗi người lấy một tấm thẻ sao cho nếu người $$A$$ lấy tấm thẻ đánh số $$n$$ thì đảm bảo người $$B$$ chọn được tấm thẻ đánh số $$2n + 2$$. Hỏi người $$A$$ có thể lấy được nhiều nhất bao nhiêu tấm thẻ trên bàn thỏa mãn yêu cầu trên?

*(Đề thi chọn HSG lớp 9, TP. Hà Nội, năm học 2016 – 2017)*

**Lời giải.** Vì người $$B$$ lấy được tấm thẻ đánh số $$2n + 2$$ nên ta có $$2n + 2 \le 100$$, suy ra $$n \le 49$$.

Do đó $$A$$ chỉ được lấy các tấm thẻ đánh số từ $$1$$ đến $$49$$.

Ta chia các số $$1;\; 2;\; \dots;\; 49$$ thành $$33$$ nhóm như sau:

- $$\{1, 4\},\; \{3, 8\},\; \{5, 12\},\; \dots,\; \{23, 48\}$$ (gồm $$12$$ nhóm).
- $$\{2, 6\},\; \{10, 22\},\; \{14, 30\},\; \{18, 38\}$$ (gồm $$4$$ nhóm).
- $$\{25\},\; \{27\},\; \{29\},\; \dots,\; \{49\}$$ (gồm $$13$$ nhóm).
- $$\{26\},\; \{34\},\; \{42\},\; \{46\}$$ (gồm $$4$$ nhóm).

Ta thấy trong $$49$$ số trên thì người $$A$$ chỉ chọn được nhiều nhất $$33$$ số (ở mỗi nhóm chọn $$1$$ số).

Giả sử ngược lại người $$A$$ chọn nhiều hơn $$33$$ số thì theo nguyên lí Dirichlet tồn tại hai số thuộc cùng một nhóm.

Vậy $$A$$ có thể lấy nhiều nhất $$33$$ tấm thẻ.

Ví dụ có một trường hợp lấy các tấm thẻ của người $$A$$ thỏa mãn yêu cầu đề bài là $$1, 3, 5, \dots, 23, 2, 10, 14, 18, 25, 27, 29, \dots, 49, 26, 34, 42, 46$$ thỏa mãn đề bài.

**Nhận xét.** *Trong bài này ta đã chia các số vào các nhóm dựa vào điều kiện của đề bài, nếu người $$A$$ chọn số $$n$$ thì người $$B$$ sẽ chọn ngay số $$2n + 2$$.*

**Bài toán 3.** Cho $$625$$ số tự nhiên liên tiếp từ $$1$$ đến $$625$$. Ta chọn ra $$311$$ số trong các số trên sao cho không có hai số nào có tổng bằng $$625$$. Chứng minh rằng trong $$311$$ số được chọn có ít nhất một số là số chính phương.

*(Đề thi chọn HSG lớp 9, tỉnh Hưng Yên, năm học 2017 – 2018)*

**Lời giải.** Ta chia $$625$$ số tự nhiên đã cho thành $$311$$ nhóm. Nhóm $$1$$ gồm số $$1$$ và số $$624$$, nhóm $$2$$ gồm số $$2$$ và số $$623$$, nhóm $$3$$ gồm số $$3$$ và số $$622$$, ..., nhóm $$48$$ gồm số $$48$$ và số $$577$$, nhóm $$49$$ gồm số $$50$$ và số $$575$$, nhóm $$50$$ gồm số $$51$$ và số $$574$$, ..., nhóm $$223$$ gồm số $$224$$ và số $$401$$, nhóm $$224$$ gồm số $$226$$ và số $$399$$, nhóm $$225$$ gồm số $$227$$ và số $$398$$, ..., nhóm $$310$$ gồm số $$312$$ và số $$313$$, nhóm $$311$$ gồm các số chính phương là $$49, 225, 400, 576, 625$$.

Xảy ra hai trường hợp như sau:

- Nếu trong $$311$$ số đó có ít nhất một số thuộc nhóm $$311$$ thì ta có đpcm.
- Nếu trong $$311$$ số đó không có số nào thuộc nhóm $$311$$ thì theo nguyên lí Dirichlet ta có ít nhất hai số thuộc cùng một nhóm trong $$310$$ nhóm còn lại. Hai số đó có tổng bằng $$625$$ (mâu thuẫn với đề bài).

Suy ra đpcm.

**Nhận xét.** *Trong bài này ta đã chia các số vào các nhóm sao cho tổng hai số trong nhóm bằng $$625$$ để không có hai số nào trong $$311$$ số thuộc cùng một nhóm.*

**Bài toán 4.** Mỗi điểm của mặt phẳng được tô bởi một trong ba màu: đỏ, xanh hoặc vàng. Chứng minh rằng luôn tồn tại hai điểm $$A, B$$ có cùng màu và $$AB = 1$$.

*(Đề thi chọn đội tuyển HSG lớp 9, trường THPT chuyên Hà Nội - Amsterdam, năm học 2017 – 2018)*

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/196/figures/mot-so-bai-toan-to-hop-trong-de-thi-hsg-lop-9-fig2.svg" alt="Hình thoi EFGH cạnh 1 góc E bằng 60 độ và đường tròn tâm E bán kính EG"><figcaption>Hình minh họa Bài toán 4: hình thoi \(EFGH\) cạnh bằng \(1\) có \(\widehat{E} = 60^\circ\) và đường tròn tâm \(E\) bán kính \(EG\).</figcaption></figure>

Giả sử không có hai điểm nào cùng màu mà khoảng cách của chúng bằng $$1$$.

Ta xét hình thoi $$EFGH$$ có cạnh bằng $$1$$ và góc $$E$$ bằng $$60^\circ$$.

Ta có tam giác $$EHF$$ đều nên $$EF = FG = GH = HE = FH = 1$$.

*(Xem tiếp trang 22)*

*(Tiếp theo trang 13)*

Do đó ba đỉnh của các tam giác $$EHF$$ và $$GHF$$ có màu khác nhau.

Không mất tổng quát giả sử $$E$$ có màu vàng thì các điểm $$H, F$$ không có màu vàng. Do đó $$G$$ màu vàng.

Suy ra mọi điểm thuộc đường tròn $$(E; \sqrt{3})$$ được tô màu vàng. Khi đó tồn tại một dây $$AB$$ của đường tròn này có độ dài bằng $$1$$ và có hai đầu mút cùng màu (mâu thuẫn với điều giả sử).

Do đó điều giả sử là sai. Suy ra đpcm.

**Bài toán 5.** Cho một hình tròn được chia thành $$10$$ hình quạt bằng nhau. Trong mỗi hình quạt đặt một viên bi. Một người thực hiện trò chơi sau: Mỗi lần lấy ở 2 hình quạt bất kì, mỗi hình 1 viên bi rồi chuyển sang hình quạt liền kề. Hỏi sau một số lần thực hiện trò chơi thì tất cả các viên bi được chuyển về 1 hình quạt được không?

*(Đề thi chọn HSG lớp 9, tỉnh Nam Định, năm học 2017 – 2018)*

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/196/figures/mot-so-bai-toan-to-hop-fig1.svg" alt="Hình tròn chia thành 10 hình quạt bằng nhau tô xen kẽ hai màu đen trắng, mỗi hình quạt chứa một viên bi"><figcaption>Hình vẽ minh họa Bài toán 5: tô 10 hình quạt bằng hai màu đen trắng xen kẽ.</figcaption></figure>

Ta tô các hình quạt bằng hai màu đen trắng xen kẽ. Số viên bi trong các hình quạt màu đen và trắng đều là bằng $$5$$.

Ta thấy khi lấy hai viên bi ở hai hình quạt bất kì rồi chuyển sang hình quạt liền kề thì số viên bi ở các hình quạt màu đen và màu trắng luôn là số lẻ.

Vậy sau một số lần thực hiện trò chơi thì không thể đưa tất cả các viên bi vào cùng một hình quạt.

**Bài toán 6.** Trên bảng người ta viết dãy số gồm $$2017$$ số $$\dfrac{1}{1}; \dfrac{1}{2}; \dfrac{1}{3}; \dots; \dfrac{1}{2017}$$. Bạn Hồng và bạn Hà cùng nhau chơi một trò chơi. Cứ mỗi lượt chơi bạn Hồng chọn một số $$u$$ và bạn Hà chọn một số $$v$$ trong dãy trên rồi xóa chúng đi thay bằng số mới bằng $$u + v + uv$$. Cứ như vậy đến khi trên bảng chỉ còn 1 số. Hỏi số cuối cùng còn lại trên bảng là số nào?

**Lời giải.** Đặt $$a = u + v + uv$$, ta có

$$a + 1 = u + v + uv + 1 = (u + 1)(v + 1).$$

Do đó nếu cộng mỗi số trên bảng với $$1$$ thì sau mỗi lần xóa đi hai số $$u + 1$$ và $$v + 1$$ thì ta viết lên bảng số $$(u + 1)(v + 1)$$.

Ban đầu ta có dãy số $$u, v, x, y, z, \dots$$ thì sau khi xóa $$u, v$$ sẽ nhận được dãy số $$a, x, y, z, \dots$$

Khi đó

$$(u + 1)(v + 1)(x + 1)(y + 1)(z + 1)\dots = (a + 1)(x + 1)(y + 1)(z + 1)\dots$$

Ta thấy tích các số trên bảng sau mỗi lần thực hiện xóa và thay số mới là không thay đổi.

Gọi $$A$$ là số cuối cùng còn lại trên bảng thì ta có

$$A + 1 = \left(\dfrac{1}{1} + 1\right)\left(\dfrac{1}{2} + 1\right)\left(\dfrac{1}{3} + 1\right)\dots\left(\dfrac{1}{2017} + 1\right) = \dfrac{2}{1} \cdot \dfrac{3}{2} \cdot \dfrac{4}{3} \dots \dfrac{2018}{2017} = 2018.$$

Suy ra $$A = 2017$$.

Vậy số cuối cùng còn lại trên bảng là $$2017$$.

**Bài toán 7.** Trên mặt phẳng cho 6 điểm bất kì sao cho khoảng cách giữa hai điểm tùy ý luôn lớn hơn $$1$$. Chứng minh rằng không tồn tại một hình tròn nào có bán kính bằng $$1$$ chứa bên trong cả 6 điểm đó.

*(Đề thi chọn HSG lớp 9, tỉnh Quảng Ngãi, năm học 2016 – 2017)*

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/196/figures/mot-so-bai-toan-to-hop-fig2.svg" alt="Đường tròn tâm O bán kính 1 chứa 6 điểm A, B, C, D, E, F nối tới tâm O"><figcaption>Hình vẽ minh họa Bài toán 7: 6 điểm \(A, B, C, D, E, F\) nằm trong đường tròn \((O; 1)\).</figcaption></figure>

Giả sử tồn tại đường tròn tâm $$O$$ bán kính bằng $$1$$ chứa bên trong 6 điểm $$A, B, C, D, E, F$$ đã cho.

Nếu có một trong sáu điểm trên trùng với $$O$$, giả sử đó là điểm $$A$$ thì từ $$OB = AB > 1$$, suy ra điểm $$B$$ nằm ngoài đường tròn $$(O; 1)$$ (mâu thuẫn với điều giả sử).

Do đó cả sáu điểm $$A, B, C, D, E, F$$ không có điểm nào trùng với điểm $$O$$.

Vì khoảng cách giữa hai điểm bất kì trong sáu điểm đó lớn hơn $$1$$ nên không có điểm nào nằm trên một bán kính.

Ta kí hiệu các điểm như trên hình vẽ.

Xét tam giác $$OAB$$ có $$OA \le 1$$, $$OB \le 1$$, $$AB > 1$$ nên $$AB > OA$$, $$AB > OB$$, từ đó $$\widehat{AOB} > \widehat{OAB}$$ và $$\widehat{AOB} > \widehat{OBA}$$.

Suy ra $$\widehat{AOB} > 180^\circ : 3 = 60^\circ$$.

Tương tự ta có số đo các góc $$BOC, COD, DOE, EOF, FOA$$ đều lớn hơn $$60^\circ$$.

Do đó $$\widehat{AOB} + \widehat{BOC} + \widehat{COD} + \widehat{DOE} + \widehat{EOF} + \widehat{FOA} > 360^\circ$$ (vô lí).

Do đó điều giả sử là sai.

Suy ra đpcm.

**Bài toán 8.** Trong tuần, mỗi ngày Nam chỉ chơi một môn thể thao. Nam chạy ba ngày một tuần nhưng không bao giờ chạy trong hai ngày liên tiếp. Vào thứ hai anh ta chơi bóng bàn và hai ngày sau anh ta chơi bóng đá. Nam còn đi bơi và chơi cầu lông, nhưng không bao giờ Nam chơi cầu lông sau ngày anh ta chạy hoặc bơi. Hỏi ngày nào trong tuần Nam đi bơi?

*(Đề thi chọn HSG lớp 9, TP. Hồ Chí Minh, năm học 2016 – 2017)*

**Lời giải.** Thứ hai Nam chơi bóng bàn và hai ngày sau đó chơi bóng đá nên suy ra thứ tư Nam chơi bóng đá. Mặt khác, Nam không chơi cầu lông sau ngày chạy hoặc bơi suy ra Nam không chơi cầu lông vào các ngày thứ sáu, thứ bảy và chủ nhật.

Do đó Nam chơi cầu lông vào thứ ba hoặc thứ năm.

Nam không chơi cầu lông vào thứ ba được và để ý rằng các ngày thứ năm, thứ sáu, thứ bảy, chủ nhật là các ngày liên tiếp. Vì Nam không chạy vào hai ngày liên tiếp nên Nam chơi cầu lông vào thứ Năm.

Suy ra Nam chạy trong các ngày thứ ba, thứ sáu và chủ nhật.

Vậy Nam đi bơi vào thứ bảy.

*Các bạn hãy luyện tập với các bài toán sau nhé.*

**Bài 1.** Cho tập hợp $$A$$ gồm $$21$$ phần tử là các số nguyên khác nhau thỏa mãn tổng của $$11$$ phần tử bất kì lớn hơn tổng của $$10$$ phần tử còn lại. Biết các số $$101$$ và $$102$$ thuộc tập $$A$$. Tìm tất cả các phần tử của tập hợp $$A$$.

*(Đề thi chọn HSG lớp 9, tỉnh Hải Phòng, năm học 2016 – 2017)*

**Bài 2.** Trên mặt phẳng lấy $$21$$ điểm bất kì trong đó không có 3 điểm nào thẳng hàng, mỗi điểm được tô bởi một trong bốn màu là đỏ, cam, vàng, lục. Các đoạn thẳng nối 2 điểm trong $$21$$ điểm đó được tô bởi một trong hai màu là chàm hoặc tím. Xét các tam giác có ba đỉnh là ba trong $$21$$ điểm đã cho. Chứng minh rằng tồn tại một tam giác có ba đỉnh cùng màu và ba cạnh cũng cùng màu.

*(Đề thi chọn HSG lớp 9, tỉnh Quảng Trị, năm học 2017 – 2018)*
