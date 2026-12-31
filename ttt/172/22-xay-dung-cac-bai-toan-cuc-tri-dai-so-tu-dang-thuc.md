---
layout: ttt_article
title: "Xây dựng các bài toán cực trị đại số từ đẳng thức"
issue: "172"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Trịnh Hoài Dương (GV. THCS Giảng Võ, Ba Đình, Hà Nội)"
pages: "22-23"
order: 220
---

*Khi giải một bài toán cực trị đại số, người ta thường biến đổi biểu thức đã cho về một dạng nào đó để có thể sử dụng các bất đẳng thức đã biết rồi suy ra kết luận. Các biến đổi đó dựa trên các đẳng thức nào? Trước hết ta xét lời giải của bài toán sau:*

**Bài toán 1.** Cho các số thực $$x, y, z$$ thỏa mãn $$0 < x < y \le z \le 1$$ và $$3x + 2y + z \le 4$$. Tìm giá trị lớn nhất của biểu thức $$S = 3x^2 + 2y^2 + z^2$$.

*Lời giải.*

**Cách 1.** Vì $$0 < x < y \le z \le 1$$ nên $$6x < 3x + 2y + z \le 4$$, suy ra $$x < \frac{2}{3}$$.

- Nếu $$x < \frac{1}{3}$$ ta có

$$3x^2 + 2y^2 + z^2 < 3 \cdot \frac{1}{3^2} + 2 + 1 = \frac{10}{3}.$$

- Nếu $$\frac{1}{3} \le x < \frac{2}{3}$$ ta có

$$\frac{1}{3} \le x < \frac{2}{3} \Rightarrow \left(\frac{2}{3} - x\right)(3x - 1) \ge 0 \Rightarrow 3x^2 \le 3x - \frac{2}{3}.$$

Vì $$0 < y \le z \le 1$$ nên $$2y^2 \le 2y$$; $$z^2 \le z$$.

Suy ra

$$3x^2 + 2y^2 + z^2 \le 3x - \frac{2}{3} + 2y + z \le 4 - \frac{2}{3} = \frac{10}{3}.$$

Do đó $$3x^2 + 2y^2 + z^2 \le \frac{10}{3}$$.

Dấu đẳng thức xảy ra khi và chỉ khi $$x = \frac{1}{3}$$; $$y = z = 1$$.

Vậy giá trị lớn nhất của $$S$$ là $$\max S = \frac{10}{3}$$ khi $$x = \frac{1}{3}$$; $$y = z = 1$$.

**Nhận xét.** *Trong lời giải trên, việc chia khoảng giá trị của biến $$x$$ là $$x < \frac{1}{3}$$ và $$\frac{1}{3} \le x < \frac{2}{3}$$ (phương pháp phân chia khoảng cách). Vấn đề đặt ra là liệu có lời giải nào khác cho bài toán trên không và bản chất của bài toán là gì? Để biết được câu trả lời, mời các bạn xem lời giải thứ hai như sau:*

**Cách 2.** Vì $$0 < x < y \le z \le 1$$ và $$3x + 2y + z \le 4$$ ta có:

$$3x^2 + 2xy + zx \le 4x \quad (1); \qquad 2y(y - x) \le 2(y - x) \quad (2); \qquad z(z - x) \le z - x. \quad (3)$$

Cộng theo vế của $$(1), (2)$$ và $$(3)$$ ta được $$S \le x + 2y + z$$.

Áp dụng bất đẳng thức Bunhiacốpxki ta có

$$S^2 \le (x + 2y + z)^2 \le \left(\frac{1}{3} + 2 + 1\right)(3x^2 + 2y^2 + z^2) = \frac{10}{3}S.$$

Suy ra $$S \le \frac{10}{3}$$.

**Nhận xét.** *Lời giải thứ hai có vẻ hợp lí hơn nhưng phải dùng đến một bất đẳng thức khó. Có cách giải nào khác có thể sử dụng trực tiếp giả thiết không?*

Ta dùng khai triển Abel (Niels Henrik Abel). Cho $$x_1, x_2, \dots, x_n$$ và $$y_1, y_2, \dots, y_n$$ là các số thực tùy ý. Đặt $$S_k = y_1 + y_2 + \dots + y_k$$, $$\forall k, n \in \mathbb{N}$$ và $$1 \le k \le n$$. Khi đó

$$x_1y_1 + x_2y_2 + x_3y_3 + \dots + x_ny_n = (x_1 - x_2)S_1 + (x_2 - x_3)S_2 + \dots + (x_{n-1} - x_n)S_{n-1} + x_nS_n.$$

- Với $$n = 2$$, ta có

$$a_1b_1 + a_2b_2 = (a_1 - a_2)b_1 + a_2(b_1 + b_2). \quad (*)$$

- Với $$n = 3$$, ta có

$$a_1b_1 + a_2b_2 + a_3b_3 = (a_1 - a_2)b_1 + (a_2 - a_3)(b_1 + b_2) + a_3(b_1 + b_2 + b_3). \quad (**)$$

*Ta sẽ sử dụng các đẳng thức trên để giải cách thứ ba cho bài toán trên.*

**Cách 3.** Ta có

$$S = z \cdot z + 2y \cdot y + 3x \cdot x = z(z - y) + (z + 2y)(y - x) + (z + 2y + 3x)x.$$

Vì $$0 < y \le z \le 1$$ và $$3x + 2y + z \le 4$$ nên

$$S \le 1 \cdot (z - y) + (1 + 2)(y - x) + 4x \Rightarrow S \le z - y + 3y - 3x + 4x = z + 2y + x.$$

Áp dụng $$(**)$$ ta có

$$\begin{aligned}
z + 2y + x &= \frac{1}{3}(z \cdot 3 + 2y \cdot 3 + 3x \cdot 1) \\
&= \frac{1}{3}\left[z(3 - 3) + (z + 2y)(3 - 1) + (z + 2y + 3x) \cdot 1\right] \\
&= \frac{1}{3}\left[0 + 2(z + 2y) + (z + 2y + 3x)\right] \\
&\le \frac{1}{3}\left(0 + 2(1 + 2 \cdot 1) + 4\right) = \frac{10}{3}.
\end{aligned}$$

Đẳng thức xảy ra khi $$x = \frac{1}{3}$$ và $$y = z = 1$$.

*Sau đây là một số bài toán mà trong lời giải sử dụng các đẳng thức trên.*

**Bài toán 2.** Cho các số thực $$a, b, c$$ thỏa mãn $$a \ge b \ge 1 \ge c > 0$$, $$\frac{2}{b} + c \le 2$$, $$\frac{3}{a} + \frac{2}{b} + c \le 3$$. Chứng minh rằng

$$\frac{1}{a} + \frac{1}{b} \le \frac{1}{c} - \frac{1}{6}.$$

*Lời giải.* Áp dụng $$(**)$$, ta có

$$\begin{aligned}
\frac{1}{a} + \frac{1}{b} + c &= c + \frac{3}{a} \cdot \frac{1}{3} + \frac{2}{b} \cdot \frac{1}{2} \\
&= c\left(1 - \frac{1}{2}\right) + \left(c + \frac{2}{b}\right)\left(\frac{1}{2} - \frac{1}{3}\right) + \left(c + \frac{3}{a} + \frac{2}{b}\right) \cdot \frac{1}{3} \\
&\le 1 \cdot \frac{1}{2} + 2 \cdot \frac{1}{6} + 3 \cdot \frac{1}{3} = \frac{11}{6}.
\end{aligned}$$

Suy ra $$\frac{1}{a} + \frac{1}{b} + c + \frac{1}{c} \le \frac{11}{6} + \frac{1}{c}$$. $$(1)$$

Ta có $$c + \frac{1}{c} \ge 2 \Rightarrow \frac{1}{a} + \frac{1}{b} + c + \frac{1}{c} \ge 2 + \frac{1}{a} + \frac{1}{b}$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra

$$\frac{1}{a} + \frac{1}{b} + 2 \le \frac{11}{6} + \frac{1}{c} \Leftrightarrow \frac{1}{a} + \frac{1}{b} \le \frac{1}{c} - \frac{1}{6}.$$

**Bài toán 3.** Cho các số thực $$a, b, c$$ thỏa mãn điều kiện $$a \ge 3$$, $$ab \ge 6$$, $$abc \ge 6$$. Chứng minh rằng $$a + b + c \ge 6$$.

*Lời giải.* Áp dụng $$(**)$$ và bất đẳng thức AM-GM ta có

$$\begin{aligned}
a + b + c &= \frac{a}{3} \cdot 3 + \frac{b}{2} \cdot 2 + c \cdot 1 \\
&= \frac{a}{3} + \left(\frac{a}{3} + \frac{b}{2}\right) + \left(\frac{a}{3} + \frac{b}{2} + c\right) \\
&\ge \frac{a}{3} + 2\sqrt{\frac{ab}{6}} + 3\sqrt[3]{\frac{abc}{6}} \ge 3 + 2 + 1 = 6.
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi $$a = 3$$; $$b = 2$$; $$c = 1$$.

**Bài toán 4.** Cho các số thực $$a, b, c$$ thỏa mãn $$a \le 4, b \le 5, c \le 8$$ và $$a^2 + b^2 + c^2 = 90$$. Chứng minh rằng $$a + b + c \le 16$$.

*Lời giải.* Giả sử $$a + b + c > 16$$ thì $$b + c > 16 - a \ge 12$$, $$c > 16 - a - b \ge 7$$.

Áp dụng $$(**)$$, ta có

$$4a + 5b + 7c = c \cdot 7 + b \cdot 5 + a \cdot 4 = 2c + (b + c) + 4(a + b + c) > 2 \cdot 7 + 12 + 4 \cdot 16 = 90.$$

Áp dụng bất đẳng thức Bunhiacốpxki ta có

$$(4^2 + 5^2 + 7^2)(a^2 + b^2 + c^2) \ge (4a + 5b + 7c)^2 > 90^2.$$

Suy ra $$a^2 + b^2 + c^2 > 90$$ (mâu thuẫn với giả thiết).

Do đó điều giả sử là sai. Vậy $$a + b + c \le 16$$.

Đẳng thức xảy ra khi và chỉ khi $$a = 4$$; $$b = 5$$; $$c = 7$$.

## Bài tập

**Bài 1.** Cho các số thực dương $$x, y, z$$ thỏa mãn $$x + y + z = 1$$. Tìm giá trị lớn nhất của biểu thức

$$Q = \frac{x}{x + \sqrt{x + yz}} + \frac{y}{y + \sqrt{y + zx}} + \frac{z}{z + \sqrt{z + xy}}.$$

**Bài 2.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$ab + bc + ac = 1$$. Chứng minh rằng

$$\frac{a}{\sqrt{a^2 + 1}} + \frac{b}{\sqrt{b^2 + 1}} + \frac{c}{\sqrt{c^2 + 1}} \le \frac{3}{2}.$$

**Bài 3.** Cho các số hữu tỉ dương $$a, b, c$$ thỏa mãn $$ab + bc + ca = 1$$. Chứng minh rằng $$\sqrt{(a^2 + 1)(b^2 + 1)(c^2 + 1)}$$ là số hữu tỉ.

**Bài 4.** Cho các số thực dương $$x, y, z$$ thỏa mãn $$x, y, z > 0$$, $$x + y + z = 1$$. Chứng minh rằng

$$\sqrt{x + yz} + \sqrt{y + xz} + \sqrt{z + xy} \le 2.$$

*Gợi ý. Các bạn hãy vận dụng đẳng thức sau để giải các bài tập trên nhé:*

$$a^2 + ab + bc + ca = (a + b)(a + c).$$
