---
layout: ttt_article
title: "Một số dạng toán về phân số tối giản"
slug: "mot-so-dang-toan-ve-phan-so-toi-gian"
issue: "192-193"
order: 70
pages: "7-8"
section: "Học ra sao?"
author: "Hà Văn Nhân"
lang: vi
permalink: /ttt/192-193/mot-so-dang-toan-ve-phan-so-toi-gian/
---

*HÀ VĂN NHÂN (GV. THCS Hoằng Xuân, Hoằng Hóa, Thanh Hóa)*

*Các bài toán về phân số tối giản thường xuất hiện trong các đề thi học sinh giỏi. Bài viết này giới thiệu tới bạn đọc một số dạng toán về phân số tối giản.*

- **Định nghĩa.** Phân số tối giản là phân số có tử số và mẫu số là các số nguyên tố cùng nhau.
- Phân số $$\frac{a}{b} \ (b \ne 0)$$ là phân số tối giản nếu $$(a, b) = 1$$.

*Sau đây là các dạng bài tập thường gặp:*

## Dạng 1. Chứng minh một phân số là phân số tối giản

**Các bước chứng minh:**

- **Bước 1.** Đặt $$(a, b) = d$$.
- **Bước 2.** Tìm hai số tự nhiên $$m$$ và $$n$$ sao cho $$am \pm nb = 1$$.
- **Bước 3.** Lập luận để có $$1 \vdots d \Rightarrow d = 1$$.

**Bài toán 1.** Chứng minh các phân số sau là phân số tối giản với mọi số nguyên $$n$$ làm phân số có nghĩa.

a) $$\frac{n + 3}{n + 2} \ (n \ne -2)$$; &nbsp;&nbsp;&nbsp; b) $$\frac{3n + 1}{5n + 2}$$; &nbsp;&nbsp;&nbsp; c) $$\frac{n^3 + 2n}{n^4 + 3n^2 + 1}$$.

*Lời giải.*

a) Đặt $$d = (n + 3, n + 2)$$ với $$d \in \mathbb{N}$$.

Suy ra $$n + 3 \vdots d$$ và $$n + 2 \vdots d \Rightarrow (n + 3) - (n + 2) = 1 \vdots d \Rightarrow d = 1$$.

Vậy ước chung lớn nhất của $$n + 3$$ và $$n + 2$$ là 1, do đó $$\frac{n + 3}{n + 2}$$ là phân số tối giản với mọi số nguyên $$n$$ khác $$-2$$.

b) Đặt $$(3n + 1, 5n + 2) = d$$. Suy ra $$3n + 1 \vdots d$$, $$5n + 2 \vdots d$$.

Vì $$3n + 1 \vdots d$$ nên $$5(3n + 1) = 15n + 5 \vdots d$$. (1)

Vì $$5n + 2 \vdots d$$ nên $$3(5n + 2) = 15n + 6 \vdots d$$. (2)

Từ (1), (2) suy ra $$15n + 6 - (15n + 5) = 1 \vdots d \Rightarrow d = 1$$.

Vậy $$\frac{3n + 1}{5n + 2}$$ là phân số tối giản với mọi số nguyên $$n$$.

c) Đặt $$(n^4 + 3n^2 + 1, n^3 + 2n) = d$$.

Suy ra $$n^3 + 2n \vdots d$$, $$n^4 + 3n^2 + 1 \vdots d$$. (1)

Bài toán này phức tạp hơn các bài trên vì ta không thể triệt tiêu được $$n$$ theo phương pháp cũ. Để ý rằng bậc của mẫu số là 4 và bậc của tử số là 3 nên ta làm như sau:

$$n^3 + 2n \vdots d \Rightarrow n(n^3 + 2n) = n^4 + 2n^2 \vdots d. \quad (2)$$

Từ (1) và (2) suy ra $$n^2 + 1 \vdots d$$.

Tới đây ta vẫn chưa triệt tiêu hết được $$n$$, lúc này cần tinh ý nhận ra:

$$(n^2 + 1)^2 = n^4 + 2n^2 + 1 \Rightarrow n^4 + 2n^2 + 1 \vdots d. \quad (3)$$

Từ (2) và (3) suy ra $$1 \vdots d \Rightarrow d = 1$$.

Vậy $$\frac{n^3 + 2n}{n^4 + 3n^2 + 1}$$ là phân số tối giản với mọi số nguyên $$n$$.

**Bài toán 2.** Chứng minh các phân số sau là phân số tối giản.

a) $$\frac{65}{54}$$; &nbsp;&nbsp;&nbsp; b) $$\frac{201787}{1535}$$.

*Lời giải.*

a) Phân số có tử số và mẫu số là các số không quá lớn, ta sẽ phân tích các số này ra thừa số nguyên tố:

$$65 = 5 \cdot 13; \quad 54 = 2 \cdot 3^3.$$

Như vậy $$(65, 54) = 1$$. Do đó phân số đã cho là phân số tối giản.

b) Ta thấy tử số và mẫu số đều là các số khá lớn, nếu làm theo cách của câu a sẽ gặp khó khăn. Lúc này ta nghĩ tới thuật toán Euclid để tìm ra ước chung lớn nhất của hai số:

**Thuật toán Euclid.** Cho các số $$a; b; q; r$$ thỏa mãn $$a = b \cdot q + r \ (a; b; q; r \in \mathbb{N}, r < b)$$. Khi đó

$$(a, b) = \begin{cases} b & \text{nếu } r = 0 \\ (b, r) & \text{nếu } r \ne 0. \end{cases}$$

Từ đó ta có cách giải sau:

$$201787 = 1535 \cdot 131 + 702;$$

$$1535 = 702 \cdot 2 + 131;$$

$$702 = 131 \cdot 5 + 47;$$

$$131 = 47 \cdot 2 + 37.$$

Theo thuật toán Euclid ta có

$$(201787, 1535) = (1535, 702) = (702, 131) = (131, 47) = (47, 37) = 1.$$

Vậy phân số đã cho là phân số tối giản.

## Dạng 2. Tìm điều kiện để phân số đã cho là phân số tối giản

**Bài toán 3.** Tìm các số nguyên $$n$$ để các phân số sau là phân số tối giản.

a) $$\frac{2n + 3}{n + 7}$$; &nbsp;&nbsp;&nbsp; b) $$\frac{4n^2 + 7n + 3}{3n + 1}$$.

*Lời giải.*

a) Đặt $$d = (2n + 3, n + 7)$$

$$\Rightarrow \begin{cases} 2n + 3 \vdots d \\ n + 7 \vdots d \end{cases} \Rightarrow 2(n + 7) - (2n + 3) = 11 \vdots d \Rightarrow d = 11 \text{ hoặc } d = 1.$$

- Nếu $$d = 11 \Rightarrow n + 7 \vdots 11 \Rightarrow n = 11k - 7 \ (k \in \mathbb{Z}) \Rightarrow 2n + 3 = 22k - 11 \vdots 11$$. Suy ra $$\frac{2n + 3}{n + 7}$$ không là phân số tối giản.
- Nếu $$n \ne 11k - 7$$ thì $$n + 7 \not\vdots 11 \Rightarrow d = 1$$. Khi đó phân số đã cho tối giản.

Vậy để $$\frac{2n + 3}{n + 7}$$ là phân số tối giản thì $$n \ne 11k - 7 \ (k \in \mathbb{Z})$$.

b) Nếu $$n$$ là số lẻ thì $$4n^2 + 7n + 3$$ và $$3n + 1$$ cùng là số chẵn nên $$\frac{4n^2 + 7n + 3}{3n + 1}$$ không là phân số tối giản. Suy ra $$n$$ là số chẵn.

Đặt $$(4n^2 + 7n + 3, 3n + 1) = d$$ với $$d \in \mathbb{N}$$.

$$\Rightarrow \begin{cases} 4n^2 + 7n + 3 \vdots d \\ 3n + 1 \vdots d \end{cases} \Rightarrow \begin{cases} 12n^2 + 21n + 9 \vdots d \\ 12n^2 + 4n \vdots d \end{cases}$$

$$\Rightarrow 17n + 9 \vdots d \Rightarrow 3(17n + 9) - 17(3n + 1) = 10 \vdots d.$$

Vì $$n$$ là số chẵn nên $$3n + 1$$ là số lẻ, do đó $$d$$ chỉ nhận các giá trị $$1; 5$$.

- Nếu $$d = 5$$ thì $$3n + 1 \vdots 5 \Rightarrow 3n + 1 - 10 = 3(n - 3) \vdots 5 \Rightarrow n - 3 \vdots 5$$ (vì $$(3, 5) = 1$$) $$\Rightarrow n = 5k + 3 \ (k \in \mathbb{Z})$$. Suy ra $$4n^2 + 7n + 3 \vdots 5$$. Do đó phân số đã cho không tối giản.
- Nếu $$n \ne 5k + 3$$ thì $$3n + 1 \not\vdots 5 \Rightarrow d = 1$$, khi đó phân số đã cho tối giản.

Vậy để $$\frac{4n^2 + 7n + 3}{3n + 1}$$ là phân số tối giản thì $$n$$ là số chẵn và $$n \ne 5k + 3 \ (k \in \mathbb{Z})$$.

## Bài tập vận dụng

**Bài 1.** Chứng minh rằng các phân số sau là phân số tối giản với mọi số nguyên $$n$$.

a) $$\frac{11n + 4}{3n + 1} \ (n \in \mathbb{Z})$$; &nbsp;&nbsp;&nbsp; b) $$\frac{163737}{11015}$$; &nbsp;&nbsp;&nbsp; c) $$\frac{2n + 1}{2n(n + 1)} \ (n \in \mathbb{Z})$$.

**Bài 2.** Tìm các số nguyên $$n$$ để các phân số sau là phân số tối giản:

a) $$\frac{n + 9}{n + 6}$$; &nbsp;&nbsp;&nbsp; b) $$\frac{18n + 3}{21n + 7}$$.

**Bài 3.** Tìm phân số tối giản $$\frac{a}{b}$$ thỏa mãn điều kiện sau:

a) Cộng thêm $$a$$ với 4, cộng thêm $$b$$ với 10 ta được phân số mới bằng phân số ban đầu.

b) Cộng thêm $$a$$ và $$b$$ với một giá trị bằng $$b$$, ta được phân số mới bằng 2 lần phân số ban đầu.
