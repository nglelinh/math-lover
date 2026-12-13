---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 276)"
issue: "278-279"
section: "Kết quả Giải toán qua thư"
author: "Nguyễn Việt Hải"
pages: "32"
order: 320
permalink: /ttt/278-279/32-ket-qua-giai-toan-qua-thu-276/
---

## Bài 1(276)

**Đề bài.** Tìm tất cả các cặp số nguyên tố $$(a, b)$$ sao cho $$a + 1$$ chia hết cho $$b$$ đồng thời $$b + 3$$ chia hết cho $$a$$.

**Lời giải.** Ta giải bài toán tổng quát hơn: Tìm tất cả các cặp số nguyên $$(a, b)$$ với $$a > 1$$ và $$b > 1$$ sao cho $$a + 1$$ chia hết cho $$b$$ đồng thời $$b + 3$$ chia hết cho $$a$$.

Từ giả thiết ta có $$a + 1 = bm$$, $$b + 3 = an$$ với $$m, n$$ là các số nguyên dương và dễ thấy $$a, b$$ khác tính chẵn, lẻ.

- Nếu $$a = 2$$ ta có $$bm = 3$$, suy ra $$b = 3$$, $$m = 1$$, kéo theo $$2n = 6$$, suy ra $$n = 3$$ (thỏa mãn).
- Nếu $$b = 2$$ ta có $$an = 5$$, suy ra $$a = 5$$, $$n = 1$$, kéo theo $$2m = 6$$, suy ra $$m = 3$$ (thỏa mãn).

Xét $$a \ge 3$$, $$b \ge 3$$, ta có $$an + bm = a + b + 4$$ hay

$$a(n - 1) + b(m - 1) = 4. \qquad (*)$$

Dễ thấy đẳng thức $$(*)$$ không xảy ra với $$m = n = 1$$ còn với $$m > 1, n > 1$$ thì ta thấy

$$4 = a(n - 1) + b(m - 1) \ge a + b \ge 6 \quad \text{(mâu thuẫn)}.$$

Do đó ta phải có $$m = 1$$ hoặc $$n = 1$$.

- Với $$m = 1$$ thì $$a(n - 1) = 4$$, suy ra $$a = 4$$, $$n = 2$$, kéo theo $$b = 5$$.
- Với $$n = 1$$ thì $$b(m - 1) = 4$$, suy ra $$b = 4$$, $$m = 2$$, kéo theo $$a = 7$$.

Vậy có bốn cặp số nguyên $$(a, b)$$ thỏa mãn bài toán tổng quát là $$(2, 3); (5, 2); (4, 5); (7, 4)$$.

Trở lại bài toán ban đầu, với $$(a, b)$$ là cặp số nguyên tố thì ta có hai cặp số thỏa mãn là: $$(2, 3)$$ và $$(5, 2)$$.

### Nhận xét

Các bạn sau có lời giải đúng: *Nguyễn Gia Vĩnh*, 6A1, THCS Phú Đô, Từ Liêm, **Hà Nội**; *Nguyễn Duy Nghĩa*, 6C, THCS Lý Tự Trọng, Bình Nguyên, **Phú Thọ**; *Lê Đức Dũng*, *Lại Thành Đạt*, *Đinh Trung Đức*, *Bùi Gia Hưng*, *Nguyễn Tuấn Kiệt*, *Nguyễn Phúc Lâm*, *Nguyễn An Phú*, 7A, *Nguyễn Tuấn Minh*, *Nguyễn Bảo Ngân*, 7B, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Trương Thị Yến*, 7A2, THCS Yên Phong, Yên Phong; *Quách Kim Bảo*, 7A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Nguyễn Phúc Hưng*, *Nguyễn Hà Vy*, *Nguyễn Đình Lộc*, *Nguyễn Đình Sơn Lâm*, *Nguyễn Quốc Anh Thái*, *Đặng Văn Hoàng*, 7A1, THCS Quán Hành, Nghi Lộc; *Nguyễn Hữu An*, 6A, *Nguyễn Trọng Toàn*, 6C, *Trần Sơn Hà*, 7D, THCS Đặng Thai Mai, Trường Vinh; *Nguyễn Kim Tài An*, *Trương Đình Quốc Anh*, *Hoàng Sang*, 7E, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Lê Minh Khoa*, 7/10, THCS Tân Xuân, Xuân Thới Sơn, **TP. Hồ Chí Minh**.

*NGUYỄN VIỆT HẢI*

## Bài 2(276)

**Đề bài.** Tìm tất cả các bộ ba số nguyên tố $$(x, y, z)$$ sao cho $$6xyz = (x + 3)(y + 2)(z + 1)$$.

**Lời giải.** Với $$x = 2$$ ta có $$12yz = 5(y + 2)(z + 1)$$, suy ra $$yz \vdots 5$$.

- $$y = 5$$ thì $$60z = 35(z + 1)$$ hay $$5z = 7$$ (không tồn tại số nguyên tố $$z$$ thỏa mãn).
- $$z = 5$$ thì $$60y = 30(y + 2)$$, suy ra $$y = 2$$ (thỏa mãn).

Với $$x \ge 3$$ ta có $$6xyz \le (x + x)(y + 2)(z + 1)$$ hay $$3yz \le (y + 2)(z + 1)$$ hay $$(y - 1)(2z - 1) \le 3$$.

Mặt khác, dễ thấy $$(y - 1)(2z - 1) \ge 3$$ với mọi $$y, z$$ là số nguyên tố.

*(Còn tiếp trang sau)*

Do đó $$(y - 1)(2z - 1) = 3$$, suy ra $$y = z = 2$$, kéo theo $$x = 3$$.

Vậy có hai bộ số nguyên tố $$(x, y, z)$$ thỏa mãn là $$(2, 2, 5)$$ và $$(3, 2, 2)$$.

**Nhận xét.** Các bạn sau có lời giải đúng: *Nguyễn Gia Vĩnh*, 6A1, THCS Phú Đô, Từ Liêm; *Phạm Quốc Vinh*, 6C2B, THCS Archimedes Academy, Yên Hòa, **Hà Nội**; *Nguyễn Hoàng Tùng*, 6A6, THCS Yên Lạc, Tam Hồng; *Nguyễn Duy Nghĩa*, 6C, THCS Lý Tự Trọng, Bình Nguyên, **Phú Thọ**; *Quách Kim Bảo*, 7A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Thái Khắc Tuấn Bách*, *Nguyễn Tất Trí Dũng*, 6A, *Trương Đình Quốc Anh*, 7E, THCS Lý Nhật Quang, Đô Lương; *Phan La Vy*, 6C, THCS Bạch Liêu, Yên Thành; *Đặng Văn Hoàng*, 7A1, THCS Quán Hành, Nghi Lộc; *Đặng Phương Chi*, 7B, *Trần Sơn Hà*, 7D, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**; *Lê Minh Khoa*, 7/10, THCS Tân Xuân, Xuân Thới Sơn, **TP. Hồ Chí Minh**.

*NGUYỄN NGỌC HÂN*

## Bài 3(276)

Cho tổng $$S$$ gồm 2027 số hạng

$$
S = \frac{2}{2026 + 1} + \frac{2^2}{2026^2 + 1} + \frac{2^3}{2026^{2^2} + 1} + \dots + \frac{2^{2027}}{2026^{2^{2026}} + 1}.
$$

Hãy so sánh $$S$$ với $$\frac{2}{2025}$$.

**Lời giải.** Với $$m, k$$ là các số tự nhiên lớn hơn 1, ta có $$\frac{m}{k - 1} - \frac{m}{k + 1} = \frac{2m}{k^2 - 1}$$, suy ra

$$
\frac{m}{k + 1} = \frac{m}{k - 1} - \frac{2m}{k^2 - 1}.
$$

Lần lượt thay $$k$$ bởi $$2026;\ 2026^2;\ 2026^{2^2};\ \dots;\ 2026^{2^{2026}}$$ và $$m$$ tương ứng bởi $$2;\ 2^2;\ 2^3;\ \dots;\ 2^{2027}$$, ta được:

$$
\begin{aligned}
\frac{2}{2026 + 1} &= \frac{2}{2026 - 1} - \frac{2^2}{2026^2 - 1}; \\
\frac{2^2}{2026^2 + 1} &= \frac{2^2}{2026^2 - 1} - \frac{2^3}{2026^{2^2} - 1}; \\
\frac{2^3}{2026^{2^2} + 1} &= \frac{2^3}{2026^{2^2} - 1} - \frac{2^4}{2026^{2^3} - 1};\ \dots; \\
\frac{2^{2027}}{2026^{2^{2026}} + 1} &= \frac{2^{2027}}{2026^{2^{2026}} - 1} - \frac{2^{2028}}{2026^{2^{2027}} - 1}.
\end{aligned}
$$

Cộng theo vế các đẳng thức trên ta được

$$
S = \frac{2}{2026 - 1} - \frac{2^{2028}}{2026^{2^{2027}} - 1} < \frac{2}{2025}.
$$

**Nhận xét.** Các bạn sau có lời giải đúng: *Nguyễn Gia Vĩnh*, 6A1, THCS Phú Đô, Từ Liêm, **Hà Nội**; *Quách Kim Bảo*, 7A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Trương Đình Quốc Anh*, 7E, THCS Lý Nhật Quang, Đô Lương; *Đặng Văn Hoàng*, *Nguyễn Hà Vy*, 7A1, THCS Quán Hành, Nghi Lộc; *Đặng Phương Chi*, 7B, *Trần Sơn Hà*, 7D, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**; *Nguyễn Hoàng Thiên Phúc*, 7/2, THCS Bạc Liêu, **Cà Mau**.

*HOÀNG LÊ NHẬT TÙNG*

## Bài 4(276)

Cho tam giác $$ABC$$ có $$\widehat{BAC} > 90^\circ$$ và $$AB > AC$$. Lấy điểm $$K$$ sao cho điểm $$A$$ nằm bên trong tam giác $$KBC$$ và $$\widehat{ABK} = \frac{1}{2}\widehat{ABC},\ \widehat{ACK} = \frac{1}{2}\widehat{ACB}$$. Tia $$BA$$ cắt đoạn thẳng $$CK$$ ở $$D$$, tia $$CA$$ cắt đoạn thẳng $$BK$$ ở $$E$$. Giả sử $$AD = AE$$, khi đó hãy tính số đo của góc $$BKC$$.

**Lời giải.** Gọi $$O$$ là giao điểm ba đường phân giác trong của tam giác $$ABC$$. Kết hợp giả thiết, ta có

$$
\widehat{ABK} = \widehat{ABO} = \widehat{OBC} = \frac{1}{3}\widehat{KBC} \quad \text{và} \quad \widehat{ACK} = \widehat{ACO} = \widehat{OCB} = \frac{1}{3}\widehat{KCB}.
$$

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/cont-35-fig1.svg" alt="Hình vẽ Bài 4(276)" />
  <figcaption>Hình vẽ Bài 4(276): Tam giác \(KBC\) chứa điểm \(A\), tâm nội tiếp \(O\) và điểm \(I\) trên \(AB\).</figcaption>
</figure>

Vì $$AB > AC$$ nên tồn tại điểm $$I$$ nằm giữa $$A$$ và $$B$$ sao cho $$AI = AC$$.

Dễ thấy $$\triangle AIE = \triangle ACD$$ (c.g.c) và $$\triangle AIO = \triangle ACO$$ (c.g.c).

Từ đó suy ra $$\widehat{AIE} = \widehat{ACD} = \widehat{ACO} = \widehat{AIO}$$.

Do $$\widehat{AIE} = \widehat{AIO}$$ nên $$\widehat{BIE} = \widehat{BIO}$$, suy ra $$\triangle BIE = \triangle BIO$$ (g.c.g), suy ra $$IE = IO$$, dẫn đến $$\triangle AIE = \triangle AIO$$ (c.g.c), suy ra $$\widehat{IAE} = \widehat{IAO} = \widehat{OAC} = 60^\circ$$, kéo theo $$\widehat{BAC} = 120^\circ$$.

Từ đó ta có

$$
\widehat{KBC} + \widehat{KCB} = \frac{3}{2}(\widehat{ABC} + \widehat{ACB}) = 90^\circ, \text{ suy ra } \widehat{BKC} = 90^\circ.
$$

**Nhận xét.** Bài toán không khó nhưng rất tiếc một số bạn cho lời giải chưa hoàn chỉnh.

*QUANG ANH*

## Bài 5(276)

Có 100 lá bài ghi số 2 và 100 lá bài ghi số 3. Mỗi lá bài được tô bởi đúng một trong ba màu: xanh, đỏ hoặc vàng một cách tùy ý. Tìm số nguyên dương $$k$$ lớn nhất để dù tô như thế nào đi chăng nữa, luôn tồn tại một vài lá bài được tô cùng màu mà tổng các số ghi trên các lá bài đó bằng $$k$$.

**Lời giải.** Tổng các số trên 200 lá bài là 500.

Nếu tô 83 lá bài ghi số 2 bởi màu đỏ, 55 lá bài ghi số 3 và 1 lá bài ghi số 2 bởi màu vàng, phần còn lại tô màu xanh thì tổng các số ghi trên các lá của từng màu là 166, 167, 167. Suy ra $$k \le 167$$.

Tô 100 lá bài ghi số 3 màu đỏ, 50 lá bài ghi số 2 màu xanh, 50 lá số 2 màu vàng thì $$k = 167, 166, 164, 163$$ không thỏa mãn vì tất cả các số này đều lớn hơn 100 và đều không chia hết cho 3.

Tô 100 lá bài ghi số 2 màu đỏ, 50 lá bài ghi số 3 màu xanh, 50 lá bài ghi số 3 màu vàng thì $$k = 165$$ không thỏa mãn.

Từ các lập luận trên ta suy ra $$k \le 162$$.

Ta chứng minh với mọi cách tô luôn tìm được tập con các lá bài cùng màu có tổng bằng 162.

Không mất tính tổng quát, giả sử tổng các số ghi trên các lá bài màu đỏ là lớn nhất trong ba màu. Gọi $$x, y$$ lần lượt là số lá bài ghi số 2, 3 được tô màu đỏ. Vì tổng các số ghi trên tất cả các lá bài là 500 nên tổng các số ghi trên lá bài màu đỏ không nhỏ hơn 167, tức $$2x + 3y \ge 167$$.

Nếu $$y \ge 54$$, chọn 54 lá ghi số 3 được tô màu đỏ thỏa mãn.

Nếu $$y \le 53$$ thì $$x \ge \frac{167 - 3y}{2}$$. Với $$y$$ chẵn, chọn $$y$$ lá bài ghi số 3 và $$\frac{162 - 3y}{2}$$ lá bài ghi số 2. Với $$y$$ lẻ, chọn $$y - 1$$ lá bài ghi số 3 và $$\frac{165 - 3y}{2}$$ lá bài ghi số 2 thỏa mãn.

**Nhận xét.** Chỉ có bạn sau đưa ra lời giải đúng: *Thái Hải Nam*, 8C, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**.

*NGUYỄN TIẾN LÂM*

## Bài 6(276)

Cho các số thực dương $$a, b, c$$ thỏa mãn $$ab^2 + bc^2 + ca^2 + a^2 + b^2 + c^2 = abc + 1$$. Chứng minh rằng

$$
\sqrt{3a + b^2 + b} + \sqrt{3b + c^2 + c} + \sqrt{3c + a^2 + a} \le a + b + c + 3.
$$

**Lời giải.** Giả thiết bài toán có thể viết lại thành

$$
b(ab + b + a + 1) + c(bc + b + c + 1) + a(ca + c + a + 1) = abc + ab + bc + ca + a + b + c + 1
$$

$$
\Leftrightarrow b(a + 1)(b + 1) + c(b + 1)(c + 1) + a(c + 1)(a + 1) = (a + 1)(b + 1)(c + 1)
$$

$$
\Leftrightarrow \frac{b}{c + 1} + \frac{c}{a + 1} + \frac{a}{b + 1} = 1
$$

$$
\Leftrightarrow \frac{3a}{b + 1} + b + \frac{3b}{c + 1} + c + \frac{3c}{a + 1} + a = a + b + c + 3
$$

$$
\Leftrightarrow \frac{3a + b^2 + b}{b + 1} + \frac{3b + c^2 + c}{c + 1} + \frac{3c + a^2 + a}{a + 1} = a + b + c + 3.
$$

Sử dụng bất đẳng thức Bunyakovsky, ta có

$$
\begin{aligned}
\left(\sqrt{3a + b^2 + b} + \sqrt{3b + c^2 + c} + \sqrt{3c + a^2 + a}\right)^2 &\le (b + 1 + c + 1 + a + 1)\left(\frac{3a + b^2 + b}{b + 1} + \frac{3b + c^2 + c}{c + 1} + \frac{3c + a^2 + a}{a + 1}\right) \\
&= (a + b + c + 3)(a + b + c + 3) = (a + b + c + 3)^2.
\end{aligned}
$$

Suy ra

$$
\sqrt{3a + b^2 + b} + \sqrt{3b + c^2 + c} + \sqrt{3c + a^2 + a} \le a + b + c + 3.
$$

Dấu đẳng thức xảy ra khi $$a = b = c = \frac{1}{2}$$.

**Nhận xét.** Đây là một bài toán bất đẳng thức hay nhưng không khó. Ý tưởng chính của bài toán là tách ghép giả thiết rồi sử dụng bất đẳng thức Bunyakovsky để chứng minh. Các bạn sau có lời giải đúng: *Bùi Hải Phong*, 8A5, THCS Trưng Vương, Quang Minh, **Hà Nội**; *Phùng Quang Minh*, 8K, THCS Trần Mai Ninh, Hạc Thành, **Thanh Hóa**.

*VÕ QUỐC BÁ CẨN*

## Bài 7(276)

Với $$a, b, c$$ là các số thực dương thỏa mãn $$a + b + c = 3$$, tìm giá trị lớn nhất của biểu thức

$$
P = \frac{a + b}{\sqrt{a^2 + ab + b^2 + 3}} + \frac{b + c}{\sqrt{b^2 + bc + c^2 + 3}} + \frac{c + a}{\sqrt{c^2 + ca + a^2 + 3}}.
$$

**Lời giải.** Ta có

$$
a^2 + ab + b^2 + 3 - 3(a + b) = \frac{1}{2}(a - 1)^2 + \frac{1}{2}(b - 1)^2 + \frac{1}{2}(a + b - 2)^2 \ge 0
$$

với mọi $$a, b$$ dương.

Do đó $$\sqrt{a^2 + ab + b^2 + 3} \ge \sqrt{3(a + b)}$$.

Suy ra $$\frac{a + b}{\sqrt{a^2 + ab + b^2 + 3}} \le \frac{a + b}{\sqrt{3(a + b)}} = \frac{\sqrt{a + b}}{\sqrt{3}}$$.

Thiết lập các bất đẳng thức tương tự rồi cộng theo vế ta thu được

$$
P \le \frac{1}{\sqrt{3}}\left(\sqrt{a + b} + \sqrt{b + c} + \sqrt{c + a}\right) \le \frac{1}{\sqrt{3}}\sqrt{3(a + b + b + c + c + a)} = \sqrt{6}.
$$

Hơn nữa $$P = \sqrt{6}$$ khi $$a = b = c = 1$$.

Vậy giá trị lớn nhất của $$P$$ là $$\sqrt{6}$$.

**Nhận xét.** Đây là một bài bất đẳng thức khá cơ bản và không khó nên có rất nhiều lời giải gửi về tòa soạn. Xin tuyên dương các bạn sau cho lời giải đúng, trình bày sạch đẹp: *Lê Bảo Long*, 8A5, THCS Trưng Vương, Quang Minh, **Hà Nội**; *Nguyễn Quý Đức*, *Phạm Quý Quân*, 9D, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Nguyễn Thế Minh*, 8A1, THCS Nguyễn Đăng Đạo, Kinh Bắc; *Lê Nguyễn Ngọc Diệp*, 9A1, THCS Lê Văn Thịnh, Gia Bình; *Nguyễn Khôi Nguyên*, *Đỗ Mạnh Phong*, 9A1, *Lê Huy Hoàng*, 9A2, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Chu Ngọc Ánh*, *Nguyễn Thanh Mai*, 9A, THCS Lý Nam Đế, Vạn Xuân, **Phú Thọ**; *Phùng Quang Minh*, 8K, THCS Trần Mai Ninh, Hạc Thành, **Thanh Hóa**; *Lê Ngọc Bảo Khanh*, *Đặng Ngọc Minh*, *Hoàng Đức Minh*, *Thái Hải Nam*, 8C, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**; *Trần Gia Bảo*, *Lê Việt Hoàng*, *Trần Thị Thanh Ngân*, 8D, *Nguyễn Minh Triết*, *Hoàng Lê Anh Tuấn*, 9A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Quang Minh*, 8/1; *Lâm Xuân Bách*, 8/3, *Lê Trần Quỳnh Anh*, 9/2, THCS Bạc Liêu, **Cà Mau**.

*ĐÀO VĂN NAM*

## Bài 8(276)

Cho tam giác nhọn $$ABC$$ không cân nội tiếp đường tròn $$(O)$$, ngoại tiếp đường tròn $$(I)$$. Gọi $$D$$ là tiếp điểm của đường tròn $$(I)$$ với cạnh $$BC$$. Lấy $$M, N$$ thuộc đường tròn $$(I)$$ sao cho $$DM, DN$$ tương ứng vuông góc với $$AB, AC$$. Chứng minh rằng đường thẳng $$AO$$ vuông góc với $$MN$$.

**Lời giải.** Gọi $$BE, CF$$ là các đường cao và $$H$$ là trực tâm của tam giác $$ABC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/cont-35-fig2.svg" alt="Hình vẽ Bài 8(276)" />
  <figcaption>Hình vẽ Bài 8(276): Tam giác nhọn \(ABC\) nội tiếp \((O)\), ngoại tiếp \((I)\) và các điểm \(D, E, F, H, M, N\).</figcaption>
</figure>

Vì $$MD \perp AB,\ CF \perp AB$$ nên $$MD \parallel CF$$.

Ta có $$\widehat{MND} = \widehat{MDB}$$ do cùng chắn cung $$MD$$ của đường tròn $$(I)$$.

$$\widehat{MDB} = \widehat{FCB}$$ do $$MD \parallel CF$$.

$$\widehat{FCB} = \widehat{FEH}$$ do tứ giác $$BCEF$$ nội tiếp.

Suy ra $$\widehat{MND} = \widehat{FEH}$$.

Tương tự, $$\widehat{NMD} = \widehat{EFH}$$.

Do đó các tam giác $$MND$$ và $$FEH$$ đồng dạng.

Vì $$MD \parallel FH,\ ND \parallel EH$$ nên $$MN \parallel FE$$.

Mặt khác $$AO \perp EF$$ (kết quả quen thuộc) nên $$AO \perp MN$$.

**Nhận xét.** Các bạn sau có lời giải đúng: *Mai Chí Thành*, 9C1, THCS Archimedes Academy, Yên Hòa, **Hà Nội**; *Lê Gia Hưng*, *Nguyễn Bá Tùng Long*, 9A, *Phạm Minh Hải*, 9B, *Nguyễn Quý Đức*, *Phạm Quý Quân*, 9D, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Lê Nguyễn Ngọc Diệp*, 9A1, THCS Lê Văn Thịnh, Gia Bình; *Nguyễn Khôi Nguyên*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Thanh Mai*, 9A, THCS Lý Nam Đế, Vạn Xuân, **Phú Thọ**; *Phùng Quang Minh*, 8K, THCS Trần Mai Ninh, Hạc Thành, **Thanh Hóa**; *Hoàng Lê Anh Tuấn*, 9A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**.

*LƯU CÔNG ĐÔNG*

## Được thưởng kì này — Thi giải toán qua thư

*Nguyễn Gia Vĩnh*, 6A1, THCS Phú Đô, Từ Liêm; *Mai Chí Thành*, 9C1, THCS Archimedes Academy, Yên Hòa, **Hà Nội**; *Nguyễn Quý Đức*, *Phạm Quý Quân*, 9D, THCS Lê Quý Đôn, Lê Thanh Nghị, **Hải Phòng**; *Lê Nguyễn Ngọc Diệp*, 9A1, THCS Lê Văn Thịnh, Gia Bình; *Nguyễn Khôi Nguyên*, 9A1, THCS Yên Phong, Yên Phong; *Quách Kim Bảo*, 7A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Nguyễn Duy Nghĩa*, 6C, THCS Lý Tự Trọng, Bình Nguyên; *Nguyễn Thanh Mai*, 9A, THCS Lý Nam Đế, Vạn Xuân, **Phú Thọ**; *Phùng Quang Minh*, 8K, THCS Trần Mai Ninh, Hạc Thành, **Thanh Hóa**; *Đặng Văn Hoàng*, 7A1, THCS Quán Hành, Nghi Lộc; *Trần Sơn Hà*, 7D, *Thái Hải Nam*, 8C, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**; *Hoàng Lê Anh Tuấn*, 9A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Lê Minh Khoa*, 7/10, THCS Tân Xuân, Xuân Thới Sơn, **TP. Hồ Chí Minh**.
