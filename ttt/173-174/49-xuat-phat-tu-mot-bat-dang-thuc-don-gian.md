---
layout: ttt_article
title: "Xuất phát từ một bất đẳng thức đơn giản"
slug: xuat-phat-tu-mot-bat-dang-thuc-don-gian
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Cao Minh Quang (GV. THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: "173-174"
month: 9
year: 2017
order: 490
pages: "49-50"
magazine_pages: "49-50"
lang: vi
permalink: /ttt/173-174/xuat-phat-tu-mot-bat-dang-thuc-don-gian/
---

Ta có bất đẳng thức quen thuộc:

$$x^2 + y^2 + z^2 \ge xy + yz + zx. \qquad (1)$$

$$3(x^2 + y^2 + z^2) \ge (x + y + z)^2 \ge 3(xy + yz + zx). \qquad (2)$$

- Nếu thay $$(x, y, z)$$ bởi $$(ab, bc, ca)$$ vào $$(1)$$ và $$(2)$$ thì ta có:

$$a^2b^2 + b^2c^2 + c^2a^2 \ge abc(a + b + c). \qquad (3)$$

$$(ab + bc + ca)^2 \ge 3abc(a + b + c). \qquad (4)$$

- Nếu thay $$(x, y, z)$$ bởi $$\left(\frac{ab}{c}, \frac{bc}{a}, \frac{ca}{b}\right)$$ vào $$(1)$$ và $$(2)$$ thì ta có:

$$\frac{a^2b^2}{c^2} + \frac{b^2c^2}{a^2} + \frac{c^2a^2}{b^2} \ge a^2 + b^2 + c^2. \qquad (5)$$

$$\left(\frac{ab}{c} + \frac{bc}{a} + \frac{ca}{b}\right)^2 \ge 3(a^2 + b^2 + c^2). \qquad (6)$$

Ta lại có:

$$3(a^2 + b^2 + c^2) \ge (a + b + c)^2. \qquad (7)$$

Từ $$(6)$$ và $$(7)$$ suy ra:

$$\frac{ab}{c} + \frac{bc}{a} + \frac{ca}{b} \ge a + b + c. \qquad (8)$$

*Nhận xét. Nếu chúng ta biết sử dụng linh hoạt các bất đẳng thức trên thì sẽ giải được rất nhiều bài toán bất đẳng thức hay và khó. Sau đây là một số bài tập minh họa.*

**Bài toán 1.** Cho các số thực dương $$a, b, c$$. Chứng minh rằng

$$(a + b + c)^2 \ge 3(a\sqrt{bc} + b\sqrt{ca} + c\sqrt{ab}).$$

**Lời giải.** Áp dụng $$(1)$$ và $$(2)$$ ta có:

$$(a + b + c)^2 \ge (\sqrt{ab} + \sqrt{bc} + \sqrt{ca})^2$$

$$\ge 3\sqrt{abc}(\sqrt{a} + \sqrt{b} + \sqrt{c}) = 3(a\sqrt{bc} + b\sqrt{ca} + c\sqrt{ab}).$$

**Bài toán 2.** Cho các số thực dương $$a, b, c$$. Chứng minh rằng

$$\frac{a^6}{b^2c^2} + \frac{b^6}{c^2a^2} + \frac{c^6}{a^2b^2} \ge ab + bc + ca.$$

**Lời giải.** Áp dụng $$(1)$$ và $$(2)$$ ta có:

$$\frac{a^6}{b^2c^2} + \frac{b^6}{c^2a^2} + \frac{c^6}{a^2b^2} = \left(\frac{a^3}{bc}\right)^2 + \left(\frac{b^3}{ca}\right)^2 + \left(\frac{c^3}{ab}\right)^2$$

$$\ge \frac{a^3}{bc} \cdot \frac{b^3}{ca} + \frac{b^3}{ca} \cdot \frac{c^3}{ab} + \frac{c^3}{ab} \cdot \frac{a^3}{bc} = \left(\frac{ab}{c}\right)^2 + \left(\frac{bc}{a}\right)^2 + \left(\frac{ca}{b}\right)^2$$

$$\ge a^2 + b^2 + c^2 \ge ab + bc + ca.$$

**Bài toán 3.** *[Poland 1962]* Cho các số thực dương $$a, b, c$$. Chứng minh rằng

$$\frac{a^4 + b^4 + c^4}{abc} \ge a + b + c.$$

**Lời giải.** Áp dụng $$(1)$$ ta có:

$$a^4 + b^4 + c^4 \ge a^2b^2 + b^2c^2 + c^2a^2 \ge abc(a + b + c).$$

**Bài toán 4.** *[France 1985]* Cho các số thực dương $$a, b, c$$ thỏa mãn $$a^2 + b^2 + c^2 = 3$$. Chứng minh rằng

$$\frac{ab}{c} + \frac{bc}{a} + \frac{ca}{b} \ge 3.$$

**Lời giải.** Áp dụng $$(2)$$ ta có:

$$\left(\frac{ab}{c} + \frac{bc}{a} + \frac{ca}{b}\right)^2 \ge 3(a^2 + b^2 + c^2) = 9.$$

Do đó $$\frac{ab}{c} + \frac{bc}{a} + \frac{ca}{b} \ge 3$$.

**Bài toán 5.** *[Poland 1999]* Cho các số thực dương $$a, b, c$$ thỏa mãn $$a + b + c = 1$$. Chứng minh rằng

$$a^2 + b^2 + c^2 + 2\sqrt{3abc} \le 1.$$

**Lời giải.** Vì $$1^2 = (a + b + c)^2$$ nên bất đẳng thức cần chứng minh tương đương với:

$$a^2 + b^2 + c^2 + 2\sqrt{3abc} \le (a + b + c)^2$$

$$\Leftrightarrow (ab + bc + ca)^2 \ge 3abc(a + b + c).$$

Bất đẳng thức trên luôn đúng theo $$(4)$$. Suy ra đpcm.

**Bài toán 6.** *[India 2001]* Cho các số thực dương $$x, y, z$$ thỏa mãn $$xyz \ge xy + yz + zx$$. Chứng minh rằng

$$xyz \ge 3(x + y + z).$$

**Lời giải.** Áp dụng $$(4)$$ và $$xyz \ge xy + yz + zx$$ ta có:

$$(xyz)^2 \ge (xy + yz + zx)^2 \ge 3xyz(x + y + z).$$

Do đó $$xyz \ge 3(x + y + z)$$.

**Bài toán 7.** *[Belarus 1996]* Cho các số thực dương $$x, y, z$$ thỏa mãn $$x + y + z = \sqrt{xyz}$$. Chứng minh rằng

$$xy + yz + zx \ge 9(x + y + z).$$

**Lời giải.** Áp dụng $$(4)$$ và $$x + y + z = \sqrt{xyz}$$, ta có:

$$(xy + yz + zx)^2 \ge 3xyz(x + y + z) = 3(x + y + z)^2(x + y + z) \ge 3 \cdot 3(xy + yz + zx)(x + y + z).$$

Suy ra $$xy + yz + zx \ge 9(x + y + z)$$.

**Bài toán 8.** *[BMO 2001]* Cho các số thực dương $$a, b, c$$ thỏa mãn $$a + b + c \ge abc$$. Chứng minh rằng

$$a^2 + b^2 + c^2 \ge \sqrt{3}abc.$$

**Lời giải.** Áp dụng $$(1)$$, $$(2)$$ và $$a + b + c \ge abc$$, ta có:

$$(a^2 + b^2 + c^2)^2 \ge (ab + bc + ca)^2 \ge 3abc(a + b + c) \ge 3(abc)^2.$$

Suy ra $$a^2 + b^2 + c^2 \ge \sqrt{3}abc$$.

**Bài toán 9.** Cho các số thực dương $$x, y, z$$ thỏa mãn $$x^2 + y^2 + z^2 = xyz$$. Chứng minh rằng

$$xy + yz + zx \ge 2(x + y + z) + 9.$$

**Lời giải.** Ta có:

$$(x + y + z)^3 \ge 27xyz = 27(x^2 + y^2 + z^2) \ge 9(x + y + z)^2 \Rightarrow x + y + z \ge 9.$$

Suy ra:

$$(xy + yz + zx)^2 \ge 3xyz(x + y + z) = 3(x^2 + y^2 + z^2)(x + y + z) \ge 9(x + y + z)^2.$$

Do đó $$xy + yz + zx \ge 3(x + y + z) \ge 2(x + y + z) + 9$$.

**Bài toán 10.** *[Florina Cârlan, Marian Tetiva]* Cho các số thực dương $$x, y, z$$ thỏa mãn $$x + y + z = xyz$$. Chứng minh rằng

$$xy + yz + zx \ge 3 + \sqrt{x^2 + 1} + \sqrt{y^2 + 1} + \sqrt{z^2 + 1}.$$

**Lời giải.** Bất đẳng thức cần chứng minh tương đương với:

$$(xy + yz + zx - 3)^2 \ge \left(\sqrt{x^2 + 1} + \sqrt{y^2 + 1} + \sqrt{z^2 + 1}\right)^2.$$

Áp dụng $$(1)$$ ta có:

$$\left(\sqrt{x^2 + 1} + \sqrt{y^2 + 1} + \sqrt{z^2 + 1}\right)^2 \le 3(x^2 + y^2 + z^2 + 3).$$

Ta sẽ chứng minh:

$$(xy + yz + zx - 3)^2 \ge 3(x^2 + y^2 + z^2 + 3).$$

Vì $$x + y + z = xyz$$ nên ta có:

$$(xy + yz + zx - 3)^2 = (xy + yz + zx)^2 - 6(xy + yz + zx) + 9$$

$$\ge 3xyz(x + y + z) - 6(xy + yz + zx) + 9$$

$$= 3(x + y + z)^2 - 6(xy + yz + zx) + 9$$

$$= 3(x^2 + y^2 + z^2 + 3).$$

Suy ra đpcm.

**Bài toán 11.** *[Vasile Cirtoaje, Mircea Lascu, Junior Romania TST 2003]* Cho các số thực dương $$a, b, c$$ thỏa mãn $$abc = 1$$. Chứng minh rằng

$$1 + \frac{3}{a + b + c} \ge \frac{6}{ab + bc + ca}.$$

**Lời giải.** Áp dụng $$(4)$$ ta có:

$$(ab + bc + ca)^2 \ge 3abc(a + b + c) = 3(a + b + c)$$

$$\Rightarrow 1 + \frac{3}{a + b + c} \ge 2\sqrt{\frac{3}{a + b + c}} \ge 2\sqrt{\frac{9}{(ab + bc + ca)^2}} = \frac{6}{ab + bc + ca}.$$

**Bài toán 12.** *[Nathan Soedjak, Problem 3916, Crux Mathematicorum 2016]* Cho các số thực dương $$a, b, c$$. Chứng minh rằng

$$\left(\frac{ab}{c}\right)^2 + \left(\frac{bc}{a}\right)^2 + \left(\frac{ca}{b}\right)^2 \ge 3\left(\frac{ab + bc + ca}{a + b + c}\right)^2.$$

**Lời giải.** Áp dụng $$(8)$$, $$(2)$$ và bất đẳng thức Bunhiacốpxki ta có:

$$\left(\frac{ab}{c}\right)^2 + \left(\frac{bc}{a}\right)^2 + \left(\frac{ca}{b}\right)^2 \ge \frac{1}{3}\left(\frac{ab}{c} + \frac{bc}{a} + \frac{ca}{b}\right)^2$$

$$\ge \frac{1}{3}(a + b + c)^2 = \frac{1}{3}\left(\frac{(a + b + c)^2}{a + b + c}\right)^2$$

$$\ge \frac{1}{3}\left(\frac{3(ab + bc + ca)}{a + b + c}\right)^2 = 3\left(\frac{ab + bc + ca}{a + b + c}\right)^2.$$

**Bài toán 13.** *[MOSP 2001]* Cho các số thực dương $$a, b, c$$ thỏa mãn $$abc = 1$$. Chứng minh rằng

$$(a + b)(b + c)(c + a) \ge 4(a + b + c - 1).$$

**Lời giải.** Ta có:

$$(a + b)(b + c)(c + a) = (a + b + c)(ab + bc + ca) - abc.$$

Bất đẳng thức cần chứng minh tương đương với:

$$(a + b + c)(ab + bc + ca) - 1 \ge 4(a + b + c - 1)$$

$$\Leftrightarrow ab + bc + ca + \frac{3}{a + b + c} \ge 4.$$

Áp dụng $$(4)$$ ta có:

$$(ab + bc + ca)^2 \ge 3abc(a + b + c) = 3(a + b + c).$$

Theo bất đẳng thức AM–GM ta có:

$$ab + bc + ca + \frac{3}{a + b + c} = \frac{ab + bc + ca}{3} + \frac{ab + bc + ca}{3} + \frac{ab + bc + ca}{3} + \frac{3}{a + b + c}$$

$$\ge 4\sqrt[4]{\frac{3(ab + bc + ca)^3}{3^3(a + b + c)}} \ge 4\sqrt[4]{\frac{3 \cdot 3\sqrt[3]{a^2b^2c^2} \cdot 3(a + b + c)}{3^3(a + b + c)}} = 4.$$

Suy ra đpcm.
