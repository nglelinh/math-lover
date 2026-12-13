---
layout: ttt_article
title: "Kết quả Giải toán qua thư (Kì 267)"
issue: "269-270"
month: 9
year: 2025
lang: vi
section: "Giải toán qua thư"
author: "Nguyễn Việt Hải"
pages: "32"
order: 32
permalink: /ttt/269-270/32-ket-qua-giai-toan-qua-thu/
---

**Bài 1(267).** Cho $$x$$ là số thực thỏa mãn $$x^2 - x$$ là một số nguyên khác $$1$$ và $$x^3 - 2x$$ cũng là một số nguyên. Chứng minh rằng $$x$$ là một số nguyên.

**Lời giải.** Xét $$x^3 - 2x - (x^2 - x) = x^3 - x^2 - x = x(x^2 - x - 1)$$.

Đặt $$n = x^3 - 2x - (x^2 - x)$$ thì $$n$$ là số nguyên.

Do $$x^2 - x$$ là một số nguyên khác $$1$$ nên $$x^2 - x - 1$$ là số nguyên khác $$0$$.

Đặt $$m = x^2 - x - 1$$ thì $$m$$ là số nguyên khác $$0$$. Khi đó ta có $$mx = n$$.

- Nếu $$n = 0$$ thì do $$m$$ là số nguyên khác $$0$$ nên $$x = 0$$ và $$x$$ là số nguyên.
- Nếu $$n \ne 0$$ ta đặt $$(m, n) = a$$, lúc đó $$m = ab$$, $$n = ac$$ với các số nguyên $$a, b, c$$ đều khác $$0$$ và $$(b, c) = 1$$.

Thay vào đẳng thức $$mx = n$$ được $$bx = c$$.

Từ đó và từ $$x^2 - x - 1 = m = ab$$ ta có

$$
ab^3 = b^2m = b^2(x^2 - x - 1) = b^2x^2 - b^2x - b^2 = c^2 - bc - b^2,
$$

suy ra

$$
c^2 = bc + b^2 + ab^3 = b(c + b + ab^2).
$$

Do các số $$a, b, c$$ đều là các số nguyên khác không thì số $$b$$ phải là ước số của số $$c^2$$ nhưng vì $$(b, c) = 1$$ nên $$\lvert b \rvert = 1$$.

Từ $$\lvert b \rvert = 1$$ và từ $$bx = c$$, suy ra hoặc $$b = 1$$ thì $$x = c$$ là số nguyên, hoặc $$b = -1$$ thì $$x = -c$$ là số nguyên.

**Nhận xét.** Một số bạn biến đổi đến $$mx = n$$ với $$m$$ và $$n$$ đều là số nguyên, suy ra ngay $$x$$ là số nguyên. Điều này không luôn đúng, chẳng hạn $$2x = 3$$. Các bạn sau có lời giải đúng, tuy một vài bạn còn thiếu sót nhỏ: *Ngô Hoàng Bách*, *Nguyễn Huy Long*, 7A, THCS Lý Tự Trọng, Bình Xuyên, **Vĩnh Phúc**; *Thái Hữu Đạt*, 7A, THCS Bạch Liêu, Yên Thành; *Phan Khôi Nguyên*, 7D, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Lê Thị Thanh Bình*, 7A3, THCS Lê Văn Thiêm, TP. Hà Tĩnh; *Phan Phú Quý*, 6A, THCS Bình Thịnh, Đức Thọ, **Hà Tĩnh**.

**NGUYỄN VIỆT HẢI**

**Bài 2(267).** Cho các số nguyên dương $$a, b, c, x, y, z$$ thỏa mãn $$a^2bc = x^2yz$$. Hỏi $$a^{2025}(b^{2025} + c^{2025}) + x^{2025}(y^{2025} + z^{2025})$$ là số nguyên tố hay hợp số?

**Lời giải.** Ta chứng minh nhận xét sau: "Cho bốn số nguyên dương $$m, n, p, q$$ thỏa mãn $$mn = pq$$ thì $$m + n + p + q$$ là hợp số".

Thật vậy, giả sử $$(m, p) = d$$ với $$d > 1$$ thì $$m = dm_1$$, $$p = dp_1$$ với $$(m_1, p_1) = 1$$. Từ giả thiết $$mn = pq$$, suy ra $$m_1n = p_1q$$.

Vì $$(m_1, p_1) = 1$$ nên $$q \vdots m_1$$ hay $$q = tm_1$$ với $$t \in \mathbb{N}^*$$, suy ra $$n = tp_1$$. Từ đây ta có

$$
m + n + p + q = dm_1 + tp_1 + dp_1 + tm_1 = (m_1 + p_1)(d + t).
$$

Vì $$m_1 + p_1 \ge 2$$ và $$d + t \ge 2$$ nên $$m + n + p + q$$ là hợp số.

Trở lại bài toán, từ giả thiết $$a^2bc = x^2yz$$, suy ra $$(a^2bc)^{2025} = (x^2yz)^{2025}$$ hay

$$
(ab)^{2025} \cdot (ca)^{2025} = (xy)^{2025} \cdot (zx)^{2025}.
$$

Từ nhận xét trên ta có $$(ab)^{2025} + (ca)^{2025} + (xy)^{2025} + (zx)^{2025}$$ là hợp số hay

$$
a^{2025}(b^{2025} + c^{2025}) + x^{2025}(y^{2025} + z^{2025})
$$

là hợp số.

**Nhận xét.** Một số bạn mắc sai lầm như từ giả thiết $$a^2bc = x^2yz$$, suy ra $$ab = xy$$ và $$ac = xz$$ hay có bạn suy ra $$\dfrac{a}{x} = \dfrac{b}{y} = \dfrac{c}{z}$$. Các bạn sau có lời giải đúng: *Nguyễn Thế Minh*, ... *(còn tiếp ở trang sau)*

Ninh; *Nguyễn Thị Huệ Phương*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Thái Hữu Đạt*, 7A, THCS Bạch Liêu, Yên Thành; *Đặng Văn Hoàng, Nguyễn Đình Sơn Lâm, Nguyễn Hà Vy*, 6A1, THCS Quán Hành, Nghi Lộc; *Nguyễn Trần Gia Bảo*, 7B, *Thái Hải Nam, Trần Hải Phong*, 7C, *Phan Khôi Nguyên*, 7D, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Diệu Huyền*, 6D, THCS Xuân Diệu, Can Lộc, **Hà Tĩnh**.

*NGUYỄN NGỌC HÂN*

### Bài 3(267)

Hai người chơi một trò chơi như sau: Người chơi thứ nhất chọn một số bất kì trong bảy số sau: $$-3, -2, -1, 1, 2, 3, 4$$. Sau đó, người chơi thứ hai thêm vào số đó một trong bảy số trên. Tiếp theo, người chơi thứ nhất thêm vào tổng thu được một trong bảy số đã cho. Biết rằng ai lần đầu chọn số âm thì lần sau cũng phải chọn số âm, ai lần đầu chọn số dương thì lần sau cũng phải chọn số dương. Người nào tạo tổng là $$-30$$ hoặc $$30$$ là người thắng cuộc. Hãy chứng tỏ rằng người chơi thứ hai luôn có cách thắng cuộc.

**Lời giải.** Nếu người thứ nhất chọn số dương thì người thứ hai chọn số dương sao tổng là $$5$$ (chẳng hạn người thứ nhất chọn số $$1$$ thì người thứ hai chọn số $$4$$), cứ như vậy người thứ hai tạo được tổng là $$10, 15, 20, 25, 30$$ và là người thắng cuộc.

Nếu người thứ nhất chọn số âm thì người thứ hai chọn số $$4$$, khi đó tổng là số dương. Người thứ hai luôn chọn số $$4$$ để số dương tăng dần. Cứ như vậy cho đến lượt người thứ hai: Nếu tổng là $$26$$ thì người thứ hai chọn số $$4$$, nếu tổng là $$27$$ thì người thứ hai chọn số $$3$$, nếu tổng là $$28$$ thì người thứ hai chọn số $$2$$, nếu tổng là $$29$$ thì người thứ hai chọn số $$1$$.

Như vậy người thứ hai luôn có cách chơi để thắng.

**Nhận xét.** Trong bảy số đã cho, số có giá trị tuyệt đối lớn nhất là số dương (số $$4$$), nên người thắng cuộc là người tạo ra số $$30$$. Người thứ hai muốn tạo số $$30$$ thì cần tạo được số $$25$$, cứ như vậy cần tạo các số $$20, 15, 10, 5$$. *Các bạn sau có lời giải đúng: Đỗ Thiên Ân*, 6T, THCS Kim Đồng, Tân Lạc, **Hòa Bình**; *Vũ Bảo Linh*, AE7.1, THCS Nam Từ Liêm, **Hà Nội**; *Đặng Văn Hoàng*, 6A1, THCS Quán Hành, Nghi Lộc; *Thái Hữu Đạt*, 7A, THCS Bạch Liêu, Yên Thành; *Thái Hải Nam*, 7C, *Phan Khôi Nguyên*, 7D, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Trần Thị Ngọc Trâm*, 6A, THCS Bình Thịnh, Đức Thọ; *Lê Thị Thanh Bình*, 7A3, THCS Lê Văn Thiêm, TP. Hà Tĩnh, **Hà Tĩnh**.

*NGUYỄN PHÚC BÌNH*

### Bài 4(267)

Cho tam giác $$ABC$$ cân tại $$A$$ có $$\widehat{BAC} = 108^\circ$$. Lấy điểm $$M$$ nằm bên trong tam giác $$ABC$$ sao cho $$\widehat{MBC} = 18^\circ$$, $$\widehat{MCB} = 12^\circ$$. Tính số đo của góc $$MAB$$.

**Lời giải.** Vì góc $$BAC$$ là góc lớn nhất của tam giác $$ABC$$ nên $$BC > BA$$. Theo đó, luôn tồn tại điểm $$D$$ thuộc tia đối của tia $$AB$$ sao cho $$BD = BC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/cont-35-bai-4-267-fig1.svg" alt="Hình minh họa Bài 4(267)">
  <figcaption>Hình vẽ minh họa Bài 4(267): tam giác \(ABC\) cân tại \(A\) có \(\widehat{BAC} = 108^\circ\) và điểm \(D\) trên tia đối của tia \(AB\) sao cho \(BD = BC\).</figcaption>
</figure>

Vì tam giác $$ABC$$ cân tại $$A$$ và $$\widehat{BAC} = 108^\circ$$ nên $$\widehat{ABC} = \widehat{ACB} = 36^\circ$$. Kết hợp $$\widehat{MBC} = 18^\circ$$, suy ra $$\widehat{MBA} = 18^\circ$$.

Vậy tam giác $$BCD$$ cân tại $$B$$ và nhận tia $$BM$$ là tia phân giác của góc $$CBD$$ nên đường thẳng $$MB$$ là đường trung trực của đoạn thẳng $$CD$$, suy ra $$MD = MC$$.

Tam giác $$BCD$$ cân tại $$B$$ có $$\widehat{CBD} = 36^\circ$$ nên $$\widehat{BCD} = 72^\circ$$. Kết hợp $$\widehat{MCB} = 12^\circ$$, suy ra $$\widehat{MCD} = 60^\circ$$.

Vậy tam giác $$MCD$$ là tam giác đều nên $$DC = MC$$. (1)

Lúc này tam giác $$CAD$$ có $$\widehat{CAD} = 72^\circ$$, $$\widehat{ACD} = \widehat{BCD} - \widehat{ACB} = 72^\circ - 36^\circ = 36^\circ$$, suy ra $$\widehat{ADC} = 72^\circ$$.

Vậy tam giác $$CAD$$ cân tại $$C$$, suy ra $$DC = AC$$. (2)

Từ (1) và (2) suy ra $$AC = MC$$, dẫn đến tam giác $$CMA$$ cân tại $$C$$ và có

$$\widehat{MAC} = (180^\circ - \widehat{MCA}) : 2 = (180^\circ - 24^\circ) : 2 = 78^\circ.$$

Từ đó suy ra

$$\widehat{MAB} = \widehat{BAC} - \widehat{MAC} = 108^\circ - 78^\circ = 30^\circ.$$

**Nhận xét.** *Các bạn sau có lời giải đúng: Ngô Việt Hoàng*, 7A5, THCS Trưng Vương, Mê Linh, **Hà Nội**; *Nguyễn Vân Lam*, 7B8, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**; *Nguyễn Bảo Châu, Tạ Minh Hằng*, 7A6, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Thái Hữu Đạt*, 7A, THCS Bạch Liêu, Yên Thành; *Lê Thị Kim Ngân*, 7A1, THCS Quỳnh Thiện, Hoàng Mai; *Thái Hải Nam, Trần Hải Phong, Trần Nguyên Phong*, 7C, *Phan Khôi Nguyên*, 7D, THCS Đặng Thai Mai, TP. Vinh; *Nguyễn Thái Dũng, Trần Hữu Mạnh, Nguyễn Thị Kim Ngân, Cao Phúc, Trần Bá Sang, Hoàng Văn Tài*, 7B, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Dương Gia Bảo, Nguyễn Gia Bảo, Trần Gia Bảo, Lê Đình Minh Hiếu, Nguyễn Bảo Ngọc, Phan Anh Tuấn*, 7D, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**.

*QUANG ANH*

### Bài 5(267)

Điền vào mỗi ô vuông của bảng $$3 \times 3$$ một trong ba số $$-1, 0, 1$$. Tính xác suất để tổng các số trên mỗi hàng, mỗi cột và mỗi đường chéo của bảng đều bằng $$0$$.

**Lời giải.** Gọi ô $$(i, j)$$ là ô nằm ở hàng $$i$$ cột $$j$$.

+) Nếu không có hàng nào chứa toàn số $$0$$. Để cách điền thỏa mãn thì bảng phải chứa đúng ba số $$0$$, ba số $$1$$ và ba số $$-1$$. Khi đó có ít nhất một đường chéo chính phải chứa ba số đôi một khác nhau. Xét cách điền ba số $$a, b, c$$ đôi một phân biệt trên hàng đầu tiên và giả sử đường chéo chính đi qua ô $$(1, 1)$$ chứa ba số đôi một khác nhau.

| $$a$$ | $$b$$ | $$c$$ |
| :---: | :---: | :---: |
| $$\ldots$$ | $$\ldots$$ | $$\ldots$$ |
| $$\ldots$$ | $$\ldots$$ | $$\ldots$$ |

Lưu ý là ở đường chéo chính chứa $$a$$ cũng phải chứa $$c$$ nên rõ ràng $$c$$ chỉ có thể ở ô $$(2, 2)$$, suy ra ô $$(3, 1)$$ chứa $$c$$. Từ đó bảng phải điền là

| $$a$$ | $$b$$ | $$c$$ |
| :---: | :---: | :---: |
| $$b$$ | $$c$$ | $$a$$ |
| $$c$$ | $$a$$ | $$b$$ |

Do tổng các số trên đường chéo chính bằng $$0$$ nên $$c = 0$$. Suy ra $$(a, b)$$ là $$(1, -1)$$ hoặc $$(-1, 1)$$. Từ đó số cách điền thỏa mãn yêu cầu là $$2 \times 2 = 4$$ vì có hai cách chọn điền $$(a, b)$$ và hai cách chọn đường chéo chính.

+) Nếu có ít nhất một hàng chứa toàn số $$0$$.

Xét hàng đầu tiên hoặc hàng thứ ba chứa toàn số $$0$$. Khi đó ô $$(2, 2)$$ điền số $$a \neq 0$$ thì ô $$(3, 1)$$ và ô $$(3, 3)$$ sẽ điền cùng một số $$b \neq a$$, $$b \neq 0$$ vô lí. Suy ra ô $$(2, 2)$$ điền số $$0$$, kéo theo ô $$(3, 3)$$ cũng điền số $$0$$. Từ đây dễ thấy toàn bộ bảng phải điền số $$0$$.

Xét hàng thứ hai chứa toàn số $$0$$. Khi đó bảng có dạng

| $$a$$ | $$\ldots$$ | $$c$$ |
| :---: | :---: | :---: |
| $$0$$ | $$0$$ | $$0$$ |
| $$-c$$ | $$a$$ | $$-a$$ |

Xét cột đầu tiên có tổng bằng $$0$$ nên $$a = c$$. Như vậy hàng đầu tiên chứa hai số $$a$$ nên $$a = 0$$. Từ đó toàn bộ bảng phải điền số $$0$$.

Tóm lại trong trường hợp này có đúng một cách điền.

Xác suất cần tìm là $$\dfrac{5}{3^9}$$.

**Nhận xét.** Đây là bài toán xác suất. Để giải bài toán xác suất các bạn cần thực hiện các bước sau: Gọi tên biến cố, tính số phần tử của không gian mẫu, tính số kết quả thuận lợi cho biến cố, xác suất cần tính sẽ là tỉ số của hai kết quả vừa tính ở trên (số kết quả thuận lợi / số phần tử của không gian mẫu). Có nhiều bạn gửi lời giải tới tòa soạn, một số bạn cho đáp số đúng nhưng lời giải quá vắn tắt chưa có lập luận. Các lời giải còn lại đều đúng, tuy nhiên các bạn lập luận còn dài dòng và còn gạch xóa. Khi trình bày lời giải gửi, các bạn nên trình bày cẩn thận, sạch đẹp. *Các bạn sau đây có lời giải đúng và hoàn chỉnh: Vũ Mạnh Anh*, 8E, THCS Vĩnh Tường, **Vĩnh Phúc**; *Thái Hữu Đạt*, 7A, THCS Bạch Liêu, Yên Thành; *Bùi ...*, THCS Quỳnh Thiện, Hoàng Mai; *Trần Ngọc Quân*, 7B, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

*NGUYỄN TIẾN LÂM*

### Bài 6(267)

Với $$a, b, c$$ là các số thực dương thỏa mãn $$a + b + c + 2 = abc$$, chứng minh rằng

$$\sqrt{\frac{a^2 - a + 1}{3}} + \sqrt{\frac{b^2 - b + 1}{3}} + \sqrt{\frac{c^2 - c + 1}{3}} \le \frac{2}{3}(a + b + c) - 1.$$

**Lời giải.** Sử dụng bất đẳng thức AM–GM, ta có

$$\begin{aligned}
\sqrt{\frac{a^2 - a + 1}{3}} &= \sqrt{\frac{a + 1}{3} \cdot \frac{a^2 - a + 1}{a + 1}} \\
&\le \frac{1}{2}\left(\frac{a + 1}{3} + \frac{a^2 - a + 1}{a + 1}\right) = \frac{1}{2}\left(\frac{a + 1}{3} + a - 2 + \frac{3}{a + 1}\right) \\
&= \frac{2a}{3} - \frac{5}{6} + \frac{3}{2} \cdot \frac{1}{a + 1}.
\end{aligned}$$

Tương tự,

$$\sqrt{\frac{b^2 - b + 1}{3}} \le \frac{2b}{3} - \frac{5}{6} + \frac{3}{2} \cdot \frac{1}{b + 1};$$

$$\sqrt{\frac{c^2 - c + 1}{3}} \le \frac{2c}{3} - \frac{5}{6} + \frac{3}{2} \cdot \frac{1}{c + 1}.$$

Cộng theo vế ba bất đẳng thức trên ta thu được

$$\sqrt{\frac{a^2 - a + 1}{3}} + \sqrt{\frac{b^2 - b + 1}{3}} + \sqrt{\frac{c^2 - c + 1}{3}} \le \frac{2}{3}(a + b + c) - \frac{5}{2} + \frac{3}{2}\left(\frac{1}{a + 1} + \frac{1}{b + 1} + \frac{1}{c + 1}\right). \quad (1)$$

Từ giả thiết $$a + b + c + 2 = abc$$ ta có

$$(a + 1)(b + 1) + (b + 1)(c + 1) + (c + 1)(a + 1) = (a + 1)(b + 1)(c + 1)$$

hay

$$\frac{1}{a + 1} + \frac{1}{b + 1} + \frac{1}{c + 1} = 1.$$

Thay vào $$(1)$$ ta được

$$\sqrt{\frac{a^2 - a + 1}{3}} + \sqrt{\frac{b^2 - b + 1}{3}} + \sqrt{\frac{c^2 - c + 1}{3}} \le \frac{2}{3}(a + b + c) - 1.$$

Dấu đẳng thức xảy ra khi $$a = b = c = 2$$.

**Nhận xét.** *Chỉ có một bạn đưa ra lời giải đúng cho bài toán này, đó là bạn: Nguyễn Triệu Minh Thư*, 8A2, THCS Sao Việt, Pleiku, **Gia Lai**.

*ĐÀO VĂN NAM*

### Bài 7(267)

Chứng minh rằng số $$50^{30}(a^2 + b^2)^4(c^2 + d^2)^{2025}$$ là tổng của hai số chính phương với $$a, b, c, d$$ là số tự nhiên.

**Lời giải.** Ta có nhận xét sau: Nếu mỗi số $$m$$ và $$n$$ đều là tổng của hai số chính phương thì tích $$mn$$ cũng là tổng của hai số chính phương.

Thật vậy, giả sử $$m = x^2 + y^2$$ và $$n = z^2 + t^2$$ với $$x, y, z, t \in \mathbb{N}$$. Khi đó ta có

$$\begin{aligned}
mn &= (x^2 + y^2)(z^2 + t^2) \\
&= x^2 z^2 + x^2 t^2 + y^2 z^2 + y^2 t^2 \\
&= x^2 z^2 + 2xyzt + y^2 t^2 + x^2 t^2 - 2xyzt + y^2 z^2 \\
&= (xz + yt)^2 + (xt - yz)^2.
\end{aligned}$$

Áp dụng nhận xét trên nhiều lần ta có

$$50^{30}(a^2 + b^2)^4(c^2 + d^2)^{2025} = (7^2 + 1^2)^{30}(a^2 + b^2)^4(c^2 + d^2)^{2025}$$

là tổng của hai số chính phương.

**Nhận xét.** *Các bạn sau có lời giải tốt: Nguyễn Kiều Trang*, 7A5, THCS Trưng Vương, Mê Linh, **Hà Nội**; *Phạm Hải Nguyên*, 7A1, THCS Hồng Bàng, **Hải Phòng**; *Phạm Mạnh Hải*, 8B, THCS Lê Quý Đôn, **Hải Dương**; *Trần Anh Đức*, 8A3, THCS Vũ Duệ, Lâm Thao, **Phú Thọ**.

*HOÀNG LÊ NHẬT TÙNG*

### Bài 8(267)

Cho tam giác $$ABC$$ ($$AB < AC$$) nhọn, không cân, nội tiếp đường tròn $$(O)$$. Đường tròn nội tiếp $$(I)$$ của tam giác $$ABC$$ tiếp xúc với $$BC, CA, AB$$ lần lượt tại $$D, E, F$$. Giả sử $$BC(CA + AB) = AB^2 + AC^2$$. Chứng minh rằng $$OI, EF, BC$$ đồng quy.

**Lời giải.** Ta có hai bổ đề sau:

**Bổ đề 1.** Cho bốn điểm $$A, B, C, D$$ thỏa mãn $$AB^2 - AD^2 = CB^2 - CD^2$$. Khi đó $$AC$$ vuông góc với $$BD$$. Bổ đề này quen thuộc, bạn đọc tự chứng minh.

**Bổ đề 2.** Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$. Tiếp tuyến tại $$A$$ của đường tròn $$(O)$$ cắt $$BC$$ tại $$P$$. Tiếp tuyến tại $$B$$ và $$C$$ của đường tròn $$(O)$$ cắt nhau tại $$T$$. Khi đó $$OP$$ vuông góc $$AT$$.

*Chứng minh.* Gọi $$M$$ là trung điểm của $$BC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/cont-35-bai-8-267-fig1.svg" alt="Hình minh họa Bổ đề 2 Bài 8(267)">
  <figcaption>Hình vẽ minh họa Bổ đề 2 trong Bài 8(267): chứng minh \(OP \perp AT\).</figcaption>
</figure>

Theo hệ thức lượng trong tam giác vuông $$OBT$$, đường cao $$BM$$ ta có

$$OM \cdot OT = OB^2 = OA^2$$

dẫn đến $$\dfrac{OA}{OM} = \dfrac{OT}{OA}$$, do đó tam giác $$OAM$$ đồng dạng với tam giác $$OTA$$, dẫn đến $$\widehat{OAM} = \widehat{OTA}$$. Chú ý rằng, tứ giác $$OAPM$$ nội tiếp đường tròn đường kính $$OP$$ do đó $$\widehat{OPM} = \widehat{OAM} = \widehat{OTA}$$. Gọi $$AT$$ cắt $$OP$$ tại $$S$$ thì tứ giác $$PSMT$$ nội tiếp, dẫn đến $$\widehat{PST} = 90^\circ$$ nên $$OP$$ vuông góc $$AT$$.

**Trở lại bài toán ban đầu.**

Gọi $$S$$ là giao điểm của $$EF$$ và $$BC$$. Theo bổ đề 2 thì $$IS \perp AD$$.

Đặt $$BC = a, AC = b, AB = c, p = \dfrac{a + b + c}{2}$$. Khi đó ta có $$BD = p - b$$, $$AE = p - a$$, $$DM = \dfrac{b - c}{2}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/269-270/figures/cont-35-bai-8-267-fig2.svg" alt="Hình minh họa Bài 8(267)">
  <figcaption>Hình vẽ minh họa Bài 8(267): chứng minh \(OI, EF, BC\) đồng quy tại \(S\).</figcaption>
</figure>

Theo bổ đề 1 ta cần có

$$\begin{aligned}
OA^2 - OD^2 &= IA^2 - ID^2 \\
\Leftrightarrow OM^2 + MB^2 - OM^2 - MD^2 &= IA^2 - IF^2 \\
\Leftrightarrow MB^2 - MD^2 &= AF^2 \\
\Leftrightarrow \frac{a^2}{4} - \frac{(b - c)^2}{4} &= (p - a)^2 \\
\Leftrightarrow a^2 - (b^2 - 2bc + c^2) &= (b + c - a)^2 \\
\Leftrightarrow a^2 + 2bc - b^2 - c^2 &= b^2 + c^2 + a^2 + 2bc - 2ab - 2ca \\
\Leftrightarrow 2(b^2 + c^2) &= 2ab + 2ac \\
\Leftrightarrow b^2 + c^2 &= a(b + c) \text{ (đúng theo giả thiết).}
\end{aligned}$$

Vậy $$OI$$ vuông góc với $$AD$$, suy ra $$O, I, S$$ thẳng hàng và dẫn đến $$OI, BC, EF$$ đồng quy.

**Nhận xét.** Bài toán này khó nên có ít bạn tham gia giải. *Các bạn có lời giải đúng: Nguyễn Mạnh Đạt*, 8C, THCS Lê Quý Đôn, TP. Hải Dương, **Hải Dương**; *Nguyễn Tất Han, Nguyễn Tất Hoàng Anh*, 9C, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

*LƯU CÔNG ĐÔNG*
