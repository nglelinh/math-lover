---
layout: ttt_article
title: "Một số phương pháp tính giá trị biểu thức có điều kiện"
issue: "209-210"
month: 9
year: 2020
lang: vi
section: "Giải toán thế nào?"
author: "ThS. Trần Thị Thái Hòa (Khoa Sư phạm, Đại học Hà Tĩnh)"
pages: "38-39"
order: 380
slug: "38-mot-so-phuong-phap-tinh-gia-tri-bieu-thuc-co-dieu-kien"
permalink: /ttt/209-210/38-mot-so-phuong-phap-tinh-gia-tri-bieu-thuc-co-dieu-kien/
---

*Biểu thức có điều kiện là biểu thức đại số trong đó giá trị của các biến số bị ràng buộc bởi một hoặc nhiều điều kiện nào đó. Bằng cách dựa vào phép biến đổi đại số, đặt ẩn phụ, phương pháp hệ số bất định, sử dụng các tính chất của hàm số, đánh giá biểu thức đại số... chúng ta chuyển biểu thức có điều kiện ban đầu về một biểu thức đơn giản và dễ dàng tính toán hơn. Dưới đây là một số phương pháp giải các bài toán tính giá trị biểu thức có điều kiện.*

### 1. Phương pháp biến đổi đại số

**Bài toán 1.** Cho các số thực $$x, y, z$$ khác $$0$$ thỏa mãn $$x^3 + y^3 + z^3 = 3xyz$$. Tính giá trị biểu thức

$$A = \left(1 + \dfrac{x}{y}\right)\left(1 + \dfrac{y}{z}\right)\left(1 + \dfrac{z}{x}\right).$$

**Lời giải.** Ta có

$$\begin{aligned}
x^3 + y^3 + z^3 = 3xyz &\Leftrightarrow (x + y)^3 + z^3 - 3xy(x + y) - 3xyz = 0 \\
&\Leftrightarrow (x + y + z)(x^2 + 2xy + y^2 - xz - yz + z^2) - 3xy(x + y + z) = 0 \\
&\Leftrightarrow (x + y + z)(x^2 + y^2 + z^2 - xy - yz - zx) = 0 \\
&\Leftrightarrow x + y + z = 0 \quad \text{hoặc} \quad x^2 + y^2 + z^2 - xy - yz - zx = 0.
\end{aligned}$$

- Với $$x + y + z = 0$$ suy ra $$x + y = -z$$, $$y + z = -x$$, $$z + x = -y$$.

Khi đó

$$A = \left(1 + \dfrac{x}{y}\right)\left(1 + \dfrac{y}{z}\right)\left(1 + \dfrac{z}{x}\right) = \dfrac{(x + y)(y + z)(z + x)}{xyz} = \dfrac{-xyz}{xyz} = -1.$$

- Với $$x^2 + y^2 + z^2 - xy - yz - zx = 0$$

$$\Leftrightarrow 2x^2 + 2y^2 + 2z^2 - 2xy - 2yz - 2zx = 0 \Leftrightarrow (x - y)^2 + (y - z)^2 + (z - x)^2 = 0 \Leftrightarrow x = y = z.$$

Khi đó

$$A = \left(1 + \dfrac{x}{y}\right)\left(1 + \dfrac{y}{z}\right)\left(1 + \dfrac{z}{x}\right) = \dfrac{(x + y)(y + z)(z + x)}{xyz} = \dfrac{2x \cdot 2y \cdot 2z}{xyz} = 8.$$

**Bài toán 2.** Cho các số thực $$x, y$$ thỏa mãn

$$(\sqrt{x^2 + 1} + x)(\sqrt{y^2 + 4} + y) = 2.$$

Tính giá trị biểu thức $$B = 2x + y$$.

**Lời giải.** Ta có

$$\begin{aligned}
(\sqrt{x^2 + 1} + x)(\sqrt{y^2 + 4} + y) = 2 &\Leftrightarrow (\sqrt{x^2 + 1} + x)(\sqrt{y^2 + 4} + y)(\sqrt{y^2 + 4} - y) = 2(\sqrt{y^2 + 4} - y) \\
&\Leftrightarrow 2\sqrt{x^2 + 1} + 2x = \sqrt{y^2 + 4} - y. \quad (1)
\end{aligned}$$

Tương tự

$$(\sqrt{x^2 + 1} + x)(\sqrt{y^2 + 4} + y) = 2 \Leftrightarrow \sqrt{y^2 + 4} + y = 2\sqrt{x^2 + 1} - 2x. \quad (2)$$

Cộng vế với vế $$(1)$$ và $$(2)$$ ta được

$$2x + y = -y - 2x \Leftrightarrow 2x + y = 0.$$

Vậy $$B = 2x + y = 0$$.

### 2. Phương pháp đặt ẩn phụ

**Bài toán 3.** Với $$a, b, c$$ là các số thực thỏa mãn $$(3a + 3b + 3c)^3 = 24 + (3a + b - c)^3 + (3b + c - a)^3 + (3c + a - b)^3$$. Tính giá trị của biểu thức $$C = (a + 2b)(b + 2c)(c + 2a)$$.

*(Đề tuyển sinh vào 10, chuyên KHTN năm học 2015 - 2016)*

**Lời giải.** Đặt $$x = 3a + b - c$$, $$y = 3b + c - a$$, $$z = 3c + a - b$$.

Từ giả thiết ta có

$$\begin{aligned}
(x + y + z)^3 = 24 + x^3 + y^3 + z^3 &\Leftrightarrow (x + y + z)^3 = 24 + (x + y + z)^3 - 3(x + y)(y + z)(z + x) \\
&\Leftrightarrow 24 - 3(x + y)(y + z)(z + x) = 0 \\
&\Leftrightarrow (x + y)(y + z)(z + x) = 8 \\
&\Leftrightarrow (2a + 4b)(2b + 4c)(2c + 4a) = 8 \\
&\Leftrightarrow (a + 2b)(b + 2c)(c + 2a) = 1.
\end{aligned}$$

Vậy $$C = (a + 2b)(b + 2c)(c + 2a) = 1$$.

### 3. Phương pháp hệ số bất định

**Bài toán 4.** Cho các số thực $$x, y, z$$ thỏa mãn

$$\begin{cases} x^2 + y^2 = z^2 \\ 3x^2 = 2 + 5z^2. \end{cases}$$

Tính giá trị biểu thức $$D = 7x^2 + y^2 - 11z^2$$.

**Lời giải.** Ta có

$$\begin{cases} x^2 + y^2 = z^2 \\ 3x^2 = 2 + 5z^2 \end{cases} \Leftrightarrow \begin{cases} x^2 + y^2 - z^2 = 0 \\ 3x^2 - 5z^2 = 2. \end{cases}$$

Ta tìm các số thực $$a, b$$ thỏa mãn

$$a(x^2 + y^2 - z^2) + b(3x^2 - 5z^2) = 7x^2 + y^2 - 11z^2$$

$$\Leftrightarrow (a + 3b)x^2 + ay^2 - (a + 5b)z^2 = 7x^2 + y^2 - 11z^2$$

$$\Rightarrow \begin{cases} a + 3b = 7 \\ a = 1 \\ a + 5b = 11 \end{cases} \Rightarrow \begin{cases} a = 1 \\ b = 2. \end{cases}$$

Vậy $$D = 1 \cdot 0 + 2 \cdot 2 = 4$$.

### 4. Sử dụng tính chất của hàm số

**Bài toán 5.** Cho $$f(x) = \dfrac{x^3}{1 - 3x + 3x^2}$$. Hãy tính giá trị của biểu thức

$$E = f\left(\dfrac{1}{2012}\right) + f\left(\dfrac{2}{2012}\right) + \dots + f\left(\dfrac{2010}{2012}\right) + f\left(\dfrac{2011}{2012}\right).$$

*(Đề thi HSG tỉnh Vĩnh Phúc năm học 2014 - 2015)*

**Lời giải.** Với $$a + b = 1$$, ta chứng minh hàm số đã cho có tính chất $$f(a) + f(b) = 1$$.

Thật vậy, ta có

$$f(x) = \dfrac{x^3}{1 - 3x + 3x^2} = \dfrac{x^3}{x^3 + (1 - x)^3}.$$

Do đó $$f(a) = \dfrac{a^3}{a^3 + (1 - a)^3} \Rightarrow f(b) = f(1 - a) = \dfrac{(1 - a)^3}{(1 - a)^3 + a^3}$$

$$\Rightarrow f(a) + f(b) = \dfrac{a^3}{a^3 + (1 - a)^3} + \dfrac{(1 - a)^3}{a^3 + (1 - a)^3} = 1.$$

Từ đó ta có

$$\begin{aligned}
E &= \left[f\left(\dfrac{1}{2012}\right) + f\left(\dfrac{2011}{2012}\right)\right] + \left[f\left(\dfrac{2}{2012}\right) + f\left(\dfrac{2010}{2012}\right)\right] + \dots + \left[f\left(\dfrac{1005}{2012}\right) + f\left(\dfrac{1007}{2012}\right)\right] + f\left(\dfrac{1006}{2012}\right) \\
&= 1005 + f\left(\dfrac{1}{2}\right) = 1005 + \dfrac{1}{2} = 1005,5.
\end{aligned}$$

### 5. Phương pháp đánh giá

**Bài toán 6.** Cho các số thực $$a, b, c$$ thỏa mãn điều kiện $$a^5 + b^5 + c^5 = a^2 + b^2 + c^2 = 1$$. Tính giá trị biểu thức $$S = a^{2012} + b^{2013} + c^{2014}$$.

*(Đề thi chọn HSG tỉnh Hà Tĩnh năm học 2013 - 2014)*

**Lời giải.** Từ $$a^5 + b^5 + c^5 = a^2 + b^2 + c^2$$

$$\Leftrightarrow a^2(a^3 - 1) + b^2(b^3 - 1) + c^2(c^3 - 1) = 0. \quad (*)$$

Mặt khác $$a^2 + b^2 + c^2 = 1$$ nên $$1 - a^2 = b^2 + c^2 \ge 0 \Rightarrow -1 \le a \le 1 \Rightarrow a^3 - 1 \le 0$$.

Tương tự ta cũng có $$b^3 - 1 \le 0$$, $$c^3 - 1 \le 0$$.

Kết hợp $$(*)$$ suy ra

$$a^2(a^3 - 1) = b^2(b^3 - 1) = c^2(c^3 - 1) = 0.$$

Từ đó trong ba số $$a, b, c$$ có hai số bằng $$0$$ và một số bằng $$1$$.

Do đó $$S = a^{2012} + b^{2013} + c^{2014} = 1$$.

### Bài tập vận dụng

**Bài 1.** Cho các số thực $$a, b, c$$ thỏa mãn $$a + b + c = 2018$$ và $$\dfrac{1}{b + c} + \dfrac{1}{c + a} + \dfrac{1}{a + b} = \dfrac{2017}{2018}$$. Tính giá trị biểu thức

$$P = \dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b}.$$

*(Đề thi HSG TP Hà Nội năm học 2017 - 2018)*

**Bài 2.** Cho $$x, y$$ là các số thực sao cho $$\dfrac{2}{x} - \dfrac{1}{y} = \dfrac{1}{2x + y}$$. Tính giá trị của biểu thức $$A = \dfrac{x^2}{y^2} + \dfrac{y^2}{x^2}$$.

*(Đề thi HSG TP. Hồ Chí Minh năm học 2018 - 2019)*
