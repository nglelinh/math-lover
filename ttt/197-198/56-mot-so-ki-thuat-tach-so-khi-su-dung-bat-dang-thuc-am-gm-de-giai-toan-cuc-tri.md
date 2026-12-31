---
layout: ttt_article
title: "Một số kĩ thuật tách số khi sử dụng bất đẳng thức AM-GM để giải toán cực trị"
slug: mot-so-ki-thuat-tach-so-khi-su-dung-bat-dang-thuc-am-gm-de-giai-toan-cuc-tri
section: "Dành cho các nhà toán học nhỏ"
author: "Mai Văn Năm (GV. THCS Khánh Hồng, Yên Khánh, Ninh Bình)"
issue: "197-198"
month: 9
year: 2019
pages: "56–58"
magazine_pages: "56–58"
order: 560
lang: vi
permalink: /ttt/197-198/mot-so-ki-thuat-tach-so-khi-su-dung-bat-dang-thuc-am-gm-de-giai-toan-cuc-tri/
---

*MAI VĂN NĂM*
*GV. THCS Khánh Hồng, Yên Khánh, Ninh Bình*

*Khi giải các bài toán cực trị có sử dụng bất đẳng thức AM-GM, ta cần biết kĩ thuật tách số để xảy ra dấu đẳng thức, từ đó ta tìm được giá trị nhỏ nhất, giá trị lớn nhất của các biểu thức.*

**Phương pháp giải**

- **Bước 1.** Dự đoán dấu bằng xảy ra (dự đoán điểm rơi).
- **Bước 2.** Tách số sao cho tại điểm rơi, các biểu thức có giá trị bằng nhau.
- **Bước 3.** Áp dụng bất đẳng thức AM-GM để làm triệt tiêu biến hoặc xuất hiện biểu thức đã cho trong giả thiết.

## 1. Kĩ thuật tách số trong các bài toán bất đẳng thức và cực trị mà các biến bình đẳng với nhau

**Bài toán 1.** Cho các số thực dương $$a, b$$ thỏa mãn $$a + b \le 4$$. Tìm giá trị nhỏ nhất của biểu thức

$$
P = \frac{1}{a^2 + b^2} + \frac{25}{ab} + ab.
$$

*(Đề thi tuyển sinh lớp 10 tỉnh Ninh Bình năm học 2018 - 2019)*

**Phân tích.** Do vai trò $$a, b$$ bình đẳng nên ta dự đoán dấu bằng xảy ra khi $$a = b = 2$$.

Khi đó $$ab = 4 < \frac{25}{ab} = \frac{25}{4}$$ nên ta tách theo số nhỏ hơn. Để áp dụng được bất đẳng thức AM–GM thì $$ab = 4 = m \cdot \frac{1}{ab} \Rightarrow m = 16$$ và $$\frac{1}{a^2 + b^2} = \frac{1}{8} = n \cdot \frac{1}{ab} \Rightarrow n = \frac{1}{2}$$.

**Lời giải.** Ta có

$$
P = \left(\frac{1}{a^2 + b^2} + \frac{1}{2ab}\right) + \frac{17}{2ab} + \left(\frac{16}{ab} + ab\right).
$$

Áp dụng bất đẳng thức AM-GM ta có

$$
ab + \frac{16}{ab} \ge 2\sqrt{ab \cdot \frac{16}{ab}} = 8. \quad (1)
$$

$$
a + b \ge 2\sqrt{ab} \Rightarrow ab \le \frac{(a + b)^2}{4} \le \frac{4^2}{4} = 4 \Rightarrow \frac{1}{ab} \ge \frac{1}{4}. \quad (2)
$$

Áp dụng bất đẳng thức $$\frac{1}{x} + \frac{1}{y} \ge \frac{4}{x + y}$$ với $$x, y > 0$$ ta có

$$
\frac{1}{a^2 + b^2} + \frac{1}{2ab} \ge \frac{4}{a^2 + b^2 + 2ab} = \frac{4}{(a + b)^2} \ge \frac{4}{16} = \frac{1}{4}. \quad (3)
$$

Từ $$(1)$$, $$(2)$$ và $$(3)$$ ta có

$$
P \ge \frac{1}{4} + \frac{17}{2} \cdot \frac{1}{4} + 8 \Rightarrow P \ge \frac{83}{8}.
$$

Đẳng thức xảy ra khi

$$
\begin{cases} ab = \dfrac{16}{ab} \\ a = b \\ a + b = 4 \end{cases} \Leftrightarrow a = b = 2.
$$

Vậy $$\operatorname{Min} P = \frac{83}{8}$$ khi $$a = b = 2$$.

**Bài toán 2.** Cho các số thực dương $$a, b$$. Tìm giá trị nhỏ nhất của biểu thức

$$
P = \frac{16\sqrt{ab}}{a + b} + \frac{a^2 + b^2}{ab}.
$$

*(Đề thi tuyển sinh lớp 10 chuyên TP. Hồ Chí Minh năm học 2017 - 2018)*

**Phân tích.** Do vai trò $$a, b$$ bình đẳng nên ta dự đoán dấu bằng xảy ra khi $$a = b$$.

**Lời giải.** Ta có

$$
P = \frac{16\sqrt{ab}}{a + b} + \frac{(a + b)^2 - 2ab}{ab} = \frac{16\sqrt{ab}}{a + b} + \frac{(a + b)^2}{ab} - 2 = \frac{16\sqrt{ab}}{a + b} + \frac{(a + b)^2}{ab} + 4 - 6.
$$

Áp dụng bất đẳng thức AM-GM ta có

$$
\frac{(a + b)^2}{ab} + 4 \ge 2\sqrt{\frac{4(a + b)^2}{ab}} = 4 \cdot \frac{a + b}{\sqrt{ab}}
$$

$$
\Rightarrow P \ge \frac{16\sqrt{ab}}{a + b} + \frac{4(a + b)}{\sqrt{ab}} - 6 \ge 2\sqrt{\frac{16\sqrt{ab}}{a + b} \cdot \frac{4(a + b)}{\sqrt{ab}}} - 6 \Rightarrow P \ge 10.
$$

Vậy $$\operatorname{Min} P = 10$$ khi $$a = b$$.

## 2. Kĩ thuật tách số trong các bài toán bất đẳng thức và cực trị mà các biến không bình đẳng

**Bài toán 3.** Cho các số thực $$a, b$$ thỏa mãn $$a > b > 0$$. Tìm giá trị nhỏ nhất của biểu thức

$$
P = a + \frac{4}{(a - b)(b + 1)^2}.
$$

**Phân tích.** Khi sử dụng bất đẳng thức AM-GM để rút gọn được với mẫu số, ta cần tách số

$$
a = (a - b) + b = (a - b) + \frac{b + 1}{2} + \frac{b + 1}{2} - 1.
$$

**Lời giải.** Áp dụng bất đẳng thức AM-GM ta có

$$
P = (a - b) + \frac{b + 1}{2} + \frac{b + 1}{2} + \frac{4}{(a - b)(b + 1)^2} - 1 \ge 4\sqrt[4]{(a - b) \cdot \frac{b + 1}{2} \cdot \frac{b + 1}{2} \cdot \frac{4}{(a - b)(b + 1)^2}} - 1 = 3.
$$

Đẳng thức xảy ra khi

$$
a - b = \frac{b + 1}{2} = \frac{4}{(a - b)(b + 1)^2}
$$

và $$a + \frac{4}{(a - b)(b + 1)^2} = 3$$ hay $$a = 2$$; $$b = 1$$.

Vậy $$\operatorname{Min} P = 3$$ khi $$a = 2$$; $$b = 1$$.

**Bài toán 4.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$a + b + c = 1$$. Tìm giá trị nhỏ nhất của biểu thức

$$
P = \frac{1}{2 + 4a} + \frac{1}{3 + 9b} + \frac{1}{6 + 36c}.
$$

**Phân tích.** Ta cần tìm các số $$m, n, k$$ sao cho $$4m = 9n = 36k$$ để khi sử dụng bất đẳng thức AM-GM ta có thể sử dụng được giả thiết. Từ đó ta chọn $$m = \frac{1}{16}$$; $$n = \frac{1}{36}$$; $$k = \frac{1}{144}$$.

**Lời giải.** Áp dụng bất đẳng thức AM-GM ta có

$$
\frac{1}{2 + 4a} + \frac{2 + 4a}{16} \ge 2\sqrt{\frac{1}{2 + 4a} \cdot \frac{2 + 4a}{16}} = \frac{1}{2}; \quad (1)
$$

$$
\frac{1}{3 + 9b} + \frac{3 + 9b}{36} \ge \frac{1}{3}; \quad (2)
$$

$$
\frac{1}{6 + 36c} + \frac{6 + 36c}{144} \ge \frac{1}{6}. \quad (3)
$$

Cộng theo vế của $$(1)$$, $$(2)$$, $$(3)$$ ta có

$$
P + \frac{2 + 4a}{16} + \frac{3 + 9b}{36} + \frac{6 + 36c}{144} \ge \frac{1}{2} + \frac{1}{3} + \frac{1}{6}
$$

$$
\Rightarrow P + \frac{1}{4}(a + b + c) + \frac{1}{8} + \frac{1}{12} + \frac{1}{24} \ge 1
$$

$$
\Rightarrow P \ge 1 - \frac{1}{4} \cdot 1 - \frac{1}{4} = \frac{1}{2}.
$$

Đẳng thức xảy ra khi

$$
\begin{cases} \dfrac{1}{2 + 4a} = \dfrac{2 + 4a}{16} \\ \dfrac{1}{3 + 9b} = \dfrac{3 + 9b}{36} \\ \dfrac{1}{6 + 36c} = \dfrac{6 + 36c}{144} \\ a + b + c = 1 \end{cases} \Leftrightarrow \begin{cases} a = \dfrac{1}{2} \\ b = \dfrac{1}{3} \\ c = \dfrac{1}{6}. \end{cases}
$$

Vậy $$\operatorname{Min} P = \frac{1}{2}$$ khi $$a = \frac{1}{2}$$; $$b = \frac{1}{3}$$; $$c = \frac{1}{6}$$.

**Bài toán 5.** Cho các số thực dương $$a, b$$ thỏa mãn $$a + 2b \ge 5$$. Tìm giá trị nhỏ nhất của biểu thức

$$
P = 2a + 3b + \frac{1}{a} + \frac{4}{b}.
$$

**Lời giải.** Áp dụng bất đẳng thức AM-GM ta có

$$
P = \left(a + \frac{1}{a}\right) + \left(b + \frac{4}{b}\right) + (a + 2b) \ge 2\sqrt{a \cdot \frac{1}{a}} + 2\sqrt{b \cdot \frac{4}{b}} + 5 \Rightarrow P \ge 11.
$$

Vậy $$\operatorname{Min} P = 11$$ khi $$a = 1$$; $$b = 2$$.

## 3. Kĩ thuật tách số trong các bài toán bất đẳng thức và cực trị chỉ có một biến

**Bài toán 6.** Cho $$x \ge 3$$. Tìm giá trị nhỏ nhất của biểu thức

$$
P = \frac{2x^2 - x + 9}{2x}.
$$

**Lời giải.** Áp dụng bất đẳng thức AM-GM ta có

$$
P = \left(\frac{x}{2} + \frac{9}{2x}\right) + \frac{x}{2} - \frac{1}{2} \Rightarrow P \ge 2\sqrt{\frac{x}{2} \cdot \frac{9}{2x}} + \frac{3}{2} - \frac{1}{2} = 4.
$$

Đẳng thức xảy ra khi $$x = 3$$.

Vậy $$\operatorname{Min} P = 4$$ khi $$x = 3$$.

**Bài toán 7.** Tìm giá trị lớn nhất của biểu thức

$$
A = 3\sqrt{2x - 1} + x\sqrt{5 - 4x^2} \quad \text{với } \frac{1}{2} \le x \le \frac{\sqrt{5}}{2}.
$$

**Lời giải.** Áp dụng bất đẳng thức AM-GM ta có

$$
x\sqrt{5 - 4x^2} = \sqrt{x^2(5 - 4x^2)} \le \frac{x^2 + 5 - 4x^2}{2} = \frac{5 - 3x^2}{2}.
$$

$$
3\sqrt{2x - 1} \le 3 \cdot \frac{1 + 2x - 1}{2} = 3x \le 3 \cdot \frac{x^2 + 1}{2}.
$$

Suy ra

$$
A \le \frac{5 - 3x^2}{2} + \frac{3x^2 + 3}{2} = 4.
$$

Đẳng thức xảy ra khi

$$
\begin{cases} x^2 = 5 - 4x^2 \\ 1 = 2x - 1 \end{cases} \Leftrightarrow x = 1.
$$

Vậy $$\operatorname{Max} A = 4$$ khi $$x = 1$$.

## Bài tập vận dụng

**Bài 1.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$ab + bc + ca = abc$$. Chứng minh rằng

$$
\frac{a^2}{a + bc} + \frac{b^2}{b + ca} + \frac{c^2}{c + ab} \ge \frac{a + b + c}{4}.
$$

**Bài 2.** Cho các số thực dương $$a, b$$. Chứng minh rằng

$$
\frac{1}{a^3} + \frac{a^3}{b^3} + b^3 \ge \frac{1}{a} + \frac{a}{b} + b.
$$

**Bài 3.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$a + b + c = 3$$. Chứng minh rằng

$$
\frac{4}{(a + b)^3} + \frac{4}{(b + c)^3} + \frac{4}{(c + a)^3} \ge \frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}.
$$

**Bài 4.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$a + b + c = 1$$. Chứng minh rằng

$$
\frac{1}{ac} + \frac{1}{bc} \ge 16.
$$

**Bài 5.** Cho $$a, b, c$$ là độ dài ba cạnh của tam giác thỏa mãn $$a + b + c = 12$$. Tìm giá trị nhỏ nhất của biểu thức

$$
M = \frac{a}{b + c - a} + \frac{4b}{c + a - b} + \frac{9c}{a + b - c}.
$$

*(Đề thi Olympic toán Hà Nội mở rộng năm 2017)*

**Bài 6.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$a + 2b + 3c = 18$$. Chứng minh rằng

$$
\frac{2b + 3c + 5}{1 + a} + \frac{3c + a + 5}{1 + 2b} + \frac{a + 2b + 5}{1 + 3c} \ge \frac{51}{7}.
$$

**Bài 7.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$5(a^2 + b^2 + c^2) = 6(ab + bc + ca)$$. Chứng minh rằng

$$
\sqrt{2(a + b + c)} - (b^2 + c^2) \le \frac{3}{2}.
$$

**Bài 8.** Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức

$$
A = \frac{x^2}{x^2 - 5x + 7}.
$$

**Bài 9.** Cho số thực $$x$$ thỏa mãn $$0 < x < \frac{1}{2}$$. Tìm giá trị nhỏ nhất của biểu thức

$$
A = \frac{2 - x}{1 - 2x} + \frac{1 + 2x}{3x}.
$$

*(Đề thi chọn học sinh giỏi TP. Hồ Chí Minh năm học 2013 - 2014)*

**Bài 10.** Cho các số thực dương $$a, b$$. Tìm giá trị nhỏ nhất của biểu thức

$$
P = \frac{ab}{a^2 + b^2} + \left(\frac{1}{a} + \frac{1}{b}\right)\sqrt{2(a^2 + b^2)}.
$$

*(Đề thi tuyển sinh lớp 10 chuyên tỉnh Bà Rịa - Vũng Tàu năm học 2017 - 2018)*

**Bài 11.** Cho các số thực dương $$a, b$$ thỏa mãn $$a + b = 1$$. Tìm giá trị nhỏ nhất của biểu thức

$$
P = \frac{1}{a^2 + ab + b^2} + \frac{4a^2b^2 + 1}{ab}.
$$
