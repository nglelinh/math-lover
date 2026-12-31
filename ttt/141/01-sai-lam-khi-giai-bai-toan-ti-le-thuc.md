---
layout: ttt_article
title: "Một số sai lầm thường gặp khi giải các bài toán về tỉ lệ thức"
slug: "01-sai-lam-khi-giai-bai-toan-ti-le-thuc"
section: "Học ra sao? Giải toán thế nào?"
author: "Nguyễn Thị Thu Hằng (GV. THCS Quang Lộc, Can Lộc, Hà Tĩnh)"
issue: 141
month: 11
year: 2014
magazine_pages: "2–3"
lang: vi
permalink: /ttt/141/01-sai-lam-khi-giai-bai-toan-ti-le-thuc/
---

## Tính chất dãy tỉ số bằng nhau

Với các số thực $$a, b, c, x, y, z$$ (các mẫu số đều khác $$0$$):

$$\frac{a}{x} = \frac{b}{y} = \frac{c}{z} = \frac{a+b+c}{x+y+z} = \frac{a-b+c}{x-y+z}.$$

## 1. Sai lầm do áp dụng sai tính chất dãy tỉ số bằng nhau

**Bài toán 1.** Tìm $$x, y$$ biết $$\dfrac{x}{2} = \dfrac{y}{5}$$ và $$xy = 90$$.

- **Sai lầm:** Ngộ nhận $$\dfrac{x}{2} = \dfrac{y}{5} = \dfrac{xy}{2 \cdot 5} = 9 \Rightarrow x = 18, y = 45$$ (vì không có tính chất $$\dfrac{x}{a} = \dfrac{y}{b} = \dfrac{xy}{ab}$$).
- **Lời giải đúng:**
  - *Cách 1:* Đặt $$\dfrac{x}{2} = \dfrac{y}{5} = k \Rightarrow x = 2k, y = 5k$$. Vì $$xy = 90$$ nên $$10k^2 = 90 \Rightarrow k = \pm 3$$.
    - Với $$k = 3$$: $$x = 6, y = 15$$.
    - Với $$k = -3$$: $$x = -6, y = -15$$.
  - *Cách 2:* $$\dfrac{x^2}{2} = \dfrac{xy}{5} = 18 \Rightarrow x^2 = 36 \Rightarrow x = \pm 6$$, suy ra $$(x; y) \in \{(6; 15), (-6; -15)\}$$.

## 2. Sai lầm do không xét trường hợp tử số bằng 0

**Bài toán 2.** Tìm $$x, y$$ biết

$$\frac{2x+1}{5} = \frac{3y-2}{7} = \frac{2x+3y-1}{6x}.$$

- **Sai lầm:** Chỉ cộng hai tỉ số đầu được $$\dfrac{2x+3y-1}{12} = \dfrac{2x+3y-1}{6x}$$ rồi suy ra ngay $$6x = 12 \Rightarrow x = 2, y = 3$$, bỏ sót trường hợp tử số bằng $$0$$.
- **Lời giải đúng:**
  - Nếu $$2x+3y-1 \neq 0$$ thì $$6x = 12 \Rightarrow x = 2, y = 3$$.
  - Nếu $$2x+3y-1 = 0$$ thì $$2x+1 = 3y-2 = 0 \Rightarrow x = -\dfrac{1}{2}, y = \dfrac{2}{3}$$.
  - Vậy $$(x, y) = (2, 3)$$ hoặc $$\left(-\dfrac{1}{2}; \dfrac{2}{3}\right)$$.

**Bài toán 3.** Cho dãy tỉ số bằng nhau:

$$\frac{a}{b+c+d} = \frac{b}{a+c+d} = \frac{c}{a+b+d} = \frac{d}{b+c+a}.$$

Tính $$B = \dfrac{a+b}{c+d} + \dfrac{b+c}{a+d} + \dfrac{c+d}{a+b} + \dfrac{d+a}{b+c}$$.

- **Sai lầm:** Cộng $$1$$ vào mỗi tỉ số để được tử số chung $$a+b+c+d$$ rồi kết luận ngay $$b+c+d = a+c+d = \dots \Rightarrow a=b=c=d \Rightarrow B = 4$$, quên trường hợp $$a+b+c+d = 0$$.
- **Lời giải đúng:**
  - Nếu $$a+b+c+d \neq 0$$ thì $$a=b=c=d \Rightarrow B = 4$$.
  - Nếu $$a+b+c+d = 0$$ thì $$a+b = -(c+d)$$, $$b+c = -(a+d)$$, suy ra $$B = -4$$.

## 3. Sai lầm do không xét trường hợp mẫu số bằng 0

**Bài toán 4.** Cho các số $$x, y, z$$ khác $$0$$ thỏa mãn

$$\frac{y+z-x}{x} = \frac{z+x-y}{y} = \frac{x+y-z}{z}.$$

Tính giá trị biểu thức $$M = \left(1+\dfrac{x}{y}\right)\left(1+\dfrac{y}{z}\right)\left(1+\dfrac{z}{x}\right)$$.

- **Lời giải đúng:** Cộng $$1$$ vào mỗi tỉ số ta được $$\dfrac{y+z}{x} = \dfrac{z+x}{y} = \dfrac{x+y}{z}$$.
  - Nếu $$x+y+z \neq 0$$: áp dụng tính chất dãy tỉ số bằng nhau được mỗi tỉ số bằng $$2$$, suy ra $$M = 2 \cdot 2 \cdot 2 = 8$$.
  - Nếu $$x+y+z = 0$$: thì $$y+z = -x$$, $$z+x = -y$$, $$x+y = -z$$, suy ra $$M = (-1)(-1)(-1) = -1$$.

## 4. Sai lầm do không nắm chắc định nghĩa giá trị tuyệt đối

**Bài toán 5.** Tìm $$x, y, z$$ biết $$\dfrac{x}{2} = \dfrac{y}{3} = \dfrac{z}{4}$$ và $$2x^2 + 3y^2 - 5z^2 = -405$$.

- **Lời giải đúng:** Đặt $$\dfrac{x}{2} = \dfrac{y}{3} = \dfrac{z}{4} = k \Rightarrow x = 2k, y = 3k, z = 4k$$.
  - Thay vào điều kiện: $$8k^2 + 27k^2 - 80k^2 = -405 \Rightarrow -45k^2 = -405 \Rightarrow k^2 = 9 \Rightarrow k = \pm 3$$.
  - Với $$k = 3$$: $$(x, y, z) = (6, 9, 12)$$.
  - Với $$k = -3$$: $$(x, y, z) = (-6, -9, -12)$$. *(Sai lầm thường gặp là chỉ lấy $$k = 3$$).*

## Bài tập tự luyện

1. Tìm $$x, y, z$$ biết $$\dfrac{x}{2} = \dfrac{y}{3} = \dfrac{z}{4}$$ và $$xyz = 648$$.
2. Tìm $$x$$ biết $$\dfrac{x-1}{-15} = \dfrac{-60}{x-1}$$.
3. Cho $$a, b, c$$ khác nhau đôi một thỏa mãn $$\dfrac{a+b}{c} = \dfrac{b+c}{a} = \dfrac{c+a}{b}$$. Tính $$P = \left(1+\dfrac{a}{b}\right)\left(1+\dfrac{b}{c}\right)\left(1+\dfrac{c}{a}\right)$$.
4. Tìm $$x, y, z$$ biết $$\dfrac{y+z+1}{x} = \dfrac{x+z+2}{y} = \dfrac{x+y-3}{z} = \dfrac{1}{x+y+z}$$.
