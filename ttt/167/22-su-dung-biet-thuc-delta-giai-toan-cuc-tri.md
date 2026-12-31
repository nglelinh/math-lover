---
layout: ttt_article
title: "Sử dụng biệt thức Delta của phương trình bậc hai để giải toán cực trị"
slug: "su-dung-biet-thuc-delta-giai-toan-cuc-tri"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Bùi Mạnh Tùng, Cao Văn Dũng"
issue: 167
month: 1
year: 2017
magazine_pages: "22-23"
lang: vi
permalink: /ttt/167/su-dung-biet-thuc-delta-giai-toan-cuc-tri/
---

*BÙI MẠNH TÙNG (GV. THCS Trưng Vương, Q. Hoàn Kiếm, Hà Nội) — CAO VĂN DŨNG (GV. THPT Tây Hồ, Q. Tây Hồ, Hà Nội)*

*Bài toán cực trị là một trong những dạng toán thường xuất hiện trong các kì thi học sinh giỏi và thi vào THPT. Có rất nhiều phương pháp để giải các bài toán cực trị, trong bài viết này chúng tôi xin giới thiệu cách sử dụng điều kiện nghiệm của phương trình bậc hai để giải một số bài toán cực trị.*

Xét hàm số $$y = f(x) = ax^2 + bx + c$$ ($$a \ne 0$$), với biệt thức $$\Delta = b^2 - 4ac$$.

Ta có:

$$y = f(x) = ax^2 + bx + c = a\left[\left(x + \frac{b}{2a}\right)^2 - \frac{b^2 - 4ac}{4a^2}\right].$$

Suy ra:

$$af(x) = a^2\left(x + \frac{b}{2a}\right)^2 - \frac{\Delta}{4}. \qquad (1)$$

Từ đẳng thức $$(1)$$ ta thấy nếu $$\Delta < 0$$ thì $$af(x) > 0$$ và $$\Delta \ge 0$$ khi và chỉ khi tồn tại $$x$$ để $$f(x) = 0$$.

**Ví dụ 1.** Tìm giá trị nhỏ nhất của $$y = x^2 + 3x - 1$$.

**Lời giải.** Ta có $$x^2 + 3x - 1 - y = 0$$. (1)

Để phương trình $$(1)$$ có nghiệm thì:

$$\Delta = 3^2 - 4(-1 - y) = 13 + 4y \ge 0 \Leftrightarrow y \ge \frac{-13}{4}.$$

Dấu bằng xảy ra khi $$\Delta = 0$$ hay $$x = \frac{-3}{2}$$.

Vậy $$\min y = -\frac{13}{4}$$ khi $$x = \frac{-3}{2}$$.

**Ví dụ 2.** Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $$P = \frac{x^2 + 1}{x^2 - x + 1}$$.

**Lời giải.** Ta có $$x^2 - x + 1 = \left(x - \frac{1}{2}\right)^2 + \frac{3}{4} > 0$$, do đó $$P$$ luôn xác định với mọi $$x$$.

Ta có:

$$P = \frac{x^2 + 1}{x^2 - x + 1} \Leftrightarrow (P - 1)x^2 - Px + P - 1 = 0.$$

- Với $$P = 1$$ thì $$x = 0$$.
- Với $$P \ne 1$$, ta có $$\Delta = P^2 - 4(P - 1)^2 = -3P^2 + 8P - 4$$.

$$\Delta \ge 0 \Leftrightarrow \begin{cases} P \ge \dfrac{2}{3} & (1) \\ P \le 2 & (2) \end{cases}$$

Dấu bằng ở $$(1)$$ xảy ra khi $$x = -1$$. Dấu bằng ở $$(2)$$ xảy ra khi $$x = 1$$.

Vậy $$\min P = \frac{2}{3}$$ khi $$x = -1$$, $$\max P = 2$$ khi $$x = 1$$.

**Ví dụ 3.** Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $$P = \frac{xy}{3y + 1}$$, với $$x, y$$ là các số thực thỏa mãn $$x^2y^2 + 2y + 1 = 0$$. *(Đề thi vào lớp 10 THPT chuyên KHTN Hà Nội năm 2015)*

**Lời giải.** Ta có:

$$x^2y^2 + 2y + 1 = 0 \Leftrightarrow y = \frac{-x^2y^2 - 1}{2}.$$

$$P = \frac{2xy}{3(-x^2y^2 - 1) + 2} = \frac{-2xy}{3x^2y^2 + 1} \Leftrightarrow 3Px^2y^2 + 2xy + P = 0. \qquad (1)$$

- **TH1.** $$P = 0$$ thì $$xy = 0$$.
- **TH2.** $$P \ne 0$$ ta coi $$(1)$$ là phương trình bậc hai với ẩn là $$xy$$, do đó để phương trình có nghiệm thì:

$$\Delta' = 1 - 3P^2 \ge 0 \Leftrightarrow -\frac{1}{\sqrt{3}} \le P \le \frac{1}{\sqrt{3}}.$$

Vậy $$\max P = \frac{1}{\sqrt{3}}$$ khi $$x = \frac{\sqrt{3}}{2}, y = -\frac{2}{3}$$; $$\min P = -\frac{1}{\sqrt{3}}$$ khi $$x = -\frac{\sqrt{3}}{2}, y = -\frac{2}{3}$$.

**Ví dụ 4.** Cho các số thực $$x, y$$. Tìm giá trị nhỏ nhất của biểu thức:

$$P = 5x^2 + y^2 + 4xy - 18x - 12y + 2017.$$

**Lời giải.** Xét $$Q = 5x^2 + 2(2y - 9)x + y^2 - 12y + m$$, với $$m$$ là tham số.

Ta có:

$$\Delta'_x = (2y - 9)^2 - 5(y^2 - 12y + m) = -y^2 + 24y - 144 + 225 - 5m = -(y - 12)^2 + 225 - 5m.$$

Ta sẽ tìm $$m$$ để $$Q \ge 0\ \forall x, y$$, tức là cần có $$\Delta'_x \le 0\ \forall y$$. Điều này xảy ra khi $$m = 45$$.

Suy ra $$P \ge 1972$$. Dấu bằng xảy ra khi $$x = -3, y = 12$$.

Vậy $$\min P = 1972$$ khi $$x = -3, y = 12$$.

**Ví dụ 5.** Cho $$x, y, z$$ là các số thực không âm. Chứng minh rằng:

$$xyz + x^2 + y^2 + z^2 + 5 \ge 3(x + y + z).$$

**Lời giải.** Ta nhận thấy đẳng thức xảy ra khi $$x = y = z = 1$$. Theo nguyên lí Dirichlet, trong ba số $$x, y, z$$ luôn tồn tại hai số cùng không lớn hơn hoặc cùng không nhỏ hơn $$1$$. Không mất tính tổng quát giả sử $$y, z$$ thỏa mãn tính chất đó.

$$\Rightarrow (y - 1)(z - 1) \ge 0 \Leftrightarrow yz \ge y + z - 1 \Rightarrow xyz \ge xy + xz - x.$$

Ta phải chứng minh:

$$f(x) = x^2 + (y + z - 4)x + y^2 + z^2 - 3y - 3z + 5 \ge 0.$$

Mặt khác ta lại có:

$$\Delta = (y + z - 4)^2 - 4(y^2 + z^2 - 3y - 3z + 5) = -(y - z)^2 - 2(y - 1)^2 - 2(z - 1)^2 \le 0$$

$$\Rightarrow 1 \cdot f(x) \ge 0\ \forall x \Rightarrow f(x) \ge 0.$$

Dấu bằng xảy ra khi $$x = y = z = 1$$. Suy ra đpcm.

**Ví dụ 6.** Tìm các số thực $$x, y, z$$ thỏa mãn:

$$\begin{cases} x + y + z = 1 & (1) \\ x^2 + 2y^2 + 3z^2 = 4 & (2) \end{cases}$$

sao cho $$x$$ đạt giá trị lớn nhất.

**Lời giải.** Từ $$(1)$$ suy ra $$z = 1 - x - y$$, thay vào $$(2)$$ và biến đổi ta được:

$$5y^2 + 6(x - 1)y + 4x^2 - 6x - 1 = 0. \qquad (3)$$

Để phương trình $$(3)$$ có nghiệm thì:

$$\Delta' = 9(x - 1)^2 - 20x^2 + 30x + 5 = -11x^2 + 12x + 14 \ge 0 \Leftrightarrow \frac{6 - \sqrt{190}}{11} \le x \le \frac{6 + \sqrt{190}}{11}.$$

Vì $$x$$ đạt giá trị lớn nhất nên:

$$x = \frac{6 + \sqrt{190}}{11} \Rightarrow y = \frac{15 - 3\sqrt{190}}{55};\quad z = \frac{10 - 2\sqrt{190}}{55}.$$

### Bài tập

**Bài 1.** Chứng minh rằng với mọi số thực $$x, y$$ thì $$2x^2 + y^2 - xy - 11x + y + 16 \ge 0$$.

**Bài 2.** Xét hai số thực $$x, y$$ thỏa mãn $$x + y = 1$$. Tìm giá trị lớn nhất, giá trị nhỏ nhất của biểu thức $$P = \frac{2(x^2 + 6xy)}{1 + 2xy + 2y^2}$$.

**Bài 3.** Xét các số thực dương $$x, y$$ thỏa mãn $$x^2y = 1$$. Tìm giá trị lớn nhất, giá trị nhỏ nhất của biểu thức $$P = x\sqrt{x^2 + y^2} + x^2$$.

**Bài 4.** Xét các số thực $$x, y$$ thỏa mãn $$x^2 + y^2 + xy - 6(x + y) + 11 = 0$$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $$P = 2x + y$$.

**Bài 5.** Xét các số thực $$a, b, c$$ thỏa mãn $$a^3 > 36$$ và $$abc = 1$$. Chứng minh rằng:

$$\frac{a^2}{3} + b^2 + c^2 > ab + bc + ca.$$
