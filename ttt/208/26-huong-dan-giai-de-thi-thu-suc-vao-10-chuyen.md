---
layout: ttt_article
title: "Hướng dẫn giải đề thi Thử sức trước kì thi vào 10 THPT chuyên"
issue: "208"
section: "Thử sức trước kì thi vào 10 THPT chuyên"
author: "Ban Biên tập"
pages: "26-27"
order: 260
---

*(Năm học 2020 - 2021 — Môn thi: Toán — Đề đăng trên TTT2 số 207)*

## Bài 1

1) Đặt $$a = 2020$$. Ta có:

$$
A = \sqrt{a^2 + a^2(a + 1)^2 + (a + 1)^2} = \sqrt{a^2(a + 1)^2 + 2a(a + 1) + 1} = \sqrt{(a^2 + a + 1)^2} = a^2 + a + 1 = 2020^2 + 2021.
$$

Vậy $$A$$ là số tự nhiên.

2) Giả sử $$n + 26$$ và $$n - 11$$ đều là lập phương của một số nguyên dương. Khi đó

$$
\begin{cases} n + 26 = k^3 \\ n - 11 = q^3 \end{cases} \quad (0 \neq q < k;\ k, q \in \mathbb{N}).
$$

Suy ra $$k^3 - q^3 = 37 \Leftrightarrow (k - q)(k^2 + kq + q^2) = 37$$.

Vì $$k > q$$ nên $$k^2 + kq + q^2 > k - q > 0$$. Từ đó suy ra

$$
\begin{cases} k - q = 1 \\ k^2 + kq + q^2 = 37 \end{cases} \Leftrightarrow \begin{cases} k = 4 \\ q = 3. \end{cases}
$$

Vậy $$n = q^3 + 11 = 38$$.

## Bài 2

1) ĐKXĐ: $$x \neq \pm 1$$. Đặt $$a = \frac{x - 2}{x + 1}$$, $$b = \frac{x + 2}{x - 1}$$. Phương trình đã cho trở thành

$$
10a^2 + b^2 - 11ab = 0 \Leftrightarrow (a - b)(10a - b) = 0 \Leftrightarrow a = b \text{ hoặc } b = 10a.
$$

- Với $$a = b$$ ta có $$\frac{x - 2}{x + 1} = \frac{x + 2}{x - 1}$$ nên suy ra $$x = 0$$ (thỏa mãn ĐK).
- Với $$b = 10a$$ ta có $$\frac{x + 2}{x - 1} = 10 \cdot \left(\frac{x - 2}{x + 1}\right) \Rightarrow 3x^2 - 11x + 6 = 0 \Leftrightarrow x = 3;\ x = \frac{2}{3}$$ (thỏa mãn ĐK).

Vậy phương trình đã cho có tập nghiệm là $$S = \left\{3;\ \frac{2}{3};\ 0\right\}$$.

2) Hệ đã cho tương đương với

$$
\begin{cases} y^2 = \frac{2x}{x^2 + 1} \\ y^3 = -2(x - 1)^2 - 1. \end{cases}
$$

Ta có $$y^2 = \frac{2x}{1 + x^2} \le 1 \Rightarrow -1 \le y \le 1$$. (1)

Mặt khác $$y^3 = -2(x - 1)^2 - 1 \le -1 \Rightarrow y \le -1$$. (2)

Từ (1) và (2) suy ra $$y = -1;\ x = 1$$. Vậy hệ đã cho có nghiệm $$(x, y) = (1; -1)$$.

## Bài 3

1) Đặt $$f(x) = ax^3 + bx^2 + cx + d$$ với $$a$$ nguyên dương. Ta có

$$
f(5) - f(3) = (5^3 - 3^3)a + (5^2 - 3^2)b + (5 - 3)c = 98a + 16b + 2c = 2020 \Rightarrow 16b + 2c = 2020 - 98a.
$$

Do đó

$$
f(7) - f(1) = (7^3 - 1^3)a + (7^2 - 1^2)b + (7 - 1)c = 342a + 48b + 6c = 342a + 3(16b + 2c) = 342a + 3(2020 - 98a) = 48a + 6060 \mathrel{\vdots} 3.
$$

Vì $$a$$ nguyên dương nên $$48a + 6060 > 1$$. Vậy $$f(7) - f(1)$$ là hợp số.

2) Nếu $$x = y$$ thì $$x^2 + 3y = y^2 + 3x = x^2 + 3x$$. Đặt $$x^2 + 3x = a^2$$ ($$x, a \in \mathbb{N}^*$$). Ta có

$$
4x^2 + 12x - 4a^2 = 0 \Leftrightarrow (2x + 3)^2 - (2a)^2 = 9 \Leftrightarrow (2x + 3 - 2a)(2x + 3 + 2a) = 9.
$$

Vì $$x, a \in \mathbb{N}^*$$ nên $$2x + 3 - 2a < 2x + 3 + 2a$$. Suy ra

$$
\begin{cases} 2x + 3 - 2a = 1 \\ 2x + 3 + 2a = 9 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ a = 2. \end{cases}
$$

Từ đó ta có $$x = y = 1$$ (thỏa mãn).

Nếu $$x \neq y$$, không mất tính tổng quát giả sử $$x < y$$. Khi đó $$y^2 < y^2 + 3x < y^2 + 3y < (y + 2)^2$$. Do $$x, y$$ nguyên dương nên

$$
y^2 + 3x = (y + 1)^2 \Leftrightarrow y^2 + 3x = y^2 + 2y + 1 \Leftrightarrow y = \frac{3x - 1}{2}.
$$

Ta có $$x^2 + 3y = \frac{2x^2 + 9x - 3}{2}$$. Đặt $$\frac{2x^2 + 9x - 3}{2} = b^2$$ ($$x, b \in \mathbb{N}^*$$)

$$
\Leftrightarrow 2x^2 + 9x - 3 = 2b^2 \Leftrightarrow 16x^2 + 72x - 24 - 16b^2 = 0
$$

$$
\Leftrightarrow (4x + 9)^2 - (4b)^2 = 105 \Leftrightarrow (4x + 9 - 4b)(4x + 9 + 4b) = 105 = 1 \cdot 105 = 3 \cdot 35 = 5 \cdot 21 = 7 \cdot 35.
$$

Vì $$x, b \in \mathbb{N}^*$$ nên $$4x + 9 - 4b < 4x + 9 + 4b$$. Ta có các trường hợp sau:

- TH1: $$\begin{cases} 4x + 9 - 4b = 1 \\ 4x + 9 + 4b = 105 \end{cases} \Leftrightarrow \begin{cases} x = 11 \\ b = 13 \end{cases} \Leftrightarrow \begin{cases} x = 11 \\ y = 16 \end{cases}$$ (thỏa mãn).
- TH2: $$\begin{cases} 4x + 9 - 4b = 3 \\ 4x + 9 + 4b = 35 \end{cases} \Leftrightarrow x = \frac{5}{2}$$ (loại).
- TH3: $$\begin{cases} 4x + 9 - 4b = 5 \\ 4x + 9 + 4b = 21 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ b = 2 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 1 \end{cases}$$ (loại).
- TH4: $$\begin{cases} 4x + 9 - 4b = 7 \\ 4x + 9 + 4b = 15 \end{cases} \Leftrightarrow x = \frac{1}{2}$$ (loại).

Vậy các số nguyên dương $$(x, y)$$ thỏa mãn là $$(1; 1);\ (11; 16);\ (16; 11)$$.

## Bài 4

<figure class="ttt-figure">
  <img src="/public/ttt/208/figures/huong-dan-giai-de-thi-thu-suc-vao-10-chuyen-fig1.svg" alt="Hình vẽ Bài 4 đề thi Thử sức trước kì thi vào 10 THPT chuyên" />
  <figcaption>Hình vẽ Bài 4: Hai đường tròn \((O_1)\), \((O_2)\) cắt nhau tại \(A, B\) và tiếp tuyến chung ngoài \(CD\).</figcaption>
</figure>

1) Vì $$MN \parallel CD$$ nên $$\widehat{EDC} = \widehat{ENA}$$. Mặt khác $$\widehat{CDA} = \widehat{DNA}$$ (cùng chắn cung $$AD$$) $$\Rightarrow \widehat{EDC} = \widehat{CDA}$$ hay $$DC$$ là phân giác của góc $$ADE$$.

Tương tự $$CD$$ cũng là phân giác của góc $$ACE$$. Từ đó $$\triangle ACD = \triangle ECD$$ (g.c.g). Suy ra $$DA = DE,\ CA = CE$$ nên $$CD$$ là trung trực của $$AE$$ hay $$AE \perp CD$$.

2) Vì $$CD$$ là trung trực $$AE$$ và $$CD \parallel MN$$ nên $$CD$$ là đường trung bình tam giác $$MNE$$, suy ra $$MN = 2CD$$.

Lại có $$CD \parallel PQ \Rightarrow \frac{BC}{BP} = \frac{BD}{BQ} = \frac{CD}{PQ}$$.

Suy ra $$\frac{BC}{BP} + \frac{BD}{BQ} = \frac{2CD}{PQ} = \frac{MN}{PQ}$$.

3) Gọi $$I$$ là giao điểm của $$AB$$ và $$CD$$. Vì $$IC, ID$$ là tiếp tuyến của $$(O_1)$$ và $$(O_2)$$ nên ta có $$IC^2 = IB \cdot IA = ID^2$$ hay $$IC = ID$$.

Do $$CD \parallel PQ$$, theo định lí Thales ta có

$$
\frac{ID}{AQ} = \frac{IB}{AB} = \frac{IC}{AP} \Rightarrow AQ = AP. \quad (1)
$$

Lại có $$CD \parallel PQ$$ và $$AE \perp CD$$ nên $$AE \perp PQ$$. (2)

Từ (1) và (2) suy ra $$EA$$ vừa là trung tuyến vừa là đường cao của tam giác $$PEQ$$ do đó tam giác $$PEQ$$ cân tại $$E$$.

## Bài 5

Với $$x, y$$ là các số thực dương, dễ chứng minh được $$\frac{1}{x + y} \le \frac{1}{4}\left(\frac{1}{x} + \frac{1}{y}\right)$$. Đẳng thức xảy ra khi $$x = y$$.

Áp dụng bất đẳng thức trên ta có

$$
\frac{a}{b + c + 2a} = \frac{a}{(a + b) + (a + c)} \le \frac{1}{4}\left(\frac{a}{a + b} + \frac{a}{a + c}\right).
$$

Áp dụng bất đẳng thức AM-GM ta có

$$
\sqrt{\frac{a}{b + c + 2a} \cdot \frac{1}{4}} \le \frac{1}{2}\left(\frac{a}{b + c + 2a} + \frac{1}{4}\right) \Rightarrow \sqrt{\frac{a}{b + c + 2a}} \le \frac{a}{b + c + 2a} + \frac{1}{4} \le \frac{1}{4}\left(\frac{a}{a + b} + \frac{a}{a + c} + 1\right).
$$

Tương tự cho $$b, c$$. Cộng vế với vế ta được

$$
M \le \frac{1}{4}\left(\frac{a}{a + b} + \frac{a}{a + c} + \frac{b}{a + b} + \frac{b}{b + c} + \frac{c}{a + c} + \frac{c}{b + c} + 3\right) = \frac{3}{2}.
$$

Đẳng thức xảy ra khi $$a = b = c$$.

Vậy $$M_{\max} = \frac{3}{2}$$ khi $$a = b = c$$.
