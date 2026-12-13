---
layout: ttt_article
title: "Giải một số phương trình nghiệm nguyên bằng phương pháp chặn"
slug: "02-giai-mot-so-phuong-trinh-nghiem-nguyen-bang-phuong-phap-chan"
section: "Học ra sao?"
author: "Mai Văn Năm (GV. THCS Khánh Hồng, Yên Khánh, Ninh Bình)"
issue: 187
month: 10
year: 2018
magazine_pages: "2–4"
lang: vi
permalink: /ttt/187/02-giai-mot-so-phuong-trinh-nghiem-nguyen-bang-phuong-phap-chan/
---

*Phương trình nghiệm nguyên là dạng toán xuất hiện nhiều trong các đề thi học sinh giỏi và đề thi vào lớp 10 THPT chuyên. Bài viết này xin giới thiệu phương pháp chặn để giải phương trình nghiệm nguyên.*

## 1. Phương pháp chặn trong tổng hoặc hiệu

Sử dụng tính chất: Tổng của các số nguyên dương luôn lớn hơn một số hạng bất kì trong tổng đó.

- Nếu $$a, b, c \ge 0$$ và $$a + b + c = d$$ thì $$a, b, c \le d$$.
- Nếu $$a, b, c \ge 0$$ và $$a - b - c = d$$ thì $$a \ge d$$.

**Bài toán 1.** Tìm các cặp số nguyên không âm $$(x; y)$$ thỏa mãn $$x - y = x^2 + xy + y^2$$.

**Lời giải.** Vì $$x, y$$ là các số nguyên không âm nên

$$x \ge x - y = x^2 + y^2 + xy \ge 2xy + xy = 3xy.$$

- Nếu $$x = 0$$ thì $$-y = y^2 \Rightarrow y = 0$$.
- Nếu $$x > 0$$ kết hợp với $$x \ge 3xy$$ ta được $$1 \ge 3y$$, từ đó $$y = 0 \Rightarrow x = x^2 \Rightarrow x = 1$$.

Vậy phương trình có nghiệm $$(x; y)$$ là $$(0; 0)$$; $$(1; 0)$$.

**Bài toán 2.** Tìm các số tự nhiên $$x, y, z$$ thỏa mãn $$\overline{xyz} = (x + y + z)^3$$.

**Lời giải.** Từ đề bài suy ra

$$64 = 4^3 < \overline{xyz} = (x + y + z)^3 < 10^3 = 1000.$$

Do đó $$4 < x + y + z < 10$$.

Suy ra $$x + y + z \in \{5; 6; 7; 8; 9\}$$.

- Nếu $$x + y + z = 5$$ thì $$\overline{xyz} = 5^3 = 125$$ (loại).
- Nếu $$x + y + z = 6$$ thì $$\overline{xyz} = 6^3 = 216$$ (loại).
- Nếu $$x + y + z = 7$$ thì $$\overline{xyz} = 7^3 = 343$$ (loại).
- Nếu $$x + y + z = 8$$ thì $$\overline{xyz} = 8^3 = 512$$ (thỏa mãn).
- Nếu $$x + y + z = 9$$ thì $$\overline{xyz} = 9^3 = 729$$ (loại).

Vậy $$(x; y; z) = (5; 1; 2)$$.

## 2. Phương pháp chặn trên tập hợp nghiệm

*Ta dự đoán phương trình có một số hữu hạn nghiệm nguyên sau đó chỉ ra các giá trị khác của biến không phải là nghiệm của phương trình.*

**Bài toán 3.** Giải phương trình nghiệm nguyên $$x(x^2 + x + 1) = 4^y - 1$$.

**Lời giải.** Phương trình đã cho tương đương với $$(x^2 + 1)(x + 1) = 4^y$$.

Vì $$x, y$$ là số nguyên nên $$x, y \ge 0$$.

- Nếu $$x = 0$$ thì $$y = 0$$ (thỏa mãn).
- Nếu $$x > 0$$ thì $$y > 0$$.

Do đó $$4^y$$ là số chẵn nên $$x + 1$$ là số chẵn.

Đặt $$x = 2k + 1$$ ($$k \in \mathbb{N}$$) khi đó ta có

$$(2k^2 + 2k + 1)(k + 1) = 4^{y-1}.$$

Vì $$4^{y-1}$$ chỉ có ước lẻ là $$1$$. Mà $$2k^2 + 2k + 1$$ là ước lẻ của $$4^{y-1}$$ nên $$k = 0$$.

Suy ra $$x = 1 \Rightarrow y = 1$$.

Vậy phương trình có nghiệm nguyên $$(x; y)$$ là $$(0; 0)$$; $$(1; 1)$$.

**Bài toán 4.** Tìm nghiệm nguyên dương của phương trình $$4xyz = x + 2y + 4z + 3$$.

**Lời giải.**

- Xét $$x = 1$$ thay vào phương trình ta có

$$4yz - 2y - 4z = 4 \Leftrightarrow 2yz - y - 2z = 2 \Leftrightarrow (y - 1)(2z - 1) = 3.$$

Vì $$x, y$$ là số nguyên dương nên

$$\begin{cases} y - 1 = 1 \\ 2z - 1 = 3 \end{cases} \quad \text{hoặc} \quad \begin{cases} y - 1 = 3 \\ 2z - 1 = 1. \end{cases}$$

Giải ra ta được $$(y; z) = (2; 2)$$; $$(4; 1)$$.

- Xét $$x \ge 2$$ ta có

$$2y + 4z + 3 = 4xyz - x = x(4yz - 1) \ge 2(4yz - 1) = 8yz - 2.$$

Suy ra $$8yz - 2y - 4z \le 5 \Leftrightarrow (2y - 1)(4z - 1) \le 6$$.

Vì $$4z - 1 \ge 3$$ nên $$2y - 1 \le 2$$ hay $$2y \le 3 \Rightarrow y = 1$$.

Thay vào phương trình ta được

$$4xz - x - 4z = 5 \Leftrightarrow (x - 1)(4z - 1) = 6.$$

Do $$4z - 1 \ge 3$$ và là ước lẻ của $$6$$ nên

$$\begin{cases} x - 1 = 2 \\ 4z - 1 = 3 \end{cases} \Leftrightarrow \begin{cases} x = 3 \\ z = 1. \end{cases}$$

Vậy phương trình có nghiệm nguyên $$(x; y; z)$$ là $$(1; 2; 2)$$; $$(1; 4; 1)$$; $$(3; 1; 1)$$.

## 3. Phương pháp chặn sử dụng bất đẳng thức

*Sử dụng các bất đẳng thức cơ bản hay các bất đẳng thức cổ điển để đánh giá hai vế của phương trình, sau đó tìm điều kiện để đẳng thức xảy ra, ta tìm được nghiệm của phương trình.*

**Bài toán 5.** Giải phương trình nghiệm nguyên

$$3(x^4 + y^4 + x^2 + y^2 + 2) = 2(x^2 - x + 1)(y^2 - y + 1).$$

**Lời giải.** Ta có $$(x + 1)^2 \ge 0$$ nên

$$2x^2 + 4x + 2 \ge 0 \Rightarrow 3(x^2 + x + 1) \ge x^2 - x + 1. \quad (1)$$

Ta lại có

$$x^4 + x^2 + 1 = (x^2 + 1)^2 - x^2 = (x^2 + x + 1)(x^2 - x + 1) \ge \frac{1}{3}(x^2 - x + 1)^2. \quad (2)$$

Tương tự

$$y^4 + y^2 + 1 \ge \frac{1}{3}(y^2 - y + 1)^2. \quad (3)$$

Cộng theo vế của $$(2)$$ và $$(3)$$ ta được

$$3(x^4 + y^4 + x^2 + y^2 + 2) \ge (x^2 - x + 1)^2 + (y^2 - y + 1)^2.$$

Suy ra

$$3(x^4 + y^4 + x^2 + y^2 + 2) \ge 2(x^2 - x + 1)(y^2 - y + 1).$$

Đẳng thức xảy ra khi $$x = y = -1$$.

Vậy phương trình có nghiệm nguyên $$(x; y)$$ là $$(-1; -1)$$.

## 4. Phương pháp chặn nhờ sắp thứ tự các biến

*Với bài toán mà vai trò của các biến $$x, y, z$$ là bình đẳng ta có thể giả sử $$x \le y \le z$$ để có thể chặn được giá trị của biến.*

**Bài toán 6.** Tìm nghiệm nguyên dương của phương trình $$5(x + y + z) = 4xyz - 24$$.

**Lời giải.** Ta đưa phương trình về dạng

$$\frac{1}{xy} + \frac{1}{yz} + \frac{1}{zx} + \frac{24}{5xyz} = \frac{4}{5}.$$

Không mất tổng quát giả sử $$1 \le z \le y \le x$$.

Ta có $$xyz \ge z \cdot z \cdot z = z^3 \ge z^2$$ và $$xy \ge z \cdot z = z^2$$; $$yz \ge z \cdot z = z^2$$; $$zx \ge z \cdot z = z^2$$.

Do đó

$$\frac{1}{xy} + \frac{1}{yz} + \frac{1}{zx} + \frac{24}{5xyz} = \frac{4}{5} \le \frac{3}{z^2} + \frac{24}{5z^2} = \frac{39}{5z^2}.$$

Suy ra $$z^2 \le \dfrac{39}{4}$$, từ đó $$z \in \{1; 2; 3\}$$.

- Với $$z = 1$$ thay vào phương trình ta được

$$5(x + y) + 5 = 4xy - 24 \Rightarrow (4x - 5)(4y - 5) = 141 = 47 \cdot 3 = 141 \cdot 1. \quad (1)$$

Vì $$x \ge y \ge 1$$ nên $$4x - 5 \ge 4y - 5 \ge -1$$.

Do đó từ $$(1)$$ suy ra

$$\begin{cases} 4x - 5 = 47 \\ 4y - 5 = 3 \end{cases} \quad \text{hoặc} \quad \begin{cases} 4x - 5 = 141 \\ 4y - 5 = 1. \end{cases}$$

Giải ra ta được

$$\begin{cases} x = 13 \\ y = 2. \end{cases}$$

- Với $$z = 2$$ thay vào phương trình ta được

$$(8x - 5)(8y - 5) = 297. \quad (2)$$

Phương trình $$(2)$$ có nghiệm là $$(x; y) = (4; 2)$$.

- Với $$z = 3$$ giải tương tự ta được phương trình vô nghiệm.

Vậy phương trình có nghiệm nguyên dương $$(x; y; z)$$ là $$(13; 2; 1)$$; $$(13; 1; 2)$$; $$(1; 2; 13)$$; $$(1; 13; 2)$$; $$(2; 1; 13)$$; $$(2; 13; 1)$$; $$(4; 2; 2)$$; $$(2; 4; 2)$$; $$(2; 2; 4)$$.

## 5. Phương pháp chặn sử dụng tính chất của số chính phương

- Nếu các số nguyên $$a, m$$ thỏa mãn $$m^2 < a^2 < (m + 2)^2$$ thì $$a^2 = (m + 1)^2$$.
- Không tồn tại các số nguyên $$a, m$$ thỏa mãn $$m^2 < a < (m + 1)^2$$.

**Bài toán 7.** Giải phương trình nghiệm nguyên $$9x^2 + 3y^2 + 6xy - 6x + 2y - 35 = 0$$.

**Lời giải.** Biến đổi phương trình về dạng

$$9x^2 + 6x(y - 1) + (y - 1)^2 + 2y^2 + 4y - 36 = 0 \Leftrightarrow (3x + y - 1)^2 = 38 - 2(y + 1)^2.$$

Vì $$(3x + y - 1)^2 \ge 0 \Rightarrow (y + 1)^2 \le 19$$ nên

$$(y + 1)^2 \in \{0; 1; 4; 9; 16\}.$$

Suy ra $$38 - 2(y + 1)^2 \in \{38; 36; 30; 20; 6\}$$.

Do đó $$38 - 2(y + 1)^2 = 36 \Leftrightarrow (y + 1)^2 = 1$$.

Suy ra $$y = 0$$; $$y = -2$$.

- Với $$y = -2$$ thì $$(3x - 3)^2 = 36 \Leftrightarrow (x - 1)^2 = 4$$. Suy ra $$x = 3$$; $$x = -1$$.
- Với $$y = 0$$ thì $$(3x - 1)^2 = 36$$. Suy ra $$x = \dfrac{7}{3}$$; $$x = \dfrac{-5}{3}$$ (loại).

Vậy phương trình có nghiệm nguyên $$(x; y)$$ là $$(3; -2)$$; $$(-1; -2)$$.

**Bài toán 8.** Tìm các số nguyên dương $$n$$ thỏa mãn $$A = n^4 + n^3 + 1$$ là số chính phương.

**Lời giải.**

- Nếu $$n = 1$$ thì $$A = 3$$ (không là số chính phương).
- Nếu $$n = 2$$ thì $$A = 25 = 5^2$$ là số chính phương.
- Nếu $$n > 2$$ ta có

$$\begin{aligned}
4A &= 4n^4 + 4n^3 + 4 = (2n^2 + n)^2 + 4 - n^2 < (2n^2 + n)^2. \\
4A &= 4n^4 + 4n^3 + 4 > 4n^4 + n^2 + 4 + 4n^3 - 8n^2 - 4n = (2n^2 + n - 2)^2.
\end{aligned}$$

(Vì $$4 - n^2 < 0$$ và $$n^2 - 8n^2 - 4n < 0$$).

Do đó $$(2n^2 + n - 2)^2 < 4A < (2n^2 + n)^2$$.

Vì $$A$$ là số chính phương nên $$4A$$ cũng là số chính phương.

Suy ra

$$4A = (2n^2 + n - 1)^2 \Leftrightarrow 4n^4 + 4n^3 + 4 = (2n^2 + n - 1)^2 \Leftrightarrow 3n^2 + 2n + 3 = 0 \quad (\text{vô nghiệm}).$$

Vậy $$n = 2$$.

## 6. Phương pháp biến đổi để chặn được một ẩn

**Bài toán 9.** Giải phương trình nghiệm nguyên $$3(x^2 + xy + y^2) = x + 8y$$.

**Lời giải.** Biến đổi phương trình về dạng

$$\begin{aligned}
3x^2 + (3y - 1)x + 3y^2 - 8y &= 0 \\
\Leftrightarrow x^2 + \frac{3y - 1}{3}x + \frac{3y^2 - 8y}{3} &= 0 \\
\Leftrightarrow x^2 + 2x\frac{3y - 1}{6} + \left(\frac{3y - 1}{6}\right)^2 + \frac{3y^2 - 8y}{3} - \left(\frac{3y - 1}{6}\right)^2 &= 0 \\
\Leftrightarrow \left(x + \frac{3y - 1}{6}\right)^2 + \frac{27y^2 - 90y - 1}{36} &= 0.
\end{aligned}$$

Suy ra

$$27y^2 - 90y - 1 \le 0 \Leftrightarrow \left(y - \frac{5}{3}\right)^2 \le \frac{76}{27} \Leftrightarrow y \in \{0; 1; 2\}.$$

Từ đó phương trình có nghiệm nguyên $$(x; y)$$ là $$(0; 0)$$; $$(1; 1)$$.

## Bài tập tự luyện

**Bài 1.** Tìm các số nguyên dương $$x, y, z$$ thỏa mãn $$x^3 + y^2 + z^3 = 32$$.

**Bài 2.** Tìm số nguyên $$x$$ thỏa mãn $$5^x + 12^x = 13^x$$.

**Bài 3.** Tìm nghiệm tự nhiên của phương trình $$x^5 + y^5 = (x + y)^3$$.

**Bài 4.** Giải phương trình nghiệm nguyên dương $$\dfrac{xy}{z} + \dfrac{yz}{x} + \dfrac{zx}{y} = 3$$.

**Bài 5.** Tìm nghiệm nguyên của phương trình $$x^4 - y^4 = 3y^2 + 1$$.

**Bài 6.** Tìm nghiệm nguyên dương của phương trình $$3x^2 + 2y^2 + z^2 + 4xy + 2xz + 2yz - 26 = 0$$.
