---
layout: ttt_article
title: "Kết quả Giải toán qua thư (TTT2 số 139)"
slug: "05c-ket-qua-giai-toan-qua-thu"
section: "Giải toán qua thư"
author: "Phùng Kim Dung, Hồ Quang Vinh, Nguyễn Anh Dũng, Cao Văn Dũng, Trịnh Hoài Dương, Nguyễn Minh Hà"
issue: 141
month: 11
year: 2014
magazine_pages: "12–14"
lang: vi
permalink: /ttt/141/05c-ket-qua-giai-toan-qua-thu/
---

## Bài 1(139) — Phùng Kim Dung

**Đề bài.** Cho $$x$$ và $$y$$ là các số nguyên dương thỏa mãn $$\dfrac{x+2y}{x+y} = \dfrac{2016}{2015}$$. Tìm giá trị nhỏ nhất của $$x$$.

**Lời giải.**

$$\frac{x+y+y}{x+y} = \frac{2015+1}{2015} \implies 1 + \frac{y}{x+y} = 1 + \frac{1}{2015} \implies \frac{x}{y} = 2014 \implies x = 2014y.$$

Vì $$y \in \mathbb{N}^*$$ nên $$y \ge 1 \implies x \ge 2014$$. Vậy $$x_{\min} = 2014$$ khi $$y = 1$$.

---

## Bài 2(139) — Hồ Quang Vinh

**Đề bài.** So sánh biểu thức $$P$$ với $$\dfrac{1}{2}$$, biết:

$$P = \frac{3}{1!+2!+3!} + \frac{4}{2!+3!+4!} + \dots + \frac{2014}{2012!+2013!+2014!}.$$

**Lời giải.** Với mọi số tự nhiên $$n > 0$$:

$$\frac{n+2}{n! + (n+1)! + (n+2)!} = \frac{n+2}{n!(1 + n + 1 + (n+1)(n+2))} = \frac{n+2}{n!(n+2)^2} = \frac{1}{n!(n+2)} = \frac{1}{(n+1)!} - \frac{1}{(n+2)!}.$$

Cộng vế theo vế với $$n = 1, 2, \dots, 2012$$:

$$P = \left(\frac{1}{2!} - \frac{1}{3!}\right) + \dots + \left(\frac{1}{2013!} - \frac{1}{2014!}\right) = \frac{1}{2!} - \frac{1}{2014!} < \frac{1}{2}.$$

---

## Bài 3(139) — Nguyễn Anh Dũng

**Đề bài.** Giải phương trình $$13\sqrt{x-x^2} + 9\sqrt{x+x^2} = 16$$.

**Lời giải.** Điều kiện $$0 \le x \le 1$$. Áp dụng bất đẳng thức AM–GM:

$$\sqrt{x-x^2} = \frac{1}{2}\sqrt{x \cdot (4-4x)} \le \frac{4-3x}{4}, \qquad \sqrt{x+x^2} = \frac{1}{6}\sqrt{9x \cdot (4+4x)} \le \frac{4+13x}{12}.$$

Suy ra $$13\sqrt{x-x^2} + 9\sqrt{x+x^2} \le \dfrac{13(4-3x)}{4} + \dfrac{3(4+13x)}{4} = 16$$. Dấu bằng xảy ra khi $$x = \dfrac{4}{5}$$ (thỏa mãn).

---

## Bài 4(139) — Cao Văn Dũng

**Đề bài.** Tìm $$x$$ để biểu thức $$A = x^2 + \sqrt{x^4 + \dfrac{1}{x^2}}$$ đạt giá trị nhỏ nhất.

**Lời giải.** Điều kiện $$x \neq 0$$.

$$A = x^2 + \sqrt{(x^2-2)^2 + \left(2x - \frac{1}{x}\right)^2} \ge x^2 + |x^2-2| \ge x^2 + 2 - x^2 = 2.$$

Dấu bằng xảy ra khi $$2x = \dfrac{1}{x}$$ và $$x^2 - 2 \le 0 \iff x = \pm \dfrac{\sqrt{2}}{2}$$.

---

## Bài 5(139) — Trịnh Hoài Dương

**Đề bài.** Cho $$n$$ là số tự nhiên, $$0! = 1$$, $$n! = n \cdot (n-1)!$$ (với $$n > 0$$).
1) Tính $$5!$$ theo định nghĩa trên;
2) Viết $$2014!$$ thành một tích các số tự nhiên từ định nghĩa trên.

**Lời giải.**
1) $$5! = 5 \cdot 4 \cdot 3 \cdot 2 \cdot 1 = 120$$.
2) $$2014! = 2014 \cdot 2013 \cdot \ldots \cdot 3 \cdot 2 \cdot 1$$.

---

## Bài 6(139) — Nguyễn Minh Hà

**Đề bài.** Cho tam giác $$ABC$$ có tỉ số giữa hai cạnh chung đỉnh $$A$$ là $$3 : 2$$. Vẽ trung tuyến $$AM$$ và phân giác $$AK$$. Tính tỉ số diện tích $$\dfrac{S(AKM)}{S(AKB)}$$.

**Lời giải.** Có hai trường hợp:

- **Trường hợp 1:** $$\dfrac{AB}{AC} = \dfrac{3}{2}$$. Khi đó $$KM = \dfrac{KB - KC}{2}$$ và $$\dfrac{KC}{KB} = \dfrac{AC}{AB} = \dfrac{2}{3}$$.

![Bài 6(139) Trường hợp 1](/public/ttt/141/figures/gtqt-139-bai6-th1.svg)

$$\frac{S(AKM)}{S(AKB)} = \frac{KM}{KB} = \frac{1}{2}\left(1 - \frac{KC}{KB}\right) = \frac{1}{2}\left(1 - \frac{2}{3}\right) = \frac{1}{6}.$$

- **Trường hợp 2:** $$\dfrac{AC}{AB} = \dfrac{3}{2}$$. Khi đó $$KM = \dfrac{KC - KB}{2}$$ và $$\dfrac{KC}{KB} = \dfrac{AC}{AB} = \dfrac{3}{2}$$.

![Bài 6(139) Trường hợp 2](/public/ttt/141/figures/gtqt-139-bai6-th2.svg)

$$\frac{S(AKM)}{S(AKB)} = \frac{KM}{KB} = \frac{1}{2}\left(\frac{KC}{KB} - 1\right) = \frac{1}{2}\left(\frac{3}{2} - 1\right) = \frac{1}{4}.$$
