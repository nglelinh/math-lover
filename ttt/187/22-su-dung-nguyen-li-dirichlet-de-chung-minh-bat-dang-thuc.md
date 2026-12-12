---
layout: ttt_article
title: "Sử dụng nguyên lí Dirichlet để chứng minh bất đẳng thức"
slug: "22-su-dung-nguyen-li-dirichlet-de-chung-minh-bat-dang-thuc"
section: "Dành cho các nhà toán học nhỏ"
author: "Nguyễn Minh Sang (GV. THCS Lâm Thao, Lâm Thao, Phú Thọ)"
issue: 187
month: 10
year: 2018
magazine_pages: "22–23"
lang: vi
permalink: /ttt/187/22-su-dung-nguyen-li-dirichlet-de-chung-minh-bat-dang-thuc/
---

Trong nhiều bài toán chứng minh bất đẳng thức nếu biết vận dụng khéo léo nguyên lí Dirichlet sẽ giúp tìm được lời giải của các bài toán bất đẳng thức hay và khó.

**Nguyên lí Dirichlet:**

- Cho $$m$$ con thỏ vào $$n$$ chiếc lồng ($$m > n$$) thì tồn tại ít nhất một chiếc lồng chứa ít nhất $$2$$ con thỏ.
- Trong $$3$$ số thực bất kì $$x, y, z$$ thì có ít nhất $$2$$ số cùng không âm hoặc cùng không dương, do đó tích của hai số đó là số không âm.
- Trong các bài toán nếu ta dự đoán đẳng thức xảy ra khi $$x = y = z = k$$ thì khi đó tồn tại ít nhất hai số có tích không âm, chẳng hạn $$(x - k)(y - k)$$ không âm.

*Sau đây là một số bài tập vận dụng:*

**Bài toán 1.** Cho các số thực dương $$a, b, c$$. Chứng minh rằng

$$a^2 + b^2 + c^2 + 2abc + 1 \ge 2(ab + bc + ca).$$

**Lời giải.** Ta dự đoán đẳng thức xảy ra khi $$a = b = c = 1$$.

Theo nguyên lí Dirichlet thì trong $$3$$ số $$a - 1, b - 1, c - 1$$ tồn tại ít nhất hai số có tích không âm. Không mất tính tổng quát, giả sử

$$(a - 1)(b - 1) \ge 0 \Rightarrow 2c(a - 1)(b - 1) \ge 0 \Leftrightarrow 2abc \ge 2bc + 2ca - 2c.$$

Suy ra

$$a^2 + b^2 + c^2 + 2abc + 1 \ge a^2 + b^2 + c^2 + 2bc + 2ac - 2c + 1$$

$$= (a^2 + b^2) + (c^2 + 1) + 2bc + 2ac - 2c. \quad (1)$$

Áp dụng bất đẳng thức AM-GM ta có

$$(a^2 + b^2) + (c^2 + 1) \ge 2ab + 2c. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$a^2 + b^2 + c^2 + 2abc + 1 \ge 2(ab + bc + ac)$$.

Đẳng thức xảy ra khi $$a = b = c = 1$$.

**Bài toán 2.** Cho các số thực dương $$a, b, c$$. Chứng minh rằng

$$(a^2 + 2)(b^2 + 2)(c^2 + 2) \ge 9(ab + bc + ca).$$

**Lời giải.** Ta dự đoán đẳng thức xảy ra khi $$a = b = c = 1$$.

Theo nguyên lí Dirichlet thì trong $$3$$ số $$a^2 - 1; b^2 - 1; c^2 - 1$$ tồn tại ít nhất hai số có tích không âm. Không mất tổng quát giả sử

$$(a^2 - 1)(b^2 - 1) \ge 0 \Leftrightarrow a^2b^2 - a^2 - b^2 + 1 \ge 0$$

$$\Leftrightarrow a^2b^2 + 2a^2 + 2b^2 + 4 \ge 3a^2 + 3b^2 + 3$$

$$\Leftrightarrow (a^2 + 2)(b^2 + 2) \ge 3(a^2 + b^2 + 1)$$

$$\Leftrightarrow (a^2 + 2)(b^2 + 2)(c^2 + 2) \ge 3(a^2 + b^2 + 1)(1 + 1 + c^2). \quad (1)$$

Áp dụng bất đẳng thức Bunhiacopxki ta có

$$3(a^2 + b^2 + 1)(1 + 1 + c^2) \ge 3(a + b + c)^2. \quad (2)$$

Ta lại có $$(a - b)^2 + (b - c)^2 + (c - a)^2 \ge 0 \Leftrightarrow a^2 + b^2 + c^2 \ge ab + bc + ca \Leftrightarrow (a + b + c)^2 \ge 3(ab + bc + ca)$$. $$(3)$$

Từ $$(2)$$ và $$(3)$$ ta có $$3(a^2 + b^2 + 1)(1 + 1 + c^2) \ge 9(ab + bc + ca)$$. $$(4)$$

Từ $$(1)$$ và $$(4)$$ suy ra $$(a^2 + 2)(b^2 + 2)(c^2 + 2) \ge 9(ab + bc + ca)$$.

Đẳng thức xảy ra khi $$a = b = c = 1$$.

**Bài toán 3.** Cho $$3$$ số thực dương $$a, b, c$$ thỏa mãn $$abc = 1$$. Chứng minh rằng

$$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} + 3 \ge 2(a + b + c).$$

**Lời giải.** Ta dự đoán đẳng thức xảy ra khi $$a = b = c = 1$$. Theo nguyên lí Dirichlet thì trong $$3$$ số $$a - 1; b - 1; c - 1$$ tồn tại ít nhất hai số có tích không âm.

Không mất tính tổng quát, giả sử

$$(a - 1)(b - 1) \ge 0 \Rightarrow ab + 1 \ge a + b \Rightarrow 2ab + 2c + 2 \ge 2(a + b + c). \quad (1)$$

Ta sẽ chứng minh $$\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2} + 3 \ge 2ab + 2c + 2$$.

Thật vậy

$$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} + 3 = \frac{a^2b^2 + b^2c^2 + c^2a^2}{a^2b^2c^2} + 3$$

$$= a^2b^2 + b^2c^2 + c^2a^2 + 3 = (a^2b^2 + 1) + c^2(a^2 + b^2) + 2$$

$$\ge 2ab + 2c^2ab + 2 = 2ab + 2c + 2. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2} + 3 \ge 2(a + b + c)$$.

Đẳng thức xảy ra khi $$a = b = c = 1$$.

**Bài toán 4.** Cho các số thực $$a, b, c$$ không âm thỏa mãn $$a + b + c = 1$$. Chứng minh rằng

$$9abc + 1 \ge 4(ab + bc + ca).$$

**Lời giải.** Ta dự đoán đẳng thức xảy ra khi $$a = b = c = \dfrac{1}{3}$$.

Theo nguyên lí Dirichlet thì trong $$3$$ số $$3a - 1; 3b - 1; 3c - 1$$ tồn tại ít nhất hai số có tích không âm. Không mất tính tổng quát, giả sử

$$(3a - 1)(3b - 1) \ge 0 \Leftrightarrow 9ab - 3a - 3b + 1 \ge 0 \Rightarrow 9abc + 1 \ge 3(ac + bc) - c + 1.$$

Ta sẽ chứng minh $$3(ac + bc) - c + 1 \ge 4(ab + bc + ca)$$. $$(1)$$

Thật vậy $$1 = a + b + c \Rightarrow 1 = (a + b + c)^2 = a^2 + b^2 + c^2 + 2ab + 2bc + 2ca$$.

Suy ra

$$3(ac + bc) - c + 1 = 3(ac + bc) - c + a^2 + b^2 + c^2 + 2ab + 2bc + 2ca$$

$$\Leftrightarrow 3(ac + bc) - c + 1 = a^2 + b^2 - 2ab + 4(ab + bc + ca) + bc + ca + c^2 - c$$

$$\Leftrightarrow 3(ac + bc) - c + 1 = 4(ab + bc + ca) + c(a + b + c) - c + (a - b)^2 \ge 4(ab + bc + ca). \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$9abc + 1 \ge 4(ab + bc + ca)$$.

Đẳng thức xảy ra khi $$a = b = c = \dfrac{1}{3}$$.

**Bài toán 5.** Cho các số thực không âm $$a, b, c$$. Chứng minh rằng

$$2(a^2 + b^2 + c^2) + abc + 8 \ge 5(a + b + c).$$

**Lời giải.** Ta dự đoán đẳng thức xảy ra khi $$a = b = c = 1$$.

Theo nguyên lí Dirichlet thì trong $$3$$ số $$a - 1; b - 1; c - 1$$ tồn tại ít nhất hai số có tích không âm.

Không mất tính tổng quát, giả sử $$(a - 1)(b - 1) \ge 0 \Rightarrow abc \ge bc + ac - c$$.

Do đó $$2(a^2 + b^2 + c^2) + abc + 8 \ge 2(a^2 + b^2 + c^2) + bc + ac - c + 8$$. $$(1)$$

Ta sẽ chứng minh

$$2(a^2 + b^2 + c^2) + bc + ac - c + 8 \ge 5(a + b + c)$$

$$\Leftrightarrow 2(a^2 + b^2 + c^2) + bc + ac + 8 \ge 5(a + b) + 6c. \quad (2)$$

Ta đặt

$$A = 4(a^2 + b^2 + c^2) + 2bc + 2ac + 16 = (b + c)^2 + (a + c)^2 + 3(a^2 + 1) + 3(b^2 + 1) + 2(c^2 + 1) + 8$$

$$= [(b + c)^2 + 4] + [(a + c)^2 + 4] + 3(a^2 + 1) + 3(b^2 + 1) + 2(c^2 + 1).$$

Áp dụng bất đẳng thức AM-GM ta có

$$A \ge 4(b + c) + 4(a + c) + 6a + 6b + 4c = 10a + 10b + 12c$$

$$\Rightarrow 2(a^2 + b^2 + c^2) + bc + ac + 8 \ge 5(a + b) + 6c.$$

Vậy $$(2)$$ được chứng minh.

Từ $$(1)$$ và $$(2)$$ suy ra $$2(a^2 + b^2 + c^2) + abc + 8 \ge 5(a + b + c)$$.

Đẳng thức xảy ra khi $$a = b = c = 1$$.

## Bài tập vận dụng

**Bài 1.** Cho các số thực dương $$a, b, c$$. Chứng minh rằng

$$a^2 + b^2 + c^2 + abc + 4 \ge 2(ab + bc + ca).$$

**Bài 2.** Cho các số thực dương $$a, b, c$$. Chứng minh rằng

$$(a^2 + 4)(b^2 + 4)(c^2 + 4) \ge 36(ab + bc + ca).$$

**Bài 3.** Cho $$3$$ số thực $$a, b, c$$. Chứng minh rằng

$$a^2 + b^2 + c^2 + a^2b^2c^2 + 2 \ge 2(ab + bc + ca).$$
