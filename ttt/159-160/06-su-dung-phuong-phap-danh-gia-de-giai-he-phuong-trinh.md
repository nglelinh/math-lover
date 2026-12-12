---
layout: ttt_article
title: "Sử dụng phương pháp đánh giá để giải hệ phương trình"
slug: "06-su-dung-phuong-phap-danh-gia-de-giai-he-phuong-trinh"
section: "Học ra sao? Giải toán thế nào?"
author: "Lê Đức Thuận, Cao Văn Dũng (GV. trường THPT chuyên Hà Nội - Amsterdam)"
issue: "159-160"
month: "05+06"
year: 2016
magazine_pages: "6–7"
lang: vi
permalink: /ttt/159-160/06-su-dung-phuong-phap-danh-gia-de-giai-he-phuong-trinh/
---

*Hệ phương trình là một dạng toán thường gặp trong các kì thi chọn học sinh giỏi, thi tuyển sinh vào THPT. Có nhiều cách để giải hệ phương trình khác nhau, trong bài viết này, chúng tôi xin đưa ra một vài kiểu đánh giá để giải một số hệ phương trình.*

**Ví dụ 1.** Giải hệ phương trình

$$
\begin{cases}
xy + \sqrt{2(x^4 + y^4)} = 3 & (1) \\
x^5y + xy^5 = 2 & (2)
\end{cases}
$$

**Lời giải.** Từ $$(2)$$ ta có

$$
0 < 2 = x^5y + xy^5 = xy(x^4 + y^4) \Rightarrow xy > 0 \quad \text{và} \quad x^4 + y^4 = \dfrac{2}{xy}. \quad (3)
$$

Thay $$(3)$$ vào $$(1)$$ ta được $$xy + \dfrac{2}{\sqrt{xy}} = 3$$.

Theo bất đẳng thức AM–GM, ta có

$$
3 = xy + \dfrac{2}{\sqrt{xy}} = xy + \dfrac{1}{\sqrt{xy}} + \dfrac{1}{\sqrt{xy}} \ge 3\sqrt[3]{xy \cdot \dfrac{1}{\sqrt{xy}} \cdot \dfrac{1}{\sqrt{xy}}} = 3.
$$

Từ đó hệ phương trình đã cho tương đương với

$$
\begin{cases}
xy = \dfrac{1}{\sqrt{xy}} = \dfrac{1}{\sqrt{xy}} \\
x^4 + y^4 = 2
\end{cases} \Leftrightarrow x = y = \pm 1.
$$

**Nhận xét.** *Học sinh có thể đặt $$\begin{cases} a = xy \\ b = \sqrt{x^4 + y^4} \end{cases}$$ để đưa hệ phương trình đã cho về dạng $$\begin{cases} a + b\sqrt{2} = 3 \\ ab^2 = 2 \end{cases}$$ nhưng lời giải sẽ dài và phức tạp.*

**Ví dụ 2.** Giải hệ phương trình

$$
\begin{cases}
\sqrt{5 - x^2} + \sqrt{5 - \dfrac{1}{x^2}} = 3 + y^2 & (1) \\
x + \dfrac{1}{x} = 4 - 2y & (2).
\end{cases}
$$

**Lời giải.** ĐKXĐ $$\dfrac{1}{\sqrt{5}} \le \lvert x \rvert \le \sqrt{5}$$.

Cộng theo vế hai phương trình của hệ ta được:

$$
\sqrt{5 - x^2} + \sqrt{5 - \dfrac{1}{x^2}} + \left(x + \dfrac{1}{x}\right) = y^2 - 2y + 7. \quad (3)
$$

Theo bất đẳng thức Bunhiacốpxki, ta có

$$
\left[\sqrt{5 - x^2} + \sqrt{5 - \dfrac{1}{x^2}} + \left(x + \dfrac{1}{x}\right)\right]^2 \le (1 + 1 + 1)\left[(5 - x^2) + \left(5 - \dfrac{1}{x^2}\right) + \left(x + \dfrac{1}{x}\right)^2\right] = 36.
$$

Mặt khác $$y^2 - 2y + 7 = (y - 1)^2 + 6 \ge 6$$.

Vậy hệ phương trình đã cho tương đương với

$$
\begin{cases}
\sqrt{5 - x^2} = \sqrt{5 - \dfrac{1}{x^2}} = x + \dfrac{1}{x} \\
y^2 - 2y + 7 = 6
\end{cases} \Leftrightarrow x = y = 1.
$$

**Nhận xét.** *Học sinh có thể giải bằng cách bình phương hai vế của phương trình $$(1)$$ rồi lấy phương trình $$(2)$$ thế vào nhưng lời giải sẽ dài và phức tạp.*

**Ví dụ 3.** Giải hệ phương trình

$$
\begin{cases}
3x^3y - 2x^3 = -8 \\
xy^3 + 2x = -6.
\end{cases}
$$

**Lời giải.**

- **TH 1:** $$x = 0$$, thay vào hệ phương trình đã cho thì không tồn tại $$y$$ thỏa mãn.
- **TH 2:** $$x \ne 0$$, chia cả hai vế của hai phương trình của hệ đã cho lần lượt cho $$x^3$$ và $$x$$ ta được

$$
\begin{cases}
3y - 2 = \left(-\dfrac{2}{x}\right)^3 \\
y^3 + 2 = 3\left(-\dfrac{2}{x}\right).
\end{cases}
$$

Cộng theo vế của hai phương trình trên, ta được

$$
y^3 + 3y = \left(-\dfrac{2}{x}\right)^3 + 3\left(-\dfrac{2}{x}\right).
$$

Xét hàm số $$f(z) = z^3 + 3z$$.

Với $$a > b$$ thì $$f(a) - f(b) = (a^3 + 3a) - (b^3 + 3b) = (a^3 - b^3) + 3(a - b) = (a - b)(a^2 + ab + b^2 + 3) > 0$$.

Suy ra nếu $$f(a) = f(b)$$ thì $$a = b$$.

Từ đó $$f(y) = f\left(-\dfrac{2}{x}\right) \Rightarrow y = -\dfrac{2}{x}$$.

Ta có $$x^3\left(-\dfrac{6}{x} - 2\right) = -8 \Leftrightarrow x^3 + 3x^2 - 4 = 0$$

$$
\Leftrightarrow \left[\begin{aligned}
&x = -2 \Rightarrow y = 1 \\
&x = 1 \Rightarrow y = -2.
\end{aligned}\right.
$$

**Ví dụ 4.** Giải hệ phương trình

$$
\begin{cases}
y = -x^3 + 3x + 3 \\
x = 2y^3 + 6y^2 - 6.
\end{cases}
$$

**Lời giải.** Biến đổi hệ phương trình đã cho về dạng

$$
\begin{cases}
y - 1 = -(x - 2)(x + 1)^2 & (1) \\
x - 2 = 2(y - 1)(y + 1)^2 & (2).
\end{cases}
$$

- **TH1.** Xét $$x > 2$$, từ $$(1)$$ suy ra $$y < 1$$, từ $$(2)$$ suy ra $$x \le 2$$ (vô lí).
- **TH2.** Xét $$x < 2$$, từ $$(1)$$ suy ra $$y \ge 1$$, từ $$(2)$$ suy ra $$x \ge 2$$ (vô lí).
- **TH3.** Xét $$x = 2$$, từ $$(1)$$ suy ra $$y = 1$$, thay vào $$(2)$$ thỏa mãn.

Vậy hệ phương trình có nghiệm duy nhất là $$(x;\; y) = (2;\; 1)$$.

**Nhận xét.** *Để tìm được lời giải bài toán này cần nhẩm được nghiệm $$(x;\; y) = (2;\; 1)$$.*

**Ví dụ 5.** Giải hệ phương trình

$$
\begin{cases}
x^3 + 9y^2 = 17 & (1) \\
x^2 + 3xy + 9y^2 - 9y = 0 & (2)
\end{cases}
$$

**Lời giải.** Phương trình $$(2)$$ là phương trình bậc hai ẩn $$x$$ có nghiệm khi

$$
\Delta_x = 9y^2 - 36y^2 + 36y \ge 0 \Leftrightarrow 0 \le y \le \dfrac{4}{3}.
$$

Phương trình $$(2)$$ là phương trình bậc hai ẩn $$y$$ có nghiệm khi

$$
\Delta_y = -27x^2 - 54x + 81 \ge 0 \Leftrightarrow -3 \le x \le 1.
$$

Do đó $$x^3 + 9y^2 \le 1 + 9 \cdot \dfrac{16}{9} = 17$$.

Dấu bằng xảy ra khi $$x = 1;\; y = \dfrac{4}{3}$$.

Vậy hệ phương trình đã cho có nghiệm duy nhất $$(x;\; y) = \left(1;\; \dfrac{4}{3}\right)$$.

**Ví dụ 6.** Giải hệ phương trình

$$
\begin{cases}
\dfrac{1}{1 + x^2} + \dfrac{1}{1 + y^2} = \dfrac{2}{1 + xy} & (1) \\
\sqrt{x(1 - x)} + \sqrt{y(1 - y)} = 1 & (2).
\end{cases}
$$

**Lời giải.** ĐKXĐ $$\begin{cases} 0 \le x \le 1 \\ 0 \le y \le 1 \end{cases}$$.

- **Bổ đề.** Với $$a, b$$ là các số thực dương thuộc $$[0;\; 1]$$ thì $$\dfrac{1}{1 + a^2} + \dfrac{1}{1 + b^2} \le \dfrac{2}{1 + ab}$$.

Thật vậy, bất đẳng thức tương đương với

$$
\dfrac{1}{1 + a^2} + \dfrac{1}{1 + b^2} - \dfrac{2}{1 + ab} \le 0 \Leftrightarrow \dfrac{(a - b)^2(ab - 1)}{(1 + a^2)(1 + b^2)(1 + ab)} \le 0
$$

(luôn đúng với $$a, b \in [0;\; 1]$$). Đẳng thức xảy ra khi $$a = b$$. Vậy bổ đề được chứng minh.

Từ $$(1)$$ và bổ đề ta có $$x = y$$, thay vào $$(2)$$ ta được

$$
2\sqrt{x(1 - x)} = 1 \Leftrightarrow x = \dfrac{1}{2} \Rightarrow y = \dfrac{1}{2}.
$$

Vậy hệ phương trình đã cho có nghiệm duy nhất $$(x;\; y) = \left(\dfrac{1}{2};\; \dfrac{1}{2}\right)$$.

## Bài tập tự luyện

**Bài toán.** Giải các hệ phương trình sau

a)

$$
\begin{cases}
x^3 - 6x^2 + 12x - 7 = y \\
-x^3 + 9x^2 - 19x + 11 = y^3;
\end{cases}
$$

b)

$$
\begin{cases}
x + y + z = 2016 \\
x^2 + y^2 + z^2 = 2016^2 \\
x^3 + y^3 + z^3 = 2016^3;
\end{cases}
$$

c)

$$
\begin{cases}
x^5 + xy^4 = y^{10} + y^6 \\
\sqrt{4x + 5} + \sqrt{y^2 + 8} = 6;
\end{cases}
$$

d)

$$
\begin{cases}
2y^3 + y + 2x\sqrt{1 - x} = 3\sqrt{1 - x} \\
\sqrt{2y^2 + 1} + y = 4 + \sqrt{x + 4}.
\end{cases}
$$
