---
layout: ttt_article
title: "Một số bài toán giải hệ phương trình trong kì thi tuyển sinh vào lớp 10 THPT chuyên năm học 2018-2019"
slug: "12-mot-so-bai-toan-giai-he-phuong-trinh-tuyen-sinh-lop-10-chuyen-2018-2019"
section: "Vượt vũ môn"
author: "Nguyễn Đức Tấn"
issue: 190
month: 12
year: 2018
magazine_pages: "12-13"
lang: vi
permalink: /ttt/190/12-mot-so-bai-toan-giai-he-phuong-trinh-tuyen-sinh-lop-10-chuyen-2018-2019/
---

Bài viết này chúng tôi xin được giới thiệu với bạn đọc một số bài toán giải hệ phương trình trong kì thi tuyển sinh vào lớp 10 chuyên toán năm học 2018-2019.

**Bài toán 1.** Giải hệ phương trình

$$
\begin{cases}
(x + y)^2 - 3(x + y) = -2 \\
x^2 - x + y = 0.
\end{cases}
$$

*(Đề thi tuyển sinh vào lớp 10 THPT chuyên, tỉnh Tây Ninh)*

**Lời giải.** Từ hệ phương trình ban đầu ta có

$$
\begin{aligned}
&\begin{cases}
(x + y)^2 - 2(x + y) - (x + y) + 2 = 0 \\
x^2 - x + y = 0
\end{cases} \\
\Leftrightarrow\ &\begin{cases}
(x + y - 2)(x + y - 1) = 0 \quad (1) \\
x^2 - x + y = 0. \quad (2)
\end{cases}
\end{aligned}
$$

Từ $$(1)$$ suy ra

$$
\left[\begin{aligned}
x + y - 2 = 0 &\Leftrightarrow y = 2 - x \\
x + y - 1 = 0 &\Leftrightarrow y = 1 - x.
\end{aligned}\right.
$$

- Nếu $$y = 2 - x$$, thay vào $$(2)$$ ta được $$(x - 1)^2 + 1 = 0$$, không có giá trị nào thỏa mãn.
- Nếu $$y = 1 - x$$, thay vào $$(2)$$ ta được $$x = 1$$. Suy ra $$y = 0$$.

Vậy hệ phương trình có nghiệm $$(x; y) = (1; 0)$$.

**Nhận xét.** *Trong bài toán này ta đã phân tích vế trái phương trình thứ nhất của hệ thành nhân tử để dẫn tới các trường hợp tìm nghiệm.*

**Bài toán 2.** Giải hệ phương trình

$$
\begin{cases}
x^2 + y^2 + x + y = 18 \\
xy(x + 1)(y + 1) = 72.
\end{cases}
$$

*(Đề thi tuyển sinh vào lớp 10 THPT chuyên, tỉnh Lâm Đồng)*

**Lời giải.** Hệ phương trình tương đương với

$$
\begin{cases}
x(x + 1) + y(y + 1) = 18 \\
x(x + 1)y(y + 1) = 72.
\end{cases} \quad (\text{I})
$$

Đặt

$$
\begin{cases}
x(x + 1) = u \\
y(y + 1) = v.
\end{cases}
$$

Hệ phương trình $$(\text{I})$$ trở thành

$$
\begin{cases}
u + v = 18 \\
uv = 72.
\end{cases}
$$

Theo định lí Vi-ét đảo, $$u$$ và $$v$$ là hai nghiệm của phương trình

$$
t^2 - 18t + 72 = 0 \Leftrightarrow t = 6 \text{ hoặc } t = 12.
$$

Ta có các trường hợp sau:

- **TH1.** $$\begin{cases} u = 6 \\ v = 12 \end{cases} \Leftrightarrow \begin{cases} x(x + 1) = 6 \\ y(y + 1) = 12. \end{cases}$$

Giải hệ ta được $$(x; y)$$ là $$(2; 3)$$, $$(2; -4)$$, $$(-3; 3)$$, $$(-3; -4)$$.

- **TH2.** $$\begin{cases} u = 12 \\ v = 6 \end{cases} \Leftrightarrow \begin{cases} x(x + 1) = 12 \\ y(y + 1) = 6. \end{cases}$$

Giải hệ ta được $$(x; y)$$ là $$(3; 2)$$, $$(3; -3)$$, $$(-4; 2)$$, $$(-4; -3)$$.

Vậy hệ phương trình có các nghiệm $$(x; y)$$ là $$(2; 3)$$, $$(3; 2)$$, $$(2; -4)$$, $$(-4; 2)$$, $$(-3; 3)$$, $$(3; -3)$$, $$(-3; -4)$$, $$(-4; -3)$$.

**Nhận xét.** *Đây là hệ phương trình đối xứng loại I nên ta dễ dàng đặt ẩn phụ để tìm ra lời giải của bài toán.*

**Bài toán 3.** Giải hệ phương trình

$$
\begin{cases}
x + \dfrac{1}{x} + y - \dfrac{1}{y} = 3 \\[8pt]
x^2 + \dfrac{1}{x^2} + y^2 + \dfrac{1}{y^2} = 5.
\end{cases}
$$

*(Đề thi tuyển sinh vào lớp 10 THPT chuyên, Đại học Vinh, tỉnh Nghệ An)*

**Lời giải.** Đặt $$u = x + \dfrac{1}{x}$$ và $$v = y - \dfrac{1}{y}$$.

Khi đó hệ phương trình đã cho trở thành

$$
\begin{cases}
u + v = 3 \\
u^2 + v^2 = 5
\end{cases} \Leftrightarrow \begin{cases}
u + v = 3 \\
uv = 2.
\end{cases} \quad (\text{II})
$$

Giải hệ $$(\text{II})$$ ta được hai trường hợp sau:

- **TH1.**

$$
\begin{cases}
u = 1 \\
v = 2
\end{cases} \Leftrightarrow \begin{cases}
x + \dfrac{1}{x} = 1 \\[8pt]
y - \dfrac{1}{y} = 2.
\end{cases} \quad (\text{Hệ vô nghiệm})
$$

- **TH2.**

$$
\begin{cases}
u = 2 \\
v = 1
\end{cases} \Leftrightarrow \begin{cases}
x + \dfrac{1}{x} = 2 \\[8pt]
y - \dfrac{1}{y} = 1
\end{cases} \Leftrightarrow \begin{cases}
x = 1 \\[6pt]
y = \dfrac{1 \pm \sqrt{5}}{2}.
\end{cases}
$$

Vậy hệ phương trình có các nghiệm $$(x, y)$$ là $$\left(1; \dfrac{1 + \sqrt{5}}{2}\right)$$, $$\left(1; \dfrac{1 - \sqrt{5}}{2}\right)$$.

**Bài toán 4.** Giải hệ phương trình

$$
\begin{cases}
(2x - y)(x^2 + y^2) + 2x^2 + 6x = xy + 3y \quad (1) \\
\sqrt{3(x^2 + y) + 7} + \sqrt{5x^2 + 5y + 14} = 4 - 2x - x^2. \quad (2)
\end{cases}
$$

*(Đề thi tuyển sinh vào lớp 10 THPT chuyên, tỉnh Đắk Lắk)*

**Lời giải.** Phương trình $$(1)$$ tương đương với

$$
\begin{aligned}
&(2x - y)(x^2 + y^2) + 2x(x + 3) - y(x + 3) = 0 \\
&\Leftrightarrow (2x - y)(x^2 + y^2 + x + 3) = 0 \\
&\Leftrightarrow (2x - y)\left[\left(x + \dfrac{1}{2}\right)^2 + y^2 + \dfrac{11}{4}\right] = 0 \\
&\Leftrightarrow 2x - y = 0 \Leftrightarrow y = 2x.
\end{aligned}
$$

Thay $$y = 2x$$ vào phương trình $$(2)$$ ta được

$$
\sqrt{3(x^2 + 2x) + 7} + \sqrt{5x^2 + 10x + 14} = 4 - 2x - x^2.
$$

Ta có

$$
\begin{aligned}
\sqrt{3(x^2 + 2x) + 7} + \sqrt{5x^2 + 10x + 14}
&= \sqrt{3(x + 1)^2 + 4} + \sqrt{5(x + 1)^2 + 9} \\
&\ge \sqrt{4} + \sqrt{9} = 5. \quad (3)
\end{aligned}
$$

Mặt khác $$4 - 2x - x^2 = 5 - (x + 1)^2 \le 5$$. $$(4)$$

Từ $$(3)$$, $$(4)$$ suy ra

$$
\sqrt{3(x^2 + 2x) + 7} + \sqrt{5x^2 + 10x + 14} \ge 4 - 2x - x^2.
$$

Đẳng thức xảy ra khi $$x + 1 = 0 \Leftrightarrow x = -1 \Rightarrow y = -2$$.

Vậy hệ phương trình có nghiệm $$(x; y) = (-1; -2)$$.

**Nhận xét.** *Từ phương trình $$(1)$$ ta chuyển các hạng tử sang vế trái và phân tích vế trái thành nhân tử, từ đó tìm được mối liên hệ bậc nhất giữa $$x$$ và $$y$$.*

**Bài toán 5.** Giải hệ phương trình

$$
\begin{cases}
8x^3 + \dfrac{27}{y^3} = 18 \\[8pt]
\dfrac{4x^2}{y} + \dfrac{6x}{y^2} = 1.
\end{cases}
$$

*(Đề thi tuyển sinh vào lớp 10 THPT chuyên, tỉnh Quảng Nam)*

**Lời giải.** ĐKXĐ $$y \neq 0$$. Đặt $$u = 2x$$, $$v = \dfrac{3}{y}$$.

Hệ phương trình đã cho trở thành

$$
\begin{aligned}
&\begin{cases}
u^3 + v^3 = 18 \\
\dfrac{1}{3}uv(u + v) = 1
\end{cases} \Leftrightarrow \begin{cases}
u^3 + v^3 + 3uv(u + v) = 27 \\
uv(u + v) = 3
\end{cases} \\
&\Leftrightarrow \begin{cases}
(u + v)^3 = 27 \\
uv(u + v) = 3
\end{cases} \Leftrightarrow \begin{cases}
u + v = 3 \\
uv = 1.
\end{cases}
\end{aligned}
$$

Theo định lí Vi-ét đảo $$u$$ và $$v$$ là hai nghiệm của phương trình

$$
t^2 - 3t + 1 = 0 \Leftrightarrow t = \dfrac{3 \pm \sqrt{5}}{2}.
$$

Ta có các trường hợp sau:

- **TH1.**

$$
\begin{cases}
u = \dfrac{3 + \sqrt{5}}{2} \\[8pt]
v = \dfrac{3 - \sqrt{5}}{2}
\end{cases} \Leftrightarrow \begin{cases}
x = \dfrac{3 + \sqrt{5}}{4} \\[8pt]
y = \dfrac{3(3 + \sqrt{5})}{2}.
\end{cases}
$$

- **TH2.**

$$
\begin{cases}
u = \dfrac{3 - \sqrt{5}}{2} \\[8pt]
v = \dfrac{3 + \sqrt{5}}{2}
\end{cases} \Leftrightarrow \begin{cases}
x = \dfrac{3 - \sqrt{5}}{4} \\[8pt]
y = \dfrac{3(3 - \sqrt{5})}{2}.
\end{cases}
$$

Vậy hệ phương trình đã cho có các nghiệm $$(x; y)$$ là $$\left(\dfrac{3 + \sqrt{5}}{4}; \dfrac{3(3 + \sqrt{5})}{2}\right)$$, $$\left(\dfrac{3 - \sqrt{5}}{4}; \dfrac{3(3 - \sqrt{5})}{2}\right)$$.

**Nhận xét.** *Trong bài toán này ta đã đặt ẩn phụ để đưa hệ phương trình đã cho về hệ phương trình đối xứng loại I quen thuộc.*

*(Kì sau đăng tiếp)*

<p class="ttt-author">NGUYỄN ĐỨC TẤN</p>
