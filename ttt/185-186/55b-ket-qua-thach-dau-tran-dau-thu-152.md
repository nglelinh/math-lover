---
layout: ttt_article
title: "Kết quả Trận đấu thứ một trăm năm mươi hai (TTT2 số 180+181)"
issue: "185-186"
section: "Thách đấu"
author: "Nguyễn Việt Hải"
pages: "55"
order: 555
---

**Đề bài.** Tìm nghiệm nguyên không âm của phương trình $$x(8x^2 + 12x + 6) = y(y^4 + y^3 + 1)$$.

**Lời giải.** Phương trình đã cho tương đương với

$$(2x + 1)^3 = (y + 1)(y^4 + 1). \quad (1)$$

Vì $$(2x + 1)^3$$ lẻ nên $$(y + 1)$$, $$(y^4 + 1)$$ lẻ.

a) Xét $$y = 0$$ thì $$a = b = 1;\; x = 0$$ (thỏa mãn đề bài).

b) Xét số chẵn $$y \ge 2$$.

Gọi $$d = (y + 1;\; y^4 + 1)$$ thì $$d$$ là số lẻ.

Vì $$y^4 - 1 = (y^2 + 1)(y - 1)(y + 1)$$ nên

$$d = (y + 1;\; y^4 + 1) = (y + 1;\; y^4 - 1 + 2) = (y + 1;\; 2).$$

Mà $$d$$ lẻ nên $$d = 1$$.

Từ đó và $$(1)$$ suy ra

$$\begin{cases} y^4 + 1 = a^3 \\ y + 1 = b^3 \end{cases} \quad (a, b \in \mathbb{N}^*), \quad (2)$$

trong đó các số lẻ $$a \ge 17;\; b \ge 3$$ và $$(a, b) = 1$$.

Từ $$(2)$$ ta có

$$y^4 = (b^3 - 1)^4 = a^3 - 1 = (a - 1)(a^2 + a + 1). \quad (3)$$

Gọi $$c = (a - 1,\; a^2 + a + 1);\; (c \in \mathbb{N}^*)$$.

Vì $$a^2 + a + 1 = (a - 1)(a + 2) + 3$$ nên

$$c = (a - 1;\; a^2 + a + 1) = (a - 1;\; 3) \Rightarrow c \in \{1;\; 3\}.$$

- **TH1.** $$c = 1$$.

Từ $$(3)$$ có $$(a - 1)(a^2 + a + 1) = (b^3 - 1)^4$$ là số chính phương.

Vì $$(a - 1;\; a^2 + a + 1) = 1$$ và $$a - 1;\; a^2 + a + 1 \in \mathbb{N}^*$$ nên $$a - 1;\; a^2 + a + 1$$ là các số chính phương.

Đặt $$a^2 + a + 1 = k^2$$ ($$k \in \mathbb{N}^*$$) thì

$$(2k)^2 - (2a + 1)^2 = 3 \Rightarrow (2k - 2a - 1)(2k + 2a + 1) = 3.$$

Mà $$k, a \in \mathbb{N}^*,\; a \ge 3$$, suy ra phương trình không có nghiệm nguyên dương.

- **TH2.** $$c = 3$$ là ước của $$a - 1$$.

Từ $$(2)$$ có $$y^4 = a^3 - 1$$ nên $$y \,\vdots\, 3$$.

Do $$y$$ chẵn nên $$b^3 - 1 = y \,\vdots\, 6$$.

Hơn nữa $$y + 1 = b^3$$ là số lẻ và $$b$$ không chia hết cho $$3$$ nên $$b = 6k + 1$$ hoặc $$b = 6k - 1$$.

- Nếu $$b = 6k - 1$$ thì $$y = b^3 - 1 = (6k - 1)^3 - 1$$ không chia hết cho $$6$$ (loại).

Do $$b \ge 3$$, $$b = 6k + 1 \ge 7$$.

Từ $$(2)$$ có

$$a^3 = y^4 + 1 = (b^3 - 1)^4 + 1 = b^{12} - 4b^9 + 6b^6 - 4b^3 + 2. \quad (4)$$

Từ $$(4)$$ dễ thấy số $$(b^4 - 2b)^3 = b^3(b^3 - 2)^3 = b^{12} - 6b^9 + 12b^6 - 8b^3 < a^3$$ với $$b \ge 7$$.

Do đó chỉ có thể xảy ra: $$a^3 = (b^4 - b - n)^3$$ với số nguyên $$n$$ mà $$1 \le n < b$$.

Xét số

$$e = \left[b^4 - (b + n)\right]^3 = b^{12} - 3b^9 - 3b^8 n + 3b^6 + 6b^5 n + 3b^4 n^2 - b^3 - 3b^2 n - 3bn^2 - n^3.$$

Từ đó và $$(4)$$ có

$$e - a^3 = b^9 - 3b^8 n - 3b^6 + 6b^5 n + 3b^4 n^2 + 3b^3 - 3b^2 n - 3bn^2 - n^3 - 2. \quad (5)$$

- Khi $$n = 2k = \frac{b - 1}{3}$$, từ $$(5)$$ ta có

$$\begin{aligned}
e - a^3 &= b^8 - \frac{2}{3}b^6 - \frac{8}{3}b^5 + \frac{1}{3}b^4 + \frac{44}{27}b^3 + \frac{16}{9}b^2 + \frac{4}{9}b - \frac{53}{27} \\
&= b^5\left(b^3 - \frac{2}{3}b - \frac{8}{3}\right) + \frac{1}{3}b^4 + \frac{16}{9}b^2 + \frac{4}{9}b + \frac{1}{27}(44b^3 - 53) > 0 \quad \text{với } b \ge 7.
\end{aligned}$$

- Khi $$n = 2k + 1 = \frac{b + 2}{3}$$, từ $$(5)$$ ta có

$$\begin{aligned}
e - a^3 &= -2b^8 - \frac{2}{3}b^6 + \frac{16}{3}b^5 + \frac{4}{3}b^4 + \frac{44}{27}b^3 - \frac{32}{9}b^2 - \frac{16}{9}b - \frac{62}{27} \\
&= -\frac{2}{3}b^4(3b^4 - 8b + 2) - \frac{2}{9}b^3\left(3b^3 - \frac{22}{3}\right) - \frac{32}{9}b^2 - \frac{16}{9}b - \frac{62}{17} < 0 \quad \text{với } b \ge 7.
\end{aligned}$$

Như vậy với $$b \ge 7$$ thì

$$(b^4 - b - 2k - 1)^3 < a^3 < (b^4 - b - 2k)^3 \Leftrightarrow b^4 - b - 2k - 1 < a < b^4 - b - 2k.$$

Suy ra không tồn tại số nguyên $$a$$ với $$b \ge 7$$.

Tóm lại phương trình ban đầu có nghiệm nguyên không âm duy nhất $$(x; y) = (0; 0)$$.

**Nhận xét.** Đây là bài toán khó nên không có võ sĩ nào giải trọn vẹn.
