---
layout: ttt_article
title: "Sử dụng tính chất của hàm số bậc nhất để giải toán"
slug: "29-su-dung-tinh-chat-cua-ham-so-bac-nhat-de-giai-toan"
issue: "204-205"
order: 290
pages: "29–31"
magazine_pages: "29–31"
section: "Dành cho các nhà toán học nhỏ"
author: "Thái Nhật Phượng"
month: 2
year: 2020
lang: vi
permalink: /ttt/204-205/29-su-dung-tinh-chat-cua-ham-so-bac-nhat-de-giai-toan/
---

*(Khánh Hòa)*

*Tính chất của hàm số bậc nhất, đặc biệt là tính chất đồng biến hay nghịch biến được sử dụng để giải nhiều bài toán khá hiệu quả. Chúng ta nhắc lại tính chất quan trọng này.*

## Tính chất của hàm số bậc nhất

Hàm số bậc nhất $$y = ax + b$$ ($$a \ne 0$$) đồng biến trên $$\mathbb{R}$$ nếu $$a > 0$$ và nghịch biến trên $$\mathbb{R}$$ nếu $$a < 0$$.

**Hệ quả:** Xét hàm số $$y = f(x) = ax + b$$ ($$a \ne 0$$), $$\forall x \in [\alpha, \beta]$$.

- Nếu $$f(\alpha) \ge 0$$ và $$f(\beta) \ge 0$$ thì $$f(x) \ge 0$$.
- Nếu $$f(\alpha) \le 0$$ và $$f(\beta) \le 0$$ thì $$f(x) \le 0$$.
- Nếu hàm số $$y = f(x)$$ đồng biến hoặc nghịch biến trên tập xác định $$D$$ mà $$f(\alpha) = f(\beta)$$ với $$\alpha, \beta \in D$$ thì $$\alpha = \beta$$.

## Một số bài toán áp dụng

**Bài toán 1.** Cho hàm số bậc nhất $$y = f(x) = (6m - m^2 - 10)x + m$$ ($$m$$ là hằng số). Hãy so sánh $$f(A)$$ và $$f(B)$$ với

$$A = \sqrt{2016} + \sqrt{2018} + \sqrt{2020}; \quad B = \sqrt{2013} + \sqrt{2015} + \sqrt{2026}.$$

**Lời giải.** Ta có

$$\sqrt{2016} - \sqrt{2013} = \frac{3}{\sqrt{2016} + \sqrt{2013}} > \frac{3}{\sqrt{2020} + \sqrt{2026}};$$

$$\sqrt{2018} - \sqrt{2015} = \frac{3}{\sqrt{2018} + \sqrt{2015}} > \frac{3}{\sqrt{2020} + \sqrt{2026}}.$$

Do đó

$$\sqrt{2016} - \sqrt{2013} + \sqrt{2018} - \sqrt{2015} > \frac{6}{\sqrt{2020} + \sqrt{2026}} = \sqrt{2026} - \sqrt{2020} \Rightarrow A > B.$$

Hàm số bậc nhất $$y = f(x) = (6m - m^2 - 10)x + m$$ có hệ số $$a = 6m - m^2 - 10 = -(m - 3)^2 - 1 < 0$$ nên $$f(x)$$ nghịch biến trên tập $$\mathbb{R}$$.

Từ đó suy ra $$f(A) < f(B)$$.

**Bài toán 2.** Chứng minh với $$m \le -3$$ và $$-3 \le x < \frac{1}{2}$$ thì $$x^2 - 2(m + 2)x + m \le 0$$.

**Lời giải.** Vì $$-3 \le x < \frac{1}{2}$$ nên $$-2x + 1 > 0$$.

Suy ra hàm số bậc nhất $$f(m) = (-2x + 1)m + x^2 - 4x$$ đồng biến.

Do đó $$f(m) \le f(-3) = (-2x + 1)(-3) + x^2 - 4x = (x - 1)(x + 3) \le 0$$ hay $$x^2 - 2(m + 2)x + m \le 0$$ (đpcm).

**Bài toán 3.** Cho $$x, y, z$$ là các số thực không âm thỏa mãn $$x + y + z = 1$$. Chứng minh rằng

$$x^3 + y^3 + z^3 + \frac{15}{4}xyz \ge \frac{1}{4}.$$

**Lời giải.** Bất đẳng thức đã cho tương đương với

$$(x + y)^3 - 3xy(x + y) + z^3 + \frac{15}{4}xyz \ge \frac{1}{4}$$

$$\Leftrightarrow (1 - z)^3 - 3xy(1 - z) + z^3 + \frac{15}{4}xyz \ge \frac{1}{4}$$

$$\Leftrightarrow \left(\frac{9}{4}z - 1\right)xy + z^2 - z + \frac{1}{4} \ge 0.$$

Đặt $$t = xy \Rightarrow 0 \le t \le \left(\frac{x + y}{2}\right)^2 = \left(\frac{1 - z}{2}\right)^2$$.

Xét $$f(t) = \left(\frac{9}{4}z - 1\right)t + z^2 - z + \frac{1}{4}$$.

- Nếu $$z = \frac{4}{9}$$ thì $$f(t) = \left(\frac{4}{9}\right)^2 - \frac{4}{9} + \frac{1}{4} = \frac{1}{324} > 0$$.
- Nếu $$z \ne \frac{4}{9}$$ thì $$f(t)$$ là hàm số bậc nhất có

$$f(0) = \left(z - \frac{1}{2}\right)^2 \ge 0$$

và

$$f\left[\left(\frac{1 - z}{2}\right)^2\right] = \left(\frac{9}{4}z - 1\right)\left(\frac{1 - z}{2}\right)^2 + z^2 - z + \frac{1}{4} = \frac{z}{16}(3z - 1)^2 \ge 0 \quad (\text{Do } z \ge 0).$$

Do đó $$f(t) \ge 0$$ (đpcm).

**Bài toán 4.** Cho $$0 \le x, y, z, t \le 1$$. Chứng minh rằng

$$x + y + z + t + (1 - x)(1 - y)(1 - z)(1 - t) \ge 1.$$

**Lời giải.** Xét hàm số $$f(x) = [1 - (1 - y)(1 - z)(1 - t)]x + y + z + t + (1 - y)(1 - z)(1 - t)$$.

- Nếu $$1 - (1 - y)(1 - z)(1 - t) = 0$$ thì $$f(x) = y + z + t + 1 \ge 1$$.
- Nếu $$1 - (1 - y)(1 - z)(1 - t) \ne 0$$ thì $$f(x)$$ là hàm số bậc nhất có $$f(0) = y + z + t + (1 - y)(1 - z)(1 - t) = 1 + yz + yt + zt(1 - y) \ge 1$$ và $$f(1) = 1 + y + z + t \ge 1$$.

Do đó $$f(x) \ge 1$$ (đpcm).

**Bài toán 5.** Tìm các số $$x, y, z \in [0; 1]$$ thỏa mãn $$x + y + z - (xy + yz + zx) = 1$$.

**Lời giải.** Xét hàm số $$f(x) = (1 - y - z)x + y + z - yz - 1$$.

- Nếu $$1 - y - z = 0$$ thì $$f(x) = -yz \le 0$$.
- Nếu $$1 - y - z \ne 0$$ thì $$f(x)$$ là hàm số bậc nhất có $$f(1) = -yz \le 0$$; $$f(0) = y + z - yz - 1 = -(1 - y)(1 - z) \le 0$$. Do đó $$f(x) \le 0$$.

Đẳng thức xảy ra khi trong ba số $$x, y, z$$ có một số bằng 0, một số bằng 1 và một số tùy ý thuộc $$[0; 1]$$.

Vậy $$(x, y, z) = (0; 1; m)$$ và các hoán vị với $$m \in [0; 1]$$.

**Bài toán 6.** Cho các số thực $$x, y, z$$ không âm thỏa mãn $$x + y + z = 3$$. Tìm giá trị nhỏ nhất của $$A = x^2 + y^2 + z^2 + xyz$$.

**Lời giải.** Ta có

$$A - 4 = (x + y)^2 - 2xy + z^2 + xyz - 4 = (3 - z)^2 - 2xy + z^2 + xyz - 4 = (z - 2)xy + 2z^2 - 6z + 5.$$

Đặt $$t = xy$$, suy ra $$0 \le t \le \left(\frac{x + y}{2}\right)^2 = \left(\frac{3 - z}{2}\right)^2$$.

Xét hàm số $$f(t) = (z - 2)t + 2z^2 - 6z + 5$$.

- Nếu $$z = 2$$ thì $$f(t) = 1 > 0$$.
- Nếu $$z \ne 2$$ thì $$f(t)$$ là hàm số bậc nhất có

$$f(0) = 2z^2 - 6z + 5 = 2\left(z - \frac{3}{2}\right)^2 + \frac{1}{2} > 0;$$

$$f\left[\left(\frac{3 - z}{2}\right)^2\right] = (z - 2)\left(\frac{3 - z}{2}\right)^2 + 2z^2 - 6z + 5 = \frac{1}{4}(z - 1)^2(z + 2) \ge 0 \quad (\text{Do } z \ge 0).$$

Do đó $$f(t) \ge 0 \Rightarrow A \ge 4$$.

Đẳng thức xảy ra khi và chỉ khi $$x = y = z = 1$$.

Vậy $$A_{\min} = 4$$ khi $$x = y = z = 1$$.

**Bài toán 7.** Giải phương trình

$$5x - 2\sqrt{x^2 - 6x + 9} = 5\sqrt{2x + 1} - 2\sqrt{2x + 10 - 6\sqrt{2x + 1}}.$$

**Lời giải.** ĐKXĐ $$x \ge -\frac{1}{2}$$.

Phương trình đã cho tương đương với

$$5x - 2\sqrt{(x - 3)^2} = 5\sqrt{2x + 1} - 2\sqrt{(\sqrt{2x + 1} - 3)^2}$$

$$\Leftrightarrow 5x - 2\lvert x - 3 \rvert = 5\sqrt{2x + 1} - 2\lvert \sqrt{2x + 1} - 3 \rvert.$$

Xét hàm số

$$f(t) = 5t - 2\lvert t - 3 \rvert = \begin{cases} 3t + 6 & (t \ge 3) \\ 7t - 6 & (t < 3). \end{cases}$$

Suy ra $$f(t)$$ là hàm đồng biến và phương trình trên có dạng $$f(x) = f(\sqrt{2x + 1})$$.

Do đó

$$x = \sqrt{2x + 1} \Leftrightarrow \begin{cases} x \ge 0 \\ x^2 - 2x - 1 = 0 \end{cases} \Leftrightarrow x = 1 + \sqrt{2}.$$

Vậy phương trình có nghiệm $$x = 1 + \sqrt{2}$$.

**Bài toán 8.** Giải phương trình

$$\frac{x^2 + 2x - 8}{x^2 - 2x + 3} = (x + 1)(\sqrt{x + 2} - 2).$$

**Lời giải.** ĐKXĐ $$x \ge -2$$.

Phương trình đã cho tương đương với

$$\frac{(x - 2)(x + 4)}{x^2 - 2x + 3} = \frac{(x + 1)(x - 2)}{\sqrt{x + 2} + 2} \Leftrightarrow \left[\begin{array}{l} x = 2 \\ \dfrac{x + 4}{x^2 - 2x + 3} = \dfrac{x + 1}{\sqrt{x + 2} + 2}. \quad (1) \end{array}\right.$$

Từ (1) ta có

$$\begin{aligned}
(x + 4)(\sqrt{x + 2} + 2) &= (x + 1)(x^2 - 2x + 3) \\
\Leftrightarrow (\sqrt{x + 2} + 2)\left((\sqrt{x + 2})^2 + 2\right) &= (x - 1 + 2)\left[(x - 1)^2 + 2\right]. \quad (2)
\end{aligned}$$

Xét hàm số $$f(t) = (t + 2)(t^2 + 2) = t^3 + 2t^2 + 2t + 4$$.

Với $$t_1 < t_2$$ ta có

$$\begin{aligned}
f(t_1) - f(t_2)
&= (t_1^3 - t_2^3) + 2(t_1^2 - t_2^2) + 2(t_1 - t_2) \\
&= (t_1 - t_2)(t_1^2 + t_2^2 + t_1 t_2 + 2t_1 + 2t_2 + 2) \\
&= \frac{1}{2}(t_1 - t_2)\left[t_1^2 + t_2^2 + (t_1^2 + 2t_1 t_2 + t_2^2) + 4(t_1 + t_2) + 4\right] \\
&= \frac{1}{2}(t_1 - t_2)\left[t_1^2 + t_2^2 + (t_1 + t_2 + 2)^2\right] < 0.
\end{aligned}$$

$$\Rightarrow f(t_1) < f(t_2)$$ nên $$f(t)$$ là hàm số đồng biến và phương trình (2) có dạng $$f(\sqrt{x + 2}) = f(x - 1)$$.

Do đó

$$\sqrt{x + 2} = x - 1 \Leftrightarrow \begin{cases} x \ge 1 \\ x^2 - 3x - 1 = 0 \end{cases} \Leftrightarrow x = \frac{3 + \sqrt{13}}{2}.$$

Đối chiếu với điều kiện ta được nghiệm của phương trình đã cho là $$x = 2$$; $$x = \frac{3 + \sqrt{13}}{2}$$.

## Bài tập tự luyện

**Bài 1.** Cho $$y = f(x) = (m^2 - 3m + 9)x - m$$. So sánh $$f\left(\frac{5}{\sqrt{6}} + \frac{6}{\sqrt{7}} + \frac{7}{\sqrt{5}}\right)$$ và $$f(\sqrt{5} + \sqrt{6} + \sqrt{7})$$.

**Bài 2.** Cho $$m \le 1$$; $$x \ge 1$$. Chứng minh rằng $$x^2 - 2(3m - 1)x + m + 3 \ge 0$$.

**Bài 3.** Cho các số thực $$x, y, z$$ không âm thỏa mãn $$x + y + z = 1$$. Chứng minh rằng:

- a) $$5(x^2 + y^2 + z^2) \le 6(x^3 + y^3 + z^3) + 1$$.
- b) $$7(xy + yz + zx) \le 2 + 9xyz$$.
- c) $$x^2 y + y^2 z + z^2 x \le \frac{4}{27}$$.
- d) $$x^2 + y^2 + z^2 + xyz \ge \frac{10}{27}$$.

**Bài 4.** Tìm $$x, y, z \in [0; 2]$$ thỏa mãn $$2(x + y + z) - (xy + yz + zx) = 4$$.

**Bài 5.** Cho $$x, y, z \in [0; 1]$$. Tìm giá trị lớn nhất của biểu thức $$P = x^2(1 - y) + y^2(1 - z) + z^2(1 - x)$$.

**Bài 6.** Giải phương trình

$$3(x - \sqrt{5x - 4}) = \sqrt{x^2 - 2x + 1} - \sqrt{5x - 3 - 2\sqrt{5x - 4}}.$$
