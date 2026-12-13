---
layout: ttt_article
title: "Từ đẳng thức đến bất đẳng thức"
issue: "272-273"
section: "Chuyên đề"
author: "Hoàng Đức Hùng (Trường Đại học KHTN, ĐHQG Hà Nội) & Dương Thị Thoa (Trường Trung học Vinschool Smart City, Hà Nội)"
pages: "19–20"
order: 190
month: 11
year: 2025
lang: vi
permalink: /ttt/272-273/19-tu-dang-thuc-den-bat-dang-thuc/
---

**HOÀNG ĐỨC HÙNG** *(Trường Đại học KHTN, ĐHQG Hà Nội)*  
**DƯƠNG THỊ THOA** *(Trường Trung học Vinschool Smart City, Hà Nội)*

*Bất đẳng thức là một phần quan trọng và thú vị, thường góp mặt trong các kì thi học sinh giỏi toán cấp THCS. Trong bài viết này, chúng ta sẽ khởi đầu từ một đẳng thức cơ bản, từ đó xây dựng và phát triển các kỹ năng cần thiết để giải quyết hiệu quả các bài toán bất đẳng thức được tạo nên từ đẳng thức.*

**Đẳng thức:** Với $$a$$, $$b$$, $$k$$ là các số thực, ta luôn có

$$
(a^2 + k)(b^2 + k) = (k + 1)\left[\dfrac{1}{2}(a + b)^2 + k - 1\right] + \dfrac{1}{2}\left[(k - 1)(a - b)^2 + 2(ab - 1)^2\right].
$$

**Bài toán 1.** Cho $$a$$, $$b$$, $$k$$ là các số thực và $$k \ge 1$$. Chứng minh rằng

$$
(a^2 + k)(b^2 + k) \ge (k + 1)\left[\dfrac{1}{2}(a + b)^2 + k - 1\right].
$$

**Lời giải.** Với $$k \ge 1$$ thì $$(k - 1)(a - b)^2 + 2(ab - 1)^2 \ge 0$$.

Do đó từ đẳng thức mở đầu ta suy ra

$$
(a^2 + k)(b^2 + k) \ge (k + 1)\left[\dfrac{1}{2}(a + b)^2 + k - 1\right].
$$

Dấu đẳng thức xảy ra khi $$a = b = \pm 1$$ hoặc $$k = 1$$, $$ab = 1$$.

**Bài toán 2.** Cho $$a$$, $$b$$, $$c$$ là các số thực thỏa mãn $$a + b + c = 3$$. Chứng minh rằng $$(a^2 + 8)(b^2 + 8)(c^2 + 8) \ge 729$$.

**Lời giải.** Với $$k = 8$$ theo bài toán 1, ta được

$$
(a^2 + 8)(b^2 + 8) \ge 9\left[\dfrac{1}{2}(a + b)^2 + 7\right].
$$

Do đó

$$
\begin{aligned}
(a^2 + 8)(b^2 + 8)(c^2 + 8) &\ge 9\left[\dfrac{1}{2}(a + b)^2 + 7\right](c^2 + 8) \\
&= \dfrac{9}{2}\left[(a + b)^2 + 2 + 12\right](2 + c^2 + 6) \\
&\ge \dfrac{9}{2}\left(\sqrt{2}\lvert a + b \rvert + \sqrt{2}\lvert c \rvert + 6\sqrt{2}\right)^2 \\
&= 9\left(\lvert a + b \rvert + \lvert c \rvert + 6\right)^2 \ge 9(a + b + c + 6)^2 = 729.
\end{aligned}
$$

Dấu đẳng thức xảy ra khi $$a = b = c = 1$$.

**Bài toán 3.** Cho $$a$$, $$b$$, $$c$$ là các số thực. Chứng minh rằng

$$
\dfrac{a + b + c}{(4a^2 + 5)(4b^2 + 5)(4c^2 + 5)} \le \dfrac{1}{144}.
$$

**Lời giải.** Ta chứng minh $$(4a^2 + 5)(4b^2 + 5)(4c^2 + 5) \ge 144(a + b + c)$$.

Đặt $$x = 2a$$, $$y = 2b$$, $$z = 2c$$ và với $$k = 5$$ theo bài toán 1, ta được

$$
\begin{aligned}
(4a^2 + 5)(4b^2 + 5)(4c^2 + 5) &= (x^2 + 5)(y^2 + 5)(z^2 + 5) \\
&\ge 6\left[\dfrac{1}{2}(x + y)^2 + 4\right](z^2 + 5) \\
&= 3\left[(x + y)^2 + 2 + 6\right](2 + z^2 + 3) \\
&\ge 3\left(\sqrt{2}\lvert x + y \rvert + \sqrt{2}\lvert z \rvert + 3\sqrt{2}\right)^2 \\
&\ge 6(x + y + z + 3)^2 \ge 72(x + y + z) = 144(a + b + c).
\end{aligned}
$$

Dấu đẳng thức xảy ra khi $$x = y = z = 1 \Rightarrow a = b = c = \dfrac{1}{2}$$.

**Bài toán 4.** Cho $$a$$, $$b$$, $$c$$, $$d$$ là các số thực. Chứng minh rằng

$$
\dfrac{a + b + c + d}{(9a^2 + 7)(9b^2 + 7)(9c^2 + 7)(9d^2 + 7)} \le \dfrac{1}{3072}.
$$

**Lời giải.** Ta chứng minh $$(9a^2 + 7)(9b^2 + 7)(9c^2 + 7)(9d^2 + 7) \ge 3072(a + b + c + d)$$.

Đặt $$x = 3a$$, $$y = 3b$$, $$z = 3c$$, $$t = 3d$$ và với $$k = 7$$ theo bài toán 1, ta được

$$
\begin{aligned}
(9a^2 + 7)(9b^2 + 7)(9c^2 + 7)(9d^2 + 7) &= (x^2 + 7)(y^2 + 7)(z^2 + 7)(t^2 + 7) \\
&\ge 8\left[\dfrac{1}{2}(x + y)^2 + 6\right] \cdot 8\left[\dfrac{1}{2}(z + t)^2 + 6\right] \\
&= 16\left[(x + y)^2 + 4 + 8\right]\left[4 + (z + t)^2 + 8\right] \\
&\ge 16\left(2\lvert x + y \rvert + 2\lvert z + t \rvert + 8\right)^2 \\
&\ge 64(x + y + z + t + 4)^2 \\
&\ge 1024(x + y + z + t) = 3072(a + b + c + d).
\end{aligned}
$$

Dấu đẳng thức xảy ra khi $$x = y = z = t = 1 \Rightarrow a = b = c = d = \dfrac{1}{3}$$.

**Bài toán 5.** Cho $$a$$, $$b$$, $$c$$ là các số thực thỏa mãn $$a^2 + b^2 + c^2 = 3$$. Chứng minh rằng

$$
(a^{10} - a^8 + 3)(b^{10} - b^8 + 3)(c^{10} - c^8 + 3) \ge 27.
$$

**Lời giải.** Dễ chứng minh được $$a^2(a^6 - 1)(a^2 - 1) \ge 0$$ với mọi số thực $$a$$.

Do đó $$a^{10} - a^8 - a^4 + a^2 \ge 0$$, suy ra

$$
a^{10} - a^8 + 3 \ge a^4 - a^2 + 3 = \dfrac{1}{2}(a^2 - 1)^2 + \dfrac{1}{2}(a^4 + 5) \ge \dfrac{1}{2}(a^4 + 5).
$$

Tương tự, ta cũng có $$b^{10} - b^8 + 3 \ge \dfrac{1}{2}(b^4 + 5)$$, $$c^{10} - c^8 + 3 \ge \dfrac{1}{2}(c^4 + 5)$$.

Suy ra

$$
\begin{aligned}
(a^{10} - a^8 + 3)(b^{10} - b^8 + 3)(c^{10} - c^8 + 3) &\ge \dfrac{1}{8}(a^4 + 5)(b^4 + 5)(c^4 + 5) \\
&= \dfrac{1}{8}(x^2 + 5)(y^2 + 5)(z^2 + 5) \\
&\ge \dfrac{1}{8} \cdot 72(x + y + z) = 9(a^2 + b^2 + c^2) = 27
\end{aligned}
$$

theo bài toán 3 và với $$x = a^2$$, $$y = b^2$$, $$z = c^2$$.

Dấu đẳng thức xảy ra khi $$a^2 = b^2 = c^2 = 1$$.

**Nhận xét.** Tương tự lời giải bài toán 5, ta có thể chứng minh bài toán tổng quát sau: Cho $$a$$, $$b$$, $$c$$ là các số thực thỏa mãn $$a^{2n} + b^{2n} + c^{2n} = 3$$ với $$n$$ là số nguyên dương. Chứng minh rằng

$$
(a^{4n+2} - a^{2n+2} + 3)(b^{4n+2} - b^{2n+2} + 3)(c^{4n+2} - c^{2n+2} + 3) \ge 27.
$$

Việc chứng minh bài toán này xin dành cho bạn đọc.
