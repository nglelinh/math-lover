---
layout: ttt_article
title: "Chứng minh đồ thị hàm số bậc nhất luôn đi qua điểm cố định"
issue: "178"
section: "Học ra sao? Giải toán thế nào?"
author: "Võ Xuân Minh (GV. THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
pages: "5"
order: 50
---

## 1. Phương pháp giải

*Để chứng minh đồ thị của hàm số bậc nhất có phương trình phụ thuộc tham số $$m$$ luôn đi qua một điểm cố định. Ta làm như sau: Giả sử đồ thị hàm số đó đi qua điểm cố định $$M(x_0, y_0)$$, sau đó thay $$x_0, y_0$$ vào phương trình và biến đổi về dạng $$am = b$$ với mọi $$m$$, từ đó suy ra $$a = b = 0$$.*

## 2. Bài tập vận dụng

**Bài toán 1.** Chứng minh rằng với mọi $$m$$ khác $$0$$ thì đồ thị hàm số $$y = mx + m + 2$$ luôn đi qua một điểm cố định.

**Lời giải.** Giả sử đường thẳng $$y = mx + m + 2$$ luôn đi qua điểm cố định $$M(x_0, y_0)$$ thì ta có

$$y_0 = mx_0 + m + 2 \;\forall m \Leftrightarrow m(x_0 + 1) = y - 2 \;\forall m$$

$$\Leftrightarrow \begin{cases} x_0 + 1 = 0 \\ y_0 - 2 = 0 \end{cases} \Leftrightarrow \begin{cases} x_0 = -1 \\ y_0 = 2. \end{cases}$$

Vậy đường thẳng đã cho luôn đi qua điểm cố định $$M(-1;\; 2)$$.

**Bài toán 2.** Chứng minh rằng họ các đường thẳng $$(m + 2)x + (2m - 1)y + 3m - 4 = 0$$ luôn đi qua một điểm cố định với mọi $$m$$.

**Lời giải.** Giả sử đường thẳng $$(m + 2)x + (2m - 1)y + 3m - 4 = 0$$ luôn đi qua điểm cố định $$M(x_0, y_0)$$ thì ta có

$$(m + 2)x_0 + (2m - 1)y_0 + 3m - 4 = 0 \;\forall m$$

$$\Leftrightarrow m(x_0 + 2y_0 + 3) = -2x_0 + y_0 + 4 \;\forall m$$

$$\Leftrightarrow \begin{cases} x + 2y + 3 = 0 \\ -2x + y + 4 = 0 \end{cases} \Leftrightarrow \begin{cases} x = 1 \\ y = -2. \end{cases}$$

Vậy đường thẳng đã cho luôn đi qua điểm cố định $$M(1;\; -2)$$.

**Bài toán 3.** Cho hai họ đường thẳng có phương trình là $$mx - y - 2m + 3 = 0$$ và $$x + my + m - 4 = 0$$ với $$m \ne 0$$. Chứng minh rằng giao điểm của hai đường thẳng đó luôn nằm trên một đường tròn cố định. Xác định tâm và bán kính của đường tròn đó.

**Lời giải.** Làm tương tự như trên ta được đường thẳng $$mx - y - 2m + 3 = 0$$ luôn đi qua điểm cố định $$A(2;\; 3)$$ và đường thẳng $$x + my + m - 4 = 0$$ luôn đi qua điểm cố định $$B(4;\; -1)$$ với mọi $$m$$.

Hai đường thẳng trên có phương trình viết lại thành

$$y = mx - 2m + 3 \quad \text{và} \quad y = -\frac{x}{m} + \frac{4}{m} - 1.$$

Vì $$a_1 \cdot a_2 = m\left(-\frac{1}{m}\right) = -1$$ nên hai đường thẳng trên vuông góc với nhau tại $$P$$, từ đó ta có $$\widehat{APB} = 90^\circ$$.

Vậy $$P$$ di chuyển trên đường tròn đường kính $$AB$$, tâm là trung điểm của $$AB$$ có tọa độ $$I(3;\; 1)$$ và bán kính bằng

$$\frac{AB}{2} = \frac{\sqrt{(2 - 4)^2 + (3 + 1)^2}}{2} = \sqrt{5}.$$

**Bài toán 4.** Cho họ đường thẳng $$(d): y = mx - 2m - 5$$. Cho $$A(-4;\; 3)$$ kẻ đường thẳng đi qua $$A$$ vuông góc với $$(d)$$ tại $$H$$. Tính giá trị lớn nhất có thể của độ dài đoạn thẳng $$AH$$.

**Lời giải.** Làm tương tự như trên ta được đường thẳng $$(d)$$ luôn đi qua điểm cố định $$B(2;\; -5)$$.

Ta có $$AH \le AB = \sqrt{(2 + 4)^2 + (-5 - 3)^2} = 10$$.

Dấu bằng xảy ra khi đường thẳng $$(d)$$ vuông góc với $$AB$$.

Vậy giá trị lớn nhất của $$AH$$ là $$10$$ khi $$H$$ trùng với $$B$$.

## Bài tập

**Bài 1.** Cho họ đường thẳng $$(d): y = mx + 2m - 1$$. Gọi $$H$$ là hình chiếu của $$O$$ trên $$(d)$$. Tìm $$m$$ để độ dài đoạn thẳng $$OH$$ lớn nhất.

**Bài 2.** Cho các họ đường thẳng $$(d_1): mx + y - m = 0$$ và $$(d_2): x - my + 3 = 0$$ với $$m \ne 0$$. Chứng minh rằng giao điểm của $$d_1$$ và $$d_2$$ luôn nằm trên một đường tròn cố định. Xác định tâm và bán kính của đường tròn đó.
