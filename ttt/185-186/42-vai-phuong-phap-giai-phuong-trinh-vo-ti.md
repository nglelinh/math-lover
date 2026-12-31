---
layout: ttt_article
title: "Vài phương pháp giải phương trình vô tỉ"
issue: "185-186"
section: "Vượt vũ môn"
author: "ThS. Phạm Minh Tú (GV. Khoa CNTT, Trường Đại học Lao Động - Xã Hội, Hà Nội)"
pages: "42–43"
order: 42
---

*Các bài toán về phương trình vô tỉ thường xuất hiện trong các đề thi học sinh giỏi lớp 9 và đề thi vào lớp 10 THPT, bài viết này giới thiệu phương pháp đặt ẩn phụ kết hợp với phân tích các biểu thức để giải một số dạng toán về phương trình vô tỉ.*

## Bài toán 1

Giải phương trình

$$\sqrt{1 - x^2} + \sqrt[4]{x^2 + x - 1} + \sqrt[6]{1 - x} = 1.$$

**Lời giải.** ĐKXĐ: $$\frac{-1 + \sqrt{5}}{2} \le x \le 1$$.

Đặt $$\sqrt{1 - x^2} = a$$, $$\sqrt[4]{x^2 + x - 1} = b$$, $$\sqrt[6]{1 - x} = c$$ ($$0 \le a, b, c \le 1$$).

Ta có $$a + b + c = 1$$; $$a^2 + b^4 + c^6 = 1$$; $$b^3 \le 1$$, $$c^5 \le 1$$.

Suy ra

$$\begin{cases} a(1 - a) \ge 0 \\ b(1 - b^3) \ge 0 \\ c(1 - c^5) \ge 0 \end{cases} \Leftrightarrow \begin{cases} a \ge a^2 \\ b \ge b^4 \\ c \ge c^6. \end{cases}$$

Do đó $$a + b + c \ge a^2 + b^4 + c^6 = 1$$.

Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} \left[\begin{aligned} a &= 0 \\ a &= 1 \end{aligned}\right. \\ \left[\begin{aligned} b &= 0 \\ b &= 1 \end{aligned}\right. \\ \left[\begin{aligned} c &= 0 \\ c &= 1. \end{aligned}\right. \end{cases}$$

Với $$a = 0$$ hoặc $$a = 1$$ thì $$x = \pm 1$$ hoặc $$x = 0$$.

Thử lại chỉ có $$x = 1$$ thỏa mãn.

Vậy phương trình có nghiệm duy nhất $$x = 1$$.

## Bài toán 2

Giải phương trình

$$4x^2 - 11x + 10 = (x - 1)\sqrt{2x^2 - 6x + 2}.$$

**Lời giải.** ĐKXĐ: $$x \le \frac{3 - \sqrt{5}}{2}$$ hoặc $$x \ge \frac{3 + \sqrt{5}}{2}$$.

Ta có $$4x^2 - 11x + 10 = \left(2x - \frac{11}{4}\right)^2 + \frac{39}{16} > 0$$.

Vì $$\sqrt{2x^2 - 6x + 2} \ge 0$$ nên $$x - 1 \ge 0 \Rightarrow x \ge 1$$.

Kết hợp với ĐKXĐ ta có $$x \ge \frac{3 + \sqrt{5}}{2}$$.

Phương trình đã cho tương đương với

$$(x - 1)\sqrt{2x^2 - 6x + 2} - (4x^2 - 11x + 10) = 0$$

$$\Leftrightarrow (x - 1)\sqrt{2x^2 - 6x + 2} + (2x^2 - 6x + 2) - (6x^2 - 17x + 12) = 0. \quad (1)$$

Đặt $$\sqrt{2x^2 - 6x + 2} = a$$ ($$a \ge 0$$).

Phương trình $$(1)$$ trở thành

$$a^2 + a(x - 1) - (6x^2 - 17x + 12) = 0 \Leftrightarrow (a - 2x + 3)(a + 3x - 4) = 0.$$

- TH1. $$a = 2x - 3$$, ta có $$\sqrt{2x^2 - 6x + 2} = 2x - 3$$.

$$\Leftrightarrow \begin{cases} 2x - 3 \ge 0 \\ 2x^2 - 6x + 2 = (2x - 3)^2 \end{cases} \Leftrightarrow \begin{cases} x \ge \dfrac{3}{2} \\ 2x^2 - 6x + 7 = 0 \end{cases} \Leftrightarrow \begin{cases} x \ge \dfrac{3}{2} \\ 2\left(x - \dfrac{3}{2}\right)^2 + \dfrac{5}{2} = 0 \end{cases}$$

(vô nghiệm).

- TH2. $$a = 4 - 3x \Leftrightarrow \sqrt{2x^2 - 6x + 2} = 4 - 3x$$.

$$\Leftrightarrow \begin{cases} 4 - 3x \ge 0 \\ 2x^2 - 6x + 2 = (4 - 3x)^2 \end{cases} \Leftrightarrow \begin{cases} x \le \dfrac{4}{3} \\ 7\left(x - \dfrac{9}{7}\right)^2 + \dfrac{17}{7} = 0 \end{cases}$$

(vô nghiệm).

Vậy phương trình đã cho vô nghiệm.

## Bài toán 3

Giải phương trình

$$8x^2 - 13x + 7 = \left(1 + \frac{1}{x}\right)\sqrt[3]{3x^2 - 2}.$$

**Lời giải.** ĐKXĐ: $$x \ne 0$$.

Phương trình đã cho tương đương với

$$(2x - 1)^3 - (x^2 - x - 1) = (x + 1)\sqrt[3]{3x^2 - 2}$$

$$\Leftrightarrow (2x - 1)^3 = (x^2 - x - 1) + (x + 1)\sqrt[3]{3x^2 - 2}. \quad (1)$$

Đặt $$2x - 1 = a$$; $$\sqrt[3]{3x^2 - 2} = b$$.

$$b^3 = 3x^2 - 2 = (2x - 1)(x + 1) + (x^2 - x - 1). \quad (2)$$

Từ $$(1)$$ và $$(2)$$ ta có hệ phương trình

$$\begin{cases} a^3 = x^2 - x - 1 + (x + 1)b & (3) \\ b^3 = x^2 - x - 1 + (x + 1)a. & (4) \end{cases}$$

Trừ vế theo vế của $$(3)$$ cho $$(4)$$ ta được $$(a - b)(a^2 + b^2 + ab + x + 1) = 0$$.

- TH1. $$a = b \Leftrightarrow 2x - 1 = \sqrt[3]{3x^2 - 2}$$.

$$\Leftrightarrow (2x - 1)^3 = 3x^2 - 2 \Leftrightarrow 8x^3 - 15x^2 + 6x + 1 = 0$$

$$\Leftrightarrow (8x + 1)(x - 1)^2 = 0 \Leftrightarrow \left[\begin{aligned} x &= \frac{-1}{8} \\ x &= 1. \end{aligned}\right.$$

- TH2. $$a^2 + b^2 + ab + x + 1 = 0 \Leftrightarrow \left(b + \frac{a}{2}\right)^2 + \frac{3a^2}{4} + x + 1 = 0$$. $$(5)$$

Mà

$$\left(b + \frac{a}{2}\right)^2 + \frac{3a^2}{4} + x + 1 \ge \frac{3a^2}{4} + x + 1 = \frac{3(2x - 1)^2}{4} + x + 1$$

$$= \frac{12x^2 - 8x + 7}{4} = \frac{3\left(2x - \dfrac{2}{3}\right)^2 + \dfrac{17}{3}}{4} > 0.$$

Suy ra phương trình $$(5)$$ vô nghiệm.

Thử lại ta có phương trình có tập nghiệm là $$S = \left\{\frac{-1}{8};\ 1\right\}$$.

## Bài toán 4

Giải phương trình

$$x^2 + 2 = 2\sqrt{x^3 + 1}.$$

**Lời giải.** ĐKXĐ: $$x \ge -1$$.

$$\Leftrightarrow (x^2 + 2)^2 = 4(x^3 + 1) \Leftrightarrow x^4 + 4x^2 + 4 = 4x^3 + 4$$

$$\Leftrightarrow x^4 - 4x^3 + 4x^2 = 0 \Leftrightarrow x^2(x - 2)^2 = 0$$

$$\Leftrightarrow x = 0 \text{ hoặc } x = 2 \text{ (thỏa mãn ĐKXĐ)}.$$

Vậy phương trình có tập nghiệm là $$S = \{0;\ 2\}$$.

## Bài toán 5

Giải phương trình

$$x + y + z + 4 = 2\sqrt{x - 2} + 4\sqrt{y - 3} + 6\sqrt{z - 5}.$$

**Lời giải.** ĐKXĐ: $$x \ge 2$$; $$y \ge 3$$; $$z \ge 5$$.

Phương trình đã cho tương đương với

$$(x - 2 - 2\sqrt{x - 2} + 1) + (y - 3 - 4\sqrt{y - 3} + 4) + (z - 5 - 6\sqrt{z - 5} + 9) = 0$$

$$\Leftrightarrow (\sqrt{x - 2} - 1)^2 + (\sqrt{y - 3} - 2)^2 + (\sqrt{z - 5} - 3)^2 = 0$$

$$\Leftrightarrow \begin{cases} \sqrt{x - 2} - 1 = 0 \\ \sqrt{y - 3} - 2 = 0 \\ \sqrt{z - 5} - 3 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 3 \\ y = 7 \\ z = 14 \end{cases}$$

(thỏa mãn ĐKXĐ).

Vậy phương trình có nghiệm duy nhất $$(x; y; z) = (3; 7; 14)$$.

## Bài tập vận dụng

**Bài 1.** Giải các phương trình sau

a) $$x + \sqrt{x + \frac{1}{2} + \sqrt{x + \frac{1}{4}}} = 2$$;

b) $$x^4 + \sqrt{x^2 + 2008} = 2008$$;

c) $$\sqrt{4x^2 + 5x + 1} - 2\sqrt{x^2 - x + 1} = 9x - 3$$;

d) $$2\sqrt{x + 1} + 6\sqrt{9 - x^2} + 6\sqrt{(x + 1)(9 - x^2)} = 38 + 10x - 2x^2 - x^3$$.
