---
layout: ttt_article
title: "Phân tích đa thức thành nhân tử bằng phương pháp đặt ẩn phụ"
slug: "13-phan-tich-da-thuc-thanh-nhan-tu-doi-bien"
section: "Giải toán thế nào?"
author: "Nguyễn Anh Tuấn (GV. THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)"
issue: 187
month: 10
year: 2018
magazine_pages: "12–14"
lang: vi
permalink: /ttt/187/13-phan-tich-da-thuc-thanh-nhan-tu-doi-bien/
---

*Phân tích đa thức thành nhân tử là một trong những kĩ năng cần thiết nhất với học sinh bậc trung học cơ sở. Trong chương trình sách giáo khoa lớp 8, học sinh được làm quen với các phương pháp phân tích đa thức thành nhân tử: Đặt nhân tử chung, dùng hằng đẳng thức, nhóm hạng tử và phối hợp nhiều phương pháp. Bài viết này chúng tôi xin giới thiệu phương pháp phân tích đa thức thành nhân tử bằng cách đặt ẩn phụ. Chúng ta xét một số ví dụ minh họa.*

**Ví dụ 1.** Phân tích các đa thức sau thành nhân tử

a) $$A = ab(a - b) + bc(b - c) + ca(c - a);$$

b) $$B = (a - b)^3 + (b - c)^3 + (c - a)^3;$$

c) $$C = a(b - c)^3 + b(c - a)^3 + c(a - b)^3;$$

d) $$D = (a - b)^5 + (b - c)^5 + (c - a)^5.$$

**Lời giải.** Đặt $$x = a - b$$; $$y = b - c$$ thì $$x + y = a - c$$.

a) Ta có

$$\begin{aligned}
A &= abx + bcy - ca(x + y) = ax(b - c) - cy(a - b) \\
&= axy - cxy = xy(a - c) \\
&= (a - b)(b - c)(a - c).
\end{aligned}$$

b) Ta có

$$\begin{aligned}
B &= x^3 + y^3 - (x + y)^3 \\
&= x^3 + y^3 - x^3 - 3xy(x + y) - y^3 \\
&= -3xy(x + y) = 3(a - b)(b - c)(c - a).
\end{aligned}$$

c) Ta có

$$\begin{aligned}
C &= ay^3 - b(x + y)^3 + cx^3 \\
&= ay^3 - b\left[x^3 + y^3 + 3xy(x + y)\right] + cx^3 \\
&= y^3(a - b) - x^3(b - c) - 3bxy(x + y) \\
&= xy^3 - x^3y - 3bxy(x + y) \\
&= xy(y^2 - x^2) - 3bxy(x + y) \\
&= xy(x + y)(y - x - 3b) \\
&= xy(x + y)(b - c - a + b - 3b) \\
&= -xy(x + y)(a + b + c) \\
&= (a - b)(b - c)(c - a)(a + b + c).
\end{aligned}$$

d) Ta có

$$\begin{aligned}
(x + y)^5 &= (x + y)(x + y)^4 \\
&= (x + y)(x^2 + 2xy + y^2)^2 \\
&= (x + y)(x^4 + 4x^2y^2 + y^4 + 4x^3y + 4xy^3 + 2x^2y^2) \\
&= (x + y)(x^4 + y^4) + (x + y)(4x^3y + 6x^2y^2 + 4xy^3) \\
&= x^5 + y^5 + xy(x^3 + y^3) + xy(x + y)(4x^2 + 6xy + 4y^2) \\
&= x^5 + y^5 + xy(x + y)(5x^2 + 5xy + 5y^2) \\
&= x^5 + y^5 + 5xy(x + y)(x^2 + xy + y^2).
\end{aligned}$$

Do đó

$$\begin{aligned}
D &= x^5 + y^5 - (x + y)^5 = x^5 + y^5 - \left[x^5 + y^5 + 5xy(x + y)(x^2 + xy + y^2)\right] \\
&= -5xy(x + y)(x^2 + xy + y^2) \\
&= 5(a - b)(b - c)(c - a)\left[(a - b)^2 + (a - b)(b - c) + (b - c)^2\right] \\
&= 5(a - b)(b - c)(c - a)(a^2 + b^2 + c^2 - ab - bc - ca).
\end{aligned}$$

**Ví dụ 2.** Phân tích các đa thức sau thành nhân tử

a) $$A = a(b^3 - c^3) + b(c^3 - a^3) + c(a^3 - b^3);$$

b) $$B = a^3(b^2 - c^2) + b^3(c^2 - a^2) + c^3(a^2 - b^2).$$

**Lời giải.**

a) Đặt $$x = a^3 - b^3$$; $$y = b^3 - c^3$$ thì $$x + y = a^3 - c^3$$, khi đó ta có

$$
\begin{aligned}
A &= ay - b(x + y) + cx = y(a - b) - x(b - c) \\
&= (b^3 - c^3)(a - b) - (a^3 - b^3)(b - c) \\
&= (b - c)(a - b)(b^2 + bc + c^2 - a^2 - ab - b^2) \\
&= (b - c)(a - b)(bc - ab + c^2 - a^2) \\
&= (b - c)(a - b)(c - a)(a + b + c).
\end{aligned}
$$

b) Đặt $$x = a^2 - b^2$$; $$y = b^2 - c^2$$ thì $$x + y = a^2 - c^2$$, khi đó ta có

$$
\begin{aligned}
B &= a^3y - b^3(x + y) + c^3x \\
&= y(a^3 - b^3) - x(b^3 - c^3) \\
&= (b^2 - c^2)(a^3 - b^3) - (a^2 - b^2)(b^3 - c^3) \\
&= (b - c)(a - b)\left[(b + c)(a^2 + ab + b^2) - (a + b)(b^2 + bc + c^2)\right].
\end{aligned}
$$

Ta có

$$
\begin{aligned}
&(b + c)(a^2 + ab + b^2) - (a + b)(b^2 + bc + c^2) \\
&= b(a^2 + ab + b^2 - b^2 - bc - c^2) + (a^2c + abc + b^2c - ab^2 - abc - ac^2) \\
&= b(a - c)(a + b + c) + \left[ac(a - c) - b^2(a - c)\right] \\
&= (a - c)(ab + b^2 + bc + ac - b^2) \\
&= (a - c)(ab + bc + ac).
\end{aligned}
$$

Suy ra

$$
B = (a - b)(b - c)(a - c)(ab + bc + ac).
$$

**Ví dụ 3.** Phân tích các đa thức sau thành nhân tử

a) $$A = (a + b + c)^3 - a^3 - b^3 - c^3;$$

b) $$B = x(x + 2y)^3 - y(y + 2x)^3;$$

c) $$C = x^4 + (x + y)^4 + y^4;$$

d) $$D = a^4 + b^4 + c^4 - 2(a^2b^2 + b^2c^2 + c^2a^2).$$

**Lời giải.**

a) Đặt $$m = a + b + c$$, ta có

$$
\begin{aligned}
A &= m^3 - a^3 - (b^3 + c^3) \\
&= (m - a)(m^2 + ma + a^2) - (b + c)(b^2 - bc + c^2) \\
&= (b + c)(m^2 + ma + a^2 - b^2 + bc - c^2) \\
&= (b + c)\left[(m^2 - b^2) + (a^2 - c^2) + (ma + bc)\right] \\
&= (b + c)\left[(m - b)(m + b) + (a - c)(a + c) + (a + b)(a + c)\right] \\
&= (b + c)(a + c)(m + b + a - c + a + b) \\
&= 3(b + c)(a + c)(a + b).
\end{aligned}
$$

b) Đặt $$m = x + y$$, ta có

$$
\begin{aligned}
B &= x(m + y)^3 - y(m + x)^3 \\
&= x\left[m^3 + 3my(m + y) + y^3\right] - y\left[m^3 + 3mx(m + x) + x^3\right] \\
&= m^3(x - y) - xy(x^2 - y^2) - 3mxy(m + x - m - y) \\
&= (x - y)\left(m^3 - xy(x + y) - 3mxy\right) \\
&= m(x - y)(m^2 - 4xy) \\
&= m(x - y)\left((x + y)^2 - 4xy\right) \\
&= m(x - y)^3 = (x + y)(x - y)^3.
\end{aligned}
$$

c) Đặt $$m = x + y$$, ta có

$$
\begin{aligned}
C &= (m - y)^4 + m^4 + y^4 \\
&= m^4 - 4m^3y + 6m^2y^2 - 4my^3 + y^4 + m^4 + y^4 \\
&= 2(m^4 + 2m^2y^2 + y^4) - 4my(m^2 + y^2) + 2m^2y^2 \\
&= 2(m^2 + y^2 - my)^2 \\
&= 2\left[(x + y)^2 + y^2 - (x + y)y\right]^2 = 2(x^2 + xy + y^2)^2.
\end{aligned}
$$

d) Đặt $$m = a^2 + b^2 + c^2$$, ta có

$$
\begin{aligned}
D &= (a^2 + b^2 + c^2)^2 - 4(a^2b^2 + b^2c^2 + c^2a^2) \\
&= m^2 - 4\left[b^2(a^2 + c^2) + c^2a^2\right] \\
&= m^2 - 4\left[b^2(m - b^2) + c^2a^2\right] \\
&= (m - 2b^2)^2 - (2ca)^2 \\
&= (m - 2b^2 - 2ca)(m - 2b^2 + 2ca) \\
&= (a^2 + b^2 + c^2 - 2b^2 - 2ca)(a^2 + b^2 + c^2 - 2b^2 + 2ca) \\
&= \left[(a - c)^2 - b^2\right]\left[(a + c)^2 - b^2\right] \\
&= (a - c - b)(a - c + b)(a + c - b)(a + c + b).
\end{aligned}
$$

**Ví dụ 4.** Phân tích các đa thức sau thành nhân tử

a) $$A = a(b + c - a)^2 + b(c + a - b)^2 + c(a + b - c)^2 + (b + c - a)(c + a - b)(a + b - c);$$

b) $$B = (a + b + c)^3 - (a + b - c)^3 - (b + c - a)^3 - (c + a - b)^3;$$

c) $$C = ab(a + b) + bc(b + c) + ca(c + a) - a^3 - b^3 - c^3 - 2abc.$$

**Lời giải.**

a) Đặt $$m = x + y + z$$ và

$$
\begin{cases}
a + b - c = z \\
b + c - a = x \\
c + a - b = y
\end{cases}
\Rightarrow
\begin{cases}
2a = y + z \\
2b = z + x \\
2c = x + y,
\end{cases}
$$

khi đó ta có

$$
\begin{aligned}
2A &= (y + z)x^2 + (x + z)y^2 + (y + x)z^2 + 2xyz \\
&= xy(x + y) + yz(y + z) + zx(z + x) + 2xyz \\
&= xy(m - z) + yz(m - x) + zx(m - y) + 2xyz \\
&= m(xy + yz + zx) - xyz \\
&= (x + y)(y + z)(z + x) = 2c \cdot 2a \cdot 2b.
\end{aligned}
$$

Suy ra $$A = 4abc$$.

b) Đặt $$a + b - c = z$$; $$b + c - a = x$$; $$c + a - b = y$$. Suy ra $$x + y + z = a + b + c$$, ta có

$$
\begin{aligned}
B &= (x + y + z)^3 - x^3 - y^3 - z^3 \\
&= 3(x + y)(y + z)(z + x) \\
&= 3 \cdot 2c \cdot 2a \cdot 2b = 24abc.
\end{aligned}
$$

c) Đặt

$$
\begin{cases}
a + b - c = z \\
b + c - a = x \\
c + a - b = y
\end{cases}
\Rightarrow
\begin{cases}
2a = y + z \\
2b = z + x \\
2c = x + y.
\end{cases}
$$

Ta có

$$
\begin{aligned}
4C &= 4a^2(b + c - a) + 4b^2(c + a - b) + 4c^2(a + b - c) - 8abc \\
&= (y + z)^2 x + (z + x)^2 y + (x + y)^2 z - (x + y)(y + z)(z + x) \\
&= xy(x + y) + yz(y + z) + zx(z + x) - (x + y)(y + z)(z + x) + 6xyz \\
&= xy(x + y) + yz(x + y) + zx(x + y) + z^2(x + y) - (x + y)(y + z)(z + x) + 4xyz \\
&= (x + y)(xy + yz + zx + z^2) - (x + y)(y + z)(z + x) + 4xyz \\
&= (x + y)(y + z)(z + x) - (x + y)(y + z)(z + x) + 4xyz = 4xyz.
\end{aligned}
$$

$$\Rightarrow C = xyz = (b + c - a)(c + a - b)(a + b - c).$$

## Bài tập vận dụng

**Bài 1.** Phân tích các đa thức sau thành nhân tử

a) $$ab(a + b) + bc(b + c) + ca(c + a) + 2abc;$$

b) $$a(b^2 - c^2) + b(c^2 - a^2) + c(a^2 - b^2);$$

c) $$a^3(b - c) + b^3(c - a) + c^3(a - b);$$

d) $$a^4(b - c) + b^4(c - a) + c^4(a - b);$$

e) $$a(b - c)^3 + b(c - a)^3 + c(a - b)^3;$$

g) $$a^2b^2(a - b) + b^2c^2(b - c) + c^2a^2(c - a);$$

h) $$(a + b + c)^3 - 4(a^3 + b^3 + c^3) - 12abc;$$

i) $$a(b^2 + c^2) + b(c^2 + a^2) + c(a^2 + b^2) + 2abc;$$

j) $$a(b - c)^2 + b(c - a)^2 + c(a - b)^2 - a^3 - b^3 - c^3 + 4abc.$$
