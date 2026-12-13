---
layout: ttt_article
title: "Phương pháp đồng bậc trong chứng minh bất đẳng thức"
issue: "206"
order: 220
pages: "22–24"
section: "Giải toán thế nào?"
author: "Mai Văn Năm (Khánh Hồng, Yên Khánh, Ninh Bình)"
---

*Bất đẳng thức là dạng toán hay và khó, có rất nhiều phương pháp chứng minh bằng cách sử dụng các bất đẳng thức cổ điển như bất đẳng thức Cauchy, Bunyakovsky, Schur, ... Nhưng nếu chú ý đến bậc của các biến trong bất đẳng thức rồi tìm cách cân bằng ta sẽ chứng minh được bài toán không mấy khó khăn.*

*Trước tiên ta đi xét bất đẳng thức Schur.*

Cho $$a, b, c, t$$ là các số thực dương bất kì thì

$$a^t(a - b)(a - c) + b^t(b - c)(b - a) + c^t(c - a)(c - b) \ge 0.$$

**Chứng minh.** Không mất tính tổng quát, giả sử $$a \ge b \ge c > 0$$. Khi đó

$$\begin{aligned}
a^t \ge b^t &\Rightarrow a^t(a - b)(a - c) \ge b^t(a - b)(a - c) \\
&\Rightarrow a^t(a - b)(a - c) + b^t(b - c)(b - a) \\
&\ge b^t(a - b)(a - c) + b^t(b - c)(b - a) \\
&= b^t(a - b)^2 \ge 0.
\end{aligned}$$

Mặt khác $$c^t(c - a)(c - b) \ge 0$$.

Từ đó suy ra

$$a^t(a - b)(a - c) + b^t(b - c)(b - a) + c^t(c - a)(c - b) \ge 0.$$

Đẳng thức xảy ra khi và chỉ khi $$a = b = c$$.

- Nếu $$t = 1$$ ta có

$$a(a - b)(a - c) + b(b - c)(b - a) + c(c - a)(c - b) \ge 0 \quad \text{(I)}.$$

Bất đẳng thức (I) tương đương với

$$a^3 + b^3 + c^3 + 3abc \ge a^2b + ab^2 + b^2c + bc^2 + c^2a + ca^2 \quad \text{(II)}.$$

- Nếu $$t = 2$$ ta có

$$a^2(a - b)(a - c) + b^2(b - c)(b - a) + c^2(c - a)(c - b) \ge 0 \quad \text{(III)}.$$

*Dưới đây là một số bài toán chứng minh bất đẳng thức bằng cách đưa về cùng bậc.*

---

**Bài toán 1.** Với $$a, b, c$$ là các số thực thỏa mãn $$a^2 + b^2 + c^2 = 3$$. Chứng minh rằng

$$a^3(b + c) + b^3(c + a) + c^3(a + b) \le 6. \quad (1)$$

**Lời giải.** Ta thấy các đơn thức trong VT của (1) có bậc là 4, do đó ta đưa VP về bậc 4.

Từ giả thiết ta có $$(a^2 + b^2 + c^2)^2 = 9$$.

Khi đó ta có

$$\begin{aligned}
(1) &\Leftrightarrow 3a^3(b + c) + 3b^3(c + a) + 3c^3(a + b) \le 18 \\
&\Leftrightarrow 3(a^3b + a^3c + b^3a + b^3c + c^3a + c^3b) \le 2(a^2 + b^2 + c^2)^2 \\
&\Leftrightarrow 2(a^4 + b^4 + c^4) + 4(a^2b^2 + b^2c^2 + c^2a^2) - 3(a^3b + a^3c + b^3a + b^3c + c^3a + c^3b) \ge 0. \quad (2)
\end{aligned}$$

Xét

$$\begin{aligned}
a^4 + b^4 + 4a^2b^2 - 3ab(a^2 + b^2) &= (a^2 + b^2)^2 + 2a^2b^2 - 3ab(a^2 + b^2) \\
&= (a^2 + b^2)(a^2 + b^2 - 3ab) + 2a^2b^2 \\
&= (a^2 + b^2)[(a - b)^2 - ab] + 2a^2b^2 \\
&= (a - b)^2(a^2 + b^2) - ab(a^2 + b^2) + 2a^2b^2 \\
&= (a - b)^2(a^2 + b^2) - ab(a - b)^2 \\
&= (a - b)^2(a^2 + b^2 - ab) \ge 0.
\end{aligned}$$

Tương tự

$$b^4 + c^4 + 4b^2c^2 - 3bc(b^2 + c^2) \ge 0; \qquad c^4 + a^4 + 4a^2c^2 - 3ac(a^2 + c^2) \ge 0.$$

Cộng vế với vế các bất đẳng thức trên ta được

$$2(a^4 + b^4 + c^4) + 4(a^2b^2 + b^2c^2 + c^2a^2) - 3(a^3b + a^3c + b^3a + b^3c + c^3a + c^3b) \ge 0.$$

Suy ra (2) đúng. Do đó (1) đúng (đpcm).

---

**Bài toán 2.** Với $$a, b, c$$ là các số thực dương thỏa mãn $$a + b + c = 2$$. Chứng minh rằng

$$a^4 + b^4 + c^4 + abc \ge a^3 + b^3 + c^3. \quad (1)$$

**Lời giải.** Ta thấy bậc của đơn thức trong VT cao nhất là bậc 4. Nên ta đưa các đơn thức ở hai vế về cùng bậc là 4.

Ta có

$$\begin{aligned}
(1) &\Leftrightarrow 2(a^4 + b^4 + c^4) + 2abc \ge 2(a^3 + b^3 + c^3) \\
&\Leftrightarrow 2(a^4 + b^4 + c^4) + (a + b + c)abc \ge (a + b + c)(a^3 + b^3 + c^3) \\
&\Leftrightarrow a^4 + b^4 + c^4 + a^2bc + b^2ca + c^2ab - a^3b - a^3c - b^3a - b^3c - c^3a - c^3b \ge 0 \\
&\Leftrightarrow a^2(a - b)(a - c) + b^2(b - c)(b - a) + c^2(c - a)(c - b) \ge 0 \quad \text{(đúng theo (III)).}
\end{aligned}$$

Suy ra (1) đúng (đpcm).

---

**Bài toán 3.** Cho $$x, y, z$$ là các số dương thỏa mãn $$x + y + z = 3$$. Chứng minh rằng

$$x^3 + y^3 + z^3 + \frac{15}{4}xyz \ge \frac{27}{4}. \quad (1)$$

**Lời giải.** Ta thấy các đơn thức ở VT của (1) có bậc 3 nên ta đưa VP về cùng bậc 3.

Ta có

$$\begin{aligned}
(1) &\Leftrightarrow x^3 + y^3 + z^3 + \frac{15}{4}xyz \ge \frac{(x + y + z)^3}{4} \\
&\Leftrightarrow 4(x^3 + y^3 + z^3) + 15xyz \ge x^3 + y^3 + z^3 + 3(x + y)(y + z)(z + x) \\
&\Leftrightarrow x^3 + y^3 + z^3 + 3xyz \ge x^2y + x^2z + y^2z + y^2x + z^2x + z^2y \quad \text{(đúng theo (II)).}
\end{aligned}$$

Suy ra (1) đúng (đpcm).

---

**Bài toán 4.** Cho $$x, y, z$$ là các số thực không âm thỏa mãn $$x + y + z = 3$$. Chứng minh

$$x^2 + y^2 + z^2 + xyz \ge 4. \quad (1)$$

**Lời giải.** Ta thấy VT của (1) có bậc cao nhất là bậc 3. Do đó ta đưa cả hai vế về bậc 3.

Ta có

$$\begin{aligned}
(1) &\Leftrightarrow 27(x^2 + y^2 + z^2) + 27xyz \ge 4 \cdot 27 \\
&\Leftrightarrow 9(x + y + z)(x^2 + y^2 + z^2) + 27xyz \ge 4(x + y + z)^3 \\
&\Leftrightarrow 5(x^3 + y^3 + z^3) + 3xyz \ge 3(x^2y + x^2z + y^2x + y^2z + z^2x + z^2y). \quad (2)
\end{aligned}$$

Mặt khác theo (II) ta có

$$x^3 + y^3 + z^3 + 3xyz \ge x^2y + x^2z + y^2x + y^2z + z^2x + z^2y.$$

Do đó cần chứng minh

$$\begin{aligned}
4(x^3 + y^3 + z^3) &\ge 2(x^2y + x^2z + y^2x + y^2z + z^2x + z^2y) \\
&\Leftrightarrow (x^3 - x^2y + y^3 - y^2x) + (y^3 - y^2z + z^3 - z^2y) + (z^3 - z^2x + x^3 - x^2z) \ge 0 \\
&\Leftrightarrow (x - y)^2(x + y) + (y - z)^2(y + z) + (z - x)^2(z + x) \ge 0 \quad \text{luôn đúng.}
\end{aligned}$$

Suy ra (2) đúng. Do đó (1) đúng (đpcm).

---

**Bài toán 5.** Cho $$x, y, z$$ là các số thực dương thỏa mãn $$x + y + z = 1$$. Chứng minh

$$xy + yz + zx - 2xyz \le \frac{7}{27}. \quad (1)$$

**Lời giải.** Đưa các đơn thức cả hai vế về bậc 3 ta được

$$\begin{aligned}
(1) &\Leftrightarrow (xy + yz + zx)(x + y + z) - 2xyz \le \frac{7}{27}(x + y + z)^3 \\
&\Leftrightarrow 27(x^2y + x^2z + y^2x + y^2z + z^2x + z^2y) + 27xyz \le 7(x^3 + y^3 + z^3) + 21(x + y)(y + z)(z + x) \\
&\Leftrightarrow 7(x^3 + y^3 + z^3) + 15xyz \ge 6(x^2y + x^2z + y^2x + y^2z + z^2x + z^2y).
\end{aligned}$$

Mặt khác theo (II) ta có

$$x^3 + y^3 + z^3 + 3xyz \ge x^2y + x^2z + y^2x + y^2z + z^2x + z^2y.$$

Do đó cần chứng minh

$$\begin{aligned}
2(x^3 + y^3 + z^3) &\ge x^2y + x^2z + y^2x + y^2z + z^2x + z^2y \\
&\Leftrightarrow (x^3 - x^2y + y^3 - y^2x) + (y^3 - y^2z + z^3 - z^2y) + (z^3 - z^2x + x^3 - x^2z) \ge 0 \\
&\Leftrightarrow (x - y)^2(x + y) + (y - z)^2(y + z) + (z - x)^2(z + x) \ge 0 \quad \text{(luôn đúng).}
\end{aligned}$$

Suy ra (1) đúng (đpcm).

---

**Bài toán 6.** Cho các số dương $$a, b, c$$ thỏa mãn $$a + b + c = 3$$. Chứng minh rằng

$$\frac{a^2}{a + 2b^2} + \frac{b^2}{b + 2c^2} + \frac{c^2}{c + 2a^2} \ge 1. \quad (1)$$

**Lời giải.** Ta có

$$\frac{a^2}{a + 2b^2} + \frac{b^2}{b + 2c^2} + \frac{c^2}{c + 2a^2} = \frac{a^4}{a^3 + 2a^2b^2} + \frac{b^4}{b^3 + 2b^2c^2} + \frac{c^4}{c^3 + 2c^2a^2} \ge \frac{(a^2 + b^2 + c^2)^2}{a^3 + b^3 + c^3 + 2(a^2b^2 + b^2c^2 + c^2a^2)}.$$

Ta sẽ chứng minh

$$(a^2 + b^2 + c^2)^2 \ge a^3 + b^3 + c^3 + 2(a^2b^2 + b^2c^2 + c^2a^2) \Leftrightarrow a^4 + b^4 + c^4 \ge a^3 + b^3 + c^3. \quad (2)$$

Ta thấy các đơn thức ở VT của (2) có bậc 4, nên ta đưa VP về bậc 4.

Do $$a + b + c = 3$$ nên ta có

$$\begin{aligned}
(2) &\Leftrightarrow 3(a^4 + b^4 + c^4) \ge (a + b + c)(a^3 + b^3 + c^3) \\
&\Leftrightarrow 2(a^4 + b^4 + c^4) - (a^3b + a^3c + b^3a + b^3c + c^3a + c^3b) \ge 0.
\end{aligned}$$

Xét $$a^4 - a^3b + b^4 - ab^3 = a^3(a - b) - b^3(a - b) = (a - b)^2(a^2 + ab + b^2) \ge 0$$.

Tương tự

$$b^4 - b^3c + c^4 - bc^3 \ge 0; \qquad c^4 - c^3a + a^4 - ca^3 \ge 0.$$

Cộng vế với vế các bất đẳng thức trên ta được

$$2(a^4 + b^4 + c^4) - (a^3b + a^3c + b^3a + b^3c + c^3a + c^3b) \ge 0.$$

Suy ra (2) đúng. Do đó (1) đúng (đpcm).

---

**Bài toán 7.** Cho các số dương $$a, b, c$$ thỏa mãn $$a^2 + b^2 + c^2 = 3$$. Chứng minh rằng

$$\frac{ab}{c} + \frac{bc}{a} + \frac{ca}{b} \ge 3. \quad (1)$$

**Lời giải.** Ta thấy VT của (1) có bậc 1, còn VP có bậc 0. Do đó ta đưa hai vế về cùng bậc bằng cách bình phương hai vế ta được

$$\begin{aligned}
\frac{a^2b^2}{c^2} + \frac{b^2c^2}{a^2} + \frac{c^2a^2}{b^2} + 2(a^2 + b^2 + c^2) &\ge 9 \\
&\Leftrightarrow \frac{a^2b^2}{c^2} + \frac{b^2c^2}{a^2} + \frac{c^2a^2}{b^2} + 2(a^2 + b^2 + c^2) \ge 3(a^2 + b^2 + c^2) \\
&\Leftrightarrow \frac{a^2b^2}{c^2} + \frac{b^2c^2}{a^2} + \frac{c^2a^2}{b^2} \ge a^2 + b^2 + c^2.
\end{aligned}$$

Ta có

$$\frac{a^2b^2}{c^2} + \frac{b^2c^2}{a^2} \ge 2b^2; \qquad \frac{b^2c^2}{a^2} + \frac{c^2a^2}{b^2} \ge 2c^2; \qquad \frac{a^2b^2}{c^2} + \frac{c^2a^2}{b^2} \ge 2a^2.$$

Cộng vế với vế các bất đẳng thức trên ta được

$$\frac{a^2b^2}{c^2} + \frac{b^2c^2}{a^2} + \frac{c^2a^2}{b^2} \ge a^2 + b^2 + c^2.$$

Suy ra (1) đúng (đpcm).

## Bài tập tự luyện

**Bài 1.** Cho $$x, y, z$$ là các số thực dương thỏa mãn $$x + y + z = 1$$. Chứng minh rằng

$$5(x^2 + y^2 + z^2) \le 6(x^3 + y^3 + z^3) + 1.$$

**Bài 2.** Cho $$a, b, c$$ là các số thực dương thỏa mãn $$a + b + c = 1$$. Chứng minh rằng

$$a^3 + b^3 + c^3 + \frac{15}{4}abc \ge \frac{1}{4}.$$

**Bài 3.** Cho $$a, b, c$$ là các số thực dương thỏa mãn $$a + b + c = 1$$. Chứng minh rằng

$$\frac{a^2}{a + b^2} + \frac{b^2}{b + c^2} + \frac{c^2}{c + a^2} \ge \frac{3}{2}.$$

**Bài 4.** Cho $$x, y, z$$ là các số thực dương thỏa mãn $$x + y + z = 1$$. Chứng minh rằng $$7(xy + yz + zx) \le 2 + 9xyz$$.

**Bài 5.** Cho $$a, b, c$$ là các số thực không âm thỏa mãn $$a^2 + b^2 + c^2 = 3$$. Chứng minh rằng $$a^3 + b^3 + c^3 \ge a + b + c$$.
