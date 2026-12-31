---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 199)"
slug: "16-ket-qua-giai-toan-qua-thu"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung, Hồ Quang Vinh"
issue: "202"
order: 160
pages: "16"
magazine_pages: "16"
month: 12
year: 2019
lang: vi
permalink: /ttt/202/16-ket-qua-giai-toan-qua-thu/
---

## Bài 1 (199)

Tính:

$$
M = \frac{20182018 \times 2017}{2^5 \times 3^3 \times 7 \times 673} \times \frac{2017 \times 2018 - 2}{2018 \times 20172017}.
$$

**Lời giải.** Ta có

$$
\begin{aligned}
M &= \frac{20182018 \times 2017}{2^5 \times 3^3 \times 7 \times 673} \times \frac{2017 \times 2018 - 2}{2018 \times 20172017} \\
&= \frac{2018 \times 10001 \times 2017}{(2^5 \times 3^2 \times 7) \times (3 \times 673)} \times \frac{(2016 + 1) \times 2018 - 2}{2018 \times 10001 \times 2017} \\
&= \frac{(2016 + 1) \times 2018 - 2}{(2^5 \times 3^2 \times 7) \times (3 \times 673)} \\
&= \frac{2016 \times 2018 + 2018 - 2}{2016 \times 2019} \\
&= \frac{2016 \times 2018 + 2016}{2016 \times 2019} \\
&= \frac{2016 \times (2018 + 1)}{2016 \times 2019} \\
&= \frac{2016 \times 2019}{2016 \times 2019} = 1.
\end{aligned}
$$

Vậy $$M = 1$$.

**Nhận xét.** Đây là một bài toán cơ bản nên rất nhiều em tham gia giải và giải đúng. Các bạn sau trình bày đẹp và giải bài hoàn chỉnh hơn cả: *Bạch Thái Sơn*, 7A1, THCS Vĩnh Yên, TP. Vĩnh Yên, **Vĩnh Phúc**; *Nguyễn Thị Trà My*, *Lê Thị Phương Thảo*, *Nguyễn Thị Phương Nhi*, *Nguyễn Thị Thảo*, 7A, THCS Bình An Thịnh, Lộc Hà; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Đỗ Ngọc Tiến*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Văn Việt*, *Nguyễn Đăng Quang*, *Nguyễn Hải Triều*, 6B; *Nguyễn Hằng Nga*, *Lê Thị Khánh Hằng*, 7D, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Gia Bảo*, 7B; *Trần Chí Đạt*, 8E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Phạm Trung Kiên*, 7B, THCS Hàn Thuyên, Lương Tài, **Bắc Ninh**.

*PHÙNG KIM DUNG*

## Bài 2 (199)

Tìm các số thực $$x, y$$ thỏa mãn

$$
2019\lvert x - 1 \rvert + 2020\lvert y - 2 \rvert + 2021\lvert y - 3 \rvert + 2022\lvert y - 4 \rvert = 4042.
$$

**Lời giải.** Sử dụng tính chất $$\lvert a \rvert \ge a$$, ta có

$$
\begin{aligned}
&2019\lvert x - 1 \rvert + 2020\lvert y - 2 \rvert + 2021\lvert y - 3 \rvert + 2022\lvert 4 - y \rvert \\
&= 2019\lvert x - 1 \rvert + 2020\lvert y - 2 \rvert + 2019\lvert y - 3 \rvert + 2\lvert y - 3 \rvert + 2022\lvert 4 - y \rvert \\
&\ge 2019 \cdot 0 + 2020(y - 2) + 2019 \cdot 0 + 2(y - 3) + 2022(4 - y) \\
&= 2020y - 4040 + 2y - 6 + 8088 - 2022y = 4042.
\end{aligned}
$$

Do đẳng thức xảy ra nên

$$
x - 1 = 0, \quad y - 2 \ge 0; \quad y - 3 \ge 0; \quad y - 3 = 0.
$$

Vậy $$x = 1$$ và $$y = 3$$.

**Nhận xét.** Nhiều bạn có lời giải đúng. Các bạn sau có lời giải tốt: *Dương Trung Quốc*, 6D, THCS Lập Thạch, Lập Thạch; *Bạch Thái Sơn*, 7A1, THCS Vĩnh Yên, TP. Vĩnh Yên, **Vĩnh Phúc**; *Nguyễn Văn Hùng*, *Vương Viết Lượng*, 7A; *Nguyễn Hằng Nga*, 7D, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Gia Bảo*, 7B, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**.

*HỒ QUANG VINH*

## Bài 3 (199)

Tính tổng tất cả các số tự nhiên có hai chữ số, không chia hết cho 5 và không chia hết cho 9.

**Lời giải.** Gọi $$S$$ là tổng cần tìm; $$S_1$$ là tổng các số có hai chữ số; $$S_2$$ là tổng các số có hai chữ số chia hết cho $$5$$; $$S_3$$ là tổng các số có hai chữ số chia hết cho $$9$$; $$S_4$$ là tổng các số có hai chữ số chia hết cho cả $$5$$ và $$9$$.

Ta có: $$S_1 = 10 + 11 + 12 + \dots + 99$$. Số các số hạng của tổng $$S_1$$ là $$(99 - 10) : 1 + 1 = 90$$ số hạng. Do đó $$S_1 = (10 + 99) \cdot 90 : 2 = 4905$$.

Ta có $$S_2 = 10 + 15 + 20 + \dots + 95$$. Số các số hạng của tổng $$S_2$$ là $$(95 - 10) : 5 + 1 = 18$$ số hạng. Do đó $$S_2 = (95 + 10) \cdot 18 : 2 = 945$$.

Ta có $$S_3 = 18 + 27 + 36 + \dots + 99$$. Số các số hạng của tổng $$S_3$$ là $$(99 - 18) : 9 + 1 = 10$$ số hạng. Do đó $$S_3 = (99 + 18) \cdot 10 : 2 = 585$$.

Ta có $$S_4 = 45 + 90 = 135$$.

Do các số hạng chia hết cho cả $$5$$ và $$9$$ được tính $$2$$ lần trong tổng của $$S_2$$ và $$S_3$$ nên:

$$S = S_1 - (S_2 + S_3 - S_4) = 4905 - (945 + 585 - 135) = 3510.$$

Vậy tổng cần tìm là $$3510$$.

**Nhận xét.** Đây là bài toán không khó nhưng nhiều bạn quên không tính $$S_4$$ nên dẫn đến kết quả sai. Có nhiều bạn tham gia giải bài và có lời giải đúng: *Phan Thùy Trâm*, 7C, THCS Bạch Liêu, thị trấn Yên Thành; *Phan Hữu Cường*, *Nguyễn Gia Bảo*, 7B, *Trần Chí Đạt*, 8E, *Phạm Văn Đại*, 6D, THCS Đặng Thai Mai, TP. Vinh; *Trần Phương Mai*, 7B, THCS Hồ Xuân Hương, Quỳnh Lưu; *Lê Thị Khánh Hằng*, *Nguyễn Đức Học*, *Trần Thị Khánh Ly*, *Vũ Ánh Dương*, *Nguyễn Cảnh Nam Khánh*, *Hoàng Văn Hùng*, *Lê Thị Khánh Hằng*, 7D, *Nguyễn Danh Tiến Nam*, 8C, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Bạch Thái Sơn*, 7A1, THCS Vĩnh Yên, TP. Vĩnh Yên; *Đào Quang Minh*, *Đỗ Thành Nam*, 6A; *Dương Trung Quốc*, 6D; *Đỗ Thị Kiều Oanh*, 6A, THCS Lập Thạch, Lập Thạch, **Vĩnh Phúc**; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân; *Phạm Thị Thu Ngân*, 7C; *Trần Gia Huy*, 8C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Lê Hồng Hạnh*, 7A4, THCS Giấy Châu Phong, Phù Ninh; *Phạm Minh Châu*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Đoàn Nguyễn Vũ*, 6B, THCS Nguyễn Hiền, Nam Trực, **Nam Định**; *Chu Thanh Ngọc*, 7D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Hoàng Anh Khôi*, *Nguyễn Triết Khoa*, 7C, THCS Achimedes Academy, Q. Cầu Giấy, **Hà Nội**.

*Lê Đức Thuận*

### Bài 4(199)

**Đề bài.** Tìm số nguyên tố có hai chữ số, biết rằng nếu viết các chữ số của số đó theo thứ tự ngược lại ta cũng được một số nguyên tố và tổng của hai số này là một số có hai chữ số.

**Lời giải.** Số nguyên tố phải tìm có hai chữ số nên các chữ số của nó không thể là $$2, 3, 5, 6, 8$$ vì khi đó số viết ngược lại sẽ là hợp số. Một trong hai chữ số của nó cũng không thể là $$9$$ vì khi đó tổng của hai số sẽ là số có $$3$$ chữ số, trái với đề ra. Suy ra các chữ số của số nguyên tố phải tìm chỉ có thể là $$1, 3, 7$$.

- Nếu chữ số hàng chục là $$1$$, ta có các số nguyên tố $$13, 17$$. Viết ngược lại ta được $$31, 71$$ đều là các số nguyên tố, tổng của hai số tương ứng là $$44, 88$$ (thỏa mãn).
- Nếu chữ số hàng chục là $$3$$, ta có các số nguyên tố $$31, 37$$. Viết ngược lại ta được $$13, 73$$ đều là các số nguyên tố. Số $$37$$ bị loại vì $$37 + 73 = 110$$ là số có $$3$$ chữ số.
- Nếu chữ số hàng chục là $$7$$, ta có các số nguyên tố $$71, 73$$. Viết ngược lại ta được $$17, 37$$ đều là các số nguyên tố. Số $$73$$ bị loại vì $$73 + 37 = 110$$ là số có $$3$$ chữ số.

Vậy các số nguyên tố phải tìm là: $$13, 17, 31, 71$$.

**Nhận xét.** Có nhiều bạn tham gia giải bài. Các bạn sau đây có lời giải tốt: *Nguyễn Triết Khoa*, *Hoàng Anh Khôi*, 7C1, Archimedes Academy, Q. Cầu Giấy, **Hà Nội**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Phạm Minh Châu*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Trần Đức Quang*, 6B, *Phạm Thị Thu Ngân*, 7C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Lê Đức Thắng*, 6B, *Đỗ Thành Nam*, 6A, THCS Lập Thạch, Lập Thạch; *Dương Như Quỳnh*, 7A, THCS Lý Tự Trọng, Bình Xuyên, **Vĩnh Phúc**; *Phan Hữu Cường*, 7B, THCS Đặng Thai Mai, TP. Vinh; *Nguyễn Cảnh Nam Khánh*, 7D, THCS Lý Nhật Quang, Đô Lương; *Phan Thùy Trâm*, 7C, THCS Bạch Liêu, Yên Thành, **Nghệ An**.

*Cao Văn Dũng*

### Bài 5(199)

**Đề bài.** Tìm tất cả các số chính phương sao cho nếu đổi chỗ chữ số hàng chục và chữ số hàng đơn vị của số đó thì ta được một số chính phương khác số ban đầu.

**Lời giải.** Gọi số phải tìm là $$A = \overline{Xab}$$ với $$a, b$$ là hai chữ số khác nhau và $$X$$ là một số tự nhiên ($$X$$ có thể bằng $$0$$). Theo đề bài, ta có $$\overline{Xab} = x^2$$ và $$\overline{Xba} = y^2$$ (với $$x, y \in \mathbb{N}$$).

Không mất tính tổng quát, giả sử $$a > b$$. Vì $$a, b$$ là chữ số tận cùng của các số chính phương nên $$a, b \in \{0; 1; 4; 5; 6; 9\}$$. Ta xét các trường hợp của $$b$$:

- Nếu $$b = 0$$ thì $$x^2$$ chia hết cho $$2$$ và $$5$$ nên $$x$$ chia hết cho $$10$$. Suy ra $$\overline{Xa0} = x^2$$ chia hết cho $$100$$, dẫn đến $$a = 0$$ (loại vì $$a > b$$).
- Nếu $$b = 5$$ thì $$x^2 \vdots 5 \Rightarrow x \vdots 5 \Rightarrow \overline{Xa5} = x^2 \vdots 25 \Rightarrow \overline{a5} \vdots 25$$, suy ra $$a = 2$$ hoặc $$a = 7$$ (loại vì $$a \in \{0; 1; 4; 5; 6; 9\}$$).
- Nếu $$b = 4$$ thì $$x$$ chẵn nên $$\overline{Xa4} = x^2 \vdots 4 \Rightarrow \overline{a4} \vdots 4 \Rightarrow a$$ chẵn. Vì $$a > 4$$ nên $$a = 6$$. Khi đó $$y^2 = \overline{X46}$$ chẵn nhưng không chia hết cho $$4$$ (loại).
- Nếu $$b = 6$$ thì vì $$a > 6$$ nên $$a = 9$$. Ta có:

$$x^2 - y^2 = \overline{X96} - \overline{X69} = 27 \Rightarrow (x - y)(x + y) = 1 \cdot 27 = 3 \cdot 9.$$

Giải ra được $$x = 6$$ (loại vì $$6^2 = 36$$ không tận cùng bằng $$96$$) hoặc $$x = 14$$, suy ra $$A = 196$$ (thỏa mãn vì $$169 = 13^2$$).

- Nếu $$b = 1$$ thì $$a$$ phải là số chẵn (vì nếu $$a$$ lẻ thì $$x^2 = \overline{Xa1} \equiv \overline{a1} \equiv 10a + 1 \equiv 10(a - 1) + 11 \equiv 3 \pmod{4}$$, vô lí). Do đó $$a \in \{4; 6\}$$.
  - Với $$a = 4$$ thì $$y^2 = \overline{X14} \equiv 14 \equiv 2 \pmod{4}$$ (vô lí).
  - Với $$a = 6$$ thì:

$$x^2 - y^2 = \overline{X61} - \overline{X16} = 45 \Rightarrow (x - y)(x + y) = 1 \cdot 45 = 3 \cdot 15 = 5 \cdot 9.$$

Suy ra $$x \in \{23; 9; 7\}$$, thử lại đều không thỏa mãn.

Vậy chỉ có hai số thỏa mãn đề bài là $$169$$ và $$196$$.

**Nhận xét.** Có nhiều bạn gửi bài đến tòa soạn. Hầu hết các bạn đều có lời giải đúng. Các bạn sau có lời giải đúng, trình bày tốt: *Nguyễn Danh Tiến Nam*, 8C, THCS Lý Nhật Quang, Đô Lương; *Ngô Thị An Bình*, 8E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Trần Minh Khôi*, 9C, THCS Văn Lang, TP. Việt Trì; *Vũ Minh Đức*, *Tạ Đức Quý*, 7A3; *Nguyễn Phạm Thanh Nga*, *Hoàng Thị Yến Nhi*, *Hà Quang Tùng*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.

*Trịnh Hoài Dương*

### Bài 6(199)

**Đề bài.** Giải phương trình:

$$\frac{1}{\sqrt{x + 3}} + \frac{1}{\sqrt{3x + 1}} = \frac{2}{1 + \sqrt{x}}.$$

**Lời giải.** *(Dựa theo lời giải của bạn Lê Duy Anh, 9C1, THCS Archimedes Academy, Q. Cầu Giấy, Hà Nội).*

Điều kiện xác định: $$x \ge 0$$.

Thử trực tiếp thấy $$x = 1$$ là nghiệm của phương trình. Xét trường hợp $$x \ne 1$$.

Với mọi số thực $$a, b > 0$$, ta có $$2(a^2 + b^2) = (a + b)^2 + (a - b)^2 \ge (a + b)^2$$, suy ra:

$$\sqrt{a^2 + b^2} \ge \frac{a + b}{\sqrt{2}}. \qquad (1)$$

Áp dụng $$(1)$$, ta có:

$$\frac{1}{\sqrt{x + 3}} = \frac{1}{\sqrt{(x + 1) + 2}} \le \frac{\sqrt{2}}{\sqrt{x + 1} + \sqrt{2}} = \frac{\sqrt{2}(\sqrt{x + 1} - \sqrt{2})}{x - 1},$$

$$\frac{1}{\sqrt{3x + 1}} = \frac{1}{\sqrt{2x + (x + 1)}} \le \frac{\sqrt{2}}{\sqrt{2x} + \sqrt{x + 1}} = \frac{\sqrt{2}(\sqrt{2x} - \sqrt{x + 1})}{x - 1}.$$

Cộng vế theo vế hai bất đẳng thức trên, ta được:

$$\frac{1}{\sqrt{x + 3}} + \frac{1}{\sqrt{3x + 1}} \le \frac{\sqrt{2}(\sqrt{2x} - \sqrt{2})}{x - 1} = \frac{2(\sqrt{x} - 1)}{x - 1} = \frac{2}{\sqrt{x} + 1}. \qquad (2)$$

Đẳng thức ở $$(2)$$ xảy ra khi và chỉ khi $$\sqrt{x + 1} = \sqrt{2}$$ và $$\sqrt{2x} = \sqrt{x + 1} \Leftrightarrow x = 1$$ (loại vì đang xét $$x \ne 1$$).

Vậy phương trình đã cho có nghiệm duy nhất $$x = 1$$.

**Nhận xét.** Ta cũng có thể giải bài toán bằng bất đẳng thức AM-GM như sau:

$$\frac{1}{\sqrt{x + 3}} \le \frac{1}{2}\left(\frac{1}{2} + \frac{2}{x + 3}\right), \qquad \frac{\sqrt{x}}{\sqrt{x + 3}} \le \frac{1}{2}\left(\frac{x}{x + 1} + \frac{x + 1}{x + 3}\right)$$

$$\Rightarrow \frac{1 + \sqrt{x}}{\sqrt{x + 3}} \le \frac{1}{2}\left(\frac{x}{x + 1} + \frac{3}{2}\right).$$

Tương tự:

$$\frac{1}{\sqrt{3x + 1}} \le \frac{1}{2}\left(\frac{1}{x + 1} + \frac{x + 1}{3x + 1}\right), \qquad \frac{\sqrt{x}}{\sqrt{3x + 1}} \le \frac{1}{2}\left(\frac{1}{2} + \frac{2x}{3x + 1}\right)$$

$$\Rightarrow \frac{1 + \sqrt{x}}{\sqrt{3x + 1}} \le \frac{1}{2}\left(\frac{3}{2} + \frac{1}{x + 1}\right).$$

Cộng hai bất đẳng thức lại, ta có $$(1 + \sqrt{x})\left(\frac{1}{\sqrt{x + 3}} + \frac{1}{\sqrt{3x + 1}}\right) \le 2$$, từ đó suy ra nghiệm duy nhất $$x = 1$$.

Ngoài bạn *Lê Duy Anh*, các bạn sau cũng có lời giải tốt: *Trần Trọng Trung*, 8A4, THCS Thanh Xuân, Q. Thanh Xuân, **Hà Nội**; *Trần Quang Đạt*, *Triệu Hoàng Ánh Dương*, *Trần Thị Yến Khanh*, *Hà Quang Tùng*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.

*Võ Quốc Bá Cẩn*

### Bài 7(199)

**Đề bài.** Cho các số thực $$x, y, z$$ thỏa mãn $$0 \le x, y, z \le 1$$. Tìm giá trị lớn nhất của biểu thức:

$$P = \sqrt{\frac{x}{1 + yz}} + \sqrt{\frac{y}{1 + xz}} + \frac{z}{2 + 2xy}.$$

**Lời giải.** Áp dụng bất đẳng thức AM-GM, ta có:

$$P \le \frac{1}{2}\left(1 + \frac{x}{1 + yz}\right) + \frac{1}{2}\left(1 + \frac{y}{1 + xz}\right) + \frac{z}{2 + 2xy}$$

$$\Rightarrow 2P - 2 \le \frac{x}{1 + yz} + \frac{y}{1 + xz} + \frac{z}{1 + xy}.$$

Vì $$0 \le x, y, z \le 1$$ nên $$1 + yz \ge x$$, $$1 + xz \ge y$$, $$1 + xy \ge z$$, do đó:

$$2P - 2 \le \frac{2x}{1 + yz + x} + \frac{2y}{1 + xz + y} + \frac{2z}{1 + xy + z}.$$

Mặt khác, từ $$(1 - x)(1 - y) \ge 0$$ ta có $$1 + xy \ge x + y$$. Tương tự, $$1 + yz \ge y + z$$ và $$1 + zx \ge z + x$$. Suy ra:

$$2P - 2 \le \frac{2x}{x + y + z} + \frac{2y}{x + y + z} + \frac{2z}{x + y + z} = 2 \Rightarrow P \le 2.$$

Vậy giá trị lớn nhất của $$P$$ là $$2$$, đạt được khi chẳng hạn $$x = y = 1, z = 0$$.

**Nhận xét.** Bài toán bất đẳng thức trên thuộc dạng cơ bản, không quá khó. Các bạn sau có lời giải tốt: *Trần Quang Đạt*; *Hà Quang Tùng*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Bùi Hà Linh*, 9D; *Nguyễn Quốc Bảo Long*, 9C, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Đặng Vũ Cường*, 9A5, THCS Cầu Giấy, Q. Cầu Giấy; *Phạm Duy Nguyên Lâm*, 8A1; *Trần Trọng Trung*, 8A4, THCS Thanh Xuân, Q. Thanh Xuân, **Hà Nội**.

*Nguyễn Quang Tuấn*

### Bài 8(199)

**Đề bài.** Cho tam giác nhọn $$ABC$$ với hai đường cao $$BD$$ và $$CE$$ cắt nhau tại $$H$$. Gọi $$M, N$$ thứ tự là trung điểm của $$BC, DE$$. Chứng minh rằng:

$$\frac{2MN}{AH} = \frac{BC}{DE} - \frac{DE}{BC}.$$

<figure class="ttt-figure">
  <img src="/public/ttt/202/figures/cont-19-fig1.svg" alt="Tam giác nhọn ABC với hai đường cao BD, CE cắt nhau tại H và M, N là trung điểm BC, DE">
  <figcaption>Hình vẽ minh họa Bài 8(199): tam giác nhọn \(ABC\) với hai đường cao \(BD, CE\) cắt nhau tại \(H\).</figcaption>
</figure>

**Lời giải.** Trong hai tam giác vuông $$BDC$$ và $$BEC$$ có chung cạnh huyền $$BC$$ và $$M$$ là trung điểm của $$BC$$, ta có $$MD = \frac{BC}{2} = ME$$. Suy ra tam giác $$MDE$$ cân tại $$M$$, do đó $$MN \perp DE$$.

Ta có:

$$\frac{BC}{DE} - \frac{DE}{BC} = \frac{BC^2 - DE^2}{DE \cdot BC} = \frac{4MD^2 - 4ND^2}{DE \cdot 2MD} = \frac{2MN^2}{DE \cdot MD}. \qquad (1)$$

Mặt khác, dễ dàng chứng minh được $$\triangle MND \sim \triangle CEA$$ (g.g) và $$\triangle DEC \sim \triangle HAC$$ (g.g). Do đó:

$$\frac{MN}{MD} = \frac{CE}{CA} = \frac{DE}{AH}. \qquad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra:

$$\frac{BC}{DE} - \frac{DE}{BC} = 2 \cdot \frac{DE}{AH} \cdot \frac{MN}{DE} = \frac{2MN}{AH}.$$

Đó là điều phải chứng minh.

**Nhận xét.** Bài toán này có thể tổng quát cho một tứ giác nội tiếp bất kì. Các bạn sau đây có lời giải ngắn gọn, trình bày xúc tích và không dùng lượng giác: *Bùi Hà Linh*, 9D; *Ngô Thị An Bình*, 8E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Nguyễn Tuấn Dương*, 9D5, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**; *Trần Minh Khôi*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**.

*Trần Quang Hùng*
