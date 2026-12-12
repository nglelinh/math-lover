---
layout: ttt_article
title: "Một số bài toán giải hệ phương trình trong kì thi tuyển sinh vào lớp 10 THPT chuyên năm học 2018 - 2019 (Tiếp theo số 190)"
slug: "12-mot-so-bai-toan-giai-he-phuong-trinh-chuyen-2018-2019"
section: "Vượt vũ môn"
author: "Nguyễn Đức Tấn"
issue: 191
month: 1
year: 2019
magazine_pages: "12–13"
lang: vi
permalink: /ttt/191/12-mot-so-bai-toan-giai-he-phuong-trinh-chuyen-2018-2019/
---

Trong bài viết này chúng tôi xin tiếp tục giới thiệu tới bạn đọc một số bài toán giải hệ phương trình trong kì thi tuyển sinh vào lớp 10 THPT chuyên năm học 2018 - 2019.

**Bài toán 6.** Giải hệ phương trình

$$
\begin{cases}
x^2 + y^3 = 1 \\
x^2 + y^5 = x^3 + y^2.
\end{cases}
$$

*(Đề thi tuyển sinh vào lớp 10 THPT chuyên, TP. Hồ Chí Minh)*

**Lời giải.** Từ hệ phương trình ban đầu ta có

$$
\begin{cases}
y^5 - y^3 = x^3 + y^2 - 1 \\
x^2 = 1 - y^3
\end{cases}
\Leftrightarrow
\begin{cases}
x^3 = (y^2 - 1)(y^3 - 1) \\
x^2 = 1 - y^3.
\end{cases}
$$

- Nếu $$x = 0$$ thì $$y = 1$$.
- Nếu $$x \ne 0$$ thì $$y \ne 1$$ ta có

$$
\begin{cases}
x = 1 - y^2 \\
x^2 = 1 - y^3.
\end{cases}
$$

Suy ra $$(1 - y^2)^2 = 1 - y^3 \Leftrightarrow (1 - y)(-2y^2 - y^3) = 0$$.

Do $$y \ne 1$$ nên ta có

$$
\left[\begin{aligned}
y &= 0 \Rightarrow x = 1 \\
y &= -2 \Rightarrow x = -3.
\end{aligned}\right.
$$

Vậy hệ phương trình có các nghiệm $$(x; y)$$ là $$(0; 1)$$, $$(1; 0)$$, $$(-3; -2)$$.

**Nhận xét.** *Biến đổi một cách khéo léo đưa về phương trình ẩn $$y$$ giúp ta tìm ra lời giải cho bài toán.*

**Bài toán 7.** Giải hệ phương trình

$$
\begin{cases}
x^2 + y^2 + 3 = 4x \\
x^3 + 12x + y^3 = 6x^2 + 9.
\end{cases}
$$

*(Đề thi tuyển sinh vào lớp 10 THPT chuyên, tỉnh Thái Nguyên)*

**Lời giải.** Từ hệ phương trình ban đầu ta có

$$
\begin{cases}
(x - 2)^2 + y^2 = 1 \\
(x - 2)^3 + y^3 = 1.
\end{cases} \quad (\text{I})
$$

Vì $$(x - 2)^2 + y^2 = 1$$ nên $$(x - 2)^2 \le 1$$ và $$y^2 \le 1$$.

Suy ra $$x - 2 \le 1$$ và $$y \le 1 \Rightarrow x \le 3$$ và $$y \le 1$$. (1)

Từ (I) suy ra $$(x - 2)^3 - (x - 2)^2 + y^3 - y^2 = 0 \Leftrightarrow (x - 2)^2(x - 3) + y^2(y - 1) = 0$$.

Kết hợp với (1) ta được

$$
0 = (x - 2)^2(x - 3) + y^2(y - 1) \le 0.
$$

Đẳng thức xảy ra khi

$$
\begin{cases}
(x - 2)^2(x - 3) = 0 \\
y^2(y - 1) = 0.
\end{cases}
$$

Giải hệ trên ta được các cặp số $$(x; y)$$ là $$(2; 0)$$, $$(2; 1)$$, $$(3; 0)$$, $$(3; 1)$$.

Thử lại ta có các cặp $$(x; y)$$ thỏa mãn bài toán là $$(2; 1)$$, $$(3; 0)$$.

Vậy hệ phương trình có các nghiệm $$(x; y)$$ là $$(2; 1)$$, $$(3; 0)$$.

**Nhận xét.** *Bài toán trên không dễ vì phải khéo léo chỉ ra $$x \le 3$$ và $$y \le 1$$, sau đó dẫn đến đẳng thức $$(x - 2)^2(x - 3) = 0$$ và $$y^2(y - 1) = 0$$.*

**Bài toán 8.** Giải hệ phương trình

$$
\begin{cases}
xy(x + y) = 2 \\
x^3 + y^3 + x^3y^3 + 7(x + 1)(y + 1) = 31.
\end{cases}
$$

*(Đề thi tuyển sinh vào lớp 10 THPT chuyên, Đại học KHTN Hà Nội)*

**Lời giải.** Từ hệ phương trình ban đầu ta có

$$
\begin{cases}
xy(x + y) = 2 \\
(x + y)^3 - 3xy(x + y) + x^3y^3 + 7(xy + x + y + 1) = 31.
\end{cases}
$$

$$
\Leftrightarrow \begin{cases}
xy(x + y) = 2 \\
(x + y)^3 + (xy)^3 + 7(xy + x + y) = 30.
\end{cases} \quad (\text{II})
$$

Đặt $$u = x + y$$, $$v = xy$$, hệ phương trình (II) trở thành

$$
\begin{cases}
uv = 2 \\
u^3 + v^3 + 7(u + v) = 30
\end{cases}
\Leftrightarrow
\begin{cases}
uv = 2 \quad (2) \\
(u + v)^3 + (u + v) - 30 = 0. \quad (3)
\end{cases}
$$

Từ (3) suy ra $$(u + v - 3)[(u + v)^2 + 3(u + v) + 10] = 0 \Leftrightarrow u + v = 3$$. (4)

Từ (2), (4) suy ra

$$
\left[\begin{aligned}
u &= 1, v = 2 \\
u &= 2, v = 1.
\end{aligned}\right.
$$

- Với $$u = 1, v = 2$$ ta được $$\begin{cases} x + y = 1 \\ xy = 2. \end{cases}$$ (hệ vô nghiệm)
- Với $$u = 2, v = 1$$ ta được $$\begin{cases} x + y = 2 \\ xy = 1 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = 1. \end{cases}$$

Vậy hệ phương trình có nghiệm $$(x; y)$$ là $$(1; 1)$$.

**Nhận xét.** *Đây là dạng bài khá quen thuộc khi ta biến đổi các phương trình của hệ ban đầu thành các biểu thức liên quan giữa tổng và tích của hai nghiệm rồi tiến hành đặt ẩn phụ.*

**Bài toán 9.** Giải hệ phương trình

$$
\begin{cases}
x^2 + 2y = xy + 2x \\
\sqrt{x + y} = xy - 2.
\end{cases}
$$

*(Đề thi tuyển sinh vào lớp 10 THPT chuyên, tỉnh Bà Rịa - Vũng Tàu)*

**Lời giải.** Từ hệ phương trình ban đầu ta có

$$
\begin{cases}
x^2 - xy + 2y - 2x = 0 \\
\sqrt{x + y} = xy - 2
\end{cases}
\Leftrightarrow
\begin{cases}
(x - y)(x - 2) = 0 \quad (5) \\
\sqrt{x + y} = xy - 2. \quad (6)
\end{cases}
$$

Từ (5) suy ra $$x = y$$ hoặc $$x = 2$$.

- Nếu $$x = y$$, thay vào (2) ta được $$\sqrt{2y} = y^2 - 2$$

$$
\Leftrightarrow \begin{cases}
y^2 \ge 2 \\
y^4 - 4y^2 - 2y + 4 = 0
\end{cases}
\Leftrightarrow \begin{cases}
y \ge \sqrt{2} \text{ hoặc } y \le -\sqrt{2} \\
(y - 2)(y^3 + 2y^2 - 2) = 0.
\end{cases}
$$

Ta có $$y \ge \sqrt{2} \Rightarrow y^3 + 2y - 2 > 0$$; $$y \le -\sqrt{2} \Rightarrow y^3 + 2y - 2 < 0$$.

Do đó $$y = 2 \Rightarrow x = 2$$.

- Nếu $$x = 2$$, thay vào (6) ta được

$$
\sqrt{2 + y} = 2y - 2 \Leftrightarrow \begin{cases}
y \ge 1 \\
4y^2 - 9y + 2 = 0
\end{cases}
\Leftrightarrow \begin{cases}
y \ge 1 \\
(y - 2)(4y - 1) = 0
\end{cases}
\Leftrightarrow y = 2.
$$

Vậy hệ phương trình có nghiệm duy nhất $$(x; y)$$ là $$(2; 2)$$.

**Nhận xét.** *Ta biến đổi phương trình thứ nhất về dạng tích để tạo ra mối liên hệ bậc nhất giữa $$x$$ và $$y$$. Đây là dạng bài quen thuộc.*

**Bài toán 10.** Giải hệ phương trình

$$
\begin{cases}
x + y - \dfrac{4}{x} - \dfrac{4}{y} = 3 \\
x + y + \dfrac{6}{x + y} = -5.
\end{cases}
$$

*(Đề thi tuyển sinh vào lớp 10 THPT chuyên, tỉnh Bình Định)*

**Lời giải.** ĐKXĐ $$x, y \ne 0$$; $$x \ne -y$$.

Từ hệ phương trình ban đầu ta có

$$
\begin{cases}
x + y - \dfrac{4(x + y)}{xy} = 3 \\
(x + y)^2 + 6 = -5(x + y)
\end{cases}
\Leftrightarrow
\begin{cases}
x + y - \dfrac{4(x + y)}{xy} = 3 \quad (7) \\
(x + y + 2)(x + y + 3) = 0. \quad (8)
\end{cases}
$$

Từ (8) suy ra $$x + y = -2$$ hoặc $$x + y = -3$$.

- Nếu $$x + y = -2$$, thay vào (7) ta được $$xy = \dfrac{8}{5}$$. Không tồn tại $$x, y$$ thỏa mãn trường hợp này.
- Nếu $$x + y = -3$$, thay vào (7) ta được $$xy = 2$$. Suy ra

$$
\left[\begin{aligned}
x &= -1, y = -2 \\
x &= -2, y = -1.
\end{aligned}\right. \quad (\text{thỏa mãn ĐKXĐ})
$$

Vậy hệ phương trình có nghiệm $$(x, y)$$ là $$(-1; -2)$$, $$(-2; -1)$$.

**Nhận xét.** *Tương tự như bài toán 4, ta biến đổi một phương trình của hệ về dạng tích, qua đó tìm được mối liên hệ bậc nhất giữa $$x$$ và $$y$$.*
