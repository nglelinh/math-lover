---
layout: ttt_article
title: "Kết quả Giải toán qua thư — Số 206 (Bài 1–2)"
slug: ket-qua-giai-toan-qua-thu-so-206
section: "Kết quả Giải toán qua thư"
author: "Cao Văn Dũng, Phùng Kim Dung"
issue: "208"
month: 5
year: 2020
pages: "16"
magazine_pages: "16"
order: 160
lang: vi
permalink: /ttt/208/ket-qua-giai-toan-qua-thu-so-206/
---

**Bài 1(206).** Tìm số tự nhiên $$n$$ nhỏ nhất sao cho $$2020$$ phân số dưới đây đều là phân số tối giản

$$
\frac{1}{n^2 + 672n + 3}; \quad \frac{2}{n^2 + 672n + 4}; \quad \ldots; \quad \frac{2020}{n^2 + 672n + 2022}.
$$

**Lời giải.** Ta nhận thấy các phân số đã cho có dạng tổng quát

$$
\frac{k}{n^2 + 672n + k + 2}
$$

với $$k = 1, 2, 3, \ldots, 2020$$.

Để các phân số trên đều là các phân số tối giản thì $$(k, n^2 + 672n + k + 2) = 1$$

$$\Leftrightarrow (k, n^2 + 672n + 2) = 1$$ với mọi $$k = 1, 2, 3, \ldots, 2020$$.

- Xét $$n = 0$$ thì $$n^2 + 672n + 2 = 2$$ khi đó tồn tại $$k$$ để $$(k, n^2 + 672n + 2) = 2$$ (loại).
- Xét $$n = 1$$ thì $$n^2 + 672n + 2 = 675$$ khi đó tồn tại $$k$$ để $$(k, n^2 + 672n + 2) = 3$$ (loại).
- Xét $$n = 2$$ thì $$n^2 + 672n + 2 = 1350$$ khi đó tồn tại $$k$$ để $$(k, n^2 + 672n + 2) = 2$$ (loại).
- Xét $$n = 3$$ thì $$n^2 + 672n + 2 = 2027$$ là số nguyên tố.

Mà $$1 \le k \le 2020$$ nên $$(k, 2027) = 1$$.

Như vậy $$n = 3$$ làm cho các phân số trên tối giản.

Vậy $$n = 3$$ là số tự nhiên nhỏ nhất thỏa mãn bài toán.

**Nhận xét.** Đây là bài toán đơn giản nên có nhiều bạn tham gia giải bài. Các bạn sau có lời giải đúng: *Võ Anh Sự*, 7A, THCS Nguyễn Khuyến, Ea Kar, **Đắk Lắk**; *Đỗ Thành Nam*, *Hà Đức Trí*, 6A, THCS Lập Thạch, Lập Thạch; *Hán Duy Anh*, *Nguyễn Minh Quân*, *Nguyễn Huy Hoàng Sơn*, 6A2, *Nguyễn Thị Phương Linh*, *Nguyễn Thị Tuyết*, 7A1, THCS Yên Lạc, Yên Lạc; *Phan Đức Đạt*, *Bạch Thái Sơn*, 7A1, THCS Vĩnh Yên, TP. Vĩnh Yên, **Vĩnh Phúc**; *Hồ Hoàng Vũ*, 6B, THCS Cao Xuân Huy, Diễn Châu; *Nguyễn Hải Triều*, 6B, *Nguyễn Đức Học*, *Nguyễn Sĩ Bách*, 7D, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Gia Bảo*, 7B, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Lương Hà Phúc*, 6A5, THCS Giấy Phong Châu, Phù Ninh; *Đỗ Ngọc Tiến*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Lê Xuân Thịnh*, 7B, *Chu Thanh Ngọc*, 7D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Lê Ngọc Xuân Thơ*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Nguyễn Hoàng Nhật Nam*, 6A12, THCS Vinschool Times City, Q. Hai Bà Trưng, **Hà Nội**.

*CAO VĂN DŨNG*

**Bài 2(206).** Chia các số $$1, 2, 3, \ldots, 300$$ thành $$75$$ nhóm. Chứng minh rằng có ít nhất một nhóm có ba số là số đo ba cạnh của một tam giác.

**Lời giải.** Ta thấy $$3$$ số bất kì $$a, b, c$$ $$(a < b < c)$$ trong $$151$$ số từ $$150$$ đến $$300$$ là số đo ba cạnh của một tam giác.

Thật vậy, ta có $$150 \le a < b < c \le 300$$.

Suy ra $$a + b \ge 150 + 151 > 300 \ge c$$ hay $$a + b > c$$ nên $$a, b, c$$ là số đo ba cạnh của một tam giác.

Mặt khác $$151 = 75 \cdot 2 + 1$$. Do đó trong $$75$$ nhóm thì có một nhóm chứa không ít hơn ba số trong các số trên. Ba số này là số đo ba cạnh của một tam giác.

**Nhận xét.** Các bạn sau có lời giải đúng: *Võ Anh Sự*, 7A, THCS Nguyễn Khuyến, Ea Kar, **Đắk Lắk**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Phan Thùy Trâm*, 7C, THCS Bạch Liêu, Yên Thành, **Nghệ An**.

*PHÙNG KIM DUNG*

**Bài 3(206).** Cho hàm số $$f(x) = x + \dfrac{1}{2}$$. Tính tổng

$$S = f(0) + f\left(\frac{1}{2021}\right) + f\left(\frac{2}{2021}\right) + f\left(\frac{3}{2021}\right) + \dots + f\left(\frac{2019}{2021}\right) + f\left(\frac{2020}{2021}\right) + f(1).$$

**Lời giải.**

*Cách 1.* Vì $$f(x) = x + \dfrac{1}{2}$$ nên

$$\begin{aligned}
S &= \left(0 + \frac{1}{2}\right) + \left(\frac{1}{2021} + \frac{1}{2}\right) + \left(\frac{2}{2021} + \frac{1}{2}\right) + \left(\frac{3}{2021} + \frac{1}{2}\right) + \dots + \left(\frac{2019}{2021} + \frac{1}{2}\right) + \left(\frac{2020}{2021} + \frac{1}{2}\right) + \left(1 + \frac{1}{2}\right) \\
&= \underbrace{\frac{1}{2} + \frac{1}{2} + \frac{1}{2} + \dots + \frac{1}{2}}_{2022 \text{ số } \frac{1}{2}} + \left(\frac{1}{2021} + \frac{2}{2021} + \frac{3}{2021} + \dots + \frac{2019}{2021} + \frac{2020}{2021} + \frac{2021}{2021}\right) \\
&= \frac{1}{2} \cdot 2022 + \frac{(1 + 2021) \cdot 2021 : 2}{2021} \\
&= 1011 + 1011 = 2022.
\end{aligned}$$

*Cách 2.* Với $$a + b = 1$$ thì ta có

$$f(a) + f(b) = a + \frac{1}{2} + b + \frac{1}{2} = (a + b) + 1 = 1 + 1 = 2.$$

Khi đó

$$\begin{aligned}
S &= [f(0) + f(1)] + \left[f\left(\frac{1}{2021}\right) + f\left(\frac{2020}{2021}\right)\right] + \left[f\left(\frac{2}{2021}\right) + f\left(\frac{2019}{2021}\right)\right] + \dots + \left[f\left(\frac{2010}{2021}\right) + f\left(\frac{2011}{2021}\right)\right] \\
&= \underbrace{2 + 2 + 2 + \dots + 2}_{1011 \text{ số hạng}} = 2022.
\end{aligned}$$

**Nhận xét.** Đa số các bạn tham gia giải đúng bài này. Cách giải của các bạn chủ yếu như cách 1 ở trên, tức là tính tổng $$S$$ một cách trực tiếp. Chỉ có một số bạn tính $$S$$ dựa vào tính chất của hàm $$f(x)$$: Nếu $$a + b = 1$$ thì $$f(a) + f(b) = 2$$. Các bạn sau có lời giải ngắn gọn: *Nguyễn Hoàng Nhật Nam*, 6A12, THCS Vinschool Time City, Q. Hai Bà Trưng; *Nguyễn Trọng Nhân*, 7E, THCS Đa Tốn, Gia Lâm, **Hà Nội**; *Dương Trung Quốc*, 6D, THCS Lập Thạch, Lập Thạch; *Lại Phương Linh*, 7A, THCS Tam Dương, Tam Dương; *Phan Đức Đạt*, *Bạch Thái Sơn*, 7A1, THCS Vĩnh Yên, TP. Vĩnh Yên; *Hoàng Trọng Khiêm*, *Hoàng Minh Quân*, 6A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Trần Bình Minh*, 7E, THCS Văn Lang, TP. Việt Trì; *Đỗ Ngọc Tiến*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Trịnh Thế Tùng*, 7B, *Chu Thanh Ngọc*, 7D, THCS Nhữ Bá Sĩ, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Đức Học*, *Nguyễn Sĩ Bách*, *Nguyễn Kim Mạnh*, *Lê Văn Quang Hiếu*, 7D, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Gia Bảo*, 7B, THCS Đặng Thai Mai, TP. Vinh; *Hoàng Văn Nam*, 7B, THCS Cao Xuân Huy, Diễn Châu; *Phạm Tuấn Anh*, 7B, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Võ Anh Sự*, *Nguyễn Trọng Quang Minh*, 7A, THCS Nguyễn Khuyến, Ea Kar, **Đắk Lắk**; *Trần Hữu Nhân*, 6A, *Nguyễn Hương Trà*, 7A, THCS Bình Thịnh, Đức Thọ; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**.

*TRỊNH HOÀI DƯƠNG*

**Bài 4(206).** Cho tam giác $$ABC$$ có $$\widehat{ABC} = 45^\circ$$, $$\widehat{ACB} = 15^\circ$$. Trên tia phân giác trong của $$\widehat{BAC}$$, lấy điểm $$D$$ sao cho $$\widehat{ACD} = 75^\circ$$. Chứng minh tam giác $$BCD$$ là tam giác đều.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/208/figures/giai-dap-toan-ki-truoc-fig1.svg" alt="Tam giác ABC với tia phân giác AD và tam giác đều BCD">
  <figcaption>Hình vẽ lời giải Bài 4(206).</figcaption>
</figure>

Ta có $$\widehat{BAC} = 180^\circ - (\widehat{ABC} + \widehat{ACB}) = 120^\circ$$.

Trên $$AD$$ lấy điểm $$E$$ sao cho $$AE = AC$$.

Khi đó $$\widehat{CAE} = \dfrac{1}{2}\widehat{BAC} = 60^\circ$$.

Do đó tam giác $$ACE$$ đều nên $$CA = CE$$ và

$$\widehat{ACE} = 60^\circ \Rightarrow \widehat{ECD} = \widehat{ACD} - \widehat{ACE} = 15^\circ = \widehat{ACB}.$$

Xét $$\triangle ABC$$ và $$\triangle EDC$$ có $$\widehat{BAC} = \widehat{DEC} = 120^\circ$$, $$AC = EC$$, $$\widehat{ACB} = \widehat{ECD} = 15^\circ$$.

Do đó $$\triangle ABC = \triangle EDC$$ (g.c.g) nên $$BC = DC$$.

Mặt khác

$$\widehat{BCD} = \widehat{ACD} - \widehat{ACB} = 75^\circ - 15^\circ = 60^\circ.$$

Từ đó suy ra tam giác $$BCD$$ là tam giác đều.

**Nhận xét.** Tất cả các bài giải gửi về tòa soạn đều đúng và trình bày tương tự cách giải trên. Các bạn sau có lời giải gọn hơn cả: *Võ Anh Sự*, *Nguyễn Trọng Quang Minh*, 7A, THCS Nguyễn Khuyến, Ea Kar, **Đắk Lắk**; *Nguyễn Hương Trà*, *Lê Thị Yến Nhi*, 7A, *Lê Thị Thùy Trang*, 8A, THCS Bình Thịnh, Đức Thọ; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Nguyễn Trọng Nhân*, 7C, THCS Đa Tốn, Gia Lâm, **Hà Nội**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Đỗ Tiến Ngọc*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Dương Trung Quốc*, 6D, THCS Lập Thạch, Lập Thạch; *Bạch Thái Sơn*, *Phan Đức Đạt*, 7A1, THCS Vĩnh Yên, TP. Vĩnh Yên; *Nguyễn Thùy Dương*, *Trần Lê Minh Quân*, *Nguyễn Thị Phương Linh*, *Bùi Hữu Học*, 7A1, THCS Yên Lạc, Yên Lạc; *Lại Phương Linh*, 7A, THCS Tam Dương, Tam Dương, **Vĩnh Phúc**; *Nguyễn Gia Bảo*, 7B, THCS Đặng Thai Mai, TP. Vinh; *Hoàng Văn Nam*, 7B, THCS Cao Xuân Huy, Diễn Châu; *Nguyễn Kim Mạnh*, *Nguyễn Sỹ Bách*, *Nguyễn Đức Học*, 7D, THCS Lý Nhật Quang, Đô Lương; *Phan Minh Tâm*, *Phan Thùy Trâm*, 7C, THCS Bạch Liêu, Yên Thành, **Nghệ An**.

*HỒ QUANG VINH*

**Bài 5(206).** Tìm tất cả các số nguyên $$a, b, c$$ lớn hơn $$1$$ thỏa mãn $$\dfrac{a^2 + 1}{2}$$, $$\dfrac{b^2 + 1}{2}$$ là các số nguyên tố và $$(a^2 + 1)(b^2 + 1) = 2(c^2 + 1)$$.

**Lời giải.** Không mất tính tổng quát, giả sử $$a \ge b$$.

Do $$2(a^2 + 1) < (a^2 + 1)(b^2 + 1) \le (a^2 + 1)^2$$ nên từ giả thiết, ta có

$$2(a^2 + 1) < 2(c^2 + 1) \le (a^2 + 1)^2.$$

Suy ra

$$a < c \le \sqrt{\frac{(a^2 + 1)^2}{2} - 1} < \sqrt{\frac{(a^2 + 1)^2}{2}} < a^2 + 1.$$

Do $$\dfrac{a^2 + 1}{2}$$ là số nguyên tố nên $$a$$ lẻ.

Từ đó $$a^2$$ chia $$4$$ dư $$1$$ nên $$\dfrac{a^2 + 1}{2}$$ là số lẻ.

Suy ra $$\dfrac{a^2 + 1}{2}$$ là số nguyên tố lẻ.

Ta có

$$c^2 + 1 = (a^2 + 1) \cdot \frac{b^2 + 1}{2}. \quad (1)$$

Nên $$c^2 + 1$$ là số chẵn, tức $$c$$ là số lẻ.

Mặt khác, từ $$(1)$$ ta cũng có $$c^2 + 1$$ chia hết cho $$a^2 + 1$$.

Suy ra $$(c - a)(c + a) = (c^2 + 1) - (a^2 + 1)$$ chia hết cho $$a^2 + 1$$.

Từ đó trong hai số $$c - a$$, $$c + a$$ có một số chia hết cho $$\dfrac{a^2 + 1}{2}$$ (do $$\dfrac{a^2 + 1}{2}$$ là số nguyên tố).

Mà $$c - a$$, $$c + a$$ đều là số chẵn và $$\dfrac{a^2 + 1}{2}$$ là số nguyên tố lẻ nên trong hai số $$c - a$$, $$c + a$$ có một số chia hết cho $$2 \cdot \dfrac{a^2 + 1}{2} = a^2 + 1$$.

Mặt khác, ta lại có $$0 < c - a < c < a^2 + 1$$ nên $$c - a$$ không chia hết cho $$a^2 + 1$$.

Kết hợp với kết quả ở trên, ta suy ra $$c + a$$ chia hết cho $$a^2 + 1$$.

Vì $$0 < c + a < 2c < 2(a^2 + 1)$$ nên $$c + a = a^2 + 1$$, tức là $$c = a^2 - a + 1$$.

Thay vào $$(1)$$, ta được

$$(a^2 - a + 1)^2 + 1 = (a^2 + 1) \cdot \frac{b^2 + 1}{2}.$$

Vì $$(a^2 - a + 1)^2 + 1 = (a^2 + 1)(a^2 - 2a + 2)$$ nên

$$a^2 - 2a + 2 = \frac{b^2 + 1}{2} \le \frac{a^2 + 1}{2}.$$

Suy ra

$$2(a^2 - 2a + 2) \le a^2 + 1 \Leftrightarrow (a - 1)(a - 3) \le 0.$$

Vì $$a$$ là số nguyên lẻ lớn hơn $$1$$ nên từ đây, ta có $$a = 3$$. Suy ra $$c = 7$$ và $$b = 3$$.

Vậy có duy nhất một bộ số $$(a; b; c)$$ thỏa mãn yêu cầu là $$(3; 3; 7)$$.

**Nhận xét.** Đây là một bài toán hay và khó, sử dụng phương pháp đánh giá chặn. Có rất ít bạn tham gia giải bài này. Các bạn sau đây có lời giải tốt: *Huỳnh Nguyên Phát*, 8A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**; *Phạm Duy Nguyên Lâm*, 8A1, THCS Thanh Xuân, Q. Thanh Xuân, **Hà Nội**.

*VÕ QUỐC BÁ CẨN*

**Bài 6(206).** Giải hệ phương trình

$$\begin{cases} x^3 + 3x + 4 = 8y^3 - 6xy + 6y \\ \sqrt{x^2 - 2y + 2} + \sqrt{x^2 - 4y + 4} = x^2 - 3y + 4. \end{cases}$$

**Lời giải.** ĐKXĐ $$x^2 - 2y + 2 \ge 0$$; $$x^2 - 4y + 4 \ge 0$$.

Ta có hằng đẳng thức

$$a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca).$$

Áp dụng hằng đẳng thức trên ta có

$$\begin{aligned}
x^3 + 3x + 4 = 8y^3 - 6xy + 6y &\Leftrightarrow x^3 - 8y^3 + 1 + 6xy + 3x - 6y + 3 = 0 \\
&\Leftrightarrow x^3 + (-2y)^3 + 1^3 - 3x(-2y) \cdot 1 + 3x - 6y + 3 = 0 \\
&\Leftrightarrow (x - 2y + 1)(x^2 + 4y^2 + 1 + 2xy + 2y - x) + 3(x - 2y + 1) = 0 \\
&\Leftrightarrow (x - 2y + 1)(x^2 + 4y^2 + 2xy - x + 2y + 4) = 0.
\end{aligned}$$

Ta lại có

$$\begin{aligned}
x^2 + 4y^2 + 2xy - x + 2y + 4 &= \frac{1}{2}(x^2 + 4xy + 4y^2) + \frac{1}{2}(x^2 - 2x + 1) + 2\left(y^2 + y + \frac{1}{4}\right) + 3 \\
&= \frac{1}{2}(x + 2y)^2 + \frac{1}{2}(x - 1)^2 + 2\left(y + \frac{1}{2}\right)^2 + 3 > 0, \quad \forall x, y \in \mathbb{R}.
\end{aligned}$$

Từ đó suy ra $$x - 2y + 1 = 0 \Rightarrow 2y = x + 1$$.

Thay $$2y = x + 1$$ vào phương trình thứ hai của hệ ta được

$$\begin{aligned}
\sqrt{x^2 - (x + 1) + 2} + \sqrt{x^2 - 2(x + 1) + 4} &= x^2 - \frac{3}{2}(x + 1) + 4 \\
\Leftrightarrow \sqrt{x^2 - x + 1} + \sqrt{x^2 - 2x + 2} &= \frac{2x^2 - 3x + 5}{2}. \quad (1)
\end{aligned}$$

Ta có $$x^2 - x + 1 = \left(x - \dfrac{1}{2}\right)^2 + \dfrac{3}{4} > 0$$; $$x^2 - 2x + 2 = (x - 1)^2 + 1 > 0$$ nên áp dụng bất đẳng thức AM-GM cho các số dương ta có

$$\sqrt{(x^2 - x + 1) \cdot 1} + \sqrt{(x^2 - 2x + 2) \cdot 1} \le \frac{x^2 - x + 1 + 1}{2} + \frac{x^2 - 2x + 2 + 1}{2} = \frac{2x^2 - 3x + 5}{2}$$

$$\Rightarrow \sqrt{x^2 - x + 1} + \sqrt{x^2 - 2x + 2} \le \frac{2x^2 - 3x + 5}{2}. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra dấu đẳng thức ở $$(2)$$ xảy ra, tức là

$$\begin{cases} x^2 - x + 1 = 1 \\ x^2 - 2x + 2 = 1 \end{cases} \Leftrightarrow \begin{cases} x^2 - x = 0 \\ x^2 - 2x + 1 = 0 \end{cases} \Leftrightarrow \begin{cases} x(x - 1) = 0 \\ (x - 1)^2 = 0 \end{cases} \Leftrightarrow x = 1.$$

Từ đó ta có $$y = \dfrac{x + 1}{2} = 1$$.

Ta thấy $$x = y = 1$$ thỏa mãn ĐKXĐ.

Vậy hệ phương trình có nghiệm duy nhất $$(x, y) = (1; 1)$$.

**Nhận xét.** Các bạn sau có lời giải tốt: *Phạm Duy Nguyên Lâm*, 8A1, THCS Thanh Xuân, Q. Thanh Xuân; *Nguyễn Đức Trọng*, 9E, THCS Đa Tốn, Gia Lâm, **Hà Nội**; *Huỳnh Nguyên Phát*, 8A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**; *Ngô Thị An Bình*, 8E, THCS Đặng Thai Mai, TP. Vinh; *Nguyễn Tất Thắng*, 9D, THCS Bạch Liêu, Yên Thành; *Văn Lê Quốc Anh*, 9C, THCS Mai Hùng, TX. Hoàng Mai, **Nghệ An**; *Trần Trung Phúc*, 8A4, THCS Ngô Gia Tự, Hồng Bàng; *Nguyễn Tuấn Dương*, 9D5, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**; *Lê Thành Trung*, 9D, THCS Điện Biên, TP. Thanh Hóa, **Thanh Hóa**; *Trần Tuấn Minh*, 9D, THCS Thọ Sơn, TP. Việt Trì, **Phú Thọ**.

*NGUYỄN NGỌC HÂN*

**Bài 7(206).** Cho $$x, y, z$$ là các số thực dương. Chứng minh rằng

$$x^2 + y^2 + z^2 + xyz + 4 \ge 2(xy + yz + zx).$$

**Lời giải.** Trong $$3$$ số $$x - 2$$, $$y - 2$$, $$z - 2$$ tồn tại $$2$$ số có tích không âm, giả sử $$2$$ số là $$x - 2$$ và $$y - 2$$.

Ta có

$$(x - 2)(y - 2) \ge 0 \Rightarrow z(x - 2)(y - 2) \ge 0 \Rightarrow xyz \ge 2zx + 2yz - 4z. \quad (1)$$

Mặt khác

$$(x - y)^2 + (z - 2)^2 \ge 0 \Rightarrow x^2 + y^2 + z^2 + 4 \ge 2xy + 4z. \quad (2)$$

Cộng vế với vế $$(1)$$ và $$(2)$$ ta được

$$x^2 + y^2 + z^2 + xyz + 4 \ge 2(xy + yz + zx) \quad \text{(đpcm)}.$$

Đẳng thức xảy ra khi $$x = y = z = 2$$.

**Nhận xét.** Các bạn sau có lời giải đúng: *Phan Đức Đạt*, *Bạch Thái Sơn*, 7A1, THCS Vĩnh Yên, TP. Vĩnh Yên; *Nguyễn Ngô Quang Tùng*, 8A, THCS Lý Tự Trọng, Bình Xuyên, **Vĩnh Phúc**; *Huỳnh Nguyên Phát*, 8A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**; *Nguyễn Tất Thắng*, 9D, THCS Bạch Liêu, Yên Thành; *Văn Lê Quốc Anh*, 9C, THCS Mai Hùng, TX. Hoàng Mai; *Nguyễn Công An*, 8E, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Đức Trọng*, 9E, THCS Đa Tốn, Gia Lâm; *Nguyễn Lương Uy*, *Đỗ Hoàng Nhật Nam*, 9C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**; *Trần Tuấn Minh*, 9D, THCS Thọ Sơn; *Trần Minh Khôi*, *Lương Minh Hiếu*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Lê Thành Trung*, 9D, THCS Điện Biên, TP. Thanh Hóa, **Thanh Hóa**; *Trần Trung Phúc*, 8A4, THCS Ngô Gia Tự, Hồng Bàng, **Hải Phòng**.

*NGUYỄN MINH ĐỨC*

**Bài 8(206).** Cho tứ giác $$ABCD$$ nội tiếp đường tròn tâm $$O$$. $$E$$ là giao điểm của $$AC$$ và $$BD$$. Gọi $$M, N$$ theo thứ tự là tâm đường tròn nội tiếp các tam giác $$BCE, DCE$$. $$P, Q$$ theo thứ tự là tâm các đường tròn bàng tiếp đối diện đỉnh $$E$$ của các tam giác $$ADE, ABE$$. Chứng minh rằng tứ giác $$MNPQ$$ nội tiếp được một đường tròn.

**Lời giải.** *Ta có bổ đề sau: Tứ giác $$ABCD$$ có hai đường chéo cắt nhau tại $$I$$ nội tiếp được trong một đường tròn khi và chỉ khi $$IA \cdot IC = IB \cdot ID$$ (bạn đọc tự chứng minh).*

<figure class="ttt-figure">
  <img src="/public/ttt/208/figures/giai-dap-toan-ki-truoc-fig2.svg" alt="Tứ giác ABCD nội tiếp đường tròn (O) với các tâm nội tiếp M, N và tâm bàng tiếp P, Q">
  <figcaption>Hình vẽ lời giải Bài 8(206).</figcaption>
</figure>

Ta có

$$\begin{aligned}
\widehat{PAC} &= \widehat{PAD} + \widehat{DAC} = \frac{180^\circ - \widehat{DAC}}{2} + \widehat{DAC} = 90^\circ + \frac{\widehat{DAC}}{2} = 90^\circ + \frac{\widehat{DBC}}{2} = 90^\circ + \frac{\widehat{EBC}}{2} \\
&= 90^\circ + \frac{180^\circ - \widehat{ECB} - \widehat{CEB}}{2} = 180^\circ - \frac{\widehat{ECB}}{2} - \frac{\widehat{CEB}}{2} = 180^\circ - \widehat{ECM} - \widehat{CEM} = \widehat{EMC} = \widehat{PMC}.
\end{aligned}$$

Do đó tứ giác $$PAMC$$ nội tiếp nên $$EM \cdot EP = EA \cdot EC$$.

Tương tự ta cũng có $$EN \cdot EQ = EA \cdot EC$$.

Dẫn đến $$EM \cdot EP = EN \cdot EQ$$.

Từ đó suy ra tứ giác $$MNPQ$$ nội tiếp được một đường tròn.

**Nhận xét.** Các bạn sau có lời giải tốt: *Huỳnh Nguyên Phát*, 8A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**; *Ngô Thị An Bình*, 8E, THCS Đặng Thai Mai, TP. Vinh; *Nguyễn Tất Thắng*, 9D, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Nguyễn Đức Trọng*, 9E, THCS Đa Tốn, Gia Lâm; *Trần Quý Dương*, 9A, THCS Thạch Thất, Thạch Thất; *Nguyễn Lương Uy*, *Đỗ Hoàng Nhật Nam*, 9C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**; *Lương Minh Hiếu*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**.

*TRẦN QUANG HÙNG*
