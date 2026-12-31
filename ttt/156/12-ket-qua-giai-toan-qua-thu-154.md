---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 154)"
slug: "ket-qua-giai-toan-qua-thu-154"
issue: "156"
order: 120
pages: "12–14"
magazine_pages: "12–14"
month: 2
year: 2016
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung, Hồ Quang Vinh, Nguyễn Anh Dũng, Cao Văn Dũng, Trịnh Hoài Dương, Nguyễn Minh Hà"
lang: vi
permalink: /ttt/156/ket-qua-giai-toan-qua-thu-154/
---

## Bài 1(154)

Tìm số tự nhiên $$n$$ thỏa mãn $$n + S(n) + S(S(n)) = 96$$ (trong đó $$S(n)$$ là tổng các chữ số của $$n$$).

**Lời giải.**

- Trường hợp $$n = 0$$ không thỏa mãn.
- Với $$n \ge 1$$, ta có $$S(n) \ge 1 \Rightarrow n \le 95 \Rightarrow S(n) \le 17 \Rightarrow S(S(n)) \le 9$$.

Suy ra $$n = 96 - S(n) - S(S(n)) \ge 96 - 17 - 9 = 70$$, hay $$70 \le n \le 95$$. (1)

Mặt khác $$n \equiv S(n) \equiv S(S(n)) \pmod{9}$$ nên

$$96 = n + S(n) + S(S(n)) \equiv 3n \pmod{9} \Rightarrow n \equiv 2 \pmod{3}. \quad (2)$$

Từ (1) và (2) suy ra $$n \in \{71; 74; 77; 80; 83; 86; 89; 92; 95\}$$. Thử trực tiếp chỉ có $$77, 80, 83$$ thỏa mãn.

Vậy $$n \in \{77; 80; 83\}$$.

**Nhận xét.** Nhiều em có lời giải đúng; một số bài trình bày đẹp hơn: *Nguyễn Ngọc Mai, Nguyễn Tiến Đức, Trần Đức Tùng* (6B), *Phan Thị Thu Hoài, Nguyễn An Na, Lê Thị Hằng Nhi, Phạm Ánh Nguyệt, Bùi Thị Minh Thư, Phạm Phương Chi* (7A, THCS Hoàng Xuân Hãn, Đức Thọ); *Trần Phương Thảo, Nguyễn Thị Thùy Trang* (6A), *Lê Thị Phương Linh* (6B, THCS Xuân Diệu, Can Lộc, **Hà Tĩnh**); *Nguyễn Tuấn Kiệt* (7E, THCS Chu Văn An, Nga Sơn, **Thanh Hóa**); *Phạm Phương Anh* (7A4, THCS Yên Lạc, **Vĩnh Phúc**); *Phạm Thị Quỳnh Trang* (7C, THCS Bạch Liêu, Yên Thành, **Nghệ An**).

*PHÙNG KIM DUNG*

## Bài 2(154)

Cho tam giác $$ABC$$ với $$\widehat{A} < 90^\circ$$ và $$M$$ là trung điểm của $$BC$$. Dựng hai tam giác vuông cân tại $$A$$ là $$BAD$$ và $$CAE$$ sao cho $$D, C$$ cùng thuộc một nửa mặt phẳng bờ $$AB$$, còn $$B, E$$ cùng thuộc một nửa mặt phẳng bờ $$AC$$. Chứng minh $$AM \perp DE$$.

<figure class="ttt-figure">
  <img src="/public/ttt/156/figures/ket-qua-giai-toan-qua-thu-154-fig1.svg" alt="Tam giác ABC với trung điểm M của BC, điểm F đối xứng với A qua M và hai tam giác vuông cân BAD, CAE">
  <figcaption>Hình bài 2(154)</figcaption>
</figure>

**Lời giải.** Trên tia đối của tia $$MA$$ lấy điểm $$F$$ sao cho $$MF = MA$$.

Khi đó $$\triangle AMB = \triangle FMC$$ (c.g.c), suy ra $$CF = AB = AD$$ và $$\widehat{MAB} = \widehat{MFC}$$, nên $$CF \parallel AB$$.

Ta có $$\widehat{BAC} + \widehat{EAD} = \widehat{EAC} + \widehat{DAB} = 180^\circ$$, đồng thời $$\widehat{BAC} + \widehat{FCA} = 180^\circ$$ (do $$CF \parallel AB$$).

Suy ra $$\widehat{EAD} = \widehat{FCA}$$, dẫn đến $$\triangle DAE = \triangle FCA$$ (c.g.c).

Do đó $$\widehat{ADE} = \widehat{CFA} = \widehat{FAB}$$. Vì $$AB \perp AD$$ nên $$AF \perp DE$$, tức là $$AM \perp DE$$.

**Nhận xét.** Các bạn có lời giải tốt hơn cả: *Nguyễn Thùy Mai, Phùng Thị Thùy Dung* (7A1, THCS Vĩnh Tường, **Vĩnh Phúc**); *Phùng Thị Thúy* (7A, THCS Vĩnh Yên, **Vĩnh Phúc**); *Nguyễn Vũ Hà, Nguyễn Công Hiếu, Phạm Thùy Linh* (7A3, THCS Lâm Thao, **Phú Thọ**); *Nguyễn Trọng Thuần* (7C, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**); *Nguyễn Thu Hiền* (7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**); *Bùi Thị Minh Thư, Nguyễn Ngọc Ánh, Nguyễn An Na* (7A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**); *Trần Huy Lực* (7A, THCS Nhân Hậu, Lý Nhân, **Hà Nam**); *Phan Thị Như Quỳnh* (7/5, THCS Nguyễn Thị Minh Khai, Cam Ranh, **Khánh Hòa**).

*HỒ QUANG VINH*

## Bài 3(154)

Giải hệ phương trình

$$\begin{cases} xy = x + 2y + 3 \\ 4x^3 - y^3 = 24x^2 - 45x + 15y + 41. \end{cases}$$

**Lời giải.** Viết lại hệ dưới dạng

$$\begin{cases} y(x - 2) = (x - 2) + 5 \\ 4(x - 2)^3 - 3(x - 2) - y^3 - 15y - 15 = 0. \end{cases}$$

Đặt $$t = x - 2$$, ta thu được hệ

$$\begin{cases} yt = t + 5 & (1) \\ 4t^3 - 3(t + 5 + 5y) - y^3 = 0. & (2) \end{cases}$$

Từ (1) suy ra $$t + 5 + 5y = yt + 5y = y(t + 5) = y^2t$$. Thay vào (2):

$$4t^3 - 3y^2t - y^3 = 0 \Leftrightarrow 3t(t^2 - y^2) + t^3 - y^3 = 0 \Leftrightarrow (t - y)(2t + y)^2 = 0 \Leftrightarrow \left[\begin{aligned} &y = t \\ &y = -2t. \end{aligned}\right.$$

- **TH1:** $$y = t$$, thay vào (1) được $$t^2 - t - 5 = 0 \Leftrightarrow t = \dfrac{1 \pm \sqrt{21}}{2}$$. Do đó $$x = t + 2 = \dfrac{5 \pm \sqrt{21}}{2}$$ và $$y = t = \dfrac{1 \pm \sqrt{21}}{2}$$.
- **TH2:** $$y = -2t$$, thay vào (1) được $$2t^2 + t + 5 = 0$$ (vô nghiệm).

Vậy hệ có hai nghiệm $$(x; y)$$ là $$\left(\dfrac{5 - \sqrt{21}}{2}; \dfrac{1 - \sqrt{21}}{2}\right)$$ và $$\left(\dfrac{5 + \sqrt{21}}{2}; \dfrac{1 + \sqrt{21}}{2}\right)$$.

**Nhận xét.** Cũng có thể rút $$y = \dfrac{x + 3}{x - 2}$$ từ phương trình thứ nhất, thay vào phương trình thứ hai và rút gọn về $$(x^2 - 5x + 1)(2x^2 - 7x + 11)^2 = 0$$.

Các bạn có bài giải tốt: *Tạ Nam Khánh* (8E1, THCS Vĩnh Tường, **Vĩnh Phúc**); *Nguyễn Minh Nghĩa* (9B), *Nguyễn Thị Huyền Ngọc* (9C, THCS Nguyễn Thượng Hiền, Ứng Hòa, **Hà Nội**).

*NGUYỄN ANH DŨNG*

## Bài 4(154)

Cho $$a, b, c$$ là các số thực không âm có tổng bằng $$1$$. Chứng minh rằng

$$a(b - c)^2 + b(c - a)^2 + c(a - b)^2 \le \frac{1}{4}.$$

**Lời giải.** Không mất tính tổng quát, giả sử $$a = \max\{a, b, c\}$$. Khi đó

$$\begin{aligned} a(b - c)^2 + b(c - a)^2 + c(a - b)^2 &= a(b - c)^2 + b(a - c)^2 + c(a - b)^2 \\ &\le a(b + c)^2 + ba^2 + ca^2 \\ &= a(b + c)^2 + a^2(b + c) \\ &= a(b + c)(a + b + c) = a(b + c). \end{aligned}$$

Áp dụng bất đẳng thức AM–GM, ta có

$$a(b + c) \le \frac{(a + b + c)^2}{4} = \frac{1}{4}.$$

Do đó $$a(b - c)^2 + b(c - a)^2 + c(a - b)^2 \le \dfrac{1}{4}$$. Đẳng thức xảy ra khi $$(a, b, c) = \left(\dfrac{1}{2}, \dfrac{1}{2}, 0\right)$$ và các hoán vị của nó.

**Nhận xét.** Những bạn có lời giải đúng và ngắn gọn: *Nguyễn Công Huấn, Lê Ngọc Hoa* (8E1, THCS Vĩnh Tường, **Vĩnh Phúc**); *Trần Sỹ Hoàng* (8C), *Bùi Thị Minh Thư, Bùi Đoàn Nhật Trường* (7A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**); *Trần Thị Trà My* (9C, THCS Nguyễn Thượng Hiền, Ứng Hòa, **Hà Nội**); *Đinh Viết Tỵ* (9D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**); *Đặng Quang Anh* (9A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**).

*CAO VĂN DŨNG*

## Bài 5(154)

Tính số dãy chữ khác nhau thu được khi hoán vị các chữ cái của dãy chữ `TOANTUOITHO`. Trong các dãy chữ đó có bao nhiêu dãy chữ không có hai chữ `T` đứng liền nhau?

**Lời giải.** Dãy chữ `TOANTUOITHO` gồm $$11$$ chữ cái: $$3$$ chữ `T`, $$3$$ chữ `O` và $$5$$ chữ cái `A, N, U, I, H` mỗi chữ xuất hiện $$1$$ lần. Số dãy chữ khác nhau thu được là

$$\frac{11!}{3! \, 3!} = 1108800.$$

Bỏ $$3$$ chữ `T` đi, còn lại dãy `OANUOIHO` gồm $$8$$ chữ cái (trong đó có $$3$$ chữ `O`), nên có $$\dfrac{8!}{3!} = 6720$$ hoán vị khác nhau. Với mỗi hoán vị đó, ta chọn $$3$$ trong $$9$$ vị trí (đầu, cuối và $$7$$ khe giữa $$8$$ chữ cái) để đặt $$3$$ chữ `T` sao cho không có hai chữ `T` nào đứng kề nhau:

$$C_9^3 = \frac{9!}{3!(9 - 3)!} = 84.$$

Vậy có $$6720 \cdot 84 = 564480$$ dãy chữ cái không có hai chữ `T` nào đứng cạnh nhau.

**Nhận xét.** Các bạn có lời giải tốt: *Từ Tấn Dũng* (7D, THPT chuyên Hà Nội - Amsterdam, Cầu Giấy, **Hà Nội**); *Đặng Quang Anh* (9A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**); *Lê Ngọc Hoa* (8E1, THCS Vĩnh Tường, **Vĩnh Phúc**); *Nguyễn Văn Cường* (8A, THCS Hợp Tiến, Nam Sách, **Hải Dương**).

*TRỊNH HOÀI DƯƠNG*

## Bài 6(154)

Cho tam giác $$ABC$$ có trực tâm $$H$$. Gọi $$M, N$$ lần lượt là trung điểm của $$AH, BC$$. Gọi $$P, Q$$ lần lượt là chân đường vuông góc hạ từ $$N$$ xuống $$BH, CH$$. Chứng minh rằng $$MN$$ đi qua trung điểm của $$PQ$$.

<figure class="ttt-figure">
  <img src="/public/ttt/156/figures/ket-qua-giai-toan-qua-thu-154-fig2.svg" alt="Tam giác ABC với trực tâm H, trung điểm M của AH, N của BC, R của EF và các hình chiếu P, Q">
  <figcaption>Hình bài 6(154)</figcaption>
</figure>

**Lời giải.** Gọi $$E$$ là giao điểm của $$BH$$ và $$AC$$; $$F$$ là giao điểm của $$CH$$ và $$AB$$; $$R$$ là trung điểm của $$EF$$.

Vì $$BE \perp AC$$, $$CF \perp AB$$, $$MA = MH$$, $$NB = NC$$ nên $$ME = MF$$, $$NE = NF$$ và $$QF = QC$$. Do đó $$MN$$ là trung trực của $$EF$$, suy ra $$MN$$ đi qua $$R$$. (1)

Vì $$NB = NC$$, $$RE = RF$$, $$NP \parallel CE$$, $$NQ \parallel BF$$ nên $$NP \parallel CE \parallel QR$$ và $$NQ \parallel BF \parallel PR$$. Do đó $$NPRQ$$ là hình bình hành, suy ra $$NR$$ đi qua trung điểm của $$PQ$$. (2)

Từ (1) và (2) suy ra $$MN$$ đi qua trung điểm của $$PQ$$.

**Nhận xét.** Một số bạn có lời giải tốt: *Vũ Linh Chi* (8A1), *Nguyễn Lê Phương Thảo* (9A2, THCS Lâm Thao, **Phú Thọ**); *Nguyễn Lê Anh Dũng* (9E1, THCS Vĩnh Tường, **Vĩnh Phúc**); *Nguyễn Minh Trang* (9A2, THCS Yên Phong, **Bắc Ninh**); *Nguyễn Văn Cường* (8A, THCS Hợp Tiến, Nam Sách, **Hải Dương**); *Đặng Quang Anh* (9A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**); *Đinh Viết Tỵ* (9D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**).

*NGUYỄN MINH HÀ*
