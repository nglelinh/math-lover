---
layout: ttt_article
title: "Sử dụng định lí Bê-zu vào bài toán liên quan đến nghiệm của đa thức"
issue: "209-210"
month: 9
year: 2020
lang: vi
section: "Chuyên đề Đại số"
author: "Ngô Thượng Thủy (Trường THCS Độc Lập, TP. Thái Nguyên, Thái Nguyên)"
pages: "40-42"
order: 400
slug: "40-su-dung-dinh-li-be-zu-vao-bai-toan-lien-quan-den-nghiem-cua-da-thuc"
permalink: /ttt/209-210/40-su-dung-dinh-li-be-zu-vao-bai-toan-lien-quan-den-nghiem-cua-da-thuc/
---

*Bài toán liên quan đến nghiệm của đa thức trong đó có sử dụng định lí Bê-zu là dạng toán khá thú vị, thường xuất hiện trong một số đề thi chọn đội tuyển học sinh giỏi các cấp. Bài viết này sẽ giới thiệu và giúp bạn đọc hiểu rõ hơn một số dạng bài toán liên quan tới chủ đề này.*

### Kiến thức cơ bản

- **Nghiệm của đa thức:**
  - Giá trị $$x = a$$ được gọi là nghiệm của đa thức $$f(x)$$ nếu $$f(a) = 0$$.
  - Số nghiệm của đa thức không vượt quá số bậc của đa thức đó.
- **Định lí Bê-zu** (*Bézout, 1730-1783, nhà Toán học Pháp*): Số dư khi chia đa thức $$f(x)$$ cho nhị thức $$x - a$$ bằng giá trị của đa thức $$f(x)$$ tại $$x = a$$.
- **Hệ quả:** Đa thức $$f(x)$$ chia hết cho $$x - a$$ khi và chỉ khi $$f(a) = 0$$.

### Các bài toán minh họa

**Bài toán 1.** Cho đa thức $$f(x)$$ có các hệ số nguyên thỏa mãn điều kiện $$f(2019) \cdot f(2020) = 2021$$. Chứng minh rằng đa thức $$f(x)$$ không có nghiệm nguyên.

**Lời giải.** Giả sử ngược lại, đa thức $$f(x)$$ có nghiệm nguyên $$x = a$$. Theo định lí Bê-zu ta có $$f(x)$$ chia hết cho $$x - a$$.

Khi đó, ta viết $$f(x) = (x - a) \cdot g(x)$$ (trong đó $$g(x)$$ cũng là đa thức có các hệ số nguyên).

Ta có

$$f(2019) \cdot f(2020) = 2021 \Rightarrow (2019 - a) \cdot (2020 - a) \cdot g(2019) \cdot g(2020) = 2021.$$

Vì $$2019 - a$$, $$2020 - a$$ là hai số nguyên liên tiếp nên vế trái chia hết cho $$2$$, trong khi vế phải không chia hết cho $$2$$ (vô lí).

Vậy đa thức $$f(x)$$ không có nghiệm nguyên.

**Bài toán 2.** Cho đa thức $$f(x)$$ có các hệ số nguyên. Biết rằng tích $$f(0) \cdot f(1) \cdot f(2) \dots f(2020)$$ không chia hết cho $$2021$$. Chứng minh rằng đa thức $$f(x)$$ không có nghiệm nguyên.

**Lời giải.** Giả sử ngược lại, đa thức $$f(x)$$ có nghiệm nguyên $$x = a$$. Tương tự như bài toán 1, ta viết $$f(x) = (x - a) \cdot g(x)$$ (trong đó $$g(x)$$ cũng là đa thức có hệ số nguyên).

Ta có

$$\begin{aligned}
f(0) &= (0 - a) \cdot g(0), \\
f(1) &= (1 - a) \cdot g(1), \\
&\dots \\
f(2020) &= (2020 - a) \cdot g(2020).
\end{aligned}$$

Nhân theo vế các đẳng thức trên ta được

$$f(0) \cdot f(1) \cdot f(2) \dots f(2020) = (0 - a) \cdot (1 - a) \dots (2020 - a) \cdot g(0) \cdot g(1) \dots g(2020).$$

Vì vế phải chứa tích của $$2021$$ thừa số nguyên liên tiếp nên vế phải chia hết cho $$2021$$; trong khi vế trái không chia hết cho $$2021$$ (vô lí).

Vậy đa thức $$f(x)$$ không có nghiệm nguyên.

**Bài toán 3.** Cho đa thức $$f(x)$$ có các hệ số nguyên thỏa mãn điều kiện $$f(0) = f(1) = 2$$. Tìm số dư khi chia $$f(2019)$$ cho $$3$$.

**Lời giải.** Theo đầu bài, suy ra $$f(0) - 2 = f(1) - 2 = 0$$ hay đa thức $$f(x) - 2$$ có hai nghiệm là $$0$$ và $$1$$.

Theo định lí Bê-zu, $$f(x) - 2$$ chia hết cho $$x$$ và $$x - 1$$.

Khi đó, ta viết $$f(x) - 2 = x(x - 1) \cdot g(x)$$ (trong đó $$g(x)$$ cũng là đa thức có các hệ số nguyên).

Suy ra $$f(x) = x(x - 1) \cdot g(x) + 2$$.

Dẫn tới $$f(2019) = 2019 \cdot 2018 \cdot g(2019) + 2$$.

Vì $$2019$$ chia hết cho $$3$$ nên $$f(2019)$$ chia cho $$3$$ dư $$2$$.

**Bài toán 4.** Cho đa thức $$f(x)$$ có các hệ số nguyên thỏa mãn đa thức $$f(x) - 1$$ có ít nhất $$4$$ nghiệm nguyên khác nhau. Chứng minh rằng đa thức $$f(x) + 1$$ không có nghiệm nguyên.

**Lời giải.** Giả sử đa thức $$f(x) - 1$$ có ít nhất $$4$$ nghiệm nguyên khác nhau là $$x_1, x_2, x_3, x_4$$. Theo định lí Bê-zu, ta viết

$$f(x) - 1 = (x - x_1)(x - x_2)(x - x_3)(x - x_4) \cdot g(x)$$

(trong đó $$g(x)$$ cũng là đa thức có các hệ số nguyên).

Giả sử ngược lại, đa thức $$f(x) + 1$$ có nghiệm nguyên $$x = a$$ thì suy ra $$f(a) + 1 = 0$$ hay $$f(a) = -1$$. Thay $$x = a$$ vào đẳng thức trên ta có

$$f(a) - 1 = (a - x_1)(a - x_2)(a - x_3)(a - x_4) \cdot g(a).$$

Suy ra $$(a - x_1)(a - x_2)(a - x_3)(a - x_4) \cdot g(a) = -2$$.

Vì $$a - x_1, a - x_2, a - x_3, a - x_4$$ là $$4$$ số nguyên phân biệt nên $$-2$$ phân tích được dưới dạng tích của $$4$$ số nguyên khác nhau (vô lí). Vậy đa thức $$f(x) + 1$$ không có nghiệm nguyên.

**Bài toán 5.** Cho đa thức $$f(x)$$ có bậc $$4$$, hệ số cao nhất là $$1$$ và thỏa mãn điều kiện $$f(1) = 10$$, $$f(2) = 20$$, $$f(3) = 30$$. Tính giá trị $$f(12) + f(-8)$$.

**Lời giải.** Xét đa thức $$g(x) = 10x$$.

Ta thấy $$g(1) = 10$$, $$g(2) = 20$$, $$g(3) = 30$$.

Suy ra đa thức $$f(x) - g(x)$$ có $$3$$ nghiệm là $$1; 2; 3$$.

Vì hệ số cao nhất của $$f(x) - g(x)$$ là $$1$$ nên theo định lí Bê-zu, ta viết

$$f(x) - g(x) = (x - 1)(x - 2)(x - 3)(x - x_0),$$

trong đó $$x_0$$ là một nghiệm của $$f(x) - g(x)$$.

Suy ra $$f(x) = (x - 1)(x - 2)(x - 3)(x - x_0) + 10x$$.

Lần lượt thay $$x = 12$$, $$x = -8$$ vào đẳng thức trên ta có

$$f(12) = (12 - 1)(12 - 2)(12 - 3)(12 - x_0) + 10 \cdot 12 = 12000 - 990x_0,$$

$$f(-8) = (-8 - 1)(-8 - 2)(-8 - 3)(-8 - x_0) + 10 \cdot (-8) = 7840 + 990x_0.$$

Do đó $$f(12) + f(-8) = 19840$$.

**Phân tích.** Trong bài toán này, nếu ta giả sử $$f(x) = x^4 + ax^3 + bx^2 + cx + d$$ và thay các giá trị $$f(1), f(2), f(3)$$ thì ta phải giải hệ $$3$$ phương trình $$4$$ ẩn. Điều này không thực hiện được. Nhiều học sinh khi đọc lời giải sẽ thắc mắc tại sao lại xét được đa thức $$g(x) = 10x$$. Điều này không được tự nhiên khi giải bài toán này.

Điều này được giải thích như sau. Vì đa thức $$f(x)$$ có bậc $$4$$ nên ta chọn $$g(x)$$ có bậc nhỏ hơn bậc của $$f(x)$$ và có $$3$$ hệ số chưa biết theo lũy thừa giảm dần.

Giả sử đa thức $$g(x)$$ bậc $$2$$ có dạng $$g(x) = ax^2 + bx + c$$. Vì cần có $$g(1) = 10$$, $$g(2) = 20$$, $$g(3) = 30$$ nên ta giải hệ phương trình:

$$\begin{cases} a + b + c = 10 \\ 4a + 2b + c = 20 \\ 9a + 3b + c = 30. \end{cases}$$

Giải hệ này ta thu được $$a = 0$$; $$b = 10$$; $$c = 0$$. Từ đó ta chọn được $$g(x) = 10x$$.

**Bài toán 6.** Cho đa thức $$f(x)$$ có bậc $$4$$, hệ số cao nhất là $$1$$ và thỏa mãn điều kiện $$f(1) = 3$$, $$f(3) = 11$$, $$f(5) = 27$$. Tính giá trị biểu thức $$f(-2) + 7f(6) + 2021$$.

**Phân tích.** Tương tự như bài toán 5, ta tìm đa thức $$g(x)$$ bậc $$2$$ có dạng $$g(x) = ax^2 + bx + c$$. Vì cần có $$g(1) = 3$$, $$g(3) = 11$$, $$g(5) = 27$$ nên ta giải hệ phương trình

$$\begin{cases} a + b + c = 3 \\ 9a + 3b + c = 11 \\ 25a + 5b + c = 27. \end{cases}$$

Giải hệ này ta nhận được $$a = 1$$, $$b = 0$$, $$c = 2$$. Suy ra $$g(x) = x^2 + 2$$.

**Lời giải.** Xét đa thức $$g(x) = x^2 + 2$$.

Thấy $$g(1) = 3$$, $$g(3) = 11$$, $$g(5) = 27$$.

Suy ra đa thức $$f(x) - g(x)$$ có $$3$$ nghiệm là $$1; 3; 5$$.

Vì hệ số cao nhất của $$f(x) - g(x)$$ là $$1$$ nên theo định lí Bê-zu, ta viết

$$f(x) - g(x) = (x - 1)(x - 3)(x - 5)(x - x_0),$$

trong đó $$x_0$$ là một nghiệm của $$f(x) - g(x)$$.

Suy ra $$f(x) = (x - 1)(x - 3)(x - 5)(x - x_0) + x^2 + 2$$.

Lần lượt thay $$x = -2$$, $$x = 6$$ vào đẳng thức trên và thu gọn ta có

$$f(-2) = 216 + 105x_0, \qquad f(6) = 128 - 15x_0.$$

Suy ra $$f(-2) + 7f(6) + 2021 = 216 + 105x_0 + 7(128 - 15x_0) + 2021 = 3133$$.

**Bài toán 7.** Cho hai đa thức $$P(x) = x^3 + ax^2 + bx + c$$, $$Q(x) = x^2 + x + 2020$$. Biết rằng phương trình $$P(x) = 0$$ có $$3$$ nghiệm phân biệt, còn phương trình $$P(Q(x)) = 0$$ vô nghiệm. Chứng minh rằng $$P(2020) > \dfrac{1}{64}$$.

**Lời giải.** Gọi $$x_1, x_2, x_3$$ là ba nghiệm phân biệt của phương trình $$P(x) = 0$$. Vì hệ số cao nhất của $$P(x)$$ là $$1$$ nên theo định lí Bê-zu, ta viết

$$P(x) = (x - x_1)(x - x_2)(x - x_3).$$

Khi đó $$P(Q(x)) = \big[Q(x) - x_1\big]\big[Q(x) - x_2\big]\big[Q(x) - x_3\big]$$.

Vì phương trình $$P(Q(x)) = 0$$ vô nghiệm nên các đa thức $$Q(x) - x_1$$, $$Q(x) - x_2$$, $$Q(x) - x_3$$ cũng vô nghiệm.

Ta có $$Q(x) - x_1 = x^2 + x + 2020 - x_1$$ vô nghiệm nên

$$\Delta = 1 - 4(2020 - x_1) < 0 \Rightarrow 2020 - x_1 > \dfrac{1}{4}.$$

Tương tự, $$2020 - x_2 > \dfrac{1}{4}$$, $$2020 - x_3 > \dfrac{1}{4}$$.

Nhân theo vế các bất đẳng thức cùng chiều ta được

$$(2020 - x_1)(2020 - x_2)(2020 - x_3) > \dfrac{1}{64}$$

hay $$P(2020) > \dfrac{1}{64}$$ (đpcm).

### Bài tập tự luyện

**Bài 1.** Cho đa thức $$f(x)$$ có các hệ số nguyên thỏa mãn $$\lvert f(x) \rvert = 2$$ với $$5$$ giá trị khác nhau của $$x$$. Chứng minh rằng đa thức $$f(x)$$ không có nghiệm nguyên.

**Bài 2.** Cho đa thức $$f(x)$$ có các hệ số nguyên thỏa mãn đa thức $$f(x) - 7$$ có bốn nghiệm nguyên phân biệt. Chứng minh rằng đa thức $$f(x)$$ không có nghiệm nguyên.

**Bài 3.** Cho đa thức $$P(x)$$ là đa thức bậc $$4$$ và có hệ số cao nhất là $$1$$. Biết rằng $$P(2016) = 2017$$, $$P(2017) = 2018$$, $$P(2018) = 2019$$, $$P(2019) = 2020$$. Chứng minh rằng $$P(2020)$$ là một số tự nhiên chia hết cho $$5$$.

**Bài 4.** Cho đa thức $$f(x)$$ là đa thức bậc $$3$$ và có hệ số cao nhất là $$2$$. Biết rằng $$f(2014) = 2015$$, $$f(2015) = 2016$$. Tính giá trị của biểu thức $$f(2016) - f(2013)$$.
