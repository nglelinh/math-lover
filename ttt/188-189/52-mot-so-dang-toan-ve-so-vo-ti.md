---
layout: ttt_article
title: "Một số dạng toán về số vô tỉ"
slug: mot-so-dang-toan-ve-so-vo-ti
section: "Vượt vũ môn"
author: "Lê Văn Quynh (Phó Hiệu trưởng THCS Yên Phong, Yên Phong, Bắc Ninh)"
issue: "188-189"
month: 11
year: 2018
order: 520
pages: "52-53"
magazine_pages: "52-53"
lang: vi
permalink: /ttt/188-189/mot-so-dang-toan-ve-so-vo-ti/
---

*Các dạng toán về số vô tỉ xuất hiện nhiều trong các đề thi học sinh giỏi, đề thi vào lớp 10 THPT. Bài viết này giúp chúng ta có phương pháp để giải một số dạng toán về số vô tỉ. Sau đây là một số định nghĩa và nhận xét.*

- Số hữu tỉ là số viết được dưới dạng $$\frac{a}{b}$$, với $$a, b$$ là các số nguyên và $$b \ne 0$$.
- Số vô tỉ là các số thập phân vô hạn không tuần hoàn.
- Nếu $$x$$ là số nguyên dương không là số chính phương thì $$\sqrt{x}$$ là số vô tỉ.
- Nếu $$x$$ là số tự nhiên và $$\sqrt{x}$$ là số hữu tỉ thì $$x$$ là số chính phương.
- Trong các bài toán sau ta thường biến đổi các đẳng thức trong giả thiết về dạng $$a\sqrt{n} = b$$, với $$n$$ là số tự nhiên không là số chính phương và $$a, b$$ là số hữu tỉ. Từ đó suy ra $$a = b = 0$$.

*Sau đây là một số bài toán minh họa:*

## Dạng 1. Chứng minh một số là số hữu tỉ hay là số vô tỉ

### Bài toán 1

Chứng minh rằng tổng của một số hữu tỉ và một số vô tỉ là số vô tỉ.

**Lời giải.** Giả sử tổng của một số hữu tỉ và một số vô tỉ là số hữu tỉ. Gọi $$a$$ là số hữu tỉ và $$b$$ là số vô tỉ. Đặt $$c = a + b$$ thì $$b = c - a$$. Vì $$a$$ và $$c$$ là số hữu tỉ nên $$b$$ là số hữu tỉ (mâu thuẫn với điều giả sử).

Vậy tổng của một số hữu tỉ và một số vô tỉ là số vô tỉ.

### Bài toán 2

Chứng minh rằng $$\sqrt{1 + \sqrt{3}}$$ là số vô tỉ.

**Lời giải.** Giả sử $$\sqrt{1 + \sqrt{3}}$$ là số hữu tỉ. Đặt $$x = \sqrt{1 + \sqrt{3}}$$, ta có $$1 + \sqrt{3} = x^2 \Leftrightarrow \sqrt{3} = x^2 - 1$$.

Vì $$x \in \mathbb{Q}, 1 \in \mathbb{Q}$$ nên $$\sqrt{3} = x^2 - 1 \in \mathbb{Q}$$ (vô lí vì $$3$$ không phải là số chính phương nên $$\sqrt{3}$$ là số vô tỉ).

Do đó điều giả sử là sai. Vậy $$\sqrt{1 + \sqrt{3}}$$ là số vô tỉ.

### Bài toán 3

Chứng minh rằng $$\sqrt{2} + \sqrt{3} + \sqrt{5}$$ là số vô tỉ.

**Lời giải.** Giả sử $$a = \sqrt{2} + \sqrt{3} + \sqrt{5}$$ là số hữu tỉ. Suy ra $$\sqrt{2} + \sqrt{3} = a - \sqrt{5}$$

$$
\Rightarrow (\sqrt{2} + \sqrt{3})^2 = (a - \sqrt{5})^2
$$

$$
\Rightarrow 5 + 2\sqrt{6} = a^2 + 5 - 2a\sqrt{5}
$$

$$
\Rightarrow \sqrt{6} + a\sqrt{5} = \frac{a^2}{2} \Rightarrow (\sqrt{6} + a\sqrt{5})^2 = \left(\frac{a^2}{2}\right)^2
$$

$$
\Rightarrow \sqrt{30} = \frac{\frac{a^4}{4} - 6 - 5a^2}{2a}.
$$

Suy ra $$\sqrt{30}$$ là số hữu tỉ (vô lí vì $$\sqrt{30}$$ là số vô tỉ). Do đó điều giả sử là sai.

Vậy $$\sqrt{2} + \sqrt{3} + \sqrt{5}$$ là số vô tỉ.

## Dạng 2. Tìm số hữu tỉ thỏa mãn điều kiện cho trước

### Bài toán 4

Tìm các số hữu tỉ $$a$$ và $$b$$ thỏa mãn: $$\frac{3}{a + b\sqrt{3}} - \frac{2}{a - b\sqrt{3}} = 7 - 20\sqrt{3}$$.

**Lời giải.** ĐKXĐ: $$a \ne \pm b\sqrt{3}$$.

Ta có:

$$
\frac{3}{a + b\sqrt{3}} - \frac{2}{a - b\sqrt{3}} = 7 - 20\sqrt{3}
$$

$$
\Leftrightarrow \frac{3(a - b\sqrt{3}) - 2(a + b\sqrt{3})}{(a + b\sqrt{3})(a - b\sqrt{3})} = 7 - 20\sqrt{3}
$$

$$
\Leftrightarrow \frac{3a - 3b\sqrt{3} - 2a - 2b\sqrt{3}}{a^2 - 3b^2} = 7 - 20\sqrt{3}
$$

$$
\Leftrightarrow a - 5b\sqrt{3} = (a^2 - 3b^2)(7 - 20\sqrt{3})
$$

$$
\Leftrightarrow a - 5b\sqrt{3} = 7a^2 - 20a^2\sqrt{3} - 21b^2 + 60b^2\sqrt{3}
$$

$$
\Leftrightarrow (60b^2 - 20a^2 + 5b)\sqrt{3} = a - 7a^2 + 21b^2. \quad (1)
$$

- Nếu $$60b^2 - 20a^2 + 5b \ne 0$$ thì từ (1) suy ra $$\sqrt{3} = \frac{a - 7a^2 + 21b^2}{60b^2 - 20a^2 + 5b} \in \mathbb{Q}$$ (vô lí).
- Nếu $$60b^2 - 20a^2 + 5b = 0$$ thì từ (1) suy ra:

$$
\begin{cases} 60b^2 - 20a^2 + 5b = 0 \\ a - 7a^2 + 21b^2 = 0. \end{cases}
$$

Giải hệ trên ta được $$(a; b) = (7; 4)$$ (thỏa mãn).

Vậy $$(a; b) = (7; 4)$$.

### Bài toán 5

Tìm các số tự nhiên $$a$$ và $$b$$ thỏa mãn $$\sqrt{a\sqrt{7}} - \sqrt{b\sqrt{7}} = \sqrt{11\sqrt{7} - 28}$$.

**Lời giải.** ĐKXĐ: $$a, b \ge 0$$.

Ta có $$\sqrt{a\sqrt{7}} - \sqrt{b\sqrt{7}} = \sqrt{11\sqrt{7} - 28}$$

$$
\Rightarrow a\sqrt{7} + b\sqrt{7} - 2\sqrt{7ab} = 11\sqrt{7} - 28
$$

$$
\Rightarrow a + b - 2\sqrt{ab} = 11 - 4\sqrt{7}
$$

$$
\Rightarrow a + b - 11 = 2\sqrt{ab} - 4\sqrt{7} \quad (*)
$$

$$
\Rightarrow (a + b - 11)^2 = (2\sqrt{ab} - 4\sqrt{7})^2
$$

$$
\Rightarrow (a + b - 11)^2 = 4ab - 16\sqrt{7ab} + 112
$$

$$
\Rightarrow \sqrt{7ab} = \frac{4ab + 112 - (a + b - 11)^2}{16}. \quad (1)
$$

Ta lại có $$\frac{4ab + 112 - (a + b - 11)^2}{16} \in \mathbb{Q}$$ (2).

Từ (1) và (2) suy ra $$7ab$$ là số chính phương. Đặt $$ab = 7t^2$$ ($$t \in \mathbb{N}$$).

Thay $$ab = 7t^2$$ vào ($$*$$) ta được:

$$
a + b - 11 = 2t\sqrt{7} - 4\sqrt{7} \Rightarrow (2t - 4)\sqrt{7} = a + b - 11. \quad (3)
$$

- Nếu $$t \ne 2$$ thì từ (3) suy ra $$\sqrt{7} = \frac{a + b - 11}{2t - 4} \in \mathbb{Q}$$ (Vô lí, vì $$\sqrt{7}$$ là số vô tỉ).
- Nếu $$t = 2$$ thì từ (3) suy ra:

$$
\begin{cases} 2t - 4 = 0 \\ a + b - 11 = 0 \end{cases} \Leftrightarrow \begin{cases} t = 2 \\ a + b - 11 = 0 \end{cases} \Leftrightarrow \begin{cases} ab = 28 \\ a + b - 11 = 0. \end{cases}
$$

Giải hệ trên ta được $$(a; b) = (7; 4)$$ (thỏa mãn).

Vậy $$(a; b) = (7; 4)$$.

### Bài toán 6

Tìm tất cả các bộ số nguyên dương $$(x; y; z)$$ thỏa mãn $$\frac{x + y\sqrt{2013}}{y + z\sqrt{2013}}$$ là số hữu tỉ đồng thời $$x^2 + y^2 + z^2$$ là số nguyên tố.

**Lời giải.** Ta có $$\frac{x + y\sqrt{2013}}{y + z\sqrt{2013}}$$ là số hữu tỉ nên ta đặt

$$
\frac{x + y\sqrt{2013}}{y + z\sqrt{2013}} = \frac{m}{n} \quad (m, n \in \mathbb{N}^*, (m, n) = 1).
$$

Suy ra $$nx - my = \sqrt{2013}(mz - ny)$$ (1).

- Nếu $$mz - ny \ne 0$$ thì từ (1), suy ra $$\sqrt{2013} = \frac{nx - my}{mz - ny} \in \mathbb{Q}$$ (vô lí, vì $$\sqrt{2013}$$ là số vô tỉ).
- Nếu $$mz - ny = 0$$ thì từ (1), suy ra:

$$
\begin{cases} nx - my = 0 \\ mz - ny = 0 \end{cases} \Rightarrow \begin{cases} nx = my \\ mz = ny \end{cases}
$$

$$
\Rightarrow mnxz = mny^2 \Rightarrow xz = y^2.
$$

Ta lại có $$x^2 + y^2 + z^2 = (x + z)^2 - 2xz + y^2 = (x + z)^2 - y^2 = (x + y + z)(x - y + z)$$.

Vì $$x^2 + y^2 + z^2$$ là số nguyên tố và $$x + y + z$$ là số nguyên lớn hơn $$1$$ nên $$x - y + z > 0$$.

Suy ra $$x - y + z = 1$$ và $$x + y + z$$ là số nguyên tố. Do đó $$x^2 + y^2 + z^2 = x + y + z$$.

Vì $$x, y, z$$ là các số nguyên dương nên $$x^2 \ge x, y^2 \ge y, z^2 \ge z$$. Suy ra $$x^2 + y^2 + z^2 \ge x + y + z$$.

Đẳng thức xảy ra khi $$x^2 = x, y^2 = y, z^2 = z$$. Suy ra $$x = y = z = 1$$. Thử lại thấy đúng.

Vậy $$(x; y; z) = (1; 1; 1)$$.

## Bài tập vận dụng

**Bài 1.** Cho phương trình $$x^3 + ax^2 + bx - 1 = 0$$. Tìm các số hữu tỉ $$a, b$$ sao cho phương trình có nghiệm là $$x = 2 - \sqrt{3}$$.

**Bài 2.** Tìm số nguyên $$m$$ để $$\sqrt{m^2 + m + 23}$$ là số hữu tỉ.

**Bài 3.** Giải phương trình nghiệm nguyên:

$$
\frac{11}{5}x - \sqrt{2x + 1} = 3y - \sqrt{4y - 1} + 2.
$$
