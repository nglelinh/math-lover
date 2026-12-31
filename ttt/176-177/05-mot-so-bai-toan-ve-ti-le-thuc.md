---
layout: ttt_article
title: "Một số bài toán về tỉ lệ thức"
issue: "176-177"
section: "Dành cho học sinh lớp 6 & 7"
author: "Nguyễn Ngọc Hùng (GV. THCS Hoàng Xuân Hãn, Đức Thọ, Hà Tĩnh)"
pages: "5-6"
order: 50
---

*Các dạng toán về tỉ lệ thức xuất hiện nhiều trong các bài kiểm tra học kì hoặc trong các đề thi học sinh giỏi lớp 7. Sau đây là một số bài toán về tỉ lệ thức.*

**Bài toán 1.** Cho các số thực $$a, b, c$$ khác $$0$$ thỏa mãn

$$\frac{a + b - c}{c} = \frac{a + c - b}{b} = \frac{b + c - a}{a}.$$

Tính $$A = \frac{(a + b)(b + c)(c + a)}{abc}$$.

*Lời giải.* Áp dụng tính chất dãy tỉ số bằng nhau ta có

$$\frac{a + b - c}{c} = \frac{a + c - b}{b} = \frac{b + c - a}{a} = \frac{a + b + c}{a + b + c} = 1 \quad (\text{vì } a + b + c \neq 0).$$

Do đó $$a + b - c = c$$; $$a + c - b = b$$; $$b + c - a = a$$.

Suy ra $$a + b = 2c$$; $$a + c = 2b$$; $$b + c = 2a$$.

Vậy

$$A = \frac{(a + b)(b + c)(c + a)}{abc} = \frac{2c \cdot 2a \cdot 2b}{abc} = 8.$$

**Bài toán 2.** Cho các số thực $$a, b, c$$ khác $$0$$ thỏa mãn

$$\begin{cases} a + b + c = 1 \\ a^2 + b^2 + c^2 = 1 \end{cases} \quad \text{và} \quad \frac{x}{a} = \frac{y}{b} = \frac{z}{c}.$$

Chứng minh rằng $$xy + yz + zx = 0$$.

*Lời giải.* Áp dụng tính chất dãy tỉ số bằng nhau ta có

$$\frac{x}{a} = \frac{y}{b} = \frac{z}{c} = \frac{x + y + z}{a + b + c} = x + y + z \Rightarrow \frac{x^2}{a^2} = \frac{y^2}{b^2} = \frac{z^2}{c^2} = (x + y + z)^2.$$

Mặt khác

$$\frac{x}{a} = \frac{y}{b} = \frac{z}{c} \Rightarrow \frac{x^2}{a^2} = \frac{y^2}{b^2} = \frac{z^2}{c^2} = \frac{x^2 + y^2 + z^2}{a^2 + b^2 + c^2} = x^2 + y^2 + z^2.$$

Từ đó suy ra $$x^2 + y^2 + z^2 = (x + y + z)^2 \Rightarrow xy + yz + zx = 0$$.

**Bài toán 3.** Cho các số thực $$a, b, c$$ thỏa mãn

$$\frac{a}{2016} = \frac{b}{2015} = \frac{c}{2014}.$$

Chứng minh rằng $$4(a - b)(b - c) = (a - c)^2$$.

*Lời giải.* Áp dụng tính chất dãy tỉ số bằng nhau ta có

$$\frac{a}{2016} = \frac{b}{2015} = \frac{c}{2014} = \frac{a - b}{2016 - 2015} = \frac{a - c}{2016 - 2014} = \frac{b - c}{2015 - 2014} = \frac{a - b}{1} = \frac{a - c}{2} = \frac{b - c}{1}.$$

Suy ra

$$\begin{cases} 2(a - b) = a - c \\ 2(b - c) = a - c \end{cases} \Rightarrow 4(a - b)(b - c) = (a - c)^2.$$

**Bài toán 4.** Cho các số thực $$x, y, z, a, b, c$$ thỏa mãn

$$\frac{x}{a + 2b + c} = \frac{y}{2a + b - c} = \frac{z}{4a - 4b + c}.$$

Chứng minh rằng

$$\frac{a}{x + 2y + z} = \frac{b}{2x + y - z} = \frac{c}{4x - 4y + z}$$

*(biết rằng các mẫu thức khác $$0$$)*.

*Lời giải.* Áp dụng tính chất dãy tỉ số bằng nhau ta có

$$\frac{x}{a + 2b + c} = \frac{2y}{4a + 2b - 2c} = \frac{z}{4a - 4b + c} = \frac{x + 2y + z}{(a + 2b + c) + (4a + 2b - 2c) + (4a - 4b + c)} = \frac{x + 2y + z}{9a}. \quad (1)$$

$$\frac{2x}{2a + 4b + 2c} = \frac{y}{2a + b - c} = \frac{z}{4a - 4b + c} = \frac{2x + y - z}{(2a + 4b + 2c) + (2a + b - c) - (4a - 4b + c)} = \frac{2x + y - z}{9b}. \quad (2)$$

$$\frac{4x}{4a + 8b + 4c} = \frac{4y}{8a + 4b - 4c} = \frac{z}{4a - 4b + c} = \frac{4x - 4y + z}{(4a + 8b + 4c) - (8a + 4b - 4c) + (4a - 4b + c)} = \frac{4x - 4y + z}{9c}. \quad (3)$$

Từ $$(1), (2)$$ và $$(3)$$ suy ra

$$\frac{x + 2y + z}{9a} = \frac{2x + y - z}{9b} = \frac{4x - 4y + z}{9c} \Rightarrow \frac{a}{x + 2y + z} = \frac{b}{2x + y - z} = \frac{c}{4x - 4y + z}.$$

**Bài toán 5.** Cho các số thực $$a, b, c$$ khác $$0$$ thỏa mãn

$$\frac{bz - cy}{a} = \frac{cx - az}{b} = \frac{ay - bx}{c}.$$

Chứng minh rằng $$\frac{x}{a} = \frac{y}{b} = \frac{z}{c}$$.

*Lời giải.* Áp dụng tính chất dãy tỉ số bằng nhau ta có

$$\begin{aligned}
\frac{bz - cy}{a} = \frac{cx - az}{b} = \frac{ay - bx}{c} &= \frac{abz - acy}{a^2} = \frac{bcx - abz}{b^2} = \frac{acy - bcx}{c^2} \\
&= \frac{abz - acy + bcx - abz + acy - bcx}{a^2 + b^2 + c^2} = 0.
\end{aligned}$$

Suy ra

$$\begin{cases} bz = cy \\ cx = az \\ ay = bx \end{cases} \Rightarrow \frac{x}{a} = \frac{y}{b} = \frac{z}{c}.$$

**Bài toán 6.** Cho các số thực $$x, y, z, a, b, c$$ khác $$0$$ thỏa mãn $$\frac{x}{a} = \frac{y}{b} = \frac{z}{c}$$. Chứng minh rằng

$$\frac{x^2 + y^2 + z^2}{(ax + by + cz)^2} = \frac{1}{a^2 + b^2 + c^2}$$

*(biết rằng các mẫu khác $$0$$)*.

*Lời giải.* Áp dụng tính chất dãy tỉ số bằng nhau ta có

$$\frac{x}{a} = \frac{y}{b} = \frac{z}{c} = \frac{x^2}{ax} = \frac{y^2}{by} = \frac{z^2}{cz} = \frac{x^2 + y^2 + z^2}{ax + by + cz}$$

$$\Rightarrow \frac{x}{a} = \frac{x^2 + y^2 + z^2}{ax + by + cz} \Rightarrow \frac{x^2}{a^2} = \frac{(x^2 + y^2 + z^2)^2}{(ax + by + cz)^2}. \quad (1)$$

Mặt khác

$$\frac{x}{a} = \frac{y}{b} = \frac{z}{c} \Rightarrow \frac{x^2}{a^2} = \frac{y^2}{b^2} = \frac{z^2}{c^2} = \frac{x^2 + y^2 + z^2}{a^2 + b^2 + c^2}. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra

$$\frac{(x^2 + y^2 + z^2)^2}{(ax + by + cz)^2} = \frac{x^2 + y^2 + z^2}{a^2 + b^2 + c^2} \Rightarrow \frac{x^2 + y^2 + z^2}{(ax + by + cz)^2} = \frac{1}{a^2 + b^2 + c^2}$$

*(vì $$x, y, z$$ khác $$0$$ nên $$x^2 + y^2 + z^2 \neq 0$$)*.

## Bài tập

**Bài 1.** Cho các số thực $$a, b, c$$ khác $$0$$ thỏa mãn $$a + b + c = 2$$; $$a^2 + b^2 + c^2 = 4$$ và $$\frac{x}{a} = \frac{y}{b} = \frac{z}{c}$$. Chứng minh rằng $$xy + yz + zx = 0$$.

**Bài 2.** Cho $$x$$ khác $$0, -1, 1$$ thỏa mãn $$\frac{a}{x - 1} = \frac{b}{x} = \frac{c}{x + 1}$$. Chứng minh rằng $$4(a - b)(b - c) = (a - c)^2$$.

**Bài 3.** Cho các số thực $$a, b, c$$ khác $$0$$ thỏa mãn

$$\frac{x}{a + 2b - c} = \frac{y}{2a + b + c} = \frac{z}{4b + c - 4a}.$$

Chứng minh rằng

$$\frac{a}{x + 2y - z} = \frac{b}{2x + y + z} = \frac{c}{4y + z - 4x}$$

*(biết rằng các mẫu thức khác $$0$$)*.

**Bài 4.** Cho các số thực $$a, b, c$$ khác $$0$$ thỏa mãn

$$\frac{4bz - 5cy}{3a} = \frac{5cx - 3az}{4b} = \frac{3ay - 4bx}{5c}.$$

Chứng minh rằng $$\frac{x}{3a} = \frac{y}{4b} = \frac{z}{5c}$$.

**Bài 5.** Cho các số thực $$x, y, z$$ khác $$0$$ thỏa mãn $$\frac{1}{x} = \frac{3}{y} = \frac{4}{z}$$. Chứng minh rằng $$(x + 3y + 4z)^2 = 26(x^2 + 9y^2 + 16z^2)$$.

**Bài 6.** Cho các số thực $$x, y, z, a, b, c$$ khác $$0$$ thỏa mãn

$$\frac{x^2 - 6yz}{a} = \frac{4y^2 - 3zx}{2b} = \frac{9z^2 - 2xy}{3c}.$$

Chứng minh rằng

$$\frac{a^2 - 6bc}{x} = \frac{4b^2 - 3ca}{2y} = \frac{9c^2 - 2ab}{3z}.$$

**Bài 7.** Cho các số thực $$a, b, c$$ khác $$0$$ và đôi một khác nhau thỏa mãn $$a(y + z) = b(z + x) = c(x + y)$$. Chứng minh rằng

$$\frac{y - z}{a(b - c)} = \frac{z - x}{b(c - a)} = \frac{x - y}{c(a - b)}.$$
