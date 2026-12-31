---
layout: ttt_article
title: "Sử dụng kiến thức về đồng dư để chứng minh chia hết"
issue: "188-189"
order: 50
pages: "5–6"
section: "Giải toán thế nào?"
author: "Trương Quang An (GV. THCS Nghĩa Thắng, Tư Nghĩa, Quảng Ngãi)"
---

*Trong các bài toán chứng minh chia hết, nếu biết sử dụng một cách khéo léo các kiến thức về đồng dư thì chúng ta sẽ dễ dàng tìm được lời giải các bài toán đó.*

*Một số kiến thức về đồng dư:*

- **Định nghĩa.** Cho $$a, b \in \mathbb{Z}$$, $$m \in \mathbb{N}^*$$, $$a$$ được gọi là đồng dư với $$b$$ theo modunlo $$m$$ nếu $$a$$ và $$b$$ có cùng số dư khi chia cho $$m$$. Kí hiệu là $$a \equiv b \pmod{m}$$.
- **Tính chất.** Cho $$a, b, c, d, e \in \mathbb{Z}$$, $$m, n \in \mathbb{N}^*$$ và $$a \equiv b \pmod{m}$$, $$c \equiv d \pmod{m}$$ thì:
  - $$a + c \equiv b + d \pmod{m}$$.
  - $$a - c \equiv b - d \pmod{m}$$.
  - $$a + e \equiv b + e \pmod{m}$$.
  - $$ac \equiv bd \pmod{m}$$.
  - $$ae \equiv be \pmod{m}$$.
  - $$a^n \equiv b^n \pmod{m}$$.
  - $$an \equiv bn \pmod{mn}$$.
  - $$\dfrac{a}{e} \equiv \dfrac{b}{e} \pmod{m}$$ với $$e \in \text{ƯC}(a, b)$$ và $$(e, m) = 1$$.
- **Định lí Fermat nhỏ.** Cho $$a$$ là số nguyên và $$p$$ là số nguyên tố thì $$a^p \equiv a \pmod{p}$$.
- **Đặc biệt.** Cho $$a$$ là số nguyên và $$p$$ là số nguyên tố và $$(a, p) = 1$$ thì $$a^{p-1} \equiv 1 \pmod{p}$$.

*Sau đây là một số bài tập minh họa:*

**Bài toán 1.** Chứng minh rằng $$2^{2002} - 4$$ chia hết cho $$31$$.

**Lời giải.** Ta có $$2^5 \equiv 1 \pmod{31}$$

$$\Rightarrow (2^5)^{400} \equiv 1^{400} \pmod{31}$$

$$\Rightarrow (2^5)^{400} \cdot 2^2 \equiv 1 \cdot 2^2 \pmod{31}$$

$$\Rightarrow 2^{2002} \equiv 4 \pmod{31}.$$

Suy ra $$2^{2002} - 4$$ chia hết cho $$31$$.

**Bài toán 2.** Chứng minh rằng $$2222^{5555} + 5555^{2222}$$ chia hết cho $$7$$.

**Lời giải.** Ta có $$2222 \equiv 3 \pmod{7}$$

$$\Rightarrow 2222^5 \equiv 3^5 \equiv 5 \pmod{7}$$

$$\Rightarrow 2222^{5555} \equiv 5^{1111} \pmod{7}. \quad (1)$$

Ta lại có $$5555 \equiv 4 \pmod{7}$$

$$\Rightarrow 5555^2 \equiv 4^2 \equiv 2 \pmod{7}$$

$$\Rightarrow 5555^{2222} \equiv 2^{1111} \pmod{7}. \quad (2)$$

Từ (1) và (2) suy ra $$2222^{5555} + 5555^{2222} \equiv 5^{1111} + 2^{1111} \pmod{7}$$. (3)

Mặt khác $$5 \equiv -2 \pmod{7}$$.

Suy ra $$5^{1111} \equiv (-2)^{1111} = -2^{1111} \pmod{7}$$.

Do đó $$5^{1111} + 2^{1111} \equiv 0 \pmod{7}$$. (4)

Từ (3) và (4) suy ra $$2222^{5555} + 5555^{2222}$$ chia hết cho $$7$$.

**Bài toán 3.** Chứng minh rằng $$2014^{200} - 256$$ chia hết cho $$2016$$.

**Lời giải.** Ta có $$2014^3 \equiv 2008 \pmod{2016}$$, $$2014^2 \equiv 4 \pmod{2016}$$.

$$\Rightarrow 2014^5 \equiv 2014^3 \cdot 2014^2 \equiv 2008 \cdot 4 \equiv 1984 \pmod{2016}$$

$$\Rightarrow 2014^{10} = (2014^5)^2 \equiv 1984^2 \equiv 1024 \pmod{2016}$$

$$\Rightarrow 2014^{30} \equiv 1024^3 \equiv 64 \pmod{2016}$$

$$\Rightarrow 2014^{90} \equiv 64^3 \equiv 64 \pmod{2016}.$$

Do đó

$$2014^{100} \equiv 1024 \cdot 64 \equiv 1024 \pmod{2016}$$

$$\Rightarrow 2014^{200} \equiv 1024^2 \equiv 256 \pmod{2016}.$$

Vậy $$2014^{200} - 256 \mathrel{\vdots} 2016$$.

**Bài toán 4.** Chứng minh rằng $$1234^{30} - 1388$$ chia hết cho $$2014$$.

**Lời giải.** Ta có $$1234^3 \equiv 778 \pmod{2014}$$

$$\Rightarrow 1234^9 \equiv 778^3 \equiv 1500 \pmod{2014}$$

$$\Rightarrow 1234^{27} \equiv 1500^3 \equiv 1234 \pmod{2014}$$

$$\Rightarrow 1234^3 \cdot 1234^{27} \equiv 778 \cdot 1234 \pmod{2014}$$

$$\Rightarrow 1234^{30} \equiv 1234 \cdot 778 \equiv 1388 \pmod{2014}.$$

Vậy $$1234^{30} - 1388 \mathrel{\vdots} 2014$$.

**Bài toán 5.** Chứng minh rằng

$$A = 10^{10} + 10^{10^2} + 10^{10^3} + 10^{10^4} + \dots + 10^{10^{10}} - 5$$

chia hết cho $$7$$.

**Lời giải.** Vì $$7$$ là số nguyên tố và $$(10, 7) = 1$$ nên theo định lí Fermat nhỏ ta có

$$10^6 \equiv 1 \pmod{7} \Rightarrow 10^{6k} \equiv 1^k \equiv 1 \pmod{7}.$$

Với mọi số tự nhiên $$n$$ khác $$0$$ thì $$10^n + 2 = 1\underbrace{00\dots 0}_{n-1}2$$ chia hết cho $$2$$ và $$3$$ nên $$10^n + 2 \mathrel{\vdots} 6$$.

Do đó $$10^n \equiv 4 \pmod{6}$$.

Đặt $$10^n = 6k + 4$$, $$k \in \mathbb{N}$$.

Khi đó ta có

$$10^{10^n} = 10^{6k+4} = 10^{6k} \cdot 10^4 \equiv 1 \cdot 10^4 \pmod{7} \equiv 10^4 \pmod{7}.$$

Suy ra $$10^{10} \equiv 10^4 \pmod{7}$$; $$10^{10^2} \equiv 10^4 \pmod{7}$$; $$10^{10^3} \equiv 10^4 \pmod{7}$$; $$\dots$$; $$10^{10^{10}} \equiv 10^4 \pmod{7}$$.

Suy ra $$A \equiv 10 \cdot 10^4 - 5 \equiv 0 \pmod{7}$$.

Vậy $$A \mathrel{\vdots} 7$$.

**Bài toán 6.** Chứng minh rằng số $$B = 4^{2n+1} + 3^{n+2}$$ chia hết cho $$13$$ với mọi số tự nhiên $$n$$.

**Lời giải.** Ta có $$4^2 \equiv 3 \pmod{13}$$

$$\Rightarrow (4^2)^n \equiv 3^n \pmod{13}$$

$$\Rightarrow 4 \cdot (4^2)^n \equiv 4 \cdot 3^n \pmod{13}$$

$$\Rightarrow 4^{2n+1} \equiv 4 \cdot 3^n \pmod{13}. \quad (1)$$

$$3^2 \equiv -4 \pmod{13}$$

$$\Rightarrow 3^2 \cdot 3^n \equiv -4 \cdot 3^n \pmod{13}$$

$$\Rightarrow 3^{n+2} \equiv -4 \cdot 3^n \pmod{13}. \quad (2)$$

Từ (1) và (2) suy ra

$$4^{2n+1} + 3^{n+2} \equiv 4 \cdot 3^n - 4 \cdot 3^n = 0 \pmod{13}.$$

Vậy $$B = 4^{2n+1} + 3^{n+2}$$ chia hết cho $$13$$ với mọi số tự nhiên $$n$$.

**Bài toán 7.** Chứng minh rằng số $$A = 7 \cdot 5^{2n} + 12 \cdot 6^n$$ chia hết cho $$19$$ với mọi số tự nhiên $$n$$.

**Lời giải.** Ta có $$A = 7 \cdot 25^n + 12 \cdot 6^n$$.

Ta lại có $$25 \equiv 6 \pmod{19} \Rightarrow 25^n \equiv 6^n \pmod{19}$$

$$\Rightarrow 7 \cdot 25^n \equiv 7 \cdot 6^n \pmod{19}$$

$$\Rightarrow 7 \cdot 25^n + 12 \cdot 6^n \equiv 7 \cdot 6^n + 12 \cdot 6^n \pmod{19}$$

$$\Rightarrow 7 \cdot 25^n + 12 \cdot 6^n \equiv 19 \cdot 6^n \equiv 0 \pmod{19}.$$

Vậy $$A = 7 \cdot 5^{2n} + 12 \cdot 6^n$$ chia hết cho $$19$$ với mọi số tự nhiên $$n$$.

**Bài toán 8.** Chứng minh rằng $$A = 1^{1331} + 2^{1331} + 3^{1331} + \dots + 1331^{1331}$$ chia hết cho $$11$$.

**Lời giải.** Vì $$11$$ là số nguyên tố nên theo định lí Fermat nhỏ ta có $$a^{11} \equiv a \pmod{11}$$, với mọi số nguyên $$a$$.

Suy ra

$$a^{121} = (a^{11})^{11} \equiv a^{11} \equiv a \pmod{11}.$$

Do đó

$$a^{1331} = (a^{121})^{11} \equiv a^{11} \pmod{11} \equiv a \pmod{11}.$$

Áp dụng kết quả trên ta được:

$$1^{1331} + 2^{1331} + \dots + 1331^{1331} \equiv 1 + 2 + \dots + 1331 = 886446 \equiv 0 \pmod{11}.$$

Vậy $$A \mathrel{\vdots} 11$$.

*Các bài toán chứng minh chia hết cũng có thể phát biểu dưới dạng những bài toán tìm số dư trong phép chia. Các bạn hãy vận dụng các kiến thức về đồng dư để tìm số dư khi chia các lũy thừa cho một số trong các bài toán sau:*

**Bài 1.** Tìm số dư của phép chia $$12^{25} + 21^{52}$$ cho $$2014$$.

**Bài 2.** Tìm số dư của phép chia $$2013^{2013} + 2014^{2014}$$ cho $$2023$$.

**Bài 3.** Tìm số dư của phép chia $$2014^{2014} - 2013^{2013}$$ cho $$2023$$.

**Bài 4.** Tìm số dư của phép chia $$15^{20} \cdot 23^{18}$$ cho $$2011$$.

**Bài 5.** Tìm số dư của phép chia $$2013^{2013} \cdot 2014^{2014}$$ cho $$2023$$.
