---
layout: ttt_article
title: "Sử dụng phương pháp thế để giải hệ phương trình"
issue: "192-193"
month: 2
year: 2019
lang: vi
section: "Vượt vũ môn"
author: "ThS. Nguyễn Thanh Giang (Phó Hiệu trưởng THPT chuyên Hưng Yên, TP. Hưng Yên, Hưng Yên)"
pages: "57-59"
order: 570
slug: "57-su-dung-phuong-phap-the-de-giai-he-phuong-trinh"
permalink: /ttt/192-193/57-su-dung-phuong-phap-the-de-giai-he-phuong-trinh/
---

*Phương pháp thế thường xuyên được sử dụng khi giải hệ phương trình. Tuy nhiên để sử dụng phương pháp này, ta cần khéo léo để tìm ra mối liên hệ giữa hai ẩn. Bài viết này giới thiệu một số cách để tìm ra mối liên hệ đó.*

### Cách 1. Biến đổi một phương trình của hệ ban đầu

#### Bài toán 1

**Đề bài.** Giải hệ phương trình

$$\begin{cases} x + y = 2 & (1) \\ x^2 - y^2 + xy = 1. & (2) \end{cases}$$

**Lời giải.** Từ $$(1)$$ suy ra $$x = 2 - y$$.

Thay $$x = 2 - y$$ vào $$(2)$$ ta được:

$$(2 - y)^2 - y^2 + y(2 - y) = 1 \Leftrightarrow y^2 + 2y - 3 = 0 \Leftrightarrow \left[\begin{array}{l} y = 1 \Rightarrow x = 1 \\ y = -3 \Rightarrow x = 5. \end{array}\right.$$

Vậy hệ phương trình có nghiệm $$(x; y)$$ là $$(1; 1)$$, $$(5; -3)$$.

#### Bài toán 2

**Đề bài.** Giải hệ phương trình

$$\begin{cases} y^2 + xy - 2x^2 = 0 \\ 2x^2 + y^2 + x - y = 3. \end{cases}$$

**Lời giải.** Từ hệ phương trình ban đầu ta có

$$\begin{cases} y^2 - x^2 + xy - x^2 = 0 \\ 2x^2 + y^2 + x - y = 3 \end{cases} \Leftrightarrow \begin{cases} (y - x)(y + 2x) = 0 & (1) \\ 2x^2 + y^2 + x - y = 3. & (2) \end{cases}$$

Từ $$(1)$$ suy ra

$$\left[\begin{array}{l} y = x \\ y = -2x. \end{array}\right.$$

- Nếu $$y = x$$, thay vào $$(2)$$ ta được $$3x^2 = 3 \Leftrightarrow x = \pm 1 \Rightarrow y = \pm 1$$.
- Nếu $$y = -2x$$, thay vào $$(2)$$ ta được

$$2x^2 + x - 1 = 0 \Rightarrow \left[\begin{array}{l} x = -1 \Rightarrow y = 2 \\ x = \dfrac{1}{2} \Rightarrow y = -1. \end{array}\right.$$

Vậy hệ phương trình có nghiệm $$(x; y)$$ là $$(1; 1)$$, $$(-1; -1)$$, $$(-1; 2)$$, $$\left(\dfrac{1}{2}; -1\right)$$.

#### Bài toán 3

**Đề bài.** Giải hệ phương trình

$$\begin{cases} xy + x = 2 & (1) \\ 2x^3 - x^2y + x^2 + y^2 - 2xy - y = 0. & (2) \end{cases}$$

**Lời giải.** Từ $$(2)$$ ta có

$$\begin{aligned}
(2x^3 - 2xy) - (x^2y - y^2) + (x^2 - y) = 0 &\Leftrightarrow (x^2 - y)(2x - y + 1) = 0 \\
&\Leftrightarrow \left[\begin{array}{l} y = x^2 \\ y = 2x + 1. \end{array}\right.
\end{aligned}$$

- Nếu $$y = x^2$$, thay vào $$(1)$$ ta được

$$x^3 + x = 2 \Leftrightarrow (x - 1)(x^2 + x + 2) = 0 \Leftrightarrow x = 1 \text{ (do } x^2 + x + 2 > 0\text{)} \Leftrightarrow y = 1.$$

- Nếu $$y = 2x + 1$$, thay vào $$(1)$$ ta được

$$x(2x + 1) + x = 2 \Leftrightarrow x^2 + x - 1 = 0 \Leftrightarrow x = \dfrac{1 \pm \sqrt{5}}{2} \Rightarrow y = 2 \pm \sqrt{5}.$$

Vậy hệ phương trình có nghiệm $$(x; y)$$ là $$(1; 1)$$, $$\left(\dfrac{1 + \sqrt{5}}{2}; 2 + \sqrt{5}\right)$$, $$\left(\dfrac{1 - \sqrt{5}}{2}; 2 - \sqrt{5}\right)$$.

#### Bài toán 4

**Đề bài.** Giải hệ phương trình

$$\begin{cases} (5x + 4)(4 - x) = y^2 & (1) \\ y^2 - 5x^2 - 4xy + 16x - 8y + 16 = 0. & (2) \end{cases}$$

**Lời giải.** Từ $$(2)$$ ta có

$$y^2 - 4(x + 2)y - 5x^2 + 16x + 16 = 0. \quad (3)$$

Phương trình $$(3)$$ là phương trình bậc hai của biến $$y$$ có biệt thức

$$\Delta' = 4(x + 2)^2 + 5x^2 - 16x - 16 = 9x^2 \ge 0 \quad \forall x$$

$$\Rightarrow \left[\begin{array}{l} y = 2(x + 2) + 3x = 5x + 4 \\ y = 2(x + 2) - 3x = 4 - x. \end{array}\right.$$

- Nếu $$y = 5x + 4$$, thay vào $$(1)$$ ta được

$$(5x + 4)(4 - x) = (5x + 4)^2 \Leftrightarrow -6x(5x + 4) = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \Rightarrow y = 4 \\ x = \dfrac{-4}{5} \Rightarrow y = 0. \end{array}\right.$$

- Nếu $$y = 4 - x$$, thay vào $$(1)$$ ta được

$$(5x + 4)(4 - x) = (4 - x)^2 \Leftrightarrow 6x(4 - x) = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \Rightarrow y = 4 \\ x = 4 \Rightarrow y = 0. \end{array}\right.$$

Vậy hệ phương trình có nghiệm $$(x; y)$$ là $$(0; 4)$$, $$(4; 0)$$, $$\left(\dfrac{-4}{5}; 0\right)$$.

### Cách 2. Từ hệ phương trình ban đầu, tạo ra một phương trình mới để tìm mối liên hệ giữa hai ẩn

#### Bài toán 5

**Đề bài.** Giải hệ phương trình

$$\begin{cases} x^2 + 4y^2 = 5 & (1) \\ x + 2y + 4xy = 7. & (2) \end{cases}$$

**Lời giải.** Cộng theo vế của $$(1)$$ và $$(2)$$ ta được

$$\begin{aligned}
(x^2 + 4y^2 + 4xy) + (x + 2y) = 12 &\Leftrightarrow (x + 2y)^2 + (x + 2y) - 12 = 0 \\
&\Leftrightarrow \left[\begin{array}{l} x + 2y = 3 \\ x + 2y = -4 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = 3 - 2y \\ x = -4 - 2y. \end{array}\right.
\end{aligned}$$

- Nếu $$x = 3 - 2y$$, thay vào $$(1)$$ ta được

$$2y^2 - 3y + 1 = 0 \Leftrightarrow \left[\begin{array}{l} y = 1 \Rightarrow x = 1 \\ y = \dfrac{1}{2} \Rightarrow x = 2. \end{array}\right.$$

- Nếu $$x = -4 - 2y$$, thay vào $$(1)$$ ta được $$8y^2 + 16y + 11 = 0$$ (phương trình vô nghiệm).

Vậy hệ phương trình có nghiệm $$(x; y)$$ là $$(1; 1)$$, $$\left(2; \dfrac{1}{2}\right)$$.

#### Bài toán 6

**Đề bài.** Giải hệ phương trình

$$\begin{cases} x^3 - y^3 = 4x + 2y \\ x^2 - 1 = 3(1 - y^2). \end{cases}$$

**Lời giải.** Từ hệ phương trình ban đầu ta có

$$\begin{cases} 4(x^3 - y^3) = 4(4x + 2y) \\ x^2 + 3y^2 = 4 \end{cases} \Leftrightarrow \begin{cases} 4(x^3 - y^3) = (x^2 + 3y^2)(4x + 2y) & (1) \\ x^2 + 3y^2 = 4. & (2) \end{cases}$$

Từ $$(1)$$ suy ra

$$\begin{aligned}
4x^3 - 4y^3 &= 4x^3 + 2x^2y + 12xy^2 + 6y^3 \\
&\Leftrightarrow y(5y^2 + 6xy + x^2) = 0 \\
&\Leftrightarrow y(x + 5y)(x + y) = 0 \\
&\Leftrightarrow \left[\begin{array}{l} y = 0 \\ y = -x \\ x = -5y. \end{array}\right.
\end{aligned}$$

- Nếu $$y = 0$$, thay vào $$(2)$$ ta được $$x^2 = 4 \Leftrightarrow x = 2$$ hoặc $$x = -2$$.
- Nếu $$y = -x$$, thay vào $$(2)$$ ta được

$$x^2 = 1 \Leftrightarrow \left[\begin{array}{l} x = 1 \Rightarrow y = -1 \\ x = -1 \Rightarrow y = 1. \end{array}\right.$$

- Nếu $$x = -5y$$, thay vào $$(2)$$ ta được

$$y^2 = \dfrac{1}{7} \Leftrightarrow \left[\begin{array}{l} y = \dfrac{\sqrt{7}}{7} \Rightarrow x = \dfrac{-5\sqrt{7}}{7} \\ y = \dfrac{-\sqrt{7}}{7} \Rightarrow x = \dfrac{5\sqrt{7}}{7}. \end{array}\right.$$

Vậy hệ phương trình có nghiệm $$(x; y)$$ là $$(1; -1)$$, $$(-1; 1)$$, $$(2; 0)$$, $$(-2; 0)$$, $$\left(\dfrac{-5\sqrt{7}}{7}; \dfrac{\sqrt{7}}{7}\right)$$, $$\left(\dfrac{5\sqrt{7}}{7}; \dfrac{-\sqrt{7}}{7}\right)$$.

### Cách 3. Đặt ẩn phụ để tìm mối liên hệ giữa hai ẩn

#### Bài toán 7

**Đề bài.** Giải hệ phương trình

$$\begin{cases} \dfrac{x}{x^2 + y^2 - 1} + 3y = -2x \\ x^2y + y^3 = 2x + 4y. \end{cases}$$

**Lời giải.** Điều kiện xác định: $$x^2 + y^2 \ne 1$$.

- Nếu $$x = 0$$ thì $$y = 0$$, ta có nghiệm $$(x; y) = (0; 0)$$.
- Nếu $$x \ne 0$$, $$y \ne 0$$, từ hệ ban đầu ta có

$$\begin{cases} \dfrac{1}{x^2 + y^2 - 1} + 3\dfrac{y}{x} = -2 \\ x^2 + y^2 - 2\dfrac{x}{y} = 4. \end{cases}$$

Đặt $$u = x^2 + y^2$$ ($$u > 0$$) và $$v = \dfrac{x}{y}$$ ta được hệ

$$\begin{cases} \dfrac{1}{u - 1} + \dfrac{3}{v} = -2 \\ u - 2v = 4 \end{cases} \Leftrightarrow \begin{cases} 4v^2 + 13v + 9 = 0 \\ u = 4 + 2v \end{cases} \Leftrightarrow \left[\begin{array}{l} v = -1 \Rightarrow u = 2 \\ v = \dfrac{-9}{4} \Rightarrow u = \dfrac{-1}{2} \text{ (loại do } u > 0\text{).} \end{array}\right.$$

Với $$u = 2$$ và $$v = -1$$ ta tìm được hai cặp $$(x; y)$$ thỏa mãn là $$(1; -1)$$ và $$(-1; 1)$$.

Vậy hệ phương trình có nghiệm $$(x; y)$$ là $$(0; 0)$$, $$(1; -1)$$, $$(-1; 1)$$.

#### Bài toán 8

**Đề bài.** Giải hệ phương trình

$$\begin{cases} xy + x + 1 = 7y \\ x^2y^2 + xy + 1 = 13y^2. \end{cases}$$

**Lời giải.**

- Nếu $$y = 0$$ thì không tồn tại $$x$$ thỏa mãn.
- Nếu $$y \ne 0$$, từ hệ ban đầu ta có

$$\begin{cases} x + \dfrac{x}{y} + \dfrac{1}{y} = 7 \\ x^2 + \dfrac{x}{y} + \dfrac{1}{y^2} = 13. \end{cases}$$

Đặt $$u = x + \dfrac{1}{y}$$, $$v = \dfrac{x}{y}$$, ta được hệ

$$\begin{cases} u + v = 7 \\ u^2 - v = 13. \end{cases}$$

Giải hệ phương trình trên ta được các nghiệm $$(u; v)$$ là $$(4; 3)$$, $$(-5; 12)$$.

- Với $$u = 4$$, $$v = 3$$ ta được $$(x; y) = (3; 1)$$.
- Với $$u = -5$$, $$v = 12$$ hệ vô nghiệm.

Vậy hệ phương trình có nghiệm $$(x; y)$$ là $$(3; 1)$$.

#### Bài toán 9

**Đề bài.** Giải hệ phương trình

$$\begin{cases} x(x + y) + y^2 = 4x - 1 \\ x(x + y)^2 - 2y^2 = 7x + 2. \end{cases}$$

**Lời giải.**

- Nếu $$x = 0$$ thì không tồn tại $$y$$ thỏa mãn.
- Nếu $$x \ne 0$$, từ hệ phương trình ban đầu ta có

$$\begin{cases} x(x + y) + y^2 + 1 = 4x \\ x(x + y)^2 - 2(y^2 + 1) = 7x \end{cases} \Leftrightarrow \begin{cases} (x + y) + \dfrac{y^2 + 1}{x} = 4 \\ (x + y)^2 - \dfrac{2(y^2 + 1)}{x} = 7. \end{cases}$$

Đặt $$u = x + y$$, $$v = \dfrac{y^2 + 1}{x}$$ ta được hệ sau

$$\begin{cases} u + v = 4 \\ u^2 - 2v = 7 \end{cases} \Rightarrow \left[\begin{array}{l} u = 3 \Rightarrow v = 1 \\ u = -5 \Rightarrow v = 9. \end{array}\right.$$

- **TH1.** $$\begin{cases} u = 3 \\ v = 1 \end{cases} \Leftrightarrow \begin{cases} x + y = 3 \\ \dfrac{y^2 + 1}{x} = 1 \end{cases} \Leftrightarrow \left[\begin{array}{l} y = 1 \Rightarrow x = 2 \\ y = -2 \Rightarrow x = 5. \end{array}\right.$$
- **TH2.** $$\begin{cases} u = -5 \\ v = 9 \end{cases} \Leftrightarrow \begin{cases} x + y = -5 \\ \dfrac{y^2 + 1}{x} = 9 \end{cases} \Leftrightarrow \begin{cases} x = -5 - y \\ y^2 + 9y + 46 = 0 \end{cases}$$ (vô nghiệm).

Vậy hệ phương trình có nghiệm $$(x; y)$$ là $$(2; 1)$$, $$(5; -2)$$.

**Nhận xét.** *Để sử dụng phương pháp thế, ta có thể biến đổi trực tiếp từ một phương trình ban đầu của hệ, hoặc khéo léo sử dụng kết hợp các phương pháp như cộng đại số, đặt ẩn phụ,... để tạo ra mối liên hệ giữa hai ẩn, qua đó tìm ra lời giải bài toán. Mời bạn đọc tiếp tục tìm thêm các cách giải khác.*
