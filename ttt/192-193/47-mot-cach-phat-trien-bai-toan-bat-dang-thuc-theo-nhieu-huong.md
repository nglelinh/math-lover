---
layout: ttt_article
title: "Một cách phát triển bài toán bất đẳng thức theo nhiều hướng"
issue: "192-193"
section: "Dành cho các nhà toán học nhỏ"
author: "Đinh Văn Thư (GV. CĐSP Thái Bình, TP. Thái Bình, Thái Bình)"
pages: "47-48"
order: 470
---

Việc tìm tòi, phát triển một bài toán theo các hướng khác nhau sẽ giúp ta tìm ra các bài toán mới đầy thú vị. Bài viết này chúng tôi xin giới thiệu các hướng khai thác cho một bài toán bất đẳng thức.

**Bài toán 1.** Cho các số thực dương $$a, b, c$$. Chứng minh rằng

$$
\frac{a^3}{b^2} + \frac{b^3}{c^2} + \frac{c^3}{a^2} \ge a + b + c.
$$

**Lời giải.** Áp dụng bất đẳng thức AM - GM ta có

$$
\frac{a^3}{b^2} + b + b \ge 3\sqrt[3]{\frac{a^3}{b^2} \cdot b \cdot b} = 3a. \quad (1)
$$

$$
\frac{b^3}{c^2} + c + c \ge 3\sqrt[3]{\frac{b^3}{c^2} \cdot c \cdot c} = 3b. \quad (2)
$$

$$
\frac{c^3}{a^2} + a + a \ge 3\sqrt[3]{\frac{c^3}{a^2} \cdot a \cdot a} = 3c. \quad (3)
$$

Từ (1), (2), (3) suy ra

$$
\frac{a^3}{b^2} + \frac{b^3}{c^2} + \frac{c^3}{a^2} \ge a + b + c.
$$

Đẳng thức xảy ra khi $$a = b = c$$.

**Nhận xét.** *Từ lời giải trên ta thấy khi lấy nghịch đảo các số hạng thì kết quả vẫn đúng:*

$$
\frac{a^2}{b^3} + \frac{1}{a} + \frac{1}{a} \ge 3\sqrt[3]{\frac{a^2}{b^3} \cdot \frac{1}{a} \cdot \frac{1}{a}} = \frac{3}{b}. \quad (4)
$$

$$
\frac{b^2}{c^3} + \frac{1}{b} + \frac{1}{b} \ge 3\sqrt[3]{\frac{b^2}{c^3} \cdot \frac{1}{b} \cdot \frac{1}{b}} = \frac{3}{c}. \quad (5)
$$

$$
\frac{c^2}{a^3} + \frac{1}{c} + \frac{1}{c} \ge 3\sqrt[3]{\frac{c^2}{a^3} \cdot \frac{1}{c} \cdot \frac{1}{c}} = \frac{3}{a}. \quad (6)
$$

Từ (4), (5), (6) suy ra

$$
\frac{a^2}{b^3} + \frac{b^2}{c^3} + \frac{c^2}{a^3} \ge \frac{1}{a} + \frac{1}{b} + \frac{1}{c}.
$$

Đẳng thức xảy ra khi $$a = b = c$$.

*Từ đó ta có bài toán sau*

**Bài toán 2.** Cho các số thực dương $$a, b, c$$. Chứng minh rằng

$$
\frac{a^2}{b^3} + \frac{b^2}{c^3} + \frac{c^2}{a^3} \ge \frac{1}{a} + \frac{1}{b} + \frac{1}{c}.
$$

**Nhận xét.** *Với cách giải tương tự như trên ta có thể đưa ra các dạng biểu thức khác nhau ở vế trái để có những bài toán mới.*

Áp dụng bất đẳng thức AM - GM:

$$
\frac{a^2}{b} + b \ge 2\sqrt{\frac{a^2}{b} \cdot b} = 2a. \quad (1)
$$

$$
\frac{b^2}{c} + c \ge 2\sqrt{\frac{b^2}{c} \cdot c} = 2b. \quad (2)
$$

$$
\frac{c^2}{a} + a \ge 2\sqrt{\frac{c^2}{a} \cdot a} = 2c. \quad (3)
$$

Từ (1), (2), (3) suy ra

$$
\frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a} \ge a + b + c.
$$

*Từ đó ta có bài toán sau*

**Bài toán 3.** Cho các số thực dương $$a, b, c$$. Chứng minh rằng

$$
\frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a} \ge a + b + c.
$$

*Tương tự như phát triển từ bài toán 1 sang bài toán 2, từ bài toán 3 ta có:*

**Bài toán 4.** Cho các số thực dương $$a, b, c$$. Chứng minh rằng

$$
\frac{b}{a^2} + \frac{c}{b^2} + \frac{a}{c^2} \ge \frac{1}{a} + \frac{1}{b} + \frac{1}{c}.
$$

*Một câu hỏi đặt ra là khi ta nâng bậc của tử số và mẫu số của bài toán 1 thêm một đơn vị thì sẽ có bất đẳng thức nào? Khi đó vế trái của bất đẳng thức sẽ là*

$$
\frac{a^4}{b^3} + \frac{b^4}{c^3} + \frac{c^4}{a^3}.
$$

*Những cố gắng sử dụng bất đẳng thức AM - GM cho 2 số dương không cho chúng ta những kết quả đẹp nữa. Nghĩ tới bất đẳng thức AM - GM cho 3 số dương ta có*

$$
\frac{a^4}{b^3} + a + a \ge 3\sqrt[3]{\frac{a^4}{b^3} \cdot a \cdot a} = 3\frac{a^2}{b}. \quad (1)
$$

$$
\frac{b^4}{c^3} + b + b \ge 3\sqrt[3]{\frac{b^4}{c^3} \cdot b \cdot b} = 3\frac{b^2}{c}. \quad (2)
$$

$$
\frac{c^4}{a^3} + c + c \ge 3\sqrt[3]{\frac{c^4}{a^3} \cdot c \cdot c} = 3\frac{c^2}{a}. \quad (3)
$$

Từ (1), (2), (3) suy ra

$$
\frac{a^4}{b^3} + \frac{b^4}{c^3} + \frac{c^4}{a^3} + 2(a + b + c) \ge 3\left(\frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a}\right). \quad (4)
$$

Từ bài toán 3:

$$
\frac{a^2}{b} + \frac{b^2}{c} + \frac{c^2}{a} \ge a + b + c. \quad (5)
$$

Từ (4) và (5) suy ra

$$
\frac{a^4}{b^3} + \frac{b^4}{c^3} + \frac{c^4}{a^3} \ge a + b + c.
$$

Đẳng thức xảy ra khi $$a = b = c$$.

*Do đó ta có bài toán sau*

**Bài toán 5.** Cho các số thực dương $$a, b, c$$. Chứng minh rằng

$$
\frac{a^4}{b^3} + \frac{b^4}{c^3} + \frac{c^4}{a^3} \ge a + b + c.
$$

*Ta thấy các bài toán trên các phân số đều có bậc của tử lớn hơn bậc của mẫu đúng 1 đơn vị. Điều gì xảy ra khi số bậc chênh lệch là 2?*

Chẳng hạn xét vế trái là: $$\frac{a^3}{b} + \frac{b^3}{c} + \frac{c^3}{a}$$.

Áp dụng bất đẳng thức AM - GM ta có:

$$
\frac{a^3}{b} + \frac{a^3}{b} + b^2 \ge 3\sqrt[3]{\frac{a^3 \cdot a^3 \cdot b^2}{b^2}} = 3a^2. \quad (1)
$$

$$
\frac{b^3}{c} + \frac{b^3}{c} + c^2 \ge 3\sqrt[3]{\frac{b^3 \cdot b^3 \cdot c^2}{c^2}} = 3b^2. \quad (2)
$$

$$
\frac{c^3}{a} + \frac{c^3}{a} + a^2 \ge 3\sqrt[3]{\frac{c^3 \cdot c^3 \cdot a^2}{a^2}} = 3c^2. \quad (3)
$$

Từ (1), (2), (3) suy ra

$$
\frac{a^3}{b} + \frac{b^3}{c} + \frac{c^3}{a} \ge a^2 + b^2 + c^2.
$$

Đẳng thức xảy ra khi $$a = b = c$$.

*Từ đó ta có bài toán sau*

**Bài toán 6.** Cho các số thực dương $$a, b, c$$. Chứng minh rằng

$$
\frac{a^3}{b} + \frac{b^3}{c} + \frac{c^3}{a} \ge a^2 + b^2 + c^2.
$$

Ta lại xét vế trái là: $$\frac{a^4}{b^2} + \frac{b^4}{c^2} + \frac{c^4}{a^2}$$.

Áp dụng bất đẳng thức AM - GM ta có:

$$
\frac{a^4}{b^2} + b^2 \ge 2\sqrt{\frac{a^4}{b^2} \cdot b^2} = 2a^2. \quad (1)
$$

$$
\frac{b^4}{c^2} + c^2 \ge 2\sqrt{\frac{b^4}{c^2} \cdot c^2} = 2b^2. \quad (2)
$$

$$
\frac{c^4}{a^2} + a^2 \ge 2\sqrt{\frac{c^4}{a^2} \cdot a^2} = 2c^2. \quad (3)
$$

Từ (1), (2), (3) suy ra

$$
\frac{a^4}{b^2} + \frac{b^4}{c^2} + \frac{c^4}{a^2} \ge a^2 + b^2 + c^2.
$$

Đẳng thức xảy ra khi $$a = b = c$$.

*Từ đó ta có bài toán sau*

**Bài toán 7.** Cho các số thực dương $$a, b, c$$. Chứng minh rằng:

$$
\frac{a^4}{b^2} + \frac{b^4}{c^2} + \frac{c^4}{a^2} \ge a^2 + b^2 + c^2.
$$

*(Xem tiếp trang 16)*
