---
layout: ttt_article
title: "Một số bài toán giải phương trình nghiệm nguyên chứa số nguyên tố"
slug: mot-so-bai-toan-giai-phuong-trinh-nghiem-nguyen-chua-so-nguyen-to
section: "Chuyên đề"
author: "Phạm Hải Đăng (GV. THCS Yên Thanh, Thanh Lộc, Can Lộc, Hà Tĩnh)"
issue: "188-189"
month: 11
year: 2018
order: 500
pages: "50-51"
magazine_pages: "50-51"
lang: vi
permalink: /ttt/188-189/mot-so-bai-toan-giai-phuong-trinh-nghiem-nguyen-chua-so-nguyen-to/
---

*Khi giải các bài toán về phương trình nghiệm nguyên có xuất hiện số nguyên tố, ta thường sử dụng nhận xét sau:*

**Nhận xét.** Nếu tích của hai hay nhiều số nguyên chia hết cho một số nguyên tố $$p$$ thì có ít nhất một thừa số chia hết cho $$p$$.

*Bạn đọc tự chứng minh nhận xét trên.*

## Bài toán 1

Tìm các số nguyên tố $$x, y, z$$ thỏa mãn $$7(x + y + z) = xyz$$.

**Lời giải.** Ta có $$7(x + y + z) = xyz \Rightarrow xyz \vdots 7$$.

Suy ra tồn tại ít nhất một trong ba số $$x, y, z$$ chia hết cho $$7$$.

Không mất tổng quát giả sử $$x \vdots 7$$. Vì $$x$$ là số nguyên tố nên $$x = 7$$.

Phương trình đã cho trở thành $$7 + y + z = yz \Leftrightarrow (y - 1)(z - 1) = 8$$ (1).

Không mất tổng quát giả sử $$y \ge z \ge 2$$, suy ra $$y - 1 \ge z - 1 \ge 1$$, kết hợp với (1) ta được:

$$
\begin{cases} y - 1 = 8 \\ z - 1 = 1 \end{cases} \quad \text{hoặc} \quad \begin{cases} y - 1 = 4 \\ z - 1 = 2 \end{cases}
$$

$$
\Leftrightarrow \begin{cases} y = 9 \\ z = 2 \end{cases} \quad \text{hoặc} \quad \begin{cases} y = 5 \\ z = 3. \end{cases}
$$

Vì $$y, z$$ là các số nguyên tố nên ta chọn $$y = 5$$ và $$z = 3$$.

Vậy phương trình có nghiệm $$(x; y; z) = (7; 5; 3)$$ và các hoán vị của chúng.

## Bài toán 2

Tìm các số nguyên dương $$x, y$$ và số nguyên tố $$p$$ thỏa mãn phương trình $$x^3 + y^3 = p^2$$.

**Lời giải.** Ta có $$x^3 + y^3 = p^2 \Rightarrow (x + y)(x^2 - xy + y^2) = p^2$$ (1).

Vì $$x^3 < x^3 + y^3 = p^2$$ nên $$x < p$$, tương tự $$y < p$$.

Mặt khác $$x + y \ge 2$$ nên từ (1) ta suy ra hai trường hợp sau:

- **TH1.**

$$
\begin{cases} x + y = p^2 \\ x^2 - xy + y^2 = 1. \end{cases}
$$

Ta có $$x^2 - xy + y^2 = (x - y)^2 + xy \ge 1$$. Đẳng thức xảy ra khi $$x = y = 1$$. Suy ra $$p^2 = 2$$ (loại).

- **TH2.**

$$
\begin{cases} x + y = p \Rightarrow x^2 + 2xy + y^2 = p^2 \\ x^2 - xy + y^2 = p. \end{cases}
$$

Suy ra $$3xy = p(p - 1) \vdots p$$.

Mà $$x, y < p$$ và $$p$$ là số nguyên tố nên $$x$$ và $$y$$ đều không chia hết cho $$p$$. Suy ra $$3 \vdots p \Rightarrow p = 3$$.

Do đó $$(x, y) = (2; 1)$$ hoặc $$(x, y) = (1; 2)$$.

Vậy các bộ số $$(x, y, p)$$ thỏa mãn bài toán là $$(1; 2; 3), (2; 1; 3)$$.

## Bài toán 3

Tìm các số nguyên dương $$x, y$$ và số nguyên tố $$p$$ thỏa mãn $$p^x = y^4 + 4$$.

**Lời giải.** Ta có $$y^4 + 4 = (y^2 + 2)^2 - 4y^2 = (y^2 - 2y + 2)(y^2 + 2y + 2)$$, suy ra:

$$
p^x = (y^2 - 2y + 2)(y^2 + 2y + 2). \quad (1)
$$

- Nếu $$y = 1$$ ta được $$p^x = 5 \Rightarrow p = 5$$ và $$x = 1$$.
- Nếu $$y \ge 2$$:
  - Nếu $$x = 1$$ thay vào phương trình (1) ta được $$p = (y^2 - 2y + 2)(y^2 + 2y + 2)$$ (2). Vì $$p$$ là số nguyên tố và $$y^2 + 2y + 2 > y^2 - 2y + 2$$, nên từ (2) suy ra $$y^2 - 2y + 2 > 0 \Rightarrow y^2 - 2y + 2 = 1 \Rightarrow (y - 1)^2 = 0 \Rightarrow y = 1$$ (mâu thuẫn với $$y \ge 2$$).
  - Nếu $$x \ge 2$$ mà $$y \ge 2$$, kết hợp với (1) ta có:

$$
\begin{cases} y^2 + 2y + 2 \vdots p \\ y^2 - 2y + 2 \vdots p \end{cases} \Rightarrow 4y \vdots p \Rightarrow 4 \vdots p \text{ hoặc } y \vdots p.
$$

  - Nếu $$4 \vdots p \Rightarrow p = 2$$.
  - Nếu $$y \vdots p$$, kết hợp với $$y^2 + 2y + 2 \vdots p$$ ta được $$2 \vdots p \Rightarrow p = 2$$.

Khi đó phương trình (1) trở thành $$2^x = y^4 + 4$$ (3).

Ta có $$y \ge 2 \Rightarrow 2^x \ge 2^4 + 4 = 20 \Rightarrow x \ge 5$$. Suy ra $$2^x \vdots 8$$ (4).

Từ (3) ta có $$y \vdots 2$$ nên $$y^4 + 4$$ chia cho $$8$$ dư $$4$$ (5).

Từ (4) và (5) suy ra phương trình (3) vô nghiệm.

Vậy phương trình đã cho có nghiệm duy nhất $$(p, x, y) = (5; 1; 1)$$.

## Bài toán 4

Cho $$m$$ là số nguyên dương và $$p, q$$ là các số nguyên tố. Giải phương trình nghiệm nguyên $$2^m \cdot p^2 + 1 = q^5$$.

**Lời giải.** Ta có $$2^m \cdot p^2 + 1 = q^5$$

$$
\Rightarrow (q - 1)(q^4 + q^3 + q^2 + q + 1) = 2^m \cdot p^2. \quad (1)
$$

Nếu $$p = 2$$ thì phương trình (1) trở thành $$(q - 1)(q^4 + q^3 + q^2 + q + 1) = 2^{m+2}$$. Suy ra $$q$$ là số lẻ lớn hơn $$1$$, từ đó $$q^4 + q^3 + q^2 + q + 1$$ là số lẻ lớn hơn $$5$$ (vô lí vì $$2^{m+2}$$ không có ước lẻ lớn hơn $$1$$). Do đó $$p \ne 2$$.

Vì $$p$$ là số nguyên tố nên $$p$$ là số lẻ. Mặt khác $$q^4 + q^3 + q^2 + q + 1$$ luôn là số lẻ với mọi $$q$$, nên từ phương trình (1) xảy ra hai trường hợp sau:

- **TH1.**

$$
\begin{cases} q - 1 = 2^m \cdot p \\ q^4 + q^3 + q^2 + q + 1 = p. \end{cases}
$$

Ta lại có $$p < 2^m \cdot p = q - 1 \Rightarrow q^4 + q^3 + q^2 + q + 1 < q - 1$$ (vô lí).

- **TH2.**

$$
\begin{cases} q - 1 = 2^m \\ q^4 + q^3 + q^2 + q + 1 = p^2. \end{cases}
$$

Suy ra $$4(q^4 + q^3 + q^2 + q + 1) = 4p^2 = (2p)^2$$.

Ta có $$(2q^2 + q)^2 < 4(q^4 + q^3 + q^2 + q + 1) < (2q^2 + q + 2)^2$$

$$
\Rightarrow (2q^2 + q)^2 < (2p)^2 < (2q^2 + q + 2)^2
$$

$$
\Rightarrow (2p)^2 = (2q^2 + q + 1)^2 \Rightarrow 4(q^4 + q^3 + q^2 + q + 1) = (2q^2 + q + 1)^2
$$

$$
\Rightarrow q^2 - 2q - 3 = 0 \Rightarrow q = 3.
$$

Suy ra $$p^2 = 3^4 + 3^3 + 3^2 + 3 + 1 = 121 \Leftrightarrow p = 11 \Rightarrow m = 1$$.

Vậy phương trình có nghiệm $$(m, p, q) = (1; 11; 3)$$.

## Bài toán 5

Tìm các số nguyên dương $$a, b, c$$ sao cho $$a^2 + 1$$ và $$b^2 + 1$$ đều là các số nguyên tố đồng thời $$(a^2 + 1)(b^2 + 1) = (c^2 + 1)$$.

**Lời giải.** Không mất tính tổng quát, giả sử $$a \ge b$$.

Ta có $$(a^2 + 1)(b^2 + 1) = c^2 + 1$$ (1) $$\Leftrightarrow b^2(a^2 + 1) = (c - a)(c + a)$$ (2).

Do $$a^2 + 1$$ là số nguyên tố nên $$(c - a) \vdots (a^2 + 1)$$ hoặc $$(c + a) \vdots (a^2 + 1)$$.

Suy ra $$c \ge a^2 - a + 1$$ (3).

Từ (2) và (3) suy ra $$b^2(a^2 + 1) \ge (a - 1)^2(a^2 + 1) \Rightarrow b \ge a - 1$$ (4).

Mà $$a \ge b$$ (5). Từ (4) và (5) suy ra $$a = b$$ hoặc $$a = b + 1$$.

- Nếu $$a = b$$, phương trình (1) trở thành $$c^2 + 1 = (a^2 + 1)^2 \Leftrightarrow (a^2 - c + 1)(a^2 + c + 1) = 1$$. Phương trình trên vô nghiệm vì $$a^2 + c + 1 \ge 3$$.
- Nếu $$a = b + 1$$ thì $$b^2 + 1$$ và $$a^2 + 1 = b^2 + 2b + 2$$ đều là các số nguyên tố. Vì $$b^2 + 2b + 2 > 2$$ nên $$b^2 + 2b + 2$$ là số nguyên tố lẻ $$\Rightarrow b$$ lẻ $$\Rightarrow b^2 + 1$$ là số nguyên tố chẵn.

Suy ra

$$
b^2 + 1 = 2 \Leftrightarrow b = 1 \Rightarrow \begin{cases} a = 2 \\ c = 3. \end{cases}
$$

(Thử lại thỏa mãn).

Vậy các bộ số $$(a, b, c)$$ thỏa mãn bài toán là $$(2; 1; 3), (1; 2; 3)$$.

## Bài tập vận dụng

**Bài 1.** Cho $$p$$ là số nguyên tố. Tìm tất cả các số nguyên $$k$$ sao cho biểu thức $$\sqrt{k^2 - kp}$$ là số nguyên.

**Bài 2.** Cho $$p, q, r$$ là các số nguyên tố thỏa mãn phương trình $$p^n + q^n = r^2$$ ($$n$$ là số nguyên dương). Chứng minh rằng $$n = 1$$.

**Bài 3.** Tìm các số nguyên tố $$p$$ để biểu thức $$\sqrt{\frac{3^{p-1} - 1}{p}}$$ nhận giá trị nguyên dương.
