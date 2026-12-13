---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 166)"
slug: ket-qua-giai-toan-qua-thu
section: "Kết quả Giải toán qua thư"
author: "Vũ Thị Mai"
issue: "168-169"
month: 2
year: 2017
magazine_pages: "32"
lang: vi
permalink: /ttt/168-169/ket-qua-giai-toan-qua-thu/
---

### Bài 1(166)

Tìm các số nguyên dương $$x, y, z$$ thỏa mãn $$x^2 + y^3 + z^4 = 90$$.

*Lời giải.* Ta có $$x^2 + y^3 + z^4 = 90$$ (với $$x, y, z \in \mathbb{Z}$$, $$x, y, z > 0$$). Suy ra $$z^4 \le 90 \Rightarrow z \in \{1; 2; 3\}$$.

- Với $$z = 1$$ ta có $$x^2 + y^3 = 89$$. Suy ra $$y^3 \le 89 \Rightarrow y \in \{1; 2; 3; 4\}$$. Từ đó $$x^2 \in \{88; 81; 62; 25\}$$. Suy ra các giá trị của $$x$$ thỏa mãn là $$\{9; 5\}$$.
- Với $$z = 2$$ ta có $$x^2 + y^3 = 74$$. Suy ra $$y^3 \le 74 \Rightarrow y \in \{1; 2; 3; 4\}$$. Từ đó $$x^2 \in \{73; 66; 47; 10\}$$. Trong trường hợp này không có giá trị nào của $$x$$ thỏa mãn.
- Với $$z = 3$$ ta có $$x^2 + y^3 = 9$$. Suy ra $$y^3 \le 9 \Rightarrow y \in \{1; 2\}$$. Từ đó $$x^2 \in \{8; 1\}$$. Suy ra giá trị của $$x$$ thỏa mãn là $$\{1\}$$.

Vậy các số nguyên dương $$(x; y; z)$$ cần tìm là $$(9; 2; 1), (1; 2; 3), (5; 4; 1)$$.

**Nhận xét.** Nhiều bạn gửi bài có hướng giải đúng, tuy nhiên một số bạn tính nhầm trong quá trình tính toán. Các bạn sau có lời giải tốt: *Nguyễn Công Hải; Đặng Thái Tuấn; Nguyễn Công Hùng*, 7A3; *Bùi Nhật Minh; Trần Quang Đạt*, 6A3, THCS Lâm Thao; *Nguyễn Đức Hiếu*, 7B, THCS Cao Mại, Lâm Thao, **Phú Thọ**; *Nguyễn Trọng Đức; Phan Kim Anh*, 7C, THCS Cao Xuân Huy, Diễn Châu, **Nghệ An**; *Trần Hà Nhi*, 7B; *Dương Anh Quân; Bùi Hồng Quân*, 7C, THCS Hoàng Xuân Hãn, Đức Thọ; *Đinh Tùng Linh; Nguyễn Thùy Trang; Phạm Đăng Khoa*, 7G, THCS Phan Huy Chú, Thạch Hà, **Hà Tĩnh**; *Lê Đức Chính*, 6B, THCS Nhữ Bá Sỹ, thị trấn Bút Sơn, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Huỳnh Ngọc Anh*, 6A, THCS Nguyễn Chí Thanh, Đông Hòa, **Phú Yên**; *Lê Phạm Kiều Duyên*, 6A3, THCS Nguyễn Nghiêm, TP. Quảng Ngãi, **Quảng Ngãi**; *Nguyễn Thị Thanh Hằng*, 6A4, THCS Yên Lạc, Yên Lạc; *Tống Phú Lâm*, THCS Lý Tự Trọng, Bình Xuyên, **Vĩnh Phúc**.

*Vũ Thị Mai*

### Bài 2(166)

Cho tam giác $$ABC$$ vuông tại $$A$$ ($$AB < AC$$), đường cao $$AH$$. Trên tia đối của tia $$HA$$ lấy điểm $$D$$ sao cho $$AD = BC$$. Chứng minh rằng $$AB + CD < AC + BD$$.

*Lời giải.* Vì $$AB < AC$$ nên $$HB < HC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/ket-qua-giai-toan-qua-thu-fig1.svg" alt="Tam giác ABC vuông tại A, đường cao AH, điểm D trên tia đối HA sao cho AD = BC">
  <figcaption>Hình vẽ lời giải Bài 2(166)</figcaption>
</figure>

Gọi $$M$$ là trung điểm của $$BC$$ thì $$MA = \frac{BC}{2}$$.

Suy ra $$AH < AM = \frac{BC}{2} = \frac{AD}{2}$$.

Do đó $$2AH < AH + HD$$, từ đó $$AH < HD$$.

Lấy điểm $$E$$ trên đoạn thẳng $$HC$$ sao cho $$HE = HB$$, lấy điểm $$F$$ trên đoạn thẳng $$HD$$ sao cho $$HF = HA$$.

Ta có $$\triangle AHB = \triangle FHE$$ (c.g.c). Suy ra $$AB = EF$$.

Ta lại có $$DB = DE$$ và $$AC = FC$$. $$(1)$$

Gọi $$I$$ là giao điểm của $$DE$$ và $$FC$$.

Ta có $$EF < IE + IF$$; $$CD < ID + IC$$.

Suy ra $$EF + CD < DE + FC$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$, suy ra $$AB + CD < AC + BD$$.

**Nhận xét.** Các bạn sau có lời giải ngắn gọn được khen: *Đào Minh Châu, Nguyễn Thảo Linh, Phạm Gia Hiếu*, 7A1, THCS Hồng Bàng, Hồng Bàng, **Hải Phòng**; *Nguyễn Công Hải, Nguyễn Minh Tiến, Vũ Minh Khải*, 7A3, THCS Lâm Thao, Lâm Thao; *Đỗ Phúc Huân*, 7H, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Nguyễn Huy Hoàng, Nguyễn Thiên Trúc Anh*, 7B, THCS Lý Nhật Quang, Đô Lương; *Cao Bá Hướng*, 7A, THCS Cao Xuân Huy, Diễn Châu, *(còn tiếp ở trang 33)*

*(Tiếp theo trang 32 — Kết quả Thi giải toán qua thư kì 166)*

**Nghệ An**; *Phan Thành Cường*, 7/4, THCS Lê Văn Thiêm, TP. Hà Tĩnh; *Nguyễn Hưng Phát*, *Trần Quốc Anh*, 7B, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**.

*HỒ QUANG VINH*

### Bài 3(166)

Cho $$2016$$ số tự nhiên bất kì. Chứng minh rằng luôn tồn tại hai số trong các số đó có tổng hoặc hiệu chia hết cho $$4028$$.

**Lời giải.** Một số tự nhiên bất kì khi chia cho $$4028$$ chỉ có thể dư $$0, 1, 2, 3, \dots, 4027$$. Ta chia các số dư đó vào $$2015$$ nhóm như sau: $$(0)$$, $$(1;\; 4017)$$; $$(2;\; 4016)$$; $$(3;\; 4015)$$; $$\dots$$; $$(2013;\; 2015)$$; $$(2014)$$.

Lấy $$2016$$ số đã cho chia cho $$4028$$ ta được $$2016$$ số dư. Theo nguyên lí Dirichlet thì tồn tại ít nhất hai số dư thuộc cùng một nhóm trong $$2015$$ nhóm trên. Suy ra hai số có số dư tương ứng có tổng hoặc hiệu chia hết cho $$4028$$.

**Nhận xét.** Có rất nhiều bạn gửi bài về tòa soạn, nhiều bạn trình bày chưa thật tốt, có bạn còn nói *có 2016 số nên tồn tại hai số thuộc cùng một nhóm trên*. Các bạn sau trình bày tốt được khen kì này: *Trần Hà Nhi*, *Hà Trung Chiến*, 7B, THCS Hoàng Xuân Hãn, Đức Thọ; *Phan Thành Cường*, *Lê Đăng Phú Quý*, 7/4, THCS Lê Văn Thiêm, TP. Hà Tĩnh; *Tập thể lớp 7G*, THCS Phan Huy Chú, Thạch Hà, **Hà Tĩnh**; *Tập thể lớp 7C*, THCS Cao Xuân Huy, Diễn Châu, **Nghệ An**; *Đỗ Phúc Huân*, 7H, THCS Văn Lang, Văn Lang; *Bùi Anh Tuấn*, *Nguyễn Thanh Sơn*, *Ngô Văn Thọ*, 6A3, *Hà Minh Nhật*, *Hạ Hiền Lương*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Lê Phạm Kiều Duyên*, 6A3, THCS Nguyễn Nghiêm, TP. Quảng Ngãi, **Quảng Ngãi**; *Phạm Gia Hiếu*, 7A1, THCS Hồng Bàng, Hồng Bàng; *Nguyễn An Thịnh*, 6A5, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**.

*NGUYỄN NGỌC HÂN*

### Bài 4(166)

Giải phương trình

$$\sqrt{136 - x^2} + \sqrt{106 - x^2} = \frac{60}{x}.$$

**Lời giải.** ĐKXĐ: $$136 - x^2 \ge 0;\; 106 - x^2 \ge 0;\; x \ne 0$$.

Vì vế trái của phương trình không âm nên từ điều kiện trên suy ra $$0 < x < \sqrt{106}$$.

Đặt $$a = \sqrt{136 - x^2};\; b = \sqrt{106 - x^2}$$ ($$a > b \ge 0$$).

Ta có

$$\begin{cases} a + b = \dfrac{60}{x} \\ a^2 - b^2 = 30 \end{cases} \Leftrightarrow \begin{cases} a + b = \dfrac{60}{x} \\ (a - b)(a + b) = 30 \end{cases} \Leftrightarrow \begin{cases} a + b = \dfrac{60}{x} \\ a - b = \dfrac{x}{2}. \end{cases}$$

Suy ra $$2a = \frac{60}{x} + \frac{x}{2} \Leftrightarrow 2\sqrt{136 - x^2} = \frac{60}{x} + \frac{x}{2} \Leftrightarrow 4x\sqrt{136 - x^2} = 120 + x^2$$. $$(2)$$

Vì hai vế của $$(2)$$ đều không âm nên bình phương hai vế của $$(2)$$, ta được

$$16x^2(136 - x^2) = (120 + x^2)^2 \Leftrightarrow 17x^4 - 1936x^2 + 14400 = 0$$

$$\Leftrightarrow (x^2 - 8)(17x^2 - 1800) = 0 \Leftrightarrow \left[\begin{array}{l} x = \pm 2\sqrt{2} \\ x = \pm \dfrac{30\sqrt{34}}{17}. \end{array}\right.$$

Kết hợp với điều kiện và thử lại thì phương trình có hai nghiệm là $$x = 2\sqrt{2};\; x = \frac{30\sqrt{34}}{17}$$.

**Nhận xét.** Có thể giải bài toán bằng cách nhân cả hai vế của phương trình với $$\sqrt{136 - x^2} - \sqrt{106 - x^2} > 0$$ (biểu thức liên hợp của vế trái), suy ra $$\sqrt{136 - x^2} - \sqrt{106 - x^2} = \frac{x}{2}$$; kết hợp với đầu bài ta được $$2\sqrt{136 - x^2} = \frac{60}{x} + \frac{x}{2}$$; sau đó giải như trên.

Các bạn sau có bài giải tốt: *Nguyễn Hữu Trung Kiên*, *Nguyễn Thu Hiền*, *Nguyễn Thùy Dương*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Tạ Nam Khánh*, *Thiều Ngọc Tuấn*, *Bùi Anh Tuấn*, *Phạm Thành Dũng*, *Lê Ngọc Hoa*, *Trần Bình Minh*, 9E1, THCS Vĩnh Tường, Vĩnh Tường, *Bùi Tuấn Anh*, *Nguyễn Trúc Quỳnh*, 9A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Trung Thế*, *Diêm Đăng Hoàng*, *Trần Văn Chiến*, 9A1, THCS Chất Lượng Cao Mai Sơn, Mai Sơn, **Sơn La**; *Nguyễn Thị Ngọc Anh*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Hồ Xuân Việt Anh*, 9A, THCS Hồ Xuân Hương, Quỳnh Lưu, **Nghệ An**; *Trần Đình Hoan*, 8/1, THCS Lê Văn Thiêm, **Hà Tĩnh**.

*NGUYỄN ANH DŨNG*

### Bài 5(166)

Giải hệ phương trình

$$\begin{cases} x^3 + y = 2 \\ y^3 + x = 2. \end{cases}$$

**Lời giải.** Cộng và trừ theo vế của hai phương trình trên ta được

$$\begin{cases} (x + y)(x^2 - xy + y^2 + 1) = 4 \\ (x - y)(x^2 + xy + y^2 - 1) = 0 \end{cases}$$

$$\Leftrightarrow \begin{cases} x = y \\ x^3 + x = 2 \end{cases} \text{ (I)} \quad \text{hoặc} \quad \begin{cases} x^2 + xy + y^2 - 1 = 0 \\ (x + y)(x^2 - xy + y^2 + 1) = 4. \end{cases} \text{ (II)}$$

Giải hệ (I) ta được $$x = y = 1$$.

Xét hệ

$$\begin{cases} x^2 + xy + y^2 - 1 = 0 & (1) \\ (x + y)(x^2 - xy + y^2 + 1) = 4. & (2) \end{cases}$$

Từ $$(2)$$, suy ra $$x + y > 0$$.

Đặt $$x + y = a$$ ($$a > 0$$); $$xy = b$$, ta được

$$\begin{cases} a^2 - b = 1 & (3) \\ a(1 - b) = 2. & (4) \end{cases}$$

Vì $$a > 0$$ nên từ $$(4)$$ suy ra $$b < 1$$; kết hợp với $$(3)$$ ta được $$a^2 < 2 \Rightarrow 0 < a < \sqrt{2}$$.

Từ $$(3)$$ suy ra $$b = a^2 - 1$$, thay vào $$(4)$$, ta được

$$a^3 - 2a + 2 = 0. \quad (5)$$

- Nếu $$0 < a \le 1$$ thì $$a^3 - 2a + 2 = a^3 + 2(1 - a) > 0$$.
- Nếu $$1 < a < \sqrt{2}$$ thì $$a^3 - 2a + 2 = (a - 1)^3 + 3a(a - 1) + (3 - 2a) > 0$$.

Do đó với $$0 < a < \sqrt{2}$$ phương trình $$(5)$$ không có nghiệm. Suy ra hệ (II) vô nghiệm.

Vậy hệ phương trình có nghiệm $$(x;\; y) = (1;\; 1)$$.

**Nhận xét.** Có rất nhiều bạn tham gia giải bài, các bạn sau có lời giải đúng được khen kì này: *Nguyễn Tiến Dũng*, 9A3, THCS Trần Đăng Ninh, TP. Nam Định, **Nam Định**; *Diên Đăng Hoàng*, *Trần Văn Chiến*, 9A1, THCS Chất lượng cao Mai Sơn, Mai Sơn, **Sơn La**; *Nguyễn Thu Hằng*, 8D, THCS Cao Mại; *Nguyễn Hà Phương*, 8D, *Nguyễn Công Hải*, 7A3, *Bùi Thùy Linh*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Trúc Quỳnh*, *Bùi Tuấn Anh*, *Dương Tiến Đạt*, *Nguyễn Ánh Linh*, *Trần Thu Phương*, *Phạm Minh Đăng*, 9A2, THCS Yên Lạc, Yên Lạc; *Đàm Quang Anh*, 8E1; *Lê Ngọc Hoa*, *Tạ Nam Khánh*, 9E1, THCS Vĩnh Tường, Vĩnh Tường; *Mai Thanh Tâm*, 8A, THCS Lý Tự Trọng, Bình Xuyên, **Vĩnh Phúc**; *Trần Quang Tài*, 8A1, *Nguyễn Ngọc Ánh*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Trần Đình Hoan*, 8/1, THCS Lê Văn Thiêm, TP. Hà Tĩnh, **Hà Tĩnh**; *Vũ Duy Linh*, 7A6, THCS Hồng Bàng, Hồng Bàng, **Hải Phòng**.

*PHÙNG KIM DUNG*

### Bài 6(166)

Tìm các số nguyên dương $$x, y, z$$ thỏa mãn $$1 + 4 \cdot 3^x + 4 \cdot 3^y = z^2$$. $$(1)$$

**Lời giải.** Xét phương trình $$1 + 4 \cdot 3^x + 4 \cdot 3^y = z^2$$ $$(1)$$ với $$x, y, z$$ là các số nguyên dương và $$z < 200$$.

Do $$z$$ là số lẻ nên đặt $$z = 2k + 1$$ ($$k$$ nguyên, $$2 \le k < 100$$), thì $$z^2 - 1 = (z - 1)(z + 1) = 4k(k + 1)$$ thay vào $$(1)$$ ta được $$3^x + 3^y = k(k + 1)$$. Vì vai trò của $$x$$ và $$y$$ bình đẳng nên giả sử rằng $$x \le y$$, đặt $$y = x + t$$ với $$t$$ là số tự nhiên, lúc đó $$(1)$$ trở thành

$$3^x(1 + 3^t) = k(k + 1). \quad (2)$$

Dễ thấy $$(k, k + 1) = 1$$, $$(3^x, 1 + 3^t) = 1$$, do đó $$3^x$$ hoặc là ước của $$k$$ hoặc là ước của $$k + 1$$. Xét từng trường hợp đó với $$k < 100$$ và các số $$r, s$$ dưới đây đều là các số tự nhiên.

- **TH 1.** Giả sử $$3^x$$ là ước của $$k$$, đặt $$k = 3^x h$$ $$(3)$$, thay vào $$(2)$$ được $$1 + 3^t = h(3^x h + 1) \Leftrightarrow h - 1 = 3^t - 3^x h^2$$. $$(4)$$  
  Xét các trường hợp sau:
  - a) Nếu $$h = 1$$ thì $$3^t = 3^x$$ nên $$t = x$$, từ đó $$y = 2x$$, $$k = 3^x$$, $$z = 2 \cdot 3^x + 1$$, thỏa mãn $$(1)$$ với $$x$$ là số nguyên dương tùy ý. Với $$z = 2 \cdot 3^x + 1 < 200$$ ta có các nghiệm $$(x;\; y;\; z)$$ là $$(1;\; 2;\; 6)$$, $$(2;\; 4;\; 19)$$, $$(3;\; 6;\; 55)$$, $$(4;\; 8;\; 163)$$.
  - b) Nếu $$h > 1$$ thì từ $$(4)$$ có $$t > x \ge 1$$ và $$h - 1 = 3^x(3^{t - x} - h^2)$$, đặt $$3^{t - x} - h^2 = r$$ và $$h - 1 = 3^x r$$, từ đó $$3^{t - x} = h^2 + r = h^2 - 1 + r + 1 = (h - 1)(h + 1) + r + 1$$, hay là $$3^{t - x} = 3^x r(3^x r + 2) + r + 1$$, suy ra $$r + 1$$ phải là bội của $$3$$, đặt $$r + 1 = 3s > 0$$, thay vào phương trình trên được

$$3^{t - x} = 3^{2x}(r + 1)(r - 1) + 3^{2x} + 2 \cdot 3^x(r + 1) - 2 \cdot 3^x + 3s$$

$$\Leftrightarrow 3^{t - x - 1} = 3^{2x} s(3s - 2) + 3^{2x - 1} + 2 \cdot 3^x s - 2 \cdot 3^{x - 1} + s. \quad (5)$$

  Kết hợp với $$(3)$$, $$r + 1 = 3s$$ và $$k < 100$$ thì $$s < 4$$.
  - Nếu $$x = 1$$ từ $$(5)$$ suy ra $$s - 2$$ là bội của $$3$$, nên $$s = 2$$, thay vào $$(5)$$ được $$3^{t - 2} = 87$$ (loại).
  - Nếu $$x \ge 2$$ từ $$(5)$$ suy ra $$s$$ là bội của $$3$$, nên $$s = 3$$, thay vào $$(5)$$ suy ra $$x = 2$$ và $$3^{t - 4} = 594$$ (loại).

- **TH 2.** Giả sử $$3^x$$ là ước của $$k + 1$$, đặt $$k + 1 = 3^x h$$ $$(6)$$, thay vào $$(2)$$ được $$1 + 3^t = h(3^x h - 1) \Leftrightarrow h + 1 = 3^x h^2 - 3^t$$. $$(7)$$  
  Xét các trường hợp sau:
  - a) Nếu $$h = 1$$ thì $$(7)$$ trở thành $$2 = 3^t(3^{x - t} - 1)$$ nên $$t = 0, x = 1$$, từ đó $$y = x = 1, k = 2, z = 5$$, thỏa mãn $$(1)$$.
  - b) Nếu $$h > 1$$ và $$1 \le x \le t$$ thì từ $$(7)$$ có $$h + 1 = 3^x(h^2 - 3^{t - x})$$, đặt $$h + 1 = 3^x r$$ $$(8)$$ và $$h^2 - 3^{t - x} = r$$ nên $$r - 1 + 3^{t - x} = h^2 - 1 = (h + 1)(h + 1 - 2) \Leftrightarrow r - 1 + 3^{t - x} = 3^x r(3^x r - 2)$$. $$(9)$$
    - Nếu $$t = x \ge 1$$ từ $$(9)$$ có $$r = 3^x r(3^x r - 2)$$, điều này không xảy ra (loại).
    - Nếu $$t > x \ge 1$$ từ $$(9)$$ suy ra $$r - 1$$ chia hết cho $$3$$, đặt $$r - 1 = 3s$$, thay vào phương trình trên được $$s + 3^{t - x - 1} = 3^{x - 1}(3s + 1)(3^{x + 1}s + 3^x - 2)$$, suy ra $$s$$ là bội của $$3$$. Từ $$(6)$$, $$(8)$$, $$r - 1 = 3s$$ và $$k < 100$$ rút ra $$s < 5$$ nên chỉ có thể là $$s = 0$$ hoặc $$s = 3$$.
    - Thay $$s = 0$$ vào PT trên được $$3^{t - x - 1} = 3^{x - 1}(3^x - 2)$$, điều này xảy ra khi $$x = 1, t = 2$$, nên $$y = 3, r = 1, h = 2, k = 5, z = 11$$, thỏa mãn $$(1)$$.
    - Thay $$s = 3$$ vào PT trên, suy ra $$x = 2$$, dẫn đến $$3^{t - 4} = 879$$ (loại).
  - c) Nếu $$h > 1$$ và $$1 \le t \le x$$ thì từ $$(7)$$ có $$h + 1 = 3^t(3^{x - t} h^2 - 1)$$, đặt $$h + 1 = 3^t r$$ và $$3^{x - t} h^2 - 1 = r$$ nên $$r + 1 = 3^{x - t}(h^2 - 1) + 3^{x - t} = 3^{x - t}(h + 1)(h + 1 - 2) + 3^{x - t} \Leftrightarrow r + 1 = 3^x r(3^t r - 2) + 3^{x - t}$$. Lập luận tương tự như trường hợp b, dẫn đến phương trình vô nghiệm.

Bài toán có các nghiệm $$(x;\; y;\; z)$$ với $$x \le y$$ và $$z < 200$$ là $$(1;\; 1;\; 5)$$, $$(1;\; 3;\; 11)$$, $$(1;\; 2;\; 6)$$, $$(2;\; 4;\; 19)$$, $$(3;\; 6;\; 55)$$, $$(4;\; 8;\; 163)$$.

**Nhận xét.** Đề bài đã được thêm điều kiện $$z < 200$$ để lời giải không quá phức tạp. Bạn đọc có thể giải tương tự như trên đối với số $$z$$ lớn hơn nữa. Nhiều bạn ngộ nhận: $$A \cdot B = M \cdot N$$ mà $$(M, N) = 1$$, suy ra $$A = M, B = N$$ hoặc $$A = N, B = M$$ dẫn đến thiếu nghiệm.

Chỉ có một bạn có lời giải tốt: *Tạ Nam Khánh*, 9E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**.

*NGUYỄN HIỆP*

### Bài 7(166)

Cho các số dương $$a, b, c$$ thỏa mãn $$a + b + c = \frac{3}{2}$$. Tìm giá trị nhỏ nhất của biểu thức

$$P = \frac{1 + b}{1 + 4a^2} + \frac{1 + c}{1 + 4b^2} + \frac{1 + a}{1 + 4c^2}.$$

**Lời giải.** Ta có $$(2a - 1)^2 \ge 0 \Rightarrow 1 + 4a^2 \ge 4a$$.

Do đó

$$\frac{1 + b}{1 + 4a^2} = b + 1 - \frac{4a^2(b + 1)}{1 + 4a^2} \ge b + 1 - \frac{4a^2(b + 1)}{4a} = b + 1 - a - ab. \quad (1)$$

Chứng minh tương tự, ta được

$$\frac{1 + c}{1 + 4b^2} \ge c + 1 - b - bc; \quad (2)$$

$$\frac{1 + a}{1 + 4c^2} \ge a + 1 - c - ca. \quad (3)$$

Cộng theo vế của $$(1)$$, $$(2)$$, $$(3)$$ ta được

$$P \ge 3 - (ab + bc + ca) \ge 3 - \frac{(a + b + c)^2}{3} = \frac{9}{4}.$$

Vậy $$\min P = \frac{9}{4}$$ khi $$a = b = c = \frac{1}{2}$$.

**Nhận xét.** Đây là bài toán bất đẳng thức dùng kĩ thuật AM-GM ngược dấu rất hay gặp, có nhiều bạn tham gia giải bài. Một số bạn biến đổi dài mới đi đến kết quả. Các bạn sau đây có lời giải tốt: *Nguyễn Đức Phú*, 9A1, THCS Nghi Hương, Cửa Lò, **Nghệ An**; *Nguyễn Tiến Dũng*, 9A3, THCS Trần Đăng Ninh, TP. Nam Định, **Nam Định**; *Nguyễn Tiến Phong*, 8A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Tạ Nam Khánh*, *Bùi Anh Tuấn*, *Phạm Thành Dũng*, 9E1, THCS Vĩnh Tường, Vĩnh Tường; *Dương Tiến Đạt*, *Trần Thu Phương*, *Phạm Minh Đăng*, 9A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Thu Hiền*, *Bùi Trọng Vinh*, *Nguyễn Thùy Dương*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Lê Thị Hằng Nhi*, *Phan Thị Thu Hoài*, *Phạm Hiếu Ngân*, *Nguyễn Trung Kiên*, *Phạm Huyền Trang*, *Trần Thị Kim Oanh*, 8A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**.

*CAO VĂN DŨNG*

### Bài 8(166)

Cho đa giác đều có $$20$$ đỉnh là $$A_1, A_2, A_3, \dots, A_{20}$$. Tại các đỉnh $$A_1, A_2$$ viết dấu $$(-)$$, tại các đỉnh còn lại viết dấu $$(+)$$. Người ta thực hiện trò chơi như sau: mỗi lần đổi dấu đồng thời ở $$5$$ đỉnh liên tiếp của đa giác, dấu $$(-)$$ thành dấu $$(+)$$, dấu $$(+)$$ thành dấu $$(-)$$. Hỏi sau nhiều lần thực hiện trò chơi có nhận được kết quả: tại các đỉnh $$A_3, A_4$$ viết dấu $$(-)$$, các đỉnh còn lại viết dấu $$(+)$$ được không? Vì sao?

**Lời giải.** *(Theo bạn Tạ Nam Khánh, 9E1, THCS Vĩnh Tường, Vĩnh Phúc)*

Giả sử sau một số lần thực hiện trò chơi thì tại các đỉnh $$A_3, A_4$$ viết dấu $$(-)$$, các đỉnh còn lại viết dấu $$(+)$$.

Xét tập hợp

$$S = \{A_{20}, A_1, A_5, A_6, A_{10}, A_{11}, A_{15}, A_{16}\}.$$

Mỗi lần ta đổi dấu $$5$$ đỉnh liên tiếp, có đúng $$2$$ đỉnh thuộc tập $$S$$ đổi dấu.

- Nếu $$2$$ đỉnh cùng viết dấu $$(+)$$ thì sau bước đổi dấu cả $$2$$ đỉnh cùng viết dấu $$(-)$$.
- Nếu $$2$$ đỉnh cùng viết dấu $$(-)$$ thì sau bước đổi dấu cả $$2$$ đỉnh cùng viết dấu $$(+)$$.
- Nếu trong $$2$$ đỉnh có một đỉnh viết dấu $$(+)$$, một đỉnh viết dấu $$(-)$$ thì sau bước đổi dấu vẫn có một đỉnh viết dấu $$(+)$$ và một đỉnh viết dấu $$(-)$$.

Như vậy, sau mỗi bước số dấu $$(-)$$ trong $$S$$ sẽ hoặc giữ nguyên, hoặc tăng lên $$2$$, hoặc giảm đi $$2$$. Tức là số đỉnh viết dấu $$(-)$$ trong $$S$$ có tính chẵn lẻ không thay đổi.

Ban đầu trong $$S$$ có $$1$$ đỉnh mang dấu $$(-)$$ là $$A_1$$, nên số đỉnh viết dấu $$(-)$$ trong $$S$$ luôn là một số lẻ. $$(1)$$

Mặt khác, khi các đỉnh $$A_3, A_4$$ viết dấu $$(-)$$, các đỉnh còn lại viết dấu $$(+)$$ thì số đỉnh viết dấu $$(-)$$ trong $$S$$ là $$0$$, là một số chẵn (mâu thuẫn với $$(1)$$).

Vậy không thể xảy ra trường hợp tại các đỉnh $$A_3, A_4$$ viết dấu $$(-)$$, các đỉnh còn lại viết dấu $$(+)$$.

**Nhận xét.** Đây là một bài toán tổ hợp khá hay, thuộc chủ đề về bất biến. Bài toán này có rất nhiều cách sử dụng bất biến khác nhau. Ngoài cách sử dụng bất biến như lời giải của bạn Khánh, ta có thể tham khảo ý tưởng của tác giả bài toán. Ta chia $$20$$ đỉnh này thành năm nhóm $$(A_1, A_6, A_{11}, A_{16})$$, $$(A_2, A_7, A_{12}, A_{17})$$, $$(A_3, A_8, A_{13}, A_{18})$$, $$(A_4, A_9, A_{14}, A_{19})$$, $$(A_5, A_{10}, A_{15}, A_{20})$$. Mỗi lần đổi dấu $$5$$ đỉnh liên tiếp thì số dấu $$(-)$$ trong mỗi nhóm cùng tăng hoặc cùng giảm đi $$1$$. Như vậy số dấu $$(-)$$ trong nhóm thứ ba, nhóm thứ tư và nhóm thứ năm luôn bằng nhau. Mặt khác, nếu ta thực hiện được yêu cầu bài toán thì số dấu $$(-)$$ trong nhóm thứ ba và nhóm thứ tư là $$1$$, còn nhóm thứ năm không chứa dấu $$(-)$$ nào (vô lí).

Các bạn sau có lời giải đúng: *Tạ Nam Khánh*, *Lê Ngọc Hoa*, *Thiều Ngọc Tuấn*, *Bùi Anh Tuấn*, 9E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**.

*TRỊNH HOÀI DƯƠNG*

### Bài 9(166)

Một quan hệ hai ngôi (hoặc quan hệ) từ tập $$A$$ đối với tập $$B$$ là một tập con $$R$$ của tập hợp $$A \times B$$ gồm các phần tử $$(a, b)$$ nào đó, trong đó $$a \in A, b \in B$$.

Chúng ta viết $$a R b$$ hoặc $$a \not R b$$ tùy theo $$(a, b) \in R$$ hay $$(a, b) \notin R$$.

Hãy xác định đâu là quan hệ từ $$A = \{a, b, c\}$$ đến $$B = \{1, 2\}$$.

a) $$R_1 = \{(a, 2),\; (b, 1)\}$$;  
b) $$R_2 = \{(c, 1),\; (c, 2),\; (a, 2)\}$$;  
c) $$R_3 = \{(a, 1),\; (a, 2),\; (c, 2)\}$$;  
d) $$R_4 = A \times B$$;  
e) $$R_5 = \varnothing$$.

**Lời giải.** $$R_1$$ là tập con có $$2$$ phần tử của tập $$A \times B$$, $$R_2$$ và $$R_3$$ là các tập con có $$3$$ phần tử của tập $$A \times B$$, $$R_4$$ là tập con có đầy đủ $$6$$ phần tử của tập $$A \times B$$, còn $$R_5$$ là tập con không có phần tử nào của tập $$A \times B$$.

Vậy mỗi tập nói trên đều xác định quan hệ hai ngôi từ tập $$A$$ đến tập $$B$$.

**Nhận xét.** Các bạn sau có câu trả lời đúng: *Tạ Nam Khánh*, *Trần Bình Minh*, *Bùi Anh Tuấn*, *Thiều Ngọc Tuấn*, *Phạm Thành Dũng*, 9E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**.

*NGUYỄN VIỆT HẢI*

### Bài 10(166)

Cho tam giác $$ABC$$, các điểm $$E, F$$ thứ tự thuộc các cạnh $$AC, AB$$ sao cho $$EF \parallel BC$$. Lấy $$P, Q$$ thuộc cạnh $$BC$$ sao cho $$BP < BQ$$ và $$\widehat{PAB} = \widehat{QAC}$$. Gọi $$M$$ và $$N$$ thứ tự là hình chiếu vuông góc của $$C$$ trên $$QE$$ và $$B$$ trên $$PF$$. Đường tròn ngoại tiếp các tam giác $$AME$$ và $$ANF$$ cắt nhau tại $$R$$ khác $$A$$. Chứng minh rằng $$AR$$ đi qua trung điểm của $$EF$$.

**Lời giải.** Gọi $$I$$ là giao điểm của $$EF$$ và $$AR$$; $$(O_1), (O_2)$$ theo thứ tự là đường tròn ngoại tiếp các tam giác $$AME, ANF$$; $$S, T$$ theo thứ tự là giao điểm thứ hai của $$BN$$ và $$(O_1)$$, $$CM$$ và $$(O_2)$$; $$K, L$$ theo thứ tự là hình chiếu của $$S, T$$ trên $$BC$$; $$U, V$$ theo thứ tự là giao điểm thứ hai của $$SK$$ và $$(O_1)$$, $$TL$$ và $$(O_2)$$.

Vì $$SK \perp PK;\; SN \perp PN$$ nên tứ giác $$SNPK$$ nội tiếp.

Từ đó, chú ý rằng tứ giác $$AFNS$$ nội tiếp, suy ra

$$BF \cdot BA = BN \cdot BS = BP \cdot BK.$$

Do đó tứ giác $$AFPK$$ nội tiếp.

Tương tự tứ giác $$AEQL$$ nội tiếp.

Kết hợp với $$UV \parallel KL;\; \widehat{BAP} = \widehat{CAQ}$$, ta có

$$\widehat{KFU} = \widehat{FKP} = \widehat{FAP} = \widehat{BAP} = \widehat{CAQ} = \widehat{EAQ} = \widehat{ELQ} = \widehat{LEV}.$$

Kết hợp với $$UK = VL$$, suy ra các tam giác vuông $$KUF, LVE$$ bằng nhau.

Do đó $$UF = VE$$. $$(1)$$

Dễ thấy $$IF \cdot IU = IA \cdot IR = IE \cdot IV$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$, theo tính chất dãy tỉ số bằng nhau ta có

$$\frac{IF}{IE} = \frac{IV}{IU} = \frac{IF + IV}{IE + IU} = \frac{FV}{EU} = 1.$$

Suy ra $$IF = IE$$.

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/cont-35-bai-10-166-fig1.svg" alt="Hình vẽ Bài 10(166) Thi giải toán qua thư" />
  <figcaption>Hình vẽ minh họa Bài 10(166): Hai đường tròn \((O_1), (O_2)\) cắt nhau tại \(A, R\) và \(AR\) đi qua trung điểm \(I\) của \(EF\).</figcaption>
</figure>

**Nhận xét.** Không có bạn nào có lời giải đúng bài toán này.

*NGUYỄN MINH HÀ*
