---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 269+270)"
issue: "272-273"
section: "Kết quả Giải toán qua thư"
author: "Nguyễn Việt Hải"
pages: "32"
order: 320
permalink: /ttt/272-273/32-ket-qua-giai-toan-qua-thu-269-270/
---

## Bài 1(269+270)

**Đề bài.** Hai số $$8^{2025}$$ và $$125^{2025}$$ viết liền nhau trong hệ thập phân thì được số mới có bao nhiêu chữ số?

**Lời giải.** Giả sử $$8^{2025}$$ có $$m$$ chữ số, $$125^{2025}$$ có $$n$$ chữ số ($$m, n$$ nguyên dương). Ta có:

$$10^{m-1} < 8^{2025} < 10^m, \qquad 10^{n-1} < 125^{2025} < 10^n.$$

Nhân theo vế hai bất đẳng thức trên, ta được:

$$10^{m+n-2} < 8^{2025} \cdot 125^{2025} < 10^{m+n}$$

hay

$$10^{m+n-2} < 1000^{2025} < 10^{m+n}$$

hay

$$10^{m+n-2} < 10^{6075} < 10^{m+n}.$$

Suy ra $$m + n - 2 < 6075 < m + n$$, suy ra $$m + n - 1 = 6075$$ nên $$m + n = 6076$$.

Vậy khi viết liền hai số đó trong hệ thập phân sẽ tạo thành số mới có $$6076$$ chữ số.

### Nhận xét

Các bạn giải đúng bài toán này gồm: *Trương Thùy Chi*, *Nguyễn Trung Dũng*, *Nguyễn Hải Đăng*, *Nguyễn Duy Gia Hưng*, *Nguyễn Hoàng Bảo Quyên*, *Nguyễn Quang Vinh*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Trần Văn Hoàng*, 6A2, THCS Vũ Duệ, Lâm Thao; *Vũ Nhật Thành*, 7A6, THCS Yên Lạc, Tam Hồng, **Phú Thọ**; *Trần Sơn Hà*, 7D, THCS Đặng Thai Mai, Trường Vinh; *Nguyễn Văn Huy Khánh*, *Nguyễn Duy Khoa*, 6E, *Nguyễn Kim Tài An*, *Thái Bùi Hà Anh*, *Trương Đình Quốc Anh*, *Bùi Hữu Anh Quân*, 7E, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Hữu Thanh Lâm*, 7A, THCS Bạch Liêu, Yên Thành; *Nguyễn Việt Anh*, *Đặng Văn Hoàng*, *Đinh Trần Bảo Khánh*, *Nguyễn Đình Sơn Lâm*, *Nguyễn Hà Vy*, 7A1, THCS Quán Hành, Nghi Lộc, **Nghệ An**; *Trần Thị Ngọc Trâm*, 7A, THCS Bình Thịnh, Đức Thọ; *Nguyễn Anh Thư*, 7D, THCS Xuân Diệu, Can Lộc, **Hà Tĩnh**.

*NGUYỄN VIỆT HẢI*

## Bài 2(269+270)

**Đề bài.** Hai bạn $$A$$ và $$B$$ chơi một trò chơi như sau: $$A$$ chơi trước, lần lượt hai bạn điền ngẫu nhiên một số từ $$1$$ đến $$100^2$$ vào bảng ô vuông cỡ $$100 \times 100$$. Điểm của $$A$$ là tổng lớn nhất trong $$100$$ hàng, điểm của $$B$$ là tổng lớn nhất trong $$100$$ cột, ai có điểm lớn hơn thì thắng. Hỏi $$A$$ hay $$B$$ có chiến lược thắng hay họ sẽ hòa?

**Lời giải.** Ta chứng minh $$B$$ có chiến lược để thắng.

Giá trị trung bình của mỗi hàng hay mỗi cột là

$$\dfrac{1 + 2 + \dots + 100^2}{100} = 500050.$$

Ta đánh số các cột từ trái qua phải là $$c_1, c_2, \dots, c_{100}$$ và chia thành $$50$$ nhóm gồm $$(c_1, c_2), (c_3, c_4), \dots, (c_{99}, c_{100})$$.

Mỗi khi $$A$$ điền một số $$x$$ vào cột nào đó thì $$B$$ sẽ điền một số có giá trị bằng $$100^2 + 1 - x$$ vào bên cạnh số $$A$$ điền sao cho hai số cùng nhóm như trên. Ví dụ $$A$$ điền số $$100$$ vào cột $$3$$ hàng $$10$$ thì $$B$$ sẽ điền số $$100^2 + 1 - 100 = 9901$$ vào cột $$4$$ hàng $$10$$.

Như vậy tổng của một nhóm luôn bằng $$100^2 + 1$$, suy ra tất cả các hàng đều có giá trị bằng $$50 \cdot (100^2 + 1) = 500050$$. Do đó điểm của $$A$$ là $$500050$$ bằng đúng điểm trung bình của mỗi hàng.

*(Còn tiếp trang sau)*

Ở hàng cuối cùng, B không điền như bình thường mà xáo trộn vị trí của ít nhất một ô, tức là có ít nhất hai ô bị xáo trộn, khi đó sẽ có một cột có tổng các số nhỏ hơn 500050 và một cột có tổng các số lớn hơn 500050, do đó B thắng A.

**Nhận xét.** Đa số lời giải của các bạn đều đưa ra chiến lược B chỉ hòa mà không thắng được A. Chẳng hạn nếu A ghi một số bất kì thì B ghi số đó vào ô bên cạnh. Hay có bạn đưa ra chiến lược nếu A ghi số $$x$$ vào ô $$(m, n)$$ thì B ghi số $$100^2 + 1 - x$$ vào ô đối xứng với ô $$(m, n)$$ qua đường chéo chính.

*NGUYỄN NGỌC HÂN*

## Bài 3(269+270)

Tìm tất cả các số nguyên dương $$x, y$$ và số nguyên tố lẻ $$p$$ sao cho $$p^x = y(y + 2)$$.

**Lời giải.** Do $$p$$ là số nguyên tố lẻ và $$x$$ là số nguyên dương nên $$p^x$$ là số nguyên dương lẻ, suy ra $$y$$ và $$y + 2$$ là các số nguyên dương lẻ liên tiếp, kéo theo $$(y, y + 2) = 1$$.

Do đó $$y + 2 = p^m,\ y = p^n$$ với $$m, n$$ là các số tự nhiên và $$m > n \ge 0$$.

Do $$m > n$$ nên $$p^m \mathrel{\vdots} p^n$$, suy ra $$y + 2 \mathrel{\vdots} y$$, dẫn đến $$2 \mathrel{\vdots} y$$. Kết hợp với $$y$$ là số nguyên dương lẻ, suy ra $$y = 1$$.

Từ đó $$p^x = 3$$, dẫn đến $$p = 3,\ x = 1$$.

Vậy $$p = 3,\ x = y = 1$$.

**Nhận xét.** Các bạn sau có lời giải đúng: *Nguyễn Duy Hưng*, 7A4, THCS Tam Dương, Tam Dương; *Vũ Nhật Thành*, 7A6, THCS Yên Lạc, Tam Hồng, **Phú Thọ**; *Đào Thuận Hải*, *Nguyễn Duy Gia Hưng*, *Mẫn Văn Nam*, *Nguyễn Yến Oanh*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Trần Thị Ngọc Trâm*, 7A, THCS Bình Thịnh, Đức Thọ; *Nguyễn Linh Đan*, 7D, THCS Xuân Diệu, Can Lộc, **Hà Tĩnh**; *Trần Sơn Hà*, 7D, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**.

*NGUYỄN PHÚC BÌNH*

## Bài 4(269+270)

Cho tam giác $$ABC$$ có $$\widehat{ABC} = 40^\circ,\ \widehat{ACB} = 30^\circ$$. Trên tia đối của tia $$AB$$ lấy điểm $$M$$, trên tia đối của tia $$CB$$ lấy điểm $$N$$ sao cho $$MA = NC = BC$$. Chứng minh rằng tam giác $$BMN$$ là tam giác vuông.

**Lời giải.** Trên đoạn $$BM$$ lấy điểm $$D$$ sao cho $$DM = AB$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-35-fig1.svg" alt="Hình vẽ Bài 4(269+270)" />
  <figcaption>Hình vẽ Bài 4(269+270): Tam giác \(BMN\) và điểm phụ \(D\) trên đoạn \(BM\).</figcaption>
</figure>

Ta có $$BD = MA = BC$$, suy ra tam giác $$BCD$$ cân tại $$B$$ nên ta có

$$
\widehat{BDC} = \frac{180^\circ - \widehat{ABC}}{2} = \frac{180^\circ - 40^\circ}{2} = 70^\circ.
$$

$$
\widehat{DAC} = \widehat{ABC} + \widehat{ACB} = 40^\circ + 30^\circ = 70^\circ.
$$

Suy ra $$\widehat{BDC} = \widehat{DAC}$$ nên tam giác $$ACD$$ cân tại $$C$$, suy ra $$CD = CA$$. Khi đó

$$
\triangle CDM = \triangle CAB \text{ (c.g.c) nên } MC = BC = NC.
$$

Từ đây suy ra tam giác $$BMN$$ vuông tại $$M$$.

**Nhận xét.** Một số bạn làm đúng nhưng rất tiếc không ghi họ tên và địa chỉ. Các bạn sau có lời giải đúng: *Nguyễn Duy Hưng*, 7A4, THCS Tam Dương, Tam Dương, **Phú Thọ**; *Đặng Văn Hoàng*, *Nguyễn Phúc Hưng*, *Đinh Trần Bảo Khánh*, *Nguyễn Đình Lộc*, 7A1, THCS Quán Hành, Nghi Lộc; *Nguyễn Kim Tài An*, *Bùi Hữu Anh Quân*, 7E, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

*QUANG ANH*

## Bài 5(269+270)

Xét bảng ô vuông cỡ $$7 \times 7$$. Hỏi phải tô màu ít nhất bao nhiêu ô vuông đơn vị của bảng sao cho mọi hình vuông cỡ $$2 \times 2$$ đều chứa ít nhất một ô được tô màu?

**Lời giải.** Bảng ô vuông cỡ $$7 \times 7$$ có $$(7 - 1) \times (7 - 1) = 36$$ hình vuông cỡ $$2 \times 2$$.

Mỗi ô vuông đơn vị được tô nằm trong nhiều nhất bốn hình vuông cỡ $$2 \times 2$$ (những ô vuông đơn vị ở biên thì nằm trong một hoặc hai hình vuông cỡ $$2 \times 2$$). Do đó nếu có $$T$$ ô được tô thì tổng số ô trên các hình vuông cỡ $$2 \times 2$$ không vượt quá $$4T$$. Vì cần tổng đó không nhỏ hơn $$36 \times 1 = 36$$ (do mỗi hình vuông cỡ $$2 \times 2$$ cần ít nhất một ô được tô) nên $$4T \ge 36 \Rightarrow T \ge 9$$.

Vậy cần tô ít nhất 9 ô.

Một cách tô thỏa mãn như hình sau:

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-35-fig2.svg" alt="Bảng 7x7 với 9 ô được tô màu ở Bài 5(269+270)" />
  <figcaption>Cách tô 9 ô trên bảng \(7 \times 7\) sao cho mọi hình vuông \(2 \times 2\) đều có ít nhất một ô được tô.</figcaption>
</figure>

**Nhận xét.** Đây là bài toán dễ. Hầu hết các bạn gửi lời giải tới tòa soạn đều đúng. Tuy nhiên vì đây là bài toán cực trị, cụ thể là tìm giá trị nhỏ nhất của $$k$$ (số ô được tô màu), ta cần làm đủ các bước:

- Chỉ ra một chặn dưới cho $$k$$, tức là chứng minh $$k \ge m$$.
- Chỉ ra dấu bằng có thể xảy ra, tức là có thể xây dựng được cấu hình thỏa mãn với $$m$$ ô được tô màu.

Một số bạn đã không thực hiện bước thứ hai.

Các bạn sau đây có lời giải đúng và gọn: *Phạm Hà Mi*, 8A1, THCS Nguyễn Hiền, Nam Ninh, **Ninh Bình**; *Vũ Bảo Linh*, AE8.1, THCS Nam Từ Liêm, **Hà Nội**; *Nguyễn Khôi Nguyên*, 9A1, THCS Yên Phong, Yên Phong; *Nguyễn Thị Ngọc Châm*, *Nguyễn Minh Nhật*, *Nguyễn Đức Chấn Phong*, *Nguyễn Tuấn Thành*, 8A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Thái Hữu Đạt*, 8A, THCS Bạch Liêu, Yên Thành; *Võ Hoàng Phúc*, 8A, *Đặng Ngọc Minh*, *Hoàng Đức Minh*, *Thái Hải Nam*, 8C, *Nguyễn Trọng Dũng*, *Phan Khôi Nguyên*, 8D, *Nguyễn Khánh Ngọc*, 8E, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**.

*NGUYỄN TIẾN LÂM*

## Bài 6(269+270)

Cho các số thực $$a, b, c$$ thỏa mãn $$a, b, c > \sqrt[3]{2}$$. Chứng minh rằng

$$
\frac{\sqrt[3]{ab^2 - 2}}{(b + 2c)^2} + \frac{\sqrt[3]{bc^2 - 2}}{(c + 2a)^2} + \frac{\sqrt[3]{ca^2 - 2}}{(a + 2b)^2} \le \frac{a + b + c}{27}.
$$

**Lời giải.** Sử dụng bất đẳng thức AM-GM, ta có

$$
\frac{\sqrt[3]{ab^2 - 2}}{(b + 2c)^2} \le \frac{\sqrt[3]{ab^2 - 2}}{\left(3\sqrt[3]{bc^2}\right)^2} = \frac{1}{9}\sqrt[3]{\frac{1}{c^2} \cdot \frac{1}{c^2} \cdot \left(a - \frac{2}{b^2}\right)} \le \frac{1}{27}\left(\frac{2}{c^2} + a - \frac{2}{b^2}\right).
$$

Thiết lập các bất đẳng thức tương tự rồi cộng lại, ta thu được ngay kết quả cần chứng minh. Dấu đẳng thức xảy ra khi và chỉ khi $$a = b = c = \sqrt[3]{3}$$.

**Nhận xét.** Đây là một bài toán bất đẳng thức hay nhưng không khó. Ý tưởng chính của bài toán là sử dụng bất đẳng thức AM-GM bằng cách tách ghép để triệt tiêu các phân thức. Các bạn sau đây có lời giải đúng, ngắn gọn: *Nguyễn Bảo Châu*, *Tạ Minh Hằng*, *Nguyễn Hữu Đức Trí*, 8A6, THCS Yên Lạc, Tam Hồng, **Phú Thọ**.

*HOÀNG LÊ NHẬT TÙNG*

## Bài 7(269+270)

Với $$x, y$$ là các số thực thỏa mãn $$1 \le x, y \le 3$$, tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức

$$
P = (x + y)\left(\frac{1}{x^2} + \frac{1}{y^2}\right).
$$

**Lời giải.**

- **Tìm giá trị nhỏ nhất của $$P$$.**

  Từ giả thiết $$1 \le x, y \le 3$$, suy ra $$2 \le x + y \le 6$$.

  Ta có $$\frac{1}{x^2} + \frac{1}{y^2} \ge \frac{2}{xy} \ge \frac{8}{(x + y)^2}$$.

  Suy ra $$P = (x + y)\left(\frac{1}{x^2} + \frac{1}{y^2}\right) \ge \frac{8}{x + y} \ge \frac{8}{6} = \frac{4}{3}$$.

  Dấu đẳng thức xảy ra khi $$x = y = 3$$.

  Vậy giá trị nhỏ nhất của $$P$$ là $$\frac{4}{3}$$ khi $$x = y = 3$$.

- **Tìm giá trị lớn nhất của $$P$$.**

  Không giảm tính tổng quát, giả sử $$1 \le y \le x \le 3$$. Đặt $$t = \frac{x}{y}$$ thì $$1 \le t \le 3$$.

  Ta có

  $$
  P = (yt + y)\left(\frac{1}{y^2 t^2} + \frac{1}{y^2}\right) = y(t + 1)\frac{1 + t^2}{y^2 t^2} = \frac{(t + 1)(t^2 + 1)}{yt^2} \le \frac{(t + 1)(t^2 + 1)}{t^2} \quad (\text{vì } y \ge 1).
  $$

  Ta chứng minh $$\frac{(t + 1)(t^2 + 1)}{t^2} \le \frac{40}{9}$$ với $$1 \le t \le 3$$.

  Thật vậy, bất đẳng thức tương đương với $$9t^3 - 31t^2 + 9t + 9 \le 0$$ hay $$(t - 3)(9t^2 - 4t - 3) \le 0$$.

  Bất đẳng thức này đúng vì $$t - 3 \le 0$$ và $$9t^2 - 4t - 3 = (4t^2 - 4t) + (3t^2 - 3) + 2t^2 > 0$$.

  Do đó $$P \le \frac{40}{9}$$. Dấu đẳng thức xảy ra khi chẳng hạn $$x = 3,\ y = 1$$.

  Vậy giá trị lớn nhất của $$P$$ là $$\frac{40}{9}$$, khi chẳng hạn $$x = 3,\ y = 1$$.

**Nhận xét.** Đây là một bài bất đẳng thức khá cơ bản và không khó nên có rất nhiều lời giải gửi về tòa soạn. Xin tuyên dương các bạn sau cho lời giải đúng, trình bày sạch đẹp: *Nguyễn Bảo Châu*, *Tạ Minh Hằng*, *Nguyễn Hữu Đức Tín*, 8A6, THCS Yên Lạc, Tam Hồng, **Phú Thọ**; *Võ Hoàng Phúc*, 8A, *Phan Khôi Nguyên*, 8D, *Lưu Khánh Nhật*, 8E, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**; *Đặng Gia Uy*, 9A, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**.

*ĐÀO VĂN NAM*

## Bài 8(269+270)

Cho hai hình vuông $$ABCD$$ và $$BCEF$$ có chung cạnh $$BC$$. Gọi $$P$$ nằm trên đoạn $$CE$$ và $$Q$$ nằm trên đoạn $$EF$$ sao cho $$AP$$ và $$DQ$$ cắt nhau trên $$BC$$. Chứng minh rằng $$\widehat{PBQ} = 45^\circ$$.

**Lời giải.** Gọi $$N$$ là giao điểm của $$BP$$ và $$CF$$.

<figure class="ttt-figure">
  <img src="/public/ttt/272-273/figures/cont-35-fig3.svg" alt="Hình vẽ Bài 8(269+270)" />
  <figcaption>Hình vẽ Bài 8(269+270): Hai hình vuông \(ABCD\) và \(BCEF\) chung cạnh \(BC\).</figcaption>
</figure>

Theo định lí Thales ta có

$$
\frac{NB}{NP} = \frac{BF}{CP} = \frac{AB}{CP} = \frac{MB}{MC},
$$

suy ra $$MN \parallel AB$$, dẫn đến tam giác $$CMN$$ vuông cân tại $$M$$.

Vì $$MC$$ là đường trung bình của tam giác $$DEQ$$ nên $$\frac{CM}{EQ} = \frac{1}{2}$$, kéo theo $$\frac{CN}{EQ} = \frac{\sqrt{2}CM}{EQ} = \frac{\sqrt{2}}{2}$$.

Mặt khác, tam giác $$BCE$$ vuông cân tại $$C$$ nên $$EB = \sqrt{2}CB$$, kéo theo $$\frac{CB}{EB} = \frac{\sqrt{2}}{2}$$.

Do đó ta có $$\frac{CN}{EQ} = \frac{CB}{EB}$$. Kết hợp với $$\widehat{BCN} = \widehat{BEQ} (= 45^\circ)$$, suy ra các tam giác $$CBN$$ và $$EBQ$$ đồng dạng nên $$\widehat{CBN} = \widehat{EBQ}$$.

Từ đó suy ra

$$
\widehat{PBQ} = \widehat{PBE} + \widehat{EBQ} = \widehat{PBE} + \widehat{CBN} = \widehat{CBE} = 45^\circ.
$$

**Nhận xét.** Bài toán này không khó. Một số bạn dùng phương pháp đại số để giải nên phần trình bày dài. Các bạn sau có lời giải đúng: *Trịnh Bảo Bình*, 8T, THCS Kim Đồng, Tân Lạc, **Phú Thọ**; *Trịnh Hoàng Nam*, *Đặng Gia Uy*, 9A, *Phạm Minh Hải*, 9B, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Đào Duy Thành Công*, *Lê Nguyễn Ngọc Diệp*, 9A1, THCS Lê Văn Thịnh, Gia Bình, *Nguyễn Khôi Nguyên*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Thái Hữu Đạt*, 8A, THCS Bạch Liêu, Yên Thành; *Võ Hoàng Phúc*, 8A, *Đặng Ngọc Minh*, *Hoàng Đức Minh*, *Thái Hải Nam*, 8C, *Phan Khôi Nguyên*, 8D, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**.

*LƯU CÔNG ĐÔNG*

## Được thưởng kì này — Thi giải toán qua thư

*Bùi Hữu Anh Quân*, *Nguyễn Kim Tài An*, 7E, THCS Lý Nhật Quang, Đô Lương; *Thái Hữu Đạt*, 8A, THCS Bạch Liêu, Yên Thành; *Phan Khôi Nguyên*, *Võ Hoàng Phúc*, 8A, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**; *Nguyễn Khôi Nguyên*, 9A1, *Nguyễn Duy Gia Hưng*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Trần Thị Ngọc Trâm*, 7A, THCS Bình Thịnh, Đức Thọ, **Hà Tĩnh**; *Đặng Gia Uy*, 9A, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Nguyễn Duy Hưng*, 7A4, THCS Tam Dương, Tam Dương, **Phú Thọ**.
