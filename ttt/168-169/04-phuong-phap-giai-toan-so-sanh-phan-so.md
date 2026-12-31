---
layout: ttt_article
title: "Phương pháp giải toán so sánh phân số"
slug: phuong-phap-giai-toan-so-sanh-phan-so
section: "Dành cho học sinh lớp 6 & 7"
author: "Nguyễn Văn Nho (GV. THPT Nguyễn Duy Trinh, Nghi Lộc, Nghệ An)"
issue: "168-169"
month: 2
year: 2017
magazine_pages: "4"
lang: vi
permalink: /ttt/168-169/phuong-phap-giai-toan-so-sanh-phan-so/
---

*Học sinh thường lúng túng khi tìm lời giải các bài toán so sánh phân số ở các lớp 6 và 7. Bài viết sau sẽ giúp các em định hướng giải dạng toán nêu trên.*

### A. Kiến thức cơ bản

Giả sử $$a, b, c, d, m$$ là các số dương. Khi đó

- $$a > b \Leftrightarrow \frac{a}{b} > 1$$. (1)
- $$\frac{a}{b} < \frac{c}{d} \Leftrightarrow ad < bc$$. (2)
- $$\frac{a}{b} < 1$$ thì $$\frac{a}{b} < \frac{a + m}{b + m}$$. (3)
- $$\frac{a}{b} > 1$$ thì $$\frac{a}{b} > \frac{a + m}{b + m}$$. (4)

### B. Các ví dụ

**Ví dụ 1.** So sánh các phân số sau

a) $$\frac{181818}{222222}$$ và $$\frac{171717}{212121}$$.

b) $$A = \frac{343434}{353535}$$ và $$B = \frac{353535}{363636}$$.

c) $$\frac{19}{18}$$ và $$\frac{2014}{2013}$$.

**Lời giải.**

a) Ta có $$\frac{171717}{212121} = \frac{17 \cdot 10101}{21 \cdot 10101} = \frac{17}{21}$$, $$\frac{181818}{222222} = \frac{18 \cdot 10101}{22 \cdot 10101} = \frac{18}{22}$$.

Mà $$\frac{18}{22} > \frac{17}{21}$$. Vậy $$\frac{181818}{222222} > \frac{171717}{212121}$$.

b) *Các bạn tự giải tương tự như trong phần a) nhé!*

c) Ta có $$\frac{19}{18} = 1 + \frac{1}{18}$$; $$\frac{2014}{2013} = 1 + \frac{1}{2013}$$.

Mà $$\frac{1}{18} > \frac{1}{2013}$$. Suy ra $$\frac{19}{18} > \frac{2014}{2013}$$.

**Ví dụ 2.** So sánh hai phân số sau

a) $$A = \frac{2^{2012} - 1}{2^{2013} - 1}$$ và $$B = \frac{2^{2013} - 1}{2^{2014} - 1}$$.

b) $$\frac{n}{n + 1}$$ và $$\frac{n + 1}{n + 3}$$ ($$n \in \mathbb{N}^*$$).

**Lời giải.**

a) Sử dụng (3) ta có

$$A = \frac{2(2^{2012} - 1)}{2(2^{2013} - 1)} = \frac{2^{2013} - 1 - 1}{2^{2014} - 1 - 1} < \frac{2^{2013} - 1}{2^{2014} - 1} = B.$$

Vậy $$A < B$$.

b) *Cách 1.* Sử dụng (2) ta có

$$\frac{n}{n + 1} - \frac{n + 1}{n + 3} = \frac{n(n + 3) - (n + 1)^2}{(n + 1)(n + 3)} = \frac{n - 1}{(n + 1)(n + 3)} \ge 0 \quad (\text{vì } n \in \mathbb{N}^*).$$

Vậy $$\frac{n}{n + 1} \ge \frac{n + 1}{n + 3}$$.

*Cách 2.* Sử dụng (2) ta có

$$\frac{n}{n + 1} \cdot \frac{n + 3}{n + 1} = \frac{n^2 + 2n + n}{n^2 + 2n + 1} \ge 1.$$

Suy ra $$\frac{n}{n + 1} \ge \frac{n + 1}{n + 3}$$.

**Ví dụ 3.** So sánh $$M$$ và $$N$$ biết rằng

$$M = \frac{2012}{2013} + \frac{2013}{2014} + \frac{2014}{2015}; \qquad N = \frac{2012 + 2013 + 2014}{2013 + 2014 + 2015}.$$

**Lời giải.** Ta có

$$\frac{2012}{2013 + 2014 + 2015} + \frac{2013}{2013 + 2014 + 2015} + \frac{2014}{2013 + 2014 + 2015} < \frac{2012}{2013} + \frac{2013}{2014} + \frac{2014}{2015}.$$

Vậy $$N < M$$.

**Ví dụ 4.** So sánh $$A$$ và $$B$$ biết $$A = 3 \cdot 5 \cdot 7 \dots 2013$$, $$B = 2 \cdot 4 \cdot 6 \dots 2014$$.

**Lời giải.** Ta có

$$\frac{A}{B} = \frac{1}{2} \cdot \frac{3}{4} \dots \frac{2013}{2014} < 1.$$

Vậy $$A < B$$.
