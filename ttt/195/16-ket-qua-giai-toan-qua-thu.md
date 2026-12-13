---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 192+193)"
slug: "16-ket-qua-giai-toan-qua-thu"
section: "Kết quả Giải toán qua thư"
author: "Phùng Kim Dung, Cao Văn Dũng"
issue: "195"
order: 160
pages: "16"
magazine_pages: "16"
month: 5
year: 2019
lang: vi
permalink: /ttt/195/16-ket-qua-giai-toan-qua-thu/
---

## Bài 1 (192+193)

Kí hiệu $$S(n)$$ là tổng các chữ số của một số nguyên dương $$n$$. Tìm số nguyên dương $$n$$ nhỏ nhất sao cho $$S(n) \cdot S(n + 1) = 87$$.

**Lời giải.** Ta có $$S(n) \cdot S(n + 1) = 87$$. $$(*)$$

$$\Rightarrow S(n)$$ là ước của 87.

Ta có $$\text{Ư}(87) = \{1; 3; 29; 87\}$$.

- Nếu $$S(n) = 29$$ thì $$n \ge 2999$$ và $$S(n + 1) = 3$$. Với $$n = 2999$$ thì $$n + 1 = 3000 \Rightarrow S(n + 1) = 3$$ (thỏa mãn $$(*)$$).
- Nếu $$S(n) = 87$$ thì $$n > 2999$$.
- Nếu $$S(n) = 1$$ thì $$S(n + 1) = 87 \Rightarrow n + 1 \ge 2999 \Rightarrow n \ge 2998$$. Mà $$S(2998) = 28$$ loại vì $$28 \cdot 3 \neq 87$$.
- Nếu $$S(n) = 3$$ thì $$S(n + 1) = 29 \Rightarrow n + 1 \ge 2999 \Rightarrow n \ge 2998$$. Tương tự như trên, ta loại trường hợp này.

Vậy $$n$$ nhỏ nhất thỏa mãn đề bài là $$2999$$.

**Nhận xét.** Đây là một bài toán số học rất hay, nhiều bạn gửi bài giải, một số bạn trình bày chưa chặt chẽ. Các bạn sau có lời giải tốt: *Tạ Kim Nam Tuấn*, 7A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Tất Quân*; *Nguyễn Sĩ Bách*, 6D, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Gia Bảo*, 6B, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Lê Tuấn Nghĩa*, 6C, THCS Đoàn Thị Điểm, Yên Mỹ, **Hưng Yên**.

*PHÙNG KIM DUNG*

## Bài 2 (192+193)

Tìm các cặp số tự nhiên $$(a; b)$$ thỏa mãn $$1000a^2 + b = 1001b^2 + a$$.

**Lời giải.** Từ đề bài ta có

$$
\begin{aligned}
1000a^2 - 1000b^2 + b - a &= b^2 \\
\Leftrightarrow 1000(a - b)(a + b) - (a - b) &= b^2 \\
\Leftrightarrow (a - b)(1000a + 1000b - 1) &= b^2.
\end{aligned}
$$

Xét $$a - b = 0$$ suy ra $$b = 0$$ và $$a = 0$$.

Xét $$a - b \neq 0$$, mà $$1000a + 1000b - 1$$ là số nguyên lẻ khác 0, suy ra $$b \neq 0$$.

Gọi $$\text{ƯCLN}(a - b; 1000a + 1000b - 1) = d$$

$$
\Rightarrow \begin{cases}
(a - b) \;\vdots\; d \\
(1000a + 1000b - 1) \;\vdots\; d
\end{cases}
$$

Vì $$b^2 = (a - b)(1000a + 1000b - 1)$$.

Suy ra $$b^2 \;\vdots\; d^2 \Rightarrow b \;\vdots\; d$$ mà $$(a - b) \;\vdots\; d$$.

Do đó $$a \;\vdots\; d$$.

Suy ra $$1000a + 1000b \;\vdots\; d \Rightarrow 1 \;\vdots\; d$$ hay $$d = 1$$.

Do đó $$a - b$$ và $$1000a + 1000b - 1$$ là các số chính phương khác 0.

Đặt $$1000a + 1000b - 1 = m^2$$ (với $$m \in \mathbb{N}^*$$).

Ta biết rằng $$m^2$$ chia cho 4 có số dư là 0 hoặc 1, mà $$1000a + 1000b - 1$$ chia cho 4 dư 3 (vô lí).

Vậy $$a = b = 0$$ thỏa mãn bài toán.

**Nhận xét.** Đây là bài toán không quá khó, có nhiều bạn tham gia giải bài. Đa phần các bạn đều có lời giải tốt, một số bạn lập luận chưa chặt chẽ. Các bạn sau có lời giải tốt: *Trần Cao Bảo Châu*, 7A, THCS Trần Hưng Đạo, Buôn Ma Thuột, **Đắk Lắk**; *Phạm Minh Châu*, *Lê Đức Anh*, 6A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Lê Xuân Thịnh*, 6B, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Trần Đức Huy*, 7A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**.

*CAO VĂN DŨNG*

<!-- Phần tiếp theo của Kết quả Giải toán qua thư (TTT2 số 192+193), trang tạp chí 17–19 (p19.png–p21.png) -->

**Bài 3(192+193).** Trong hộp có $$219$$ viên bi, hai bạn Hồng và Hà cùng chơi trò chơi bốc bi. Mỗi người đến lượt mình được bốc một số lượng viên bi là lũy thừa với số mũ tự nhiên của $$2$$ ($$2^0; 2^1; 2^2; \dots$$). Ai bốc được viên bi cuối cùng là người thắng cuộc. Hồng là người bốc bi trước. Hãy chỉ ra cách chơi giúp Hồng thắng cuộc và với số lượt bốc bi là ít nhất.

**Lời giải.** Ta có nhận xét

$$2^n \equiv 1 \pmod 3, \; \forall n \text{ chẵn}, \qquad 2^n \equiv 2 \pmod 3, \; \forall n \text{ lẻ}.$$

Mà $$219 \;\vdots\; 3$$ nên mỗi lần Hồng bốc trước $$2^k$$ viên bi, Hà chỉ cần bốc $$2^p$$ viên bi với $$k, p$$ khác tính chẵn lẻ thì số bi còn lại luôn chia hết cho $$3$$. Do đó Hồng không thể là người bốc bi cuối cùng.

Vậy không có cách chơi giúp Hồng luôn thắng.

**Nhận xét.** Câu hỏi bài toán đưa ra khiến khá nhiều bạn bối rối nên có một số bạn có lời giải sai. Các bạn sau đây có lời giải xuất sắc: *Lê Văn Quang Hiếu*, 6D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Võ Thị Minh Huyền*, *Phạm Ngọc Huỳnh*, 6A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Lê Tuấn Nghĩa*, 6C, THCS Đoàn Thị Điểm, Yên Mỹ, **Hưng Yên**; *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**.

*Bùi Mạnh Tùng*

**Bài 4(192+193).** Cho tam giác $$ABC$$. Dựng ra ngoài tam giác $$ABC$$ tam giác $$APB$$ đều và tam giác $$ACE$$ cân tại $$E$$ sao cho $$\widehat{CEA} = 120^\circ$$. Dựng tam giác $$BCD$$ cân tại $$D$$ sao cho $$\widehat{BDC} = 120^\circ$$ và $$A, D$$ cùng thuộc nửa mặt phẳng có bờ là đường thẳng $$BC$$. Dựng tam giác $$DEF$$ cân tại $$D$$ sao cho $$\widehat{EDF} = 120^\circ$$ và $$F, B$$ cùng thuộc nửa mặt phẳng có bờ là đường thẳng $$DE$$. Chứng minh rằng $$PF = CE$$.

**Lời giải.** Về phía ngoài $$\triangle ABC$$ dựng tam giác đều $$ACQ$$, tam giác $$RBC$$ cân tại $$R$$ sao cho $$\widehat{BRC} = 120^\circ$$. Khi đó do $$DB = DC$$, $$RB = RC$$ nên $$DR$$ là đường trung trực của $$BC$$.

Suy ra $$\widehat{BDR} = \frac{1}{2}\widehat{BDC} = 60^\circ$$.

Ta lại có $$\widehat{DBR} = \widehat{DBC} + \widehat{RBC} = 30^\circ + 30^\circ = 60^\circ$$ dẫn đến $$\triangle BDR$$ đều (Vì $$BD = BR$$).

Kết hợp với $$BP = BA$$, $$\widehat{PBD} = \widehat{ABR}$$ ta có $$\triangle BPD = \triangle BAR$$ (c.g.c)

$$\Rightarrow DP = RA \text{ và } \widehat{BDP} = \widehat{BRA}. \quad (1)$$

Tương tự ta có $$\triangle CRA = \triangle CDQ$$ (c.g.c)

$$\Rightarrow DQ = RA \text{ và } \widehat{QDC} = \widehat{ARC}. \quad (2)$$

<figure class="ttt-figure"><img src="/public/ttt/195/figures/cont-19-fig1.svg" alt="Hình vẽ lời giải Bài 4(192+193) với các tam giác đều APB, ACQ và các tam giác cân 120 độ ACE, BCD, DEF, RBC"><figcaption>Hình vẽ lời giải Bài 4(192+193).</figcaption></figure>

Từ $$(1)$$ và $$(2)$$ suy ra $$DP = DQ = AR$$ và

$$\begin{aligned}
\widehat{PDQ} &= 360^\circ - \widehat{BDC} - (\widehat{PDB} + \widehat{QDC}) \\
&= 360^\circ - \widehat{BDC} - \widehat{BRC} \\
&= 360^\circ - 120^\circ - 120^\circ = 120^\circ.
\end{aligned}$$

Từ đó $$\triangle DPQ$$ cân tại $$D$$ và $$\widehat{PDQ} = 120^\circ$$. Kết hợp với giả thiết $$\triangle DEF$$ cân tại $$D$$ ta có $$\widehat{EDF} = 120^\circ$$.

Từ đó $$\triangle DFP = \triangle DEQ$$ (c.g.c) $$\Rightarrow EQ = FP$$.

Dễ thấy $$EQ = EC$$ nên $$PF = CE$$.

**Nhận xét.** Rất tiếc không có bạn nào giải đúng bài này.

*Hồ Quang Vinh*

**Bài 5(192+193).** Tìm nghiệm $$(x, y)$$ thỏa mãn $$x < 0, y > 0$$ của hệ phương trình

$$\begin{cases} 2x^2 - y^3 + 2xy + 2xy^2 = 3 \\ x^2 - y^3 + xy = 1. \end{cases}$$

**Lời giải.** Giả sử $$x < 0, y > 0$$ là nghiệm của hệ phương trình

$$\begin{cases} 2x^2 - y^3 + 2xy + 2xy^2 = 3 \\ x^2 - y^3 + xy = 1. \end{cases} \quad (I)$$

Từ hệ phương trình ta có

$$\begin{aligned}
0 &= (2x^2 - y^3 + 2xy + 2xy^2) - 3(x^2 - y^3 + xy) \\
&= 2x^2 - y^3 + 2xy + 2xy^2 - 3x^2 + 3y^3 - 3xy \\
&= (2y^3 + 2xy^2) - (x^2 + xy) \\
&= 2y^2(x + y) - x(x + y) = (2y^2 - x)(x + y).
\end{aligned}$$

Suy ra $$x + y = 0$$ (Vì $$x < 0$$ nên $$2y^2 - x > 0$$).

Do đó $$x = -y$$.

$$\Rightarrow 1 = x^2 - y^3 + xy = y^2 - y^3 - y^2 = -y^3$$

$$\Rightarrow y = -1 \text{ (Mâu thuẫn với } y > 0\text{)}.$$

Vậy hệ phương trình $$(I)$$ không có nghiệm $$(x, y)$$ thỏa mãn $$x < 0, y > 0$$.

**Nhận xét.** Bài toán trên thuộc phần đầu trong ứng dụng của phân tích thành nhân tử trong giải hệ phương trình, là bài toán đơn giản. Các bạn học sinh lớp 7, lớp 8 sau có lời giải đúng: *Nguyễn Phạm Thanh Nga*, *Trần Như Quỳnh*, 8A3, THCS Lâm Thao; *Trần Minh Khôi*, *Vũ Long*, *Lương Minh Hiếu*, 8C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Phạm Thị Ngọc Huyền*, 7E, THCS Vĩnh Tường, Vĩnh Tường; *Tạ Kim Nam Tuấn*, 7A2, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Nguyễn Tuấn Dương*, 8C5, THCS Chu Văn An, Q. Ngô Quyền, **Hải Phòng**; *Võ Thành Nam*, 7C, THCS Cao Xuân Huy, Diễn Châu; *Trần Phương Mai*, 8B, THCS Hồ Xuân Hương, Quỳnh Lưu, **Nghệ An**.

*Nguyễn Minh Đức*

**Bài 6(192+193).** Cho các số thực $$a, b, c$$ khác $$0$$. Chứng minh rằng

$$\frac{a^2 - bc}{a^2 + 2b^2 + 3c^2} + \frac{b^2 - ca}{b^2 + 2c^2 + 3a^2} + \frac{c^2 - ab}{c^2 + 2a^2 + 3b^2} \ge 0.$$

**Lời giải.** Bất đẳng thức cần chứng minh tương đương với

$$M = \frac{2a^2 - 2bc}{a^2 + 2b^2 + 3c^2} + \frac{2b^2 - 2ca}{b^2 + 2c^2 + 3a^2} + \frac{2c^2 - 2ab}{c^2 + 2a^2 + 3b^2} \ge 0. \quad (1)$$

Sử dụng bất đẳng thức AM - GM, ta có

$$\frac{2a^2 - 2bc}{a^2 + 2b^2 + 3c^2} \ge \frac{2a^2 - (b^2 + c^2)}{a^2 + 2b^2 + 3c^2} = \frac{b^2 + 2c^2 + 3a^2}{a^2 + 2b^2 + 3c^2} - 1.$$

Chứng minh tương tự, ta cũng có

$$\frac{2b^2 - 2ca}{b^2 + 2c^2 + 3a^2} \ge \frac{c^2 + 2a^2 + 3b^2}{b^2 + 2c^2 + 3a^2} - 1; \quad (2)$$

$$\frac{2c^2 - 2ab}{c^2 + 2a^2 + 3b^2} \ge \frac{a^2 + 2b^2 + 3c^2}{c^2 + 2a^2 + 3b^2} - 1. \quad (3)$$

Cộng theo vế các bất đẳng thức $$(1), (2), (3)$$ và sử dụng bất đẳng thức AM - GM, ta có

$$\begin{aligned}
M &\ge \frac{b^2 + 2c^2 + 3a^2}{a^2 + 2b^2 + 3c^2} + \frac{c^2 + 2a^2 + 3b^2}{b^2 + 2c^2 + 3a^2} + \frac{a^2 + 2b^2 + 3c^2}{c^2 + 2a^2 + 3b^2} - 3 \\
&\ge 3\sqrt[3]{\frac{b^2 + 2c^2 + 3a^2}{a^2 + 2b^2 + 3c^2} \cdot \frac{c^2 + 2a^2 + 3b^2}{b^2 + 2c^2 + 3a^2} \cdot \frac{a^2 + 2b^2 + 3c^2}{c^2 + 2a^2 + 3b^2}} - 3 = 0.
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi $$a = b = c$$.

**Nhận xét.** Do tất cả các đại lượng đều liên quan đến $$a^2, b^2, c^2$$, ngoại trừ $$bc, ca, ab$$ nên ý tưởng tự nhiên ở đây là sử dụng bất đẳng thức AM - GM để đánh giá

$$bc \le \frac{b^2 + c^2}{2}, \quad ca \le \frac{c^2 + a^2}{2}, \quad ab \le \frac{a^2 + b^2}{2}$$

nhằm đưa các đại lượng về cùng dạng, tạo điều kiện thuận lợi cho các phép biến đổi đánh giá tiếp theo. Ý tưởng này thường được sử dụng trong các đề thi học sinh giỏi, tuyển sinh vào lớp 10 THPT chuyên, điển hình có bài toán sau: *Cho các số thực dương $$a, b, c$$ thỏa mãn điều kiện $$a^2 + b^2 + c^2 = 3$$. Chứng minh rằng $$\frac{a}{3 - bc} + \frac{b}{3 - ca} + \frac{c}{3 - ab} \le \frac{3}{2}$$. Đây là một câu trong đề thi tuyển sinh vào lớp 10 chuyên Toán của Sở Giáo dục và Đào tạo Hà Nội năm 2017.*

Xin tuyên dương bạn *Nguyễn Anh Thư* (lớp 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**) là học sinh lớp 6 duy nhất tham gia giải và có lời giải đúng. Ngoài bạn *Thư*, các bạn sau cũng có lời giải tốt: *Đinh Mai Chi*, *Nguyễn Bích Đạt*, *Trần Hằng Linh*, 8C1, THCS Archimedes Academy, Cầu Giấy, *Lê Ngọc Tùng*, 9A, THCS Nguyễn Trực, Thanh Oai, **Hà Nội**; *Nguyễn Hưng Phát*, 9B, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Trần Đức An*, *Nguyễn Cảnh Mạnh*, *Lê Hải Phong*, *Lê Văn Quang Trung*, 9B, THCS Lý Nhật Quang, Đô Lương; *Nguyễn Hồng Khánh Lâm*, 9E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Hoàng Thị Yến Chi*, *Nguyễn Phạm Thanh Nga*, 8A3, *Hà Minh Nhật*, 9A3, THCS Lâm Thao, Lâm Thao; *Hán Vũ Long*, 8C, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Trương Ngọc Tâm*, 9D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**.

*Võ Quốc Bá Cẩn*

**Bài 7(192+193).** Có bao nhiêu số tự nhiên có chín chữ số mà trong biểu diễn thập phân của nó không có mặt chữ số nào trong các chữ số $$1, 2, 3, 4, 5$$ và $$6$$?

**Lời giải.** Vì trong biểu diễn thập phân của số đó không có mặt chữ số nào trong các chữ số $$1, 2, 3, 4, 5$$ và $$6$$ nên chỉ có mặt các chữ số $$0, 7, 8, 9$$. Do chữ số đầu tiên phải khác $$0$$ nên chỉ có $$3$$ cách chọn là $$7, 8$$ hoặc $$9$$. Tám vị trí còn lại, mỗi vị trí có $$4$$ cách chọn nên tất cả có $$3 \cdot 4 \cdot 4 \cdot 4 \cdot 4 \cdot 4 \cdot 4 \cdot 4 \cdot 4 = 3 \cdot 4^8 = 196608$$ số thỏa mãn yêu cầu bài toán.

**Nhận xét.** Có nhiều bạn gửi bài đến tòa soạn, hầu hết các bạn có lời giải đúng.

Các bạn sau có lời giải đúng, trình bày tốt: *Nguyễn Anh Thư*, 6A3, THCS Kế An, Kế Sách, **Sóc Trăng**; *Nguyễn Tuấn Dương*, 8A5, THCS Chu Văn An, Ngô Quyền, **Hải Phòng**; *Phạm Bá Bảo Minh*, 9C, THCS Nguyễn Cao, Quế Võ, **Bắc Ninh**; *Nguyễn Hoàng Long*, 9D, THCS Nhữ Bá Sỹ, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Gia Bảo*, 6B, *Nguyễn Thị An Bình*, 7E, *Nguyễn Hồng Khánh Lâm*, 9E, THCS Đặng Thai Mai, TP. Vinh; *Lê Văn Quang Trung*, *Lê Hải Phong*, *Nguyễn Huy Hoàng*, 9A; *Nguyễn Văn Dương Hùng*, 9B, *Lê Văn Quang Hiếu*, *Nguyễn Đức Học*, *Nguyễn Sĩ Bách*, 6D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Nguyễn Quang Minh*, 8A, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Nguyễn Thị Thu Giang*, 8A, THCS Lý Tự Trọng, Bình Xuyên; *Tạ Kim Nam Tuấn*, 7A2; *Kim Ngọc Yến Nhi*, 9A3, THCS Yên Lạc, Yên Lạc, **Vĩnh Phúc**; *Lê Phú Hưng*, 8A, THCS Nguyễn Quang Bích, Tam Nông; *Lê Đức Anh*, *Dương Nguyên Khánh*, 6A3; *Hà Minh Nhật*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Lê Ngọc Tùng*, 9A, THCS Nguyễn Trực, Thanh Oai; *Nguyễn Việt Tuệ*, *Nguyễn Bảo Minh*, 7A1, THCS Giảng Võ, Ba Đình; *Nguyễn Trường Minh*, *Đỗ Hoàng Nhật Nam*, *Đồng Khôi Nguyên*, *Nguyễn Minh Phương*, 8C1, THCS Archimedes Academy, **Hà Nội**.

*Trịnh Hoài Dương*
