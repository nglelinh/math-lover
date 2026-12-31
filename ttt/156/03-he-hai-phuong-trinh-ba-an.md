---
layout: ttt_article
title: "Hệ hai phương trình ba ẩn"
slug: "he-hai-phuong-trinh-ba-an"
issue: "156"
month: 2
year: 2016
order: 30
pages: "3–4"
magazine_pages: "3–4"
section: "Học ra sao? Giải toán thế nào?"
author: "Mai Văn Năm (GV. THCS Khánh Hồng, Yên Khánh, Ninh Bình)"
lang: vi
permalink: /ttt/156/he-hai-phuong-trinh-ba-an/
---

Khi giải hệ phương trình nếu số ẩn bằng số phương trình thì ta thường dùng phương pháp cộng hay trừ hai phương trình hoặc dùng phương pháp thế. Nhưng đối với một số bài toán mà số ẩn nhiều hơn số phương trình thì phải có cách giải quyết riêng. Bài viết này chúng tôi xin giới thiệu với các bạn một số phương pháp giải hệ 2 phương trình 3 ẩn.

## 1. Sử dụng điều kiện có nghiệm của phương trình bậc 2

**Ví dụ 1.** Giải hệ phương trình

$$\begin{cases} \dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 5 \\[6pt] \dfrac{2}{xy} - \dfrac{1}{z^2} = 25. \end{cases}$$

**Lời giải.** ĐKXĐ: $$x, y, z \neq 0$$.

Đặt $$\frac{1}{x} = a; \frac{1}{y} = b; \frac{1}{z} = c$$, hệ đã cho trở thành

$$\begin{cases} a + b + c = 5 \\ 2ab - c^2 = 25 \end{cases} \Leftrightarrow \begin{cases} a + b = 5 - c \\[4pt] ab = \dfrac{25 + c^2}{2}. \end{cases} \qquad \text{(I)}$$

Khi đó $$a, b$$ là các nghiệm của phương trình

$$t^2 - (5 - c)t + \frac{c^2 + 25}{2} = 0. \qquad (2)$$

Để phương trình $$(2)$$ có nghiệm thì

$$\Delta \ge 0 \Leftrightarrow (5 - c)^2 - 4 \cdot \frac{c^2 + 25}{2} \ge 0 \Leftrightarrow (c + 5)^2 \le 0 \Leftrightarrow c = -5.$$

Thay $$c = -5$$ vào hệ phương trình (I) ta được

$$\begin{cases} a + b = 10 \\ ab = 25 \end{cases} \Leftrightarrow \begin{cases} a = 5 \\ b = 5. \end{cases}$$

Từ đó ta tìm được $$x = y = \frac{1}{5}; z = -\frac{1}{5}$$.

Vậy hệ đã cho có nghiệm duy nhất $$(x; y; z)$$ là $$\left(\frac{1}{5}; \frac{1}{5}; -\frac{1}{5}\right)$$.

**Ví dụ 2.** Giải hệ phương trình

$$\begin{cases} x^2 + y^2 = 4z - 5 + 2xy \\ x^4 + y^4 = 9z - 5 - 4z^2 - 2x^2y^2. \end{cases}$$

**Lời giải.** Ta biến đổi hệ đã cho về dạng

$$\begin{cases} x^2 + y^2 - 2xy = 4z - 5 \\ x^4 + y^4 + 2x^2y^2 = 9z - 5 - 4z^2 \end{cases} \Leftrightarrow \begin{cases} (x - y)^2 = 4z - 5 \\ (x^2 + y^2)^2 = 9z - 5 - 4z^2. \end{cases} \qquad \text{(II)}$$

Hệ (II) có nghiệm suy ra

$$\begin{cases} 4z - 5 \ge 0 \\ -4z^2 + 9z - 5 \ge 0 \end{cases} \Rightarrow \begin{cases} z \ge \dfrac{5}{4} \\[6pt] 1 \le z \le \dfrac{5}{4} \end{cases} \Rightarrow z = \frac{5}{4}.$$

Thay $$z = \frac{5}{4}$$ vào hệ (II) ta tìm được $$x = y = 0$$.

Thử lại thấy đúng.

Vậy hệ đã cho có nghiệm duy nhất là $$(x; y; z) = \left(0; 0; \frac{5}{4}\right)$$.

**Ví dụ 3.** Giải hệ phương trình

$$\begin{cases} x^2 + y^2 + z^2 + 2xy - zx - zy = 3 \\ x^2 + y^2 + yz - zx - 2xy = -1. \end{cases}$$

**Lời giải.** Biến đổi hệ đã cho về dạng

$$\begin{cases} (x + y)^2 - z(x + y) + z^2 - 3 = 0 \\ (x - y)^2 - z(x - y) + 1 = 0. \end{cases}$$

Đặt $$a = x + y, b = x - y$$, khi đó hệ trên có dạng

$$\begin{cases} a^2 - za + z^2 - 3 = 0 \quad (1) \\ b^2 - zb + 1 = 0 \quad (2). \end{cases} \qquad \text{(III)}$$

Hệ (III) có nghiệm khi và chỉ khi phương trình $$(1)$$ có nghiệm $$a$$ và phương trình $$(2)$$ có nghiệm $$b$$, suy ra

$$\begin{cases} \Delta_1 \ge 0 \\ \Delta_2 \ge 0 \end{cases} \Leftrightarrow \begin{cases} z^2 - 4(z^2 - 3) \ge 0 \\ z^2 - 4 \ge 0 \end{cases} \Leftrightarrow \begin{cases} z^2 \le 4 \\ z^2 \ge 4 \end{cases} \Leftrightarrow z^2 = 4 \Leftrightarrow z = \pm 2.$$

- Với $$z = 2$$, thay vào hệ phương trình (III) ta có $$a = b = 1 \Rightarrow x = 1; y = 0$$.
- Với $$z = -2$$, thay vào hệ phương trình (III) ta có $$a = b = -1 \Rightarrow x = -1; y = 0$$.

Vậy hệ đã cho có hai nghiệm $$(x; y; z)$$ là $$(1; 0; 2); (-1; 0; -2)$$.

## 2. Sử dụng bất đẳng thức

**Ví dụ 4.** Giải hệ phương trình

$$\begin{cases} x^4 + y^4 + z^4 = 125(x + y + z) \quad (1) \\ xyz = 125 \quad (2). \end{cases}$$

**Lời giải.** Áp dụng bất đẳng thức $$a^2 + b^2 + c^2 \ge ab + bc + ca$$, đẳng thức xảy ra khi $$a = b = c$$.

Do đó

$$x^4 + y^4 + z^4 \ge x^2y^2 + y^2z^2 + z^2x^2 \ge xy \cdot yz + yz \cdot zx + zx \cdot xy = xyz(x + y + z) = 125(x + y + z). \qquad (3)$$

Dấu bằng ở $$(3)$$ xảy ra khi $$x = y = z = 5$$.

Vậy hệ đã cho có nghiệm duy nhất $$(x; y; z)$$ là $$(5; 5; 5)$$.

**Ví dụ 5.** Giải hệ phương trình

$$\begin{cases} \sqrt{x + 11} + \sqrt{y + 11} + \sqrt{z + 11} = 12 \\ \sqrt{9 - x} + \sqrt{9 - y} + \sqrt{9 - z} = 6. \end{cases}$$

**Lời giải.** ĐKXĐ: $$-11 \le x \le 9; -11 \le y \le 9; -11 \le z \le 9$$.

Áp dụng bất đẳng thức Bunhiacopxki ta có:

$$\begin{aligned}
12^2 &= \left(1\sqrt{x + 11} + 1\sqrt{y + 11} + 1\sqrt{z + 11}\right)^2 \\
&\le \left(1^2 + 1^2 + 1^2\right)\left[\left(\sqrt{x + 11}\right)^2 + \left(\sqrt{y + 11}\right)^2 + \left(\sqrt{z + 11}\right)^2\right] \\
&= 3(33 + x + y + z)
\end{aligned}$$

$$\Rightarrow x + y + z \ge 15. \qquad (1)$$

Dấu bằng ở $$(1)$$ xảy ra khi

$$\sqrt{x + 11} = \sqrt{y + 11} = \sqrt{z + 11} \Leftrightarrow x = y = z.$$

Tương tự:

$$\begin{aligned}
6^2 &= \left(1\sqrt{9 - x} + 1\sqrt{9 - y} + 1\sqrt{9 - z}\right)^2 \\
&\le \left(1^2 + 1^2 + 1^2\right)\left[\left(\sqrt{9 - x}\right)^2 + \left(\sqrt{9 - y}\right)^2 + \left(\sqrt{9 - z}\right)^2\right] \\
&= 3[27 - (x + y + z)]
\end{aligned}$$

$$\Rightarrow x + y + z \le 15. \qquad (2)$$

Dấu bằng ở $$(2)$$ xảy ra khi

$$\sqrt{9 - x} = \sqrt{9 - y} = \sqrt{9 - z} \Leftrightarrow x = y = z.$$

Từ $$(1)$$ và $$(2)$$ suy ra

$$\begin{cases} x + y + z = 15 \\ x = y = z \end{cases} \Leftrightarrow x = y = z = 5.$$

Vậy hệ có nghiệm duy nhất $$(x; y; z)$$ là $$(5; 5; 5)$$.

**Ví dụ 6.** Tìm các số dương $$x, y, z$$ thỏa mãn

$$\begin{cases} x + y + z = 15 \\ \sqrt{15x + yz} + \sqrt{15y + zx} + \sqrt{15z + xy} = 30. \end{cases}$$

**Lời giải.** Áp dụng bất đẳng thức AM-GM ta có

$$\sqrt{15x + yz} = \sqrt{(x + y + z)x + yz} = \sqrt{(x + y)(x + z)} \le \frac{x + y + x + z}{2} = \frac{2x + y + z}{2}.$$

Tương tự:

$$\sqrt{15y + zx} \le \frac{2y + x + z}{2}, \qquad \sqrt{15z + xy} \le \frac{2z + x + y}{2}.$$

Cộng vế theo vế ba bất đẳng thức trên ta được

$$\sqrt{15x + yz} + \sqrt{15y + zx} + \sqrt{15z + xy} \le 2(x + y + z) = 30.$$

Đẳng thức xảy ra khi $$x = y = z = 5$$.

Vậy hệ đã cho có nghiệm duy nhất $$(x; y; z)$$ là $$(5; 5; 5)$$.

**Ví dụ 7.** Giải hệ phương trình

$$\begin{cases} x + y + z = 0 \\ 8^x + 8^y + 8^z = 2^x + 2^y + 2^z. \end{cases}$$

**Lời giải.** Đặt $$2^x = a, 2^y = b, 2^z = c$$ thì $$a, b, c > 0$$ và $$abc = 2^{x + y + z} = 1$$.

Khi đó ta có

$$\begin{cases} abc = 1 \\ a^3 + b^3 + c^3 = a + b + c. \end{cases}$$

Vì $$a, b, c > 0$$ nên áp dụng bất đẳng thức AM-GM ta có

$$a^3 + 1 + 1 \ge 3\sqrt[3]{a^3} = 3a,$$

$$b^3 + 1 + 1 \ge 3\sqrt[3]{b^3} = 3b,$$

$$c^3 + 1 + 1 \ge 3\sqrt[3]{c^3} = 3c.$$

Cộng theo vế các bất đẳng thức trên ta được

$$a^3 + b^3 + c^3 + 6 \ge 3(a + b + c). \qquad (1)$$

Mặt khác theo bất đẳng thức AM-GM ta có

$$a^3 + b^3 + c^3 \ge 3abc = 3 \cdot 1 = 3 \quad \text{nên} \quad 2(a^3 + b^3 + c^3) \ge 6. \qquad (2)$$

Cộng theo vế của $$(1)$$ và $$(2)$$ suy ra

$$a^3 + b^3 + c^3 \ge a + b + c.$$

Đẳng thức xảy ra khi $$a = b = c = 1$$. Từ đó

$$2^x = 1 \Rightarrow x = 0, \qquad 2^y = 1 \Rightarrow y = 0, \qquad 2^z = 1 \Rightarrow z = 0.$$

Vậy hệ đã cho có nghiệm duy nhất $$(x; y; z)$$ là $$(0; 0; 0)$$.

## Bài tập vận dụng

**Bài 1.** Tìm các số dương $$x, y, z$$ thỏa mãn

$$\begin{cases} x + y^2 + z^3 = 3 \\[4pt] \dfrac{1}{x} + \dfrac{2}{y} + \dfrac{3}{z} = 6. \end{cases}$$

**Bài 2.** Tìm các số dương $$x, y, z$$ thỏa mãn

$$\begin{cases} x^2 + y^2 + z^2 = 3 \\ x + y + z + xy + yz + zx = 6. \end{cases}$$

**Bài 3.** Giải hệ phương trình

$$\begin{cases} x + y + z = 16 \\ \sqrt{x + y} + \sqrt{y + z} + \sqrt{z + x} = 8. \end{cases}$$
