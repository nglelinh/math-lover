---
layout: ttt_article
title: "Xoay quanh một giả thiết đẹp"
issue: "272-273"
section: "Giải toán thế nào?"
author: "Hoàng Lê Nhật Tùng (Trường THCS Trần Duy Hưng, Hà Nội)"
pages: "12–14"
order: 120
month: 11
year: 2025
lang: vi
permalink: /ttt/272-273/12-xoay-quanh-mot-gia-thiet-dep/
---

**HOÀNG LÊ NHẬT TÙNG** *(Trường THCS Trần Duy Hưng, Hà Nội)*

Trong quá trình làm toán, chắc hẳn các bạn từng gặp những giả thiết có dạng như $$x + y + z = 3$$, $$ab + bc + ca = 1, \dots$$ Đó là những gợi ý quan trọng giúp ta xử lí những câu hỏi của bài toán. Trong bài viết này, tác giả sẽ xuất phát với một giả thiết cơ bản là $$x + y + z = 0$$ và các kết quả tương ứng giúp bạn đọc có cái nhìn sâu hơn về chúng.

- *Kết quả 1:* $$x^3 + y^3 + z^3 = 3xyz$$.
- *Kết quả 2:* $$\dfrac{1}{x^2} + \dfrac{1}{y^2} + \dfrac{1}{z^2} = \left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right)^2$$.

Việc chứng minh các kết quả xin dành cho bạn đọc. Sau đây xin đi vào một số bài toán áp dụng.

**Bài toán 1.** Cho các số thực $$a$$, $$b$$, $$c$$ khác $$0$$ thỏa mãn $$2ab + bc + 2ca = 0$$. Tính giá trị của biểu thức $$A = \dfrac{bc}{8a^2} + \dfrac{ca}{b^2} + \dfrac{ab}{c^2}$$.

*(Thi tuyển sinh vào THPT chuyên Lam Sơn, năm 2020).*

**Lời giải.** Với $$2ab + bc + 2ca = 0$$, theo kết quả 1 ta có

$$
A = \dfrac{bc}{8a^2} + \dfrac{ca}{b^2} + \dfrac{ab}{c^2} = \dfrac{(2ab)^3 + (bc)^3 + (2ca)^3}{8(abc)^2} = \dfrac{3(2ab)(bc)(2ca)}{8(abc)^2} = \dfrac{3}{2}.
$$

**Bài toán 2.** Cho các số thực $$a$$, $$b$$, $$c$$ đôi một khác nhau và khác $$0$$ thỏa mãn $$a + b + c = 0$$. Tính giá trị của biểu thức

$$
Q = \left(\dfrac{a - b}{c} + \dfrac{b - c}{a} + \dfrac{c - a}{b}\right)\left(\dfrac{c}{a - b} + \dfrac{a}{b - c} + \dfrac{b}{c - a}\right).
$$

**Lời giải.** Gọi $$M = \dfrac{a - b}{c} + \dfrac{b - c}{a} + \dfrac{c - a}{b}$$, ta có

$$
\begin{aligned}
\dfrac{c}{a - b} M &= 1 + \dfrac{c}{a - b}\left(\dfrac{b - c}{a} + \dfrac{c - a}{b}\right) \\
&= 1 + \dfrac{c}{a - b} \cdot \dfrac{b^2 - bc + ac - a^2}{ab} \\
&= 1 + \dfrac{c}{a - b} \cdot \dfrac{(a - b)(c - a - b)}{ab} = 1 + \dfrac{2c^2}{ab} = 1 + \dfrac{2c^3}{abc}.
\end{aligned}
$$

Tương tự, $$\dfrac{a}{b - c}M = 1 + \dfrac{2a^3}{abc}$$, $$\dfrac{b}{c - a}M = 1 + \dfrac{2b^3}{abc}$$.

Do đó $$Q = 3 + \dfrac{2(a^3 + b^3 + c^3)}{abc} = 3 + \dfrac{6abc}{abc} = 9$$.

**Bài toán 3.** Giải phương trình $$(x - 1)^3 + (x - 3)^3 + 8(2 - x)^3 = 0$$.

**Lời giải.** Viết lại phương trình thành $$(x - 1)^3 + (x - 3)^3 + (4 - 2x)^3 = 0$$.

Nhận thấy rằng $$(x - 1) + (x - 3) + (4 - 2x) = 0$$, theo kết quả 1 ta có

$$
(x - 1)^3 + (x - 3)^3 + (4 - 2x)^3 = 3(x - 1)(x - 3)(4 - 2x).
$$

Do đó $$3(x - 1)(x - 3)(4 - 2x) = 0$$.

Từ đó ta tìm được $$x = 1$$, $$x = 2$$, $$x = 3$$.

Vậy tập nghiệm của phương trình là $$S = \{1; 2; 3\}$$.

**Nhận xét.** Dựa theo ý tưởng bài toán trên, ta có thể xây dựng các bài tương tự sau: Giải các phương trình

$$
(x^2 + x + 1)^3 + (2 - x - 2x^2)^3 + (x^2 - 3)^3 = 0.
$$

$$
(x - 1)^3 + (x - 2)^3 + (x - 3)^3 = 3(x - 1)(x - 2)(x - 3).
$$

**Bài toán 4.** Với $$a$$, $$b$$, $$c$$ là các số hữu tỉ đôi một khác nhau, chứng minh $$\sqrt{\dfrac{1}{(a - b)^2} + \dfrac{1}{(b - c)^2} + \dfrac{1}{(c - a)^2}}$$ là một số hữu tỉ.

**Lời giải.** Đặt $$x = a - b$$, $$y = b - c$$, $$z = c - a$$ thì $$x + y + z = 0$$, theo kết quả 2 ta có

$$
\sqrt{\dfrac{1}{x^2} + \dfrac{1}{y^2} + \dfrac{1}{z^2}} = \sqrt{\left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right)^2} = \left\lvert \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \right\rvert.
$$

Do $$a$$, $$b$$, $$c$$ là các số hữu tỉ nên $$\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} \in \mathbb{Q}$$.

Từ đó $$\sqrt{\dfrac{1}{(a - b)^2} + \dfrac{1}{(b - c)^2} + \dfrac{1}{(c - a)^2}}$$ là một số hữu tỉ.

**Bài toán 5.** Rút gọn biểu thức

$$
A = \sqrt{1 + \dfrac{1}{2^2} + \dfrac{1}{3^2}} + \sqrt{1 + \dfrac{1}{3^2} + \dfrac{1}{4^2}} + \sqrt{1 + \dfrac{1}{4^2} + \dfrac{1}{5^2}} + \dots + \sqrt{1 + \dfrac{1}{(n - 1)^2} + \dfrac{1}{n^2}}.
$$

**Hướng dẫn.** Để ý rằng

$$
1 + \dfrac{1}{(k - 1)^2} + \dfrac{1}{k^2} = \dfrac{1}{1^2} + \dfrac{1}{(k - 1)^2} + \dfrac{1}{(-k)^2}
$$

có $$1 + (k - 1) + (-k) = 0$$, theo kết quả 2 ta có

$$
1 + \dfrac{1}{(k - 1)^2} + \dfrac{1}{k^2} = \left(1 + \dfrac{1}{k - 1} + \dfrac{1}{-k}\right)^2
$$

hay $$\sqrt{1 + \dfrac{1}{(k - 1)^2} + \dfrac{1}{k^2}} = 1 + \dfrac{1}{k - 1} - \dfrac{1}{k}$$.

Thay lần lượt $$k = 3, 4, 5, \dots, n$$ vào đẳng thức trên rồi cộng theo vế ta thu được dạng rút gọn của biểu thức $$A$$.

**Bài toán 6.** Rút gọn biểu thức

$$
P = \sqrt{\dfrac{1}{x^2 + y^2} + \dfrac{1}{(x + y)^2} + \sqrt{\dfrac{1}{x^4} + \dfrac{1}{y^4} + \dfrac{1}{(x^2 + y^2)^2}}}
$$

với $$x$$, $$y$$ là các số thực khác $$0$$.

**Hướng dẫn.** Để ý rằng

$$
\dfrac{1}{x^4} + \dfrac{1}{y^4} + \dfrac{1}{(x^2 + y^2)^2} = \dfrac{1}{(x^2)^2} + \dfrac{1}{(y^2)^2} + \dfrac{1}{\left[-(x^2 + y^2)\right]^2}
$$

có $$x^2 + y^2 + \left[-(x^2 + y^2)\right] = 0$$, theo kết quả 2 ta có

$$
\dfrac{1}{x^4} + \dfrac{1}{y^4} + \dfrac{1}{(x^2 + y^2)^2} = \left(\dfrac{1}{x^2} + \dfrac{1}{y^2} + \dfrac{1}{-x^2 - y^2}\right)^2
$$

hay

$$
\sqrt{\dfrac{1}{x^4} + \dfrac{1}{y^4} + \dfrac{1}{(x^2 + y^2)^2}} = \left\lvert \dfrac{1}{x^2} + \dfrac{1}{y^2} - \dfrac{1}{x^2 + y^2} \right\rvert = \dfrac{1}{x^2} + \dfrac{1}{y^2} - \dfrac{1}{x^2 + y^2}.
$$

Từ đó thay lại vào biểu thức và áp dụng kết quả 2 lần nữa để thu gọn biểu thức $$P$$.

**Bài toán 7.** Cho $$a$$, $$b$$, $$c$$, $$x$$, $$y$$, $$z$$ là các số thực khác $$0$$ thỏa mãn $$\dfrac{a}{x} + \dfrac{b}{y} + \dfrac{c}{z} = 0$$ và $$\dfrac{x}{a} + \dfrac{y}{b} + \dfrac{z}{c} = 1$$. Chứng minh rằng $$\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} + \dfrac{z^2}{c^2} = 1$$.

*(Thi tuyển sinh vào THPT chuyên Sư phạm, năm 2015).*

**Lời giải.** Đặt $$m = \dfrac{a}{x}$$, $$n = \dfrac{b}{y}$$, $$p = \dfrac{c}{z}$$ thì giả thiết $$\dfrac{a}{x} + \dfrac{b}{y} + \dfrac{c}{z} = 0$$ trở thành $$m + n + p = 0$$.

Theo kết quả 2 ta có

$$
\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} + \dfrac{z^2}{c^2} = \dfrac{1}{m^2} + \dfrac{1}{n^2} + \dfrac{1}{p^2} = \left(\dfrac{1}{m} + \dfrac{1}{n} + \dfrac{1}{p}\right)^2 = \left(\dfrac{x}{a} + \dfrac{y}{b} + \dfrac{z}{c}\right)^2 = 1^2 = 1.
$$

**Bài toán 8.** Cho các số hữu tỉ $$a$$, $$b$$, $$c$$ thỏa mãn $$\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b} = 1$$. Chứng minh rằng $$\dfrac{(b + c)^2}{a^4} + \dfrac{(c + a)^2}{b^4} + \dfrac{(a + b)^2}{c^4}$$ là bình phương của một số hữu tỉ.

**Lời giải.** Do $$\dfrac{(b + c)^2}{a^4} = \left(\dfrac{b + c}{a^2}\right)^2$$ nên để xuất hiện biểu thức $$\dfrac{a^2}{b + c}$$, ta nhân hai vế của giả thiết với $$a + b + c$$. Ta có

$$
(a + b + c)\left(\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b}\right) = a + b + c
$$

hay

$$
\dfrac{a^2}{b + c} + a + \dfrac{b^2}{c + a} + b + \dfrac{c^2}{a + b} + c = a + b + c
$$

hay $$\dfrac{a^2}{b + c} + \dfrac{b^2}{c + a} + \dfrac{c^2}{a + b} = 0$$.

Đặt $$x = \dfrac{a^2}{b + c}$$, $$y = \dfrac{b^2}{c + a}$$, $$z = \dfrac{c^2}{a + b}$$ thì $$x + y + z = 0$$, theo kết quả 2 ta có

$$
\dfrac{(b + c)^2}{a^4} + \dfrac{(c + a)^2}{b^4} + \dfrac{(a + b)^2}{c^4} = \dfrac{1}{x^2} + \dfrac{1}{y^2} + \dfrac{1}{z^2} = \left(\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z}\right)^2.
$$

Vậy biểu thức $$\dfrac{(b + c)^2}{a^4} + \dfrac{(c + a)^2}{b^4} + \dfrac{(a + b)^2}{c^4}$$ là bình phương của một số hữu tỉ.

**Nhận xét.** Với ý tưởng như trên, ta có bài toán với cấu trúc tương tự như sau: Cho $$a$$, $$b$$, $$c$$ là các số hữu tỉ thỏa mãn $$\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b} = 1$$. Chứng minh rằng

$$
\dfrac{a^6}{(b + c)^3} + \dfrac{b^6}{(c + a)^3} + \dfrac{c^6}{(a + b)^3} = \dfrac{3(abc)^2}{(a + b)(b + c)(c + a)}.
$$

**Bài toán 9.** Cho các số hữu tỉ $$a$$, $$b$$, $$c$$ thỏa mãn $$\dfrac{b + c}{a} + \dfrac{c + a}{b} + \dfrac{a + b}{c} = 2$$. Chứng minh rằng biểu thức $$\dfrac{a^3}{(b + c)^6} + \dfrac{b^3}{(c + a)^6} + \dfrac{c^3}{(a + b)^6} - \dfrac{3abc}{(a + b)^2(b + c)^2(c + a)^2}$$ là lập phương của một số hữu tỉ.

**Lời giải.** Từ giả thiết ta có

$$
(a + b + c)\left(\dfrac{b + c}{a} + \dfrac{c + a}{b} + \dfrac{a + b}{c}\right) = 2(a + b + c)
$$

hay $$\dfrac{(b + c)^2}{a} + \dfrac{(c + a)^2}{b} + \dfrac{(a + b)^2}{c} = 0$$.

Đặt $$x = \dfrac{a}{(b + c)^2}$$, $$y = \dfrac{b}{(c + a)^2}$$, $$z = \dfrac{c}{(a + b)^2}$$ thì $$\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 0$$, suy ra $$xy + yz + zx = 0$$.

Ta có

$$
\begin{aligned}
\dfrac{a^3}{(b + c)^6} + \dfrac{b^3}{(c + a)^6} + \dfrac{c^3}{(a + b)^6} - \dfrac{3abc}{(a + b)^2(b + c)^2(c + a)^2} &= x^3 + y^3 + z^3 - 3xyz \\
&= (x + y + z)(x^2 + y^2 + z^2 - xy - yz - zx) \\
&= (x + y + z)\left[(x + y + z)^2 - 3(xy + yz + zx)\right] \\
&= (x + y + z)(x + y + z)^2 = (x + y + z)^3
\end{aligned}
$$

là lập phương của một số hữu tỉ.

Xoay quanh giả thiết này, chắc chắn sẽ còn nhiều kết quả thú vị, bạn đọc có thể tìm hiểu và nghiên cứu thêm. Để kết thúc bài viết, tác giả đưa ra một số bài để bạn đọc luyện tập.

**Bài 1.** Với $$a$$, $$b$$, $$c$$ là các số thực đôi một khác nhau thuộc đoạn $$[0; 2]$$, tìm giá trị nhỏ nhất của biểu thức $$T = \dfrac{1}{(a - b)^2} + \dfrac{1}{(b - c)^2} + \dfrac{1}{(c - a)^2}$$.

**Bài 2.** Giải phương trình $$\dfrac{1}{(x - 1)^2} + \dfrac{1}{(3x - 2)^2} + \dfrac{1}{(3 - 4x)^2} = 1$$.

**Bài 3.** Cho $$x$$, $$y$$, $$z$$ là các số thực thỏa mãn $$x + y + z = 0$$. Tính giá trị của biểu thức

$$
Q = \dfrac{x^4}{x^4 - (y^2 - z^2)^2} + \dfrac{y^4}{y^4 - (z^2 - x^2)^2} + \dfrac{z^4}{z^4 - (x^2 - y^2)^2}.
$$

**Bài 4.** Cho $$a$$, $$b$$, $$c$$ là các số nguyên. Chứng minh rằng $$(a - b)^3 + (b - c)^3 + (c - a)^3$$ chia hết cho $$18$$.

**Bài 5.** Cho $$a$$, $$b$$, $$c$$ là các số thực đôi một khác nhau thỏa mãn $$a^3 + b^3 + c^3 = 3abc$$. Tính giá trị của biểu thức

$$
P = \dfrac{ab^2}{a^2 + b^2 - c^2} + \dfrac{bc^2}{b^2 + c^2 - a^2} + \dfrac{ca^2}{c^2 + a^2 - b^2}.
$$

**Bài 6.** Cho các số nguyên $$a$$, $$b$$, $$c$$ thỏa mãn $$(a - b)^3 + (b - c)^3 + (c - a)^3 = 3(a + b + c)$$. Chứng minh rằng $$a + b + c$$ chia hết cho $$27$$.

**Bài 7.** Cho các số hữu tỉ $$a$$, $$b$$, $$c$$ thỏa mãn $$\dfrac{b + c}{a} + \dfrac{c + a}{b} + \dfrac{a + b}{c} = 2$$. Chứng minh rằng $$\dfrac{a^2}{(b + c)^4} + \dfrac{b^2}{(c + a)^4} + \dfrac{c^2}{(a + b)^4}$$ là bình phương của một số hữu tỉ.
