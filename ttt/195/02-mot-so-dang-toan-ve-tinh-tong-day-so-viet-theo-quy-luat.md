---
layout: ttt_article
title: "Một số dạng toán về tính tổng dãy số viết theo quy luật"
slug: "02-mot-so-dang-toan-ve-tinh-tong-day-so-viet-theo-quy-luat"
issue: "195"
month: 5
year: 2019
order: 20
pages: "2–3"
magazine_pages: "2–3"
section: "Giải toán thế nào?"
author: "Hà Văn Nhân (GV. THCS Hoằng Xuân, Hoằng Hóa, Thanh Hóa)"
lang: vi
permalink: /ttt/195/02-mot-so-dang-toan-ve-tinh-tong-day-so-viet-theo-quy-luat/
---

*Bài viết này giới thiệu một số dạng toán tính tổng các số hạng của dãy số viết theo quy luật. Qua bài viết này các bạn học sinh sẽ dễ dàng giải các dạng toán tương tự.*

## Dạng 1. Tính tổng các số hạng của dãy số cách đều

**Bài toán 1.** Tính tổng $$A = 1 + 2 + 3 + \dots + 99$$.

*Lời giải.* Ngoài cách nhóm các số hạng của tổng để được các nhóm hai số có tổng bằng nhau, ta có thể giải bài toán trên bằng cách nhân cả hai vế với $$2$$ sau đó nhóm các cặp số hạng có tổng bằng nhau.

Ta có

$$\begin{aligned}
2A &= 2(1 + 2 + 3 + \dots + 99) \\
&= (1 + 99) + (2 + 98) + (3 + 97) + \dots + (50 + 50) \\
&= 100 + 100 + 100 + \dots + 100 \quad (\text{có } 99 \text{ số hạng } 100) \\
&= 100 \cdot 99.
\end{aligned}$$

Do đó $$A = 100 \cdot 99 : 2 = 4950$$.

**Nhận xét.** *Với số tự nhiên $$n$$ lớn hơn $$1$$ thì*

$$1 + 2 + 3 + \dots + n = \frac{n(n + 1)}{2}.$$

**Bài toán 2.** Tính tổng $$B = 1 + 3 + 5 + \dots + 99$$.

*Lời giải.* Số số hạng của $$B$$ là $$(99 - 1) : 2 + 1 = 50$$ (số hạng).

Ta có

$$\begin{aligned}
2B &= 2(1 + 3 + 5 + \dots + 99) \\
&= (1 + 99) + (2 + 98) + (3 + 97) + \dots + (49 + 51) \\
&= 100 + 100 + 100 + \dots + 100 \\
&= 50 \cdot 100 = 5000.
\end{aligned}$$

Suy ra $$B = 5000 : 2 = 2500$$.

## Dạng 2. Tính tổng các số hạng của dãy số viết theo quy luật mà mỗi số hạng là tích của các số tự nhiên liên tiếp

**Bài toán 3.** Tính tổng $$C = 1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + 98 \cdot 99$$.

*Phân tích.* Ta thấy mỗi số hạng của tổng là tích của hai số tự nhiên liên tiếp, để tính tổng trên ta nhân cả hai vế với $$2 + 1 = 3$$, sau đó viết $$3 = 4 - 1 = 5 - 2 = 6 - 3 = \dots$$ để xuất hiện các số hạng đối nhau.

*Lời giải.* Ta có

$$\begin{aligned}
3C &= 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 3 + 3 \cdot 4 \cdot 3 + \dots + 98 \cdot 99 \cdot 3 \\
&= 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot (4 - 1) + 3 \cdot 4 \cdot (5 - 2) + \dots + 98 \cdot 99 \cdot (100 - 97) \\
&= 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 4 - 1 \cdot 2 \cdot 3 + 3 \cdot 4 \cdot 5 - 2 \cdot 3 \cdot 4 + \dots + 98 \cdot 99 \cdot 100 - 97 \cdot 98 \cdot 99 \\
&= 98 \cdot 99 \cdot 100.
\end{aligned}$$

Suy ra $$C = 98 \cdot 99 \cdot 100 : 3 = 98 \cdot 33 \cdot 100 = 323400$$.

**Nhận xét.** *Với số tự nhiên $$n > 1$$ thì ta có*

$$1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + n(n + 1) = \frac{n(n + 1)(n + 2)}{3}.$$

**Bài toán 4.** Tính tổng $$D = 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 4 + 3 \cdot 4 \cdot 5 + \dots + 98 \cdot 99 \cdot 100$$.

*Phân tích.* Ta thấy mỗi số hạng của tổng là tích của ba số tự nhiên liên tiếp, để tính tổng trên ta nhân cả hai vế với $$3 + 1 = 4$$, sau đó viết $$4 = 5 - 1 = 6 - 2 = 7 - 3 = \dots$$ để xuất hiện các số hạng đối nhau.

*Lời giải.* Ta có

$$\begin{aligned}
4D &= 1 \cdot 2 \cdot 3 \cdot 4 + 2 \cdot 3 \cdot 4 \cdot 4 + 3 \cdot 4 \cdot 5 \cdot 4 + \dots + 98 \cdot 99 \cdot 100 \cdot 4 \\
&= 1 \cdot 2 \cdot 3 \cdot 4 + 2 \cdot 3 \cdot 4 \cdot (5 - 1) + 3 \cdot 4 \cdot 5 \cdot (6 - 2) + \dots + 98 \cdot 99 \cdot 100 \cdot (101 - 97) \\
&= 1 \cdot 2 \cdot 3 \cdot 4 + 2 \cdot 3 \cdot 4 \cdot 5 - 1 \cdot 2 \cdot 3 \cdot 4 + 3 \cdot 4 \cdot 5 \cdot 6 - 2 \cdot 3 \cdot 4 \cdot 5 + \dots + 98 \cdot 99 \cdot 100 \cdot 101 - 97 \cdot 98 \cdot 99 \cdot 100 \\
&= 98 \cdot 99 \cdot 100 \cdot 101.
\end{aligned}$$

Suy ra $$D = 98 \cdot 99 \cdot 100 \cdot 101 : 4 = 98 \cdot 99 \cdot 25 \cdot 101 = 24497550$$.

**Nhận xét.** *Phương pháp còn có thể áp dụng tính tổng các bình phương của các số tự nhiên liên tiếp.*

**Bài toán 5.** Tính tổng $$E = 1^2 + 2^2 + 3^2 + \dots + 99^2$$.

*Hướng dẫn.* Ta có

$$\begin{aligned}
E &= 1 \cdot (2 - 1) + 2 \cdot (3 - 1) + 3 \cdot (4 - 1) + \dots + 99 \cdot (100 - 1) \\
&= 1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + 99 \cdot 100 - (1 + 2 + 3 + \dots + 99).
\end{aligned}$$

Từ đó áp dụng các bài toán trên để tính giá trị của $$E$$.

## Dạng 3. Tính tổng các số hạng của dãy phân số đặc biệt

Ở dạng toán này ta thường tách các phân số thành hiệu các phân số khác để làm xuất hiện các số hạng đối nhau.

**Bài toán 6.** Tính tổng

$$F = \frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \frac{1}{3 \cdot 4} + \dots + \frac{1}{50 \cdot 51}.$$

*Lời giải.* Ta có

$$F = 1 - \frac{1}{2} + \frac{1}{2} - \frac{1}{3} + \dots + \frac{1}{50} - \frac{1}{51} = 1 - \frac{1}{51} = \frac{50}{51}.$$

**Nhận xét.** *Với các số tự nhiên $$n, k$$ khác $$0$$ thì*

$$\frac{1}{n(n + 1)} = \frac{1}{n} - \frac{1}{n + 1}; \qquad \frac{k}{n(n + k)} = \frac{1}{n} - \frac{1}{n + k}.$$

*Từ đó ta có bài toán sau:*

**Bài toán 7.** Tính tổng

$$G = \frac{12}{2 \cdot 9} + \frac{12}{9 \cdot 16} + \frac{12}{16 \cdot 23} + \dots + \frac{12}{65 \cdot 72}.$$

*Lời giải.* Ta có

$$\begin{aligned}
G &= \frac{12}{7}\left(\frac{7}{2 \cdot 9} + \frac{7}{9 \cdot 16} + \frac{7}{16 \cdot 23} + \dots + \frac{7}{65 \cdot 72}\right) \\
&= \frac{12}{7}\left(\frac{1}{2} - \frac{1}{9} + \frac{1}{9} - \frac{1}{16} + \dots + \frac{1}{65} - \frac{1}{72}\right) \\
&= \frac{12}{7}\left(\frac{1}{2} - \frac{1}{72}\right) = \frac{12}{7} \cdot \frac{35}{72} = \frac{5}{6}.
\end{aligned}$$

**Bài toán 8.** Tính tổng

$$H = \frac{1}{1 \cdot 2 \cdot 3} + \frac{1}{2 \cdot 3 \cdot 4} + \frac{1}{3 \cdot 4 \cdot 5} + \dots + \frac{1}{50 \cdot 51 \cdot 52}.$$

*Phân tích.* Với số tự nhiên $$n$$ khác $$0$$ ta có

$$\frac{2}{n(n + 1)(n + 2)} = \frac{1}{n(n + 1)} - \frac{1}{(n + 1)(n + 2)}. \quad (*)$$

*Lời giải.* Áp dụng đẳng thức $$(*)$$ ta có

$$\begin{aligned}
2H &= \frac{2}{1 \cdot 2 \cdot 3} + \frac{2}{2 \cdot 3 \cdot 4} + \frac{2}{3 \cdot 4 \cdot 5} + \dots + \frac{2}{50 \cdot 51 \cdot 52} \\
&= \frac{1}{1 \cdot 2} - \frac{1}{2 \cdot 3} + \frac{1}{2 \cdot 3} - \frac{1}{3 \cdot 4} + \dots + \frac{1}{50 \cdot 51} - \frac{1}{51 \cdot 52} \\
&= \frac{1}{1 \cdot 2} - \frac{1}{51 \cdot 52} = \frac{1325}{2652}.
\end{aligned}$$

Suy ra $$H = \frac{1325}{2652} : 2 = \frac{1325}{2652} \cdot \frac{1}{2} = \frac{1325}{5304}$$.

**Bài toán 9.** Tính tổng

$$M = \frac{17}{1 \cdot 3 \cdot 5} + \frac{17}{3 \cdot 5 \cdot 7} + \frac{17}{5 \cdot 7 \cdot 9} + \dots + \frac{17}{49 \cdot 51 \cdot 53}.$$

*Phân tích.* Với số tự nhiên $$n$$ khác $$0$$ ta có

$$\frac{4}{n(n + 2)(n + 4)} = \frac{1}{n(n + 2)} - \frac{1}{(n + 2)(n + 4)}. \quad (**)$$

*Lời giải.* Áp dụng đẳng thức $$(**)$$ ta có

$$\begin{aligned}
M &= \frac{17}{4} \cdot \left(\frac{4}{1 \cdot 3 \cdot 5} + \frac{4}{3 \cdot 5 \cdot 7} + \frac{4}{5 \cdot 7 \cdot 9} + \dots + \frac{4}{49 \cdot 51 \cdot 53}\right) \\
&= \frac{17}{4} \cdot \left(\frac{1}{1 \cdot 3} - \frac{1}{3 \cdot 5} + \frac{1}{3 \cdot 5} - \frac{1}{5 \cdot 7} + \dots + \frac{1}{49 \cdot 51} - \frac{1}{51 \cdot 53}\right) \\
&= \frac{17}{4} \cdot \left(\frac{1}{1 \cdot 3} - \frac{1}{51 \cdot 53}\right) = \frac{17}{4} \cdot \frac{900}{2703} = \frac{75}{53}.
\end{aligned}$$

## Bài tập tự luyện

**Bài 1.** Tính tổng

a) $$A = 1 + 4 + 7 + \dots + 1000$$.

b) $$B = 1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + 50 \cdot 51$$.

c) $$C = 1 \cdot 2 \cdot 3 \cdot 4 + 2 \cdot 3 \cdot 4 \cdot 5 + 3 \cdot 4 \cdot 5 \cdot 6 + \dots + 50 \cdot 51 \cdot 52 \cdot 53$$.

d) $$D = 1 \cdot 4 + 2 \cdot 5 + 3 \cdot 6 + \dots + 50 \cdot 53$$.

**Bài 2.** Tính tổng

a) $$A = \frac{1}{2 \cdot 3} + \frac{1}{3 \cdot 4} + \frac{1}{4 \cdot 5} + \dots + \frac{1}{70 \cdot 71}$$;

b) $$B = \frac{7}{2 \cdot 4} + \frac{7}{4 \cdot 6} + \frac{7}{6 \cdot 8} + \dots + \frac{7}{2016 \cdot 2018}$$;

c) $$C = \frac{1}{2 \cdot 3 \cdot 4} + \frac{1}{3 \cdot 4 \cdot 5} + \frac{1}{4 \cdot 5 \cdot 6} + \dots + \frac{1}{30 \cdot 31 \cdot 32}$$;

d) $$D = \frac{1}{2 \cdot 4 \cdot 6} + \frac{1}{4 \cdot 6 \cdot 8} + \frac{1}{6 \cdot 8 \cdot 10} + \dots + \frac{1}{30 \cdot 32 \cdot 34}$$.
