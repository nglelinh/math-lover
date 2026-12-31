---
layout: ttt_article
title: "Kết quả Giải toán qua thư (Kì 178)"
issue: "180-181"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung"
pages: "32"
order: 320
---

**Bài 1(178).** Cho các số nguyên dương $$a, b, c$$ thỏa mãn $$2a^a + b^b = 3c^c$$. Tính giá trị của biểu thức $$P = 2015^{a-b} + 2016^{b-c} + 2017^{c-a}$$.

**Lời giải.**

- Nếu $$a = c$$ thì $$b = c$$.
- Nếu $$b = c$$ thì $$a = c$$.
- Nếu $$a < c$$ và $$b < c$$ thì $$2a^a + b^b < 2c^c + c^c = 3c^c$$ (trái với giả thiết).
- Nếu $$b > c$$ thì $$b \ge c + 1$$, khi đó

$$
3c^c = 2a^a + b^b \ge 2 + (c + 1)b^c \ge 2 + (c + 1)(c + 1)^c > 2 + (c + 1)^c
$$

$$\Rightarrow (2 - c)c^c > 2 \Rightarrow c < 2$$.

Do đó $$c = 1$$. Khi đó $$2a^a + b^b = 3 \Rightarrow a = b = 1 = c$$ (loại).

- Nếu $$a > c$$ thì $$a \ge c + 1$$. Khi đó

$$
3c^c = 2a^a + b^b \ge 2(c + 1)^{c+1} + 1 > 2(c + 1)(c + 1)^c > 2(c + 1)c^c
$$

$$\Rightarrow (1 - 2c)c^c > 0 \Rightarrow c < 1$$ (loại).

Do đó chỉ xảy ra trường hợp $$a = b = c$$.

Suy ra $$P = 2015^{a-b} + 2016^{b-c} + 2017^{c-a} = 1 + 1 + 1 = 3$$.

**Nhận xét.** Bài toán này cần xét đầy đủ các trường hợp để đưa đến được kết luận về giá trị của các số $$a, b, c$$. Nhiều bạn tham gia giải bài, tuy nhiên một vài lời giải vẫn quá phức tạp, các bạn sau được khen kì này: *Trần Quang Đạt, Lê Tuyết Nga, Lê Triệu Hưng*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Lê Minh Long, Lê Đức Chính*, 7B, THCS Nhữ Bá Sỹ, thị trấn Bút Sơn, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Văn Bảo Châu*, 6/5, THCS Nguyễn Khuyến, **Đà Nẵng**.

**PHÙNG KIM DUNG**

**Bài 2(178).** Cho tam giác $$ABC$$ với $$\widehat{B} = 60^\circ$$; $$\widehat{C} = 75^\circ$$; $$BC = 2\text{ cm}$$. Gọi $$D$$ là điểm trên tia đối của tia $$AC$$ sao cho $$AD = \sqrt{2}\text{ cm}$$. Tính $$\widehat{BDC}$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/ket-qua-giai-toan-qua-thu-fig1.svg" alt="Hình vẽ tam giác ABC với tâm ngoại tiếp E và điểm D trên tia đối tia AC" />
  <figcaption>Hình minh họa lời giải Bài 2(178)</figcaption>
</figure>

Gọi $$E$$ là giao điểm các đường trung trực của $$AB, AC$$. Khi đó các tam giác $$EAB, EBC, ECA$$ cân tại $$E$$, từ đó $$\widehat{EAB} = \widehat{EBA} = \alpha$$; $$\widehat{EBC} = \widehat{ECB} = \beta$$; $$\widehat{ECA} = \widehat{EAC} = \gamma$$.

Theo giả thiết ta có $$\alpha + \beta = 60^\circ$$; $$\beta + \gamma = 75^\circ$$ nên $$\gamma + \alpha = 180^\circ - (60^\circ + 75^\circ) = 45^\circ$$.

Suy ra $$\alpha = 15^\circ$$; $$\beta = 45^\circ$$; $$\gamma = 30^\circ$$.

Do đó $$\triangle EBC$$ vuông cân tại $$E$$.

Áp dụng định lí Pythagoras vào tam giác vuông $$EBC$$ ta có

$$
BC^2 = EB^2 + EC^2 = 2EB^2 \Rightarrow EB^2 = \frac{BC^2}{2} = 2 \text{ (cm)}.
$$

Suy ra $$EB = EC = \sqrt{2}\text{ (cm)}$$.

Do đó $$AD = EA = EB = EC = \sqrt{2}\text{ (cm)}$$.

Suy ra $$\triangle AED$$ cân tại $$A$$.

Vì $$\widehat{EAC} = \gamma = 30^\circ$$ nên $$\widehat{ADE} = \widehat{AED} = 15^\circ$$.

Trong $$\triangle CED$$ có $$\widehat{ECD} = 30^\circ$$, $$\widehat{EDC} = 15^\circ$$.

Từ đó $$\widehat{CED} = 135^\circ$$.

Ta lại có $$\widehat{BEC} = 90^\circ$$, từ đó $$\widehat{BED} = 135^\circ$$.

Suy ra $$\triangle BED = \triangle CED$$ (c.g.c).

Do đó $$\widehat{EDC} = \widehat{EDB} = 15^\circ$$.

Suy ra $$\widehat{BDC} = 30^\circ$$.

**Nhận xét.** Một số bạn đã sử dụng các kiến thức ở THPT để giải bài toán này. Các bạn sau có lời giải tốt: *Phùng Đăng Dương*, 7C, THCS Văn Lang, TP. Việt Trì; *Hoàng Thị Yến Nhi, Hà Quang Tùng, Lê Tuyết Nga, Bùi Trọng Hiếu, Nguyễn Minh Châu, Lê Triệu Hưng*, 7A3, THCS Lâm Thao, Lâm Thao; *Vũ Hồng Phúc*, 7G, THCS Hùng Vương, TX. Phú Thọ, **Phú Thọ**; *Trần Phương Mai*, 7B, THCS Hồ Xuân Hương, Quỳnh Lưu, **Nghệ An**.

**HỒ QUANG VINH**

### Bài 3(178)

**Đề bài.** Cho dãy số $$1, 1, 2, 3, 7, 22, \dots$$ có quy luật là: Mỗi số hạng, kể từ số hạng thứ ba, bằng tích của hai số hạng đứng ngay trước nó cộng với $$1$$. Chứng minh rằng các số hạng của dãy số là số chẵn thì không chia hết cho $$4$$.

**Lời giải.** Ta thấy dãy số có quy luật: lẻ, lẻ, chẵn, lẻ, lẻ, chẵn, ...

Số chẵn đầu tiên là $$2$$ không chia hết cho $$4$$.

Giả sử năm số liên tiếp của dãy số đã cho là $$a, b, c, d$$ và $$e$$, trong đó $$b, e$$ là số chẵn, $$a, c, d$$ là số lẻ.

Ta có $$e = cd + 1$$ hay

$$(ab + 1)(bc + 1) + 1 = ab^2c + b(a + c) + 2. \quad (*)$$

Vì $$b$$ là số chẵn, $$a$$ và $$c$$ là số lẻ nên $$ab^2c \mathrel{\vdots} 4$$ và $$b(a + c) \mathrel{\vdots} 4$$.

Từ đó và $$(*)$$ suy ra $$e$$ là số chẵn không chia hết cho $$4$$.

Suy ra đpcm.

**Nhận xét.** Các bạn sau có lời giải tốt được khen kì này: *Nguyễn Quang Minh*, 7A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Phùng Đăng Dương*, 7C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**.

**NGUYỄN NGỌC HÂN**

### Bài 4(178)

**Đề bài.** Giải hệ phương trình

$$\begin{cases} 32x^3 - 48x^2 + 30x + (4y - 7)\sqrt{1 - y} = 7 & (1) \\ 3x + y - 3 = 0. \end{cases}$$

**Lời giải.** Điều kiện $$y \le 1$$.

Ta có

$$\begin{aligned}
(1) &\Leftrightarrow 4(8x^3 - 12x^2 + 6x - 1) + 3(2x - 1) - 4(1 - y)\sqrt{1 - y} - 3\sqrt{1 - y} = 0 \\
&\Leftrightarrow 4(2x - 1)^3 + 3(2x - 1) - 4(\sqrt{1 - y})^3 - 3\sqrt{1 - y} = 0. \quad (2)
\end{aligned}$$

Đặt $$a = 2x - 1$$; $$b = \sqrt{1 - y}$$ ($$b \ge 0$$) thì $$(2)$$ trở thành

$$\begin{aligned}
4a^3 + 3a - 4b^3 - 3b = 0 &\Leftrightarrow 4(a - b)(a^2 + ab + b^2) + 3(a - b) = 0 \\
&\Leftrightarrow (a - b)(4a^2 + 4ab + 4b^2 + 3) = 0. \quad (3)
\end{aligned}$$

Vì $$4a^2 + 4ab + 4b^2 + 3 = (2a + b)^2 + 3b^2 + 3 > 0$$ nên $$(3) \Leftrightarrow a - b = 0 \Leftrightarrow a = b$$.

Suy ra $$2x - 1 = \sqrt{1 - y} \ge 0$$ nên $$x \ge \dfrac{1}{2}$$. $$(*)$$

Bình phương hai vế ta được

$$4x^2 - 4x + 1 = 1 - y \Leftrightarrow y = 4x - 4x^2. \quad (4)$$

Thay $$(4)$$ vào phương trình thứ hai trong hệ phương trình đã cho, ta được

$$3x + (4x - 4x^2) - 3 = 0 \Leftrightarrow 4x^2 - 7x + 3 = 0 \Leftrightarrow \left[\begin{array}{l} x = 1 \\ x = \dfrac{3}{4} \end{array}\right. \quad (\text{thỏa mãn } (*)).$$

- Với $$x = 1$$ thì từ $$(4)$$, suy ra $$y = 0$$.
- Với $$x = \dfrac{3}{4}$$ thì từ $$(4)$$, suy ra $$y = \dfrac{3}{4}$$.

Thử lại thấy đúng.

Vậy hệ phương trình có hai nghiệm $$(x; y)$$ là $$(1; 0)$$ và $$\left(\dfrac{3}{4}; \dfrac{3}{4}\right)$$.

**Nhận xét.** Điều then chốt của bài toán là từ phương trình thứ nhất trong hệ suy ra $$2x - 1 = \sqrt{1 - y} \ge 0 \Leftrightarrow y = 4x - 4x^2$$ rồi kết hợp với phương trình thứ hai.

Một số bạn đã từ phương trình thứ hai trong hệ suy ra $$y = -3x + 3$$; thay vào phương trình thứ nhất và chứng minh $$2x - 1 = \sqrt{3x - 2}$$. Về bản chất cách giải này không khác nhiều với cách giải trên.

Các bạn sau có lời giải tốt: *Đặng Thái Tuấn, Đào Nhân Độ, Hạ Hiền Lương*, 8A3, *Trần Cao Mỹ Duyên*, 9A1, *Nguyễn Đăng Khoa*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Đặng Thị Hiền*, 8A, THCS Yên Phụ, *Nguyễn Tiến Phong, Trần Quang Tài, Nguyễn Mạnh Kiên*, 9A1, THCS Yên Phong, *Nguyễn Hữu Tuấn Nam*, 9A1, THCS Thị trấn Chờ, Yên Phong, *Nguyễn Thị Minh Tâm*, 9C, THCS Nguyễn Cao, Quế Võ, **Bắc Ninh**; *Đàm Quang Anh, Đặng Phương Nam, Nguyễn Đức Hữu*, 9E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Huỳnh Nguyên Phúc*, 9A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**.

**NGUYỄN ANH DŨNG**

### Bài 5(178)

**Đề bài.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$abc = 1$$. Chứng minh rằng

$$\dfrac{a}{ab + 1} + \dfrac{b}{bc + 1} + \dfrac{c}{ca + 1} \ge \dfrac{3}{2}.$$

**Lời giải.** Đặt $$a = \dfrac{x}{y}$$, $$b = \dfrac{y}{z}$$, $$c = \dfrac{z}{x}$$ ($$x, y, z > 0$$) và

$$P = \dfrac{a}{ab + 1} + \dfrac{b}{bc + 1} + \dfrac{c}{ca + 1}.$$

Khi đó

$$P = \dfrac{xz}{xy + yz} + \dfrac{yz}{zx + xy} + \dfrac{xy}{yz + zx}.$$

Ta có

$$\begin{aligned}
P + 3 &= (xy + yz + zx)\left(\dfrac{1}{xy + yz} + \dfrac{1}{yz + zx} + \dfrac{1}{zx + xy}\right) \\
&= \dfrac{1}{2}\big[(xy + yz) + (yz + zx) + (zx + xy)\big]\left(\dfrac{1}{xy + yz} + \dfrac{1}{yz + zx} + \dfrac{1}{zx + xy}\right).
\end{aligned}$$

Áp dụng bất đẳng thức AM-GM ta có

$$P + 3 \ge \dfrac{1}{2} \cdot 3\sqrt[3]{(xy + yz)(yz + zx)(zx + xy)} \cdot 3\sqrt[3]{\dfrac{1}{(xy + yz)(yz + zx)(zx + xy)}} = \dfrac{9}{2} \Rightarrow P \ge \dfrac{3}{2}.$$

Đẳng thức xảy ra khi

$$\begin{cases} xy = yz \\ yz = zx \\ zx = xy \end{cases} \Leftrightarrow x = y = z \Leftrightarrow a = b = c = 1.$$

**Nhận xét.** Các bạn sau có lời giải đúng và ngắn gọn: *Nguyễn Hồng Khánh Lâm*, 8E, *Nguyễn Trung Kiên*, 9B, THCS Đặng Thai Mai, TP. Vinh; *Trần Phương Mai*, 7B, THCS Hồ Xuân Hương, Quỳnh Lưu; *Nguyễn Trọng Đức*, 8C, THCS Cao Xuân Huy, Diễn Châu, **Nghệ An**; *Nguyễn Bích Ngọc*, 8A1, *Nguyễn Duy Bảo, Nguyễn Tiến Phong, Trần Quang Tài*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Vũ Ngọc Anh*, 9A, THCS Thị trấn Neo, Yên Dũng, **Bắc Giang**; *Trần Cao Kỳ Duyên*, 9A1, *Nguyễn Hà Trang, Nguyễn Công Hải*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Phạm Việt Dũng, Nguyễn Phương Linh*, 9A, THCS Nguyễn Hiền, Nam Trực, **Nam Định**; *Trần Anh Tuấn*, 8C, *Trần Đức Tùng, Phạm Khánh Huyền*, 8B, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Bích Ngọc*, 8A1, *Nguyễn Mạnh Kiên*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Sĩ Huy, Vũ Hải Sơn*, 9A, THCS Kiến Quốc, Kiến Thụy, **Hải Phòng**; *Lê Ngọc Nam*, 7B, *Nguyễn Minh Quý*, 9C, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Đặng Phương Nam*, 9E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Huỳnh Nguyên Phúc*, 9A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**; *Hà Minh Đức*, 9C, THCS Lê Qúy Đôn, TP. Hải Dương, **Hải Dương**.

**CAO VĂN DŨNG**

### Bài 6(178)

**Đề bài.** Cho $$a, b, c$$ là các số thực khác nhau đôi một và $$x = \dfrac{b}{a - b}$$; $$y = \dfrac{c}{b - c}$$; $$z = \dfrac{a}{c - a}$$. Chứng minh rằng giá trị của biểu thức $$M = xy + yz + zx + x + y + z$$ không phụ thuộc vào giá trị của $$a, b, c$$.

**Lời giải.** Ta có

$$\begin{aligned}
M &= x(y + 1) + y(z + 1) + z(x + 1) \\
&= \dfrac{b}{a - b}\left(\dfrac{c}{b - c} + 1\right) + \dfrac{c}{b - c}\left(\dfrac{a}{c - a} + 1\right) + \dfrac{a}{c - a}\left(\dfrac{b}{a - b} + 1\right) \\
&= \dfrac{b^2}{(a - b)(b - c)} + \dfrac{c^2}{(b - c)(c - a)} + \dfrac{a^2}{(c - a)(a - b)} \\
&= \dfrac{b^2(c - a) + c^2(a - b) - a^2\big[(c - a) + (a - b)\big]}{(a - b)(b - c)(c - a)} \\
&= \dfrac{-(c - a)(a^2 - b^2) + (a - b)(c^2 - a^2)}{(a - b)(b - c)(c - a)} \\
&= \dfrac{(a - b)(c - a)(c + a - a - b)}{(a - b)(b - c)(c - a)} = -1.
\end{aligned}$$

Vậy giá trị của biểu thức $$M$$ không phụ thuộc vào giá trị của $$a, b, c$$.

**Nhận xét.** Có rất nhiều bạn tham gia giải bài. Các bạn sau có lời giải tốt và ngắn gọn: *Hà Quang Tùng, Nguyễn Minh Châu*, 7A3, *Nguyễn Công Hải*, 8A3, THCS Lâm Thao, Lâm Thao, *Lương Minh Hiếu, Phùng Đăng Dương*, 7C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Nguyễn Thị Quỳnh Chi*, 8A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Đặng Phương Nam, Đàm Quang Anh, Nguyễn Đức Hữu*, 9E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Lê Thị Hằng Nhi, Nguyễn An Na*, 9A; *Trần Anh Tuấn*, 8C; THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Thị Hiền Diệu, Nguyễn Thanh Tiến*, 7B, *Trương Ngọc Tâm*, 8D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Sĩ Huy*, 9A, THCS Kiến Quốc, Kiến Thụy, **Hải Phòng**; *Lê Danh Vinh*, 8A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Ngô Minh Quân*, 8A; *Lê Văn Quang Trung*, 8B, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Hồng Khánh Lâm*, 8E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Hà Minh Đức*, 9C, THCS Lê Quý Đôn, TP. Hải Dương, **Hải Dương**; *Vũ Ngọc Anh*, 9A, THCS Thị Trấn Neo, Yên Dũng, **Bắc Giang**; *Huỳnh Nguyên Phúc*, 9A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**.

**BÙI MẠNH TÙNG**

### Bài 7(178)

**Đề bài.** Tìm tất cả các số nguyên tố $$p, q$$ thỏa mãn $$p^q \cdot q^p = (2p + q + 1)(2q + p + 1)$$.

**Lời giải.** Nếu $$p, q$$ đều là số nguyên tố khác $$2$$ thì $$p, q$$ cùng là số lẻ. Khi đó $$p^q \cdot q^p$$ là số lẻ, còn $$(2p + q + 1)(2q + p + 1)$$ là số chẵn (loại).

Do đó $$p$$ hoặc $$q$$ phải bằng $$2$$.

Giả sử $$p = 2$$ thì

$$2^q \cdot q^2 = (q + 5)(2q + 3) = 2q^2 + 13q + 15 \Rightarrow 2q^2 + 13q + 15 \mathrel{\vdots} q \Rightarrow 15 \mathrel{\vdots} q.$$

Mà $$q$$ là số nguyên tố nên $$q \in \{3; 5\}$$.

Thử lại ta thấy chỉ có $$q = 3$$ thỏa mãn.

Vì vai trò của $$p$$ và $$q$$ như nhau nên $$(p; q)$$ bằng $$(2; 3), (3; 2)$$.

**Nhận xét.** Từ $$2^q \cdot q^2 = (q + 5)(2q + 3)$$ có thể lập luận để suy ra $$q^2 = 2q + 3$$, $$2^q = q + 5$$, từ đó $$q = 3$$.

Có rất nhiều bạn tham gia giải bài và hầu hết các bạn có lời giải đúng. Các bạn có bài giải tốt: *Đào Đoàn Tuấn Anh*, 6B, *Trần Quốc Anh, Hà Trung Chiến, Nguyễn Võ Hưng, Nguyễn Tiến Đức, Phan Văn Nam, Nguyễn Trí Dũng, Lê Thái Bảo, Phạm Huỳnh, Nguyễn Hưng Phát, Nguyễn Vũ Hoàng, Trần Đức Tùng, Nguyễn Ngọc Mai, Đặng Đình Huy, Trần Ngọc Khiêm, Vũ Thị Thái Hà, Lê Nguyễn Gia Huy*, 8B, *Lê Thị Hằng Nhi*, 9A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Trần Quang Tài*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Vũ Hải Sơn*, 9A, THCS Kiến Quốc, Kiến Thụy, **Hải Phòng**; *Dương Đức An*, 7A3, *Nguyễn Công Hải, Vũ Minh Khải, Nguyễn Công Hùng*, 8A3, *Nguyễn Đức Tân*, 9A3, THCS Lâm Thao, Lâm Thao, *Phùng Đăng Dương*, 7C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**.

**NGUYỄN HIỆP**

### Bài 8(178)

**Đề bài.** Trên mặt phẳng cho $$17$$ điểm, trong đó không có ba điểm nào thẳng hàng. Qua hai điểm bất kì ta vẽ được một đoạn thẳng và trên đoạn thẳng đó ghi một số nguyên dương (Các số ghi trên các đoạn thẳng khác nhau là các số nguyên dương khác nhau). Chứng minh rằng tồn tại một tam giác có các cạnh là các đoạn thẳng đã vẽ và tổng các số ghi trên các cạnh của tam giác đó là hợp số.

**Lời giải.** Trên mặt phẳng cho $$17$$ điểm, trong đó không có ba điểm nào thẳng hàng và qua hai điểm bất kì vẽ một đoạn thẳng. Ta tô màu mỗi đoạn thẳng bằng một trong ba màu: Đỏ, Xanh và Vàng.

a) Trước hết ta sẽ chứng minh rằng: Tồn tại một tam giác có ba cạnh cùng một màu.

Gọi $$A$$ là một điểm đã cho, nối $$A$$ với $$16$$ điểm còn lại được $$16$$ đoạn thẳng và chúng được tô bởi ba màu, theo Nguyên lí Dirichlet tồn tại ít nhất $$6$$ đoạn thẳng có cùng một màu. Giả sử đó là các đoạn thẳng $$AB, AC, AD, AE, AF, AG$$ có cùng màu Đỏ. Xét các đoạn thẳng nối từng cặp điểm trong $$6$$ điểm $$B, C, D, E, F, G$$. Xảy ra các trường hợp sau:

- **TH1.** Tồn tại một đoạn thẳng có màu Đỏ, chẳng hạn là $$BC$$, thì tam giác $$ABC$$ có ba cạnh cùng màu Đỏ, khẳng định đúng.
- **TH2.** Tất cả các đoạn thẳng nối $$B, C, D, E, F, G$$ chỉ có màu Xanh hoặc màu Vàng. Ta xét $$5$$ đoạn thẳng $$BC, BD, BE, BF, BG$$ được tô bởi hai màu thì theo Nguyên lí Dirichlet tồn tại ít nhất $$3$$ đoạn thẳng có cùng một màu. Giả sử đó là $$BC, BD$$ và $$BE$$ cùng có màu Xanh.
  - Nếu trong ba đoạn thẳng $$CD, CE$$ và $$DE$$ có một đoạn tô màu Xanh, chẳng hạn là $$CD$$ thì tam giác $$BCD$$ có ba cạnh cùng màu Xanh, khẳng định đúng.
  - Nếu trong ba đoạn thẳng $$CD, CE$$ và $$DE$$ không có một đoạn nào màu Xanh, thì tam giác $$CDE$$ có ba cạnh cùng màu Vàng, khẳng định đúng.

Vậy tồn tại một tam giác có ba cạnh cùng một màu.

b) Giả sử trên mỗi đoạn thẳng ghi một số nguyên dương, đoạn thẳng khác nhau ghi số khác nhau. Chia mỗi số nguyên dương đó cho $$3$$ ta được các số dư là $$0, 1, 2$$. Ta tô màu đoạn thẳng ghi số dư $$0, 1, 2$$ theo thứ tự ứng với màu Đỏ, Xanh, Vàng thì theo kết quả trên tồn tại một tam giác có ba cạnh cùng một màu, tức là ba số đó có cùng số dư $$r$$, chẳng hạn là $$3k + r$$, $$3h + r$$, $$3m + r$$.

Lúc đó tổng ba số trên ba cạnh của tam giác đó bằng

$$3k + r + 3h + r + 3m + r = 3(k + h + m + r) \mathrel{\vdots} 3.$$

Mà $$3k + r + 3h + r + 3m + r > 3$$.

Do đó $$3k + r + 3h + r + 3m + r$$ là hợp số.

**Nhận xét.** Các bạn sau có lời giải tốt: *Lương Tùng Lâm*, 8H, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Lê Danh Vinh*, 8A1, *Trần Quang Tài*, 9A1, THCS Yên Phong, Yên Phong, *Nguyễn Thị Minh Tâm*, 9C, THCS Nguyễn Cao, Quế Võ, **Bắc Ninh**; *Nguyễn Thị Kiều Trang*, 9A, THCS Nguyễn Hiền, Nam Trực, **Nam Định**; *Phạm Ngọc Nữ*, 7A, *Nguyễn Xuân Hưng*, 8C, THCS Cao Xuân Huy, Diễn Châu, **Nghệ An**.

**NGUYỄN VIỆT HẢI**

### Bài 9(178)

**Đề bài.** Có thể cắt ra nhiều nhất bao nhiêu hình chữ nhật kích thước $$4\text{ cm} \times 3\text{ cm}$$ từ miếng giấy hình chữ nhật kích thước $$13\text{ cm} \times 12\text{ cm}$$.

**Lời giải.** Diện tích miếng giấy hình chữ nhật kích thước $$13\text{ cm} \times 12\text{ cm}$$ là

$$13 \times 12 = 156 \text{ (cm}^2\text{)}.$$

Diện tích hình chữ nhật kích thước $$4\text{ cm} \times 3\text{ cm}$$ là $$3 \times 4 = 12 \text{ (cm}^2\text{)}$$.

Do đó số hình chữ nhật tối đa chia được là $$\dfrac{156}{12} = 13$$.

Dưới đây là hình vẽ thể hiện một cách chia hình ban đầu thành $$13$$ hình chữ nhật $$4\text{ cm} \times 3\text{ cm}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/cont-35-bai-9-178-fig1.svg" alt="Cách chia hình chữ nhật 13 x 12 thành 13 hình chữ nhật 4 x 3" />
  <figcaption>Một cách chia miếng giấy \(13\text{ cm} \times 12\text{ cm}\) thành \(13\) hình chữ nhật \(4\text{ cm} \times 3\text{ cm}\).</figcaption>
</figure>

**Nhận xét.** Có nhiều bạn gửi bài đến tòa soạn và có lời giải đúng. Các bạn sau có lời giải tốt và ngắn gọn: *Nguyễn Công Hải, Vũ Minh Khải, Nguyễn Công Hùng*, 8A3, THCS Lâm Thao, Lâm Thao; *Lương Tùng Lâm*, 8H, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Nguyễn Sỹ Huy*, 9A, THCS Kiến Quốc, Kiến Thụy, **Hải Phòng**; *Nguyễn Khánh Huyền*, 9B, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Trần Quang Tài*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Thị Kiều Trang*, 9A, THCS Nguyễn Hiền, Nam Thanh, Nam Trực, **Nam Định**; *Trần Đức Anh, Nguyễn Ngọc Linh, Nguyễn Vân Khánh*, 6A1; *Phạm Đức Trí*, 6A2; *Bùi Minh Đức*, 6A4, THCS Giảng Võ, Ba Đình, **Hà Nội**.

**TRỊNH HOÀI DƯƠNG**

### Bài 10(178)

**Đề bài.** Cho tam giác nhọn $$ABC$$ không cân. Gọi $$M, N$$ thứ tự là trung điểm của $$CB, CA$$. Vẽ các đường cao $$AA_1, BB_1$$ của tam giác. Giả sử $$A_1B_1$$ và $$MN$$ cắt nhau tại $$T$$. Chứng minh rằng $$TC$$ vuông góc với đường thẳng Euler của tam giác $$ABC$$ (Đường thẳng Euler của tam giác là đường thẳng đi qua trọng tâm, trực tâm và tâm đường tròn ngoại tiếp của tam giác đó).

**Lời giải.** Gọi $$(O)$$ là đường tròn ngoại tiếp và $$H$$ là trực tâm của tam giác $$ABC$$; $$D$$ là giao điểm thứ hai của $$CT$$ và $$(O)$$; $$K$$ là trung điểm của $$CD$$.

<figure class="ttt-figure">
  <img src="/public/ttt/180-181/figures/cont-35-bai-10-178-fig1.svg" alt="Hình vẽ Bài 10(178): Đường thẳng Euler vuông góc với CT" />
  <figcaption>Minh họa đường tròn \((O)\), trực tâm \(H\), trung điểm \(K\) của \(CD\) và \(OH \perp CT\).</figcaption>
</figure>

Dễ thấy $$M, N, K$$ theo thứ tự là hình chiếu của $$O$$ trên $$CB, CA, CD$$.

Do đó $$OK \perp CK \equiv CT$$ và tứ giác $$CKNM$$ nội tiếp. $$(1)$$

Vì $$M, N$$ theo thứ tự là trung điểm của $$CB, CA$$ nên $$MN \parallel BA$$.

Vì $$A_1, B_1$$ theo thứ tự là hình chiếu của $$A, B$$ trên $$CB, CA$$ nên tứ giác $$ABA_1B_1$$ nội tiếp.

Vậy $$\widehat{CMN} = \widehat{CBA} = \widehat{CB_1A_1}$$.

Do đó tứ giác $$A_1B_1NM$$ nội tiếp. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra

$$TC \cdot TK = TM \cdot TN = TA_1 \cdot TB_1.$$

Do đó tứ giác $$CKB_1A_1$$ nội tiếp.

Kết hợp với $$HB_1 \perp CB_1$$, suy ra

$$HK \perp CK \equiv CT. \quad (3)$$

Từ $$(1)$$ và $$(3)$$ suy ra $$H, O, K$$ thẳng hàng và $$OH \perp CT$$.

**Nhận xét.** Các bạn sau có lời giải tốt: *Nguyễn Đăng Khoa*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Huỳnh Nguyên Phúc*, 9A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**.

**NGUYỄN MINH HÀ**
