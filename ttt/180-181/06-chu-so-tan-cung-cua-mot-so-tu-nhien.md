---
layout: ttt_article
title: "Chữ số tận cùng của một số tự nhiên"
slug: chu-so-tan-cung-cua-mot-so-tu-nhien
issue: "180-181"
month: 2
year: 2018
section: "Dành cho học sinh lớp 6 & 7"
author: "Võ Xuân Minh"
pages: "6–7"
order: 60
lang: vi
permalink: /ttt/180-181/chu-so-tan-cung-cua-mot-so-tu-nhien/
---

**VÕ XUÂN MINH**  
*(GV. THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)*

*Có một số bài toán số học mà nhờ xét chữ số tận cùng thì lời giải ngắn gọn, thậm chí mới có thể giải được.*

*Trước hết ta nhắc lại chữ số tận cùng của một số tự nhiên $$a$$ chính là số dư khi chia $$a$$ cho $$10$$ và có thể tìm được thông qua một số dấu hiệu sau đây:*

- $$a \vdots 2 \Leftrightarrow a$$ có tận cùng là $$0; 2; 4; 6$$ hoặc $$8$$.
- $$a \vdots 5 \Leftrightarrow a$$ có tận cùng là $$0$$ hoặc $$5$$.
- $$a \vdots 10 \Leftrightarrow a$$ có tận cùng là $$0$$.
- $$a^2$$ tận cùng là $$0; 1; 4; 5; 6$$ hoặc $$9$$.
- $$a(a + 1)$$ tận cùng là $$0; 2$$ hoặc $$6$$.
- $$a$$ và $$a^5$$ có chữ số tận cùng như nhau.
- $$a^n$$ có tận cùng là $$0; 1; 5$$ hoặc $$6$$ với mỗi số tự nhiên $$n > 0 \Leftrightarrow a$$ lần lượt tận cùng là $$0; 1; 5$$ hoặc $$6$$.
- Tích $$5a$$ có tận cùng là $$0$$ nếu $$a$$ chẵn và có tận cùng là $$5$$ nếu $$a$$ lẻ.

Sau đây là một số bài toán được giải nhờ sử dụng chữ số tận cùng.

**Bài toán 1.** Tìm số $$\overline{abcd}$$ biết rằng

$$\overline{abcd} + \overline{bcd} + \overline{cd} + d = 4574.$$

**Lời giải.** Từ đề bài suy ra $$1000a + 200b + 30c + 4d = 4574$$. $$(1)$$

Suy ra $$4d$$ có tận cùng là $$4$$ nên $$d = 1$$ hoặc $$d = 6$$.

- Nếu $$d = 1$$ thì từ $$(1)$$ suy ra $$100a + 20b + 3c = 457$$. $$(2)$$

  Suy ra $$3c$$ có tận cùng là $$7$$ nên $$c = 9$$.

  Thay vào $$(2)$$ được $$10a + 2b = 43 \Rightarrow 2b$$ có tận cùng là $$3$$ (loại).

- Nếu $$d = 6$$ thì từ $$(1)$$ suy ra $$100a + 20b + 3c = 455$$. $$(3)$$

  Suy ra $$3c$$ có tận cùng là $$5$$ nên $$c = 5$$.

  Thay vào $$(3)$$ ta được $$10a + 2b = 44$$. $$(4)$$

  Suy ra $$2b$$ có tận cùng là $$4$$ nên $$b = 2$$ hoặc $$b = 7$$.

  Thay vào $$(4)$$ ta được $$a = 4$$ hoặc $$a = 3$$.

Thử lại thấy đúng.

Vậy $$\overline{abcd}$$ là $$4256$$ hoặc $$3756$$.

**Bài toán 2.** Từ tích $$1 \cdot 2 \cdot 3 \cdot 4 \cdots 2015 = 2015!$$ người ta loại đi tất cả các số chia hết cho $$5$$. Hỏi tích các số còn lại chia cho $$10$$ có số dư là bao nhiêu?

**Lời giải.** Ta thấy tích $$1 \cdot 2 \cdot 3 \cdot 4 \cdot 6 \cdot 7 \cdot 8 \cdot 9$$ có tận cùng là $$6$$.

Do đó các tích $$11 \cdot 12 \cdot 13 \cdot 14 \cdot 16 \cdot 17 \cdot 18 \cdot 19;\ \dots;\ 2001 \cdot 2002 \cdot 2003 \cdot 2004 \cdot 2006 \cdot 2007 \cdot 2008 \cdot 2009$$ đều có cùng chữ số tận cùng là $$6$$.

Có $$201$$ tích như vậy.

Từ đó suy ra tích $$1 \cdot 2 \cdot 3 \cdot 4 \cdots 2015 = 2015!$$ sau khi loại bỏ tất cả các số chia hết cho $$5$$ có chữ số tận cùng chính là chữ số tận cùng của $$A = 6^{201} \cdot (2011 \cdot 2012 \cdot 2013 \cdot 2014)$$ mà $$6^{201}$$ tận cùng là $$6$$ và $$2011 \cdot 2012 \cdot 2013 \cdot 2014$$ tận cùng là $$4$$ nên $$A$$ tận cùng là $$4$$, tức là số đó chia cho $$10$$ có số dư là $$4$$.

**Đáp số:** $$4$$.

**Bài toán 3.** Cho $$S = (1 + 2 + 3 + \dots + n) - 9$$ ($$n \in \mathbb{N}^*$$). Chứng minh rằng $$S$$ không chia hết cho $$2010$$.

**Lời giải.** Nếu $$S$$ chia hết cho $$2010$$ thì $$S$$ có tận cùng là $$0$$, suy ra $$2S + 18$$ có tận cùng là $$8$$, nhưng $$2S + 18 = 2(1 + 2 + 3 + \dots + n) = n(n + 1)$$ chỉ có thể có tận cùng là $$0, 2, 6$$. Vậy $$S$$ không chia hết cho $$2010$$.

**Bài toán 4.** Chứng minh rằng các số Fermat $$A(n) = 2^{2^n} + 1$$ ($$n \in \mathbb{N}$$) không thể là số chính phương.

**Lời giải.** Ta có $$A(2) = 17$$.

Giả sử $$A(n)$$ có tận cùng là $$7$$ với $$n \ge 2$$.

Ta có $$A(n + 1) = 2^{2^{n+1}} + 1 = (2^{2^n})^2 + 1$$.

Vì $$A(n)$$ tận cùng là $$7$$ nên $$2^{2^n}$$ có tận cùng là $$6$$.

Suy ra $$A(n + 1)$$ có tận cùng là $$7$$.

Vậy $$A(n)$$ có tận cùng là $$7$$ với $$n \ge 2$$.

Kết hợp với $$A(0) = 3$$, $$A(1) = 5$$ thì $$A(n)$$ không thể là số chính phương với bất kì $$n \in \mathbb{N}$$.

**Bài toán 5.** Chứng minh rằng nếu $$2^n = 10a + b$$ với $$a, b, n \in \mathbb{N}$$ và $$0 < b < 10$$, $$n > 3$$ thì $$ab \vdots 6$$.

**Lời giải.** Vì $$2^n = 10a + b$$ và $$0 < b < 10$$ nên $$2^n$$ có tận cùng là $$b$$.

Đặt $$n = 4k + r$$ ($$k, r \in \mathbb{N}$$, $$k > 0$$, $$0 \le r \le 3$$) thì $$2^n = 2^{4k + r} = 16^k \cdot 2^r$$.

- Nếu $$r = 0$$ thì $$2^n = 16^k$$ có tận cùng là $$6 \Rightarrow b = 6 \Rightarrow ab \vdots 6$$.
- Nếu $$1 \le r \le 3$$ thì $$2^n - 2^r = 2^r(16^k - 1)$$ tận cùng là $$0$$ (vì $$16^k - 1$$ tận cùng là $$5$$)

  $$\Rightarrow 2^n$$ có tận cùng là $$2^r \Rightarrow b = 2^r$$.

  Từ đó $$10a = 2^n - 2^r = 2^r(16^k - 1) \vdots (16 - 1) \Rightarrow 10a \vdots 3 \Rightarrow a \vdots 3$$.

Mặt khác $$2^n = 10a + b \Rightarrow b \vdots 2$$. Do đó $$ab \vdots 6$$.

Vậy ta luôn có $$ab \vdots 6$$.

**Bài toán 6.** Chứng minh rằng $$A = 0,9 \times (1983^{1983} - 1917^{1917})$$ là số nguyên.

**Lời giải.** Ta có

$$3^{1983} = 3^3 \cdot (3^4)^{495} = 27 \cdot 81^{495}$$

$$\Rightarrow 1983^{1983}$$ có tận cùng là $$7$$.

Mặt khác $$7^{1917} = 7 \cdot (7^4)^{479} = 7 \cdot 2401^{479}$$

$$\Rightarrow 1917^{1917}$$ có tận cùng là $$7$$.

Do đó $$1983^{1983} - 1917^{1917}$$ có tận cùng là $$0 \Rightarrow A$$ là số nguyên.

**Bài toán 7.** Giải phương trình nghiệm nguyên dương:

a) $$10 + 11^x + 6^x = (\sqrt{3})^{y!}$$;

b) $$2^{x!} + 6^y = 10^y$$.

**Lời giải.** a) Vì $$x \in \mathbb{N}^*$$ nên $$11^x$$ có tận cùng là $$1$$ và $$6^x$$ có tận cùng là $$6 \Rightarrow 10 + 11^x + 6^x$$ có tận cùng là $$7$$.

Mặt khác nếu $$y \ge 4$$ thì $$(\sqrt{3})^{y!} = (3^4)^{3 \cdot 5 \cdots y} = 81^{3 \cdot 5 \cdots y}$$ có tận cùng là $$1$$ (loại).

Do đó $$y \le 3$$.

- Nếu $$y = 1$$ thì $$10 + 11^x + 6^x = \sqrt{3}$$ (vô lí).
- Nếu $$y = 2$$ thì $$10 + 11^x + 6^x = 3$$ (vô lí).
- Nếu $$y = 3$$ thì $$11^x + 6^x = 17 \Leftrightarrow x = 1$$.

Vậy phương trình đã cho có nghiệm duy nhất $$(x; y)$$ là $$(1; 3)$$.

b) Vì $$y \in \mathbb{N}^*$$ nên $$6^y$$ có tận cùng là $$6$$ và $$10^y$$ có tận cùng là $$0 \Rightarrow 2^{x!}$$ có tận cùng là $$4$$.

- Nếu $$x \ge 4$$ thì $$2^{x!} = (2^4)^{2 \cdot 3 \cdot 5 \cdots x} = 16^{2 \cdot 3 \cdot 5 \cdots x}$$ có tận cùng là $$6$$ (loại).
- Nếu $$x = 1$$ thì $$2^{x!} = 2$$ (loại).
- Nếu $$x = 2$$ thì $$10^y - 6^y = 4$$. $$(*)$$

  Với $$y > 1$$ ta có:

  $$10^y - 6^y = (10 - 6)(10^{y-1} + 10^{y-2} \cdot 6 + \dots + 6^{y-1}) > 4 \text{ (loại).}$$

  Suy ra $$y = 1$$ (thỏa mãn $$(*)$$).

- Nếu $$x = 3$$ thì $$10^y - 6^y = 64$$. $$(**)$$

  Với $$y > 2$$ thì tương tự, ta có:

  $$10^y - 6^y > 4(10 + 6) = 64 \text{ (loại).}$$

  Với $$y = 1$$ (loại) còn với $$y = 2$$ (thỏa mãn $$(**)$$).

Vậy $$(x; y)$$ là $$(2; 1)$$; $$(3; 2)$$.

### Bài tập

**Bài 1.** Chứng minh rằng:

a) $$1979^{1972} - 1977^{1972} \vdots 10$$;

b) $$1993^{1993} + 1997^{1997} \vdots 10$$.

**Bài 2.** Tìm số $$\overline{abcd}$$ biết:

a) $$\overline{abc} = \overline{dac} : c$$;

b) $$\overline{abcd} \cdot 9 = \overline{dcba}$$.

**Bài 3.** Tìm số $$\overline{abc}$$ biết $$a + \overline{ab} + \overline{abc} = \overline{bcb}$$.

**Bài 4.** Tìm $$a$$ và $$b$$ sao cho $$\overline{19ab}$$ chia hết cho $$5$$ và $$16$$.

**Bài 5.** Chứng minh rằng $$n^5 - n \vdots 30$$ ($$n \in \mathbb{N}$$).

**Bài 6.** Tìm số tự nhiên $$m$$ và $$n$$ sao cho $$(m!)^4 = n^2 - 7$$.

**Bài 7.** Giải phương trình nghiệm nguyên dương $$1! + 2! + 3! + \dots + x! = y^2$$.

**Bài 8.** Chứng minh rằng $$A = 2 + 3 + 4 + \dots + n - 2^{2^n}$$ không chia hết cho $$10$$ ($$n \ge 2$$).

**Bài 9.** Tồn tại hay không số tự nhiên $$n$$ sao cho $$n^2 + n + 1 \vdots 2015$$?

**Bài 10.** Tìm số nhỏ nhất mà khi đem nhân với số $$12345679$$ sẽ nhận được một số biểu thị bởi các chữ số $$5$$.
