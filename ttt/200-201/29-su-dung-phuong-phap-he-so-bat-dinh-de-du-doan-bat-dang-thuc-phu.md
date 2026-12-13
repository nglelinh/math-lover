---
layout: ttt_article
title: "Sử dụng phương pháp hệ số bất định để dự đoán bất đẳng thức phụ"
slug: "su-dung-phuong-phap-he-so-bat-dinh-de-du-doan-bat-dang-thuc-phu"
issue: "200-201"
month: 11
year: 2019
section: "Dành cho các nhà toán học nhỏ"
author: "Trương Quang An (GV. THCS Nghĩa Thắng, Nghĩa Tư, Quảng Ngãi)"
pages: "29-31"
order: 29
lang: vi
permalink: /ttt/200-201/su-dung-phuong-phap-he-so-bat-dinh-de-du-doan-bat-dang-thuc-phu/
---

*TRƯƠNG QUANG AN (GV. THCS Nghĩa Thắng, Nghĩa Tư, Quảng Ngãi)*

Trong một số bài toán chứng minh bất đẳng thức có điều kiện, nếu chúng ta biết dự đoán và chứng minh các bất đẳng thức phụ thì sẽ giúp dễ dàng tìm được lời giải của bài toán. Phương pháp chung để giải các bài toán đó là:

- **Bước 1.** *Dự đoán đẳng thức xảy ra và bất đẳng thức phụ. Thường sau khi dùng bất đẳng thức phụ thì ta sẽ sử dụng được giả thiết với các bất đẳng thức có điều kiện.*
- **Bước 2.** *Chứng minh bất đẳng thức phụ đó.*
- **Bước 3.** *Áp dụng bất đẳng thức phụ vào chứng minh bài toán.*

*Sau đây là một số bài toán minh họa:*

## Bài toán 1

**Đề bài.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$a^2 + b^2 + c^2 = 3$$. Tìm giá trị nhỏ nhất của biểu thức

$$P = 2(a + b + c) + \frac{1}{a} + \frac{1}{b} + \frac{1}{c}.$$

**Phân tích.** Dự đoán $$P$$ đạt giá trị nhỏ nhất là 9 khi $$a = b = c = 1$$.

Để sử dụng được giả thiết của bài toán thì ta dự đoán bất đẳng thức phụ có dạng:

$$2a + \frac{1}{a} \ge ma^2 + n \quad (1)$$

$$2b + \frac{1}{b} \ge mb^2 + n \quad (2)$$

$$2c + \frac{1}{c} \ge mc^2 + n \quad (3)$$

Cộng vế với vế của (1), (2) và (3) ta được

$$P \ge m(a^2 + b^2 + c^2) + 3n = 3m + 3n.$$

Do đó ta có thể chọn $$3m + 3n = 9$$ hay $$n = 3 - m$$.

Tiếp tục tìm $$m$$ sao cho với $$x > 0$$ thì:

$$2x + \frac{1}{x} \ge mx^2 + 3 - m$$

$$\Leftrightarrow 2x + \frac{1}{x} \ge m(x - 1)(x + 1) + 3$$

$$\Leftrightarrow \frac{2x^2 - 3x + 1}{x} \ge m(x - 1)(x + 1)$$

$$\Leftrightarrow (x - 1)\left(\frac{2x - 1}{x} - m(x + 1)\right) \ge 0$$

$$\Leftrightarrow (x - 1)[2x - 1 - mx(x + 1)] \ge 0.$$

Ta sẽ tìm $$m$$ sao cho đa thức $$f(x) = 2x - 1 - mx(x + 1)$$ có nhân tử là $$x - 1$$, tức là $$f(1) = 2 \cdot 1 - 1 - m \cdot 1 \cdot (1 + 1) = 0$$.

Suy ra $$m = \frac{1}{2}$$.

Ta dự đoán bất đẳng thức phụ là

$$2a + \frac{1}{a} \ge \frac{1}{2}a^2 + \frac{5}{2}.$$

**Lời giải.** Vì $$a^2 + b^2 + c^2 = 3$$ nên $$\lvert a \rvert \le \sqrt{3} < 2$$.

Ta sẽ chứng minh

$$2a + \frac{1}{a} \ge \frac{1}{2}a^2 + \frac{5}{2}. \quad (5)$$

Thật vậy:

$$(5) \Leftrightarrow a^3 - 4a^2 + 5a - 2 \le 0 \Leftrightarrow (a - 1)^2(a - 2) \le 0. \quad (*)$$

Ta thấy $$(*)$$ luôn đúng vì $$\lvert a \rvert \le \sqrt{3} < 2$$. Suy ra (5) đúng.

Chứng minh tương tự ta được:

$$2b + \frac{1}{b} \ge \frac{1}{2}b^2 + \frac{5}{2} \quad (6)$$

$$2c + \frac{1}{c} \ge \frac{1}{2}c^2 + \frac{5}{2} \quad (7)$$

Cộng vế với vế của (5), (6) và (7) ta được

$$P \ge \frac{1}{2}(a^2 + b^2 + c^2) + 3 \cdot \frac{5}{2} = \frac{1}{2} \cdot 3 + \frac{15}{2} = 9.$$

Đẳng thức xảy ra khi $$a = b = c = 1$$.

Vậy $$P_{\min} = 9$$ khi $$a = b = c = 1$$.

## Bài toán 2

**Đề bài.** Cho các số thực không âm $$a, b, c$$ thỏa mãn $$a + b + c = 1$$. Chứng minh rằng:

$$Q = \sqrt{5a + 4} + \sqrt{5b + 4} + \sqrt{5c + 4} \ge 7.$$

**Phân tích.** Dự đoán đẳng thức xảy ra khi $$(a; b; c) = (1; 0; 0)$$ và các hoán vị.

Để sử dụng được giả thiết ta dự đoán bất đẳng thức phụ là

$$\sqrt{5a + 4} \ge ma + n. \quad (1)$$

Dựa vào dự đoán đẳng thức xảy ra khi $$a = 1$$, $$b = c = 0$$ và các hoán vị. Ta thấy (1) đúng khi $$a = 1$$ và $$a = 0$$.

Ta lần lượt thay $$a = 0$$ và $$a = 1$$ vào (1) ta được $$m = 1$$ và $$n = 2$$.

Ta có bất đẳng thức phụ là $$\sqrt{5a + 4} \ge a + 2$$.

**Lời giải.** Vì $$a, b, c$$ không âm và $$a + b + c = 1$$ nên $$0 \le a \le 1$$.

Ta sẽ chứng minh $$\sqrt{5a + 4} \ge a + 2$$. (2)

Thật vậy:

$$(2) \Leftrightarrow 5a + 4 \ge a^2 + 4a + 4 \Leftrightarrow a^2 - a \le 0 \Leftrightarrow a(a - 1) \le 0. \quad (3)$$

Vì $$0 \le a \le 1$$ nên (3) luôn đúng. Suy ra (2) luôn đúng.

Chứng minh tương tự ta được:

$$\sqrt{5b + 4} \ge b + 2 \quad (4)$$

$$\sqrt{5c + 4} \ge c + 2 \quad (5)$$

Cộng vế với vế của (2), (4) và (5) ta được

$$Q \ge a + b + c + 2 + 2 + 2 = 7.$$

Đẳng thức xảy ra khi $$(a; b; c) = (1; 0; 0)$$ và các hoán vị.

## Bài toán 3

**Đề bài.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$a + b + c = 3$$. Chứng minh rằng

$$R = \frac{1}{a^2 + b + c} + \frac{1}{b^2 + c + a} + \frac{1}{c^2 + a + b} \le 1.$$

**Phân tích.** Dự đoán đẳng thức xảy ra khi $$a = b = c = 1$$.

Từ $$a + b + c = 3$$, suy ra

$$R = \frac{1}{a^2 + b + c} + \frac{1}{b^2 + c + a} + \frac{1}{c^2 + a + b} = \frac{1}{a^2 - a + 3} + \frac{1}{b^2 - b + 3} + \frac{1}{c^2 - c + 3}.$$

Dự đoán bất đẳng thức phụ

$$\frac{1}{a^2 - a + 3} \le ma + n.$$

Làm tương tự bài toán 1 ta được

$$R \le m(a + b + c) + 3n = 3m + 3n.$$

Do đó ta có thể chọn $$3m + 3n = 1$$, suy ra $$n = \frac{1}{3} - m$$.

Ta tiếp tục tìm $$m$$ sao cho với $$a > 0$$ thì:

$$\frac{1}{a^2 - a + 3} \le ma + \frac{1}{3} - m$$

$$\Leftrightarrow \frac{1}{a^2 - a + 3} - \frac{1}{3} \le m(a - 1)$$

$$\Leftrightarrow \frac{3 - (a^2 - a + 3)}{3(a^2 - a + 3)} \le m(a - 1)$$

$$\Leftrightarrow \frac{-a(a - 1)}{3(a^2 - a + 3)} \le m(a - 1)$$

$$\Leftrightarrow (a - 1)\left(m + \frac{a}{3(a^2 - a + 3)}\right) \ge 0$$

$$\Leftrightarrow (a - 1)[3m(a^2 - a + 3) + a] \ge 0.$$

Ta tìm $$m$$ để đa thức $$g(a) = 3m(a^2 - a + 3) + a$$ có nhân tử là $$a - 1$$. Tức là đa thức $$g(a)$$ có nghiệm $$a = 1$$. Suy ra $$g(1) = 3m(1^2 - 1 + 3) + 1 = 0$$. Từ đó $$m = -\frac{1}{9} \Rightarrow n = \frac{4}{9}$$.

Ta có bất đẳng thức phụ là

$$\frac{1}{a^2 - a + 3} \le -\frac{1}{9}a + \frac{4}{9}.$$

**Lời giải.** Vì $$a, b, c$$ là các số thực dương thỏa mãn $$a + b + c = 3$$ nên $$0 < a < 3$$.

Ta sẽ chứng minh

$$\frac{1}{a^2 - a + 3} \le -\frac{1}{9}a + \frac{4}{9}. \quad (2)$$

Thật vậy:

$$(2) \Leftrightarrow a^3 - 5a^2 + 7a - 3 \le 0 \Leftrightarrow (a - 1)^2(a - 3) \le 0. \quad (3)$$

Ta thấy (3) luôn đúng vì $$0 < a < 3$$. Suy ra (2) đúng.

Chứng minh tương tự ta được:

$$\frac{1}{b^2 - b + 3} \le -\frac{1}{9}b + \frac{4}{9} \quad (4)$$

$$\frac{1}{c^2 - c + 3} \le -\frac{1}{9}c + \frac{4}{9} \quad (5)$$

Cộng vế với vế của (2), (4) và (5) ta được

$$R \le -\frac{1}{9}(a + b + c) + 3 \cdot \frac{4}{9} = 1.$$

Đẳng thức xảy ra khi $$a = b = c = 1$$.

## Bài toán 4

**Đề bài.** Cho các số thực dương $$x, y, z$$ thỏa mãn $$x + y + z = 3$$. Chứng minh rằng

$$S = \frac{x(y + z)}{x^2 + (y + z)^2} + \frac{y(z + x)}{y^2 + (z + x)^2} + \frac{z(x + y)}{z^2 + (x + y)^2} \le \frac{6}{5}.$$

**Phân tích.** Vì $$x + y + z = 3$$ nên:

$$S = \frac{x(y + z)}{x^2 + (y + z)^2} + \frac{y(z + x)}{y^2 + (z + x)^2} + \frac{z(x + y)}{z^2 + (x + y)^2} \le \frac{6}{5}$$

$$\Leftrightarrow \frac{x(3 - x)}{x^2 + (3 - x)^2} + \frac{y(3 - y)}{y^2 + (3 - y)^2} + \frac{z(3 - z)}{z^2 + (3 - z)^2} \le \frac{6}{5}$$

$$\Leftrightarrow \frac{x(3 - x)}{2x^2 - 6x + 9} + \frac{y(3 - y)}{2y^2 - 6y + 9} + \frac{z(3 - z)}{2z^2 - 6z + 9} \le \frac{6}{5}.$$

Dự đoán đẳng thức xảy ra khi $$x = y = z = 1$$.

Dự đoán bất đẳng thức phụ

$$\frac{x(3 - x)}{2x^2 - 6x + 9} \le mx + n. \quad (1)$$

Làm tương tự bài toán 1 ta có $$S \le m \cdot 3 + 3n$$.

Do đó ta có thể chọn $$\frac{6}{5} = 3(m + n) \Rightarrow n = \frac{2}{5} - m$$.

Thay vào (1) ta được:

$$\frac{x(3 - x)}{2x^2 - 6x + 9} \le mx + \frac{2}{5} - m$$

$$\Leftrightarrow \frac{-9x^2 + 27x - 18}{5(2x^2 - 6x + 9)} \le m(x - 1)$$

$$\Leftrightarrow (x - 1)\left(m + \frac{9(x - 2)}{5(2x^2 - 6x + 9)}\right) \ge 0$$

$$\Leftrightarrow (x - 1)[5m(2x^2 - 6x + 9) + 9x - 18] \ge 0.$$

Ta tìm $$m$$ để đa thức $$h(x) = 5m(2x^2 - 6x + 9) + 9x - 18$$ có nhân tử là $$x - 1$$. Tức là đa thức $$h(x)$$ có nghiệm là $$x = 1$$.

Suy ra $$h(1) = 5m(2 \cdot 1^2 - 6 \cdot 1 + 9) + 9 \cdot 1 - 18 = 0$$.

Từ đó $$m = \frac{9}{25} \Rightarrow n = \frac{1}{25}$$.

Khi đó bất đẳng thức phụ là

$$\frac{x(3 - x)}{2x^2 - 6x + 9} \le \frac{9}{25}x + \frac{1}{25}.$$

**Lời giải.** Vì $$x, y, z$$ là các số thực dương thỏa mãn $$x + y + z = 3$$ nên $$0 < x < 3$$.

Ta sẽ chứng minh

$$\frac{x(3 - x)}{2x^2 - 6x + 9} \le \frac{9}{25}x + \frac{1}{25}. \quad (3)$$

Thật vậy:

$$(3) \Leftrightarrow 18x^3 - 27x^2 + 9 \ge 0 \Leftrightarrow 9(x - 1)^2(2x + 1) \ge 0. \quad (4)$$

Vì $$0 < x < 3$$ nên (4) luôn đúng. Suy ra (3) đúng.

Chứng minh tương tự ta được:

$$\frac{y(3 - y)}{2y^2 - 6y + 9} \le \frac{9}{25}y + \frac{1}{25} \quad (5)$$

$$\frac{z(3 - z)}{2z^2 - 6z + 9} \le \frac{9}{25}z + \frac{1}{25} \quad (6)$$

Cộng vế với vế của (3), (5) và (6) ta được

$$S = \frac{x(3 - x)}{2x^2 - 6x + 9} + \frac{y(3 - y)}{2y^2 - 6y + 9} + \frac{z(3 - z)}{2z^2 - 6z + 9} \le \frac{9}{25}(x + y + z) + 3 \cdot \frac{1}{25} = \frac{6}{5}.$$

Đẳng thức xảy ra khi $$x = y = z = 1$$.

## Bài tập vận dụng

Cho các số thực dương $$x, y, z$$ thỏa mãn $$x + y + z = 3$$. Chứng minh rằng

$$P = \frac{x^2}{x^2 + (y + z)^2} + \frac{y^2}{y^2 + (z + x)^2} + \frac{z^2}{z^2 + (x + y)^2} \ge \frac{3}{5}.$$
