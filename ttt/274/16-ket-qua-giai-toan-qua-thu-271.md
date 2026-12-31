---
layout: ttt_article
title: "Kết quả Giải toán qua thư (Kì 271)"
issue: "274"
month: 12
year: 2025
lang: vi
section: "Giải toán qua thư"
pages: "16-17"
order: 16
permalink: /ttt/274/16-ket-qua-giai-toan-qua-thu-271/
---

### Bài 1(271)

Nếu viết số $$2028$$ dưới dạng tổng của các số chính phương khác $$0$$ thì ta phải cần ít nhất bao nhiêu số hạng?

**Lời giải.** Phân tích số $$2028$$ thành tích các thừa số nguyên tố được $$2028 = 2^2 \cdot 3 \cdot 13^2$$.

Từ dạng phân tích trên ta thấy $$2028$$ không phải là số chính phương.

Hơn nữa $$2028 = 3 \cdot 26^2 = 26^2 + 26^2 + 26^2$$, tức là $$2028$$ viết được thành tổng của ba số chính phương.

Ta chỉ còn xét xem $$2028$$ có thể viết thành tổng của hai số chính phương hay không. Giả sử rằng $$2028$$ viết được thành tổng hai số chính phương, tức $$2028 = a^2 + b^2$$, với $$a, b$$ là các số nguyên dương.

Nếu $$a$$ chia hết cho $$3$$ và do $$2028$$ chia hết cho $$3$$ nên $$b^2$$ cũng chia hết cho $$3$$, do đó $$b$$ cũng chia hết cho $$3$$, suy ra $$a^2 + b^2$$ chia hết cho $$9$$, nhưng $$2028$$ không chia hết cho $$9$$, nên $$2028 = a^2 + b^2$$ không xảy ra.

Nếu cả $$a$$ và $$b$$ đều không chia hết cho $$3$$ thì $$a^2$$ và $$b^2$$ đều chia cho $$3$$ dư $$1$$ nên $$a^2 + b^2$$ chia cho $$3$$ dư $$2$$ trong khi $$2028$$ chia hết cho $$3$$, do đó $$2028 = a^2 + b^2$$ không xảy ra.

Do đó số $$2028$$ không thể viết thành tổng của hai số chính phương khác $$0$$.

Vậy khi viết số $$2028$$ dưới dạng tổng của các số chính phương khác $$0$$ thì phải cần ít nhất là ba số hạng.

**Nhận xét.** Một số bạn chỉ ra được rằng số $$2028$$ không phải là số chính phương và cũng không thể là tổng của hai số chính phương, rồi kết luận là số $$2028$$ viết được thành tổng của ít nhất ba số chính phương. Kết luận này chỉ đúng nếu đưa ra được sự tồn tại của ít nhất một cách viết số $$2028$$ thành tổng của ba số chính phương khác $$0$$. Chẳng hạn như $$2028 = 10^2 + 22^2 + 38^2 = 14^2 + 26^2 + 34^2$$.

*Các bạn sau có lời giải đúng: Nguyễn Gia Vĩnh*, 6A1, THCS Phú Đô, Từ Liêm, **Hà Nội**; *Nguyễn Trí Hiếu*, 7A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Phan La Vy*, 6C, THCS Bạch Liêu, Yên Thành; *Nguyễn Việt Anh, Nguyễn Đình Sơn, Trần Hồ Duy, Nguyễn Cao Lâm, Đặng Văn Hoàng, Nguyễn Phúc Hưng, Đỗ Đức Thiện*, 7A1, THCS Quán Hành, Nghi Lộc; *Trương Đình Quốc Anh, Thái Bùi Hà Anh*, 7E, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Mai Khắc Cường, Nguyễn Duy Bảo Lộc, Nguyễn Trọng Hải Đăng*, 6A, *Nguyễn Hoàng Thái Bảo, Ngô Đức Đăng Khoa*, 6D, THCS Xuân Diệu, Can Lộc, **Hà Tĩnh**.

*NGUYỄN VIỆT HẢI*

### Bài 2(271)

Cho ba số $$a, b, c$$ khác $$0$$ thỏa mãn $$\dfrac{ab}{5a + 9b} = \dfrac{bc}{5b + 9c} = \dfrac{ca}{5c + 9a}$$. Tính giá trị của biểu thức $$M = \dfrac{a^{2025} + b^{2025} + c^{2025}}{a^{2025} - b^{2025} + c^{2025}}$$.

**Lời giải.** Từ giả thiết ta có

$$\frac{5a + 9b}{ab} = \frac{5b + 9c}{bc} = \frac{5c + 9a}{ca}$$

hay

$$\frac{5}{b} + \frac{9}{a} = \frac{5}{c} + \frac{9}{b} = \frac{5}{a} + \frac{9}{c}.$$

Từ $$\dfrac{5}{b} + \dfrac{9}{a} = \dfrac{5}{c} + \dfrac{9}{b}$$ suy ra $$\dfrac{9}{a} = \dfrac{5}{c} + \dfrac{4}{b}$$. (1)

Từ $$\dfrac{5}{b} + \dfrac{9}{a} = \dfrac{5}{a} + \dfrac{9}{c}$$ suy ra $$\dfrac{4}{a} = \dfrac{9}{c} - \dfrac{5}{b}$$. (2)

Từ $$(1)$$ và $$(2)$$ ta có

$$4\left(\frac{5}{c} + \frac{4}{b}\right) = 9\left(\frac{9}{c} - \frac{5}{b}\right)$$

hay $$\dfrac{20}{c} + \dfrac{16}{b} = \dfrac{81}{c} - \dfrac{45}{b}$$ hay $$\dfrac{61}{b} = \dfrac{61}{c}$$, suy ra $$b = c$$. Thay vào $$(1)$$ ta được $$\dfrac{9}{a} = \dfrac{9}{b}$$, suy ra $$a = b$$.

Do đó

$$M = \frac{a^{2025} + b^{2025} + c^{2025}}{a^{2025} - b^{2025} + c^{2025}} = \frac{3a^{2025}}{a^{2025}} = 3.$$

**Nhận xét.** Đây là bài toán số học hay nhưng không khó. *Các bạn sau có lời giải tốt: Quách Kim Bảo*, 7A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Nguyễn Phúc Hưng, Đặng Văn Hoàng, Nguyễn Đình Lộc, Nguyễn Hà Vy*, 7A1, THCS Quán Hành, Nghi Lộc; *Đặng Trọng Vinh*, 6A, *Trương Đình Quốc Anh*, 7E, THCS Lý Nhật Quang, Đô Lương; *Lê Ngọc Hoàng Bảo*, 7A, THCS Tôn Quang Phiệt, Đại Đồng; *Đặng Phương Chi*, 7B, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**.

*NGUYỄN NGỌC HÂN*

### Bài 3(271)

Cho $$x, y, z$$ là các số nguyên thỏa mãn $$xyz = 2023^{2026}$$. Tìm số dư trong phép chia tổng $$S = 2023x^2 + 2024y^2 + 2025z^2$$ cho $$24$$.

**Lời giải.** Dễ thấy $$x, y, z$$ là các ước nguyên của $$2023^{2026}$$ và $$x, y, z$$ là các số nguyên lẻ.

Vì $$x$$ là số nguyên lẻ nên $$x - 1$$ và $$x + 1$$ là hai số nguyên chẵn liên tiếp. Trong hai số nguyên chẵn liên tiếp có đúng một số chia hết cho $$4$$ nên tích của hai số nguyên chẵn liên tiếp thì luôn chia hết cho $$8$$. Theo đó ta có $$(x - 1)(x + 1) \vdots 8$$ hay $$x^2 - 1 \vdots 8$$.

Mặt khác, dễ thấy $$x, y, z$$ đều không chia hết cho $$3$$ mà $$(x - 1)x(x + 1) \vdots 3$$ nên $$(x - 1)(x + 1) \vdots 3$$ hay $$x^2 - 1 \vdots 3$$.

Kết hợp với $$(3, 8) = 1$$ suy ra $$x^2 - 1 \vdots 24$$.

Lập luận tương tự, ta cũng có $$y^2 - 1 \vdots 24$$ và $$z^2 - 1 \vdots 24$$.

Lúc này biến đổi $$S$$, ta được

$$S = 2023(x^2 - 1) + 2024(y^2 - 1) + 2025(z^2 - 1) + 6072.$$

Từ đây ta thấy $$S$$ chia cho $$24$$ dư $$0$$.

**Nhận xét.** *Các bạn sau có lời giải đúng: Nguyễn Duy Nghĩa*, 6C, THCS Lý Tự Trọng, Bình Xuyên; *Nguyễn Ngọc Huyền, Nguyễn Thanh Thái*, 7A3, THCS Vũ Duệ, Lâm Thao, **Phú Thọ**; *Nguyễn Hải Đăng, Nguyễn Quang Vinh*, 7A1, THCS Yên Phong, Yên Phong; *Nguyễn Trí Hiếu*, 7A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Nguyễn Chí Công*, 7A3, THCS Trần Đăng Ninh, Nam Định, **Ninh Bình**; *Nguyễn Việt Anh, Nguyễn Phúc Hưng, Đặng Văn Hoàng, Nguyễn Hà Vy*, 7A1, THCS Quán Hành, Nghi Lộc; *Phan La Vy*, 6C, THCS Bạch Liêu, Yên Thành; *Thái Bùi Hà Anh, Nguyễn Kim Tài An*, 7E, THCS Lý Nhật Quang, Đô Lương; *Lê Ngọc Hoàng Bảo*, 7A, THCS Tôn Quang Phiệt, Đại Đồng; *Hồ Nguyễn Bảo Trang, Nguyễn Đức Hoàng*, 7A, *Lê Quý Sang*, 7B, *Trần Sơn Hà*, 7D, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**; *Trần Thị Ngọc Trâm*, 7A, THCS Bình Thịnh, Đức Thọ, **Hà Tĩnh**.

*HOÀNG LÊ NHẬT TÙNG*

### Bài 4(271)

Cho điểm $$O$$ nằm bên trong tam giác $$ABC$$. Tia $$AO$$ cắt $$BC$$ tại $$M$$, tia $$BO$$ cắt $$CA$$ tại $$N$$, tia $$CO$$ cắt $$AB$$ tại $$P$$. Giả sử $$\dfrac{PA}{2024} = \dfrac{1}{MB}$$ và $$\dfrac{PB}{2025} = \dfrac{1}{MC}$$. Tính tỉ số $$\dfrac{NA}{NC}$$.

**Lời giải.** Kí hiệu $$S$$ là diện tích của tam giác. Kẻ $$BH \perp AC$$ tại $$H$$, $$OK \perp AC$$ tại $$K$$.

<figure class="ttt-figure">
  <img src="/public/ttt/274/figures/16-ket-qua-giai-toan-qua-thu-271-fig1.svg" alt="Hình minh họa Bài 4(271)">
  <figcaption>Hình vẽ minh họa Bài 4(271): kẻ \(BH \perp AC\) và \(OK \perp AC\).</figcaption>
</figure>

Ta có

$$\frac{S_{ABN}}{S_{CBN}} = \frac{\dfrac{1}{2}BH \cdot NA}{\dfrac{1}{2}BH \cdot NC} = \frac{NA}{NC}, \qquad \frac{S_{AON}}{S_{CON}} = \frac{\dfrac{1}{2}OK \cdot NA}{\dfrac{1}{2}OK \cdot NC} = \frac{NA}{NC}.$$

<!-- Tiếp nối từ trang 17 (Kết quả Giải toán qua thư — TTT2 số 271) -->

Suy ra

$$
\frac{NA}{NC} = \frac{S_{ABN}}{S_{CBN}} = \frac{S_{AON}}{S_{CON}} = \frac{S_{ABN} - S_{AON}}{S_{CBN} - S_{CON}} = \frac{S_{AOB}}{S_{BOC}}.
$$

Tương tự ta cũng có

$$
\frac{MC}{MB} = \frac{S_{COA}}{S_{AOB}}, \quad \frac{PB}{PA} = \frac{S_{BOC}}{S_{COA}}.
$$

Do đó

$$
\frac{NA}{NC} \cdot \frac{MC}{MB} \cdot \frac{PB}{PA} = \frac{S_{AOB}}{S_{BOC}} \cdot \frac{S_{COA}}{S_{AOB}} \cdot \frac{S_{BOC}}{S_{COA}} = 1.
$$

Suy ra

$$
\frac{NA}{NC} = 1 : \frac{MC \cdot PB}{MB \cdot PA} = \frac{MB \cdot PA}{MC \cdot PB} = \frac{2024}{2025}.
$$

**Nhận xét.** Các bạn sau có lời giải tốt: *Phạm Khánh Toàn*, 6A3, THCS Giấy Phong Châu, **Phú Thọ**; *Lê Thị Hà An, Trần Hồ Duy, Nguyễn Phúc Hưng, Đinh Trần Bảo Khánh, Nguyễn Đình Lộc*, 7A1, THCS Quán Hành, Nghi Lộc; *Nguyễn Trọng Toàn*, 6C, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**.

*QUANG ANH*

## Bài 5(271)

Xét bảng ô vuông cỡ $$7 \times 7$$. Hỏi phải tô ít nhất bao nhiêu ô vuông đơn vị của bảng sao cho mọi hình vuông cỡ $$2 \times 2$$ đều chứa ít nhất hai ô được tô màu?

**Lời giải.** Chia bảng ô vuông $$7 \times 7$$ thành các hình vuông cỡ $$2 \times 2$$ và các hình chữ L như hình vẽ sau:

<figure class="ttt-figure">
  <img src="/public/ttt/274/figures/cont-20-fig1.svg" alt="Cách chia bảng 7x7 thành 9 hình vuông 2x2 và 3 hình chữ L">
  <figcaption>Cách chia bảng \(7 \times 7\) thành 9 hình vuông \(2 \times 2\) và 3 hình chữ L.</figcaption>
</figure>

Trong mỗi hình vuông cỡ $$2 \times 2$$ cần ít nhất hai ô vuông được tô màu, mỗi hình chữ L cần ít nhất một ô được tô màu vì nếu không thì chọn hình vuông cỡ $$2 \times 2$$ chứa hình chữ L thì hình vuông cỡ $$2 \times 2$$ này chứa tối đa một ô được tô màu. Có 9 hình vuông cỡ $$2 \times 2$$ và 3 hình chữ L nên số màu không nhỏ hơn $$9 \times 2 + 3 \times 1 = 21$$.

Một ví dụ thỏa mãn yêu cầu bài toán là tô toàn bộ cột 2, 4, 6 của bảng.

<figure class="ttt-figure">
  <img src="/public/ttt/274/figures/cont-20-fig2.svg" alt="Ví dụ tô màu toàn bộ cột 2, 4, 6 của bảng 7x7">
  <figcaption>Ví dụ tô màu toàn bộ các cột 2, 4, 6 của bảng \(7 \times 7\).</figcaption>
</figure>

Vậy ta cần tô ít nhất 21 ô.

**Nhận xét.** Các bạn sau có lời giải đúng: *Đặng Ngọc Minh, Hoàng Đức Minh, Nguyễn Ngọc Vân Trang*, 8C, *Phan Khôi Nguyên*, 8D, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**.

*NGUYỄN TIẾN LÂM*

## Bài 6(271)

Cho tam giác $$ABC$$ có $$h_a, h_b, h_c$$ lần lượt là độ dài ba đường cao hạ từ các đỉnh $$A, B, C$$ và $$r_a, r_b, r_c$$ lần lượt là độ dài bán kính đường tròn bàng tiếp của các góc $$A, B, C$$. Chứng minh rằng

$$
\sqrt{\frac{h_a}{r_b}} + \sqrt{\frac{h_b}{r_c}} + \sqrt{\frac{h_c}{r_a}} \le 3.
$$

**Lời giải.** Kí hiệu $$S$$ là diện tích của tam giác $$ABC$$ và $$a, b, c$$ lần lượt là độ dài các cạnh $$BC, CA, AB$$.

Ta có các công thức:

$$
h_a = \frac{2S}{a}, \quad h_b = \frac{2S}{b}, \quad h_c = \frac{2S}{c};
$$

$$
r_a = \frac{2S}{b + c - a}, \quad r_b = \frac{2S}{c + a - b}, \quad r_c = \frac{2S}{a + b - c}.
$$

Đặt $$x = b + c - a$$, $$y = c + a - b$$, $$z = a + b - c$$ thì $$a = \frac{y + z}{2}$$, $$b = \frac{z + x}{2}$$, $$c = \frac{x + y}{2}$$.

Khi đó

$$
\begin{aligned}
\sqrt{\frac{h_a}{r_b}} + \sqrt{\frac{h_b}{r_c}} + \sqrt{\frac{h_c}{r_a}}
&= \sqrt{\frac{c + a - b}{a}} + \sqrt{\frac{a + b - c}{b}} + \sqrt{\frac{b + c - a}{c}} \\
&= \sqrt{\frac{2y}{y + z}} + \sqrt{\frac{2z}{z + x}} + \sqrt{\frac{2x}{x + y}}.
\end{aligned}
$$

Sử dụng bất đẳng thức Bunhiacopxki ta có

$$
\begin{aligned}
\left(\sqrt{\frac{2y}{y + z}} + \sqrt{\frac{2z}{z + x}} + \sqrt{\frac{2x}{x + y}}\right)^2
&\le 4(x + y + z)\left(\frac{y}{(y + x)(y + z)} + \frac{z}{(z + x)(z + y)} + \frac{x}{(x + y)(x + z)}\right) \\
&= \frac{8(x + y + z)(xy + yz + zx)}{(x + y)(y + z)(z + x)} \\
&\le \frac{8(x + y + z)(xy + yz + zx)}{\frac{8}{9}(x + y + z)(xy + yz + zx)} = 9.
\end{aligned}
$$

Suy ra $$\sqrt{\frac{2y}{y + z}} + \sqrt{\frac{2z}{z + x}} + \sqrt{\frac{2x}{x + y}} \le 3$$ hay $$\sqrt{\frac{h_a}{r_b}} + \sqrt{\frac{h_b}{r_c}} + \sqrt{\frac{h_c}{r_a}} \le 3$$ và có điều cần chứng minh.

Dấu đẳng thức xảy ra khi $$a = b = c$$ hay tam giác $$ABC$$ là tam giác đều.

**Nhận xét.** Các bạn sau có lời giải đúng: *Nguyễn Bảo Châu, Tạ Minh Hằng*, 8A6, THCS Yên Lạc, Tam Hồng, **Phú Thọ**; *Nguyễn Khôi Nguyên*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Lê Hoàng Quân*, 8B, *Đặng Ngọc Minh, Hoàng Đức Minh, Thái Hải Nam*, 8C, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**.

*ĐÀO VĂN NAM*

## Bài 7(271)

Cho $$a, b, c$$ là các số thực dương thỏa mãn $$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} = a + b + c$$. Chứng minh rằng

$$
\frac{1}{a^4 + b + c} + \frac{1}{b^4 + c + a} + \frac{1}{c^4 + a + b} \le \frac{3}{a + b + c}.
$$

**Lời giải.** Sử dụng bất đẳng thức Cauchy-Schwarz ta có

$$
(a^4 + b + c)\left(\frac{1}{a^2} + b + c\right) \ge (a + b + c)^2.
$$

Suy ra

$$
\frac{1}{a^4 + b + c} \le \frac{1 + a^2(b + c)}{a^2(a + b + c)^2} = \frac{1}{a^2(a + b + c)^2} + \frac{b + c}{(a + b + c)^2}.
$$

Tương tự ta có

$$
\frac{1}{b^4 + c + a} \le \frac{1}{b^2(a + b + c)^2} + \frac{c + a}{(a + b + c)^2},
$$

$$
\frac{1}{c^4 + a + b} \le \frac{1}{c^2(a + b + c)^2} + \frac{a + b}{(a + b + c)^2}.
$$

Cộng theo vế các bất đẳng thức trên ta được

$$
\begin{aligned}
\frac{1}{a^4 + b + c} + \frac{1}{b^4 + c + a} + \frac{1}{c^4 + a + b}
&\le \frac{1}{(a + b + c)^2}\left(\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2}\right) + \frac{2(a + b + c)}{(a + b + c)^2} \\
&= \frac{a + b + c}{(a + b + c)^2} + \frac{2(a + b + c)}{(a + b + c)^2} = \frac{3}{a + b + c}.
\end{aligned}
$$

Hoàn tất chứng minh.

**Nhận xét.** Các bạn sau có lời giải tốt: *Vũ Bảo Linh*, AE8.1, THCS Nam Từ Liêm; *Ngô Việt Hoàng, Bùi Hải Phong*, 8A5, THCS Trưng Vương, Quang Minh, **Hà Nội**; *Nguyễn Bảo Châu, Tạ Minh Hằng*, 8A6, THCS Yên Lạc, Tam Hồng, **Phú Thọ**; *Lê Nguyễn Ngọc Diệp*, 9A1, THCS Lê Văn Thịnh, Gia Bình; *Nguyễn Khôi Nguyên*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Đặng Ngọc Minh, Hoàng Đức Minh, Thái Hải Nam*, 8C, *Phan Khôi Nguyên*, 8D, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**; *Trần Thị Thanh Ngân*, 8D, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Chính Quân*, 9/2, THCS Đồng Hải, **Quảng Trị**.

*VÕ QUỐC BÁ CẨN*

## Bài 8(271)

Cho tam giác nhọn $$ABC$$ ($$AB < AC$$) có các đường cao $$AN, CG$$ cắt nhau tại $$H$$. Về phía ngoài tam giác $$ABC$$, dựng các tam giác $$BDC, ACE, ABF$$ lần lượt vuông cân tại $$D, C, B$$. Gọi $$S$$ là giao điểm của $$EF$$ với $$BC$$. Chứng minh hai đường thẳng $$HD$$ và $$AS$$ vuông góc với nhau.

**Lời giải.** Gọi $$P, K, L$$ lần lượt là trung điểm của $$FE, AE, AF$$.

<figure class="ttt-figure">
  <img src="/public/ttt/274/figures/cont-20-fig3.svg" alt="Hình vẽ lời giải Bài 8(271)">
  <figcaption>Hình vẽ minh họa lời giải Bài 8(271).</figcaption>
</figure>

Tam giác $$ABF$$ vuông cân tại $$B$$ có $$BL$$ là trung tuyến nên $$BL = \frac{1}{2}AF$$.

$$PK$$ là đường trung bình của tam giác $$AEF$$ nên $$PK = \frac{1}{2}AF$$.

Suy ra $$BL = PK$$.

Chứng minh tương tự ta cũng có $$PL = CK$$.

Lại do tứ giác $$AKPL$$ là hình bình hành nên $$\widehat{ALP} = \widehat{AKP}$$, kéo theo $$\widehat{BLP} = \widehat{PKC}$$.

Từ đó ta có $$\Delta BLP = \Delta PKC$$ (c.g.c), suy ra $$BP = PC$$ và

$$
\widehat{BPC} = 360^\circ - \widehat{KPL} - \widehat{BPL} - \widehat{KPC} = 180^\circ + \widehat{AKP} - \widehat{BPL} - \widehat{KPC} = \widehat{AKP} + \widehat{PKC} = 90^\circ.
$$

Vậy tam giác $$BPC$$ vuông cân tại $$P$$, kéo theo tứ giác $$PBDC$$ là hình vuông.

Từ đó ta có $$\Delta FBP = \Delta ABD$$ (c.g.c), suy ra $$\widehat{BFP} = \widehat{BAD}$$, dẫn đến $$AD \perp EF$$ tại $$J$$.

Từ đó tứ giác $$BGJD$$ nội tiếp, hơn nữa tứ giác $$BGHN$$ cũng nội tiếp nên ta có $$AJ \cdot AD = AG \cdot AB = AH \cdot AN$$, suy ra tứ giác $$HNDJ$$ nội tiếp, suy ra $$\widehat{ADH} = \widehat{ANJ}$$.

Mặt khác, tứ giác $$AJNS$$ nội tiếp nên $$\widehat{ANJ} = \widehat{ASJ}$$.

Do đó $$\widehat{ADH} = \widehat{ASJ}$$, kết hợp với $$AD \perp EF$$ ta được $$HD \perp AS$$.

**Nhận xét.** Bài toán này khó nên các bạn tham gia đều đưa ra lời giải chưa đầy đủ.

*LƯU CÔNG ĐÔNG*
