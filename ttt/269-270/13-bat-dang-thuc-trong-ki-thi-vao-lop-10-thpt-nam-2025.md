---
layout: ttt_article
title: "Bất đẳng thức trong kì thi vào lớp 10 THPT, năm 2025"
issue: "269-270"
section: "Giải toán thế nào?"
author: "Hoàng Lê Nhật Tùng"
pages: "13–16"
permalink: /ttt/269-270/13-bat-dang-thuc-trong-ki-thi-vao-lop-10-thpt-nam-2025/
order: 130
---

**HOÀNG LÊ NHẬT TÙNG**  
*Trường THCS Trần Duy Hưng, Hà Nội*

Bất đẳng thức là một mảng toán khó và thường nằm ở những câu phân loại trong các đề thi tuyển sinh vào trường THPT. Trong kì thi tuyển sinh năm 2025, có rất nhiều bài toán hay với những ý tưởng đẹp. Bài viết này tác giả xin tổng hợp lại một số bài toán đó và những nhận xét cơ bản giúp bạn đọc có cái nhìn khách quan hơn.

**Bài toán 1.** Cho $$a, b, c$$ là các số thực dương thỏa mãn $$ab + bc + ca = 3$$. Chứng minh rằng

$$
2 + \frac{1}{3}(a^4 b^2 + b^4 c^2 + c^4 a^2) \ge abc(a + b + c).
$$

*(Thi tuyển sinh THPT chuyên Nam Định)*

**Lời giải.** Sử dụng bất đẳng thức $$x^2 + y^2 + z^2 \ge xy + yz + zx$$ ta có

$$
a^4 b^2 + b^4 c^2 + c^4 a^2 \ge a^2 b^3 c + ab^2 c^3 + a^3 bc^2.
$$

Do đó ta cần chứng minh

$$
6 + a^2 b^3 c + ab^2 c^3 + a^3 bc^2 \ge 3abc(a + b + c).
$$

Đặt $$x = ab,\ y = bc,\ z = ca$$ thì $$x + y + z = 3$$ và bất đẳng thức trên trở thành

$$
6 + x^2 y + y^2 z + z^2 x \ge 3(xy + yz + zx).
$$

Sử dụng bất đẳng thức Bunyakovsky, ta có

$$
3(x^2 y + y^2 z + z^2 x) = (x + y + z)(x^2 y + y^2 z + z^2 x) \ge (xy + yz + zx)^2.
$$

Ta quy về chứng minh

$$
18 + (xy + yz + zx)^2 \ge 9(xy + yz + zx)
$$

hay $$(xy + yz + zx - 3)(xy + yz + zx - 6) \ge 0$$.

Bất đẳng thức này đúng do

$$
xy + yz + zx \le \frac{(x + y + z)^2}{3} = 3.
$$

Dấu đẳng thức xảy ra khi $$x = y = z = 1$$, suy ra $$a = b = c = 1$$.

**Nhận xét.** Ý tưởng của bài toán này tương tự như bài toán trong đề thi tuyển sinh trường THPT chuyên KHTN năm 2014 như sau: Giả sử $$a, b, c$$ là các số thực dương thỏa mãn đẳng thức $$ab + bc + ca = 1$$. Chứng minh rằng

$$
2abc(a + b + c) \le \frac{5}{9} + a^4 b^2 + b^4 c^2 + c^4 a^2.
$$

**Bài toán 2.** Với các số thực $$a, b, c$$ thỏa mãn $$a^2 b + b^2 c + c^2 a + 16 = ab^2 + bc^2 + ca^2$$, tìm giá trị nhỏ nhất của biểu thức $$P = a^2 + b^2 + c^2$$.

*(Thi tuyển sinh THPT chuyên Hà Nội)*

**Lời giải.** Giả thiết bài toán có thể viết lại thành $$(a - b)(b - c)(c - a) = 16$$.

Không mất tính tổng quát, giả sử $$a = \max\{a, b, c\}$$. Khi đó nếu $$a \ge b \ge c$$ thì $$(a - b)(b - c)(c - a) \le 0$$, mâu thuẫn với giả thiết nên $$a \ge c \ge b$$.

Sử dụng bất đẳng thức AM-GM, ta có

$$
16 = (a - b)(b - c)(c - a) = (a - b)(c - b)(a - c) \le \frac{(a - b)(c - b + a - c)^2}{4} = \frac{(a - b)^3}{4} \Rightarrow (a - b)^3 \ge 64 \Rightarrow (a - b)^2 \ge 16.
$$

Từ đó ta có

$$
2(a^2 + b^2 + c^2) \ge 2(a^2 + b^2) \ge (a - b)^2 \ge 16,
$$

suy ra $$P = a^2 + b^2 + c^2 \ge 8$$.

Dấu đẳng thức xảy ra khi $$a = 2,\ b = -2,\ c = 0$$.

**Nhận xét.** Ý tưởng bài toán này tương đối quen thuộc, có thể sử dụng phương pháp đặt ẩn phụ với $$a - b = x,\ b - c = y,\ c - a = z$$ thì $$x + y + z = 0$$. Sau đó quy biểu thức $$P$$ về hai ẩn và đánh giá. Bạn đọc có thể thử sức với bài toán tương tự sau: Với $$x, y, z$$ là các số thực thỏa mãn điều kiện $$x^2 + y^2 + z^2 = 8$$, tìm giá trị nhỏ nhất của biểu thức

$$
Q = (x - y)^3 + (y - z)^3 + (z - x)^3 - 2(xy + yz + zx).
$$

**Bài toán 3.** Cho các số thực $$x, y, z$$ thỏa mãn $$1 < x, y, z < 2$$. Chứng minh rằng

$$
\left(\frac{x^3}{y^3} + \frac{y^3}{z^3} + \frac{z^3}{x^3}\right)\left(\frac{x^3}{x^3 + 8z^3} + \frac{y^3}{y^3 + 8x^3} + \frac{z^3}{z^3 + 8y^3}\right) \ge \frac{3xy}{z^2 + 8xy} + \frac{3yz}{x^2 + 8yz} + \frac{3zx}{y^2 + 8zx}.
$$

*(Thi tuyển sinh THPT chuyên KHTN)*

**Lời giải.** Sử dụng bất đẳng thức AM-GM và bất đẳng thức Cauchy-Schwarz, ta có

$$
\frac{x^3}{y^3} + \frac{y^3}{z^3} + \frac{z^3}{x^3} \ge 3\sqrt[3]{\frac{x^3}{y^3} \cdot \frac{y^3}{z^3} \cdot \frac{z^3}{x^3}} = 3,
$$

$$
\begin{aligned}
\frac{x^3}{x^3 + 8z^3} + \frac{y^3}{y^3 + 8x^3} + \frac{z^3}{z^3 + 8y^3} &\ge \frac{(x^3 + y^3 + z^3)^2}{x^3(x^3 + 8z^3) + y^3(y^3 + 8x^3) + z^3(z^3 + 8y^3)} \\
&= \frac{(x^3 + y^3 + z^3)^2}{(x^3 + y^3 + z^3)^2 + 6(x^3 y^3 + y^3 z^3 + z^3 x^3)} \\
&\ge \frac{(x^3 + y^3 + z^3)^2}{(x^3 + y^3 + z^3)^2 + 2(x^3 + y^3 + z^3)^2} = \frac{1}{3}.
\end{aligned}
$$

Từ đó

$$
\left(\frac{x^3}{y^3} + \frac{y^3}{z^3} + \frac{z^3}{x^3}\right)\left(\frac{x^3}{x^3 + 8z^3} + \frac{y^3}{y^3 + 8x^3} + \frac{z^3}{z^3 + 8y^3}\right) \ge 1.
$$

Lại có

$$
\frac{z^2}{z^2 + 8xy} + \frac{x^2}{x^2 + 8yz} + \frac{y^2}{y^2 + 8zx} \ge \frac{(z + x + y)^2}{(z + x + y)^2 + 6(xy + yz + zx)} \ge \frac{1}{3},
$$

suy ra

$$
1 - \frac{z^2}{z^2 + 8xy} + 1 - \frac{x^2}{x^2 + 8yz} + 1 - \frac{y^2}{y^2 + 8zx} \le \frac{8}{3}
$$

hay

$$
\frac{3xy}{z^2 + 8xy} + \frac{3yz}{x^2 + 8yz} + \frac{3zx}{y^2 + 8zx} \le 1.
$$

Từ đó ta có điều cần chứng minh.

Dấu đẳng thức xảy ra khi $$x = y = z$$.

**Nhận xét.** Điều kiện $$1 < x, y, z < 2$$ là không cần thiết. Ý tưởng chính của bài toán là chứng minh $$\text{VT} \ge 1 \ge \text{VP}$$ thông qua đại lượng trung gian là $$1$$. Ta có thể tổng quát bài toán như sau: Cho $$x, y, z, m$$ là các số thực dương và $$k \ge 2$$. Chứng minh rằng

$$
\left(\frac{x^m}{y^m} + \frac{y^m}{z^m} + \frac{z^m}{x^m}\right)\left(\frac{x^m}{x^m + kz^m} + \frac{y^m}{y^m + kx^m} + \frac{z^m}{z^m + ky^m}\right) \ge \frac{3xy}{z^2 + kxy} + \frac{3yz}{x^2 + kyz} + \frac{3zx}{y^2 + kzx}.
$$

Việc chứng minh xin dành cho bạn đọc.

**Bài toán 4.** Với các số thực $$x, y, z$$ thỏa mãn $$0 < x, y, z < 1$$, tìm giá trị nhỏ nhất của biểu thức

$$
P = \frac{4}{(\sqrt{x} + 2\sqrt{y})(\sqrt{x} + 2\sqrt{z})} + 3(x - 1)(y - 1)(z - 1).
$$

*(Thi tuyển sinh THPT chuyên Hà Tĩnh)*

**Lời giải.** Sử dụng bất đẳng thức AM-GM ta có

$$
(\sqrt{x} + 2\sqrt{y})(\sqrt{x} + 2\sqrt{z}) = x + 2\sqrt{xz} + 2\sqrt{xy} + 4\sqrt{yz} \le x + x + z + x + y + 2(y + z) = 3(x + y + z),
$$

suy ra

$$
\frac{4}{(\sqrt{x} + 2\sqrt{y})(\sqrt{x} + 2\sqrt{z})} \ge \frac{4}{3(x + y + z)}.
$$

Với $$0 < x, y, z < 1$$ ta có

$$
(1 - x)(1 - y)(1 - z) \le \frac{(1 - x + 1 - y + 1 - z)^3}{27} = \frac{[3 - (x + y + z)]^3}{27}.
$$

Do đó

$$
P \ge \frac{4}{3(x + y + z)} - \frac{3[3 - (x + y + z)]^3}{27} = \frac{4}{3t} - \frac{(3 - t)^3}{9} \quad \text{với } 0 < t = x + y + z < 3.
$$

Ta sẽ chứng minh $$\dfrac{4}{3t} - \dfrac{(3 - t)^3}{9} \ge \dfrac{4}{9}$$ hay $$(t - 1)^2(3 - t)(4 - t) \ge 0$$, bất đẳng thức này đúng với $$0 < t < 3$$. Suy ra $$P \ge \dfrac{4}{9}$$.

Dấu đẳng thức xảy ra khi $$x = y = z = \dfrac{1}{3}$$.

Vậy giá trị nhỏ nhất của $$P$$ là $$\dfrac{4}{9}$$.

**Nhận xét.** Ý tưởng chính của bài toán là quy biểu thức $$P$$ về một đại lượng $$t = a + b + c$$ để đánh giá. Có thể thấy hướng làm này đã xuất hiện nhiều ở các đề thi tuyển sinh Đại học những năm trước. Bạn đọc có thể thử sức với hai bài tương tự dưới đây:

- **Bài 1.** Với $$x, y, z$$ là các số thực không âm thỏa mãn $$x^2 + y^2 + z^2 = 2$$, tìm giá trị lớn nhất của biểu thức

$$
P = \frac{x^2}{x^2 + yz + x + 1} + \frac{y + z}{x + y + z + 1} - \frac{1 + yz}{9}.
$$

*(Thi tuyển sinh Đại học khối A, năm 2014)*

- **Bài 2.** Với $$a, b, c$$ là các số thực dương, tìm giá trị lớn nhất của biểu thức

$$
P = \frac{4}{\sqrt{a^2 + b^2 + c^2 + 4}} - \frac{9}{(a + b)\sqrt{(a + 2c)(b + 2c)}}.
$$

*(Thi tuyển sinh Đại học khối B, năm 2013)*

**Bài toán 5.** Với $$a, b, c$$ là các số thực dương thỏa mãn $$ab + 2bc + 2ac = 7$$, tìm giá trị nhỏ nhất của biểu thức

$$
Q = \frac{11a + 11b + 12c}{\sqrt{8a^2 + 56} + \sqrt{8b^2 + 56} + \sqrt{4c^2 + 7}}.
$$

*(Thi tuyển sinh THPT chuyên Khánh Hòa)*

**Lời giải.** Từ giả thiết, kết hợp với bất đẳng thức AM-GM ta có

$$
\begin{aligned}
\sqrt{8a^2 + 56} + \sqrt{8b^2 + 56} + \sqrt{4c^2 + 7} &= \sqrt{8(a^2 + 7)} + \sqrt{8(b^2 + 7)} + \sqrt{4c^2 + 7} \\
&= \sqrt{8(a^2 + ab + 2bc + 2ac)} + \sqrt{8(b^2 + ab + 2bc + 2ac)} + \sqrt{4c^2 + ab + 2bc + 2ac} \\
&= 2\sqrt{(2a + 2b)(a + 2c)} + 2\sqrt{(2a + 2b)(b + 2c)} + \sqrt{(a + 2c)(b + 2c)} \\
&\le 2a + 2b + a + 2c + 2a + 2b + b + 2c + \frac{2c + a + 2c + b}{2} = \frac{11a + 11b + 12c}{2}.
\end{aligned}
$$

Do đó $$Q \ge 2$$.

Dấu đẳng thức xảy ra khi $$a = b = 1,\ c = \dfrac{3}{2}$$.

Vậy giá trị nhỏ nhất của $$Q$$ là $$2$$.

**Nhận xét.** Ý tưởng của bài toán là sử dụng đẳng thức quen thuộc $$x^2 + m = (x + y)(x + z)$$ với $$m = xy + yz + zx$$ sau đó đánh giá biểu thức dưới mẫu theo bất đẳng thức AM-GM. Bạn đọc có thể thử sức với hai bài toán sau:

- **Bài 1.** Với $$a, b, c$$ là các số thực dương thỏa mãn điều kiện $$abc(a + b + c) = 3$$, tìm giá trị nhỏ nhất của biểu thức

$$
M = \frac{a + b + c}{\sqrt{a^2 + 3} + \sqrt{b^2 + 3} + \sqrt{c^2 + 3}}.
$$

*(Thi tuyển sinh THPT chuyên Bắc Ninh, năm 2019)*

- **Bài 2.** Với $$x, y, z$$ là các số thực dương thỏa mãn điều kiện $$xy + yz + zx = 5$$, tìm giá trị nhỏ nhất của biểu thức

$$
P = \frac{3x + 3y + 2z}{\sqrt{6(x^2 + 5)} + \sqrt{6(y^2 + 5)} + \sqrt{z^2 + 5}}.
$$

*(Thi tuyển sinh THPT chuyên Hà Nam, năm 2013)*

**Bài toán 6.** Cho hai số thực $$x, y$$ thỏa mãn $$0 < x < y \le 13$$ và $$2xy \le 13x + 9y$$. Chứng minh rằng $$x^2 + y^2 \le 250$$.

*(Thi tuyển sinh THPT chuyên Phú Yên)*

**Lời giải.** Sử dụng bất đẳng thức Bunyakovsky, ta có

$$
\begin{aligned}
250 = \frac{169}{y^2} \cdot y^2 + \frac{81}{x^2} \cdot x^2 &= (y^2 - x^2)\frac{169}{y^2} + x^2\left(\frac{169}{y^2} + \frac{81}{x^2}\right) \\
&\ge (y^2 - x^2)\frac{169}{13^2} + x^2 \cdot \frac{\left(\dfrac{13}{y} + \dfrac{9}{x}\right)^2}{2} \\
&= y^2 - x^2 + \frac{(13x + 9y)^2}{2y^2} \ge y^2 - x^2 + \frac{(2xy)^2}{2y^2} \\
&= y^2 - x^2 + 2x^2 = x^2 + y^2.
\end{aligned}
$$

Dấu đẳng thức xảy ra khi $$x = 9,\ y = 13$$.

**Nhận xét.** Ý tưởng của bài toán là dự đoán điểm rơi để sử dụng phép khai triển Abel. Bạn đọc có thể thử sức với hai bài toán dưới đây:

- **Bài 1.** Với $$x, y$$ là những số thực thỏa mãn điều kiện $$0 < x \le y \le 2,\ 2x + y \ge 2xy$$, tìm giá trị lớn nhất của biểu thức $$P = x^2(x^2 + 1) + y^2(y^2 + 1)$$. *(Thi tuyển sinh THPT chuyên KHTN, năm 2016)*
- **Bài 2.** Với $$a, b$$ là các số thực thỏa mãn điều kiện $$a > b \ge 2,\ 3a + 2b \le 4ab$$, tìm giá trị nhỏ nhất của biểu thức $$Q = a^2 + b^2$$. *(Thi tuyển sinh THPT chuyên Quốc học Huế, năm 2019)*

### Bài tập luyện tập

*Để kết thúc bài viết, tác giả đưa ra một số bài tập trong các đề thi tuyển sinh năm 2025 để bạn đọc luyện tập.*

**Bài 1.** Cho $$x, y, z$$ là các số thực dương thỏa mãn $$xyz = 1$$. Chứng minh rằng

$$
\frac{x^2}{\sqrt{x^3 + 8}} + \frac{y^2}{\sqrt{y^3 + 8}} + \frac{z^2}{\sqrt{z^3 + 8}} \ge 1.
$$

*(Thi tuyển sinh THPT chuyên Hải Phòng)*

**Bài 2.** Cho $$a, b, c$$ là các số thực dương thỏa mãn $$ab + bc + ca + abc = 4$$. Chứng minh rằng $$abc \le 1$$ và tìm giá trị lớn nhất của biểu thức

$$
P = \frac{ab + c}{a^4 + b^4 + c} + \frac{bc + a}{b^4 + c^4 + a} + \frac{ca + b}{c^4 + a^4 + b} - \frac{3}{abc}.
$$

*(Thi tuyển sinh THPT chuyên Bà Rịa – Vũng Tàu)*

**Bài 3.** Cho $$a, b, c$$ là các số thực dương thỏa mãn $$a + b + c = ab + bc + ca$$. Chứng minh rằng

$$
\frac{3}{1 + a} + \frac{3}{1 + b} + \frac{3}{1 + c} - \frac{4}{(1 + a)(1 + b)(1 + c)} \ge 4.
$$

*(Thi tuyển sinh THPT chuyên Hải Dương)*

**Bài 4.** Với $$x, y, z$$ là các số thực dương, tìm giá trị nhỏ nhất của biểu thức

$$
P = \frac{\sqrt{2x^2 + 2xy + y^2}}{x + 2y} + \frac{\sqrt{2y^2 + 2yz + z^2}}{y + 2z} + \frac{\sqrt{2z^2 + 2zx + x^2}}{z + 2x}.
$$

*(Thi tuyển sinh THPT chuyên Hưng Yên)*

**Bài 5.** Với $$a, b, c$$ là các số thực dương thỏa mãn $$a + b + c = 3$$, tìm giá trị nhỏ nhất của biểu thức

$$
A = \frac{4 - a^3}{a} + \frac{4 - b^3}{b} + \frac{4 - c^3}{c}.
$$

*(Thi tuyển sinh THPT chuyên Bình Phước)*

**Bài 6.** Với $$a, b, c$$ là các số thực dương thỏa mãn $$ab + bc + ca = 3abc$$, tìm giá trị lớn nhất của biểu thức

$$
P = \frac{a + b}{a^2 + ab + b^2} + \frac{b + c}{b^2 + bc + c^2} + \frac{c + a}{c^2 + ca + a^2}.
$$

*(Thi tuyển sinh THPT chuyên Thái Bình)*

**Bài 7.** Xét các số thực dương $$a, b, c$$ thỏa mãn $$a + b + c = \dfrac{3}{2}$$, tìm giá trị nhỏ nhất của biểu thức

$$
M = \frac{\sqrt[3]{a}}{(2 - a)^2(a + 2b)} + \frac{\sqrt[3]{b}}{(2 - b)^2(b + 2c)} + \frac{\sqrt[3]{c}}{(2 - c)^2(c + 2a)}.
$$

*(Thi tuyển sinh THPT chuyên KHTN Hà Nội)*
