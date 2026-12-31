---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 152)"
slug: "12-ket-qua-giai-toan-qua-thu"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung, Hồ Quang Vinh, Nguyễn Anh Dũng, Cao Văn Dũng, Trịnh Hoài Dương, Nguyễn Minh Hà"
issue: 154
month: 12
year: 2015
magazine_pages: "12–15"
lang: vi
permalink: /ttt/154/12-ket-qua-giai-toan-qua-thu/
---

## Bài 1 (152)

Tìm chữ số tận cùng của một lũy thừa, biết rằng cơ số của lũy thừa đó là số tự nhiên lớn nhất có hai chữ số và hiệu hai chữ số đó bằng $$7$$, số mũ của lũy thừa đó là số tự nhiên nhỏ nhất có $$16$$ ước số dương.

**Lời giải.** Số tự nhiên lớn nhất có hai chữ số là $$99$$ mà hiệu của hai chữ số là $$7$$ nên số đó là $$92$$.

Gọi $$n$$ là số tự nhiên nhỏ nhất có $$16$$ ước số dương. Vì $$16 = 16 \cdot 1 = 8 \cdot 2 = 4 \cdot 4 = 4 \cdot 2 \cdot 2 = 2 \cdot 2 \cdot 2 \cdot 2$$ nên $$n$$ có nhiều nhất $$4$$ ước số nguyên tố.

Vì $$n$$ là số nhỏ nhất nên ta xét các trường hợp:

- Nếu $$n$$ chỉ có một ước số nguyên tố là $$2$$, đặt $$n = 2^x$$ thì $$x + 1 = 16 \Rightarrow x = 15$$. Suy ra $$n = 2^{15}$$.
- Nếu $$n$$ có hai ước số nguyên tố là $$2$$ và $$3$$, đặt $$n = 2^x \cdot 3^y$$ ($$x \ge y$$). Ta có $$(x + 1)(y + 1) = 8 \cdot 2$$ hoặc $$(x + 1)(y + 1) = 4 \cdot 4$$. Do đó $$x = 7, y = 1$$ hoặc $$x = y = 3$$. Suy ra $$n = 2^7 \cdot 3^1$$ hoặc $$n = 2^3 \cdot 3^3$$.
- Nếu $$n$$ có ba ước số nguyên tố là $$2, 3$$ và $$5$$, đặt $$n = 2^x \cdot 3^y \cdot 5^z$$ ($$x \ge y \ge z$$). Khi đó $$(x + 1)(y + 1)(z + 1) = 4 \cdot 2 \cdot 2$$. Suy ra $$x = 3, y = 1, z = 1$$. Do đó $$n = 2^3 \cdot 3^1 \cdot 5^1$$.
- Nếu $$n$$ có bốn ước số nguyên tố là $$2, 3, 5$$ và $$7$$. Đặt $$n = 2^x \cdot 3^y \cdot 5^z \cdot 7^t$$ ($$x \ge y \ge z \ge t$$). Khi đó $$(x + 1)(y + 1)(z + 1)(t + 1) = 2 \cdot 2 \cdot 2 \cdot 2$$. Suy ra $$x = y = z = t = 1$$. Do đó $$n = 2 \cdot 3 \cdot 5 \cdot 7$$.

Vì $$n$$ nhỏ nhất nên $$n = 120$$.

Ta có $$92^{120} = (92^4)^{30} = (\dots 6)^{30} = (\dots 6)$$.

Vậy chữ số tận cùng cần tìm là $$6$$.

**Nhận xét.** Đây là một bài toán hay và kiến thức tương đối cơ bản nên rất nhiều bạn tham gia và giải đúng tuy nhiên một số bạn còn xét thiếu trường hợp của $$n$$. Các bạn sau trình bày đẹp, chính xác được khen kì này: *Trần Như Quỳnh*, *Phạm Hiếu Ngân*, 7A; *Nguyễn Đăng Doanh*, *Nguyễn Hưng Phát*, 6B; *Phạm Thị Thủy Diệp*, 6C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Lê Đình Thành*, 7D, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Thị Thắm*, 7C, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Lê Minh Việt Anh*, 7A, THCS Vĩnh Yên, TP. Vĩnh Yên; *Nguyễn Hải Khoa*, 6A, THCS Lý Tự Trọng, Bình Xuyên; *Nguyễn Thị Hoàng Ngân*, 6A3, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Phan Trung Kiên*, 6A3, THCS Lê Quang Cường, TP. Vũng Tàu, **Bà Rịa – Vũng Tàu**; *Đặng Thị Thanh Phúc*, 7G, THCS Lương Thế Vinh, TP. Tuy Hòa, **Phú Yên**.

*PHÙNG KIM DUNG*

## Bài 2 (152)

Cho tam giác $$ABC$$ có $$\widehat{A} = 45^\circ$$; $$\widehat{B} = 120^\circ$$. Trên tia $$AB$$ lấy điểm $$D$$ sao cho $$AD = 3AB$$. Tính số đo góc $$ADC$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/154/figures/p12-fig1.svg" alt="Hình vẽ tam giác ABC với góc A bằng 45 độ, góc B bằng 120 độ, điểm D trên tia AB sao cho AD = 3AB và DH vuông góc BC"><figcaption>Hình minh họa Bài 2(152): kẻ \(DH \perp BC\) với \(H \in BC\).</figcaption></figure>

Kẻ $$DH \perp BC$$ ($$H \in BC$$). Từ giả thiết

$$
\widehat{ABC} = 120^\circ \Rightarrow \widehat{HBD} = 60^\circ \Rightarrow \widehat{HDB} = 30^\circ.
$$

Từ đó $$BH = \dfrac{1}{2}BD = BA$$, suy ra $$\triangle BAH$$ cân tại $$B$$, dẫn đến $$\widehat{HAB} = 30^\circ$$. Vậy tam giác $$HAD$$ cân tại $$H$$, suy ra $$HA = HD$$. $$(1)$$

Lại có $$\widehat{HAC} = \widehat{HCA} = 15^\circ$$, nên tam giác $$HAC$$ cân tại $$H$$, suy ra $$HA = HC$$. $$(2)$$

Từ $$(1)$$, $$(2)$$ ta thấy $$HC = HD$$, nghĩa là tam giác $$HCD$$ vuông cân tại $$H$$. Suy ra $$\widehat{HDC} = 45^\circ$$.

Do đó $$\widehat{ADC} = \widehat{BDH} + \widehat{HDC} = 45^\circ + 30^\circ = 75^\circ$$.

**Nhận xét.** Tất cả các lời giải gửi về tòa soạn đều tìm đúng kết quả $$\widehat{ADC} = 75^\circ$$. Các bạn sau có lời giải ngắn gọn: *Lê Minh Việt Anh*, *Lê Hồng Nhung*, 7A, THCS Vĩnh Yên, TP. Vĩnh Yên, **Vĩnh Phúc**; *Lê Trung Hiếu*, *Nguyễn Chí Công*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Thị Thùy Anh*, *Nguyễn Thị Phương Nhung*, *Nguyễn Thị Linh Đan*, *Hoàng Mạnh Nghĩa*, *Nguyễn Sỹ Trọng*, *Nguyễn Xuân Đạt*, 7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Ngọc Ánh*, *Phạm Huyền Trang*, *Phạm Hiếu Ngân*, *Trần Như Quỳnh*, 7A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Đặng Thị Thanh Phúc*, 7G, THCS Lương Thế Vinh, TP. Tuy Hòa, **Phú Yên**.

*HỒ QUANG VINH*

## Bài 3 (152)

Giải hệ phương trình

$$
\begin{cases}
x + y + z = 2016 & (1) \\
\dfrac{xy}{x^2 + xy + y^2} + \dfrac{yz}{y^2 + yz + z^2} + \dfrac{zx}{z^2 + zx + x^2} = 1. & (2)
\end{cases}
$$

**Lời giải.**

- Nếu $$x = 0$$, từ $$(2)$$ suy ra

$$
\dfrac{yz}{y^2 + yz + z^2} = 1 \Rightarrow y^2 + z^2 = 0 \Rightarrow y = 0;\; z = 0
$$

(Không thỏa mãn).

Vậy $$x \ne 0$$. Tương tự, ta có $$y \ne 0;\; z \ne 0$$.

Do đó $$x^2 + xy + y^2 = \left(x + \dfrac{y}{2}\right)^2 + \dfrac{3y^2}{4} > 0$$.

Ta có $$(x - y)^2 \ge 0 \Rightarrow x^2 + y^2 \ge 2xy$$

$$
\Rightarrow x^2 + xy + y^2 \ge 3xy \Rightarrow \dfrac{xy}{x^2 + xy + y^2} \le \dfrac{1}{3}.
$$

Dấu đẳng thức xảy ra khi và chỉ khi $$x = y$$.

Tương tự

$$
\dfrac{yz}{y^2 + yz + z^2} \le \dfrac{1}{3};\quad \dfrac{zx}{z^2 + zx + x^2} \le \dfrac{1}{3}.
$$

Suy ra

$$
\dfrac{xy}{x^2 + xy + y^2} + \dfrac{yz}{y^2 + yz + z^2} + \dfrac{zx}{z^2 + zx + x^2} \le 1. \quad (3)
$$

Dấu đẳng thức ở $$(3)$$ xảy ra khi $$x = y = z$$.

Kết hợp với $$(1)$$, ta được

$$
x = y = z = \dfrac{2016}{3} = 672.
$$

Vậy hệ phương trình có nghiệm duy nhất là $$(x, y, z) = (672;\; 672;\; 672)$$.

**Nhận xét.** Hầu hết các bạn gửi bài về tòa soạn đều làm theo cách trên. Một số bạn đã làm như sau:

$$
\begin{aligned}
&x^2 + y^2 \ge 2xy \Rightarrow x^2 + xy + y^2 \ge 3xy \\
&\Rightarrow \dfrac{xy}{x^2 + xy + y^2} \le \dfrac{xy}{3xy} = \dfrac{1}{3}.
\end{aligned}
$$

Viết như vậy là thiếu chặt chẽ vì một trong hai số $$x, y$$ có thể là số âm.

Các bạn sau đây có bài giải tốt: *Phạm Thị Ngọc Diệp*, 8C, THCS Bạch Liêu, Yên Thành; *Nguyễn Trọng Bằng*, 9A2, THCS Thị trấn Quán Hành, Nghi Lộc, **Nghệ An**; *Hoàng Như Nghĩa*, *Nguyễn Hữu Thiêm*, 8A1, *Tô Tiến Thành*, *Đặng Thị Lan*, *Nguyễn Thị Nga*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Tạ Kim Thanh Hiền*, 7A4, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Minh Nghĩa*, 9B, THCS Nguyễn Thượng Hiền, Ứng Hòa; *Nguyễn Minh Đức*, 8A1, THCS Nhân Chính, Thanh Xuân, **Hà Nội**. Ngoài ra còn rất nhiều bạn lớp 7A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh** có bài giải tốt.

*NGUYỄN ANH DŨNG*

## Bài 4 (152)

Cho tam giác $$ABC$$ vuông tại $$C$$ có $$BC = a$$, $$AC = b$$, $$AB = c$$. Tìm giá trị nhỏ nhất của

$$
P = \dfrac{(a + b)(b + c)(c + a)}{abc}.
$$

**Lời giải.** Theo giả thiết thì $$\triangle ABC$$ vuông tại $$C$$ nên $$c^2 = a^2 + b^2 \ge 2ab \Rightarrow c \ge \sqrt{2ab}$$.

Ta có

$$
\begin{aligned}
(a + b)(b + c)(c + a) &= (a + b)[ab + c(a + b) + c^2] \\
&= (a + b)\left[ab + \dfrac{c^2}{2} + c(a + b) + \dfrac{c^2}{2}\right].
\end{aligned}
$$

Áp dụng bất đẳng thức AM–GM ta có

$$
\begin{aligned}
(a + b)\left[ab + \dfrac{c^2}{2} + c(a + b) + \dfrac{c^2}{2}\right] &\ge 2\sqrt{ab}\left(\sqrt{2}c\sqrt{ab} + 2c\sqrt{ab} + \dfrac{c\sqrt{2ab}}{2}\right) \\
&= abc(4 + 3\sqrt{2}).
\end{aligned}
$$

$$
\Rightarrow P = \dfrac{(a + b)(b + c)(c + a)}{abc} \ge \dfrac{abc(4 + 3\sqrt{2})}{abc} = 4 + 3\sqrt{2}.
$$

Dấu đẳng thức xảy ra khi

$$
a^2 + b^2 = c^2;\; 2ab = c^2;\; a = b \Leftrightarrow a = b = \dfrac{c}{\sqrt{2}}.
$$

Vậy $$\min P = 4 + 3\sqrt{2}$$ khi $$\triangle ABC$$ vuông cân tại $$C$$.

**Nhận xét.** Có rất nhiều bạn tham gia giải bài, một số bạn giải bài chưa cẩn thận nên dẫn đến một số sai sót. Các bạn sau đây có lời giải đúng và ngắn gọn: *Hà Vi Phương*, 9A2, THCS Supe; *Trần Thị Thu Huyền*, *Trần Mạnh Cường*, *Bùi Thị Mỹ Hạnh*, 9A3; *Triệu Quang Mạnh*, 8A3, THCS Lâm Thao, Lâm Thao; *Nguyễn Sơn Lâm*, 9A4, THCS Giấy Phong Châu, Phù Ninh, **Phú Thọ**; *Chu Thị Hằng*, *Nguyễn Hữu Tinh*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Bùi Thị Minh Thư*, 7A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Phan Ngọc Huyền*, 9B; *Lê Anh Dũng*, 9E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Thị Như Quỳnh A*, 9A; *Đinh Thị Quỳnh Châu*, 8C, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Quang Nam*, 9A, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Trương Cao Minh*, 9A6, THCS Cầu Giấy, Cầu Giấy; *Nguyễn Minh Nghĩa*, 9B, THCS Nguyễn Thượng Hiền, Ứng Hòa, **Hà Nội**; *Nguyễn Văn Cường*, 8A, THCS Hợp Tiến, Nam Sách, **Hải Dương**; *Phạm Hồ Thảo Nguyên*, 9D8, THCS Nguyễn Nghiêm, TP. Quảng Ngãi, **Quảng Ngãi**.

*CAO VĂN DŨNG*

## Bài 5 (152)

Kí hiệu $$[y]$$ là số nguyên lớn nhất không vượt quá $$y$$ và phần lẻ của $$y$$ là $$\{y\} = y - [y]$$. Giải phương trình $$[x[x]] + 4\{x\} = 16$$.

**Lời giải.** *(Theo bạn Lê Công Khôi, 9B, THCS Thanh Hà, Thanh Hà, Phú Thọ)*

Dễ thấy $$0 \le \{x\} < 1$$ với mọi $$x$$. $$(1)$$

Do $$[x[x]] \in \mathbb{Z}$$, $$16 \in \mathbb{Z}$$ và $$[x[x]] + 4\{x\} = 16$$ nên $$4\{x\} \in \mathbb{Z}$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\{x\}$$ chỉ có thể nhận các giá trị $$0;\; \dfrac{1}{4};\; \dfrac{1}{2};\; \dfrac{3}{4}$$.

Ta có

$$
\begin{aligned}
[x[x]] + 4\{x\} = 16 &\Leftrightarrow [([x] + \{x\})[x]] + 4\{x\} = 16 \\
&\Leftrightarrow [[x]^2 + \{x\} \cdot [x]] + 4\{x\} = 16. \quad (*)
\end{aligned}
$$

- **TH1.** $$\{x\} = 0$$. Khi đó $$x = [x]$$. Ta có $$(*) \Leftrightarrow x^2 = 16 \Leftrightarrow x = 4$$ và $$x = -4$$ (Thử lại thấy thỏa mãn).
- **TH2.** $$\{x\} = \dfrac{1}{4}$$. Ta có

$$
\begin{aligned}
(*) &\Leftrightarrow \left[[x]^2 + \dfrac{1}{4}[x]\right] = 15 \Leftrightarrow 15 \le [x]^2 + \dfrac{1}{4}[x] < 16 \\
&\Leftrightarrow 15 + \dfrac{1}{64} \le \left([x] + \dfrac{1}{8}\right)^2 < 16 + \dfrac{1}{64} \\
&\Leftrightarrow \left[\begin{aligned}
&3,75 \le [x] < 3,975 \\
&-3,875 \ge [x] > -4
\end{aligned}\right. \Leftrightarrow [x] = -4.
\end{aligned}
$$

Mà $$\{x\} = \dfrac{1}{4}$$ nên $$x = -3,75$$ (Thử lại thấy thỏa mãn).

- **TH3.** $$\{x\} = \dfrac{1}{2}$$. Làm tương tự như TH2 ta được $$x = -3,5$$.
- **TH4.** $$\{x\} = \dfrac{3}{4}$$. Làm tương tự như TH2 ta được $$x = -3,25$$.

Vậy các giá trị cần tìm của $$x$$ là: $$-4;\; -3,75;\; -3,5;\; -3,25;\; 4$$.

**Nhận xét.** Có rất đông các bạn gửi bài đến tòa soạn, tuy nhiên có nhiều bạn sử dụng biến đổi $$4[x] = [4x]$$ là sai nên giải sai bài toán. Còn một số bạn quên không ghi địa chỉ nên không được khen kì này.

Các bạn sau đây có lời giải tốt: *Nguyễn Trọng Bằng*, 9A2, THCS Thị trấn Quán Hành, Nghi Lộc, **Nghệ An**; *Đinh Vũ Tùng Lâm*, 7A2, THCS Cầu Giấy, Cầu Giấy; *Nguyễn Minh Nghĩa*, 9B, THCS Nguyễn Thượng Hiền, Ứng Hòa, **Hà Nội**; *Tạ Nam Khánh*, 8E1; *Bùi Anh Vũ*, 9B, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**.

*TRỊNH HOÀI DƯƠNG*

## Bài 6 (152)

Cho tam giác nhọn $$ABC$$ nội tiếp đường tròn $$(O)$$, hai đường cao $$BD$$ và $$CE$$. Gọi $$I$$ là trung điểm của $$DE$$. Tia $$AI$$ cắt đường tròn $$(O)$$ tại $$M$$ khác $$A$$. Gọi $$N$$ là điểm đối xứng của $$M$$ qua $$BC$$. Chứng minh rằng $$\widehat{BNC} = \widehat{DNE}$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/154/figures/p14-fig1.svg" alt="Tam giác nhọn ABC nội tiếp đường tròn (O), hai đường cao BD, CE, trung điểm I của DE, tia AI cắt (O) tại M và N đối xứng M qua BC"><figcaption>Hình minh họa Bài 6(152): tam giác nhọn \(ABC\) nội tiếp đường tròn \((O)\) với hai đường cao \(BD, CE\), trung điểm \(I\) của \(DE\), điểm \(M\) trên \((O)\) và \(N\) đối xứng với \(M\) qua \(BC\).</figcaption></figure>

- Nếu $$AB = AC$$ (Bạn đọc tự chứng minh).
- Nếu $$AB \ne AC$$. Không mất tính tổng quát giả sử $$AB < AC$$. Lúc đó $$E \in AB$$ và $$D \in AC$$.

Gọi $$H$$ là giao điểm của $$BD$$ và $$CE$$.

Vì $$BD \perp AC;\; CE \perp AB$$ nên $$\widehat{ABD} = 90^\circ - \widehat{BAC} = \widehat{ACE}$$.

Do đó $$\triangle ABD \sim \triangle ACE$$, suy ra

$$
\dfrac{BD}{CE} = \dfrac{AD}{AE}. \quad (1)
$$

Vì $$\widehat{BDC} = \widehat{BEC} = 90^\circ$$ nên tứ giác $$BCDE$$ nội tiếp.

Do đó $$\widehat{ADI} = \widehat{ADE} = \widehat{ABC} = \widehat{AMC}$$; $$\widehat{AEI} = \widehat{AED} = \widehat{ACB} = \widehat{AMB}$$.

Suy ra $$\triangle ADI \sim \triangle AMC$$; $$\triangle AEI \sim \triangle AMB$$.

Từ đó, chú ý rằng $$MB = NB$$; $$MC = NC$$, suy ra

$$
\dfrac{AD}{AE} = \dfrac{AD}{ID} \cdot \dfrac{IE}{AE} = \dfrac{AM}{CM} \cdot \dfrac{BM}{AM} = \dfrac{BM}{CM} = \dfrac{BN}{CN}. \quad (2)
$$

Từ $$(1)$$ và $$(2)$$ suy ra

$$
\dfrac{BD}{CE} = \dfrac{BN}{CN}. \quad (3)
$$

Ta có $$\widehat{BNC} = \widehat{BMC} = 180^\circ - \widehat{BAC} = \widehat{DHE} = \widehat{BHC}$$.

Do đó tứ giác $$BCNH$$ nội tiếp.

Suy ra $$\widehat{DBN} = \widehat{HBN} = \widehat{HCN} = \widehat{ECN}$$. $$(4)$$

Từ $$(3)$$ và $$(4)$$ suy ra $$\triangle NBD \sim \triangle NCE$$.

Do đó $$\widehat{BNC} = \widehat{ENC} - \widehat{ENB} = \widehat{DNB} - \widehat{ENB} = \widehat{DNE}$$.

**Nhận xét.** Có nhiều bạn tham gia giải bài, xin nêu tên một số bạn có lời giải tốt: *Nguyễn Hải Dương*, *Trần Quốc Lập*, *Nguyễn Phương Thảo*, *Trần Thị Thu Huyền*, 9A3, THCS Lâm Thao; *Hà Vi Phương*, 9A2, THCS Supe, Lâm Thao, **Phú Thọ**; *Lê Ngọc Hoa*, 8E1; *Bùi Anh Vũ*, 9B, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Thị Như Quỳnh A*, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Phạm Hồ Thảo Nguyên*, 9D8, THCS Nguyễn Nghiêm, TP. Quảng Ngãi, **Quảng Ngãi**; *Nguyễn Văn Thanh Sơn*, 8/1, THCS Nguyễn Khuyến, **Đà Nẵng**.

*NGUYỄN MINH HÀ*

## Được thưởng kì này — Thi giải toán qua thư

*(Đăng tại trang 15 · Tài trợ bởi Văn phòng phẩm Hồng Hà)*

*Trần Như Quỳnh*, *Phạm Hiếu Ngân*, 7A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Lê Minh Việt Anh*, 7A, THCS Vĩnh Yên, TP. Vĩnh Yên; *Lê Ngọc Hoa*, 8E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Thị Như Quỳnh A*, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Đặng Thị Thanh Phúc*, 7G, THCS Lương Thế Vinh, TP. Tuy Hòa, **Phú Yên**; *Phan Trung Kiên*, 6A3, THCS Lê Quang Cường, TP. Vũng Tàu, **Bà Rịa – Vũng Tàu**; *Nguyễn Văn Cường*, 8A, THCS Hợp Tiến, Nam Sách, **Hải Dương**; *Phạm Hồ Thảo Nguyên*, 9D8, THCS Nguyễn Nghiêm, TP. Quảng Ngãi, **Quảng Ngãi**; *Nguyễn Văn Thanh Sơn*, 8/1, THCS Nguyễn Khuyến, **Đà Nẵng**; *Nguyễn Minh Nghĩa*, 9B, THCS Nguyễn Thượng Hiền, Ứng Hòa, **Hà Nội**; *Trần Thị Thu Huyền*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Hoàng Như Nghĩa*, 8A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**.

> **Thông báo từ HOCMAI:** Từ số tháng 9 năm 2015, Công ty Cổ phần Dịch vụ Giáo dục Việt Nam sẽ tặng các khóa học trực tuyến trên website: *hocmai.vn* cho các bạn học sinh được thưởng trong các chuyên mục và các bạn học sinh được khen trong chuyên mục Kết quả thi giải toán qua thư. Các bạn học sinh sau khi nhận được mã cung cấp thì đăng kí tại địa chỉ: *thcs.hocmai.vn/toantuoitho* (Xin liên hệ SĐT 0966464644 để được giải đáp).
