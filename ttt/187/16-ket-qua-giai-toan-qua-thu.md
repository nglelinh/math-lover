---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 184)"
slug: "16-ket-qua-giai-toan-qua-thu"
section: "Giải toán qua thư"
author: "Phùng Kim Dung, Hồ Quang Vinh, Nguyễn Minh Đức, Võ Quốc Bá Cẩn, Trịnh Hoài Dương, Trần Quang Hùng"
issue: 187
month: 10
year: 2018
magazine_pages: "16–19"
lang: vi
permalink: /ttt/187/16-ket-qua-giai-toan-qua-thu/
---

## Bài 1(184)

Cho tổng gồm $$1016$$ số hạng là

$$S = \frac{1}{1001} + \frac{1}{1002} + \frac{1}{1003} + \dots + \frac{1}{2016}.$$

Hãy so sánh $$S$$ với $$\dfrac{11}{14}$$.

**Lời giải.** Gọi $$a, b$$ là hai số tự nhiên thỏa mãn $$b > a + 1$$ thì $$ab < (a + 1)(b - 1)$$. $$(1)$$

Thật vậy $$(a + 1)(b - 1) = ab + b - (a + 1) > ab$$ hay $$ab < (a + 1)(b - 1)$$.

Ta có

$$S = \left(\frac{1}{1001} + \frac{1}{2016}\right) + \left(\frac{1}{1002} + \frac{1}{2015}\right) + \dots + \left(\frac{1}{1508} + \frac{1}{1509}\right)$$

$$= 3017\left(\frac{1}{1001 \cdot 2016} + \frac{1}{1002 \cdot 2015} + \dots + \frac{1}{1508 \cdot 1509}\right).$$

Áp dụng $$(1)$$ ta được $$1001 \cdot 2016 < 1002 \cdot 2015 < 1003 \cdot 2014 < \dots < 1508 \cdot 1509$$.

Từ đó ta có

$$\frac{1}{1001 \cdot 2016} > \frac{1}{1002 \cdot 2015} > \dots > \frac{1}{1508 \cdot 1509}$$

$$\Rightarrow \frac{1}{1001 \cdot 2016} + \frac{1}{1002 \cdot 2015} + \dots + \frac{1}{1508 \cdot 1509} < \frac{508}{1001 \cdot 2016}.$$

Suy ra $$S < \dfrac{3017 \cdot 508}{1001 \cdot 2016} < \dfrac{11}{14}$$. Vậy $$S < \dfrac{11}{14}$$.

**Nhận xét.** Có nhiều bạn gửi lời giải đến tòa soạn. Các bạn sau đây có lời giải tốt: *Lê Minh Long*, 7B, THCS Nhữ Bá Sỹ, Thị trấn Bút Sơn, Hoằng Hóa, **Thanh Hóa**; *Nguyễn Tuấn Dương*, *Nguyễn An Thịnh*, 7B5, THCS Chu Văn An, Q. Ngô Quyền, **Hải Phòng**; *Trần Chí Đạt*, 6E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**.

*Phùng Kim Dung*

## Bài 2(184)

Cho tam giác $$ABC$$ với $$AB < AC$$ và $$\widehat{BAC} > 60^\circ$$. Vẽ các đường phân giác $$BE$$ và $$CF$$ của $$\triangle ABC$$. Đường thẳng qua $$B$$ song song với $$CF$$ cắt $$AC$$ ở $$M$$, đường thẳng qua $$C$$ song song với $$BE$$ cắt $$AB$$ ở $$N$$, và cắt $$BM$$ ở $$K$$. So sánh $$KM$$ với $$KN$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/187/figures/p16-fig1.svg" alt="Hình vẽ tam giác ABC với các phân giác BE, CF, các đường thẳng song song BM, CN cắt nhau tại K và điểm D"><figcaption>Minh họa lời giải Bài 2(184).</figcaption></figure>

Từ giả thiết $$BE \parallel CN$$ nên ta có $$\widehat{ABE} = \widehat{BNC}$$ (hai góc đồng vị); $$\widehat{EBC} = \widehat{BCN}$$ (hai góc so le trong).

Mà $$\widehat{ABE} = \widehat{EBC}$$ nên $$\widehat{BNC} = \widehat{BCN}$$.

Từ đó $$\triangle BNC$$ cân tại $$B$$, suy ra $$BC = BN$$.

Chứng minh tương tự ta có $$\triangle BCM$$ cân tại $$C$$. Suy ra $$BC = CM$$. Do đó $$BN = BC = CM$$.

Từ $$B$$ kẻ đường thẳng vuông góc với $$CN$$, từ $$C$$ kẻ đường thẳng vuông góc với $$BM$$, hai đường thẳng này cắt nhau tại $$D$$.

Vì $$\widehat{BAC} > 60^\circ$$ nên $$\widehat{ABC} + \widehat{ACB} < 120^\circ$$.

Suy ra $$\dfrac{\widehat{ABC}}{2} + \dfrac{\widehat{ACB}}{2} = \widehat{BCK} + \widehat{CBK} < 60^\circ$$.

Từ đó $$\widehat{BKC} > 120^\circ \Rightarrow \widehat{BKN} < 60^\circ$$.

Mà $$\widehat{BKN} = \widehat{BDC}$$ (cùng bù với $$\widehat{NKM}$$) nên $$\widehat{BDC} < 60^\circ$$.

Dễ dàng chứng minh được $$BD, CD$$ lần lượt là các đường trung trực của $$CN, BM$$.

Do đó $$\widehat{BDN} = \widehat{BDC} = \widehat{CDM}$$, suy ra

$$\widehat{BDN} + \widehat{BDC} + \widehat{CDM} < 60^\circ + 60^\circ + 60^\circ = 180^\circ.$$

Từ đó $$D$$ khác phía với $$B, C$$ so với đường thẳng $$MN$$.

Vì $$AB < AC$$ nên $$\widehat{ABC} > \widehat{ACB} \Rightarrow \widehat{EBC} > \widehat{FCB}$$.

Suy ra $$\widehat{KCB} > \widehat{KBC}$$, mà $$\widehat{KBD} = \widehat{KCD}$$ (cùng phụ với $$\widehat{BKN}$$) nên $$\widehat{BCD} > \widehat{CBD}$$.

Từ đó $$BD > CD$$. Ta lại có $$BD = DM$$ và $$CD = DN$$.

Suy ra $$DM > DN \Rightarrow \widehat{DNM} > \widehat{DMN}$$. $$(1)$$

Vì $$\widehat{DNC} = \widehat{DCN}$$, $$\widehat{DMB} = \widehat{DBM}$$ nên $$\widehat{DNC} = \widehat{DMB}$$ (do $$\widehat{DCN} = \widehat{DBM}$$). $$(2)$$

Từ $$(1)$$ và $$(2)$$ ta có $$\widehat{KNM} < \widehat{KMN}$$. Suy ra $$KM < KN$$.

**Nhận xét.** Có rất nhiều bài gửi về tòa soạn tuy nhiên chỉ có một số bạn có lời giải đúng. Bạn có lời giải tốt được khen kì này: *Nguyễn An Thịnh*, 7B5, THCS Chu Văn An, Q. Ngô Quyền, **Hải Phòng**.

*Hồ Quang Vinh*

## Bài 3(184)

Giải phương trình $$3x^2 + 5x + 14 = 5(x + 1)\sqrt{4x - 1}$$.

**Lời giải.** ĐKXĐ $$x \ge \dfrac{1}{4}$$. Đặt $$a = \sqrt{4x - 1} \ge 0$$.

Phương trình đã cho tương đương với

$$3x^2 + 5x + 14 - 5(x + 1)a = 0$$

$$\Leftrightarrow 3x^2 - 2(4x - 1) + 13x + 12 - 5xa - 5a = 0$$

$$\Leftrightarrow 3x^2 - 2a^2 - 5xa + 13x + 12 - 5a = 0$$

$$\Leftrightarrow (x - 2a)(3x + a) + 3(3x + a) + 4(x - 2a) + 12 = 0$$

$$\Leftrightarrow (x - 2a + 3)(3x + a + 4) = 0. \quad (1)$$

Vì $$x \ge \dfrac{1}{4}, a \ge 0$$ nên $$3x + a + 4 > 0$$.

Suy ra $$(1) \Leftrightarrow 0 = x - 2a + 3$$

$$\Leftrightarrow x + 3 = 2\sqrt{4x - 1} \Leftrightarrow (x + 3)^2 = 4(4x - 1)$$

$$\Leftrightarrow x^2 - 10x + 25 = 12 \Leftrightarrow (x - 5)^2 = 12$$

$$\Leftrightarrow x - 5 = \pm 2\sqrt{3} \Leftrightarrow \left[\begin{array}{l} x = 5 + 2\sqrt{3} \\ x = 5 - 2\sqrt{3} \end{array}\right.$$

(thỏa mãn ĐKXĐ).

Vậy phương trình có hai nghiệm là $$5 - 2\sqrt{3}$$ và $$5 + 2\sqrt{3}$$.

**Nhận xét.** Đây là bài toán giải phương trình dựa vào kĩ năng phân tích thành nhân tử, dạng cơ bản. Các bạn sau có lời giải tốt: *Lê Danh Vinh*, 8A1, THCS Yên Phong; *Nguyễn Hữu Tuấn Nam*, 9A1, THCS Thị trấn Chờ, Yên Phong, **Bắc Ninh**; *Vũ Minh Khải*, *Cao Ngọc Khoa*, *Nguyễn Công Hải*, *Nguyễn Công Hùng*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Lê Quang Huy*, *Nguyễn Thanh Nguyên*, *Lê Văn Quang Trung*, 8B, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**.

*Nguyễn Minh Đức*

## Bài 4(184)

Tìm giá trị nhỏ nhất của biểu thức

$$A = 4(a + b + c)^2 + 3\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right),$$

với $$a, b, c$$ là các số thực dương.

**Lời giải.** Áp dụng bất đẳng thức AM-GM, ta có

$$(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 3\sqrt[3]{abc} \cdot 3\sqrt[3]{\frac{1}{abc}} = 9.$$

Suy ra $$\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} \ge \dfrac{9}{a + b + c}$$.

Do đó $$A \ge 4(a + b + c)^2 + \dfrac{27}{a + b + c}$$. $$(1)$$

Mặt khác, cũng theo bất đẳng thức AM-GM, ta có

$$4(a + b + c)^2 + \frac{27}{a + b + c} = 4(a + b + c)^2 + \frac{27}{2(a + b + c)} + \frac{27}{2(a + b + c)}$$

$$\ge 3\sqrt[3]{4(a + b + c)^2 \cdot \frac{27}{2(a + b + c)} \cdot \frac{27}{2(a + b + c)}} = 27. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$A \ge 27$$.

Đẳng thức xảy ra khi $$a = b = c = \dfrac{1}{2}$$. Vậy $$\min A = 27$$ khi $$a = b = c = \dfrac{1}{2}$$.

**Nhận xét.** Bài toán này có nhiều cách giải. Một số bạn sử dụng phép khai triển trực tiếp rồi dùng bất đẳng thức AM-GM theo từng nhóm nhỏ: $$4a^2 + \dfrac{1}{2a} + \dfrac{1}{2a}$$, $$8ab + \dfrac{1}{a} + \dfrac{1}{b}$$, ... cũng thu được lời giải đúng. Các bạn sau đây có lời giải tốt: *Lê Danh Vinh*, *Nguyễn Thị Quỳnh Chi*, 8A1, *Nguyễn Mạnh Kiên*, 9A1, THCS Yên Phong, Yên Phong; *Nguyễn Trung Hoàng*, 8C, THCS Lê Văn Thịnh, Gia Bình; *Nguyễn Hữu Tuấn Nam*, 9A1, THCS thị trấn Chờ, Yên Phong, **Bắc Ninh**; *Nguyễn Thu Hiền*, 8A3, THCS thị trấn Kỳ Sơn, Kỳ Sơn, **Hòa Bình**; *Nguyễn Trọng Đức* và *Nguyễn Xuân Hưng*, 8C, THCS Cao Xuân Huy, Diễn Châu; *Nguyễn Hồng Khánh Lâm*, 8E, THCS Đặng Thai Mai, TP. Vinh, *Lê Văn Quang Trung*, *Lê Văn Mạnh*, 8B, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Lê Quang Chiến*, 9A, THCS Quang Sơn, TP. Tam Điệp, **Ninh Bình**; *Lương Minh Hiếu*, 7C, THCS Văn Lang, TP. Việt Trì; *Nguyễn Công Hùng*, *Vũ Minh Khải*, *Nguyễn Công Hải*, *Cao Ngọc Khoa*, 8A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**.

*Võ Quốc Bá Cẩn*

## Bài 5(184)

Một mạng lưới các hình tam giác đều với cạnh có độ dài $$1$$ lập thành một hình lục giác đều với cạnh có độ dài $$2018$$. Tính số các giao điểm trong mạng lưới này.

**Lời giải.** Hình lục giác cạnh $$1$$ có $$7$$ giao điểm, $$7 = 1 + 1 \cdot 6$$ *(Hình 1)*.

Hình lục giác cạnh $$2$$ có số giao điểm là tổng số giao điểm của hình lục giác cạnh $$1$$ với số giao điểm trên $$6$$ cạnh của hình lục giác cạnh $$2$$. Mỗi cạnh của hình lục giác cạnh $$2$$ có $$3$$ giao điểm nhưng có $$6$$ giao điểm ($$6$$ đỉnh) đã tính $$2$$ lần nên có số giao điểm tăng thêm là $$3 \cdot 6 - 6 = 12, \; 12 = 2 \cdot 6$$.

Do đó hình lục giác cạnh $$2$$ có số giao điểm là $$7 + 2 \cdot 6 = 19$$ *(Hình 2)*.

<figure class="ttt-figure"><img src="/public/ttt/187/figures/p18-fig1.svg" alt="Hình 1: mạng lưới tam giác đều tạo thành hình lục giác đều cạnh 1; Hình 2: mạng lưới tam giác đều tạo thành hình lục giác đều cạnh 2"><figcaption>Hình 1 và Hình 2: Mạng lưới hình lục giác đều cạnh 1 và cạnh 2.</figcaption></figure>

Để ý thấy $$19 = 1 + 1 \cdot 6 + 2 \cdot 6 = 1 + (1 + 2)6$$.

Hình lục giác cạnh $$3$$ có số giao điểm là tổng số giao điểm của hình lục giác cạnh $$2$$ với số giao điểm trên $$6$$ cạnh của hình lục giác cạnh $$3$$. Mỗi cạnh của hình lục giác cạnh $$3$$ có $$4$$ giao điểm nhưng có $$6$$ giao điểm đã tính $$2$$ lần nên có số giao điểm tăng thêm là $$4 \cdot 6 - 6 = 18$$.

Do đó hình lục giác cạnh $$3$$ có số giao điểm là $$19 + 18 = 37$$ *(Hình 3)*.

Để ý thấy $$37 = 1 + 1 \cdot 6 + 2 \cdot 6 + 3 \cdot 6 = 1 + (1 + 2 + 3)6$$.

Ta dự đoán hình lục giác cạnh $$n$$ có số giao điểm là

$$1 + (1 + 2 + 3 + \dots + n)6 = 1 + 3n(n + 1). \quad (*)$$

Ta chứng minh bằng quy nạp như sau: Ta thấy $$(*)$$ đúng với $$n = 1$$.

<figure class="ttt-figure"><img src="/public/ttt/187/figures/p18-fig2.svg" alt="Hình 3: mạng lưới tam giác đều tạo thành hình lục giác đều cạnh 3"><figcaption>Hình 3: Mạng lưới hình lục giác đều cạnh 3.</figcaption></figure>

Giả sử $$(*)$$ đúng với $$n = k$$ ($$k \in \mathbb{N}, k > 1$$), tức là hình lục giác cạnh $$k$$ sẽ có số giao điểm là $$1 + (1 + 2 + 3 + \dots + k)6$$.

Ta sẽ chứng minh $$(*)$$ đúng với $$n = k + 1$$. Hình lục giác cạnh $$k + 1$$ có số giao điểm là tổng số giao điểm của hình lục giác cạnh $$k$$ với số giao điểm trên $$6$$ cạnh của hình lục giác cạnh $$k + 1$$. Mỗi cạnh của hình lục giác cạnh $$k + 1$$ có $$k + 2$$ giao điểm nhưng có $$6$$ giao điểm đã tính $$2$$ lần nên có số giao điểm tăng thêm là $$(k + 2)6 - 6 = 6k + 6$$.

Do đó hình lục giác cạnh $$k + 1$$ có số giao điểm là

$$1 + (1 + 2 + 3 + \dots + k)6 + 6k + 6 = 1 + [1 + 2 + 3 + \dots + k + (k + 1)]6,$$

suy ra $$(*)$$ đúng với $$n = k + 1$$.

Vậy theo quy nạp thì $$(*)$$ luôn đúng với mọi $$n$$, với $$n \in \mathbb{N}^*$$.

Thay $$n = 2018$$, hình lục giác cạnh $$2018$$ có $$1 + 2018(2018 + 1)3 = 12223027$$ giao điểm.

**Nhận xét.** Đây là bài toán đếm hình thú vị, thường có trong các kì thi Toán trên thế giới ở lứa tuổi THCS như IMC, IMSO, ... Các bạn có thể thấy mối liên hệ giữa quy luật dãy số với quy luật dãy các hình. Các bạn sau có lời giải tốt được khen là: *Nguyễn Tuấn Dương*, 7B5, THCS Chu Văn An, Q. Ngô Quyền, **Hải Phòng**; *Lê Danh Vinh*, 8A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Hà Tự Linh*, 7A1, THCS Giảng Võ, Ba Đình, **Hà Nội**.

*Trịnh Hoài Dương*

## Bài 6(184)

Cho tam giác $$ABC$$ nhọn với đường cao $$AD$$, trực tâm $$H$$ và trung tuyến $$AM$$. Gọi $$K, L$$ là các điểm đối xứng với $$D$$ qua các trục $$AC, AB$$ theo thứ tự. Đường thẳng qua $$D$$ vuông góc $$HM$$ cắt $$CA, AB$$ tương ứng tại $$E, F$$. $$KE$$ cắt $$LF$$ tại $$P$$. Đường thẳng qua $$A$$ vuông góc với $$AP$$ cắt trung trực của $$AD$$ tại $$S$$. Gọi $$T$$ là tâm đường tròn ngoại tiếp tam giác $$AKL$$. Chứng minh rằng $$ST \perp AT$$.

**Lời giải.** Để chứng minh bài toán này ta sử dụng hai bổ đề sau.

- **Bổ đề 1.** Cho tam giác $$ABC$$ có đường tròn nội tiếp $$(I)$$ tiếp xúc với $$BC$$ tại $$L$$. Đường tròn bàng tiếp ứng với đỉnh $$A$$ là $$(J)$$. $$(J)$$ tiếp xúc $$BC$$ tại $$D$$. $$LP$$ là đường kính của $$(I)$$. Khi đó $$A, D, P$$ thẳng hàng.

Bổ đề này là một kết quả quen thuộc, bạn đọc tự chứng minh.

- **Bổ đề 2.** Cho tam giác $$ABC$$ có đường tròn bàng tiếp ứng với đỉnh $$A$$ là $$(J)$$. $$(J)$$ tiếp xúc $$BC$$ tại $$D$$. $$M$$ là trung điểm của $$BC$$. $$K$$ là trực tâm tam giác $$JBC$$. Khi đó $$AD \parallel KM$$.

<figure class="ttt-figure"><img src="/public/ttt/187/figures/p19-fig1.svg" alt="Minh họa Bổ đề 2: tam giác ABC với đường tròn nội tiếp (I), đường tròn bàng tiếp (J) và trực tâm K của tam giác JBC"><figcaption>Hình vẽ minh họa chứng minh Bổ đề 2.</figcaption></figure>

*Ta chứng minh bổ đề 2.*

Đường tròn nội tiếp $$(I)$$ của tam giác $$ABC$$ tiếp xúc với $$BC$$ tại $$L$$, $$LP$$ là đường kính của $$(I)$$. Theo bổ đề 1 thì $$A, P, D$$ thẳng hàng. Theo tính chất đường trung bình thì $$MI \parallel AD$$. $$(1)$$

Mặt khác, do $$BI$$ và $$BJ$$ lần lượt là phân giác trong và phân giác ngoài đỉnh $$B$$ của $$\triangle ABC$$ nên $$BI \perp BJ$$. Tương tự $$CI \perp CJ$$.

Ta có $$K$$ là trực tâm $$\triangle BCJ$$ nên $$CK \perp BJ$$; $$BK \perp CJ$$.

Từ đó suy ra $$BI \parallel CK$$ và $$IC \parallel BK$$. Do vậy $$BICK$$ là hình bình hành. Vậy $$IK$$ đi qua $$M$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ ta suy ra $$AD \parallel KM$$.

*Trở lại bài toán.*

Gọi giao điểm của $$BL$$ và $$CK$$ là $$N$$.

Ta có $$\widehat{ALN} = \widehat{ADB} = 90^\circ = \widehat{ADC} = \widehat{AKC}$$.

Suy ra $$L, A, K, N$$ cùng nằm trên đường tròn $$(T)$$ đường kính $$AN$$. $$(3)$$

Theo tính chất đối xứng ta có $$\widehat{PLN} = \widehat{BDF} = \widehat{CDE} = \widehat{CKP}$$.

Từ đó tứ giác $$PLKN$$ nội tiếp. $$(4)$$

<figure class="ttt-figure"><img src="/public/ttt/187/figures/p19-fig2.svg" alt="Hình vẽ chính cho Bài 6(184) với tam giác nhọn ABC, trực tâm H, trung điểm M, các điểm đối xứng K, L và các điểm E, F, P, N, S, T"><figcaption>Hình vẽ minh họa lời giải Bài 6(184).</figcaption></figure>

Từ $$(3)$$ và $$(4)$$ ta thu được $$P$$ nằm trên đường tròn $$(T)$$ ngoại tiếp tam giác $$AKL$$.

Cũng theo tính chất đối xứng, dễ thấy $$A$$ là tâm đường tròn bàng tiếp góc $$N$$ của tam giác $$NBC$$, theo bổ đề 2 thì $$HM \parallel ND$$, điều này dẫn tới

$$\widehat{PAN} = \widehat{PLN} = \widehat{BDF} = \widehat{DHM} = 180^\circ - \widehat{AHM} = 180^\circ - \widehat{NDA}$$

(vì $$EF \perp HM$$).

Từ đó $$PA$$ tiếp xúc đường tròn ngoại tiếp tam giác $$ADN$$ nên $$S$$ là tâm đường tròn ngoại tiếp tam giác $$ADN$$, kết hợp với $$T$$ là trung điểm của $$AN$$ ta được $$ST \perp TA$$.

**Nhận xét.** Thông thường chúng ta sử dụng tính chất tiếp tuyến đường tròn theo cách là tiếp tuyến vuông góc với bán kính tại tiếp điểm. Lời giải trên có một ý tưởng thú vị ngược lại là sau khi chứng minh $$PA$$ là tiếp tuyến, ta suy ra $$S$$ là tâm đường tròn ngoại tiếp. Chỉ có bạn *Nguyễn Đăng Khoa*, 9A3, THCS Lâm Thao, **Phú Thọ** là có lời giải chuẩn nhất.

*Trần Quang Hùng*
