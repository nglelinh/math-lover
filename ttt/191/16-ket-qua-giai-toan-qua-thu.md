---
layout: ttt_article
title: "Kết quả: Giải toán qua thư (TTT2 số 188+189)"
slug: "16-ket-qua-giai-toan-qua-thu"
section: "Kết quả"
author: "Phùng Kim Dung"
issue: 191
month: 1
year: 2019
magazine_pages: "16–20"
lang: vi
permalink: /ttt/191/16-ket-qua-giai-toan-qua-thu/
---

**Bài 1(188+189).** Tìm các số nguyên $$x$$ sao cho $$\dfrac{x - 1}{9x + 7}$$ là bình phương của một phân số.

**Lời giải.** Đặt $$\dfrac{x - 1}{9x + 7} = \left(\dfrac{a}{b}\right)^2$$ với $$a, b \in \mathbb{N}$$, $$b \ne 0$$, $$(a, b) = 1$$.

- Nếu $$a = 0$$ thì $$x = 1$$.
- Nếu $$a \ne 0$$, ta có $$x - 1 = a^2 k$$, $$9x + 7 = b^2 k$$, $$k \in \mathbb{Z}$$, ($$k \ne 0$$).

Suy ra $$9x + 7 - 9(x - 1) = b^2 k - 9a^2 k \Leftrightarrow 16 = k(b - 3a)(b + 3a)$$.

Vì $$b + 3a > 0$$, $$b + 3a > b - 3a$$ và $$b + 3a$$, $$b - 3a$$ cùng tính chẵn lẻ nên ta có bảng sau:

| $$b + 3a$$ | $$b - 3a$$ | $$k$$ | $$a$$ | $$b$$ |
| :---: | :---: | :---: | :---: | :---: |
| $$8$$ | $$2$$ | $$1$$ | $$1$$ | $$5$$ |
| $$8$$ | $$-2$$ | $$-1$$ | $$\dfrac{5}{3}$$ | $$3$$ |
| $$4$$ | $$2$$ | $$2$$ | $$\dfrac{1}{3}$$ | $$3$$ |
| $$4$$ | $$-2$$ | $$-2$$ | $$1$$ | $$1$$ |
| $$2$$ | $$-4$$ | $$-2$$ | $$1$$ | $$-1$$ |
| $$2$$ | $$-8$$ | $$-1$$ | $$\dfrac{5}{3}$$ | $$-3$$ |

Đối chiếu với điều kiện $$a, b \in \mathbb{N}$$ ta chọn được:

- Với $$a = 1, b = 5, k = 1$$ ta có $$x = 2$$.
- Với $$a = 1, b = 1, k = -2$$ ta có $$x = -1$$.

Vậy các giá trị của $$x$$ thỏa mãn bài toán là $$1; -1; 2$$.

**Nhận xét.** Nhiều bạn bỏ quên trường hợp $$x = 1$$. Các bạn sau có lời giải đầy đủ và chính xác: *Lê Thị Như Quỳnh, Nguyễn Ngọc Trâm, Lê Thị Huyền Trâm, Nguyễn Thị Kim Tuyến, Trần Gia Huy*, 7C, *Võ Thị Minh Huyền, Phạm Ngọc Huỳnh, Trần Hoàng Hà, Trần Thảo Vân*, 6A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Chử Lê Phương Linh*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Văn Bảo Châu*, 7/5, THCS Nguyễn Khuyến, **Đà Nẵng**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**.

<p class="ttt-author">PHÙNG KIM DUNG</p>

**Bài 2(188+189).** Tìm các chữ số $$x, y, z, t, u$$ thỏa mãn $$(\overline{xy} + \overline{ztu})^2 = \overline{xyztu}$$.

**Lời giải.** Đặt $$\overline{xy} = a$$; $$\overline{ztu} = b$$ ($$10 \le a \le 99$$; $$100 \le b \le 999$$).

Theo giả thiết ta có $$(a + b)^2 - (1000a + b) = 0 \Rightarrow (a + b)(a + b - 1) = 999a = 27 \cdot 37 \cdot a$$. (1)

Ta có $$(a + b)^2 = 1000a + b \le 99999 \Rightarrow a + b \le 316$$. (2)

Ta lại có $$(a + b, a + b - 1) = 1$$. (3)

Từ (1), (2), (3) suy ra

$$
\begin{cases}
a + b \mathrel{\vdots} 27 \\
a + b - 1 \mathrel{\vdots} 37
\end{cases}
\quad \text{hoặc} \quad
\begin{cases}
a + b \mathrel{\vdots} 37 \\
a + b - 1 \mathrel{\vdots} 27.
\end{cases}
$$

- **TH1.** $$\begin{cases} a + b = 27m \\ a + b - 1 = 37n \\ a = mn \ (m, n \in \mathbb{N}^*) \end{cases} \Rightarrow 27m = 37n + 1 \Rightarrow 27(m - n) - 9n = n + 1$$.

Suy ra $$m > n$$ và $$n + 1 \mathrel{\vdots} 9$$.

- Nếu $$n > 10$$ thì $$m > 10 \Rightarrow a = m \cdot n > 100$$ (loại).
- Nếu $$n < 10$$ thì $$n = 8 \Rightarrow m = 11 \Rightarrow a = m \cdot n = 88 \Rightarrow b = 27m - a = 209$$.

Suy ra $$x = y = 8; \; z = 2; \; t = 0; \; u = 9$$.

Thử lại thấy đúng.

- TH2.

$$\begin{cases} a + b = 37k \\ a + b - 1 = 27l \\ a = k \cdot l \quad (k, l \in \mathbb{N}^*) \end{cases} \Rightarrow 37k = 27l + 1$$

$$\Rightarrow 27(l - k) - 9k = k - 1.$$

Suy ra $$l > k$$ và $$k - 1 \vdots 9$$.

- Nếu $$k \ge 10$$ thì $$l \ge 11$$ suy ra $$a \ge 110$$ (loại).
- Nếu $$k < 10$$ thì $$k = 1 \Rightarrow l = \dfrac{4}{3}$$ (loại).

Vậy $$x = y = 8; \; z = 2; \; t = 0; \; u = 9$$.

**Nhận xét.** Có rất nhiều bạn gửi bài về tòa soạn, tuy nhiên một số bạn chưa tìm đủ điều kiện của $$a + b$$. Các bạn sau có lời giải tốt: *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Nhóm bạn Nguyễn Công An, Dương Trọng Nguyên, Bùi Nhật Đăng, Nguyễn Công Phú*, 7C, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

*Lê Đức Thuận*

## Bài 3(188+189)

Tìm số nguyên dương nhỏ nhất bằng ba lần lập phương của một số tự nhiên và bằng bốn lần lũy thừa bậc bốn của một số tự nhiên.

**Lời giải.** Gọi số cần tìm là $$n$$. Đặt $$n = 3a^3 = 4b^4$$ ($$a, b \in \mathbb{N}^*$$).

Ta có $$3a^3 \vdots 2 \Rightarrow a^3 \vdots 2 \Rightarrow a \vdots 2 \Rightarrow a^3 \vdots 8$$.

Do đó $$4b^4 \vdots 8 \Rightarrow b^4 \vdots 2 \Rightarrow b \vdots 2$$. $$(1)$$

Ta lại có $$4b^4 \vdots 3 \Rightarrow b^4 \vdots 3 \Rightarrow b \vdots 3$$. $$(2)$$

Từ $$(1), (2)$$ suy ra $$b \vdots 6$$ (vì $$(2, 3) = 1$$).

Vì $$n$$ là số nguyên dương nhỏ nhất nên $$b$$ cũng là số nguyên dương nhỏ nhất. Suy ra $$b = 6 \Rightarrow a = 12$$.

Do đó $$n = 3 \cdot 12^3 = 4 \cdot 6^4 = 5184$$ (thỏa mãn).

Vậy số cần tìm là $$5184$$.

**Nhận xét.** Tòa soạn nhận được rất nhiều bài giải của các bạn, hầu hết các bạn đều giải đúng. Tuy nhiên chỉ có các bạn sau có lời giải ngắn gọn hơn cả: *Hồ Trọng Hiếu*, 7C, THCS Cao Xuân Huy, Diễn Châu; *Ngô Thị An Bình*, 7E, THCS Đặng Thai Mai, TP. Vinh; *Hoàng Nguyễn Mai Lương*, 7C, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Võ Thị Minh Huyền*, 6A, *Lê Thị Huyền Trâm*, 7C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Văn Bảo Châu*, 7/5, THCS Nguyễn Khuyến, **Đà Nẵng**; *Trần Cao Bảo Châu*, 7A, THCS Trần Hưng Đạo, TP. Buôn Ma Thuột, **Đắk Lắk**; *Nguyễn Trần Nguyên Hà*, 6A, THPT Chuyên Hà Nội - Amsterdam, **Hà Nội**.

*Cao Văn Dũng*

## Bài 4(188+189)

Cho hai tam giác $$ABC$$ và $$ADC$$ thỏa mãn $$\widehat{BAC}, \widehat{BCA}, \widehat{DAC}, \widehat{DCA}$$ đều là các góc nhọn và $$B, D$$ nằm khác phía đối với $$AC$$. Biết $$AB^2 + CD^2 = AD^2 + BC^2$$. Chứng minh rằng $$AC \perp BD$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/191/figures/p17-fig1.svg" alt="Hình 1: Hai tam giác ABC và ADC có các đường cao BH, DK hạ xuống AC với H khác K"><figcaption>Hình 1: Trường hợp \(H\) và \(K\) phân biệt trên đoạn \(AC\).</figcaption></figure>

Kẻ $$BH \perp AC, \; DK \perp AC$$ ($$H, K \in AC$$) *(hình 1)*.

Áp dụng định lí Pythagoras ta có

$$AB^2 + CD^2 = HA^2 + HB^2 + KC^2 + KD^2. \quad (1)$$

$$AD^2 + BC^2 = KA^2 + KD^2 + HB^2 + HC^2. \quad (2)$$

Mà $$AB^2 + CD^2 = AD^2 + BC^2$$. $$(3)$$

Từ $$(1), (2), (3)$$ suy ra

$$HA^2 + KC^2 = KA^2 + HC^2. \quad (4)$$

<figure class="ttt-figure"><img src="/public/ttt/191/figures/p17-fig2.svg" alt="Hình 2: Trường hợp H trùng K nên B, H, D thẳng hàng và AC vuông góc BD"><figcaption>Hình 2: Trường hợp \(H \equiv K\), suy ra \(AC \perp BD\).</figcaption></figure>

- Nếu $$H$$ nằm giữa $$A$$ và $$K$$ *(Hình 1)* thì $$HA < KA, \; KC < HC \Rightarrow HA^2 + KC^2 < KA^2 + HC^2$$ (mâu thuẫn với $$(4)$$).
- Nếu $$K$$ nằm giữa $$A$$ và $$H$$ thì $$HA > KA, \; KC > HC \Rightarrow HA^2 + KC^2 > KA^2 + HC^2$$ (mâu thuẫn với $$(4)$$).
- Nếu $$H \equiv K$$ thì $$(4)$$ đúng. Khi đó $$B, H, D$$ thẳng hàng và $$AC \perp BD$$ *(hình 2)*.

**Nhận xét.** Lời giải trên là lời giải của đa số các bài gửi về tòa soạn. Các cá nhân, tập thể sau có lời giải tốt, trình bày sạch đẹp: *Chử Lê Phương Linh*, 7A3, *Phạm Hoàng Anh*, 7A4, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Đinh Xuân Linh*, 7A, THCS Đặng Thai Mai, TP. Vinh; *Nguyễn Danh Tiến Nam*, 7C, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Tập thể lớp 7C*, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Văn Bảo Châu*, 7/5, THCS Nguyễn Khuyến, **Đà Nẵng**.

*Hồ Quang Vinh*

## Bài 5(188+189)

Tìm các cặp số nguyên dương $$(a; b)$$ thỏa mãn $$9a^2b^2 - 5a + 5b$$ là số chính phương và $$a^{2019} = 2020b^{2018}$$.

**Lời giải.** Đặt $$A = 9a^2b^2 - 5a + 5b$$.

Ta có

$$A - (3ab - 1)^2 = 6ab - 5a + 5b - 1 = a(6b - 5) + (5b - 1) > 0 \quad (\text{vì } a, b \ge 1). \quad (1)$$

Ta lại có

$$(3ab + 1)^2 - A = 6ab + 5a - 5b + 1 = b(6a - 5) + 5a + 1 > 0. \quad (2)$$

Từ $$(1), (2)$$ suy ra $$(3ab - 1)^2 < A < (3ab + 1)^2$$.

Vì $$A$$ là số chính phương nên $$A = (3ab)^2 \Leftrightarrow 9a^2b^2 - 5a + 5b = 9a^2b^2 \Leftrightarrow a = b$$.

Ta lại có $$a^{2019} = 2020b^{2018} \Rightarrow a = 2020 \Rightarrow b = 2020$$.

**Nhận xét.** Phương pháp được sử dụng trong lời giải trên là phương pháp đánh giá kẹp, một phương pháp khá phổ biến để xử lí các bài toán liên quan về số chính phương nói riêng và các bài toán về lũy thừa nói chung. Ý tưởng của phương pháp dựa trên nhận xét: Nếu $$x^n < a^k < (x + k)^n$$ trong đó $$a, x, k \in \mathbb{Z}, k \ge 2$$ thì $$a^k \in \{(x + 1)^n, \dots, (x + k - 1)^n\}$$.

Các bạn sau có lời giải tốt: *Nguyễn Văn Bảo Châu*, 7/5, THCS Nguyễn Khuyến, **Đà Nẵng**; *Cao Kỳ Anh, Nguyễn Bích Đạt, Dương Hồng Sơn*, 8C1, THCS Archimedes Academy, **Hà Nội**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Phan Thành Tín*, 9C, THCS Nam Hồng, Hồng Lĩnh, **Hà Tĩnh**; *Đinh Xuân Linh*, 7A, *Nguyễn Hồng Khánh Lâm*, 9E, THCS Đặng Thai Mai, TP. Vinh; *Lê Văn Quang Hiếu*, 6D, *Nguyễn Công An, Bùi Nhật Đăng, Phạm Thị Hoa*, 7C, *Nguyễn Huy Hoàng, Nguyễn Văn Dương Hùng, Nguyễn Cảnh Mạnh*, 9B, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Đinh Gia Huy*, 8E, *Trần Minh Khôi*, 8C, THCS Văn Lang, TP. Việt Trì; *Đào Văn Chiến, Phạm Minh Hải, Đặng Thái Tuấn*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Duy Long*, 9A, THCS Tố Như; *Lê Minh Long*, 8B, *Nguyễn Trọng Tâm*, 9D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**.

*Võ Quốc Bá Cẩn*

## Bài 6(188+189)

Trên mặt phẳng tọa độ $$Oxy$$ cho họ đường thẳng có phương trình $$y = (m - 1)x + 2m - 3$$. Trong họ đường thẳng này ta chọn ra ba đường thẳng nào đó. Trong các góc (không có điểm chung trong) tạo bởi hai trong ba đường thẳng vừa chọn ta xét góc có số đo lớn nhất. Gọi $$x$$ là số đo góc đó. Tìm giá trị nhỏ nhất của $$x$$.

**Lời giải.** Ta có $$y = (m - 1)x + 2m - 3 \Leftrightarrow m(x + 2) = y + x + 3$$.

Gọi $$A(x; y)$$ là điểm cố định mà họ đường thẳng luôn đi qua với mọi $$m$$. Như vậy tọa độ của điểm $$A$$ thỏa mãn

$$\begin{cases} x + 2 = 0 \\ y + x + 3 = 0 \end{cases} \Leftrightarrow x = -2 \text{ và } y = -1 \Rightarrow A(-2; -1).$$

Do đó ba đường thẳng mà ta chọn luôn đi qua điểm $$A$$. Ba đường thẳng này lại tạo với nhau sáu góc không có điểm chung trong.

Tổng số đo của sáu góc trên là $$360^\circ$$, suy ra góc lớn nhất có số đo không nhỏ hơn $$60^\circ$$.

Vậy $$x \ge 60^\circ$$. Ta có thể chọn ra ba đường thẳng ứng với $$m = 1; \; m = \sqrt{3} + 1; \; m = 1 - \sqrt{3}$$ để $$x$$ đạt giá trị nhỏ nhất.

**Nhận xét.** Đây là bài toán không khó, có một số bạn quên chỉ ra trường hợp cụ thể của $$m$$ để ba đường thẳng cắt nhau tạo ra góc lớn nhất có giá trị nhỏ nhất là $$60^\circ$$. Các bạn sau có lời giải tốt: *Nguyễn Thị Quỳnh Chi*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Trần Minh Khôi*, 8C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**.

*Bùi Mạnh Tùng*

## Bài 7(188+189)

Một ghế băng có $$4$$ chỗ ngồi. Có $$4$$ người lần lượt đi đến và ngồi xuống ghế băng. Người đầu tiên ngồi vào một chỗ tùy ý. Mỗi người đến sau cố gắng chọn chỗ ngồi để không phải ngồi cạnh ai cả, nếu không có chỗ ngồi nào thỏa mãn thì họ chọn một chỗ trống tùy ý để ngồi. Hỏi rằng có bao nhiêu khả năng sắp xếp chỗ ngồi cho bốn người đó phù hợp với quy tắc như vậy?

**Lời giải.** Xét $$2$$ người đầu tiên, hai người này luôn chọn được chỗ ngồi để không phải ngồi cạnh người đến trước. Và sau đó, người thứ $$3$$ và người thứ $$4$$ không thể chọn được vị trí nào ngồi mà không ngồi cạnh người đến trước cho nên họ được chọn tự do vị trí của mình. Do đó số cách sắp xếp chỗ ngồi cho $$4$$ người luôn bằng $$2$$ lần số cách sắp xếp chỗ ngồi cho $$2$$ người đầu tiên.

Ký hiệu các ghế lần lượt là $$1, 2, 3$$ và $$4$$ từ trái qua phải. Nếu người đầu tiên ngồi vào ghế số $$2$$ hoặc ghế số $$3$$ thì người đến thứ hai chỉ có một cách chọn chỗ ngồi cho mình (ghế $$4$$ hoặc ghế $$1$$). Còn nếu người đầu tiên chọn ghế số $$1$$ hoặc ghế số $$4$$ thì người đến thứ hai có $$2$$ khả năng chọn chỗ cho mình (chẳng hạn người đầu tiên ngồi ghế số $$1$$ thì người thứ hai có thể ngồi ghế số $$3$$ hoặc ghế số $$4$$). Số cách xếp chỗ có thể cho $$2$$ người đầu tiên là $$2 \cdot 1 + 2 \cdot 2 = 6$$.

Như nhận xét ban đầu, đáp số bài toán là $$2 \cdot 6 = 12$$ cách sắp xếp có thể.

**Nhận xét.** Đây là bài toán không quá phức tạp, tuy nhiên có nhiều bạn trình bày còn rất dài. Đặc biệt có một bạn còn xét trường hợp ghế băng là một vòng tròn, điều này là sai so với giả thiết của bài toán.

Các bạn sau có lời giải tốt: *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Phạm Đình Thiên Bảo*, 7C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Đinh Xuân Linh*, 7A, *Nguyễn Trần Khánh Huyền*, 8D, *Nguyễn Hồng Khánh Lâm*, 9E, THCS Đặng Thai Mai, TP. Vinh; *Nguyễn Thanh Tùng*, 8A, THCS Cao Xuân Huy, Diễn Châu, **Nghệ An**; *Trương Ngọc Tâm*, 9D, THCS Nhữ Bá Sỹ; *Nguyễn Duy Long*, 9A, THCS Tố Như, Thị trấn Bút Sơn, Hoằng Hóa, **Thanh Hóa**; *Đặng Thái Tuấn, Hạ Hiền Lương*, 9A3, *Đỗ Ánh Tuyết, Quản Tiến Anh, Quách Thị Thanh Huyền, Phạm Minh Châu*, 6A3, THCS Lâm Thao; *Nguyễn Trung Hoàng*, 7A5, *Trần Công Hưng*, 9A4, THCS Giấy Phong Châu, Phù Ninh; *Trần Minh Khôi*, 8C, *Đinh Gia Huy*, 8E, THCS Văn Lang, TP. Việt Trì; *Nguyễn Tuấn Đạt*, 8A, THCS Nguyễn Quang Bích, Tam Nông, **Phú Thọ**; *Nguyễn Tuấn Dương*, 8C5, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**; *Nguyễn Thị Quỳnh Chi, Nguyễn Mạnh Kiên, Nguyễn Tiến Phong, Trần Quang Tài*, 9A1, *Lê Ánh Nguyệt*, 8A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Dương Hồng Sơn, Lê Duy Anh, Đinh Mai Chi, Nguyễn Minh Phương, Trịnh Hoàng Hải*, 8C1, THCS Archimedes Academy, **Hà Nội**.

*Trịnh Hoài Dương*

## Bài 8(188+189)

Cho tam giác $$ABC$$ vuông tại $$C$$ với $$AC = b, \; CB = a; \; AB = c$$. Kẻ đường trung tuyến $$AE, BF$$ của $$\triangle ABC$$. Biết $$AE = m; \; BF = n$$. Gọi $$r$$ là bán kính đường tròn nội tiếp tam giác $$ABC$$.

Tìm giá trị lớn nhất của $$A = \dfrac{r^2}{m^2 + n^2}$$.

**Lời giải.** Ta có

$$m^2 + n^2 = AE^2 + BF^2 = AC^2 + CE^2 + BC^2 + CF^2$$

$$= AC^2 + \frac{BC^2}{4} + BC^2 + \frac{AC^2}{4} = \frac{5(BC^2 + AC^2)}{4} = \frac{5(a^2 + b^2)}{4} \ge \frac{5ab}{2}.$$

<figure class="ttt-figure"><img src="/public/ttt/191/figures/p20-fig1.svg" alt="Tam giác ABC vuông tại C với hai đường trung tuyến AE, BF và đường tròn nội tiếp bán kính r"><figcaption>Minh họa lời giải Bài 8(188+189).</figcaption></figure>

Ta lại có $$\dfrac{ab}{2} = S_{ABC} = \dfrac{(a + b + c)r}{2}$$

$$\Rightarrow r = \frac{ab}{a + b + c} = \frac{ab}{a + b + \sqrt{a^2 + b^2}} \le \frac{ab}{2\sqrt{ab} + \sqrt{2ab}} = \frac{\sqrt{ab}}{2 + \sqrt{2}}.$$

Vậy

$$\frac{r^2}{m^2 + n^2} \le \frac{ab}{(2 + \sqrt{2})^2 \cdot \dfrac{5}{2} ab} = \frac{3 - 2\sqrt{2}}{5}.$$

Đẳng thức xảy ra khi $$a = b$$, khi đó $$\triangle ABC$$ vuông cân tại $$C$$.

**Nhận xét.** Trong bài toán này ta cần chỉ ra GTLN của tử số và GTNN của mẫu số để tìm được GTLN của biểu thức đã cho. Các bạn sau có lời giải tốt: *Đào Văn Chiến*, 9A3, THCS Lâm Thao, Lâm Thao; *Trần Minh Khôi*, 8C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Nguyễn Thị Thanh Hằng, Nguyễn Hoàng Huy, Lê Văn Mạnh*, 9B, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Minh Hiển*, 9D, THCS Nguyễn Đăng Đạo, TP. Bắc Ninh; *Nguyễn Thị Quỳnh Chi*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Dương Hồng Sơn*, 8C1, THCS Archimedes Academy, **Hà Nội**.

*Trần Quang Hùng*

## Được thưởng kì này — Thi giải toán qua thư

*Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Nguyễn Văn Bảo Châu*, 7/5, THCS Nguyễn Khuyến, **Đà Nẵng**; *Nguyễn Tuấn Dương*, 8C5, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**; *Nguyễn Duy Long*, 9A, THCS Tố Như, Hoằng Hóa, **Thanh Hóa**; *Trần Minh Khôi*, 8C, THCS Văn Lang, TP. Việt Trì; *Chử Lê Phương Linh*, 7A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Dương Hồng Sơn*, 8C1, THCS Archimedes Academy, **Hà Nội**; *Nguyễn Thị Quỳnh Chi*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Hồ Trọng Hiếu*, 7C, THCS Cao Xuân Huy, Diễn Châu, **Nghệ An**; *Trần Cao Bảo Châu*, 7A, THCS Trần Hưng Đạo, TP. Buôn Ma Thuột, **Đắk Lắk**.
