---
layout: ttt_article
title: "Tìm giá trị của biến để giá trị của biểu thức là số nguyên"
issue: "200-201"
section: "Giải toán thế nào?"
author: "Phạm Văn Sơn"
pages: "38–40"
order: 380
---

**PHẠM VĂN SƠN**  
*GV. THCS Nguyễn Quang Bích, Tam Nông, Phú Thọ*

Bài toán tìm giá trị nguyên của biến để giá trị của biểu thức là số nguyên xuất hiện nhiều trong các kì thi học sinh giỏi lớp 9 và thi vào lớp 10. Bài viết này chúng tôi muốn đưa ra một số phương pháp để giải dạng toán này.

### 1. Phương pháp tách ra phần nguyên

**Bài toán 1.** Cho biểu thức

$$
P = \frac{x^3 + 2x^2 - 3x + 2}{x^2 - x}.
$$

Tìm giá trị nguyên của $$x$$ để giá trị của $$P$$ là số nguyên.

**Lời giải.** ĐKXĐ $$x \neq 0,\ x \neq 1$$.

Chia đa thức ở tử thức cho đa thức ở mẫu thức ta được

$$
P = \frac{x^3 + 2x^2 - 3x + 2}{x^2 - x} = x + 3 + \frac{2}{x^2 - x}.
$$

Do $$x$$ là số nguyên nên $$x + 3$$ là số nguyên.

Giá trị của $$P$$ là số nguyên $$\Leftrightarrow \dfrac{2}{x^2 - x} \in \mathbb{Z} \Leftrightarrow x^2 - x$$ là ước của $$2$$. (1)

Do $$x^2 - x = x(x - 1)$$ là số nguyên chẵn nên $$(1) \Leftrightarrow x^2 - x \in \{\pm 2\}$$.

Xét các trường hợp và giải ra ta được $$x \in \{-1; 2\}$$.

**Bài toán 2.** Cho biểu thức

$$
P = \frac{x^3 - 2x^2 + 7x - 7}{x^2 + 3}.
$$

Tìm giá trị nguyên của $$x$$ để giá trị của $$P$$ là số nguyên.

**Lời giải.** Chia đa thức ở tử thức cho đa thức ở mẫu thức ta được

$$
P = \frac{x^3 - 2x^2 + 7x - 7}{x^2 + 3} = x - 2 + \frac{4x - 1}{x^2 + 3}.
$$

Vì $$x$$ là số nguyên nên $$x - 2$$ là số nguyên. Để giá trị của $$P$$ là số nguyên thì

$$
\begin{aligned}
(4x - 1) \mathrel{\vdots} (x^2 + 3) &\Rightarrow (4x - 1)(4x + 1) \mathrel{\vdots} (x^2 + 3) \\
&\Rightarrow 16x^2 - 1 \mathrel{\vdots} (x^2 + 3) \\
&\Rightarrow 16(x^2 + 3) - 49 \mathrel{\vdots} (x^2 + 3).
\end{aligned}
$$

Mà $$16(x^2 + 3) \mathrel{\vdots} (x^2 + 3)$$.

Suy ra $$49 \mathrel{\vdots} (x^2 + 3)$$.

Mặt khác $$x^2 + 3 \ge 3$$.

Suy ra $$x^2 + 3 = 7$$ hoặc $$x^2 + 3 = 49$$.

Xét các trường hợp ta được $$x \in \{\pm 2\}$$.

Thử lại thỏa mãn.

Vậy $$x \in \{\pm 2\}$$.

### 2. Phương pháp kẹp

**Bài toán 3.** Cho biểu thức

$$
P = \frac{2}{3x + 2\sqrt{x} + 1}.
$$

Tìm giá trị nguyên của $$x$$ để giá trị của $$P$$ là số nguyên.

**Lời giải.** ĐKXĐ: $$x \ge 0$$.

Vì $$x \ge 0$$ nên $$3x + 2\sqrt{x} + 1 > 0 \Rightarrow P > 0$$.

Mặt khác $$3x + 2\sqrt{x} + 1 \ge 1 \Rightarrow P \le 2$$.

Suy ra $$0 < P \le 2$$.

Vì $$P$$ là số nguyên nên $$P = 1$$ hoặc $$P = 2$$.

Xét các trường hợp chỉ có $$x = 0$$ thỏa mãn.

**Nhận xét.** *Bài toán trên có thể sửa đề bài thành tìm số thực $$x$$ để giá trị của biểu thức $$P$$ là số nguyên, khi đó có thêm $$x = \dfrac{1}{9}$$ thỏa mãn.*

**Bài toán 4.** Cho biểu thức $$P = \dfrac{\sqrt{x} + 8}{\sqrt{x} + 3}$$. Tìm số thực $$x$$ để giá trị của biểu thức $$P$$ là số nguyên.

**Lời giải.**

**Cách 1.** ĐKXĐ $$x \ge 0$$.

Ta có $$P = \dfrac{\sqrt{x} + 8}{\sqrt{x} + 3} = 1 + \dfrac{5}{\sqrt{x} + 3} > 1$$.

Mà $$x \ge 0 \Rightarrow \sqrt{x} + 3 \ge 3 \Rightarrow P = 1 + \dfrac{5}{\sqrt{x} + 3} \le \dfrac{8}{3}$$.

Suy ra $$1 < P \le \dfrac{8}{3} < 3$$.

Mà $$P$$ là số nguyên nên $$P = 2$$.

Suy ra $$x = 4$$ (thỏa mãn).

Vậy $$x = 4$$.

**Cách 2.** ĐKXĐ $$x \ge 0$$.

Giả sử tồn tại $$x$$ để $$P$$ là số nguyên.

Ta có $$P = \dfrac{\sqrt{x} + 8}{\sqrt{x} + 3} \Rightarrow P(\sqrt{x} + 3) = \sqrt{x} + 8 \Rightarrow \sqrt{x}(P - 1) = 8 - 3P$$. (1)

- Nếu $$P = 1$$, thay vào (1) không thỏa mãn.
- Nếu $$P \neq 1$$ thì từ (1) suy ra

$$
\frac{8 - 3P}{P - 1} = \sqrt{x} \ge 0 \Rightarrow 1 < P \le \frac{8}{3}.
$$

Mà $$P$$ là số nguyên nên $$P = 2$$.

Vậy $$x = 4$$.

**Bài toán 5.** Cho biểu thức

$$
P = \frac{3\sqrt{x}}{(\sqrt{x} - 1)^2 + 3}.
$$

Tìm số thực $$x$$ để giá trị của $$P$$ là số nguyên.

**Lời giải.** ĐKXĐ $$x \ge 0$$.

- Nếu $$x = 0$$ thì $$P = 0$$ (thỏa mãn).
- Nếu $$x > 0$$, ta có

$$
P = \frac{3\sqrt{x}}{(\sqrt{x} - 1)^2 + 3} = \frac{3\sqrt{x}}{x - 2\sqrt{x} + 4} = \frac{3}{\sqrt{x} + \dfrac{4}{\sqrt{x}} - 2}.
$$

Áp dụng bất đẳng thức AM-GM với hai số dương ta có

$$
\sqrt{x} + \frac{4}{\sqrt{x}} - 2 \ge 2\sqrt{\sqrt{x} \cdot \frac{4}{\sqrt{x}}} - 2 = 2 \Rightarrow 0 < P \le \frac{3}{2}.
$$

Mà $$P$$ là số nguyên nên $$P = 1$$.

Suy ra $$x = 1$$ hoặc $$x = 16$$.

Vậy $$x \in \{0; 1; 16\}$$.

### 3. Phương pháp sử dụng tính chất của số vô tỉ, số hữu tỉ

**Bài toán 6.** Cho biểu thức $$A = \dfrac{\sqrt{x} + 5}{\sqrt{x} - 5}$$. Tìm số thực $$x$$ để giá trị của biểu thức $$A$$ là số nguyên.

**Lời giải.** ĐKXĐ: $$x \ge 0,\ x \neq 25$$.

Ta có $$A = \dfrac{\sqrt{x} + 5}{\sqrt{x} - 5} = 1 + \dfrac{10}{\sqrt{x} - 5}$$.

- Nếu $$\sqrt{x}$$ là số vô tỉ thì $$\dfrac{10}{\sqrt{x} - 5}$$ là số vô tỉ. Suy ra $$A$$ là số vô tỉ (loại).

Do đó để $$A$$ nguyên thì $$\sqrt{x}$$ là số hữu tỉ.

Đặt $$\sqrt{x} = \dfrac{p}{q}$$ với $$p, q \in \mathbb{N}$$, $$q \neq 0$$ là số nguyên dương và $$(p, q) = 1$$, $$p \neq 5q$$.

Khi đó $$A = \dfrac{p + 5q}{p - 5q} \in \mathbb{Z} \Rightarrow \dfrac{p + 5q}{p - 5q} = k \in \mathbb{Z}$$.

Suy ra $$p(1 - k) = -5q(k + 1)$$.

Do $$p, q$$ là số nguyên dương nên $$(1 - k)(k + 1) \le 0$$.

Suy ra $$k > 1$$ hoặc $$k \le -1$$ (vì $$k \neq 1$$).

Ta thấy $$x = \left(\dfrac{p}{q}\right)^2 = \left[\dfrac{5(k + 1)}{k - 1}\right]^2 \neq 25$$.

Mặt khác $$x = 0 = \left[\dfrac{5(-1 + 1)}{-1 - 1}\right]^2$$.

Vậy $$x = \left[\dfrac{5(k + 1)}{k - 1}\right]^2$$ với $$k \in \mathbb{Z},\ k \neq 0$$ và $$k \neq 1$$.

**Bài toán 7.** Cho biểu thức $$B = \dfrac{2x}{\sqrt{x - 4}}$$. Tìm số hữu tỉ $$x$$ để giá trị của $$B$$ là số nguyên.

**Lời giải.** ĐKXĐ $$x > 4$$.

Nếu $$\sqrt{x - 4}$$ là số vô tỉ thì $$B = \dfrac{2x}{\sqrt{x - 4}}$$ là số vô tỉ (loại).

Do đó $$\sqrt{x - 4}$$ là số hữu tỉ.

Đặt $$\sqrt{x - 4} = \dfrac{p}{q}$$, với $$p, q$$ là các số nguyên dương và $$(p, q) = 1$$.

Suy ra $$x = \left(\dfrac{p}{q}\right)^2 + 4$$.

Khi đó

$$
B = \frac{2p^2 + 8q^2}{pq} = k \in \mathbb{Z} \Rightarrow 2p^2 + 8q^2 = kpq \mathrel{\vdots} q \Rightarrow 2p^2 \mathrel{\vdots} q \Rightarrow 2 \mathrel{\vdots} q
$$

(vì $$(p, q) = 1$$ nên $$(p^2, q) = 1$$).

Tương tự ta có

$$
2p^2 + 8q^2 = kpq \mathrel{\vdots} p \Rightarrow 8q^2 \mathrel{\vdots} p \Rightarrow 8 \mathrel{\vdots} p
$$

(vì $$(p, q) = 1$$ nên $$(p, q^2) = 1$$).

Ta có $$q$$ là ước dương của $$2$$, $$p$$ là ước dương của $$8$$, $$(p, q) = 1$$ nên ta có bảng giá trị sau:

| $$q$$ | $$1$$ | $$1$$ | $$1$$ | $$1$$ | $$2$$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| $$p$$ | $$1$$ | $$2$$ | $$4$$ | $$8$$ | $$1$$ |
| $$x$$ | $$5$$ | $$8$$ | $$20$$ | $$68$$ | $$\dfrac{17}{4}$$ |
| $$B$$ | $$10$$ | $$8$$ | $$10$$ | $$17$$ | $$17$$ |

Vậy $$x \in \left\{5; 8; 20; 68; \dfrac{17}{4}\right\}$$.

### Bài tập vận dụng

**Bài 1.** Tìm số nguyên $$x$$ để giá trị biểu thức sau là số nguyên:

a) $$A = \dfrac{x^4 + 1}{x^2 + 1}$$;

b) $$B = \dfrac{4x^3 + 2x^2 + 9x + 7}{2x^2 + 3}$$.

**Bài 2.** Cho biểu thức $$E = \dfrac{8\sqrt{x} + 16}{x + 4\sqrt{x} + 5}$$. Tìm số thực $$x$$ để giá trị của $$E$$ là số nguyên.
