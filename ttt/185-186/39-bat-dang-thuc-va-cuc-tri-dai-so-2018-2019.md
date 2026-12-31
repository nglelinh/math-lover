---
layout: ttt_article
title: "Bất đẳng thức và cực trị đại số qua kì thi tuyển sinh vào lớp 10 chuyên Toán năm học 2018-2019"
issue: "185-186"
section: "Vượt vũ môn"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
pages: "39–41"
order: 39
---

*Bài viết này chúng tôi xin được giới thiệu cùng bạn đọc một số bài toán bất đẳng thức và cực trị đại số qua kì thi tuyển sinh vào lớp 10 chuyên toán năm học 2018 - 2019.*

## Bài toán 1

Cho ba số dương $$x, y, z$$ thỏa mãn $$x + y + z = 1$$. Chứng minh rằng

$$\sqrt{\frac{xy}{xy + z}} + \sqrt{\frac{yz}{yz + x}} + \sqrt{\frac{zx}{zx + y}} \le \frac{3}{2}.$$

*(Đề thi tuyển sinh vào 10 chuyên toán tỉnh Hà Tĩnh)*

**Hướng dẫn giải.** Áp dụng bất đẳng thức AM-GM cho hai số dương, ta có:

$$\sqrt{\frac{xy}{xy + z}} = \sqrt{\frac{xy}{xy + z(x + y + z)}} = \sqrt{\frac{x}{x + z} \cdot \frac{y}{y + z}} \le \frac{1}{2}\left(\frac{x}{x + z} + \frac{y}{y + z}\right).$$

Vậy

$$\sqrt{\frac{xy}{xy + z}} \le \frac{1}{2}\left(\frac{x}{x + z} + \frac{y}{y + z}\right). \quad (1)$$

Chứng minh tương tự ta có

$$\sqrt{\frac{yz}{yz + x}} \le \frac{1}{2}\left(\frac{y}{x + y} + \frac{z}{x + z}\right), \quad (2)$$

$$\sqrt{\frac{zx}{zx + y}} \le \frac{1}{2}\left(\frac{z}{y + z} + \frac{x}{x + y}\right). \quad (3)$$

Từ $$(1)$$, $$(2)$$ và $$(3)$$ ta có

$$\sqrt{\frac{xy}{xy + z}} + \sqrt{\frac{yz}{yz + x}} + \sqrt{\frac{zx}{zx + y}} \le \frac{3}{2}.$$

**Bình luận.** Đây là một bài toán quen thuộc, từ điều kiện ràng buộc $$x + y + z = 1$$, có được $$xy + z = (x + z)(y + z)$$ để đến lời giải.

## Bài toán 2

Chứng minh rằng $$x^4 - x + \frac{1}{2} > 0$$ với mọi số thực $$x$$.

*(Đề thi tuyển sinh vào 10 chuyên toán TP. Hồ Chí Minh)*

**Hướng dẫn giải.** Ta có

$$x^4 - x + \frac{1}{2} = \left(x^4 - x^2 + \frac{1}{4}\right) + \left(x^2 - x + \frac{1}{4}\right) = \left(x^2 - \frac{1}{2}\right)^2 + \left(x - \frac{1}{2}\right)^2 \ge 0.$$

Đẳng thức xảy ra khi và chỉ khi $$x^2 - \frac{1}{2} = 0$$ và $$x - \frac{1}{2} = 0$$. Suy ra không có giá trị nào của $$x$$ để đẳng thức xảy ra.

Vậy $$x^4 - x + \frac{1}{2} > 0$$ với mọi số thực $$x$$.

**Bình luận.** Bài toán với đánh giá chặt chẽ hơn là: Chứng minh rằng $$x^4 - x + \frac{1}{2} \ge \frac{1}{8}(4 - 3\sqrt[3]{2})$$ với $$x$$ là số thực.

## Bài toán 3

Với $$x, y, z$$ là các số thực dương thay đổi và thỏa mãn $$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = 3$$. Tìm giá trị lớn nhất của biểu thức

$$P = \frac{1}{\sqrt{2x^2 + y^2 + 3}} + \frac{1}{\sqrt{2y^2 + z^2 + 3}} + \frac{1}{\sqrt{2z^2 + x^2 + 3}}.$$

*(Đề thi tuyển sinh vào lớp 10 chuyên toán TP. Hà Nội)*

**Hướng dẫn giải.** Ta có $$2(x - y)^2 \ge 0$$ nên $$9xy \le 4xy + 2x^2 + 2y^2 + xy$$.

Suy ra $$9xy \le (2x + y)(2y + x)$$.

Mà $$x, y > 0$$ nên ta có

$$\frac{1}{2x + y} \le \frac{2y + x}{9xy} \Rightarrow \frac{1}{2x + y} \le \frac{2}{9x} + \frac{1}{9y}. \quad (1)$$

Từ $$(1)$$ và áp dụng bất đẳng thức AM-GM cho hai số dương, ta có

$$\frac{1}{\sqrt{2x^2 + y^2 + 3}} = \frac{1}{\sqrt{2(2x^2 + 1) + y^2 + 1}}$$

$$\le \frac{1}{\sqrt{4x + 2y}} = \frac{\sqrt{6}}{4} \cdot \frac{2}{\sqrt{(2x + y) \cdot 3}} \le \frac{\sqrt{6}}{4}\left(\frac{1}{2x + y} + \frac{1}{3}\right) \le \frac{\sqrt{6}}{4}\left(\frac{2}{9x} + \frac{1}{9y} + \frac{1}{3}\right)$$

$$\Rightarrow \frac{1}{\sqrt{2x^2 + y^2 + 3}} \le \frac{\sqrt{6}}{4}\left(\frac{2}{9x} + \frac{1}{9y} + \frac{1}{3}\right). \quad (2)$$

Tương tự ta có:

$$\frac{1}{\sqrt{2y^2 + z^2 + 3}} \le \frac{\sqrt{6}}{4}\left(\frac{2}{9y} + \frac{1}{9z} + \frac{1}{3}\right), \quad (3)$$

$$\frac{1}{\sqrt{2z^2 + x^2 + 3}} \le \frac{\sqrt{6}}{4}\left(\frac{2}{9z} + \frac{1}{9x} + \frac{1}{3}\right). \quad (4)$$

Từ $$(2)$$; $$(3)$$ và $$(4)$$ ta có

$$P \le \frac{\sqrt{6}}{4}\left(\frac{2}{9x} + \frac{1}{9y} + \frac{1}{3} + \frac{2}{9y} + \frac{1}{9z} + \frac{1}{3} + \frac{2}{9z} + \frac{1}{9x} + \frac{1}{3}\right) = \frac{\sqrt{6}}{2}.$$

Đẳng thức xảy ra khi và chỉ khi $$x = y = z = 1$$.

Vậy giá trị lớn nhất của $$P$$ là $$\frac{\sqrt{6}}{2}$$.

**Bình luận.** Việc nhận ra $$P$$ đạt giá trị lớn nhất khi $$x = y = z = 1$$ kết hợp điều kiện ràng buộc $$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = 3$$ giúp ta có được lời giải.

## Bài toán 4

Chứng minh rằng với $$x, y$$ là các số thực lớn hơn $$2$$ thì

$$\frac{x^2}{y - 2} + \frac{y^2}{x - 2} \ge 16.$$

*(Đề thi tuyển sinh vào lớp 10, THPT chuyên Đại học Sư phạm TP. Hồ Chí Minh)*

**Hướng dẫn giải.** Áp dụng bất đẳng thức AM-GM cho hai số dương, ta có

$$\frac{x^2}{y - 2} + \frac{y^2}{x - 2} = \frac{x^2}{y - 2} + 4(y - 2) + \frac{y^2}{x - 2} + 4(x - 2) - 4y - 4x + 16$$

$$\ge 2\sqrt{\frac{x^2}{y - 2} \cdot 4(y - 2)} + 2\sqrt{\frac{y^2}{x - 2} \cdot 4(x - 2)} - 4y - 4x + 16 = 4x + 4y - 4y - 4x + 16 = 16.$$

## Bài toán 5

Các số thực $$x, y, z$$ không âm thỏa mãn $$x^2 + y^2 + z^2 + x^2 y^2 + y^2 z^2 + z^2 x^2 = 6$$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $$Q = x + y + z$$.

*(Đề thi tuyển sinh vào lớp 10, THPT chuyên Đại học Sư phạm TP. Hồ Chí Minh)*

**Hướng dẫn giải.** Áp dụng bất đẳng thức AM-GM cho hai số không âm ta có

$$Q^2 = (x + y + z)^2 = x^2 + y^2 + z^2 + 2xy + 2xz + 2yz$$

$$\le x^2 + y^2 + z^2 + x^2 y^2 + 1 + x^2 z^2 + 1 + y^2 z^2 + 1 = 6 + 3 = 9.$$

Do đó $$Q \le 3$$.

Đẳng thức xảy ra khi $$x = y = z = 1$$.

Vậy giá trị lớn nhất của $$Q = x + y + z$$ là $$3$$.

Ta có $$6 = x^2 + y^2 + z^2 + x^2 y^2 + y^2 z^2 + z^2 x^2 \ge x^2 + y^2 + x^2 y^2 \ge 2xy + x^2 y^2 \ge xy + x^2 y^2$$.

$$\Rightarrow x^2 y^2 + xy - 6 \le 0 \Rightarrow (xy - 2)(xy + 3) \le 0 \Rightarrow xy - 2 \le 0 \Rightarrow 2xy \ge x^2 y^2.$$

Tương tự ta có $$2yz \ge y^2 z^2$$, $$2zx \ge z^2 x^2$$.

Do đó $$Q^2 = x^2 + y^2 + z^2 + 2xy + 2yz + 2zx \ge x^2 + y^2 + z^2 + x^2 y^2 + y^2 z^2 + z^2 x^2 = 6$$.

Mà $$x, y, z \ge 0$$ nên $$Q = x + y + z \ge 0$$.

Ta có $$Q = x + y + z \ge \sqrt{6}$$.

Đẳng thức xảy ra khi $$x = \sqrt{6}$$, $$y = 0$$, $$z = 0$$.

**Bình luận.** Dự đoán giá trị lớn nhất của $$Q$$ là $$3$$ khi $$x = y = z$$ và giá trị nhỏ nhất của $$Q$$ là $$\sqrt{6}$$ khi $$x = \sqrt{6}$$, $$y = z = 0$$, từ đó biến đổi có được lời giải.

## Bài toán 6

Cho $$x, y, z$$ là các số thực không âm và thỏa mãn $$x + y + z = 1$$. Tìm giá trị nhỏ nhất của biểu thức sau

$$T = (2x + 3y + 4z)(5x + 2y + z).$$

*(Đề thi tuyển sinh vào lớp 10 chuyên toán tỉnh Tây Ninh)*

**Hướng dẫn giải.** Vì $$x, y, z \ge 0$$ và $$x + y + z = 1$$ nên $$9 - y \le 9$$.

Áp dụng bất đẳng thức AM-GM cho hai số không âm, ta có

$$T = \frac{1}{8} \cdot 4(4x + 6y + 8z)(5x + 2y + z) \le \frac{1}{8}(4x + 6y + 8z + 5x + 2y + z)^2$$

$$= \frac{1}{8}\bigl[9(x + y + z) - y\bigr]^2 = \frac{1}{8}(9 - y)^2 \le \frac{1}{8} \cdot 9^2 = \frac{81}{8}.$$

Đẳng thức xảy ra khi

$$\begin{cases} 4x + 6y + 8z = 5x + 2y + z \\ y = 0 \\ x + y + z = 1 \end{cases} \Leftrightarrow \begin{cases} x = \dfrac{7}{8} \\ y = 0 \\ z = \dfrac{1}{8}. \end{cases}$$

Vậy giá trị lớn nhất của $$T$$ là $$\frac{81}{8}$$.

**Bình luận.** Ta “chỉnh số thích hợp” để xuất hiện $$x = y = z$$ và áp dụng bất đẳng thức AM-GM cho hai số không âm, rồi chọn điều kiện $$\lvert 9 - y \rvert$$ lớn nhất.

## Bài toán 7

Cho $$x, y, z$$ là các số thực dương. Chứng minh rằng

$$\frac{x^2}{\sqrt{8x^2 + 3y^2 + 14xy}} + \frac{y^2}{\sqrt{8y^2 + 3z^2 + 14yz}} + \frac{z^2}{\sqrt{8z^2 + 3x^2 + 14xz}} \ge \frac{x + y + z}{5}.$$

*(Đề thi tuyển sinh vào lớp 10 chuyên toán tỉnh Thái Nguyên)*

**Hướng dẫn giải.** Áp dụng bất đẳng thức AM-GM cho hai số dương, ta có

$$\frac{x^2}{\sqrt{8x^2 + 3y^2 + 14xy}} \ge \frac{x^2}{\sqrt{8x^2 + 3y^2 + 14xy + (x - y)^2}}$$

$$= \frac{x^2}{\sqrt{(3x + 2y)^2}} = \frac{x^2}{3x + 2y} = \frac{x^2}{3x + 2y} + \frac{3x + 2y}{25} - \frac{3x + 2y}{25}$$

$$\ge 2\sqrt{\frac{x^2}{3x + 2y} \cdot \frac{3x + 2y}{25}} - \frac{3x + 2y}{25} = \frac{7x - 2y}{25}.$$

Do đó

$$\frac{x^2}{\sqrt{8x^2 + 3y^2 + 14xy}} \ge \frac{7x - 2y}{25}. \quad (1)$$

Tương tự ta có

$$\frac{y^2}{\sqrt{8y^2 + 3z^2 + 14yz}} \ge \frac{7y - 2z}{25}, \quad (2)$$

$$\frac{z^2}{\sqrt{8z^2 + 3x^2 + 14xz}} \ge \frac{7z - 2x}{25}. \quad (3)$$

Từ $$(1)$$; $$(2)$$ và $$(3)$$ ta có

$$\frac{x^2}{\sqrt{8x^2 + 3y^2 + 14xy}} + \frac{y^2}{\sqrt{8y^2 + 3z^2 + 14yz}} + \frac{z^2}{\sqrt{8z^2 + 3x^2 + 14xz}} \ge \frac{x + y + z}{5}.$$

## Bài toán 8

Cho $$a, b$$ là hai số nguyên thỏa mãn $$a^3 + b^3 > 0$$.

a) Chứng minh rằng $$a^3 + b^3 \ge a + b > 0$$.  
b) Chứng minh rằng $$a^3 + b^3 \ge a^2 + b^2$$.

*(Đề thi tuyển sinh vào lớp 10 chuyên toán, trường PTNK, ĐHQG TP. Hồ Chí Minh)*

**Hướng dẫn giải.** a) Ta có $$a^3 + b^3 > 0 \Rightarrow a^3 > -b^3 \Rightarrow a^3 > (-b)^3 \Rightarrow a > -b \Rightarrow a + b > 0$$.

Mà

$$a^2 - ab + b^2 = \left(a - \frac{b}{2}\right)^2 + \frac{3b^2}{4} \ge 0.$$

Đẳng thức xảy ra $$\Leftrightarrow a = b = 0$$.

Do đó $$a + b = 0$$ (mâu thuẫn với $$a + b > 0$$).

Suy ra $$a^2 - ab + b^2 > 0$$.

Mà $$a, b \in \mathbb{Z}$$. Do đó $$a^2 - ab + b^2 \ge 1$$.

Ta có $$(a + b)(a^2 - ab + b^2) \ge (a + b) \cdot 1 \Rightarrow a^3 + b^3 \ge a + b > 0$$.

b) Ta có $$a + b > 0 \Rightarrow a, b$$ không đồng thời âm $$\Rightarrow ab \le 0$$ hoặc $$a, b > 0$$.

- Nếu $$ab \le 0$$ thì $$a^2 - ab + b^2 \ge a^2 + b^2$$. Mà $$a + b \ge 1$$ nên $$a^3 + b^3 = (a + b)(a^2 - ab + b^2) \ge a^2 - ab + b^2 \ge a^2 + b^2$$.
- Nếu $$a, b > 0$$ thì $$a \ge 1$$, $$b \ge 1$$ (vì $$a, b \in \mathbb{Z}$$). Do đó $$a^3 \ge a^2$$, $$b^3 \ge b^2$$. Suy ra $$a^3 + b^3 \ge a^2 + b^2$$.

Vậy $$a^3 + b^3 \ge a^2 + b^2$$.

**Bình luận.** Đây là bài toán bất đẳng thức với các biến là các số nguyên, chú ý rằng với số nguyên $$x > 0$$ thì $$x \ge 1$$.
