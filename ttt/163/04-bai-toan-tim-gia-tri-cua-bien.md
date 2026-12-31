---
layout: ttt_article
title: "Bài toán tìm giá trị của biến để giá trị của biểu thức là số nguyên"
slug: "bai-toan-tim-gia-tri-cua-bien"
section: "Học ra sao? Giải toán thế nào?"
author: "Trịnh Phong Quang"
issue: 163
month: 10
year: 2016
magazine_pages: "4-5"
lang: vi
permalink: /ttt/163/bai-toan-tim-gia-tri-cua-bien/
---

*Trịnh Phong Quang (GV. THCS Quảng Lạc, Nho Quan, Ninh Bình)*

*Trong các kì thi chọn học sinh giỏi lớp 9, thi tuyển sinh vào THPT, chúng ta thường gặp bài toán rút gọn biểu thức chứa biến dưới dấu căn bậc hai và tìm các giá trị nguyên của biến (hoặc tìm các giá trị của biến) để giá trị của biểu thức là số nguyên. Bài viết này chúng ta sẽ xét một số dạng toán đó qua các ví dụ minh họa.*

**Nhận xét.** Với $$n$$ là số nguyên dương và $$n$$ không là số chính phương thì $$\sqrt{n}$$ là số vô tỉ.

*Chứng minh.* Giả sử $$\sqrt{n}$$ là số hữu tỉ. Đặt $$\sqrt{n} = \frac{a}{b}$$; $$a, b \in \mathbb{N}$$; $$(a, b) = 1$$; $$b \ne 0$$.

Suy ra $$a^2 = n \cdot b^2$$. Vì $$n$$ là số nguyên dương, $$n$$ không là số chính phương nên tồn tại một số nguyên tố $$p$$ nào đó là ước của $$n$$ và không là ước của $$n^2$$.

Suy ra $$a^2 \vdots p \Rightarrow a \vdots p \Rightarrow a^2 \vdots p^2 \Rightarrow b \vdots p$$ (mâu thuẫn với giả thiết $$(a, b) = 1$$). Do đó điều giả sử là sai. Vậy $$\sqrt{n}$$ là số vô tỉ.

**Ví dụ 1.** Cho biểu thức:

$$E = \frac{2\sqrt{x} - 9}{x - 5\sqrt{x} + 6} - \frac{\sqrt{x} + 3}{\sqrt{x} - 2} - \frac{2\sqrt{x} + 1}{3 - \sqrt{x}}; \qquad \text{với } x \ge 0; x \ne 4; x \ne 9.$$

a) Rút gọn biểu thức $$E$$.

b) Tìm các giá trị nguyên của $$x$$ để giá trị của biểu thức $$E$$ nguyên.

**Lời giải.**

a) Biến đổi ta được $$E = \frac{\sqrt{x} + 1}{\sqrt{x} - 3}$$.

b) Ta có $$E = \frac{\sqrt{x} + 1}{\sqrt{x} - 3} = 1 + \frac{4}{\sqrt{x} - 3}$$.

- Nếu $$x$$ không là số chính phương thì $$\sqrt{x}$$ là số vô tỉ. Suy ra $$E$$ là số vô tỉ (loại).
- Nếu $$x$$ là số chính phương thì $$\sqrt{x}$$ là số nguyên nên để $$E$$ có giá trị nguyên thì $$4 \vdots (\sqrt{x} - 3)$$. Mà $$\sqrt{x} - 3 \ge -3$$ nên:

$$(\sqrt{x} - 3) \in \{-2; -1; 1; 2; 4\} \Rightarrow \sqrt{x} \in \{1; 2; 4; 5; 7\} \Rightarrow x \in \{1; 4; 16; 25; 49\}.$$

Kết hợp với ĐKXĐ ta được $$x = 1; 16; 25; 49$$.

**Ví dụ 2.** Cho biểu thức:

$$A = \left(\frac{6x + 4}{3\sqrt{3x^3} - 8} - \frac{\sqrt{3x}}{3x + 2\sqrt{3x} + 4}\right)\left(\frac{1 + 3\sqrt{3x^3}}{1 + \sqrt{3x}} - \sqrt{3x}\right).$$

a) Rút gọn biểu thức $$A$$.

b) Tìm các giá trị nguyên của $$x$$ để biểu thức $$A$$ nhận giá trị nguyên. *(Đề thi chọn học sinh giỏi lớp 9, Thừa Thiên - Huế năm học 2006 - 2007)*

**Lời giải.** ĐKXĐ: $$x \ge 0; x \ne \frac{4}{3}$$.

a) $$A = \frac{3x - 2\sqrt{3x} + 1}{\sqrt{3x} - 2} = \frac{3x - 3}{\sqrt{3x} - 2} - 2$$.

b)

- Nếu $$3x = 3$$ hay $$x = 1$$ thì $$A = -2$$.
- Nếu $$x \ne 1$$ và $$3x$$ không là số chính phương thì $$\sqrt{3x}$$ là số vô tỉ. Suy ra $$A$$ là số vô tỉ (loại).
- Nếu $$3x$$ là số chính phương thì $$\sqrt{3x}$$ là số nguyên nên để $$A$$ có giá trị nguyên thì:

$$(3x - 3) \vdots (\sqrt{3x} - 2) \Rightarrow ((\sqrt{3x} - 2)(\sqrt{3x} + 2) + 1) \vdots (\sqrt{3x} - 2)$$

$$\Rightarrow 1 \vdots (\sqrt{3x} - 2) \Rightarrow (\sqrt{3x} - 2) \in \{-1; 1\} \Rightarrow \sqrt{3x} \in \{1; 3\} \Rightarrow 3x \in \{1; 9\} \Rightarrow x \in \left\{\frac{1}{3}; 3\right\}.$$

Vì $$x$$ là số nguyên và so với ĐKXĐ ta được $$x = 3$$ (trong bài báo in nhầm là $$x = 9$$). Vậy $$x \in \{1; 3\}$$.

**Ví dụ 3.** Cho biểu thức:

$$P = \frac{10\sqrt{x}}{x + 3\sqrt{x} - 4} - \frac{2\sqrt{x} - 3}{\sqrt{x} + 4} - \frac{\sqrt{x} + 1}{\sqrt{x} - 1}.$$

a) Rút gọn $$P$$.

b) Tìm các giá trị của $$x$$ để $$P$$ nhận giá trị nguyên.

**Lời giải.** ĐKXĐ: $$x \ge 0; x \ne 1$$.

a) $$P = \frac{7 - 3\sqrt{x}}{\sqrt{x} + 4}$$.

b) $$P = \frac{7 - 3\sqrt{x}}{\sqrt{x} + 4} = \frac{19 - 3(\sqrt{x} + 4)}{\sqrt{x} + 4} = \frac{19}{\sqrt{x} + 4} - 3 > -3$$.

Ta có $$x \ge 0 \Rightarrow \sqrt{x} + 4 \ge 4 \Rightarrow \frac{19}{\sqrt{x} + 4} \le \frac{19}{4} \Rightarrow P \le -3 + \frac{19}{4} = \frac{7}{4}$$.

Suy ra $$-3 < P \le \frac{7}{4}$$. Vì $$P$$ là số nguyên nên $$P \in \{-2; -1; 0; 1\}$$.

Suy ra $$x \in \left\{225; \frac{121}{4}; \frac{49}{9}; \frac{9}{16}\right\}$$ (thỏa mãn ĐKXĐ).

### Bài tập

**Bài 1.** Cho biểu thức sau với $$x > 0, x \ne 4$$:

$$A = \left(\frac{2}{\sqrt{x} - 2} + \frac{3}{2\sqrt{x} + 1} - \frac{5\sqrt{x} - 7}{2x - 3\sqrt{x} - 2}\right) : \frac{2\sqrt{x} + 3}{5x - 10\sqrt{x}}.$$

a) Rút gọn biểu thức $$A$$.

b) Tìm $$x$$ để $$A$$ có giá trị là một số nguyên. *(Đề thi tuyển sinh lớp 10 THPT chuyên Thái Bình năm học 2014 - 2015)*

**Bài 2.** Cho biểu thức:

$$B = \frac{x^2 - \sqrt{x}}{x + \sqrt{x} + 1} - \frac{2x + \sqrt{x}}{\sqrt{x}} + \frac{2(x - 1)}{\sqrt{x} - 1} \qquad \text{với } x > 0, x \ne 1.$$

a) Rút gọn $$B$$.

b) Tìm $$x$$ để biểu thức $$D = \frac{2\sqrt{x}}{B}$$ nhận giá trị nguyên.

**Bài 3.** Cho biểu thức $$C = \frac{\sqrt{x} + 1}{x - \sqrt{x} + 1}$$ với $$x \ge 0$$. Tìm tất cả các giá trị của $$x$$ để $$C$$ nhận giá trị nguyên.
