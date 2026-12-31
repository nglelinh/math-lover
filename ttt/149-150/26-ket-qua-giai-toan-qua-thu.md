---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 146)"
slug: "26-ket-qua-giai-toan-qua-thu"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung, Hồ Quang Vinh, Hoàng Trọng Hảo, Cao Văn Dũng, Trịnh Hoài Dương, Nguyễn Minh Hà"
issue: "149-150"
order: 260
pages: "26–28"
magazine_pages: "26–28"
month: 7
year: 2015
lang: vi
permalink: /ttt/149-150/26-ket-qua-giai-toan-qua-thu/
---

### Bài 1(146)

Biển số xe ô tô được đánh số liên tiếp từ $$0001$$ đến $$9999$$. Biển số $$3681$$ có tính chất $$3 + 6 = 8 + 1$$. Hỏi có bao nhiêu biển số có tính chất giống như tính chất của biển số $$3681$$? (Tổng của hai chữ số bên trái bằng tổng của hai chữ số bên phải).

**Lời giải.** Gọi $$abcd$$ là một biển số xe có tính chất $$a + b = c + d$$, với $$a, b, c$$ và $$d$$ là những chữ số.

Đặt $$a + b = c + d = k$$.

Ta thấy có bao nhiêu cách chọn $$ab$$ thì cũng có bấy nhiêu cách chọn $$cd$$.

Suy ra nếu có $$n$$ cách chọn $$ab$$ thì sẽ có $$n^2$$ cách chọn $$abcd$$.

Vì $$1 \le a + b \le 18$$ nên $$k \in \{1; 2; \dots; 18\}$$.

Khi $$k = 1$$ thì có $$2$$ cách chọn $$ab$$ là $$01$$ và $$10$$.

Tương tự, khi $$k = 2, 3, \dots, 9$$ thì số cách chọn $$ab$$ sẽ lần lượt là $$3, 4, \dots, 10$$.

Khi $$k = 10$$ thì có $$9$$ cách chọn $$ab$$ là $$19, 28, \dots, 91$$.

Tương tự, khi $$k = 11, 12, \dots, 18$$ thì số cách chọn $$ab$$ sẽ lần lượt là $$8, 7, \dots, 1$$.

Vậy số cách chọn $$abcd$$ là

$$
(2^2 + 3^2 + \dots + 10^2) + (9^2 + 8^2 + \dots + 1^2) = 2(2^2 + 3^2 + \dots + 9^2) + 10^2 + 1^2 = 669.
$$

Vậy có $$669$$ biển số xe thỏa mãn đề bài.

**Nhận xét.** Đây là một bài toán rất thú vị và tương đối khó nên cũng có nhiều bạn giải sai. Có bạn làm đúng đáp số nhưng mới chỉ ra cách tính bằng cách liệt kê nên dài dòng. Đáp án trên đã sử dụng *quy tắc cộng* và *quy tắc nhân* trong cách đếm số và phương pháp suy luận tương tự nên có tính tổng quát.

Đáng khen bạn *Nguyễn Đức Anh*, 6A, THCS Vĩnh Yên, TP. Vĩnh Yên, **Vĩnh Phúc** có lời giải giống đáp án. Các bạn sau cũng có lời giải tốt: *Lê Ngọc Hoa*, 7E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Hoàng Văn Bắc, Hoàng Quỳnh Chi, Nguyễn Phương Thảo, Nguyễn Anh Tú, Đào Thanh Dung*, 6A1, THCS chất lượng cao Mai Sơn, **Sơn La**; *Nguyễn Văn Thanh Sơn*, 7/1, THCS Nguyễn Khuyến, Hải Châu, **Đà Nẵng**; *Nguyễn Minh Đức*, 7A1, THCS Nhân Chính, Thanh Xuân, **Hà Nội**.

*PHÙNG KIM DUNG*

### Bài 2(146)

Cho tam giác $$ABC$$ vuông tại $$A$$. Trên các tia $$AB, AC$$ lấy tương ứng các điểm $$E, F$$ sao cho $$AE = AF = AB + AC$$. Đường thẳng qua $$A$$ vuông góc với $$BC$$ cắt $$EF$$ tại điểm $$D$$. Chứng minh $$AD = BC$$.

**Lời giải.** Trên tia đối của tia $$AC$$ lấy điểm $$K$$ sao cho $$AK = AB$$.

<figure class="ttt-figure">
<img src="/public/ttt/149-150/figures/26-ket-qua-giai-toan-qua-thu-fig1.svg" alt="Hình vẽ Bài 2(146): Tam giác vuông ABC, AE = AF = AB + AC, AK = AB, AD vuông góc BC">
<figcaption>Hình vẽ minh họa Bài 2(146).</figcaption>
</figure>

Ta thấy các tam giác $$ABK, AEF$$ vuông cân tại $$A$$.

Suy ra $$\angle AKB = \angle AEF \; (= 45^\circ)$$. $$(1)$$

Mặt khác $$\angle ACB = \angle EAD \; (= 90^\circ - \angle DAF)$$. $$(2)$$

Lại vì $$KC = KA + AC = AB + AC$$ và $$AE = AB + AC$$ nên $$KC = EA$$. $$(3)$$

Từ $$(1)$$, $$(2)$$ và $$(3)$$ suy ra $$\triangle KCB = \triangle EAD$$ (g.c.g).

Vậy $$CB = AD$$ (đpcm).

**Nhận xét.** Tất cả các bạn gửi lời giải về Tòa soạn đều đúng. Một số bạn còn trình bày dài. Các bạn sau có lời giải gọn hơn cả: *Nguyễn Quốc Trung, Nguyễn Khắc Trí*, 7A2, THCS Giảng Võ, Ba Đình, **Hà Nội**; *Tạ Kim Thanh Hiền*, 6A4, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Thùy Dương, Nguyễn Xuân Kiên, Nguyễn Hữu Trung Kiên*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Đinh Thị Quỳnh Châu*, 7C, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Thị Thảo, Phan Thị Thảo Ngân*, 7C, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Nguyễn Văn Thanh Sơn*, 7/1, THCS Nguyễn Khuyến, Hải Châu, **Đà Nẵng**; *Nguyễn Minh Duy*, 7A7, THCS Thốt Nốt, TP. Cần Thơ, **Cần Thơ**.

*HỒ QUANG VINH*

### Bài 3(146)

Giải hệ phương trình

$$
\begin{cases}
x + y + z = 9 \\
\sqrt{x + y} + \sqrt{y + z} + \sqrt{z + x} = 6.
\end{cases}
$$

**Lời giải.** Điều kiện $$x + y \ge 0, y + z \ge 0, z + x \ge 0$$.

Đặt $$\sqrt{x + y} = a, \sqrt{y + z} = b, \sqrt{z + x} = c$$.

Điều kiện $$a \ge 0, b \ge 0, c \ge 0$$.

Ta được hệ phương trình

$$
\begin{cases}
a^2 + b^2 + c^2 = 18 \quad (1) \\
a + b + c = 6. \quad (2)
\end{cases}
$$

Ta có $$(2) \Leftrightarrow a + b = 6 - c$$.

Thay vào $$(1)$$ ta được $$(6 - c)^2 - 2ab + c^2 = 18 \Leftrightarrow 2c^2 - 12c - 2ab = -18 \Leftrightarrow ab = c^2 - 6c + 9$$.

Từ đó theo định lí Viét đảo thì $$a, b$$ là hai nghiệm của phương trình $$X^2 - (6 - c)X + c^2 - 6c + 9 = 0$$. $$(3)$$

Ta tìm $$c \ge 0$$ để $$(3)$$ có hai nghiệm $$X_1, X_2 \ge 0$$.

Ta có $$\Delta = (6 - c)^2 - 4(c^2 - 6c + 9) = -3c^2 + 12c$$.

Do đó $$\Delta \ge 0 \Leftrightarrow c^2 - 4c \le 0 \Leftrightarrow 0 \le c \le 4$$.

Khi đó $$(3)$$ có hai nghiệm $$X_1, X_2$$ thỏa mãn $$X_1 X_2 = c^2 - 6c + 9 = (c - 3)^2 \ge 0$$ nên $$X_1, X_2$$ cùng dấu; $$X_1 + X_2 = 6 - c > 0$$.

Từ đó suy ra $$X_1, X_2 \ge 0$$.

Vậy với $$0 \le c \le 4$$ và $$X_{1, 2} = \dfrac{6 - c \pm \sqrt{-3c^2 + 12c}}{2}$$, hệ phương trình đã cho có nghiệm $$(x, y, z)$$ là:

$$
\left(\frac{X_1^2 + c^2 - X_2^2}{2},\; \frac{X_1^2 + X_2^2 - c^2}{2},\; \frac{X_2^2 + c^2 - X_1^2}{2}\right)
$$

hoặc

$$
\left(\frac{X_2^2 + c^2 - X_1^2}{2},\; \frac{X_2^2 + X_1^2 - c^2}{2},\; \frac{X_1^2 + c^2 - X_2^2}{2}\right).
$$

**Nhận xét.** Đây là một bài toán khó nên có ít bạn tham gia giải. Các bạn sau có lời giải tốt: *Đặng Quang Anh*, 8A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**; *Đỗ Hoài Phương*, 9C, THCS Tuyết Nghĩa, Quốc Oai, **Hà Nội**; *Tạ Nam Khánh*, 7E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Phan Bão Tuyết*, 8/4, THCS Nguyễn Thị Minh Khai, Cam Phúc Bắc, Cam Ranh, **Khánh Hòa**.

*HOÀNG TRỌNG HẢO*

### Bài 4(146)

Cho $$2015$$ số thực không âm $$a_1 \ge a_2 \ge \dots \ge a_{2015}$$ $$(1)$$ và thỏa mãn $$a_1 + a_2 \le 2015$$ $$(2)$$, $$a_3 + a_4 + \dots + a_{2015} \le 2015$$ $$(3)$$. Tìm giá trị lớn nhất của biểu thức $$P = a_1^2 + a_2^2 + \dots + a_{2015}^2$$.

**Lời giải.** Từ $$(1)$$ và $$(2)$$ suy ra

$$
0 \le a_1 \le 2015 - a_2 \Rightarrow a_1^2 \le (2015 - a_2)^2.
$$

Từ đó

$$
\begin{aligned}
P &\le (2015 - a_2)^2 + a_2^2 + a_3^2 + \dots + a_{2015}^2 \\
&= 2015^2 - 4030a_2 + 2a_2^2 + (a_3^2 + \dots + a_{2015}^2) \\
&\le 2015^2 - (a_1 + a_2 + \dots + a_{2015})a_2 + 2a_2^2 + (a_3^2 + \dots + a_{2015}^2) \quad (\text{do } (2), (3)) \\
&= 2015^2 + (a_2^2 - a_1 a_2) + (a_3^2 - a_3 a_2) + \dots + (a_{2015}^2 - a_{2015} a_2).
\end{aligned}
$$

Sử dụng $$(1)$$ ta suy ra

$$
a_2^2 - a_1 a_2 \le 0,\; a_3^2 - a_3 a_2 \le 0, \dots,\; a_{2015}^2 - a_{2015} a_2 \le 0.
$$

Từ đó $$P \le 2015^2$$.

Dấu "$$=$$" xảy ra, chẳng hạn $$a_1 = 2015, a_2 = a_3 = \dots = a_{2015} = 0$$.

Vậy $$P$$ đạt giá trị lớn nhất bằng $$2015^2$$ *(bản in ghi nhầm là 2015)*.

**Nhận xét.** Đây là một bài toán khó nên có rất ít bạn tham gia giải bài. Một số bạn lập luận không chặt chẽ. Những bạn sau đây có lời giải đúng: *Đoàn Ngọc Hiếu*, 9B, THPT chuyên Hà Nội – Amsterdam, Cầu Giấy, **Hà Nội**; *Hoàng Trần Đức*, 8D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Đặng Quang Anh*, 8A, THCS Nguyễn Chích, Đông Sơn; *Trần Như Quỳnh*, 8D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**.

*CAO VĂN DŨNG*

### Bài 5(146)

Xác định số đỉnh $$V$$, số cạnh $$E$$ và số miền $$R$$ trong mỗi hình sau để chứng tỏ rằng $$V - E + R = 2$$.

<figure class="ttt-figure">
<img src="/public/ttt/149-150/figures/26-ket-qua-giai-toan-qua-thu-fig2.svg" alt="Hình vẽ Bài 5(146): Bốn đồ thị phẳng a, b, c, d kiểm nghiệm công thức Euler">
<figcaption>Bốn đồ thị phẳng a), b), c), d) trong Bài 5(146).</figcaption>
</figure>

**Lời giải.**

a) Ta có $$V = 2, E = 1, R = 1$$ và $$V - E + R = 2 - 1 + 1 = 2$$.

b) Ta có $$V = 2, E = 2, R = 2$$ và $$V - E + R = 2 - 2 + 2 = 2$$.

c) Ta có $$V = 3, E = 3, R = 2$$ và $$V - E + R = 3 - 3 + 2 = 2$$.

d) Ta có $$V = 3, E = 4, R = 3$$ và $$V - E + R = 3 - 4 + 3 = 2$$.

**Nhận xét.** Các bạn sau có lời giải tốt: *Nguyễn Phan Bão Tuyết*, 8/4, THCS Nguyễn Thị Minh Khai, Cam Phúc Bắc, Cam Ranh, **Khánh Hòa**; *Nguyễn Văn Thanh Sơn*, 7/1, THCS Nguyễn Khuyến, Hải Châu, **Đà Nẵng**; *Hoàng Trần Đức*, 8D, THCS Lý Nhật Quang, Đô Lương; *Ngô Vân Anh*, 7C, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Đinh Thị Huyền Trang*, 7A, THCS Nam Cao, Lý Nhân, **Hà Nam**; *Nguyễn Quốc Trung*, 7A2, THCS Giảng Võ, Ba Đình; *Đỗ Hoài Phương*, 9C, THCS Tuyết Nghĩa, Quốc Oai; *Đặng Thanh Tùng*, 9B, THCS Nguyễn Thượng Hiền, Ứng Hòa; *Tạ Lê Ngọc Sáng*, 8A, THPT chuyên Hà Nội – Amsterdam, Cầu Giấy, **Hà Nội**; *Nguyễn Đặng Sơn*, Cổ Pháp, Cộng Hòa, Nam Sách, **Hải Dương**; *Đặng Quang Anh*, 8A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**; *Tạ Kim Thanh Hiền*, 6A4, THCS Yên Lạc, Yên Lạc; *Tạ Nam Khánh*, 7E1; *Lê Anh Dũng*, 8E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Mai Lan Phương*, 7A1, THCS chất lượng cao Mai Sơn, Mai Sơn, **Sơn La**.

*TRỊNH HOÀI DƯƠNG*

### Bài 6(146)

Cho tam giác $$ABC$$ cân tại $$A$$. Lấy các điểm $$P, Q$$ tương ứng trên các cạnh $$CA, CB$$ sao cho $$PQ \parallel AB$$. Gọi $$M$$ là trung điểm $$BP$$, $$N$$ là giao điểm các đường trung trực của tam giác $$CPQ$$. Chứng minh $$\angle AMN = 90^\circ$$.

**Lời giải.** Gọi $$K$$ là giao điểm của $$AM$$ và $$PQ$$.

<figure class="ttt-figure">
<img src="/public/ttt/149-150/figures/26-ket-qua-giai-toan-qua-thu-fig3.svg" alt="Hình vẽ Bài 6(146): Tam giác cân ABC, PQ song song AB, M trung điểm BP, N tâm đường tròn ngoại tiếp tam giác CPQ">
<figcaption>Hình vẽ minh họa Bài 6(146).</figcaption>
</figure>

Ta thấy $$\triangle MBA = \triangle MPK$$ (g.c.g).

Suy ra $$MA = MK$$. Mà $$MB = MP$$ nên $$ABKP$$ là hình bình hành. Vậy $$BK \parallel CP$$.

Kết hợp với $$AB = AC$$, $$PQ \parallel AB$$ ta có

$$
\angle KBQ = \angle ACB = \angle ABC = \angle PQC = \angle BQK.
$$

Do đó $$KQ = KB$$.

Kết hợp với $$ABKP$$ là hình bình hành, ta được $$KQ = AP$$. $$(1)$$

Vì $$N$$ là giao điểm của các đường trung trực của $$\triangle PQC$$ nên $$NQ = NP$$. $$(2)$$

Vì $$PQ = PC$$, $$NP = NQ = NC$$ nên

$$
\angle KQN = 180^\circ - \angle PQN = 180^\circ - \angle QPN = 180^\circ - \angle CPN = \angle APN. \quad (3)
$$

Từ $$(1)$$, $$(2)$$ và $$(3)$$ suy ra $$\triangle NQK = \triangle NPA$$ (c.g.c).

Suy ra $$NK = NA$$.

Kết hợp với $$MK = MA$$ ta được $$\angle AMN = 90^\circ$$ (đpcm).

**Nhận xét.** Khá nhiều bạn tham gia giải bài toán này. Tuy nhiên, đa số các bạn đều phải sử dụng kiến thức về tam giác đồng dạng và tứ giác nội tiếp. Xin nêu tên một số bạn có lời giải tốt: *Hoàng Thị Hồng Ngát, Trần Quốc Lập, Nguyễn Hải Dương*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Lê Anh Dũng*, 8E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Đặng Quang Anh*, 8A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**; *Nguyễn Thị Như Quỳnh A*, 8A, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Văn Thanh Sơn*, 7/1, THCS Nguyễn Khuyến, Hải Châu, **Đà Nẵng**; *Nguyễn Thị Mai Hương*, 9A1, THCS Trưng Vương, Mê Linh; *Tạ Lê Ngọc Sáng*, 8A, THCS chuyên Hà Nội – Amsterdam, Cầu Giấy, **Hà Nội**.

*NGUYỄN MINH HÀ*

---

### ĐƯỢC THƯỞNG KÌ NÀY — Thi giải toán qua thư

*Nguyễn Văn Thanh Sơn*, 7/1, THCS Nguyễn Khuyến, Hải Châu, **Đà Nẵng**; *Hoàng Trần Đức*, 8D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Phan Bão Tuyết*, 8/4, THCS Nguyễn Thị Minh Khai, Cam Phúc Bắc, Cam Ranh, **Khánh Hòa**; *Nguyễn Quốc Trung*, 7A2, THCS Giảng Võ, Ba Đình; *Đỗ Hoài Phương*, 9C, THCS Tuyết Nghĩa, Quốc Oai; *Tạ Lê Ngọc Sáng*, 8A, THPT chuyên Hà Nội – Amsterdam, Cầu Giấy, **Hà Nội**; *Nguyễn Đức Anh*, 6A, THCS Vĩnh Yên, TP. Vĩnh Yên; *Tạ Kim Thanh Hiền*, 6A4, THCS Yên Lạc, Yên Lạc; *Tạ Nam Khánh*, 7E1; *Lê Anh Dũng*, 8E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Đặng Quang Anh*, 8A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**.
