---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 268)"
issue: "271"
order: 160
pages: "16–17"
section: "Giải toán qua thư"
author: "Nhiều tác giả"
permalink: /ttt/271/16-ket-qua-giai-toan-qua-thu-268/
---

## Bài 1(268)

Cho

$$T = \frac{5}{2 \cdot 3 \cdot 4 \cdot 5 \cdot 6} + \frac{6}{2 \cdot 3 \cdot 4 \cdot 5 \cdot 6 \cdot 7} + \frac{7}{2 \cdot 3 \cdot 4 \cdot 5 \cdot 6 \cdot 7 \cdot 8} + \ldots + \frac{2024}{2 \cdot 3 \cdot 4 \cdot 5 \cdot 6 \cdot 7 \cdot 8 \cdots 2025}.$$

Hãy so sánh $$T$$ với $$1\%$$.

**Lời giải.** Mỗi số hạng của $$T$$ có dạng

$$\frac{n}{2 \cdot 3 \cdot 4 \cdots n \cdot (n + 1)} = \frac{n}{(n + 1)!}.$$

Ta có

$$\frac{n}{(n + 1)!} = \frac{n + 1 - 1}{(n + 1)!} = \frac{n + 1}{(n + 1)!} - \frac{1}{(n + 1)!} = \frac{1}{n!} - \frac{1}{(n + 1)!}.$$

Thay $$n$$ lần lượt bằng $$5; 6; 7; \ldots; 2024$$ vào tổng $$T$$ ta được

$$T = \frac{1}{5!} - \frac{1}{6!} + \frac{1}{6!} - \frac{1}{7!} + \ldots + \frac{1}{2024!} - \frac{1}{2025!} = \frac{1}{5!} - \frac{1}{2025!} < \frac{1}{5!} = \frac{1}{120} < \frac{1}{100}.$$

Vậy $$T < 1\%$$.

**Nhận xét.** Các bạn sau có lời giải đúng: *Nguyễn Hữu An Bình*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Tạ Minh Hằng*, 7A6, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Trí Hiếu*, 6A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Lê Thị Hà An, Nguyễn Hà Vy*, 6A1, THCS Quán Hành, Nghi Lộc; *Trần Sơn Hà*, 6D, *Đặng Ngọc Minh*, 7C, *Phan Khôi Nguyên*, 7D, THCS Đặng Thai Mai; *Trần Ngọc Quân*, 7B, THCS Lý Nhật Quang, Đô Lương; *Lê Kim Ngân*, 7A1, THCS Quỳnh Thiện, Hoàng Mai, **Nghệ An**.

*NGUYỄN VIỆT HẢI*

## Bài 2(268)

Cho tập hợp $$A = \{1; 2; \ldots; 2024\}$$. Gọi $$B$$ là tập hợp con của tập hợp $$A$$ và $$B$$ có ba phần tử mà tổng của ba phần tử đó là số chẵn. Gọi $$n(B)$$ là số tập hợp $$B$$ như thế. Chứng minh rằng $$n(B)$$ chia hết cho $$2023$$.

*(Do sơ suất nên đề đã viết nhầm thành số 2024. Thành thật xin lỗi bạn đọc)*

**Lời giải.** Gọi $$B = \{a; b; c\}$$ với $$a; b; c \in A$$ và $$a + b + c$$ là số chẵn.

- **Trường hợp 1:** Ba số $$a, b, c$$ đều là số chẵn thì số tập hợp $$B$$ là: $$1012 \cdot 1011 \cdot 1010 : 6$$.
- **Trường hợp 2:** Hai trong ba số $$a, b, c$$ là số lẻ, số còn lại là số chẵn thì số tập hợp $$B$$ là: $$1012 \cdot 1011 \cdot 1012 : 2$$.

Số tập hợp $$B$$ thỏa mãn yêu cầu bài toán là:

$$1012 \cdot 1011 \cdot 1010 : 6 + 1012 \cdot 1011 \cdot 1012 : 2 = 337 \cdot 1012 \cdot 2023.$$

Vậy $$n(B)$$ chia hết cho $$2023$$.

**Nhận xét.** Đây là bài toán số học hay nhưng không khó. Một số lời giải mắc sai lầm khi tính tất cả các hoán vị của bộ số $$(a, b, c)$$. Ta cần chú ý, với một bộ số $$(a, b, c)$$ chỉ viết được một tập hợp gồm cả ba số đó. Các bạn sau có lời giải tốt: *Nguyễn Phúc Hưng, Nguyễn Đình Lộc, Nguyễn Hà Vy*, 6A1, THCS Quán Hành, Nghi Lộc; *Trần Sơn Hà*, 6D, *Nguyễn Trọng Nhân*, 7B, *Đặng Ngọc Minh*, 7C, *Phan Khôi Nguyên*, 7D, THCS Đặng Thai Mai, **Nghệ An**.

*NGUYỄN NGỌC HÂN*

## Bài 3(268)

Cho $$2025$$ số tự nhiên liên tiếp từ $$1$$ đến $$2025$$. Ta đặt trước mỗi số (trong $$2025$$ số đã cho) bởi một dấu “cộng” hoặc một dấu “trừ” rồi tính tổng của $$2025$$ số mới này. Hỏi giá trị nhỏ nhất của tổng là bao nhiêu? Biết tổng là một số tự nhiên.

**Lời giải.** Từ giả thiết, dễ thấy giá trị lớn nhất trong các tổng thu được là:

$$1 + 2 + \ldots + 2025 = 2025 \cdot 1013$$ là một số lẻ.

Mọi tổng thu được khác tổng trên khi ta thay mỗi dấu “cộng” bất kì trong tổng trên bởi một dấu “trừ”. Giả sử thay một dấu “cộng” đứng trước số hạng $$a$$ trong tổng trên bởi một dấu “trừ” thì giá trị của tổng trên giảm đi $$2a$$ nên tổng mới thu được cũng là số lẻ.

Như vậy, nếu đặt trước mỗi số (trong $$2025$$ số đã cho) bởi một dấu “cộng” hoặc một dấu “trừ” rồi tính tổng của $$2025$$ số mới này thì giá trị của tổng mới đó luôn lẻ.

Do tổng mới này phải có giá trị là số tự nhiên nên giá trị nhỏ nhất của tổng mới này có thể là $$1$$.

Ta có thể thu được số $$1$$ nếu đặt các dấu như sau:

$$1 + 2 - 3 - 4 + 5 + 6 - 7 - 8 + 9 + \ldots + 2022 - 2023 - 2024 + 2025 = 1.$$

Vậy giá trị nhỏ nhất của tổng thu được là $$1$$.

**Nhận xét.** Các bạn sau có lời giải đúng: *Kim Hồng Dương*, 7A6, THCS Yên Lạc, Yên Lạc; *Ngô Hoàng Bách, Phạm Nhật Minh, Nguyễn Bình Minh, Nguyễn Huy Long*, 7A, THCS Lý Tự Trọng, Bình Xuyên, **Vĩnh Phúc**; *Lê Phi Long*, 7A3, THCS Nguyễn Hồng Lễ, Sầm Sơn, **Thanh Hóa**; *Đặng Văn Hoàng, Nguyễn Phúc Hưng, Phan Công Minh, Nguyễn Đình Sơn Lâm, Nguyễn Đình Lộc, Nguyễn Hà Vy*, 6A1, THCS Quán Hành, Nghi Lộc; *Thái Hữu Đạt*, 7A, THCS Bạch Liêu, Yên Thành; *Lê Kim Ngân*, 7A1, THCS Quỳnh Thiện, Hoàng Mai; *Phạm Nguyễn Nguyệt Linh*, 7B, THCS Lý Nhật Quang, Đô Lương; *Trần Sơn Hà*, 6D, *Đặng Ngọc Minh*, 7C, *Phan Khôi Nguyên*, 7D, THCS Đặng Thai Mai, **Nghệ An**; *Lê Thị Thành Bình*, 7A3, THCS Lê Văn Thiêm, **Hà Tĩnh**.

*HOÀNG LÊ NHẬT TÙNG*

## Bài 4(268)

Cho tam giác $$ABC$$ vuông tại $$A$$ có $$AH$$ là đường cao và $$BH - CH = AC$$. Trên cạnh $$BC$$ lấy điểm $$D$$ sao cho $$H$$ là trung điểm của $$CD$$. Chứng minh rằng $$AH$$ và các đường phân giác của các góc $$ADC, ACD$$ đồng quy.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/ket-qua-giai-toan-qua-thu-268-fig1.svg" alt="Hình vẽ Bài 4(268): Tam giác ABC vuông tại A, đường cao AH, D đối xứng C qua H, E đối xứng B qua H">
  <figcaption>Hình vẽ Bài 4(268): Lấy điểm \(E\) trên tia đối của tia \(CB\) sao cho \(HE = HB\).</figcaption>
</figure>

Trên tia đối của tia $$CB$$ lấy điểm $$E$$ sao cho $$HE = HB$$.

Ta có $$CE = HE - HC = BH - CH = AC$$ nên tam giác $$ACE$$ cân tại $$C$$, suy ra $$\widehat{CAE} = \widehat{CEA}$$.

Do đó $$\widehat{ACB} = 2\widehat{AEC} = 2\widehat{ABC}$$, suy ra $$\widehat{ACB} = 60^\circ$$.

Tam giác $$ACD$$ có $$AH$$ là đường cao và là đường trung tuyến nên tam giác $$ACD$$ cân tại $$A$$. Kết hợp với $$\widehat{ACB} = 60^\circ$$, suy ra tam giác $$ACD$$ là tam giác đều.

Vậy $$AH$$ và các đường phân giác của các góc $$ADC, ACD$$ đồng quy.

**Nhận xét.** Ta có thể chứng minh $$AH$$ là phân giác của tam giác $$ACD$$ mà không cần sử dụng giả thiết $$BH - CH = AC$$. Các bạn sau có lời giải đúng: *Nguyễn Hữu An Bình, Nguyễn Xuân Thủy*, 7A1, THCS Yên Phong, Yên Phong; *Lê Minh Đạt, Lê Minh Tiến*, 7A3, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**; *Nguyễn Bảo Châu, Kim Hồng Dương*, 7A6, THCS Yên Lạc, Yên Lạc; *Trần Hoàng Quân*, 7A, THCS Lập Thạch, Lập Thạch, **Vĩnh Phúc**; *Lê Phi Long*, 7A3, THCS Nguyễn Hồng Lễ, Sầm Sơn, **Thanh Hóa**; *Lê Kim Ngân*, 7A1, THCS Quỳnh Thiện, Hoàng Mai; *Nguyễn Thị Kim Ngân*, 7B, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Trọng Nhân*, 7B, *Đặng Ngọc Minh, Trần Nguyên Phong*, 7C, *Nguyễn Đình Gia Huy*, 7I, THCS Đặng Thai Mai, **Nghệ An**.

*QUANG ANH*

**Bài 5(268).** Cho bảng ô vuông cỡ $$10 \times 9$$. Người ta phủ kín bảng ô vuông bởi một số hình dưới đây (có thể xoay các góc $$k \cdot 90^\circ$$ với $$k \in \mathbb{N}$$).

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/cont-20-fig1.svg" alt="Ba loại mảnh ghép Loại 1, Loại 2, Loại 3">
  <figcaption>Ba loại hình dùng để phủ kín bảng ô vuông cỡ \(10 \times 9\).</figcaption>
</figure>

Gọi $$k$$ là tổng số hình loại 2 và loại 3 cần dùng. Tìm giá trị lớn nhất của $$k$$.

**Lời giải.** Ta giải bài toán tổng quát cho bảng ô vuông cỡ $$(2n) \times (2m + 1)$$.

Gọi $$h$$ là số hình loại 1 cần dùng. Thế thì do các hình loại 1, 2, 3 phủ kín bảng ô vuông nên $$4k + 5h = 2n(2m + 1)$$.

Ta tô đen các ô vuông $$(2i, 2j)$$ với $$1 \le i \le n$$, $$1 \le j \le m$$ như hình vẽ sau:

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/cont-20-fig2.svg" alt="Cách tô màu bảng ô vuông cỡ 10x9">
  <figcaption>Cách tô màu các ô vuông \((2i, 2j)\) với \(1 \le i \le n\), \(1 \le j \le m\).</figcaption>
</figure>

Thế thì mỗi hình loại 2 hoặc loại 3 chứa đúng một ô vuông được tô màu, còn hình loại 1 có thể chứa $$1$$ hoặc $$2$$ ô vuông được tô màu. Số ô vuông được tô màu của cả bảng là $$mn$$.

Theo lập luận này thì ta phải có $$k + h \le mn$$.

Suy ra $$5k + 5h \le 5mn$$.

Vì $$4k + 5h = 2n(2m + 1)$$ nên

$$2n(2m + 1) + k \le 5mn.$$

Do đó $$k \le 5mn - 2n(2m + 1) = mn - 2n$$.

Áp dụng cho $$m = 4$$, $$n = 5$$ ta thu được $$k \le 10$$.

Ta sẽ chỉ ra một cách phủ kín bảng $$10 \times 9$$ bằng $$10$$ hình loại 1, $$5$$ hình loại 2 và $$5$$ hình loại 3.

Chia hình $$10 \times 9$$ thành $$5$$ dải hình chữ nhật cỡ $$2 \times 9$$. Mỗi hình chữ nhật này được phủ kín bởi $$2$$ hình loại 1, $$1$$ hình loại 2 và $$1$$ hình loại 3 như hình vẽ:

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/cont-20-fig3.svg" alt="Cách phủ kín dải hình chữ nhật cỡ 2x9">
  <figcaption>Cách phủ kín mỗi dải hình chữ nhật cỡ \(2 \times 9\) bằng 2 hình loại 1, 1 hình loại 2 và 1 hình loại 3.</figcaption>
</figure>

Vậy $$k_{\max} = 10$$.

**Nhận xét.** Đây là bài toán tổ hợp giải bằng phương pháp tô màu (bản chất thật sự của phương pháp này là phân hoạch tập hợp). Tô màu các ô vuông của bảng sẽ phân chia các mảnh ghép thành hai nhóm (nhóm phủ 2 đen, 2 trắng và nhóm còn lại phủ 3 đen, 2 trắng hoặc 2 trắng, 3 đen) để từ đó thông qua số ô đen có thể đánh giá được số mảnh ghép. Các bạn sau có lời giải đúng: *Đào Duy Thành Công*, 8A1, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**; *Hoàng Văn Duy*, 8D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

*NGUYỄN TIẾN LÂM*

**Bài 6(268).** Xét các số thực dương $$a, b, c$$ thỏa mãn

$$a^2 + b^2 + c^2 + 4abc = 2(ab + bc + ca).$$

Tìm giá trị lớn nhất của biểu thức

$$P = a^2(1 - b)(1 - c).$$

**Lời giải.** Giả thiết của bài toán đã cho có thể viết lại thành $$(b + c - a)^2 = 4bc(1 - a)$$. Suy ra $$a \le 1$$.

Chứng minh tương tự, ta cũng có $$b \le 1$$, $$c \le 1$$.

Bây giờ, sử dụng bất đẳng thức AM–GM, ta có $$(b + c - a)^2 = 4bc(1 - a) \le (b + c)^2(1 - a)$$.

Suy ra

$$(b + c)^2 - 2a(b + c) + a^2 \le (b + c)^2 - a(b + c)^2$$

hay

$$a\bigl[a - 2(b + c) + (b + c)^2\bigr] \le 0.$$

Từ đó $$a \le (b + c)(2 - b - c)$$. Do đó

$$
\begin{aligned}
P &= a^2(1 - b)(1 - c) \le (b + c)^2(2 - b - c)^2(1 - b)(1 - c) \\
&= \frac{1}{16}(2b + 2c)(2b + 2c)(2 - b - c)(2 - b - c)(2 - 2b)(2 - 2c) \\
&\le \frac{1}{16}\left[\frac{2b + 2c + 2b + 2c + 2 - b - c + 2 - b - c + 2 - 2b + 2 - 2c}{6}\right]^6 \\
&= \frac{1}{16}\left(\frac{4}{3}\right)^6 = \frac{256}{729}.
\end{aligned}
$$

Mặt khác, với $$a = \frac{8}{9}$$, $$b = c = \frac{1}{3}$$ thì $$P = \frac{256}{729}$$.

Vậy $$P_{\max} = \frac{256}{729}$$.

**Nhận xét.** Bài toán này khó nên không có bạn nào đưa ra lời giải đúng.

*ĐÀO VĂN NAM*

**Bài 7(268).** Hình vẽ cho thấy bảy hình tròn được nối với nhau bởi ba đoạn thẳng. Các số $$9, 12, 18, 24, 36, 48, 96$$ cần được điền vào các hình tròn, mỗi hình tròn một số, sao cho tích của ba số trên mỗi đoạn thẳng trong ba đoạn thẳng đó là như nhau. Hỏi số được điền ở hình tròn trung tâm có thể là những số nào?

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/cont-20-fig4.svg" alt="Bảy hình tròn nối với nhau bởi ba đoạn thẳng">
  <figcaption>Bảy hình tròn được nối với nhau bởi ba đoạn thẳng đồng quy tại hình tròn trung tâm.</figcaption>
</figure>

**Lời giải.** Gọi các số được điền theo chiều kim đồng hồ là $$a, b, c, d, e, f$$ và số được điền ở tâm là $$x$$. Thế thì $$axd = bxe = cxf$$ hay $$ad = be = cf$$. Suy ra

$$abcdef = \frac{2^{17} \cdot 3^{10}}{x}$$

là số lập phương, điều đó chứng tỏ $$x = 2^m \cdot 3^n$$ với $$m, n$$ là các số tự nhiên và $$m \equiv 2 \pmod{3}$$, $$n \equiv 1 \pmod{3}$$.

Đối với các số được cho ở đề bài, ta được ngay $$x = 12$$ hoặc $$x = 96$$.

Mặt khác:
- Với $$x = 12$$, nếu điền các số theo chiều kim đồng hồ là $$9, 18, 24, 96, 48, 36$$ thì thỏa mãn.
- Với $$x = 96$$, nếu điền các số theo chiều kim đồng hồ là $$9, 12, 18, 48, 36, 24$$ thì thỏa mãn.

Vậy $$x \in \{12; 96\}$$.

**Nhận xét.** Đây là một bài toán số học hay, thú vị nhưng khá mới lạ. Các bạn sau có lời giải tốt: *Lê Minh Tiến*, 7A3, *Đào Duy Thành Công*, 8A1, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**; *Thái Hữu Đạt*, 7A, THCS Bạch Liêu, Yên Thành; *Lê Kim Ngân*, 7A1, THCS Quỳnh Thiện, Hoàng Mai; *Hoàng Văn Duy*, 8D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

*VÕ QUỐC BÁ CẨN*

**Bài 8(268).** Cho tứ giác lồi $$ABCD$$ với $$AB = CD$$. Điểm $$P$$ nằm trong tứ giác sao cho $$\widehat{PBA} + \widehat{PCD} = 180^\circ$$. Chứng minh rằng

$$PB + PC < AD.$$

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/cont-20-fig5.svg" alt="Hình vẽ lời giải Bài 8(268)">
  <figcaption>Hình vẽ chứng minh bất đẳng thức \(PB + PC < AD\).</figcaption>
</figure>

Từ $$\widehat{PBA} + \widehat{PCD} = 180^\circ$$, $$\widehat{PBC} < \widehat{ABC}$$, $$\widehat{PCD} < \widehat{BCD}$$ và tổng số đo bốn góc tứ giác $$ABCD$$ bằng $$360^\circ$$, suy ra

$$\widehat{BAD} + \widehat{CDA} < 180^\circ.$$

Gọi $$E$$ là giao điểm của $$AB$$ và $$CD$$, khi đó $$E$$ nằm trong nửa mặt phẳng chứa tứ giác với bờ $$AD$$, nghĩa là $$\{E, B, A\}$$ và $$\{E, C, D\}$$ có thứ tự đó trên $$AB, CD$$.

Từ điều kiện đã cho suy ra bốn điểm $$B, P, C, E$$ cùng thuộc một đường tròn. Gọi $$M$$ là giao điểm khác $$E$$ của hai đường tròn $$(PBC)$$ và $$(EAD)$$.

Dễ thấy $$\triangle MAB = \triangle MDC$$ (g.c.g) nên $$MA = MD$$, $$MB = MC$$.

Trên tia đối của tia $$CP$$ lấy điểm $$Q$$ sao cho $$CQ = BP$$.

Khi đó $$\triangle MBP = \triangle MCQ$$ (c.g.c) nên $$MP = MQ$$ và $$\widehat{PMQ} = \widehat{BMC} = \widehat{AMD}$$, kéo theo các tam giác cân $$AMD$$ và $$PMQ$$ đồng dạng nên ta có

$$\frac{AD}{PQ} = \frac{AM}{PM}. \qquad (1)$$

Mặt khác, dễ thấy $$\widehat{APM} > 90^\circ$$ nên

$$AM > PM. \qquad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$AD > PQ = PB + PC$$ và ta có điều phải chứng minh.

**Nhận xét.** Bài toán này khó nên các bạn tham gia đều đưa ra lời giải chưa đầy đủ.

*LƯU CÔNG ĐÔNG*

### ĐƯỢC THƯỞNG KÌ NÀY — Thi giải toán qua thư

*Lê Minh Tiến*, 7A3, *Đào Duy Thành Công*, 8A1, THCS Lê Văn Thịnh, Gia Bình; *Nguyễn Hữu An Bình*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Hà Vy*, 6A1, THCS Quán Hành, Nghi Lộc; *Hoàng Văn Duy*, 8D, THCS Lý Nhật Quang, Đô Lương; *Lê Kim Ngân*, 7A1, THCS Quỳnh Thiện, Hoàng Mai; *Trần Sơn Hà*, 6D, *Đặng Ngọc Minh*, 7C, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Lê Phi Long*, 7A3, THCS Nguyễn Hồng Lễ, Sầm Sơn, **Thanh Hóa**; *Kim Hồng Dương*, 7A6, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**.
