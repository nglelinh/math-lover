---
layout: ttt_article
title: "Giải một bài toán hay và khó bằng nhiều cách"
slug: giai-mot-bai-toan-hay-va-kho-bang-nhieu-cach
issue: "175"
month: 10
year: 2017
section: "Bạn đọc phát hiện"
author: "Kiều Đình Minh"
pages: "20"
order: 200
lang: vi
permalink: /ttt/175/giai-mot-bai-toan-hay-va-kho-bang-nhieu-cach/
---

**KIỀU ĐÌNH MINH**  
*(GV. THPT chuyên Hùng Vương, Phú Thọ)*

*Trong kì thi tuyển sinh vào lớp 10 chuyên toán trường THPT chuyên Hùng Vương, Phú Thọ năm học 2012 - 2013, có một bài toán bất đẳng thức hay và khó, để phân loại thí sinh. Bài toán này gây nhiều khó khăn cho thí sinh và đã có rất ít bạn làm được. Trong bài viết này chúng tôi sẽ trình bày một số lời giải cho bài toán. Hi vọng đem đến cho bạn đọc nhiều điều bổ ích.*

**Bài toán.** Cho $$x, y, z$$ là các số không âm thỏa mãn $$x + y + z = \dfrac{3}{2}$$. Tìm giá trị nhỏ nhất của biểu thức

$$S = x^3 + y^3 + z^3 + x^2y^2z^2.$$

### Lời giải

**Cách 1.** Ta có

$$\left(xyz - \dfrac{1}{8}\right)^2 \ge 0,\ \forall x, y, z \Rightarrow x^2y^2z^2 \ge \dfrac{1}{4}xyz - \dfrac{1}{64}.$$

Đẳng thức xảy ra khi và chỉ khi $$xyz = \dfrac{1}{8}$$.

Suy ra $$S \ge x^3 + y^3 + z^3 + \dfrac{1}{4}xyz - \dfrac{1}{64}$$.

Đặt $$a = 2x$$, $$b = 2y$$, $$c = 2z$$ ($$a, b, c \ge 0$$).

Suy ra $$a + b + c = 3$$.

Do đó $$8S \ge a^3 + b^3 + c^3 + \dfrac{1}{4}abc - \dfrac{1}{8}$$. $$(1)$$

Xét $$T = a^3 + b^3 + c^3 + \dfrac{1}{4}abc - \dfrac{1}{8}$$, ta có

$$T = (a + b + c)^3 - 3(a + b)(b + c)(c + a) + \dfrac{1}{4}abc - \dfrac{1}{8}$$

$$= 27 - 3(3 - a)(3 - b)(3 - c) + \dfrac{1}{4}abc - \dfrac{1}{8}$$

$$= 27 - 81 + 27(a + b + c) - 9(ab + bc + ca) + 3abc + \dfrac{1}{4}abc - \dfrac{1}{8}$$

$$= \dfrac{13}{4}abc - 9a(b + c) - 9bc + \dfrac{215}{8}$$

$$= -9a(3 - a) - bc\left(9 - \dfrac{13}{4}a\right) + \dfrac{215}{8}$$

$$\ge -9a(3 - a) - \dfrac{(b + c)^2}{4}\left(9 - \dfrac{13}{4}a\right) + \dfrac{215}{8}$$

$$= -9a(3 - a) - \dfrac{(3 - a)^2}{4}\left(9 - \dfrac{13}{4}a\right) + \dfrac{215}{8}$$

$$= \dfrac{13}{16}a^3 + \dfrac{15}{8}a^2 - \dfrac{99}{16}a + \dfrac{53}{8} = M. \quad (2)$$

Xét hiệu

$$M - \dfrac{25}{8} = \dfrac{1}{16}(a - 1)^2(13a + 56) \ge 0 \Rightarrow M \ge \dfrac{25}{8}. \quad (3)$$

Dấu bằng xảy ra khi và chỉ khi $$a = 1$$.

Từ $$(1)$$, $$(2)$$ và $$(3)$$ suy ra $$8S \ge \dfrac{25}{8} \Leftrightarrow S \ge \dfrac{25}{64}$$.

Đẳng thức xảy ra khi và chỉ khi

$$a = b = c = 1 \Leftrightarrow x = y = z = \dfrac{1}{2}.$$

Vậy $$\min S = \dfrac{25}{64}$$ khi $$x = y = z = \dfrac{1}{2}$$.

**Cách 2.** Đặt $$a = 2x$$, $$b = 2y$$, $$c = 2z$$ ($$a, b, c \ge 0$$).

Ta có $$a + b + c = 3$$.

Suy ra $$T = 64S = 8(a^3 + b^3 + c^3) + a^2b^2c^2$$.

Đặt $$p = a + b + c$$, $$q = ab + bc + ca$$, $$r = abc$$ (trong bài gốc ghi theo biến $$x, y, z$$: $$p = x + y + z$$, $$q = xy + yz + zx$$, $$r = xyz$$).

Khi đó ta có $$T = 8(27 - 9q + 3r) + r^2$$.

Theo bất đẳng thức Schur

$$x(x - y)(x - z) + y(y - x)(y - z) + z(z - x)(z - y) \ge 0$$

$$\Rightarrow p^3 - 4pq + 9r \ge 0 \Rightarrow r \ge \dfrac{12q - 27}{9}.$$

Do đó

$$T \ge 8\left[27 - 9q + \dfrac{12q - 27}{3}\right] + \left(\dfrac{12q - 27}{9}\right)^2 = \dfrac{16}{9}(3 - q)(24 - q) + 25 \ge 25 \Rightarrow S \ge \dfrac{25}{64}$$

(vì $$q \le \sqrt{3p} = 3$$).

Đẳng thức xảy ra khi và chỉ khi $$a = b = c = 1 \Leftrightarrow x = y = z = \dfrac{1}{2}$$.

Vậy $$\min S = \dfrac{25}{64}$$ khi $$x = y = z = \dfrac{1}{2}$$.

*Các bạn hãy tìm thêm các lời giải khác cho bài toán trên nhé.*
