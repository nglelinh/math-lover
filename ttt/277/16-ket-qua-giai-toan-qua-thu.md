---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 275)"
issue: "277"
section: "Kết quả Giải toán qua thư"
author: "Nguyễn Việt Hải, Nguyễn Ngọc Hân, Nguyễn Phúc Bình"
pages: "16–17"
order: 16
permalink: /ttt/277/16-ket-qua-giai-toan-qua-thu/
---

## Bài 1(275)

Cho tập hợp $$A = \{1; 2; \dots; 2024\}$$. Hỏi có bao nhiêu phần tử thuộc tập hợp $$A$$ mà hoặc chỉ chia hết cho $$6$$ hoặc chỉ chia hết cho $$10$$ hoặc chỉ chia hết cho $$15$$?

**Lời giải.** Trong các số từ $$1$$ đến $$30$$ có bốn số là bội của $$6$$ đó là $$6; 12; 18; 24$$, có hai số là bội của $$10$$ đó là $$10; 20$$, có một số là bội của $$15$$ đó là $$15$$, còn số $$30$$ chia hết cho cả $$6; 10; 15$$. Như vậy có $$7$$ số chỉ chia hết cho $$6$$ hoặc chỉ chia hết cho $$10$$ hoặc chỉ chia hết cho $$15$$. Trong mỗi bộ $$30$$ số tiếp theo dạng $$30k + n$$ với $$k$$ là số nguyên dương và $$n$$ lấy giá trị từ $$1$$ đến $$30$$ cũng vậy.

Trong $$2010$$ số từ $$1$$ đến $$2010$$ có $$67$$ bộ $$30$$ số nên có $$67 \cdot 7 = 469$$ số chỉ chia hết cho $$6$$ hoặc chỉ chia hết cho $$10$$ hoặc chỉ chia hết cho $$15$$.

Xét $$14$$ số còn lại từ $$2011$$ đến $$2024$$ thì không có số nào chia hết cho $$15$$; có hai số chỉ chia hết cho $$6$$ mà không chia hết cho $$10$$ và không chia hết cho $$15$$ đó là $$2016; 2022$$, có một số chỉ chia hết cho $$10$$ mà không chia hết cho $$6$$ và không chia hết cho $$15$$ đó là $$2020$$.

Vậy có tất cả $$469 + 3 = 472$$ số trong tập $$A$$ mà hoặc chỉ chia hết cho $$6$$ hoặc chỉ chia hết cho $$10$$ hoặc chỉ chia hết cho $$15$$.

**Nhận xét.** Các bạn sau có lời giải đúng: *Nguyễn Trung Sơn*, *Giang Minh Quang*, 6A6, THCS Yên Lạc, Tam Hồng; *Nguyễn Duy Nghĩa*, 6C, THCS Lý Tự Trọng, Bình Nguyên, **Phú Thọ**; *Đoàn Bảo Yến*, 6A4, THCS Lê Văn Thịnh, Gia Bình; *Đào Thuận Hải*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Đinh Trung Đức*, *Bùi Gia Hưng*, *Nguyễn An Phú*, 7A, *Nguyễn Bảo Ngân*, 7B, *Nguyễn Trọng Hiếu*, 7D, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Nguyễn Việt Anh*, *Nguyễn Đình Lộc*, *Nguyễn Phúc Hưng*, *Đặng Văn Hoàng*, 7A1, THCS Quán Hành; *Phan La Vy*, 6C, *Phan Đặng Hoàng An*, *Đặng Nhật Hoàng*, 6D, THCS Bạch Liêu, Yên Thành; *Trần Nhật Minh*, 6C, *Ngô Phương Lan*, 7A, *Đặng Phương Chi*, 7B, *Trần Sơn Hà*, 7D, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**; *Trần Thị Ngọc Trâm*, 7A, THCS Bình Thịnh, Đức Thịnh; *Phan Thanh Huyền*, *Trần Lâm Dũng*, 7C, *Nguyễn Anh Thư*, *Nguyễn Linh Đan*, 7D, THCS Xuân Diệu, Can Lộc, **Hà Tĩnh**.

**Nguyễn Việt Hải**

## Bài 2(275)

Cho $$a, b, c$$ là các số tự nhiên thay đổi sao cho ba tổng sau bằng nhau:

$$
S_1 = a + (a + 1) + (a + 2) + \dots + (a + 43) + (a + 44),
$$

$$
S_2 = b + (b + 1) + (b + 2) + \dots + (b + 73) + (b + 74),
$$

$$
S_3 = c + (c + 1) + (c + 2) + \dots + (c + 79) + (c + 80).
$$

Hãy tìm giá trị nhỏ nhất của mỗi số $$a, b, c$$.

**Lời giải.** Dễ dàng tính được $$S_1 = 45a + 990$$, $$S_2 = 75b + 2775$$, $$S_3 = 81c + 3240$$.

Theo giả thiết thì $$S_1 = S_2 = S_3$$ nên ta có $$45a + 990 = 75b + 2775 = 81c + 3240 = k$$.

Do $$a, b, c$$ là các số tự nhiên nên $$k$$ cũng là số tự nhiên và $$k \ge 3240$$. Lúc này ta có

$$
a = \frac{k}{45} - 22, \quad b = \frac{k}{75} - 37, \quad c = \frac{k}{81} - 40.
$$

Cũng do $$a, b, c$$ là các số tự nhiên nên từ đây suy ra $$k \in \text{BC}(45; 75; 81) = \{0; 2025; 4050; \dots\}$$.

Do $$a, b, c$$ cần tìm là nhỏ nhất và $$k \ge 3240$$ nên $$k = 4050$$. Khi đó $$a = 68,\ b = 17,\ c = 10$$.

Vậy giá trị nhỏ nhất của các số tự nhiên $$a, b, c$$ lần lượt là $$68,\ 17,\ 10$$.

**Nhận xét.** Đây là bài toán số học hay nhưng không khó. Các bạn sau có lời giải tốt: *Tăng Uy Vũ*, 6A1, THCS Giảng Võ 2, Giảng Võ, **Hà Nội**; *Nguyễn Duy Nghĩa*, 6C, THCS Lý Tự Trọng, Bình Nguyên, **Phú Thọ**; *Đoàn Bảo Yến*, 6A4, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**; *Phạm Khánh Chi*, *Đinh Trung Đức*, *Bùi Gia Hưng*, *Vũ Tuấn Kiệt*, 7A, *Nguyễn Tuấn Minh*, 7B, *Nguyễn Trọng Hiếu*, 7D, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Nguyễn Việt Anh*, *Đặng Văn Hoàng*, *Nguyễn Phúc Hưng*, *Nguyễn Đình Lộc*, 7A1, THCS Quán Hành, Nghi Lộc; *Phan La Vy*, 6C, THCS Bạch Liêu, Yên Thành; *Thái Khắc Tuấn Bách*, *Nguyễn Tất Trí Dũng*, 6A, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Quang Anh*, *Nguyễn Viết Gia Đạt*, 6A, *Trần Nhật Minh*, 6C, *Ngô Phương Lan*, 7A, *Đặng Phương Chi*, 7B, *Trần Sơn Hà*, 7D, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**; *Trần Thị Ngọc Trâm*, 7A, THCS Bình Thịnh, Đức Thịnh; *Trần Lâm Dũng*, *Phan Thanh Huyền*, 7C, *Nguyễn Diệu Huyền*, *Nguyễn Anh Thư*, 7D, THCS Xuân Diệu, Can Lộc, **Hà Tĩnh**.

**Nguyễn Ngọc Hân**

## Bài 3(275)

Tìm tất cả các bộ số nguyên dương $$(x, y, z)$$ thỏa mãn $$x + y + z = 2024$$, đồng thời biểu thức $$A = x! + y! + z!$$ đạt giá trị nhỏ nhất.

**Lời giải.** Trước hết ta chứng minh nếu tồn tại các số nguyên dương $$x, y$$ thỏa mãn $$x - y \ge 2$$ thì giá trị biểu thức $$A = x! + y! + z!$$ không nhỏ nhất.

Thật vậy, với $$x, y$$ nguyên dương, $$x - y \ge 2$$ thì $$x > 2$$ và $$(x - 1)! \ge (y + 1)! = (y + 1)y! > y \cdot y!$$.

Khi đó ta có

$$
x! + y! - (x - 1)! - (y + 1)! = (x - 1)!(x - 1) - y \cdot y! > (x - 1)! - y \cdot y! > 0.
$$

Suy ra $$x! + y! + z! > (x - 1)! + (y + 1)! + z!$$.

Như vậy để biểu thức $$A = x! + y! + z!$$ đạt giá trị nhỏ nhất thì khoảng cách giữa hai trong ba số $$x, y, z$$ không vượt quá $$1$$.

Mặt khác $$2024 = 674 + 675 + 675$$ nên các bộ số nguyên dương $$(x, y, z)$$ thỏa mãn là $$(674, 675, 675)$$ và các hoán vị.

**Nhận xét.** Các bạn sau có lời giải đúng: *Nguyễn Gia Vĩnh*, 6A1, THCS Phú Đô, Từ Liêm, **Hà Nội**; *Đinh Trung Đức*, *Nguyễn An Phú*, 7A, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Phan La Vy*, 6C, THCS Bạch Liêu, Yên Thành, **Nghệ An**.

**Nguyễn Phúc Bình**

## Bài 4(275)

Cho tam giác $$ABC$$ có các góc $$ABC$$ và $$ACB$$ nhọn. Trên cạnh $$BC$$ lấy các điểm $$I$$ và $$J$$ ($$I$$ nằm giữa $$B$$ và $$J$$) sao cho $$\widehat{BAI} = \widehat{CAJ} < 90^\circ$$. Kẻ đường thẳng đi qua $$B$$ và vuông góc với $$AB$$, đường thẳng này cắt tia $$AI$$ ở $$D$$. Kẻ đường thẳng đi qua $$C$$ và vuông góc với $$AC$$, đường thẳng này cắt tia $$AJ$$ ở $$E$$. Gọi $$M$$ là trung điểm của đoạn thẳng $$DE$$. So sánh độ dài của hai đoạn thẳng $$MB$$ và $$MC$$.

**Lời giải.** Ta cần hai kết quả quen thuộc sau:

- Trong một tam giác vuông, đường trung tuyến ứng với cạnh huyền bằng nửa độ dài cạnh huyền.
- Đoạn thẳng nối trung điểm hai cạnh của một tam giác thì song song và bằng nửa độ dài cạnh thứ ba.

Gọi $$N, K$$ theo thứ tự là trung điểm của các đoạn thẳng $$AD$$ và $$AE$$.

<figure class="ttt-figure">
  <img src="/public/ttt/277/figures/16-ket-qua-giai-toan-qua-thu-fig1.svg" alt="Hình minh họa Bài 4(275) tam giác ABC và các điểm I, J, D, E, N, K, M">
  <figcaption>Hình minh họa Bài 4(275).</figcaption>
</figure>

Từ giả thiết, cùng hai kết quả trên ta có

$$
BN = \dfrac{1}{2}AD = MK, \quad MN = \dfrac{1}{2}AE = CK. \quad (1)
$$

Tam giác $$ANB$$ cân tại $$N$$, tam giác $$AKC$$ cân tại $$K$$ nên $$\widehat{BND} = 2\widehat{BAN} = 2\widehat{CAK} = \widehat{CKE}$$.

Do $$MN \parallel AE$$, $$MK \parallel AD$$ nên $$\widehat{DNM} = \widehat{DAE} = \widehat{EKM}$$.

Suy ra

$$
\widehat{BNM} = \widehat{BND} + \widehat{DNM} = \widehat{CKE} + \widehat{EKM} = \widehat{CKM}. \quad (2)
$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\triangle BNM = \triangle MKC$$ (c.g.c) nên $$MB = MC$$.

**Nhận xét.** Các bạn sau có lời giải tốt: *Đoàn Bảo Yến*, 6A4, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**; *Phạm Khánh Chi*, *Vũ Tuấn Kiệt*, 7A, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Đặng Văn Hoàng*, 7A1, THCS Quán Hành, Nghi Lộc, **Nghệ An**.

**QUANG ANH**

**Bài 5(275).** Xét số tự nhiên $$n$$ và hai người chơi $$A$$ và $$B$$ thay phiên nhau chơi trò chơi sau: ở nước đi đầu tiên của mình, $$A$$ ghi số $$1$$ và ở mỗi nước đi tiếp theo, người chơi có thể hoặc cộng $$1$$ vào số hiện tại hoặc nhân số hiện tại với $$2$$ nếu kết quả không vượt quá $$n$$. Người thắng là người đầu tiên ghi được số $$n$$. Tìm số tự nhiên $$n > 2026$$ nhỏ nhất để $$B$$ có chiến thuật thắng dù $$A$$ có chơi như thế nào đi chăng nữa.

**Lời giải.** Chú ý là nếu $$n$$ lẻ thì $$A$$ luôn thắng theo chiến thuật cộng $$1$$ vào các nước đi của mình thế thì sau nước đi của $$A$$, $$B$$ chỉ có thể viết được số chẵn. Như vậy để $$B$$ thắng thì $$n$$ phải chẵn.

Tiếp theo ta phát biểu và chứng minh bổ đề:

**Bổ đề.** Nếu một người chơi $$X$$ có chiến lược thắng khi đích là $$n$$, thì $$X$$ cũng có chiến lược thắng khi đích là $$4n$$ và $$4n + 2$$.

**Chứng minh.** Gọi $$Y$$ là đối thủ của $$X$$ và đặt $$m \in \{4n;\; 4n + 2\}$$.

Bước 1. $$X$$ là người đầu tiên tạo ra $$n$$. Vì $$X$$ thắng cho $$n$$ nên trong trò chơi với đích $$m$$, $$X$$ có thể chơi sao cho $$X$$ là người đầu tiên tạo ra số $$n$$. Do đó $$Y$$ là người đầu tiên tạo ra số lớn hơn $$n$$ nhưng không vượt quá $$2n$$.

Bước 2. $$X$$ là người đầu tiên tạo ra số lớn hơn $$2n + 1$$. Tiếp tục $$X$$ nhân đôi số mà $$Y$$ viết ở trên thì thu được số $$t$$ chẵn và $$2n + 2 \le t \le 4n$$.

Bước 3. $$X$$ thắng.

Với $$t \ge 2n + 2$$ và $$m \in \{4n;\; 4n + 2\}$$, ta có $$2t \ge 4n + 4 > m$$ nên từ thời điểm này trở đi không ai còn được phép nhân $$2$$ mà chỉ có thể cộng $$1$$. Trò chơi sẽ tạo ra các số sau đây (người tạo ra $$t$$ là $$X$$): $$t + 1 \to t + 2 \to \ldots \to m$$.

Số bước còn lại là $$m - t$$. Vì $$m$$ và $$t$$ đều chẵn nên $$m - t$$ là số chẵn. Do $$Y$$ tạo ra $$t + 1$$ nên sau số chẵn bước, $$X$$ sẽ ghi được số $$m$$. Vậy $$X$$ thắng cho $$m$$. Bổ đề được chứng minh.

Trở lại bài toán, dễ thấy $$B$$ thắng với $$n = 2$$.

Do đó $$B$$ thắng với $$2 \cdot 4^5 = 2048 > 2026$$.

Hơn nữa với các số chẵn $$n \in [2020, 2047]$$ thì lùi liên tiếp $$\dfrac{n}{4}$$ hoặc $$\dfrac{n - 2}{4}$$ thì kết quả thu được luôn là số lẻ, tức là vị trí mà $$A$$ thắng. Tóm lại giá trị nhỏ nhất của $$n$$ là $$2048$$.

**Nhận xét.** Rất tiếc không có bạn nào đưa ra lời giải đúng cho bài toán này.

**NGUYỄN TIẾN LÂM**

**Bài 6(275).** Với $$x, y$$ là các số thực thỏa mãn $$\dfrac{1}{2} \le x \le \dfrac{3}{2}$$, $$\dfrac{1}{2} \le y \le \dfrac{3}{2}$$, tìm giá trị lớn nhất của biểu thức

$$
P = \left(4x^2 + \dfrac{6}{y^2} - \dfrac{10}{x}\right)\left(4y^2 + \dfrac{6}{x^2} - \dfrac{10}{y}\right).
$$

**Lời giải.** Sử dụng bất đẳng thức $$ab \le \dfrac{1}{4}(a + b)^2$$ với mọi số thực $$a, b$$ ta có

$$
P \le \dfrac{1}{4}\left(4x^2 + \dfrac{6}{x^2} - \dfrac{10}{x} + 4y^2 + \dfrac{6}{y^2} - \dfrac{10}{y}\right)^2.
$$

Với $$\dfrac{1}{2} \le x \le \dfrac{3}{2}$$ ta có

$$
4x^2 + \dfrac{6}{x^2} - \dfrac{10}{x} - 5 = \dfrac{4x^4 - 5x^2 - 10x + 6}{x^2} = \dfrac{(2x - 1)(2x - 3)(x^2 + 2x + 2)}{x^2} \le 0.
$$

Suy ra $$4x^2 + \dfrac{6}{x^2} - \dfrac{10}{x} \le 5$$.

Tương tự, $$4y^2 + \dfrac{6}{y^2} - \dfrac{10}{y} \le 5$$.

Do đó $$P \le \dfrac{1}{4}(5 + 5)^2 = 25$$.

Dấu đẳng thức xảy ra khi $$x = y = \dfrac{1}{2}$$ hoặc $$x = y = \dfrac{3}{2}$$.

Vậy giá trị lớn nhất của $$P$$ là $$25$$.

**Nhận xét.** Bài toán này tương đối dễ, điểm mấu chốt là dự đoán được giá trị của biến để giá trị của $$P$$ nhỏ nhất, từ đó dẫn đến đánh giá $$4x^2 + \dfrac{6}{x^2} - \dfrac{10}{x} \le 5$$. Các bạn sau có lời giải đúng: *Nguyễn Khôi Nguyên*, 9A1, THCS Yên Phong, Yên Phong; *Nguyễn Thế Minh*, *Nguyễn Đức Trấn Phong*, 8A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Nguyễn Vũ Hoàng Anh*, 9E, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Phùng Quang Minh*, *Mai Nam Phong*, 8K, THCS Trần Mai Ninh, Hạc Thành, **Thanh Hóa**; *Đặng Ngọc Minh*, *Thái Hải Nam*, 8C, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**.

**ĐÀO VĂN NAM**

**Bài 7(275).** Cho các số thực dương $$a, b, c$$ thỏa mãn $$ab + bc + ca + abc = 4$$. Chứng minh rằng

$$
\dfrac{a - b}{b + 2} + \dfrac{b - c}{c + 2} + \dfrac{c - a}{a + 2} \ge 0.
$$

**Lời giải.** Sử dụng bất đẳng thức AM-GM ta có

$$
\begin{aligned}
\dfrac{a - b}{b + 2} + \dfrac{b - c}{c + 2} + \dfrac{c - a}{a + 2} + 3 &= \left(\dfrac{a - b}{b + 2} + 1\right) + \left(\dfrac{b - c}{c + 2} + 1\right) + \left(\dfrac{c - a}{a + 2} + 1\right) \\
&= \dfrac{a + 2}{b + 2} + \dfrac{b + 2}{c + 2} + \dfrac{c + 2}{a + 2} \ge 3\sqrt[3]{\dfrac{a + 2}{b + 2} \cdot \dfrac{b + 2}{c + 2} \cdot \dfrac{c + 2}{a + 2}} = 3.
\end{aligned}
$$

Suy ra $$\dfrac{a - b}{b + 2} + \dfrac{b - c}{c + 2} + \dfrac{c - a}{a + 2} \ge 0$$.

Dấu đẳng thức xảy ra khi $$a = b = c$$.

Kết hợp với giả thiết $$ab + bc + ca + abc = 4$$ ta được $$a = b = c = 1$$.

**Nhận xét.** Bài toán này dễ và vẫn đúng với mọi số thực dương $$a, b, c$$ mà không cần điều kiện $$ab + bc + ca + abc = 4$$. Các bạn sau có lời giải đúng: *Nguyễn Gia Thịnh*, 8A3, THCS Cầu Giấy, Yên Hòa, **Hà Nội**; *Nguyễn Văn Cư*, *Nguyễn Anh Đức*, *Nguyễn Mạnh Hùng*, *Nguyễn Sỹ Quang Minh*, *Nguyễn Ngọc Nhi*, *Nguyễn Bá Minh Quân*, *Nguyễn Bảo Yến*, 8A1, *Nguyễn Khôi Nguyên*, 9A1, THCS Yên Phong, Yên Phong; *Nguyễn Thị Ngọc Châm*, *Nguyễn Thế Minh*, *Nguyễn Đức Trấn Phong*, 8A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Lê Gia Hưng*, *Nguyễn Bá Tùng Long*, 9A, *Tùng Dương*, *Phạm Minh Hải*, *Hoàng Anh Vũ*, 9B, *Hà Phương*, *Đỗ Đức Trung*, 9C, *Nguyễn Quý Đức*, 9D, *Nguyễn Việt Bách*, 9E, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Chu Ngọc Khánh Hà*, *Lê Quang Huy*, *Nguyễn Trường Nguyên*, 9A1, THCS Nguyễn Hiền, Nam Ninh, **Ninh Bình**; *Phùng Quang Minh*, *Mai Nam Phong*, 8K, THCS Trần Mai Ninh, Hạc Thành, **Thanh Hóa**; *Ngô Trần Ngọc Bảo*, 8D, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Hữu Nam*, 8B, *Nguyễn Minh Đức*, *Đặng Ngọc Minh*, *Thái Hải Nam*, 8C, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**; *Hoàng Lê Anh Tuấn*, 9A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**.

**HOÀNG LÊ NHẬT TÙNG**

**Bài 8(275).** Cho tam giác nhọn $$ABC$$ có $$AB < AC$$, $$H$$ là trực tâm, $$O$$ là tâm đường tròn ngoại tiếp. Gọi $$M$$ là trung điểm của $$BC$$. Đường thẳng đi qua $$H$$ và song song với $$AO$$ cắt $$AB, AC$$ theo thứ tự tại $$D, E$$. Gọi $$K$$ là tâm đường tròn ngoại tiếp tam giác $$ADE$$. Chứng minh rằng ba điểm $$K, H, M$$ thẳng hàng.

**Lời giải.** Gọi $$N$$ là trung điểm của $$DE$$, $$L$$ là hình chiếu vuông góc của $$H$$ trên $$BC$$.

Ta có $$\widehat{HEC} = \widehat{OAC} = \widehat{HAB}$$, suy ra các tam giác $$HEA$$ và $$HAD$$ đồng dạng nên $$HA^2 = HD \cdot HE$$, suy ra $$HA$$ là tiếp tuyến của đường tròn $$(K)$$ nên $$\widehat{KAH} = 90^\circ$$.

Kết hợp với $$\widehat{KNH} = 90^\circ$$ ta được tứ giác $$AHKN$$ nội tiếp, suy ra $$\widehat{HKA} = \widehat{HNA}$$. $$(1)$$

<figure class="ttt-figure">
  <img src="/public/ttt/277/figures/cont-20-fig1.svg" alt="Hình vẽ Bài 8(275)">
  <figcaption>Hình vẽ lời giải Bài 8(275)</figcaption>
</figure>

Lại có $$\widehat{DEA} = \widehat{DAH} = \widehat{BCH}$$, $$\widehat{EDA} = \widehat{CAH} = \widehat{CBH}$$, suy ra các tam giác $$DEA$$ và $$BCH$$ đồng dạng. Mà $$AN, HM$$ theo thứ tự là trung tuyến của các tam giác trên nên các tam giác $$DNA$$ và $$BMH$$ đồng dạng, suy ra $$\widehat{DNA} = \widehat{BMH}$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\widehat{HKA} = \widehat{HML}$$, kéo theo $$\widehat{KHA} = \widehat{MHL}$$. Từ đây suy ra ba điểm $$K, H, M$$ thẳng hàng.

**Nhận xét.** Bài toán không khó nhưng có ít bạn tham gia giải bài. Các bạn sau đưa ra lời giải đúng: *Lê Gia Hưng*, 9A, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Hoàng Lê Anh Tuấn*, 9A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**.

**LƯU CÔNG ĐÔNG**

### ĐƯỢC THƯỞNG KÌ NÀY — Thi giải toán qua thư

*Đoàn Bảo Yến*, 6A4, THCS Lê Văn Thịnh, Gia Bình; *Nguyễn Thế Minh*, 8A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Vũ Tuấn Kiệt*, *Đinh Trung Đức*, 7A, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Hoàng Lê Anh Tuấn*, 9A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Duy Nghĩa*, 6C, THCS Lý Tự Trọng, Bình Nguyên, **Phú Thọ**; *Phùng Quang Minh*, *Mai Nam Phong*, 8K, THCS Trần Mai Ninh, Hạc Thành, **Thanh Hóa**; *Đặng Văn Hoàng*, 7A1, THCS Quán Hành, Nghi Lộc; *Phan La Vy*, 6C, THCS Bạch Liêu, Yên Thành, **Nghệ An**.
