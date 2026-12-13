---
layout: ttt_article
title: "Bài toán chứng minh chia hết có điều kiện"
slug: bai-toan-chung-minh-chia-het-co-dieu-kien
section: "Dành cho học sinh lớp 6 & 7"
author: "Nguyễn Anh Tuấn (GV. THCS Hòa Hiếu 2, TX. Thái Hòa, Nghệ An)"
issue: "164-165"
month: 11
year: 2016
magazine_pages: "3-4"
lang: vi
permalink: /ttt/164-165/bai-toan-chung-minh-chia-het-co-dieu-kien/
---

Trong quá trình giải toán về phép chia các số nguyên chúng ta thường gặp dạng toán sau: *Cho biết $$A \vdots m$$ chứng minh rằng $$B \vdots m$$, hoặc Chứng minh rằng $$A \vdots m \Leftrightarrow B \vdots m$$. Ý tưởng chính để giải dạng toán này là chứng minh $$(kA \pm tB) \vdots m$$ trong đó $$k, t \in \mathbb{N}^*$$ và $$(k, m) = 1$$, $$(t, m) = 1$$, từ đó ta sẽ suy ra được điều phải chứng minh.*

Trong bài viết này, chúng ta thường sử dụng các kiến thức cơ bản sau:

1. Nếu tổng (hiệu) của hai số chia hết cho $$m$$ và một trong hai số đó chia hết cho $$m$$ thì số còn lại chia hết cho $$m$$.
2. Mọi số tự nhiên đều viết được dưới dạng tổng các chữ số của nó cộng với một số chia hết cho $$9$$.
3. Nếu tích $$a \cdot b$$ chia hết cho $$c$$ mà $$(b, c) = 1$$ thì $$a$$ chia hết cho $$c$$.

Chúng ta cùng xét một số ví dụ sau:

**Ví dụ 1.** Cho $$a, b \in \mathbb{Z}$$, chứng minh rằng

$$2a + 5b \vdots 11 \Leftrightarrow a + 8b \vdots 11.$$

*Lời giải.*

**Cách 1.** Ta có

$$5(2a + 5b) + (a + 8b) = 11(a + 3b) \vdots 11.$$

Do đó $$a + 8b \vdots 11 \Leftrightarrow 5(2a + 5b) \vdots 11 \Leftrightarrow 2a + 5b \vdots 11$$ (vì $$(5, 11) = 1$$).

**Cách 2.** Ta có

$$6(2a + 5b) - (a + 8b) = 11(a + 2b) \vdots 11.$$

Do đó $$a + 8b \vdots 11 \Leftrightarrow 6(2a + 5b) \vdots 11 \Leftrightarrow 2a + 5b \vdots 11$$ (vì $$(6, 11) = 1$$).

*Các bạn giải tương tự như trên trong cách 3, 4, 5 dưới đây và hãy tìm thêm các hệ thức khác như thế.*

**Cách 3.** $$(2a + 5b) + 9(a + 8b) = 11(a + 7b) \vdots 11.$$

**Cách 4.** $$13(a + 8b) - (2a + 5b) = 11(a + 9b) \vdots 11.$$

**Cách 5.** $$2(a + 8b) - (2a + 5b) = 11b \vdots 11.$$

**Ví dụ 2.** Cho $$A = 7^n + 3n - 1$$ và $$B = 7^{n+1} + 3(n + 1) - 1$$ (với $$n \in \mathbb{N}$$). Chứng minh rằng $$A \vdots 9 \Leftrightarrow B \vdots 9$$.

*Lời giải.* Ta có

$$\begin{aligned}
7A - B &= 7(7^n + 3n - 1) - \left(7^{n+1} + 3(n + 1) - 1\right) \\
&= 18n - 9 = 9(2n - 1) \vdots 9.
\end{aligned}$$

Do đó $$A \vdots 9 \Leftrightarrow 7A \vdots 9 \Leftrightarrow B \vdots 9$$ (vì $$(7, 9) = 1$$).

**Ví dụ 3.**
a) Chứng minh rằng $$\overline{abc} + \overline{deg} \vdots 37 \Leftrightarrow \overline{abcdeg} \vdots 37$$.
b) Chứng minh rằng $$\overline{abc} - \overline{deg} \vdots 7 \Leftrightarrow \overline{abcdeg} \vdots 7$$.
c) Chứng minh rằng $$\overline{abcdef} \vdots 11 \Leftrightarrow \overline{ab} + \overline{cd} + \overline{ef} \vdots 11$$.

*Lời giải.*

a) Ta có

$$\begin{aligned}
\overline{abcdeg} - (\overline{abc} + \overline{deg}) &= (1000\overline{abc} + \overline{deg}) - (\overline{abc} + \overline{deg}) \\
&= 999\overline{abc} = 37 \cdot 27 \cdot \overline{abc} \vdots 37.
\end{aligned}$$

Do đó $$\overline{abc} + \overline{deg} \vdots 37 \Leftrightarrow \overline{abcdeg} \vdots 37$$.

b) Ta có

$$\begin{aligned}
\overline{abcdeg} + (\overline{abc} - \overline{deg}) &= (1000\overline{abc} + \overline{deg}) + (\overline{abc} - \overline{deg}) \\
&= 1001\overline{abc} \vdots 7.
\end{aligned}$$

Do đó $$\overline{abc} - \overline{deg} \vdots 7 \Leftrightarrow \overline{abcdeg} \vdots 7$$.

c) Ta có

$$\begin{aligned}
\overline{abcdef} - (\overline{ab} + \overline{cd} + \overline{ef}) &= (10000\overline{ab} + 100\overline{cd} + \overline{ef}) - (\overline{ab} + \overline{cd} + \overline{ef}) \\
&= 11(909\overline{ab} + 9\overline{cd}) \vdots 11.
\end{aligned}$$

Từ đó suy ra $$\overline{abcdef} \vdots 11 \Leftrightarrow (\overline{ab} + \overline{cd} + \overline{ef}) \vdots 11$$.

**Ví dụ 4.** Cho một số tự nhiên có ba chữ số chia hết cho $$37$$. Chứng minh rằng bằng cách hoán vị vòng quanh các chữ số của số đó, ta được hai số nữa cũng chia hết cho $$37$$.

*Lời giải.* Giả sử $$\overline{abc} \vdots 37$$, khi đó ta cần chứng minh $$\overline{bca} \vdots 37$$ và $$\overline{cab} \vdots 37$$.

Thật vậy, ta có

$$\begin{aligned}
10\overline{abc} - \overline{bca} &= (1000a + 10\overline{bc}) - (10\overline{bc} + a) \\
&= 999a = 37 \cdot 27 \cdot a \vdots 37.
\end{aligned}$$

Suy ra $$\overline{bca} \vdots 37$$ (vì $$\overline{abc} \vdots 37$$ nên $$10\overline{abc} \vdots 37$$).

$$\begin{aligned}
10\overline{cab} - \overline{abc} &= (1000c + 10\overline{ab}) - (10\overline{ab} + c) \\
&= 999c = 37 \cdot 27 \cdot c \vdots 37.
\end{aligned}$$

Suy ra $$10\overline{cab} \vdots 37$$ (vì $$\overline{abc} \vdots 37$$). Vậy $$\overline{cab} \vdots 37$$ (vì $$(10, 37) = 1$$).

**Ví dụ 5.** Cho một số tự nhiên chia hết cho $$7$$ gồm sáu chữ số. Chứng minh rằng nếu chuyển chữ số đầu xuống cuối cùng, ta vẫn được một số chia hết cho $$7$$.

*Lời giải.* Giả sử $$\overline{abcdef} \vdots 7$$, ta có

$$\begin{aligned}
10^5 \cdot \overline{bcdefa} - \overline{abcdef} &= 10^5(10\overline{bcdef} + a) - (10^5 a + \overline{bcdef}) \\
&= 999999\overline{bcdef} = 7 \cdot 142857 \cdot \overline{bcdef} \vdots 7.
\end{aligned}$$

Vì $$\overline{abcdef} \vdots 7$$ nên $$10^5 \cdot \overline{bcdefa} \vdots 7 \Rightarrow \overline{bcdefa} \vdots 7$$ (vì $$(10^5, 7) = 1$$).

**Ví dụ 6.** Cho một số tự nhiên chia hết cho $$7$$ có ba chữ số, trong đó chữ số hàng chục bằng chữ số hàng đơn vị. Chứng minh rằng tổng các chữ số của nó chia hết cho $$7$$.

*Lời giải.* Giả sử $$\overline{abb} \vdots 7$$, ta có

$$\begin{aligned}
100(a + b + b) - \overline{abb} &= 100(a + 2b) - (100a + 10b + b) \\
&= 189b \vdots 7.
\end{aligned}$$

Suy ra $$100(a + 2b) \vdots 7 \Rightarrow a + 2b \vdots 7$$ (vì $$(100, 7) = 1$$).

**Ví dụ 7.** Chứng minh rằng $$5a^2 + 15ab - b^2 \vdots 49 \Leftrightarrow 3a + b \vdots 7$$ (với $$a, b \in \mathbb{Z}$$).

*Lời giải.*

- Nếu $$5a^2 + 15ab - b^2 \vdots 49 \Rightarrow 5a^2 + 15ab - b^2 \vdots 7$$. $$(1)$$

Mặt khác lại có

$$(5a^2 + 15ab - b^2) + (3a + b)^2 = 7a(2a + 3b) \vdots 7. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$(3a + b)^2 \vdots 7 \Rightarrow 3a + b \vdots 7$$ (vì $$7$$ là số nguyên tố).

- Nếu $$3a + b \vdots 7$$, ta có

$$(3a + b) + 2(2a + 3b) = 7(a + b) \vdots 7 \Rightarrow 2(2a + 3b) \vdots 7 \Rightarrow 2a + 3b \vdots 7 \quad (\text{vì } (2, 7) = 1).$$

Suy ra

$$(5a^2 + 15ab - b^2) + (3a + b)^2 = 7a(2a + 3b) \vdots 49. \quad (3)$$

Vì $$3a + b \vdots 7$$ nên $$(3a + b)^2 \vdots 49$$. $$(4)$$

Từ $$(3)$$ và $$(4)$$ suy ra $$5a^2 + 15ab - b^2 \vdots 49$$.

Vậy $$5a^2 + 15ab - b^2 \vdots 49 \Leftrightarrow 3a + b \vdots 7$$.

**Nhận xét.** *Chúng ta có thể vận dụng ý tưởng trên vào bài toán chứng minh chia hết không có điều kiện, tức là muốn chứng minh $$A \vdots m$$ ta sẽ chứng minh $$(A \pm km) \vdots m$$ trong đó $$k \in \mathbb{N}^*$$.*

## Bài tập tự luyện

**Bài 1.** Chứng minh rằng nếu $$g + 3e + 2d - c - 3b - 2a \vdots 7$$ thì $$\overline{abcdeg} \vdots 7$$.

**Bài 2.** Chứng minh rằng:
a) $$\overline{abcd} \vdots 29 \Leftrightarrow (a + 3b + 9c + 27d) \vdots 29$$.
b) $$\overline{abc} \vdots 23 \Leftrightarrow 30a + 3b - 2c \vdots 23$$.

**Bài 3.** Cho $$x, y \in \mathbb{N}$$. Chứng minh rằng $$2x + 3y \vdots 17 \Leftrightarrow 9x + 5y \vdots 17$$.

**Bài 4.**
a) Chứng minh rằng $$10^n + 72n - 1 \vdots 81$$ ($$n \in \mathbb{N}$$).
b) Chứng minh rằng số gồm $$27$$ nhóm chữ số $$10$$ thì chia hết cho $$27$$.
c) Hai số tự nhiên $$a$$ và $$4a$$ có tổng các chữ số bằng nhau. Chứng minh rằng $$a$$ chia hết cho $$3$$.

**Bài 5.** Cho $$x, y \in \mathbb{Z}$$, chứng minh rằng:
a) $$x^2 + 20xy + 269y^2 \vdots 169 \Leftrightarrow 2x + 7y \vdots 13$$.
b) $$3x + 2y \vdots 11 \Leftrightarrow x^2 + 16xy - 57y^2 \vdots 121$$.

**Bài 6.** Chứng minh rằng với mọi $$n \in \mathbb{N}$$ thì:
a) $$9^{2n} + 2009 \vdots 10$$;
b) $$9 \cdot 10^n + 72 \vdots 81$$.

**Bài 7.**
a) Hai số tự nhiên $$a$$ và $$2a$$ đều có tổng các chữ số bằng $$k$$. Chứng minh rằng $$a$$ chia hết cho $$9$$.
b) Chứng minh rằng $$10^n + 18n - 1$$ chia hết cho $$27$$.
c) Chứng minh rằng số gồm $$81$$ chữ số $$1$$ thì chia hết cho $$81$$.
