---
layout: ttt_article
title: "Kết quả: Trận đấu thứ hai trăm mười bốn (TTT2 số 264+265)"
issue: "267"
section: "Kết quả Thách đấu"
author: "Võ Quốc Bá Cẩn"
pages: "21–22"
order: 215
month: 4
year: 2025
lang: vi
permalink: /ttt/267/21b-ket-qua-tran-dau-214/
---

**Đề bài.** Tìm tất cả các số nguyên $$x$$, $$y$$ thỏa mãn

$$(x^3 - xy - 1)(y^2 - x - y) + (y^3 - xy - 1)(x^2 - x - y) = 0.$$

**Lời giải.** Xét các cặp số $$(x, y)$$ thỏa mãn yêu cầu. Xét các trường hợp sau:

**Trường hợp 1:** $$(x^2 - x - y)(y^2 - x - y) = 0$$.

Không mất tính tổng quát, giả sử $$y^2 - x - y = 0$$. Khi đó, ta có $$x = y^2 - y$$. Thay vào phương trình đã cho, ta được

$$\left[y^3 - y(y^2 - y) - 1\right]\left[(y^2 - y)^2 - y^2\right] = 0$$

hay

$$y^3(y - 1)(y + 1)(y - 2) = 0,$$

suy ra $$y \in \{-1; 0; 1; 2\}$$. Từ đó, kết hợp với $$x = y^2 - y$$, ta tìm được các cặp số $$(x, y)$$ thỏa mãn trong trường hợp này là $$(2, -1)$$, $$(0, 0)$$, $$(0, 1)$$, $$(2, 2)$$.

**Trường hợp 2:** $$(x^2 - x - y)(y^2 - x - y) \ne 0$$.

Phương trình đã cho có thể được viết lại thành

$$\frac{x^3 - xy - 1}{x^2 - x - y} + \frac{y^3 - xy - 1}{y^2 - x - y} = 0,$$

hay

$$x + y + 2 = \left(x + 1 - \frac{x^3 - xy - 1}{x^2 - x - y}\right) + \left(y + 1 - \frac{y^3 - xy - 1}{y^2 - x - y}\right).$$

Một cách tương đương, ta được

$$x + y + 2 = (1 - x - y)\left(\frac{1}{x^2 - x - y} + \frac{1}{y^2 - x - y}\right). \quad (1)$$

Nếu $$x + y \le -2$$ thì vế trái của phương trình trên có giá trị không dương, còn vế phải có giá trị dương, mâu thuẫn. Do đó $$x + y > -2$$.

Nếu $$\lvert x^2 - x - y \rvert \ge 2$$ và $$\lvert y^2 - x - y \rvert \ge 2$$, ta có

$$\begin{aligned}
\lvert x + y + 2 \rvert &= \lvert 1 - x - y \rvert \left\lvert \frac{1}{x^2 - x - y} + \frac{1}{y^2 - x - y} \right\rvert \\
&\le \lvert 1 - x - y \rvert \left(\frac{1}{\lvert x^2 - x - y \rvert} + \frac{1}{\lvert y^2 - x - y \rvert}\right) \\
&\le \lvert 1 - x - y \rvert \left(\frac{1}{2} + \frac{1}{2}\right) = \lvert x + y - 1 \rvert.
\end{aligned}$$

Suy ra $$(x + y + 2)^2 \le (x + y - 1)^2$$ hay $$x + y \le -\frac{1}{2}$$. Mà $$x + y > -2$$ nên $$x + y = -1$$.

Thay $$y = -x - 1$$ vào phương trình $$(1)$$, ta được

$$1 = 2\left(\frac{1}{x^2 + 1} + \frac{1}{x^2 + 2x + 2}\right)$$

hay $$x(x - 1)(x + 1)(x + 2) = 4$$ (không tồn tại số nguyên $$x$$ thỏa mãn vì vế trái chia hết cho $$3$$, còn vế phải không chia hết cho $$3$$).

Như vậy, trong hai số $$\lvert x^2 - x - y \rvert$$, $$\lvert y^2 - x - y \rvert$$ có một số nhỏ hơn $$2$$. Không mất tính tổng quát, giả sử $$\lvert y^2 - x - y \rvert < 2$$. Thế thì $$y^2 - x - y = -1$$ hoặc $$y^2 - x - y = 1$$ tương ứng với $$x = y^2 - y + 1$$ hoặc $$x = y^2 - y - 1$$.

**Trường hợp 2.1:** $$x = y^2 - y + 1$$. Thay vào phương trình $$(1)$$, ta được

$$y^2 + 3 = -y^2\left(\frac{1}{x^2 - y^2 - 1} - 1\right),$$

suy ra $$3(x^2 - y^2 - 1) = -y^2$$ hay $$3(x - 1)(x + 1) = 2y^2$$.

Suy ra $$3(y^2 - y)(y^2 - y + 2) = 2y^2$$.

Nếu $$y \ne 0$$ thì ta có $$3(y - 1)(y^2 - y + 2) = 2y$$. Do đó $$2y$$ chia hết cho $$y - 1$$ hay $$2$$ chia hết cho $$y - 1$$.

Kết hợp với $$y \ne 0$$, ta tìm được $$y \in \{-1; 2; 3\}$$. Tuy nhiên, khi thử lại vào phương trình, ta đều thấy không thỏa mãn. Như vậy $$y = 0$$, dẫn đến $$x = 1$$ và $$x^2 - x - y = 0$$, mâu thuẫn.

**Trường hợp 2.2:** $$x = y^2 - y - 1$$. Thay vào phương trình $$(1)$$, ta được

$$y^2 + 1 = (2 - y^2)\left(\frac{1}{x^2 - y^2 + 1} + 1\right),$$

từ đó $$(2y^2 - 1)(x^2 - y^2 + 1) = 2 - y^2$$. Suy ra $$2 - y^2$$ chia hết cho $$2y^2 - 1$$, dẫn đến

$$2(2 - y^2) + 2y^2 - 1 = 3$$

chia hết cho $$2y^2 - 1$$. Từ đây ta tìm được $$y \in \{-1; 0; 1\}$$. Một cách tương ứng, ta tìm được $$(x, y)$$ là một trong các cặp số $$(1, -1)$$, $$(-1, 0)$$, $$(-1, 1)$$. Thử lại, ta thấy chỉ có cặp số $$(1, -1)$$ và $$(-1, 1)$$ thỏa mãn.

Vậy các cặp số $$(x, y)$$ cần tìm là $$(1, -1)$$, $$(-1, 1)$$, $$(2, -1)$$, $$(-1, 2)$$, $$(0, 1)$$, $$(1, 0)$$, $$(0, 0)$$, $$(2, 2)$$.

**Nhận xét.** Đây là bài toán khó. Điểm thú vị của bài toán là ở bước dùng bất đẳng thức dấu giá trị tuyệt đối để chặn giá trị của các số. Rất tiếc không có võ sĩ nào giải được bài toán này.
