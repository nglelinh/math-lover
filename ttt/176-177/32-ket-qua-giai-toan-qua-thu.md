---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 173+174)"
issue: "176-177"
section: "Giải toán qua thư"
author: "Phùng Kim Dung"
pages: "32–37"
order: 32
---

### Bài 1(173+174)

**Đề bài.** Ba bạn Hưng, Toàn và Sơn cùng học một lớp mới. Hưng nói "Tớ nghĩ lớp mình có nhiều hơn 20 bạn". Toàn thì nói "Tớ nghĩ lớp mình có ít hơn 21 bạn". Sơn cam đoan "Tớ nghĩ lớp mình có nhiều nhất 22 bạn". Cuối cùng họ nhận ra chỉ có hai bạn đoán đúng. Vậy ai là người đoán sai?

**Lời giải.**

- Nếu lớp có ít hơn hoặc bằng 20 bạn thì có Toàn và Sơn đoán đúng, còn Hưng đoán sai.
- Nếu lớp có 21 hoặc 22 bạn thì Hưng và Sơn đoán đúng, còn Toàn đoán sai.
- Nếu lớp có nhiều hơn 22 bạn thì Hưng đoán đúng, còn Toàn và Sơn đoán sai.

Vậy bài toán có 2 khả năng xảy ra: hoặc là Hưng đoán sai, hoặc là Toàn đoán sai.

Bài toán này có thể viết lại dưới dạng biểu thức như sau:

Gọi số học sinh trong lớp là $$x$$, $$x \in \mathbb{N}^*$$.

- Hưng nói "Tớ nghĩ là lớp mình có nhiều hơn 20 bạn", $$x > 20$$.
- Toàn thì bảo "Tớ nghĩ lớp mình có ít hơn 21 bạn", $$x < 21$$.
- Sơn cam đoan "Tớ nghĩ lớp mình có nhiều nhất là 22 bạn", $$x \le 22$$.

Như vậy ta có thể thấy rõ ràng sẽ có 2 trường hợp xảy ra:

1. Với $$x \le 20$$ thì sẽ có 2 bạn Sơn và Toàn nói đúng, còn Hưng nói sai.
2. Với $$x = 21$$ hoặc $$x = 22$$ thì sẽ có 2 bạn Hưng và Sơn nói đúng, còn Toàn nói sai.

**Nhận xét.** Đây là bài toán lôgic hay, yêu cầu cần có suy nghĩ lí luận chính xác và cẩn thận. Nhiều bạn đã thiếu mất đi 1 trường hợp của bài toán. Các bạn sau đây có lời giải tốt: *Nguyễn Tuấn Minh*, 8A1, THCS Nam Hà, Q. Kiến An, **Hải Phòng**; *Nguyễn Trung Kiên*, 7A2, *Ngô Gia Đức*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Tạ Kim Nam Tuấn*, *Nguyễn Ngọc Tuấn Anh*, 6A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Bùi Thu Trang*, 6A5, THCS Cầu Giấy, Q. Cầu Giấy, **Hà Nội**.

*Phùng Kim Dung*

### Bài 2(173+174)

**Đề bài.** Cho tam giác $$ABC$$ vuông tại $$A$$ với $$AB < AC$$. Đặt $$BC = a$$, $$CA = b$$, $$AB = c$$. Giả sử $$a^2 = 4bc$$. Tính số đo các góc nhọn của tam giác $$ABC$$.

<figure class="ttt-figure">
<img src="/public/ttt/176-177/figures/32-ket-qua-giai-toan-qua-thu-fig1.svg" alt="Hình vẽ tam giác vuông ABC tại A, điểm M trên AC sao cho góc MBC bằng góc MCB, điểm N trên BM sao cho góc NAB bằng góc NBA">
<figcaption>Minh họa lời giải Bài 2(173+174).</figcaption>
</figure>

**Lời giải.** Vì $$AB < AC$$ nên $$\widehat{ACB} < \widehat{ABC}$$. Trên cạnh $$AC$$ lấy điểm $$M$$ sao cho $$\widehat{MBC} = \widehat{MCB}$$. Khi đó tam giác $$MBC$$ cân tại $$M$$.

Đặt $$MB = MC = x$$ thì $$MA = b - x$$. Áp dụng định lý Pytagore vào tam giác vuông $$ABM$$ ta có:

$$c^2 + (b - x)^2 = x^2 \Leftrightarrow b^2 + c^2 = 2bx \Rightarrow x = \frac{b^2 + c^2}{2b} = \frac{a^2}{2b} = \frac{4bc}{2b} = 2c.$$

Do đó $$MB = 2AB$$. $$(1)$$

Trên $$BM$$ lấy điểm $$N$$ sao cho $$\widehat{NAB} = \widehat{NBA}$$. Suy ra tam giác $$NAB$$ cân tại $$N \Rightarrow NA = NB$$.

Mặt khác $$\widehat{ABN} + \widehat{NMA} = 90^\circ = \widehat{BAN} + \widehat{NAM} \Rightarrow \widehat{NMA} = \widehat{NAM}$$, suy ra $$\triangle NAM$$ cân tại $$N$$. Do đó $$NA = NM$$.

Từ $$(1)$$ có $$NA = NB = AB \; (= NM)$$, suy ra $$\triangle ABN$$ đều. *(Còn tiếp ở trang sau)*

*(Tiếp theo Bài 2 (173+174) từ trang 32)*

Do đó $$\widehat{ABN} = 60^\circ \Rightarrow \widehat{AMN} = 30^\circ$$.

Do đó $$\widehat{ACB} = 15^\circ$$; $$\widehat{ABC} = 75^\circ$$.

**Nhận xét.** Các bạn sau có lời giải đúng được khen kì này: *Tạ Kim Nam Tuấn*, 6A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Tuấn Dương*, 7B5, THCS Chu Văn An, Q. Ngô Quyền, **Hải Phòng**; *Hà Minh Hiếu*, 7F, THCS Trần Mai Ninh, TP. Thanh Hóa, **Thanh Hóa**.

*HỒ QUANG VINH*

## Bài 3 (173+174)

**Đề bài.** Không sử dụng máy tính, hãy so sánh $$A$$ và $$B$$:

$$
A = \frac{1}{2010} + \frac{1}{2011} + \frac{1}{2012}; \qquad B = \frac{1}{2009} + \frac{1}{1007}.
$$

**Lời giải.** Ta có

$$
A - B = \frac{1}{2011} + \frac{1}{2012} + \frac{1}{2010} - \frac{1}{2009} - \frac{1}{2014} - \frac{1}{2014}
$$

$$
= \frac{1}{2011} - \frac{1}{2014} + \frac{1}{2012} - \frac{1}{2014} + \frac{1}{2010} - \frac{1}{2009}
$$

$$
= \frac{3}{2011 \cdot 2014} + \frac{2}{2012 \cdot 2014} - \frac{1}{2010 \cdot 2009}.
$$

Mặt khác ta có

$$
\frac{3}{2011 \cdot 2014} + \frac{2}{2012 \cdot 2014} > \frac{2}{2012 \cdot 2014} + \frac{2}{2012 \cdot 2014} = \frac{4}{2012 \cdot 2014}.
$$

Mà

$$
\frac{4}{2012 \cdot 2014} > \frac{4}{4018 \cdot 4020} = \frac{1}{2009 \cdot 2010}.
$$

Từ đó $$A - B > 0$$.

Vậy suy ra $$A > B$$.

**Nhận xét.** Nhiều bạn tham gia giải bài, tuy nhiên cách biến đổi hơi dài. Những bạn sau đây có lời giải đúng và ngắn gọn: *Nguyễn Ngọc Tuấn; Tạ Kim Nam Tuấn*, 6A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Quang Minh*, 7A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Phan Khánh An; Đinh Xuân Linh*, 6A, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Quang Đức; Lê Minh Long*, 7B, THCS Nhữ Bá Sĩ, Thị trấn Bút Sơn, Hoằng Hóa, **Thanh Hóa**; *Trần Thị Yến Khanh*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.

*VŨ THỊ MAI*

## Bài 4 (173+174)

**Đề bài.** Cho các số thực dương $$x, y, z$$ thỏa mãn $$x + y + z \ge \sqrt[3]{2}$$. Tính giá trị nhỏ nhất của biểu thức

$$
P = \sqrt[3]{x^3 + y^3 + 2z^3} + \sqrt[3]{y^3 + z^3 + 2x^3} + \sqrt[3]{z^3 + x^3 + 2y^3}.
$$

**Lời giải.** Với $$a, b > 0$$ thì

$$
(a - b)^2 \ge 0 \Leftrightarrow a^3 + b^3 \ge ab(a + b) \Leftrightarrow a^3 + b^3 \ge \frac{(a + b)^3}{4}. \quad (1)
$$

Đẳng thức xảy ra khi $$a = b$$.

Áp dụng bất đẳng thức $$(1)$$ ta được

$$
x^3 + y^3 + 2z^3 \ge \frac{(x + y)^3}{4} + \frac{(2z)^3}{4} \ge \frac{(x + y + 2z)^3}{16}
$$

$$
\Rightarrow \sqrt[3]{x^3 + y^3 + 2z^3} \ge \frac{x + y + 2z}{2\sqrt[3]{2}}. \quad (2)
$$

Đẳng thức xảy ra khi $$x = y = z$$.

Chứng minh tương tự ta được

$$
\sqrt[3]{y^3 + z^3 + 2x^3} \ge \frac{y + z + 2x}{2\sqrt[3]{2}}, \quad (3)
$$

$$
\sqrt[3]{z^3 + x^3 + 2y^3} \ge \frac{z + x + 2y}{2\sqrt[3]{2}}. \quad (4)
$$

Do đó

$$
P \ge \frac{4(x + y + z)}{2\sqrt[3]{2}} \ge \frac{4\sqrt[3]{2}}{2\sqrt[3]{2}} = 2.
$$

Vậy $$\min P = 2$$ khi $$x = y = z = \frac{\sqrt[3]{2}}{3}$$.

**Nhận xét.** Có nhiều bạn tham gia giải bài. Một số bạn biến đổi dài mới đi đến kết quả. Các bạn sau đây có lời giải tốt: *Dương Minh Quang Huy*, 9G, *Nguyễn Ngọc Hiển*, 9D, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Cao Thị Khánh Linh, Trần Đức Tùng*, 8B, *Lê Thị Hằng Nhi*, 9A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Công Khải*, 8A3, *Nguyễn Đức Tân*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Thị Quỳnh Chi*, 8A1, THCS Yên Phong; *Nguyễn Hữu Tuấn Nam*, 9A1, THCS Thị Trấn Chờ, Yên Phong, **Bắc Ninh**; *Vũ Hải Sơn*, 9A, THCS Kiến Quốc, Kiến Thụy, **Hải Phòng**.

*CAO VĂN DŨNG*

## Bài 5 (173+174)

**Đề bài.** Giải hệ phương trình

$$
\begin{cases} 5x^2 + 2y^2 + 2xy = 26 & (1) \\ 3x + (2x + y)(x - y) = 11 & (2) \end{cases}
$$

**Lời giải.** Ta có

$$
(2) \Leftrightarrow 2x^2 + 3x - xy - y^2 = 11 \Leftrightarrow 4x^2 + 6x - 2xy - 2y^2 = 22. \quad (3)
$$

Cộng theo vế của $$(1)$$ và $$(3)$$ ta được

$$
9x^2 + 6x = 48 \Leftrightarrow \left[\begin{array}{l} x = 2 \\ x = -\dfrac{8}{3}. \end{array}\right.
$$

- Với $$x = 2$$ thay vào $$(1)$$ ta được

$$
y^2 + 2y - 3 = 0 \Leftrightarrow \left[\begin{array}{l} y = -3 \\ y = 1. \end{array}\right.
$$

- Với $$x = -\frac{8}{3}$$ thay vào $$(1)$$ ta được

$$
\left(y - \frac{4}{3}\right)^2 + 3 = 0 \quad (\text{vô nghiệm}).
$$

Vậy hệ phương trình có 2 nghiệm $$(x; y) = (2; 1), (2; -3)$$.

**Nhận xét.** Một số bạn sử dụng phương pháp đặt $$a = 2x + y$$; $$b = x - y$$ sau đó biến đổi và đặt tiếp $$S = a + b$$; $$P = ab$$ cũng ra kết quả đúng.

Các bạn sau đây có lời giải tốt: *Nguyễn Trung Phúc Linh*, 9E; *Nguyễn Ngọc Hiển*, 9D; *Dương Minh Quang Huy*, 9G; *Hoàng Nghĩa Hiệp*, 9A, THCS Đặng Thai Mai, TP. Vinh; *Lê Văn Mạnh, Lê Văn Quang Trung, Lê Quang Huy*, 8B, *Hoàng Mạnh Nghĩa, Nguyễn Sỹ Trọng, Lê Đình Tú*, 9D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Đức Tân*, 9A3; *Nguyễn Công Hải*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Lê Thị Hằng Nhi, Nguyễn An Na*, 9A, *Nguyễn Trí Dũng*, 8B, *Trần Đình Hoàng*, 8C, *Nguyễn Hưng Phát*, 8B, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Minh Hiếu*, 7F, *Hà Minh Tuấn*, 8F, THCS Trần Mai Ninh, TP. Thanh Hóa, **Thanh Hóa**; *Tạ Kim Nam Tuấn*, 6A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Đức Minh, Ngô Văn Tuân*, 9A1, THCS Nguyễn Đăng Đạo, TP. Bắc Ninh; *Đặng Thị Hiền*, 8A, THCS Yên Phụ; *Nguyễn Mạnh Kiên, Trần Quang Tài, Nguyễn Duy Bảo*, 9A1, *Nguyễn Thị Quỳnh Chi, Nguyễn Thị Thanh Hằng, Trịnh Văn Dương*, 8A1, THCS Yên Phong; *Nguyễn Hữu Tuấn Nam*, 9A1, THCS Thị trấn Chờ, Yên Phong; *Nguyễn Đức Sơn, Nguyễn Minh Huế, Phan Đình Trường*, 9A, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**.

*LÊ ĐỨC THUẬN*

## Bài 6 (173+174)

**Đề bài.** Giải phương trình nghiệm nguyên

$$
m(m + 1)(m + 2)(m + 3) = n^3(n + 2). \quad (1)
$$

**Lời giải.** *Chú ý.* Khi chia 4 số nguyên liên tiếp cho 4 thì được 4 số dư khác nhau nên tồn tại số dư bằng 0, do đó tích của 4 số nguyên liên tiếp $$m(m + 1)(m + 2)(m + 3)$$ chia hết cho 4.

Xét các trường hợp sau đối với $$n$$.

- Với $$n = 0$$ hoặc $$n = -2$$ thì vế phải của $$(1)$$ bằng 0 nên $$m(m + 1)(m + 2)(m + 3) = 0$$, phương trình này có nghiệm $$m$$ bằng $$0, -1, -2, -3$$.
- Với $$n = 1$$ thì $$(1)$$ trở thành

$$
m(m + 1)(m + 2)(m + 3) = 3. \quad (2)
$$

Theo chú ý trên thì phương trình $$(2)$$ không có nghiệm nguyên.

- Với $$n = -1$$ thì $$(1)$$ trở thành

$$
m(m + 1)(m + 2)(m + 3) = -1. \quad (3)
$$

Theo chú ý trên thì phương trình $$(3)$$ không có nghiệm nguyên.

- Với $$n \ge 2$$ hoặc $$n \le -3$$ thì $$n^2 > 1$$ và $$n(n + 2) > 0$$.

Ta có $$m(m + 1)(m + 2)(m + 3) = (m^2 + 3m)(m^2 + 3m + 2) = (m^2 + 3m + 1)^2 - 1$$ nên $$(1)$$ trở thành

$$
(m^2 + 3m + 1)^2 = n^4 + 2n^3 + 1. \quad (4)
$$

Ta luôn có

$$
n^4 + 2n^3 + 1 < n^4 + 2n^3 + n^2 = (n^2 + n)^2;
$$

$$
n^4 + 2n^3 + 1 > n^4 + 2n^3 + 1 - n(n + 2) = (n^2 + n - 1)^2.
$$

Suy ra $$(n^2 + n - 1)^2 < n^4 + 2n^3 + 1 < (n^2 + n)^2$$.

Mà $$(n^2 + n - 1)^2$$ và $$(n^2 + n)^2$$ là hai số chính phương liên tiếp nên $$n^4 + 2n^3 + 1$$ không thể là số chính phương, do đó phương trình $$(4)$$ không có nghiệm nguyên.

Vậy phương trình có các nghiệm nguyên $$(m; n)$$ là $$(0; 0)$$, $$(-1; 0)$$, $$(-2; 0)$$, $$(-3; 0)$$, $$(0; -2)$$, $$(-1; -2)$$, $$(-2; -2)$$, $$(-3; -2)$$.

Có thể sử dụng $$(4)$$ để xét các trường hợp $$n = 1$$ và $$n = -1$$ như sau:

- Với $$n = 1$$ thì $$(m^2 + 3m + 1)^2 = 4$$, suy ra $$m(m + 3)$$ bằng $$1 = 1 \cdot 1 = (-1)(-1)$$ hoặc bằng $$-3 = 1 \cdot (-3) = 3(-1)$$, nhưng không tồn tại số nguyên $$m$$ như thế.
- Với $$n = -1$$ thì $$(1)$$ trở thành $$(m^2 + 3m + 1)^2 = 0$$, suy ra $$m(m + 3)$$ bằng $$-1 = 1(-1) = (-1)1$$, nhưng không tồn tại số nguyên $$m$$ như thế.

**Nhận xét.** Một số bạn khi xét các phương trình $$(2)$$ và $$(3)$$ đã không giải thích chi tiết mà chỉ khẳng định *vô lí* hoặc *vô nghĩa* là chưa đầy đủ, hơn nữa khi giải phương trình thì chỉ nói là vô nghiệm (không tồn tại số thỏa mãn phương trình), chứ phương trình cần giải luôn *có lí* và *có nghĩa*.

Các bạn sau có lời giải đúng: *Nguyễn Thị Quỳnh Chi*, 8A1, *Nguyễn Mạnh Kiên*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Lê Văn Mạnh, Lê Văn Quang Trung*, 8B, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

*NGUYỄN VIỆT HẢI*

## Bài 7 (173+174)

**Đề bài.** Giải phương trình

$$
2018x^4 + x^4\sqrt{x^2 + 2018} + x^2 = 2017 \cdot 2018.
$$

**Lời giải.** Phương trình đã cho tương đương với

$$
x^4\left(\sqrt{x^2 + 2018} + 2018\right) + x^2 + 2018 - 2018^2 = 0
$$

$$
\Leftrightarrow x^4\left(\sqrt{x^2 + 2018} + 2018\right) + \left(\sqrt{x^2 + 2018} + 2018\right)\left(\sqrt{x^2 + 2018} - 2018\right) = 0
$$

$$
\Leftrightarrow \left(\sqrt{x^2 + 2018} + 2018\right)\left(x^4 + \sqrt{x^2 + 2018} - 2018\right) = 0
$$

$$
\Leftrightarrow x^4 + \sqrt{x^2 + 2018} - 2018 = 0 \quad \left(\text{vì } \sqrt{x^2 + 2018} + 2018 > 0, \forall x\right)
$$

$$
\Leftrightarrow x^4 + x^2 + \frac{1}{4} = x^2 + 2018 - \sqrt{x^2 + 2018} + \frac{1}{4}
$$

$$
\Leftrightarrow \left(x^2 + \frac{1}{2}\right)^2 = \left(\sqrt{x^2 + 2018} - \frac{1}{2}\right)^2
$$

$$
\Leftrightarrow x^2 + \frac{1}{2} = \sqrt{x^2 + 2018} - \frac{1}{2}
$$

(vì $$x^2 + \frac{1}{2} > 0, \forall x$$ và $$\sqrt{x^2 + 2018} - \frac{1}{2} > 0, \forall x$$)

$$
\Leftrightarrow x^2 - \sqrt{x^2 + 2018} + 1 = 0. \quad (1)
$$

Đặt $$t = \sqrt{x^2 + 2018} \ge \sqrt{2018}$$ thì $$(1)$$ trở thành

$$
t^2 - t - 2017 = 0 \Leftrightarrow t = \frac{1 + \sqrt{8069}}{2} \quad (\text{vì } t > 0)
$$

$$
\Leftrightarrow \sqrt{x^2 + 2018} = \frac{1 + \sqrt{8069}}{2}
$$

$$
\Leftrightarrow x^2 + 2018 = \frac{4035 + \sqrt{8069}}{2}
$$

$$
\Leftrightarrow x = \pm \frac{\sqrt{-2 + 2\sqrt{8069}}}{2}.
$$

Vậy phương trình có tập nghiệm là:

$$
S = \left\{\pm \frac{\sqrt{-2 + 2\sqrt{8069}}}{2}\right\}.
$$

**Nhận xét.** Cách giải trên đưa về dạng phương trình tích và sử dụng công thức $$A^2 = B^2 \Leftrightarrow A = \pm B$$.

Các bạn có lời giải đúng: *Nguyễn Thị Quỳnh Chi*, 8A1, *Nguyễn Mạnh Kiên, Trần Quang Tài, Nguyễn Tiến Phong*, 9A1, THCS Yên Phong, *Nguyễn Hữu Tuấn Nam*, 9A1, THCS Thị trấn Chờ, Yên Phong, **Bắc Ninh**; *Vũ Hải Sơn*, 9A, THCS Kiến Quốc, Kiến Thụy, **Hải Phòng**; *Đào Nhân Độ, Nguyễn Công Hải, Vũ Minh Khải*, 8A3, *Triệu Hồng Ngọc, Nguyễn Đức Tân*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Trung Kiên*, 9B, *Nguyễn Ngọc Hiển*, 9D, *Nguyễn Trung Phúc Anh*, 9E, THCS Đặng Thai Mai, TP. Vinh, *Nguyễn Thị Linh Đan*, 9D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

*NGUYỄN HIỆP*

## Bài 8 (173+174)

**Đề bài.** Có năm đống sỏi, số viên sỏi trong mỗi đống lần lượt là 41, 35, 37, 38 và 39. Ta thực hiện trò chơi như sau: Chọn tùy ý bốn đống sỏi, mỗi đống lấy ra $$a$$ viên sỏi $$(a \in \mathbb{N}^*)$$ và bỏ vào đống sỏi còn lại. Tiếp tục chọn bốn đống sỏi tùy ý, mỗi đống lấy ra $$b$$ viên sỏi ($$b \in \mathbb{N}^*$$, $$b$$ có thể khác $$a$$) và bỏ vào đống sỏi còn lại, ... cứ tiếp tục như thế. Hỏi sau một số lần thực hiện trò chơi như trên chúng ta có thể làm cho số sỏi ở cả năm đống bằng nhau hay không?

**Lời giải.** Gọi các đống sỏi có 41, 35, 37, 38, 39 viên sỏi lần lượt là Đ1, Đ2, Đ3, Đ4, Đ5. Đầu tiên ta thấy số dư khi chia số viên sỏi của Đ1, Đ2, Đ3, Đ4, Đ5 cho 5 lần lượt là 1, 0, 2, 3, 4 (năm số dư phân biệt).

Ta sẽ chứng minh bằng quy nạp rằng sau mỗi lần biến đổi thì số sỏi của cả 5 đống khi chia cho 5 vẫn có 5 số dư phân biệt.

Thật vậy, gọi số sỏi của Đ1, Đ2, Đ3, Đ4, Đ5 sau lần biến đổi thứ $$n$$ lần lượt là $$x_1, x_2, x_3, x_4, x_5$$ và 5 số này có số dư khác nhau khi chia cho 5. Trong lần biến đổi thứ $$n + 1$$, không mất tính tổng quát, giả sử trong mỗi đống sỏi Đ2, Đ3, Đ4, Đ5, ta lấy ra $$a$$ viên sỏi (với $$a \in \mathbb{N}^*$$), được $$4a$$ viên sỏi và cho $$4a$$ viên sỏi đó vào đống sỏi Đ1. Ta thấy các số $$x_1 - a, x_2 - a, x_3 - a, x_4 - a, x_5 - a$$ khi chia cho 5 có số dư khác nhau.

Chú ý rằng $$x_1 + 4a = (x_1 - a) + 5a$$, do đó $$x_1 + 4a, x_2 - a, x_3 - a, x_4 - a, x_5 - a$$ khi chia cho 5 có số dư khác nhau. Như vậy sau lần biến đổi thứ $$n + 1$$, số sỏi của cả 5 đống khi chia cho 5 vẫn có số dư khác nhau.

Theo phương pháp quy nạp toán học, dù thực hiện bao nhiêu lần đi chăng nữa thì số dư khi chia số viên sỏi của Đ1, Đ2, Đ3, Đ4, Đ5 cho 5 vẫn khác nhau.

Vậy với cách biến đổi đã cho ở đề bài, chúng ta không thể nào làm cho số sỏi trong năm đống bằng nhau.

**Nhận xét.** Đây là một bài toán tổ hợp sử dụng yếu tố bất biến, cụ thể yếu tố bất biến ở bài toán này là số dư khác nhau khi chia cho 5. Đối với các bài toán dạng tương tự, chú ý rằng yếu tố bất biến có thể là bất biến hình học, bất biến đẳng thức đại số, ... Trong các bạn có lời giải đúng, có một bạn quên ghi tên.

Các bạn có lời giải đúng: *Tạ Kim Nam Tuấn*, 6A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Bá Cầm*, 9H, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Trần Quang Tài*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**.

*TRỊNH HOÀI DƯƠNG*

## Bài 9 (173+174)

**Đề bài.** Hãy vẽ một biểu đồ thể hiện mỗi đa đồ thị vô hướng $$G(V, E)$$, trong đó $$V = \{P_1, P_2, P_3, P_4, P_5\}$$ và

a) $$E = [\{P_1, P_5\}, \{P_3, P_4\}, \{P_2, P_3\}, \{P_5, P_1\}]$$;

b) $$E = [\{P_2, P_3\}, \{P_2, P_4\}, \{P_1, P_5\}]$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/176-177/figures/cont-35-fig1.svg" alt="Biểu đồ đa đồ thị vô hướng câu a với 5 đỉnh P1 đến P5"><figcaption>a) Đa đồ thị vô hướng với hai cạnh song song nối \(P_1\) và \(P_5\), cùng các cạnh \(\{P_2, P_3\}\) và \(\{P_3, P_4\}\)</figcaption></figure>

<figure class="ttt-figure"><img src="/public/ttt/176-177/figures/cont-35-fig2.svg" alt="Biểu đồ đồ thị vô hướng câu b với 5 đỉnh P1 đến P5"><figcaption>b) Đồ thị vô hướng với các cạnh \(\{P_2, P_3\}\), \(\{P_2, P_4\}\) và \(\{P_1, P_5\}\)</figcaption></figure>

**Nhận xét.** Các bạn sau có đáp án đúng được khen kì này: *Nguyễn Bá Cầm*, 9H, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Đức Tân*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.

*NGUYỄN NGỌC HÂN*

## Bài 10 (173+174)

**Đề bài.** Cho tam giác $$ABC$$ không cân tại $$A$$, nội tiếp đường tròn $$(O)$$. Gọi $$D$$ là điểm chính giữa của cung $$BC$$ không chứa điểm $$A$$, gọi $$M$$ là trung điểm của $$BC$$. Qua $$M$$ kẻ đường thẳng song song với $$AD$$, đường thẳng này cắt cung $$BC$$ (không chứa $$D$$) tại $$I$$. Tia $$DI$$ cắt các đường thẳng $$AB, AC$$ lần lượt tại $$E, F$$. Chứng minh rằng $$I$$ là trung điểm của $$EF$$.

**Lời giải.** Không mất tính tổng quát giả sử $$AB < AC$$. Gọi $$K$$ là điểm đối xứng của $$B$$ qua $$I$$.

<figure class="ttt-figure"><img src="/public/ttt/176-177/figures/cont-35-fig3.svg" alt="Hình vẽ Bài 10 Kết quả Giải toán qua thư số 173+174"><figcaption>Hình minh họa Bài 10 với tam giác \(ABC\) nội tiếp đường tròn \((O)\), điểm \(I\) trên cung \(BC\) và điểm \(K\) đối xứng với \(B\) qua \(I\)</figcaption></figure>

Ta có $$AD \parallel IM \parallel KC$$. $$(1)$$

Vì $$D$$ là trung điểm cung $$BC$$ không chứa $$A$$ của $$(O)$$ nên

$$
\widehat{BID} = \widehat{BAD} = \widehat{CAD} = \widehat{FCK}.
$$

Do đó tứ giác $$CFIK$$ nội tiếp.

Suy ra $$\widehat{ABI} = \widehat{ACI} = \widehat{FCI} = \widehat{FKI}$$.

Do đó $$BE \parallel KF$$.

Theo định lí Thales ta có

$$
\frac{IE}{IF} = \frac{IB}{IK} = 1 \Rightarrow IE = IF.
$$

Vậy $$I$$ là trung điểm của $$EF$$.

**Nhận xét.** Chỉ có một bạn có lời giải đúng, đó là: *Ngô Văn Tuân*, 9A1, THCS Nguyễn Đăng Đạo, TP. Bắc Ninh, **Bắc Ninh**.

*NGUYỄN MINH HÀ*

## Được thưởng kì này — Thi giải toán qua thư

*(Đăng tại trang 37)*

*Vũ Hải Sơn*, 9A, THCS Kiến Quốc, Kiến Thụy, **Hải Phòng**; *Trần Quang Tài, Nguyễn Mạnh Kiên*, 9A1, *Nguyễn Thị Quỳnh Chi*, 8A1, THCS Yên Phong; *Nguyễn Hữu Tuấn Nam*, 9A1, THCS Thị trấn Chờ, Yên Phong; *Ngô Văn Tuân*, 9A1, THCS Nguyễn Đăng Đạo, TP. Bắc Ninh, **Bắc Ninh**; *Tạ Kim Nam Tuấn*, 6A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Bùi Thu Trang*, 6A5, THCS Cầu Giấy, Q. Cầu Giấy, **Hà Nội**; *Hà Minh Hiếu*, 7F, THCS Trần Mai Ninh, TP. Thanh Hóa, **Thanh Hóa**; *Lê Thị Hằng Nhi*, 9A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Dương Minh Quang Huy*, 9G, *Nguyễn Ngọc Hiển*, 9D, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Đức Tân*, 9A3; *Nguyễn Công Hải*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.
