---
layout: ttt_article
title: "Một dạng toán sử dụng điều kiện có nghiệm của phương trình bậc hai"
slug: mot-dang-toan-su-dung-dieu-kien-co-nghiem-cua-phuong-trinh-bac-hai
section: "Chuyên đề"
author: "TS. Lê Thống Nhất và Nhà giáo Nguyễn Đức Tấn"
issue: "188-189"
month: 11
year: 2018
pages: "54–55"
magazine_pages: "54–55"
order: 540
lang: vi
permalink: /ttt/188-189/mot-dang-toan-su-dung-dieu-kien-co-nghiem-cua-phuong-trinh-bac-hai/
---

*TS. LÊ THỐNG NHẤT và Nhà giáo NGUYỄN ĐỨC TẤN*

*Điều kiện có nghiệm thực của phương trình bậc hai $$ax^2 + bx + c = 0 \ (a \ne 0)$$ là $$\Delta = b^2 - 4ac \ge 0$$. Ý nghĩa của điều kiện này không chỉ để đặt điều kiện cho phương trình bậc hai có nghiệm mà còn được sử dụng trong những dạng toán liên quan đến tìm giá trị lớn nhất, giá trị nhỏ nhất.*

**Bài toán 1.** Cho các số thực $$x, y$$ thỏa mãn $$x^2 + y^2 = xy - x + 2y$$. $$(1)$$ Chứng minh rằng

$$
\frac{-2\sqrt{3}}{3} \le x \le \frac{2\sqrt{3}}{3}.
$$

*Phân tích.* Chúng ta cần dẫn đến bất đẳng thức đánh giá ẩn $$x$$. Bởi vậy viết hệ thức $$(1)$$ đã cho thành phương trình bậc hai ẩn $$y$$, lúc này biệt thức $$\Delta$$ chỉ chứa $$x$$, và ta sử dụng điều kiện $$\Delta \ge 0$$ để suy ra điều kiện của $$x$$.

**Lời giải.** Phương trình $$(1)$$ tương đương với

$$
y^2 - (x + 2)y + x^2 + x = 0. \quad (2)
$$

Phương trình $$(2)$$ có nghiệm khi và chỉ khi

$$
\Delta = (x + 2)^2 - 4(x^2 + x) \ge 0 \Leftrightarrow x^2 \le \frac{4}{3}
$$

$$
\Leftrightarrow \frac{-2\sqrt{3}}{3} \le x \le \frac{2\sqrt{3}}{3}.
$$

**Nhận xét.** Đổi vai trò của $$x$$ và $$y$$ ta cũng có $$\frac{-2\sqrt{3}}{3} \le y \le \frac{2\sqrt{3}}{3}$$. Hơn nữa từ điều vừa chứng minh, $$x$$ và $$y$$ chỉ có thể nhận các giá trị nguyên là $$0; 1; -1$$. Như vậy ta có ngay lời giải cho bài toán sau:

"Tìm các số nguyên $$x, y$$ thỏa mãn $$x^2 + y^2 = xy - x + 2y$$".

**Bài toán 2.** Tìm giá trị lớn nhất và nhỏ nhất của biểu thức

$$
y = \frac{x + 1}{x^2 + x + 1}. \quad (1)
$$

*Phân tích.* Ta đưa $$(1)$$ về dạng phương trình bậc hai ẩn $$x$$, qua đó đánh giá $$y$$ thông qua điều kiện có nghiệm của phương trình bậc hai này.

**Lời giải.** Ta có $$x^2 + x + 1 > 0 \ \forall x$$ vì vậy phương trình $$(1)$$ tương đương với

$$
yx^2 + (y - 1)x + y - 1 = 0. \quad (2)
$$

- Nếu $$y = 0$$ thì $$(2)$$ có nghiệm $$x = -1$$.
- Nếu $$y \ne 0$$, phương trình $$(2)$$ có nghiệm khi và chỉ khi

$$
\Delta = (y - 1)^2 - 4y(y - 1) \ge 0
$$

$$
\Leftrightarrow (y - 1)(-1 - 3y) \ge 0
$$

$$
\Leftrightarrow \frac{-1}{3} \le y \le 1.
$$

Vậy giá trị lớn nhất của $$y$$ là $$1$$ đạt được khi $$x = 0$$ và giá trị nhỏ nhất của $$y$$ là $$\frac{-1}{3}$$ đạt được khi $$x = -2$$.

**Bài toán 3.** Cho các số thực $$x, y, z$$ thỏa mãn $$x^2 + 4y^2 + z^2 = 4xy + 5x - 10y + 2z - 5$$. $$(1)$$ Chứng minh rằng $$1 \le x - 2y \le 4$$.

*Phân tích.* Ta cần đánh giá $$x - 2y$$, do đó ta đưa $$(1)$$ về phương trình bậc hai ẩn $$z$$ rồi tiếp tục sử dụng điều kiện $$\Delta \ge 0$$.

**Lời giải.** Phương trình $$(1)$$ tương đương với

$$
z^2 - 2z + (x - 2y)^2 - 5(x - 2y) + 5 = 0.
$$

Đặt $$t = x - 2y$$ ta được

$$
z^2 - 2z + t^2 - 5t + 5 = 0. \quad (2)
$$

Phương trình $$(2)$$ có nghiệm khi và chỉ khi

$$
\Delta' \ge 0 \Leftrightarrow 1 - (t^2 - 5t + 5) \ge 0
$$

$$
\Leftrightarrow (t - 1)(t - 4) \le 0
$$

$$
\Leftrightarrow 1 \le t \le 4 \Leftrightarrow 1 \le x - 2y \le 4.
$$

**Bài toán 4.** Cho các số thực $$a, b$$ thỏa mãn $$a^2 + 4b^2 = 1$$. Chứng minh rằng $$\lvert a - b \rvert \le \frac{\sqrt{5}}{2}$$.

*Phân tích.* Bài toán chỉ có hai ẩn $$a, b$$ và ta cần đánh giá biểu thức $$a - b$$. Ta sẽ đưa thêm ẩn $$t = a - b$$ để đưa về bài toán xuất hiện ẩn $$t$$ và một trong hai ẩn $$a, b$$.

**Lời giải.** Đặt $$t = a - b \Leftrightarrow a = t + b$$.

Theo giả thiết $$a^2 + 4b^2 = 1$$ nên

$$
(t + b)^2 + 4b^2 = 1 \Leftrightarrow 5b^2 + 2tb + t^2 - 1 = 0. \quad (1)
$$

Phương trình $$(1)$$ có nghiệm khi và chỉ khi

$$
\Delta' \ge 0 \Leftrightarrow t^2 - 5(t^2 - 1) \ge 0
$$

$$
\Leftrightarrow t^2 \le \frac{5}{4} \Leftrightarrow \lvert t \rvert \le \frac{\sqrt{5}}{2}
$$

$$
\Leftrightarrow \lvert a - b \rvert \le \frac{\sqrt{5}}{2}.
$$

**Bài toán 5.** Cho các số thực $$a, b, c$$ thỏa mãn

$$
\begin{cases} a + b + c = 4 \\ ab + bc + ca = 5. \end{cases}
$$

Chứng minh rằng $$\frac{2}{3} \le a, b, c \le 2$$.

*Phân tích.* Vì vai trò của $$a, b, c$$ là bình đẳng, nên nếu coi hai số $$b$$ và $$c$$ là ẩn và $$a$$ là tham số, ta có thể đưa về phương trình bậc hai nhờ vào định lí Vi-ét. Từ đó sử dụng điều kiện phương trình có nghiệm để tạo ra bất đẳng thức đánh giá cho số $$a$$.

**Lời giải.** Hệ phương trình đã cho tương đương với

$$
\begin{cases} b + c = 4 - a \\ bc = 5 - a(b + c) \end{cases} \Leftrightarrow \begin{cases} b + c = 4 - a \\ bc = a^2 - 4a + 5. \end{cases}
$$

Theo định lí Vi-ét thì $$b$$ và $$c$$ là hai nghiệm của phương trình

$$
x^2 - (4 - a)x + a^2 - 4a + 5 = 0. \quad (1)
$$

Phương trình $$(1)$$ có nghiệm khi và chỉ khi

$$
\Delta = (4 - a)^2 - 4(a^2 - 4a + 5) = -3a^2 + 8a - 4 \ge 0
$$

$$
\Leftrightarrow (a - 2)(3a - 2) \le 0 \Leftrightarrow \frac{2}{3} \le a \le 2.
$$

Chứng minh tương tự ta được $$\frac{2}{3} \le b, c \le 2$$.

Vậy $$\frac{2}{3} \le a, b, c \le 2$$.

## Bài tập vận dụng

**Bài 1.** Tìm giá trị lớn nhất và nhỏ nhất của biểu thức

a) $$y = \frac{2x + 3}{x^2 + 2x + 3}$$;

b) $$y = \frac{x^2 - x + 1}{x^2 + x + 1}$$.

**Bài 2.** Chứng minh rằng nếu $$a^2 + b^2 = 1$$ thì $$-\sqrt{2} \le a - b \le \sqrt{2}$$.

**Bài 3.** Tìm các số nguyên $$x, y, z$$ thỏa mãn

a) $$\begin{cases} x + y + z = 3 \\ xy + yz + zx = 3; \end{cases}$$

b) $$\begin{cases} x + y + z = 4 \\ x^2 + y^2 + z^2 = 6. \end{cases}$$

**Bài 4.** Cho $$x \ge 1$$ và $$y \ge 0$$ thỏa mãn

$$
y^2\sqrt{x - 1} + \sqrt{x - 1} = y.
$$

Chứng minh rằng $$x \le \frac{5}{4}$$.

**Bài 5.** Tìm giá trị nhỏ nhất của biểu thức $$A = x^2 + 5y^2 + 4xy - 2x + 6y$$.

**Bài 6.** Cho các số thực $$x, y$$ thỏa mãn $$x^2 + 4y^2 = 25$$. Tìm giá trị lớn nhất và giá trị nhỏ nhất của biểu thức $$B = x + 2y$$.
