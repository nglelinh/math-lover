---
layout: ttt_article
title: "Số chính phương"
slug: so-chinh-phuong
section: "Học ra sao? Giải toán thế nào?"
author: "Mai Văn Năm (GV. THCS Khánh Hồng, Yên Khánh, Ninh Bình)"
issue: "179"
month: 1
year: 2018
order: 40
pages: "4-5"
magazine_pages: "4-5"
lang: vi
permalink: /ttt/179/so-chinh-phuong/
---

## 1. Định nghĩa và một số tính chất của số chính phương

- Số chính phương là số viết được dưới dạng bình phương của một số tự nhiên.
- Số chính phương chỉ có thể có chữ số tận cùng là $$0; \; 1; \; 4; \; 5; \; 6; \; 9$$.
- Số chính phương không thể có chữ số tận cùng là $$2; \; 3; \; 7; \; 8$$.
- Tích của hai hay nhiều số chính phương cũng là số chính phương.
- Số chính phương chia cho $$3$$ chỉ có số dư là $$0$$ hoặc $$1$$.
- Số chính phương chia cho $$4$$ chỉ có số dư là $$0$$ hoặc $$1$$.
- Số chính phương lẻ chia cho $$8$$ thì có số dư $$1$$.
- Số chính phương chia cho $$5$$ chỉ có thể dư $$0; \; 1$$ hoặc $$4$$.
- Số chính phương chia hết cho số nguyên tố $$p$$ thì chia hết cho $$p^2$$.

## 2. Chứng minh tính chất của số chính phương

**Bài toán 1.** Chứng minh rằng một số chính phương chia cho $$4$$ thì có số dư là $$0$$ hoặc $$1$$.

**Lời giải.** Gọi số chính phương có dạng $$n^2$$ ($$n \in \mathbb{N}$$).

- Nếu $$n = 2m$$ ($$m \in \mathbb{N}$$) thì $$n^2 = (2m)^2 = 4m^2 \vdots 4$$.
- Nếu $$n = 2m + 1$$ ($$m \in \mathbb{N}$$) thì $$n^2 = (2m + 1)^2 = 4m^2 + 4m + 1 = 4m(m + 1) + 1$$ chia cho $$4$$ dư $$1$$.

Suy ra đpcm. Chứng minh tương tự cho các tính chất khác.

## 3. Chứng minh một số là số chính phương, không là số chính phương

**Bài toán 2.** Chứng minh rằng với mọi số nguyên dương $$n$$ thì $$P = n(n + 1)(n + 2)(n + 3) + 1$$ là số chính phương.

**Lời giải.** Ta có:

$$P = n(n + 1)(n + 2)(n + 3) + 1 = (n^2 + 3n)(n^2 + 3n + 2) + 1.$$

Đặt $$t = n^2 + 3n$$ thì ta có:

$$P = t(t + 2) + 1 = t^2 + 2t + 1 = (t + 1)^2 = (n^2 + 3n + 1)^2.$$

**Bài toán 3.** Chứng minh rằng $$m^2 + n^2$$ không là số chính phương với mọi số nguyên lẻ $$m, n$$.

**Lời giải.** Vì $$m, n$$ là các số nguyên lẻ nên $$m^2, n^2$$ là các số chính phương lẻ.

Suy ra $$m^2, n^2$$ chia cho $$4$$ đều có số dư là $$1$$.

Do đó $$m^2 + n^2$$ chia cho $$4$$ có số dư là $$2$$.

Suy ra $$m^2 + n^2$$ chia hết cho $$2$$ và không hết cho $$4$$.

Vậy $$m^2 + n^2$$ không là số chính phương.

## 4. Tìm điều kiện để một số hay một biểu thức là số chính phương

- **Chú ý:** Với $$m, A \in \mathbb{Z}$$ thì:
  - Nếu $$m^2 < A < (m + 2)^2$$ thì $$A = (m + 1)^2$$.
  - Nếu $$m^2 < A < (m + 1)^2$$ thì $$A$$ không là số chính phương.

**Bài toán 4.** Tìm các số nguyên $$n$$ để $$P = n^4 - n^2 + 2n + 2$$ là số chính phương.

**Lời giải.** Ta có:

$$P = (n^4 - 2n^2 + 1) + (n^2 + 2n + 1) = (n + 1)^2\left[(n - 1)^2 + 1\right].$$

Để $$P$$ là số chính phương thì $$(n + 1)^2 = 0$$ hoặc $$(n - 1)^2 + 1$$ là số chính phương.

- **TH1.** $$(n + 1)^2 = 0$$ thì $$n = -1$$.
- **TH2.** $$(n - 1)^2 + 1 = k^2$$ ($$k \in \mathbb{N}$$)

$$\Rightarrow (n - 1)^2 - k^2 = -1 \Rightarrow (n + k - 1)(n - k - 1) = -1.$$

- Nếu $$\begin{cases} n + k - 1 = 1 \\ n - k - 1 = -1 \end{cases} \Leftrightarrow \begin{cases} n = 1 \\ k = 1 \end{cases}$$
- Nếu $$\begin{cases} n + k - 1 = -1 \\ n - k - 1 = 1 \end{cases} \Leftrightarrow \begin{cases} n = 1 \\ k = -1 \end{cases}$$

Vậy $$n = \pm 1$$.

**Bài toán 5.** Tìm các số nguyên dương $$n$$ để $$A = n^4 + n^3 + 1$$ là số chính phương.

**Lời giải.**

- Nếu $$n = 1$$ thì $$A = 3$$ không là số chính phương.
- Nếu $$n = 2$$ thì $$A = 25 = 5^2$$ (thỏa mãn).
- Nếu $$n > 2$$ thì ta có:

$$4A = 4n^4 + 4n^3 + 4 = (2n^2 + n)^2 + 4 - n^2 < (2n^2 + n)^2.$$

$$4A = 4n^4 + 4n^3 + 4 = 4n^4 + n^2 + 1 + 4n^3 - 4n^2 - 2n + 3n^2 + 2n + 3$$

$$> 4n^4 + n^2 + 1 + 4n^3 - 4n^2 - 2n = (2n^2 + n - 1)^2.$$

Suy ra $$(2n^2 + n - 1)^2 < 4A < (2n^2 + n)^2$$.

Do đó $$4A$$ không là số chính phương, từ đó $$A$$ cũng không là số chính phương.

Vậy $$n = 2$$.

**Bài toán 6.** Tìm số nguyên dương $$n$$ nhỏ nhất sao cho $$n + 1$$; $$6n + 1$$ và $$20n + 1$$ đều là số chính phương.

**Lời giải.**

- Nếu $$n = 3k + 1$$ ($$n \in \mathbb{N}$$) thì $$n + 1 = 3k + 2$$ chia cho $$3$$ dư $$2$$ nên $$n + 1$$ không là số chính phương.
- Nếu $$n = 3k + 2$$ ($$n \in \mathbb{N}$$) thì $$20n + 1 = 60k + 41$$ chia cho $$3$$ dư $$2$$ nên $$20n + 1$$ không là số chính phương.
- Nếu $$n = 3k$$ ($$n \in \mathbb{N}$$) thì $$n \vdots 3$$.

Vì $$6n + 1$$ là số chính phương lẻ nên $$6n + 1$$ chia cho $$8$$ dư $$1$$, từ đó $$6n \vdots 8$$.

Suy ra $$3n \vdots 4$$ nên $$n \vdots 4$$, do đó $$n + 1$$ là số chính phương lẻ.

Suy ra $$n + 1$$ chia cho $$8$$ dư $$1$$, tức là $$n \vdots 8$$.

Mà $$(3, 8) = 1$$ nên $$n \vdots 24$$.

- Với $$n = 24$$ thì $$20n + 1 = 481$$ không là số chính phương.
- Với $$n = 48$$ thì $$20n + 1 = 961 = 31^2$$; $$n + 1 = 49 = 7^2$$; $$6n + 1 = 289 = 17^2$$.

Vậy $$n = 48$$ là số nguyên dương nhỏ nhất thỏa mãn đề bài.

**Bài toán 7.** Tìm số tự nhiên $$A$$ biết rằng trong ba mệnh đề sau thì có hai mệnh đề đúng và một mệnh đề sai:

a) $$A + 51$$ là số chính phương;

b) Chữ số tận cùng bên phải của $$A$$ là $$1$$;

c) $$A - 38$$ là số chính phương.

**Lời giải.** Nếu mệnh đề b đúng thì $$A + 51$$ có tận cùng là $$2$$ và $$A - 38$$ có tận cùng là $$3$$ nên cả hai số này không là số chính phương (mâu thuẫn với đề bài). Do đó mệnh đề b là sai và a và c là hai mệnh đề đúng.

Giả sử $$A + 51 = m^2$$ và $$A - 38 = n^2$$ với $$m, n \in \mathbb{N}$$.

Suy ra $$m^2 - n^2 = 89 \Leftrightarrow (m - n)(m + n) = 89$$.

Mà $$89 = 89 \cdot 1$$ và $$m + n > m - n$$ nên $$m + n = 89$$ và $$m - n = 1$$.

Do đó $$m = 45$$ và $$n = 44$$.

Vậy $$A = 1974$$.

## 5. Tìm số chính phương

**Bài toán 8.** Tìm số chính phương có bốn chữ số biết rằng khi tăng thêm vào mỗi chữ số $$1$$ đơn vị thì số mới được tạo thành cũng là số chính phương.

**Lời giải.** Gọi số chính phương có bốn chữ số cần tìm là $$\overline{abcd}$$ ($$a, b, c, d$$ là các chữ số và $$a$$ khác $$0$$).

Ta có $$961 = 31^2 < \overline{abcd} = n^2 < 10000 = 100^2$$.

Suy ra $$31 < n < 100$$.

Ta có:

$$1000a + 100b + 10c + d = n^2. \qquad (1)$$

Khi tăng mỗi chữ số lên $$1$$ đơn vị ta cũng được một số chính phương, do đó:

$$\overline{(a + 1)(b + 1)(c + 1)(d + 1)} = m^2 \quad \text{với } (m > n > 31)$$

$$\Rightarrow 1000(a + 1) + 100(b + 1) + 10(c + 1) + d + 1 = m^2. \qquad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra:

$$m^2 - n^2 = 1111 \Leftrightarrow (m + n)(m - n) = 1111.$$

Vì $$1111 = 11 \cdot 101 = 1 \cdot 1111$$ và $$n < 100$$ nên chỉ xảy ra trường hợp $$m + n = 101$$ và $$m - n = 11$$, suy ra $$m = 56$$, $$n = 45$$.

Thử lại ta có $$2025 = 45^2$$ và $$3136 = 56^2$$.

Vậy số cần tìm là $$2025$$.

**Bài toán 9.** Từ $$1$$ đến $$1000000$$ có bao nhiêu số tự nhiên $$a$$ vừa là bình phương của một số tự nhiên $$x$$ vừa là lập phương của một số tự nhiên $$y$$ (với $$x \neq y$$)?

**Lời giải.** Theo đề bài ta có $$a = x^2 = y^3$$ hay $$x^2 = y \cdot y^2$$, do đó $$y$$ là số chính phương.

Đặt $$y = z^2$$ thì $$a = z^6$$.

Vì $$1 \le a \le 1000000$$ nên $$1^6 \le z^6 \le 10^6$$.

Suy ra $$1 \le z \le 10$$.

Ta có bảng:

| $$z$$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| $$a$$ | 1 | 64 | 729 | 4096 | 15625 | 46656 | 117649 | 262144 | 531441 | 1000000 |

Vì $$x \neq y$$ nên ta có $$9$$ số thỏa mãn yêu cầu đề bài là: $$2^6 = 64$$; $$3^6 = 729$$; $$4^6 = 4096$$; $$5^6 = 15625$$; $$6^6 = 46656$$; $$7^6 = 117649$$; $$8^6 = 262144$$; $$9^6 = 531441$$; $$10^6 = 1000000$$.

### Bài tập

**Bài 1.** Chứng minh rằng tổng của $$n$$ số tự nhiên lẻ đầu tiên là một số chính phương.

**Bài 2.** Tìm số tự nhiên $$n$$ có hai chữ số sao cho $$2n + 1$$ và $$3n + 1$$ đều là số chính phương.

**Bài 3.** Tìm tất cả các số chính phương có bốn chữ số sao cho khi viết số đó theo thứ tự ngược lại ta cũng được một số chính phương.

**Bài 4.** Tìm số có hai chữ số $$\overline{ab}$$ ($$a \neq b$$) sao cho $$n = \overline{ab} - \overline{ba}$$ là một số chính phương.
