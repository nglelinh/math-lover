---
layout: ttt_article
title: "Một số bài toán hay liên quan đến tỉ lệ thức"
issue: "194"
order: 20
pages: "2–3"
section: "Giải toán thế nào?"
author: "PGS. TS. Lê Quốc Hán (GV. Khoa Toán Đại học Vinh)"
---

*Tỉ lệ thức và dãy tỉ số bằng nhau là các vấn đề học sinh được học ở lớp 7. Tuy nhiên các bài tập trong sách giáo khoa và sách bài tập khá đơn giản. Trong bài viết này, chúng tôi xin trình bày một số phương pháp thường dùng để giải các bài toán hay thuộc nội dung này.*

## 1. Sử dụng định nghĩa của tỉ số

Đặt $$\dfrac{a}{b} = \dfrac{c}{d} = k \Rightarrow a = bk; \; c = dk$$.

**Bài toán 1.** Cho tỉ lệ thức $$\dfrac{a}{b} = \dfrac{c}{d}$$. Chứng minh rằng $$\dfrac{ab}{cd} = \dfrac{a^2 - b^2}{c^2 - d^2}$$ (với giả thiết các mẫu thức khác $$0$$).

**Lời giải.** Đặt $$\dfrac{a}{b} = \dfrac{c}{d} = k \Rightarrow a = bk; \; c = dk$$.

Do đó

$$\dfrac{ab}{cd} = \dfrac{bk \cdot b}{dk \cdot d} = \dfrac{b^2}{d^2};$$

$$\dfrac{a^2 - b^2}{c^2 - d^2} = \dfrac{b^2k^2 - b^2}{d^2k^2 - d^2} = \dfrac{b^2(k^2 - 1)}{d^2(k^2 - 1)} = \dfrac{b^2}{d^2}.$$

Suy ra $$\dfrac{ab}{cd} = \dfrac{a^2 - b^2}{c^2 - d^2}$$.

**Bài toán 2.** Tìm tất cả các bộ số nguyên dương $$(x, y, z)$$ thỏa mãn đồng thời các điều kiện $$\dfrac{x + y\sqrt{2013}}{y + z\sqrt{2013}}$$ là số hữu tỉ và $$x^2 + y^2 + z^2$$ là số nguyên tố.

*(Đề thi vào lớp 10 THPT chuyên tỉnh Bắc Ninh năm học 2013 - 2014).*

**Lời giải.** Đặt $$\dfrac{x + y\sqrt{2013}}{y + z\sqrt{2013}} = \dfrac{m}{n}$$, với $$m, n \in \mathbb{Z}$$, $$(m, n) = 1$$.

Suy ra $$nx - my = (mz - ny)\sqrt{2013}$$.

- Nếu $$mz \ne ny$$ thì $$\sqrt{2013} = \dfrac{nx - my}{mz - ny}$$ là số hữu tỉ (vô lí).

$$\Rightarrow nx - my = mz - ny = 0$$

$$\Rightarrow \dfrac{x}{y} = \dfrac{m}{n} = \dfrac{y}{z} \Rightarrow xz = y^2.$$

Kết hợp với

$$x^2 + y^2 + z^2 = (x + z)^2 - y^2 = (x + z - y)(x + z + y).$$

Mà $$x^2 + y^2 + z^2$$ là số nguyên tố.

Kết hợp với $$x + z + y > 1$$ ta được $$x + z - y = 1$$ và $$x^2 + y^2 + z^2 = x + y + z$$.

Vậy $$x = y = z = 1$$.

## 2. Sử dụng tính chất của tỉ lệ thức

Ta có $$\dfrac{a}{b} = \dfrac{c}{d} \Leftrightarrow ad = bc$$ ($$b, d \ne 0$$).

**Bài toán 3.** Cho các số nguyên $$x, y$$ thỏa mãn $$\dfrac{x^2 - 1}{2} = \dfrac{y^2 - 1}{3}$$. Chứng minh rằng $$x^2 - y^2$$ chia hết cho $$40$$.

*(Đề thi vào lớp 10 THPT chuyên KHTN Hà Nội năm học 2016 - 2017).*

**Lời giải.** Từ giả thiết suy ra $$3x^2 - 2y^2 = 1$$.

Từ đó suy ra $$3x^2 - 2y^2 \equiv 1 \pmod{8}$$; $$3x^2 - 2y^2 \equiv 1 \pmod{5}$$.

Chú ý rằng $$x^2 \equiv 0, 1, 4 \pmod{8}$$; $$y^2 \equiv 0, 1, 4 \pmod{8}$$.

Do đó $$3x^2 - 2y^2 \equiv 0, 6, 3, 4, 1, 2 \pmod{8}$$.

Suy ra $$3x^2 - 2y^2 \equiv 1 \pmod{8} \Leftrightarrow x^2 \equiv y^2 \equiv 1 \pmod{8}$$.

Do đó $$x^2 - y^2 \vdots 8$$.

Ta lại có $$x^2 \equiv 0, 1, 4 \pmod{5}$$; $$y^2 \equiv 0, 1, 4 \pmod{5}$$.

Suy ra $$3x^2 - 2y^2 \equiv 0, 3, 2, 1 \pmod{5}$$.

Do đó $$3x^2 - 2y^2 \equiv 1 \pmod{5} \Leftrightarrow x^2 \equiv y^2 \equiv 1 \pmod{5}$$.

Suy ra $$x^2 - y^2 \vdots 5$$.

Vì $$(8, 5) = 1$$; $$8 \times 5 = 40$$ nên $$x^2 - y^2 \vdots 40$$.

**Bài toán 4.** Tìm các chữ số $$a, b, c$$ đôi một khác nhau và khác $$0$$ thỏa mãn $$\dfrac{\overline{ab}}{\overline{ca}} = \dfrac{b}{c}$$.

*(Đề thi vào lớp 10 THPT chuyên Quốc học Huế năm học 2010 - 2011).*

**Lời giải.** Ta có $$\dfrac{\overline{ab}}{\overline{ca}} = \dfrac{b}{c}$$, suy ra $$b(a - c) = 10c(a - b) \Rightarrow b(a - c) \vdots 5$$.

Do đó $$b = 5$$ hoặc $$a - c = \pm 5$$.

- Xét $$b = 5$$. Ta có

$$a - c = 2c(a - 5) \Rightarrow 2c = 1 + \dfrac{9}{2a - 9}.$$

Từ đó suy ra $$2a - 9$$ là ước của $$9$$. Suy ra $$2a - 9 \in \{9; 3; 1; -1; -3\}$$.

Từ đó $$(a, b, c) = (6; 5; 2); \; (9; 5; 1)$$.

- Xét $$a - c = 5$$. Ta có

$$b = 2c(c + 5 - b) \Rightarrow 2b = 2c + 9 - \dfrac{9}{2c + 1}.$$

Do đó $$2c + 1 \in \{1; 3; 9\}$$.

Suy ra $$(a; b; c) = (6; 4; 1); \; (9; 8; 4)$$.

- Xét $$a - c = -5$$ (Giải tương tự, ta thấy trường hợp này vô nghiệm).

**Bài toán 5.** Tìm $$x, y$$ thỏa mãn

$$\dfrac{1 + 2y}{18} = \dfrac{1 + 4y}{24} = \dfrac{1 + 6y}{6x}. \qquad (1)$$

**Lời giải.** Ta có $$\dfrac{1 + 2y}{18} = \dfrac{1 + 4y}{24}$$.

Suy ra $$24(1 + 2y) = 18(1 + 4y)$$.

Do đó $$y = \dfrac{1}{4}$$.

Thay $$y = \dfrac{1}{4}$$ vào $$(1)$$ ta được

$$\dfrac{1 + 4 \cdot \dfrac{1}{4}}{24} = \dfrac{1 + 6 \cdot \dfrac{1}{4}}{6x} \Rightarrow x = 5.$$

Vậy $$x = 5$$, $$y = \dfrac{1}{4}$$.

## Bài tập vận dụng

**Bài 1.** Cho tỉ lệ thức $$\dfrac{a}{b} = \dfrac{c}{d}$$. Chứng minh rằng $$\dfrac{(a - b)^4}{(c - d)^4} = \dfrac{a^4 - b^4}{c^4 - d^4}$$, với giả thiết các tỉ lệ thức đều có nghĩa.

**Bài 2.** Cho tỉ lệ thức $$\dfrac{a + b}{b + c} = \dfrac{c + d}{d + a}$$. Chứng minh rằng $$a = c$$ hoặc $$a + b + c + d = 0$$.

**Bài 3.** Tìm các số nguyên dương $$a, b, c$$ thỏa mãn đồng thời các điều kiện $$\dfrac{a - b\sqrt{5}}{b - c\sqrt{5}}$$ là số hữu tỉ và $$a^2 + b^2 + c^2$$ là số nguyên tố.
