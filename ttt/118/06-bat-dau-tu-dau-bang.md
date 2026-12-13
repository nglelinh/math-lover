---
layout: ttt_article
title: Bắt đầu từ dấu bằng
issue: 118
section: Giải toán thế nào?
pages: 6–7, 9
author: Nguyễn Ngọc Hân
permalink: /ttt/118/06-bat-dau-tu-dau-bang/
---

Trong một số bài toán chứng minh bất đẳng thức, việc xác định dấu bằng xảy ra khi nào giúp ta tìm ra lời giải một cách tự nhiên. Bài viết xét dạng toán: cho $$ax^2 + bxy + cy^2 \le d$$, chứng minh $$mx + ny \le p$$ (hoặc ngược lại).

### Bài toán 1
Cho các số thực $$x, y$$ thỏa mãn $$x^2 + 3xy + 4y^2 \le \frac{7}{2}$$. Chứng minh rằng $$x + y \le 2$$. *(Vinh Phuc Pre HOMO 2012 - Junior Section)*

**Cách 1.** Đặt $$x + y = t \Rightarrow x = t - y$$. Thay vào giả thiết:
$$(t - y)^2 + 3(t - y)y + 4y^2 - \frac{7}{2} \le 0 \Leftrightarrow 2y^2 + ty + t^2 - \frac{7}{2} \le 0 \Leftrightarrow \left(2y + \frac{t}{2}\right)^2 \le 7\left(1 - \frac{t^2}{4}\right).$$
Suy ra $$1 - \frac{t^2}{4} \ge 0 \Rightarrow t^2 \le 4 \Rightarrow x + y \le 2$$. Dấu bằng xảy ra khi $$x = \frac{5}{2}, y = -\frac{1}{2}$$.

**Cách 2 (Phân tích từ dấu bằng).** Dự đoán dấu bằng tại $$x + y = 2$$ và $$x^2 + 3xy + 4y^2 = \frac{7}{2}$$, giải ra $$x = \frac{5}{2}, y = -\frac{1}{2} \Rightarrow x + 5y = 0$$. Ta biến đổi giả thiết về dạng $$a(x + y)^2 \le -b(x + 5y)^2 + 4a$$ với $$a, b > 0$$. Đồng nhất hệ số tìm được $$a = 14, b = 2$$:
$$16x^2 + 48xy + 64y^2 \le 56 \Leftrightarrow 14(x + y)^2 \le -2(x + 5y)^2 + 56 \le 56 \Rightarrow x + y \le 2.$$

**Cách 3 (Phản chứng).** Giả sử $$x + y > 2 \Rightarrow 7x^2 + 14xy + 7y^2 > 28$$. Kết hợp với $$-8x^2 - 24xy - 32y^2 \ge -28$$, cộng theo vế được $$-(x + 5y)^2 > 0$$ (vô lí).

### Bài toán 2
Cho các số thực $$x, y$$ thỏa mãn $$21x^2 - 36xy + 44y^2 \le 27$$. Chứng minh rằng $$x + 2y \ge -3$$.

- **Cách 1:** Đặt $$t = x + 2y \Rightarrow x = t - 2y$$, đưa về $$6(9 - t^2) \ge (20y - 6t)^2 \ge 0 \Rightarrow t^2 \le 9 \Rightarrow x + 2y \ge -3$$.
- **Cách 2:** Dấu bằng khi $$x = -\frac{6}{5}, y = -\frac{9}{10} \Rightarrow 3x - 4y = 0$$. Chọn $$a = 3, b = 2$$ để viết $$3(x + 2y)^2 \le -2(3x - 4y)^2 + 27 \le 27 \Rightarrow x + 2y \ge -3$$.

### Bài toán 3
Cho các số thực $$x, y$$ thỏa mãn $$y - 5x \le -3$$. Chứng minh rằng $$78x^2 - 48xy + 9y^2 \ge 18$$.

*Lời giải.* Dấu bằng xảy ra tại $$x = 1, y = 2 \Rightarrow 2x - y = 0$$. Từ $$5x - y \ge 3 \Rightarrow 2(5x - y)^2 \ge 18 \Leftrightarrow 50x^2 - 20xy + 2y^2 \ge 18$$. Cộng thêm $$7(2x - y)^2 = 28x^2 - 28xy + 7y^2 \ge 0$$ ta được $$78x^2 - 48xy + 9y^2 \ge 18$$.

### Bài toán 4
Cho các số thực $$x, y$$ thỏa mãn $$5x + 3y \ge 2$$. Chứng minh rằng $$187x^2 + 222xy + 66y^2 \ge 28$$.

*Lời giải.* Dấu bằng tại $$x = -2, y = 4 \Rightarrow 2x + y = 0$$. Ta có $$7(5x + 3y)^2 \ge 7 \cdot 2^2 = 28 \Rightarrow 175x^2 + 210xy + 63y^2 \ge 28$$. Cộng thêm $$3(2x + y)^2 = 12x^2 + 12xy + 3y^2 \ge 0$$ suy ra đpcm.

### Bài tập tự luyện
1. Cho $$49x^2 + 44xy + 36y^2 \le 20$$. Chứng minh $$3x + 2y \le 2$$.
2. Cho $$165x^2 - 72xy + 14y^2 \le 75$$. Chứng minh $$7x - 2y \ge -5$$.
3. Cho $$4x - 7y \le -2$$. Chứng minh $$22x^2 - 74xy + 63y^2 \ge 4$$.
4. Cho $$3y - 2x \ge 3$$. Chứng minh $$17x^2 - 66xy + 72y^2 \ge 27$$.
