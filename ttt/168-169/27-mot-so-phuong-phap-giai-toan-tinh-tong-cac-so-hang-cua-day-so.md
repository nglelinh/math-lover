---
layout: ttt_article
title: "Một số phương pháp giải toán tính tổng các số hạng của dãy số"
slug: mot-so-phuong-phap-giai-toan-tinh-tong-cac-so-hang-cua-day-so
section: "Học ra sao? Giải toán thế nào?"
author: "Hoàng Văn Long (GV. THCS Lê Quý Đôn, TP. Hải Dương, Hải Dương)"
issue: "168-169"
month: 2
year: 2017
magazine_pages: "27-29"
lang: vi
permalink: /ttt/168-169/mot-so-phuong-phap-giai-toan-tinh-tong-cac-so-hang-cua-day-so/
---

*Khi giải toán chúng ta thường gặp các bài toán tính tổng các số hạng của dãy số. Bài viết này chúng tôi sẽ giới thiệu một số cách phân tích để tách mỗi số hạng của dãy số thành hiệu của hai số, qua đó có thể tính được tổng các số hạng của dãy số.*

**Bài toán 1.** Tính tổng

$$S = 1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + 99 \cdot 100.$$

*Lời giải.* Ta có

$$\begin{aligned}
3S &= 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 3 + 3 \cdot 4 \cdot 3 + \dots + 99 \cdot 100 \cdot 3 \\
&= 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot (4 - 1) + 3 \cdot 4 \cdot (5 - 2) + \dots + 99 \cdot 100 \cdot (101 - 98) \\
&= 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 4 - 1 \cdot 2 \cdot 3 + 3 \cdot 4 \cdot 5 - 2 \cdot 3 \cdot 4 + \dots + 99 \cdot 100 \cdot 101 - 98 \cdot 99 \cdot 100 \\
&= 99 \cdot 100 \cdot 101 \\
\Rightarrow S &= 33 \cdot 100 \cdot 101 = 333300.
\end{aligned}$$

**Nhận xét.** *Vấn đề đặt ra là tại sao lại nhân $$S$$ với $$3$$ để tính giá trị của tổng theo cách trên.*

Vì các số hạng của $$S$$ đều có dạng $$n(n + 1) = n^2 + n$$ nên ta sẽ tìm hàm $$f(x)$$ sao cho $$f(n + 1) - f(n) = n^2 + n$$, với $$n \in \mathbb{N}$$.

Khi đó $$S = f(2) - f(1) + f(3) - f(2) + f(4) - f(3) + \dots + f(100) - f(99) = f(100) - f(1)$$.

Ta cần tìm đa thức $$f(x)$$ có bậc $$3$$ sao cho $$f(x + 1) - f(x) = x^2 + x$$, $$(\forall x)$$.

Đặt $$f(x) = ax^3 + bx^2 + cx$$ (vì hệ số tự do của $$f(x)$$ và $$f(x + 1)$$ là như nhau).

Ta có

$$\begin{aligned}
f(x + 1) - f(x) = x^2 + x, \ (\forall x) &\Leftrightarrow a(x + 1)^3 + b(x + 1)^2 + c(x + 1) - (ax^3 + bx^2 + cx) = x^2 + x, \ (\forall x) \\
&\Leftrightarrow 3ax^2 + 3ax + 2bx + a + b + c = x^2 + x, \ (\forall x)
\end{aligned}$$

$$\begin{cases} 3a = 1 \\ 3a + 2b = 1 \\ a + b + c = 0 \end{cases} \Leftrightarrow \begin{cases} a = \dfrac{1}{3} \\[6pt] b = 0 \\[6pt] c = -\dfrac{1}{3} \end{cases} \Rightarrow f(x) = \frac{1}{3}x^3 - \frac{1}{3}x.$$

Do đó

$$S = f(100) - f(1) = \frac{1}{3} \cdot 100^3 - \frac{1}{3} \cdot 100 - \left(\frac{1}{3} \cdot 1^3 - \frac{1}{3} \cdot 1\right) = 333300.$$

- **Tổng quát.** Với tổng $$S_n = 1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + n(n + 1)$$, ta tính được

$$S_n = \frac{1}{3}(n + 1)^3 - \frac{1}{3}(n + 1) - \left(\frac{1}{3} \cdot 1^3 - \frac{1}{3} \cdot 1\right) = \frac{n(n + 1)(n + 2)}{3}.$$

**Bài toán 2.** Rút gọn tổng $$S = 1^2 + 2^2 + 3^2 + \dots + n^2$$.

*Phân tích.* Ta cần tìm đa thức $$f(x) = ax^3 + bx^2 + cx$$ để $$f(x + 1) - f(x) = x^2$$, $$(\forall x)$$.

Ta có

$$\begin{aligned}
f(x + 1) - f(x) = x^2, \ (\forall x) &\Leftrightarrow a(x + 1)^3 + b(x + 1)^2 + c(x + 1) - (ax^3 + bx^2 + cx) = x^2, \ (\forall x) \\
&\Leftrightarrow 3ax^2 + 3ax + 2bx + a + b + c = x^2, \ (\forall x)
\end{aligned}$$

$$\begin{cases} 3a = 1 \\ 3a + 2b = 0 \\ a + b + c = 0 \end{cases} \Leftrightarrow \begin{cases} a = \dfrac{1}{3} \\[6pt] b = -\dfrac{1}{2} \\[6pt] c = \dfrac{1}{6} \end{cases} \Rightarrow f(x) = \frac{1}{3}x^3 - \frac{1}{2}x^2 + \frac{1}{6}x.$$

*Lời giải.* Đặt $$f(x) = \frac{1}{3}x^3 - \frac{1}{2}x^2 + \frac{1}{6}x$$. Ta có $$f(x + 1) - f(x) = x^2$$, $$(\forall x)$$.

Do đó

$$\begin{aligned}
S &= f(2) - f(1) + f(3) - f(2) + f(4) - f(3) + \dots + f(n + 1) - f(n) \\
&= \frac{1}{3}(n + 1)^3 - \frac{1}{2}(n + 1)^2 + \frac{1}{6}(n + 1) - \left(\frac{1}{3} \cdot 1^3 - \frac{1}{2} \cdot 1^2 + \frac{1}{6} \cdot 1\right) \\
&= \frac{n(n + 1)(2n + 1)}{6}.
\end{aligned}$$

**Bài toán 3.** Rút gọn tổng $$S = 6 + 17 + 34 + \dots + (3n^2 + 2n + 1)$$, với $$n \in \mathbb{N}^*$$.

*Phân tích.* Ta sẽ tìm đa thức $$f(x) = ax^3 + bx^2 + cx$$ sao cho $$f(x + 1) - f(x) = 3x^2 + 2x + 1$$, $$(\forall x)$$.

Làm tương tự như trên ta được $$f(x) = x^3 - \frac{1}{2}x^2 + \frac{1}{2}x$$.

*Lời giải.* Đặt $$f(x) = x^3 - \frac{1}{2}x^2 + \frac{1}{2}x$$.

Khi đó $$f(x + 1) - f(x) = 3x^2 + 2x + 1$$, $$(\forall x)$$.

Suy ra

$$\begin{aligned}
S &= f(2) - f(1) + f(3) - f(2) + f(4) - f(3) + \dots + f(n + 1) - f(n) = f(n + 1) - f(1) \\
&= (n + 1)^3 - \frac{1}{2}(n + 1)^2 + \frac{1}{2}(n + 1) - \left(1^3 - \frac{1}{2} \cdot 1^2 + \frac{1}{2} \cdot 1\right) = \frac{n(2n^2 + 5n + 5)}{2}.
\end{aligned}$$

**Bài toán 4.** Rút gọn tổng $$S = 1^3 + 2^3 + 3^3 + \dots + n^3$$, với $$n \in \mathbb{N}^*$$.

*Phân tích.* Ta tìm đa thức $$f(x) = ax^4 + bx^3 + cx^2 + dx$$ sao cho $$f(x + 1) - f(x) = x^3$$, $$(\forall x)$$.

Làm tương tự như trên ta được $$f(x) = \frac{1}{4}x^4 - \frac{1}{2}x^3 + \frac{1}{4}x^2$$.

*Lời giải.* Đặt $$f(x) = \frac{1}{4}x^4 - \frac{1}{2}x^3 + \frac{1}{4}x^2$$.

Khi đó $$f(x + 1) - f(x) = x^3$$, $$(\forall x)$$.

$$\begin{aligned}
S &= f(2) - f(1) + f(3) - f(2) + f(4) - f(3) + \dots + f(n + 1) - f(n) = f(n + 1) - f(1) \\
&= \frac{1}{4}(n + 1)^4 - \frac{1}{2}(n + 1)^3 + \frac{1}{4}(n + 1)^2 - \left(\frac{1}{4} \cdot 1^4 - \frac{1}{2} \cdot 1^3 + \frac{1}{4} \cdot 1^2\right) = \frac{(n + 1)^2 \cdot n^2}{4}.
\end{aligned}$$

**Bài toán 5.** Rút gọn tổng $$S = 10 + 42 + 108 + \dots + n(n + 1)(2n + 3)$$, với $$n \in \mathbb{N}^*$$.

*Phân tích.* Ta tìm đa thức $$f(x) = ax^4 + bx^3 + cx^2 + dx$$ sao cho $$f(x + 1) - f(x) = x(x + 1)(2x + 3)$$, $$(\forall x)$$.

Làm tương tự như trên ta được $$f(x) = \frac{1}{2}x^4 + \frac{2}{3}x^3 - \frac{1}{2}x^2 - \frac{2}{3}x$$.

*Lời giải.* Đặt $$f(x) = \frac{1}{2}x^4 + \frac{2}{3}x^3 - \frac{1}{2}x^2 - \frac{2}{3}x$$.

Khi đó $$f(x + 1) - f(x) = x(x + 1)(2x + 3)$$, $$(\forall x)$$.

Suy ra

$$\begin{aligned}
S &= f(2) - f(1) + f(3) - f(2) + f(4) - f(3) + \dots + f(n + 1) - f(n) = f(n + 1) - f(1) \\
&= \frac{1}{2}(n + 1)^4 + \frac{2}{3}(n + 1)^3 - \frac{1}{2}(n + 1)^2 - \frac{2}{3}(n + 1) - \left(\frac{1}{2} \cdot 1^4 + \frac{2}{3} \cdot 1^3 - \frac{1}{2} \cdot 1^2 - \frac{2}{3} \cdot 1\right) \\
&= \frac{(n + 1)\left[3(n + 1)^3 + 4(n + 1)^2 - 3(n + 1) - 4\right]}{6} \\
&= \frac{n(n + 1)(n + 2)(3n + 7)}{6}.
\end{aligned}$$

**Bài toán 6.** Rút gọn tổng $$S = 1 \cdot 3^1 + 2 \cdot 3^2 + 3 \cdot 3^3 + \dots + n \cdot 3^n$$, với $$n \in \mathbb{N}^*$$.

*Phân tích.* Ta tìm hàm $$f(x)$$ sao cho $$f(x + 1) - f(x) = x \cdot 3^x$$, $$(\forall x)$$.

Đặt $$f(x) = h(x) \cdot 3^x$$. Khi đó

$$f(x + 1) - f(x) = h(x + 1) \cdot 3^{x+1} - h(x) \cdot 3^x = x \cdot 3^x, \ (\forall x) \Leftrightarrow 3h(x + 1) - h(x) = x, \ (\forall x)$$

nên $$h(x)$$ là đa thức bậc nhất, đặt $$h(x) = ax + b$$. Làm tương tự như trên ta có

$$h(x) = \frac{1}{2}x - \frac{3}{4} \Rightarrow f(x) = \left(\frac{1}{2}x - \frac{3}{4}\right) 3^x.$$

*Lời giải.* Đặt $$f(x) = \left(\frac{1}{2}x - \frac{3}{4}\right) \cdot 3^x$$. Khi đó ta có $$f(x + 1) - f(x) = x \cdot 3^x$$, $$(\forall x)$$.

Suy ra

$$\begin{aligned}
S &= f(2) - f(1) + f(3) - f(2) + f(4) - f(3) + \dots + f(n + 1) - f(n) = f(n + 1) - f(1) \\
&= \left(\frac{1}{2}(n + 1) - \frac{3}{4}\right) 3^{n+1} - \left(\frac{1}{2} \cdot 1 - \frac{3}{4}\right) 3^1 = \frac{(2n - 1) 3^{n+1} + 3}{4}.
\end{aligned}$$

**Bài toán 7.** Rút gọn tổng $$S = 8 \cdot 3^1 + 26 \cdot 3^3 + 60 \cdot 3^5 + \dots + (8n^2 + 10n + 8) 3^{2n+1}$$, với $$n \in \mathbb{N}^*$$.

*Phân tích.* Ta tìm $$f(x) = (ax^2 + bx + c) 3^{2x+1}$$ sao cho $$f(x + 1) - f(x) = (8x^2 + 10x + 8) 3^{2x+1}$$, $$(\forall x)$$.

$$\begin{aligned}
&\Leftrightarrow \left[a(x + 1)^2 + b(x + 1) + c\right] 3^{2(x+1)+1} - (ax^2 + bx + c) 3^{2x+1} = (8x^2 + 10x + 8) 3^{2x+1} \\
&\Leftrightarrow (8ax^2 + 18ax + 8bx + 9a + 9b + 8c) 3^{2x+1} = (8x^2 + 10x + 8) 3^{2x+1}, \ (\forall x).
\end{aligned}$$

Làm tương tự như trên ta được $$f(x) = (x^2 - x + 1) 3^{2x+1}$$.

*Lời giải.* Đặt $$f(x) = (x^2 - x + 1) 3^{2x+1}$$. Khi đó ta có $$f(x + 1) - f(x) = (8x^2 + 10x + 8) 3^{2x+1}$$, $$(\forall x)$$.

Suy ra

$$\begin{aligned}
S &= f(1) - f(0) + f(2) - f(1) + f(3) - f(2) + \dots + f(n + 1) - f(n) = f(n + 1) - f(0) \\
&= \left((n + 1)^2 - (n + 1) + 1\right) 3^{2n+1} - (0^2 - 0 + 1) 3^1 = (n^2 + n + 1) 3^{2n+1} - 3.
\end{aligned}$$

**Bài toán 8.** Rút gọn tổng

$$S = \frac{8}{3^1} + \frac{6}{3^3} + \frac{20}{3^5} + \dots + \frac{8n^2 - 10n + 8}{3^{2n+1}}, \quad \text{với } n \in \mathbb{N}^*.$$

*Phân tích.* Ta tìm $$f(x) = \frac{ax^2 + bx + c}{3^{2x+1}}$$ sao cho $$f(x) - f(x + 1) = \frac{8x^2 - 10x + 8}{3^{2x+1}}$$, $$(\forall x)$$.

$$\begin{aligned}
&\Leftrightarrow \frac{ax^2 + bx + c}{3^{2x+1}} - \frac{a(x + 1)^2 + b(x + 1) + c}{3^{2(x+1)+1}} = \frac{8x^2 - 10x + 8}{3^{2x+1}} \ (\forall x) \\
&\Leftrightarrow \frac{8ax^2 + 8bx - 2ax + 8c - a - b}{3^{2x+3}} = \frac{8x^2 - 10x + 8}{3^{2x+1}} \ (\forall x) \\
&\Leftrightarrow 8ax^2 + 8bx - 2ax + 8c - a - b = 9(8x^2 - 10x + 8) \ (\forall x) \\
&\Leftrightarrow \begin{cases} 8a = 72 \\ 8b - 2a = -90 \\ 8c - a - b = 72 \end{cases} \Leftrightarrow \begin{cases} a = 9 \\ b = -9 \\ c = 9 \end{cases} \Rightarrow f(x) = \frac{9x^2 - 9x + 9}{3^{2x+1}}.
\end{aligned}$$

*Lời giải.* Đặt $$f(x) = \frac{9x^2 - 9x + 9}{3^{2x+1}}$$. Khi đó $$f(x) - f(x + 1) = \frac{8x^2 - 10x + 8}{3^{2x+1}}$$, $$(\forall x)$$.

Suy ra

$$\begin{aligned}
S &= f(0) - f(1) + f(1) - f(2) + \dots + f(n) - f(n + 1) = f(0) - f(n + 1) \\
&= \frac{9 \cdot 0^2 - 9 \cdot 0 + 9}{3^{2 \cdot 0 + 1}} - \frac{9(n + 1)^2 - 9(n + 1) + 9}{3^{2(n+1)+1}} = 3 - \frac{n^2 + n + 1}{3^{2n+1}}.
\end{aligned}$$

## Bài tập

**Bài 1.** Rút gọn các biểu thức sau:
a) $$A = 1 + 3 + 3^2 + \dots + 3^n$$;
b) $$B = 3 \cdot 3^0 + 5 \cdot 3^1 + 7 \cdot 3^2 + \dots + (2n + 3) 3^n$$;
c) $$C = 3^1 + 4 \cdot 3^2 + 9 \cdot 3^3 + \dots + n^2 3^n$$;
d) $$D = 3 \cdot 3^0 + 6 \cdot 3^1 + 11 \cdot 3^2 + \dots + (n^2 + 2n + 3) 3^n$$;
e) $$E = 8 \cdot 3^1 + 26 \cdot 3^3 + 60 \cdot 3^5 + \dots + (8n^2 + 10n + 8) 3^{2n+1}$$.

**Bài 2.** Rút gọn các biểu thức sau:
a) $$G = \frac{3}{2} + \frac{7}{2^2} + \frac{11}{2^3} + \dots + \frac{4n - 1}{2^n}$$;
b) $$H = 3 \cdot 1! + 7 \cdot 2! + 13 \cdot 3! + \dots + (n^2 + n + 1) n!$$;
c) $$I = 7 \cdot 1! + 16 \cdot 2! + 29 \cdot 3! + \dots + (2n^2 + 3n + 2) n!$$;
d) $$K = 5 \cdot 7 + 7 \cdot 10 + 9 \cdot 13 + \dots + (2n + 3)(3n + 4)$$;
e) $$M = 1 \cdot 3 \cdot 9 + 2 \cdot 5 \cdot 11 + 3 \cdot 7 \cdot 13 + \dots + n(2n + 1)(2n + 7)$$.

**Bài 3.** Rút gọn các biểu thức sau:
a) $$N = 1^2 \cdot 3 \cdot 4 + 2^2 \cdot 4 \cdot 5 + 3^2 \cdot 5 \cdot 6 + \dots + n^2 (n + 2)(n + 3)$$;
b) $$P = \frac{5}{2} + \frac{9}{2^2} + \frac{13}{2^3} + \dots + \frac{4n + 1}{2^n}$$;
c) $$Q = 3a^1 + 5a^2 + 7a^3 + \dots + (2n + 1) a^n$$;
d) $$R = 2 \cdot 1! + 5 \cdot 2! + 10 \cdot 3! + \dots + (n^2 + 1) \cdot n!$$;
e) $$S = -1 \cdot 1! + 1 \cdot 2! + 9 \cdot 3! + \dots + (3n^2 - 7n + 3) \cdot n!$$.
