---
layout: ttt_article
title: "Bất đẳng thức trong kì thi vào lớp 10 năm 2025"
issue: "275"
order: 2
section: "Giải toán thế nào?"
pages: "2–7"
author: "Cao Minh Quang (Trường THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
permalink: /ttt/275/02-bat-dang-thuc-trong-ki-thi-vao-lop-10-nam-2025/
---

Trước hết ta nhắc lại một số kết quả quen thuộc sau: Cho $$a, b, c$$ là các số thực dương, khi đó ta có:

1) $$a + b + c \ge \sqrt{ab} + \sqrt{bc} + \sqrt{ca}$$.

2) $$\sqrt{a^2 + b^2 + c^2} \ge \dfrac{1}{\sqrt{3}}(a + b + c)$$.

3) $$\dfrac{1}{a + b} \le \dfrac{1}{4}\left(\dfrac{1}{a} + \dfrac{1}{b}\right)$$.

4) $$\dfrac{1}{a + b + c} \le \dfrac{1}{9}\left(\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}\right)$$.

Đẳng thức xảy ra trong mỗi kết quả trên khi các biến bằng nhau. Việc xác định điều kiện của các biến để xảy ra đẳng thức trong bài toán bất đẳng thức rất quan trọng, nó sẽ giúp ta rất nhiều trong việc định hướng tìm cách giải.

Ta cần chú ý một số kỹ thuật để bổ trợ lời giải trong bài toán bất đẳng thức:

- **Kĩ thuật thêm bớt** để tạo ra các biểu thức mới ở hai vế của bất đẳng thức mà ta có thể đánh giá được. Chẳng hạn như:

$$
A = A + B - B = \frac{A}{B} \cdot B = A \cdot 1 \cdot 1 \cdots 1 = \sqrt{A} \cdot \sqrt{A} = \sqrt[3]{A} \cdot \sqrt[3]{A} \cdot \sqrt[3]{A}.
$$

- **Kĩ thuật đổi biến**: Một số bài toán có chứa căn thức, phân thức thì ta có thể đổi biến để dễ nhận thấy các mối quan hệ của các đại lượng, từ đó ta có định hướng cho lời giải. Chẳng hạn những phép thế đơn giản như $$x = \sqrt{a}$$, $$x = \dfrac{1}{a}$$,...

## Một số bài toán

### Bài toán 1

Cho $$a, b, c$$ là các số thực dương thoả mãn $$a + b + c = 1$$. Chứng minh rằng

$$
\sqrt[3]{a + 2b} + \sqrt[3]{b + 2c} + \sqrt[3]{c + 2a} \le 3.
$$

*(Thi vào lớp 10 chuyên Toán tỉnh Sóc Trăng)*

**Phân tích.** Ta nhận thấy rằng, vế trái của bất đẳng thức có chứa căn bậc ba, dễ thấy đẳng thức xảy ra khi $$a = b = c = \dfrac{1}{3}$$. Khi đó $$a + 2b = 1$$. Do đó, ta sẽ dùng bất đẳng thức AM–GM cho ba số dương $$a + 2b, 1, 1$$.

**Lời giải.** Sử dụng bất đẳng thức AM–GM, ta có

$$
\begin{aligned}
\sqrt[3]{(a + 2b) \cdot 1 \cdot 1} &\le \frac{a + 2b + 2}{3}, \\
\sqrt[3]{(b + 2c) \cdot 1 \cdot 1} &\le \frac{b + 2c + 2}{3}, \\
\sqrt[3]{(c + 2a) \cdot 1 \cdot 1} &\le \frac{c + 2a + 2}{3}.
\end{aligned}
$$

Cộng theo vế các bất đẳng thức trên, ta nhận được

$$
\sqrt[3]{a + 2b} + \sqrt[3]{b + 2c} + \sqrt[3]{c + 2a} \le \frac{3a + 3b + 3c + 6}{3} = 3.
$$

Đẳng thức xảy ra khi và chỉ khi $$a = b = c = \dfrac{1}{3}$$.

Bài toán trên là một kết quả đơn giản, phù hợp cho các bạn mới làm quen bài toán bất đẳng thức. Các bạn có thể rèn luyện thêm thông qua các bài toán sau:

**Bài toán 1.1.** Cho $$a, b, c$$ là các số thực dương thoả mãn $$a + b + c = \dfrac{3}{4}$$. Chứng minh rằng $$\sqrt[3]{a + 3b} + \sqrt[3]{b + 3c} + \sqrt[3]{c + 3a} \le 3$$.

**Bài toán 1.2.** [Japan, 2005] Cho $$a, b, c$$ là các số thực dương thoả mãn $$a + b + c = 1$$. Chứng minh rằng

$$
a\sqrt[3]{1 + b - c} + b\sqrt[3]{1 + c - a} + c\sqrt[3]{1 + a - b} \le 1.
$$

**Bài toán 1.3.** Cho $$a, b, c$$ là các số thực dương thoả mãn $$a + b + c = 3$$. Chứng minh rằng $$\sqrt[5]{2a + b} + \sqrt[5]{2b + c} + \sqrt[5]{2c + a} \le 3\sqrt[5]{3}$$.

**Bài toán 1.4.** Cho $$a, b, c$$ là các số thực dương thoả mãn $$a + b + c = 3$$. Chứng minh rằng

$$
\sqrt[5]{(2a + b)(a + c)a} + \sqrt[5]{(2b + c)(b + a)b} + \sqrt[5]{(2c + a)(c + b)c} \le 3\sqrt[5]{6}.
$$

### Bài toán 2

Cho $$x, y$$ là các số thực dương thỏa mãn $$xy \ge 1$$. Chứng minh rằng

$$
\left(x + 2y + \frac{2}{x + 1}\right)\left(y + 2x + \frac{2}{y + 1}\right) \ge 16.
$$

*(Thi vào lớp 10 chuyên Toán tỉnh Bình Phước)*

**Phân tích.** Ta có $$x + y \ge 2\sqrt{xy} \ge 2$$ và đẳng thức xảy ra khi $$x = y = 1$$. Bất đẳng thức cần chứng minh trên có thể tiếp cận theo hai hướng cơ bản: Sử dụng bất đẳng thức AM–GM để đánh giá từng nhân tử ở vế trái của bất đẳng thức hoặc biến đổi đại số để đưa bất đẳng thức về dạng mới. Nhóm các số hạng hợp lí và dùng bất đẳng thức AM–GM để đánh giá và thu gọn.

**Lời giải.**

*Cách 1.* Sử dụng bất đẳng thức AM–GM, ta có

$$
\begin{aligned}
x + 2y + \frac{2}{x + 1} &= \left(\frac{x + 1}{2} + \frac{2}{x + 1}\right) + \left(\frac{x}{2} + \frac{y}{2}\right) + \frac{3y}{2} - \frac{1}{2} \\
&\ge 2 + 2 \cdot \frac{1}{2} + \frac{3y}{2} - \frac{1}{2} = \frac{3y}{2} + \frac{5}{2}.
\end{aligned}
$$

Một cách tương tự ta cũng có

$$
y + 2x + \frac{2}{y + 1} \ge \frac{3x}{2} + \frac{5}{2}.
$$

Do đó

$$
\left(x + 2y + \frac{2}{x + 1}\right)\left(y + 2x + \frac{2}{y + 1}\right) \ge \left(\frac{3y}{2} + \frac{5}{2}\right)\left(\frac{3x}{2} + \frac{5}{2}\right) = \frac{9xy}{4} + \frac{15}{4}(x + y) + \frac{25}{4} \ge 16.
$$

*Cách 2.* Bất đẳng thức cần chứng minh tương đương với

$$
5xy + 2(x^2 + y^2) + \frac{2x}{y + 1} + \frac{2y}{x + 1} + \frac{4x}{x + 1} + \frac{4y}{y + 1} + \frac{4}{(x + 1)(y + 1)} \ge 16.
$$

Vì $$x^2 + y^2 \ge 2xy \ge 2$$ nên ta chỉ cần chứng minh

$$
\frac{x}{y + 1} + \frac{y}{x + 1} + \frac{2x}{x + 1} + \frac{2y}{y + 1} + \frac{2}{(x + 1)(y + 1)} \ge \frac{7}{2}.
$$

Quy đồng và rút gọn, bất đẳng thức trên tương đương với

$$
x^2 + y^2 + \frac{1}{2}xy \ge \frac{1}{2}(x + y) + \frac{3}{2}.
$$

Ta có $$x^2 + y^2 \ge \dfrac{(x + y)^2}{2}$$ và $$xy \ge 1$$ nên ta sẽ chứng minh

$$
\frac{(x + y)^2}{2} \ge \frac{1}{2}(x + y) + 1 \quad \text{hay} \quad (x + y - 2)(x + y + 1) \ge 0.
$$

Bất đẳng thức cuối cùng là đúng do $$x + y \ge 2\sqrt{xy} \ge 2$$.

**Bài tập tương tự**

**Bài toán 2.1.** Cho $$a, b$$ là các số thực dương thỏa mãn $$a + b = \sqrt{2}$$. Chứng minh rằng

$$
\left(a + \frac{1}{b}\right)^2 + \left(b + \frac{1}{a}\right)^2 \ge 9.
$$

**Bài toán 2.2.** [Belarus, 2005] Cho $$a, b$$ là các số thực dương. Chứng minh rằng

$$
\left(a^2 + b + \frac{3}{4}\right)\left(b^2 + a + \frac{3}{4}\right) \ge \left(2a + \frac{1}{2}\right)\left(2b + \frac{1}{2}\right).
$$

### Bài toán 3

Với $$x, y, z$$ là các số thực dương thỏa mãn $$x + y + z = 3xyz$$, tìm giá trị nhỏ nhất của biểu thức

$$
B = \frac{yz}{x^3(z + 2y)} + \frac{zx}{y^3(x + 2z)} + \frac{xy}{z^3(y + 2x)}.
$$

*(Thi vào lớp 10 chuyên Toán tỉnh Lai Châu)*

**Phân tích.** Nhiều bài toán với điều kiện ràng buộc như bài toán 3, ta có thể chuyển đổi về bài toán mới với hình thức gọn hơn, bằng kĩ thuật đổi biến.

**Lời giải.** Từ điều kiện $$x + y + z = 3xyz$$, ta có

$$
\frac{1}{xy} + \frac{1}{yz} + \frac{1}{zx} = 3.
$$

Đặt $$a = \dfrac{1}{x}$$, $$b = \dfrac{1}{y}$$, $$c = \dfrac{1}{z}$$ thì $$a, b, c$$ là các số thực dương thỏa mãn $$ab + bc + ca = 3$$.

Khi đó

$$
B = \frac{a^3}{b + 2c} + \frac{b^3}{c + 2a} + \frac{c^3}{a + 2b}.
$$

Sử dụng bất đẳng thức AM–GM, ta có

$$
\begin{aligned}
\frac{a^3}{b + 2c} + \frac{a(b + 2c)}{9} &\ge \frac{2}{3}a^2, \\
\frac{b^3}{c + 2a} + \frac{b(c + 2a)}{9} &\ge \frac{2}{3}b^2, \\
\frac{c^3}{a + 2b} + \frac{c(a + 2b)}{9} &\ge \frac{2}{3}c^2.
\end{aligned}
$$

Cộng theo vế các bất đẳng thức trên, ta nhận được

$$
B + \frac{1}{3}(ab + bc + ca) \ge \frac{2}{3}(a^2 + b^2 + c^2) \ge \frac{2}{3}(ab + bc + ca).
$$

Do đó $$B \ge \dfrac{1}{3}(ab + bc + ca) = 1$$.

Đẳng thức xảy ra khi và chỉ khi $$a = b = c = 1$$ hay $$x = y = z = 1$$.

Vậy giá trị nhỏ nhất của $$B$$ bằng $$1$$, đạt được khi $$x = y = z = 1$$.

**Nhận xét.** Trong lời giải trên, chúng ta đã dùng kĩ thuật ghép nhóm trên cơ sở chọn "điểm rơi" trong bất đẳng thức AM–GM. Ta cũng có thể dễ dàng giải bài toán này bằng cách áp dụng bất đẳng thức Cauchy-Schwarz dạng cộng mẫu. Tuy nhiên, khi áp dụng bất đẳng thức dạng này, ta cần chứng minh kết quả như một bổ đề.

**Bài toán tương tự**

**Bài toán 3.1.** [IMO, 1995] Cho $$a, b, c$$ là các số thực dương thỏa mãn $$abc = 1$$. Chứng minh rằng

$$
\frac{1}{a^3(b + c)} + \frac{1}{b^3(c + a)} + \frac{1}{c^3(a + b)} \ge \frac{3}{2}.
$$

**Bài toán 3.2.** [IMO Shortlist, 1998] Cho $$a, b, c$$ là các số thực dương thỏa mãn $$abc = 1$$. Chứng minh rằng

$$
\frac{a^3}{(1 + b)(1 + c)} + \frac{b^3}{(1 + a)(1 + c)} + \frac{c^3}{(1 + a)(1 + b)} \ge \frac{3}{4}.
$$

### Bài toán 4

Xét các số thực dương $$a, b, c$$ thay đổi và thỏa mãn $$ab + bc + ca + abc = 4$$. Chứng minh $$abc \le 1$$ và tìm giá trị lớn nhất của biểu thức

$$
P = \frac{ab + c}{a^4 + b^4 + c} + \frac{bc + a}{b^4 + c^4 + a} + \frac{ca + b}{c^4 + a^4 + b} - \frac{3}{abc}.
$$

*(Thi vào lớp 10 chuyên Toán tỉnh Bà Rịa - Vũng Tàu)*

**Phân tích.** Phần thứ nhất của bài toán là việc chứng minh đánh giá $$abc \le 1$$ ở mức độ cơ bản. Kết quả này có thể giúp chúng ta tìm giá trị lớn nhất của $$P$$ thông qua chứng minh các kết quả đánh giá đại diện, bằng cách đưa bất đẳng thức về các đại lượng đồng bậc.

**Lời giải.** Sử dụng bất đẳng thức AM–GM, ta có

$$
4 = ab + bc + ca + abc \ge 4\sqrt[4]{a^3b^3c^3} \quad \text{suy ra} \quad abc \le 1.
$$

Sử dụng đánh giá $$x^2 + y^2 \ge \dfrac{1}{2}(x + y)^2$$, ta được

$$
a^4 + b^4 \ge \frac{1}{2}(a^2 + b^2)^2 \ge ab(a^2 + b^2).
$$

Chú ý rằng $$c = c \cdot 1 \ge abc^2$$, suy ra

$$
a^4 + b^4 + c \ge ab(a^2 + b^2) + abc^2 = ab(a^2 + b^2 + c^2).
$$

Chứng minh tương tự, ta có

$$
\begin{aligned}
b^4 + c^4 + a &\ge bc(a^2 + b^2 + c^2), \\
c^4 + a^4 + b &\ge ca(a^2 + b^2 + c^2).
\end{aligned}
$$

Suy ra

$$
\begin{aligned}
P &\le \frac{1}{a^2 + b^2 + c^2}\left(\frac{ab + c}{ab} + \frac{bc + a}{bc} + \frac{ca + b}{ca}\right) - \frac{3}{abc} \\
&= \frac{a^2 + b^2 + c^2 + 3abc}{abc(a^2 + b^2 + c^2)} - \frac{3}{abc} \\
&= \frac{1}{abc} + \frac{3}{a^2 + b^2 + c^2} - \frac{3}{abc} = \frac{3}{a^2 + b^2 + c^2} - \frac{2}{abc}.
\end{aligned}
$$

Mặt khác, do $$abc \le 1$$ nên ta có

$$
4 = ab + bc + ca + abc \le a^2 + b^2 + c^2 + 1 \quad \text{hay} \quad a^2 + b^2 + c^2 \ge 3.
$$

Từ đó ta có $$P \le -1$$.

Đẳng thức xảy ra khi và chỉ khi $$a = b = c = 1$$.

Vậy giá trị lớn nhất của $$P$$ bằng $$-1$$, đạt được khi $$a = b = c = 1$$.

**Bài tập tương tự**

**Bài toán 4.1.** [Korea, 1999] Cho $$a, b, c$$ là các số thực dương thỏa mãn $$abc \ge 1$$. Chứng minh rằng

$$
\frac{1}{a + b^4 + c^4} + \frac{1}{a^4 + b + c^4} + \frac{1}{a^4 + b^4 + c} \le 1.
$$

**Bài toán 4.2.** [Baltic Way, 2005] Cho $$a, b, c$$ là các số thực dương thỏa mãn $$abc = 1$$. Chứng minh rằng

$$
\frac{a}{a^2 + 2} + \frac{b}{b^2 + 2} + \frac{c}{c^2 + 2} \le 1.
$$

### Bài toán 5

a) Cho $$a, b, c$$ là các số thực dương thỏa mãn $$a + b + c = 6$$. Chứng minh $$a^3 + b^3 + c^3 \ge 24$$.

b) Với $$a, b, c$$ là các số thực không âm thỏa mãn $$a + b + c = 2026$$, tìm giá trị lớn nhất của biểu thức $$M = a^{2025}b + b^{2025}c + c^{2025}a$$.

*(Thi vào lớp 10 chuyên Toán tỉnh Lạng Sơn)*

**Phân tích.** Ý thứ nhất của bài toán là đánh giá một bất đẳng thức bậc ba, thông qua giả thiết là các đại lượng bậc nhất, việc chứng minh này có thể dễ dàng xử lý bằng bất đẳng thức AM–GM hoặc mạnh hơn là sử dụng bất đẳng thức trung bình lũy thừa. Ý thứ hai khó hơn rất nhiều khi chúng ta tìm cách so sánh một đại lượng có bậc cao với một hằng số (giá trị lớn nhất), việc này đòi hỏi chúng ta phải xử lý rất khéo léo các biến đổi đại số kết hợp bất đẳng thức AM–GM.

**Lời giải.**

a) Sử dụng bất đẳng thức AM–GM, ta có

$$
a^3 + 8 + 8 \ge 3\sqrt[3]{a^3 \cdot 8 \cdot 8} = 12a.
$$

Tương tự, $$b^3 + 16 \ge 12b$$, $$c^3 + 16 \ge 12c$$.

Do đó $$a^3 + b^3 + c^3 + 48 \ge 12(a + b + c) = 72$$, suy ra $$a^3 + b^3 + c^3 \ge 24$$.

Đẳng thức xảy ra khi và chỉ khi $$a = b = c = 2$$.

b) Giả sử $$a = \max\{a, b, c\}$$ tức $$a \ge b$$, $$a \ge c$$. Khi đó

$$
\begin{aligned}
M &= a^{2025}b + b^{2025}c + c^{2025}a \\
&\le a^{2025}b + ba^{2024}c + \frac{c^{2025}a}{2} + \frac{c^{2025}a}{2} \\
&\le a^{2025}b + ba^{2024}c + \frac{a^{2025}c}{2} + \frac{c^2a^{2024}}{2} \\
&= a^{2024}\left(ab + bc + \frac{ac}{2} + \frac{c^2}{2}\right) \\
&= a^{2024}(a + c)\left(b + \frac{c}{2}\right).
\end{aligned}
$$

Sử dụng bất đẳng thức AM–GM, ta có

$$
\begin{aligned}
\frac{M}{2025^{2025}} &\le \frac{a}{2025} \cdot \frac{a}{2025} \cdots \frac{a + c}{2025} \cdot \left(b + \frac{c}{2}\right) \\
&\le \left(\frac{\overbrace{\frac{a}{2025} + \dots + \frac{a}{2025}}^{2024 \text{ số hạng}} + \frac{a + c}{2025} + \left(b + \frac{c}{2}\right)}{2026}\right)^{2026} \\
&= \left(\frac{a + b + \frac{2027}{4050}c}{2026}\right)^{2026} \le \left(\frac{a + b + c}{2026}\right)^{2026} = 1.
\end{aligned}
$$

Suy ra $$M \le 2025^{2025}$$.

Đẳng thức xảy ra khi và chỉ khi $$a = 2025, b = 1, c = 0$$ hoặc các hoán vị.

Vậy giá trị lớn nhất của $$M$$ là $$2025^{2025}$$, đạt được khi $$a = 2025, b = 1, c = 0$$ hoặc các hoán vị.

**Nhận xét.** Lời giải bài toán trên đã đòi hỏi một kĩ thuật phân tích rất khó để xử lí. Trong một kì thi tuyển sinh lớp 10 THPT chuyên, rất ít thời gian để học sinh có thể giải bài này, bằng cách áp dụng bất đẳng thức AM–GM trường hợp tổng quát, vốn đã vượt ngoài chương trình. Có lẽ ý tưởng đề xuất bài toán này xuất phát từ các kết quả sau:

**Bài toán 5.1.** [Canada, 1999] Cho $$x, y, z$$ là các số thực không âm thỏa mãn $$x + y + z = 1$$. Chứng minh rằng

$$
x^2y + y^2z + z^2x \le \frac{4}{27}.
$$

Mở rộng hơn là bài toán sau:

**Bài toán 5.2.** Cho $$x, y, z$$ là các số thực không âm thỏa mãn $$x + y + z = 1$$. Chứng minh rằng

$$
x^ny + y^nz + z^nx \le \frac{n^n}{(n + 1)^{n + 1}}
$$

với mọi số tự nhiên $$n \ge 2$$.

### Bài toán 6

Cho ba số thực $$x, y, z$$ thỏa mãn $$(x - y)(y - z)(z - x) \ge 2$$. Chứng minh rằng

$$
x^2 + y^2 + z^2 \ge 2.
$$

*(Thi vào lớp 10 chuyên Toán, tỉnh Kiên Giang)*

**Phân tích.** Đây là bài toán bất đẳng thức có điều kiện ràng buộc là tích ba hiệu của ba biến thực phân biệt (nếu không trùng thì chắc chắn có giá trị âm hoặc dương). Do tính đối xứng vòng quanh của các biểu thức nằm ở vế trái của các bất đẳng thức đã nêu ở đề bài, đối với $$x, y, z$$, ta có thể giả sử rằng $$x = \max\{x, y, z\}$$ thì $$x > y$$ hay $$x - y > 0$$.

Có thể dự đoán điểm rơi trong trường hợp này là bộ số $$(x, y, z) = (1, -1, 0)$$.

**Lời giải.** Với $$x - y > 0$$, sử dụng bất đẳng thức $$ab \le \left(\dfrac{a + b}{2}\right)^2$$ với mọi số thực $$a, b$$ ta có

$$
2 \le (x - y)(y - z)(z - x) \le \frac{(x - y)\left[(y - z) + (z - x)\right]^2}{4} = \frac{(x - y)^3}{4},
$$

suy ra $$x - y \ge 2$$.

Do đó

$$
x^2 + y^2 + z^2 \ge x^2 + y^2 = x^2 + (-y)^2 \ge \frac{(x - y)^2}{2} \ge 2.
$$

Đẳng thức xảy ra khi chẳng hạn $$x = 1, y = -1, z = 0$$.

**Nhận xét.** Lời giải bài toán trên rất gọn và đẹp. Có lẽ đây là một trong những bài toán bất đẳng thức đẹp và tinh tế nhất của kì thi tuyển sinh vào lớp 10 THPT chuyên năm 2025.

**Bài tập tương tự**

**Bài toán 6.1.** Cho $$a, b, c$$ là các số thực không âm và thỏa $$a + b + c = 1$$. Chứng minh rằng $$(a - b)(b - c)(c - a) \le \dfrac{\sqrt{3}}{18}$$.

**Bài toán 6.2.** Cho các số thực $$a, b, c$$ thỏa mãn $$a \ge b \ge c$$ và $$a^2 + b^2 + c^2 = 5$$. Chứng minh rằng $$(a - b)(b - c)(c - a)(ab + bc + ca) \ge -4$$.

### Bài toán 7

Xét $$a, b, c$$ là các số thực dương thỏa mãn $$abc(a + b + c) = 1$$, tìm giá trị nhỏ nhất của biểu thức

$$
S = \frac{a^6}{a^4 + 3b^4} + \frac{b^6}{b^4 + 3c^4} + \frac{c^6}{c^4 + 3a^4}.
$$

*(Thi vào lớp 10 chuyên Toán tỉnh Bạc Liêu)*

**Lời giải.** Ta có

$$
\begin{aligned}
\frac{a^6}{a^4 + 3b^4} &= \frac{a^2(a^4 + 3b^4) - 3a^2b^4}{a^4 + 3b^4} \\
&= a^2 - \frac{3a^2b^4}{a^4 + 3b^4} \ge a^2 - \frac{3a^2b^4}{4\sqrt[4]{a^4 \cdot b^4 \cdot b^4 \cdot b^4}} \\
&= a^2 - \frac{3a^2b^4}{4ab^3} = a^2 - \frac{3}{4}ab.
\end{aligned}
$$

Chứng minh tương tự, ta cũng có

$$
\frac{b^6}{b^4 + 3c^4} \ge b^2 - \frac{3}{4}bc, \qquad \frac{c^6}{c^4 + 3a^4} \ge c^2 - \frac{3}{4}ca.
$$

Cộng các bất đẳng thức trên ta thu được

$$
S \ge a^2 + b^2 + c^2 - \frac{3}{4}(ab + bc + ca) \ge ab + bc + ca - \frac{3}{4}(ab + bc + ca) = \frac{ab + bc + ca}{4}.
$$

Lại có $$(ab + bc + ca)^2 \ge 3(ab^2c + bc^2a + a^2bc) = 3abc(a + b + c) = 3$$.

Do đó $$S \ge \dfrac{\sqrt{3}}{4}$$.

Đẳng thức xảy ra khi $$a = b = c = \dfrac{1}{\sqrt[4]{3}}$$.

### Bài toán 8

Với $$a, b, c$$ là các số thực dương thỏa mãn $$abc \ge 1$$, tìm giá trị lớn nhất của biểu thức

$$
P = \frac{1}{a^2 + 1 + bc} + \frac{1}{b^2 + 1 + ac} + \frac{1}{ab(c^3 + 1) + 1}.
$$

*(Thi vào lớp 10 chuyên Toán tỉnh Hà Giang)*

**Lời giải.** Vì $$abc \ge 1$$ nên

$$
P = \frac{a}{a^3 + a + abc} + \frac{b}{b^3 + b + abc} + \frac{c}{abc(c^3 + 1) + c} \le \frac{a}{a^3 + a + 1} + \frac{b}{b^3 + b + 1} + \frac{c}{c^3 + c + 1}.
$$

Mặt khác ta có $$(a - 1)^2(a + 1) \ge 0$$ hay $$a^3 - a^2 - a + 1 \ge 0$$ hay $$a^3 + a + 1 \ge a^2 + 2a$$, suy ra

$$
\frac{a}{a^3 + a + 1} \le \frac{1}{a + 2}.
$$

Từ các bất đẳng thức tương tự ta thu được

$$
P \le \frac{1}{a + 2} + \frac{1}{b + 2} + \frac{1}{c + 2}.
$$

Ta sẽ chứng minh $$\dfrac{1}{a + 2} + \dfrac{1}{b + 2} + \dfrac{1}{c + 2} \le 1$$.

Thật vậy, bất đẳng thức này tương đương với

$$
(a + 2)(b + 2) + (b + 2)(c + 2) + (a + 2)(c + 2) \le (a + 2)(b + 2)(c + 2)
$$

hay $$ab + bc + ca + abc \ge 4$$.

Bất đẳng thức cuối luôn đúng vì với $$abc \ge 1$$ thì $$ab + bc + ca + abc \ge 3\sqrt[3]{ab \cdot bc \cdot ca} + 1 \ge 4$$.

Đẳng thức xảy ra khi và chỉ khi $$a = b = c = 1$$.

Vậy giá trị lớn nhất của $$P$$ là $$1$$, đạt được khi $$a = b = c = 1$$.

### Bài toán 9

Cho $$a, b, c$$ là các số thực dương không nhỏ hơn $$1$$. Chứng minh rằng

$$
\frac{\sqrt{ab - 1}}{b + c} + \frac{\sqrt{bc - 1}}{c + a} + \frac{\sqrt{ca - 1}}{a + b} \le \frac{a + b + c}{4}.
$$

*(Thi vào lớp 10 chuyên Toán TP. Cần Thơ)*

**Lời giải.** Sử dụng bất đẳng thức AM–GM, ta có

$$
\frac{\sqrt{ab - 1}}{b + c} \le \frac{1}{2}\sqrt{\frac{ab - 1}{bc}} = \frac{1}{2}\sqrt{\left(a - \frac{1}{b}\right)\frac{1}{c}} \le \frac{1}{4}\left(a - \frac{1}{b} + \frac{1}{c}\right).
$$

Tương tự, ta cũng có

$$
\frac{\sqrt{bc - 1}}{c + a} \le \frac{1}{4}\left(b - \frac{1}{c} + \frac{1}{a}\right), \qquad \frac{\sqrt{ca - 1}}{a + b} \le \frac{1}{4}\left(c - \frac{1}{a} + \frac{1}{b}\right).
$$

Cộng theo vế các bất đẳng thức trên, ta được

$$
\frac{\sqrt{ab - 1}}{b + c} + \frac{\sqrt{bc - 1}}{c + a} + \frac{\sqrt{ca - 1}}{a + b} \le \frac{a + b + c}{4}.
$$

Đẳng thức xảy ra khi và chỉ khi $$a = b = c = \sqrt{2}$$.

### Bài toán 10

Với $$a_1, a_2, a_3, a_4, a_5$$ là các số thực dương thỏa mãn điều kiện $$a_1 + a_2 + a_3 + a_4 + a_5 = 2024$$, tìm giá trị nhỏ nhất của biểu thức

$$
P = \frac{(a_1 + a_2 + a_3 + a_4)(a_1 + a_2 + a_3)(a_1 + a_2)}{a_1a_2a_3a_4a_5}.
$$

*(Thi vào lớp 10 chuyên Toán, tỉnh Bình Định)*

**Lời giải.** Sử dụng bất đẳng thức $$xy \le \dfrac{(x + y)^2}{4}$$ với $$x, y$$ là các số thực dương, ta có

$$
\begin{aligned}
a_1a_2a_3a_4a_5 &\le \frac{(a_1 + a_2)^2}{4}a_3a_4a_5 \\
&= \frac{a_1 + a_2}{4}(a_1 + a_2)a_3a_4a_5 \\
&\le \frac{a_1 + a_2}{4} \cdot \frac{(a_1 + a_2 + a_3)^2}{4}a_4a_5 \\
&= \frac{(a_1 + a_2)(a_1 + a_2 + a_3)}{16}(a_1 + a_2 + a_3)a_4a_5 \\
&\le \frac{(a_1 + a_2)(a_1 + a_2 + a_3)}{16} \cdot \frac{(a_1 + a_2 + a_3 + a_4)^2}{4}a_5 \\
&\le \frac{(a_1 + a_2)(a_1 + a_2 + a_3)(a_1 + a_2 + a_3 + a_4) \cdot 2024^2}{256}.
\end{aligned}
$$

Do đó $$P \ge \dfrac{256}{2024^2} = \dfrac{4}{64009}$$.

Đẳng thức xảy ra khi và chỉ khi

$$
\begin{cases}
a_1 + a_2 + a_3 + a_4 + a_5 = 2024 \\
a_1 = a_2 \\
a_1 + a_2 = a_3 \\
a_1 + a_2 + a_3 = a_4 \\
a_1 + a_2 + a_3 + a_4 = a_5
\end{cases}
\Leftrightarrow
\begin{cases}
a_1 = a_2 = \dfrac{253}{2} \\
a_3 = 253 \\
a_4 = 506 \\
a_5 = 1012.
\end{cases}
$$

Vậy giá trị nhỏ nhất của $$P$$ là $$\dfrac{4}{64009}$$.

---

Qua các bài toán trên, các em học sinh không chỉ nâng cao được kĩ năng vận dụng bất đẳng thức mà còn học được cách linh hoạt lựa chọn chiến lược giải quyết vấn đề. Đây là các bài toán giúp chúng ta đánh giá được năng lực vận dụng bất đẳng thức tổng hợp, không quá phức tạp về tính toán nhưng rất giàu giá trị tư duy. Các bài toán dạng này nên được đưa vào đề để giúp học sinh làm quen với các dạng đánh giá năng lực tư duy toán học hiện đại. Việc luyện tập các bài toán tương tự sẽ giúp các em tự tin hơn khi bước vào kì thi tuyển sinh lớp 10.
