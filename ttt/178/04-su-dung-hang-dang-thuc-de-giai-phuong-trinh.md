---
layout: ttt_article
title: "Sử dụng hằng đẳng thức để giải phương trình"
issue: "178"
section: "Học ra sao? Giải toán thế nào?"
author: "Vũ Duy Đĩnh (GV. THCS Phú Thái, Kim Thành, Hải Dương)"
pages: "4"
order: 40
---

*Bài viết này chúng tôi xin giới thiệu một số bài toán giải bằng cách sử dụng các hằng đẳng thức quen thuộc.*

**Bài toán 1.** Giải phương trình $$3x^3 - 3x^2 + 3x - 1 = 0$$.

**Lời giải.** Ta có $$3x^3 - 3x^2 + 3x - 1 = 0$$

$$\Leftrightarrow x^3 - 3x^2 + 3x - 1 = -2x^3$$

$$\Leftrightarrow (x - 1)^3 = (-\sqrt[3]{2}\,x)^3 \Leftrightarrow x - 1 = -\sqrt[3]{2}\,x$$

$$\Leftrightarrow x(1 + \sqrt[3]{2}) = 1 \Leftrightarrow x = \frac{1}{\sqrt[3]{2} + 1}.$$

Vậy phương trình có nghiệm là $$x = \frac{1}{\sqrt[3]{2} + 1}$$.

**Bài toán 2.** Giải phương trình

$$x^2 + \frac{x^2}{(x - 1)^2} = 8.$$

**Lời giải.** ĐKXĐ: $$x \ne 1$$.

Ta có $$x^2 + \frac{x^2}{(x - 1)^2} = 8$$

$$\Leftrightarrow x^2 + 2x \cdot \frac{x}{x - 1} + \frac{x^2}{(x - 1)^2} - 2x \cdot \frac{x}{x - 1} = 8$$

$$\Leftrightarrow \left(x + \frac{x}{x - 1}\right)^2 - 2 \cdot \frac{x^2}{x - 1} = 8$$

$$\Leftrightarrow \left(\frac{x^2}{x - 1}\right)^2 - 2 \cdot \frac{x^2}{x - 1} - 8 = 0. \quad (1)$$

Đặt $$\frac{x^2}{x - 1} = t$$, phương trình (1) trở thành

$$t^2 - 2t - 8 = 0 \Leftrightarrow \left[\begin{array}{l} t = 4 \\ t = -2. \end{array}\right.$$

Giải tiếp ta được phương trình có tập nghiệm là $$S = \{2;\; -1 + \sqrt{3};\; -1 - \sqrt{3}\}$$.

**Bài toán 3.** Giải phương trình $$(x^2 + 2x - 1)^3 = (x^2 + 2)^3 + (2x - 3)^3$$.

**Lời giải.** Đặt $$x^2 + 2 = a$$; $$2x - 3 = b$$ thì $$x^2 + 2x - 1 = a + b$$.

Phương trình trở thành

$$(a + b)^3 = a^3 + b^3$$

$$\Leftrightarrow a^3 + 3ab(a + b) + b^3 = a^3 + b^3$$

$$\Leftrightarrow 3ab(a + b) = 0$$

$$\Leftrightarrow 3(x^2 + 2)(2x - 3)(x^2 + 2x - 1) = 0.$$

Giải tiếp ta được phương trình có tập nghiệm là

$$S = \left\{-1 + \sqrt{2};\; -1 - \sqrt{2};\; \frac{3}{2}\right\}.$$

**Bài toán 4.** Giải phương trình: $$(2x^2 + 1)^3 + (x^2 - 2)^3 = (3x^2 - 1)^3$$.

**Lời giải.** Ta có $$(2x^2 + 1)^3 + (x^2 - 2)^3 = (3x^2 - 1)^3$$

$$\Leftrightarrow (2x^2 + 1)^3 + (x^2 - 2)^3 = -(1 - 3x^2)^3$$

$$\Leftrightarrow (2x^2 + 1)^3 + (x^2 - 2)^3 + (1 - 3x^2)^3 = 0. \quad (1)$$

Đặt $$2x^2 + 1 = a$$; $$x^2 - 2 = b$$; $$1 - 3x^2 = c$$.

Ta có $$a + b + c = 0$$ nên $$a + b = -c$$.

Phương trình (1) tương đương với

$$a^3 + b^3 + c^3 = 0$$

$$\Leftrightarrow (a + b)^3 - 3ab(a + b) + c^3 = 0$$

$$\Leftrightarrow (a + b + c)^3 - 3(a + b)c(a + b + c) - 3ab(-c) = 0$$

$$\Leftrightarrow 3abc = 0$$

$$\Leftrightarrow (2x^2 + 1)(x^2 - 2)(1 - 3x^2) = 0.$$

Giải tiếp ta được phương trình có tập nghiệm là

$$S = \left\{\sqrt{2};\; -\sqrt{2};\; \frac{\sqrt{3}}{3};\; -\frac{\sqrt{3}}{3}\right\}.$$

## Bài tập

**Bài 1.** Giải phương trình:

a) $$x^6 + (x + 1)^3 + 2\sqrt{2} = (x^2 + x + 1 + \sqrt{2})^3$$;

b) $$x^4 + 2x^3 + 3x^2 + 2x - 3 = 0$$;

c) $$x^2 + \frac{x^2}{(x - 1)^2} = 3$$;

d) $$(x^2 + 2)^3 = (3x + 1)^3 + (x^2 - 3x + 1)^3$$;

e) $$x^6 + (3x + 5)^3 + 8 = (x^2 + 3x + 7)^3$$.
