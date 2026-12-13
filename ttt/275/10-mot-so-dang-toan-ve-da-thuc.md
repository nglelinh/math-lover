---
layout: ttt_article
title: "Một số dạng toán về đa thức"
issue: "275"
order: 100
pages: "10–13"
section: "Dạy - Học"
author: "Phạm Văn Chiến (Trường THCS Xuân Giang, Ninh Bình)"
permalink: /ttt/275/10-mot-so-dang-toan-ve-da-thuc/
---

*Chương trình giáo dục phổ thông mới - Chương trình 2018*

## 1. Định lí Bezout

Phần dư của phép chia đa thức $$f(x)$$ cho nhị thức bậc nhất $$x - a$$ bằng giá trị của đa thức tại $$x = a$$ tức là $$f(x) = (x - a)q(x) + f(a)$$.

**Chứng minh.** Gọi phần dư của phép chia đa thức $$f(x)$$ cho nhị thức bậc nhất $$x - a$$ là $$r(x)$$. Do bậc của đa thức dư nhỏ hơn bậc của đa thức chia nên $$r(x)$$ là một hằng số $$r$$ và ta có $$f(x) = (x - a)q(x) + r$$.

Thay $$x = a$$ ta được $$f(a) = (a - a)q(a) + r$$, suy ra $$r = f(a)$$.

**Hệ quả:** Nếu $$a$$ là nghiệm của $$f(x)$$ thì $$f(x) \;\vdots\; (x - a)$$.

**Bài toán 1.** Tìm các hệ số $$a, b$$ để đa thức $$2x^3 + ax + b$$ chia cho $$x + 1$$ dư $$-6$$ và chia cho $$x - 2$$ dư $$21$$.

**Lời giải.** Đặt $$f(x) = 2x^3 + ax + b$$.

Do $$f(x)$$ chia cho $$x + 1$$ dư $$-6$$ nên theo định lí Bezout ta có $$f(-1) = -6$$ hay $$-a + b = -4$$. (1)

Tương tự, $$f(x)$$ chia cho $$x - 2$$ dư $$21$$ nên $$2a + b = 5$$. (2)

Từ (1) và (2) ta tìm được $$a = 3$$, $$b = -1$$.

**Bài toán 2.** Đa thức $$f(x)$$ khi chia cho $$x + 1$$ dư $$4$$, khi chia cho $$x^2 + 1$$ dư $$2x + 3$$. Tìm đa thức dư khi chia $$f(x)$$ cho $$(x + 1)(x^2 + 1)$$.

**Lời giải.** Do bậc của đa thức chia là $$3$$ nên bậc của đa thức dư là bậc không lớn hơn $$2$$. Vì thế, đa thức dư có dạng $$ax^2 + bx + c$$. Do đó ta có

$$f(x) = (x + 1)(x^2 + 1)q(x) + ax^2 + bx + c$$

$$= (x + 1)(x^2 + 1)q(x) + a(x^2 + 1) - a + bx + c$$

$$= \left[(x + 1)q(x) + a\right](x^2 + 1) + bx + c - a.$$

Do $$f(x)$$ chia cho $$x + 1$$ dư $$4$$ nên theo định lí Bezout ta có $$f(-1) = 4$$, suy ra $$a - b + c = 4$$. (1)

Mà $$f(x)$$ chia cho $$x^2 + 1$$ dư $$2x + 3$$ nên ta phải có $$b = 2$$, $$c - a = 3$$. (2)

Từ (1) và (2) ta tìm được $$a = \frac{3}{2}$$, $$b = 2$$, $$c = \frac{9}{2}$$.

Vậy đa thức dư cần tìm là: $$\frac{3}{2}x^2 + 2x + \frac{9}{2}$$.

**Bài toán 3.** Hãy xác định hệ số $$a, b$$ của đa thức $$A = x^4 + ax^2 + b$$ biết đa thức $$A$$ chia hết cho đa thức $$B = x^2 - 3x + 2$$.

**Lời giải.** Theo định lí Bezout, đa thức $$A$$ chia hết cho đa thức $$B = (x - 1)(x - 2)$$ khi

$$\begin{cases} A(1) = 0 \\ A(2) = 0 \end{cases} \text{ hay } \begin{cases} a + b = -1 \\ 4a + b = -16. \end{cases}$$

Từ đây ta tìm được $$a = -5$$, $$b = 4$$.

## 2. Phương pháp hệ số bất định

Theo định nghĩa hai đa thức $$f(x)$$ và $$g(x)$$ bằng nhau nếu chúng nhận giá trị bằng nhau tại mọi giá trị của biến $$x$$. Rõ ràng nếu $$f(x)$$ và $$g(x)$$ có cùng bậc và với mỗi $$i$$ các hệ số của $$x^i$$ tương ứng bằng nhau thì $$f(x) = g(x)$$. Người ta đã chứng minh điều ngược lại cũng đúng. Cụ thể:

$$f(x) = a_n x^n + a_{n-1} x^{n-1} + \ldots + a_1 x + a_0,$$

$$g(x) = b_n x^n + b_{n-1} x^{n-1} + \ldots + b_1 x + b_0.$$

$$f(x) = g(x) \Leftrightarrow a_i = b_i \text{ với } i = 0, 1, 2, \ldots$$

Sau đây là một số bài toán xác định một đa thức có sử dụng định nghĩa hai đa thức bằng nhau còn được gọi là phương pháp hệ số bất định.

**Bài toán 4.** Xác định $$a, b$$ để đa thức $$ax^3 + 12x^2 + bx + 1$$ là luỹ thừa bậc ba của một đa thức khác.

**Lời giải.** Vì đa thức $$ax^3 + 12x^2 + bx + 1$$ là luỹ thừa bậc ba của một đa thức khác, nên đa thức cần tìm là đa thức bậc nhất có dạng $$mx + n$$.

Ta có

$$ax^3 + 12x^2 + bx + 1 = (mx + n)^3 = m^3 x^3 + 3m^2 x^2 n + 3mx n^2 + n^3.$$

Theo phương pháp hệ số bất định ta phải có $$a = m^3$$, $$3m^2 n = 12$$, $$3m n^2 = b$$, $$n^3 = 1$$.

Từ đây ta tìm được $$a = 8$$, $$b = 6$$ hoặc $$a = -8$$, $$b = -6$$.

Vậy có hai đa thức thoả mãn bài toán là $$8x^3 + 12x^2 + 6x + 1 = (2x + 1)^3$$ hoặc $$-8x^3 + 12x^2 - 6x + 1 = (-2x + 1)^3$$.

**Bài toán 5.** Tìm các số $$a, b, c$$ để $$x^3 - ax^2 + bx - c = (x - a)(x - b)(x - c)$$.

**Lời giải.** Ta có

$$x^3 - ax^2 + bx - c = (x - a)(x - b)(x - c) = x^3 - (a + b + c)x^2 + (ab + bc + ca)x - abc.$$

Theo phương pháp hệ số bất định ta phải có

$$\begin{cases} a = a + b + c \\ b = ab + bc + ca \\ c = abc \end{cases} \Leftrightarrow \begin{cases} b + c = 0 \\ b = bc \\ c = abc. \end{cases}$$

Từ đây ta tìm được $$b = c = 0$$, $$a$$ tuỳ ý hoặc $$a = b = -1$$, $$c = 1$$.

**Bài toán 6.** Cho đa thức $$A = ax^3 + 6x^2 + bx - 10$$. Hãy xác định hệ số $$a, b$$ của đa thức $$A$$ biết đa thức $$A$$ chia hết cho đa thức $$B = x^2 - 3x + 2$$. Tìm thương trong phép chia trên.

**Lời giải.** Do bậc của đa thức $$A$$ là $$3$$ và bậc của đa thức $$B$$ là $$2$$ nên đa thức thương có bậc $$1$$ và có dạng $$mx + n$$. Ta có

$$ax^3 + 6x^2 + bx - 10 = (x^2 - 3x + 2)(mx + n) = mx^3 + (n - 3m)x^2 + (2m - 3n)x + 2n.$$

Theo phương pháp hệ số bất định ta phải có $$m = a$$, $$n - 3m = 6$$, $$2m - 3n = b$$, $$2n = -10$$.

Ta tìm được $$n = -5$$, $$m = a = -\frac{11}{3}$$, $$b = \frac{23}{3}$$.

Đa thức thương trong phép chia $$A$$ cho $$B$$ là $$-\frac{11}{3}x - 5$$.

## 3. Phương pháp hệ số nội suy Newton

Để tìm đa thức $$P(x)$$ bậc không quá $$n$$ khi biết giá trị của đa thức tại $$n + 1$$ điểm $$C_1, C_2, \ldots, C_{n+1}$$ ta có thể biểu diễn $$P(x)$$ dưới dạng

$$P(x) = b_0 + b_1(x - C_1) + b_2(x - C_1)(x - C_2) + \ldots + b_n(x - C_1)(x - C_2)\cdots(x - C_n).$$

Bằng cách thay các giá trị của $$x$$ lần lượt là $$C_1, C_2, \ldots, C_{n+1}$$ vào biểu thức $$P(x)$$ ta tính được các hệ số $$b_0, b_1, b_2, \ldots, b_n$$.

**Bài toán 7.** Tìm đa thức bậc hai $$P(x)$$ biết $$P(0) = 25$$, $$P(1) = 7$$, $$P(2) = -9$$.

**Lời giải.** Đặt $$P(x) = b_0 + b_1 x + b_2 x(x - 1)$$.

Lần lượt thay $$x$$ bằng $$0, 1, 2$$ vào đẳng thức trên ta được $$b_0 = 25$$, $$7 = 25 + b_1 \Rightarrow b_1 = -18$$, $$-9 = 25 - 18 \cdot 2 + b_2 \cdot 2 \cdot 1 \Rightarrow b_2 = 1$$.

Vậy đa thức cần tìm là

$$P(x) = 25 - 18x + x(x - 1) = x^2 - 19x + 25.$$

**Bài toán 8.** Tìm đa thức bậc ba $$P(x)$$ biết $$P(0) = 10$$, $$P(1) = 12$$, $$P(2) = 4$$, $$P(3) = 1$$.

**Lời giải.** Đặt $$P(x) = d + cx + bx(x - 1) + ax(x - 1)(x - 2)$$.

Từ $$P(0) = 10$$ ta được $$d = 10$$.

Từ $$P(1) = 12$$ ta được $$10 + c = 12$$, suy ra $$c = 2$$.

Từ $$P(2) = 4$$ ta được $$10 + 4 + 2b = 4$$, suy ra $$b = -5$$.

Từ $$P(3) = 1$$ ta được $$10 + 6 - 30 + 6a = 1$$, suy ra $$a = \frac{5}{2}$$.

Do đó

$$P(x) = 10 + 2x - 5x(x - 1) + \frac{5}{2}x(x - 1)(x - 2).$$

Rút gọn ta được đa thức cần tìm là

$$P(x) = \frac{5}{2}x^3 - \frac{25}{2}x^2 + 12x + 10.$$

**Bài toán 9.** Cho đa thức bậc bốn $$P(x)$$ có $$P(-1) = 0$$, $$P(x) - P(x - 1) = x(x + 1)(x + 2)$$.

a) Xác định đa thức $$P(x)$$.

b) Tính giá trị của tổng sau $$S = 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 4 + \ldots + n(n + 1)(n + 2)$$ với $$n$$ là số nguyên dương.

**Lời giải.**

a) Cho $$x = -1$$ ta được $$P(-1) - P(-2) = 0$$. Mà $$P(-1) = 0$$ nên $$P(-2) = 0$$.

Cho $$x = 0$$ ta được $$P(0) - P(-1) = 0$$. Mà $$P(-1) = 0$$ nên $$P(0) = 0$$.

Cho $$x = 1$$ ta được $$P(1) - P(0) = 6$$. Mà $$P(0) = 0$$ nên $$P(1) = 6$$.

Cho $$x = 2$$ ta được $$P(2) - P(1) = 24$$. Mà $$P(1) = 6$$ nên $$P(2) = 30$$.

Đặt

$$P(x) = e + d(x + 2) + c(x + 2)(x + 1) + b(x + 2)(x + 1)x + a(x + 2)(x + 1)x(x - 1).$$

Do $$P(-2) = 0$$ nên $$e = 0$$.

Do $$P(-1) = 0$$ nên $$d = 0$$.

Do $$P(0) = 0$$ nên $$2c = 0$$, suy ra $$c = 0$$.

Khi đó $$P(x) = b(x + 2)(x + 1)x + a(x + 2)(x + 1)x(x - 1)$$.

Do $$P(1) = 6$$ nên $$6b = 6$$, suy ra $$b = 1$$.

Do $$P(2) = 30$$ nên $$24 + 24a = 30$$, suy ra $$a = \frac{1}{4}$$.

Đa thức cần tìm là

$$P(x) = \frac{1}{4}x(x + 1)(x + 2)(x + 3).$$

b) Thay $$x$$ lần lượt bởi các giá trị $$1, 2, \ldots, n$$ vào đẳng thức $$P(x) - P(x - 1) = x(x + 1)(x + 2)$$ ta thu được

$$P(1) - P(0) = 1 \cdot 2 \cdot 3,$$

$$P(2) - P(1) = 2 \cdot 3 \cdot 4, \ldots,$$

$$P(n) - P(n - 1) = n(n + 1)(n + 2).$$

Cộng theo vế ta được $$P(n) - P(0) = 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 4 + \ldots + n(n + 1)(n + 2)$$.

Do đó $$S = P(n) = \frac{1}{4}n(n + 1)(n + 2)(n + 3)$$.

**Bài toán 10.** Xác định đa thức bậc ba $$f(x)$$ thỏa mãn $$f(x) - f(x - 1) = x^2$$ từ đó suy ra công thức tính tổng $$S = 1^2 + 2^2 + \ldots + n^2$$.

**Lời giải.** Đặt $$f(x) = d + cx + bx(x - 1) + ax(x - 1)(x - 2)$$.

Ta có $$f(0) = d$$, $$f(1) = d + c$$.

Vì $$f(1) - f(0) = 1$$ nên $$c = 1$$.

Khi đó $$f(x) = d + x + bx(x - 1) + ax(x - 1)(x - 2)$$.

Lại có $$f(2) = d + 2 + 2b$$ mà $$f(2) - f(1) = 4$$ nên $$(d + 2 + 2b) - (d + 1) = 4$$, suy ra $$b = \frac{3}{2}$$.

Khi đó $$f(x) = d + x + \frac{3}{2}x(x - 1) + ax(x - 1)(x - 2)$$.

Lại có $$f(3) = d + 12 + 6a$$ mà $$f(3) - f(2) = 9$$ nên $$(d + 12 + 6a) - (d + 5) = 9$$, suy ra $$a = \frac{1}{3}$$.

Khi đó

$$f(x) = d + x + \frac{3}{2}x(x - 1) + \frac{1}{3}x(x - 1)(x - 2) = \frac{1}{3}x^3 + \frac{1}{2}x^2 + \frac{1}{6}x + d \quad (d \in \mathbb{R}).$$

Từ $$f(x) - f(x - 1) = x^2$$ cho $$x$$ lần lượt bởi các giá trị $$1, 2, \ldots, n$$ ta được $$f(1) - f(0) = 1^2$$, $$f(2) - f(1) = 2^2$$, $$\ldots$$, $$f(n) - f(n - 1) = n^2$$.

Cộng theo vế ta được $$f(n) - f(0) = 1^2 + 2^2 + \ldots + n^2$$, suy ra

$$S = \left(\frac{1}{3}n^3 + \frac{1}{2}n^2 + \frac{1}{6}n + d\right) - d = \frac{2n^3 + 3n^2 + n}{6} = \frac{n(n + 1)(2n + 1)}{6}.$$
