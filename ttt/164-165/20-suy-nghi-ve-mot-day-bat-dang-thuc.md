---
layout: ttt_article
title: "Suy nghĩ về một dãy bất đẳng thức"
slug: "20-suy-nghi-ve-mot-day-bat-dang-thuc"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Cao Minh Quang (GV. THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long)"
issue: "164-165"
month: 11
year: 2016
pages: "20-22"
order: 200
lang: vi
permalink: /ttt/164-165/20-suy-nghi-ve-mot-day-bat-dang-thuc/
---

**Nhận xét.** Với hai số thực dương $$x, y$$ ta có

$$\frac{(x^2 + y^2)^3}{(x + y)^3} \ge \frac{x^3 + y^3}{2} \ge \frac{(x + y)(x^2 + xy + y^2)}{6} \ge \left(\frac{x + y}{2}\right)^3 \ge \frac{xy(x + y)}{2}. \quad (1)$$

**Chứng minh.** Từ $$(x + y)^2 \ge 2xy$$, suy ra

$$\left(\frac{x + y}{2}\right)^3 \ge \frac{xy(x + y)}{2}.$$

Vì $$(x - y)^2 \ge 0$$ và $$(x + y)(x - y)^2 \ge 0$$, suy ra

$$\frac{x^3 + y^3}{2} \ge \frac{(x + y)(3x^2 - 3xy + 3y^2)}{6} = \frac{(x + y)\left(2(x - y)^2 + (x^2 + xy + y^2)\right)}{6} \ge \frac{(x + y)(x^2 + xy + y^2)}{6},$$

$$\frac{(x + y)(x^2 + xy + y^2)}{6} = \frac{(x + y)(4x^2 + 4xy + 4y^2)}{24} = \frac{(x + y)\left(3(x + y)^2 + (x - y)^2\right)}{24} \ge \left(\frac{x + y}{2}\right)^3.$$

Áp dụng bất đẳng thức AM-GM ta có

$$x^3 + y^3 = \frac{(x + y)^4(4x^2 - 4xy + 4y^2)}{4(x + y)^3} \le \frac{\left[(x + y)^2 + (x + y)^2 + (4x^2 - 4xy + 4y^2)\right]^3}{27 \cdot 4(x + y)^3} = \frac{2(x^2 + y^2)^3}{(x + y)^3}.$$

Kết hợp các bất đẳng thức trên ta được dãy bất đẳng thức $$(1)$$.

Các đẳng thức ở $$(1)$$ xảy ra khi $$x = y$$.

Sau đây chúng ta sẽ xét một số bài toán áp dụng dãy bất đẳng thức $$(1)$$.

## Bài toán 1

Cho $$a, b, c$$ là các số thực dương. Chứng minh rằng

$$\frac{a^3 + b^3 + c^3}{3} \ge \left(\frac{a + b + c}{3}\right)^3. \quad (2)$$

**Lời giải.** Áp dụng bất đẳng thức $$(1)$$ với số thực dương $$d$$ ta có

$$\frac{a^3 + b^3}{2} \ge \left(\frac{a + b}{2}\right)^3; \quad \frac{c^3 + d^3}{2} \ge \left(\frac{c + d}{2}\right)^3.$$

Cộng theo vế các bất đẳng thức trên và áp dụng $$(1)$$ ta có

$$\frac{a^3 + b^3 + c^3 + d^3}{2} \ge \left(\frac{a + b}{2}\right)^3 + \left(\frac{c + d}{2}\right)^3 \ge 2\left[\frac{1}{2}\left(\frac{a + b}{2} + \frac{c + d}{2}\right)\right]^3 = \frac{1}{32}(a + b + c + d)^3.$$

Với $$d = \frac{a + b + c}{3}$$, từ bất đẳng thức trên ta có

$$\frac{a^3 + b^3 + c^3 + \left(\frac{a + b + c}{3}\right)^3}{2} \ge \frac{1}{32}\left(a + b + c + \frac{a + b + c}{3}\right)^3 = 2\left(\frac{a + b + c}{3}\right)^3$$

$$\Rightarrow \frac{a^3 + b^3 + c^3}{3} \ge \left(\frac{a + b + c}{3}\right)^3.$$

Đẳng thức xảy ra khi $$a = b = c$$.

## Bài toán 2

Cho $$a, b, c$$ là các số thực dương. Chứng minh rằng

$$\frac{a^3 + b^3 + c^3}{3abc} + \frac{8abc}{(a + b)(b + c)(c + a)} \ge 2.$$

**Lời giải.** Áp dụng bất đẳng thức AM-GM và $$(2)$$ ta có

$$\frac{a^3 + b^3 + c^3}{3} \ge \left(\frac{a + b + c}{3}\right)^3 = \left(\frac{(a + b) + (b + c) + (c + a)}{6}\right)^3 \ge \frac{1}{6^3} \cdot \left(3\sqrt[3]{(a + b)(b + c)(c + a)}\right)^3 = \frac{(a + b)(b + c)(c + a)}{8}$$

$$\Rightarrow \frac{a^3 + b^3 + c^3}{3abc} + \frac{8abc}{(a + b)(b + c)(c + a)} \ge 2.$$

Đẳng thức xảy ra khi $$a = b = c$$.

## Bài toán 3

Cho $$a, b, c > 0$$. Chứng minh rằng

$$\frac{b + c}{a + \sqrt[3]{4(b^3 + c^3)}} + \frac{c + a}{b + \sqrt[3]{4(c^3 + a^3)}} + \frac{a + b}{c + \sqrt[3]{4(a^3 + b^3)}} \le 2.$$

**Lời giải.** Theo bất đẳng thức $$(1)$$ ta có $$\sqrt[3]{4(b^3 + c^3)} \ge b + c$$.

Do đó $$a + \sqrt[3]{4(b^3 + c^3)} \ge a + b + c$$

$$\Rightarrow \frac{b + c}{a + \sqrt[3]{4(b^3 + c^3)}} \le \frac{b + c}{a + b + c}.$$

Tương tự ta có

$$\frac{c + a}{b + \sqrt[3]{4(c^3 + a^3)}} \le \frac{c + a}{a + b + c}; \quad \frac{a + b}{c + \sqrt[3]{4(a^3 + b^3)}} \le \frac{a + b}{a + b + c}.$$

Cộng theo vế của các bất đẳng thức trên, ta có điều phải chứng minh. Đẳng thức xảy ra khi $$a = b = c$$.

## Bài toán 4

Cho $$a, b, c > 0$$. Chứng minh rằng

$$\frac{1}{a^3 + b^3 + abc} + \frac{1}{b^3 + c^3 + abc} + \frac{1}{c^3 + a^3 + abc} \le \frac{1}{abc}.$$

**Lời giải.** Theo bất đẳng thức $$(1)$$, ta có $$a^3 + b^3 \ge ab(a + b)$$.

Suy ra $$a^3 + b^3 + abc \ge ab(a + b + c)$$.

Do đó

$$\frac{1}{a^3 + b^3 + abc} \le \frac{1}{ab(a + b + c)}.$$

Tương tự ta có

$$\frac{1}{b^3 + c^3 + abc} \le \frac{1}{bc(a + b + c)}; \quad \frac{1}{c^3 + a^3 + abc} \le \frac{1}{ca(a + b + c)}.$$

Cộng theo vế của các bất đẳng thức trên ta có điều phải chứng minh. Đẳng thức xảy ra khi $$a = b = c$$.

## Bài toán 5

Cho $$x, y, z > 0$$ và $$xyz = 1$$. Chứng minh rằng

$$\frac{x^9 + y^9}{x^6 + x^3y^3 + y^6} + \frac{y^9 + z^9}{y^6 + y^3z^3 + z^6} + \frac{z^9 + x^9}{z^6 + z^3x^3 + x^6} \ge 2.$$

**Lời giải.** Đặt $$a = x^3, b = y^3, c = z^3$$ thì $$abc = 1$$. Bất đẳng thức trở thành

$$\frac{a^3 + b^3}{a^2 + ab + b^2} + \frac{b^3 + c^3}{b^2 + bc + c^2} + \frac{c^3 + a^3}{c^2 + ca + a^2} \ge 2.$$

Theo bất đẳng thức $$(1)$$, ta có

$$\frac{a^3 + b^3}{a^2 + ab + b^2} \ge \frac{a + b}{3}.$$

Tương tự ta có

$$\frac{b^3 + c^3}{b^2 + bc + c^2} \ge \frac{b + c}{3}; \quad \frac{c^3 + a^3}{c^2 + ca + a^2} \ge \frac{c + a}{3}.$$

Cộng theo vế các bất đẳng thức trên ta được

$$\frac{a^3 + b^3}{a^2 + ab + b^2} + \frac{b^3 + c^3}{b^2 + bc + c^2} + \frac{c^3 + a^3}{c^2 + ca + a^2} \ge \frac{a + b}{3} + \frac{b + c}{3} + \frac{c + a}{3} = \frac{2}{3}(a + b + c) \ge \frac{2}{3} \cdot 3\sqrt[3]{abc} = 2.$$

Suy ra đpcm. Đẳng thức xảy ra khi $$a = b = c$$ hay $$x = y = z = 1$$.

## Bài toán 6

Cho $$a, b, c, d > 0$$ thỏa mãn $$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{1}{d} = 4$$. Chứng minh rằng

$$\sqrt[3]{\frac{a^3 + b^3}{2}} + \sqrt[3]{\frac{b^3 + c^3}{2}} + \sqrt[3]{\frac{c^3 + d^3}{2}} + \sqrt[3]{\frac{d^3 + a^3}{2}} \le 2(a + b + c + d) - 4.$$

**Lời giải.** Theo bất đẳng thức $$(1)$$ ta có

$$\sqrt[3]{\frac{a^3 + b^3}{2}} \le \frac{a^2 + b^2}{a + b}.$$

Do đó

$$\sqrt[3]{\frac{a^3 + b^3}{2}} + \sqrt[3]{\frac{b^3 + c^3}{2}} + \sqrt[3]{\frac{c^3 + d^3}{2}} + \sqrt[3]{\frac{d^3 + a^3}{2}} \le \frac{a^2 + b^2}{a + b} + \frac{b^2 + c^2}{b + c} + \frac{c^2 + d^2}{c + d} + \frac{d^2 + a^2}{d + a}.$$

Ta sẽ chứng minh

$$\frac{a^2 + b^2}{a + b} + \frac{b^2 + c^2}{b + c} + \frac{c^2 + d^2}{c + d} + \frac{d^2 + a^2}{d + a} \le 2(a + b + c + d) - 4. \quad (3)$$

Ta lại có

$$a + b - \frac{a^2 + b^2}{a + b} = \frac{2ab}{a + b} = \frac{2}{\frac{1}{a} + \frac{1}{b}}.$$

Do đó nếu đặt $$x = \frac{1}{a};\; y = \frac{1}{b};\; z = \frac{1}{c};\; t = \frac{1}{d}$$ và chú ý rằng $$x + y + z + t = 4$$ bất đẳng thức $$(3)$$ viết lại thành

$$\frac{1}{x + y} + \frac{1}{y + z} + \frac{1}{z + t} + \frac{1}{t + x} \ge 2. \quad (4)$$

Theo bất đẳng thức Bunhiacốpxki ta có

$$(x + y + y + z + z + t + t + x)\left(\frac{1}{x + y} + \frac{1}{y + z} + \frac{1}{z + t} + \frac{1}{t + x}\right) \ge 16.$$

Vì $$2(x + y + z + t) = 8$$ nên $$(4)$$ đúng. Suy ra đpcm. Đẳng thức xảy ra khi $$x = y = z = t = 1$$ hay $$a = b = c = d = 1$$.

## Bài tập vận dụng

**Bài 1.** *(Thái Nhật Phượng)* Cho $$x, y, z > 0$$ thỏa mãn $$xyz = 1$$. Chứng minh rằng

$$\frac{x^2}{x + y + y^3z} + \frac{y^2}{y + z + z^3x} + \frac{z^2}{z + x + x^3y} \ge 3.$$

**Bài 2.** *(Nguyễn Bá Nam)* Cho $$a, b, c > 0$$. Chứng minh rằng

$$(a^3 + b^3 + c^3)\left(\frac{1}{a^3} + \frac{1}{b^3} + \frac{1}{c^3}\right) \ge \frac{3}{2}\left(\frac{b + c}{a} + \frac{c + a}{b} + \frac{a + b}{c}\right).$$

**Bài 3.** Cho $$a, b, c > 0$$. Chứng minh rằng

$$\frac{a^3}{b^2} + \frac{b^3}{c^2} + \frac{c^3}{a^2} \ge \frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a}.$$

**Bài 4.** Cho $$a, b, c > 0$$. Chứng minh rằng

$$\sqrt[3]{4a^3 + 4b^3} + \sqrt[3]{4b^3 + 4c^3} + \sqrt[3]{4c^3 + 4a^3} \le \frac{4a^2}{a + b} + \frac{4b^2}{b + c} + \frac{4c^2}{c + a}.$$
