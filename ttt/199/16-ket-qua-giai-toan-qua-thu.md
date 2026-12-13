---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 196)"
issue: "199"
order: 160
pages: "16"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung"
---

## Bài 1 (196)

**Đề bài.** Lúc $$7$$ giờ sáng, bến xe A tiếp nhận $$27720$$ hành khách trở về nhà nghỉ Lễ.

Sau một giờ, $$\dfrac{1}{2}$$ số hành khách đã rời bến.

Sau một giờ tiếp theo, $$\dfrac{1}{3}$$ số hành khách còn lại rời bến. Sau một giờ nữa, $$\dfrac{1}{4}$$ số hành khách còn lại rời bến, ... và quá trình này tiếp tục cho tới khi bến xe đóng cửa. Biết rằng đến giờ đóng cửa, vẫn còn $$2310$$ hành khách chưa được lên xe. Hỏi bến xe A đóng cửa lúc mấy giờ?

**Lời giải.** So với số hành khách lúc ban đầu, sau một giờ, còn lại

$$
1 - \frac{1}{2} = \frac{1}{2} \text{ (số hành khách)}.
$$

Sau hai giờ, còn lại

$$
\frac{1}{2} \cdot \left(1 - \frac{1}{3}\right) = \frac{1}{2} \cdot \frac{2}{3} = \frac{1}{3} \text{ (số hành khách)}.
$$

Sau ba giờ, còn lại

$$
\frac{1}{3} \cdot \left(1 - \frac{1}{4}\right) = \frac{1}{3} \cdot \frac{3}{4} = \frac{1}{4} \text{ (số hành khách)}.
$$

...

Cứ như vậy, sau $$n$$ giờ sẽ còn lại

$$
\frac{1}{n}\left(1 - \frac{1}{n + 1}\right) = \frac{1}{n + 1} \text{ (số hành khách)}.
$$

Tới giờ đóng cửa, số hành khách còn lại bằng

$$
\frac{1}{n + 1} = \frac{2310}{27720} = \frac{1}{12} \text{ số hành khách ban đầu}.
$$

Vì vậy bến xe sẽ đóng cửa sau $$11$$ giờ kể từ lúc mở cửa, giờ đóng cửa của bến xe là $$7 + 11 = 18$$ giờ.

**Nhận xét.** Đây là một bài toán số học hay nên có nhiều bạn tham gia giải, nhưng có một vài bạn tính nhầm và suy luận chưa thật chính xác. Các bạn sau có lời giải tốt: *Nguyễn Duy Anh*, 6A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Vũ Minh Nguyệt*, 7E, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Phan Hữu Cường*, 6B, *Ngô Thị An Bình*, 7E, THCS Đặng Thai Mai, TP. Vinh; *Nguyễn Sĩ Bách*, 6A, *Nguyễn Công An*, 7C, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**.

*PHÙNG KIM DUNG*

## Bài 2 (196)

**Đề bài.** Tính

$$
\begin{aligned}
M &= \left(\frac{1}{1^2} + \frac{1}{2^2} + \frac{1}{3^2} + \dots + \frac{1}{2019^2}\right) \times \left(\frac{1}{2^2} + \frac{1}{3^2} + \frac{1}{4^2} + \dots + \frac{1}{2020^2}\right) \\
&\quad - \left(\frac{1}{1^2} + \frac{1}{2^2} + \frac{1}{3^2} + \dots + \frac{1}{2020^2}\right) \times \left(\frac{1}{2^2} + \frac{1}{3^2} + \frac{1}{4^2} + \dots + \frac{1}{2019^2}\right).
\end{aligned}
$$

**Lời giải.** Đặt $$a = \dfrac{1}{2^2} + \dfrac{1}{3^2} + \dots + \dfrac{1}{2019^2}$$ và $$b = \dfrac{1}{2^2} + \dfrac{1}{3^2} + \dots + \dfrac{1}{2020^2}$$.

Ta có

$$
M = (1 + a)b - (1 + b)a = b - a = \frac{1}{2020^2} = \frac{1}{4080400}.
$$

**Nhận xét.** Các bạn sau có lời giải ngắn gọn và chính xác: *Quách Thị Thanh Huyền*, 6A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Đoàn Khánh Duy*, 6B, THCS Hùng Vương, TX. Phú Thọ, **Phú Thọ**; *Trương Ngọc Thu Trang*, 6D, *Nguyễn Hoàng Long*, 6B, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Phùng Khánh Linh*, 6A1, THCS Nghi Hương, Cửa

Lò, **Nghệ An**; *Nguyễn Đức Thành*, 7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Võ Thị Minh Huyền*, 6A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Huỳnh Nguyên Phát*, 7A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**, *Kim Thu Hằng*, 6A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**.

<p class="ttt-author">CAO VĂN DŨNG</p>

**Bài 3(196).** Một lớp học có $$x$$ học sinh, biết rằng $$30 < x < 50$$ và ba điều kiện sau thỏa mãn

- (i) Điểm trung bình của các học sinh nam là 8.
- (ii) Điểm trung bình của các học sinh nữ là 6,5.
- (iii) Điểm trung bình của các học sinh trong lớp là 7,2.

Tính $$x$$.

**Lời giải.** Gọi số học sinh nam trong lớp là $$a$$ ($$a \in \mathbb{N}^*, a < 50$$).

Gọi số học sinh nữ trong lớp là $$b$$ ($$b \in \mathbb{N}^*, b < 50$$).

Khi đó tổng số học sinh trong lớp là $$a + b = x$$. (1)

Vì điểm trung bình của các học sinh nam trong lớp là 8 nên tổng số điểm của các học sinh nam là $$8a$$.

Vì điểm trung bình của các học sinh nữ trong lớp là 6,5 nên tổng số điểm của các học sinh nữ là $$6,5b$$.

Mặt khác điểm trung bình của các học sinh trong lớp là 7,2 nên tổng số điểm của các học sinh là $$7,2x$$.

Từ đó ta có phương trình

$$\begin{aligned}
8a + 6,5b &= 7,2x \quad (2) \\
\Leftrightarrow 80a + 65b &= 72x \\
\Leftrightarrow 65(a + b) + 15a &= 72x. \quad (3)
\end{aligned}$$

Từ (1), (2) suy ra $$65x + 15a = 72x \Leftrightarrow 15a = 7x$$.

Vì $$15a \vdots 15$$ nên $$7x \vdots 15$$.

Mà $$\text{ƯCLN}(7, 15) = 1$$.

Do đó $$x \vdots 15$$.

Mặt khác $$30 < x < 50$$ nên suy ra $$x = 45$$.

Vậy số học sinh trong lớp là 45 học sinh.

**Nhận xét.** Các bạn sau có lời giải tốt: *Kim Thu Hằng*, 6A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Thị Thu Thủy*, *Nguyễn Thùy Linh*, 6C, THCS Cao Mại, Lâm Thao; *Đoàn Khánh Duy*, 6B, THCS Hùng Vương, TX. Phú Thọ, **Phú Thọ**; *Lê Xuân Thịnh*, 6B, *Trương Ngọc Thu Trang*, 6D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Phan Quang Triết*, *Phan Hữu Cường*, 6B, *Nguyễn Hồng Đạt*, 7B, *Ngô Thị An Bình*, 7E, THCS Đặng Thai Mai, TP. Vinh; *Tần Phương Mai*, 7B, THCS Hồ Xuân Hương, Quỳnh Lưu; *Hoàng Nguyễn Mai Sương*, *Nguyễn Công An*, 7C, *Nguyễn Sĩ Bách*, 6D, THCS Lý Nhật Quang, Đô Lương; *Phùng Khánh Linh*, 6A1, THCS Nghi Lương, TX. Cửa Lò, **Nghệ An**; *Võ Thị Minh Huyền*, 6A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Huỳnh Nguyên Phát*, 7A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**.

<p class="ttt-author">LÊ TRUNG DŨNG</p>

**Bài 4(196).** Cho tam giác $$ABC$$ cân tại $$A$$ có $$\widehat{A} = 84^\circ$$. Điểm $$H$$ nằm trong tam giác $$ABC$$ thỏa mãn $$\widehat{HAB} = \widehat{HCB} = 12^\circ$$. Tính số đo $$\widehat{BHC}$$.

**Lời giải.** Trên cùng một nửa mặt phẳng bờ $$BC$$ có chứa điểm $$A$$ vẽ $$\triangle BEC$$ đều.

<figure class="ttt-figure"><img src="/public/ttt/199/figures/cont-18-fig1.svg" alt="Hình vẽ Bài 4(196): tam giác cân ABC có góc A bằng 84 độ, tam giác đều BEC và điểm H"><figcaption>Hình vẽ Bài 4(196).</figcaption></figure>

Vì tam giác $$ABC$$ cân tại $$A$$ có $$\widehat{A} = 84^\circ$$ nên

$$\widehat{ABC} = \widehat{ACB} = \frac{180^\circ - \widehat{BAC}}{2} = 48^\circ.$$

Trong $$\triangle AHC$$ có $$\widehat{HAC} = \widehat{BAC} - \widehat{HAB} = 84^\circ - 12^\circ = 72^\circ$$.

$$\widehat{HCA} = \widehat{ACB} - \widehat{HCB} = 48^\circ - 12^\circ = 36^\circ.$$

Từ đó $$\widehat{AHC} = 180^\circ - (\widehat{HAC} + \widehat{HCA}) = 72^\circ$$.

Suy ra $$\triangle CAH$$ cân tại $$C$$, dẫn đến $$CA = CH$$.

Mặt khác $$\widehat{ECA} = \widehat{ECB} - \widehat{ACB} = 60^\circ - 48^\circ = 12^\circ$$ nên $$\widehat{ECA} = \widehat{BCH}$$.

Kết hợp với $$CA = CH$$, $$CB = CE$$ ta được $$\triangle EAC = \triangle BHC$$ (c.g.c).

Suy ra $$\widehat{EAC} = \widehat{BHC}$$. (1)

Xét $$\triangle BEA$$ và $$\triangle CEA$$ có $$BE = CE$$, $$BA = CA$$, $$EA$$ là cạnh chung.

Suy ra $$\triangle BEA = \triangle CEA$$ (c.c.c).

Do đó $$\widehat{EAB} = \widehat{EAC}$$.

Mặt khác $$\widehat{EAB} + \widehat{EAC} = 360^\circ - \widehat{BAC} = 360^\circ - 84^\circ = 276^\circ$$.

$$\Rightarrow \widehat{EAB} = \widehat{EAC} = 138^\circ. \quad (2)$$

Từ (1) và (2) suy ra $$\widehat{BHC} = 138^\circ$$.

**Nhận xét.** Các bạn sau có lời giải tốt: *Nguyễn Thị Ngọc Anh*, 7E, THCS Nguyễn Hiền, Nam Trực, **Nam Định**; *Ngô Thị An Bình*, 7E, *Nguyễn Hồng Đạt*, 7B THCS Đặng Thai Mai, TP. Vinh; *Nguyễn Công An*, *Hoàng Nguyễn Mai Sương*, 7C, *Nguyễn Văn Quang Huy*, *Thái Khắc Hoàng*, *Phạm Tuấn Tú*, *Trần Đình Phương*, *Nguyễn Đức Thành*, *Nguyễn Văn Thắng*, *Hà Lê Quỳnh Anh*, 7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Trần Đức Huy*, 7A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Huỳnh Nguyên Phát*, 7A1, THCS Mỹ Lộc, Phù Mỹ, **Bình Định**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**.

<p class="ttt-author">HỒ QUANG VINH</p>

**Bài 5(196).** Giải hệ phương trình

$$\begin{cases} xy + 2x + 3y = 10 \\ \dfrac{1}{(x + 2)(x + 4)} + \dfrac{1}{(y + 1)(y + 3)} = \dfrac{2}{15}. \end{cases}$$

**Lời giải.** ĐKXĐ $$x \ne -2; \, x \ne -4; \, y \ne -1; \, y \ne -3$$.

Từ hệ phương trình suy ra

$$\begin{cases} (x + 3)(y + 2) = 16 \\ \dfrac{1}{(x + 2)(x + 4)} + \dfrac{1}{(y + 1)(y + 3)} = \dfrac{2}{15}. \end{cases}$$

Đặt $$\begin{cases} x + 3 = a \\ y + 2 = b \end{cases}$$ ($$a \ne \pm 1; \, b \ne \pm 1$$);

Ta có

$$\begin{cases} ab = 16 & (1) \\ \dfrac{1}{(a - 1)(a + 1)} + \dfrac{1}{(b - 1)(b + 1)} = \dfrac{2}{15} & (2) \end{cases}$$

Giải (2) ta được

$$\begin{aligned}
\frac{(a^2 - 1) + (b^2 - 1)}{(a^2 - 1)(b^2 - 1)} &= \frac{2}{15} \\
\Leftrightarrow \frac{(a^2 + b^2) - 2}{(ab)^2 - (a^2 + b^2) + 1} &= \frac{2}{15} \\
\Leftrightarrow a^2 + b^2 &= 32.
\end{aligned}$$

Kết hợp với $$ab = 16$$, suy ra

$$a^2 + b^2 - 2 \cdot 16 = 0 \Leftrightarrow a^2 + b^2 - 2ab = 0 \Leftrightarrow (a - b)^2 = 0.$$

Suy ra

$$\left[\begin{array}{l} a = b = 4 \\ a = b = -4 \end{array}\right. \Leftrightarrow \begin{cases} x = -7 \\ y = -6 \end{cases} \text{ hoặc } \begin{cases} x = 1 \\ y = 2 \end{cases} \text{ (Thỏa mãn).}$$

Vậy $$(x; y) \in \{(1; 2); (-7; -6)\}$$.

**Nhận xét.** Có nhiều bạn tham gia giải bài, một số bạn quên tìm ĐKXĐ, các bạn sau có lời giải tốt: *Trần Thị Yến Khanh*, *Nguyễn Phạm Thanh Nga*, 8A3, THCS Lâm Thao, Lâm Thao; *Lương Minh Hiếu*, 8C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Trần Phương Mai*, 7B, THCS Hồ Xuân Hương, Quỳnh Lưu; *Ngô Thị An Bình*, 7E, *Nguyễn Ngọc Phước*, 9G, THCS Đặng Thai Mai, TP. Vinh; *Hoàng Mạnh Duy*, 9A, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Nguyễn Minh Hiển*, 9A1, THCS Nguyễn Đăng Đạo, TP. Bắc Ninh, **Bắc Ninh**; *Nguyễn Tuấn Dương*, 9C5, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**; *Lê Đức Chính*, 8B, THCS Nhữ Bá Sỹ; *Nguyễn Duy Long*, 9A, THCS Tố Như, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Nhật Minh*, 9A, THPT chuyên Hà Nội - Amsterdam, Q. Cầu Giấy, **Hà Nội**.

<p class="ttt-author">LÊ ĐỨC THUẬN</p>

**Bài 6(196).** Cho các số thực dương $$a, b, c$$. Tìm giá trị nhỏ nhất của biểu thức

$$Q = \frac{a^3 + 2}{ab + 1} + \frac{b^3 + 2}{bc + 1} + \frac{c^3 + 2}{ca + 1}.$$

**Lời giải.** Áp dụng bất đẳng thức Bunhiacopxki, ta có

$$(ab + 1)^2 \le (a^2 + 1)(b^2 + 1).$$

Áp dụng bất đẳng thức AM-GM, ta có

$$a^2 + 1 = a \cdot a \cdot 1 + 1 \le \frac{a^3 + a^3 + 1}{3} + 1 = \frac{2(a^3 + 2)}{3};$$

$$b^2 + 1 = b \cdot b \cdot 1 + 1 \le \frac{b^3 + b^3 + 1}{3} + 1 = \frac{2(b^3 + 2)}{3}.$$

Do đó

$$(ab + 1)^2 \le \frac{4}{9}(a^3 + 2)(b^3 + 2)$$

$$\Rightarrow ab + 1 \le \frac{2}{3}\sqrt{(a^3 + 2)(b^3 + 2)}$$

$$\Rightarrow \frac{a^3 + 2}{ab + 1} \ge \frac{3}{2} \cdot \sqrt{\frac{a^3 + 2}{b^3 + 2}}. \quad (1)$$

Tương tự, ta có

$$\frac{b^3 + 2}{bc + 1} \ge \frac{3}{2} \cdot \sqrt{\frac{b^3 + 2}{c^3 + 2}}; \quad (2)$$

$$\frac{c^3 + 2}{ca + 1} \ge \frac{3}{2} \cdot \sqrt{\frac{c^3 + 2}{a^3 + 2}}. \quad (3)$$

Cộng theo vế của (1), (2) và (3) và áp dụng bất đẳng thức AM-GM, ta có

$$\begin{aligned}
Q &\ge \frac{3}{2}\left(\sqrt{\frac{a^3 + 2}{b^3 + 2}} + \sqrt{\frac{b^3 + 2}{c^3 + 2}} + \sqrt{\frac{c^3 + 2}{a^3 + 2}}\right) \\
  &\ge \frac{3}{2} \cdot 3\sqrt[3]{\sqrt{\frac{a^3 + 2}{b^3 + 2}} \cdot \sqrt{\frac{b^3 + 2}{c^3 + 2}} \cdot \sqrt{\frac{c^3 + 2}{a^3 + 2}}} = \frac{9}{2}.
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi $$a = b = c = 1$$.

Vậy $$Q_{\min} = \frac{9}{2}$$ khi $$a = b = c = 1$$.

**Nhận xét.** Điểm mấu chốt trong lời giải trên là *tách rời* $$a$$ và $$b$$ ra từ biểu thức $$ab + 1$$ để từ đó có thể tách được những đại lượng giống nhau tạo điều kiện thuận lợi cho các đánh giá tiếp theo. Một ý tưởng tự nhiên để thực hiện điều này là sử dụng bất đẳng thức Bunhiacopxki. Từ đó ta có lời giải như trên.

Các bạn sau có lời giải tốt: *Lê Đăng Quang*, 8A1, THCS Yên Phong, Yên Phong; *Nguyễn Minh Hiển*, 9A1, THCS Nguyễn Đăng Đạo, TP. Bắc Ninh, **Bắc Ninh**; *Nguyễn Nhật Minh*, 9A, THPT chuyên Hà Nội - Amsterdam, Q. Cầu Giấy; *Lê Ngọc Tùng*, 9A, THCS Nguyễn Trực, Thanh Oai, **Hà Nội**; *Nguyễn Ngọc Phước*, 9G, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Trương Ngọc Tâm*, 9D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**.

<p class="ttt-author">VÕ QUỐC BÁ CẨN</p>

**Bài 7(196).** Chứng minh rằng không tồn tại các số nguyên $$x, y$$ thỏa mãn $$x^4 + y^3 + 4 = 0$$.

**Lời giải.** *(Theo lời giải của các bạn Nguyễn Minh Hiển, 9A1, THCS Nguyễn Đăng Đạo, TP. Bắc Ninh, **Bắc Ninh**; Nguyễn Duy Long, 9A, THCS Tố Như, Hoằng Hóa, **Thanh Hóa**).*

Giả sử tồn tại các số nguyên $$x, y$$ thỏa mãn $$x^4 + y^3 + 4 = 0$$. (1)

Ta có $$(1) \Leftrightarrow (x^2 - 2x + 2)(x^2 + 2x + 2) = -y^3$$.

Trước tiên ta nhận xét rằng $$x$$ phải là một số lẻ, bởi ngược lại nếu $$x$$ là một số chẵn thì $$x^4 + 4 = -y^3$$ là lập phương của một số chẵn, nhưng $$x^4 + 4$$ không chia hết cho 8 với mọi số nguyên $$x$$ (vô lí).

Vậy $$x$$ là một số lẻ, suy ra $$y$$ cũng là số lẻ.

Đặt $$d = (x^2 - 2x + 2, \, x^2 + 2x + 2)$$.

Ta có $$4x = [(x^2 + 2x + 2) - (x^2 - 2x + 2)] \vdots d$$.

Mặt khác $$d$$ là số lẻ (vì $$-y^3 \vdots d$$ và $$y$$ là số lẻ), dẫn đến $$(4, d) = 1$$ và do đó $$x \vdots d$$.

Suy ra $$2 \vdots d$$, nên $$d = 1$$ (vì $$d$$ lẻ).

Tóm lại, hai số nguyên $$x^2 - 2x + 2$$ và $$x^2 + 2x + 2$$ là hai số nguyên tố cùng nhau, có tích là lập phương của một số nguyên nên mỗi số là lập phương của một số nguyên.

Đặt $$x^2 - 2x + 2 = a^3$$, $$x^2 + 2x + 2 = b^3$$, ($$a, b \in \mathbb{Z}$$).

Suy ra $$(x - 1)^2 = (a - 1)(a^2 + a + 1)$$, $$(x + 1)^2 = b^3 - 1 = (b - 1)(b^2 + b + 1)$$.

Do đó $$a - 1 \ge 0$$, $$b - 1 \ge 0$$.

Gọi $$d_1$$ là ước chung lớn nhất của $$a - 1$$ và $$a^2 + a + 1$$ thì $$3a = [(a^2 + a + 1) - (a - 1)^2] \vdots d_1$$.

Mà $$(a, d_1) = 1$$ (vì $$d_1$$ là ước của $$a - 1$$) nên $$3 \vdots d_1$$.

Do đó $$d_1 \in \{1, 3\}$$.

Tương tự gọi $$d_2$$ là ước chung lớn nhất của $$b - 1$$ và $$b^2 + b + 1$$ thì $$d_2 \in \{1, 3\}$$.

Chú ý rằng nếu $$d_1 = d_2 = 3$$ thì $$(x - 1)^2$$ và $$(x + 1)^2$$ đều chia hết cho 3, dẫn đến $$x - 1$$ và $$x + 1$$ đồng thời chia hết cho 3.

Suy ra $$2 = (x + 1) - (x - 1)$$ chia hết cho 3 (vô lí).

Vì vậy trong hai số $$d_1, d_2$$ phải có một số bằng 1.

- Nếu $$d_1 = 1$$. Khi đó $$a - 1$$ và $$a^2 + a + 1$$ là hai số nguyên tố cùng nhau có tích là một số chính phương nên cả hai số đó đồng thời là số chính phương.

  Đặt $$a^2 + a + 1 = m^2$$ thì $$4m^2 = 4(a^2 + a + 1) = (2a + 1)^2 + 3$$.

  Do đó $$(2m - 2a - 1)(2m + 2a + 1) = 3$$.

  - **TH1.** $$2m - 2a - 1 = 1$$, $$2m + 2a + 1 = 3$$ thì $$a = 0$$ (vô lí vì phương trình $$x^2 - 2x + 2 = 0$$ không có nghiệm nguyên).
  - **TH2.** $$2m - 2a - 1 = 3$$, $$2m + 2a + 1 = 1$$ thì $$a = -1$$ (vô lí vì phương trình $$x^2 - 2x + 2 = -1$$ không có nghiệm nguyên).

- Nếu $$d_2 = 1$$, làm tương tự ta không tìm được $$x, y$$ thỏa mãn.

Vậy không tồn tại các số nguyên $$x, y$$ thỏa mãn đề bài.

**Nhận xét.** Đây là bài toán hay và khó. Một số bạn đánh giá $$(x^2)^2 < -y^3 < (x^2 + 2)^2$$, và khẳng định $$-y^3 = (x^2 + 1)^2$$, điều này không đúng. Chỉ có hai bạn có lời giải đúng: *Nguyễn Minh Hiển*, 9A1, THCS Nguyễn Đăng Đạo, TP. Bắc Ninh, **Bắc Ninh**; *Nguyễn Duy Long*, 9A, THCS Tố Như, Hoằng Lộc, Hoằng Hóa, **Thanh Hóa**.

<p class="ttt-author">TRỊNH HOÀI DƯƠNG</p>

**Bài 8(196).** Cho tam giác $$ABC$$ với các đường phân giác trong $$AD, BE, CF$$. Biết rằng $$BF = CD$$ và $$BD = CE$$. Chứng minh rằng $$BC = 2EF$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/199/figures/cont-18-fig2.svg" alt="Hình vẽ Bài 8(196): tam giác ABC với các đường phân giác trong AD, BE, CF và đoạn EF"><figcaption>Hình vẽ Bài 8(196).</figcaption></figure>

Theo giả thiết và tính chất đường phân giác trong tam giác ta có

$$\frac{BF}{CE} = \frac{DC}{DB} = \frac{AC}{AB}. \quad (1)$$

$$\frac{CB}{CA} = \frac{BF}{FA} = \frac{CD}{FA}, \quad \frac{BC}{BA} = \frac{EC}{EA} = \frac{BD}{EA}$$

$$\Rightarrow \frac{AB}{AC} = \frac{CB}{CA} : \frac{BC}{BA} = \frac{CD}{FA} : \frac{DB}{EA} = \frac{DC}{DB} \cdot \frac{EA}{FA} = \frac{AC}{AB} \cdot \frac{EA}{FA} \Rightarrow \frac{AE}{AF} = \frac{AB^2}{AC^2}. \quad (2)$$

Từ (1) ta thấy, nếu $$AB < AC$$ thì $$CE < BF$$, suy ra $$AB - BF < AC - CE$$ hay $$AF < AE$$.

Từ (2) suy ra $$AC < AB$$ (mâu thuẫn với $$AB < AC$$).

Tương tự nếu $$AB > AC$$ cũng dẫn đến mâu thuẫn.

Suy ra $$AB = AC$$.

Kết hợp với (1) và (2) ta có $$\frac{AE}{AF} = 1 = \frac{BF}{CE}$$.

Do đó $$EA \cdot EC = FA \cdot FB$$.

Mà $$EA + EC = FA + FB$$, suy ra $$E, F$$ thứ tự là trung điểm của $$CA, AB$$.

Do đó $$EF$$ là đường trung bình của $$\triangle ABC$$.

Vậy $$BC = 2EF$$.

**Nhận xét.** Các bạn sau có lời giải tốt: *Lê Ngọc Tùng*, 9A, THCS Nguyễn Trực, Thanh Oai, **Hà Nội**; *Nguyễn Minh Hiển*, 9A1, THCS Nguyễn Đăng Đạo, TP. Bắc Ninh, **Bắc Ninh**.

<p class="ttt-author">TRẦN QUANG HÙNG</p>
