---
layout: ttt_article
title: "Kết quả Giải toán qua thư (Kì 207)"
issue: "209-210"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung; Cao Văn Dũng"
pages: "32"
order: 320
---

**Bài 1(207).** Tìm các số nguyên tố $$x, y, z$$ thỏa mãn $$x^y = z - 1$$.

**Lời giải.** Ta có $$x^y = z - 1 \Leftrightarrow x^y + 1 = z$$.

Vì $$x, y, z$$ là các số nguyên tố nên $$x \ge 2, y \ge 2$$ và $$z \ge 5$$.

Do đó $$z$$ là số nguyên tố lẻ nên $$x^y$$ là số chẵn. Suy ra $$x = 2$$, khi đó $$z = 2^y + 1$$.

Nếu $$y$$ lẻ thì giả sử $$y = 2k + 1$$ ($$k \in \mathbb{N}$$), ta có

$$
z = 2^y + 1 = 2^{2k+1} + 1 = 2 \cdot 4^k + 1 = 2 \cdot [\text{BS}(3) + 1] + 1 = \text{BS}(3)
$$

nên $$z \vdots 3$$, vô lí vì $$z$$ là số nguyên tố lớn hơn $$3$$.

Do đó $$y$$ chẵn, suy ra $$y = 2$$, khi đó $$z = 2^2 + 1 = 5$$.

Vậy các số cần tìm là $$x = y = 2, z = 5$$.

**Nhận xét.** Đây là một bài toán hay, không dễ, sử dụng kiến thức lớp 6. Có nhiều bạn tham gia giải và đa số giải đúng. Xin khen một số bạn trình bày gọn gàng, sạch sẽ: *Lê Ngọc Xuân Thơ*, 6A3, *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Hán Duy Anh, Phùng Thu Thủy*, 6A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân; *Phạm Thị Thu Ngân*, 7C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Lê Thị Khánh Hằng, Nguyễn Kim Mạnh*, 7D, THCS Lý Nhật Quang, Đô Lương; *Phan Thùy Trâm*, 7C, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Hoàng Thanh Hoa*, 6D, *Chu Thanh Ngọc*, 7D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**.

**PHÙNG KIM DUNG**

**Bài 2(207).** Có bao nhiêu số tự nhiên có 6 chữ số dạng $$\overline{abccba}$$ chia hết cho $$7$$, trong đó $$a, b, c$$ là các chữ số thỏa mãn $$0 \le b \le 9, 0 \le c \le 9$$ và $$0 < a \le 9$$.

**Lời giải.** Ta có

$$
\overline{abccba} = 100001a + 10010b + 1100c = 7(14286a + 1430b + 157c) - (a - c).
$$

- Khi $$a - c = -7$$ ta có 2 cặp $$(a, c)$$ thỏa mãn là $$(1; 8)$$ và $$(2; 9)$$.
- Khi $$a = c$$ ta có 9 cặp $$(a, c)$$ thỏa mãn.
- Khi $$a - c = 7$$ ta có 3 cặp $$(a, c)$$ thỏa mãn là $$(7; 0); (8; 1)$$ và $$(9; 2)$$.

Vậy có tất cả $$2 + 9 + 3 = 14$$ cặp $$(a, c)$$ thỏa mãn.

Mặt khác ta có 10 cách chọn số $$b$$.

Do đó có tất cả $$14 \cdot 10 = 140$$ số thỏa mãn đề bài.

**Nhận xét.** Có rất nhiều bạn tham gia giải bài, hầu hết các lời giải gửi đến đều đúng. Các bạn đây có lời giải tốt: *Nguyễn Duy Thành, Nguyễn Huy Hoàng*, 6A2, THCS Yên Lạc, Yên Lạc; *Dương Trung Quốc*, 6D, THCS Lập Thạch, Lập Thạch, **Vĩnh Phúc**; *Nguyễn Hải Triều*, 6B, *Nguyễn Sĩ Bách*, 7D, THCS Lý Nhật Quang, Đô Lương; *Phan Quang Triết, Phan Hữu Cường, Nguyễn Gia Bảo*, 7B, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Trần Minh Hoàng, Võ Trọng Khải*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Phạm Đăng Việt Bách*, 6C4, THCS Archimedes Academy, Q. Cầu Giấy, *Nguyễn Hoàng Nhật Nam*, 6A12, THCS Vinschool Times City, Q. Hai Bà Trưng, **Hà Nội**.

**CAO VĂN DŨNG**

**Bài 3(207).** Anh Thọ là một vận động viên chơi cờ tướng. Để luyện tập điều độ, mỗi ngày anh chơi ít nhất 1 ván, mỗi tuần anh chơi không quá 13 ván. Chứng minh rằng tồn *(xem tiếp trang sau)*

tại một số ngày liên tiếp anh chơi tổng số $$20$$ ván.

**Lời giải.** Gọi số ván cờ anh Thọ chơi ngày thứ nhất, thứ hai,..., thứ hai mươi lần lượt là $$a_1, a_2, \dots, a_{20}$$.

Xét $$20$$ tổng:

$$\begin{aligned}
S_1 &= a_1, \\
S_2 &= a_1 + a_2, \\
S_3 &= a_1 + a_2 + a_3, \\
&\dots \\
S_{20} &= a_1 + a_2 + \dots + a_{20}.
\end{aligned}$$

Vì trong $$20$$ ngày anh chơi không quá $$3 \cdot 13 = 39$$ ván nên ta có

$$1 \le S_1 < S_2 < S_3 < \dots < S_{20} \le 39.$$

- Nếu trong $$20$$ tổng ấy, có một tổng chia hết cho $$20$$ thì giá trị đó bằng $$20$$, bài toán được giải xong.
- Nếu trong $$20$$ tổng ấy không tồn tại tổng nào chia hết cho $$20$$ thì theo nguyên lí Dirichlet tồn tại hai tổng có cùng số dư khi chia cho $$20$$, chẳng hạn hai tổng đó là $$S_m$$ và $$S_n$$ ($$1 \le m < n \le 20$$).

Khi đó $$S_n - S_m \mathrel{\vdots} 20 \Rightarrow S_n - S_m = 20$$.

Suy ra $$a_{m+1} + a_{m+2} + \dots + a_n = 20$$ (đpcm).

**Nhận xét.** Đa số các bạn tham gia giải đúng bài này. Các bạn sau có lời giải ngắn gọn và trình bày sạch đẹp: *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Trần Bảo Ngọc*, 6A, THCS Hoàng Xuân Hãn, Đức Thọ; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Phan Thùy Trâm*, 7C, THCS Bạch Liêu, Yên Thành; *Nguyễn Hải Triều*, 6B, *Lê Văn Quang Hiếu*, 7D, THCS Lý Nhật Quang, Đô Lương; *Phùng Khánh Linh*, 7A1, THCS Nghi Hương, TX. Cửa Lò; *Phan Hữu Cường*, 7B, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Huy Hoàng Sơn, Nguyễn Minh Huy, Hán Duy Anh, Nguyễn Duy Thành, Nguyễn Quang Khải*, 6A2, *Nguyễn Trung Kiên*, 7A1, *Nguyễn Trung Hiếu*, 7A3, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**.

**TRỊNH HOÀI DƯƠNG**

### Bài 4(207)

**Đề bài.** Cho tam giác $$ABC$$ vuông tại $$A$$ có $$\widehat{ABC} = 60^\circ$$. Trên cạnh $$BC$$ lấy điểm $$D$$ sao cho $$AB + BD = AC + CD$$. Tia phân giác trong của $$\widehat{ACB}$$ cắt $$AD$$ tại $$I$$. Gọi $$M$$ là trung điểm của $$BC$$. Chứng minh $$MI$$ song song với $$AB$$.

<figure class="ttt-figure">
  <img src="/public/ttt/209-210/figures/cont-35-bai-4-207-fig1.svg" alt="Hình vẽ Bài 4(207): Tam giác vuông ABC với góc B bằng 60 độ và MI song song AB" />
  <figcaption>Hình vẽ Bài 4(207): Tam giác vuông \(ABC\) có \(\widehat{ABC} = 60^\circ\), đường cao \(AH\) và \(MI \parallel AB\).</figcaption>
</figure>

**Lời giải.** Kẻ $$AH \perp BC$$ tại $$H$$.

Ta có $$\triangle ABC$$ vuông tại $$A$$ và $$\widehat{ABC} = 60^\circ$$ nên $$BC = 2AB$$, $$AB = 2BH$$.

Tam giác $$AHC$$ vuông có $$\widehat{ACH} = 30^\circ$$ nên $$AC = 2AH$$.

Theo giả thiết

$$\begin{aligned}
AB + BD = AC + CD &\Leftrightarrow AB + 2BD = AC + CD + BD = AC + BC = 2AH + 2AB \\
&\Leftrightarrow 2BD = 2AH + AB = 2AH + 2BH \\
&\Leftrightarrow BD = AH + BH \Leftrightarrow AH = BD - BH = HD.
\end{aligned}$$

Suy ra $$\triangle AHD$$ vuông cân tại $$H$$

$$\Rightarrow \widehat{HAD} = 45^\circ \Rightarrow \widehat{DAC} = 15^\circ.$$

Vì $$CI$$ là phân giác của góc $$ACB$$ nên $$\widehat{ICA} = 15^\circ$$.

Do đó $$\widehat{IAC} = \widehat{ICA} \Rightarrow \triangle IAC$$ cân tại $$I$$ hay $$IA = IC$$.

Mặt khác $$\triangle ABC$$ vuông tại $$A$$ có $$M$$ là trung điểm của $$BC$$ nên $$MA = MC$$.

Từ đó ta có $$M, I$$ thuộc đường trung trực của đoạn $$AC$$ nên $$MI \perp AC \Rightarrow MI \parallel AB$$.

**Nhận xét.** Một số bạn giải bài toán này bằng cách sử dụng định lí Thales đảo, kiến thức này đã vượt quá chương trình lớp 7. Các bạn sau có lời giải tốt: *Dương Trung Quốc*, 6D, THCS Lập Thạch, Lập Thạch, **Vĩnh Phúc**; *Đỗ Ngọc Tiến*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Gia Bảo*, 7B, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Trần Minh Hoàng, Võ Trọng Khải*, 7E, THCS Nguyễn Trãi, Nghi Xuân; *Võ Thị Minh Huyền*, 7A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**.

**HỒ QUANG VINH**

### Bài 5(207)

**Đề bài.** Tìm các số nguyên dương $$x, y, z$$ thỏa mãn đồng thời hai điều kiện sau:

i) $$x^3 + y^3 = 2z^3$$;

ii) $$x + y + 4z$$ là tích của hai số nguyên tố.

**Lời giải.** Với mọi số nguyên $$a$$, ta có $$a^3 - a = a(a^2 - 1) = (a - 1)a(a + 1)$$ là tích của ba số nguyên liên tiếp nên chia hết cho $$6$$.

Từ đây, ta suy ra

$$\begin{aligned}
x + y + 4z &= -(x^3 - x) - (y^3 - y) - 4(z^3 - z) + x^3 + y^3 + 4z^3 \\
&= -(x^3 - x) - (y^3 - y) - 4(z^3 - z) + 6z^3
\end{aligned}$$

chia hết cho $$6$$.

Vì $$x + y + 4z$$ là tích của hai số nguyên tố nên $$x + y + 4z = 6$$.

Mặt khác, do $$x, y, z$$ là các số nguyên dương nên $$x + y + 4z \ge 6$$.

Theo kết quả trên thì dấu đẳng thức trong đánh giá phải xảy ra, tức ta phải có $$x = y = z = 1$$.

Thử lại, ta thấy thỏa mãn.

Vậy có duy nhất một bộ số nguyên dương $$(x, y, z)$$ thỏa mãn yêu cầu đề bài là $$(1; 1; 1)$$.

**Nhận xét.** Điểm mấu chốt trong lời giải chính là nhận xét $$a^3 - a$$ chia hết cho $$6$$ với mọi số nguyên $$a$$. Hầu hết các lời giải gửi đến tòa soạn đều sử dụng nhận xét này.

Các bạn sau đây có lời giải tốt hơn cả: *Huỳnh Nguyên Phát*, 8A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Ngô Thị An Bình*, 8E, THCS Đặng Thai Mai, Tp Vinh, **Nghệ An**; *Đỗ Ngọc Tiến*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Hán Duy Anh, Nguyễn Quang Khải, Nguyễn Minh Huy, Nguyễn Huy Hoàng Sơn, Nguyễn Duy Thành, Phùng Thu Thủy*, 6A2, *Tạ Kim Nam Tuấn*, 8A2, THCS Yên Lạc, Yên Lạc; *Nguyễn Ngô Quang Tùng*, 8A, THCS Lý Tự Trọng, Bình Xuyên, **Vĩnh Phúc**.

**VÕ QUỐC BÁ CẨN**

### Bài 6(207)

**Đề bài.** Giải phương trình

$$x^3 + 3x^2 + 1 = \sqrt{1 + 4x} \cdot \sqrt[3]{1 - 6x}.$$

**Lời giải.** ĐKXĐ $$x \ge -\dfrac{1}{4}$$.

Với điều kiện $$x \ge -\dfrac{1}{4}$$ ta có

$$x^3 + 3x^2 + 1 = x^2(x + 3) + 1 > 0.$$

Suy ra $$\sqrt{1 + 4x} \cdot \sqrt[3]{1 - 6x} > 0 \Rightarrow \sqrt[3]{1 - 6x} > 0$$.

Do đó $$1 + 4x \ge 0$$; $$1 - 6x > 0$$.

Áp dụng bất đẳng thức AM–GM, ta có

$$\sqrt{1 + 4x} = \sqrt{1 \cdot (1 + 4x)} \le \dfrac{1 + (1 + 4x)}{2} = 1 + 2x. \quad (1)$$

$$\sqrt[3]{1 - 6x} = \sqrt[3]{1 \cdot 1 \cdot (1 - 6x)} \le \dfrac{1 + 1 + (1 - 6x)}{3} = 1 - 2x. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra

$$\sqrt{1 + 4x} \cdot \sqrt[3]{1 - 6x} \le (1 + 2x)(1 - 2x). \quad (3)$$

Ta sẽ chứng minh

$$x^3 + 3x^2 + 1 \ge (1 + 2x)(1 - 2x). \quad (4)$$

Thật vậy $$(4) \Leftrightarrow x^3 + 7x^2 \ge 0 \Leftrightarrow x^2(x + 7) \ge 0$$ (luôn đúng với mọi $$x \ge -\dfrac{1}{4}$$).

Do đó $$(4)$$ luôn đúng với mọi $$x \ge -\dfrac{1}{4}$$.

Từ $$(3)$$ và $$(4)$$ suy ra

$$\sqrt{1 + 4x} \cdot \sqrt[3]{1 - 6x} \le x^3 + 3x^2 + 1.$$

Đẳng thức xảy ra khi $$x = 0$$ (thỏa mãn ĐKXĐ).

Vậy phương trình có tập nghiệm là $$S = \{0\}$$.

**Nhận xét.** Một số em khi dùng bất đẳng thức AM–GM nhưng đã không chứng minh $$1 + 4x \ge 0$$; $$1 - 6x \ge 0$$. Các bạn sau có lời giải tốt: *Huỳnh Nguyên Phát*, 8A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**; *Đỗ Ngọc Tiến*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Trần Minh Hoàng, Võ Trọng Khải*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Nguyễn Tuấn Dương*, 9D5, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**; *Nguyễn Đức Trọng*, 9E, THCS Đa Tốn, Gia Lâm, **Hà Nội**; *Lương Minh Hiếu, Trần Minh Khôi*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Hà Quang Tùng*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Tạ Kim Nam Tuấn*, 8A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**.

**NGUYỄN NGỌC HÂN**

### Bài 7(207)

**Đề bài.** Cho $$a, b, c$$ thuộc khoảng $$(0; 2)$$ thỏa mãn $$abc = (1 - a)(2 - b)(3 - c)$$. Tìm giá trị nhỏ nhất của biểu thức $$P = \dfrac{a^2}{3} + \dfrac{b^2}{12} + \dfrac{c^2}{27}$$.

**Lời giải.** Từ giả thiết ta suy ra $$a < 1$$ và

$$\dfrac{(1 - a)(2 - b)(3 - c)}{abc} = 1 \Rightarrow \left(\dfrac{1}{a} - 1\right)\left(\dfrac{2}{b} - 1\right)\left(\dfrac{3}{c} - 1\right) = 1.$$

Đặt $$x = \dfrac{1}{a} - 1$$, $$y = \dfrac{2}{b} - 1$$, $$z = \dfrac{3}{c} - 1$$.

Khi đó $$x, y, z$$ là các số thực dương và $$xyz = 1$$.

Ta có $$a = \dfrac{1}{x + 1} \Rightarrow \dfrac{a^2}{3} = \dfrac{1}{3(x + 1)^2}$$.

Tương tự ta có

$$\dfrac{b^2}{12} = \dfrac{1}{3(y + 1)^2}, \qquad \dfrac{c^2}{27} = \dfrac{1}{3(z + 1)^2}.$$

Theo nguyên lí Dirichlet trong ba số $$x, y, z$$ luôn có hai số hoặc cùng lớn hơn hoặc bằng $$1$$ hoặc cùng nhỏ hơn $$1$$, giả sử hai số đó là $$x, y$$.

Khi đó ta có

$$(x - 1)(y - 1) \ge 0 \Rightarrow xy + 1 \ge x + y \Rightarrow 2(xy + 1) \ge (x + 1)(y + 1).$$

Bởi vậy

$$\begin{aligned}
P &= \dfrac{1}{3}\left[\dfrac{1}{(x + 1)^2} + \dfrac{1}{(y + 1)^2} + \dfrac{1}{(z + 1)^2}\right] \\
&= \dfrac{1}{3}\left[\left(\dfrac{1}{x + 1} - \dfrac{1}{y + 1}\right)^2 + \dfrac{2}{(x + 1)(y + 1)} + \dfrac{1}{(z + 1)^2}\right] \\
&\ge \dfrac{1}{3}\left[\dfrac{2}{(x + 1)(y + 1)} + \dfrac{1}{(z + 1)^2}\right] \ge \dfrac{1}{3}\left[\dfrac{1}{xy + 1} + \dfrac{1}{(z + 1)^2}\right] \\
&= \dfrac{1}{3}\left[\dfrac{1}{\dfrac{1}{z} + 1} + \dfrac{1}{(z + 1)^2}\right] = \dfrac{1}{3} \cdot \dfrac{z(z + 1) + 1}{(z + 1)^2} \\
&= \dfrac{1}{3} \cdot \dfrac{\dfrac{3}{4}(z + 1)^2 + \dfrac{1}{4}(z - 1)^2}{(z + 1)^2} \ge \dfrac{1}{3} \cdot \dfrac{\dfrac{3}{4}(z + 1)^2}{(z + 1)^2} = \dfrac{1}{4}.
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi $$x = y = z = 1$$ khi đó $$a = \dfrac{1}{2}$$, $$b = 1$$, $$c = \dfrac{3}{2}$$.

Vậy giá trị nhỏ nhất của $$P$$ bằng $$\dfrac{1}{4}$$.

**Nhận xét.** Đây là bài toán bất đẳng thức hay, có nhiều cách giải khác nhau, cách giải trên là cách ngắn gọn nhất vì chỉ dùng các kĩ thuật biến đổi đơn giản mà không cần sử dụng các bất đẳng thức phụ. Các bạn sau có lời giải tốt: *Đào Quang Huy*, 8A3, THCS Lâm Thao, Lâm Thao; *Lương Minh Hiếu*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Nguyễn Đức Trọng*, 9E, THCS Đa Tốn, Gia Lâm, **Hà Nội**; *Võ Trọng Khải, Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Huỳnh Nguyên Phát*, 8A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**.

**NGUYỄN MINH ĐỨC**

### Bài 8(207)

**Đề bài.** Cho tam giác $$ABC$$ nhọn có các đường cao $$AD, BE, CF$$ cắt nhau tại $$H$$. Đường thẳng kẻ qua $$B$$ vuông góc với $$BC$$ cắt đường trung trực của $$BH$$ tại $$I$$, đường thẳng kẻ qua $$C$$ vuông góc với $$BC$$ cắt đường trung trực của $$CH$$ tại $$K$$. $$IK$$ giao với $$AB, AC$$ lần lượt tại $$M, N$$. Chứng minh rằng tứ giác $$AMHN$$ là hình bình hành.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/209-210/figures/cont-35-bai-8-207-fig1.svg" alt="Hình vẽ Bài 8(207): Tam giác ABC với trực tâm H, hai đường tròn (I; IB), (K; KC) cắt nhau tại S và tứ giác AMHN" />
  <figcaption>Hình vẽ Bài 8(207): Hai đường tròn \((I; IB)\) và \((K; KC)\) cắt nhau tại \(S \in (O)\), chứng minh \(AMHN\) là hình bình hành.</figcaption>
</figure>

Gọi $$S$$ là giao của các đường tròn $$(I; IB)$$ và $$(K; KC)$$.

Dễ thấy các đường tròn này đi qua $$H$$ và $$BC$$ là tiếp tuyến chung của chúng.

Do đó

$$\widehat{BSC} = \widehat{BSH} + \widehat{CSH} = \widehat{HBC} + \widehat{HCB} = 180^\circ - \widehat{BHC} = 180^\circ - \widehat{EHF} = \widehat{BAC}.$$

Suy ra $$S$$ thuộc đường tròn tâm $$O$$ ngoại tiếp tam giác $$ABC$$.

Gọi $$P$$ là giao của $$SH$$ với $$BC$$.

Ta có $$PB^2 = PH \cdot PS = PC^2$$.

Suy ra $$PB = PC$$ hay $$P$$ là trung điểm $$BC$$.

Vẽ đường kính $$AG$$ của đường tròn $$(O)$$.

Dễ thấy tứ giác $$BHCG$$ là hình bình hành, hay $$HG$$ đi qua $$P$$ nên $$S, H, P, G$$ thẳng hàng.

Do $$S$$ thuộc $$(O)$$ nên $$\widehat{ASG} = 90^\circ$$.

Lại có $$IK$$ là trung trực của $$SH$$ nên $$IK$$ là đường trung bình của tam giác $$ASH$$, hay $$IK$$ đi qua trung điểm $$T$$ của $$AH$$.

Từ đó ta có $$\widehat{ANT} = \widehat{BHP}$$ (góc có cạnh tương ứng vuông góc), $$\widehat{NAT} = \widehat{HBP}$$ (cùng phụ với góc $$ACB$$).

Do đó $$\triangle ANT \backsim \triangle BHP$$ (g.g).

Suy ra $$\dfrac{TN}{HP} = \dfrac{AT}{BP}$$.

Tương tự $$\triangle AMT \backsim \triangle CHP$$ (g.g).

Suy ra $$\dfrac{TM}{HP} = \dfrac{AT}{CP}$$.

Lại vì $$BP = CP$$ suy ra $$TM = TN$$.

Như vậy $$T$$ là trung điểm của $$AH$$ và $$MN$$ nên $$AMHN$$ là hình bình hành.

**Nhận xét.** Các bạn sau có lời giải tốt: *Huỳnh Nguyên Phát*, 8A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**; *Ngô Thị An Bình*, 8E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Hà Quang Tùng*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.

**TRẦN QUANG HÙNG**
