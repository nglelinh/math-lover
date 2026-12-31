---
layout: ttt_article
title: "Phương pháp tính tổng dựa vào độ lệch so với các tổng quen thuộc"
issue: "157"
order: 20
pages: "2, 6"
section: "Dành cho học sinh lớp 6 & 7"
author: "ThS. Lê Thị Ngọc Thúy (GV. Cao đẳng Sư phạm Nghệ An)"
---

Có nhiều phương pháp tính nhanh các tổng dạng đặc biệt. Ví dụ điển hình nhất là nhà toán học thiên tài người Đức là F. Gaoxơ khi mới bảy tuổi đã biết tính tổng $$S = 1 + 2 + 3 + \dots + 99 + 100$$ bằng cách viết lại $$S = 100 + 99 + \dots + 3 + 2 + 1$$. Từ đó $$2S = 101 + 101 + 101 + \dots + 101$$ (có 100 số hạng bằng 101). Suy ra $$S = 101 \cdot 100 : 2 = 5050$$. Sau đây chúng tôi sẽ trình bày một phương pháp tìm công thức tính giá trị biểu thức dạng tổng hoặc hiệu các số.

**Bài toán 1.** Tìm công thức tính $$S_n = 1 + 2a + 3a^2 + \dots + (n + 1)a^n$$.

**Lời giải.**

- Với $$a = 1$$, có $$S_n = 1 + 2 + \dots + (n + 1)$$. Dựa vào cách tính tổng như trên của F. Gaoxơ, nhận được $$S_n = \frac{(n + 1)(n + 2)}{2}$$.
- Với $$a \ne 1$$, ta nghĩ đến tổng quen thuộc $$P_n = 1 + a + a^2 + \dots + a^n$$ với cách tính như sau:

Ta có $$aP_n = a + a^2 + \dots + a^n + a^{n + 1}$$.

Đo *độ lệch* $$aP_n$$ với $$P_n$$ là

$$aP_n - P_n = (a - 1)P_n = a^{n + 1} - 1.$$

Do đó $$P_n = \frac{a^{n + 1} - 1}{a - 1}$$.

Như vậy để tính $$S_n$$, ta đo độ lệch của nó với $$aS_n$$, nhận được

$$S_n - aS_n = 1 + a + a^2 + \dots + a^n - (n + 1)a^{n + 1} = P_n - (n + 1)a^{n + 1} = \frac{a^{n + 1} - 1}{a - 1} - (n + 1)a^{n + 1}.$$

Từ đó

$$S_n = \frac{(n + 1)a^{n + 1}}{a - 1} - \frac{a^{n + 1} - 1}{(a - 1)^2} = \frac{(n + 1)a^{n + 2} - (n + 2)a^{n + 1} + 1}{(a - 1)^2}.$$

**Chú ý.** Để tính tổng $$P_n = 1 - a + a^2 - a^3 + \dots + (-1)^n a^n$$, ta không đo độ lệch của nó với $$aP_n$$ mà với $$-aP_n$$, nghĩa là xét biểu thức $$P_n - (-aP_n) = P_n + aP_n$$ và nhận được $$(1 + a)P_n = 1 + (-1)^n a^{n + 1}$$.

**Bài toán 2.** Tính

a) $$P = 1 + 3 + 3^2 + \dots + 3^{100}$$.

b) $$S = 1 + 2 \cdot 3 + 3 \cdot 3^2 + \dots + 101 \cdot 3^{100}$$.

**Lời giải.** Sử dụng kết quả bài toán 1, ta có

a) $$P = \frac{3^{101} - 1}{2}$$.

b) $$S = \frac{101 \cdot 3^{102} - 102 \cdot 3^{101} + 1}{4} = \frac{201 \cdot 3^{101} + 1}{4}$$.

**Bài toán 3.** Tính tổng $$S_n = 1 \cdot 1! + 2 \cdot 2! + 3 \cdot 3! + \dots + n \cdot n!$$, trong đó $$n! = 1 \cdot 2 \cdot 3 \dots n$$ là tích của $$n$$ số nguyên dương đầu tiên.

**Lời giải.** Để tính được tổng đã cho ta cần sử dụng tổng $$P_n = 1! + 2! + 3! + \dots + n!$$. Mặc dù tổng này chưa tính được, nhưng nó giúp ta tìm được tổng cần tính. Ta đo độ lệch của $$S_n$$ không phải với $$P_n$$ mà với $$-P_n$$, nghĩa là xét biểu thức $$S_n - (-P_n) = S_n + P_n$$.

Nhận xét rằng $$k \cdot k! + k! = k!(k + 1) = (k + 1)!$$.

Ta có

$$S_n + P_n = 2! + 3! + \dots + n! + (n + 1)! = P_n + (n + 1)! - 1.$$

Suy ra $$S_n = (n + 1)! - 1$$.

**Bài toán 4.** Tìm công thức tính

$$S_n = \frac{1}{1 \cdot 2 \cdot 3} + \frac{1}{2 \cdot 3 \cdot 4} + \frac{1}{3 \cdot 4 \cdot 5} + \dots + \frac{1}{n(n + 1)(n + 2)}.$$

**Lời giải.** Để tìm được công thức tính này, ta cần phải dựa vào tổng quen thuộc sau

$$P_n = \frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \frac{1}{3 \cdot 4} + \dots + \frac{1}{n(n + 1)}.$$

Ta biết rằng $$\frac{1}{k(k + 1)} = \frac{1}{k} - \frac{1}{k + 1}$$.

Suy ra

$$P_n = 1 - \frac{1}{2} + \frac{1}{2} - \frac{1}{3} + \frac{1}{3} - \frac{1}{4} + \dots + \frac{1}{n} - \frac{1}{n + 1} = 1 - \frac{1}{n + 1}.$$

Bây giờ ta sẽ đo độ lệch của $$P_n$$ với $$S_n$$:

$$\frac{1}{k(k + 1)} - \frac{1}{k(k + 1)(k + 2)} = \frac{1}{k(k + 2)} = \frac{1}{2}\left(\frac{1}{k} - \frac{1}{k + 2}\right).$$

Do vậy

$$\begin{aligned}
2(P_n - S_n) &= 1 - \frac{1}{3} + \frac{1}{2} - \frac{1}{4} + \frac{1}{3} - \frac{1}{5} + \dots + \frac{1}{n - 1} - \frac{1}{n + 1} + \frac{1}{n} - \frac{1}{n + 2} \\
&= 1 + \frac{1}{2} - \frac{1}{n + 1} - \frac{1}{n + 2}
\end{aligned}$$

$$\Rightarrow 2S_n = 2P_n - 1 - \frac{1}{2} + \frac{1}{n + 1} + \frac{1}{n + 2} = 2 - \frac{2}{n + 1} - 1 - \frac{1}{2} + \frac{1}{n + 1} + \frac{1}{n + 2} = \frac{n(n + 3)}{2(n + 1)(n + 2)}.$$

Vậy suy ra

$$S_n = \frac{n(n + 3)}{4(n + 1)(n + 2)}.$$

### Bài tập

**Bài 1.** Tìm công thức của mỗi biểu thức

a) $$P_n = 1 - a + a^2 - a^3 + \dots + (-1)^n a^n$$.

b) $$S_n = 1 - 2a + 3a^2 - 4a^3 + \dots + (n + 1)(-1)^n a^n$$.

**Bài 2.**

a) Tìm hai chữ số tận cùng của $$P = 1 - 3 + 3^2 - 3^3 + \dots + 3^{100}$$.

b) Tìm chữ số tận cùng của $$S = 1 - 2 \cdot 3 + 3 \cdot 3^2 - 4 \cdot 3^3 + \dots + 101 \cdot 3^{100}$$.

**Bài 3.** Chứng minh công thức sau

$$1^2 + 2^2 + 3^2 + \dots + n^2 = \frac{n(n + 1)(2n + 1)}{6}.$$
