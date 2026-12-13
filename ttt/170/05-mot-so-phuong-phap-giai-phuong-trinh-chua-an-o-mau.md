---
layout: ttt_article
title: "Một số phương pháp giải phương trình chứa ẩn ở mẫu"
issue: "170"
section: "Học ra sao? Giải toán thế nào?"
author: "Hà Văn Nhân (GV. THCS Hoằng Xuân, Hoằng Hóa, Thanh Hóa)"
pages: "5"
order: 50
---

*Phương trình (PT) chứa một ẩn ở mẫu là một trong những kiến thức quan trọng được đề cập xuyên suốt trong tất cả các khối lớp từ lớp 6 đến lớp 9 với từng mức độ khác nhau. Sau đây từ phương pháp chung tôi xin giới thiệu một số phương pháp riêng giải loại phương trình trên phù hợp với điều kiện đề bài.*

## I. Phương pháp chung giải phương trình chứa ẩn ở mẫu

- Tìm điều kiện xác định của PT.
- Quy đồng mẫu 2 vế của PT rồi khử mẫu.
- Giải phương trình vừa nhận được.
- Kết luận nghiệm.

## II. Một số phương pháp riêng

### 1. Phân tích hoặc nhóm các phân thức

**Ví dụ 1.** Giải phương trình

$$\frac{1}{x^2 + 5x + 4} + \frac{1}{x^2 + 11x + 28} + \frac{1}{x^2 + 17x + 70} = \frac{3}{4x - 2}.$$

**Lời giải.** ĐKXĐ: $$x \notin \left\{-10;\; -7;\; -4;\; -1;\; \frac{1}{2}\right\}$$.

Phương trình đã cho tương đương với

$$\frac{1}{(x + 1)(x + 4)} + \frac{1}{(x + 4)(x + 7)} + \frac{1}{(x + 7)(x + 10)} = \frac{3}{4x - 2}$$

$$\Leftrightarrow \frac{1}{3}\left[\left(\frac{1}{x + 1} - \frac{1}{x + 4}\right) + \left(\frac{1}{x + 4} - \frac{1}{x + 7}\right) + \left(\frac{1}{x + 7} - \frac{1}{x + 10}\right)\right] = \frac{3}{4x - 2}$$

$$\Leftrightarrow \frac{1}{3}\left(\frac{1}{x + 1} - \frac{1}{x + 10}\right) = \frac{3}{4x - 2}$$

$$\Leftrightarrow x^2 + 7x + 12 = 0 \Leftrightarrow \left[\begin{array}{l} x = -3 \\ x = -4. \end{array}\right.$$

So sánh với ĐKXĐ thì PT có nghiệm là $$x = -3$$.

### 2. Đưa về phương trình bậc cao giải được

**Ví dụ 2.** Giải phương trình

$$\frac{2x}{3x^2 - 5x + 2} + \frac{13x}{3x^2 + x + 2} = 6.$$

**Lời giải.** ĐKXĐ: $$x \notin \left\{1;\; \frac{2}{3}\right\}$$.

PT đã cho tương đương với

$$2x(3x^2 + x + 2) + 13x(3x^2 - 5x + 2) = 6(3x^2 + x + 2)(3x^2 - 5x + 2)$$

$$\Leftrightarrow 54x^4 - 117x^3 + 105x^2 - 78x + 24 = 0$$

$$\Leftrightarrow (2x - 1)(3x - 4)(9x^2 - 3x + 6) = 0.$$

Vì $$9x^2 - 3x + 6 = \left(3x - \frac{1}{2}\right)^2 + \frac{23}{4} > 0$$ nên PT đã cho có hai nghiệm $$x_1 = \frac{1}{2};\; x_2 = \frac{3}{4}$$.

### 3. Đặt ẩn phụ

**Ví dụ 3.** Giải phương trình

$$\frac{x^4 + 3x^2 + 1}{x^3 + x^2 - x} = 3.$$

**Lời giải.** ĐKXĐ: $$x \notin \left\{0;\; \frac{-1 \pm \sqrt{5}}{2}\right\}$$.

Chia cả tử và mẫu ở vế trái cho $$x^2$$ rồi rút gọn, đặt $$t = x - \frac{1}{x}$$, phương trình trên trở thành

$$\frac{t^2 + 5}{t + 1} = 3 \Leftrightarrow t^2 - 3t + 2 = 0 \Leftrightarrow \left[\begin{array}{l} t = 1 \\ t = 2. \end{array}\right.$$

- Với $$t = 1$$, ta có $$x = \frac{1 \pm \sqrt{5}}{2}$$.
- Với $$t = 2$$, ta có $$x = 1 \pm \sqrt{2}$$.

Phương trình đã cho có 4 nghiệm là:

$$x_{1,2} = \frac{1 \pm \sqrt{5}}{2};\; x_{3,4} = 1 \pm \sqrt{2}.$$

## Bài tập

**Bài 1.** Giải phương trình

$$\frac{x + 1}{x - 1} + \frac{x + 2}{x - 2} + \frac{x + 3}{x - 3} + \frac{x + 4}{x - 4} = 4.$$

**Bài 2.** Giải phương trình

$$\frac{1}{x - 1} - \frac{1}{x + 1} = \frac{1}{2\sqrt{x}}.$$
