---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 151)"
slug: "12-ket-qua-giai-toan-qua-thu"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung, Hồ Quang Vinh, Nguyễn Anh Dũng, Cao Văn Dũng, Trịnh Hoài Dương, Nguyễn Minh Hà"
issue: 153
month: 11
year: 2015
magazine_pages: "12–15"
lang: vi
permalink: /ttt/153/12-ket-qua-giai-toan-qua-thu/
---

## Bài 1 (151)

Hãy biểu diễn số 28 thành tổng của hai số $$a$$ và $$b$$ sao cho $$P = a^3 + b^3$$ đạt giá trị nhỏ nhất.

**Lời giải.**

*Cách 1.* Ta có

$$
a^3 + b^3 = (a + b)^3 - 3ab(a + b) = 28^3 - 3 \cdot 28 \cdot ab.
$$

Mặt khác $$(a + b)^2 \ge 4ab$$ nên $$28^2 \ge 4ab \Leftrightarrow 196 \ge ab$$ (dấu "$$=$$" xảy ra khi và chỉ khi $$a = b = 14$$).

Do đó $$P \ge 28^3 - 3 \cdot 28 \cdot 196 = 5488$$.

Suy ra $$\min P = 5488 \Leftrightarrow a = b = 14$$.

Vậy ta tách $$28 = 14 + 14$$.

*Cách 2.* Đặt $$a = 14 - m$$; $$b = 14 + m$$.

Ta có

$$
P = a^3 + b^3 = (14 - m)^3 + (14 + m)^3 = 2 \cdot 14^3 + 6 \cdot 14 \cdot m^2 \ge 5488.
$$

Dấu "$$=$$" xảy ra khi và chỉ khi $$m = 0$$.

**Nhận xét.** Có rất nhiều học sinh tham gia giải bài và giải đúng. Các bạn sau có lời giải tốt nhất: *Thái Thị Thu Sang*, *Nguyễn Hải Ly*, 7A; *Nguyễn Cẩm Vi*, *Phạm Trần Duy Khánh*, *Phạm Lê Huyền Chân*, 6C, THCS Hoàng Xuân Hãn, Đức Thọ; *Lê Trà My*, *Nguyễn Bá Hướng*, *Nguyễn Thị Thảo Nguyên*, *Nguyễn Thái Tuấn*, 7I, THCS Phan Huy Chú, Thạch Hà, **Hà Tĩnh**; *Tống Thu Hà*, *Lương Thị Minh Huyền*, 7A1; *Nguyễn Vũ Hà*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Lê Quang Huy*, 7C10, THCS Trần Phú, Lê Chân, **Hải Phòng**; *Nguyễn Sỹ Trọng*, *Lê Đình Thành*, *Nguyễn Sĩ Quyền*, *Trần Thị Minh Nguyệt*, 7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

*PHÙNG KIM DUNG*

## Bài 2 (151)

Có tồn tại hay không các số nguyên $$a, b$$ thỏa mãn $$a^3 - b^3 = 2013 \cdot 2014 \cdot 2015$$.

**Lời giải.** Giả sử tồn tại các số nguyên $$a, b$$ thỏa mãn đề bài.

Vì $$2013 \cdot 2014 \cdot 2015$$ chia hết cho $$3$$ nên $$a^3 - b^3 \;\vdots\; 3$$.

Suy ra $$a^3 \equiv b^3 \pmod{3} \Rightarrow a \equiv b \pmod{3}$$.

Từ đó $$a$$ và $$b$$ chia cho $$3$$ có cùng số dư là $$r$$ ($$r \in \{0; 1; 2\}$$).

- Với $$r = 0$$ thì $$a = 3p$$, $$b = 3q$$ ($$p, q \in \mathbb{N}$$). Khi đó $$2013 \cdot 2014 \cdot 2015 = a^3 - b^3 = 27(p^3 - q^3) \;\vdots\; 9$$ (vô lí).
- Với $$r = 1$$ thì $$a = 3p + 1$$, $$b = 3q + 1$$ ($$p, q \in \mathbb{N}$$). Khi đó $$2013 \cdot 2014 \cdot 2015 = a^3 - b^3 = (3p + 1)^3 - (3q + 1)^3 = 9(3p^3 - 3q^3 + 3p^2 - 3q^2 + p - q) \;\vdots\; 9$$ (vô lí).
- Với $$r = 2$$ thì $$a = 3p + 2$$, $$b = 3q + 2$$ ($$p, q \in \mathbb{N}$$). Khi đó $$2013 \cdot 2014 \cdot 2015 = a^3 - b^3 = (3p + 2)^3 - (3q + 2)^3 = 9(3p^3 - 3q^3 + 6p^2 - 6q^2 + 4p - 4q) \;\vdots\; 9$$ (vô lí).

Do đó điều giả sử là sai.

Vậy không tồn tại các số nguyên $$a, b$$ thỏa mãn $$a^3 - b^3 = 2013 \cdot 2014 \cdot 2015$$.

**Nhận xét.** Có nhiều bạn giải tốt bài toán này. Các bạn sau có lời giải ngắn gọn: *Nguyễn Chí Công*, *Nguyễn Công Hiếu*, *Nguyễn Hồng Khải*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Lê Đình Thành*, *Lương Thế Tài*, *Trần Nữ Tố Uyên*, *Trần Minh Nguyệt*, *Nguyễn Sĩ Quyền*, *Nguyễn Sỹ Trọng*, *Phạm Công Tú*, *Nguyễn Thị Phương Nhung*, *Nguyễn Thị Quỳnh Anh*, 7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Thái Tuấn*, 7I, THCS Phan Huy Chú, Thạch Hà, **Hà Tĩnh**.

*HỒ QUANG VINH*

## Bài 3 (151)

Giải hệ phương trình

$$
\begin{cases}
x + y + z = 6 & (1) \\
\dfrac{xy + yz + zx}{\sqrt{x} + \sqrt{y} + \sqrt{z}} = 2\sqrt{2}. & (2)
\end{cases}
$$

**Lời giải.** Điều kiện $$x \ge 0$$, $$y \ge 0$$, $$z \ge 0$$ và $$x, y, z$$ không đồng thời bằng $$0$$. Khi đó $$\sqrt{x} + \sqrt{y} + \sqrt{z} > 0$$. Ta có

$$
\begin{aligned}
(2) &\Leftrightarrow 4\sqrt{2}(\sqrt{x} + \sqrt{y} + \sqrt{z}) = 2(xy + yz + zx) \\
&\Leftrightarrow x^2 + y^2 + z^2 + 4\sqrt{2}(\sqrt{x} + \sqrt{y} + \sqrt{z}) = x^2 + y^2 + z^2 + 2(xy + yz + zx) \\
&\Leftrightarrow x^2 + y^2 + z^2 + 4\sqrt{2}(\sqrt{x} + \sqrt{y} + \sqrt{z}) = (x + y + z)^2. \quad (3)
\end{aligned}
$$

Thay $$(1)$$ vào $$(3)$$, ta được

$$
x^2 + y^2 + z^2 + 4\sqrt{2}(\sqrt{x} + \sqrt{y} + \sqrt{z}) = 36. \quad (4)
$$

Áp dụng bất đẳng thức AM-GM, ta có:

$$
x^2 + 2\sqrt{2x} + 2\sqrt{2x} \ge 3\sqrt[3]{x^2 \cdot 2\sqrt{2x} \cdot 2\sqrt{2x}} = 6x. \quad (5)
$$

Tương tự

$$
y^2 + 2\sqrt{2y} + 2\sqrt{2y} \ge 6y. \quad (6)
$$

$$
z^2 + 2\sqrt{2z} + 2\sqrt{2z} \ge 6z. \quad (7)
$$

Cộng theo vế của $$(5)$$, $$(6)$$ và $$(7)$$, ta được

$$
x^2 + y^2 + z^2 + 4\sqrt{2}(\sqrt{x} + \sqrt{y} + \sqrt{z}) \ge 6(x + y + z) = 36.
$$

Như vậy, $$(3)$$ thỏa mãn khi và chỉ khi dấu đẳng thức ở $$(5)$$, $$(6)$$ và $$(7)$$ đồng thời xảy ra. Tức là

$$
x^2 = 2\sqrt{2x}; \quad y^2 = 2\sqrt{2y}; \quad z^2 = 2\sqrt{2z}; \quad x + y + z = 6 \Leftrightarrow x = y = z = 2.
$$

Dễ thấy $$x = y = z = 2$$ thỏa mãn hệ phương trình đã cho.

Vậy hệ phương trình có nghiệm duy nhất là $$(x, y, z) = (2, 2, 2)$$.

**Nhận xét.** Thực chất đây là bài toán về bất đẳng thức: Nếu $$x \ge 0$$, $$y \ge 0$$, $$z \ge 0$$ và $$x + y + z = 6$$ thì

$$
\frac{xy + yz + zx}{\sqrt{x} + \sqrt{y} + \sqrt{z}} \le 2\sqrt{2}.
$$

Dấu đẳng thức xảy ra khi và chỉ khi $$(x, y, z) = (2, 2, 2)$$.

Các bạn sau đây có bài giải tốt: *Nguyễn Văn Thanh Sơn*, 8/1, THCS Nguyễn Khuyến, **Đà Nẵng**; *Đặng Quang Anh*, 9A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**; *Nguyễn Quỳnh Trang*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**.

*NGUYỄN ANH DŨNG*

## Bài 4 (151)

Cho các số dương $$a, b, c$$. Chứng minh rằng

$$
\frac{a^2}{b + c} + \frac{b^2}{c + a} + \frac{c^2}{a + b} \ge \frac{c^2}{b + c} + \frac{a^2}{c + a} + \frac{b^2}{a + b}. \quad (1)
$$

**Lời giải.** Ta có

$$
\begin{aligned}
(1) &\Leftrightarrow \frac{a^2 - c^2}{b + c} + \frac{b^2 - a^2}{c + a} + \frac{c^2 - b^2}{a + b} \ge 0 \\
&\Leftrightarrow \frac{(a - c)(a + c)}{b + c} + \frac{(b - a)(b + a)}{c + a} + \frac{(c - b)(c + b)}{a + b} \ge 0.
\end{aligned}
$$

Đặt $$x = a + b$$, $$y = b + c$$, $$z = c + a$$ thì $$x, y, z$$ là các số dương.

Khi đó ta phải chứng minh

$$
\frac{(x - y)z}{y} + \frac{(y - z)x}{z} + \frac{(z - x)y}{x} \ge 0 \Leftrightarrow \frac{xz}{y} + \frac{xy}{z} + \frac{zy}{x} \ge x + y + z. \quad (2)
$$

Thật vậy $$(2)$$ luôn đúng vì áp dụng bất đẳng thức AM-GM ta có

$$
\frac{xy}{z} + \frac{zx}{y} \ge 2x; \quad \frac{yx}{z} + \frac{yz}{x} \ge 2y; \quad \frac{yz}{x} + \frac{zx}{y} \ge 2z.
$$

Suy ra đpcm.

**Nhận xét.** Có nhiều bạn tham gia giải bài. Hầu hết các bài tham gia giải đều đúng, một số bạn biến đổi dài mới đi đến điều phải chứng minh. Những bạn sau đây có lời giải đúng và ngắn gọn: *Trần Thị Diễm Quỳnh*, 9G, THCS Đặng Thai Mai, TP Vinh, **Nghệ An**; *Phạm Ngọc Long*, *Bùi Vũ Phương Anh*, *Nguyễn Hạnh Ngân*, *Lê Thu Trang*, 9D, *Trần Thiên Thủy*, 9C, THCS Lý Tự Trọng, Bình Xuyên; *Cao Sơn Lộc*, 9E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Bùi Xuân Dưỡng*, 8A1, *Chu Thị Hằng*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Tùng Lâm*, *Nguyễn Thu Hiền*, 8A3; *Trần Quốc Lập*, *Nguyễn Hồng Quân*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Minh Nghĩa*, 9B, THCS Nguyễn Thượng Hiền, Ứng Hòa; *Trịnh Đức Việt*, 9A, THPT Chuyên Hà Nội – Amsterdam, Cầu Giấy, **Hà Nội**.

*CAO VĂN DŨNG*

## Bài 5 (151)

Trong một cuộc điều tra 60 người, có 25 người đọc tạp chí Toán Tuổi thơ, 26 người đọc báo trên mạng và 26 người đọc sách về toán. Có 9 người đọc cả Toán Tuổi thơ và sách toán, 11 người đọc Toán Tuổi thơ và báo trên mạng, 8 người đọc báo trên mạng và sách về toán, 8 người không đọc Toán Tuổi thơ, không đọc báo trên mạng và không đọc sách toán.

a) Tìm số người đọc cả ba loại sách, báo.

b) Điền vào biểu đồ Venn thể hiện số người đọc hay không đọc mỗi loại sách, báo.

c) Xác định số người chỉ đọc một trong ba loại nói trên.

**Lời giải.** *(Theo bạn Nguyễn Sơn Lâm, 9A4, THCS Giấy Phong Châu, Phù Ninh, **Phú Thọ**).*

a) Xét biểu đồ Venn.

Gọi $$a, b, c, d, e, f, m$$ lần lượt là số người chỉ đọc: báo Toán Tuổi thơ, báo mạng, sách Toán, Toán Tuổi thơ và báo mạng, Toán Tuổi thơ và sách Toán, sách Toán và báo mạng, cả ba loại Toán Tuổi thơ, báo mạng và sách Toán.

Từ giả thiết và biểu đồ Venn ta có:

$$
a + b + c + d + e + f + m = 60 - 8 = 52. \quad (1)
$$

$$
a + d + e + m = 25. \quad (2)
$$

$$
b + f + d + m = 26. \quad (3)
$$

$$
c + e + f + m = 26. \quad (4)
$$

$$
m + e = 9. \quad (5); \qquad m + d = 11. \quad (6); \qquad m + f = 8. \quad (7)
$$

Cộng theo vế của $$(2)$$, $$(3)$$ và $$(4)$$, ta có

$$
(a + b + c + d + e + f) + (m + e) + (m + d) + (m + f) = 77
$$

nên $$a + b + c + d + e + f = 49$$. $$(8)$$

Lấy $$(1)$$ trừ $$(8)$$ theo vế ta được $$m = 3$$. Từ đó ta tính được $$d = 8$$, $$e = 6$$, $$f = 5$$, $$a = 8$$, $$b = 10$$ và $$c = 12$$.

Số người đọc cả ba loại sách, báo nói trên là $$3$$ người.

b)

<figure class="ttt-figure"><img src="/public/ttt/153/figures/p13-fig1.svg" alt="Biểu đồ Venn thể hiện ba tập hợp Toán Tuổi thơ, Sách toán và Báo mạng với các miền a, b, c, d, e, f, m"><figcaption>Biểu đồ Venn cho Bài 5(151): \(a = 8,\, b = 10,\, c = 12,\, d = 8,\, e = 6,\, f = 5,\, m = 3\).</figcaption></figure>

c) Số người chỉ đọc một trong số ba loại sách, báo nói trên là $$a + b + c = 8 + 10 + 12 = 30$$ (người).

**Nhận xét.** Có rất đông các bạn gửi bài đến tòa soạn, hầu hết các bài giải đúng, tuy nhiên có một số bạn quên không ghi địa chỉ nên không được khen kì này.

Các bạn sau đây có lời giải tốt: *Nguyễn Thị Thu Hằng*, 6E, *Nguyễn Trung Phúc Anh*, 7E, THCS Đặng Thai Mai, TP. Vinh; *Nguyễn Sĩ Quyền*, *Trần Thị Minh Nguyệt*, *Nguyễn Sỹ Trọng*, *Nguyễn Thị Hương Giang*, 7D, THCS Lý Nhật Quang, Đô Lương; *Hồ Xuân Việt Anh*, 8A, THCS Hồ Xuân Hương, Quỳnh Lưu, **Nghệ An**; *Nguyễn Văn Thanh Sơn*, 8/1, THCS Nguyễn Khuyến, **Đà Nẵng**; *Đặng Quang Anh*, 9A, THCS Nguyễn Chích, Đông Sơn; *Mai Ánh Quỳnh*, 8A, THCS Chu Văn An, Nga Sơn, **Thanh Hóa**; *Phan Quang Anh*, 7A2, THCS Cầu Giấy, Cầu Giấy; *Nguyễn Minh Nghĩa*, 9B, THCS Nguyễn Thượng Hiền, Ứng Hòa, **Hà Nội**; *Lưu Nguyên Chương*, 7A1, *Nguyễn Hữu Thiêm*, 8A1, *Chu Thị Hằng*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Tạ Kim Thanh Hiền*, 7A4, THCS Yên Lạc, Yên Lạc, *Cao Sơn Lộc*, 9E1, THCS Vĩnh Tường, Vĩnh Tường; *Nguyễn Thanh Ngân*, *Lê Thu Trang*, 8A1, THCS Lý Tự Trọng; *Lê Hồng Nhung*, 7A, THCS Vĩnh Yên, TP. Vĩnh Yên, **Vĩnh Phúc**; *Bùi Thị Quỳnh*, *Nguyễn Thùy Dương*, *Nguyễn Quang Huy A*, *Nguyễn Thu Hiền*, *Lê Trung Hiếu*, 8A3, *Nguyễn Chí Công*, *Nguyễn Hữu Trung Kiên*, *Nguyễn Công Hiếu*, *Nguyễn Vũ Hà*, 7A3, THCS Lâm Thao, Lâm Thao; *Nguyễn Sơn Lâm*, 9A4, THCS Giấy Phong Châu, Phù Ninh; *Chu Tuấn Kiệt*, 9A2, THCS Hạ Hòa, Hạ Hòa; *Hoàng Lê Công Khôi*, 9B, THCS Thanh Hà, Thanh Ba, **Phú Thọ**.

*TRỊNH HOÀI DƯƠNG*

## Bài 6 (151)

Cho đường tròn $$(O)$$ đường kính $$AB$$. Đường thẳng $$d$$ vuông góc với $$AB$$ tại $$I$$ và cắt đường tròn $$(O)$$ tại $$P$$ và $$Q$$ ($$I$$ không trùng với $$O$$). $$M$$ là điểm bất kì nằm trên $$d$$ ($$M$$ không trùng với $$I$$). Các tia $$AM$$ và $$BM$$ cắt đường tròn $$(O)$$ lần lượt tại $$C$$ và $$D$$. Đường thẳng $$CD$$ cắt đường thẳng $$AB$$ tại $$K$$. Chứng minh rằng $$KP$$ và $$KQ$$ là các tiếp tuyến của đường tròn $$(O)$$.

**Lời giải.** Có hai trường hợp xảy ra.

- **TH1.** Điểm $$M$$ nằm ngoài đường tròn $$(O)$$.

<figure class="ttt-figure"><img src="/public/ttt/153/figures/p14-fig1.svg" alt="Hình vẽ đường tròn (O) đường kính AB, đường thẳng d vuông góc AB tại I cắt (O) tại P, Q, điểm M trên d, các tia AM, BM cắt (O) tại C, D, đường thẳng CD cắt AB tại K và các tiếp tuyến KP, KQ"><figcaption>Hình vẽ minh họa Bài 6(151), trường hợp điểm \(M\) nằm ngoài đường tròn \((O)\).</figcaption></figure>

Gọi $$H$$ là giao điểm của $$AD$$ và $$BC$$.

Vì $$AB$$ là đường kính của $$(O)$$ nên $$AD \perp BM$$; $$BC \perp AM$$.

Do đó $$H$$ là trực tâm của $$\triangle MAB$$.

Suy ra $$H$$ thuộc đoạn thẳng $$MI$$.

Vậy $$\widehat{ACH} + \widehat{AIH} = 90^\circ + 90^\circ = 180^\circ$$.

Do đó tứ giác $$ACHI$$ nội tiếp.

Từ đó, chú ý rằng $$\widehat{CHA}$$ là góc ngoài của $$\triangle HAB$$ và $$OB = OC$$, suy ra

$$
\widehat{CIO} = \widehat{CIA} = \widehat{CHA} = \widehat{HAB} + \widehat{HBA} = \widehat{DAB} + \widehat{CBO} = \widehat{DCB} + \widehat{BCO} = \widehat{OCD} = \widehat{OCK}.
$$

Kết hợp với $$\widehat{COI} = \widehat{KOC}$$, suy ra $$\triangle OCI \sim \triangle OKC$$.

Từ đó, chú ý rằng $$OP = OC$$, suy ra

$$
\frac{OK}{OP} = \frac{OK}{OC} = \frac{OC}{OI} = \frac{OP}{OI}.
$$

Kết hợp với $$\widehat{KOP} = \widehat{POI}$$, suy ra $$\triangle OPK \sim \triangle OIP$$.

Do đó $$\widehat{OPK} = \widehat{OIP} = 90^\circ$$.

Nói cách khác $$KP$$ tiếp xúc với $$(O)$$.

Vì $$Q$$ đối xứng với $$P$$ qua $$AB$$ nên $$KQ$$ cũng tiếp xúc với $$(O)$$.

- **TH2.** Điểm $$M$$ nằm trong $$(O)$$, làm tương tự như trường hợp 1.

**Nhận xét.** Có 9 bạn tham gia giải bài toán này, 1 bạn giải sai, 1 bạn không ghi tên, 1 bạn phải sử dụng định lí Ceva, 1 bạn phải sử dụng đường tròn Apollonius, các bạn còn lại đều phải sử dụng hoặc phương án $$P$$ trùng $$P'$$ hoặc phương án $$K$$ trùng $$K'$$.

Các bạn sau có lời giải đúng và ngắn gọn: *Trần Quốc Lập*, *Nguyễn Hải Dương*, *Đào Minh Tuấn*, *Trần Thị Thu Huyền*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Đặng Quang Anh*, 9A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**.

*NGUYỄN MINH HÀ*

## Được thưởng kì này — Thi giải toán qua thư

*(Đăng tại trang 15 · Tài trợ bởi Văn phòng phẩm Hồng Hà)*

*Đặng Quang Anh*, 9A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**; *Nguyễn Minh Nghĩa*, 9B, THCS Nguyễn Thượng Hiền, Ứng Hòa, **Hà Nội**; *Nguyễn Sỹ Trọng*, *Nguyễn Sĩ Quyền*, *Trần Thị Minh Nguyệt*, 7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Văn Thanh Sơn*, 8/1, THCS Nguyễn Khuyến, **Đà Nẵng**; *Nguyễn Thái Tuấn*, 7I, THCS Phan Huy Chú, Thạch Hà, **Hà Tĩnh**; *Lê Quang Huy*, 7C10, THCS Trần Phú, Lê Chân, **Hải Phòng**; *Nguyễn Thu Hiền*, 8A3, *Trần Quốc Lập*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Lê Hồng Nhung*, 7A, THCS Vĩnh Yên, TP. Vĩnh Yên, **Vĩnh Phúc**; *Chu Thị Hằng*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**.

> **Thông báo từ HOCMAI:** Từ số tháng 9 năm 2015, Công ty Cổ phần Dịch vụ Giáo dục Việt Nam sẽ tặng các khóa học trực tuyến trên website: *hocmai.vn* cho các bạn học sinh được thưởng trong các chuyên mục và các bạn học sinh được khen trong chuyên mục Kết quả thi giải toán qua thư. Các bạn học sinh sau khi nhận được mã cung cấp thì đăng kí tại địa chỉ: *thcs.hocmai.vn/toantuoitho* (Xin liên hệ SĐT 0966464644 để được giải đáp).
