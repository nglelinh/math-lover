---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 149+150)"
slug: "12-ket-qua-giai-toan-qua-thu"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung, Hồ Quang Vinh, Nguyễn Ngọc Hân, Cao Văn Dũng, Nguyễn Minh Hà, Trịnh Hoài Dương"
issue: 152
month: 10
year: 2015
magazine_pages: "12–15"
lang: vi
permalink: /ttt/152/12-ket-qua-giai-toan-qua-thu/
---

## Bài 1 (149+150)

**Đề bài.** Tìm các số tự nhiên có $$5$$ chữ số sao cho số đó bằng lập phương của tổng các chữ số của nó.

**Lời giải.** Gọi số cần tìm là $$\overline{abcde}$$ ($$a, b, c, d, e$$ là các chữ số và $$a \ne 0$$).

Ta có

$$
\overline{abcde} = (a + b + c + d + e)^3. \tag{1}
$$

Đặt $$a + b + c + d + e = m$$ ($$m \in \mathbb{N}$$).

Vì $$10000 \le \overline{abcde} \le 99999$$ nên $$22 \le m \le 46$$. $$(2)$$

Ta lại có $$10000a + 1000b + 100c + 10d + e = m^3$$

$$
\Rightarrow 9999a + 999b + 99c + 9d = m^3 - m = (m - 1)m(m + 1). \tag{3}
$$

Vế trái của $$(3)$$ chia hết cho $$9$$ nên vế phải của $$(3)$$ cũng chia hết cho $$9$$.

Vì trong ba số tự nhiên liên tiếp có một và chỉ một số chia hết cho $$3$$, mà tích đó chia hết cho $$9$$ nên trong ba số này có một và chỉ một số chia hết cho $$9$$.

Do đó $$m$$ là số chia hết cho $$9$$, hoặc $$m$$ chia cho $$9$$ dư $$1$$ hoặc dư $$8$$.

Kết hợp với $$(2)$$ thì $$m$$ nhận các giá trị là $$26;\; 27;\; 28;\; 35;\; 36;\; 37;\; 44;\; 45;\; 46$$.

Suy ra $$\overline{abcde} = m^3$$ tương ứng là $$17576;\; 19683;\; 21952;\; 42875;\; 46656;\; 50653;\; 85184;\; 91125;\; 97336$$.

Chỉ có hai số $$17576$$ và $$19683$$ thỏa mãn.

Vậy các số cần tìm là $$17576$$ và $$19683$$.

**Nhận xét.** Đây là bài toán hay, kết hợp kiến thức đại số và số học để giải. Khá nhiều bạn tham gia giải bài. Một vài bạn lại suy luận sai: *Vì $$m(m^2 - 1) \vdots 9$$ nên $$m \vdots 9$$ hoặc $$m^2 - 1 \vdots 9$$ trong khi $$9$$ không phải là số nguyên tố.*

Các bạn sau có lời giải đúng: *Nguyễn Thị Ngọc Mai*, 7A4, THCS Yên Lạc, Yên Lạc; *Phùng Thị Hồng Nhung*, 7A, THCS Vĩnh Yên, TP. Vĩnh Yên; *Trần Minh Huy*, 7A, THCS Lý Tự Trọng, Bình Xuyên, **Vĩnh Phúc**; *Phan Trung Kiên*, 6A3, THCS Lê Quang Cường, TP. Bà Rịa, **Bà Rịa – Vũng Tàu**; *Nguyễn Quốc Thứ*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Ngô Đặng Công Vinh*, 7B9, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**.

*PHÙNG KIM DUNG*

## Bài 2 (149+150)

**Đề bài.** Cho tam giác $$ABC$$ vuông tại $$A$$ có $$AB < AC$$. Vẽ các đường phân giác $$BD, CE$$. Chứng minh rằng $$BE < ED < DC$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/152/figures/p12-fig1.svg" alt="Hình minh họa Bài 2(149+150): Tam giác vuông ABC với phân giác BD, CE cắt nhau tại O"><figcaption>Hình minh họa Bài 2(149+150): Tam giác \(ABC\) vuông tại \(A\), phân giác \(BD, CE\) cắt nhau tại \(O\).</figcaption></figure>

Gọi $$O$$ là giao điểm của $$BD$$ và $$CE$$. Từ giả thiết ta có $$\widehat{BOC} = 135^\circ$$, suy ra $$\widehat{BOE} = \widehat{COD} = 45^\circ$$. Trên cạnh $$BC$$ lấy các điểm $$M, N$$ sao cho

$$
\widehat{BOM} = \widehat{MON} = \widehat{NOC} = 45^\circ.
$$

Khi đó $$\triangle BOE = \triangle BOM$$ (g.c.g), suy ra $$OE = OM$$. $$(1)$$

Ta có $$\triangle COD = \triangle CON$$ (g.c.g), suy ra $$OD = ON$$. $$(2)$$

Mặt khác

$$
\widehat{OMN} = \widehat{BOM} + \widehat{OBM} = 45^\circ + \widehat{OBM};
$$

$$
\widehat{ONM} = \widehat{CON} + \widehat{OCN} = 45^\circ + \widehat{OCN}.
$$

Từ $$\widehat{ABC} > \widehat{ACB} \Rightarrow \widehat{OBM} > \widehat{OCN}$$, dẫn đến

$$
\widehat{OMN} > \widehat{ONM} \Rightarrow ON > OM. \tag{3}
$$

Từ $$(1)$$, $$(2)$$ và $$(3)$$ suy ra $$OD > OE \Rightarrow \widehat{OED} > \widehat{ODE}$$, mà $$\widehat{OED} + \widehat{ODE} = 45^\circ$$ nên

$$
\widehat{OED} > 22^\circ 30' > \widehat{ODE}. \tag{4}
$$

Lại có $$\widehat{EBD} > \widehat{DCE}$$, mà $$\widehat{EBD} + \widehat{DCE} = 45^\circ$$, nên

$$
\widehat{EBD} > 22^\circ 30' > \widehat{DCE}. \tag{5}
$$

Từ $$(4)$$ và $$(5)$$ suy ra $$\widehat{EBD} > \widehat{ODE} = \widehat{BDE} \Rightarrow BE < ED$$.

$$\widehat{DCE} < \widehat{OED} = \widehat{CED} \Rightarrow ED < DC$$.

Vậy $$BE < ED < DC$$.

**Nhận xét.** Một số bạn đã sử dụng kiến thức vượt quá chương trình lớp 7. Các bạn sau có lời giải đúng: *Nguyễn Thành Nam*, 6A2, *Nguyễn Huy Lợi*, *Lê Hồng Anh*, 7A3, *Tạ Phương Chi*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Tạ Kim Thanh Hiền*, 7A4, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**.

*HỒ QUANG VINH*

## Bài 3 (149+150)

**Đề bài.** Giả sử $$K$$ là tích của tám số tự nhiên liên tiếp, còn $$Q$$ là bình phương đúng nhỏ nhất thỏa mãn $$Q > K$$. Chứng minh rằng $$Q - K$$ là một bình phương đúng.

**Lời giải.** *(Theo bạn Nguyễn Thùy Dương, 8A3, THCS Lâm Thao, Lâm Thao, Phú Thọ).*

Đặt $$K = a(a + 1)(a + 2)(a + 3)(a + 4)(a + 5)(a + 6)(a + 7)$$, ($$a \in \mathbb{N}$$).

$$
K = (a^2 + 7a)(a^2 + 7a + 6)(a^2 + 7a + 10)(a^2 + 7a + 12).
$$

- **TH1.** $$a = 0$$ thì $$K = 0$$, khi đó $$Q = 1$$. Do đó $$Q - K = 1^2$$.
- **TH2.** $$a = 1$$ thì $$K = 8! = 40320 \Rightarrow 200 < \sqrt{K} < 201 \Rightarrow Q = 201^2$$. Suy ra $$Q - K = 9^2$$.
- **TH3.** $$a \ge 2$$. Đặt $$a^2 + 7a = x$$ thì $$x \ge 18$$.

Ta có

$$
K = x(x + 6)(x + 10)(x + 12) = (x^2 + 6x)(x^2 + 22x + 120) = x^4 + 28x^3 + 252x^2 + 720x.
$$

Xét $$(x^2 + 14x + 26)^2 = x^4 + 28x^3 + 248x^2 + 728x + 676$$. Suy ra

$$
K - (x^2 + 14x + 26)^2 = (2x - 2)^2 - 680 \ge (2 \cdot 18 - 2)^2 - 680 > 0.
$$

Xét $$(x^2 + 14x + 28)^2 = x^4 + 28x^3 + 252x^2 + 784x + 784$$. Suy ra

$$
(x^2 + 14x + 28)^2 - K = 784 + 64x > 0.
$$

Do đó $$(x^2 + 14x + 26)^2 < K < (x^2 + 14x + 28)^2$$.

Suy ra $$Q \in \{(x^2 + 14x + 27)^2;\; (x^2 + 14x + 28)^2\}$$.

- Nếu $$Q = (x^2 + 14x + 27)^2$$ thì

  $$
  Q - K = 36x + 729 - 2x^2 > 0 \Rightarrow (x - 9)^2 < 446 \Rightarrow 18 \le x \le 30.
  $$

  Do đó $$a \in \{2;\, 3\}$$.
  - Với $$a = 2$$ thì $$x = 18$$, $$Q - K = 27^2$$.
  - Với $$a = 3$$ thì $$x = 30$$, $$Q - K = 9^2$$.
- Nếu $$Q = (x^2 + 14x + 28)^2$$ thì

  $$
  Q - K = 64x + 784 = 64(a^2 + 7a) + 784 = (8a + 28)^2.
  $$

Vậy $$Q - K$$ luôn là một bình phương đúng.

**Nhận xét.** Đây là bài toán hay và khó, các bạn sau có lời giải đúng: *Nguyễn Thùy Dương*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Đặng Quang Anh*, 9A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**; *Phạm Hồ Thảo Nguyên*, 9D8, THCS Nguyễn Nghiêm, TP. Quảng Ngãi, **Quảng Ngãi**.

*NGUYỄN NGỌC HÂN*

## Bài 4 (149+150)

**Đề bài.** Cho $$a, b$$ và $$c$$ là các số thực dương thỏa mãn $$a + b + c = 3$$. Tìm giá trị lớn nhất của biểu thức

$$
P = \sqrt{\frac{a^2}{a^2 + b + c^2}} + \sqrt{\frac{b^2}{b^2 + c + a^2}} + \sqrt{\frac{c^2}{c^2 + a + b^2}}.
$$

**Lời giải.** Áp dụng bất đẳng thức Bunhiacôpski ta có

$$
9 = (a + b + c)^2 = (a \cdot 1 + \sqrt{b} \cdot \sqrt{b} + c \cdot 1)^2 \le (a^2 + b + c^2)(1 + b + 1).
$$

Do đó áp dụng bất đẳng thức AM-GM ta có

$$
\frac{a^2}{a^2 + b + c^2} \le \frac{a^2(b + 2)}{9} \Rightarrow \sqrt{\frac{a^2}{a^2 + b + c^2}} \le \frac{a\sqrt{b + 2}}{3} = a\frac{\sqrt{3(b + 2)}}{3\sqrt{3}} \le \frac{a(3 + b + 2)}{6\sqrt{3}} = \frac{5a + ab}{6\sqrt{3}}.
$$

Tương tự

$$
\sqrt{\frac{b^2}{b^2 + c + a^2}} \le \frac{5b + bc}{6\sqrt{3}};\qquad \sqrt{\frac{c^2}{c^2 + a + b^2}} \le \frac{5c + ca}{6\sqrt{3}}.
$$

Suy ra

$$
\sqrt{\frac{a^2}{a^2 + b + c^2}} + \sqrt{\frac{b^2}{b^2 + c + a^2}} + \sqrt{\frac{c^2}{c^2 + a + b^2}} \le \frac{5(a + b + c) + (ab + bc + ca)}{6\sqrt{3}} \le \frac{15 + \dfrac{(a + b + c)^2}{3}}{6\sqrt{3}} = \sqrt{3}.
$$

Đẳng thức xảy ra khi $$a = b = c = 1$$.

**Nhận xét.** Có nhiều bạn tham gia giải bài. Hầu hết các bài giải đều đúng, một số bài biến đổi dài mới đi đến điều phải chứng minh. Các bạn sau đây có lời giải đúng và ngắn gọn: *Cao Việt Hải Nam*, 8E, *Trần Thị Diễm Quỳnh*, 9G, THCS Đặng Thai Mai, TP. Vinh, *Nguyễn Thị Như Quỳnh A*, 9A, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Hữu Tình*, *Lương Thị Xuân*, *Đặng Thị Lan*, *Nguyễn Thị Nga*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Hoàng Thế Sơn*, 9A1, THCS Hồng Bàng, Hồng Bàng, **Hải Phòng**; *Trần Mạnh Cường*, *Nguyễn Hoàng Phi*, *Nguyễn Thảo Chi*, 9A3, *Trần Thu Hằng*, 8A3, THCS Lâm Thao, Lâm Thao; *Nguyễn Sơn Lâm*, 9A4, THCS Giấy Phong Châu, Phù Ninh; *Hoàng Lê Công Khôi*, 9B, THCS Thanh Hà, Thanh Ba, **Phú Thọ**; *Đặng Quang Anh*, 9A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**.

*CAO VĂN DŨNG*

## Bài 5 (149+150)

**Đề bài.** Cho tam giác $$ABC$$, đường cao $$AH$$, $$I$$ là giao điểm của ba đường phân giác. Gọi $$E, F$$ tương ứng là hình chiếu của $$I$$ lên $$AC, AB$$; $$K, L$$ tương ứng là hình chiếu của $$E, F$$ lên $$BC$$. Chứng minh rằng nếu $$AH^2 = 2EK \cdot FL$$ thì $$ABC$$ là tam giác vuông.

**Lời giải.** *(Theo bạn Nguyễn Văn Thanh Sơn, 8/1, THCS Nguyễn Khuyến, Cẩm Lệ, Đà Nẵng).*

<figure class="ttt-figure"><img src="/public/ttt/152/figures/p14-fig1.svg" alt="Hình minh họa Bài 5(149+150): Tam giác ABC, đường cao AH, tâm nội tiếp I và các hình chiếu E, F, G, K, L"><figcaption>Hình minh họa Bài 5(149+150): Tam giác \(ABC\), đường cao \(AH\), tâm nội tiếp \(I\) và các hình chiếu \(E, F, G, K, L\).</figcaption></figure>

Gọi $$G$$ là hình chiếu của $$I$$ trên $$BC$$.

Dễ thấy $$AE = AF$$, $$BF = BG$$, $$CG = CE$$.

Đặt $$AE = AF = x$$, $$BF = BG = y$$, $$CG = CE = z$$.

Ta có $$AH^2 = 2EK \cdot FL$$ và $$EK \parallel AH \parallel FL$$ nên

$$
1 = 2\frac{EK}{AH} \cdot \frac{FL}{AH} = 2\frac{EC}{AC} \cdot \frac{FB}{AB} = 2\frac{z}{x + z} \cdot \frac{y}{x + y}.
$$

Do đó

$$
\begin{aligned}
0 &= (x + y)(x + z) - 2yz = x^2 + xy + xz - yz \\
&= \frac{1}{2}(x^2 + y^2 + 2xy + x^2 + z^2 + 2xz - y^2 - z^2 - 2yz) \\
&= \frac{1}{2}\bigl((x + y)^2 + (x + z)^2 - (y + z)^2\bigr) \\
&= \frac{1}{2}(AB^2 + AC^2 - BC^2).
\end{aligned}
$$

Suy ra $$AB^2 + AC^2 = BC^2$$.

Vậy theo định lí Pythagoras đảo thì tam giác $$ABC$$ vuông tại $$A$$.

**Nhận xét.** Các bạn sau có lời giải đúng: *Trần Thị Thu Huyền*, *Trần Mạnh Cường*, *Trần Quốc Lập*, *Phan Phú Dũng*, *Nguyễn Quốc Trung*, *Nguyễn Hải Dương*, *Nguyễn Hoàng Phi*, *Nguyễn Thảo Chi*, 9A3, THCS Lâm Thao, Lâm Thao, *Phan Thị Thuỳ Linh*, 9A2, THCS Giấy Phong Châu, Phù Ninh, **Phú Thọ**; *Tạ Nam Khánh*, 8E1, THCS Vĩnh Tường, Vĩnh Tường, *Nguyễn Kim Ngân*, 9A1, THCS & THPT Hai Bà Trưng, TX. Phúc Yên, **Vĩnh Phúc**; *Phùng Quang Minh*, 9A1, THCS Hồng Bàng, Hồng Bàng, **Hải Phòng**; *Đặng Quang Anh*, 9A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**.

*NGUYỄN MINH HÀ*

## Bài 6 (149+150)

**Đề bài.** Cho tam giác $$ABC$$ đều. Các điểm $$D, E, I$$ lần lượt nằm trên các cạnh $$BC, CA, AB$$ thỏa mãn $$\angle BAD + \angle CBE + \angle ACI = 120^\circ$$. Chứng minh rằng các tam giác $$BAD, CBE, ACI$$ phủ kín tam giác $$ABC$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/152/figures/p14-fig2.svg" alt="Hình minh họa Bài 6(149+150): Tam giác đều ABC với các điểm D, E, I và giao điểm M của BE và AD"><figcaption>Hình minh họa Bài 6(149+150): Tam giác đều \(ABC\) với các điểm \(D, E, I\) và giao điểm \(M\) của \(BE\) và \(AD\).</figcaption></figure>

- **TH1.** Trong các điểm $$D, E, I$$ có ít nhất một điểm trùng với đỉnh của tam giác $$ABC$$. Khi đó các tam giác $$BAD, CBE$$ và $$ACI$$ phủ kín tam giác $$ABC$$.
- **TH2.** Trong các điểm $$D, E, I$$ không có điểm nào trùng với đỉnh của tam giác $$ABC$$.

Gọi $$M$$ là giao điểm của $$BE$$ và $$AD$$. Các tam giác $$BAD, CBE$$ và $$ACI$$ phủ kín tam giác $$ABC$$ khi và chỉ khi $$\widehat{ACM} \le \widehat{ACI}$$.

Ta có

$$
\widehat{ACM} \le \widehat{ACI} \Leftrightarrow \widehat{BAD} + \widehat{CBE} + \widehat{ACM} \le \widehat{BAD} + \widehat{CBE} + \widehat{ACI} = 120^\circ \Leftrightarrow \widehat{ABE} + \widehat{MCB} + \widehat{CAD} \ge 60^\circ.
$$

(vì $$\widehat{BAD} + \widehat{CBE} + \widehat{ACM} + \widehat{ABE} + \widehat{MCB} + \widehat{CAD} = 180^\circ$$).

Giả sử $$MC$$ là đoạn thẳng nhỏ nhất trong ba đoạn thẳng $$MA, MB, MC$$.

Xét tam giác $$MCB$$ có $$MB \ge MC \Rightarrow \widehat{MCB} \ge \widehat{MBC}$$

$$
\Rightarrow \widehat{MCB} + \widehat{ABE} \ge \widehat{MBC} + \widehat{ABE} = \widehat{ABC} = 60^\circ
$$

$$
\Rightarrow \widehat{ABE} + \widehat{MCB} + \widehat{CAD} > 60^\circ \Rightarrow \widehat{ACM} \le \widehat{ACI}.
$$

Tương tự nếu $$MA$$ (hoặc $$MB$$) nhỏ nhất trong ba đoạn thẳng $$MA, MB, MC$$ thì xét tam giác $$MAC$$ (hoặc tam giác $$MBA$$). Suy ra đpcm.

**Nhận xét.** Các bạn sau có lời giải đúng: *Nguyễn Văn Thanh Sơn*, 8/1, THCS Nguyễn Khuyến, Cẩm Lệ, **Đà Nẵng**; *Tạ Nam Khánh*, 8E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Đặng Quang Anh*, 9A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**.

*TRỊNH HOÀI DƯƠNG*

---

> **Thông báo HOCMAI:** Từ số tháng 9 năm 2015, Công ty Cổ phần Dịch vụ Giáo dục Việt Nam sẽ tặng các khóa học trực tuyến trên website `hocmai.vn` cho các bạn học sinh được thưởng trong các chuyên mục và các bạn học sinh được khen trong chuyên mục Kết quả thi giải toán qua thư. Các bạn học sinh sau khi nhận được mã cung cấp thì đăng kí tại địa chỉ: `thcs.hocmai.vn/toantuoitho` (Xin liên hệ SĐT 0966464644 để được giải đáp).

## Được thưởng kì này — Thi giải toán qua thư

*(Quà tặng Hồng Hà)*

*Nguyễn Văn Thanh Sơn*, 8/1, THCS Nguyễn Khuyến, Hải Châu, **Đà Nẵng**; *Đặng Quang Anh*, 9A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**; *Nguyễn Hoàng Phi*, *Nguyễn Thảo Chi*, 9A3, *Nguyễn Thùy Dương*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Phan Trung Kiên*, 6A3, THCS Lê Quang Cường, TP. Bà Rịa, **Bà Rịa – Vũng Tàu**; *Tạ Kim Thanh Hiền*, 7A4, THCS Yên Lạc, Yên Lạc; *Tạ Nam Khánh*, 8E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Phùng Quang Minh*, 9A1, THCS Hồng Bàng, Hồng Bàng, **Hải Phòng**; *Cao Việt Hải Nam*, 8E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Thị Nga*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**.
