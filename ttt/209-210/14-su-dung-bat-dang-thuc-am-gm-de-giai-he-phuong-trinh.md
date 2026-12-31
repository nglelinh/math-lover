---
layout: ttt_article
title: "Sử dụng bất đẳng thức AM-GM để giải hệ phương trình"
issue: "209-210"
section: "Học ra sao?"
author: "Hoàng Lê Nhật Tùng"
pages: "14–17"
order: 140
---

**HOÀNG LÊ NHẬT TÙNG**  
*Trường THPT Khoa học Giáo dục, ĐHQG Hà Nội*

Hệ phương trình là dạng toán hay và thường xuyên xuất hiện trong các đề thi chọn học sinh giỏi lớp 9 THCS và kì thi tuyển sinh vào lớp 10 THPT. Trong bài viết này tác giả xin đưa ra phương pháp sử dụng bất đẳng thức AM-GM để giải hệ phương trình.

Bất đẳng thức AM-GM (hay còn gọi là bất đẳng thức Cauchy) được phát biểu dưới dạng như sau:

Với các số thực không âm $$a_1, a_2, \dots, a_{n-1}, a_n$$. Khi đó ta có bất đẳng thức sau:

$$
\frac{a_1 + a_2 + \dots + a_{n-1} + a_n}{n} \ge \sqrt[n]{a_1 a_2 \dots a_{n-1} a_n}.
$$

Đẳng thức xảy ra khi $$a_1 = a_2 = \dots = a_{n-1} = a_n$$.

Việc chứng minh bất đẳng thức này đã có trong nhiều tài liệu, xin phép không chứng minh.

Với $$n = 2; 3$$ ta có các dạng quen thuộc

$$
\frac{a_1 + a_2}{2} \ge \sqrt{a_1 a_2} \quad ; \quad \frac{a_1 + a_2 + a_3}{3} \ge \sqrt[3]{a_1 a_2 a_3}.
$$

Sau đây là một số bài toán áp dụng.

**Bài toán 1.** Giải hệ phương trình

$$
\begin{cases}
x + y + z = 3 & (1) \\
\sqrt{x} + \sqrt{y} + \sqrt{z} = xy + yz + zx. & (2)
\end{cases}
$$

**Lời giải.** Điều kiện $$x, y, z \ge 0$$.

Áp dụng bất đẳng thức AM-GM cho 3 số thực không âm ta có

$$
\sqrt{x} + \sqrt{x} + x^2 \ge 3\sqrt[3]{\sqrt{x} \cdot \sqrt{x} \cdot x^2} = 3x \Leftrightarrow 2\sqrt{x} \ge 3x - x^2.
$$

Tương tự $$2\sqrt{y} \ge 3y - y^2$$, $$2\sqrt{z} \ge 3z - z^2$$.

Cộng vế với vế các bất đẳng thức trên ta được

$$
\begin{aligned}
2(\sqrt{x} + \sqrt{y} + \sqrt{z}) &\ge 3(x + y + z) - (x^2 + y^2 + z^2) \\
&= (x + y + z)^2 - (x^2 + y^2 + z^2) = 2(xy + yz + zx) \\
&\Leftrightarrow \sqrt{x} + \sqrt{y} + \sqrt{z} \ge xy + yz + zx.
\end{aligned}
$$

Kết hợp với phương trình (2) của hệ ta có đẳng thức xảy ra khi $$x = y = z = 1$$.

Vậy hệ phương trình có nghiệm duy nhất $$(x, y, z) = (1; 1; 1)$$.

**Bài toán 2.** Giải hệ phương trình

$$
\begin{cases}
\dfrac{x^2}{y} + \dfrac{y^2}{x} = \sqrt{2(x^2 + y^2)} \\
3\sqrt{xy} = 3y^3 - 3x^2 - 1.
\end{cases}
$$

**Lời giải.** Điều kiện

$$
\begin{cases}
xy \ge 0 \\
x, y \neq 0
\end{cases}
\Leftrightarrow
\left[
\begin{aligned}
&x < 0,\ y < 0 \\
&x > 0,\ y > 0.
\end{aligned}
\right.
$$

Nếu $$x < 0,\ y < 0$$ ta có $$\sqrt{2(x^2 + y^2)} = \dfrac{x^2}{y} + \dfrac{y^2}{x} < 0$$ (vô lí).

Do đó $$x > 0,\ y > 0$$ ta có

$$
\frac{x^2}{y} + \frac{y^2}{x} = \sqrt{2(x^2 + y^2)} \Leftrightarrow x^3 + y^3 = xy\sqrt{2(x^2 + y^2)}.
$$

Áp dụng bất đẳng thức AM-GM cho 2 số thực dương ta có

$$
xy\sqrt{2(x^2 + y^2)} = \sqrt{xy} \cdot \sqrt{2xy \cdot (x^2 + y^2)} \le \frac{x + y}{2} \cdot \frac{x^2 + y^2 + 2xy}{2} = \frac{(x + y)^3}{4}.
$$

Từ đó suy ra

$$
\begin{aligned}
x^3 + y^3 \le \frac{(x + y)^3}{4} &\Leftrightarrow 4(x^3 + y^3) \le x^3 + y^3 + 3xy(x + y) \\
&\Leftrightarrow x^3 + y^3 \le xy(x + y) \\
&\Leftrightarrow x^3 + y^3 - xy(x + y) \le 0 \\
&\Leftrightarrow (x - y)^2(x + y) \le 0 \\
&\Leftrightarrow (x - y)^2 \le 0 \Leftrightarrow x = y.
\end{aligned}
$$

Thay $$x = y$$ vào phương trình thứ hai của hệ ta được

$$
\begin{aligned}
3x = 3x^3 - 3x^2 - 1 &\Leftrightarrow 4x^3 = x^3 + 3x^2 + 3x + 1 \\
&\Leftrightarrow (x\sqrt[3]{4})^3 = (x + 1)^3 \\
&\Leftrightarrow x(\sqrt[3]{4} - 1) = 1 \Leftrightarrow x = \frac{1}{\sqrt[3]{4} - 1}.
\end{aligned}
$$

Vậy hệ phương trình có nghiệm duy nhất

$$
(x, y) = \left(\frac{1}{\sqrt[3]{4} - 1};\ \frac{1}{\sqrt[3]{4} - 1}\right).
$$

**Bài toán 3.** Giải hệ phương trình

$$
\begin{cases}
x + y + z = \dfrac{3}{xyz} & (1) \\
\sqrt{x} + \sqrt{y} + \sqrt{z} = 3. & (2)
\end{cases}
$$

**Lời giải.** Điều kiện $$x, y, z > 0$$.

Áp dụng bất đẳng thức AM-GM cho 3 số thực dương ta có

$$
\begin{aligned}
3^2 &= (\sqrt{x} + \sqrt{y} + \sqrt{z})^2 \\
&= (x + y + z) + (\sqrt{xy} + \sqrt{yz} + \sqrt{zx}) + (\sqrt{xy} + \sqrt{yz} + \sqrt{zx}) \\
&\ge 3\sqrt[3]{(x + y + z)(\sqrt{xy} + \sqrt{yz} + \sqrt{zx})^2} \\
&\Leftrightarrow 27 \ge (x + y + z)(\sqrt{xy} + \sqrt{yz} + \sqrt{zx})^2.
\end{aligned}
$$

Mặt khác, ta có bất đẳng thức quen thuộc $$(\sqrt{xy} + \sqrt{yz} + \sqrt{zx})^2 \ge 3\sqrt{xyz}(\sqrt{x} + \sqrt{y} + \sqrt{z})$$.

Kết hợp với $$\sqrt{x} + \sqrt{y} + \sqrt{z} = 3$$ ta có

$$
27 \ge 9\sqrt{xyz}(x + y + z) \Leftrightarrow \sqrt{xyz}(x + y + z) \le 3. \quad (3)
$$

Lại có

$$
3 = \sqrt{x} + \sqrt{y} + \sqrt{z} \ge 3\sqrt[3]{\sqrt{x} \cdot \sqrt{y} \cdot \sqrt{z}} = 3\sqrt[6]{xyz} \Leftrightarrow xyz \le 1 \Leftrightarrow xyz \le \sqrt{xyz}.
$$

Do đó

$$
xyz(x + y + z) \le \sqrt{xyz}(x + y + z) \le 3 \Leftrightarrow x + y + z \le \frac{3}{xyz}.
$$

Kết hợp với phương trình (1) của hệ, ta có đẳng thức xảy ra khi thỏa mãn đồng thời các điều kiện

$$
\begin{cases}
x = y = z > 0 \\
\sqrt{x} + \sqrt{y} + \sqrt{z} = 3
\end{cases}
\Leftrightarrow x = y = z = 1.
$$

Vậy hệ phương trình có nghiệm duy nhất $$(x, y, z) = (1; 1; 1)$$.

**Bài toán 4.** Giải hệ phương trình

$$
\begin{cases}
xyz(x + y + z) = 3 & (1) \\
\sqrt{x} + \sqrt{y} + \sqrt{z} = \sqrt[3]{x} + \sqrt[3]{y} + \sqrt[3]{z}. & (2)
\end{cases}
$$

**Lời giải.** Điều kiện $$x, y, z \ge 0$$.

Áp dụng bất đẳng thức AM-GM cho 3 số thực không âm ta có

$$
\sqrt{x} + \sqrt{x} + 1 \ge 3\sqrt[3]{\sqrt{x} \cdot \sqrt{x} \cdot 1} = 3\sqrt[3]{x} \Rightarrow \sqrt[3]{x} \le \frac{2\sqrt{x} + 1}{3}.
$$

Tương tự $$\sqrt[3]{y} \le \dfrac{2\sqrt{y} + 1}{3}$$, $$\sqrt[3]{z} \le \dfrac{2\sqrt{z} + 1}{3}$$.

Cộng vế với vế các bất đẳng thức trên ta được $$\sqrt[3]{x} + \sqrt[3]{y} + \sqrt[3]{z} \le \dfrac{2(\sqrt{x} + \sqrt{y} + \sqrt{z}) + 3}{3}$$.

Kết hợp với (2) ta có

$$
\sqrt{x} + \sqrt{y} + \sqrt{z} \le \frac{2(\sqrt{x} + \sqrt{y} + \sqrt{z}) + 3}{3} \Leftrightarrow \sqrt{x} + \sqrt{y} + \sqrt{z} \le 3. \quad (3)
$$

Lại có

$$
\begin{aligned}
(\sqrt{x} + \sqrt{y} + \sqrt{z})^2 &= (x + y + z) + (\sqrt{xy} + \sqrt{yz} + \sqrt{zx}) + (\sqrt{xy} + \sqrt{yz} + \sqrt{zx}) \\
&\ge 3\sqrt[3]{(x + y + z)(\sqrt{xy} + \sqrt{yz} + \sqrt{zx})^2} \\
&\Leftrightarrow (\sqrt{x} + \sqrt{y} + \sqrt{z})^6 \ge 27(x + y + z)(\sqrt{xy} + \sqrt{yz} + \sqrt{zx})^2.
\end{aligned}
$$

Kết hợp với (3) ta có

$$
\begin{aligned}
3^6 \ge 27(x + y + z)(\sqrt{xy} + \sqrt{yz} + \sqrt{zx})^2 &\Leftrightarrow 27 \ge (x + y + z)(\sqrt{xy} + \sqrt{yz} + \sqrt{zx})^2 \\
&\ge (x + y + z)\left(3\sqrt[3]{\sqrt{xy} \cdot \sqrt{yz} \cdot \sqrt{zx}}\right)^2 \\
&= (x + y + z) \cdot 9\sqrt[3]{(xyz)^2}.
\end{aligned}
$$

Mặt khác, ta lại có

$$
3 \ge \sqrt{x} + \sqrt{y} + \sqrt{z} \ge 3\sqrt[3]{\sqrt{x} \cdot \sqrt{y} \cdot \sqrt{z}} = 3\sqrt[6]{xyz} \Rightarrow xyz \le 1 \Leftrightarrow \sqrt[3]{(xyz)^2} \ge xyz
$$

nên ta suy ra $$27 \ge (x + y + z) \cdot 9xyz \Leftrightarrow xyz(x + y + z) \le 3$$.

Kết hợp với phương trình (1) của hệ, ta có đẳng thức xảy ra khi thỏa mãn đồng thời các điều kiện

$$
\begin{cases}
\sqrt{x} = \sqrt{y} = \sqrt{z} = 1 \\
xyz = 1;\ x, y, z \ge 0
\end{cases}
\Leftrightarrow x = y = z = 1.
$$

Vậy hệ phương trình có nghiệm duy nhất $$(x, y, z) = (1; 1; 1)$$.

**Bài toán 5.** Giải hệ phương trình

$$
\begin{cases}
\dfrac{1}{\sqrt{x}} + \dfrac{1}{\sqrt{y}} + \dfrac{1}{\sqrt{z}} = 2 & (1) \\
\dfrac{x^3}{y^2} + \dfrac{y^3}{z^2} + \dfrac{z^3}{x^2} = x + y + z. & (2)
\end{cases}
$$

**Lời giải.** Điều kiện $$x, y, z > 0$$.

Áp dụng bất đẳng thức AM-GM cho 3 số thực dương ta có

$$
\begin{aligned}
\left(\frac{x^3}{y^2} + y + y\right) + \left(\frac{y^3}{z^2} + z + z\right) + \left(\frac{z^3}{x^2} + x + x\right) &\ge 3\sqrt[3]{\frac{x^3}{y^2} \cdot y \cdot y} + 3\sqrt[3]{\frac{y^3}{z^2} \cdot z \cdot z} + 3\sqrt[3]{\frac{z^3}{x^2} \cdot x \cdot x} \\
&= 3(x + y + z) \\
&\Leftrightarrow \frac{x^3}{y^2} + \frac{y^3}{z^2} + \frac{z^3}{x^2} \ge x + y + z.
\end{aligned}
$$

Kết hợp với phương trình (2) của hệ, ta có đẳng thức xảy ra khi $$\dfrac{x^3}{y^2} = y,\ \dfrac{y^3}{z^2} = z,\ \dfrac{z^3}{x^2} = x$$ hay $$x = y = z$$.

Thay vào phương trình (1) của hệ ta được $$\dfrac{3}{\sqrt{x}} = 2 \Leftrightarrow x = \dfrac{9}{4}$$ (thỏa mãn).

Vậy hệ phương trình có nghiệm duy nhất $$(x, y, z) = \left(\dfrac{9}{4}; \dfrac{9}{4}; \dfrac{9}{4}\right)$$.

**Bài toán 6.** Tìm các số thực dương $$(x, y)$$ thỏa mãn

$$
\begin{cases}
x^3 + y^3 = xy(x + y) & (1) \\
x^4 - xy^2 + 1 = \sqrt{2xy - 2x + 1}. & (2)
\end{cases}
$$

**Lời giải.** Phương trình (1) tương đương với

$$
\begin{aligned}
x^3 - x^2 y - xy^2 + y^3 = 0 &\Leftrightarrow x^2(x - y) - y^2(x - y) = 0 \\
&\Leftrightarrow (x - y)^2(x + y) = 0 \Leftrightarrow x - y = 0 \Leftrightarrow x = y \quad (\text{do } x, y > 0).
\end{aligned}
$$

Thay $$x = y$$ vào phương trình (2) của hệ ta được $$x^4 - x^3 + 1 = \sqrt{2x^2 - 2x + 1}$$. (3)

Do $$2x^2 - 2x + 1 = 2\left(x^2 - x + \dfrac{1}{4}\right) + \dfrac{1}{2} = 2\left(x - \dfrac{1}{2}\right)^2 + \dfrac{1}{2} > 0\ \forall x$$.

Áp dụng bất đẳng thức AM-GM cho 2 số thực dương ta có

$$
\sqrt{(2x^2 - 2x + 1) \cdot 1} \le \frac{2x^2 - 2x + 1 + 1}{2} = x^2 - x + 1.
$$

Kết hợp với (3) suy ra $$x^4 - x^3 + 1 \le x^2 - x + 1 \Leftrightarrow x(x + 1)(x - 1)^2 \le 0$$.

Vì $$x > 0$$ nên $$x(x + 1)(x - 1)^2 \ge 0$$.

Đẳng thức xảy ra khi

$$
\begin{cases}
2x^2 - 2x + 1 = 1 \\
x - 1 = 0 \\
x = y > 0
\end{cases}
\Leftrightarrow
\begin{cases}
2x(x - 1) = 0 \\
x = 1 \\
x = y > 0
\end{cases}
\Leftrightarrow x = y = 1 \quad (\text{thỏa mãn}).
$$

Vậy $$(x, y) = (1; 1)$$ là cặp số duy nhất thỏa mãn bài toán.

**Bài toán 7.** Giải hệ phương trình

$$
\begin{cases}
x^3 + 2x + 12 = 8y^3 - 12xy + 4y & (1) \\
\sqrt{x^2 - 2y + 3} + \sqrt{x^2 - 4y + 6} = x^2 - 3y + \dfrac{11}{2}. & (2)
\end{cases}
$$

**Lời giải.** Ta có hằng đẳng thức quen thuộc sau $$a^3 + b^3 + c^3 - 3abc = (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca)$$.

Phương trình (1) của hệ tương đương với

$$
\begin{aligned}
&x^3 - 8y^3 + 8 + 12xy + 2x - 4y + 4 = 0 \\
&\Leftrightarrow x^3 + (-2y)^3 + 2^3 - 3x(-2y)\cdot 2 + 2x - 4y + 4 = 0 \\
&\Leftrightarrow (x - 2y + 2)[x^2 + 4y^2 + 4 + 2xy + 4y - 2x] + 2(x - 2y + 2) = 0 \\
&\Leftrightarrow (x - 2y + 2)(x^2 + 4y^2 + 2xy - 2x + 4y + 6) = 0.
\end{aligned}
$$

Do $$x^2 + 4y^2 + 2xy - 2x + 4y + 6 = \dfrac{1}{2}\left[(x + 2y)^2 + (x - 2)^2 + (2y + 2)^2\right] + 2 > 0$$ nên ta suy ra $$x - 2y + 2 = 0 \Leftrightarrow 2y = x + 2$$.

Thay vào phương trình (2) của hệ ta được

$$
\begin{aligned}
&\sqrt{x^2 - (x + 2) + 3} + \sqrt{x^2 - 2(x + 2) + 6} = x^2 - \frac{3}{2}(x + 2) + \frac{11}{2} \\
&\Leftrightarrow \sqrt{x^2 - x + 1} + \sqrt{x^2 - 2x + 2} = \frac{2x^2 - 3x + 5}{2}. \quad (3)
\end{aligned}
$$

Ta có $$x^2 - x + 1 = \left(x - \dfrac{1}{2}\right)^2 + \dfrac{3}{4} > 0$$; $$x^2 - 2x + 2 = (x - 1)^2 + 1 > 0$$.

Áp dụng bất đẳng thức AM-GM cho 2 số thực dương ta có

$$
\begin{aligned}
\sqrt{x^2 - x + 1} + \sqrt{x^2 - 2x + 2} &= \sqrt{(x^2 - x + 1) \cdot 1} + \sqrt{(x^2 - 2x + 2) \cdot 1} \\
&\le \frac{x^2 - x + 1 + 1}{2} + \frac{x^2 - 2x + 2 + 1}{2} = \frac{2x^2 - 3x + 5}{2}.
\end{aligned}
$$

Kết hợp với (3) ta có đẳng thức xảy ra khi thỏa mãn đồng thời

$$
\begin{cases}
x^2 - x + 1 = 1 \\
x^2 - 2x + 2 = 1
\end{cases}
\Leftrightarrow
\begin{cases}
x^2 - x = 0 \\
x^2 - 2x + 1 = 0
\end{cases}
\Rightarrow
\begin{cases}
x = 1 \\
2y = x + 2
\end{cases}
\Leftrightarrow
\begin{cases}
x = 1 \\
y = \dfrac{3}{2}
\end{cases}
\quad (\text{thỏa mãn}).
$$

Vậy hệ phương trình có nghiệm duy nhất $$(x, y) = \left(1;\ \dfrac{3}{2}\right)$$.

*Để kết thúc bài viết, tác giả xin đưa ra một số bài tập áp dụng.*

### Giải các hệ phương trình sau

1. $$\begin{cases} x^3 + 2x + 2 = 8y^3 - 6xy + 4y \\ \sqrt{x^2 - 2y + 2} + 2\sqrt[4]{x^3(5 - 4y)} = 2y^2 - x + 2. \end{cases}$$ *(Toán Tuổi thơ 2 số 195)*

2. $$\begin{cases} x^3 + y^3 = (x^2 + y^2)\sqrt{x^2 - xy + y^2} \\ xy = \sqrt{4x - 3}. \end{cases}$$

3. $$\begin{cases} \sqrt{x} + \sqrt{y} + \sqrt{z} = 1 \\ \dfrac{x^2}{y} + \dfrac{y^2}{z} + \dfrac{z^2}{x} = \sqrt{\dfrac{x^2 + y^2}{2}} + \sqrt{\dfrac{y^2 + z^2}{2}} + \sqrt{\dfrac{z^2 + x^2}{2}}. \end{cases}$$

4. $$\begin{cases} x^2 - y^2 + \sqrt{x} - y + 2 = 0 \\ x + 8y + 4\sqrt{x} - 8\sqrt{y} - 4\sqrt{xy} = 0. \end{cases}$$

5. $$\begin{cases} x^2 + y^2 + 2xy - 3x - 5y + 6 = 2\sqrt{x(2 - y)} \\ \sqrt{x} + x\sqrt{2 - y} = 2. \end{cases}$$
