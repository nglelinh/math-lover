---
layout: ttt_article
title: "Kết quả Giải toán qua thư (Kì 277)"
issue: "280"
month: 5
year: 2026
lang: vi
section: "Giải toán qua thư"
pages: "16-17"
order: 16
permalink: /ttt/280/16-ket-qua-giai-toan-qua-thu-277/
---

### Bài 1(277)

Tìm tất cả các chữ số $$a, b, c, d$$ sao cho $$\overline{ab}, \overline{cd}, \overline{abcd}$$ là các số chính phương.

**Lời giải.** Giả sử $$\overline{ab}, \overline{cd}, \overline{abcd}$$ là các số chính phương, lúc đó $$\overline{ab} = m^2, \overline{cd} = n^2, \overline{abcd} = v^2$$ với $$m, n, v$$ là các số nguyên dương. Khi viết $$\overline{ab}, \overline{cd}$$ ta hiểu rằng các số đó đều có hai chữ số với $$a > 0, c > 0$$.

Do $$10 \le \overline{ab}, \overline{cd} \le 99$$ nên $$4 \le m, n \le 9$$.

Từ $$v^2 = \overline{abcd} = 100\overline{ab} + \overline{cd} = 100m^2 + n^2$$ hay $$(v - 10m)(v + 10m) = n^2$$.

Do $$n^2 > 0$$ và $$v + 10m > 0$$ nên $$v - 10m > 0$$, suy ra số nguyên $$v - 10m \ge 1$$ hay $$v \ge 10m + 1$$.

Từ đó $$v + 10m \ge 20m + 1 \ge 81$$, suy ra $$n^2 = (v - 10m)(v + 10m) \ge 81$$, kéo theo $$n \ge 9$$.

Vậy $$n = 9$$ và ta có $$v - 10m = 1, v + 10m = 81$$.

Từ đây ta tìm được $$v = 41$$, suy ra $$\overline{abcd} = v^2 = 1681$$ nên $$\overline{ab} = 16, \overline{cd} = 81$$ thỏa mãn đề bài.

Vậy $$a = 1, b = 6, c = 8, d = 1$$ thỏa mãn đề bài.

**Nhận xét.** *Các bạn sau có lời giải đúng: Phạm Quốc Vinh*, 6C2B, THCS Archimedes Academy, Cầu Giấy; *Nguyễn Gia Vĩnh*, 6A1, THCS Phú Đô, Từ Liêm; *Lã Phúc Nguyên*, 6A5, THCS Nguyễn Trực, Thanh Oai, **Hà Nội**; *Nguyễn Hoàng Tùng*, 6A6, THCS Yên Lạc, Tam Hồng, **Phú Thọ**; *Trương Thị Yến*, 7A2, THCS Yên Phong, Yên Phong; *Đoàn Bảo Yến*, 6A4, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**; *Nguyễn Quang Anh*, 6A, *Dương Ngô Minh Đức*, 7B, *Trần Sơn Hà*, 7D, THCS Đặng Thai Mai, Trường Vinh; *Phan La Vy*, 6C, THCS Bạch Liêu, Yên Thành; *Lê Thị Hà An, Nguyễn Việt Anh*, 7A1, THCS Quán Hành, Nghi Lộc; *Trương Đình Quốc Anh*, 7E, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Quang Khôi*, 7D, THCS Xuân Diệu, Can Lộc; *Trần Thị Ngọc Trâm*, 7A, THCS Bình Thịnh, Đức Thịnh, **Hà Tĩnh**.

*NGUYỄN VIỆT HẢI*

### Bài 2(277)

Tìm tất cả các cặp số tự nhiên $$(m, n)$$ thỏa mãn:

$$(7^m + 1)(7^m + 2)(7^m + 3)(7^m + 4) = 2025^n + 7919.$$

**Lời giải.** Dễ thấy tích $$7^m(7^m + 1)(7^m + 2)(7^m + 3)(7^m + 4)$$ là tích của năm số tự nhiên liên tiếp. Do đó tích này luôn chia hết cho $$5$$.

Với số tự nhiên $$m$$ tùy ý thì $$(7^m, 5) = 1$$ nên $$(7^m + 1)(7^m + 2)(7^m + 3)(7^m + 4) \vdots 5$$, kéo theo $$2025^n + 7919 \vdots 5$$ và ta được $$n = 0$$. Khi đó

$$(7^m + 1)(7^m + 2)(7^m + 3)(7^m + 4) = 7920.$$

Mặt khác $$7920 = 8 \cdot 9 \cdot 10 \cdot 11$$ nên ta được $$m = 1$$.

Vậy có duy nhất cặp số tự nhiên $$(m, n)$$ thỏa mãn là $$(1, 0)$$.

**Nhận xét.** Đây là bài toán số học hay nhưng không khó. *Các bạn sau có lời giải tốt: Phạm Quốc Vinh*, 6C2B, THCS Archimedes Academy, Cầu Giấy; *Nguyễn Gia Vĩnh*, 6A1, THCS Phú Đô, Từ Liêm; *Lã Phúc Nguyên*, 6A5, THCS Nguyễn Trực, Thanh Oai, **Hà Nội**; *Nguyễn Hoàng Tùng*, 6A6, THCS Yên Lạc, Tam Hồng, **Phú Thọ**; *Trương Thị Yến*, 7A2, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Trần Gia Phong*, 7A1, THCS Nguyễn Hiền, Nam Ninh, **Ninh Bình**; *Dương Ngô Minh Đức*, 7B, *Trần Sơn Hà*, 7D, THCS Đặng Thai Mai, Trường Vinh; *Phan La Vy*, 6C, THCS Bạch Liêu, Yên Thành; *Lê Thị Hà An, Nguyễn Việt Anh, Nguyễn Đình Lộc, Nguyễn Quốc Anh Thái*, 7A1, THCS Quán Hành, Nghi Lộc; *Trương Đình Quốc Anh*, 7E, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Anh Thư*, 7D, THCS Xuân Diệu, Can Lộc; *Trần Thị Ngọc Trâm*, 7A, THCS Bình Thịnh, Đức Thịnh, **Hà Tĩnh**; *Đào Thanh Thịnh*, 7/1, THCS Kim Đồng, Hội An, **Đà Nẵng**; *Phạm Anh Thư*, 6/2, THCS Bạc Liêu, **Cà Mau**.

*NGUYỄN NGỌC HÂN*

### Bài 3(277)

Với $$x, y, z, n$$ là các số nguyên dương thỏa mãn:

$$(x + 2y + 6z)(3x + 4y + 2z)(2x + 5y + 2z) = 3^n.$$

Chứng minh rằng $$n$$ chia hết cho $$3$$.

**Lời giải.** Ta có bổ đề sau: Nếu $$u, v$$ là các lũy thừa của $$3$$ thỏa mãn đồng thời hai điều kiện $$u < 3v$$ và $$v < 3u$$ thì $$u = v$$.

Thật vậy ta viết $$u = 3^s, v = 3^t$$ và không mất tính tổng quát, giả sử $$s \ge t$$.

Vì $$u < 3v$$ nên $$3^s < 3^{t + 1}$$ tức $$s < t + 1$$. Như vậy $$t \le s < t + 1$$ nên $$t = s$$, kéo theo $$u = v$$.

Trở lại bài toán, ta thấy $$x + 2y + 6z = 3^a$$, $$3x + 4y + 2z = 3^b$$, $$2x + 5y + 2z = 3^c$$ với $$a, b, c$$ là các số nguyên dương.

Ta thấy

$$\begin{aligned}
x + 2y + 6z &< 3(3x + 4y + 2z), \\
3x + 4y + 2z &< 3(x + 2y + 6z), \\
3x + 4y + 2z &< 3(2x + 5y + 2z), \\
2x + 5y + 2z &< 3(3x + 4y + 2z), \\
2x + 5y + 2z &< 3(x + 2y + 6z), \\
x + 2y + 6z &< 3(2x + 5y + 2z).
\end{aligned}$$

Theo bổ đề ta có

$$x + 2y + 6z = 3x + 4y + 2z = 2x + 5y + 2z.$$

Do đó $$(x + 2y + 6z)(3x + 4y + 2z)(2x + 5y + 2z)$$ là lập phương của một số nguyên dương nên $$n$$ chia hết cho $$3$$.

**Nhận xét.** *Các bạn sau có lời giải đúng: Nguyễn Hoàng Tùng*, 6A6, THCS Yên Lạc, Tam Hồng, **Phú Thọ**; *Trần Sơn Hà*, 7D, THCS Đặng Thai Mai, Trường Vinh; *Phan La Vy*, 6C, THCS Bạch Liêu, Yên Thành; *Lê Thị Hà An*, 7A1, THCS Quán Hành, Nghi Lộc; *Nguyễn Tất Trí Dũng*, 6A, *Trương Đình Quốc Anh*, 7E, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

*NGUYỄN PHÚC BÌNH*

### Bài 4(277)

Cho tam giác $$ABC$$ nhọn có hai đường cao $$BI$$ và $$CK$$. Gọi $$M$$ là trung điểm của cạnh $$BC$$. Kẻ đường thẳng đi qua $$A$$ và vuông góc với $$AM$$, đường thẳng này lần lượt cắt các tia $$BI, CK$$ ở $$D$$ và $$E$$. Chứng minh rằng $$AD = AE$$.

**Lời giải.** Lấy điểm $$F$$ sao cho $$A$$ là trung điểm của $$BF$$, kết hợp $$M$$ là trung điểm của $$BC$$ ta có $$AM \parallel CF$$ (kết quả quen thuộc).

Mà $$ED \perp AM$$ nên $$ED \perp CF$$, kết hợp với $$FK \perp CE$$ tại $$K$$, suy ra $$A$$ là trực tâm của tam giác $$CEF$$ nên $$CA \perp EF$$.

<figure class="ttt-figure">
  <img src="/public/ttt/280/figures/16-ket-qua-giai-toan-qua-thu-277-fig1.svg" alt="Hình minh họa Bài 4(277)">
  <figcaption>Hình vẽ minh họa Bài 4(277): lấy \(F\) đối xứng với \(B\) qua \(A\) để chứng minh \(AD = AE\).</figcaption>
</figure>

Từ $$CA \perp EF$$, $$CA \perp BD$$, suy ra $$EF \parallel BD$$ nên $$\widehat{ABD} = \widehat{AFE}$$ (hai góc so le trong), kéo theo $$\triangle ABD = \triangle AFE$$ (g.c.g) nên ta có $$AD = AE$$.

**Nhận xét.** *Các bạn sau có lời giải tốt: Đoàn Bảo Yến*, 6A4, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**; *Trần Sơn Hà*, 7D, THCS Đặng Thai Mai, Trường Vinh; *Lê Thị Hà An*, 7A1, THCS Quán Hành, Nghi Lộc, **Nghệ An**; *Đào Thanh Thịnh*, 7/1, THCS Kim Đồng, Hội An, **Đà Nẵng**.

*QUANG ANH*

<!-- Tiếp nối từ trang 17 (Kết quả Giải toán qua thư — TTT2 số 277) -->

## Bài 5(277)

Có 19 hình chữ L (hình vuông cỡ $$2 \times 2$$ bỏ đi một ô vuông đơn vị) và vô số hình vuông cỡ $$2 \times 2$$.

<figure class="ttt-figure">
  <img src="/public/ttt/280/figures/cont-20-fig1.svg" alt="Hình chữ L và hình vuông 2x2">
  <figcaption>Hình chữ L và hình vuông cỡ \(2 \times 2\).</figcaption>
</figure>

Tìm tất cả các số nguyên dương $$n \ge 2$$ sao cho hình vuông cỡ $$n \times n$$ có thể được phủ kín bằng các hình đã cho (không nhất thiết phải sử dụng tất cả các hình).

**Lời giải.** Hiển nhiên mọi $$n$$ chẵn đều thỏa mãn vì có thể dùng các hình vuông cỡ $$2 \times 2$$ để phủ kín.

Giờ ta xét $$n$$ lẻ. Ta sẽ chứng minh $$n \le 9$$.

Giả sử hình vuông được phủ bởi $$x$$ hình chữ L và $$y$$ hình vuông cỡ $$2 \times 2$$ thì $$3x + 4y = n^2$$.

Tô đen các ô vuông đơn vị nằm ở hàng lẻ và cột lẻ, khi đó mỗi hình chữ L phủ nhiều nhất một ô đen còn mỗi hình vuông cỡ $$2 \times 2$$ chứa đúng một ô đen.

Do có tất cả $$\left(\frac{n + 1}{2}\right)^2$$ ô vuông đơn vị được tô màu nên $$x + y \ge \left(\frac{n + 1}{2}\right)^2$$, suy ra

$$
y \ge \frac{(n + 1)^2}{4} - x.
$$

Do đó

$$
n^2 = 3x + 4y \ge 3x + 4\left(\frac{(n + 1)^2}{4} - x\right) = (n + 1)^2 - x,
$$

suy ra

$$
n \le \frac{x - 1}{2} \le \frac{19 - 1}{2} = 9.
$$

Với $$n = 3$$ ta có $$3x + 4y = 9$$, suy ra $$x = 3, y = 0$$. Tuy nhiên nếu ta tô đen các ô vuông nằm ở hàng lẻ, cột lẻ thì mỗi hình chữ L phủ tối đa một ô đen nên phải cần tối thiểu 4 hình chữ L. Mâu thuẫn này chứng tỏ không phủ được.

<figure class="ttt-figure">
  <img src="/public/ttt/280/figures/cont-20-fig2.svg" alt="Bảng 3x3 tô đen 4 ô ở hàng lẻ cột lẻ">
  <figcaption>Bảng \(3 \times 3\) với 4 ô ở hàng lẻ, cột lẻ được tô đen.</figcaption>
</figure>

Tương tự với $$n = 5$$ cũng không thể phủ được theo cách chứng minh trên.

Với $$n = 7$$, hình vuông cỡ $$7 \times 7$$ được phủ bởi 15 hình chữ L và một hình vuông cỡ $$2 \times 2$$.

<figure class="ttt-figure">
  <img src="/public/ttt/280/figures/cont-20-fig3.svg" alt="Cách phủ bảng 7x7 bằng 15 hình chữ L và 1 hình vuông 2x2">
  <figcaption>Cách phủ bảng \(7 \times 7\) bằng 15 hình chữ L và 1 hình vuông \(2 \times 2\).</figcaption>
</figure>

Với $$n = 9$$, hình vuông cỡ $$9 \times 9$$ được phủ bởi 19 hình chữ L và 6 hình vuông cỡ $$2 \times 2$$.

<figure class="ttt-figure">
  <img src="/public/ttt/280/figures/cont-20-fig4.svg" alt="Cách phủ bảng 9x9 bằng 19 hình chữ L và 6 hình vuông 2x2">
  <figcaption>Cách phủ bảng \(9 \times 9\) bằng 19 hình chữ L và 6 hình vuông \(2 \times 2\).</figcaption>
</figure>

Vậy $$n = 7$$, $$n = 9$$ và $$n$$ chẵn thỏa mãn bài toán.

**Nhận xét.** Một số bạn tham gia giải có ý tưởng đúng, tuy nhiên nhiều bạn chưa chỉ ra được dấu bằng, tức là có thể phủ kín được với các giá trị $$n$$ tìm được. Chỉ có bạn sau cho lời giải trọn vẹn: *Mai Nam Phong*, 8K, THCS Trần Mai Ninh, Hạc Thành, **Thanh Hóa**.

*NGUYỄN TIẾN LÂM*

## Bài 6(277)

Tìm các số tự nhiên $$a, b$$ sao cho $$3^a + 3^b + 5$$ là lũy thừa bậc ba của một số tự nhiên.

**Lời giải.** Giả sử tồn tại số tự nhiên $$c$$ thỏa mãn $$3^a + 3^b + 5 = c^3$$.

Do vai trò của $$a$$ và $$b$$ là như nhau, không mất tính tổng quát giả sử $$a \ge b \ge 0$$.

- Xét $$b = 0$$ ta có $$3^a + 6 = c^3$$.

Dễ thấy $$a = 0, a = 1$$ (không thỏa mãn) còn $$a \ge 2$$ cũng không thỏa mãn do $$3^a + 6 \equiv 6 \pmod{9}$$ mà $$c^3 \equiv 0 \pmod{9}$$.

- Xét $$b = 1$$ ta có

$$
3^a = c^3 - 8 = (c - 2)(c^2 + 2c + 4).
$$

Do 3 là số nguyên tố nên tồn tại các số tự nhiên $$x, y$$ với $$x < y$$ thỏa mãn $$c - 2 = 3^x$$, $$c^2 + 2c + 4 = 3^y$$. Khi đó

$$
c^2 + 2c + 4 = 3^y \equiv 0 \pmod{3^x} \equiv 0 \pmod{c - 2}
$$

hay $$(c - 2)(c + 4) + 12 \equiv 0 \pmod{c - 2}$$ hay $$12 \equiv 0 \pmod{c - 2}$$ hay $$12 \equiv 0 \pmod{3^x}$$, suy ra $$x \in \{0; 1\}$$.

- $$x = 0$$ thì $$c = 3 \Rightarrow 3^a = c^3 - 8 = 19$$ (vô lí).
- $$x = 1$$ thì $$c = 5 \Rightarrow 3^a = c^3 - 8 = 117$$ (vô lí).

- Xét $$b \ge 2$$ thì $$a \ge b \ge 2$$, khi đó $$c^3 = 3^a + 3^b + 5 \equiv 5 \pmod{9}$$, mâu thuẫn do $$c^3 \equiv 0, 1, 8 \pmod{9}$$.

Vậy không tồn tại các số tự nhiên $$a, b$$ thỏa mãn đề bài.

**Nhận xét.** Các bạn sau có lời giải đúng: *Đào Duy Thành Công, Lê Nguyễn Ngọc Diệp*, 9A1, THCS Lê Văn Thịnh, Gia Bình; *Nguyễn Thế Minh, Nguyễn Tuấn Thành*, 8A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Vương Khôi Nguyên*, 8B, *Nguyễn Hoàng Giang*, 8C, *Lê Gia Hưng*, 9A, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Nguyễn Hữu Đức Trí*, 8A6, THCS Yên Lạc, Tam Hồng; *Nguyễn Bình Minh*, 8D, THCS Lý Tự Trọng, Bình Nguyên, **Phú Thọ**; *Vũ Vân Anh*, 8A1, *Lê Quang Huy*, 9A1, THCS Nguyễn Hiền, Nam Ninh, **Ninh Bình**; *Phùng Quang Minh*, 8K, THCS Trần Mai Ninh, Hạc Thành, **Thanh Hóa**; *Đặng Ngọc Minh, Hoàng Đức Minh, Thái Hải Nam*, 8C, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**; *Hoàng Lê Anh Tuấn*, 9A, THCS Hoàng Xuân Hãn, Đức Thọ; *Lê Thị Thanh Bình*, 8A3, THCS Lê Văn Thiêm, Thành Sen, **Hà Tĩnh**.

*HOÀNG LÊ NHẬT TÙNG*

## Bài 7(277)

Cho $$a, b, c$$ là các số thực dương. Chứng minh rằng:

$$
\frac{a(b + c)}{a^2 + bc} + \frac{b(c + a)}{b^2 + ca} + \frac{c(a + b)}{c^2 + ab} \ge 1 + \frac{16abc}{(a + b)(b + c)(c + a)}.
$$

**Lời giải.** Sử dụng bất đẳng thức $$\frac{1}{x} + \frac{1}{y} \ge \frac{4}{x + y}$$ với $$x, y$$ là các số thực dương, ta có

$$
\frac{1}{a^2 + bc} + \frac{1}{a(b + c)} \ge \frac{4}{(a + b)(a + c)}.
$$

Suy ra

$$
\frac{a(b + c)}{a^2 + bc} + \frac{a(b + c)}{a(b + c)} \ge \frac{4a(b + c)}{(a + b)(a + c)}
$$

hay

$$
\frac{a(b + c)}{a^2 + bc} + 1 \ge \frac{4a(b + c)}{(a + b)(a + c)}.
$$

Tương tự ta có

$$
\frac{b(c + a)}{b^2 + ca} + 1 \ge \frac{4b(c + a)}{(a + b)(b + c)}, \quad \frac{c(a + b)}{c^2 + ab} + 1 \ge \frac{4c(a + b)}{(b + c)(c + a)}.
$$

Cộng theo vế ba bất đẳng thức trên ta thu được

$$
\begin{aligned}
\frac{a(b + c)}{a^2 + bc} + \frac{b(c + a)}{b^2 + ca} + \frac{c(a + b)}{c^2 + ab} + 3
&\ge \frac{4\left[a(b + c)^2 + b(c + a)^2 + c(a + b)^2\right]}{(a + b)(b + c)(c + a)} \\
&= \frac{4\left[(a + b)(b + c)(c + a) + 4abc\right]}{(a + b)(b + c)(c + a)} \\
&= 4 + \frac{16abc}{(a + b)(b + c)(c + a)}.
\end{aligned}
$$

Suy ra

$$
\frac{a(b + c)}{a^2 + bc} + \frac{b(c + a)}{b^2 + ca} + \frac{c(a + b)}{c^2 + ab} \ge 1 + \frac{16abc}{(a + b)(b + c)(c + a)}.
$$

Dấu đẳng thức xảy ra khi $$a = b = c$$.

Chứng minh hoàn tất.

**Nhận xét.** Các bạn sau có lời giải đúng: *Nguyễn Hữu Nhật Anh, Nguyễn Văn Cư, Nguyễn Như Thành, Nguyễn Quang Vinh*, 8A1, *Nguyễn Khôi Nguyên, Đỗ Mạnh Phong*, 9A1, THCS Yên Phong, Yên Phong; *Đào Duy Thành Công, Lê Nguyễn Ngọc Diệp*, 9A1, THCS Lê Văn Thịnh, Gia Bình; *Nguyễn Thế Minh*, 8A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Đỗ Đức Trung*, 9C, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Nguyễn Bình Minh*, 8D, THCS Lý Tự Trọng, Bình Nguyên, **Phú Thọ**; *Vũ Vân Anh, Vũ Thị Ngọc Bích, Nguyễn Huy Thủy, Phan Hải Tùng*, 8A1, *Cao Minh Huy*, 9A1, THCS Nguyễn Hiền, Nam Ninh, **Ninh Bình**; *Phùng Quang Minh*, 8K, THCS Trần Mai Ninh, Hạc Thành, **Thanh Hóa**; *Hồ Khánh Linh, Đặng Ngọc Minh, Hoàng Đức Minh*, 8C, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**.

*ĐÀO VĂN NAM*

## Bài 8(277)

Cho tam giác $$ABC$$ có $$\widehat{BAC} = 120^\circ$$. Các đường phân giác $$BE, CF$$ cắt nhau tại $$I$$. $$K$$ là hình chiếu của $$I$$ trên $$BC$$. Chứng minh rằng $$\widehat{EKF} = 90^\circ$$.

**Lời giải.** Gọi $$D$$ là giao điểm của $$AI$$ và $$BC$$, $$L$$ là hình chiếu vuông góc của $$E$$ trên $$AB$$, $$J$$ là giao điểm của $$BI$$ và $$DF$$.

<figure class="ttt-figure">
  <img src="/public/ttt/280/figures/cont-20-fig5.svg" alt="Hình vẽ lời giải Bài 8(277)">
  <figcaption>Hình vẽ minh họa lời giải Bài 8(277).</figcaption>
</figure>

Do $$\widehat{ABI} = \widehat{DBI}$$, $$\widehat{DAE} = \widehat{LAE}$$ ($$= 60^\circ$$) nên $$E$$ là tâm đường tròn bàng tiếp đối diện đỉnh $$B$$ của tam giác $$ABD$$.

Tương tự, $$F$$ là tâm đường tròn bàng tiếp đối diện đỉnh $$C$$ của tam giác $$ACD$$ nên $$DF$$ là phân giác của góc $$ADB$$, kéo theo $$J$$ là tâm đường tròn nội tiếp tam giác $$ABD$$.

Do đó $$\widehat{EAJ} = \widehat{EDJ} = 90^\circ$$, suy ra tứ giác $$AEDJ$$ nội tiếp nên $$\widehat{BED} = \widehat{JED} = \widehat{JAD} = \widehat{JAB} = 30^\circ$$.

$$
\widehat{BIF} = 180^\circ - \widehat{BIC} = 180^\circ - \left(90^\circ + \frac{\widehat{BAC}}{2}\right) = 30^\circ.
$$

Suy ra $$\widehat{BED} = \widehat{BIF}$$, dẫn đến các tam giác $$BED, BIF$$ đồng dạng nên $$\frac{BE}{BI} = \frac{BD}{BF}$$.

Mà $$\frac{BE}{BI} = \frac{BL}{BK}$$ (do các tam giác $$BEL$$ và $$BIK$$ đồng dạng), suy ra $$\frac{BD}{BF} = \frac{BL}{BK}$$, suy ra $$BD \cdot BK = BF \cdot BL$$, dẫn đến tứ giác $$LFDK$$ nội tiếp nên

$$
\widehat{EKF} = 180^\circ - \widehat{ELF} = 180^\circ - 90^\circ = 90^\circ.
$$

**Nhận xét.** Bài toán không khó nhưng có ít bạn tham gia giải bài. Các bạn sau đưa ra lời giải đúng: *Đào Duy Thành Công*, 9A1, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**; *Vương Khôi Nguyên*, 8B, *Nguyễn Hải Phong*, 8E, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Phùng Quang Minh*, 8K, THCS Trần Mai Ninh, Hạc Thành, **Thanh Hóa**.

*LƯU CÔNG ĐÔNG*
