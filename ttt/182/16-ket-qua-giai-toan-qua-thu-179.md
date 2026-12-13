---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 179)"
issue: "182"
section: "Giải toán qua thư"
author: "Phùng Kim Dung, Hồ Quang Vinh, Nguyễn Anh Dũng, Cao Văn Dũng, Trịnh Hoài Dương, Nguyễn Minh Hà"
pages: "16–18"
order: 160
---

## Bài 1(179)

**Đề bài.** Cho dãy số tự nhiên sau: $$1; 2; 3; \ldots; 2018$$. Hỏi trong dãy số trên có bao nhiêu số không chia hết cho ít nhất một trong các số $$5, 7$$ và $$8$$?

**Lời giải.** Gọi $$S_1, S_2, S_3, S_4, S_5, S_6, S_7$$ lần lượt là các số hạng chia hết cho $$5; 7; 8; 35; 40; 56$$ và $$280$$.

Ta có

$$\begin{aligned}
S_1 &= (2015 - 5) : 5 + 1 = 403. \\
S_2 &= (2016 - 7) : 7 + 1 = 288. \\
S_3 &= (2016 - 8) : 8 + 1 = 252. \\
S_4 &= (1995 - 35) : 35 + 1 = 57. \\
S_5 &= (2000 - 40) : 40 + 1 = 50. \\
S_6 &= (2016 - 56) : 56 + 1 = 36. \\
S_7 &= (1960 - 280) : 280 + 1 = 7.
\end{aligned}$$

Số các số tự nhiên không chia hết cho ít nhất một trong các số $$5; 7; 8$$ là

$$2018 - (403 + 288 + 252 - 57 - 50 - 36 + 7) = 1211.$$

**Nhận xét.** Đây là một bài toán tìm số số hạng có điều kiện chia hết quen thuộc, các bạn có lời giải chính xác và ngắn gọn: *Nguyễn Duy Khôi Nguyên*, 6H, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Lê Anh Quân*, 6D, THCS Trần Mai Ninh, TP. Thanh Hóa, **Thanh Hóa**; *Trần Quang Đạt*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.

*Phùng Kim Dung*

## Bài 2(179)

**Đề bài.** Cho tam giác $$ABC$$ với $$\widehat{A} = 105^\circ$$; $$\widehat{B} = 45^\circ$$. Đường trung tuyến $$BM$$ của tam giác $$ABC$$ cắt tia phân giác của $$\widehat{ACB}$$ tại $$I$$. Tính $$\widehat{BAI}$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/182/figures/16-ket-qua-giai-toan-qua-thu-179-fig1.svg" alt="Hình vẽ minh họa Bài 2(179)">
  <figcaption>Hình minh họa Bài 2(179).</figcaption>
</figure>

Vì $$\widehat{A} = 105^\circ$$; $$\widehat{B} = 45^\circ$$ nên $$\widehat{ACB} = 30^\circ$$.

Kẻ đường cao $$AH$$ của $$\triangle ABC$$.

Ta có $$\triangle AHB$$ vuông cân tại $$H$$ và $$MA = MC = MH$$.

Vì $$\widehat{HAC} = 60^\circ$$ nên $$\triangle AHM$$ đều.

Do đó $$HB = HA = HM = CM$$.

Suy ra $$\widehat{MHC} = \widehat{MCH} = 30^\circ;\; \widehat{HBM} = \widehat{HMB} = 15^\circ$$.

Mà $$\widehat{ICB} = 15^\circ$$ nên $$IB = IC$$.

Xét $$\triangle IBH$$ và $$\triangle ICM$$ có $$IB = IC;\; BH = MC;\; \widehat{IBH} = \widehat{ICM} = 15^\circ$$.

Suy ra $$\triangle IBH = \triangle ICM$$ (c.g.c).

Do đó $$IH = IM$$.

Từ đó $$\triangle AIH = \triangle AIM$$ (c.c.c).

Suy ra $$\widehat{IAH} = \widehat{IAM} = 30^\circ$$.

Do đó $$\widehat{BAI} = 45^\circ + 30^\circ = 75^\circ$$.

**Nhận xét.** Các bạn sau có lời giải tốt: *Nguyễn Bá Hoàng*, 7E, *Nguyễn Thị Diệu Linh*, 8I, THCS Văn Lang, TP. Việt Trì; *Nguyễn Phạm Thanh Nga*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Lê Đức Chính*, 7B, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Trần Phương Mai*, 7B, THCS Hồ Xuân Hương, Quỳnh Lưu; *Trần Thiên Ngân*, *Thái Thanh Lam*, 7A, THCS Cao Xuân Huy, Diễn Châu, **Nghệ An**.

*Hồ Quang Vinh*

## Bài 3(179)

**Đề bài.** Giải hệ phương trình

$$\begin{cases} \sqrt{x} + \sqrt{y} + \sqrt{z} = \sqrt{2017} \\ \sqrt[3]{(x + 3)(y + 3)(z + 3)} = 3 + \sqrt[3]{xyz}. \end{cases}$$

**Lời giải.** Điều kiện: $$x, y, z \ge 0$$.

Áp dụng bất đẳng thức AM-GM cho ba số không âm, ta có

$$\begin{aligned}
(x + 3)(y + 3)(z + 3) &= 27 + 9(x + y + z) + 3(xy + yz + zx) + xyz \\
&\ge 27 + 27\sqrt[3]{xyz} + 9\sqrt[3]{(xyz)^2} + xyz = (3 + \sqrt[3]{xyz})^3.
\end{aligned}$$

Suy ra $$\sqrt[3]{(x + 3)(y + 3)(z + 3)} \ge 3 + \sqrt[3]{xyz}$$.

Đẳng thức xảy ra khi và chỉ khi $$x = y = z$$.

Như vậy phương trình thứ hai trong hệ tương đương với $$x = y = z$$.

Thay vào phương trình thứ nhất, ta được

$$3\sqrt{x} = \sqrt{2017} \Leftrightarrow x = \frac{2017}{9}.$$

Vậy hệ phương trình có nghiệm duy nhất là $$x = y = z = \frac{2017}{9}$$.

**Nhận xét.** Bản chất của bài toán là chứng minh với $$x, y, z \ge 0$$ thì ta có bất đẳng thức

$$\sqrt[3]{(x + 3)(y + 3)(z + 3)} \ge 3 + \sqrt[3]{xyz}.$$

Đẳng thức xảy ra khi và chỉ khi $$x = y = z$$.

Hầu hết các bạn gửi bài giải theo cách trên.

Các bạn sau có bài giải tốt: *Nguyễn Hữu Tuấn Nam*, *Vũ Tiến Hải*, 9A1, THCS Thị trấn Chờ, Yên Phong, **Bắc Ninh**; *Lê Quang Chiến*, 9A, THCS Quang Sơn, TP. Tam Điệp, **Ninh Bình**; *Trần Phương Mai*, 7B, THCS Hồ Xuân Hương, Quỳnh Lưu, **Nghệ An**; *Nguyễn Cao Hùng*, *Nguyễn Công Hải*, *Đào Nhân Độ*, *Đặng Thái Tuấn*, 8A3, *Trần Cao Kỳ Duyên*, 9A1, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Vũ Hải Sơn*, *Nguyễn Sỹ Huy*, 9A, THCS Kiến Quốc, Kiến Thụy, **Hải Phòng**.

*Nguyễn Anh Dũng*

## Bài 4(179)

**Đề bài.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$abc = 1$$. Chứng minh rằng

$$\frac{a - 1}{b + 1} + \frac{b - 1}{c + 1} + \frac{c - 1}{a + 1} \ge 0.$$

**Lời giải.** Bất đẳng thức cần chứng minh tương đương với

$$(a^2 - 1)(c + 1) + (b^2 - 1)(a + 1) + (c^2 - 1)(b + 1) \ge 0$$

$$\Leftrightarrow (a^2 + b^2 + c^2) + (a^2 c + b^2 a + c^2 b) \ge 3 + (a + b + c). \quad (1)$$

Mặt khác, áp dụng bất đẳng thức AM-GM ta có

$$a^2 + 1 + b^2 + 1 + c^2 + 1 \ge 2a + 2b + 2c.$$

Mà $$a + b + c \ge 3\sqrt[3]{abc} = 3$$.

Suy ra $$a^2 + b^2 + c^2 \ge a + b + c$$. (2)

$$a^2 c + b^2 a + c^2 b \ge 3\sqrt[3]{a^2 c \cdot b^2 a \cdot c^2 b} = 3. \quad (3)$$

Từ (2), (3) suy ra (1) đúng. Suy ra đpcm.

Đẳng thức xảy ra khi $$a = b = c = 1$$.

**Nhận xét.** Đây là bài toán không quá khó, vì vậy có rất nhiều bạn tham gia giải bài. Các bạn sau có lời giải tốt: *Nguyễn Thị Quỳnh Chi*, 8A1, THCS Yên Phong; *Nguyễn Hữu Tuấn Nam*, 9A1, THCS Thị Trấn Chờ, Yên Phong, **Bắc Ninh**; *Phùng Đăng Dương*, 7C, THCS Văn Lang, TP. Việt Trì, *Nguyễn Công Hải*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Trần Ngọc Sơn*, *Phạm Huỳnh*, 8B, *Nguyễn An Na*, 9A THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Hồng Khánh Lâm*, 8E, THCS Đặng Thai Mai; *Lê Văn Mạnh*, 8B THCS Lý Nhật Quang; *Lê Hồng Nghĩa*, 9B, THCS Cao Xuân Huy, Diễn Châu, **Nghệ An**; *Huỳnh Nguyên Phúc*, 9A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**; *Nguyễn Hữu Quyền*, 9C, THCS Nhữ Bá Sỹ, Bút Sơn, **Thanh Hóa**.

*Cao Văn Dũng*

## Bài 5(179)

**Đề bài.** Cho một miếng giấy hình vuông kích thước $$m \times n$$ ô vuông. Người ta nối các đỉnh của các ô vuông đơn vị bởi các đoạn thẳng không cắt nhau để chia miếng giấy thành các tam giác đơn. Tam giác đơn là tam giác không chứa đỉnh ô vuông đơn vị nào khác (ba đỉnh của nó) ở bên trong hoặc trên cạnh của nó. Hãy tính số tam giác đơn thu được.

**Lời giải.** Số các đỉnh là đỉnh của các ô vuông đơn vị trong mạng lưới là $$(m + 1)(n + 1)$$ đỉnh, trong đó số đỉnh bên trong hình chữ nhật $$m \times n$$ ô vuông là $$(m - 1)(n - 1)$$.

Suy ra số đỉnh trên biên không kể ở góc của hình chữ nhật là

$$(m + 1)(n + 1) - (m - 1)(n - 1) - 4 = 2(m + n - 2).$$

Vậy tổng các góc ở các đỉnh của các ô vuông đơn vị của miếng giấy là

$$(m - 1)(n - 1) \times 360^\circ + 2(m + n - 2) \times 180^\circ + 4 \times 90^\circ = m \cdot n \cdot 360^\circ.$$

Xét một cách chia miếng giấy kích thước $$m \times n$$ ô vuông thành các tam giác đơn một cách bất kì. Kí hiệu số tam giác đơn thu được là $$x$$.

Tổng các góc của $$x$$ tam giác đơn này là $$x \cdot 180^\circ$$.

Mặt khác, ta thấy rằng tổng các góc của những tam giác đó bằng tổng các góc ở các đỉnh của các ô vuông đơn vị của miếng giấy.

Suy ra $$x \cdot 180^\circ = m \cdot n \cdot 360^\circ$$, từ đó $$x = 2mn$$.

Vậy số tam giác đơn thu được là $$2mn$$.

**Nhận xét.** Đây là một bài toán tổ hợp với nội dung về bảng ô vuông. Trong lời giải có sử dụng yếu tố bất biến là tổng các góc của các hình tam giác đơn thu được sau phép chia. Từ lời giải trên ta có thể rút ra được nhận xét số tam giác đơn thu được khi chia một miếng giấy theo yêu cầu của đề bài không phụ thuộc vào cách vẽ các đoạn thẳng.

Một số bạn gửi lời giải và đưa ra được đáp số đúng nhưng đã hiểu sai về cách xác định các đoạn thẳng nối giữa các đỉnh của những ô vuông đơn vị.

*Trịnh Hoài Dương*

## Bài 6(179)

**Đề bài.** Cho tam giác $$ABC$$ với $$AB < AC$$, $$M$$ là trung điểm của $$BC$$. Gọi $$H$$ là hình chiếu của $$B$$ trên $$AM$$. Lấy điểm $$Q$$ trên tia đối của tia $$AM$$ sao cho $$AQ = 4MH$$. Gọi $$D$$ là giao điểm của $$AC$$ và $$BQ$$. Chứng minh rằng tâm đường tròn ngoại tiếp tam giác $$ADQ$$ nằm trên đường tròn ngoại tiếp tam giác $$DBC$$.

**Lời giải.** Gọi $$I$$ là tâm của đường tròn ngoại tiếp tam giác $$ADQ$$; $$N, K$$ theo thứ tự là hình chiếu của $$I, C$$ trên $$AM$$.

<figure class="ttt-figure">
  <img src="/public/ttt/182/figures/16-ket-qua-giai-toan-qua-thu-179-fig2.svg" alt="Hình vẽ minh họa Bài 6(179)">
  <figcaption>Hình minh họa Bài 6(179).</figcaption>
</figure>

Ta có $$\triangle MBH = \triangle MCK$$ (g.c.g) và $$NA = NQ$$.

Từ đó, chú ý rằng $$AQ = 4MH;\; NA = NQ$$, suy ra $$BH = CK;\; NH = AK;\; QH = NK$$.

Do đó $$\triangle BNH = \triangle CAK;\; \triangle BQH = \triangle CNK$$.

Điều đó có nghĩa là $$\widehat{N_1} = \widehat{A_1};\; \widehat{Q_1} = \widehat{N_2}$$. (1)

Từ (1) suy ra

$$\widehat{BDC} = \widehat{A_2} + \widehat{Q_1} = \widehat{A_1} + \widehat{N_2} = \widehat{N_1} + \widehat{N_2} = \widehat{BNC}. \quad (2)$$

Từ (1) và (2), chú ý rằng $$ID = IA;\; IN \perp QA$$, suy ra

$$\widehat{BDI} = \widehat{BDC} + \widehat{CDI} = \widehat{BDC} + 90^\circ - \frac{1}{2}\widehat{DIA} = \widehat{N_1} + \widehat{N_2} + 90^\circ - \widehat{Q_1} = \widehat{N_1} + 90^\circ = \widehat{BNI}. \quad (3)$$

Từ (2) và (3) suy ra các tứ giác $$DBCN$$ và $$BDNI$$ nội tiếp.

Vậy tứ giác $$DBCI$$ nội tiếp, suy ra đpcm.

**Nhận xét.** Các bạn sau có lời giải tốt: *Nguyễn Sỹ Huy*, *Vũ Hải Sơn*, THCS Kiến Quốc, Kiến Thụy, **Hải Phòng**.

*Nguyễn Minh Hà*
