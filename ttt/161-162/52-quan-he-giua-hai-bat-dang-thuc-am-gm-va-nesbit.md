---
layout: ttt_article
title: "Quan hệ giữa hai bất đẳng thức AM-GM và Nesbit"
slug: "quan-he-giua-hai-bat-dang-thuc-am-gm-va-nesbit"
issue: "161-162"
month: 9
year: 2016
order: 520
pages: "52–53"
magazine_pages: "52–53"
section: "Học ra sao? Giải toán thế nào?"
author: "Ngô Văn Thái (GV. THPT Phạm Quang Thẩm, Vũ Thư, Thái Bình)"
lang: vi
permalink: /ttt/161-162/quan-he-giua-hai-bat-dang-thuc-am-gm-va-nesbit/
---

*Bất đẳng thức AM-GM và bất đẳng thức Nesbit ba biến là một cặp bất đẳng thức đẹp, có nhiều ứng dụng khi giải các bài toán về bất đẳng thức. Mỗi bất đẳng thức đều có cách chứng minh độc lập với nhau. Trong bài viết này chúng ta sẽ sử dụng bất đẳng thức này để chứng minh bất đẳng thức kia và ngược lại, đồng thời cũng đưa ra một số ví dụ, bài tập hay và khó được chứng minh nhờ áp dụng hai bất đẳng thức này.*

- **Bất đẳng thức AM-GM ba biến:** Với $$a, b, c$$ là ba số thực không âm thì

$$a^3 + b^3 + c^3 \ge 3abc.$$

- **Bất đẳng thức Nesbit ba biến:** Với $$a, b, c$$ là ba số thực dương thì

$$M = \frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge \frac{3}{2}.$$

## 1. Sử dụng bất đẳng thức AM-GM để chứng minh bất đẳng thức Nesbit

Đặt

$$P = \frac{b}{b + c} + \frac{c}{c + a} + \frac{a}{a + b}; \qquad Q = \frac{c}{b + c} + \frac{a}{c + a} + \frac{b}{a + b}.$$

Dễ thấy $$P + Q = 3$$.

Theo bất đẳng thức AM-GM ta có

$$M + P = \frac{a + b}{b + c} + \frac{b + c}{c + a} + \frac{c + a}{a + b} \ge 3\sqrt[3]{\frac{(a + b)(b + c)(c + a)}{(b + c)(c + a)(a + b)}} = 3. \qquad (1)$$

$$M + Q = \frac{a + c}{b + c} + \frac{b + a}{c + a} + \frac{c + b}{a + b} \ge 3\sqrt[3]{\frac{(a + c)(b + a)(c + b)}{(b + c)(c + a)(a + b)}} = 3. \qquad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra

$$M + P + M + Q \ge 6 \Leftrightarrow 2M \ge 3 \Leftrightarrow M \ge \frac{3}{2}.$$

Đẳng thức xảy ra khi và chỉ khi $$a = b = c$$.

## 2. Sử dụng bất đẳng thức Nesbit để chứng minh bất đẳng thức AM-GM ba biến

- Nếu trong ba số $$a, b, c$$ có ít nhất một số bằng 0, ta có đpcm.
- Nếu $$a, b, c > 0$$, áp dụng bất đẳng thức AM-GM và bất đẳng thức Nesbit ta có

$$\frac{a^3 + b^3 + c^3}{2abc} = \frac{a^2}{2bc} + \frac{b^2}{2ca} + \frac{c^2}{2ab} \ge \frac{a^2}{b^2 + c^2} + \frac{b^2}{c^2 + a^2} + \frac{c^2}{a^2 + b^2} \ge \frac{3}{2}$$

$$\Leftrightarrow a^3 + b^3 + c^3 \ge 3abc.$$

## 3. Một số ví dụ

**Ví dụ 1.** Gọi $$a, b, c$$ là độ dài ba cạnh của một tam giác. Chứng minh rằng

$$(a + b)(b + c)(c + a) \ge 8(a + b - c)(b + c - a)(c + a - b).$$

**Lời giải.** Theo bất đẳng thức Nesbit ta có

$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge \frac{3}{2}$$

$$\Leftrightarrow \frac{3}{2} \ge 3 - \left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}\right)$$

$$\Leftrightarrow \frac{3}{2} \ge \left(1 - \frac{a}{b + c}\right) + \left(1 - \frac{b}{c + a}\right) + \left(1 - \frac{c}{a + b}\right)$$

$$\Leftrightarrow \frac{3}{2} \ge \frac{b + c - a}{b + c} + \frac{c + a - b}{c + a} + \frac{a + b - c}{a + b}. \qquad (1)$$

Vì $$a, b, c$$ là độ dài ba cạnh của một tam giác nên $$a + b - c > 0, b + c - a > 0, c + a - b > 0$$.

Áp dụng bất đẳng thức AM-GM ta có

$$\frac{b + c - a}{b + c} + \frac{c + a - b}{c + a} + \frac{a + b - c}{a + b} \ge 3\sqrt[3]{\frac{(b + c - a)(c + a - b)(a + b - c)}{(b + c)(c + a)(a + b)}}. \qquad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra đpcm.

**Ví dụ 2.** Cho $$a, b, c$$ là ba số thực dương. Chứng minh rằng

$$A = \frac{a^2}{b^2 + bc + c^2} + \frac{b^2}{c^2 + ca + a^2} + \frac{c^2}{a^2 + ab + b^2} \ge 1.$$

**Lời giải.** Áp dụng bất đẳng thức AM-GM và bất đẳng thức Nesbit ta có

$$\begin{aligned}
A &\ge \frac{a^2}{b^2 + \dfrac{b^2 + c^2}{2} + c^2} + \frac{b^2}{c^2 + \dfrac{c^2 + a^2}{2} + a^2} + \frac{c^2}{a^2 + \dfrac{a^2 + b^2}{2} + b^2} \\
&\ge \frac{2}{3}\left(\frac{a^2}{b^2 + c^2} + \frac{b^2}{c^2 + a^2} + \frac{c^2}{a^2 + b^2}\right) \ge \frac{2}{3} \cdot \frac{3}{2} = 1.
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi $$a = b = c$$.

**Ví dụ 3.** Cho $$a, b, c$$ là ba số thực dương. Chứng minh rằng

$$B = \frac{a^2 + (b + c)^2}{a(b + c)} + \frac{b^2 + (c + a)^2}{b(c + a)} + \frac{c^2 + (a + b)^2}{c(a + b)} \ge \frac{15}{2}.$$

**Lời giải.** Áp dụng bất đẳng thức AM-GM và bất đẳng thức Nesbit ta có

$$\begin{aligned}
B &= \left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}\right) + \left(\frac{b + c}{a} + \frac{c + a}{b} + \frac{a + b}{c}\right) \\
&\ge \left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}\right) + \left(\frac{2\sqrt{bc}}{a} + \frac{2\sqrt{ca}}{b} + \frac{2\sqrt{ab}}{c}\right) \\
&\ge \frac{3}{2} + 6 = \frac{15}{2}.
\end{aligned}$$

Dấu bằng xảy ra khi và chỉ khi $$a = b = c$$.

**Ví dụ 4.** Cho $$a, b, c$$ là ba số thực dương thỏa mãn $$abc = 1$$. Chứng minh rằng

$$\frac{a^2}{b + c} + \frac{b^2}{c + a} + \frac{c^2}{a + b} \ge \frac{3}{2}.$$

**Lời giải.** Theo bất đẳng thức Nesbit ta có

$$(a + b + c)\left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}\right) \ge \frac{3}{2}(a + b + c)$$

$$\Rightarrow \left(\frac{a^2}{b + c} + a\right) + \left(\frac{b^2}{c + a} + b\right) + \left(\frac{c^2}{a + b} + c\right) \ge \frac{3}{2}(a + b + c)$$

$$\Rightarrow \frac{a^2}{b + c} + \frac{b^2}{c + a} + \frac{c^2}{a + b} \ge \frac{a + b + c}{2} \ge \frac{3\sqrt[3]{abc}}{2} = \frac{3}{2}.$$

Đẳng thức xảy ra khi và chỉ khi $$a = b = c = 1$$.

**Ví dụ 5.** Cho $$a, b, c > 0$$ thỏa mãn $$abc = 1$$. Chứng minh rằng

$$C = \frac{1}{a^3(b + c)} + \frac{1}{b^3(c + a)} + \frac{1}{c^3(a + b)} \ge \frac{3}{2}.$$

**Lời giải.** Vì $$a, b, c > 0, abc = 1$$ nên

$$C = \frac{\left(\dfrac{1}{a}\right)^2}{a\left(\dfrac{1}{ac} + \dfrac{1}{ab}\right)} + \frac{\left(\dfrac{1}{b}\right)^2}{b\left(\dfrac{1}{ab} + \dfrac{1}{bc}\right)} + \frac{\left(\dfrac{1}{c}\right)^2}{c\left(\dfrac{1}{bc} + \dfrac{1}{ac}\right)} = \frac{\left(\dfrac{1}{a}\right)^2}{\dfrac{1}{b} + \dfrac{1}{c}} + \frac{\left(\dfrac{1}{b}\right)^2}{\dfrac{1}{c} + \dfrac{1}{a}} + \frac{\left(\dfrac{1}{c}\right)^2}{\dfrac{1}{a} + \dfrac{1}{b}} \ge \frac{3}{2}.$$

Đẳng thức xảy ra khi và chỉ khi $$a = b = c = 1$$.

**Ví dụ 6.** Cho ba số thực dương $$a, b, c$$. Chứng minh rằng

$$D = \frac{a^3 - 2a + 2}{b + c} + \frac{b^3 - 2b + 2}{c + a} + \frac{c^3 - 2c + 2}{a + b} \ge \frac{3}{2}.$$

**Lời giải.** Theo bất đẳng thức AM-GM ba biến ta có

$$a^3 + 1 + 1 \ge 3a \Leftrightarrow a^3 - 2a + 2 \ge a \Leftrightarrow \frac{a^3 - 2a + 2}{b + c} \ge \frac{a}{b + c}.$$

Chứng minh tương tự ta có

$$\frac{b^3 - 2b + 2}{c + a} \ge \frac{b}{c + a}; \qquad \frac{c^3 - 2c + 2}{a + b} \ge \frac{c}{a + b}.$$

Vậy

$$D \ge \frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} \ge \frac{3}{2} \quad (\text{theo bất đẳng thức Nesbit}).$$

Đẳng thức xảy ra khi và chỉ khi $$a = b = c = 1$$.

## Bài tập vận dụng

**Bài 1.** Cho $$a, b, c$$ là ba số thực dương. Chứng minh rằng

$$E = \frac{a^2}{(b + c)^2} + \frac{b^2}{(c + a)^2} + \frac{c^2}{(a + b)^2} \ge \frac{3}{4}.$$

**Bài 2.** Gọi $$a, b, c$$ là độ dài ba cạnh của một tam giác. Chứng minh rằng

$$G = \sqrt{\frac{a}{b + c - a}} + \sqrt{\frac{b}{c + a - b}} + \sqrt{\frac{c}{a + b - c}} \ge 3.$$

**Bài 3.** Cho $$a, b, c$$ là ba số thực dương thỏa mãn $$abc = 1$$. Chứng minh rằng

$$\frac{c}{a} + \frac{a}{b} + \frac{b}{c} \ge 2\left[\frac{1}{a^2(b^2 + 1)} + \frac{1}{b^2(c^2 + 1)} + \frac{1}{c^2(a^2 + 1)}\right] \ge 3.$$

## Đọc lại cho đúng

Trong số báo 159+160, chuyên mục Học ra sao? Giải toán thế nào? có bài viết *Sử dụng phương pháp đánh giá để giải hệ phương trình* của hai tác giả: Lê Đức Thuận (Phó Trưởng phòng Giáo dục và Đào tạo Hoàn Kiếm, Hà Nội) và Cao Văn Dũng (GV. THPT Tây Hồ, Q. Tây Hồ, Hà Nội). Thành thật xin lỗi bạn đọc.

**TTT**
