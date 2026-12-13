---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 172)"
issue: "175"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung"
pages: "16–18, 30"
order: 160
---

## Bài 1(172)

Tìm các số tự nhiên $$m, n$$ thỏa mãn $$7^m + 3 = 2^n$$.

### Lời giải

**Cách 1.**

- TH1: $$n = 3k \Rightarrow 2^n = 2^{3k} = 8^k$$ chia $$7$$ dư $$1$$ ($$k \in \mathbb{N}^*$$);
- TH2: $$n = 3k + 1 \Rightarrow 2^n = 8^k \cdot 2$$ chia $$7$$ dư $$2$$;
- TH3: $$n = 3k + 2 \Rightarrow 2^n = 8^k \cdot 4$$ chia $$7$$ dư $$4$$.

Từ đó $$2^n$$ chia $$7$$ chỉ có các số dư $$1, 2, 4$$. (1)

Nếu $$m \ge 1 \Rightarrow 7^m \mathrel{\vdots} 7 \Rightarrow 7^m + 3$$ chia $$7$$ dư $$3$$. (2)

Từ (1) và (2) suy ra $$7^m + 3 \neq 2^n$$ với $$m \ge 1$$.

Nếu $$m = 0 \Rightarrow 7^0 + 3 = 4 = 2^n \Rightarrow n = 2$$.

Vậy $$m = 0$$ và $$n = 2$$.

**Cách 2.** Với $$m = 2k, k \in \mathbb{N}^*$$ thì $$7^m + 3 = 49^k + 3$$ chia $$8$$ dư $$4$$ (1).

Với $$m = 2k + 1, k \in \mathbb{N}^*$$ thì $$7^m + 3 = 49^k \cdot 7 + 3$$ chia $$8$$ dư $$2$$ (2).

Từ (1) và (2) suy ra $$7^m + 3$$ chia $$8$$ dư $$2$$ hoặc $$4$$.

Mặt khác với $$n \ge 3$$ thì $$2^n \mathrel{\vdots} 8 \Rightarrow 2^n \neq 7^m + 3$$. Vì $$2^n > 3$$ nên $$n \ge 2$$. Với $$n = 2$$ thì $$7^m + 3 = 4 \Rightarrow m = 0$$.

Vậy $$m = 0$$ và $$n = 2$$.

**Nhận xét.** Nhiều bạn đã tham gia giải bài toán. Những bạn sau có lời giải chính xác, ngắn gọn: *Nghiêm Thị Xuân Mai*, 6A6; *Nguyễn Đình Phúc*, 6A5, THCS Thị trấn Chờ, Yên Phong, **Bắc Ninh**; *Nguyễn Tuấn Minh*, 7A1, THCS Nam Hà, Kiến An, **Hải Phòng**; *Nguyễn Thiên Phúc Anh*, *Hoàng Văn Long*, 7B, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Lê Đức Chính*, *Lê Minh Long*, 6B, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Vũ Nam Tiến Anh*, 7/6, THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, **Khánh Hòa**; *Vũ Minh Khải*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.

*Phùng Kim Dung*

## Bài 2(172)

Cho tam giác $$ABC$$ ($$\widehat{A} \neq 90^\circ$$) với đường trung tuyến $$AM$$ và các đường cao $$BH, CK$$. Đường thẳng qua $$A$$ vuông góc với $$AM$$ cắt các tia $$BH, CK$$ lần lượt tại $$D, E$$. Chứng minh rằng $$DME$$ là tam giác cân.

<figure class="ttt-figure">
  <img src="/public/ttt/175/figures/ket-qua-giai-toan-qua-thu-172-fig1.svg" alt="Hình vẽ Bài 2(172) — Tam giác ABC với trung tuyến AM và đường cao BH, CK">
  <figcaption>Hình vẽ Bài 2(172): Đường thẳng qua \(A\) vuông góc với \(AM\) cắt tia \(BH, CK\) tại \(D, E\).</figcaption>
</figure>

### Lời giải

Xét trường hợp $$\widehat{BAC}$$ nhọn, trường hợp $$\widehat{BAC}$$ tù chứng minh tương tự.

Kẻ $$CF \parallel AM$$ ($$F \in BA$$); $$AN \parallel BC$$ ($$N \in FC$$). Ta có $$\triangle ANC = \triangle CMA$$ (g.c.g). Suy ra $$AN = CM = MB$$. Từ đây dễ thấy $$\triangle ANF = \triangle BMA$$ (g.c.g). Suy ra $$AF = AB$$ (*).

Ta có $$EA \perp AM$$, $$AM \parallel CF$$ nên $$EA \perp CF$$. Mặt khác $$FA \perp CE$$, suy ra $$A$$ là trực tâm của $$\triangle CEF$$. Do đó $$CA \perp EF$$. Mà $$CA \perp BD$$ nên $$BD \parallel EF$$. (**)

Từ $$(*)$$ và $$(**)$$ suy ra $$\triangle ABD = \triangle AEF$$ (g.c.g).

Suy ra $$AE = AD$$.

Ta lại có $$MA \perp ED$$ nên $$\triangle DME$$ cân tại $$M$$.

**Nhận xét.** Các bạn sau có lời giải tốt, được khen là: *Vũ Minh Khải*, *Nguyễn Công Hải*, *Nguyễn Ngọc Lan*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Dương Hải Lâm*, 7A, THCS Đào Sư Tích, Trực Ninh, **Nam Định**; *Vũ Nam Tiến Anh*, 7/6, THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, **Khánh Hòa**.

*HỒ QUANG VINH*

### Bài 3(172)

**Đề bài.** Giải hệ phương trình

$$\begin{cases} x^3 + y - 20 = 12x \\ 2y^3 + 3z - 44 = 24y \\ 5z^3 + 6x - 104 = 60z. \end{cases}$$

**Lời giải.** Hệ phương trình có thể viết thành

$$\begin{cases} x^3 - 12x - 16 = 4 - y \\ 2(y^3 - 12y - 16) = 3(4 - z) \\ 5(z^3 - 12z - 16) = 6(4 - x) \end{cases}$$

$$\Leftrightarrow \begin{cases} (x - 4)(x + 2)^2 = 4 - y & (1) \\ 2(y - 4)(y + 2)^2 = 3(4 - z) & (2) \\ 5(z - 4)(z + 2)^2 = 6(4 - x) & (3) \end{cases}$$

Nhân theo vế của $$(1)$$, $$(2)$$, $$(3)$$ và biến đổi ta được

$$10(x - 4)(y - 4)(z - 4)(x + 2)^2(y + 2)^2(z + 2)^2 = 18(4 - x)(4 - y)(4 - z).$$

$$\Leftrightarrow 2(x - 4)(y - 4)(z - 4)\left[(x + 2)^2(y + 2)^2(z + 2)^2 + 9\right] = 0$$

$$\Leftrightarrow (x - 4)(y - 4)(z - 4) = 0 \Leftrightarrow \left[\begin{array}{l} x = 4 \\ y = 4 \\ z = 4 \end{array}\right.$$

Dễ thấy, nếu một trong ba số $$x, y, z$$ bằng $$4$$ thì từ hệ phương trình suy ra hai số còn lại bằng $$4$$.

Nghĩa là $$\left[\begin{array}{l} x = 4 \\ y = 4 \\ z = 4 \end{array}\right. \Leftrightarrow x = y = z = 4$$ (thỏa mãn).

Vậy hệ phương trình có nghiệm duy nhất $$(x; y; z) = (4; 4; 4)$$.

- **Chú ý.** Khi biến đổi đến hệ gồm các phương trình $$(1)$$, $$(2)$$, $$(3)$$ có thể xét các trường hợp $$x > 4$$ và $$x < 4$$, mỗi trường hợp đều thấy mâu thuẫn, suy ra $$x = 4$$, từ đó có $$x = y = z = 4$$.

**Nhận xét.** Các bạn sau đây có bài giải tốt: *Nguyễn Đăng Khoa*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Thu Phương*, 9A1, THCS Đông Thọ; *Nguyễn Mạnh Kiên*, *Trần Quang Tài*, 8A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Vũ Hải Sơn*, 8A, THCS Kiến Quốc, Kiến Thụy, **Hải Phòng**.

*NGUYỄN ANH DŨNG*

### Bài 4(172)

**Đề bài.** Cho $$a, b, c$$ là các số thực dương thỏa mãn $$abc = 1$$. Chứng minh rằng

$$\dfrac{1}{\sqrt{3a + 4b + 2c}} + \dfrac{1}{\sqrt{3b + 4c + 2a}} + \dfrac{1}{\sqrt{3c + 4a + 2b}} \le 1.$$

**Lời giải.** Áp dụng bất đẳng thức AM-GM, ta có

$$\dfrac{1}{\sqrt{3a + 4b + 2c}} = 3 \cdot \dfrac{1}{\sqrt{3a + 4b + 2c}} \cdot \dfrac{1}{3} \le \dfrac{3}{2}\left(\dfrac{1}{3a + 4b + 2c} + \dfrac{1}{9}\right).$$

Mặt khác, theo bất đẳng thức AM-GM ta lại có

$$3a + 4b + 2c \ge a + 2b + 2 \cdot 3\sqrt[3]{abc} = a + 2b + 6 = (a + b + 1) + (b + 1 + 1) + 3 \ge 3(\sqrt[3]{ab} + \sqrt[3]{b} + 1).$$

Suy ra

$$\dfrac{1}{\sqrt{3a + 4b + 2c}} \le \dfrac{3}{2}\left(\dfrac{1}{3} \cdot \dfrac{1}{\sqrt[3]{ab} + \sqrt[3]{b} + 1} + \dfrac{1}{9}\right) = \dfrac{1}{2} \cdot \dfrac{1}{\sqrt[3]{ab} + \sqrt[3]{b} + 1} + \dfrac{1}{6}.$$

Chứng minh tương tự ta được

$$\dfrac{1}{\sqrt{3b + 4c + 2a}} \le \dfrac{1}{2} \cdot \dfrac{1}{\sqrt[3]{bc} + \sqrt[3]{c} + 1} + \dfrac{1}{6};$$

$$\dfrac{1}{\sqrt{3c + 4a + 2b}} \le \dfrac{1}{2} \cdot \dfrac{1}{\sqrt[3]{ac} + \sqrt[3]{a} + 1} + \dfrac{1}{6}.$$

Kết hợp với $$abc = 1$$, ta được

$$\dfrac{1}{\sqrt{3a + 4b + 2c}} + \dfrac{1}{\sqrt{3b + 4c + 2a}} + \dfrac{1}{\sqrt{3c + 4a + 2b}} \le \dfrac{1}{2}\left(\dfrac{1}{\sqrt[3]{ab} + \sqrt[3]{b} + 1} + \dfrac{1}{\sqrt[3]{bc} + \sqrt[3]{c} + 1} + \dfrac{1}{\sqrt[3]{ac} + \sqrt[3]{a} + 1}\right) + \dfrac{1}{2} = \dfrac{1}{2} \cdot 1 + \dfrac{1}{2} = 1.$$

Đẳng thức xảy ra khi $$a = b = c = 1$$.

**Nhận xét.** Có nhiều bạn tham gia giải bài. Một số bạn biến đổi dài mới đi đến điều phải chứng minh. Sau đây là những bạn có lời giải đúng và ngắn gọn: *Nguyễn Ngọc Lan*, *Nguyễn Công Hải*, 7A3, *Tống Thu Hà*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Thị Thu Phương*, 9A1, THCS Đông Thọ, Yên Phong, **Bắc Ninh**; *Bùi Bích Thảo*, 9B, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Văn Đình Nam*, 8A1, THCS Nguyễn Hồng Lễ, Sầm Sơn, **Thanh Hóa**; *Nguyễn Đức Phú*, 9A1, THCS Nghi Hương, Cửa Lò, **Nghệ An**.

*CAO VĂN DŨNG*

### Bài 5(172)

**Đề bài.** Hãy dùng ngôn ngữ tập hợp để viết lại các mệnh đề sau:

a) Phần tử $$1$$ không phải phần tử của tập hợp $$B$$.

b) Tập hợp $$A$$ và tập hợp $$B$$ chứa cùng các phần tử.

c) Tập hợp $$C$$ chứa tất cả các phần tử của tập hợp $$B$$.

d) Tập hợp $$A$$ không phải là tập con của tập hợp $$B$$.

f) Phần tử $$5$$ thuộc tập hợp $$A$$.

**Lời giải.** a) $$1 \notin B$$; b) $$A = B$$; c) $$C \supseteq B$$; d) $$A \not\subset B$$; f) $$5 \in A$$.

**Nhận xét.** Các bạn sau có lời giải tốt: *Phạm Đức Trí*, 6A2; *Đặng Ngọc Linh*, *Đào Đình Đức*, 6A1, THCS Giảng Võ, Ba Đình, **Hà Nội**; *Vũ Nam Tiến Anh*, 7/6; *Nguyễn Lê Anh Thư*, 8/1, THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, **Khánh Hòa**; *Đào Văn Chiến*, *Nguyễn Công Hùng*, *Nguyễn Ngọc Lan*, *Vũ Minh Khải*, *Nguyễn Công Hải*, 7A3; *Nguyễn Chí Công*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Phương Mai*, 7C, THCS Lê Văn Thịnh, Gia Bình; *Mẫn Bá Hiếu A*, 7A3; *Trần Quang Tài*, 8A1, THCS Yên Phong; *Nguyễn Thị Thu Phương*, 9A1, THCS Đông Thọ, Yên Phong, **Bắc Ninh**; *Đào Ngọc Hải Đăng*, 8A, THCS Lý Tự Trọng, Bình Xuyên, **Vĩnh Phúc**; *Nguyễn Tuấn Dương*, 6A5, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**; *Võ Nguyễn Thảo Uyên*, 7A6, THCS Thốt Nốt, Q. Thốt Nốt, **Cần Thơ**; *Trần Thị Minh Nguyệt*, 8D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

*TRỊNH HOÀI DƯƠNG*

### Bài 6(172)

**Đề bài.** Cho tam giác $$ABC$$ với $$O, J$$ thứ tự là tâm đường tròn ngoại tiếp và tâm đường tròn bàng tiếp đối diện đỉnh $$A$$. Gọi $$BE, CF$$ là các đường phân giác của tam giác $$ABC$$. Chứng minh rằng $$OJ \perp EF$$.

**Lời giải.** **Bổ đề.** Cho tam giác $$ABC$$, $$J$$ là tâm đường tròn bàng tiếp đối diện đỉnh $$A$$. Gọi $$M, N$$ theo thứ tự là hình chiếu của $$J$$ trên $$AC, AB$$. Khi đó

$$AM = AN = \dfrac{a + b + c}{2} = p.$$

*Bạn đọc tự chứng minh bổ đề.*

*Trở lại giải bài toán.*

Gọi $$H, K$$ theo thứ tự là hình chiếu của $$O$$ trên $$AC, AB$$; $$M, N$$ theo thứ tự là hình chiếu của $$J$$ trên $$AC, AB$$; $$P, Q$$ theo thứ tự là hình chiếu của $$O$$ trên $$JM, JN$$; $$L$$ là giao điểm của $$OJ$$ và $$EF$$.

<figure class="ttt-figure">
  <img src="/public/ttt/175/figures/cont-19-fig1.svg" alt="Tam giác ABC với tâm ngoại tiếp O, tâm bàng tiếp J, các đường phân giác BE, CF và các hình chiếu H, K, M, N, P, Q">
</figure>

Vì $$AM = AN = p$$; $$AH = \dfrac{b}{2}$$; $$AK = \dfrac{c}{2}$$ và $$\widehat{ABE} = \widehat{CBE}$$; $$\widehat{ACF} = \widehat{BCF}$$, theo bổ đề trên và tính chất đường phân giác của tam giác, ta có

$$\dfrac{OP}{OQ} = \dfrac{HM}{KN} = \dfrac{AM - AH}{AN - AK} = \dfrac{p - \dfrac{b}{2}}{p - \dfrac{c}{2}} = \dfrac{a + c}{a + b} = \dfrac{\dfrac{bc}{a + b}}{\dfrac{cb}{a + c}} = \dfrac{AF}{AE}.$$

Mặt khác vì $$OP, OQ$$ tương ứng song song với $$AF, AE$$ nên $$\widehat{POQ} = \widehat{FAE}$$.

Vậy các tam giác $$OPQ$$, $$AFE$$ đồng dạng.

*(Xem tiếp trang 6)*

## Kết quả giải toán... *(Tiếp theo trang 18)*

Kết hợp với tứ giác $$OPJQ$$ nội tiếp, ta có

$$\widehat{AFL} = \widehat{OPQ} = \widehat{OJQ} = \widehat{OJN}.$$

Do đó tứ giác $$LFNJ$$ nội tiếp.

Từ đó, chú ý rằng $$\widehat{FNJ} = 90^\circ$$, suy ra $$\widehat{FLJ} = 90^\circ$$.

Điều đó có nghĩa là $$OJ \perp EF$$.

**Nhận xét.** Bài toán này khó, chỉ có bạn *Nguyễn Lê Anh Thư*, $$8^1$$, THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, **Khánh Hòa** tham gia giải. Lời giải của bạn Anh Thư tương tự với lời giải trên.

**NGUYỄN MINH HÀ**
