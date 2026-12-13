---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 203)"
issue: "206"
order: 160
pages: "16"
section: "Giải toán qua thư"
author: "Cao Văn Dũng"
---

## Bài 1(203)

**Đề bài.** Có bao nhiêu số tự nhiên là bội của $$3$$, chỉ viết bởi các chữ số $$0, 1, 2$$ và số đó có không quá $$6$$ chữ số?

**Lời giải.** *(Theo lời giải của bạn Trần Minh Hoàng, 7E, THCS Nguyễn Trãi, Nghi Xuân, Hà Tĩnh).*

Các số lập được có dạng $$\overline{abcdef}$$ với $$a, b, c, d, e, f \in \{0; 1; 2\}$$ và $$(a + b + c + d + e + f) \mathrel{\vdots} 3$$.

Ta thấy các chữ số $$a, b, c, d$$ có $$3$$ cách chọn. Với mỗi cách chọn chữ số $$e$$ thì có $$1$$ cách chọn chữ số $$f$$.

- $$f = 0$$ nếu $$a + b + c + d + e \equiv 0 \pmod{3}$$.
- $$f = 1$$ nếu $$a + b + c + d + e \equiv 2 \pmod{3}$$.
- $$f = 2$$ nếu $$a + b + c + d + e \equiv 1 \pmod{3}$$.

Do đó lập được tất cả số các số thỏa mãn đề bài là $$3^5 \cdot 1 = 243$$ số.

Có thể diễn đạt ngắn gọn cách giải trên như sau: Ta có thể thêm vào những chữ số đầu tiên chữ số $$0$$ sao cho số tự nhiên của ta có đủ $$6$$ chữ số. Nếu năm chữ số đầu tiên của số được xác định thì chữ số cuối cùng hàng đơn vị của nó luôn được xác định duy nhất để thu được số là bội của $$3$$. Số đó là $$3 - x$$ nếu $$x$$ khác $$0$$ hoặc là $$0$$ nếu $$x = 0$$, trong đó $$x$$ là số dư trong phép chia của tổng năm chữ số đầu tiên này cho $$3$$.

Vậy số các số cần tìm là $$3^5 = 243$$ số.

**Nhận xét.** Đây là một bài toán hay và kiến thức cơ bản, tuy nhiên có ít bạn tham gia giải bài. Ngoài bạn *Trần Minh Hoàng*, các bạn sau cũng có lời giải tốt: *Phạm Đăng Việt Bách*, 6C4, THCS Archimedes Academy, Q. Cầu Giấy; *Nguyễn Minh Trí*, 6A4, THCS Ngô Sĩ Liên, Q. Hoàn Kiếm, **Hà Nội**.

*Cao Văn Dũng*

## Bài 2(203)

**Đề bài.** Chứng minh rằng trong $$1999$$ số tự nhiên liên tiếp có ít nhất một số mà tổng các chữ số của nó chia hết cho $$27$$.

**Lời giải.** Giả sử $$1999$$ số tự nhiên liên tiếp là $$n; n + 1; n + 2; \dots; n + 1998$$.

Xét $$1000$$ số tự nhiên đầu tiên của dãy $$n; n + 1; n + 2; \dots; n + 999$$. Trong $$1000$$ số này phải có một số chia hết cho $$1000$$, gọi số đó là $$m$$ ($$m \le n + 999$$).

Khi đó $$m = \overline{A000}$$ ($$A$$ là số tự nhiên).

Kí hiệu $$S(m)$$ là tổng các chữ số của số $$m$$.

Đặt $$S(m) = t$$. Xét dãy $$27$$ số tự nhiên sau:

$$\overline{A001},\; \overline{A002},\; \dots,\; \overline{A009}$$

$$\overline{A091},\; \overline{A092},\; \dots,\; \overline{A099}$$

$$\overline{A991},\; \overline{A992},\; \dots,\; \overline{A999}.$$

Ta có $$\overline{A999} \le n + 999 + 999 = n + 1998$$ nên $$27$$ số tự nhiên trên đều thuộc dãy số đã cho.

Lại có tổng các chữ số của $$27$$ số tự nhiên này lần lượt là $$t + 1; t + 2; \dots; t + 9; t + 10; t + 11; \dots; t + 18; t + 19; t + 20; \dots; t + 27$$.

Trong $$27$$ số tự nhiên liên tiếp này phải có $$1$$ số chia hết cho $$27$$. Nghĩa là trong $$1999$$ số tự nhiên đã cho có ít nhất $$1$$ số mà tổng các chữ số của nó chia hết cho $$27$$.

**Nhận xét.** Đây là một bài toán khó và hay trong chương trình số học lớp 6 nên không nhiều bạn giải được bài này. Để làm đúng bài toán này phải có lập luận rất chặt chẽ logic. Xin được khen tặng một số bạn sau làm tốt hơn và khá hoàn chỉnh: *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Đỗ Ngọc Tiến*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Trần Minh*

*Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**.

*PHÙNG KIM DUNG*

**Bài 3(203).** Ba bạn Toán, Tuổi, Thơ phải hoàn thành một công việc. Để hoàn thành công việc này, nếu Toán làm một mình, số ngày cần thiết sẽ nhiều gấp $$a$$ lần khi Tuổi và Thơ làm chung. Tương tự, nếu Tuổi làm một mình, số ngày cần thiết sẽ nhiều gấp $$b$$ lần khi Toán và Thơ làm chung, nếu Thơ làm một mình, số ngày cần thiết sẽ nhiều gấp $$c$$ lần khi Toán và Tuổi làm chung. Tính

$$T = \frac{1}{a + 1} + \frac{1}{b + 1} + \frac{1}{c + 1}.$$

**Lời giải.** Gọi $$x, y, z$$ tương ứng là số phần công việc mà Toán, Tuổi, Thơ làm được trong một giờ ($$x, y, z$$ là các số hữu tỉ dương). Theo giả thiết ta có $$y + z = ax$$, $$z + x = by$$, $$x + y = cz$$. Suy ra

$$a + 1 = \frac{y + z}{x} + 1 = \frac{x + y + z}{x} \Rightarrow \frac{1}{a + 1} = \frac{x}{x + y + z}.$$

Tương tự $$\frac{1}{b + 1} = \frac{y}{x + y + z}$$, $$\frac{1}{c + 1} = \frac{z}{x + y + z}$$.

Do đó

$$T = \frac{1}{a + 1} + \frac{1}{b + 1} + \frac{1}{c + 1} = \frac{x + y + z}{x + y + z} = 1.$$

**Nhận xét.** Đây là bài toán suy luận đơn giản. Các bạn sau có lời giải đúng: *Bạch Thái Sơn*, 7A1, THCS Vĩnh Yên, Vĩnh Yên, **Vĩnh Phúc**; *Nguyễn Sĩ Bách*, 7D, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Gia Bảo*, *Phan Hữu Cường*, *Phan Quang Triết*, 7B, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**.

*NGUYỄN MINH ĐỨC*

**Bài 4(203).** Cho tam giác $$ABC$$ cân tại $$A$$ có $$\widehat{A} = 100^\circ$$ và $$I$$ là giao điểm các đường phân giác trong của tam giác $$ABC$$. Trên tia $$BA$$ lấy điểm $$D$$ sao cho $$BD = BC$$. Đường thẳng $$BI$$ cắt $$AC$$ tại $$E$$, $$DE$$ cắt $$BC$$ tại $$F$$. Chứng minh $$IF$$ vuông góc với $$AB$$.

**Lời giải.** Từ giả thiết tam giác $$ABC$$ cân tại $$A$$ và $$\widehat{A} = 100^\circ$$ suy ra

$$\widehat{ABC} = \widehat{ACB} = \frac{180^\circ - \widehat{A}}{2} = \frac{180^\circ - 100^\circ}{2} = 40^\circ.$$

<figure class="ttt-figure">
  <img src="/public/ttt/206/figures/cont-19-fig1.svg" alt="Hình vẽ minh họa Bài 4(203): tam giác ABC cân tại A có góc A bằng 100 độ"/>
  <figcaption>Hình vẽ minh họa Bài 4(203)</figcaption>
</figure>

Vì $$BD = BC$$, nên tam giác $$BCD$$ cân tại $$B$$ suy ra

$$\widehat{BCD} = \widehat{BDC} = \frac{180^\circ - \widehat{ABC}}{2} = \frac{180^\circ - 40^\circ}{2} = 70^\circ.$$

Theo giả thiết $$BE$$ là phân giác của tam giác $$BCD$$ cân tại $$B$$ nên $$EC = ED$$. Suy ra

$$\widehat{EDC} = \widehat{ECD} = \widehat{BCD} - \widehat{ACB} = 70^\circ - 40^\circ = 30^\circ.$$

Do đó

$$\widehat{BDF} = \widehat{BDC} - \widehat{EDC} = 70^\circ - 30^\circ = 40^\circ.$$

Từ đó ta có tam giác $$BFD$$ cân tại $$F$$ hay $$FB = FD$$, mà $$IB = IC = ID$$.

Suy ra $$FI$$ là đường trung trực của $$BD$$, hay $$FI$$ vuông góc với $$AB$$.

**Nhận xét.** Tất cả các lời giải gửi về tòa soạn đều đúng. Những bạn sau có lời giải đầy đủ và gọn hơn cả: *Bạch Thái Sơn*, 7A1, THCS Vĩnh Yên, Vĩnh Yên, **Vĩnh Phúc**; *Nguyễn Anh Dũng*, *Đỗ Ngọc Tiến*, *Quản Tiến Anh*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Lê Phú Quang*, 7D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Lê Văn Hải Phú*, 7D, THCS Lý Nhật Quang, Đô Lương; *Phan Hữu Cường*, *Nguyễn Gia Bảo*, 7B, *Hoàng Anh Dũng*, 7G, THCS Đặng Thai Mai, TP. Vinh; *Phùng Khánh Linh*, 7A1, THCS Nghi Hương, TX. Cửa Lò, **Nghệ An**; *Võ Thị Phương Linh*, 7/2, THCS Lê Văn Thiêm, TP. Hà Tĩnh, **Hà Tĩnh**.

*HỒ QUANG VINH*

**Bài 5(203).** Tìm số $$M$$ lớn nhất sao cho ta có bất đẳng thức $$x^2 \ge M \cdot [x] \cdot \{x\}$$ thỏa mãn với mọi số thực $$x$$ (trong đó $$[x], \{x\}$$ tương ứng là kí hiệu phần nguyên và phần thập phân của $$x$$).

**Lời giải.** Sử dụng bất đẳng thức AM-GM, ta có $$x^2 = ([x] + \{x\})^2 \ge 4[x]\{x\}$$. Suy ra bất đẳng thức đã cho đúng với mọi $$x$$ khi $$M = 4$$. (1)

Ta sẽ chứng minh bất đẳng thức không thể đúng khi $$M > 4$$.

Thật vậy, giả sử tồn tại $$M_0 > 4$$ sao cho bất đẳng thức $$x^2 \ge M_0 \cdot [x] \cdot \{x\}$$ đúng với mọi số thực $$x$$.

Đặt $$M_0 = 4 + a$$ với $$a > 0$$, bất đẳng thức trên có thể được viết lại thành

$$\begin{aligned}
x^2 &\ge (4 + a) \cdot [x] \cdot \{x\} \\
&\Leftrightarrow ([x] + \{x\})^2 \ge (4 + a) \cdot [x] \cdot \{x\} \\
&\Leftrightarrow ([x] + \{x\})^2 - 4 \cdot [x] \cdot \{x\} \ge a \cdot [x] \cdot \{x\} \\
&\Leftrightarrow ([x] - \{x\})^2 \ge a \cdot [x] \cdot \{x\}.
\end{aligned}$$

Chọn số thực $$x$$ sao cho $$[x] = 1$$ và $$\{x\} = \frac{1}{\sqrt{a} + 1}$$ (số $$x$$ như thế tồn tại vì $$0 < \frac{1}{\sqrt{a} + 1} < 1$$).

Bất đẳng thức trên trở thành

$$\begin{aligned}
\left(1 - \frac{1}{\sqrt{a} + 1}\right)^2 &\ge a \cdot 1 \cdot \frac{1}{\sqrt{a} + 1} \\
&\Leftrightarrow \frac{a}{(\sqrt{a} + 1)^2} \ge \frac{a}{\sqrt{a} + 1} \\
&\Leftrightarrow \frac{1}{\sqrt{a} + 1} \ge 1 \quad \text{(vô lí).}
\end{aligned}$$

Do đó, bất đẳng thức đã cho không thể thỏa mãn với mọi $$x$$ nếu $$M > 4$$. (2)

Từ (1) và (2), ta suy ra hằng số lớn nhất thỏa mãn yêu cầu đề bài là $$M = 4$$.

**Nhận xét.** Một số bạn chọn $$x = 1 + a$$ với $$0 < a < 1$$ rồi viết bất đẳng thức dưới dạng $$a^2 - (M - 2)a + 1 \ge 0$$, $$\forall 0 < a < 1$$.

Sau đó suy ra biệt thức $$\Delta$$ của đa thức bậc hai ở vế trái không dương. Từ đó suy ra $$M \le 4$$. Tiếc rằng, lí luận này chưa chặt chẽ. Có vẻ như các bạn muốn sử dụng định lí: *Điều kiện cần và đủ để đa thức $$f(x) = ax^2 + bx + c$$ ($$a \ne 0$$) nhận giá trị không âm với mọi số thực $$x$$ là* $$\begin{cases} a > 0 \\ \Delta \le 0. \end{cases}$$

Tuy nhiên, trong trường hợp của bài toán này, biến $$a$$ bị chặn nên khẳng định của định lí trên chưa chắc đã còn đúng.

Do vậy, để lời giải được chặt chẽ, chúng ta cần bổ sung một số lí giải cho rõ ràng hơn.

Một số bạn khác mắc lỗi sai cơ bản khi viết bất đẳng thức dưới dạng $$(A(x))^2 \ge M \cdot B(x)$$ rồi khẳng định để bất đẳng thức đúng với mọi $$x$$ thì phải có $$M \cdot B(x) \le 0$$.

Bài này có ít bạn giải đúng. Các bạn sau có lời giải tốt: *Dương Hồng Sơn*, 9C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Ngô Thị An Bình*, 8E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**.

*VÕ QUỐC BÁ CẨN*

**Bài 6(203).** Giải hệ phương trình

$$\begin{cases}
x^3 - 7x + \sqrt{x - 2} = y + 4 \\
y^3 - 7y + \sqrt{y - 2} = z + 4 \\
z^3 - 7z + \sqrt{z - 2} = x + 4.
\end{cases}$$

**Lời giải.** ĐKXĐ $$x \ge 2$$; $$y \ge 2$$; $$z \ge 2$$.

Không mất tổng quát giả sử $$x = \max\{x, y, z\}$$.

- Nếu $$x \ge y \ge z$$ thì $$x + 4 \ge y + 4$$. Từ đó suy ra

$$\begin{aligned}
z^3 - 7z + \sqrt{z - 2} &\ge x^3 - 7x + \sqrt{x - 2} \\
&\Leftrightarrow z^3 - x^3 + 7x - 7z + \sqrt{z - 2} - \sqrt{x - 2} \ge 0 \\
&\Leftrightarrow (z - x)(z^2 + xz + x^2 - 7) + \frac{z - x}{\sqrt{z - 2} + \sqrt{x - 2}} \ge 0 \\
&\Leftrightarrow (z - x)\left(z^2 + xz + x^2 - 7 + \frac{1}{\sqrt{z - 2} + \sqrt{x - 2}}\right) \ge 0. \quad (1)
\end{aligned}$$

Vì $$x \ge 2$$; $$z \ge 2$$ nên

$$z^2 + xz + x^2 - 7 + \frac{1}{\sqrt{z - 2} + \sqrt{x - 2}} > 0.$$

Do đó từ (1) ta có $$x = z$$. Suy ra $$x = y = z$$.

- Nếu $$x \ge z \ge y$$, chứng minh tương tự ta được $$x = y = z$$.

Vậy ta luôn có $$x = y = z$$.

Thay vào phương trình thứ nhất của hệ ta được

$$\begin{aligned}
x^3 - 7x + \sqrt{x - 2} &= x + 4 \\
&\Leftrightarrow x^3 - 9x + x - 3 + \sqrt{x - 2} - 1 = 0 \\
&\Leftrightarrow x(x^2 - 9) + (x - 3) + \frac{x - 3}{\sqrt{x - 2} + 1} = 0 \\
&\Leftrightarrow (x - 3)\left(x^2 + 3x + 1 + \frac{1}{\sqrt{x - 2} + 1}\right) = 0 \\
&\Leftrightarrow x = 3
\end{aligned}$$

(Vì $$x \ge 2$$ nên $$x^2 + 3x + 1 + \frac{1}{\sqrt{x - 2} + 1} > 0$$).

Suy ra $$x = y = z = 3$$. Thử lại thỏa mãn.

Vậy hệ phương trình đã cho có nghiệm $$(x; y; z) = (3; 3; 3)$$.

**Nhận xét.** Có nhiều bạn tham gia giải bài, một số bạn chỉ xét không mất tổng quát giả sử $$x \ge y \ge z$$ dẫn đến lời giải chưa đầy đủ. Các bạn sau có lời giải tốt: *Lê Đăng Quang*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Tuấn Dương*, 9D5, THCS Chu Văn An, Q. Ngô Quyền, **Hải Phòng**; *Bùi Kim Chúc*, *Vũ Đình Hoàng*, 9A3, THCS Giấy Phong Châu, Phù Ninh; *Nguyễn Phạm Thanh Nga*, 9A3, THCS Lâm Thao, Lâm Thao; *Phùng Đăng Dương*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Nguyễn Lê Nhật Giang*, 9A1, THCS Nguyễn Công Trứ, Q. Ba Đình; *Lê Duy Anh*, *Dương Hồng Sơn*, 9C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**.

*NGUYỄN NGỌC HÂN*

**Bài 7(203).** Cho các số thực dương $$a, b, c, d$$ thỏa mãn $$abcd = 1$$. Chứng minh rằng

$$\frac{1}{1 + a^4 + b^4 + c^4} + \frac{1}{1 + b^4 + c^4 + d^4} + \frac{1}{1 + c^4 + d^4 + a^4} + \frac{1}{1 + d^4 + a^4 + b^4} \le 1.$$

**Lời giải.** Áp dụng bất đẳng thức $$x^2 + y^2 + z^2 \ge xy + yz + zx$$ với mọi số thực $$x, y, z$$ ta thu được kết quả

$$a^4 + b^4 + c^4 \ge a^2b^2 + b^2c^2 + c^2a^2 \ge ab^2c + abc^2 + a^2bc.$$

Suy ra

$$1 + a^4 + b^4 + c^4 \ge abcd + ab^2c + abc^2 + a^2bc.$$

Do $$a, b, c, d$$ là các số dương nên ta có

$$\frac{1}{1 + a^4 + b^4 + c^4} \le \frac{1}{abcd + ab^2c + abc^2 + a^2bc} = \frac{abcd}{abc(a + b + c + d)} = \frac{d}{a + b + c + d}. \quad (1)$$

Tương tự ta cũng có

$$\frac{1}{1 + b^4 + c^4 + d^4} \le \frac{a}{a + b + c + d} \quad (2)$$

$$\frac{1}{1 + c^4 + d^4 + a^4} \le \frac{b}{a + b + c + d} \quad (3)$$

$$\frac{1}{1 + d^4 + a^4 + b^4} \le \frac{c}{a + b + c + d}. \quad (4)$$

Cộng vế với vế (1), (2), (3) và (4) ta được

$$\frac{1}{1 + a^4 + b^4 + c^4} + \frac{1}{1 + b^4 + c^4 + d^4} + \frac{1}{1 + c^4 + d^4 + a^4} + \frac{1}{1 + d^4 + a^4 + b^4} \le 1.$$

Đẳng thức xảy ra khi $$a = b = c = d = 1$$.

**Nhận xét.** Có nhiều bạn gửi bài đến tòa soạn, tất cả các bạn đều có lời giải đúng. Các bạn sau có lời giải đúng, trình bày tốt: *Nguyễn Lương Uy*, *Lê Duy Anh*, *Dương Hồng Sơn*, 9C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**; *Nguyễn Tuấn Đạt*, 8A, THCS Nguyễn Quang Bích, Tam Nông; *Trần Thị Yến Khanh*, 9A3, THCS Lâm Thao; *Nguyễn Tuấn Minh*, 9D, THCS Thọ Sơn; *Trần Minh Khôi*, 9C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Trương Quang Mạnh*, 9D, *Nguyễn Chi Mai*, 8E, *Nguyễn Duy Khôi Nguyên*, 8G, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Lê Thành Trung*, 9D, THCS Điện Biên, TP. Thanh Hóa, **Thanh Hóa**; *Nguyễn Hữu Niêm*, *Đỗ Văn Tài*, *Nguyễn Trung Kiên*, *Lê Đăng Quang*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Tuấn Dương*, 9D5, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**.

*TRỊNH HOÀI DƯƠNG*

**Bài 8(203).** Cho tam giác $$ABC$$ có $$\widehat{BAC} = 120^\circ$$, $$(I)$$ là đường tròn nội tiếp. Gọi $$D, E, F$$ theo thứ tự là tiếp điểm của $$(I)$$ với $$BC, CA, AB$$. $$L$$ là điểm đối xứng của $$D$$ qua $$EF$$. Chứng minh rằng $$\widehat{BLC} = 90^\circ$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/206/figures/cont-19-fig2.svg" alt="Hình vẽ minh họa Bài 8(203): tam giác ABC có góc BAC bằng 120 độ và đường tròn nội tiếp (I)"/>
  <figcaption>Hình vẽ minh họa Bài 8(203)</figcaption>
</figure>

Gọi $$P, Q$$ theo thứ tự là điểm đối xứng của $$B, C$$ qua $$EF$$; $$H, K$$ theo thứ tự là giao điểm của $$EF$$ với $$BP, CQ$$.

Vì $$\widehat{BAC} = 120^\circ$$ và $$AE = AF$$ nên $$\widehat{AFE} = \widehat{AEF} = 30^\circ$$.

Do đó $$\widehat{BFH} = \widehat{CEK} = 30^\circ$$.

Kết hợp với $$P, Q$$ là điểm đối xứng của $$B, C$$ qua $$EF$$, suy ra các tam giác $$BPF, CQE$$ đều. Do đó $$BP = BF = BD$$, $$CQ = CE = CD$$.

Từ đó, chú ý rằng phép đối xứng trục bảo toàn số đo của góc và $$BP \parallel CQ$$, ta có biến đổi góc như sau:

$$\begin{aligned}
\widehat{BLC} &= \widehat{PDQ} = 180^\circ - \widehat{BDP} - \widehat{CDQ} \\
&= 180^\circ - \frac{180^\circ - \widehat{PBD}}{2} - \frac{180^\circ - \widehat{QCD}}{2} \\
&= \frac{\widehat{PBD} + \widehat{QCD}}{2} = \frac{180^\circ}{2} = 90^\circ.
\end{aligned}$$

**Nhận xét.** Các bạn sau có lời giải đúng: *Nguyễn Lê Nhật Giang*, 9A1, THCS Nguyễn Công Trứ, Q. Ba Đình; *Dương Hồng Sơn*, *Đỗ Hoàng Nhật Nam*, 9C1, THCS Archimedes Academy, Q. Cầu Giấy, **Hà Nội**.

*TRẦN QUANG HÙNG*

### ĐƯỢC THƯỞNG KÌ NÀY — Thi giải toán qua thư

*Dương Hồng Sơn*, *Lê Duy Anh*, 9C1, THCS Archimedes Academy, Q. Cầu Giấy, *Nguyễn Lê Nhật Giang*, 9A1, THCS Nguyễn Công Trứ, Q. Ba Đình, **Hà Nội**; *Nguyễn Anh Thư*, 7A1, THCS Kế An, Kế Sách, **Sóc Trăng**; *Bạch Thái Sơn*, 7A1, THCS Vĩnh Yên, Vĩnh Yên, **Vĩnh Phúc**; *Đỗ Ngọc Tiến*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Gia Bảo*, *Phan Hữu Cường*, 7B, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Tuấn Dương*, 9D5, THCS Chu Văn An, Q. Ngô Quyền, **Hải Phòng**; *Lê Đăng Quang*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**.
