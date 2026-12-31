---
layout: ttt_article
title: "Khai thác một số tính chất về phần nguyên"
issue: "278-279"
section: "Giải toán thế nào?"
author: "Hoàng Lê Nhật Tùng (Trường THPT Mỹ Đình, Hà Nội)"
pages: "12–14"
order: 120
month: 4
year: 2026
lang: vi
permalink: /ttt/278-279/12-khai-thac-mot-so-tinh-chat-ve-phan-nguyen/
---

**HOÀNG LÊ NHẬT TÙNG** *(Trường THPT Mỹ Đình, Hà Nội)*

Phần nguyên là một mảng toán hay và khó. Việc giải các bài toán về phần nguyên đôi lúc sẽ gây khó khăn bởi những tính chất cơ bản mà các bạn chưa được tiếp cận nhiều. Trong bài viết này, tác giả xin đưa ra một số tính chất cơ bản thường gặp về phần nguyên và các ứng dụng để các bạn nắm rõ hơn về dạng toán này.

**Định nghĩa.** Kí hiệu $$[x]$$ là số nguyên lớn nhất không vượt quá $$x$$.

Ví dụ. $$[1,3] = 1$$; $$[2,9] = 2$$; $$[-3,4] = -4, \dots$$

**Một số tính chất cơ bản**

*Tính chất 1.* Nếu $$x \in \mathbb{Z}$$, $$y \in \mathbb{R}$$ thì $$[x + y] = x + [y]$$, $$[y] = 0$$ với $$0 \le y < 1$$.

*Tính chất 2.* Nếu $$a \le b < a + 1$$ và $$a \in \mathbb{Z}$$ thì $$[b] = a$$.

**Bài toán 1.** Kí hiệu $$[x]$$ là số nguyên lớn nhất không vượt quá $$x$$. Chứng minh rằng $$3 + \left[(7 + 4\sqrt{3})^n\right]$$ là số chính phương với mọi số nguyên dương $$n$$.

**Lời giải.** *Trước hết, với $$a$$, $$b \in \mathbb{R}$$, $$n \in \mathbb{N}$$ thỏa mãn $$\begin{cases} a + b \in \mathbb{Z} \\ ab \in \mathbb{Z} \end{cases}$$ thì $$a^n + b^n \in \mathbb{Z}$$.*

*Việc chứng minh bài toán phụ trên xin dành cho bạn đọc (có thể sử dụng phương pháp qui nạp).*

Do $$0 < 7 - 4\sqrt{3} < 1$$ nên $$0 < (7 - 4\sqrt{3})^n < 1$$, suy ra $$0 < 1 - (7 - 4\sqrt{3})^n < 1$$.

Lại có $$\begin{cases} (7 + 4\sqrt{3}) + (7 - 4\sqrt{3}) = 14 \in \mathbb{Z} \\ (7 + 4\sqrt{3})(7 - 4\sqrt{3}) = 1 \in \mathbb{Z} \end{cases}$$ nên $$(7 + 4\sqrt{3})^n + (7 - 4\sqrt{3})^n \in \mathbb{Z}$$.

Sử dụng tính chất 1, ta có

$$
\begin{aligned}
3 + \left[(7 + 4\sqrt{3})^n\right] &= 3 + \left[(7 + 4\sqrt{3})^n + (7 - 4\sqrt{3})^n - 1 + \left(1 - (7 - 4\sqrt{3})^n\right)\right] \\
&= 3 + (7 + 4\sqrt{3})^n + (7 - 4\sqrt{3})^n + \left[-1 + \left(1 - (7 - 4\sqrt{3})^n\right)\right] \\
&= 3 + (2 + \sqrt{3})^{2n} + (2 - \sqrt{3})^{2n} - 1 \\
&= \left((2 + \sqrt{3})^n + (2 - \sqrt{3})^n\right)^2
\end{aligned}
$$

là số chính phương.

**Nhận xét.** Dựa theo ý tưởng bài toán 1, có thể thấy việc sử dụng tính chất 1 giúp ta có thể triệt tiêu được dấu phần nguyên, từ đó có thể xây dựng được các bài toán tương tự như sau:

**Bài toán 2.** Kí hiệu $$[x]$$ là số nguyên lớn nhất không vượt quá $$x$$. Tìm số nguyên tố $$p$$ nhỏ nhất để $$p + \left[(7 + 4\sqrt{3})^n\right]$$ là số chính phương với mọi số nguyên dương $$n$$.

**Lời giải.** Dựa theo kết quả ở bài toán 1, ta có

$$
p + \left[(7 + 4\sqrt{3})^n\right] = p - 1 + (2 + \sqrt{3})^{2n} + (2 - \sqrt{3})^{2n}.
$$

Nếu $$p = 2$$ thì $$p + \left[(7 + 4\sqrt{3})^n\right] = 1 + (2 + \sqrt{3})^{2n} + (2 - \sqrt{3})^{2n}$$.

Do

$$
\left((2 + \sqrt{3})^n + (2 - \sqrt{3})^n - 1\right)^2 < 1 + (2 + \sqrt{3})^{2n} + (2 - \sqrt{3})^{2n} < \left((2 + \sqrt{3})^n + (2 - \sqrt{3})^n\right)^2
$$

nên $$p + \left[(7 + 4\sqrt{3})^n\right]$$ không là số chính phương.

Do đó $$p = 3$$ là số nguyên tố nhỏ nhất thỏa mãn $$p + \left[(7 + 4\sqrt{3})^n\right]$$ là số chính phương (theo bài toán 1).

**Bài toán 3.** Cho $$a = 2 + \sqrt{3}$$. Chứng minh rằng $$\left[a^n\right]$$ là số nguyên dương lẻ với mọi số nguyên dương $$n$$.

**Lời giải.** Tương tự bài toán 1, ta có

$$
\begin{aligned}
\left[a^n\right] &= \left[(2 + \sqrt{3})^n\right] \\
&= \left[(2 + \sqrt{3})^n + (2 - \sqrt{3})^n - 1 + \left(1 - (2 - \sqrt{3})^n\right)\right] \\
&= (2 + \sqrt{3})^n + (2 - \sqrt{3})^n + \left[-1 + \left(1 - (2 - \sqrt{3})^n\right)\right] \\
&= (2 + \sqrt{3})^n + (2 - \sqrt{3})^n - 1.
\end{aligned}
$$

Để chứng minh $$\left[a^n\right]$$ là số nguyên dương lẻ, tức là cần chứng minh $$(2 + \sqrt{3})^n + (2 - \sqrt{3})^n$$ là số nguyên dương chẵn. Bạn đọc tự chứng minh theo phương pháp quy nạp toán học.

Dựa theo ý tưởng các bài toán trên, bạn đọc có thể thử sức với bài toán dưới đây:

**Bài toán 4.** Chứng minh rằng với mọi số nguyên dương $$n$$ thì các số sau đây đều là số chính phương:

$$
A = 10\left(\left[(4 + \sqrt{15})^n\right] + 1\right)\left(\left[(4 + \sqrt{15})^{n+1}\right] + 1\right) - 60
$$

và $$B = 15\left(\left[(4 + \sqrt{15})^n\right] + 1\right)^2 - 60$$.

**Hướng dẫn.** Tương tự bài toán 1, ta được

$$
\left[(4 + \sqrt{15})^n\right] + 1 = (4 + \sqrt{15})^n + (4 - \sqrt{15})^n,
$$

$$
\left[(4 + \sqrt{15})^{n+1}\right] + 1 = (4 + \sqrt{15})^{n+1} + (4 - \sqrt{15})^{n+1}.
$$

Sau đó dựa theo phương pháp quy nạp toán học để chứng minh. Việc chứng minh xin dành cho bạn đọc.

**Bài toán 5.** Tìm tất cả các số tự nhiên $$n$$ sao cho $$\left[\sqrt{n(n + 1)(n + 2)(n + 3)}\right]$$ là số chính phương.

**Lời giải.** Ta có $$n(n + 1)(n + 2)(n + 3) = (n^2 + 3n)^2 + 2(n^2 + 3n)$$.

Do đó $$(n^2 + 3n)^2 \le n(n + 1)(n + 2)(n + 3) < (n^2 + 3n + 1)^2$$ hay

$$
n^2 + 3n \le \sqrt{n(n + 1)(n + 2)(n + 3)} < n^2 + 3n + 1.
$$

Theo tính chất 2 thì $$\left[\sqrt{n(n + 1)(n + 2)(n + 3)}\right] = n^2 + 3n$$.

Từ giả thiết, tồn tại số tự nhiên $$k$$ thỏa mãn $$n^2 + 3n = k^2$$ hay $$(2n + 3)^2 - 4k^2 = 9$$ hay $$(2n - 2k + 3)(2n + 2k + 3) = 9$$.

Từ đây xét các trường hợp ta tìm được $$n = 0$$, $$n = 1$$ thỏa mãn bài toán.

**Nhận xét.** Với ý tưởng này, ta có thể xây dựng được một số bài toán tương tự như sau:

**Bài toán 6.** Tìm số tự nhiên $$n$$ để $$\left[4n^2 + \sqrt{16n^2 + 8n + 2}\right]$$ là số chính phương.

**Bài toán 7.** Tìm số tự nhiên $$n$$ để $$n^3 + \left[\sqrt{4n^2 + \sqrt{16n^2 + 8n + 3}}\right]$$ là lập phương của một số nguyên.

*Việc giải quyết các bài toán trên xin dành cho bạn đọc.*

**Bài toán 8.** Chứng minh rằng với mọi số nguyên dương $$n$$ ta luôn có

$$
\left[\dfrac{3}{1 \cdot 2} + \dfrac{7}{2 \cdot 3} + \dots + \dfrac{n^2 + n + 1}{n(n + 1)}\right] = n.
$$

*(Thi vào THPT chuyên KHTN, năm 2011)*

**Lời giải.** Ta có $$\dfrac{k^2 + k + 1}{k(k + 1)} = 1 + \dfrac{1}{k(k + 1)} = 1 + \dfrac{1}{k} - \dfrac{1}{k + 1}$$.

Do đó

$$
\begin{aligned}
\dfrac{3}{1 \cdot 2} + \dfrac{7}{2 \cdot 3} + \dots + \dfrac{n^2 + n + 1}{n(n + 1)} &= \left(1 + \dfrac{1}{1} - \dfrac{1}{2}\right) + \left(1 + \dfrac{1}{2} - \dfrac{1}{3}\right) + \dots + \left(1 + \dfrac{1}{n} - \dfrac{1}{n + 1}\right) \\
&= \underbrace{1 + 1 + \dots + 1}_{n} + \left(\dfrac{1}{1} - \dfrac{1}{2} + \dfrac{1}{2} - \dfrac{1}{3} + \dots + \dfrac{1}{n} - \dfrac{1}{n + 1}\right) \\
&= n + 1 - \dfrac{1}{n + 1} = n + \dfrac{n}{n + 1}.
\end{aligned}
$$

Do $$0 < \dfrac{n}{n + 1} < 1$$ nên $$\left[n + \dfrac{n}{n + 1}\right] = n$$.

**Nhận xét.** Từ bài toán 8, nếu thêm các đại lượng phù hợp vào trong biểu thức chứa phần nguyên, ta có thể xây dựng được một số bài toán sau:

**Bài toán 9.** Tìm tất cả các số nguyên dương $$n$$ để $$\left[n + \dfrac{3}{1 \cdot 2} + \dfrac{7}{2 \cdot 3} + \dots + \dfrac{n^2 + n + 1}{n(n + 1)}\right]$$ là bình phương một số nguyên tố.

**Hướng dẫn.** Sử dụng kết quả bài toán 8 ta được

$$
\left[n + \dfrac{3}{1 \cdot 2} + \dfrac{7}{2 \cdot 3} + \dots + \dfrac{n^2 + n + 1}{n(n + 1)}\right] = 2n.
$$

Khi đó tồn tại số nguyên tố $$p$$ thỏa mãn $$2n = p^2$$, dẫn đến $$p = 2$$, suy ra $$n = 2$$.

**Bài toán 10.** Tìm tất cả các số nguyên dương $$n$$ để $$\left[8n^3 + \dfrac{3}{1 \cdot 2} + \dfrac{7}{2 \cdot 3} + \dots + \dfrac{n^2 + n + 1}{n(n + 1)}\right]$$ là lập phương của một số nguyên.

*Bạn đọc tự giải quyết bài toán này.*

**Bài toán 11.** Tìm phần nguyên của biểu thức

$$
S = \sqrt{2} + \sqrt[3]{\dfrac{3}{2}} + \sqrt[4]{\dfrac{4}{3}} + \dots + \sqrt[2026]{\dfrac{2026}{2025}}.
$$

**Lời giải.** Sử dụng bất đẳng thức AM - GM cho các số thực dương, ta có

$$
\begin{aligned}
\sqrt[k+1]{\dfrac{k + 1}{k}} &= \sqrt[k+1]{\left(1 + \dfrac{1}{k}\right) \cdot 1 \cdot 1 \cdots 1} \\
&\le \dfrac{1}{k + 1}\left(1 + \dfrac{1}{k} + \underbrace{1 + 1 + \dots + 1}_{k}\right) \\
&= \dfrac{1}{k + 1}\left(k + 1 + \dfrac{1}{k}\right) = 1 + \dfrac{1}{k} - \dfrac{1}{k + 1}.
\end{aligned}
$$

Từ đó

$$
\begin{aligned}
S &= \sqrt{2} + \sqrt[3]{\dfrac{3}{2}} + \sqrt[4]{\dfrac{4}{3}} + \dots + \sqrt[2026]{\dfrac{2026}{2025}} \\
&\le \left(1 + \dfrac{1}{1} - \dfrac{1}{2}\right) + \left(1 + \dfrac{1}{2} - \dfrac{1}{3}\right) + \left(1 + \dfrac{1}{3} - \dfrac{1}{4}\right) + \dots + \left(1 + \dfrac{1}{2025} - \dfrac{1}{2026}\right) \\
&= 2026 - \dfrac{1}{2026} < 2026.
\end{aligned}
$$

Lại do $$\sqrt[k+1]{\dfrac{k + 1}{k}} > \sqrt[k+1]{1} = 1$$ nên

$$
S = \sqrt{2} + \sqrt[3]{\dfrac{3}{2}} + \sqrt[4]{\dfrac{4}{3}} + \dots + \sqrt[2026]{\dfrac{2026}{2025}} > 2025.
$$

Vậy $$2025 < S < 2026$$ nên $$[S] = 2025$$.

**Nhận xét.** Có thể tổng quát bài toán trên với biểu thức $$T = \sqrt{2} + \sqrt[3]{\dfrac{3}{2}} + \sqrt[4]{\dfrac{4}{3}} + \dots + \sqrt[n+1]{\dfrac{n + 1}{n}}$$ ta có $$n < T < n + 1$$ nên $$[T] = n$$.

Xung quanh các tính chất này chắc chắn sẽ còn nhiều kết quả thú vị, bạn đọc có thể tự tìm hiểu và nghiên cứu thêm. Để kết thúc bài viết, tác giả đưa ra một số bài tập sau.

**Bài 1.** Chứng minh rằng

$$
\left[\sqrt{n} + \sqrt{n + 4}\right] = \left[\sqrt{4n + 5}\right] = \left[\sqrt{4n + 6}\right] = \left[\sqrt{4n + 7}\right]
$$

với mọi số nguyên không âm $$n$$. Trong đó $$[x]$$ là số nguyên lớn nhất không vượt quá $$x$$.

*(Tạp chí Toán Tuổi thơ 2, số 255)*

**Bài 2.** Tìm hai chữ số tận cùng của số $$\left[(\sqrt{29} + \sqrt{21})^{2000}\right]$$.

**Bài 3.** Tính giá trị của biểu thức

$$
S = \left[\sqrt{1 \cdot 2 \cdot 3 \cdot 4}\right] + \left[\sqrt{2 \cdot 3 \cdot 4 \cdot 5}\right] + \dots + \left[\sqrt{n(n + 1)(n + 2)(n + 3)}\right].
$$

**Bài 4.** Chứng minh rằng với mọi số nguyên dương $$n$$, biểu thức $$n + \left[\sqrt[3]{n - \dfrac{1}{27}} + \dfrac{1}{3}\right]^2$$ không biểu diễn được dưới dạng lập phương của một số nguyên dương.

*(Thi vào THPT chuyên KHTN, năm 2012)*

**Bài 5.** Chứng minh rằng trong biểu diễn thập phân của số $$(9 + 4\sqrt{5})^{2025}$$ thì đằng sau dấu phẩy có ít nhất $$2025$$ chữ số $$9$$.
