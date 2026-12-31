---
layout: ttt_article
title: "Chứng minh bất đẳng thức bằng phương pháp cân bằng hệ số"
issue: "149-150"
order: 80
pages: "8–10"
section: "Học ra sao? Giải toán thế nào?"
author: "Nguyễn Thanh Tuấn (GV. THPT Yên Hòa, Cầu Giấy, Hà Nội)"
---

*Bất đẳng thức là một dạng toán thường xuất hiện trong các kì thi học sinh giỏi, thi tuyển sinh vào lớp 10 chuyên toán. Bài viết này chúng tôi xin giới thiệu với các bạn phương pháp cân bằng hệ số cho đánh giá đại diện khi chứng minh bất đẳng thức.*

**Chú ý.** Nếu đa thức $$f(x)$$ nhận $$x_0$$ là nghiệm thì $$f(x)$$ có thể viết dưới dạng $$f(x) = (x - x_0)g(x)$$.

## Ví dụ 1

Cho ba số thực dương $$a, b, c$$ thỏa mãn $$\frac{1}{a} + \frac{2}{b} + \frac{3}{c} = 3$$. Chứng minh rằng

$$
\frac{27a^2}{c(c^2 + 9a^2)} + \frac{b^2}{a(4a^2 + b^2)} + \frac{8c^2}{b(9b^2 + 4c^2)} \ge \frac{3}{2}.
$$

*(Đề thi chọn học sinh giỏi lớp 9 thành phố Hà Nội năm học 2012 - 2013)*

**Phân tích.** Đặt $$x = \frac{1}{a},\ y = \frac{2}{b},\ z = \frac{3}{c}$$ thì $$a = \frac{1}{x},\ b = \frac{2}{y},\ c = \frac{3}{z}$$.

*Khi đó bài toán trở thành:* Cho ba số thực dương $$x, y, z$$ thỏa mãn $$x + y + z = 3$$. Chứng minh rằng

$$
\frac{x^3}{x^2 + y^2} + \frac{y^3}{y^2 + z^2} + \frac{z^3}{z^2 + x^2} \ge \frac{3}{2}.
$$

Ta thấy dấu bằng xảy ra được khi $$x = y = z = 1$$.

Vì $$x + y + z = 3$$ nên ta sẽ tìm $$m, n$$ thỏa mãn

$$
\frac{x^3}{x^2 + y^2} \ge mx + ny. \quad (1)
$$

Dấu bằng ở (1) xảy ra khi $$x = y$$ nên $$m + n = \frac{1}{2} \Leftrightarrow n = \frac{1}{2} - m$$.

Thay vào (1) ta được

$$
\frac{x^3}{x^2 + y^2} \ge mx + \left(\frac{1}{2} - m\right)y \Leftrightarrow (1 - m)x^3 - \left(\frac{1}{2} - m\right)x^2y - mxy^2 - \left(\frac{1}{2} - m\right)y^3 \ge 0.
$$

Đặt $$f(x) = (1 - m)x^3 - \left(\frac{1}{2} - m\right)x^2y - mxy^2 - \left(\frac{1}{2} - m\right)y^3$$, ($$x > 0, y > 0$$).

Ta có $$f(y) = 0$$ nên

$$
f(x) = (x - y)\left((1 - m)x^2 + \frac{1}{2}xy + \left(\frac{1}{2} - m\right)y^2\right).
$$

Ta cần tìm $$m$$ sao cho $$f(x)$$ có một nhân tử là $$(x - y)^2$$.

Xét đa thức $$g(x) = (1 - m)x^2 + \frac{1}{2}xy + \left(\frac{1}{2} - m\right)y^2$$.

Ta phải có $$g(y) = 0$$, từ đó $$m = 1$$ và $$n = -\frac{1}{2}$$.

**Lời giải.** Ta sẽ chứng minh

$$
\frac{x^3}{x^2 + y^2} \ge x - \frac{1}{2}y. \quad (2)
$$

Thật vậy, $$(2) \Leftrightarrow \frac{1}{2}y(x - y)^2 \ge 0$$ (luôn đúng vì $$y > 0$$).

Do đó (2) đúng.

Chứng minh tương tự ta có

$$
\frac{y^3}{y^2 + z^2} \ge y - \frac{1}{2}z;\quad \frac{z^3}{z^2 + x^2} \ge z - \frac{1}{2}x.
$$

Cộng theo vế các bất đẳng thức trên ta được đpcm.

## Ví dụ 2

Cho ba số thực dương $$a, b, c$$ thỏa mãn $$a^2 + b^2 + c^2 = 3$$. Chứng minh rằng

$$
3(a + b + c) + 2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 15.
$$

**Phân tích.** Ta thấy dấu bằng xảy ra khi $$a = b = c = 1$$.

Vì $$a^2 + b^2 + c^2 = 3$$ nên ta sẽ tìm $$m, n$$ thỏa mãn

$$
3a + \frac{2}{a} \ge ma^2 + n. \quad (3)
$$

Dấu bằng ở (3) xảy ra khi $$a = 1$$ nên $$m + n = 5 \Leftrightarrow n = 5 - m$$.

Do đó

$$
(3) \Leftrightarrow 3a + \frac{2}{a} \ge ma^2 + 5 - m \Leftrightarrow -ma^3 + 3a^2 - (5 - m)a + 2 \ge 0.
$$

Đặt $$f(a) = -ma^3 + 3a^2 - (5 - m)a + 2$$, ($$0 < a < \sqrt{3}$$).

Vì $$f(1) = 0$$ nên $$f(a) = (a - 1)[-ma^2 + (3 - m)a - 2]$$.

Ta cần tìm $$m$$ sao cho $$f(a) \ge 0$$ với $$0 < a < \sqrt{3}$$ nên ta có ý tưởng tìm $$m$$ để xuất hiện đại lượng $$(a - 1)^2$$ khi phân tích $$f(a)$$ thành nhân tử.

Do đó đa thức $$g(a) = -ma^2 + (3 - m)a - 2$$ thỏa mãn $$g(1) = 0 \Rightarrow m = \frac{1}{2};\ n = \frac{9}{2}$$.

**Lời giải.** Vì $$a^2 + b^2 + c^2 = 3$$ nên $$0 < a^2, b^2, c^2 < 3$$, từ đó $$0 < a, b, c < \sqrt{3}$$.

Ta sẽ chứng minh

$$
3a + \frac{2}{a} \ge \frac{1}{2}a^2 + \frac{9}{2}. \quad (4)
$$

Thật vậy, $$(4) \Leftrightarrow (a - 1)^2(4 - a) \ge 0$$ (luôn đúng vì $$0 < a < \sqrt{3}$$).

Do đó (4) đúng.

Tương tự ta có $$3b + \frac{2}{b} \ge \frac{1}{2}b^2 + \frac{9}{2}$$; $$3c + \frac{2}{c} \ge \frac{1}{2}c^2 + \frac{9}{2}$$.

Cộng theo vế các bất đẳng thức trên ta được đpcm.

## Ví dụ 3

Cho ba số thực dương $$a, b, c$$. Chứng minh rằng

$$
\frac{a^3}{2a + 3b} + \frac{b^3}{2b + 3c} + \frac{c^3}{2c + 3a} \ge \frac{1}{5}(a^2 + b^2 + c^2).
$$

**Phân tích.** Ta thấy dấu bằng xảy ra khi $$a = b = c$$.

Ta sẽ tìm $$m, n$$ sao cho

$$
\frac{a^3}{2a + 3b} \ge ma^2 + nb^2. \quad (5)
$$

Dấu bằng ở (5) xảy ra khi $$a = b$$ nên $$m + n = \frac{1}{5} \Leftrightarrow n = \frac{1}{5} - m$$.

Do đó

$$
(5) \Leftrightarrow \frac{a^3}{2a + 3b} \ge ma^2 + \left(\frac{1}{5} - m\right)b^2 \Leftrightarrow (1 - 2m)a^3 - 3ma^2b - 2\left(\frac{1}{5} - m\right)ab^2 - 3\left(\frac{1}{5} - m\right)b^3 \ge 0.
$$

Đặt $$f(a) = (1 - 2m)a^3 - 3ma^2b - 2\left(\frac{1}{5} - m\right)ab^2 - 3\left(\frac{1}{5} - m\right)b^3$$, ($$a > 0;\ b > 0$$).

Vì $$f(b) = 0$$ nên ta có

$$
f(a) = (a - b)\left((1 - 2m)a^2 + (1 - 5m)ab + \left(\frac{3}{5} - 3m\right)b^2\right).
$$

Ta cần tìm $$m$$ để xuất hiện đại lượng $$(a - b)^2$$ khi phân tích $$f(a)$$ thành nhân tử.

Do đó đa thức $$g(a) = (1 - 2m)a^2 + (1 - 5m)ab + \left(\frac{3}{5} - 3m\right)b^2$$ thỏa mãn $$g(b) = 0 \Rightarrow m = \frac{13}{50},\ n = -\frac{3}{50}$$.

**Lời giải.** Ta sẽ chứng minh

$$
\frac{a^3}{2a + 3b} \ge \frac{13}{50}a^2 - \frac{3}{50}b^2. \quad (6)
$$

Thật vậy, $$(6) \Leftrightarrow (a - b)^2\left(\frac{12}{25}a + \frac{9}{50}b\right) \ge 0$$ (luôn đúng vì $$a > 0, b > 0$$).

Do đó (6) đúng.

Tương tự ta có

$$
\frac{b^3}{2b + 3c} \ge \frac{13}{50}b^2 - \frac{3}{50}c^2;\quad \frac{c^3}{2c + 3a} \ge \frac{13}{50}c^2 - \frac{3}{50}a^2.
$$

Cộng theo vế các bất đẳng thức trên ta được đpcm.

## Bài tập

**Bài 1.** Cho ba số thực dương $$a, b, c$$. Chứng minh rằng

$$
\frac{a^4}{(a^2 + b^2)(a + b)} + \frac{b^4}{(b^2 + c^2)(b + c)} + \frac{c^4}{(c^2 + a^2)(c + a)} \ge \frac{1}{4}(a + b + c).
$$

**Bài 2.** Cho hai số thực dương $$a, b$$ thỏa mãn $$a + b = 1$$. Chứng minh rằng

$$
\frac{a^2 + 2b^2}{a + 2b} + \frac{b^2 + 2a^2}{b + 2a} \ge 1.
$$

*(Đề tuyển sinh THPT Chuyên Hoàng Lệ Kha, Tây Ninh năm học 2013 - 2014)*

**Bài 3.** Cho ba số thực dương $$a, b, c$$ thỏa mãn $$a^2 + b^2 + c^2 = 3$$. Chứng minh rằng

a) $$3(a + b + c) + 2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 15$$;

b) $$8(a + b + c) + 5\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 39$$.

**Bài 4.** Cho ba số thực dương $$a, b, c$$ thỏa mãn $$a^3 + b^3 + c^3 = 3$$. Chứng minh rằng

$$
4\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + 5(a^2 + b^2 + c^2) \ge 27.
$$

**Bài 5.** Cho ba số thực dương $$a, b, c$$. Chứng minh rằng

$$
\frac{a}{2a + b + c} + \frac{b}{a + 2b + c} + \frac{c}{a + b + 2c} \le \frac{3}{4}.
$$

*(Đề thi tuyển sinh lớp 10 Chuyên ĐHSP TP. Hồ Chí Minh năm học 2013 - 2014)*

**Bài 6.** Cho ba số thực dương $$a, b, c$$. Chứng minh rằng

a) $$\frac{a(b + c)}{(b + c)^2 + a^2} + \frac{b(c + a)}{(c + a)^2 + b^2} + \frac{c(a + b)}{(a + b)^2 + c^2} \le \frac{6}{5}$$;

b) $$\frac{a^3 + b^3}{2ab} + \frac{b^3 + c^3}{2bc} + \frac{c^3 + a^3}{2ca} \ge a + b + c$$;

c) $$\frac{a^3}{a^2 + b^2 + ab} + \frac{b^3}{b^2 + c^2 + bc} + \frac{c^3}{c^2 + a^2 + ca} \ge \frac{a + b + c}{3}$$;

d) $$\sqrt{5a^2 + 2ab + 2b^2} + \sqrt{2a^2 + 2ab + 5b^2} \ge 3(a + b)$$;

e) $$\frac{(b + c - 3a)^2}{2a^2 + (b + c)^2} + \frac{(a + c - 3b)^2}{2b^2 + (a + c)^2} + \frac{(a + b - 3c)^2}{2c^2 + (a + b)^2} \ge \frac{1}{2}$$;

g) $$\frac{(2a + b + c)^2}{4a^3 + (b + c)^3} + \frac{(2b + c + a)^2}{4b^3 + (c + a)^3} + \frac{(2c + a + b)^2}{4c^3 + (a + b)^3} \le \frac{12}{a + b + c}$$.

**Bài 7.** Cho ba số thực dương $$a, b, c$$ thỏa mãn $$a + b + c = 3$$. Chứng minh rằng

a) $$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} + \frac{2(a^2 + b^2 + c^2)}{3} \ge 5$$;

b) $$6(a^3 + b^3 + c^3) \ge a^2 + b^2 + c^2 + 15$$.
