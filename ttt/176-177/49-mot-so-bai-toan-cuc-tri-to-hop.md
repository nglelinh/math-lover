---
layout: ttt_article
title: "Một số bài toán cực trị tổ hợp"
issue: "176-177"
section: "Dành cho các nhà toán học nhỏ"
author: "Cao Minh Quang (GV. THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
pages: "49–50"
order: 49
---

*Các bài toán cực trị tổ hợp của các số tự nhiên thường xuyên gặp trong đề thi các nước. Trong bài viết này chúng tôi xin trình bày một số bài toán cực trị tổ hợp trên tập hợp số tự nhiên.*

**Bài toán 1.** Phân tích số 2017 thành tổng của hai số nguyên dương $$a, b$$. Tìm giá trị nhỏ nhất và giá trị lớn nhất của $$P = ab$$.

**Lời giải.**

**Cách 1.** Trước hết, ta hãy thử giải bài toán này cho trường hợp số khá nhỏ, ví dụ ta phân tích

$$11 = 10 + 1 = 9 + 2 = 8 + 3 = 7 + 4 = 6 + 5.$$

Ta nhận thấy rằng $$10 \cdot 1 < 9 \cdot 2 < 8 \cdot 3 < 7 \cdot 4 < 6 \cdot 5$$. Điều này gợi ý cho ta bổ đề sau:

- **Bổ đề.** Nếu $$a$$ và $$b$$ là hai số tự nhiên thỏa mãn $$a \ge b \ge 1$$ thì $$ab > (a + 1)(b - 1)$$.

*Chứng minh.* Ta có $$ab - (a + 1)(b - 1) = a - b + 1 > 0$$.

Nếu $$a$$ và $$b$$ là hai số tự nhiên thỏa mãn $$a > b \ge 1, \ a + b = 2017$$.

Ta có $$2017 = a + b = (a + 1) + (b - 1)$$.

Sử dụng bổ đề, ta suy ra

$$1009 \cdot 1008 > 1010 \cdot 1007 > 1011 \cdot 1006 > \cdots > 2014 \cdot 3 > 2015 \cdot 2 > 2016 \cdot 1.$$

Vậy phân tích 2017 để tích số có giá trị nhỏ nhất là $$2017 = 1 + 2016$$, lớn nhất là $$2017 = 1009 + 1008$$, hay giá trị nhỏ nhất của $$P$$ là $$2016 \cdot 1$$ và giá trị lớn nhất của $$P$$ là $$1009 \cdot 1008$$.

**Cách 2.** Vì 2017 là số lẻ nên ta có thể giả sử rằng $$a > b \ge 1, \ a + b = 2017$$.

Ta có $$2017 = a + b \le a + a - 1 = 2a - 1$$ hay $$a \ge 1009$$. Suy ra $$b \le 1008$$.

Theo bất đẳng thức AM–GM, ta có

$$\begin{aligned}
1009 \cdot 1008P &= (1008a) \cdot (1009b) \\
&\le \frac{1}{4}(1008a + 1009b)^2 = \frac{1}{4}[1008(a + b) + b]^2 \\
&\le \frac{1}{4}[1008 \cdot 2017 + 1008]^2 = (1009 \cdot 1008)^2.
\end{aligned}$$

Suy ra $$P \le 1009 \cdot 1008$$.

Đẳng thức xảy ra khi đồng thời $$a + b = 2017$$ và $$1008a = 1009b, \ b = 1008$$ hay $$a = 1009, \ b = 1008$$.

Vậy giá trị lớn nhất của $$P$$ là $$1009 \cdot 1008$$.

**Bài toán 2.** Phân tích số 2017 thành tổng của hai số nguyên dương $$a, b$$. Tìm giá trị nhỏ nhất và giá trị lớn nhất của $$P = a! \cdot b!$$.

**Lời giải.** Thực hiện phép thử cho trường hợp số khá nhỏ, từ đó ta có bổ đề sau:

- **Bổ đề.** Nếu $$a$$ và $$b$$ là hai số tự nhiên thỏa mãn $$a \ge b \ge 1$$ thì $$a! \cdot b! < (a + 1)!(b - 1)!$$.

Thật vậy, ta có $$(a + 1)!(b - 1)! = \frac{a + 1}{b} \cdot a! \cdot b! > a! \cdot b!$$.

Suy ra

$$1008! \cdot 1007! < 1009! \cdot 1006! < \cdots < 2015! \cdot 2! < 2016! \cdot 1!.$$

Từ đó suy ra giá trị nhỏ nhất của $$P$$ là $$1008! \cdot 1007!$$ *(bản in gốc ghi nhầm 1008! · 1007!, đúng là 1009! · 1008!)* và giá trị lớn nhất của $$P$$ là $$2016! \cdot 1!$$.

**Bài toán 3.** Phân tích số 2017 thành tổng của hai số nguyên dương $$a, b$$. Tìm giá trị nhỏ nhất và giá trị lớn nhất của $$P = a! + b!$$.

**Lời giải.**

- **Bổ đề.** Nếu $$a$$ và $$b$$ là hai số tự nhiên thỏa mãn $$a \ge b \ge 1$$ thì $$a! + b! < (a + 1)! + (b - 1)!$$.

Thật vậy, ta có

$$(a + 1)! + (b - 1)! = a!(a + 1) + \frac{b!}{b} = (a! + b!) + (a \cdot a! - b!) + \frac{b!}{b} > a! + b!.$$

Từ đó suy ra

$$1009! + 1008! < 1010! + 1007! < \cdots < 2016! + 1!.$$

Vậy giá trị nhỏ nhất của $$P$$ là $$1008! + 1007!$$ *(bản in gốc ghi nhầm 1008! + 1007!, đúng là 1009! + 1008!)*, giá trị lớn nhất của $$P$$ là $$2016! + 1!$$.

**Bài toán 4.** Phân tích số 2017 thành tổng của ba số tự nhiên $$x, y, z$$. Tìm giá trị lớn nhất của $$P = xyz$$.

**Phân tích.** Giả sử $$x \le y \le z$$.

Khi đó $$3x \le x + y + z = 2017$$, suy ra $$x \le 672$$.

Tương tự ta cũng đánh giá được $$z \ge 673$$.

Dự đoán $$P$$ đạt giá trị lớn nhất khi $$x = y = 672, \ z = 673$$, suy ra $$673x = 673y = 672z = 672 \cdot 673$$.

**Lời giải.** Theo bất đẳng thức AM–GM, ta có

$$\begin{aligned}
xyz &= \frac{1}{673^2 \cdot 672} \cdot 673x \cdot 673y \cdot 672z \\
&\le \frac{1}{3^3} \cdot \frac{1}{673^2 \cdot 672}(673x + 673y + 672z)^3 \\
&= \frac{1}{3^3 \cdot 673^2 \cdot 672} \cdot (673(x + y + z) - z)^3 \\
&\le \frac{1}{3^3 \cdot 673^2 \cdot 672} \cdot (673 \cdot 2017 - 673)^3 = 672^2 \cdot 673.
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases}
673x = 673y = 672z \\
x + y + z = 2017
\end{cases}
\Leftrightarrow
\begin{cases}
x = y = 672 \\
z = 673.
\end{cases}$$

Do đó giá trị lớn nhất của $$P$$ là $$672^2 \cdot 673$$.

**Bài toán 5.** Phân tích số 2017 thành tổng của ba số tự nhiên phân biệt $$x, y, z$$. Tìm giá trị lớn nhất của $$P = xyz$$.

**Phân tích.** Về mặt hình thức, bài toán có phát biểu gần giống bài toán 4 nhưng điều kiện các biến là các số tự nhiên phân biệt nên sẽ có sự khác biệt nhỏ trong bước đánh giá điều kiện ràng buộc của các biến. Giả sử $$x < y < z$$.

Khi đó $$y \ge x + 1$$ và $$z \ge y + 1$$.

Ta có

$$2017 = x + y + z \le z - 2 + z - 1 + z = 3z - 3 \Rightarrow z \ge \frac{2020}{3} \Rightarrow z \ge 674.$$

$$2017 = x + y + z \ge x + x + 1 + x + 2 = 3x + 3 \Rightarrow x \le \frac{2014}{3} \Rightarrow x \le 671.$$

Dự đoán $$P$$ đạt giá trị lớn nhất khi $$x = 671, y = 672, z = 674$$.

Khi đó $$672 \cdot 674x = 671 \cdot 674y = 671 \cdot 672z$$.

**Lời giải.** Áp dụng bất đẳng thức AM–GM ta có

$$\begin{aligned}
xyz &= \frac{1}{671^2 \cdot 672^2 \cdot 674^2}(672 \cdot 674x) \cdot (671 \cdot 674y) \cdot (671 \cdot 672z) \\
&\le \frac{1}{3^3 \cdot 671^2 \cdot 672^2 \cdot 674^2} \cdot (671 \cdot 674(x + y + z) + 674x - 2 \cdot 671z)^3 \\
&\le \frac{1}{3^3 \cdot 671^2 \cdot 672^2 \cdot 674^2} \cdot (671 \cdot 674 \cdot 2017 + 674 \cdot 671 - 2 \cdot 671 \cdot 674)^3 \\
&= 671 \cdot 672 \cdot 674.
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases}
672 \cdot 674x = 671 \cdot 674y = 671 \cdot 672z \\
x + y + z = 2017
\end{cases}
\Leftrightarrow x = 671, y = 672, z = 674.$$

Vậy giá trị lớn nhất của $$P$$ là $$671 \cdot 672 \cdot 674$$.

**Bài toán 6.** Phân tích số 2017 thành tổng của 12 số nguyên dương. Tìm giá trị lớn nhất và giá trị nhỏ nhất của tích các số này.

**Lời giải.** Giả sử $$2017 = x_1 + x_2 + \cdots + x_{12}$$, trong đó $$x_1, x_2, \ldots, x_{12}$$ là các số nguyên dương và $$P = x_1x_2 \cdots x_{12}$$.

Giả sử $$2 \le x_1 \le x_2 \le \cdots \le x_{12}$$.

Khi đó $$(x_1 - 1)x_2 \cdots (x_{12} + 1) < x_1x_2 \cdots x_{12}$$ (vì $$(x_1 - 1)(x_{12} + 1) < x_1x_{12}$$).

Do đó $$P = x_1x_2 \cdots x_{12}$$ chưa thể đạt giá trị nhỏ nhất và giá trị này sẽ giảm đến khi $$x_1 = 1$$.

Chứng minh tương tự suy ra $$P$$ đạt giá trị nhỏ nhất khi trong 12 số đó có 11 số bằng 1 và 1 số bằng 2006.

Giả sử $$2 \le x_1 \le x_2 \le \cdots \le x_{12}$$ và $$x_{12} - x_1 > 1$$.

Khi đó $$x_1x_2 \cdots x_{12} < (x_1 + 1)x_2 \cdots (x_{12} - 1)$$ (vì $$x_{12} - x_1 > 1$$).

Do đó $$P = x_1x_2 \cdots x_{12}$$ chưa thể đạt giá trị lớn nhất và giá trị này tăng cho đến khi xảy ra điều kiện $$x_{12} - x_1 \le 1$$ hay $$x_{12} - x_1 = 0$$ hoặc $$x_{12} - x_1 = 1$$.

Do đó muốn $$P$$ đạt giá trị lớn nhất thì trong 12 số $$x_1, x_2, \ldots, x_{12}$$ phải có $$k$$ số bằng $$x_0$$ và $$12 - k$$ số bằng $$x_0 + 1$$. Khi đó

$$kx_0 + (12 - k)(x_0 + 1) = 2017 \Leftrightarrow 12x_0 - k = 2005.$$

Chú ý rằng $$1 \le k \le 12$$ nên phương trình có nghiệm nguyên là $$k = 11$$ và $$x_0 = 168$$.

Vậy giá trị nhỏ nhất của $$P$$ là $$1 \cdot 1 \cdots 1 \cdot 2006 = 2006$$ và giá trị lớn nhất của $$P$$ là $$168^{11} \cdot 169$$.

## Bài tập

**Bài 1.** Phân tích số 2017 thành tổng của bốn số nguyên dương $$a, b, c, d$$. Tìm giá trị lớn nhất của biểu thức $$P = abcd$$.

**Bài 2.** Phân tích số 2017 thành tổng của năm số nguyên dương phân biệt $$a, b, c, d, e$$. Tìm giá trị lớn nhất của biểu thức $$P = abcde$$.
