---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 274)"
issue: "276"
section: "Giải toán qua thư"
author: "Nguyễn Việt Hải, Nguyễn Ngọc Hân, Đào Văn Nam"
pages: "16–17"
order: 160
month: 2
year: 2026
lang: vi
permalink: /ttt/276/16-ket-qua-giai-toan-qua-thu-274/
---

**Bài 1(274).** Tìm tất cả các số nguyên dương $$a$$ và $$b$$ sao cho $$a + 1$$ chia hết cho $$b$$ đồng thời $$b + 4$$ chia hết cho $$a$$.

**Lời giải.** Giả thiết bài toán cho ta $$b \le a + 1$$ và $$a \le b + 4$$. Do đó $$b \le a + 1 \le b + 5$$.

- Nếu $$a + 1 = b$$ thì $$b + 4 = a + 5$$ chia hết cho $$a$$ nên $$a = 1$$, $$a = 5$$, suy ra các giá trị tương ứng của $$b$$ là $$b = 2$$, $$b = 6$$. Các giá trị này thỏa mãn $$a + 1$$ chia hết cho $$b$$.
- Nếu $$a + 1 = b + 1$$ chia hết cho $$b$$ thì $$a = b = 1$$. Các giá trị này thỏa mãn $$b + 4$$ chia hết cho $$a$$.
- Nếu $$a + 1 = b + 2$$ chia hết cho $$b$$ thì $$b = 1$$, $$b = 2$$, suy ra các giá trị tương ứng của $$a$$ là $$a = 2$$, $$a = 3$$. Chỉ có $$a = 3$$, $$b = 2$$ thỏa mãn $$b + 4$$ chia hết cho $$a$$.
- Nếu $$a + 1 = b + 3$$ chia hết cho $$b$$ thì $$b = 1$$, $$b = 3$$, suy ra các giá trị tương ứng của $$a$$ là $$a = 3$$, $$a = 5$$. Các giá trị này không thỏa mãn $$b + 4$$ chia hết cho $$a$$.
- Nếu $$a + 1 = b + 4$$ chia hết cho $$b$$ thì $$b = 1$$, $$b = 2$$, $$b = 4$$, suy ra các giá trị tương ứng của $$a$$ là $$a = 4$$, $$a = 5$$, $$a = 7$$. Các giá trị này không thỏa mãn $$b + 4$$ chia hết cho $$a$$.
- Nếu $$a + 1 = b + 5$$ chia hết cho $$b$$ thì $$b = 1$$, $$b = 5$$, suy ra các giá trị tương ứng của $$a$$ là $$a = 5$$, $$a = 9$$. Các giá trị này thỏa mãn $$b + 4$$ chia hết cho $$a$$.

Vậy các cặp số nguyên dương $$(a, b)$$ cần tìm là: $$(1, 2)$$; $$(5, 6)$$; $$(1, 1)$$; $$(3, 2)$$; $$(5, 1)$$; $$(9, 5)$$.

**Nhận xét.** Một số bạn xét thiếu các trường hợp nên tìm không đủ sáu cặp $$(a, b)$$. Các bạn sau có lời giải đúng: *Nguyễn Tuấn Minh*, *Nguyễn Bảo Ngân*, 7B, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Nguyễn Duy Hưng*, 7A4, THCS Tam Dương, Tam Dương; *Cao Minh Hiếu*, 6A, THCS Lý Nam Đế, Vạn Xuân, **Phú Thọ**; *Đặng Văn Hoàng*, 7A1, THCS Quán Hành, Nghi Lộc; *Trương Đình Quốc Anh*, 7E, THCS Lý Nhật Quang, Đô Lương; *Dương Ngô Minh Đức*, 7B, THCS Đặng Thai Mai, Trường Vinh; *Phan La Vy*, 6C, THCS Bạch Liêu, Yên Thành, **Nghệ An**; *Lê Minh Khoa*, 7/10, THCS Tân Xuân, Xuân Thới Sơn, **TP. Hồ Chí Minh**.

*NGUYỄN VIỆT HẢI*

**Bài 2(274).** Tìm tất cả các số tự nhiên có bốn chữ số dạng $$\overline{abcd}$$ thỏa mãn đồng thời hai điều kiện sau: Tổng các chữ số của số $$\overline{abcd}$$ là một số nguyên tố và $$\overline{abc} - \overline{bda} = 650$$.

**Lời giải.** Từ giả thiết $$\overline{abc} - \overline{bda} = 650$$ ta có $$c = a$$. Khi đó giả thiết đã cho trở thành $$10(a - b) + (b - d) = 65$$ hay $$10a - 9b - d = 65$$, suy ra $$9b = 10a - d - 65 \le 10 \cdot 9 - 0 - 65 = 25$$, dẫn đến $$b \in \{0; 1; 2\}$$.

- Với $$b = 0$$ ta có $$10a - d = 65$$, suy ra $$a = 7$$, $$d = 5$$. Khi đó ta được số $$\overline{abcd} = 7075$$ thỏa mãn $$a + b + c + d = 19$$ là số nguyên tố.
- Với $$b = 1$$ ta có $$10a - d = 74$$, suy ra $$a = 8$$, $$d = 6$$. Khi đó ta được số $$\overline{abcd} = 8186$$ thỏa mãn $$a + b + c + d = 23$$ là số nguyên tố.
- Với $$b = 2$$ ta có $$10a - d = 83$$, suy ra $$a = 9$$, $$d = 7$$. Khi đó ta được số $$\overline{abcd} = 9297$$ không thỏa mãn $$a + b + c + d$$ là số nguyên tố.

Vậy có hai số tự nhiên $$\overline{abcd}$$ thoả mãn đề ra là $$7075$$ và $$8186$$.

**Nhận xét.** Đây là bài toán số học hay nhưng không khó. Các bạn sau có lời giải tốt: *Trương Thùy Chi*, *Nguyễn Quang Vinh*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Gia Vĩnh*, 6A1, THCS Phú Đô, Từ Liêm; *Phạm Quốc Vinh*, 6C2B, THCS Archimedes Academy, Yên Hòa, **Hà Nội**; *Nguyễn Duy Hưng*, 7A4, THCS Tam Dương, Tam Dương; *Cao Minh Hiếu*, 6A, THCS Lý Nam Đế, Vạn Xuân, **Phú Thọ**; *Nguyễn Việt Anh*, *Đặng Văn Hoàng*, 7A1, THCS Quán Hành, Nghi Lộc; *Lê Ngọc Hoàng Bảo*, 7A, THCS Tôn Quang Phiệt, Đại Đồng; *Trương Đình Quốc Anh*, 7E, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Trọng Hải Đăng*, 6A, THCS Xuân Diệu, Can Lộc; *Nguyễn Phạm Khánh Hà*, *Trần Thị Ngọc Trâm*, 7A, THCS Bình Thịnh, Đức Thịnh, **Hà Tĩnh**; *Lê Minh Khoa*, 7/10, THCS Tân Xuân, Xuân Thới Sơn, **TP. Hồ Chí Minh**.

*NGUYỄN NGỌC HÂN*

**Bài 3(274).** Tìm tất cả các bộ ba số nguyên dương $$(x, y, z)$$ sao cho $$x! + y! + z! = 5042$$.

**Lời giải.** Không mất tính tổng quát, giả sử $$x \ge y \ge z$$ thì ta có $$x! \ge y! \ge z!$$.

Khi đó $$3x! \ge x! + y! + z! = 5042$$, suy ra $$1680 < x! < 5042$$, dẫn đến $$x = 7$$.

Từ đó $$7! + y! + z! = 5042$$, suy ra $$y! + z! = 2$$.

Do $$y$$, $$z$$ nguyên dương nên ta được $$y = z = 1$$.

Vì vai trò của $$x$$, $$y$$, $$z$$ như nhau nên có ba bộ số nguyên dương $$(x, y, z)$$ thỏa mãn bài toán là: $$(7, 1, 1)$$; $$(1, 7, 1)$$; $$(1, 1, 7)$$.

**Nhận xét.** Các bạn sau có lời giải đúng: *Mạc Khải Thiện*, 7E, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Trương Thị Yến*, 7A2, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Duy Hưng*, 7A4, THCS Tam Dương, Tam Dương; *Nguyễn Hữu Gia Bảo*, 7A6, THCS Yên Lạc, Tam Hồng, **Phú Thọ**; *Nguyễn Gia Vĩnh*, 6A1, THCS Phú Đô, Từ Liêm; *Phạm Quốc Vinh*, 6C2B, THCS Archimedes Academy, Yên Hòa, **Hà Nội**; *Nguyễn Việt Anh*, *Đặng Văn Hoàng*, *Nguyễn Phúc Hưng*, *Phan Công Minh*, *Đỗ Đức Thiện*, 7A1, THCS Quán Hành, Nghi Lộc; *Lê Ngọc Hoàng Bảo*, *Nguyễn Lê Việt Hưng*, 7A, THCS Tôn Quang Phiệt, Đại Đồng; *Trương Đình Quốc Anh*, *Nguyễn Kim Tài An*, *Bùi Hữu Anh Quân*, 7E, THCS Lý Nhật Quang, Đô Lương; *Phan La Vy*, 6C, THCS Bạch Liêu, Yên Thành; *Dương Ngô Minh Đức*, 7B, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**; *Nguyễn Phạm Khánh Hà*, 7A, THCS Bình Thịnh, Đức Thịnh, **Hà Tĩnh**; *Lê Minh Khoa*, 7/10, THCS Tân Xuân, Xuân Thới Sơn, **TP. Hồ Chí Minh**.

*ĐÀO VĂN NAM*

**Bài 4(274).** Cho tam giác $$ABC$$ có $$\widehat{ABC} = \widehat{ACB} = 70^\circ$$. Lấy điểm $$M$$ nằm bên trong tam giác sao cho $$\widehat{MBC} = \widehat{MCB} = 30^\circ$$. Tia $$BM$$ cắt cạnh $$AC$$ ở $$D$$. Đường trung trực của đoạn thẳng $$BM$$ cắt cạnh $$AB$$ ở $$E$$. Chứng minh rằng $$EA = EB + ED$$.

**Lời giải.** Từ giả thiết, ta thấy tam giác $$ABC$$ cân tại $$A$$ và tam giác $$MBC$$ cân tại $$M$$. Ngoài

ra, ta cũng có $$\widehat{DBA} = \widehat{DAB} = 40^\circ$$ nên tam giác $$DAB$$ cân tại $$D$$, suy ra $$DA = DB$$.

<figure class="ttt-figure">
  <img src="/public/ttt/276/figures/giai-dap-toan-ki-truoc-fig1.svg" alt="Tam giác cân ABC với các điểm D, M, E, H, I, K">
  <figcaption>Hình vẽ lời giải Bài 4(274).</figcaption>
</figure>

Vì $$E$$ thuộc đường trung trực của đoạn thẳng $$BM$$ nên $$EM = EB$$ và $$\widehat{EMB} = \widehat{EBM} = 40^\circ$$.

Suy ra $$\widehat{AEM} = 80^\circ = \widehat{CDB}$$. $$(1)$$

Kẻ $$MH$$ vuông góc với $$AB$$ tại $$H$$, $$MI$$ vuông góc với $$AC$$ tại $$I$$. Dễ thấy $$AM$$ là tia phân giác của góc $$BAC$$ nên $$MH = MI$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\triangle MHE = \triangle MID$$ nên $$ME = MD$$.

Mà $$\widehat{EMD} = 180^\circ - \widehat{EMB} = 180^\circ - 40^\circ = 140^\circ$$ nên $$\widehat{MED} = \widehat{MDE} = 20^\circ$$.

Tam giác $$AME$$ có $$\widehat{MAE} = 20^\circ$$, $$\widehat{AEM} = 80^\circ$$ nên $$\widehat{AME} = 80^\circ$$. Suy ra $$\widehat{AME} > \widehat{MAE}$$, dẫn đến $$EA > EM = EB$$. Do đó, tồn tại điểm $$K$$ nằm giữa $$E$$ và $$A$$ sao cho $$KA = EB$$.

Kết hợp với $$DA = DB$$ và $$\widehat{DAK} = \widehat{DBE} = 40^\circ$$, suy ra $$\triangle DAK = \triangle DEB$$ (c.g.c) nên $$DK = DE$$ và $$\widehat{ADK} = \widehat{BDE} = 20^\circ$$.

Kết hợp với $$\widehat{ADB} = 100^\circ$$ ta được $$\widehat{KDE} = 60^\circ$$ nên tam giác $$DKE$$ đều.

Từ đó $$EA = KA + KE = EB + ED$$.

**Nhận xét.** Các bạn sau có lời giải tốt: *Trương Thùy Chi*, 7A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Đặng Văn Hoàng*, 7A1, THCS Quán Hành, Nghi Lộc; *Bùi Hữu Anh Quân*, 7E, THCS Lý Nhật Quang, Đô Lương; *Dương Ngô Minh Đức*, 7B, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**.

*QUANG ANH*

**Bài 5(274).** Tìm tất cả các số nguyên dương $$n > 1$$ sao cho với mọi số nguyên dương $$x$$ nguyên tố cùng nhau với $$n$$, ta đều có $$x^4 - 1$$ chia hết cho $$n$$.

**Lời giải.** Nếu $$n$$ lẻ thì chọn $$x = 2$$ ta có ngay $$\gcd(x, n) = 1$$. Khi đó $$n \mid x^4 - 1 = 15$$ cho ta $$n \in \{3; 5; 15\}$$. Lưu ý rằng nếu $$x$$ không chia hết cho $$3$$ và $$5$$ thì $$x^4 \equiv 1 \pmod{3}$$ và $$x^4 \equiv 1 \pmod{5}$$. Từ đó nếu $$\gcd(x, 15) = 1$$ thì $$x^4 - 1$$ luôn chia hết cho các số $$3, 5, 15$$.

Như vậy trong trường hợp này $$n \in \{3; 5; 15\}$$.

Nếu $$n$$ chẵn ta viết $$n = 2^k m$$ với $$k, m \in \mathbb{N}^*$$ và $$m$$ lẻ. Chọn $$x = m + 2$$ thì $$\gcd(x, n) = 1$$ và khi đó ta có $$m \mid n$$ và $$n \mid (m + 2)^4 - 1$$ nên $$m \mid (m + 2)^4 - 1$$, kéo theo $$m \mid 15$$. Từ đó $$m \in \{1; 3; 5; 15\}$$. Lần lượt xét các khả năng của $$m$$:

- $$m = 1$$ thì $$n = 2^k$$ khi đó chọn $$x = 3$$ thì $$\gcd(x, n) = 1$$ và do đó $$2^k = n \mid 3^4 - 1 = 80$$. Suy ra $$k \in \{1; 2; 3; 4\}$$ tương ứng với $$n \in \{2; 4; 8; 16\}$$. Kiểm tra trực tiếp thì các giá trị này đều thỏa mãn do $$x^4 \equiv 1$$ theo các modulo $$2, 4, 8, 16$$ với mọi $$x$$ lẻ.
- $$m = 3$$ thì $$n = 3 \cdot 2^k$$ khi đó chọn $$x = 5$$ thì $$\gcd(x, n) = 1$$ và $$3 \cdot 2^k = n \mid 5^4 - 1 = 624$$. Suy ra $$k \in \{1; 2; 3; 4\}$$ tương ứng với $$n \in \{6; 12; 24; 48\}$$. Các giá trị này đều thỏa mãn.
- $$m = 5$$ thì $$n = 5 \cdot 2^k$$ khi đó chọn $$x = 3$$ thì $$\gcd(x, n) = 1$$ và $$5 \cdot 2^k = n \mid 3^4 - 1 = 80$$. Suy ra $$k \in \{1; 2; 3; 4\}$$ tương ứng với $$n \in \{10; 20; 40; 80\}$$. Các giá trị này đều thỏa mãn.
- $$m = 15$$ thì $$n = 15 \cdot 2^k$$ khi đó chọn $$x = 7$$ thì $$\gcd(x, n) = 1$$ và $$15 \cdot 2^k = n \mid 7^4 - 1 = 2400$$. Suy ra $$k \in \{1; 2; 3; 4; 5\}$$ tương ứng với $$n \in \{30; 60; 120; 240; 480\}$$. Chỉ có giá trị $$n = 480$$ không thỏa mãn vì nếu chọn $$x = 11$$ thì $$\gcd(x, n) = 1$$ nhưng $$11^4 - 1$$ không chia hết cho $$480$$.

Vậy các giá trị cần tìm của $$n$$ là tất cả các ước dương của $$240$$.

**Nhận xét.** Bài toán này có ít bạn tham gia giải. Đáng tiếc chỉ có một bạn giải đúng mặc dù tất cả lời giải đều tìm ra đáp số $$n$$ là ước nguyên dương của $$240$$. Bạn cho lời giải đúng là: *Nguyễn Khôi Nguyên*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**.

*NGUYỄN TIẾN LÂM*

**Bài 6(274).** Tìm giá trị của tham số $$a, b$$ để hệ phương trình sau có nghiệm duy nhất

$$\begin{cases} xy + z = a \\ x^2 y^2 z + z^2 = b \\ x^4 + y^4 + z^3 = 8. \end{cases}$$

**Lời giải.** Dễ thấy nếu $$(x_0, y_0, z_0)$$ là một nghiệm của hệ thì $$(-x_0, -y_0, z_0)$$ cũng là nghiệm của hệ.

Để hệ phương trình có nghiệm duy nhất thì $$x_0 = -x_0$$, $$y_0 = -y_0$$ hay $$x_0 = y_0 = 0$$.

Thay vào hệ phương trình ta được $$z_0 = 2$$ và $$a = 2, b = 4$$.

Ta sẽ chứng minh khi $$a = 2, b = 4$$ thì hệ phương trình có nghiệm duy nhất.

Thật vậy, với $$a = 2, b = 4$$ hệ đã cho trở thành

$$\begin{cases} xy + z = 2 \\ x^2 y^2 z + z^2 = 4 \\ x^4 + y^4 + z^3 = 8. \end{cases}$$

Từ $$xy + z = 2$$ ta có $$xy = 2 - z$$.

Thay vào phương trình thứ hai ta được $$(2 - z)^2 z + z^2 = 4$$ hay $$z^3 - 3z^2 + 4z - 4 = 0$$ hay $$(z - 2)(z^2 - z + 2) = 0$$, suy ra $$z = 2$$.

Với $$z = 2$$ ta có $$xy = 0$$, $$x^4 + y^4 = 0$$, suy ra $$x = y = 0$$ (thỏa mãn).

Do đó $$(x, y, z) = (0, 0, 2)$$ là nghiệm duy nhất.

Vậy $$a = 2, b = 4$$ là giá trị thỏa mãn hệ phương trình có nghiệm duy nhất.

**Nhận xét.** Đây là bài toán đại số hay nhưng không khó. Hầu hết các lời giải gửi về tòa soạn đều tìm được cụ thể giá trị của tham số $$a, b$$. Tuy nhiên chỉ một số ít các bạn chỉ ra với giá trị vừa tìm được thì hệ phương trình có nghiệm duy nhất, đó là điều kiện đủ bắt buộc phải làm. Các bạn sau có lời giải đúng, chi tiết: *Chu Ngọc Ánh*, *Nguyễn Thanh Mai*, *Vũ Tuấn Minh*, 9A, THCS Lý Nam Đế, Vạn Xuân, **Phú Thọ**; *Mai Thiện Ân*, 9B, THCS Chu Văn An, Nga Sơn, **Thanh Hóa**; *Hoàng Đức Minh*, 8C, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**.

*HOÀNG LÊ NHẬT TÙNG*

**Bài 7(274).** Cho các số thực không âm $$a, b, c$$ thỏa mãn $$ab + bc + ca > 0$$. Chứng minh rằng

$$ab + bc + ca + \frac{12}{ab + bc + ca} \ge \frac{8\sqrt{3(ab + bc + ca)} - 3abc}{a + b + c}.$$

**Lời giải.** Bất đẳng thức cần chứng minh có thể được viết lại thành

$$(ab + bc + ca)(a + b + c) + 3abc + \frac{12(a + b + c)}{ab + bc + ca} \ge 8\sqrt{3(ab + bc + ca)}.$$

Chú ý rằng

$$(ab + bc + ca)(a + b + c) + 3abc = a(b + c)^2 + b(c + a)^2 + c(a + b)^2.$$

Bất đẳng thức trên tương đương với

$$a(b + c)^2 + b(c + a)^2 + c(a + b)^2 + \frac{12(a + b + c)}{ab + bc + ca} \ge 8\sqrt{3(ab + bc + ca)}. \quad (1)$$

Sử dụng bất đẳng thức AM-GM, ta có

$$a(b + c)^2 + \frac{12a}{ab + bc + ca} \ge \frac{4\sqrt{3}\,a(b + c)}{\sqrt{ab + bc + ca}},$$

$$b(c + a)^2 + \frac{12b}{ab + bc + ca} \ge \frac{4\sqrt{3}\,b(c + a)}{\sqrt{ab + bc + ca}},$$

$$c(a + b)^2 + \frac{12c}{ab + bc + ca} \ge \frac{4\sqrt{3}\,c(a + b)}{\sqrt{ab + bc + ca}}.$$

Cộng các bất đẳng thức trên lại theo vế, ta thu được ngay bất đẳng thức $$(1)$$. Từ đó, ta có điều phải chứng minh.

**Nhận xét.** Rất tiếc không có bạn nào đưa ra lời giải đúng cho bài toán này.

*VÕ QUỐC BÁ CẨN*

**Bài 8(274).** Cho tứ giác lồi $$ABCD$$ có $$\widehat{BAC} = 2\widehat{ACD}$$, $$\widehat{DAC} = 2\widehat{BCA}$$ và $$AB = AD$$. Chứng minh rằng $$BC = CD$$.

**Lời giải.** Gọi $$E$$ là một điểm trên $$AB$$ sao cho $$\widehat{BCE} = \widehat{ACB}$$, với $$A$$ và $$E$$ nằm ở hai phía khác nhau của đường thẳng $$BC$$. Gọi $$F$$ là một điểm trên $$AD$$ sao cho $$\widehat{FCD} = \widehat{ACD}$$, với $$A$$ và $$F$$ nằm ở hai phía khác nhau của đường thẳng $$CD$$.

<figure class="ttt-figure">
  <img src="/public/ttt/276/figures/giai-dap-toan-ki-truoc-fig2.svg" alt="Tứ giác lồi ABCD với các điểm E, F trên các tia AB, AD">
  <figcaption>Hình vẽ lời giải Bài 8(274).</figcaption>
</figure>

Vì $$CB$$ là phân giác của góc $$ACE$$, ta có $$\dfrac{EB}{EC} = \dfrac{AB}{AC}$$.

Vì $$CD$$ là phân giác của góc $$ACF$$, ta có $$\dfrac{FD}{FC} = \dfrac{AD}{AC}$$.

Mà $$AB = AD$$ nên ta có $$\dfrac{EB}{EC} = \dfrac{FD}{FC}$$.

Kết hợp với $$\widehat{BEC} = \widehat{DFC}$$, suy ra các tam giác $$EBC$$ và $$FDC$$ đồng dạng nên $$\widehat{EBC} = \widehat{FDC}$$, dẫn đến $$\widehat{ABC} = \widehat{ADC}$$ và $$\widehat{BCA} = \widehat{BCE} = \widehat{DCF} = \widehat{ACD}$$.

Như vậy $$\widehat{BAC} = \widehat{DAC}$$ và vì $$AB = AD$$ nên $$\triangle ABC = \triangle ADC$$, suy ra $$BC = CD$$.

**Nhận xét.** Bài toán không khó và có nhiều cách giải. Xin nêu tên các bạn có lời giải đúng: *Hà Đức Duy Minh*, 8C1, THCS Archimedes, Trung Yên; *Vũ Bảo Linh*, AE8.1, THCS Nam Từ Liêm, Từ Liêm; *Ngô Việt Hoàng*, *Bùi Hải Phong*, 8A5, THCS Trưng Vương, Quang Minh, **Hà Nội**; *Phạm Minh Hải*, 9B, *Phạm Quý Quân*, 9D, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Kim Hồng Dương*, 8A6, THCS Yên Lạc, Tam Hồng, **Phú Thọ**; *Đào Duy Thành Công*, 9A1, THCS Lê Văn Thịnh, Gia Bình; *Nguyễn Khôi Nguyên*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Phùng Quang Minh*, *Mai Nam Phong*, *Ngọ Mạnh Quân*, 8K, THCS Trần Mai Ninh, Hạc Thành, **Thanh Hoá**; *Hoàng Đức Minh*, *Thái Hải Nam*, 8C, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**.

*LƯU CÔNG ĐÔNG*

### ĐƯỢC THƯỞNG KÌ NÀY — Thi giải toán qua thư

*Nguyễn Duy Hưng*, 7A4, THCS Tam Dương, Tam Dương, **Phú Thọ**; *Lê Minh Khoa*, 7/10, THCS Tân Xuân, Xuân Thới Sơn, **TP. Hồ Chí Minh**; *Trương Thùy Chi*, 7A1, *Nguyễn Khôi Nguyên*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Gia Vĩnh*, 6A1, THCS Phú Đô, Từ Liêm; *Phạm Quốc Vinh*, 6C2B, THCS Archimedes Academy, Yên Hòa, **Hà Nội**; *Nguyễn Phạm Khánh Hà*, 7A, THCS Bình Thịnh, Đức Thọ, **Hà Tĩnh**; *Trương Đình Quốc Anh*, *Bùi Hữu Anh Quân*, 7E, THCS Lý Nhật Quang, Đô Lương; *Lê Ngọc Hoàng Bảo*, 7A, THCS Tôn Quang Phiệt, Đại Đồng; *Đặng Văn Hoàng*, *Nguyễn Việt Anh*, 7A1, THCS Quán Hành, Nghi Lộc; *Dương Ngô Minh Đức*, 7B, *Hoàng Đức Minh*, 8C, THCS Đặng Thai Mai, Trường Vinh; *Phan La Vy*, 6C, THCS Bạch Liêu, Yên Thành, **Nghệ An**.
