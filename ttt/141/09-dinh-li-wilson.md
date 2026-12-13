---
layout: ttt_article
title: "Định lí Wilson"
slug: "09-dinh-li-wilson"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Kiều Đình Minh (GV. THPT chuyên Hùng Vương, Phú Thọ)"
issue: 141
month: 11
year: 2014
magazine_pages: "22–23"
lang: vi
permalink: /ttt/141/09-dinh-li-wilson/
---

**Kí hiệu.** Với $$n \in \mathbb{N}$$, $$n!$$ là tích các số tự nhiên từ $$1$$ đến $$n$$ (quy ước $$0! = 1$$). Với $$a, b, m \in \mathbb{Z},\; m \neq 0$$, kí hiệu $$a \equiv b \pmod m$$ nghĩa là $$(a - b) \mathrel{\vdots} m$$.

**Định lí Wilson.** Nếu $$p$$ là số nguyên tố thì:

$$(p-1)! \equiv -1 \pmod p. \qquad (1)$$

**Chứng minh.** Kiểm tra trực tiếp đúng với $$p = 2$$ và $$p = 3$$. Xét $$p > 3$$: với mỗi $$j \in \{1, 2, \dots, p-1\}$$, tồn tại duy nhất $$k \in \{1, 2, \dots, p-1\}$$ sao cho $$kj \equiv 1 \pmod p$$. Trong đó chỉ có $$j = 1$$ và $$j = p-1$$ thỏa mãn $$j^2 \equiv 1 \pmod p$$. Tập $$\{2, 3, \dots, p-2\}$$ chia thành $$\dfrac{p-3}{2}$$ cặp $$(k, j)$$ có tích đồng dư $$1 \pmod p$$. Suy ra $$(p-2)! \equiv 1 \pmod p$$, nên $$(p-1)! \equiv -1 \pmod p$$.

**Nhận xét (đảo của định lí Wilson).** Nếu $$(p-1)! \equiv -1 \pmod p$$ thì $$p$$ là số nguyên tố.

## Các thí dụ minh họa

- **Thí dụ 1.** Nếu $$p$$ là số nguyên tố lẻ thì $$(p-1)! \equiv p - 1 \pmod{p(p-1)}$$.
  - *Lời giải:* $$(p-2)! \equiv 1 \pmod p \implies [(p-2)! - 1](p-1) \mathrel{\vdots} p(p-1) \implies (p-1)! \equiv p - 1 \pmod{p(p-1)}$$.
- **Thí dụ 2.** Nếu $$p > 3$$ là số nguyên tố thì $$6(p-4)! \equiv 1 \pmod p$$.
  - *Lời giải:* $$6(p-4)! \equiv (-1)(-2)(-3)(p-4)! \equiv -(p-1)(p-2)(p-3)(p-4)! \equiv -(p-1)! \equiv 1 \pmod p$$.
- **Thí dụ 3.** Cho $$a, n \in \mathbb{N}^*,\; n \ge 2$$ và $$(a, n) = 1$$. Chứng minh $$a^{n-1} + (n-1)! \equiv 0 \pmod n$$ khi và chỉ khi $$n$$ là số nguyên tố.
  - *Lời giải:* Nếu $$n$$ nguyên tố thì theo Fermat nhỏ $$a^{n-1} \equiv 1 \pmod n$$ và theo Wilson $$(n-1)! \equiv -1 \pmod n$$. Ngược lại, nếu $$n = xy$$ hợp số ($$1 < x < n$$) thì $$(n-1)! \mathrel{\vdots} x$$, suy ra $$a^{n-1} \mathrel{\vdots} x$$, mâu thuẫn $$(a, n) = 1$$.
- **Thí dụ 4.** Chứng minh $$61! \equiv 63! \equiv -1 \pmod{71}$$.
  - *Lời giải:* Với $$p$$ nguyên tố, $$k < p$$, ta có $$(-1)^k k! (p-k-1)! \equiv -1 \pmod p$$. Áp dụng với $$p = 71$$ và $$k = 7, k = 9$$ ta được $$61! \equiv 63! \equiv -1 \pmod{71}$$.
- **Thí dụ 5.** Nếu $$p$$ là số nguyên tố lẻ và $$n \in \mathbb{N}^*,\; n < p$$, thì $$(n-1)!(p-n)! \equiv (-1)^n \pmod p$$.
- **Thí dụ 6.** Cho $$p$$ là số nguyên tố lẻ. Chứng minh:
  - a) $$1^2 \cdot 3^2 \cdots (p-2)^2 \equiv (-1)^{\frac{p+1}{2}} \pmod p$$;
  - b) $$2^2 \cdot 4^2 \cdots (p-1)^2 \equiv (-1)^{\frac{p+1}{2}} \pmod p$$.
- **Thí dụ 7.** Tìm tất cả các số nguyên tố $$p$$ sao cho nếu $$a, b \in \mathbb{N}^*$$ và $$a^2 + b^2 \mathrel{\vdots} p$$ thì $$a \mathrel{\vdots} p$$ và $$b \mathrel{\vdots} p$$.
  - *Lời giải:* Xét $$p = 2$$: loại (chọn $$a, b$$ lẻ). Với $$p = 4k+1$$: $$((2k)!)^2 + 1^2 \mathrel{\vdots} p$$ (loại). Với $$p = 4k+3$$: dùng định lí Fermat nhỏ chứng minh phản chứng suy ra thỏa mãn. Vậy **$$p = 4k + 3$$** là các số cần tìm.

## Bài tập tự luyện

1. Chứng minh nếu $$p = 4k+1$$ là số nguyên tố thì tồn tại số tự nhiên $$a < p$$ sao cho $$a^2 + 1 \mathrel{\vdots} p$$.
2. Cho $$p = 4q+1$$, $$q \in \mathbb{N}^*$$ là số nguyên tố lẻ. Chứng minh $$(q!)^2 + (-1)^q \mathrel{\vdots} p$$.
3. Tìm $$n \in \mathbb{N}^*$$ để với mọi $$a, b$$ phân biệt thuộc $$\{1!, 2!, \dots, (n-1)!\}$$ thì $$(a - b)$$ không chia hết cho $$n$$.
