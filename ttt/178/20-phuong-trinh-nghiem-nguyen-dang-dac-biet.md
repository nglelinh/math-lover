---
layout: ttt_article
title: "Phương trình nghiệm nguyên dạng đặc biệt"
issue: "178"
slug: "phuong-trinh-nghiem-nguyen-dang-dac-biet"
section: "Bạn đọc phát hiện"
author: "Kiều Đình Minh"
pages: "20"
magazine_pages: "20"
order: 200
month: 12
year: 2017
lang: vi
permalink: /ttt/178/phuong-trinh-nghiem-nguyen-dang-dac-biet/
---

*KIỀU ĐÌNH MINH (GV. THPT chuyên Hùng Vương, Phú Thọ)*

*Phương trình nghiệm nguyên là một dạng toán hay và khó, thường xuất hiện trong các đề thi học sinh giỏi và đề thi tuyển sinh vào lớp 10 THPT chuyên. Bài viết này ta sẽ xét các bài toán phương trình nghiệm nguyên hai ẩn $$x, y$$ mà trong phương trình ẩn $$y$$ có bậc là một. Ta sẽ giải bằng cách tính $$y$$ theo $$x$$ rồi sử dụng tính chất chia hết.*

**Bài toán 1.** Giải phương trình nghiệm nguyên

$$
xy - 2x - 3y + 1 = 0.
$$

**Lời giải.** Ta có $$xy - 2x - 3y + 1 = 0 \Leftrightarrow xy - 3y = 2x - 1 \Leftrightarrow y(x - 3) = 2x - 1$$. (1)

- Nếu $$x = 3$$ thì (1) trở thành $$0y = 5$$ (vô lí).
- Nếu $$x \ne 3$$ thì từ (1) suy ra

$$
y = \frac{2x - 1}{x - 3} = \frac{2x - 6 + 5}{x - 3} = 2 + \frac{5}{x - 3}.
$$

Vì $$x, y$$ là số nguyên nên $$5 \vdots (x - 3)$$.

Suy ra $$(x - 3) \in \{-5; -1; 1; 5\}$$.

Lập bảng giá trị

| $$x - 3$$ | $$-5$$ | $$-1$$ | $$1$$ | $$5$$ |
| :---: | :---: | :---: | :---: | :---: |
| $$x$$ | $$-2$$ | $$2$$ | $$4$$ | $$8$$ |
| $$y$$ | $$1$$ | $$-3$$ | $$7$$ | $$3$$ |

Vậy phương trình có nghiệm nguyên $$(x; y)$$ là $$(-2; 1); (2; -3); (4; 7); (8; 3)$$.

**Bài toán 2.** Giải phương trình nghiệm nguyên

$$
8x^2 - 3xy - 5y = 25.
$$

**Lời giải.** Ta có $$8x^2 - 3xy - 5y = 25 \Leftrightarrow 3xy + 5y = 8x^2 - 25 \Leftrightarrow y(3x + 5) = 8x^2 - 25$$. (2)

Vì $$x$$ là số nguyên nên $$3x + 5 \ne 0$$.

Do đó từ (2) suy ra $$y = \frac{8x^2 - 25}{3x + 5}$$

$$
\Rightarrow 9y = \frac{8 \cdot 9x^2 - 25 \cdot 9}{3x + 5} = \frac{8(9x^2 - 25) - 25}{3x + 5} = 8(3x - 5) - \frac{25}{3x + 5}.
$$

Vì $$x, y$$ là số nguyên nên $$25 \vdots (3x + 5)$$.

Do đó $$(3x + 5) \in \{-25; -5; -1; 1; 5; 25\}$$.

Vậy phương trình có nghiệm nguyên $$(x; y)$$ là $$(-10; -31); (-2; -7); (0; -5)$$.

**Bài toán 3.** Giải phương trình nghiệm nguyên

$$
x^3 - x^2 y + 3x - 2y - 5 = 0.
$$

**Lời giải.** Ta có $$x^3 - x^2 y + 3x - 2y - 5 = 0 \Leftrightarrow x^2 y + 2y = x^3 + 3x - 5 \Leftrightarrow (x^2 + 2)y = x^3 + 3x - 5$$. (3)

Vì $$x^2 + 2 > 0$$ nên từ (3) suy ra

$$
y = \frac{x^3 + 3x - 5}{x^2 + 2} = \frac{x^3 + 2x + x - 5}{x^2 + 2} = x + \frac{x - 5}{x^2 + 2}.
$$

Vì $$x, y$$ là số nguyên nên $$(x + 5) \vdots (x^2 + 2)$$. *(Bản in ghi $$x + 5$$, đúng ra là $$x - 5$$.)*

Suy ra $$(x + 5)(x - 5) \vdots (x^2 + 2) \Rightarrow (x^2 + 2) - 27 \vdots (x^2 + 2) \Rightarrow 27 \vdots (x^2 + 2)$$.

Mà $$x^2 + 2 > 1$$ nên $$(x^2 + 2) \in \{3; 9; 27\} \Rightarrow x \in \{-1; 5\}$$.

Vậy phương trình có nghiệm nguyên $$(x; y)$$ là $$(-1; 3); (5; 5)$$.

**Bài toán 4.** Giải phương trình nghiệm nguyên

$$
x^2 y - 5x^2 - xy = x - y + 1.
$$

**Lời giải.** Ta có $$x^2 y - 5x^2 - xy = x - y + 1 \Leftrightarrow x^2 y - xy + y = 5x^2 + x + 1 \Leftrightarrow y(x^2 - x + 1) = 5x^2 + x + 1$$. (4)

Vì $$x^2 - x + 1 = \left(x - \frac{1}{2}\right)^2 + \frac{3}{4} > 0$$ nên từ (4) suy ra

$$
y = \frac{5x^2 + x + 1}{x^2 - x + 1} = \frac{5x^2 - 5x + 5 + 6x - 4}{x^2 - x + 1} = 5 + \frac{6x - 4}{x^2 - x + 1}.
$$

Vì $$x, y$$ là số nguyên nên $$(6x - 4) \vdots (x^2 - x + 1)$$.

Mà $$x^2 - x + 1 = x(x - 1) + 1$$ là số lẻ.

Suy ra $$(3x - 2) \vdots (x^2 - x + 1)$$

$$
\begin{aligned}
&\Rightarrow (3x^2 - 2x) \vdots (x^2 - x + 1) \\
&\Rightarrow (3x^2 - 2x) - 3(x^2 - x + 1) \vdots (x^2 - x + 1) \\
&\Rightarrow (x - 3) \vdots (x^2 - x + 1) \\
&\Rightarrow (3x - 2) - 3(x - 3) \vdots (x^2 - x + 1) \\
&\Rightarrow 7 \vdots (x^2 - x + 1) \Rightarrow x \in \{-2; 0; 1; 3\}.
\end{aligned}
$$

Vậy phương trình có các nghiệm nguyên $$(x; y)$$ là $$(0; 1); (1; 7); (3; 7)$$.

### Bài tập

**Bài 1.** Giải các phương trình nghiệm nguyên

a) $$2x + 5y + 3xy = 8$$;

b) $$2x^2 - 2xy = 5x - y - 19$$;

c) $$x^2 + x + 1 = 2xy + y$$;

d) $$2x^2 - 2xy + 1 + y = 0$$.
