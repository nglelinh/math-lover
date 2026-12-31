---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 153)"
issue: "155"
order: 120
pages: "12–15"
section: "Kết quả Giải toán qua thư"
author: "Nhiều tác giả"
---

### Bài 1(153)

Tính

$$A = \dfrac{1^2}{1^2 - 100 + 5000} + \dfrac{2^2}{2^2 - 200 + 5000} + \dots + \dfrac{99^2}{99^2 - 9900 + 5000}.$$

**Lời giải.** Xét $$k \in \mathbb{N}^*$$ ta có

$$(100 - k)^2 - (100 - k) \cdot 100 + 5000 = 100^2 - 2 \cdot 100 \cdot k + k^2 - 100^2 + 100k + 5000 = k^2 - 100k + 5000.$$

Lần lượt thay $$k = 1; 2; 3; \dots; 99$$ ta có

$$1^2 - 100 + 5000 = 99^2 - 9900 + 5000;$$

$$2^2 - 200 + 5000 = 98^2 - 9800 + 5000;$$

$$\dots$$

$$99^2 - 9900 + 5000 = 1^2 - 100 + 5000.$$

Ta có

$$2A = \dfrac{1^2 + 99^2}{1^2 - 100 + 5000} + \dfrac{2^2 + 98^2}{2^2 - 200 + 5000} + \dots + \dfrac{99^2 + 1^2}{99^2 - 9900 + 5000}.$$

Mặt khác $$k^2 + (100 - k)^2 = k^2 + 100^2 - 2 \cdot 100k + k^2 = 2(k^2 - 100k + 5000)$$.

Do đó $$\dfrac{k^2 + (100 - k)^2}{k^2 - 100k + 5000} = 2$$.

Suy ra $$2A = 2 + 2 + 2 + \dots + 2$$ (có 99 số hạng là 2).

Do đó $$A = \dfrac{2 \cdot 99}{2} = 99$$.

**Nhận xét.** Đây là một bài toán hay, nhiều bạn tham gia và giải đúng. Các bạn trình bày tốt: *Lê Phạm Yến Linh*, 6A8, THCS Chu Văn An, Ngô Quyền; *Phùng Quang Minh*, 9A1, THCS Hồng Bàng, Hồng Bàng; *Nguyễn Bình Nguyên*, 7C10, THCS Trần Phú, Lê Chân, **Hải Phòng**; *Đường Minh Quân*, 7C, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Cao Thị Khánh Linh, Nguyễn Trung Kiên, Nguyễn Đăng Doanh, Bùi Nguyễn Nhật Minh, Trần Đức Tùng, Nguyễn Hưng Phát*, 6B, *Phan Lê Vân Nhi, Phạm Hiếu Ngân, Bùi Thị Minh Thư, Phạm Yến Nhi, Nguyễn An Na*, 7A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**.

**Phùng Kim Dung**

### Bài 2(153)

Cho tam giác $$ABC$$ cân tại $$A$$, đường cao $$AH$$. Từ điểm $$D$$ bất kì trên cạnh $$AB$$ hạ $$DE$$ vuông góc với $$BC$$. Trên đoạn thẳng $$HC$$ lấy điểm $$F$$ sao cho $$FC = EH$$. Qua $$C$$ vẽ đường thẳng vuông góc với $$AC$$ cắt $$AH$$ tại $$G$$. Chứng minh rằng $$\widehat{DFG} = 90^\circ$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/155/figures/ket-qua-giai-toan-qua-thu-fig1.svg" alt="Hình vẽ Bài 2(153)"><figcaption>Hình vẽ Bài 2(153): Tam giác cân \(ABC\) tại \(A\), đường cao \(AH\) và điểm \(G\).</figcaption></figure>

Từ giả thiết, ta có $$HB = HC$$.

Mặt khác $$FC = EH$$ nên $$BE = FH$$ và $$EF = BH = CH$$.

Áp dụng định lí Py-ta-go, ta có

$$DF^2 + FG^2 = (DE^2 + EF^2) + (HF^2 + HG^2) = DE^2 + BH^2 + BE^2 + HG^2 = DE^2 + BH^2 + BE^2 + BG^2 - BH^2 = BD^2 + BG^2. \quad (1)$$

Xét $$\triangle ABG$$ và $$\triangle ACG$$ có $$AB = AC$$, $$BG = CG$$, $$AG$$ chung nên $$\triangle ABG = \triangle ACG$$ (c.c.c).

Suy ra $$\widehat{ABG} = \widehat{ACG} = 90^\circ$$.

Từ đó và (1) ta có $$DF^2 + FG^2 = GD^2$$.

Theo định lí Py-ta-go đảo thì tam giác $$DFG$$ vuông tại $$F$$, suy ra $$\widehat{DFG} = 90^\circ$$.

**Nhận xét.** Có nhiều bạn gửi bài về tòa soạn. Các bạn sau có lời giải tốt: *Đỗ Quang Đăng*, 7A, THCS Vĩnh Yên, TP. Vĩnh Yên, **Vĩnh Phúc**; *Nguyễn Đức Hiếu*, 7C10, THCS Trần Phú, Q. Lê Chân, **Hải Phòng**; *Hoàng Mạnh Nghĩa, Lê Xuân Toàn*, 7D, THCS Lý Nhật Quang, Đô Lương; *Phan Hà Thanh, Nguyễn Thị Kim Chi, Trần Sỹ Tiến, Nguyễn Thị Băng Băng*, 7C, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Phạm Hiếu Ngân, Phạm Yến Nhi, Nguyễn Hải Ly, Phan Thị Thu Hoài, Phạm Ánh Nguyệt, Nguyễn Ngọc Ánh, Bùi Thị Minh Thư*, 7A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**.

**Hồ Quang Vinh**

### Bài 3(153)

Cho $$x, y, z$$ thỏa mãn

$$\begin{cases} 4x^2 + 4z^2 = 17 \\ 4y(x + 2) = 5 \\ 20y^2 + 27 = -16z. \end{cases}$$

Tính giá trị của biểu thức $$P = 30x + 4y + 2013z$$.

**Lời giải.** Hệ phương trình có thể viết thành

$$\begin{cases} 4x^2 + 4z^2 - 17 = 0 \\ -8xy - 16y + 10 = 0 \\ 20y^2 + 16z + 27 = 0. \end{cases}$$

Cộng theo vế các phương trình trong hệ, ta được

$$4x^2 + 4z^2 - 8xy - 16y + 20y^2 + 16z + 20 = 0$$

$$\Leftrightarrow 4(x^2 - 2xy + y^2) + 4(4y^2 - 4y + 1) + 4(z^2 + 4z + 4) = 0$$

$$\Leftrightarrow (x - y)^2 + (2y - 1)^2 + (z + 2)^2 = 0$$

$$\Leftrightarrow \begin{cases} x - y = 0 \\ 2y - 1 = 0 \\ z + 2 = 0 \end{cases} \Leftrightarrow \begin{cases} x = y = \dfrac{1}{2} \\ z = -2. \end{cases}$$

Thử lại, ta thấy $$(x; y; z) = \left(\dfrac{1}{2}; \dfrac{1}{2}; -2\right)$$ thỏa mãn hệ đã cho.

Do đó $$P = 30 \cdot \dfrac{1}{2} + 4 \cdot \dfrac{1}{2} + 2013 \cdot (-2) = -4009$$.

**Nhận xét.** Có nhiều bạn giải đúng theo cách trên. Thực chất đây là bài toán giải hệ phương trình, sau đó ta thay giá trị của $$x, y, z$$ để tính $$P$$. Các bạn sau đây có bài giải tốt: *Hoàng Hà My, Vũ Hoàng Kiên*, 8A, THCS Chu Văn An, Nga Sơn, **Thanh Hóa**; *Nguyễn Trung Hiếu*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Lê Đình Thành*, 7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Huy Quang, Phạm Hiếu Ngân, Phan Lê Vân Nhi, Phan Thị Thu Hoài, Phạm Yến Nhi, Hoàng Tuấn Tài, Nguyễn An Na, Nguyễn Ngọc Ánh, Bùi Thị Minh Thư, Trần Thị Kim Oanh, Thái Thị Thu Sang, Nguyễn Minh Anh, Lê Thị Hằng Nhi*, 7A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Công Huấn, Chu Văn Việt, Tạ Nam Khánh*, 8E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Vũ Anh Đức*, 8C, THCS Nguyễn Cao, Quế Võ, **Bắc Ninh**.

**Nguyễn Anh Dũng**

### Bài 4(153)

Cho các số thực dương $$x, y, z$$. Chứng minh rằng

$$\sqrt{\dfrac{x}{z + 3x}} + \sqrt{\dfrac{y}{x + 3y}} + \sqrt{\dfrac{z}{y + 3z}} \le \dfrac{3}{2}.$$

**Lời giải.** Áp dụng bất đẳng thức AM–GM ta có

$$\dfrac{x}{z + 3x} + \dfrac{1}{4} \ge 2\sqrt{\dfrac{x}{z + 3x} \cdot \dfrac{1}{4}} = \sqrt{\dfrac{x}{z + 3x}}.$$

Tương tự

$$\dfrac{y}{x + 3y} + \dfrac{1}{4} \ge \sqrt{\dfrac{y}{x + 3y}}; \quad \dfrac{z}{y + 3z} + \dfrac{1}{4} \ge \sqrt{\dfrac{z}{y + 3z}}.$$

Do đó

$$\sqrt{\dfrac{x}{z + 3x}} + \sqrt{\dfrac{y}{x + 3y}} + \sqrt{\dfrac{z}{y + 3z}} \le \dfrac{3}{4} + \dfrac{x}{z + 3x} + \dfrac{y}{x + 3y} + \dfrac{z}{y + 3z}.$$

Ta sẽ chứng minh $$\dfrac{x}{z + 3x} + \dfrac{y}{x + 3y} + \dfrac{z}{y + 3z} \le \dfrac{3}{4}$$.

Thật vậy, ta đặt $$a = \dfrac{x}{y}$$, $$b = \dfrac{y}{z}$$, $$c = \dfrac{z}{x} \Rightarrow abc = 1$$.

Khi đó bất đẳng thức trở thành

$$\dfrac{1}{c + 3} + \dfrac{1}{a + 3} + \dfrac{1}{b + 3} \le \dfrac{3}{4}$$

$$\Leftrightarrow (a + 3)(b + 3) + (b + 3)(c + 3) + (c + 3)(a + 3) \le \dfrac{3}{4}(a + 3)(b + 3)(c + 3)$$

$$\Leftrightarrow 3(a + b + c) + 5(ab + bc + ca) \ge 24. \quad (1)$$

(vì $$abc = 1$$).

Bất đẳng thức (1) luôn đúng vì

$$a + b + c \ge 3\sqrt[3]{abc} = 3; \quad ab + bc + ca \ge 3\sqrt[3]{a^2 b^2 c^2} = 3.$$

Vậy bất đẳng thức được chứng minh và dấu "$$=$$" xảy ra khi $$x = y = z$$.

**Nhận xét.** Đây là bài toán không quá khó vì thế có nhiều bạn tham gia giải bài, một số bạn biến đổi dài dòng mới đi đến kết quả. Những bạn sau đây có lời giải đúng và ngắn gọn: *Trần Đức Duy*, 9A4, THCS Yên Lạc, Yên Lạc; *Kim Huy Hoàng*, 9B, *Trần Bình Minh*, 8E1, *Nguyễn Hoài Phương*, 9E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Hữu Trung Kiên, Nguyễn Xuân Kiên*, 8A3, THCS Lâm Thao, Lâm Thao; *Phan Thị Thuỳ Linh*, 9A2, THCS Giấy Phong Châu, Phù Ninh; *Hà Ngọc Khang*, 9B, THCS Thanh Hà, Thanh Ba, **Phú Thọ**; *Chu Thị Hằng*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Phùng Quang Minh*, 9A1, THCS Hồng Bàng, Hồng Bàng, **Hải Phòng**; *Cao Việt Hải Nam*, 9E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Trương Cao Minh*, 9A6, THCS Cầu Giấy, Cầu Giấy, **Hà Nội**.

**Cao Văn Dũng**

### Bài 5(153)

Cho một bảng gồm $$2015 \times 2015$$ ô vuông nhỏ. Điền vào mỗi ô một số $$+1$$ hoặc $$-1$$. Cạnh mỗi dòng $$i$$ ghi tích các số của dòng đó và gọi là $$x_i$$. Dưới mỗi cột $$i$$ ghi tích các số của cột đó và gọi là $$y_i$$ ($$i = 1, 2, 3, \dots, 2015$$), (xem hình). Chứng minh rằng $$4030$$ số $$x_i, y_i$$ nhận được luôn có tổng khác $$0$$.

<figure class="ttt-figure"><img src="/public/ttt/155/figures/ket-qua-giai-toan-qua-thu-fig2.svg" alt="Hình vẽ Bài 5(153)"><figcaption>Hình vẽ Bài 5(153): Bảng \(2015 \times 2015\) với tích các hàng \(x_1, \dots, x_{2015}\) và tích các cột \(y_1, \dots, y_{2015}\).</figcaption></figure>

**Lời giải.** Giả sử tổng của $$4030$$ số $$x_i, y_i$$ bằng $$0$$. Ta có

$$x_1 + x_2 + \dots + x_{2015} + y_1 + y_2 + \dots + y_{2015} = 0,$$

mà mỗi số $$x_i$$ và $$y_i$$ đều bằng $$-1$$ hoặc $$1$$ nên trong $$4030$$ số $$x_i, y_i$$ có $$2015$$ số bằng $$-1$$ và $$2015$$ số bằng $$1$$.

Suy ra tích $$x_1 \cdot x_2 \cdots x_{2015} \cdot y_1 \cdot y_2 \cdots y_{2015} = -1$$ (vì có một số lẻ số thừa số bằng $$-1$$). (1)

Mặt khác $$x_1 \cdot x_2 \cdots x_{2015} = y_1 \cdot y_2 \cdots y_{2015}$$ (đều là tích của tất cả các số trong bảng).

Suy ra $$x_1 \cdot x_2 \cdots x_{2015} \cdot y_1 \cdot y_2 \cdots y_{2015} = (x_1 \cdot x_2 \cdots x_{2015})^2 = 1$$ (mâu thuẫn với (1)).

Suy ra điều giả sử là sai.

Vậy tổng của $$4030$$ số $$x_i, y_i$$ luôn khác $$0$$.

**Nhận xét.** Có nhiều bạn gửi bài đến tòa soạn, hầu hết các bài đều giải đúng. Các bạn sau đây có lời giải tốt: *Trần Hữu Đức Mạnh*, 9A, *Cao Khắc Tân*, 7A, THCS Đặng Thai Mai, TP. Vinh; *Nguyễn Đình Quân*, 8B, THCS Bạch Liêu, Yên Thành; *Lê Xuân Toàn, Hoàng Mạnh Nghĩa, Lê Đình Thành, Nguyễn Sỹ Trọng, Nguyễn Sỹ Quyền, Nguyễn Thị Hương Giang*, 7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Đặng Quanh Anh*, 9A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**; *Ngô Đặng Công Vinh*, 7B9, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**; *Trần Quang Tài*, 7A1, *Đỗ Thúy Hồng*, 8A1, THCS Yên Phong, Yên Phong; *Trần Minh Quân*, 7A1, THCS Từ Sơn, Từ Sơn; *Tạ Viết Hoàn*, 7C, THCS Nguyễn Cao, Quế Võ, **Bắc Ninh**; *Dương Quang Tùng*, 9A4, THCS Yên Lạc, Yên Lạc; *Lê Ngọc Hoa*, 8E1, *Trần Thế Vinh, Đinh Thị Thanh Huyền, Nguyễn Hoài Phương, Đinh Văn Thái, Lê Anh Dũng, Kim Thị Hồng Lĩnh*, 9E1, *Nguyễn Kim Dân, Bùi Anh Vũ, Kim Huy Hoàng, Phan Huyền Ngọc, Nguyễn Văn Huấn, Nguyễn Văn Hoàng*, 9B, THCS Vĩnh Tường, Vĩnh Tường; *Phạm Ngọc Hoa*, 8A1, THCS Sông Lô; *Lê Hồng Nhung*, 7A, THCS Vĩnh Yên, TP. Vĩnh Yên, **Vĩnh Phúc**; *Nguyễn Đức Tân, Cao Đức Học, Nguyễn Chí Công*, 7A3, THCS Lâm Thao, Lâm Thao; *Nguyễn Thị Ngọc Huyền*, 9A, THCS Hùng Vương, T.X Phú Thọ, **Phú Thọ**; *Nguyễn Nhật Linh*, 8E, THCS Lê Quý Đôn, TP. Tuyên Quang, **Tuyên Quang**.

**Trịnh Hoài Dương**

### Bài 6(153)

Cho đường tròn $$(O; R)$$ và dây $$BC = R\sqrt{3}$$ cố định. Trên cung lớn $$BC$$ lấy điểm $$A$$ bất kì sao cho tam giác $$ABC$$ nhọn. Vẽ các đường cao $$BE$$ và $$CF$$ của tam giác $$ABC$$. Chứng minh rằng

$$\dfrac{1}{BE} + \dfrac{1}{CF} \ge \dfrac{4}{3R}.$$

**Lời giải.** Gọi $$F$$ là hình chiếu của $$C$$ trên $$AB$$.

<figure class="ttt-figure"><img src="/public/ttt/155/figures/ket-qua-giai-toan-qua-thu-fig3.svg" alt="Hình vẽ Bài 6(153)"><figcaption>Hình vẽ Bài 6(153): Đường tròn \((O; R)\), dây \(BC = R\sqrt{3}\), trung điểm \(M\) và hai đường cao \(BE, CF\).</figcaption></figure>

Vì $$BC = R\sqrt{3}$$ nên $$\widehat{BAC} = 60^\circ$$, do đó $$2AF = AC$$.

Theo định lí Py-ta-go, ta có

$$BC^2 = FB^2 + FC^2 = (AB - AF)^2 + AC^2 - AF^2 = AB^2 - 2AB \cdot AF + AF^2 + AC^2 - AF^2 = AB^2 + AC^2 - AB \cdot AC.$$

Suy ra $$4BC^2 = (AB + AC)^2 + 3(AB - AC)^2 \ge (AB + AC)^2$$. Do đó $$2BC \ge AB + AC$$.

Ta có

$$\dfrac{1}{BE} + \dfrac{1}{CF} = \dfrac{1}{BA \sin 60^\circ} + \dfrac{1}{CA \sin 60^\circ} = \dfrac{2}{\sqrt{3}}\left(\dfrac{1}{BA} + \dfrac{1}{CA}\right)$$

$$= \dfrac{2}{\sqrt{3}} \cdot \dfrac{1}{BA + CA}(BA + CA)\left(\dfrac{1}{BA} + \dfrac{1}{CA}\right)$$

$$\ge \dfrac{2}{\sqrt{3}} \cdot \dfrac{1}{2BC} \cdot 2\sqrt{BA \cdot CA} \cdot 2\sqrt{\dfrac{1}{BA \cdot CA}}$$

$$= \dfrac{4}{\sqrt{3}} \cdot \dfrac{1}{BC} = \dfrac{4}{\sqrt{3}} \cdot \dfrac{1}{2BM} = \dfrac{4}{\sqrt{3}} \cdot \dfrac{1}{2BO \sin 60^\circ} = \dfrac{4}{3R}$$

(theo bất đẳng thức AM–GM).

Đẳng thức xảy ra khi và chỉ khi $$AB = AC$$.

**Nhận xét.** Có nhiều bạn tham gia giải bài. Xin nêu tên một vài bạn có lời giải tốt: *Nguyễn Văn Hoàng, Nguyễn Kim Dân, Kim Huy Hoàng, Hạ Trung Hiếu, Phan Huyền Ngọc*, 9B, *Nguyễn Hoài Phương, Lê Anh Dũng*, 9E1, THCS Vĩnh Tường, Vĩnh Tường; *Dương Quang Tùng, Nguyễn Văn Hiếu*, 9A4, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Cao Việt Hải Nam*, 9E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**.

**Nguyễn Minh Hà**

### Được thưởng kì này — Thi giải toán qua thư

*Nguyễn Đức Hiếu*, 7C10, THCS Trần Phú, Q. Lê Chân, **Hải Phòng**; *Cao Việt Hải Nam*, 9E, THCS Đặng Thai Mai, TP. Vinh, *Hoàng Mạnh Nghĩa, Nguyễn Sỹ Trọng, Nguyễn Sỹ Quyền*, 7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Lê Anh Dũng*, 9E1, THCS Vĩnh Tường, Vĩnh Tường; *Dương Quang Tùng*, 9A4, THCS Yên Lạc, Yên Lạc; *Lê Hồng Nhung*, 7A, THCS Vĩnh Yên, TP. Vĩnh Yên, **Vĩnh Phúc**; *Phan Lê Vân Nhi, Phạm Hiếu Ngân*, 7A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Vũ Hoàng Kiên*, 8A, THCS Chu Văn An, Nga Sơn, **Thanh Hóa**; *Nguyễn Trung Hiếu*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Chu Thị Hằng*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Nhật Linh*, 8E, THCS Lê Quý Đôn, TP. Tuyên Quang, **Tuyên Quang**; *Trương Cao Minh*, 9A6, THCS Cầu Giấy, Cầu Giấy, **Hà Nội**.
