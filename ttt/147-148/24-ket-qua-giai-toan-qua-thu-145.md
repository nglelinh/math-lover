---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 145)"
issue: "147-148"
order: 240
pages: "24–26"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung; Hồ Quang Vinh; Nguyễn Anh Dũng; Cao Văn Dũng; Hoàng Trọng Hảo; Nguyễn Minh Hà"
---

**Bài 1(145).** Tìm số dư khi chia $$4^{99}$$ cho 21.

**Lời giải.** *Cách 1.* Xét tổng $$S = 1 + 4 + 4^2 + 4^3 + \dots + 4^{99}$$. Khi đó tổng $$S$$ có 100 số hạng. Mà 100 chia 3 dư 1.

Ta có

$$\begin{aligned}
S &= 1 + (4 + 4^2 + 4^3) + (4^4 + 4^5 + 4^6) + \dots + (4^{97} + 4^{98} + 4^{99}) \\
&= 1 + 21 \cdot 4 + 21 \cdot 4^4 + \dots + 21 \cdot 4^{97}. \quad (1)
\end{aligned}$$

Suy ra $$S$$ chia 21 dư 1.

Mặt khác

$$\begin{aligned}
S &= (1 + 4 + 4^2) + (4^3 + 4^4 + 4^5) + \dots + (4^{96} + 4^{97} + 4^{98}) + 4^{99} \\
&= 21 + 21 \cdot 4^3 + \dots + 21 \cdot 4^{96} + 4^{99}. \quad (2)
\end{aligned}$$

Từ (1) và (2) suy ra $$4^{99}$$ chia 21 dư 1.

*Cách 2.* Ta có $$4^{99} = (4^3)^{33} = 64^{33} = (63 + 1)^{33} = \text{BS}(63) + 1$$.

Vì $$\text{BS}(63) \mathrel{\vdots} 21$$ nên $$4^{99}$$ chia 21 dư 1.

**Nhận xét:** Bài toán này hay và "nhẹ nhàng" nên rất nhiều học sinh tham gia giải và thường sử dụng cách "đồng dư". Cách này ngắn gọn nhưng kiến thức về đồng dư không có trong sách giáo khoa. Cách 1 của đáp án khá thú vị vì chỉ cần kiến thức cơ bản về lũy thừa và một chút "khéo léo" với nhận xét $$21 = 1 + 4 + 4^2$$ là làm được. Từ bài tập này các bạn có thể "sáng tác" nhiều bài tập tương tự.

Các bạn sau có lời giải tốt, trình bày đẹp: *Tô Lê Hải*, 6A, THCS Nguyễn Quang Bích, Tam Nông; *Hoàng Quỳnh Nga*, 7A, THCS Thị trấn II, Yên Lập; *Thạch Nguyễn Ngọc Thảo*, 6A1, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Dương Phước Sang*, 6A; *Trần Thị Phương Anh*, 6D, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Tạ Thị Thu Hoài*, 6A, THCS Lý Tự Trọng, Bình Xuyên, **Vĩnh Phúc**; *Phạm Linh Anh*, 6B, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Vũ Quỳnh Chi*, 7A2, THCS Hồng Bàng, Hồng Bàng, **Hải Phòng**.

*Lưu ý: Một số bạn làm 2 bài trên 1 tờ giấy sẽ gây khó khăn cho việc chấm bài vì mỗi bài có một giáo viên chấm.*

*PHÙNG KIM DUNG*

**Bài 2(145).** Cho tam giác $$ABC$$ vuông cân tại $$A$$. Lấy điểm $$M$$ bên trong tam giác sao cho $$\widehat{MBA} = \widehat{MCB} = 30^\circ$$. Chứng minh rằng $$BM = BA$$.

**Lời giải.** Dựng ra phía ngoài tam giác $$ABC$$ tam giác đều $$ABD$$.

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/ket-qua-giai-toan-qua-thu-145-fig1.svg" alt="Hình vẽ minh họa Bài 2(145): tam giác ABC vuông cân tại A và tam giác đều ABD"/>
  <figcaption>Hình vẽ minh họa Bài 2(145)</figcaption>
</figure>

Vì $$AD = AB = AC$$ nên $$\triangle ACD$$ cân tại $$A$$.

Mà $$\widehat{DAC} = \widehat{DAB} + \widehat{BAC} = 60^\circ + 90^\circ = 150^\circ$$ nên

$$\widehat{ACD} = \frac{180^\circ - 150^\circ}{2} = 15^\circ \Rightarrow \widehat{DCB} = \widehat{ACB} - \widehat{ACD} = 45^\circ - 15^\circ = 30^\circ.$$

Mà $$\widehat{MCB} = 30^\circ \Rightarrow \widehat{DCB} = \widehat{MCB}$$.

Vậy $$D, M, C$$ thẳng hàng.

Suy ra $$\widehat{DMB} = \widehat{MCB} + \widehat{MBC} = 30^\circ + 15^\circ = 45^\circ$$.

Mà $$\widehat{DBM} = \widehat{DBA} + \widehat{ABM} = 60^\circ + 30^\circ = 90^\circ$$ nên $$\triangle DMB$$ vuông cân tại $$B$$.

Dẫn đến $$BM = BD = BA$$ (đpcm).

**Nhận xét.** Số lời giải gửi về tòa soạn khá nhiều, hầu hết đều giải đúng. Các bạn sau có lời giải ngắn gọn: *Tạ Kim Thanh Hiền*, 6A4, THCS Yên Lạc, Yên Lạc; *Nguyễn Minh Hiếu*, 7D, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Nguyễn Hữu Mạnh*, 7A3, THCS Lâm Thao, Lâm Thao; *Đổng Vũ Hải*, 7D, THCS Văn Lang, Việt Trì, **Phú Thọ**; *Đinh Thị Huyền Trang*, 7A, THCS Nam Cao, Lý Nhân, **Hà Nam**; *Đinh Thị Quỳnh Châu*, 7C, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Xuân Kiên*, *Chu Tuấn Nghĩa*, 7C, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Nguyễn Sỹ Huân*, 7/4, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**.

*HỒ QUANG VINH*

**Bài 3(145).** Giải hệ phương trình

$$\begin{cases}
x + y = 1 \quad (1) \\
x^4 + y^4 + x^3 - y^3 = x^2 + y^2. \quad (2)
\end{cases}$$

**Lời giải.** Từ $$x + y = 1$$ ta suy ra

$$\begin{aligned}
x^2 + y^2 &= (x + y)^2 - 2xy = 1 - 2xy; \\
x^4 + y^4 &= (x^2 + y^2)^2 - 2x^2y^2 = (1 - 2xy)^2 - 2x^2y^2 = 1 - 4xy + 2x^2y^2; \\
x^3 - y^3 &= (x - y)(x^2 + y^2 + xy) = (x - y)(1 - xy).
\end{aligned}$$

Thay vào (2) ta được

$$\begin{aligned}
1 - 4xy + 2x^2y^2 + (x - y)(1 - xy) &= 1 - 2xy \\
&\Leftrightarrow -2xy + 2x^2y^2 + (x - y)(1 - xy) = 0 \\
&\Leftrightarrow 2xy(xy - 1) + (x - y)(1 - xy) = 0 \\
&\Leftrightarrow (xy - 1)(2xy - x + y) = 0.
\end{aligned}$$

**TH1.** $$\begin{cases} x + y = 1 \\ xy = 1. \end{cases}$$ Hệ PT này vô nghiệm.

**TH2.** $$\begin{cases} x + y = 1 \\ 2xy - x + y = 0. \end{cases}$$

Suy ra $$y = 1 - x$$ và $$2x(1 - x) - x + 1 - x = 0$$ hay $$2x^2 = 1$$.

Từ đó $$(x; y) = \left(\frac{\sqrt{2}}{2}; 1 - \frac{\sqrt{2}}{2}\right), \left(-\frac{\sqrt{2}}{2}; 1 + \frac{\sqrt{2}}{2}\right)$$.

**Nhận xét.** Đây là bài toán không khó. Phần lớn các bạn làm theo cách này. Có thể giải bài toán bằng cách thay $$y = 1 - x$$ từ (1) vào (2) và biến đổi được phương trình tích $$(x^2 - x + 1)(2x^2 - 1) = 0$$, từ đó suy ra kết quả.

Các bạn sau đây có bài giải tốt: *Trần Thị Thu Huyền*, *Trần Quốc Lập*, 8A3, THCS Lâm Thao, Lâm Thao; *Chu Tuấn Kiệt*, *Phạm Thu Hiền*, 8A2, THCS Hạ Hòa, Hạ Hòa, **Phú Thọ**; *Tạ Kim Thanh Hiền*, 6A4, THCS Yên Lạc, Yên Lạc; *Kim Thị Hồng Lĩnh*, 8E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Đinh Viết Ty*, 8D, THCS Lý Nhật Quang, Đô Lương; *Võ Hùng Tuấn*, *Nguyễn Quang Nam*, 8A, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Đặng Quang Anh*, 8A, THCS Nguyễn Chích, Đông Sơn; *Nguyễn Thị Thảo Linh*, *Nguyễn Văn Hùng*, 8D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**.

Ngoài ra, *có trên 30 bạn lớp 8A, THCS Đức Lý, Lý Nhân*, **Hà Nam** có bài giải tốt. Hoan nghênh phong trào học và tham gia giải bài trên tạp chí Toán Tuổi thơ của các bạn.

*NGUYỄN ANH DŨNG*

**Bài 4(145).** Cho $$a, b$$ là các số thực dương. Chứng minh rằng

$$\sqrt[3]{\frac{a^5 + b^5}{a^2 + b^2}} \ge \frac{a + b}{2}.$$

**Lời giải.** Ta chứng minh $$a^5 + b^5 \ge a^2b^2(a + b)$$.

Thật vậy, xét hiệu

$$\begin{aligned}
a^5 + b^5 - a^2b^2(a + b) &= (a^5 - a^3b^2) + (b^5 - a^2b^3) \\
&= a^3(a^2 - b^2) - b^3(a^2 - b^2) = (a^2 - b^2)(a^3 - b^3) \\
&= (a - b)^2(a + b)(a^2 + ab + b^2) \ge 0.
\end{aligned}$$

Suy ra $$2(a^5 + b^5) \ge a^5 + b^5 + a^2b^2(a + b) = (a^2 + b^2)(a^3 + b^3)$$.

Do đó

$$\frac{a^5 + b^5}{a^2 + b^2} \ge \frac{a^3 + b^3}{2}.$$

Ta chứng minh

$$\sqrt[3]{\frac{a^3 + b^3}{2}} \ge \frac{a + b}{2}. \quad (1)$$

Thật vậy

$$\begin{aligned}
(1) &\Leftrightarrow 4(a^3 + b^3) \ge (a + b)^3 \\
&\Leftrightarrow 4(a + b)(a^2 - ab + b^2) \ge (a + b)^3 \\
&\Leftrightarrow (a + b)(4a^2 - 4ab + 4b^2 - a^2 - 2ab - b^2) \ge 0 \\
&\Leftrightarrow 3(a + b)(a - b)^2 \ge 0 \quad \text{(đúng).}
\end{aligned}$$

Vậy

$$\sqrt[3]{\frac{a^5 + b^5}{a^2 + b^2}} \ge \frac{a + b}{2}.$$

Đẳng thức xảy ra khi $$a = b$$.

**Nhận xét.** Bài toán trên không quá khó nên có nhiều bạn tham gia giải bài. Hầu hết các bạn giải đều đúng. Các bạn sau đây có lời giải đúng và ngắn gọn: *Tạ Lê Ngọc Sáng*, 8A; *Đoàn Ngọc Hiếu*, 9B, THPT chuyên Hà Nội – Amsterdam, Cầu Giấy; *Nguyễn Duy Khương*, 9A9, THCS Giảng Võ, Ba Đình; *Phạm Trường Giang*, *An Năng Quốc*, *Đặng Đức Thành*, *Phan Thành Trung*, 9A4, THCS Ngô Sĩ Liên, Hoàn Kiếm, **Hà Nội**; *Phạm Thu Bắc*, 8A4, THCS Yên Lạc, Yên Lạc; *Tạ Nam Khánh*, 7E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Trần Quốc Lập*, *Nguyễn Hải Dương*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Ngô Thị Ngọc Ánh*, 8A, THCS Cao Xuân Huy, Diễn Châu; *Trần Hữu Đức Mạnh*, 8A, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Hà Thị Minh Thủy*, 9A3, THCS Trần Đăng Ninh, TP. Nam Định, **Nam Định**; *Nguyễn Đình Công*, 9A, THCS Yên Phong, Yên Phong; *Nguyễn Công Vinh*, 9A5, THCS Trần Đăng Ninh, TP. Bắc Ninh, **Bắc Ninh**; *Đinh Thị Hồng Nhung*, 9A1, THCS Lê Danh Phương, Hưng Hà, **Thái Bình**; *Nguyễn Lê Kim Chi*, 9A1, Thực nghiệm Giáo dục Phổ thông Tây Ninh, **Tây Ninh**.

*CAO VĂN DŨNG*

**Bài 5(145).** Cho $$A$$ là tập hợp gồm 5 phần tử là những số nguyên. Kí hiệu $$S = \{x + y \mid x, y \in A\}$$. Biết rằng $$S$$ có 9 phần tử. Chứng minh rằng tổng các phần tử của $$A$$ chia hết cho 5.

**Lời giải.** Giả sử $$A = \{a, b, c, d, e\}$$, với $$a, b, c, d, e$$ là những số nguyên và $$a < b < c < d < e$$.

Ta thấy 9 phần tử phân biệt sau thuộc $$S$$:

$$2a < a + b < 2b < b + c < 2c < c + d < 2d < d + e < 2e.$$

Theo giả thiết thì $$S$$ chỉ có đúng 9 phần tử. Suy ra mọi tổng $$x + y$$ (với $$x, y \in A$$) còn lại đều bằng với một trong 9 số trên.

Xét $$a + c$$, ta có $$a + b < a + c < b + c$$.

Suy ra $$a + c = 2b$$.

Tương tự $$b + d = 2c$$, $$c + e = 2d$$.

Đặt $$b - a = k$$, với $$k \in \mathbb{Z}$$. Ta suy ra $$b = a + k$$, $$c = a + 2k$$, $$d = a + 3k$$, $$e = a + 4k$$.

Do đó $$a + b + c + d + e = 5a + 10k$$, chia hết cho 5 (đpcm).

**Nhận xét.** Một số bạn do không đọc kĩ đề bài nên đã không xét các phần tử $$x + x$$ (với $$x \in A$$) của $$S$$. Một số bạn khác tuy hiểu đề bài nhưng đã không chọn đúng 9 phần tử phân biệt ban đầu của $$S$$ (chọn phần tử có thể bằng nhau).

Ta hoàn toàn có thể chứng minh với $$b = a + k$$, $$c = a + 2k$$, $$d = a + 3k$$, $$e = a + 4k$$ thì $$S$$ có đúng 9 phần tử.

Tiếc là không bạn nào giải trọn vẹn bài toán này.

*HOÀNG TRỌNG HẢO*

**Bài 6(145).** Cho tam giác $$ABC$$. Trên cạnh $$AB$$ lấy hai điểm $$D, E$$ sao cho $$AD = BE$$ và $$D$$ nằm giữa $$A, E$$. Đường thẳng qua $$E$$ song song với $$AC$$ cắt $$CB$$ và $$CD$$ tương ứng tại $$M, N$$. Chứng minh rằng

$$\frac{ME}{MN} = \left(\frac{CD}{CN}\right)^2.$$

**Lời giải.** Lấy $$F$$ thuộc $$CD$$ sao cho $$EF \parallel BC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/ket-qua-giai-toan-qua-thu-145-fig2.svg" alt="Hình vẽ minh họa Bài 6(145): tam giác ABC với các điểm D, E, M, N, F"/>
  <figcaption>Hình vẽ minh họa Bài 6(145)</figcaption>
</figure>

Ta thấy

$$\begin{aligned}
\frac{ME}{MN} &= \frac{CF}{CN} \quad (\text{vì } EF \parallel MC) \\
&= \frac{CF}{CD} \cdot \frac{CD}{CN} = \frac{BE}{BD} \cdot \frac{CD}{CN} \quad (\text{vì } EF \parallel BC) \\
&= \frac{AD}{AE} \cdot \frac{CD}{CN} \quad (\text{vì } BE = AD, \, BD = AE) \\
&= \frac{CD}{CN} \cdot \frac{CD}{CN} \quad (\text{vì } AC \parallel EN) \\
&= \left(\frac{CD}{CN}\right)^2 \quad \text{(đpcm).}
\end{aligned}$$

**Nhận xét.** Bài toán này có nhiều bạn tham gia giải. Xin nêu tên một số bạn có lời giải tốt: *Nguyễn Kim Ngân*, *Lê Đức Anh*, 8A1, THCS và THPT Hai Bà Trưng, TX. Phúc Yên, **Vĩnh Phúc**; *Nguyễn Thị Viên*, 9A1; *Nguyễn Thế Hòa*, *Nguyễn Minh Trang*, 8A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Trần Quốc Lập*, *Trần Mạnh Cường*, *Nguyễn Hải Dương*, *Nguyễn Thảo Chi*, *Hoàng Thị Hồng Ngát*, 8A3, THCS Lâm Thao, Lâm Thao; *Hoàng Thế Khôi*, 8B, THCS Thanh Hà, Thanh Ba, **Phú Thọ**; *Nguyễn Thị Thảo Linh*, *Trần Như Quỳnh*, 8D, THCS Nhữ Bá Sỹ, Hoằng Hóa; *Đặng Quang Anh*, 8A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**.

*NGUYỄN MINH HÀ*

### ĐƯỢC THƯỞNG KÌ NÀY — Thi giải toán qua thư

*Trần Quốc Lập*, *Nguyễn Hải Dương*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Thị Thảo Linh*, 8D, THCS Nhữ Bá Sỹ, Hoằng Hóa; *Đặng Quang Anh*, 8A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**.
