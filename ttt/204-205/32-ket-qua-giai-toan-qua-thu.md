---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 202)"
slug: "32-ket-qua-giai-toan-qua-thu"
issue: "204-205"
order: 320
pages: "32"
magazine_pages: "32"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung"
month: 2
year: 2020
lang: vi
permalink: /ttt/204-205/32-ket-qua-giai-toan-qua-thu/
---

**Bài 1(202).** Cho $$A = 5n^2 + 10n + 601$$, với $$n$$ là số tự nhiên. Tìm giá trị nhỏ nhất của tổng các chữ số của $$A$$.

**Lời giải.** Vì $$n$$ là số tự nhiên nên $$A$$ chia 5 dư 1.

Do đó $$A \ne 10^k$$ (với $$k \in \mathbb{N}^*$$) và $$A > 1$$ nên tổng các chữ số của $$A$$ lớn hơn 1.

Với $$n = 8$$ thì $$A = 5 \cdot 8^2 + 10 \cdot 8 + 601 = 1001$$.

Vậy giá trị nhỏ nhất của tổng các chữ số của số $$A$$ là 2.

**Nhận xét.** Các bạn sau có lời giải tốt: *Lê Văn Quang Hiếu*, 7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Đỗ Ngọc Tiến*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Dương Trung Quốc*, 6D, THCS Lập Thạch, Lập Thạch; *Nguyễn Huy Hoàng Sơn*, 6A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Lê Phú Quang*, 7D; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Nguyễn Hoàng Nhật Nam*, 6A12, THCS Vinschool Times City, Q. Hai Bà Trưng; *Nguyễn Trần Kiên*; *Hoàng Anh Khôi*, 7C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**.

<p class="ttt-author">PHÙNG KIM DUNG</p>

**Bài 2(202).** Tìm các số nguyên $$x, y, z$$ thỏa mãn $$x^{2013} + y^{2016} + z^{2019} = 2018^{2021}$$.

**Lời giải.** *(Theo lời giải của bạn Trần Minh Hoàng, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**).*

Ta có $$2018 \equiv 2 \pmod{9} \Rightarrow 2018^{2021} \equiv 2^{2021} \pmod{9}$$.

Mặt khác

$$2^{2021} = 2^{2016} \cdot 2^5 = (2^9)^{224} \cdot 2^5 = 512^{224} \cdot 2^5 \Rightarrow 2^{2021} \equiv (-1)^{224} \cdot 2^5 \equiv 1 \cdot 32 \equiv 5 \pmod{9}.$$

Suy ra $$2018^{2021} \equiv 5 \pmod{9}$$. (1)

Với $$a$$ là số nguyên thì $$a$$ chỉ có thể có dạng $$9k; \, 9k \pm 1; \, 9k \pm 2; \, 9k \pm 3; \, 9k \pm 4$$, với $$k$$ là số nguyên.

Do đó $$a^3 \equiv m^3 \pmod{9}$$, với $$m \in \{0; \pm 1; \pm 2; \pm 3; \pm 4\}$$.

Suy ra $$a^3$$ chia cho 9 chỉ có thể dư 0; 1; 8.

Từ đó suy ra với các số nguyên $$x, y, z$$ thì $$x^{2013} + y^{2016} + z^{2019} = (x^{671})^3 + (y^{672})^3 + (z^{673})^3$$ chia cho 9 chỉ có thể dư 0; 1; 2; 3; 6; 7; 8. (2)

Từ (1) và (2) suy ra không tồn tại các số nguyên $$x, y, z$$ thỏa mãn $$x^{2013} + y^{2016} + z^{2019} = 2018^{2021}$$.

**Nhận xét.** Đây là bài toán số học khá hay, một số bạn biến đổi không chính xác nên không đúng số dư khi chia $$2018^{2021}$$ cho $$9$$, ngoài bạn *Hoàng*, các bạn sau có lời giải tốt: *Lê Văn Quang Hiếu*, 7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Huy Hoàng Sơn*, 6A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Trần Kiên*, *Nguyễn Quang Minh*, *Hoàng Anh Khôi*, 7C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**.

<p class="ttt-author">NGUYỄN NGỌC HÂN</p>

**Bài 3(202).** Viết ngẫu nhiên chín số $$2, 5, 8, 11, 14, 17, 20, 23, 26$$ vào chín ô vuông trong hình bên, mỗi ô chứa một số. Gọi $$x$$ là tổng các số trong $$3$$ hàng, $$y$$ là tổng các số trong $$3$$ cột, $$z$$ là tổng các số trong $$2$$ đường chéo. Đặt $$S = x + y + z$$. Tìm giá trị lớn nhất của $$S$$.

<figure class="ttt-figure"><img src="/public/ttt/204-205/figures/cont-35-fig1.svg" alt="Bảng vuông 3 nhân 3 trống"><figcaption>Bảng vuông \(3 \times 3\) của Bài 3(202).</figcaption></figure>

**Lời giải.** Ta thấy tổng các số trong $$3$$ hàng bằng tổng các số trong $$3$$ cột và chính là tổng $$9$$ số đã cho.

Suy ra $$x = y = 2 + 5 + 8 + 11 + 14 + 17 + 20 + 23 + 26 = 126$$.

Do đó $$S = x + y + z = 252 + z$$.

Vậy để $$S$$ lớn nhất thì $$z$$ phải lớn nhất.

Khi tính tổng các số ở hai đường chéo thì số ở ô chính giữa được tính $$2$$ lần nên để $$z$$ lớn nhất thì số ở ô chính giữa phải là số lớn nhất trong $$9$$ số đã cho nên số đó là $$26$$.

Các số còn lại nằm trên hai đường chéo phải là $$14, 17, 20, 23$$.

Do đó $$z_{\max} = 14 + 17 + 20 + 23 + 26 + 26 = 126$$.

Vậy $$S_{\max} = 252 + 126 = 378$$.

Hình dưới đây minh họa một cách điền $$9$$ số vào $$9$$ ô vuông để $$S_{\max} = 378$$.

<figure class="ttt-figure"><img src="/public/ttt/204-205/figures/cont-35-fig2.svg" alt="Bảng vuông 3 nhân 3 điền các số 14, 11, 23; 2, 26, 5; 20, 8, 17"><figcaption>Một cách điền 9 số để \(S_{\max} = 378\).</figcaption></figure>

**Nhận xét.** Đa số các bạn tham gia giải đúng bài này. Một số bạn khi tính $$z$$ chỉ tính số ở ô chính giữa một lần nên dẫn đến kết quả sai. Các bạn sau có lời giải đúng: *Đào Quang Minh*, 6A; *Dương Trung Quốc*, 6D, THCS Lập Thạch, Lập Thạch; *Bạch Thái Sơn*, 7A1, THCS Vĩnh Yên, TP. Vĩnh Yên, **Vĩnh Phúc**; *Đỗ Ngọc Tiến*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Đoàn Nguyên Vũ*, 6B, THCS Nguyễn Hiền, Nam Trực, **Nam Định**; *Lê Văn Quang Hiếu*, *Nguyễn Cảnh Nam Khánh*, 7D; *Lê Khắc Hưng*, 7A, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Ngọc Việt*, 7B, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Đoàn Minh Đức*, 7A, THCS Hoàng Xuân Hãn, H. Đức Thọ, **Hà Tĩnh**; *Nguyễn Trần Kiên*; *Nguyễn Quang Minh*; *Hoàng Anh Khôi*, 7C1; *Phạm Đăng Việt Bách*, 6C4, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**.

<p class="ttt-author">CAO VĂN DŨNG</p>

**Bài 4(202).** Cho tam giác đều $$ABC$$ có số đo độ dài cạnh là một số tự nhiên. Gọi $$D$$ là điểm tùy ý trên cạnh $$BC$$ ($$D$$ không trùng với $$B$$ và $$C$$). Trên tia đối của tia $$DA$$ lấy điểm $$M$$ sao cho $$\widehat{AMB} = 60^\circ$$. Chứng minh rằng $$MA^2 + MB^2 + MC^2$$ không là số chính phương.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/204-205/figures/cont-35-fig3.svg" alt="Tam giác đều ABC, điểm D trên BC, điểm M trên tia đối DA, điểm N và H trên AM"><figcaption>Hình minh họa Bài 4(202).</figcaption></figure>

Đặt cạnh của tam giác đều là $$a$$ ($$a \in \mathbb{N}^*$$).

Trên cạnh $$AM$$ lấy điểm $$N$$ sao cho $$MN = MB$$ khi đó tam giác $$MNB$$ đều, suy ra $$MB = NB$$.

Kết hợp với $$CB = AB$$, $$\widehat{CBM} = \widehat{ABN} \ (= 60^\circ - \widehat{NBC})$$ nên ta có $$\triangle CBM = \triangle ABN$$ (c.g.c).

Từ đó $$AN = CM$$. Suy ra $$AM = AN + NM = MB + MC$$.

Kẻ $$BH \perp MN$$ ($$H \in MN$$). Vì tam giác $$MNB$$ đều nên ta có

$$
HM = HN = \dfrac{1}{2}MN = \dfrac{1}{2}MB.
$$

Đặt $$MB = x$$ thì $$HM = \dfrac{x}{2}$$, $$MC = y$$ thì $$MA = x + y$$ và $$AH = \dfrac{x}{2} + y$$.

Áp dụng định lí Pythagoras cho tam giác $$HMB$$ và $$HAB$$ vuông tại $$H$$ ta có:

$$
\begin{aligned}
BH^2 &= MB^2 - MH^2 = x^2 - \dfrac{x^2}{4} = \dfrac{3x^2}{4}; \\
AB^2 &= AH^2 + BH^2 = \left(\dfrac{x}{2} + y\right)^2 + \dfrac{3x^2}{4} \Leftrightarrow x^2 + xy + y^2 = a^2.
\end{aligned}
$$

Từ đó suy ra

$$
MA^2 + MB^2 + MC^2 = (x + y)^2 + x^2 + y^2 = 2(x^2 + xy + y^2) = 2a^2.
$$

Do $$a \in \mathbb{N}^*$$ nên $$MA^2 + MB^2 + MC^2$$ không là số chính phương.

**Nhận xét.** Điểm mấu chốt của bài toán là chỉ ra $$MA = MB + MC$$. Các bạn sau có lời giải đúng: *Trần Thị Thanh Thảo*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.

<p class="ttt-author">HỒ QUANG VINH</p>

**Bài 5(202).** Giải phương trình

$$
\dfrac{1}{\sqrt{x}} + \dfrac{1}{\sqrt{1 - x}} + \sqrt{1 - 2x} = 2\sqrt{2}.
$$

**Lời giải.** ĐKXĐ: $$0 < x \le \dfrac{1}{2}$$.

Áp dụng bất đẳng thức AM-GM cho hai số dương $$x$$ và $$1 - x$$ ta có

$$
1 = x + (1 - x) \ge 2\sqrt{x(1 - x)} \Rightarrow \dfrac{1}{\sqrt{x(1 - x)}} \ge 2.
$$

Đẳng thức xảy ra khi và chỉ khi $$x = \dfrac{1}{2}$$.

Áp dụng bất đẳng thức AM-GM cho hai số dương $$\dfrac{1}{\sqrt{x}}$$ và $$\dfrac{1}{\sqrt{1 - x}}$$ ta có

$$
\dfrac{1}{\sqrt{x}} + \dfrac{1}{\sqrt{1 - x}} \ge 2\sqrt{\dfrac{1}{\sqrt{x(1 - x)}}} \ge 2\sqrt{2}.
$$

Đẳng thức xảy ra khi và chỉ khi $$x = \dfrac{1}{2}$$.

Suy ra $$\dfrac{1}{\sqrt{x}} + \dfrac{1}{\sqrt{1 - x}} + \sqrt{1 - 2x} \ge 2\sqrt{2}$$.

Do đó $$\dfrac{1}{\sqrt{x}} + \dfrac{1}{\sqrt{1 - x}} + \sqrt{1 - 2x} = 2\sqrt{2} \Leftrightarrow x = \dfrac{1}{2}$$.

Vậy tập nghiệm của phương trình là $$S = \left\{\dfrac{1}{2}\right\}$$.

**Nhận xét.** Đây là bài toán khá quen thuộc, hầu hết các bạn học sinh đều có lời giải đúng và theo hướng đánh giá. Có nhiều bạn quên không đủ thông tin trường hoặc huyện tỉnh, TP nên không được khen kì này. Các bạn sau có lời giải đúng, trình bày tốt: *Phạm Duy Nguyên Lâm*, 8A1, THCS Thanh Xuân, Q. Thanh Xuân; *Nguyễn Thái Hoàng*, 9A5, THCS Cầu Giấy; *Nguyễn Trần Kiên*, 7C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**; *Nguyễn Ngọc Diệu*, 9A, THCS Nguyễn Hiền, Nam Trực, **Nam Định**; *Nguyễn Đức An*, 9A, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**; *Nguyễn Quốc Bảo Long*, 9C, THCS Đặng Thai Mai, TP. Vinh; *Phạm Ngọc Trinh*, 9B, THCS Hồ Xuân Hương, Quỳnh Lưu, **Nghệ An**; *Kim Anh Hùng*, 8A1, THCS Vĩnh Yên, TP. Vĩnh Yên; *Tạ Kim Nam Tuấn*, 7A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Vũ Đình Hoàng*, *Nguyễn Mạnh Hùng*, 9A3, THCS Giấy Phong Châu, Phù Ninh; *Phùng Đăng Dương*, 8C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**.

<p class="ttt-author">TRỊNH HOÀI DƯƠNG</p>

**Bài 6(202).** Cho các số thực $$x, y, z, t$$ thỏa mãn $$0 < x, y, z, t \le 1$$. Tìm giá trị nhỏ nhất của biểu thức

$$
Q = \dfrac{xyzt + 3}{x + y + z + t}.
$$

**Lời giải.** Từ giả thiết, ta có

$$
\begin{aligned}
(1 - x)(1 - y) &\ge 0 \Leftrightarrow xy + 1 \ge x + y. \\
(1 - xy)(1 - z) &\ge 0 \Leftrightarrow xyz + 1 \ge xy + z. \\
(1 - xyz)(1 - t) &\ge 0 \Leftrightarrow xyzt + 1 \ge xyz + t.
\end{aligned}
$$

Cộng vế với vế các bất đẳng thức trên ta được $$xyzt + 3 \ge x + y + z + t$$ hay

$$
Q = \dfrac{xyzt + 3}{x + y + z + t} \ge 1.
$$

Đẳng thức xảy ra khi và chỉ khi $$x = y = z = t = 1$$. Vậy giá trị nhỏ nhất của $$Q$$ là $$1$$.

**Nhận xét.** Bằng cách giải tương tự, ta có thể giải được bài toán tổng quát: Nếu $$x_1, x_2, \ldots, x_n$$ là các số thực dương không lớn hơn $$1$$ thì $$n - 1 + x_1x_2\ldots x_n \ge x_1 + x_2 + \ldots + x_n$$.

Các bạn sau đây có lời giải tốt: *Nguyễn Tuấn Đạt*, 9B, THCS Nguyễn Quang Bích, Tam Nông; *Phùng Đăng Dương*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**.

<p class="ttt-author">VÕ QUỐC BÁ CẨN</p>

**Bài 7(202).** Giải hệ phương trình

$$
\begin{cases}
x^2 + y^2 + z^2 = 8 \\
\lvert x^3 - y^3 \rvert + \lvert y^3 - z^3 \rvert + \lvert z^3 - x^3 \rvert = 32\sqrt{2}.
\end{cases}
$$

**Lời giải.** Do vai trò của $$x, y, z$$ như nhau, không mất tính tổng quát ta giả sử $$x \ge y \ge z$$. Khi đó $$x^3 \ge y^3 \ge z^3$$. Từ đó ta có

$$
\begin{aligned}
32\sqrt{2} &= \lvert x^3 - y^3 \rvert + \lvert y^3 - z^3 \rvert + \lvert z^3 - x^3 \rvert \\
&= (x^3 - y^3) + (y^3 - z^3) + (x^3 - z^3) = 2(x^3 - z^3) \\
&\Leftrightarrow x^3 - z^3 = 16\sqrt{2} = (2\sqrt{2})^3 = (\sqrt{x^2 + y^2 + z^2})^3 \ge (\sqrt{x^2 + z^2})^3 \\
&\Leftrightarrow (x^3 - z^3)^2 \ge (x^2 + z^2)^3 \\
&\Leftrightarrow 0 \ge (x^2 + z^2)^3 - (x^3 - z^3)^2 \\
&= x^6 + 3x^4z^2 + 3x^2z^4 + z^6 - x^6 + 2x^3z^3 - z^6 \\
&= x^2z^2\left[2x^2 + 2z^2 + (x + z)^2\right] \\
&\Rightarrow xz = 0 \Rightarrow y = 0.
\end{aligned}
$$

- Với $$x = 0, y = 0$$ thì $$z = -2\sqrt{2}$$.
- Với $$z = 0, y = 0$$ thì $$x = 2\sqrt{2}$$.

Vậy hệ phương trình đã cho có $$6$$ nghiệm là $$(2\sqrt{2}, 0, 0)$$ và các hoán vị; $$(-2\sqrt{2}, 0, 0)$$ và các hoán vị.

**Nhận xét.** Đây là bài toán giá trị tuyệt đối dạng cơ bản. Các bạn sau có lời giải tốt: *Ngô Thị An Bình*, 8E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Phạm Duy Nguyên Lâm*, 8A1, THCS Thanh Xuân, Q. Thanh Xuân; *Lê Duy Anh*, 9C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**.

<p class="ttt-author">NGUYỄN MINH ĐỨC</p>

**Bài 8(202).** Cho tam giác nhọn $$ABC$$ ($$AB < AC$$) nội tiếp đường tròn $$(O)$$. Các đường cao $$BD, CE$$ của $$\triangle ABC$$ cắt nhau tại $$H$$. Gọi $$M$$ là trung điểm của $$BC$$, $$N$$ là giao điểm của $$AH$$ và $$DE$$, $$K$$ là giao điểm của $$AO$$ và $$BC$$. Chứng minh rằng $$HM \parallel NK$$.

**Lời giải.** Dựng đường kính $$AF$$ của đường tròn $$(O)$$. Ta dễ thấy $$BH$$ và $$CF$$ cùng vuông góc với $$AC$$ nên $$BH \parallel CF$$.

Tương tự thì $$CH \parallel BF$$, do đó tứ giác $$HBFC$$ là một hình bình hành. Vậy $$M$$ là trung điểm chung của $$BC$$ và $$HF$$.

<figure class="ttt-figure"><img src="/public/ttt/204-205/figures/cont-35-fig4.svg" alt="Tam giác nhọn ABC nội tiếp (O), đường kính AF, trực tâm H, trung điểm M của BC, N là giao điểm AH và DE, K là giao điểm AO và BC"><figcaption>Hình minh họa Bài 8(202).</figcaption></figure>

Ta có $$\widehat{AFC} = \widehat{ABC}$$ (cùng chắn cung $$AC$$), $$\widehat{ABC} = \widehat{AHE}$$ (cùng phụ với góc $$BAH$$) nên $$\widehat{AFC} = \widehat{AHE}$$ mà $$\widehat{AEH} = \widehat{ACF} = 90^\circ$$.

Do đó $$\triangle AEH \sim \triangle ACF$$ (g.g) $$\Rightarrow \dfrac{AE}{AH} = \dfrac{AC}{AF}$$. $$(1)$$

Lại có tứ giác $$BCDE$$ nội tiếp nên $$\widehat{AEN} = \widehat{ACK}$$ dẫn đến $$\triangle AEN \sim \triangle ACK$$ (g.g).

Do đó $$\dfrac{AN}{AE} = \dfrac{AK}{AC}$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$, suy ra $$\dfrac{AN}{AH} = \dfrac{AK}{AF}$$.

Theo định lí Thales đảo thì $$NK \parallel HF$$, mà $$M$$ là trung điểm của $$HF$$ nên $$HM \parallel NK$$. Đó là điều phải chứng minh.

**Nhận xét.** Các bạn sau có lời giải tốt: *Nguyễn Duy Khôi*, 8G, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Lại Trường Giang*, 9A, THCS Nguyễn Quang Bích, Tam Nông, **Phú Thọ**; *Lê Thành Trung*, 9D, THCS Điện Biên, TP. Thanh Hóa, **Thanh Hóa**; *Phạm Duy Nguyên Lâm*, 8A1, THCS Thanh Xuân, Q. Thanh Xuân; *Lê Duy Anh*, *Nguyễn Lương Uy*, 9C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**.

<p class="ttt-author">TRẦN QUANG HÙNG</p>
