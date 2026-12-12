---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 147+148)"
slug: "12-ket-qua-giai-toan-qua-thu"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung, Hồ Quang Vinh, Nguyễn Anh Dũng, Cao Văn Dũng, Trịnh Hoài Dương, Nguyễn Minh Hà"
issue: 151
month: 9
year: 2015
magazine_pages: "12–15"
lang: vi
permalink: /ttt/151/12-ket-qua-giai-toan-qua-thu/
---

## Bài 1 (147+148)

Cho

$$
A = \frac{2015}{2014^2 + 1} + \frac{2015}{2014^2 + 2} + \dots + \frac{2015}{2014^2 + 2014}.
$$

Chứng minh rằng $$A$$ không phải là số nguyên dương.

**Lời giải.** Tổng $$A$$ có $$2014$$ số hạng và

$$
\frac{2015}{2014^2 + 1} > \frac{2015}{2014^2 + 2} > \dots > \frac{2015}{2014^2 + 2014}.
$$

Do đó

$$
A = \frac{2015}{2014^2 + 1} + \frac{2015}{2014^2 + 2} + \dots + \frac{2015}{2014^2 + 2014}
$$

$$
> \frac{2015}{2014^2 + 2014} \times 2014 = \frac{2015 \cdot 2014}{2014(2014 + 1)} = \frac{2015 \cdot 2014}{2014 \cdot 2015} = 1. \quad (1)
$$

Ta lại có

$$
A < \frac{2015}{2014^2 + 1} \times 2014 = \frac{2015 \cdot 2014}{2014^2 + 1}
$$

$$
= \frac{(2014 + 1)2014}{2014^2 + 1} = \frac{2014^2 + 2014}{2014^2 + 1} = \frac{2014^2 + 1 + 2013}{2014^2 + 1} = 1 + \frac{2013}{2014^2 + 1} < 2. \quad (2)
$$

Từ $$(1)$$ và $$(2)$$ suy ra $$1 < A < 2$$.

Vậy $$A$$ không phải là số nguyên dương.

**Nhận xét.** Đây là một bài toán không quá xa lạ với các em lớp 6 nên rất nhiều em giải đúng. Một số trường có rất nhiều học sinh tham gia giải toán, điều này đã chứng tỏ phong trào học toán tại các trường này rất tốt và các thầy cô đã quan tâm hướng dẫn, động viên các em đọc báo toán, điều đó kích thích được tư duy sáng tạo, độc lập suy nghĩ của các em. Là một biện pháp tốt nhất để có thể trở thành một học sinh giỏi toán. Xin chúc mừng các em: *Nguyễn Trình Tuấn Đạt, Nguyễn Sỹ Trọng, Nguyễn Sỹ Quyền, Trần Thị Minh Nguyệt, Hoàng Thị Ngọc Trâm, Hoàng Mạnh Nghĩa, Trần Văn Đại, Võ Văn Tài, Nguyễn Thị Hương Giang, Phạm Công Tú, Lê Đình Thành*, 6D, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Thị Mai Trang, Chu Tuấn Nghĩa, Hồ Thị Huyền Trang, Võ Khánh Ly, Thái Phương Thảo A, Phan Thị Thảo Ngân, Phan Thị Lê Vi*, 7C, Trường THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Hoàng Thu Ngân, Đinh Thị Huyền Trang*, 7A, THCS Nam Cao, Lý Nhân, **Hà Nam**; *Nguyễn Chí Công*, 6A3, *Nguyễn Trung Kiên, Nguyễn Tùng Lâm, Tạ Phương Chi, Nguyễn Thu Huyền, Nguyễn Hữu Trung Kiên, Nguyễn Thùy Dương*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.

*PHÙNG KIM DUNG*

## Bài 2 (147+148)

Cho hai số nguyên dương $$a, b$$ thỏa mãn $$\text{ƯCLN}(a, b) + \text{BCNN}(a, b) = a + b$$ và $$a \ge b$$. Chứng minh rằng $$a$$ chia hết cho $$b$$.

**Lời giải.** *(Theo bạn Đặng Thị Thanh Phúc, 6G, THCS Lương Thế Vinh, Tuy Hòa, Phú Yên)*

Giả sử $$d = \text{ƯCLN}(a, b)$$; $$M = \text{BCNN}(a, b)$$, $$(d, M \in \mathbb{N}^*)$$.

Khi đó $$a = dx$$, $$b = dy$$ $$(x, y \in \mathbb{N}^*)$$. Có hai trường hợp xảy ra:

- **TH1.** $$a = b$$ thì $$a \vdots b$$.
- **TH2.** $$a > b$$ thì $$dx > dy \Rightarrow x > y \ge 1$$.

Ta có $$ab = dM$$ nên $$dxdy = dM$$, từ đó $$M = dxy$$.

Suy ra $$a + b = \text{ƯCLN}(a, b) + \text{BCNN}(a, b) = d + M = d + dxy = d(1 + xy)$$.

Mặt khác $$a + b = d(x + y)$$, suy ra

$$
1 + xy = x + y \Rightarrow y(x - 1) = x - 1 \Rightarrow y = 1 \quad (\text{vì } y \in \mathbb{N}^*, x > 1).
$$

Từ đó $$d = b$$, suy ra $$a \vdots b$$.

Vậy ta luôn có $$a \vdots b$$.

**Nhận xét.** Tất cả các lời giải gửi đến tòa soạn đều đúng. Ngoài bạn Phúc, các bạn sau cũng có lời giải đúng: *Nguyễn Minh Đức*, 7A1, THCS Nhân Chính, Thanh Xuân; *Đinh Hoàng Nhật Minh*, 7A5, THCS Cầu Giấy, Cầu Giấy, **Hà Nội**; *Nguyễn Bình Nguyên*, 6D10, THCS Trần Phú, Lê Chân, **Hải Phòng**; *Trần Việt An*, 6A, THCS Nguyễn Cao, Quế Võ, **Bắc Ninh**; *Lê Ngọc Hoa*, 7E1, THCS Vĩnh Tường, Vĩnh Tường; *Lê Hồng Nhung*, 6A, THCS Vĩnh Yên, TP. Vĩnh Yên; *Triệu Phương Uyên, Trương Diệu Linh*, 6A, THCS Lý Tự Trọng, Bình Xuyên, **Vĩnh Phúc**; *Bùi Thị Quỳnh*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Thị Thùy Linh*, 6B, THCS Hồ Xuân Hương, Quỳnh Lưu; *Hoàng Minh Thi*, 6A, THCS Cao Xuân Huy, Diễn Châu, **Nghệ An**; *Nguyễn Hoàng Oanh*, 7A7, THCS Thốt Nốt, Thốt Nốt, **Cần Thơ**.

*HỒ QUANG VINH*

## Bài 3 (147+148)

Tìm $$a, b$$ và $$c$$, biết rằng tập nghiệm của phương trình $$x^5 + 2x^4 + ax^2 + bx + c = 0$$ là $$S = \{1; -1\}$$.

**Lời giải.** Vì $$x = 1$$ và $$x = -1$$ là nghiệm của phương trình nên ta có

$$
\begin{cases} a + b + c + 3 = 0 \\ a - b + c + 1 = 0 \end{cases} \Leftrightarrow \begin{cases} a + c = -2 \\ b = -1 \end{cases} \Leftrightarrow \begin{cases} c = -a - 2 \\ b = -1 \end{cases}
$$

Thay vào phương trình trong đầu bài, ta được

$$
x^5 + 2x^4 + ax^2 - x - a - 2 = 0
$$

$$
\Leftrightarrow (x^2 - 1)(x^3 + 2x^2 + x + a + 2) = 0
$$

$$
\Leftrightarrow \left[\begin{array}{l} x = \pm 1 \\ x^3 + 2x^2 + x + a + 2 = 0. \quad (1) \end{array}\right.
$$

Vì $$(1)$$ là phương trình bậc ba, luôn có ít nhất một nghiệm thực nên nghiệm đó chỉ có thể là $$x = 1$$ hoặc $$x = -1$$.

- **TH1.** Phương trình $$(1)$$ có nghiệm $$x = 1 \Rightarrow a = -6 \Rightarrow c = 4$$.

  Với $$a = -6$$, ta có $$(1)$$ trở thành

  $$
  x^3 + 2x^2 + x - 4 = 0 \Leftrightarrow (x - 1)(x^2 + 3x + 4) = 0 \Leftrightarrow \left[\begin{array}{l} x = 1 \\ x^2 + 3x + 4 = 0 \end{array}\right.
  $$

  Vì phương trình $$x^2 + 3x + 4 = 0$$ vô nghiệm nên phương trình đã cho với $$(a, b, c) = (-6, -1, 4)$$ có tập hợp nghiệm là $$S = \{-1; 1\}$$ (thỏa mãn).

- **TH2.** Phương trình $$(1)$$ có nghiệm $$x = -1 \Rightarrow a = -2 \Rightarrow c = 0$$.

  Với $$a = -2$$, ta có $$(1)$$ trở thành

  $$
  x^3 + 2x^2 + x = 0 \Leftrightarrow x(x + 1)^2 = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \\ x = -1 \end{array}\right.
  $$

  Phương trình đã cho có tập hợp nghiệm là $$S = \{-1; 0; 1\}$$ (không thỏa mãn).

Vậy $$(a, b, c) = (-6, -1, 4)$$.

**Nhận xét.** Rất nhiều bạn, sau khi thấy phương trình đã cho có nghiệm $$x = \pm 1$$, suy ra

$$
\begin{cases} c = -a - 2 \\ b = -1 \end{cases}
$$

đã coi đó là kết quả cần tìm của bài toán. Điều đó là không đúng vì ngoài hai nghiệm trên, phương trình $$(1)$$ có thể còn nghiệm khác $$\pm 1$$. Khi đó bài toán không thỏa mãn.

Một số bạn khác lại cho rằng phương trình $$(1)$$ có tập hợp nghiệm là $$S = \{\pm 1\}$$. Điều đó cũng không đúng. Lưu ý rằng, bài toán thỏa mãn khi phương trình $$(1)$$ có nghiệm là $$x = 1$$ hoặc $$x = -1$$ và ngoài ra không có nghiệm nào khác. Vì vậy phải xét hai trường hợp như lời giải trên.

Các bạn sau đây có bài giải tốt: *Nguyễn Văn Hùng*, 8D, THCS Nhữ Bá Sỹ, Hoằng Hóa; *Đặng Quang Anh*, 9A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**; *Đinh Hoàng Nhật Minh*, 7A5, THCS Cầu Giấy, Cầu Giấy, **Hà Nội**; *Đinh Thị Hồng Nhung*, 9A1, THCS Lê Danh Phương, Hưng Hà, **Thái Bình**; *Tạ Phương Chi*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.

*NGUYỄN ANH DŨNG*

## Bài 4 (147+148)

Cho $$x, y$$ là các số thực dương thỏa mãn $$x + y \le xy$$. Tìm giá trị lớn nhất của biểu thức

$$
M = \frac{1}{5x^2 + 7y^2} + \frac{1}{5y^2 + 7x^2}.
$$

**Lời giải.** Từ giả thiết ta có

$$
0 < x + y \le xy \le \frac{(x + y)^2}{4} \Rightarrow 4 \le x + y \le xy.
$$

Ta biến đổi

$$
M = \frac{1}{5x^2 + 7y^2} + \frac{1}{7x^2 + 5y^2} = \frac{12(x^2 + y^2)}{(5x^2 + 7y^2)(7x^2 + 5y^2)} = \frac{12(x^2 + y^2)}{35(x^2 + y^2)^2 + 4x^2y^2}.
$$

Áp dụng bất đẳng thức AM-GM ta có

$$
M = \frac{12}{34(x^2 + y^2) + \left[(x^2 + y^2) + \dfrac{4x^2y^2}{x^2 + y^2}\right]} \le \frac{12}{34 \cdot 2xy + 4xy} = \frac{12}{72xy} = \frac{1}{6xy} \le \frac{1}{24}.
$$

Vậy $$\max M = \frac{1}{24}$$ khi $$x = y = 2$$.

**Nhận xét.** Có rất nhiều bạn tham gia giải bài. Hầu hết các bạn đều giải đúng, một số bạn có lời giải còn dài dòng, có nhiều bạn làm bài *giống nhau*. Những bạn sau đây có lời giải đúng: *Ngô Thị Huế*, 9A, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Vũ Việt Anh*, 9A1, THCS Hồng Bàng, Hồng Bàng, **Hải Phòng**; *Đinh Thị Hồng Nhung*, 9A1, THCS Lê Danh Phương, Hưng Hà, **Thái Bình**; *Võ Nguyễn Đan Phương*, 8A3, THCS Thị Trấn Phù Mỹ, Phù Mỹ, **Bình Định**; *Đặng Quang Anh*, 9A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**; *Nguyễn Sơn Lâm*, 8A4, THCS Giấy Phong Châu, Phù Ninh; *Hà Ngọc Khang*, 8B, THCS Thanh Hà, Thanh Ba, **Phú Thọ**.

*CAO VĂN DŨNG*

## Bài 5 (147+148)

Tìm các chữ số $$a, b, c, d$$ biết

$$
\overline{aa\dots abb\dots bcc\dots c} + 1 = (\overline{dd\dots d} + 1)^3,
$$

biết rằng số lần xuất hiện các chữ số $$a, b, c$$ và $$d$$ trong biểu thức trên bằng nhau.

**Lời giải.** Gọi số lần xuất hiện mỗi chữ số $$a, b, c$$ và $$d$$ trong biểu thức là $$n$$ (với $$n$$ là số nguyên dương).

- **TH1.** Nếu $$n = 1$$, ta có $$\overline{abc} + 1 = (d + 1)^3$$.

  Vì $$101 \le (d + 1)^3 \le 1000$$ nên $$4 \le d \le 9$$.

  Cho $$d$$ lần lượt nhận các giá trị $$4, 5, 6, 7, 8$$ và $$9$$ ta được các số $$\overline{abc}$$ tương ứng là $$124, 215, 342, 511, 728$$ và $$999$$ (thỏa mãn).

- **TH2.** Nếu $$n = 2$$, ta có $$\overline{aabbcc} + 1 = (\overline{dd} + 1)^3$$.

  Vì $$100001 \le (\overline{dd} + 1)^3 \le 1000000$$ nên $$5 \le d \le 9$$.

  Cho $$d$$ lần lượt nhận các giá trị $$5, 6, 7, 8$$ và $$9$$ thì chỉ có $$d = 9$$ thỏa mãn. Khi đó $$a = b = c = 9$$.

- **TH3.** Nếu $$n \ge 3$$, đặt $$x = \underbrace{111\dots 1}_{n} \Rightarrow 9x + 1 = 10^n$$.

  Suy ra

  $$
  ax \cdot 10^{2n} + bx \cdot 10^n + cx + 1 = d^3x^3 + 3d^2x^2 + 3dx + 1
  $$

  $$
  \Leftrightarrow ax(9x + 1)^2 + bx(9x + 1) + cx = d^3x^3 + 3d^2x^2 + 3dx
  $$

  $$
  \Leftrightarrow \left[81ax^2 + (18a + 9b)x\right] - (d^3x^2 + 3d^2x) = 3d - (a + b + c). \quad (1)
  $$

  Do đó $$3d - (a + b + c) \vdots x$$.

  Mà $$x \ge 111$$, $$-24 \le 3d - (a + b + c) \le 26$$ nên $$3d - (a + b + c) = 0$$. $$(2)$$

  Tiếp tục lập luận tương tự ta có

  $$
  3d^2 - (18a + 9b) = 0 \quad (3) \qquad \text{và} \qquad d^3 - 81a = 0. \quad (4)
  $$

  Từ $$(4)$$, suy ra $$d^3 \vdots 81$$.

  Mà $$d$$ là chữ số khác $$0$$ nên $$d = 9$$.

  Thay $$d = 9$$ vào $$(4)$$ ta được $$a = 9$$. Thay $$a = d = 9$$ vào $$(3)$$ ta được $$b = 9$$.

Vậy các bộ số $$(a; b; c; d)$$ là $$(1; 2; 4; 4)$$, $$(2; 1; 5; 5)$$, $$(3; 4; 2; 6)$$, $$(5; 1; 1; 7)$$, $$(7; 2; 8; 8)$$ khi mỗi chữ số $$a, b, c, d$$ xuất hiện một lần và $$(9; 9; 9; 9)$$ khi mỗi chữ số $$a, b, c, d$$ xuất hiện $$n$$ lần với $$n$$ là số nguyên dương tùy ý.

**Nhận xét.** Có nhiều bạn gửi bài đến tòa soạn, tuy nhiên hầu hết các bạn giải sai do sử dụng đồng nhất hệ số vì ngộ nhận đẳng thức đã cho đúng với mọi giá trị của $$n$$. Ở TH3, ta có thể giải bằng cách cho $$d$$ lần lượt nhận các giá trị $$1, 2, 3, \dots, 9$$ sau đó tìm 2 hoặc 3 chữ số tận cùng của số $$(\overline{dd\dots d} + 1)^3 - 1$$ để loại các trường hợp kết quả không có dạng $$\overline{aa\dots abb\dots bcc\dots c}$$.

Các bạn sau có lời giải tốt: *Đinh Vũ Tùng Lâm*, 7A2, THCS Cầu Giấy, Cầu Giấy, **Hà Nội**; *Lê Ngọc Hoa*, 7E1, *Bùi Anh Vũ*, 8B, THCS Vĩnh Tường, Vĩnh Tường; *Phạm Thu Bắc*, 8A4, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**.

*TRỊNH HOÀI DƯƠNG*

## Bài 6 (147+148)

Cho tam giác $$ABC$$ nội tiếp đường tròn tâm $$O$$, $$G$$ là trọng tâm. Tiếp tuyến tại $$B$$ của $$(O)$$ cắt $$CG$$ tại $$M$$. Tiếp tuyến tại $$C$$ của $$(O)$$ cắt $$BG$$ tại $$N$$. Chứng minh rằng $$\widehat{MAB} = \widehat{NAC}$$.

**Lời giải.** *(Theo bạn Đặng Quang Anh, 9A, THCS Nguyễn Chích, Đông Sơn, Thanh Hóa)*

<figure class="ttt-figure"><img src="/public/ttt/151/figures/p14-fig1.svg" alt="Hình vẽ Bài 6 Kết quả Giải toán qua thư số 147+148"><figcaption>Hình minh họa Bài 6 với tam giác \(ABC\) nội tiếp \((O)\), trọng tâm \(G\), hai tiếp tuyến \(BM, CN\) và các điểm phụ \(P, Q, X, Y, Z, T\)</figcaption></figure>

Gọi $$X, Y$$ theo thứ tự là giao điểm của $$CN, AN$$ và đường thẳng qua $$B$$ song song với $$AC$$; $$Z, T$$ theo thứ tự là giao điểm của $$BM, AM$$ và đường thẳng qua $$C$$ song song với $$AB$$; $$P, Q$$ theo thứ tự là giao điểm của $$AB$$ với $$CG$$, $$AC$$ với $$BG$$.

Vì $$BA \parallel CZ$$ và $$BZ$$ tiếp xúc với $$(O)$$ nên $$\widehat{ABC} = \widehat{BCZ}$$, $$\widehat{BAC} = \widehat{CBZ}$$.

Do đó $$\triangle ABC \sim \triangle BCZ$$ (g.g), suy ra

$$
AB \cdot CZ = \frac{AB}{BC} \cdot \frac{CZ}{BC} \cdot BC^2 = \frac{BC}{CZ} \cdot \frac{CZ}{BC} \cdot BC^2 = BC^2.
$$

Tương tự $$AC \cdot BX = CB^2$$.

Do đó $$AB \cdot CZ = AC \cdot BX \Rightarrow \frac{BA}{CA} = \frac{BX}{CZ}.$$ $$(1)$$

Vì $$XY \parallel CA$$; $$ZT \parallel BA$$; $$QA = QC$$; $$PA = PB$$ nên

$$
\frac{BX}{CZ} = \frac{BX}{BY} \cdot \frac{CT}{CZ} \cdot \frac{BY}{CT} = \frac{QC}{QA} \cdot \frac{PA}{PB} \cdot \frac{BY}{CT} = 1 \cdot 1 \cdot \frac{BY}{CT} = \frac{BY}{CT}. \quad (2)
$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\frac{BA}{CA} = \frac{BY}{CT}.$$ $$(3)$$

Vì $$BY \parallel AC$$; $$CT \parallel AB$$ nên $$\widehat{ABY} = \widehat{BAC} = \widehat{ACT}.$$ $$(4)$$

Từ $$(3)$$ và $$(4)$$ suy ra $$\triangle ABY \sim \triangle ACT$$ (c.g.c).

Từ đó, chú ý rằng $$\widehat{MAY} = \widehat{NAT}$$, suy ra

$$
\widehat{MAB} = \widehat{YAB} - \widehat{MAY} = \widehat{TAC} - \widehat{NAT} = \widehat{NAC}.
$$

**Nhận xét.** Chỉ có bạn *Đặng Quang Anh* tham gia giải bài toán trên. Bạn *Đặng Quang Anh* còn đưa ra nhận xét: *Có thể mở rộng bài toán trên bằng cách thay giả thiết $$G$$ là trọng tâm của tam giác $$ABC$$ bởi giả thiết $$G$$ nằm trên trung tuyến xuất phát từ $$A$$ của tam giác $$ABC$$.*

*NGUYỄN MINH HÀ*

## Được thưởng kì này — Thi giải toán qua thư

*(Đăng tại trang 15)*

*Đặng Quang Anh*, 9A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**; *Đinh Thị Hồng Nhung*, 9A1, THCS Lê Danh Phương, Hưng Hà, **Thái Bình**; *Lê Ngọc Hoa*, 7E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Đinh Vũ Tùng Lâm*, 7A2, THCS Cầu Giấy, Cầu Giấy, **Hà Nội**; *Võ Nguyễn Đan Phương*, 8A3, THCS Thị Trấn Phù Mỹ, Phù Mỹ, **Bình Định**; *Hoàng Thu Ngân*, 7A, THCS Nam Cao, Lý Nhân, **Hà Nam**; *Nguyễn Trình Tuấn Đạt*, 6D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Trần Việt An*, 6A, THCS Nguyễn Cao, Quế Võ, **Bắc Ninh**; *Nguyễn Hoàng Oanh*, 7A7, THCS Thốt Nốt, Thốt Nốt, **Cần Thơ**; *Vũ Việt Anh*, 9A1, THCS Hồng Bàng, Hồng Bàng, **Hải Phòng**.

> **Thông báo từ HOCMAI:** Từ số tháng 9 năm 2015, Công ty Cổ phần Dịch vụ Giáo dục Việt Nam sẽ tặng các khóa học trực tuyến trên website: *hocmai.vn* cho các bạn học sinh được thưởng trong các chuyên mục và các bạn học sinh được khen trong chuyên mục Kết quả thi giải toán qua thư. Các bạn học sinh sau khi nhận được mã cung cấp thì đăng kí tại địa chỉ: *thcs.hocmai.vn/toantuoitho* (Xin liên hệ SĐT 0966464644 để được giải đáp).
