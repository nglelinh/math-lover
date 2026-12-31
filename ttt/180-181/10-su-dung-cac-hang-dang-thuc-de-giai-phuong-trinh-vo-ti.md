---
layout: ttt_article
title: "Sử dụng các hằng đẳng thức để giải phương trình vô tỉ"
slug: su-dung-cac-hang-dang-thuc-de-giai-phuong-trinh-vo-ti
issue: "180-181"
month: 2
year: 2018
section: "Học ra sao? Giải toán thế nào?"
author: "Trần Anh Tuấn"
pages: "10"
order: 100
lang: vi
permalink: /ttt/180-181/su-dung-cac-hang-dang-thuc-de-giai-phuong-trinh-vo-ti/
---

**TRẦN ANH TUẤN**  
*(GV. THCS Nhân Hậu, Lý Nhân, Hà Nam)*

*Phương trình vô tỉ có nội dung phong phú và đa dạng. Trong bài viết này tôi xin trình bày phương pháp giải phương trình vô tỉ bằng cách sử dụng hằng đẳng thức.*

**Bài toán 1.** Giải phương trình

$$4\sqrt{x + 3} = 1 + 4x + \dfrac{3}{x}. \quad (1)$$

**Lời giải.** ĐKXĐ $$x \ge -3$$; $$x \neq 0$$.

$$(1) \Leftrightarrow 4x\sqrt{x + 3} = x + 4x^2 + 3$$

$$\Leftrightarrow (\sqrt{x + 3})^2 - 2 \cdot \sqrt{x + 3} \cdot 2x + (2x)^2 = 0$$

$$\Leftrightarrow (\sqrt{x + 3} - 2x)^2 = 0$$

$$\Leftrightarrow \sqrt{x + 3} = 2x \Leftrightarrow \begin{cases} x \ge 0 \\ 4x^2 - x - 3 = 0 \end{cases}$$

$$\Leftrightarrow x = 1 \text{ (thỏa mãn ĐKXĐ).}$$

Vậy phương trình có tập nghiệm là $$S = \{1\}$$.

**Bài toán 2.** Giải phương trình

$$\sqrt{x} + \sqrt{1 - x} + 2\sqrt{x(1 - x)} - 2\sqrt[4]{x(1 - x)} = 1. \quad (2)$$

**Lời giải.** ĐKXĐ $$0 \le x \le 1$$.

$$(2) \Leftrightarrow (\sqrt{x} - 2\sqrt[4]{x(1 - x)} + \sqrt{1 - x}) - (x - 2\sqrt{x(1 - x)} + 1 - x) = 0$$

$$\Leftrightarrow (\sqrt[4]{x} - \sqrt[4]{1 - x})^2 - (\sqrt{x} - \sqrt{1 - x})^2 = 0$$

$$\Leftrightarrow (\sqrt[4]{x} - \sqrt[4]{1 - x} - \sqrt{x} + \sqrt{1 - x})(\sqrt[4]{x} - \sqrt[4]{1 - x} + \sqrt{x} - \sqrt{1 - x}) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} \sqrt[4]{x} - \sqrt[4]{1 - x} - \sqrt{x} + \sqrt{1 - x} = 0 \quad (i) \\ \sqrt[4]{x} - \sqrt[4]{1 - x} + \sqrt{x} - \sqrt{1 - x} = 0 \quad (ii) \end{array}\right.$$

$$(i) \Leftrightarrow \sqrt[4]{x} - \sqrt[4]{1 - x} + (\sqrt[4]{1 - x} - \sqrt[4]{x})(\sqrt[4]{1 - x} + \sqrt[4]{x}) = 0$$

$$\Leftrightarrow (\sqrt[4]{1 - x} - \sqrt[4]{x})(\sqrt[4]{1 - x} + \sqrt[4]{x} - 1) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} \sqrt[4]{1 - x} = \sqrt[4]{x} \Leftrightarrow x = \dfrac{1}{2} \\ \sqrt[4]{1 - x} = 1 - \sqrt[4]{x}. \end{array}\right.$$

Đặt $$a = \sqrt[4]{1 - x}$$ và $$b = \sqrt[4]{x}$$ thì $$0 \le a \le 1$$, $$0 \le b \le 1$$ và $$a + b = a^4 + b^4 = 1$$.

Điều này không xảy ra khi $$0 < a < 1$$, nên $$a = 0 \Leftrightarrow x = 1$$ hoặc $$a = 1 \Leftrightarrow x = 0$$.

$$(ii) \Leftrightarrow \sqrt[4]{x} - \sqrt[4]{1 - x} + (\sqrt[4]{x} - \sqrt[4]{1 - x})(\sqrt[4]{x} + \sqrt[4]{1 - x}) = 0$$

$$\Leftrightarrow (\sqrt[4]{x} - \sqrt[4]{1 - x})(\sqrt[4]{x} + \sqrt[4]{1 - x} + 1) = 0$$

$$\Leftrightarrow \left[\begin{array}{l} \sqrt[4]{x} - \sqrt[4]{1 - x} = 0 \\ \sqrt[4]{x} + \sqrt[4]{1 - x} + 1 = 0 \text{ (vô nghiệm)} \end{array}\right. \Leftrightarrow x = \dfrac{1}{2}$$

(thỏa mãn ĐKXĐ).

Vậy phương trình có tập nghiệm là $$S = \left\{0; \dfrac{1}{2}; 1\right\}$$.

**Bài toán 3.** Giải phương trình

$$x^2 - 6x + 29 + 2\sqrt{3x^2 + 10x + 3} = (10 - 2x)(\sqrt{x + 3} + \sqrt{3x + 1}). \quad (3)$$

**Lời giải.** ĐKXĐ $$x \ge -\dfrac{1}{3}$$.

Ta có

$$(3) \Leftrightarrow (x + 3) + (3x + 1) + (x - 5)^2 + 2\sqrt{(x + 3)(3x + 1)} + 2(x - 5)\sqrt{x + 3} + 2(x - 5)\sqrt{3x + 1} = 0$$

$$\Leftrightarrow (\sqrt{x + 3} + \sqrt{3x + 1} + x - 5)^2 = 0$$

$$\Leftrightarrow \sqrt{x + 3} + \sqrt{3x + 1} + x - 5 = 0$$

$$\Leftrightarrow (\sqrt{x + 3} - 2) + (\sqrt{3x + 1} - 2) + (x - 1) = 0$$

$$\Leftrightarrow \dfrac{x - 1}{\sqrt{x + 3} + 2} + \dfrac{3(x - 1)}{\sqrt{3x + 1} + 2} + (x - 1) = 0$$

$$\Leftrightarrow (x - 1)\left(\frac{1}{\sqrt{x + 3} + 2} + \frac{3}{\sqrt{3x + 1} + 2} + 1\right) = 0$$

$$\Leftrightarrow x = 1 \text{ (thỏa mãn ĐKXĐ)}.$$

$$\left(\text{Vì } \frac{1}{\sqrt{x + 3} + 2} + \frac{3}{\sqrt{3x + 1} + 2} + 1 > 0,\ \forall x \ge -\frac{1}{3}\right).$$

Vậy phương trình có tập nghiệm là $$S = \{1\}$$.

**Bài toán 4.** Giải phương trình

$$x^3 + 3x^2 + 12x + 6 + \sqrt{-3x - 2} = 3x\sqrt{-3x - 2}. \quad (4)$$

**Lời giải.** ĐKXĐ $$x \le -\dfrac{2}{3}$$.

$$(4) \Leftrightarrow (-3x - 2)\sqrt{-3x - 2} + 3\sqrt{-3x - 2} - 3(-3x - 2) = -x^3 - 3x^2 - 3x$$

$$\Leftrightarrow (\sqrt{-3x - 2})^3 - 3(\sqrt{-3x - 2})^2 + 3\sqrt{-3x - 2} - 1 = (-x)^3 - 3(-x)^2 + 3(-x) - 1$$

$$\Leftrightarrow (\sqrt{-3x - 2} - 1)^3 = (-x - 1)^3$$

$$\Leftrightarrow \sqrt{-3x - 2} - 1 = -x - 1 \Leftrightarrow \sqrt{-3x - 2} = -x$$

$$\Leftrightarrow \begin{cases} -x \ge 0 \\ -3x - 2 = x^2 \end{cases} \Leftrightarrow \begin{cases} x \le 0 \\ x^2 + 3x + 2 = 0 \end{cases}$$

$$\Leftrightarrow \left[\begin{array}{l} x = -1 \\ x = -2 \end{array}\right. \text{ (thỏa mãn ĐKXĐ)}.$$

Vậy phương trình có tập nghiệm là $$S = \{-1;\ -2\}$$.

**Bài toán 5.** Giải phương trình

$$\sqrt[3]{3x^2 - x + 2016} - \sqrt[3]{3x^2 - 6x + 2017} - \sqrt[3]{5x - 2018} = \sqrt[3]{2017}. \quad (5)$$

**Lời giải.** Đặt

$$\begin{cases} m = \sqrt[3]{3x^2 - x + 2016} \\ n = -\sqrt[3]{3x^2 - 6x + 2017} \\ p = -\sqrt[3]{5x - 2018} \end{cases} \Leftrightarrow \begin{cases} m^3 = 3x^2 - x + 2016 \\ n^3 = -3x^2 + 6x - 2017 \\ p^3 = -5x + 2018 \end{cases}$$

Suy ra $$m^3 + n^3 + p^3 = 2017$$.

Phương trình trở thành

$$(m + n + p)^3 = m^3 + n^3 + p^3$$

$$\Leftrightarrow 3(m + n)(n + p)(p + m) = 0 \Leftrightarrow \left[\begin{array}{l} m = -n \\ n = -p \\ p = -m \end{array}\right.$$

- $$m = -n \Leftrightarrow m^3 = -n^3$$

$$\Leftrightarrow 3x^2 - x + 2016 = 3x^2 - 6x + 2017 \Leftrightarrow x = \frac{1}{5}.$$

- $$n = -p \Leftrightarrow n^3 = -p^3$$

$$\Leftrightarrow 3x^2 - 6x + 2017 = -5x + 2018 \Leftrightarrow 3x^2 - x - 1 = 0 \Leftrightarrow x = \frac{1 \pm \sqrt{13}}{6}.$$

- $$p = -m \Leftrightarrow p^3 = -m^3$$

$$\Leftrightarrow 5x - 2018 = 3x^2 - x + 2016 \Leftrightarrow 3x^2 - 6x + 4034 = 0 \text{ (vô nghiệm)}.$$

Vậy phương trình có tập nghiệm là

$$S = \left\{\frac{1}{5};\ \frac{1 \pm \sqrt{13}}{6}\right\}.$$

### Bài tập vận dụng

**Bài 1.** Giải các phương trình sau:

a) $$\sqrt{x + 8} + \dfrac{9x}{\sqrt{x + 8}} - 6\sqrt{x} = 0$$;

b) $$x^4 - 2x^3 + \sqrt{2x^3 + x^2 + 2} - 2 = 0$$;

c) $$3x\sqrt[3]{x + 7}(x + \sqrt[3]{x + 7}) = 7x^3 + 12x^2 + 5x - 6$$;

d) $$4x^2 + (8x - 4)\sqrt{x} - 1 = 3x + 2\sqrt{2x^2 + 5x - 3}$$;

e) $$16x^2 + 19x + 7 + 4\sqrt{-3x^2 + 5x + 2} = (8x + 2)(\sqrt{2 - x} + 2\sqrt{3x + 1})$$;

g) $$(5x + 8)\sqrt{2x - 1} + 7x\sqrt{x + 3} = 9x + 18 - (x + 26)\sqrt{x - 1}$$;

h) $$\sqrt[3]{3x + 1} + \sqrt[3]{5 - x} + \sqrt[3]{2x - 9} - \sqrt[3]{4x - 3} = 0$$;

i) $$(x + 17)\sqrt{4 - x} + (20 - x)\sqrt{x + 1} - 9\sqrt{(4 - x)(x + 1)} = 36$$.
