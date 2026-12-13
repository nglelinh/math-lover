---
layout: ttt_article
title: "Một số dạng toán về số chính phương"
slug: "02-mot-so-dang-toan-ve-so-chinh-phuong"
section: "Giải toán thế nào?"
author: "PGS. TS. Lê Quốc Hán"
issue: 191
month: 1
year: 2019
magazine_pages: "2–3"
lang: vi
permalink: /ttt/191/02-mot-so-dang-toan-ve-so-chinh-phuong/
---

*PGS. TS. Lê Quốc Hán — GV. Khoa Toán Đại học Vinh*

*Bài viết này chúng tôi xin giới thiệu với bạn đọc một số dạng toán về số chính phương.*

- **Định nghĩa.** Số chính phương là số viết được dưới dạng bình phương của một số nguyên.

Sau đây là một số dạng toán thường gặp:

## Dạng 1. Nhận dạng một số không là số chính phương dựa vào chữ số tận cùng của số đó

*Ta có tính chất: Số chính phương chỉ có thể có chữ số tận cùng là $$0; 1; 4; 5; 6$$ và $$9$$.*

**Bài toán 1.** Tổng sau đây có là số chính phương không?

$$A = 2017^2 + 2018^2 - 2019^2 + 2010^2.$$

**Lời giải.** Ta có $$2017^2, 2018^2, 2019^2, 2010^2$$ có chữ số tận cùng lần lượt là $$9; 4; 1; 0$$.

Suy ra $$A$$ có chữ số tận cùng là $$2$$.

Vậy $$A$$ không là số chính phương.

**Bài toán 2.** Tìm số tự nhiên $$n$$ sao cho $$1! + 2! + 3! + \dots + n!$$ là một số chính phương (trong đó $$k!$$ là tích của $$k$$ số tự nhiên khác $$0$$ đầu tiên).

**Lời giải.**

- Với $$n \le 3$$ thì chỉ có $$n = 3$$ thỏa mãn $$1! + 2! + 3! = 9 = 3^2$$ là số chính phương.
- Với $$n = 4$$ thì $$1! + 2! + 3! + 4! = 33$$ không là số chính phương.
- Với mọi $$n \ge 5$$ thì $$n!$$ chia hết cho $$5! = 120$$, do đó $$n!$$ luôn có chữ số tận cùng bằng $$0$$. Suy ra $$1! + 2! + 3! + \dots + n! = 33 + 5! + 6! + \dots + n!$$ có chữ số tận cùng là $$3$$ nên không là số chính phương.

Vậy $$n = 3$$.

## Dạng 2. Chứng minh một số không là số chính phương dựa vào tính chất chia hết

*Ta có tính chất: Nếu một số chính phương chia hết cho số nguyên tố $$p$$ thì nó chia hết cho $$p^2$$.*

**Bài toán 3.** Chứng minh rằng các số sau đây không là số chính phương:

a) $$2019^{2017}$$;

b) $$\underbrace{444\dots 444}_{2019\text{ c/s }4}$$.

**Lời giải.**

a) Ta có

$$2019^{2017} = (2019^{1008})^2 \cdot 2019. \quad (1)$$

Vì $$2019$$ chia hết cho $$3$$ và không chia hết cho $$9$$ nên $$2019$$ không là số chính phương. $$(2)$$

Mặt khác $$(2019^{1008})^2$$ là số chính phương. $$(3)$$

Từ $$(1), (2), (3)$$ suy ra $$2019^{2017}$$ không là số chính phương.

b) Ta có số $$\underbrace{444\dots 444}_{2019\text{ c/s }4}$$ có tổng các chữ số là $$4 \cdot 2019$$ chia hết cho $$3$$ và không chia hết cho $$9$$ nên $$\underbrace{444\dots 444}_{2019\text{ c/s }4}$$ không là số chính phương.

## Dạng 3. Chứng minh một số không là số chính phương dựa vào bất đẳng thức

*Ta có tính chất: Nếu $$m$$ là số tự nhiên thì giữa hai số $$m^2$$ và $$(m + 1)^2$$ không có số chính phương nào.*

**Bài toán 4.** Trong các số tự nhiên từ $$1000$$ đến $$1200$$ có những số nào là số chính phương?

**Lời giải.** Ta có

$$31^2 < 1000 < 32^2 < 33^2 < 34^2 < 1200 < 35^2.$$

Do đó trong các số tự nhiên từ $$1000$$ đến $$1200$$ có các số chính phương sau:

$$1024 = 32^2; \quad 1089 = 33^2; \quad 1156 = 34^2.$$

**Bài toán 5.** Cho số tự nhiên $$n$$. Chứng minh rằng $$A = n^2 + 4n + 3$$ không là số chính phương.

**Lời giải.** Ta có

$$A = n^2 + 4n + 3 > n^2 + 2n + 1 = (n + 1)^2$$

$$A = n^2 + 4n + 3 < n^2 + 4n + 4 = (n + 2)^2.$$

Suy ra $$(n + 1)^2 < A < (n + 2)^2$$.

Vậy $$A$$ không là số chính phương.

## Dạng 4. Chứng minh một số không là số chính phương bằng phương pháp phản chứng

**Bài toán 6.** Chứng minh rằng khi ta thêm các chữ số $$0$$ xen giữa hai chữ số $$6, 8$$ của số $$1681$$, thì số mới tạo thành không là số chính phương.

**Lời giải.** Giả sử sau khi viết thêm các chữ số $$0$$ vào giữa hai chữ số $$6$$ và $$8$$, số mới tạo thành là số chính phương.

Gọi số chữ số $$0$$ viết thêm là $$n$$ ($$n \in \mathbb{N}^*$$).

Đặt

$$16\underbrace{000\dots 00}_{n\text{ c/s }0}81 = k^2 \quad (k \in \mathbb{N}^*)$$

$$\Rightarrow 16 \cdot 10^{n+2} + 81 = k^2.$$

Suy ra $$k$$ là số lẻ.

Đặt $$k = 2a + 1$$ ($$a \in \mathbb{N}$$).

Ta có

$$\begin{aligned}
16 \cdot 10^{n+2} + 9^2 &= (2a + 1)^2 \\
\Rightarrow 2^4 \cdot 2^{n+2} \cdot 5^{n+2} &= (2a + 1)^2 - 9^2 \\
\Rightarrow 2^{n+6} \cdot 5^{n+2} &= (2a - 8)(2a + 10) \\
\Rightarrow 2^{n+4} \cdot 5^{n+2} &= (a - 4)(a + 5). \quad (1)
\end{aligned}$$

Vì $$(a + 5) - (a - 4) = 9$$ không chia hết cho $$5$$ và $$2$$ nên $$a + 5$$ và $$a - 4$$ không đồng thời chia hết cho $$5$$ và không cùng tính chẵn lẻ.

Từ $$(1)$$ suy ra

$$\left[\begin{array}{l} a - 4 \;\vdots\; 5 \\ a + 5 \;\vdots\; 5. \end{array}\right.$$

Vì $$2^{n+4} = 16 \cdot 2^n < 25 \cdot 5^n = 5^{n+2}$$ nên chỉ có thể xảy ra hai trường hợp sau:

- **TH1.**

$$\begin{cases} a - 4 = 1 \\ a + 5 = 2^{n+4} \cdot 5^{n+2} \end{cases} \Leftrightarrow \begin{cases} a = 5 \\ 10 = 4 \cdot 10^{n+2}. \end{cases}$$

Không tồn tại $$n$$ thỏa mãn.

- **TH2.**

$$\begin{cases} a - 4 = 2^{n+4} \\ a + 5 = 5^{n+2}. \end{cases}$$

Suy ra $$9 = 5^{n+2} - 2^{n+4} \Leftrightarrow 9 + 16 \cdot 2^n = 25 \cdot 5^n$$. $$(2)$$

Với mọi $$n \ge 1$$ thì $$9 + 16 \cdot 2^n < 25 \cdot 5^n$$ tức là phương trình $$(2)$$ vô nghiệm.

Do đó điều giả sử là sai. Suy ra điều phải chứng minh.

## Dạng 5. Chứng minh một số là số chính phương

*Để chứng minh một số là số chính phương, ta biến đổi để đưa số đó về bình phương của một số tự nhiên.*

**Bài toán 7.** Cho một dãy số có số đầu tiên là $$16$$, các số sau được tạo ra bằng cách viết thêm số $$15$$ vào chính giữa số liền trước nó: $$16, 1156, 111556, \dots$$ Chứng minh rằng mọi số của dãy đều là số chính phương.

**Lời giải.** Trong mỗi số của dãy trên, số chữ số $$5$$ luôn ít hơn số chữ số $$1$$ là một chữ số.

Đặt $$A = \underbrace{11\dots 11}_{n\text{ c/s }1}\underbrace{55\dots 55}_{n-1\text{ c/s }5}6$$ thuộc dãy số trên.

Ta sẽ chứng minh $$A$$ là số chính phương.

Thật vậy, đặt $$a = \underbrace{11\dots 11}_{n\text{ c/s }1} \Rightarrow 10^n = 9a + 1$$.

Ta có

$$\begin{aligned}
A &= \underbrace{11\dots 11}_{n\text{ c/s }1} \cdot 10^n + 5 \cdot \underbrace{11\dots 11}_{n-1\text{ c/s }1} \cdot 10 + 5 + 1 \\
&= \underbrace{11\dots 11}_{n\text{ c/s }1} \cdot 10^n + 5 \cdot \underbrace{11\dots 11}_{n\text{ c/s }1} + 1 = a(9a + 1) + 5a + 1 \\
&= (3a + 1)^2 = \left(\underbrace{33\dots 33}_{n-1\text{ c/s }3}4\right)^2.
\end{aligned}$$

Vậy $$A$$ là số chính phương.
