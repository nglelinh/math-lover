---
layout: ttt_article
title: Về một loại tam giác đặc biệt (tiếp theo kì trước)
issue: 118
section: Học ra sao?
pages: 2–3
author: Lê Phúc Lữ
permalink: /ttt/118/02-ve-mot-loai-tam-giac-dac-biet-tiep/
---

### Tính chất 7
Xét tam giác nguyên liên $$ABC$$ có $$AB = n$$, $$BC = n+1$$, $$CA = n+2$$ ($$n > 1$$), trọng tâm $$G$$, tâm đường tròn nội tiếp $$I$$, tâm đường tròn ngoại tiếp $$O$$ và phân giác trong $$AD$$. Khi đó tam giác $$AOI$$ vuông tại $$I$$.

*Chứng minh.* Gọi $$H$$ là hình chiếu của $$A$$ lên $$BC$$, $$M$$ là trung điểm $$BC$$. Theo tính chất kì trước ta đã biết $$O$$ nằm trên đường tròn $$(I; ID)$$ hoặc sử dụng công thức khoảng cách $$OI^2 = R^2 - 2Rr$$ và $$OA = R$$. Tính trực tiếp $$AI^2$$ theo hai cạnh kề và phân giác trong:
- Do $$p = \frac{3n+3}{2}$$, $$p - a = \frac{n+1}{2}$$, $$p - b = \frac{n-1}{2}$$, $$p - c = \frac{n+3}{2}$$ nên theo công thức Hê-rông:
$$S = \frac{1}{4}(n+1)\sqrt{3(n+1)^2 - 12}, \qquad r = \frac{S}{p} = \frac{\sqrt{3(n+1)^2 - 12}}{6}.$$
- Kết hợp với $$R = \frac{n(n+1)(n+2)}{4S}$$ và định lí Côsin tại đỉnh $$A$$, ta kiểm tra được $$AI^2 + OI^2 = R^2 = OA^2$$. Vậy $$\widehat{AIO} = 90^\circ$$.

### II. Diện tích nguyên của tam giác nguyên liên
Ta có diện tích của tam giác nguyên liên $$ABC$$ là:
$$S = \frac{1}{4}(n+1)\sqrt{3(n+1)^2 - 12}.$$
Để $$S$$ là một số nguyên dương, trước hết $$3(n+1)^2 - 12$$ phải là số chính phương.
- Nếu $$n$$ chẵn thì $$n+1$$ lẻ, suy ra $$3(n+1)^2 - 12 \equiv 3 \cdot 1 - 12 \equiv 3 \pmod 4$$, vô lí vì số chính phương không chia 4 dư 3.
- Do đó $$n$$ phải lẻ, đặt $$n + 1 = 2x$$ ($$x \ge 2$$). Khi đó:
$$S = x\sqrt{3(x^2 - 1)}.$$
Để $$S$$ nguyên, tồn tại số nguyên dương $$y$$ sao cho $$3(x^2 - 1) = (3y)^2$$ hay:
$$x^2 - 3y^2 = 1.$$
Đây là phương trình Pell loại I quen thuộc có nghiệm cơ bản $$(x_1; y_1) = (2; 1)$$. Mọi nghiệm nguyên dương $$(x_u; y_u)$$ đều xác định bởi công thức:
$$x_u + y_u\sqrt{3} = (x_1 + y_1\sqrt{3})^u = (2 + \sqrt{3})^u.$$
Từ đó xác định được dãy giá trị $$n = 2x_u - 1$$ là $$3, 13, 51, 193, \dots$$ để tam giác nguyên liên có diện tích là số nguyên.

### III. Một số bài tập liên quan tự luyện
**Bài 1.** Cho tam giác $$ABC$$ có $$AB = 2$$, $$BC = 3$$, $$CA = 4$$. Trên đoạn thẳng $$CA$$ lấy điểm $$D$$ sao cho $$CD = CB$$.
a) Chứng minh rằng tam giác $$ABC$$ đồng dạng với tam giác $$ADB$$.
b) Chứng minh rằng $$\widehat{ABC} = \widehat{BAC} + 2\widehat{BCA}$$.

**Bài 2.** Cho tam giác $$ABC$$ có đoạn thẳng nối trọng tâm và tâm đường tròn nội tiếp song song với một cạnh của tam giác. Chứng minh rằng $$ABC$$ là tam giác nguyên liên nếu các cạnh của tam giác này là các số nguyên.

**Bài 3.** Cho $$ABC$$ là tam giác nguyên liên có diện tích $$S$$ là một số nguyên. Chứng minh rằng $$S$$ là số chẵn.

**Bài 4.** Tính bán kính đường tròn ngoại tiếp của tam giác nguyên liên thứ $$n$$ và chứng minh rằng không tồn tại tam giác nguyên liên có bán kính đường tròn ngoại tiếp là số nguyên.

**Bài 5.** Cho $$ABC$$ là tam giác nguyên liên có $$AB < BC < CA$$. Gọi $$M, N$$ lần lượt là trung điểm của các cạnh $$AB, AC$$ và $$AD$$ là đường phân giác của tam giác $$ABC$$. Gọi $$I$$ là tâm đường tròn nội tiếp tam giác $$ABC$$.
a) Chứng minh rằng $$IB \perp DM$$, $$IC \perp DN$$.
b) Chứng minh rằng đường tròn đường kính $$ID$$ cắt các đoạn $$DM, DN$$ tại trung điểm của mỗi đoạn.
