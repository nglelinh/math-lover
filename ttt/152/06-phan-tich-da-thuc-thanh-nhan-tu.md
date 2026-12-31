---
layout: ttt_article
title: "Phân tích đa thức thành nhân tử"
slug: "06-phan-tich-da-thuc-thanh-nhan-tu"
section: "Ôn tập cùng bạn"
author: "ThS. Phùng Kim Dung (Tổ trưởng tổ toán trường THPT Hà Nội - Amsterdam, Hà Nội)"
issue: 152
month: 10
year: 2015
magazine_pages: "6"
lang: vi
permalink: /ttt/152/06-phan-tich-da-thuc-thanh-nhan-tu/
---

*Các phương pháp phân tích đa thức thành nhân tử thường xuyên được sử dụng:*

- Phương pháp đặt nhân tử chung.
- Phương pháp dùng hằng đẳng thức.
- Phương pháp nhóm hạng tử.
- Phương pháp tách hoặc thêm bớt các hạng tử.
- Phương pháp đổi biến số.
- Phương pháp hệ số bất định.

*Sau đây chúng ta sẽ xét một ví dụ mà ta có thể sử dụng các phương pháp ở trên.*

**Ví dụ.** Phân tích đa thức thành nhân tử

$$x^4 + (x + y)^4 + y^4.$$

**Lời giải.**

**Cách 1.** Ta có

$$\begin{aligned}
x^4 + (x + y)^4 + y^4 &= 2x^4 + 4x^3y + 6x^2y^2 + 4xy^3 + 2y^4 \\
&= 2\left[(x^4 + 2x^2y^2 + y^4) + 2xy(x^2 + y^2) + x^2y^2\right] \\
&= 2\left[(x^2 + y^2)^2 + 2(x^2 + y^2)xy + x^2y^2\right] \\
&= 2(x^2 + y^2 + xy)^2.
\end{aligned}$$

**Cách 2.** Ta có

$$\begin{aligned}
x^4 + (x + y)^4 + y^4 &= 2x^4 + 4x^3y + 6x^2y^2 + 4xy^3 + 2y^4 \\
&= 2(x^4 + 2x^3y + 3x^2y^2 + 2xy^3 + y^4) \\
&= 2\left[x^4 + x^2(2xy + 2y^2) + (x^2y^2 + 2xy^3 + y^4)\right] \\
&= 2\left[(x^2)^2 + 2x^2(xy + y^2) + (xy + y^2)^2\right] \\
&= 2(x^2 + xy + y^2)^2.
\end{aligned}$$

**Cách 3.** Ta có

$$\begin{aligned}
x^4 + (x + y)^4 + y^4 &= (x^4 + y^4 + 2x^2y^2) + (x + y)^4 - 2x^2y^2 \\
&= \left[(x^2 + y^2)^2 - x^2y^2\right] + \left[(x + y)^4 - x^2y^2\right] \\
&= \left[(x^2 + y^2)^2 - x^2y^2\right] + \left[(x + y)^2 - xy\right]\left[(x + y)^2 + xy\right] \\
&= (x^2 + y^2 - xy)(x^2 + y^2 + xy) + (x^2 + y^2 + xy)(x^2 + y^2 + 3xy) \\
&= (x^2 + y^2 + xy)(x^2 + y^2 - xy + x^2 + y^2 + 3xy) \\
&= 2(x^2 + y^2 + xy)^2.
\end{aligned}$$

**Cách 4.** Ta có

$$x^4 + (x + y)^4 + y^4 = 2(x^4 + y^4 + x^2y^2 + 2x^3y + 2xy^3 + 2x^2y^2) = 2(x^2 + y^2 + xy)^2.$$

**Cách 5.** Xét $$xy \ne 0$$, ta có

$$x^4 + (x + y)^4 + y^4 = 2(x^4 + 2x^3y + 3x^2y^2 + 2xy^3 + y^4) = 2x^2y^2\left(\dfrac{x^2}{y^2} + 2\dfrac{x}{y} + 3 + 2\dfrac{y}{x} + \dfrac{y^2}{x^2}\right).$$

Đặt $$t = \dfrac{x}{y} + \dfrac{y}{x} \Rightarrow \dfrac{x^2}{y^2} + \dfrac{y^2}{x^2} = t^2 - 2$$.

Do đó

$$\begin{aligned}
x^4 + (x + y)^4 + y^4 &= 2x^2y^2(t^2 - 2 + 3 - 2t) \\
&= 2x^2y^2(t^2 + 2t + 1) = 2x^2y^2(t + 1)^2 \\
&= 2(xy)^2\left(\dfrac{x}{y} + \dfrac{y}{x} + 1\right)^2 = 2(x^2 + y^2 + xy)^2.
\end{aligned}$$

Với $$x = 0$$ hoặc $$y = 0$$ thì ta vẫn có $$x^4 + (x + y)^4 + y^4 = 2(x^2 + y^2 + xy)^2$$.

**Cách 6.** Đặt $$x = ky$$. Ta có

$$\begin{aligned}
x^4 + (x + y)^4 + y^4 &= (y + ky)^4 + (ky)^4 + y^4 \\
&= y^4(k + 1)^4 + y^4(k^4 + 1) = y^4\left[(k + 1)^4 + k^4 + 1\right] \\
&= y^4(2k^4 + 4k^3 + 6k^2 + 4k + 2) \\
&= 2y^4(k^4 + k^2 + 1 + 2k^3 + 2k^2 + 2k) \\
&= 2y^4(k^2 + k + 1)^2 = 2(y^2k^2 + y^2k + y^2)^2 \\
&= 2(x^2 + y^2 + xy)^2.
\end{aligned}$$

**Cách 7.** Đặt $$x + y = a$$, $$xy = b$$, ta có

$$\begin{aligned}
x^4 + (x + y)^4 + y^4 &= x^4 + y^4 + (x + y)^4 \\
&= (a^2 - 2b)^2 - 2b^2 + a^4 = 2(a^4 - 2a^2b + b^2) \\
&= (a^2 - b)^2 = \left[(x + y)^2 - xy\right]^2 = (x^2 + y^2 + xy)^2.
\end{aligned}$$

**Cách 8.** Dùng phương pháp hệ số bất định.

*Phân tích*

$$x^4 + (x + y)^4 + y^4 = 2x^4 + 4x^3y + 6x^2y^2 + 4xy^3 + 2y^4 = 2(x^4 + 2x^3y + 3x^2y^2 + 2xy^3 + y^4).$$

Ta dự đoán kết quả là

$$2(x^2 + axy + y^2)(x^2 + bxy + y^2) = 2\left[x^4 + 2(a + b)x^3y + (ab + 2)x^2y^2 + 2(a + b)xy^3 + y^4\right].$$

Suy ra $$ab + 2 = 3$$, $$a + b = 2$$. Do đó $$a = b = 1$$.

Từ đó ta có lời giải giống với cách 4.
