---
layout: ttt_article
title: "Hướng dẫn giải Đề thi Toán Balkan (JBMO) 2017"
slug: "08-huong-dan-giai-de-thi-toan-balkan-jbmo-2017"
issue: "195"
month: 5
year: 2019
order: 60
pages: "8"
magazine_pages: "8"
section: "Nhìn ra thế giới"
author: "TS. Đỗ Đức Thành (GV. Trường liên cấp Tiểu học và THCS Ngôi Sao Hà Nội — Sưu tầm và dịch)"
lang: vi
permalink: /ttt/195/08-huong-dan-giai-de-thi-toan-balkan-jbmo-2017/
---

*(Đề đăng trên TTT2 số 194)*

**Bài 1.** Trong $$6$$ số phải có $$2$$ số là bội của $$3$$ nhân với nhau vì nếu không $$2$$ trong $$3$$ số hạng trong đẳng thức sẽ là bội của $$3$$ nhưng số thứ ba lại không.

Gọi $$n$$ và $$n + 3$$ là hai số chia hết cho $$3$$ và $$2$$ trong $$4$$ số còn lại khi chia cho $$3$$ sẽ dư $$1$$, hai số cuối cùng khi chia cho $$3$$ thì dư $$2$$.

Do đó hai tích còn lại chia cho $$3$$ dư $$1$$ hoặc $$2$$ (vì $$1 \cdot 1 = 1; \, 2 \cdot 2 = 4; \, 1 \cdot 2 = 2$$).

Suy ra số hạng $$n(n + 3)$$ phải nằm phía bên phải của đẳng thức.

Khi xét đến tính chẵn lẻ, ta sẽ có $$3$$ số là số lẻ và $$3$$ số là số chẵn.

Một trong hai số $$n$$ hoặc $$n + 3$$ là số chẵn và số còn lại là số lẻ, vậy nên chỉ có $$2$$ trong các số còn lại là số lẻ.

Vì $$n(n + 3)$$ là số chẵn nên hai số lẻ còn lại phải xuất hiện trong các số hạng khác.

Ta có các trường hợp sau:

- **TH1.** Sáu số có dạng: $$n - 2, \, n - 1, \, n, \, n + 1, \, n + 2, \, n + 3$$.

Tích của hai số trong vế phải phải lớn hơn $$n(n + 3)$$, vậy nên chỉ có một khả năng duy nhất đó là:

$$(n - 2)(n - 1) + n(n + 3) = (n + 1)(n + 2).$$

Suy ra $$n = 3$$ và ta có $$1 \cdot 2 + 3 \cdot 6 = 4 \cdot 5$$.

- **TH2.** Sáu số có dạng: $$n - 1, \, n, \, n + 1, \, n + 2, \, n + 3, \, n + 4$$.

Do $$(n + 4)(n - 1) + n(n + 3) = (n + 1)(n + 2)$$ không có nghiệm vậy nên $$n + 4$$ phải ở bên vế phải cùng với một số có khác tính chẵn lẻ $$n - 1$$ hoặc $$n + 1$$.

  - Với $$(n + 2)(n - 1) + n(n + 3) = (n + 1)(n + 4)$$. Suy ra $$n = 3$$. Vậy ta có $$2 \cdot 5 + 3 \cdot 6 = 4 \cdot 7$$.
  - Với $$(n + 2)(n + 1) + n(n + 3) = (n - 1)(n + 4)$$, không có nghiệm.

- **TH3.** Sáu số có dạng: $$n, \, n + 1, \, n + 2, \, n + 3, \, n + 4, \, n + 5$$.

Ta có các khả năng sau:

  - Với $$(n + 1)(n + 2) + n(n + 3) = (n + 4)(n + 5)$$. Suy ra $$n = 6$$ và ta có $$7 \cdot 8 + 6 \cdot 9 = 10 \cdot 11$$.
  - Với $$(n + 2)(n + 5) + n(n + 3) = (n + 1)(n + 4)$$ (vô nghiệm).
  - Với $$(n + 1)(n + 4) + n(n + 3) = (n + 2)(n + 5)$$. Suy ra $$n = 2$$ (không chia hết cho $$3$$).

Vậy bài toán có $$3$$ nghiệm: $$1 \cdot 2 + 3 \cdot 6 = 4 \cdot 5$$, $$2 \cdot 5 + 3 \cdot 6 = 4 \cdot 7$$, $$7 \cdot 8 + 6 \cdot 9 = 10 \cdot 11$$.

**Bài 2.** Do $$x, y, z$$ là các số nguyên dương khác nhau nên bất đẳng thức có tính đối xứng, không mất tính tổng quát ta giả sử rằng $$x \ge y + 1 \ge z + 2$$.

Vậy ta xét hai trường hợp sau:

- **TH1.** $$y \ge z + 2$$. Vì $$x \ge y + 1 \ge z + 3$$ nên suy ra

$$\begin{cases} (x - y)^2 \ge 1 \\ (y - z)^2 \ge 4 \\ (x - z)^2 \ge 9 \end{cases} \Leftrightarrow \begin{cases} x^2 + y^2 \ge 2xy + 1 \\ y^2 + z^2 \ge 2yz + 4 \\ x^2 + z^2 \ge 2xz + 9 \end{cases}$$

$$
\Leftrightarrow \begin{cases}
zx^2 + zy^2 \ge 2xyz + z \\
xy^2 + xz^2 \ge 2xyz + 4x \\
yx^2 + yz^2 \ge 2xyz + 9y
\end{cases}
$$

Cộng ba bất đẳng thức trên theo vế ta được

$$
\begin{aligned}
xy(x + y) + yz(y + z) + zx(z + x) &\ge 6xyz + 4x + 9y + z \\
\Leftrightarrow (x + y + z)(xy + yz + zx - 2) &\ge 9xyz + 2x + 7y - z.
\end{aligned}
$$

Do $$x \ge z + 3$$ nên ta có $$2x + 7y - z \ge 0$$.

Suy ra đpcm.

- **TH2.** $$y = z + 1$$. Vì $$x \ge y + 1 = z + 2$$ nên suy ra $$x \ge z + 2$$, ta thế $$y = z + 1$$ vào trong bất đẳng thức cần chứng minh ta được

$$
\begin{aligned}
(x + z + 1 + z)(x(z + 1) + (z + 1)z + zx - 2) &\ge 9x(z + 1)z \\
\Leftrightarrow (x + 2z + 1)(z^2 + 2zx + z + x - 2) - 9x(z + 1)z &\ge 0 \\
\Leftrightarrow (x - z - 2)(x - z + 1)(2z + 1) &\ge 0.
\end{aligned}
$$

Bất đẳng thức luôn đúng do $$x \ge z + 2$$.

Dấu bằng xảy ra khi $$x = z + 2$$.

Tức là $$(x, y, z) = (k + 2, k + 1, k)$$ và các hoán vị với mọi số nguyên dương $$k$$.

## Bài 3

Gọi $$X'$$ là điểm đối xứng với $$Q$$ qua đường thẳng $$BC$$.

<figure class="ttt-figure"><img src="/public/ttt/195/figures/cont-11-fig1.svg" alt="Hình vẽ Bài 3: Đường tròn ngoại tiếp tam giác ABC tâm O, điểm D và E tạo hình thang cân DBCE, M thuộc BC, X' đối xứng Q qua BC và T đối xứng E qua BC"><figcaption>Hình vẽ minh họa Bài 3: bốn điểm \(Q, X', E, T\) cùng nằm trên một đường tròn và ba điểm \(A, M, X'\) thẳng hàng.</figcaption></figure>

Vì $$\widehat{CBA} = \widehat{CQM} = \widehat{CX'M}$$, $$\widehat{BCA} = \widehat{BQM} = \widehat{BX'M}$$ nên

$$
\widehat{BX'C} = \widehat{BX'M} + \widehat{CX'M} = \widehat{CBA} + \widehat{BCA} = 180^\circ - \widehat{BAC}.
$$

Ta có $$X' \in \Gamma$$ và bởi $$\widehat{AX'B} = \widehat{ACB} = \widehat{MX'B}$$, nên ta có 3 điểm $$A, M, X'$$ thẳng hàng.

Ta lại có

$$
\widehat{DCB} = \widehat{DAB} = 90^\circ - \widehat{ABC} = \widehat{OAC} = \widehat{EAC} = \widehat{EBC}.
$$

Vậy $$DBCE$$ là một hình thang cân.

Vì tứ giác $$BDCT$$ là hình bình hành nên ta có $$MT = MD$$, ba điểm $$M, D, T$$ thẳng hàng và $$BD = CT$$.

Vì tứ giác $$BDEC$$ là hình thang cân nên ta có $$BD = CE$$ và $$ME = MD$$.

Suy ra

$$
\widehat{BTC} = \widehat{BDC} = \widehat{BEC}, \quad CE = BD = CT, \quad ME = MT.
$$

Do đó $$E$$ và $$T$$ đối xứng với nhau qua đường thẳng $$BC$$ và hai điểm $$Q$$ và $$X'$$ cũng đối xứng với nhau qua đường thẳng $$BC$$ nên tứ giác $$QX'ET$$ là hình thang cân.

Suy ra 4 điểm $$Q, X', E, T$$ cùng nằm trên một đường tròn.

Vì $$X' \in \Gamma$$ nên ta có $$X \equiv X'$$.

Vậy 3 điểm $$A, M$$ và $$X$$ thẳng hàng.
