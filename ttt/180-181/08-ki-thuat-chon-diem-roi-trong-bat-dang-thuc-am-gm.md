---
layout: ttt_article
title: "Kĩ thuật chọn điểm rơi trong bất đẳng thức AM-GM"
slug: ki-thuat-chon-diem-roi-trong-bat-dang-thuc-am-gm
issue: "180-181"
month: 2
year: 2018
section: "Học ra sao? Giải toán thế nào?"
author: "Trần Quốc Anh"
pages: "8–9"
order: 80
lang: vi
permalink: /ttt/180-181/ki-thuat-chon-diem-roi-trong-bat-dang-thuc-am-gm/
---

**TRẦN QUỐC ANH**  
*(Giám đốc Trung tâm Beta Education)*

### I. Bất đẳng thức AM-GM

Nếu $$a_1, a_2, \dots, a_n$$ là các số không âm thì

$$a_1 + a_2 + \dots + a_n \ge n \cdot \sqrt[n]{a_1 \cdot a_2 \cdots a_n}.$$

Đẳng thức xảy ra $$\Leftrightarrow a_1 = a_2 = \dots = a_n$$.

- Ta thường sử dụng bất đẳng thức AM-GM cho bộ 2 số và 3 số (không âm):

  $$a + b \ge 2\sqrt{ab} \text{ và } a + b + c \ge 3\sqrt[3]{abc}.$$

### II. Kĩ thuật chọn điểm rơi trong bất đẳng thức AM-GM

**Phương pháp giải:** Dự đoán trước dấu bằng (tức điểm rơi) của bài toán, từ đó điều chỉnh hệ số để đảm bảo việc dấu bằng luôn xảy ra.

### III. Ví dụ mẫu

**Bài toán 1.** Cho $$x \ge 2$$. Tìm giá trị nhỏ nhất của biểu thức $$P = x + \dfrac{1}{x}$$.

**Lời giải.** Dự đoán được giá trị nhỏ nhất của $$P$$ đạt được khi $$x = 2$$, khi đó $$\dfrac{x}{4} = \dfrac{1}{x}$$.

Bởi vậy áp dụng bất đẳng thức AM-GM ta có:

$$P = x + \dfrac{1}{x} = \dfrac{3x}{4} + \dfrac{x}{4} + \dfrac{1}{x} \ge \dfrac{3}{2} + 1 = \dfrac{5}{2}.$$

Đẳng thức xảy ra $$\Leftrightarrow x = 2$$, từ đó giá trị nhỏ nhất của $$P$$ là $$\dfrac{5}{2}$$.

**Bài toán 2.** Cho $$x, y > 0$$. Tìm giá trị nhỏ nhất của biểu thức $$P = \dfrac{x}{y} + \dfrac{y}{x} + \dfrac{xy}{x^2 + y^2}$$.

**Lời giải.** Biến đổi ta có $$P = \dfrac{x^2 + y^2}{xy} + \dfrac{xy}{x^2 + y^2}$$.

Đặt $$t = \dfrac{x^2 + y^2}{xy}$$, theo bất đẳng thức AM-GM ta có $$x^2 + y^2 \ge 2xy \Rightarrow t \ge 2$$.

Khi đó $$P = t + \dfrac{1}{t}$$ với $$t \ge 2$$, áp dụng kết quả bài toán 1 ta thu được $$P \ge \dfrac{5}{2}$$.

Đẳng thức xảy ra $$\Leftrightarrow t = 2 \Leftrightarrow x = y$$.

**Bài toán 3.** Cho $$x, y > 0$$ thỏa mãn $$x + y \le 1$$. Tìm giá trị nhỏ nhất của các biểu thức:

a) $$A = x + y + \dfrac{1}{x} + \dfrac{1}{y}$$;

b) $$B = \left(x + \dfrac{1}{x}\right)\left(y + \dfrac{1}{y}\right)$$;

c) $$C = x^2 + y^2 + \dfrac{1}{x^2} + \dfrac{1}{y^2}$$;

d) $$D = \left(x + \dfrac{1}{x}\right)^2 + \left(y + \dfrac{1}{y}\right)^2$$.

**Lời giải.** Dự đoán được giá trị nhỏ nhất của các biểu thức đạt được khi $$x = y = \dfrac{1}{2}$$, bởi vậy sử dụng bất đẳng thức AM-GM ta có

a) $$A = 4x + \dfrac{1}{x} + 4y + \dfrac{1}{y} - 3(x + y) \ge 4 + 4 - 3 = 5$$.

Đẳng thức xảy ra $$\Leftrightarrow x = y = \dfrac{1}{2} \Rightarrow \min A = 5$$.

b) Chú ý rằng $$xy \le \dfrac{(x + y)^2}{4} = \dfrac{1}{4}$$. Do đó

$$B = xy + \dfrac{1}{xy} + \dfrac{x}{y} + \dfrac{y}{x} = 16xy + \dfrac{1}{xy} + \dfrac{x}{y} + \dfrac{y}{x} - 15xy \ge 8 + 2 - \dfrac{15}{4} = \dfrac{25}{4}.$$

Đẳng thức xảy ra $$\Leftrightarrow x = y = \dfrac{1}{2} \Rightarrow \min B = \dfrac{25}{4}$$.

c) Chú ý rằng $$xy \le \dfrac{(x + y)^2}{4} = \dfrac{1}{4}$$. Do đó

$$C \ge 2xy + \dfrac{2}{xy} = 2\left(16xy + \dfrac{1}{xy}\right) - 30xy \ge 16 - \dfrac{15}{2} = \dfrac{17}{2}.$$

Đẳng thức xảy ra $$\Leftrightarrow x = y = \dfrac{1}{2} \Rightarrow \min C = \dfrac{17}{2}$$.

d) **Cách 1.** Sử dụng bất đẳng thức quen thuộc $$a^2 + b^2 \ge \dfrac{(a + b)^2}{2}$$ ta có

$$D = \left(x + \dfrac{1}{x}\right)^2 + \left(y + \dfrac{1}{y}\right)^2 \ge \dfrac{\left(x + \dfrac{1}{x} + y + \dfrac{1}{y}\right)^2}{2} = \dfrac{A^2}{2} \ge \dfrac{25}{2}.$$

**Cách 2.** Sử dụng bất đẳng thức AM-GM dạng $$a^2 + b^2 \ge 2ab$$ ta có

$$D = \left(x + \dfrac{1}{x}\right)^2 + \left(y + \dfrac{1}{y}\right)^2 \ge 2\left(x + \dfrac{1}{x}\right)\left(y + \dfrac{1}{y}\right) = 2B \ge \dfrac{25}{2}.$$

**Cách 3.** Biến đổi ta có

$$D = \left(x + \dfrac{1}{x}\right)^2 + \left(y + \dfrac{1}{y}\right)^2 = x^2 + \dfrac{1}{x^2} + y^2 + \dfrac{1}{y^2} + 4 = C + 4 \ge \dfrac{25}{2}.$$

Đẳng thức xảy ra $$\Leftrightarrow x = y = \dfrac{1}{2} \Rightarrow \min D = \dfrac{25}{2}$$.

### IV. Bài tập tự luyện

**Bài 1.** Cho $$x \ge 3$$. Tìm giá trị nhỏ nhất của biểu thức $$Q = x + \dfrac{1}{x}$$.

**Bài 2.** Cho $$x, y > 0$$. Tìm giá trị nhỏ nhất của biểu thức $$Q = \dfrac{x}{y} + \dfrac{y}{x} + \dfrac{xy}{x^2 + xy + y^2}$$.

**Bài 3.** Cho $$x, y > 0$$ thỏa mãn $$x + y \le 2$$. Tìm giá trị nhỏ nhất của các biểu thức:

a) $$A = x + y + \dfrac{2}{x} + \dfrac{2}{y}$$;

b) $$B = \left(x + \dfrac{2}{x}\right)\left(y + \dfrac{2}{y}\right)$$;

c) $$C = x^2 + y^2 + \dfrac{4}{x^2} + \dfrac{4}{y^2}$$;

d) $$D = \left(x + \dfrac{2}{x}\right)^2 + \left(y + \dfrac{2}{y}\right)^2$$.

**Bài 4.** Cho $$x, y > 0$$ thỏa mãn $$xy + 4 \le 2y$$. Tìm giá trị nhỏ nhất của biểu thức $$A = \dfrac{x^2 + 2y^2}{xy}$$.
