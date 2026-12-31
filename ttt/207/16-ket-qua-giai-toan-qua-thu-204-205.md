---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 204+205)"
issue: "207"
order: 160
pages: "16"
section: "Giải toán qua thư"
author: "Cao Văn Dũng"
---

## Bài 1(204+205)

Chứng minh rằng số các chữ số viết trong hệ thập phân của hai số $$2015^{2017}$$ và $$2015^{2017} + 5^{2017}$$ là bằng nhau.

**Lời giải.** Giả sử số $$2015^{2017}$$ có $$m$$ chữ số thì

$$1000^{2017} < 2015^{2017} < 10^m. \quad (1)$$

Vì $$2015^{2017} + 5^{2017} > 2015^{2017}$$ nên ta giả sử $$2015^{2017} + 5^{2017}$$ có nhiều hơn $$m$$ chữ số, tức là có ít nhất $$m + 1$$ chữ số.

Khi đó ta có

$$2015^{2017} + 5^{2017} \ge 10^m. \quad (2)$$

Từ (1) và (2) ta có

$$2015^{2017} < 10^m \le 2015^{2017} + 5^{2017}$$

$$\Leftrightarrow 5^{2017} \cdot 403^{2017} < 10^m \le 5^{2017} \cdot (403^{2017} + 1)$$

$$\Leftrightarrow 403^{2017} < 2^m \cdot 5^{m-2017} \le 403^{2017} + 1.$$

Do $$1000^{2017} < 10^m$$ nên $$m > 3 \cdot 2017 = 6051$$.

Suy ra $$2^m \cdot 5^{m-2017}$$ là số tự nhiên.

Do đó $$2^m \cdot 5^{m-2017} = 403^{2017} + 1$$. (3)

Lại có

$$403^{2017} + 1 = (403^4)^{504} \cdot 403 + 1 = (\overline{\ldots 1})^{504} \cdot 403 + 1$$

có tận cùng là $$4$$ nên $$403^{2017} + 1$$ không chia hết cho $$5$$, mà $$2^m \cdot 5^{m-2017}$$ chia hết cho $$5$$.

Do đó (3) không xảy ra.

Vậy số các chữ số viết trong hệ thập phân của hai số $$2015^{2017}$$ và $$2015^{2017} + 5^{2017}$$ là bằng nhau.

**Nhận xét.** Các bạn sau có lời giải đúng và trình bày sạch đẹp: *Hàn Thái Dương, Nguyễn Gia Bảo, Nguyễn Quang Nhật*, 7C1, THCS Achimedes Academy, Q. Cầu Giấy, **Hà Nội**; *Nguyễn Duy Thành, Nguyễn Huy Hoàng Sơn*, 6A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Lê Khắc Hưng*, 7A, *Nguyễn Kim Mạnh*, 7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

*CAO VĂN DŨNG*

## Bài 2(204+205)

Một cửa hàng có $$n$$ túi kẹo, các túi có khối lượng bằng nhau. Chọn tất cả các cặp gồm 2 túi, tính tổng khối lượng của chúng ta được $$45\text{ kg}$$. Còn khi chọn tất cả các nhóm gồm 3 túi, tính tổng khối lượng của chúng ta được $$180\text{ kg}$$. Hỏi cửa hàng đó có tất cả bao nhiêu túi kẹo?

**Lời giải.** Giả sử mỗi túi kẹo nặng $$x\text{ (kg)}$$.

Ta có tất cả $$\frac{n(n - 1)}{2}$$ cách chọn ra các cặp gồm hai túi, nên từ giả thiết ta suy ra

$$\frac{n(n - 1)}{2} \cdot 2x = 45 \Leftrightarrow n(n - 1)x = 45. \quad (1)$$

Lại có $$\frac{n(n - 1)(n - 2)}{6}$$ cách chọn ra các nhóm gồm 3 túi nên từ giả thiết ta suy ra

$$\frac{n(n - 1)(n - 2)}{6} \cdot 3x = 180 \Leftrightarrow n(n - 1)(n - 2)x = 360. \quad (2)$$

Từ (1) và (2) ta có $$n - 2 = 8$$ hay $$n = 10$$.

Vậy cửa hàng có tất cả 10 túi kẹo.

**Nhận xét.** Các bạn sau có lời giải tốt: *Hoàng Nhật Nam*, 6A12, THCS Vinschool Times City, Q. Hai Bà Trưng; *Nguyễn Quang Nhật*, 7C1, THCS Achimedes Academy, Q. Cầu Giấy, **Hà Nội**; *Đỗ Thành Nam, Đào Quang Minh*, 6A, *Dương Trung Quốc*, 6D, THCS Lập Thạch, Lập Thạch; *Nguyễn Duy Thành, Hán Duy Anh*, 6A2, THCS Yên Lạc, Yên Lạc; *Bạch Thái Sơn*, 7A1, THCS Vĩnh Yên,

TP. Vĩnh Yên, **Vĩnh Phúc**; *Đỗ Tiến Ngọc*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Phan Minh Tâm*, 7C, THCS Bạch Liêu, Yên Thành; *Lê Văn Hải Phú*, 7D, THCS Lý Nhật Quang, Đô Lương; *Phan Hữu Cường*, 7B, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**.

*PHÙNG KIM DUNG*

## Bài 3(204+205)

Cho tam giác $$ABC$$ có $$\widehat{BAC} = 45^\circ$$. Chứng minh rằng

$$AB + AC < \frac{8}{3} BC.$$

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/207/figures/cont-19-fig1.svg" alt="Tam giác ABC có góc BAC = 45 độ, tia Ax chia thành 30 độ và 15 độ, BD và CE vuông góc với Ax" loading="lazy">
  <figcaption>Hình vẽ Bài 3(204+205): Tia \(Ax\) nằm trong góc \(BAC\) sao cho \(\widehat{BAx} = 30^\circ\), \(\widehat{CAx} = 15^\circ\).</figcaption>
</figure>

Trong góc $$BAC$$ kẻ tia $$Ax$$ sao cho $$\widehat{BAx} = 30^\circ$$, $$\widehat{CAx} = 15^\circ$$.

Gọi $$M$$ là giao điểm của $$Ax$$ với $$BC$$, $$F$$ là trung điểm của $$AC$$.

Kẻ $$BD$$ và $$CE$$ cùng vuông góc với $$Ax$$ ($$D$$, $$E$$ thuộc $$Ax$$).

Xét tam giác vuông $$AEC$$ có $$EF = AF = CF$$ nên $$\widehat{EFC} = 2\widehat{EAF} = 30^\circ$$. Từ đó nếu kẻ $$EG$$ vuông góc với $$AC$$ ($$G$$ thuộc $$AC$$) thì

$$EG = \frac{1}{2} EF = \frac{1}{4} AC.$$

Do đó $$AC = 4EG < 4EC < 4MC$$

$$\Rightarrow \frac{AC}{2} < 2MC. \quad (1)$$

Mặt khác trong tam giác vuông $$ABD$$ có $$\widehat{BAD} = 30^\circ$$ nên $$AB = 2BD < 2BM$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra

$$AB + \frac{1}{2} AC < 2(BM + MC) = 2BC. \quad (3)$$

Nếu kẻ tia $$Ay$$ trong góc $$BAC$$ sao cho $$\widehat{BAy} = 15^\circ$$, $$\widehat{CAy} = 30^\circ$$ rồi làm tương tự ta cũng chứng minh được

$$AC + \frac{1}{2} AB < 2BC. \quad (4)$$

Từ $$(3)$$ và $$(4)$$ suy ra

$$\frac{3}{2}(AB + AC) < 4BC \Leftrightarrow AB + AC < \frac{8}{3} BC \quad \text{(đpcm)}.$$

**Nhận xét.** Các bạn sau có lời giải đúng: *Nguyễn Gia Bảo*, 7B, THCS Đặng Thai Mai, TP. Vinh; *Nguyễn Đức Học*, 7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Nguyễn Hoàng Hải*, 7C, THCS số 1 Bảo Hà, Bảo Yên, **Lào Cai**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**.

*HỒ QUANG VINH*

## Bài 4(204+205)

Cho tam giác $$ABC$$ có $$\widehat{BAC} = 10^\circ$$, $$AB = 3\text{ cm}$$ và $$AC = 4\text{ cm}$$. Trên cạnh $$BC$$ kéo dài, lấy điểm $$G$$ sao cho $$\widehat{CAG} = 10^\circ$$. Trên cạnh $$CB$$ kéo dài, lấy điểm $$D$$ sao cho $$\widehat{BAD} = 20^\circ$$. Trên hai tia $$AG$$ và $$AD$$, lấy các điểm $$E$$, $$F$$. Tìm giá trị nhỏ nhất của tổng $$BE + EF + FC$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/207/figures/cont-19-fig2.svg" alt="Điểm M đối xứng B qua AG, điểm N đối xứng C qua AD" loading="lazy">
  <figcaption>Hình vẽ Bài 4(204+205): \(M\) đối xứng với \(B\) qua \(AG\), \(N\) đối xứng với \(C\) qua \(AD\).</figcaption>
</figure>

Gọi $$M$$ là điểm đối xứng với $$B$$ qua đường thẳng $$AG$$, $$N$$ là điểm đối xứng với $$C$$ qua đường thẳng $$AD$$.

Ta có $$\widehat{MAG} = \widehat{BAG} = 20^\circ$$, $$AM = AB = 3\text{ cm}$$, $$EB = EM$$, $$\widehat{NAD} = \widehat{CAD} = 40^\circ$$, $$AN = AC = 4\text{ cm}$$, $$FN = FC$$.

Tam giác $$MAN$$ có

$$\widehat{MAN} = \widehat{MAG} + \widehat{GAD} + \widehat{DAN} = 20^\circ + 40^\circ + 30^\circ = 90^\circ.$$

Do đó tam giác $$MAN$$ vuông tại $$A$$.

Theo định lí Pythagoras ta có

$$MN = \sqrt{AM^2 + AN^2} = \sqrt{3^2 + 4^2} = 5\text{ cm}.$$

Suy ra

$$BE + EF + FC = ME + EF + FN \ge ME + EN \ge MN = 5\text{ cm}.$$

Đẳng thức xảy ra khi $$E$$, $$F$$ lần lượt là giao điểm của đường thẳng $$MN$$ với các đường thẳng $$AG$$ và $$AD$$.

Vậy giá trị nhỏ nhất của tổng $$BE + EF + FC$$ là $$5\text{ cm}$$.

**Nhận xét.** Bài toán này không khó nhưng có ít bạn tham gia giải bài. Các bạn sau có lời giải đúng: *Nguyễn Hoàng Hải*, 7C, THCS số 1 Bảo Hà, Bảo Yên, **Lào Cai**; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**.

*VÕ QUỐC BÁ CẨN*

## Bài 5(204+205)

Giải phương trình

$$(x^4 - 2)\sqrt{x^2 - 1} = x^4 - x^2.$$

**Lời giải.** ĐKXĐ $$\lvert x \rvert \ge 1$$.

Phương trình đã cho tương đương với

$$(x^4 - 2)\sqrt{x^2 - 1} - (x^4 - x^2) = 0$$

$$\Leftrightarrow (x^4\sqrt{x^2 - 1} - x^4) + (x^2 - 1 - 2\sqrt{x^2 - 1} + 1) = 0$$

$$\Leftrightarrow x^4(\sqrt{x^2 - 1} - 1) + (\sqrt{x^2 - 1} - 1)^2 = 0$$

$$\Leftrightarrow (\sqrt{x^2 - 1} - 1)(x^4 + \sqrt{x^2 - 1} - 1) = 0$$

$$\Leftrightarrow \left[ \begin{aligned} \sqrt{x^2 - 1} - 1 &= 0 \\ x^4 + \sqrt{x^2 - 1} - 1 &= 0. \end{aligned} \right.$$

- **TH1.** $$\sqrt{x^2 - 1} - 1 = 0 \Leftrightarrow x = \pm\sqrt{2}$$.
- **TH2.** $$x^4 + \sqrt{x^2 - 1} - 1 = 0$$.

Vì $$x^2 \ge 1$$ nên $$x^4 + \sqrt{x^2 - 1} - 1 \ge 1 + 0 - 1 = 0$$.

Đẳng thức xảy ra khi và chỉ khi

$$x^2 = 1 \Leftrightarrow x = \pm 1.$$

Vậy phương trình đã cho có bốn nghiệm $$x \in \{-1; 1; -\sqrt{2}; \sqrt{2}\}$$.

**Nhận xét.** Các bạn sau có lời giải đúng: *Trần Tuấn Minh*, 9D, THCS Thọ Sơn; *Phùng Đăng Dương*, *Lương Minh Hiếu*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Dương Hảo Hảo*, 9C, THCS Lập Thạch, Lập Thạch; *Tạ Kim Nam Tuấn*, 8A2, THCS Yên Lạc, Yên Lạc; *Chu Hải Tuyến*, 8E, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Lê Phú Quang*, 7D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Võ Trần Ngọc Hữu*, 9/1, THCS Lý Tự Trọng, Tiên Phước, **Quảng Nam**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Nguyễn Tuấn Dương*, 9D5, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**; *Phan Thùy Trâm*, 7C, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Huỳnh Nguyễn Ngọc Khánh*, 8A3, THCS Thốt Nốt, Thốt Nốt, **Cần Thơ**; *Đỗ Hoàng Nhật Nam*, *Trần Hằng Linh*, *Nguyễn Bích Đạt*, *Nguyễn Lương Uy*, 9C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**.

*NGUYỄN MINH ĐỨC*

## Bài 6(204+205)

Cho các số thực $$a$$, $$b$$, $$c$$ thỏa mãn $$1 \le a \le 2$$, $$1 \le b \le 2$$, $$1 \le c \le 2$$, và $$ab + bc + ca = 3abc$$. Chứng minh rằng

$$\frac{1}{(a^2 + 2)^2} + \frac{1}{(b^2 + 2)^2} + \frac{1}{(c^2 + 2)^2} \ge \frac{1}{3}.$$

**Lời giải.** Do $$a$$, $$b$$, $$c$$ khác $$0$$ nên từ giả thiết $$ab + bc + ca = 3abc$$ suy ra

$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} = 3. \quad (1)$$

Không mất tính tổng quát, giả sử $$a \ge b \ge c$$.

Ta có $$3 = \frac{1}{a} + \frac{1}{b} + \frac{1}{c} \le \frac{3}{c} \Rightarrow c \le 1$$.

Do $$1 \le c \le 2$$ nên $$c = 1$$.

Thay vào $$(1)$$ ta được $$2 = \frac{1}{a} + \frac{1}{b} \le \frac{2}{b} \Rightarrow b \le 1$$.

Do $$1 \le b \le 2$$ nên $$b = 1$$.

Do đó $$\frac{1}{a} = 1 \Rightarrow a = 1$$.

Từ đó suy ra

$$\frac{1}{(a^2 + 2)^2} + \frac{1}{(b^2 + 2)^2} + \frac{1}{(c^2 + 2)^2} = \frac{1}{3}.$$

**Nhận xét.** Bất đẳng thức đã cho thực chất chỉ là một đẳng thức. Qua đây chúng ta thấy trước khi giải mỗi bài toán, các em còn phải quan sát yêu cầu cần chứng minh và kết nối giả thiết một cách linh hoạt nhất. Các bạn sau có lời giải đúng và tương đối gọn: *Trần Quý Dương*, 9A, THCS Thạch Thất, Thạch Thất, **Hà Nội**; *Tạ Kim Nam Tuấn*, 8A2, THCS Yên Lạc, Yên Lạc; *Chu Hải Tuyến*, 8E, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Tiến Đạt*, 9B, THCS Nguyễn Quang Bích, Tam Nông; *Lương Minh Hiếu*, *Phùng Đăng Dương*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Huỳnh Nguyên Phát*, 8A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**; *Trần Hằng Linh*, *Nguyễn Lương Uy*, 9C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**.

*TRẦN HỮU NAM*

## Bài 7(204+205)

Giải hệ phương trình

$$\begin{cases} \sqrt{x^2 - xy + y^2} = \sqrt[4]{\dfrac{x^4 + y^4}{2}} \\ 3y = 3x^3 - 3y^2 - 1. \end{cases}$$

**Lời giải.** Phương trình thứ nhất của hệ tương đương với

$$(x^2 - xy + y^2)^2 = \frac{x^4 + y^4}{2}$$

$$\Leftrightarrow x^4 + x^2 y^2 + y^4 - 2x^3 y - 2xy^3 + 2x^2 y^2 = \frac{x^4 + y^4}{2}$$

$$\Leftrightarrow x^4 - 4x^3 y + 6x^2 y^2 - 4xy^3 + y^4 = 0$$

$$\Leftrightarrow (x - y)^4 = 0 \Leftrightarrow x = y.$$

Thay $$x = y$$ vào phương trình thứ hai của hệ ta có

$$3x^3 - 3x^2 - 3x - 1 = 0$$

$$\Leftrightarrow (x + 1)^3 = 4x^3 \Leftrightarrow x + 1 = \sqrt[3]{4}\,x$$

$$\Leftrightarrow x(\sqrt[3]{4} - 1) = 1 \Leftrightarrow x = \frac{1}{\sqrt[3]{4} - 1}.$$

Vậy hệ phương trình có nghiệm

$$(x; y) = \left(\frac{1}{\sqrt[3]{4} - 1};\; \frac{1}{\sqrt[3]{4} - 1}\right).$$

**Nhận xét.** Các bạn sau có lời giải tốt: *Lương Minh Hiếu*, *Phùng Đăng Dương*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Nguyễn Tuấn Dương*, 9D5, THCS Chu Văn An, Q. Ngô Quyền, **Hải Phòng**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Huỳnh Nguyên Phát*, 8A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**; *Chu Hải Tuyến*, 8E, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Bích Đạt*, 9C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**.

*NGUYỄN NGỌC HÂN*

## Bài 8(204+205)

Cho đường tròn $$(O)$$ và dây $$BC$$ cố định. Điểm $$A$$ di động trên cung lớn $$BC$$. Kẻ đường cao $$AH$$ và đường phân giác $$AD$$ của tam giác $$ABC$$. Gọi $$M$$ là giao điểm của $$AO$$ và $$BC$$. Chứng minh rằng

$$\frac{1}{CM} + \frac{1}{CH} \ge \frac{2}{CD}.$$

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/207/figures/cont-19-fig3.svg" alt="Đường tròn (O) với dây BC, đường cao AH cắt (O) tại F, đường phân giác AD, AO cắt BC tại M và (O) tại E" loading="lazy">
  <figcaption>Hình vẽ Bài 8(204+205): Các tia \(AM\), \(AH\) lần lượt cắt \((O)\) tại \(E\) và \(F\).</figcaption>
</figure>

Gọi $$E$$, $$F$$ lần lượt là giao điểm của các tia $$AM$$, $$AH$$ với đường tròn $$(O)$$.

Ta có $$\triangle AMB \backsim \triangle CME$$ (g.g).

Suy ra

$$\frac{MB}{ME} = \frac{AB}{CE} \Rightarrow \frac{MB}{MC} = \frac{AB}{CE} \cdot \frac{ME}{MC}.$$

Mặt khác $$\triangle BME \backsim \triangle AMC$$ (g.g).

Suy ra

$$\frac{ME}{MC} = \frac{BE}{AC} \Rightarrow \frac{MB}{MC} = \frac{AB}{AC} \cdot \frac{EB}{EC}. \quad (1)$$

Chứng minh tương tự ta cũng có

$$\frac{HB}{HC} = \frac{AB}{AC} \cdot \frac{FB}{FC}. \quad (2)$$

Cộng theo vế $$(1)$$, $$(2)$$ và áp dụng bất đẳng thức AM–GM ta được

$$\frac{MB}{MC} + \frac{HB}{HC} = \frac{AB}{AC} \cdot \left(\frac{EB}{EC} + \frac{FB}{FC}\right) \ge 2\frac{AB}{AC}\sqrt{\frac{EB}{EC} \cdot \frac{FB}{FC}}.$$

Lại do $$EF \parallel BC$$ (vì cùng vuông góc với $$AH$$) nên tứ giác $$BFEC$$ là hình thang cân dẫn đến $$EB = FC$$, $$FB = EC$$.

Suy ra

$$\frac{MB}{MC} + \frac{HB}{HC} \ge 2\frac{AB}{AC} = 2\frac{DB}{DC}$$

$$\Rightarrow \frac{BC - MC}{MC} + \frac{BC - HC}{HC} \ge \frac{2(BC - DB)}{DC}$$

$$\Rightarrow \frac{1}{CM} + \frac{1}{CH} \ge \frac{2}{CD}.$$

Đẳng thức xảy ra khi và chỉ khi

$$\frac{EB}{EC} = \frac{FB}{FC} \Leftrightarrow EB^2 = EC^2 \Leftrightarrow EB = EC$$

hay tam giác $$ABC$$ cân tại $$A$$.

**Nhận xét.** Các bạn sau có lời giải đúng: *Trần Quý Dương*, 9A, THCS Thạch Thất, Thạch Thất, **Hà Nội**; *Lương Minh Hiếu*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Chu Hải Tuyến*, 8E, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**.

*TRẦN QUANG HÙNG*

## Được thưởng kì này — Thi giải toán qua thư

*Huỳnh Nguyên Phát*, 8A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**; *Trần Hằng Linh*, *Nguyễn Lương Uy*, *Nguyễn Bích Đạt*, 9C1, *Nguyễn Quang Nhật*, 7C1, THCS Archimedes Academy, Q. Cầu Giấy; *Trần Quý Dương*, 9A, THCS Thạch Thất, Thạch Thất, **Hà Nội**; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Nguyễn Tuấn Dương*, 9D5, THCS Chu Văn An, Q. Ngô Quyền, **Hải Phòng**; *Nguyễn Hoàng Hải*, 7C, THCS Số 1 Bảo Hà, Bảo Yên, **Lào Cai**; *Lương Minh Hiếu*, *Phùng Đăng Dương*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Chu Hải Tuyến*, 8E, THCS Vĩnh Tường, Vĩnh Tường; *Tạ Kim Nam Tuấn*, 8A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**.
