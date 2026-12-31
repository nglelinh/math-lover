---
layout: ttt_article
title: "Tổng các chữ số của một số tự nhiên"
slug: "tong-cac-chu-so-cua-mot-so-tu-nhien"
section: "Dành cho học sinh lớp 6 & 7"
author: "Thái Nhật Phượng"
issue: 163
month: 10
year: 2016
magazine_pages: "2-3"
lang: vi
permalink: /ttt/163/tong-cac-chu-so-cua-mot-so-tu-nhien/
---

*Thái Nhật Phượng (GV. THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)*

Ta kí hiệu $$S(n)$$ là tổng các chữ số của số tự nhiên $$n$$ khác $$0$$.

## I. Tính chất

Với $$n \ne 0$$ thì $$S(n)$$ có một số tính chất sau đây:

1. $$S(n) = S(10^k \cdot n)$$ ($$k \in \mathbb{N}^*$$).
2. $$n \equiv S(n) \pmod{3}$$ hay $$n - S(n) \vdots 3$$; $$n \equiv S(n) \pmod{9}$$ hay $$n - S(n) \vdots 9$$.
3. Nếu $$S(m) = S(n)$$ thì $$m \equiv n \pmod{9}$$ hay $$m - n \vdots 9$$.
4. $$0 < S(n) \le n$$.
5. $$n$$ có $$k$$ chữ số thì $$10^{k-1} \le n < 10^k$$ và $$S(n) \le 9k$$.
6. Nếu $$n \le \overline{aa_1a_2\dots a_k}$$ thì $$S(n) \le (a - 1) + 9k$$ khi $$\overline{aa_1a_2\dots a_k}$$ có ít nhất một chữ số khác $$9$$ và $$S(n) \le a + 9k$$ khi $$\overline{aa_1a_2\dots a_k} = \overline{99\dots 9}$$.

## II. Bài tập áp dụng

**Bài 1.** Viết các số tự nhiên liên tiếp từ $$1$$ đến $$100$$ liền nhau ta được số $$A = 12345\dots 99100$$. Nếu đặt dấu "+" vào giữa hai chữ số nào đó của $$A$$ thì được tổng của hai số $$B$$ và $$C$$. Hỏi $$B + C$$ có chia hết cho $$2015$$ không?

**Lời giải.** Ta có:

$$S(\overline{12\dots 9}) = 45, \qquad S(\overline{1011\dots 19}) = 10 \cdot 1 + 45,$$

$$S(\overline{2021\dots 29}) = 10 \cdot 2 + 45, \dots, S(\overline{9091\dots 99}) = 10 \cdot 9 + 45, \qquad S(100) = 1.$$

Do đó:

$$S(A) \equiv S(B + C) \equiv 45 \cdot 10 + (1 + 2 + \dots + 9) \cdot 10 + 1 = 901 \equiv 2 \pmod{9} \Rightarrow B + C \text{ không chia hết cho } 3.$$

Vậy $$B + C$$ không chia hết cho $$2015$$.

**Bài 2.** Hai số khác nhau đều có $$100$$ chữ số, trong đó có $$40$$ chữ số $$1$$, $$30$$ chữ số $$2$$, $$20$$ chữ số $$3$$, $$10$$ chữ số $$4$$. Hỏi số này có thể chia hết cho số kia không?

**Lời giải.** Gọi hai số đó là $$m$$ và $$n$$ ($$m > n$$). Ta có:

$$S(m) = S(n) = 40 \cdot 1 + 30 \cdot 2 + 20 \cdot 3 + 10 \cdot 4 = 200 \equiv 2 \pmod{9}. \qquad (1)$$

$$\Rightarrow m$$ và $$n$$ chia cho $$9$$ đều dư $$2$$ nên $$n = 9a + 2$$ ($$a \in \mathbb{N}$$).

Giả sử $$m \vdots n \Rightarrow m = kn$$ ($$k$$ nguyên và $$1 < k \le 4$$) $$\Rightarrow m = 9ka + 2k$$.

Với $$1 < k \le 4$$ thì $$2k$$ bằng $$4, 6$$ hoặc $$8 \Rightarrow m$$ chia cho $$9$$ dư $$4, 6$$, hoặc $$8$$ (mâu thuẫn với $$(1)$$).

Do vậy $$m$$ không chia hết cho $$n$$ nên không thể có số này chia hết cho số kia.

**Bài 3.** Xét số tự nhiên $$x$$, đổi chỗ tùy ý các chữ số của $$x$$ ta được số $$y$$. Giả sử $$\lvert x - y \rvert = \overline{22\dots 2}$$ ($$n$$ chữ số $$2$$, $$n \in \mathbb{N}^*$$). Tìm giá trị nhỏ nhất của $$n$$ và chỉ ra một cặp số tự nhiên $$x, y$$ để nhận giá trị đó.

**Lời giải.** Vì $$S(x) = S(y)$$ nên:

$$\lvert x - y \rvert \vdots 9 \Rightarrow \overline{22\dots 2} \vdots 9 \Rightarrow 2n \vdots 9 \Rightarrow n \vdots 9.$$

Vậy giá trị nhỏ nhất của $$n$$ là $$9$$. Một cặp số tự nhiên $$(x; y)$$ là $$(9012345678; 8790123456)$$.

**Bài 4.** Tìm số chính phương $$n$$ có $$4$$ chữ số, biết $$n \vdots 7$$ và $$S(n) = S(5n)$$.

**Lời giải.** Ta có $$n - S(n) \vdots 9$$ và $$5n - S(5n) \vdots 9$$, suy ra $$5n - n - S(5n) + S(n) \vdots 9 \Rightarrow 4n \vdots 9$$ (vì $$S(n) = S(5n)$$).

Nên $$n \vdots 9$$ mà $$n \vdots 7 \Rightarrow n \vdots 63 \Rightarrow n = 63k = m^2 \Rightarrow 3^2(7k) = m^2 \Rightarrow k = 7h^2$$, từ đó $$n = 441h^2$$.

Mà $$1000 \le n < 10000$$ nên $$1000 \le 441h^2 < 10000 \Rightarrow h \in \{2; 3; 4\} \Rightarrow n \in \{1764; 3969; 7056\}$$. Thử lại đúng.

**Bài 5.** Cho số nguyên tố $$p > 3$$. Biết rằng có số tự nhiên $$n$$ sao cho $$p^n$$ có đúng $$20$$ chữ số. Chứng minh rằng trong $$20$$ chữ số này có ít nhất $$3$$ chữ số giống nhau.

**Lời giải.** Giả sử trong $$20$$ chữ số của $$p^n$$ không có $$3$$ chữ số nào giống nhau, suy ra mỗi một chữ số $$0, 1, 2, 3, \dots, 9$$ đều xuất hiện đúng $$2$$ lần. Do đó $$S(p^n) = 2(0 + 1 + 2 + \dots + 9) = 90 \vdots 3 \Rightarrow p^n \vdots 3$$ (vô lí). Vậy ta có điều phải chứng minh.

**Bài 6.** Có hay không một số chính phương $$n$$ mà $$S(n) = 2004$$.

**Lời giải.** Giả sử tồn tại số chính phương $$n$$ mà $$S(n) = 2004 \Rightarrow S(n)$$ không chia hết cho $$9$$ và $$S(n)$$ chia hết cho $$3$$ nên $$n \vdots 3$$. Vì $$n$$ là số chính phương nên $$n \vdots 9 \Rightarrow S(n) \vdots 9$$ (mâu thuẫn). Vậy không tồn tại số chính phương $$n$$ thỏa mãn đề bài.

**Bài 7.** Chứng minh rằng $$A = \overline{\underbrace{5555\dots 55}_{n\text{ chữ số } 5}27} + 4n \vdots 9$$.

**Lời giải.** Ta có:

$$A = 5(\overline{\underbrace{1111\dots 1100}_{n\text{ chữ số } 1}} - n) + 9(n + 3).$$

Vì $$S(\overline{1\dots 100}) = n$$ nên $$\overline{1\dots 100} - n \vdots 9$$, mà $$9(n + 3) \vdots 9$$. Do đó $$A \vdots 9$$.

**Bài 8.** Cho $$A = \overline{9\dots 9}$$ ($$n$$ chữ số $$9$$). Hãy so sánh $$S(A)$$ và $$S(A^2)$$.

**Lời giải.** Ta có $$A + 1 = 10^n$$.

$$A^2 = (A - 1)(A + 1) + 1 = (\overline{9\dots 9} - 1)(\overline{9\dots 9} + 1) + 1 = \overline{9\dots 980\dots 01}$$

($$n - 1$$ chữ số $$9$$ và $$n - 1$$ chữ số $$0$$).

Vậy $$S(A^2) = 9n = S(A)$$.

**Bài 9.** Tìm $$n \in \mathbb{N}$$ biết:

a) $$n + S(n) = 2000$$.

b) $$n + 2S(n) = 2000$$.

c) $$n + S(n) + S(S(n)) = 60$$.

**Lời giải.**

a) Từ đề bài ta suy ra $$n \le 1999$$ nên $$S(n) \le 1 + 9 \cdot 3 = 28$$, do đó $$n \ge 2000 - 28 = 1972$$.

Đặt $$n = \overline{19ab}$$ thì $$\overline{19ab} + 1 + 9 + a + b = 2000 \Rightarrow 11a + 2b = 90 \Rightarrow a$$ chẵn và do $$7 \le a \le 9$$ nên $$a = 8 \Rightarrow b = 1$$. Vậy $$n = 1981$$. Thử lại đúng.

b) Vì $$n - S(n) \vdots 3$$ nên $$n + 2S(n) = n - S(n) + 3S(n) \vdots 3$$. Mà $$2000$$ không chia hết cho $$3$$. Vậy không có giá trị $$n$$ nào thỏa mãn yêu cầu đề bài.

c) Từ đề bài suy ra $$n < 60 \Rightarrow S(n) \le 5 + 9 = 14$$ nên $$S(S(n)) \le 9$$.

Từ đó $$S(n) + S(S(n)) \le 23 \Rightarrow 60 \le n + 23$$. Do đó $$37 \le n < 60$$.

Vì $$n \equiv S(n) \equiv S(S(n)) \pmod{9}$$ và $$60 \equiv 6 \pmod{9}$$ nên $$3n \equiv 6 \pmod{9} \Rightarrow n \equiv 2; 5; 8 \pmod{9}$$.

Do đó $$n \in \{38; 41; 44; 47; 50; 53; 56; 59\}$$. Thử lại chỉ có $$44, 47, 50$$ thỏa mãn. Vậy $$n \in \{44; 47; 50\}$$.

**Bài 10.** Tìm $$n \in \mathbb{N}$$ biết $$S(n) = n^2 - 2016n + 9$$.

**Lời giải.** Vì $$S(n) > 0 \Rightarrow n^2 - 2016n + 9 > 0 \Rightarrow n^2 + 9 > 2016n \Rightarrow n + \frac{9}{n} > 2016 \Rightarrow n \ge 2016$$.

Vì $$S(n) \le n \Rightarrow n^2 + 9 \le 2017n \Rightarrow n + \frac{9}{n} \le 2017 \Rightarrow n < 2017$$. Do đó $$n = 2016$$. Thử lại thỏa mãn. Vậy $$n = 2016$$.

**Bài 11.** Cho $$a = (2^9)^{1945}$$. Đặt $$S(a) = b, S(b) = c$$. Tính $$S(c)$$.

**Lời giải.** Ta có $$a = (2^3)^{5835} < 10^{5835} \Rightarrow b = S(a) \le 9 \cdot 5835 = 52515 \Rightarrow c = S(b) \le 4 + 4 \cdot 9 = 40$$.

Suy ra $$S(c) \le 3 + 9 = 12$$.

Ta có $$S(c) \equiv c \equiv b \equiv (2^3)^{5835} \equiv -1 \pmod{9} \Rightarrow S(c) = 8$$.

### Bài tập tự luyện

*Các bạn hãy áp dụng các tính chất trên để giải các bài tập dưới đây nhé.*

**Bài 1.** Cho $$S(n) = S(2009n)$$. Chứng minh rằng $$n \vdots 9$$.

**Bài 2.** Chứng minh rằng $$S(999n) = 27$$ với $$n = 1, 2, 3, \dots, 999$$.

**Bài 3.** Chứng minh rằng nếu $$n \vdots 999$$ thì $$S(n) \ge 18$$.

**Bài 4.** Tìm $$n \in \mathbb{N}$$ biết $$S(n) = n^2 - 1988n + 26$$.

**Bài 5.** Tìm $$n \in \mathbb{N}$$ biết $$n + S(n) + S(S(n)) = 90$$.

**Bài 6.** Cho $$a = 4444^{4444}$$. Đặt $$S(a) = b, S(b) = c$$. Tính $$S(c)$$.

**Bài 7.** Chứng minh rằng $$S(n^2)$$ có dạng $$9k$$ hoặc $$9k + 1$$, hoặc $$9k + 4$$ hoặc $$9k + 7$$ ($$k \in \mathbb{N}$$).

**Bài 8.** Cho số tự nhiên $$a$$ sao cho nếu đổi chỗ các chữ số của $$a$$ thì được số $$b$$ gấp $$3$$ lần số $$a$$. Chứng minh rằng $$b \vdots 27$$.

**Bài 9.** Chứng minh rằng trong $$1900$$ số tự nhiên liên tiếp có một số có tổng các chữ số chia hết cho $$27$$.

**Bài 10.** Từ các chữ số $$1, 2, 3, 4, 5, 6, 7$$ lập tất cả các số tự nhiên có $$7$$ chữ số, trong đó mỗi chữ số đều có mặt một lần ở mỗi số. Hỏi có tồn tại hai số mà số này chia hết cho số kia không?
