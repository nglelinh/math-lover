---
layout: ttt_article
title: "Kết quả: Giải toán qua thư (TTT2 số 187)"
slug: "16-ket-qua-giai-toan-qua-thu"
section: "Kết quả giải toán qua thư"
author: "Phùng Kim Dung & TTT"
issue: 190
month: 12
year: 2018
magazine_pages: "16–20"
lang: vi
permalink: /ttt/190/16-ket-qua-giai-toan-qua-thu/
---

**Bài 1(187).** Cho $$A = \dfrac{1}{1!} + \dfrac{1}{2!} + \dfrac{1}{3!} + \ldots + \dfrac{1}{2018!}$$. Hãy so sánh $$A$$ với $$\dfrac{2017}{1152}$$. (Kí hiệu $$n! = 1 \cdot 2 \cdot 3 \cdots n$$)

**Lời giải.** Ta có

$$
\begin{aligned}
A &< 1 + \dfrac{1}{2} + \dfrac{1}{1 \cdot 2 \cdot 3} + \dfrac{1}{2 \cdot 3 \cdot 4} + \dfrac{1}{3 \cdot 4 \cdot 5} + \ldots \\
&\quad {}+ \dfrac{1}{2015 \cdot 2016 \cdot 2017} + \dfrac{1}{2016 \cdot 2017 \cdot 2018}.
\end{aligned}
$$

Ta lại có

$$
\begin{aligned}
\dfrac{1}{1 \cdot 2 \cdot 3} &= \dfrac{1}{2} \cdot \left(\dfrac{1}{1 \cdot 2} - \dfrac{1}{2 \cdot 3}\right); \\[6pt]
\dfrac{1}{2 \cdot 3 \cdot 4} &= \dfrac{1}{2} \cdot \left(\dfrac{1}{2 \cdot 3} - \dfrac{1}{3 \cdot 4}\right); \\[6pt]
&\ \ \vdots \\[6pt]
\dfrac{1}{2016 \cdot 2017 \cdot 2018} &= \dfrac{1}{2} \cdot \left(\dfrac{1}{2016 \cdot 2017} - \dfrac{1}{2017 \cdot 2018}\right).
\end{aligned}
$$

Suy ra

$$
\begin{aligned}
A &< 1 + \dfrac{1}{2} + \dfrac{1}{2} \cdot \left(\dfrac{1}{1 \cdot 2} - \dfrac{1}{2017 \cdot 2018}\right) \\
&< 1 + \dfrac{1}{2} + \dfrac{1}{2} \cdot \dfrac{1}{1 \cdot 2} = \dfrac{7}{4} < \dfrac{2017}{1152}.
\end{aligned}
$$

Vậy $$A < \dfrac{2017}{1152}$$.

**Nhận xét.** Các bạn sau có lời giải đúng: *Lê Văn Quang Hiếu*, *Nguyễn Hằng Nga*, 6D, *Nguyễn Thị Ngân*, 7B, THCS Lý Nhật Quang, Đô Lương; *Hồ Phương Lê*, 6A, THCS Hồ Xuân Hương, Quỳnh Lưu, **Nghệ An**; *Đỗ Ngọc Tiến*, *Nguyễn Trung Kiên*, *Nguyễn Thị Trường Giang*, *Vũ Minh Đức*, *Dương Nguyên Khánh*, *Vũ Đức Huy*, *Nguyễn Trung Dũng*, 6A3, THCS Lâm Thao, Lâm Thao; *Đào Ánh Nguyệt*, *Phùng Thị Mai Hoa*, 6A, *Nguyễn Trung Hậu*, *Ma Hoàng Vũ*, *Lê Bảo Lâm*, 6B, *Nguyễn Kim Anh*, *Trần Quý Vương*, 6D, THCS Hùng Vương, TX. Phú Thọ; *Vũ Đức Đạt*, 6C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Tập thể lớp 6E*, THCS Hùng Vương, TX. Phú Thọ, **Phú Thọ**; *Tập thể lớp 7C*, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

<p class="ttt-author">PHÙNG KIM DUNG</p>

**Bài 2(187).** Có hai hộp đựng lần lượt $$100$$ viên bi và $$123$$ viên bi. Hai bạn Hồng và Hà tham gia trò chơi bốc bi như sau: Mỗi người đến lượt mình được bốc một số viên bi tùy ý ở trong một hộp. Ai bốc được viên bi cuối cùng là người thắng cuộc. Hồng là người bốc trước. Hãy chỉ ra cách chơi để Hồng luôn là người thắng cuộc.

**Lời giải.** Khi kết thúc trò chơi thì cả hai hộp đều không còn bi. Để thắng cuộc thì lượt cuối cùng Hồng phải bốc hết số bi trong một hộp, và phải đảm bảo khi đó hộp của Hà cũng đã hết bi.

Từ đó cách chơi để Hồng thắng là phải làm cho số bi ở hai hộp bằng nhau và mỗi khi Hà bốc bao nhiêu viên ở một hộp thì Hồng sẽ bốc bấy nhiêu viên ở hộp còn lại. Để làm được như vậy và tránh bị Hà chiếm lấy cơ hội, lượt đầu tiên buộc Hồng phải bốc $$23$$ viên bi ở hộp chứa $$123$$ viên bi để đảm bảo hai hộp lúc này có số bi bằng nhau (cùng là $$100$$ viên).

Nếu Hồng không bốc theo cách trên, thì Hà hoàn toàn có cơ hội làm cho số bi ở hai hộp bằng nhau trước Hồng, và khi đó Hà trở thành người thắng cuộc.

Vậy cách bốc bi để Hồng chắc chắn thắng là duy nhất.

*Tổng quát:* Nếu hai hộp ban đầu có số bi khác nhau thì người bốc trước sẽ luôn thắng nếu lượt đầu tiên bốc ở hộp nhiều hơn số bi chênh lệch giữa hai hộp. Nếu hai hộp ban đầu có số bi bằng nhau thì người bốc sau luôn thắng nếu bốc số bi bằng với số bi của người bốc trước mình.

**Nhận xét.** Nhiều bạn nhầm lẫn số bi cần bốc của Hồng phải là số chẵn vì $$100$$ là số chẵn, cách làm này không đúng vì như đã chứng minh ở trên, cách để Hồng chắc chắn thắng là duy nhất. Các bạn sau có lời giải chính xác, mạch lạc: *Nguyễn Văn Bảo Châu*, 7/5, THCS-THPT Nguyễn Khuyến, **Đà Nẵng**; *Đinh Xuân Linh*, 6A, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Tập thể lớp 6A, Tập thể lớp 7C*, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**.

*Bùi Mạnh Tùng*

**Bài 3(187).** Tìm các số nguyên tố $$a, b, c$$ thỏa mãn $$a^2 + 5ab + b^2 = 7^c$$.

*Lời giải.* Ta có

$$a^2 + 5ab + b^2 = (a - b)^2 + 7ab = 7^c. \quad (1)$$

Vì $$c$$ là số nguyên tố nên $$c \ge 2$$.

Suy ra $$7^c \vdots 7$$. $$(2)$$

Ta lại có $$7ab \vdots 7$$. $$(3)$$

Từ $$(1), (2), (3)$$ suy ra $$(a - b)^2 \vdots 7$$

$$\Rightarrow a - b \vdots 7 \text{ (vì } 7 \text{ là số nguyên tố)}.$$

Do đó $$(a - b)^2 \vdots 7^2$$. $$(4)$$

Mặt khác $$c \ge 2 \Rightarrow 7^c \vdots 7^2$$. $$(5)$$

Từ $$(1), (4)$$ và $$(5)$$ suy ra $$7ab \vdots 7^2 \Rightarrow ab \vdots 7$$.

Suy ra $$a \vdots 7$$ hoặc $$b \vdots 7$$.

- TH1. $$a \vdots 7$$, từ $$(1)$$ suy ra $$b \vdots 7$$.
- TH2. $$b \vdots 7$$, từ $$(1)$$ suy ra $$a \vdots 7$$.

Do đó cả $$a$$ và $$b$$ đều chia hết cho $$7$$.

Vì $$a, b$$ là các số nguyên tố nên $$a = b = 7$$.

Thay $$a = b = 7$$ vào $$(1)$$ ta được $$c = 3$$ (thỏa mãn $$c$$ là số nguyên tố).

Vậy $$a = b = 7, \, c = 3$$.

**Nhận xét.** Các bạn sau có lời giải đúng, trình bày sạch đẹp: *Nguyễn Xuân Bách, Đào Đình Đức, Nguyễn Hà Tự Linh, Bùi Gia Huy*, 7A1, THCS Giảng Võ, Ba Đình, **Hà Nội**; *Nguyễn Thái Phương Thảo, Lê Anh Tuấn, Đoàn Minh Đức, Trần Gia Huy, Nguyễn Thị Mai Hiền, Lê Văn Minh*, 7C, *Phạm Ngọc Huỳnh, Đậu Mai Phương, Võ Huyền Diệu*, 6A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Đinh Xuân Linh*, 7A, *Nguyễn Gia Bảo*, 6B, *Ngô Thị An Bình*, 7E, THCS Đặng Thai Mai, TP. Vinh; *Nguyễn Thị Khánh Linh, Dương Đức Thắng, Trần Thị Hào, Nguyễn Liên Công, Trần Hồng Minh, Hoàng Đình Đức, Trương Đình Khải*, 7C, *Nguyễn Thị Ngân, Lê Đức Đại Thành*, 7B, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Văn Bảo Châu*, 7/5, THCS-THPT Nguyễn Khuyến, **Đà Nẵng**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Tạ Kim Nam Tuấn*, 7A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Trung Dũng, Nguyễn Tiến Dũng, Nguyễn Trung Kiên, Quản Tiến Anh, Đỗ Ngọc Tiến, Nguyễn Ngọc Anh, Vũ Đức Huy, Nguyễn Thị Trà Giang, Dương Nguyên Khánh*, 6A3, THCS Lâm Thao, Lâm Thao; *Lê Phan Ngọc Tân, Đào Ánh Nguyệt, Nguyễn Yến Nhi*, 6A, *Ma Hoàng Vũ*, 6B, THCS Hùng Vương, TX. Phú Thọ, **Phú Thọ**; *Tập thể lớp 6D*, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Tập thể lớp 6E*, THCS Hùng Vương, TX. Phú Thọ, **Phú Thọ**.

*Trịnh Hoài Dương*

**Bài 4(187).** Cho tam giác đều $$ABC$$, lấy điểm $$M$$ nằm trong tam giác $$ABC$$ sao cho $$MA : MB : MC = 3 : 4 : 5$$. Kẻ $$AH$$ vuông góc với $$BM$$ tại $$H$$. Tính tỉ số $$\frac{AH}{CM}$$.

*Lời giải.* Đặt $$MA = 3k, \, MB = 4k, \, MC = 5k$$ ($$k > 0$$). Dựng tam giác đều $$AMN$$ ($$N$$ thuộc nửa mặt phẳng bờ $$AB$$ không chứa $$C$$).

Ta có $$AM = AN$$, $$\widehat{NAB} = \widehat{MAC} \; (= 60^\circ - \widehat{MAB})$$, $$AB = AC$$.

<figure class="ttt-figure"><img src="/public/ttt/190/figures/p18-fig1.svg" alt="Tam giác đều ABC, điểm M trong tam giác, tam giác đều AMN và đường cao AH vuông góc BM"><figcaption>Hình minh họa Bài 4(187): Dựng tam giác đều \(AMN\) và gọi \(P\) là trung điểm của \(AM\).</figcaption></figure>

Suy ra $$\triangle ANB = \triangle AMC$$ (c.g.c)

$$\Rightarrow NB = MC = 5k.$$

Ta lại có $$MN = AM = 3k$$ nên $$NB^2 = MN^2 + MB^2$$.

Theo định lí Pythagoras đảo thì $$\triangle MNB$$ là tam giác vuông tại $$M$$.

Vì $$\widehat{AMN} = 60^\circ$$ nên $$\widehat{AMH} = 30^\circ$$.

Gọi $$P$$ là trung điểm của $$AM$$

$$\Rightarrow \triangle PMH \text{ cân tại } P$$

$$\Rightarrow \widehat{PMH} = \widehat{PHM} = 30^\circ \Rightarrow \widehat{AHP} = 60^\circ = \widehat{PAH}.$$

Do đó $$\triangle PAH$$ là tam giác đều

$$\Rightarrow AH = AP = \frac{1}{2}AM = \frac{3k}{2} \Rightarrow \frac{AH}{CM} = \frac{\dfrac{3k}{2}}{5k} = \frac{3}{10}.$$

**Nhận xét.** Các bạn sau có lời giải ngắn gọn, chính xác: *Chử Lê Phương Linh*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Hoàng Thế Hiếu*, 7C, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Đoàn Minh Đức*, 6A, *Lê Anh Tuấn, Lê Văn Minh, Trần Thị Đan Lê, Trần Gia Huy*, 7C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Văn Bảo Châu*, 7/5, THCS Nguyễn Khuyến, **Đà Nẵng**.

*Hồ Quang Vinh*

**Bài 5(187).** Cho số nguyên tố lẻ $$p$$ và các số nguyên dương $$a, b, c, d$$ phân biệt nhỏ hơn $$p$$ thỏa mãn $$a^2 + b^2$$ và $$c^2 + d^2$$ đều chia hết cho $$p$$. Chứng minh rằng trong hai số $$ac + bd$$ và $$ad + bc$$ có đúng một số chia hết cho $$p$$.

*Lời giải.* Ta có

$$(ac + bd)(ad + bc) = cd(a^2 + b^2) + ab(c^2 + d^2).$$

Vì $$a^2 + b^2$$ và $$c^2 + d^2$$ đều chia hết cho $$p$$ nên $$(ac + bd)(ad + bc)$$ chia hết cho $$p$$. $$(1)$$

Giả sử $$ac + bd$$ và $$ad + bc$$ đều chia hết cho $$p$$

$$\Rightarrow ac + bd + ad + bc = (a + b)(c + d) \vdots p.$$

Suy ra trong hai số $$a + b$$ và $$c + d$$ phải có ít nhất một số chia hết cho $$p$$.

Không mất tổng quát giả sử $$a + b \vdots p$$.

Suy ra $$2ab = (a + b)^2 - (a^2 + b^2) \vdots p$$ (vô lí vì $$2, a, b$$ đều nhỏ hơn $$p$$ và $$p$$ là số nguyên tố).

Do đó điều giả sử là sai, tức là cả hai số $$ac + bd$$ và $$ad + bc$$ không đồng thời chia hết cho $$p$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra chỉ có một trong hai số $$ac + bd$$ hoặc $$ad + bc$$ chia hết cho $$p$$.

**Nhận xét.** Để chứng minh chỉ có một trong hai số $$x, y$$ chia hết cho số nguyên tố $$p$$, ta thường chứng minh hai ý sau:

- Có ít nhất một số chia hết cho $$p$$ (thông qua việc chứng minh tích $$xy \vdots p$$).
- Cả hai số không thể cùng chia hết cho $$p$$ (thông qua xét tổng $$x + y$$ kết hợp phép phản chứng).

Các bạn sau có bài giải tốt, trình bày rõ ràng: *Nguyễn Thị Quỳnh Chi*, 9A1, THCS Yên Phong, Yên Phong; *Nguyễn Minh Hiển*, 9A1, THCS Nguyễn Đăng Đạo, TP. Bắc Ninh; *Nguyễn Minh Ngọc*, 9A, THCS Lê Văn Thịnh, Gia Bình, **Bắc Ninh**; *Lê Duy Anh, Cao Kỳ Anh, Đinh Mai Chi, Trịnh Hoàng Hải, Dương Hồng Lân, Trần Hằng Linh, Đỗ Hoàng Nhật Nam, Dương Hồng Sơn, Nguyễn Quang Thái, Nguyễn Lương Uy*, 8C1, THCS Archimedes Academy, **Hà Nội**; *Phan Anh Đức, Dương Đức Huy, Nguyễn Quang Minh, Trần Đào Tuấn Vũ*, 8A, *Trần Ngọc Khiêm*, 9B, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Hồng Thanh Lâm*, 9E, *Nguyễn Trung Luân*, 9D, THCS Đặng Thai Mai, TP. Vinh; *Nguyễn Thiên Phúc Anh, Lê Thanh Nguyên, Nguyễn Thanh Nguyên*, 9B, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Ngọc Anh, Nguyễn Trung Dũng, Vũ Minh Đức, Nguyễn Thị Trà Giang, Đỗ Ngọc Tiến*, 6A3, *Trần Thị Yến Khanh*, 8A3, *Nguyễn Công Hùng*, 9A3, THCS Lâm Thao, Lâm Thao; *Nguyễn Bá Hoàng*, 8E, *Lương Tùng Lâm, Trần Hoàng Ngọc Minh*, 9H, *Trương Ngọc Tâm*, 9D, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Nguyễn Trọng Tâm*, 9D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Tạ Kim Nam Tuấn*, 7A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**.

*Võ Quốc Bá Cẩn*

**Bài 6(187).** Giải hệ phương trình

$$\begin{cases} x^4 + y^2 + 11 = 6x^2 + 4y \\ x^2 y + x^2 = 16. \end{cases}$$

*Lời giải.* Hệ phương trình đã cho tương đương với

$$\begin{cases} (x^4 - 6x^2 + 9) + (y^2 - 4y + 4) = 2 \\ x^2(y + 1) = 16 \end{cases} \Leftrightarrow \begin{cases} (x^2 - 3)^2 + (y - 2)^2 = 2 \\ x^2(y + 1) = 16. \end{cases}$$

Đặt $$a = x^2 - 3, \, b = y - 2$$ ($$a \ge -3$$).

Ta được hệ phương trình

$$\begin{cases} a^2 + b^2 = 2 \\ (a + 3)(b + 3) = 16. \quad (1) \end{cases}$$

$$\Rightarrow 2 + 16 \cdot 2 = a^2 + b^2 + 2(ab + 3(a + b) + 9)$$

$$\Leftrightarrow (a + b + 3)^2 = 25 = (\pm 5)^2.$$

- TH1. $$a + b + 3 = 5 \Rightarrow a + b = 2$$, kết hợp với $$(1)$$ ta có

$$16 = ab + 3(a + b) + 9 = ab + 6 + 9 \Rightarrow ab = 1 \Rightarrow (a - b)^2 = (a + b)^2 - 4ab = 0$$

$$\Rightarrow a = b = 1 \text{ (loại } a = b = -1 \text{ do } a + b = 2\text{)}.$$

Suy ra $$x = \pm 2$$ và $$y = 3$$.

- TH2. $$a + b + 3 = -5 \Rightarrow a + b = -8$$, kết hợp với $$(1)$$ ta có

$$16 = ab + 3(a + b) + 9 = ab - 24 + 9 \Rightarrow ab = 31 \Rightarrow (a - b)^2 = (a + b)^2 - 4ab = -60 < 0 \text{ (loại)}.$$

Vậy hệ phương trình có nghiệm $$(x; y) = (-2; 3), \, (2; 3)$$.

**Nhận xét.** Hệ phương trình trên thuộc phần "Ứng dụng phân tích đa thức thành nhân tử" trong giải hệ phương trình. Cách giải trên ngắn gọn nhờ đặt ẩn phụ $$a, b$$ phù hợp. Các bạn sau có lời giải tốt: *Tạ Kim Nam Tuấn*, 7A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Trần Thị Yến Khanh*, 8A3, THCS Lâm Thao; Lâm Thao, *Nguyễn Bá Hoàng, Hà Như Nguyệt*, 8E, *Lương Minh Hiếu, Hán Vũ Long, Trần Anh Vũ*, 8C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Cao Kỳ Anh, Đinh Mai Chi, Trần Hằng Linh, Phạm Khôi Nguyên, Dương Hồng Sơn, Nguyễn Lương Uy*, 8C1, THCS Archimedes Academy, **Hà Nội**; *Nguyễn Tuấn Dương*, 8C5, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**; *Lê Đức Chính*, 8B, THCS Nhữ Bá Sỹ, Thị trấn Bút Sơn, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Lê Thùy Dung*, 8A, THCS Hoàng Xuân Hãn, Thị trấn Đức Thọ, **Hà Tĩnh**; *Nguyễn Trung Luân*, 9D, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**.

*Nguyễn Minh Đức*

**Bài 7(187).** Cho $$a, b, c$$ là các số thực dương thỏa mãn điều kiện $$abc = 1$$. Chứng minh rằng

$$\frac{a}{a^3 + a + 1} + \frac{b}{b^3 + b + 1} + \frac{c}{c^3 + c + 1} \le 1.$$

*Lời giải.* Với mọi số thực dương $$x$$, ta có

$$x^3 + 1 + x = (x + 1)(x^2 + 1 - x) + x \ge (x + 1)(2x - x) + x = x^2 + 2x.$$

Do đó $$\frac{x}{x^3 + x + 1} \le \frac{x}{x^2 + 2x} = \frac{1}{x + 2}$$.

Đẳng thức xảy ra khi $$x = 1$$.

Suy ra

$$\frac{a}{a^3 + a + 1} + \frac{b}{b^3 + b + 1} + \frac{c}{c^3 + c + 1} \le \frac{1}{a + 2} + \frac{1}{b + 2} + \frac{1}{c + 2}.$$

Ta sẽ chứng minh bất đẳng thức

$$\frac{1}{a + 2} + \frac{1}{b + 2} + \frac{1}{c + 2} \le 1. \quad (1)$$

Bất đẳng thức $$(1)$$ tương đương với

$$(a + 2)(b + 2) + (b + 2)(c + 2) + (c + 2)(a + 2) \le (a + 2)(b + 2)(c + 2)$$

$$\Leftrightarrow 3 \le ab + bc + ca.$$

Áp dụng bất đẳng thức AM–GM ta có

$$ab + bc + ca \ge 3\sqrt[3]{ab \cdot bc \cdot ca} = 3.$$

Vậy bất đẳng thức $$(1)$$ đúng. Suy ra đpcm.

Đẳng thức xảy ra khi $$a = b = c = 1$$.

**Nhận xét.** Các bạn sau có lời giải đúng và ngắn gọn: *Cao Kỳ Anh, Đinh Mai Chi, Dương Hồng Lân, Nguyễn Hoàng Minh Đức*, 8C1, THCS Archimedes Academy, **Hà Nội**; *Lê Văn Mạnh, Lê Văn Quang Trung*, 9B, *Nguyễn Văn Hoàng Minh*, 9D, THCS Lý Nhật Quang, Đô Lương; *Trần Thiên Ngân*, 8A, THCS Cao Xuân Huy, Diễn Châu, **Nghệ An**; *Phan Thành Tín*, 9C, THCS Nam Hồng, Hồng Lĩnh; *Trần Ngọc Khiêm*, 9B, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Lê Đức Anh*, 9D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Thị Quỳnh Chi*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Trần Thị Yến Khanh*, 8A3, THCS Lâm Thao, Lâm Thao; *Nguyễn Bá Hoàng*, 8E, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**.

*Cao Văn Dũng*

**Bài 8(187).** Cho tam giác $$ABC$$ và $$N$$ là trung điểm của cạnh $$AC$$. Trên cạnh $$BC$$ lấy điểm $$M$$ sao cho $$MC = 2MB$$. Vẽ đường tròn $$(O)$$ đi qua $$A$$ và tiếp xúc với $$NB$$ tại $$N$$. Gọi $$D$$ là giao điểm của tia $$AM$$ với đường tròn $$(O)$$. Tia $$BD$$ cắt đoạn thẳng $$AN$$ tại $$P$$, tia $$ND$$ cắt đoạn thẳng $$AB$$ tại $$Q$$. Gọi $$I$$ là giao điểm của các đoạn thẳng $$AD$$ và $$PQ$$. Chứng minh rằng $$IP = IQ$$.

*Lời giải.*

<figure class="ttt-figure"><img src="/public/ttt/190/figures/p20-fig1.svg" alt="Tam giác ABC với đường tròn (O) đi qua A và tiếp xúc BN tại N, các điểm M, R, D, P, Q, I, K"><figcaption>Hình minh họa Bài 8(187): Gọi \(R\) là trung điểm của \(MC\), \(K\) là giao điểm của \(AM\) và \(BN\).</figcaption></figure>

Gọi $$R$$ là trung điểm của $$MC$$, $$K$$ là giao điểm của $$AM$$ và $$BN$$.

Vì $$MC = 2MB$$ nên $$MB = MR = RC$$ và $$M, R$$ lần lượt là trung điểm của $$BR, MC$$.

Suy ra $$NR$$ là đường trung bình của $$\triangle AMC$$

$$\Rightarrow NR \parallel KM.$$

Trong $$\triangle BNR$$ có $$KM \parallel NR$$ và $$M$$ là trung điểm của $$BR$$, suy ra $$K$$ là trung điểm của $$BN$$.

Do đó $$KN = KB$$.

Ta có $$\widehat{DNK} = \frac{1}{2}\operatorname{sđ}\overset{\frown}{DN} = \widehat{DAN}$$.

Suy ra $$\triangle DNK \sim \triangle NAK$$ (g.g)

$$\Rightarrow \frac{KN}{KA} = \frac{KD}{KN} \Leftrightarrow KN^2 = KD \cdot KA.$$

Do đó $$KB^2 = KN^2 = KD \cdot KA$$.

Suy ra $$\frac{KB}{KD} = \frac{KA}{KB} \Rightarrow \triangle KBA \sim \triangle KDB$$ (c.g.c)

$$\Rightarrow \widehat{ABK} = \widehat{BDK}. \quad (1)$$

Ta lại có $$\triangle DNK \sim \triangle NAK \Rightarrow \widehat{NDK} = \widehat{ANK}$$. $$(2)$$

Từ $$(1), (2)$$ suy ra

$$\widehat{BDK} + \widehat{NDK} = \widehat{ABK} + \widehat{ANK} = 180^\circ - \widehat{PAQ}$$

$$\Rightarrow \widehat{QDP} = \widehat{BDN} = 180^\circ - \widehat{PAQ}.$$

Suy ra tứ giác $$APDQ$$ nội tiếp một đường tròn

$$\Rightarrow \widehat{ABK} = \widehat{BDK} = \widehat{ADP} = \widehat{AQP}.$$

Mà $$\widehat{ABK}$$ và $$\widehat{AQP}$$ là hai góc ở vị trí đồng vị nên $$PQ \parallel BN$$.

Áp dụng định lí Thales vào các tam giác $$ABK$$ và $$ANK$$ ta được

$$\frac{IQ}{KB} = \frac{AI}{AK} = \frac{IP}{KN}.$$

Suy ra $$IP = IQ$$ (do $$KB = KN$$).

**Nhận xét.** Đa số các bạn giải bài theo cách trên nhưng một số bạn trình bày còn chưa gọn. Các bạn sau có lời giải tốt: *Nguyễn Công Hùng*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Thanh Nguyên, Nguyễn Huy Hoàng, Lê Văn Mạnh, Nguyễn Thiên Phúc Anh, Lê Hải Phong, Nguyễn Đức Bảo Hoàng, Lê Văn Quang Trung, Lê Quang Huy*, 9B, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Ngọc Phước*, 9G, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Lê Đức Anh, Nguyễn Trọng Tâm*, 9D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Minh Hiển*, 9D, THCS Nguyễn Đăng Đạo, TP. Bắc Ninh; *Nguyễn Tất Đạt*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**.

*Trần Quang Hùng*
