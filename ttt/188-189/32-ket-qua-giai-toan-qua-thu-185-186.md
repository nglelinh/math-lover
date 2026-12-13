---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 185+186)"
issue: "188-189"
slug: "ket-qua-giai-toan-qua-thu-185-186"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung, TTT"
pages: "32"
magazine_pages: "32"
order: 320
month: 11
year: 2018
lang: vi
permalink: /ttt/188-189/ket-qua-giai-toan-qua-thu-185-186/
---

### Bài 1(185+186)

**Đề bài.** Tìm các số nguyên dương $$a, b, c$$ thỏa mãn $$a + b + c = 91$$ và $$b^2 = ca$$.

**Lời giải.** Xét $$a \le b \le c$$.

Đặt $$b = qa$$, ($$q \in \mathbb{Q}, q > 1$$) $$\Rightarrow c = q^2 a$$.

Khi đó, ta có

$$
a + b + c = a(1 + q + q^2) = 91 = 1 \cdot 91 = 7 \cdot 13.
$$

- Nếu $$q \in \mathbb{N}^*$$ thì $$1 + q + q^2 > 1$$ khi đó $$a < 91$$. Do đó ta có:
  - **TH1.** $$\begin{cases} a = 1 \\ 1 + q + q^2 = 91 \end{cases} \Leftrightarrow \begin{cases} a = 1 \\ q = 9 \end{cases} \Leftrightarrow \begin{cases} a = 1 \\ b = 9 \\ c = 81. \end{cases}$$
  - **TH2.** $$\begin{cases} a = 7 \\ 1 + q + q^2 = 13 \end{cases} \Leftrightarrow \begin{cases} a = 7 \\ q = 3 \end{cases} \Leftrightarrow \begin{cases} a = 7 \\ b = 21 \\ c = 63. \end{cases}$$
  - **TH3.** $$\begin{cases} a = 13 \\ 1 + q + q^2 = 7 \end{cases} \Leftrightarrow \begin{cases} a = 13 \\ q = 2 \end{cases} \Leftrightarrow \begin{cases} a = 13 \\ b = 26 \\ c = 52. \end{cases}$$

- Nếu $$q \notin \mathbb{N}^*$$ thì $$q = \frac{x}{y}$$, ($$x \ge 3, y \ge 2$$) và $$(x, y) = 1$$.

Ta có $$a(1 + q + q^2) = 91 \Leftrightarrow a(x^2 + xy + y^2) = 91y^2$$.

Ta có $$c = \frac{ax^2}{y^2} \in \mathbb{N}^* \Rightarrow t = \frac{a}{y^2} \in \mathbb{N}^*$$ (vì $$(x^2; y^2) = 1$$) $$\Rightarrow a = ty^2 \Rightarrow t(x^2 + xy + y^2) = 91$$.

Vì $$x \ge 3, y \ge 2$$ nên $$x^2 + xy + y^2 \ge 19 \Rightarrow x^2 + xy + y^2 = 91 \Rightarrow 6 \le x \le 9$$, thử chọn ta được $$x = 6; y = 5$$.

$$\Rightarrow a = 25; b = 30; c = 36$$.

Vậy có 8 bộ $$(a; b; c)$$ thỏa mãn đề bài là $$(1; 9; 81); (81; 9; 1); (7; 21; 63); (63; 21; 7); (13; 26; 52); (52; 26; 13); (25; 30; 36); (36; 30; 25)$$.

**Nhận xét.** Nhiều bạn đã bỏ quên trường hợp $$q$$ có thể là số hữu tỉ dẫn đến thiếu nghiệm của bài toán. Các bạn sau có lời giải tốt: *Trần Anh Tuấn*, 9C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Tạ Kim Nam Tuấn*, 7A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**.

*PHÙNG KIM DUNG*

### Bài 2(185+186)

**Đề bài.** Cho $$a, b, c$$ là các số thực bất kì. Chứng minh rằng:

1) $$\lvert b + c - a \rvert + \lvert c + a - b \rvert + \lvert a + b - c \rvert + \lvert a + b + c \rvert \ge 2(\lvert a \rvert + \lvert b \rvert + \lvert c \rvert)$$.

2) $$\lvert a \rvert + \lvert b \rvert + \lvert c \rvert + \lvert a + b + c \rvert \ge \lvert a + b \rvert + \lvert b + c \rvert + \lvert c + a \rvert$$.

**Lời giải.**

a) Trong 3 số $$a, b, c$$ luôn tồn tại hai số cùng dấu, giả sử hai số đó là $$a$$ và $$b$$. Khi đó ta có

$$
\begin{aligned}
\lvert b + c - a \rvert + \lvert c + a - b \rvert + \lvert a + b - c \rvert + \lvert a + b + c \rvert &\ge \lvert b + c - a + c + a - b \rvert + \lvert a + b - c + a + b + c \rvert \\
&= 2\lvert c \rvert + 2\lvert a + b \rvert \\
&= 2(\lvert a \rvert + \lvert b \rvert + \lvert c \rvert).
\end{aligned}
$$

b) Trong 3 số $$a + b, b + c, c + a$$ luôn tồn tại hai số “cùng dấu”, giả sử hai số đó là $$b + c$$ và $$c + a$$. Khi đó

$$
\begin{aligned}
\lvert a \rvert + \lvert b \rvert + \lvert c \rvert + \lvert a + b + c \rvert &\ge \lvert a + b \rvert + \lvert c + a + b + c \rvert \\
&= \lvert a + b \rvert + \lvert b + c \rvert + \lvert a + c \rvert.
\end{aligned}
$$

**Chú ý.** *Hai số cùng dấu được hiểu là hai số cùng không âm, hoặc cùng không dương.*

**Nhận xét.** Phần b) có thể giải bằng cách đặt ẩn phụ và chuyển về bất đẳng thức ở phần a). Có nhiều bạn gửi lời giải đến tòa soạn, nhưng *(còn tiếp sang trang 33)*

rất tiếc có một số bạn biến đổi đại số sai. Hai bạn sau có lời giải đúng: *Nguyễn Văn Bảo Châu*, 7/5, THCS Nguyễn Khuyến, **Đà Nẵng**; *Đinh Xuân Linh*, 7A, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**.

**BÙI MẠNH TÙNG**

## Bài 3(185+186)

**Đề bài.** Cho các chữ số $$1; 2; 3; 4; 5; 6; 7$$. Người ta lập ra các số có 7 chữ số khác nhau từ các chữ số đã cho. Hỏi trong các số được lập ra có tồn tại hai số mà số này chia hết cho số kia không?

**Lời giải.** Giả sử tồn tại hai số $$a$$ và $$b$$ trong tập hợp các số được lập ra mà $$a \mathrel{\vdots} b$$

$$\Rightarrow a = kb \; (k \in \mathbb{N}^*)$$.

Trong các số được lập ra, số lớn nhất là 7654321 và số nhỏ nhất là 1234567 mà 7654321 chia cho 1234567 được thương là 6 và còn dư.

Suy ra $$2 \le k \le 6$$.

Mỗi chữ số được lập ra có tổng các chữ số là $$1 + 2 + 3 + 4 + 5 + 6 + 7 = 28$$ chia cho 9 dư 1 nên $$a$$ và $$b$$ đều chia cho 9 dư 1. $$(1)$$

Đặt $$b = 9m + 1 \; (m \in \mathbb{N})$$.

Khi đó $$a = (9m + 1)k = 9mk + k$$.

Vậy $$a$$ chia cho 9 dư $$k$$.

Mà $$2 \le k \le 6 \Rightarrow k \ne 1$$ (mâu thuẫn với $$(1)$$).

Vậy không có 2 số nào trong các số lập được mà số này chia hết cho số kia.

**Nhận xét.** Số bài giải gửi đến tòa soạn khá nhiều nhưng có một số bạn chỉ đưa ra số dư mà không giải thích. Các bạn sau có lời giải đúng: *Tạ Kim Nam Tuấn*, 7A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Văn Bảo Châu*, 7/5, THCS Nguyễn Khuyến, **Đà Nẵng**; *Đinh Xuân Linh*, 7A; *Nguyễn Gia Bảo*, 6B, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**.

**LÊ ĐỨC THUẬN**

## Bài 4(185+186)

**Đề bài.** Cho hình chữ nhật $$ABCD$$ với $$AB = 2AD$$, $$M$$ là trung điểm của đoạn $$AB$$. Trên $$AB$$ lấy điểm $$H$$ sao cho $$\widehat{ADH} = 15^\circ$$. Hai đường thẳng $$CH$$ và $$DM$$ cắt nhau tại $$K$$. Hãy so sánh độ dài các đoạn thẳng $$DH$$ và $$DK$$.

**Lời giải.** Gọi $$N$$ là trung điểm của $$CD$$.

Trên đoạn thẳng $$MN$$ lấy điểm $$E$$ sao cho $$\widehat{EDN} = 15^\circ$$.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/cont-35-fig1.svg" alt="Hình vẽ Bài 4(185+186)">
  <figcaption>Hình vẽ minh họa Bài 4(185+186)</figcaption>
</figure>

Từ giả thiết bài toán ta thấy tứ giác $$AMND$$ là hình vuông, nên $$AD = AM$$.

Từ đó $$\triangle NDE = \triangle ADH$$ (g.c.g), suy ra $$DH = DE$$.

Mà $$\widehat{HDE} = 90^\circ - \widehat{ADH} - \widehat{EDN} = 90^\circ - 15^\circ - 15^\circ = 60^\circ$$.

Do đó $$\triangle DHE$$ là tam giác đều.

Suy ra $$EH = ED$$. $$(1)$$

Tam giác $$EDC$$ có $$EN$$ vừa là đường trung tuyến vừa là đường cao nên $$\triangle EDC$$ cân tại $$E$$.

Suy ra $$ED = EC$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ ta có $$EH = EC$$.

Suy ra $$\triangle EHC$$ cân tại $$E$$.

Ta có $$\widehat{HEC} = 360^\circ - \widehat{DEH} - \widehat{DEC}$$.

Mà $$\widehat{DEC} = 180^\circ - \widehat{EDC} - \widehat{ECD} = 180^\circ - 15^\circ - 15^\circ = 150^\circ$$.

Từ đó $$\widehat{HEC} = 360^\circ - 60^\circ - 150^\circ = 150^\circ$$.

Do đó $$\widehat{EHC} = \dfrac{180^\circ - \widehat{HEC}}{2} = 15^\circ$$;

$$\widehat{DHK} = 60^\circ + 15^\circ = 75^\circ$$.

Mà $$\triangle ADM$$ vuông cân tại $$A$$ nên $$\widehat{ADM} = 45^\circ \Rightarrow \widehat{HDK} = 45^\circ - 15^\circ = 30^\circ$$.

Trong $$\triangle HDK$$ có $$\widehat{DHK} = 75^\circ$$, $$\widehat{HDK} = 30^\circ$$

$$\Rightarrow \widehat{DKH} = 180^\circ - 75^\circ - 30^\circ = 75^\circ = \widehat{DHK}$$.

Do đó $$\triangle HKD$$ cân tại $$D$$.

Vậy $$DH = DK$$.

**Nhận xét.** Các bạn sau có lời giải tốt: *Tạ Kim Nam Tuấn*, 7A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Phan Khánh An*, 7A, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Bùi Hoàng Vinh*, *Đoàn Minh Đức*, 6A; *Lê Anh Tuấn*, 6C; *Trần Gia Huy*, *Lê Văn Minh*, *Phạm Đình Thiên Bảo*, *Lê Thị Huyền Trâm*, *Lương Thùy Dương*, *Nguyễn Ngọc Trâm*, *Trần Thị Đan Lê*, 7C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Văn Bảo Châu*, 7/5, THCS Nguyễn Khuyến, Q. Hải Châu, **Đà Nẵng**.

**HỒ QUANG VINH**

## Bài 5(185+186)

**Đề bài.** Tìm các số nguyên dương $$n$$ sao cho $$3^n + 4^n + 2018^n$$ là số chính phương.

**Lời giải.** Ta có nhận xét sau: Với số nguyên $$a$$ ta có $$a^2$$ chia hết cho 3 hoặc chia cho 3 dư 1, $$a^2$$ chia hết cho 4 hoặc chia cho 4 dư 1.

- Với $$n = 1$$ ta có $$3^1 + 4^1 + 2018^1 = 2025 = 45^2$$ (thỏa mãn).
- Với $$n = 2k \; (k \in \mathbb{N}^*)$$ ta có $$4^n \equiv 1 \pmod{3}$$ và $$2018^n = 2018^{2k} \equiv (-1)^{2k} = 1 \pmod{3}$$.

Do đó $$3^n + 4^n + 2018^n \equiv 2 \pmod{3}$$, suy ra $$3^n + 4^n + 2018^n$$ không là số chính phương.

- Với $$n = 2k + 1 \; (k \in \mathbb{N}^*)$$ ta có $$3^n = 3^{2k+1} = 3 \cdot 3^{2k} \equiv 3(-1)^{2k} = 3 \pmod{4}$$.

Do đó $$3^n + 4^n + 2018^n \equiv 3 \pmod{4}$$, suy ra $$3^n + 4^n + 2018^n$$ không là số chính phương.

Vậy $$n = 1$$.

**Nhận xét.** Số bài gửi về tòa soạn tương đối nhiều, hầu hết các bạn đều giải đúng. Các bạn sau đây có lời giải đúng và ngắn gọn: *Nguyễn Việt An*, 7M2, THCS Marie Curie, Q. Nam Từ Liêm; *Lê Ngọc Quang*, 7N, THCS Cát Linh, Q. Đống Đa; *Nguyễn Khắc Việt*, 7A5, THCS Nam Trung Yên, Q. Cầu Giấy, **Hà Nội**; *Trần Cao Bảo Châu*, 7A, THCS Trần Hưng Đạo, TP. Buôn Ma Thuột, **Đắk Lắk**, *Đoàn Minh Đức*, *Nguyễn Trần Bảo Anh*, *Võ Thị Phương Thảo*, 6A, *Trần Gia Huy*, *Phạm Đình Thiên Bảo*, 7A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Lê Đức Thắng*, 6C; *Phạm Khánh Ngọc*, 7D, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Chu Hải Tuyến*, 7E, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Phan Khánh An*, 7A; *Ngô Thị An Bình*, 7E, THCS Đặng Thai Mai, TP. Vinh; *Phạm Ngọc Trinh*, 8B, THCS Hồ Xuân Hương, Quỳnh Lưu, **Nghệ An**.

**CAO VĂN DŨNG**

## Bài 6(185+186)

**Đề bài.** Tìm các số tự nhiên $$a$$ và $$b$$ nguyên tố cùng nhau, thỏa mãn điều kiện

$$
\frac{2ab}{a^2 + 4b^2} + \frac{b^2}{3a^2 + 2b^2} \ge \frac{3}{5}.
$$

**Lời giải.** Với mọi số thực dương $$a, b, x, y$$, ta sẽ chứng minh

$$
\frac{a^2}{x} + \frac{b^2}{y} \ge \frac{(a + b)^2}{x + y}. \quad (1)
$$

Dấu đẳng thức xảy ra khi và chỉ khi $$\dfrac{a}{x} = \dfrac{b}{y}$$.

Thật vậy, áp dụng bất đẳng thức AM-GM, ta có

$$
(x + y)\left(\frac{a^2}{x} + \frac{b^2}{y}\right) = a^2 + b^2 + \frac{ya^2}{x} + \frac{xb^2}{y} \ge a^2 + b^2 + 2\sqrt{\frac{ya^2}{x} \cdot \frac{xb^2}{y}} = a^2 + b^2 + 2ab = (a + b)^2.
$$

Đẳng thức xảy ra khi và chỉ khi $$\dfrac{ya^2}{x} = \dfrac{xb^2}{y}$$ hay $$\dfrac{a}{x} = \dfrac{b}{y}$$.

Bất đẳng thức cần chứng minh tương đương với

$$
\frac{4ab}{a^2 + 4b^2} + \frac{2b^2}{3a^2 + 2b^2} \ge \frac{6}{5}
$$

$$
\Leftrightarrow \frac{4ab}{a^2 + 4b^2} + 1 + \frac{2b^2}{3a^2 + 2b^2} \ge \frac{6}{5} + 1
$$

$$
\Leftrightarrow \frac{(a + 2b)^2}{a^2 + 4b^2} + \frac{2b^2}{3a^2 + 2b^2} \ge \frac{11}{5}. \quad (2)
$$

Theo bất đẳng thức $$(1)$$ ta có

$$
\frac{(a + 2b)^2}{a^2 + 4b^2} = \frac{3(a + 2b)^2}{3a^2 + 12b^2} = \frac{3(a + 2b)^2}{(3a^2 + 2b^2) + 10b^2} \le 3\left[\frac{a^2}{3a^2 + 2b^2} + \frac{(2b)^2}{10b^2}\right] = \frac{3a^2}{3a^2 + 2b^2} + \frac{6}{5}. \quad (3)
$$

Từ đó suy ra

$$
\frac{(a + 2b)^2}{a^2 + 4b^2} + \frac{2b^2}{3a^2 + 2b^2} \le \frac{3a^2}{3a^2 + 2b^2} + \frac{6}{5} + \frac{2b^2}{3a^2 + 2b^2} = \frac{11}{5}. \quad (4)
$$

Từ $$(3)$$ và $$(4)$$ suy ra đẳng thức xảy ra trong các bất đẳng thức trên, tức là

$$
\frac{a}{3a^2 + 2b^2} = \frac{2b}{10b^2} \Leftrightarrow 5ab = 3a^2 + 2b^2 \Leftrightarrow (a - b)(3a - 2b) = 0.
$$

Do đó $$a = b$$ hoặc $$3a = 2b$$.

- Nếu $$a = b$$ thì do $$(a, b) = 1$$ nên $$a = b = 1$$.
- Xét trường hợp $$3a = 2b$$. Dễ thấy $$a$$ chia hết cho 2 nên ta có thể đặt $$a = 2k \; (k \in \mathbb{N}^*)$$ suy ra $$b = 3k$$. Từ đó ta có $$1 = (a, b) = (2k, 3k) = k$$. Do đó $$a = 2, b = 3$$.

Tóm lại, có hai bộ số $$(a, b)$$ thỏa mãn yêu cầu đề bài là $$(1; 1)$$ và $$(2; 3)$$.

**Nhận xét.** Bất đẳng thức $$(1)$$ chính là trường hợp riêng của bất đẳng thức Cauchy-Schwarz dạng cộng mẫu. Đây là một bất đẳng thức mạnh và có nhiều ứng dụng trong giải toán. Ngoài cách tiếp cận như đã trình bày ở trên, bài toán này cũng có thể giải bằng phương pháp biến đổi tương đương, ta có thể viết lại bất đẳng thức đã cho dưới dạng $$(a - b)^2(3a - 2b)^2 \le 0$$. Từ đó đưa bài toán về xét trường hợp đẳng thức giống như trong lời giải trên. Tất cả các lời giải gửi đến tòa soạn đều sử dụng phương pháp này.

Các bạn sau đây có lời giải tốt là: *Lê Đức Chính*, *Nguyễn Thị Hiền Diệu*, *Lê Minh Long*, *Nguyễn Thanh Tiến*, 8B, *Trương Ngọc Tâm*, 9D, THCS Nhữ Bá Sỹ, thị trấn Bút Sơn, Hoằng Hóa, *Trịnh Duy Minh*, 9C, THCS Trần Mai Ninh, TP. Thanh Hóa, **Thanh Hóa**; *Nguyễn Bá Hoàng*, 8E; *Lương Minh Hiếu*; *Trần Anh Vũ*, 8C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Trần Hằng Linh*, 8C1, THCS Archimedes Academy, **Hà Nội**.

**VÕ QUỐC BÁ CẨN**

## Bài 7(185+186)

**Đề bài.** Một giải bóng đá gồm các đội bóng trong nước và một số đội bóng nước ngoài với thể thức thi đấu vòng tròn một lượt. Số đội bóng trong nước gấp 5 lần số đội bóng nước ngoài. Kết thúc giải thì tổng số điểm của các đội trong nước gấp đôi tổng số điểm của các đội nước ngoài. Biết rằng không có trận nào hòa và ở mỗi trận đấu thì đội thắng được 3 điểm, đội thua được 0 điểm. Hỏi có bao nhiêu đội nước ngoài và cho biết thứ tự trong bảng xếp hạng của các đội nước ngoài?

**Lời giải.** Gọi $$x$$ là số đội nước ngoài ($$x \in \mathbb{N}^*$$).

Số đội trong nước là $$5x$$.

Với $$6x$$ đội thi đấu vòng tròn 1 lượt thì tổng số trận đấu là

$$
\frac{6x(6x - 1)}{2} = 3x(6x - 1).
$$

Vì không có trận hòa, mỗi trận thắng được 3 điểm, thua được 0 điểm và tổng số điểm các đội bóng trong nước gấp đôi tổng số điểm các đội bóng nước ngoài nên tổng số điểm các đội bóng trong nước là:

$$
\frac{6x(6x - 1)}{2} \cdot 3 \cdot \frac{2}{3} = 6x(6x - 1).
$$

Tổng số điểm của các đội bóng nước ngoài là $$6x(6x - 1) : 2 = 3x(6x - 1)$$.

Mặt khác $$5x$$ đội trong nước thi đấu với nhau thì đạt được số điểm là

$$
\frac{5x(5x - 1)}{2} \cdot 3 = \frac{15x(5x - 1)}{2}.
$$

Do đó ta có

$$
6x(6x - 1) \ge \frac{15x(5x - 1)}{2} \Leftrightarrow x \le 1.
$$

Vì $$x \in \mathbb{N}^*$$ nên $$x = 1$$.

Do đó chỉ có 1 đội bóng nước ngoài và 5 đội bóng trong nước. Số điểm đội bóng nước ngoài đó đạt được là

$$
3x(6x - 1) = 3 \cdot 1(6 \cdot 1 - 1) = 15.
$$

Như vậy, đội bóng nước ngoài thắng cả 5 trận đấu và đội bóng nước ngoài xếp thứ nhất trong bảng xếp hạng.

**Nhận xét.** Đây là bài toán thú vị, có nhiều bạn gửi bài đến tòa soạn, tuy nhiên có nhiều bạn có lời giải sai hoặc lập luận chưa chặt chẽ. Các bạn sau có lời giải ngắn gọn: *Nguyễn Tuấn Dương*, 8C5, THCS Chu Văn An, Q. Ngô Quyền, **Hải Phòng**; *Nguyễn Minh Khải*, 9A3, THCS Lâm Thao, Lâm Thao; *Nguyễn Thị Diệu Linh*, 9A1, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Nguyễn Gia Bảo*, 6B; *Nguyễn Hồng Khánh Lâm*, 9E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Trọng Tâm*, 9D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Anh Thư*, 6A3, THCS Kiến An, Kế Sách, **Sóc Trăng**.

**TRỊNH HOÀI DƯƠNG**

## Bài 8(185+186)

**Đề bài.** Cho hình vuông $$ABCD$$ với $$M, N$$ lần lượt là trung điểm của $$BC$$ và $$CD$$; $$AM$$ cắt $$BN$$ tại điểm $$O$$. Biết diện tích tứ giác $$AOND$$ bằng $$55\text{ cm}^2$$. Tính độ dài cạnh của hình vuông.

**Lời giải.** Gọi độ dài cạnh hình vuông $$ABCD$$ là $$a$$.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/cont-35-fig2.svg" alt="Hình vẽ Bài 8(185+186)">
  <figcaption>Hình vẽ minh họa Bài 8(185+186)</figcaption>
</figure>

Ta có $$\triangle ABM = \triangle BCN$$ (c.g.c).

Do đó $$AM \perp BN$$ tại $$O$$.

Sử dụng các hệ về cạnh và đường cao trong tam giác vuông ta có

$$
\frac{1}{BO^2} = \frac{1}{BA^2} + \frac{1}{BM^2} = \frac{1}{a^2} + \frac{4}{a^2} = \frac{5}{a^2}.
$$

$$
BN^2 = CN^2 + BC^2 = \frac{a^2}{4} + a^2 = \frac{5a^2}{4}.
$$

Từ đó

$$
\frac{BN^2}{BO^2} = \frac{5a^2}{4} \cdot \frac{5}{a^2} = \frac{25}{4} \Rightarrow \frac{BN}{BO} = \frac{5}{2} \Rightarrow \frac{BN}{NO} = \frac{5}{3} \Rightarrow \frac{NO}{BN} = \frac{3}{5}.
$$

Ta có

$$
\frac{S_{ADN}}{S_{ABCD}} = \frac{S_{ADN}}{S_{ADC}} \cdot \frac{S_{ADC}}{S_{ABCD}} = \frac{1}{2} \cdot \frac{1}{2} = \frac{1}{4}. \quad (1)
$$

$$
\frac{S_{AON}}{S_{ABCD}} = \frac{S_{AON}}{S_{ANB}} \cdot \frac{S_{ANB}}{S_{ABCD}} = \frac{NO}{NB} \cdot \frac{1}{2} = \frac{3}{5} \cdot \frac{1}{2} = \frac{3}{10}. \quad (2)
$$

Từ $$(1)$$ và $$(2)$$ suy ra

$$
\frac{S_{AOND}}{S_{ABCD}} = \frac{S_{ADN}}{S_{ABCD}} + \frac{S_{AON}}{S_{ABCD}} = \frac{1}{4} + \frac{3}{10} = \frac{11}{20}.
$$

Do đó ta có

$$
a^2 = S_{ABCD} = \frac{20}{11} S_{AOND} = \frac{20}{11} \cdot 55 = 100 \text{ (cm}^2\text{)}.
$$

Vậy $$a = 10$$ cm.

**Nhận xét.** Điểm mấu chốt của bài toán là chỉ ra tỉ số diện tích $$\dfrac{S_{AOND}}{S_{ABCD}} = \dfrac{11}{20}$$. Các bạn có thể thay trung điểm của $$BC, CD$$ thành các điểm chia $$BC, CD$$ tỉ số bất kì và giữ nguyên giả thiết, ta cũng có thể tính được tỉ số diện tích trên theo các tỉ số đã cho.

Có khá nhiều bạn tham gia giải và giải theo nhiều cách khác nhau. Lời giải trên sử dụng kiến thức trong phạm vi chương trình lớp 8 và dùng khá ít biến đổi. Rất tiếc có một bạn đã gửi lời giải đúng nhưng quên ghi tên. Các bạn sau có lời giải tốt là: *Đào Quỳnh Hương*, 9A1, THCS Mộc Châu, Mộc Châu, **Sơn La**; *Hán Vũ Long*, *Lương Minh Hiếu*, *Nguyễn Thị Diệu Linh*, *Nguyễn Thảo Chinh*, *Nguyễn Bảo Long*, 8C, *Nguyễn Bá Hoàng*, *Đinh Gia Huy*, 8E, *Nguyễn Ngọc Đăng*, 9H, THCS Văn Lang, TP. Việt Trì; *Vũ Minh Khải*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Trần Đức Huy*, *Bùi Hà Linh*, 8D; *Nguyễn Thành Phi Long*, 9A, THCS Đặng Thai Mai, TP. Vinh; *Lê Văn Quang Trung*, *Nguyễn Huy Hoàng*, *Lê Văn Mạnh*, *Lê Anh Đức*, 9B, THCS Lý Nhật Quang, Đô Lương; *Phạm Ngọc Trinh*, 8B, THCS Hồ Xuân Hương, Quỳnh Lưu, **Nghệ An**; *Phạm Khánh Huyền*, 9B, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Trọng Tâm*, *Trương Ngọc Tâm*, 9D, THCS Nhữ Bá Sỹ, Hoằng Hóa; *Lương Anh Minh*, 9A, THCS Lê Hữu Lập, Hậu Lộc, **Thanh Hóa**; *Nguyễn Tuấn Dương*, 8C5, THCS Chu Văn An, Q. Ngô Quyền, **Hải Phòng**; *Tạ Kim Nam Tuấn*, 7A2, THCS Yên Lạc, Yên Lạc; *Nguyễn Hải Khoa*, 9A, THCS Lý Tự Trọng, Bình Xuyên, **Vĩnh Phúc**.

**TRẦN QUANG HÙNG**

## Được thưởng kì này — Thi giải toán qua thư

*Tạ Kim Nam Tuấn*, 7A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Văn Bảo Châu*, 7/5, THCS Nguyễn Khuyến, **Đà Nẵng**; *Trần Gia Huy*; *Phạm Đình Thiên Bảo*, 7C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Phạm Ngọc Trinh*, 8B, THCS Hồ Xuân Hương, Quỳnh Lưu; *Nguyễn Phan Khánh An*, 7A; *Nguyễn Gia Bảo*, 6B, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Tuấn Dương*, 8C5, THCS Chu Văn An, Q. Ngô Quyền, **Hải Phòng**; *Nguyễn Thị Diệu Linh*, 9A1; *Nguyễn Bá Hoàng*, 8E; *Lương Minh Hiếu*; *Trần Anh Vũ*, 8C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**.
