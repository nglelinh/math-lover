---
layout: ttt_article
title: "Hướng dẫn giải đề thi IMC 2019"
slug: "huong-dan-giai-de-thi-imc-2019"
issue: "202"
month: 12
year: 2019
order: 60
pages: "8"
magazine_pages: "8"
section: "Nhìn ra thế giới"
author: "Võ Quốc Bá Cẩn (Trường Archimedes Academy, Q. Cầu Giấy, Hà Nội — Sưu tầm và dịch)"
lang: vi
permalink: /ttt/202/huong-dan-giai-de-thi-imc-2019/
---

*(Đề đăng trên TTT2 số 200+201)*

Trong bài này, chúng tôi sẽ trình bày lời giải chi tiết cho một số câu hay và khó. Các câu còn lại, chúng tôi chỉ ghi đáp án.

*Đáp án của phần trắc nghiệm:*

1. A;
2. A;
3. C;
4. C;
5. B;
6. A;
7. A;
8. B;
9. 9;
10. 1;
11. $$\frac{40}{105}$$;
12. 48.

*Hướng dẫn giải chi tiết của các câu còn lại:*

**13.** Gọi $$A$$ là biểu thức đã cho.

Sử dụng bất đẳng thức $$\lvert a \rvert + \lvert b \rvert \ge \lvert a + b \rvert$$ ta có

$$\lvert x - 1 \rvert + \lvert 2019 - x \rvert \ge \lvert x - 1 + 2019 - x \rvert = 2018,$$

$$\lvert x - 2 \rvert + \lvert 2018 - x \rvert \ge \lvert x - 2 + 2018 - x \rvert = 2016,$$

$$\dots$$

$$\lvert x - 1009 \rvert + \lvert 1011 - x \rvert \ge \lvert x - 1009 + 1011 - x \rvert = 2,$$

$$\lvert x - 1010 \rvert \ge 0.$$

Cộng các bất đẳng thức trên theo vế, ta được

$$A \ge 2 + 4 + \dots + 2018 = 1019090.$$

Đẳng thức xảy ra khi và chỉ khi $$x = 1010$$.

Vậy $$A_{\min} = 1019090$$ khi $$x = 1010$$.

**14.** Gọi $$S$$ là tổng cần tính. Mỗi số hạng của $$S$$ (ngoại trừ số hạng đầu) có dạng

$$\frac{2^n - 1}{2^n} = 1 - \frac{1}{2^n} \quad \text{với } n = 1, 2, \dots, 11.$$

Do đó

$$S = 12 - \left(\frac{1}{2} + \frac{1}{2^2} + \dots + \frac{1}{2^{11}}\right).$$

Từ đây, ta cũng có

$$2S = 24 - \left(1 + \frac{1}{2} + \frac{1}{2^2} + \dots + \frac{1}{2^{10}}\right).$$

Suy ra

$$S = 2S - S = 12 - \left(1 - \frac{1}{2^{11}}\right) = 11 + \frac{1}{2^{11}} = \frac{22529}{2048}.$$

**15.** Theo đề bài, ta có

$$(a - b)x - (a + b)y = a + b, \quad \forall a, b \in \mathbb{R}.$$

Suy ra

$$a(x - y - 1) - b(x + y + 1) = 0, \quad \forall a, b \in \mathbb{R}.$$

Điều này xảy ra khi và chỉ khi

$$\begin{cases} x - y - 1 = 0 \\ x + y + 1 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 0 \\ y = -1. \end{cases}$$

Vậy $$x_0 = 0, y_0 = -1$$.

Suy ra $$x_0 + y_0 = -1$$.

**16.** Gọi $$A$$ là biểu thức đã cho.

- Nếu $$x > 0$$ thì

$$
A = \frac{2x - 3x}{\lvert 2x - 5x \rvert} = \frac{-x}{3x} = -\frac{1}{3}.
$$

- Nếu $$x < 0$$ thì

$$
A = \frac{(-2x) - 3x}{\lvert 2x - (-5x) \rvert} = \frac{-5x}{-7x} = \frac{5}{7}.
$$

Vậy giá trị nhỏ nhất của biểu thức $$A$$ là $$-\frac{1}{3}$$ đạt được khi $$x > 0$$.

**17.** Hình chữ nhật dưới đây thỏa mãn các yêu cầu của đề bài, trong đó các hình vuông màu trắng có cạnh $$a$$ đơn vị, các hình chữ nhật màu xám có kích thước $$a \times b$$ và các hình vuông màu xanh có cạnh $$b$$ đơn vị.

<figure class="ttt-figure"><img src="/public/ttt/202/figures/cont-11-fig1.svg" alt="Hình chữ nhật ghép từ 6 hình vuông trắng cạnh a, 11 hình chữ nhật xám kích thước a nhân b và 3 hình vuông xanh cạnh b"><figcaption>Cách ghép hình chữ nhật cho câu 17 với các hình vuông trắng cạnh \(a\), hình chữ nhật xám \(a \times b\) và hình vuông xanh cạnh \(b\).</figcaption></figure>

**18.** Theo giả thiết, ta có $$8x - \frac{7}{2}$$ là số nguyên.

Theo tính chất của phần nguyên, ta có

$$
(2x - 1) + (3x - 1) < [2x] + [3x] \le 2x + 3x.
$$

Suy ra

$$
5x - 2 < 8x - \frac{7}{2} \le 5x.
$$

Giải bất phương trình này, ta được $$\frac{1}{2} < x \le \frac{7}{6}$$.

Suy ra $$\frac{1}{2} < 8x - \frac{7}{2} \le \frac{35}{6}$$.

Mặt khác $$8x - \frac{7}{2}$$ là số nguyên nên ta có

$$
8x - \frac{7}{2} \in \{1,\; 2,\; 3,\; 4,\; 5\}.
$$

Suy ra

$$
x \in \left\{\frac{9}{16},\; \frac{11}{16},\; \frac{13}{16},\; \frac{15}{16},\; \frac{17}{16}\right\}.
$$

Bằng phép thử trực tiếp, ta tìm được các giá trị $$x$$ thỏa mãn yêu cầu là $$x = \frac{13}{16}$$ và $$x = \frac{17}{16}$$.

> **Cách đặt mua tạp chí năm 2020:**
>
> - **Đặt tại bưu điện của VNPT:** Tạp chí Toán Tuổi thơ 1: **C169**; Tạp chí Toán Tuổi thơ 2: **C169.1**; Tổng tập Toán Tuổi thơ 1 năm 2018: **C169.2**; Tổng tập Toán Tuổi thơ 2 năm 2018: **C169.3**; Tổng tập Toán Tuổi thơ 1 năm 2017: **C169.4**; Tổng tập Toán Tuổi thơ 2 năm 2017: **C169.5**.
> - **Các tập thể nhà trường** có thể đặt qua Phòng GD và ĐT hoặc Sở GD và ĐT. Thông tin chi tiết liên hệ qua số máy 0912268725 (gặp chị Trịnh Thị Tuyết Trang).
