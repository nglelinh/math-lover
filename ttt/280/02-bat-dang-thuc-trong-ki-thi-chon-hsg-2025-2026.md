---
layout: ttt_article
title: "Bất đẳng thức trong kì thi chọn học sinh giỏi năm học 2025-2026"
issue: "280"
month: 5
year: 2026
lang: vi
section: "Giải toán thế nào?"
author: "Cao Minh Quang (Trường THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
pages: "2-7"
order: 2
permalink: /ttt/280/02-bat-dang-thuc-trong-ki-thi-chon-hsg-2025-2026/
---

**CAO MINH QUANG** *(Trường THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)*

Trong các đề thi chọn học sinh giỏi, bất đẳng thức và cực trị đại số luôn là một mảng nội dung quan trọng, có nhiều cách tiếp cận linh hoạt. Ngoài việc vận dụng trực tiếp các bất đẳng thức cổ điển như AM-GM, Cauchy-Schwarz, ... ta còn thực hiện những phép biến đổi, lựa chọn ẩn phụ thích hợp. Nhiều bài toán nhìn bề ngoài khá đơn giản nhưng ẩn chứa những ý tưởng sâu sắc, ngược lại cũng có những bài toán với biểu thức phức tạp nhưng lời giải lại trở nên ngắn gọn, khi nhận ra đúng bản chất vấn đề. Bài viết này giới thiệu một số bài toán tiêu biểu, qua đó làm nổi bật sự phong phú về dạng thức cũng như vẻ đẹp của mảng toán đặc sắc này.

**Bài toán 1.** Cho ba số thực dương $$x, y, z$$ thỏa mãn $$x^2 + y^2 + z^2 \le xyz$$. Chứng minh rằng

$$
\dfrac{x}{x^2 + yz} + \dfrac{y}{y^2 + zx} + \dfrac{z}{z^2 + xy} \le \dfrac{1}{2}.
$$

*(Trích đề thi chọn học sinh giỏi tỉnh Lạng Sơn)*

**Lời giải.** Sử dụng kết quả quen thuộc $$\dfrac{1}{a + b} \le \dfrac{1}{4}\left(\dfrac{1}{a} + \dfrac{1}{b}\right)$$ với mọi $$a, b > 0$$ ta có

$$
\begin{aligned}
\dfrac{x}{x^2 + yz} + \dfrac{y}{y^2 + zx} + \dfrac{z}{z^2 + xy} &\le \dfrac{1}{4}\left[\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right) + \left(\dfrac{x}{yz} + \dfrac{y}{zx} + \dfrac{z}{xy}\right)\right] \\
&= \dfrac{xy + yz + zx + x^2 + y^2 + z^2}{4xyz} \\
&\le \dfrac{2(x^2 + y^2 + z^2)}{4xyz} \le \dfrac{2xyz}{4xyz} = \dfrac{1}{2}.
\end{aligned}
$$

Dấu đẳng thức xảy ra khi $$x = y = z = 3$$.

**Nhận xét.** Bài toán được giải bằng một ý tưởng khá điển hình trong bất đẳng thức phân thức: tách mẫu số $$x^2 + yz$$ bằng đánh giá $$\dfrac{1}{a + b} \le \dfrac{1}{4}\left(\dfrac{1}{a} + \dfrac{1}{b}\right)$$, từ đó đưa tổng ban đầu về một biểu thức đối xứng quen thuộc. Dạng toán này thường xuất hiện trong các bài bất đẳng thức có cấu trúc phân thức, việc nhận ra phép "tách mẫu" thích hợp quyết định tính ngắn gọn của lời giải. Sau đây là một số bài toán tương tự.

**Bài 1.** Xét các số thực dương $$x, y, z$$ thỏa mãn $$x + y + z = 1$$, tìm giá trị lớn nhất của biểu thức

$$
P = \dfrac{x}{x + 1} + \dfrac{y}{y + 1} + \dfrac{z}{z + 1}.
$$

**Bài 2.** Cho $$a, b, c$$ là các số thực dương thỏa mãn $$abc = 1$$. Chứng minh rằng

$$
\dfrac{1}{ab + a + 2} + \dfrac{1}{bc + b + 2} + \dfrac{1}{ca + c + 2} \le \dfrac{3}{4}.
$$

**Bài 3.** Với $$a, b, c$$ là độ dài ba cạnh của một tam giác và thỏa mãn $$2ab + 3bc + 4ca = 5abc$$, tìm giá trị nhỏ nhất của biểu thức

$$
P = \dfrac{7}{a + b - c} + \dfrac{6}{b + c - a} + \dfrac{5}{c + a - b}.
$$

**Bài 4.** Với $$a, b, c$$ là độ dài ba cạnh của một tam giác và thỏa mãn $$2c + b = abc$$, tìm giá trị nhỏ nhất của biểu thức

$$
S = \dfrac{3}{b + c - a} + \dfrac{4}{c + a - b} + \dfrac{5}{a + b - c}.
$$

**Bài 5.** Xét các số thực dương $$a, b, c$$ thỏa mãn $$ab + bc + ca = 1$$, tìm giá trị lớn nhất của biểu thức

$$
P = \dfrac{a}{\sqrt{1 + a^2}} + \dfrac{b}{\sqrt{1 + b^2}} + \dfrac{c}{\sqrt{1 + c^2}}.
$$

**Bài toán 2.** Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $$Q = 3x + \sqrt{1 - x^2}$$.

*(Trích đề thi chọn học sinh giỏi tỉnh Tuyên Quang)*

**Lời giải.** Điều kiện xác định $$-1 \le x \le 1$$.

Dễ thấy $$Q \ge 3 \cdot (-1) + 0 = -3$$.

$$Q = -3$$ khi $$x = -1$$ nên giá trị nhỏ nhất của $$Q$$ là $$-3$$.

Sử dụng bất đẳng thức Cauchy - Schwarz, ta có

$$
Q^2 = \left(3 \cdot x + 1 \cdot \sqrt{1 - x^2}\right)^2 \le 10(x^2 + 1 - x^2) = 10,
$$

suy ra $$Q \le \sqrt{10}$$.

$$Q = \sqrt{10}$$ khi $$\dfrac{x}{3} = \dfrac{\sqrt{1 - x^2}}{1}$$ hay $$x = \dfrac{3\sqrt{10}}{10}$$.

Vậy giá trị lớn nhất của $$Q$$ là $$\sqrt{10}$$.

**Nhận xét.** Bài toán trên là một ví dụ tiêu biểu cho dạng cực trị biểu thức chứa căn, trong đó chìa khóa của lời giải là nhận ra cấu trúc thích hợp để áp dụng bất đẳng thức Cauchy-Schwarz. Từ hướng tiếp cận này, ta có thể xây dựng thêm nhiều bài toán tương tự với mức độ biến đổi khác nhau, vừa giúp củng cố phương pháp, vừa làm rõ tính khái quát của dạng toán. Sau đây là một số bài toán tương tự.

**Bài 1.** Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $$A = 2x + \sqrt{5 - x^2}$$.

**Bài 2.** Tìm giá trị lớn nhất của biểu thức $$B = 3x + 2\sqrt{1 - x^2} + x\sqrt{1 - x^2}$$.

**Bài toán 3.** Tìm giá trị nhỏ nhất của biểu thức

$$
T = \sqrt{-x^2 + 4x + 12} - \sqrt{-x^2 + 2x + 3}.
$$

*(Trích đề thi chọn học sinh giỏi tỉnh Vĩnh Long)*

**Lời giải.** Với điều kiện $$-1 \le x \le 3$$, ta có

$$
T = \dfrac{2x + 9}{\sqrt{-x^2 + 4x + 12} + \sqrt{-x^2 + 2x + 3}}.
$$

Mặt khác, sử dụng bất đẳng thức AM - GM, ta có

$$
\begin{aligned}
\sqrt{-x^2 + 4x + 12} + \sqrt{-x^2 + 2x + 3} &= \dfrac{1}{\sqrt{3}} \cdot \sqrt{(3x + 6)(6 - x)} + \dfrac{1}{\sqrt{3}} \cdot \sqrt{(3x + 3)(3 - x)} \\
&\le \dfrac{(3x + 6) + (6 - x)}{2\sqrt{3}} + \dfrac{(3x + 3) + (3 - x)}{2\sqrt{3}} = \dfrac{2x + 9}{\sqrt{3}}.
\end{aligned}
$$

Do đó $$T \ge \sqrt{3}$$.

$$T = \sqrt{3}$$ khi $$3x + 6 = 6 - x$$ và $$3x + 3 = 3 - x$$ hay $$x = 0$$.

Vậy giá trị nhỏ nhất của $$T$$ là $$\sqrt{3}$$.

**Nhận xét.** Bài toán được giải bằng kỹ thuật quen thuộc nhưng hiệu quả: liên hợp để đưa hiệu hai căn về một phân thức, sau đó đánh giá tổng các căn bằng bất đẳng thức AM-GM. Điểm tinh tế nằm ở việc đưa các biểu thức dưới căn về dạng tích, nhờ đó tổng căn được khống chế bởi một biểu thức đại số. Đây là dạng toán tiêu biểu cho phương pháp "liên hợp - đánh giá mẫu", thường xuất hiện trong các bài cực trị có chứa căn thức. Sau đây là một số bài toán tương tự.

**Bài 1.** Tìm giá trị nhỏ nhất của biểu thức

$$
T = \sqrt{-x^2 + 6x + 16} - \sqrt{-x^2 + 4x + 5}.
$$

**Bài 2.** Tìm giá trị nhỏ nhất của biểu thức

$$
Q = \sqrt{x^2 + 2y^2 - 6x + 4y + 11} + \sqrt{x^2 + 3y^2 + 2x + 6y + 4}.
$$

**Bài 3.** Tìm giá trị lớn nhất của biểu thức

$$
P = \left\lvert \sqrt{x^2 - 4x + 5} - \sqrt{x^2 + 6x + 13} \right\rvert.
$$

**Bài toán 4.** Xét các số thực $$x, y$$ thỏa mãn $$x^2 + y^2 = x + 2$$, tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $$P = x + 2y$$.

*(Trích đề thi chọn học sinh giỏi tỉnh Đắk Lắk)*

**Lời giải 1.** Thay $$x = P - 2y$$ vào giả thiết ta được $$(P - 2y)^2 + y^2 = (P - 2y) + 2$$ hay $$5y^2 + (2 - 4P)y + (P^2 - P - 2) = 0$$.

Xem đẳng thức trên là phương trình bậc hai ẩn $$y$$. Điều kiện có nghiệm của phương trình là

$$
\Delta' = -P^2 + P + 11 \ge 0 \Rightarrow \dfrac{1 - 3\sqrt{5}}{2} \le P \le \dfrac{1 + 3\sqrt{5}}{2}.
$$

Đẳng thức xảy ra khi phương trình có nghiệm kép.

Vậy giá trị lớn nhất của biểu thức $$P$$ là $$\dfrac{1 + 3\sqrt{5}}{2}$$, giá trị nhỏ nhất của $$P$$ là $$\dfrac{1 - 3\sqrt{5}}{2}$$.

**Lời giải 2.** Giả thiết của bài toán có thể viết lại thành $$\left(x - \dfrac{1}{2}\right)^2 + y^2 = \dfrac{9}{4}$$.

Sử dụng bất đẳng thức Cauchy-Schwarz, ta có

$$
\left(x - \dfrac{1}{2} + 2y\right)^2 \le (1^2 + 2^2)\left(\left(x - \dfrac{1}{2}\right)^2 + y^2\right) = \dfrac{45}{4}.
$$

Suy ra $$-\dfrac{3\sqrt{5}}{2} \le x - \dfrac{1}{2} + 2y \le \dfrac{3\sqrt{5}}{2}$$ hay

$$
\dfrac{1 - 3\sqrt{5}}{2} \le P = x + 2y \le \dfrac{1 + 3\sqrt{5}}{2}.
$$

Đẳng thức xảy ra khi $$x - \dfrac{1}{2} = \dfrac{y}{2}$$ hay $$y = 2x - 1$$.

Thay vào giả thiết ta được $$x = \dfrac{1}{2} \pm \dfrac{3\sqrt{5}}{10}$$.

Vậy giá trị lớn nhất của $$P$$ là $$\dfrac{1 + 3\sqrt{5}}{2}$$, đạt được khi $$x = \dfrac{1}{2} + \dfrac{3\sqrt{5}}{10}$$, $$y = \dfrac{3\sqrt{5}}{5}$$. Giá trị nhỏ nhất của $$P$$ là $$\dfrac{1 - 3\sqrt{5}}{2}$$, đạt được khi $$x = \dfrac{1}{2} - \dfrac{3\sqrt{5}}{10}$$, $$y = -\dfrac{3\sqrt{5}}{5}$$.

**Nhận xét.** Lời giải 1 dựa trên điều kiện để phương trình bậc hai có nghiệm, nên học sinh tiếp cận bài toán trực tiếp và ít phải suy nghĩ nhiều về các kĩ thuật biến đổi bất đẳng thức. Lời giải 2 sử dụng bất đẳng thức Cauchy-Schwarz, với cách phân tích hợp lí nên việc tính toán khá gọn nhẹ. Sau đây là một số bài toán tương tự.

**Bài 1.** Xét các số thực $$x, y$$ thỏa mãn $$x^2 + y^2 = 5$$, tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $$A = x + 2y$$.

**Bài 2.** Xét các số thực $$x, y$$ thỏa mãn $$x^2 + y^2 - 4x + 2y - 4 = 0$$, tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $$B = 3x - 4y$$.

**Bài 3.** Xét các số thực $$x, y$$ thỏa mãn $$2x^2 + y^2 = 4$$, tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $$C = x + y$$.

**Bài toán 5.** Xét các số thực $$a, b$$ thỏa mãn $$a > b > 0$$ và $$(a - b)\sqrt{ab} = 1$$, tìm giá trị nhỏ nhất của biểu thức

$$
S = \dfrac{1 + 4a^2b^2}{ab} + \dfrac{15}{a + b}.
$$

*(Trích đề thi chọn học sinh giỏi tỉnh Hà Tĩnh)*

**Lời giải.** Từ giả thiết ta có $$(a - b)^2 = \dfrac{1}{ab}$$ hay $$(a + b)^2 = \dfrac{1}{ab} + 4ab$$.

Sử dụng bất đẳng thức AM-GM, ta nhận được

$$
(a + b)^2 = \dfrac{1}{ab} + 4ab \ge 2\sqrt{\dfrac{1}{ab} \cdot 4ab} = 4,
$$

suy ra $$a + b \ge 2$$.

Tiếp tục sử dụng bất đẳng thức AM-GM, ta nhận được

$$
\begin{aligned}
S &= \dfrac{1}{ab} + 4ab + \dfrac{15}{a + b} = (a + b)^2 + \dfrac{8}{a + b} + \dfrac{8}{a + b} - \dfrac{1}{a + b} \\
&\ge 3\sqrt[3]{(a + b)^2 \cdot \dfrac{8}{a + b} \cdot \dfrac{8}{a + b}} - \dfrac{1}{2} = \dfrac{23}{2}.
\end{aligned}
$$

Dấu đẳng thức xảy ra khi $$a + b = 2$$, $$ab = \dfrac{1}{2}$$, $$a > b > 0$$, suy ra $$a = 1 + \dfrac{\sqrt{2}}{2}$$, $$b = 1 - \dfrac{\sqrt{2}}{2}$$.

Vậy giá trị nhỏ nhất của $$S$$ là $$\dfrac{23}{2}$$.

**Bài toán 6.** Xét các số thực dương $$a, b$$ thỏa mãn $$a + b = 2$$, tìm giá trị nhỏ nhất của biểu thức

$$
P = 2026 + 5(a^2 + b^2) + \dfrac{4(ab + a + b)}{a^2 + b^2 + 1}.
$$

*(Trích đề thi chọn học sinh giỏi tỉnh Lào Cai)*

**Lời giải.** Đặt $$K = 5(a^2 + b^2) + \dfrac{4(ab + a + b)}{a^2 + b^2 + 1}$$ và $$t = ab$$ thì $$0 < t = ab \le \left(\dfrac{a + b}{2}\right)^2 = 1$$ và $$a^2 + b^2 = (a + b)^2 - 2ab = 4 - 2t$$,

$$
K = 5(4 - 2ab) + \dfrac{4(ab + 2)}{5 - 2ab} = 20 - 10t + \dfrac{4t + 8}{5 - 2t}.
$$

Với $$0 < t \le 1$$, ta sẽ chứng minh $$K \ge 14$$ hay

$$
6 - 10t + \dfrac{4t + 8}{5 - 2t} \ge 0 \quad \text{hay} \quad (t - 1)(10t - 19) \ge 0.
$$

Bất đẳng thức cuối luôn đúng với $$0 < t \le 1$$.

$$K = 14$$ khi $$t = 1$$ hay $$a = b = 1$$.

Vậy giá trị nhỏ nhất của $$P$$ là $$2040$$.

**Bài toán 7.** Xét các số thực $$a, b$$ thỏa mãn $$a \ge 1$$, $$b > -1$$, $$\sqrt{ab + a - b - 1} + 1 \le 2\sqrt{b + 1}$$, tìm giá trị lớn nhất của biểu thức

$$
B = \dfrac{208\sqrt{ab + a - b - 1}}{25a + 27b + 2} + \dfrac{15(a - 1)}{b + 1}.
$$

*(Trích đề thi chọn học sinh giỏi tỉnh Hưng Yên)*

**Lời giải.** Đặt $$x = \sqrt{a - 1}$$, $$y = \sqrt{b + 1}$$ thì $$x \ge 0$$, $$y > 0$$.

Giả thiết của bài toán có thể viết lại thành $$\sqrt{(a - 1)(b + 1)} + 1 \le 2\sqrt{b + 1}$$ hay $$xy + 1 \le 2y$$.

Sử dụng bất đẳng thức AM-GM, ta có $$2y \ge xy + 1 \ge 2\sqrt{xy}$$, suy ra $$\dfrac{x}{y} \le 1$$.

Từ đó

$$
\begin{aligned}
B &= \dfrac{208\sqrt{(a - 1)(b + 1)}}{25(a - 1) + 27(b + 1)} + \dfrac{15(a - 1)}{b + 1} = \dfrac{208xy}{25(x^2 + y^2) + 2y^2} + 15\left(\dfrac{x}{y}\right)^2 \\
&\le \dfrac{208xy}{25 \cdot 2xy + 2y^2} + 15\left(\dfrac{x}{y}\right)^2 = \dfrac{208}{50 + 2 \cdot \dfrac{y}{x}} + 15\left(\dfrac{x}{y}\right)^2 \le \dfrac{208}{50 + 2 \cdot 1} + 15 \cdot 1^2 = 19.
\end{aligned}
$$

$$B = 19$$ khi $$x = y = 1$$ hay $$a = 2$$, $$b = 0$$.

Vậy giá trị lớn nhất của $$B$$ là $$19$$.

Sau đây là một số bài toán tương tự.

**Bài 1.** Cho $$a, b$$ là các số thực dương thỏa mãn $$a + b = 1$$. Chứng minh rằng

$$
\dfrac{2}{ab} + \dfrac{3}{a^2 + b^2} \ge 14.
$$

**Bài 2.** Xét các số thực dương $$x, y$$ thỏa mãn $$x \ge 2y$$, tìm giá trị nhỏ nhất của $$M = \dfrac{x^2 + y^2}{xy}$$.

**Bài 3.** Với $$x, y$$ là các số thực dương, tìm giá trị nhỏ nhất của biểu thức

$$
S = \dfrac{(x + y)^2}{x^2 + y^2} + \dfrac{(x + y)^2}{xy}.
$$

**Bài 4.** Xét các số thực dương $$x, y$$ thỏa mãn $$xy = 3$$, tìm giá trị nhỏ nhất của biểu thức

$$
P = \dfrac{3}{x} + \dfrac{9}{y} - \dfrac{26}{3x + y}.
$$

**Bài 5.** Cho $$a, b$$ là các số thực thỏa mãn $$a > 1$$, $$b > 1$$. Chứng minh rằng

$$
\dfrac{a^3 + b^3 - (a^2 + b^2)}{(a - 1)(b - 1)} \ge 8.
$$

**Bài toán 8.** Xét các số thực dương $$a, b, c$$ thay đổi và thỏa mãn $$bc + 2ca + 3ab \le abc$$, tìm giá trị lớn nhất của biểu thức

$$
P = \dfrac{\sqrt{b^2 + 6ab + 4a^2}}{ab} + \dfrac{\sqrt{4c^2 + 18bc + 9b^2}}{bc} + \dfrac{\sqrt{9a^2 + 9ca + c^2}}{ca}.
$$

*(Trích đề thi chọn học sinh giỏi tỉnh Ninh Bình)*

**Lời giải.** Giả thiết của bài toán có thể viết lại thành $$\dfrac{1}{a} + \dfrac{2}{b} + \dfrac{3}{c} \le 1$$.

Đặt $$x = \dfrac{1}{a}$$, $$y = \dfrac{2}{b}$$, $$z = \dfrac{3}{c}$$ thì $$x, y, z > 0$$ và $$x + y + z \le 1$$. Khi đó

$$
P = \sqrt{x^2 + 3xy + y^2} + \sqrt{y^2 + 3yz + z^2} + \sqrt{z^2 + 3zx + x^2}.
$$

Ta có

$$
\sqrt{x^2 + 3xy + y^2} = \sqrt{\dfrac{5(x + y)^2 - (x - y)^2}{4}} \le \dfrac{\sqrt{5}(x + y)}{2}.
$$

Từ các bất đẳng thức tương tự, cộng theo vế ta nhận được $$P \le \sqrt{5}(x + y + z) \le \sqrt{5}$$.

$$P = \sqrt{5}$$ khi $$x = y = z = \dfrac{1}{3}$$ hay $$a = 3$$, $$b = 6$$, $$c = 9$$.

Vậy giá trị lớn nhất của $$P$$ là $$\sqrt{5}$$.

*Sau đây là một số bài toán tương tự*

**Bài 1.** Cho $$x, y, z$$ là các số thực dương. Chứng minh rằng

$$
\sqrt{x^2 + xy + 2y^2} + \sqrt{y^2 + yz + 2z^2} + \sqrt{z^2 + zx + 2x^2} \ge 2(x + y + z).
$$

**Bài 2.** Cho $$x, y, z$$ là các số thực dương thỏa mãn $$\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 1$$. Chứng minh rằng

$$
\dfrac{\sqrt{x^2 + 2y^2}}{xy} + \dfrac{\sqrt{y^2 + 2z^2}}{yz} + \dfrac{\sqrt{z^2 + 2x^2}}{zx} \ge \sqrt{3}.
$$

**Bài 3.** Cho $$x, y, z$$ là các số thực dương thỏa mãn $$xy + yz + zx = 1$$. Chứng minh rằng

$$
x\sqrt{2y^2 + 3z^2} + y\sqrt{2z^2 + 3x^2} + z\sqrt{2x^2 + 3y^2} \ge \sqrt{5}.
$$

**Bài toán 9.** Xét các số thực dương $$a, b, c$$ thay đổi thỏa mãn $$a^2 + b^2 + c^2 = 3$$, tìm giá trị nhỏ nhất của biểu thức

$$
P = \dfrac{a + 2}{a^2 + a + 1} + \dfrac{b + 2}{b^2 + b + 1} + \dfrac{c + 2}{c^2 + c + 1}.
$$

*(Trích đề thi chọn học sinh giỏi tỉnh Gia Lai)*

**Lời giải.** Từ giả thiết của bài toán ta có $$(a + b + c)^2 \le 3(a^2 + b^2 + c^2) = 9$$, suy ra $$a + b + c \le 3$$.

Ta có

$$
\dfrac{a + 2}{a^2 + a + 1} = \dfrac{a + 1}{a^2 + a + 1} + \dfrac{1}{a^2 + a + 1} = \left(1 - \dfrac{a^2}{a^2 + a + 1}\right) + \dfrac{1}{a^2 + a + 1}.
$$

Sử dụng các kết quả tương tự ta được

$$
P = 3 - \left(\dfrac{a^2}{a^2 + a + 1} + \dfrac{b^2}{b^2 + b + 1} + \dfrac{c^2}{c^2 + c + 1}\right) + \left(\dfrac{1}{a^2 + a + 1} + \dfrac{1}{b^2 + b + 1} + \dfrac{1}{c^2 + c + 1}\right).
$$

Ta có

$$
\dfrac{a^2}{a^2 + a + 1} + \dfrac{b^2}{b^2 + b + 1} + \dfrac{c^2}{c^2 + c + 1} \le \dfrac{a^2}{2a + a} + \dfrac{b^2}{2b + b} + \dfrac{c^2}{2c + c} = \dfrac{a + b + c}{3} \le 1.
$$

$$
\dfrac{1}{a^2 + a + 1} + \dfrac{1}{b^2 + b + 1} + \dfrac{1}{c^2 + c + 1} \ge \dfrac{9}{a^2 + b^2 + c^2 + a + b + c + 3} \ge \dfrac{9}{3 + 3 + 3} = 1.
$$

Từ đó suy ra $$P \ge 3$$.

$$P = 3$$ khi $$a = b = c = 1$$.

Vậy giá trị nhỏ nhất của $$P$$ là $$3$$.

**Bài toán 10.** Cho $$a, b, c$$ là các số thực dương thỏa mãn $$abc = 1$$. Chứng minh rằng

a) $$a^2 + b^2 + c^2 + ab + bc + ca \ge 3 + a + b + c$$.

b)

$$
T = \dfrac{2a^2 + \dfrac{1}{a}}{b + \dfrac{1}{a} + 1} + \dfrac{2b^2 + \dfrac{1}{b}}{c + \dfrac{1}{b} + 1} + \dfrac{2c^2 + \dfrac{1}{c}}{a + \dfrac{1}{c} + 1} \ge 3.
$$

*(Trích đề thi chọn học sinh giỏi Thành phố Huế)*

**Lời giải.**

a) Sử dụng bất đẳng thức AM-GM, ta nhận được $$ab + bc + ca \ge 3\sqrt[3]{a^2b^2c^2} = 3$$.

Mặt khác, ta có $$a^2 + b^2 + c^2 \ge \dfrac{1}{3}(a + b + c)^2 \ge \dfrac{1}{3} \cdot 3\sqrt[3]{abc}(a + b + c) = a + b + c$$.

Cộng theo vế hai bất đẳng thức trên ta được $$a^2 + b^2 + c^2 + ab + bc + ca \ge 3 + a + b + c$$.

b)

$$
T = 2\left(\dfrac{a^3}{ab + a + 1} + \dfrac{b^3}{bc + b + 1} + \dfrac{c^3}{ca + c + 1}\right) + \left(\dfrac{1}{ab + a + 1} + \dfrac{1}{bc + b + 1} + \dfrac{1}{ca + c + 1}\right).
$$

Sử dụng bất đẳng thức Cauchy-Schwarz ta có

$$
\begin{aligned}
\dfrac{a^3}{ab + a + 1} + \dfrac{b^3}{bc + b + 1} + \dfrac{c^3}{ca + c + 1} &= \dfrac{a^3}{ab + a + abc} + \dfrac{b^3}{bc + b + abc} + \dfrac{c^3}{ca + c + abc} \\
&= \dfrac{a^2}{b + 1 + bc} + \dfrac{b^2}{c + 1 + ca} + \dfrac{c^2}{a + 1 + ab} \\
&\ge \dfrac{(a + b + c)^2}{a + b + c + ab + bc + ca + 3} \\
&= \dfrac{(a^2 + b^2 + c^2 + ab + bc + ca) + ab + bc + ca}{a + b + c + ab + bc + ca + 3} \\
&\ge \dfrac{(3 + a + b + c) + ab + bc + ca}{a + b + c + ab + bc + ca + 3} = 1.
\end{aligned}
$$

Mặt khác, với $$abc = 1$$ thì ta luôn có

$$
\dfrac{1}{ab + a + 1} + \dfrac{1}{bc + b + 1} + \dfrac{1}{ca + c + 1} = 1
$$

(kết quả quen thuộc).

Vậy $$T \ge 2 \cdot 1 + 1 = 3$$. Dấu đẳng thức xảy ra khi $$a = b = c = 1$$.

**Nhận xét.** Với điều kiện $$abc = 1$$ thì đẳng thức $$\dfrac{1}{ab + a + 1} + \dfrac{1}{bc + b + 1} + \dfrac{1}{ca + c + 1} = 1$$ là một kết quả thú vị. Xuất phát từ đó, nhiều bài toán hay đã được đề xuất trong các kì thi và trên các tạp chí.

Một số bài toán tương tự.

**Bài 1.** Cho $$a, b, c$$ là các số thực dương thỏa mãn $$abc = 1$$. Chứng minh rằng

$$
\dfrac{a}{(1 + a + ab)^2} + \dfrac{b}{(1 + b + bc)^2} + \dfrac{c}{(1 + c + ca)^2} \ge \dfrac{1}{a + b + c}.
$$

**Bài 2.** Cho $$a, b, c$$ là các số thực dương thỏa mãn $$abc = 1$$. Chứng minh rằng

$$
\dfrac{1}{\sqrt{3a + 4b + 2c}} + \dfrac{1}{\sqrt{3b + 4c + 2a}} + \dfrac{1}{\sqrt{3c + 4a + 2c}} \le 1.
$$

*(Toán Tuổi thơ 2, số 172)*

**Bài 3.** Xét các số thực dương $$a, b, c$$ thay đổi thỏa mãn $$abc = 1$$, tìm giá trị lớn nhất của biểu thức

$$
P = \dfrac{1}{a + 2b + 3} + \dfrac{1}{b + 2c + 3} + \dfrac{1}{c + 2a + 3}.
$$

*(Thi học sinh giỏi Toán 9, tỉnh Nghệ An, năm học 2014 - 2015)*

**Bài 4.** Xét các số thực dương $$a, b, c$$ thay đổi thỏa mãn $$abc = 1$$, tìm giá trị lớn nhất của biểu thức

$$
P = \dfrac{1}{a + ab + 4} + \dfrac{1}{b + bc + 4} + \dfrac{1}{c + ca + 4}.
$$

**Bài toán 11.** Xét các số thực dương $$x, y, z$$ thỏa mãn $$x \ge z$$, tìm giá trị lớn nhất của biểu thức

$$
P = \dfrac{x}{\sqrt{x^2 + y^2}} + \dfrac{y}{\sqrt{y^2 + z^2}} + \sqrt{\dfrac{z}{z + x}}.
$$

*(Trích đề thi chọn học sinh giỏi tỉnh Bắc Ninh)*

**Lời giải.**

$$
P = \dfrac{1}{\sqrt{1 + \dfrac{y^2}{x^2}}} + \dfrac{1}{\sqrt{1 + \dfrac{z^2}{y^2}}} + \sqrt{\dfrac{1}{1 + \dfrac{x}{z}}}.
$$

Đặt $$a = \dfrac{y}{x}$$, $$b = \dfrac{z}{y}$$, $$c = \dfrac{x}{z}$$ thì $$a, b, c > 0$$, $$abc = 1$$.

Khi đó $$P = \dfrac{1}{\sqrt{1 + a^2}} + \dfrac{1}{\sqrt{1 + b^2}} + \dfrac{1}{\sqrt{1 + c}}$$.

Chú ý $$c \ge 1$$ nên $$ab \le 1$$, với điều kiện này ta có $$\dfrac{1}{1 + a^2} + \dfrac{1}{1 + b^2} \le \dfrac{2}{1 + ab}$$.

Thật vậy, bất đẳng thức trên tương đương với

$$
\dfrac{(1 - ab)(a - b)^2}{(1 + a^2)(1 + b^2)(1 + ab)} \ge 0 \quad \text{(luôn đúng)}.
$$

Sử dụng bất đẳng thức Cauchy-Schwarz, kết hợp kết quả trên, ta nhận được

$$
\dfrac{1}{\sqrt{1 + a^2}} + \dfrac{1}{\sqrt{1 + b^2}} \le \sqrt{2\left(\dfrac{1}{1 + a^2} + \dfrac{1}{1 + b^2}\right)} \le \dfrac{2}{\sqrt{1 + ab}}.
$$

Từ đó ta có

$$
P \le \dfrac{2}{\sqrt{1 + ab}} + \dfrac{1}{\sqrt{1 + c}} = \dfrac{2}{\sqrt{1 + \dfrac{1}{c}}} + \dfrac{1}{\sqrt{1 + c}} = \dfrac{2\sqrt{c} + 1}{\sqrt{c + 1}}.
$$

Ta sẽ chứng minh $$\dfrac{2\sqrt{c} + 1}{\sqrt{c + 1}} \le \sqrt{5}$$.

Thật vậy, bất đẳng thức tương đương với $$(\sqrt{c} - 2)^2 \ge 0$$ (luôn đúng).

Dấu đẳng thức xảy ra khi $$a = b = \dfrac{1}{2}$$, $$c = 4$$ hay $$x = 2y = 4z$$.

Vậy giá trị lớn nhất của $$P$$ là $$\sqrt{5}$$.

**Nhận xét.** Bổ đề $$\dfrac{1}{1 + a^2} + \dfrac{1}{1 + b^2} \le \dfrac{2}{1 + ab}$$, với mọi $$a, b > 0$$, $$ab \le 1$$ là một kết quả quan trọng, có nhiều ứng dụng. Đây có thể xem là "chìa khóa" trong lời giải của nhiều bài toán bất đẳng thức.

Một số bài toán tương tự.

**Bài 1.** Cho $$a, b$$ là các số thực dương. Chứng minh rằng $$\dfrac{1}{1 + 2a} + \dfrac{1}{1 + 2b} \ge \dfrac{2}{ab + 2}$$.

**Bài 2.** *(VMO, 2009)* Giải hệ phương trình

$$
\begin{cases} \dfrac{1}{\sqrt{1 + 2x^2}} + \dfrac{1}{\sqrt{1 + 2y^2}} = \dfrac{2}{\sqrt{1 + 2xy}} \\ \sqrt{x(1 - 2x)} + \sqrt{y(1 - 2y)} = \dfrac{2}{9}. \end{cases}
$$

**Bài 3.** Xét các số thực $$x, y, z$$ thỏa mãn $$1 \le x, y, z \le 4$$, $$x \ge y$$, $$x \ge z$$, tìm giá trị nhỏ nhất của biểu thức

$$
P = \dfrac{x}{2x + 3y} + \dfrac{y}{y + z} + \dfrac{z}{z + x}.
$$

**Bài 4.** Cho $$a, b, c$$ là các số thực dương. Chứng minh

$$
\sqrt{\dfrac{2a}{a + b}} + \sqrt{\dfrac{2b}{b + c}} + \sqrt{\dfrac{2c}{c + a}} \le 3.
$$

**Bài 5.** *(Việt Nam TST, 2005)* Cho $$a, b, c$$ là các số thực dương. Chứng minh rằng

$$
\dfrac{a^3}{(a + b)^3} + \dfrac{b^3}{(b + c)^3} + \dfrac{c^3}{(c + a)^3} \ge \dfrac{3}{8}.
$$
