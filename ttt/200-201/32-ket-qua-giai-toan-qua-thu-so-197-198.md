---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 197+198)"
slug: "ket-qua-giai-toan-qua-thu-so-197-198"
issue: "200-201"
month: 11
year: 2019
section: "Giải toán qua thư"
author: "Phùng Kim Dung"
pages: "32"
order: 32
lang: vi
permalink: /ttt/200-201/ket-qua-giai-toan-qua-thu-so-197-198/
---

## Bài 1(197+198)

**Đề bài.** Có tồn tại hay không một dãy gồm 2019 số tự nhiên liên tiếp mà các số đó đều là hợp số?

**Lời giải.** Xét 2019 số tự nhiên liên tiếp $$a_1; a_2; a_3; \dots; a_{2019}$$. Trong đó

$$a_k = 1 \cdot 2 \cdot 3 \cdot 4 \cdots 2020 + (k + 1), \quad \text{với } k = 1, 2, 3, \dots, 2019.$$

Ta có $$a_k$$ chia hết cho $$(k + 1)$$ và $$a_k > (k + 1)$$, nên $$a_k$$ là hợp số với mọi $$k = 1, 2, 3, \dots, 2019$$.

Vậy tồn tại 2019 số tự nhiên liên tiếp mà không có số nào trong các số đó là số nguyên tố.

**Nhận xét.** Đây là một bài toán hay trong chương trình số học lớp 6 và không khó nên nhiều em tham gia giải và giải đúng.

Đặc biệt có em *Bùi Đàm Quân*, 7C1, THCS Archimedes Academy chứng minh được tổng quát: Các số có dạng $$n! + m$$ với $$m, n$$ là số tự nhiên và $$n \ge m > 1$$ là hợp số. Do đó ta có thể thay số 2019 ở đề bài bằng số tự nhiên $$n$$ tùy ý.

Các bạn sau có lời giải tốt: *Nguyễn Thị Phương Linh*, *Nguyễn Thị Lệ*, 7A1, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Lê Văn Hải Phú*, *Tăng Thế Đạt*, *Nguyễn Sỹ Bách*, *Nguyễn Tất Quân*, *Nguyễn Kim Mạnh*, 7D, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Gia Bảo*, 7D, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Bùi Đàm Quân*, *Vũ Nam Đức Trung*, 7C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**; *Vũ Hữu Thanh Thảo*, 6B, THCS Phạm Văn Đồng, Nghĩa Hành, **Quảng Ngãi**.

*PHÙNG KIM DUNG*

## Bài 2(197+198)

**Đề bài.** Cho các số nguyên dương $$a, b$$ thỏa mãn $$7a^2 - 1$$ chia hết cho $$7ab - 1$$. Tính giá trị của biểu thức $$M = a^{2019} - b^{2019}$$.

**Lời giải.** Do $$a, b \in \mathbb{N}^*$$ nên $$7a^2 - 1$$; $$7ab - 1$$ là các số nguyên dương.

Ta có:

$$(7a^2 - 1) \vdots (7ab - 1) \Rightarrow 7a^2 - 1 \ge 7ab - 1 \Rightarrow 7a^2 \ge 7ab \Rightarrow a \ge b.$$

Ta lại có:

$$(7a^2 - 1) \vdots (7ab - 1) \Rightarrow [7a^2 - 1 - (7ab - 1)] \vdots (7ab - 1) \Rightarrow 7a(a - b) \vdots (7ab - 1). \quad (1)$$

Giả sử:

$$(7a; 7ab - 1) = d \Rightarrow \begin{cases} 7a \vdots d \\ 7ab - 1 \vdots d \end{cases} \Rightarrow \begin{cases} 7ab \vdots d \\ 7ab - 1 \vdots d \end{cases} \Rightarrow 1 \vdots d \Rightarrow (7a; 7ab - 1) = 1. \quad (2)$$

Từ (1), (2) suy ra $$(a - b) \vdots (7ab - 1)$$.

Nếu $$a > b$$ thì $$a - b \ge 7ab - 1$$. (3) *(còn tiếp ở trang sau)*

Ta có $$b > 1 \Rightarrow -b < -1$$.

Ta lại có $$1 < 7b \Rightarrow a < 7ab \Rightarrow a - b < 7ab - 1$$ (mâu thuẫn với (3)).

Do đó $$a = b \Rightarrow a^{2019} = b^{2019} \Rightarrow M = 0$$.

**Nhận xét.** Có nhiều bạn tham gia giải bài và có nhiều cách giải hay, các bạn sau có lời giải đúng, sạch đẹp: *Đào Quang Huy, Hoàng Thị Giang Quỳnh, Nguyễn Đức Anh*, 8A3, *Vũ Minh Đức*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Triết Khoa, Lương Khánh Nhật Minh, Phạm Anh Khôi, Hàn Thái Dương, Lê Đức Mạnh, Bùi Đàm Quân, Nguyễn Trần Kiên, Nghiêm Gia Bảo, Vũ Nam Đức Trung, Hoàng Anh Khôi*, 7C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**; *Nguyễn Tất Quân, Võ Ánh Dương, Tăng Thế Anh, Tăng Thế Đạt, Thái Thành Công, Nguyễn Sĩ Bách, Hoàng Văn Hùng, Lê Văn Quang Hiếu*, 7D, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Gia Bảo*, 7B, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Tùng Anh, Phùng Thu Thủy, Nguyễn Gia Huy*, 6A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**.

**LÊ ĐỨC THUẬN**

**Bài 3(197+198).** Tìm các số nguyên tố $$p, q, r$$ thỏa mãn $$p^2 + q^2 + r^2 = 6p + 4q + 2r$$.

**Lời giải.** Từ giả thiết suy ra

$$
(p - 3)^2 + (q - 2)^2 + (r - 1)^2 = 14.
$$

Suy ra $$0 \le (p - 3)^2 \le 14$$, $$0 \le (q - 2)^2 \le 14$$, $$0 \le (r - 1)^2 \le 14$$ và $$(p - 3)^2, (q - 2)^2, (r - 1)^2$$ là các số chính phương.

Do đó $$(p - 3)^2 \in \{0; 1; 4; 9\}$$, $$(q - 2)^2 \in \{0; 1; 4; 9\}$$, $$(r - 1)^2 \in \{0; 1; 4; 9\}$$.

Xét các trường hợp ta được các bộ ba số $$(p; q; r)$$ thỏa mãn là $$(5; 5; 2)$$ và $$(2; 5; 3)$$.

**Nhận xét.** Các bạn sau đây có lời giải tốt: *Nghiêm Gia Bảo, Bùi Đàm Quân, Nguyễn Triết Khoa, Hoàng Anh Khôi*, 7C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**; *Bùi Thị Ngọc Ánh, Nguyễn Đức Học, Nguyễn Sĩ Bách, Lê Văn Quang Hiếu*, 7D, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Gia Bảo*, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Trần Gia Huy*, 8C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Thị Phương Linh*, 7A1; *Phùng Thu Thủy*, 6A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Vũ Minh Đức*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.

**CAO VĂN DŨNG**

**Bài 4(197+198).** Cho $$2019$$ số nguyên dương không vượt quá $$4036$$. Chứng minh rằng tồn tại hai số $$x, y$$ trong $$2019$$ số đã cho thỏa mãn $$x$$ chia hết cho $$y$$.

**Lời giải.** Mỗi số trong $$2019$$ số nguyên dương không vượt quá $$4036$$ đã cho đều viết được dưới dạng $$a = 2^k \cdot b$$ với $$k \in \{0, 1, 2, \dots, 10\}$$ và $$b \in \{1, 3, 5, \dots, 4035\} = A$$.

Tập hợp $$A$$ có số phần tử là

$$
\frac{4035 - 1}{2} + 1 = 2018.
$$

Ta thấy có $$2019$$ số nguyên dương mà chỉ có $$2018$$ giá trị của $$b$$, nên theo nguyên lí Dirichlet tồn tại hai số có giá trị của $$b$$ bằng nhau.

Gọi hai số đó là $$x = 2^\alpha \cdot b$$ và $$y = 2^\beta \cdot b$$ (với $$\alpha, \beta \in \{0, 1, 2, 3, \dots, 10\},\ \alpha \ge \beta$$).

Khi đó $$2^\alpha \mathrel{\vdots} 2^\beta \Rightarrow 2^\alpha \cdot b \mathrel{\vdots} 2^\beta \cdot b$$, hay $$x \mathrel{\vdots} y$$.

Suy ra đpcm.

**Nhận xét.** Các bạn sau có lời giải đúng: *Nguyễn Sĩ Bách, Lê Văn Quang Hiếu, Nguyễn Tất Quân*, 7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân; *Phạm Thị Thu Ngân*, 7C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nghiêm Gia Bảo*, 7C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**.

**HỒ QUANG VINH**

**Bài 5(197+198).** Có tồn tại hay không các số nguyên dương $$x, y$$ ($$x > y$$) và số nguyên tố $$p$$ có dạng $$8k + 3$$ ($$k \in \mathbb{Z}$$) thỏa mãn $$\dfrac{x^2 + y^2}{\sqrt{x^2 - y^2}} = p$$?

**Lời giải.** Giả sử tồn tại các số nguyên dương $$x, y$$ ($$x > y$$) và số nguyên tố $$p$$ dạng $$8k + 3$$ thỏa mãn yêu cầu đề bài.

Khi đó dễ thấy $$x^2 - y^2$$ phải là số chính phương.

Đặt $$x^2 - y^2 = z^2$$ ($$z \in \mathbb{N}^*$$), ta có

$$
\frac{2y^2 + z^2}{z} = p \Leftrightarrow 2y^2 + z^2 = pz.
$$

Đặt $$(y, z) = d$$, khi đó tồn tại các số nguyên dương $$a, b$$ với $$(a, b) = 1$$ sao cho $$y = da$$ và $$z = db$$. Phương trình trên có thể viết lại thành $$2da^2 + db^2 = pb$$.

Suy ra $$2da^2$$ chia hết cho $$b$$. Mà $$(a, b) = 1$$ nên ta có $$2d$$ chia hết cho $$b$$. Suy ra $$b = \dfrac{2d}{k}$$ với $$k \in \mathbb{N}^*$$.

Phương trình trên được viết lại thành $$k(2a^2 + b^2) = 2p$$.

Vì $$2a^2 + b^2 \ge 3$$ nên xảy ra các trường hợp sau:

- **TH1.** $$k = 1$$ và $$2a^2 + b^2 = 2p$$. Trong trường hợp này, ta thấy $$b = 2d$$.
  Suy ra $$2p = 2a^2 + 4d^2 \Leftrightarrow p = a^2 + 2d^2$$.
  Do $$p$$ lẻ nên $$a$$ lẻ, suy ra $$a^2 \equiv 1 \pmod{8}$$.
  Mà $$p \equiv 3 \pmod{8}$$ nên $$2d^2 \equiv 2 \pmod{8}$$, tức là $$d^2 \equiv 1 \pmod{8}$$.
  Vậy $$d$$ là số lẻ. Từ đây, ta có $$x^2 = y^2 + z^2 = d^2 a^2 + 4d^4 \equiv 5 \pmod{8}$$ (vô lí).
- **TH2.** $$k = 2$$ và $$2a^2 + b^2 = p$$. Trong trường hợp này, ta thấy $$b = d$$.
  Suy ra $$p = 2a^2 + d^2$$.
  Chứng minh tương tự TH 1, ta được $$a$$ và $$d$$ đều là số lẻ.
  Suy ra $$x^2 = y^2 + z^2 = d^2 a^2 + 4d^4 \equiv 2 \pmod{8}$$ (vô lí).

Vậy không tồn tại các số nguyên dương $$x, y$$ ($$x > y$$) và số nguyên tố $$p$$ thỏa mãn yêu cầu.

**Nhận xét.** Đa số các bạn tham gia giải đều sử dụng tính chất của số nguyên tố dạng $$4k + 3$$: *"Nếu $$x, y$$ là hai số nguyên thỏa mãn $$x^2 + y^2$$ chia hết cho số nguyên tố $$p$$ có dạng $$4k + 3$$ thì cả hai số $$x, y$$ đều chia hết cho $$p$$"*. Tuy nhiên, tính chất này vượt quá phạm vi kiến thức chương trình THCS. Đó cũng là lí do vì sao tác giả bài toán yêu cầu "tồn tại hay không số nguyên tố $$p$$ dạng $$8k + 3$$", mục đích là để có lời giải phù hợp với kiến thức THCS hiện hành.

Các bạn sau có lời giải tốt: *Phạm Việt Anh*, 9D, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Trần Quang Đạt, Trần Thị Yến Khanh, Hà Quang Tùng*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.

**VÕ QUỐC BÁ CẨN**

**Bài 6(197+198).** Cho các số thực không âm $$a, b$$ thỏa mãn $$a^2 + b^2 = a + b$$. Tìm giá trị lớn nhất của biểu thức $$Q = \dfrac{a}{a + 1} + \dfrac{b}{b + 1}$$.

**Lời giải.** Từ giả thiết ta có

$$
\begin{aligned}
0 &= a^2 + b^2 - a - b \\
&= (a^2 - 2a + 1) + (b^2 - 2b + 1) + a + b - 2 \\
&= (a - 1)^2 + (b - 1)^2 + a + b - 2 \ge a + b - 2 \\
&\Rightarrow 2 \ge a + b.
\end{aligned}
$$

Với $$x, y > 0$$ thì ta có

$$
\frac{1}{x} + \frac{1}{y} - \frac{4}{x + y} = \frac{x + y}{xy} - \frac{4}{x + y} = \frac{(x + y)^2 - 4xy}{xy(x + y)} = \frac{(x - y)^2}{xy(x + y)} \ge 0.
$$

Suy ra $$\dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x + y}$$.

Do đó

$$
\begin{aligned}
Q &= \frac{a}{a + 1} + \frac{b}{b + 1} = \left(1 - \frac{1}{a + 1}\right) + \left(1 - \frac{1}{b + 1}\right) \\
&= 2 - \left(\frac{1}{a + 1} + \frac{1}{b + 1}\right) \le 2 - \frac{4}{a + 1 + b + 1} \\
&\le 2 - \frac{4}{2 + 2} = 1.
\end{aligned}
$$

Đẳng thức xảy ra khi $$a = b = 1$$.

Vậy $$Q_{\max} = 1$$ khi $$a = b = 1$$.

**Nhận xét.** Bài toán bất đẳng thức trên thuộc dạng cơ bản, không quá khó. Các bạn sau có lời giải tốt: *Nguyễn Hải Yến Nhi, Tạ Kim Nam Tuấn*, 8A2, THCS Yên Lạc; *Phạm Thị Ngọc Huyền, Vũ Minh Nguyệt*, 8E, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Kim Mạnh*, 7D, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Phan Khánh An*, 8A; *Ngô Thị An Bình*, 8E; *Nguyễn Duy Khôi Nguyên*, 8G, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Đào Đoàn Tuấn Anh, Phan Dương Đức, Dương Bảo Lưu*, 8B, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Ngô Gia Đức*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Tuấn Dương*, 9D5, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**; *Lê Duy Anh, Nguyễn Trường Minh, Nguyễn Bích Đạt, Đỗ Hoàng Nhật Nam, Nguyễn Minh Phương, Nguyễn Lương Vy*, 9C1, THCS Archimedes Academy; *Đặng Vũ Cường*, 9A5, THCS Cầu Giấy, Q. Cầu Giấy, **Hà Nội**.

**NGUYỄN MINH ĐỨC**

**Bài 7(197+198).** Tìm các số thực dương $$x, y, z$$ thỏa mãn

$$
\sqrt{3 + x^2} + \sqrt{3 + y^2} + \sqrt{3 + z^2} = \frac{2}{x} + \frac{2}{y} + \frac{2}{z} = 2x + 2y + 2z.
$$

**Lời giải.** Áp dụng bất đẳng thức Bunhiacopxki ta có

$$
\begin{aligned}
&\left(\sqrt{\frac{3 + x^2}{x}} \cdot \sqrt{x} + \sqrt{\frac{3 + y^2}{y}} \cdot \sqrt{y} + \sqrt{\frac{3 + z^2}{z}} \cdot \sqrt{z}\right)^2 \\
&\le \left(\frac{3 + x^2}{x} + \frac{3 + y^2}{y} + \frac{3 + z^2}{z}\right)(x + y + z) \\
&\Rightarrow \left(\sqrt{3 + x^2} + \sqrt{3 + y^2} + \sqrt{3 + z^2}\right)^2 \\
&\le \left(\frac{3}{x} + \frac{3}{y} + \frac{3}{z} + x + y + z\right)(x + y + z).
\end{aligned}
$$

Kết hợp giả thiết $$\dfrac{2}{x} + \dfrac{2}{y} + \dfrac{2}{z} = 2x + 2y + 2z$$ suy ra

$$
\left(\sqrt{3 + x^2} + \sqrt{3 + y^2} + \sqrt{3 + z^2}\right)^2 \le 4(x + y + z)^2.
$$

Do đó

$$
\sqrt{3 + x^2} + \sqrt{3 + y^2} + \sqrt{3 + z^2} \le 2(x + y + z). \quad (1)
$$

Theo giả thiết ta có

$$
\sqrt{3 + x^2} + \sqrt{3 + y^2} + \sqrt{3 + z^2} = 2x + 2y + 2z.
$$

Do đó xảy ra đẳng thức ở (1), tức là

$$
\begin{cases}
\dfrac{3 + x^2}{x} = \dfrac{3 + y^2}{y} = \dfrac{3 + z^2}{z} \\
\dfrac{2}{x} + \dfrac{2}{y} + \dfrac{2}{z} = 2x + 2y + 2z
\end{cases}
\Leftrightarrow x = y = z = 1.
$$

Thử lại thấy bộ số $$(x, y, z) = (1, 1, 1)$$ thỏa mãn.

Vậy $$(x, y, z) = (1, 1, 1)$$.

**Nhận xét.** Có nhiều bạn gửi bài đến tòa soạn. Các bạn sau có lời giải đúng, trình bày tốt: *Phạm Việt Anh*, 9D, THCS Đặng Thai Mai, TP. Vinh; *Nguyễn Kim Mạnh*, 7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Trần Thị Yến Khanh, Trần Hiền Khanh, Trần Như Quỳnh, Hà Quang Tùng, Nguyễn Minh Châu, Hoàng Thị Yến Nhi, Trần Quang Đạt, Triệu Hoàng Ánh Dương*, 9A3, THCS Lâm Thao, Lâm Thao; *Đinh Gia Huy, Nguyễn Bá Hoàng*, 9E, *Trần Minh Khôi, Hán Vũ Long*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Lê Đăng Quang*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Lương Vy*, 8C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**; *Tạ Kim Nam Tuấn*, 8A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**.

**TRỊNH HOÀI DƯƠNG**

**Bài 8(197+198).** Cho hình bình hành $$ABCD$$ có đường cao $$AE$$, biết rằng $$AE = 2AD$$ và $$E$$ nằm giữa $$B$$ và $$C$$. Gọi $$F$$ là giao điểm của $$AE$$ và $$BD$$. Gọi $$K$$ là tâm đường tròn bàng tiếp trong góc $$C$$ của tam giác $$ECF$$. Chứng minh rằng bán kính đường tròn bàng tiếp trong góc $$C$$ của tam giác $$ECF$$ bằng $$KB$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/200-201/figures/cont-35-fig1.svg" alt="Hình bình hành ABCD có đường cao AE cắt BD tại F và đường tròn bàng tiếp tâm K trong góc C của tam giác ECF">
  <figcaption>Hình vẽ minh họa Bài 8(197+198).</figcaption>
</figure>

Vì tứ giác $$ABCD$$ là hình bình hành nên $$AD \parallel BC$$.

Theo định lí Thales, ta có $$\dfrac{EF}{FA} = \dfrac{EB}{AD} = \dfrac{EB}{BC}$$.

Do đó

$$
\frac{FA - EF}{FA} = \frac{BC - EB}{BC} = CE : \frac{AE}{2} \Rightarrow 2CE \cdot FA = (FA - FE)(FE + FA) = FA^2 - FE^2.
$$

Từ đó suy ra

$$
(FA - CE)^2 = FA^2 + CE^2 - 2FA \cdot CE = FA^2 + (FC^2 - FE^2) - (FA^2 - FE^2) = FC^2.
$$

Từ $$CE < FC$$, ta thu được $$FA - CE = FC$$ hay $$FA = FC + CE$$.

Ta lại có

$$
2BC = AE = AF + FE = (FC + CE) + FE.
$$

Vậy $$B$$ là tiếp điểm của đường tròn bàng tiếp trong góc $$C$$ của tam giác $$ECF$$ với cạnh $$CE$$, nói cách khác $$KB$$ là bán kính của đường tròn này.

**Nhận xét.** Hầu hết các bạn trình bày lời giải dài. Sau đây là các bạn giải đúng: *Triệu Hoàng Ánh Dương, Nguyễn Minh Châu, Hà Quang Tùng, Trần Thị Yến Khanh*, 9A3, THCS Lâm Thao; *Nguyễn Bá Hoàng*, 9E; *Trần Minh Khôi*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Tạ Kim Nam Tuấn*, 8A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**.

**TRẦN QUANG HÙNG**
