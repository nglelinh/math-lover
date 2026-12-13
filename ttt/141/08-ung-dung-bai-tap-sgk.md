---
layout: ttt_article
title: "Ứng dụng bài tập trong sách giáo khoa để giải một số bài toán hay và khó"
slug: "08-ung-dung-bai-tap-sgk"
section: "Chuyên đề"
author: "Phan Dân (Hiệu trưởng THCS Mạc Đĩnh Chi, Ba Đình, Hà Nội)"
issue: 141
month: 11
year: 2014
magazine_pages: "20, 29"
lang: vi
permalink: /ttt/141/08-ung-dung-bai-tap-sgk/
---

## Bài toán gốc 1 (Bài 58 SGK Toán 8 tập 1)

**Bài toán 1.** Chứng minh rằng với mọi số nguyên $$n$$ thì $$n^3 - n \mathrel{\vdots} 6$$.

*Lời giải.* $$n^3 - n = (n-1)n(n+1)$$ là tích của $$3$$ số nguyên liên tiếp nên chia hết cho cả $$2$$ và $$3$$, mà $$(2, 3) = 1$$ nên $$n^3 - n \mathrel{\vdots} 6$$.

### Các bài toán áp dụng

- **Bài toán 1.1.** Chứng minh rằng $$n^3 + 5n \mathrel{\vdots} 6$$ với mọi $$n \in \mathbb{Z}$$ *(Đề thi vào 10 THPT chuyên ĐHKHTN năm 1997)*.
  - *Lời giải:* $$n^3 + 5n = (n^3 - n) + 6n \mathrel{\vdots} 6$$.
- **Bài toán 1.2.** Chứng minh rằng $$a^3b - ab^3 \mathrel{\vdots} 6$$ với mọi $$a, b \in \mathbb{Z}$$.
  - *Lời giải:* $$a^3b - ab^3 = b(a^3 - a) - a(b^3 - b) \mathrel{\vdots} 6$$.
- **Bài toán 1.3.** Cho $$a, b, c \in \mathbb{Z}$$ thỏa mãn $$a + b + c = 20111982$$. Chứng minh $$M = a^3 + b^3 + c^3 \mathrel{\vdots} 6$$.
  - *Lời giải:* $$M = (a^3 - a) + (b^3 - b) + (c^3 - c) + (a+b+c) \mathrel{\vdots} 6$$ (vì $$20111982 \mathrel{\vdots} 6$$).
- **Bài toán 1.4.** Chứng minh rằng với mọi $$a, b \in \mathbb{Z}$$ thì $$ab(ab+1)^2 - ab(a+b)^2 \mathrel{\vdots} 36$$.
  - *Lời giải:* $$ab(ab+1)^2 - ab(a+b)^2 = ab(ab+1-a-b)(ab+1+a+b) = (a^3 - a)(b^3 - b) \mathrel{\vdots} 36$$.
- **Bài toán 1.5.** Tìm số dư trong phép chia $$A = 2014201420142014^3 + 2014201420142016$$ cho $$30$$.
  - *Lời giải:* Đặt $$a = 2014201420142014$$ thì $$A = a^3 + a + 2 = (a^3 - a) + (2a + 2)$$. Vì $$a^3 - a \mathrel{\vdots} 6$$ và $$a^3 - a \mathrel{\vdots} 5$$ (do chữ số tận cùng của $$a$$ là $$4$$) nên $$a^3 - a \mathrel{\vdots} 30$$. Mặt khác $$B = 2a+2 = 4028402840284030$$ chia hết cho $$10$$ và chia $$3$$ dư $$1$$, nên $$B + 20 \mathrel{\vdots} 30$$. Vậy $$A$$ chia $$30$$ dư **$$10$$**.

---

## Bài toán gốc 2 (Bài 26b SGK Toán 9 tập 1)

**Bài toán 2.** Với $$a \ge 0, b \ge 0$$, chứng minh $$\sqrt{a} + \sqrt{b} \ge \sqrt{a+b}$$. Dấu bằng xảy ra khi $$a = 0$$ hoặc $$b = 0$$.

### Các bài toán áp dụng

- **Bài toán 2.1.** Chứng minh $$\sqrt{x^2-x+2} + \sqrt{x^2-7x+14} > 2\sqrt{2}$$.
  - *Lời giải:* VT $$> \sqrt{2x^2 - 8x + 16} = \sqrt{2(x-2)^2 + 8} \ge 2\sqrt{2}$$.
- **Bài toán 2.2.** Với $$a, b, c$$ là độ dài 3 cạnh tam giác, chứng minh:

$$\sqrt{a+b-c} + \sqrt{b+c-a} + \sqrt{c+a-b} > \frac{\sqrt{a}+\sqrt{b}+\sqrt{c}}{2}.$$

  - *Lời giải:* Cộng 3 bất đẳng thức $$\sqrt{a+b-c}+\sqrt{b+c-a} > \sqrt{2b}$$ tương tự, ta được $$\text{VT} > \dfrac{\sqrt{2a}+\sqrt{2b}+\sqrt{2c}}{2} > \dfrac{\sqrt{a}+\sqrt{b}+\sqrt{c}}{2}$$.
- **Bài toán 2.3.** Tìm GTNN của $$y = \sqrt{x+3} + \sqrt{6-x}$$ *(Đề thi vào 10 chuyên ngữ ĐHQGHN 2011)*.
  - *Lời giải:* $$y \ge \sqrt{x+3+6-x} = 3$$. Vậy $$\min y = 3$$ khi $$x = -3$$ hoặc $$x = 6$$.
- **Bài toán 2.4.** Tìm GTNN của $$A = \sqrt{x-1} + \sqrt{2x^2-5x+7}$$ *(Đề thi HSG lớp 9 TP. Hà Nội 2008)*.
  - *Lời giải:* $$A \ge \sqrt{2x^2 - 4x + 6} = \sqrt{2(x-1)^2 + 4} \ge 2$$. Vậy $$\min A = 2$$ khi $$x = 1$$.
- **Bài toán 2.5.** Giải phương trình $$\sqrt{2x-3} + \sqrt{7-2x} = -4x^2 + 28x - 47$$.
  - *Lời giải:* ĐKXĐ $$\dfrac{3}{2} \le x \le \dfrac{7}{2}$$. Ta có $$\text{VT} \ge \sqrt{2x-3+7-2x} = 2$$, còn $$\text{VP} = 2 - (2x-7)^2 \le 2$$. Dấu bằng xảy ra tại $$x = \dfrac{7}{2}$$.

## Bài tập áp dụng tự luyện

1. Chứng minh với mọi $$n \in \mathbb{Z}$$ thì $$2n^3 + 3n^2 + n \mathrel{\vdots} 6$$.
2. Cho $$M = 2003^{2004} = n_1 + n_2 + \dots + n_k$$ ($$n_i \in \mathbb{N}$$). Đặt $$S = n_1^3 + n_2^3 + \dots + n_k^3$$. Tìm số dư khi chia $$S$$ cho $$6$$.
3. Chứng minh phương trình $$x^6 - 2x^4 + 6x^3 + x^2 - 6x - 2010 = 0$$ vô nghiệm nguyên.
4. Tìm GTNN của $$A = \sqrt{x-1} + 2\sqrt{x+6} + 3\sqrt{10-x}$$.
5. Giải phương trình $$\sqrt{x-2} + 2\sqrt{5-x} + 3\sqrt{x+4} + 4\sqrt{x+7} = 3\sqrt{3}$$.
