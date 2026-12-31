---
layout: ttt_article
title: "Hướng suy nghĩ về nhiều cách giải một phương trình vô tỉ"
issue: "180-181"
month: 2
year: 2018
lang: vi
section: "Bạn đọc phát hiện"
author: "Lê Viết Thắng (Chuyên viên Phòng GD - ĐT Kỳ Sơn, Kỳ Sơn, Nghệ An)"
pages: "41-42"
order: 410
slug: "41-huong-suy-nghi-ve-nhieu-cach-giai-mot-phuong-trinh-vo-ti"
permalink: /ttt/180-181/41-huong-suy-nghi-ve-nhieu-cach-giai-mot-phuong-trinh-vo-ti/
---

*Phương trình vô tỉ là một trong những chuyên đề hay và khó trong chương trình toán THPT. Nó thường được chọn để làm các bài thi chọn học sinh giỏi các cấp. Có rất nhiều phương pháp giải phương trình vô tỉ, vấn đề đặt ra là chúng ta suy nghĩ về nó như thế nào và có bao nhiêu cách để xử lí phương trình đó. Bài viết này hi vọng có thể đưa ra một số hướng giải phương trình vô tỉ.*

### Ví dụ

**Đề bài.** Giải phương trình:

$$10x^2 + 3x + 1 = (6x + 1)\sqrt{x^2 + 3}. \quad (1)$$

**Lời giải.**

#### Cách 1. Làm mất căn thức và nhẩm nghiệm

$$\begin{aligned}
(1) &\Rightarrow (10x^2 + 3x + 1)^2 = (6x + 1)^2(x^2 + 3) \\
&\Leftrightarrow 100x^4 + 9x^2 + 1 + 60x^3 + 6x + 20x^2 = (36x^2 + 12x + 1)(x^2 + 3) \\
&\Leftrightarrow 100x^4 + 60x^3 + 29x^2 + 6x + 1 = 36x^4 + 12x^3 + 109x^2 + 36x + 3 \\
&\Leftrightarrow 32x^4 + 24x^3 - 40x^2 - 15x - 1 = 0.
\end{aligned}$$

Nhẩm được một nghiệm của phương trình là $$x = 1$$. Sử dụng lược đồ Horner ta đưa phương trình về dạng $$(x - 1)(32x^3 + 56x^2 + 16x + 1) = 0$$.

Phương trình có nghiệm $$x = 1$$. Nếu phương trình $$32x^3 + 56x^2 + 16x + 1 = 0$$ có nghiệm hữu tỉ $$x = \dfrac{u}{v}$$ thì $$u$$ là ước của $$1$$ và $$v$$ là ước của $$32$$. Thử được nghiệm $$x = -\dfrac{1}{4}$$. Từ đó có $$32x^3 + 56x^2 + 16x + 1 = (4x + 1)(8x^2 + 12x + 1) = 0$$. Phương trình $$8x^2 + 12x + 1 = 0$$ có nghiệm $$x = \dfrac{-3 \pm \sqrt{7}}{4}$$.

Thử lại ta được hai nghiệm:

$$\left[\begin{array}{l} x = 1 \\ x = \dfrac{-3 + \sqrt{7}}{4}. \end{array}\right.$$

#### Cách 2. Sử dụng kĩ thuật nhân lượng liên hợp và đồng nhất hệ số

Nhận thấy $$x = \dfrac{-1}{6}$$ không phải là nghiệm của phương trình $$(1)$$, chia cả hai vế cho $$6x + 1$$, ta có:

$$\begin{aligned}
(1) &\Leftrightarrow \dfrac{10x^2 + 3x + 1}{6x + 1} = \sqrt{x^2 + 3} \\
&\Leftrightarrow \dfrac{10x^2 + 3x + 1}{6x + 1} - (ax + b) = \sqrt{x^2 + 3} - (ax + b) \\
&\Leftrightarrow \dfrac{(10 - 6a)x^2 + (3 - 6b - a)x + 1 - b}{6x + 1} = \dfrac{(1 - a^2)x^2 - 2abx + 3 - b^2}{\sqrt{x^2 + 3} + (ax + b)}.
\end{aligned}$$

Ta sẽ đi tìm $$a$$ và $$b$$ thỏa mãn đồng nhất thức

$$(10 - 6a)x^2 + (3 - 6b - a)x + 1 - b = (1 - a^2)x^2 - 2abx + 3 - b^2$$

$$\Leftrightarrow \begin{cases} 10 - 6a = 1 - a^2 \\ 3 - 6b - a = -2ab \\ 1 - b = 3 - b^2 \end{cases} \Leftrightarrow \left[\begin{array}{l} a = 3, \; b = -1 \\ a = 3, \; b = 2. \end{array}\right.$$

Chọn cặp số $$a = 3$$, $$b = -1$$. Khi đó

$$\dfrac{-8x^2 + 6x + 2}{6x + 1} = \dfrac{-8x^2 + 6x + 2}{\sqrt{x^2 + 3} + (3x - 1)} \Leftrightarrow \left[\begin{array}{l} -8x^2 + 6x + 2 = 0 \quad (*) \\ \sqrt{x^2 + 3} = 3x + 2. \quad (**) \end{array}\right.$$

Giải phương trình $$(*)$$ ta được $$x = 1$$, $$x = \dfrac{-1}{4}$$.

Với $$a = 3$$, $$b = 2$$ cho cùng kết quả.

Thử vào $$(1)$$ chỉ chọn $$x = 1$$.

Giải phương trình $$(**)$$ ta được

$$\begin{cases} 3x + 2 \ge 0 \\ x^2 + 3 = (3x + 2)^2 \end{cases} \Leftrightarrow x = \dfrac{-3 \pm \sqrt{7}}{4}.$$

Thử lại ta chọn $$x = \dfrac{-3 + \sqrt{7}}{4}$$.

Vậy phương trình $$(1)$$ có hai nghiệm $$x = 1$$, $$x = \dfrac{-3 + \sqrt{7}}{4}$$.

#### Cách 3. Cân bằng hệ số làm xuất hiện hằng đẳng thức ở cả hai vế

Nhân cả hai vế của phương trình với $$2a$$ nhằm chuyển vế phải thành dạng bình phương của một biểu thức chứa căn thức và tham số $$a$$.

$$\begin{aligned}
10x^2 + 3x + 1 &= (6x + 1)\sqrt{x^2 + 3} \\
\Leftrightarrow 2a(10x^2 + 3x + 1) &= 2a(6x + 1)\sqrt{x^2 + 3} \\
\Leftrightarrow 2a(10x^2 + 3x + 1) + (6x + 1)^2 + a^2(x^2 + 3) &= \left[(6x + 1) + a\sqrt{x^2 + 3}\right]^2.
\end{aligned}$$

Chuyển vế trái thành đa thức bậc hai đối với ẩn $$x$$ ta được $$(a^2 + 20a + 36)x^2 + 6(a + 2)x + (3a^2 + 2a + 1)$$ rồi chọn $$a$$ để vế trái có dạng là bình phương của một nhị thức. Cho $$\Delta' = 0$$

$$\Leftrightarrow 9(a + 3)^2 - (a^2 + 20a + 36)(3a^2 + 2a + 1) = 0 \Leftrightarrow a = -2.$$

Do đó

$$(1) \Leftrightarrow 9 = \left(6x + 1 - 2\sqrt{x^2 + 3}\right)^2 \Leftrightarrow \left[\begin{array}{l} \sqrt{x^2 + 3} = 3x - 1 \\ \sqrt{x^2 + 3} = 3x + 2. \end{array}\right.$$

- Với $$\sqrt{x^2 + 3} = 3x - 1$$ thì $$\begin{cases} 3x - 1 \ge 0 \\ 4x^2 - 3x - 1 = 0 \end{cases} \Leftrightarrow x = 1$$ ($$x = \dfrac{-1}{4}$$ bị loại).
- Với $$\sqrt{x^2 + 3} = 3x + 2$$ thì $$\begin{cases} 3x + 2 \ge 0 \\ 8x^2 + 12x + 1 = 0 \end{cases} \Leftrightarrow x = \dfrac{-3 + \sqrt{7}}{4}$$ ($$x = \dfrac{-3 - \sqrt{7}}{4}$$ bị loại).

Vậy phương trình $$(1)$$ có hai nghiệm $$x = 1$$, $$x = \dfrac{-3 + \sqrt{7}}{4}$$.

#### Cách 4. Đặt ẩn phụ để chuyển phương trình về hệ phương trình

Đặt $$\sqrt{x^2 + 3} = u$$, $$3x = v$$ thì $$x^2 + 3 = u^2$$, $$9x^2 = v^2$$.

Khi đó $$u^2 + v^2 - 3 = 10x^2$$.

Phương trình $$(1)$$ trở thành

$$\begin{aligned}
u^2 + v^2 - 3 + v + 1 = (2v + 1)u &\Leftrightarrow (u^2 - 2uv + v^2) - (u - v) - 2 = 0 \\
&\Leftrightarrow (u - v)^2 - (u - v) - 2 = 0 \\
&\Leftrightarrow \left[\begin{array}{l} u - v = -1 \\ u - v = 2 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} \sqrt{x^2 + 3} = 3x - 1 \\ \sqrt{x^2 + 3} = 3x + 2. \end{array}\right.
\end{aligned}$$

Đến đây giải tiếp như cách 3 ta tìm được hai nghiệm $$x = 1$$, $$x = \dfrac{-3 + \sqrt{7}}{4}$$.

#### Cách 5. Đặt ẩn phụ là biểu thức căn kèm theo một tham số, sau đó chọn giá trị tham số để tạo thành bình phương một biểu thức

Đặt $$a = \sqrt{x^2 + 3} \Rightarrow a^2 = x^2 + 3$$.

Nhân thêm tham số $$m$$ được

$$ma^2 = mx^2 + 3m \Rightarrow mx^2 - ma^2 + 3m = 0.$$

Ta viết lại phương trình $$(1)$$ theo biến số $$a$$ như sau:

$$10x^2 + 3x + 1 + mx^2 - ma^2 + 3m = (6x + 1)a$$

$$\Leftrightarrow -ma^2 - (6x + 1)a + (10 + m)x^2 + 3x + 3m + 1 = 0. \quad (*)$$

Ta có

$$\begin{aligned}
\Delta &= (6x + 1)^2 + 4m\big[(10 + m)x^2 + 3x + 3m + 1\big] \\
&= (36 + 40m + 4m^2)x^2 + 12(m + 1)x + 12m^2 + 4m + 1.
\end{aligned}$$

Để $$\Delta$$ viết được dưới dạng một bình phương thì biệt số

$$\Delta_1 = 0 \Leftrightarrow (12m + 12)^2 - 4(12m^2 + 4m + 1)(36 + 40m + 4m^2) = 0.$$

Giải phương trình ẩn $$m$$ ta được $$m = -1$$. Thay vào $$(*)$$ ta có $$a^2 - (6x + 1)a + 9x^2 + 3x + 2 = 0$$

$$\Leftrightarrow \left[\begin{array}{l} a = 3x - 1 \\ a = 3x + 2 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} \sqrt{x^2 + 3} = 3x - 1 \\ \sqrt{x^2 + 3} = 3x + 2. \end{array}\right.$$

Đến đây giải tiếp như cách 3 ta tìm được hai nghiệm $$x = 1$$, $$x = \dfrac{-3 + \sqrt{7}}{4}$$.

*Việc định hướng để giải phương trình vô tỉ là rất quan trọng trong quá trình tìm lời giải bài toán. Sử dụng kết hợp các kĩ thuật như: nhẩm nghiệm, đồng nhất hệ số hay đặt ẩn phụ cho thấy hiệu quả đáng kể.*

### Sau đây là một số bài tập áp dụng

**Bài 1.** Giải phương trình:

$$x^2 + 6x + 1 = (2x + 1)\sqrt{x^2 + 2x + 3}.$$

**Bài 2.** Giải phương trình:

$$x^2 + x - 1 = (x + 2)\sqrt{x^2 - 2x + 2}.$$

**Bài 3.** Giải phương trình:

$$13x - 1 = (x + 3)\sqrt{5x^2 + x + 3}.$$

**Bài 4.** Giải phương trình:

$$2x^2 + 2x + 1 = (4x - 1)\sqrt{x^2 + 1}.$$
