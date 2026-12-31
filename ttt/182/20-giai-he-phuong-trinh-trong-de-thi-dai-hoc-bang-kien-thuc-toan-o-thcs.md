---
layout: ttt_article
title: "Giải hệ phương trình trong đề thi đại học bằng kiến thức toán ở Trung học cơ sở"
issue: "182"
section: "Bạn đọc phát hiện"
author: "Tạ Thập (TP. Hồ Chí Minh)"
pages: "20"
order: 200
---

Trong đề thi tuyển sinh đại học các năm trước đây thường có các câu khó là giải hệ phương trình và bất đẳng thức. Bài viết này xin giới thiệu một số bài toán giải hệ phương trình trong đề thi đại học mà cách giải chỉ cần dùng kiến thức ở trung học cơ sở.

**Bài toán 1.** Giải hệ phương trình

$$\begin{cases} 5x^2 y - 4xy^2 + 3y^3 - 2(x + y) = 0 \quad (1) \\ xy(x^2 + y^2) + 2 = (x + y)^2. \quad (2) \end{cases}$$

*(Đề thi tuyển sinh Đại học khối A, năm 2011)*

**Lời giải.** Đặt $$u = x + y,\; v = xy$$ thì từ $$(2)$$ suy ra

$$v(u^2 - 2v) + 2 = u^2 \Leftrightarrow (v - 1)(u^2 - 2v - 2) = 0 \Leftrightarrow \left[\begin{aligned} v &= 1 \\ u^2 &= 2v + 2. \end{aligned}\right.$$

- Xét $$v = 1$$ thì $$x = \frac{1}{y}$$ ($$y = 0$$ không là nghiệm của phương trình) thay vào $$(1)$$ được $$y = \pm 1$$.
- Xét $$u^2 = 2v + 2$$ thì $$x^2 + y^2 = 2$$. Kết hợp với $$(1)$$ ta được $$(x - 2y)(xy - 1) = 0$$.

Sau khi thử lại, hệ phương trình có nghiệm $$(x; y)$$ là $$(1; 1);\; (-1; -1);\; \left(\frac{2\sqrt{10}}{5}; \frac{\sqrt{10}}{5}\right);\; \left(-\frac{2\sqrt{10}}{5}; -\frac{\sqrt{10}}{5}\right)$$.

**Bài toán 2.** Giải hệ phương trình

$$\begin{cases} x^3 - 3x^2 - 9x + 22 = y^3 + 3y^2 - 9y \quad (1) \\ x^2 + y^2 - x + y = \frac{1}{2}. \quad (2) \end{cases}$$

*(Đề thi tuyển sinh Đại học khối A, năm 2012)*

**Lời giải.** Hệ phương trình tương đương với

$$\begin{cases} (x - y - 2)\left[(x - 1)^2 + (x - 1)(y + 1) + (y + 1)^2 - 12\right] = 0 \\ (x - 1)^2 + (y + 1)^2 + x^2 + y^2 = 3. \end{cases}$$

Ta chứng minh được

$$(x - 1)^2 + (x - 1)(y + 1) + (y - 1)^2 - 12 < 0.$$

Giải tiếp rồi thử lại ta được hệ phương trình có nghiệm $$(x; y)$$ là $$\left(\frac{1}{2}; -\frac{3}{2}\right);\; \left(\frac{3}{2}; -\frac{1}{2}\right)$$.

**Bài toán 3.** Giải hệ phương trình

$$\begin{cases} \sqrt{x + 1} + \sqrt[4]{x - 1} - \sqrt{y^4 + 2} = y \quad (1) \\ x^2 + 2x(y - 1) + y^2 - 6y + 1 = 0 \quad (2) \end{cases}$$

*(Đề thi tuyển sinh Đại học khối A - A1, năm 2013)*

**Lời giải.** ĐKXĐ: $$x \ge 1$$.

Từ $$(2)$$ suy ra $$4y = (x^2 + y - 1)^2 \ge 0$$.

Từ $$(1)$$ ta có

$$\sqrt{x + 1} + \sqrt[4]{x - 1} = \sqrt{y^4 + 2} + \sqrt[4]{(y^4 + 1) - 1}.$$

Xét $$x > y^4 + 1$$ và xét $$x < y^4 + 1$$ đều không thỏa mãn.

Suy ra $$x = y^4 + 1$$, kết hợp với $$4y = (x^2 + y - 1)^2$$, giải ra và thử lại ta được hệ phương trình có nghiệm $$(x; y)$$ là $$(1; 0);\; (2; 1)$$.

**Bài toán 4.** Giải hệ phương trình

$$\begin{cases} x\sqrt{12 - y} + \sqrt{y(12 - x^2)} = 12 \quad (1) \\ x^3 - 8x - 1 = 2\sqrt{y - 2} \quad (2) \end{cases}$$

*(Đề thi tuyển sinh Đại học khối A - A1, năm 2014)*

**Lời giải.** ĐKXĐ: $$-2\sqrt{3} \le x \le 2\sqrt{3};\; y \le 12$$.

Áp dụng bất đẳng thức AM-GM ta có

$$x\sqrt{12 - y} + \sqrt{y(12 - x^2)} \le \frac{x^2 + 12 - y}{2} + \frac{y + 12 - x^2}{2} = 12.$$

Suy ra $$x \ge 0$$ và $$y = 12 - x^2$$. Kết hợp với $$(2)$$ có

$$(x - 3)\left[x^2 + 3x + 1 + \frac{2(x + 3)}{1 + \sqrt{10 - x^2}}\right] = 0.$$

Sau khi thử lại, hệ phương trình có nghiệm $$(x; y)$$ là $$(3; 3)$$.
