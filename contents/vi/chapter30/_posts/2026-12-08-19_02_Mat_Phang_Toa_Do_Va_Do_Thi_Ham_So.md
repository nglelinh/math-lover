---
layout: post
title: "Mặt phẳng toạ độ và đồ thị của hàm số"
chapter: '30'
order: 2
lang: vi
categories:
- chapter30
lesson_type: required
excerpt: "Hệ trục toạ độ Oxy, xác định toạ độ một điểm M(x₀; y₀), bốn góc phần tư và đồ thị hàm số."
---

Để chỉ đúng vị trí một chiếc tàu trên biển hay một quân cờ trên bàn cờ vua, ta cần hai thông số: cột dọc và hàng ngang. Nhà toán học Pháp René Descartes đã dùng ý tưởng đó để tạo ra **hệ trục toạ độ $$Oxy$$**, biến mọi cặp số $$(x; y)$$ thành một điểm hình học và biến mọi công thức hàm số thành một **đường vẽ** trực quan.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết trục hoành $$Ox$$, trục tung $$Oy$$, gốc toạ độ $$O(0; 0)$$ và $$4$$ góc phần tư trên mặt phẳng toạ độ;
- đọc toạ độ của một điểm cho trước và xác định vị trí điểm $$M(x_0; y_0)$$ trên mặt phẳng toạ độ;
- hiểu khái niệm **đồ thị của hàm số** $$y = f(x)$$ và kiểm tra được một điểm có thuộc đồ thị hay không.

</div>

## Bài toán mở đầu

Tương truyền vào đầu thế kỉ XVII, khi đang nằm nghỉ và quan sát một con nhện bò trên trần nhà lát gạch vuông, René Descartes chợt nghĩ ra cách mô tả chính xác vị trí của con nhện ở mọi thời điểm: chỉ cần chọn một góc tường làm mốc, rồi đếm xem con nhện cách bức tường bên trái bao nhiêu ô gạch và cách bức tường phía trước bao nhiêu ô gạch.

Ngày nay, nếu một thiết bị định vị GPS báo vị trí của hai người bạn đang đứng tại $$(3; 2)$$ và $$(2; 3)$$ trên bản đồ lưới của công viên:

**Câu hỏi:** Hai vị trí $$(3; 2)$$ và $$(2; 3)$$ có trùng nhau không? Nếu ta muốn vẽ toàn bộ các cặp giá trị $$(x; y)$$ của một hàm số $$y = f(x)$$ lên lưới ô vuông đó, hình ảnh thu được sẽ cho ta biết điều gì?

## Trực giác và Khám phá

Để hai người bất kì đều hiểu đúng một vị trí trên mặt phẳng, ta cần hai "thước đo" đặt vuông góc với nhau tại điểm mốc $$O$$:
- Thước nằm ngang gọi là **trục hoành $$Ox$$** (chiều dương hướng sang phải).
- Thước thẳng đứng gọi là **trục tung $$Oy$$** (chiều dương hướng lên trên).

Khi viết toạ độ của điểm $$M$$ là $$(x_0; y_0)$$, quy ước bất di bất dịch là **"ngang trước, dọc sau"**:
- Số thứ nhất $$x_0$$ (**hoành độ**) cho biết đi sang phải ($$x_0 > 0$$) hay sang trái ($$x_0 < 0$$) bao nhiêu đơn vị từ gốc $$O$$.
- Số thứ hai $$y_0$$ (**tung độ**) cho biết đi lên trên ($$y_0 > 0$$) hay xuống dưới ($$y_0 < 0$$) bao nhiêu đơn vị.

Vì thế $$(3; 2)$$ (đi phải $$3$$, lên $$2$$) hoàn toàn khác với $$(2; 3)$$ (đi phải $$2$$, lên $$3$$). Hai trục $$Ox$$ và $$Oy$$ chia mặt phẳng thành **$$4$$ góc phần tư** đánh số I, II, III, IV ngược chiều kim đồng hồ, bắt đầu từ góc trên bên phải (nơi cả $$x$$ và $$y$$ đều dương).

Hãy bấm vào bất kì vị trí nào trên lưới toạ độ dưới đây để đặt điểm $$M(x_0; y_0)$$ và quan sát hoành độ, tung độ cùng góc phần tư tương ứng:

{% include interactive-frame.html path="interactives/chapter30/coordinate-plane.html" title="Minh hoạ: Mặt phẳng toạ độ Oxy" description="Bấm lên lưới để xác định toạ độ điểm M(x₀; y₀) và vị trí góc phần tư." height="450px" %}

Từ đây, liên kết giữa **Đại số** và **Hình học** được mở ra: mỗi cặp $$(x; f(x))$$ của một hàm số ứng với một điểm trên mặt phẳng $$Oxy$$. Tập hợp tất cả các điểm ấy tạo thành **đồ thị của hàm số**, giúp ta "nhìn thấy" hàm số tăng, giảm hay đạt giá trị lớn nhất ở đâu chỉ bằng một cái liếc mắt.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Mặt phẳng toạ độ $$Oxy$$ và toạ độ một điểm).**
- Trên mặt phẳng, vẽ hai trục số $$Ox$$ và $$Oy$$ vuông góc với nhau tại gốc $$O$$ của mỗi trục. Khi đó ta có **hệ trục toạ độ $$Oxy$$**; mặt phẳng có hệ trục toạ độ $$Oxy$$ gọi là **mặt phẳng toạ độ $$Oxy$$**.
- $$Ox$$ gọi là **trục hoành**, $$Oy$$ gọi là **trục tung**, điểm $$O(0; 0)$$ gọi là **gốc toạ độ**.
- Với mỗi điểm $$M$$ trên mặt phẳng toạ độ, kẻ các đường vuông góc tới $$Ox$$ và $$Oy$$ cắt hai trục lần lượt tại $$x_0$$ và $$y_0$$. Cặp số có thứ tự $$(x_0; y_0)$$ gọi là **toạ độ của điểm $$M$$**, kí hiệu $$M(x_0; y_0)$$, trong đó $$x_0$$ là **hoành độ** và $$y_0$$ là **tung độ**.
</div>

<div class="textbook-statement" markdown="1">
**Tính chất 1 (Dấu của toạ độ trong 4 góc phần tư và trên hai trục).** Hai trục toạ độ chia mặt phẳng thành bốn góc phần tư I, II, III, IV (không kể các điểm nằm trên hai trục):

| Vị trí của điểm $$M(x_0; y_0)$$ | Dấu hoành độ $$x_0$$ | Dấu tung độ $$y_0$$ | Ví dụ |
|---|---|---|---|
| Góc phần tư thứ I | $$x_0 > 0$$ | $$y_0 > 0$$ | $$A(2; 3)$$ |
| Góc phần tư thứ II | $$x_0 < 0$$ | $$y_0 > 0$$ | $$B(-2; 3)$$ |
| Góc phần tư thứ III | $$x_0 < 0$$ | $$y_0 < 0$$ | $$C(-2; -3)$$ |
| Góc phần tư thứ IV | $$x_0 > 0$$ | $$y_0 < 0$$ | $$D(2; -3)$$ |
| Nằm trên trục hoành $$Ox$$ | $$x_0$$ tuỳ ý | $$y_0 = 0$$ | $$E(-4; 0)$$ |
| Nằm trên trục tung $$Oy$$ | $$x_0 = 0$$ | $$y_0$$ tuỳ ý | $$F(0; 5)$$ |

</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Đồ thị của hàm số).** **Đồ thị của hàm số** $$y = f(x)$$ là tập hợp **tất cả các điểm** biểu diễn các cặp giá trị tương ứng $$(x; f(x))$$ trên mặt phẳng toạ độ $$Oxy$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Kiểm tra điểm thuộc đồ thị).** Điểm $$M(x_0; y_0)$$ thuộc đồ thị hàm số $$y = f(x)$$ khi và chỉ khi toạ độ của nó thoả mãn công thức hàm số, tức là:

$$y_0 = f(x_0).$$

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi thường gặp cần tránh:**
1. **Viết ngược thứ tự $$(y_0; x_0)$$:** Luôn nhớ **hoành độ $$x_0$$ viết trước, tung độ $$y_0$$ viết sau**. Điểm nằm trên trục hoành có $$y = 0$$ (ví dụ $$(5; 0)$$), nhiều bạn hay nhầm thành $$(0; 5)$$ (điểm này lại nằm trên trục tung!).
2. **Đánh số nhầm góc phần tư:** Các góc phần tư I, II, III, IV được đánh số **ngược chiều kim đồng hồ** từ góc trên bên phải, không phải theo chiều kim đồng hồ.
3. **Ngộ nhận mọi đồ thị đều là đường liền nét:** Nếu hàm số chỉ cho bởi một bảng gồm $$5$$ cặp số rời rạc thì đồ thị của nó chỉ gồm đúng $$5$$ điểm rời rạc đó, không tự ý nối các điểm lại nếu không có công thức trên khoảng liên tục.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Xác định vị trí các điểm trên mặt phẳng toạ độ).** Cho các điểm $$A(-3; 4)$$, $$B(0; -2)$$, $$C(5; -1)$$, $$D(-2; -4)$$, $$E(4; 0)$$. Hãy cho biết mỗi điểm nằm ở góc phần tư nào hoặc trên trục nào.

**Lời giải.**
- $$A(-3; 4)$$ có $$x_A = -3 < 0$$ và $$y_A = 4 > 0 \implies A$$ thuộc **góc phần tư thứ II**.
- $$B(0; -2)$$ có hoành độ $$x_B = 0 \implies B$$ nằm trên **trục tung $$Oy$$** (phía dưới gốc $$O$$).
- $$C(5; -1)$$ có $$x_C = 5 > 0$$ và $$y_C = -1 < 0 \implies C$$ thuộc **góc phần tư thứ IV**.
- $$D(-2; -4)$$ có $$x_D = -2 < 0$$ và $$y_D = -4 < 0 \implies D$$ thuộc **góc phần tư thứ III**.
- $$E(4; 0)$$ có tung độ $$y_E = 0 \implies E$$ nằm trên **trục hoành $$Ox$$** (bên phải gốc $$O$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Kiểm tra điểm thuộc đồ thị hàm số).** Cho hàm số $$y = f(x) = -3x + 2$$. Trong các điểm $$P(0; 2)$$, $$Q(1; -1)$$, $$R(-1; 5)$$, $$S(2; -3)$$, điểm nào thuộc đồ thị hàm số đã cho?

**Lời giải.** Thay hoành độ $$x_0$$ của từng điểm vào công thức $$f(x) = -3x + 2$$ rồi so sánh với tung độ $$y_0$$:
- Tại $$P(0; 2)$$: $$f(0) = -3 \cdot 0 + 2 = 2 = y_P \implies P$$ **thuộc** đồ thị.
- Tại $$Q(1; -1)$$: $$f(1) = -3 \cdot 1 + 2 = -1 = y_Q \implies Q$$ **thuộc** đồ thị.
- Tại $$R(-1; 5)$$: $$f(-1) = -3 \cdot (-1) + 2 = 3 + 2 = 5 = y_R \implies R$$ **thuộc** đồ thị.
- Tại $$S(2; -3)$$: $$f(2) = -3 \cdot 2 + 2 = -4 \neq -3 \implies S$$ **không thuộc** đồ thị.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm tung độ / hoành độ khi biết điểm thuộc đồ thị).** Biết điểm $$M(m; -7)$$ và điểm $$N(3; n)$$ cùng thuộc đồ thị của hàm số $$y = 2x - 1$$. Tìm $$m$$ và $$n$$.

**Lời giải.**
- Vì $$M(m; -7)$$ thuộc đồ thị $$y = 2x - 1$$, thay $$x = m, y = -7$$:

$$-7 = 2m - 1 \implies 2m = -6 \implies m = -3.$$

- Vì $$N(3; n)$$ thuộc đồ thị $$y = 2x - 1$$, thay $$x = 3, y = n$$:

$$n = 2 \cdot 3 - 1 = 5.$$

Vậy $$m = -3$$ và $$n = 5$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Hình học trên mặt phẳng toạ độ).** Trên mặt phẳng toạ độ $$Oxy$$, cho ba điểm $$A(1; 2)$$, $$B(5; 2)$$, $$C(6; 5)$$.
a) Tìm toạ độ điểm $$D$$ để tứ giác $$ABCD$$ là hình bình hành.
b) Tính diện tích hình bình hành $$ABCD$$.

**Lời giải.**
a) Nhận thấy $$A(1; 2)$$ và $$B(5; 2)$$ có cùng tung độ $$y = 2$$, nên cạnh $$AB$$ nằm ngang và có độ dài $$AB = 5 - 1 = 4$$.
Để $$ABCD$$ là hình bình hành thì cạnh $$DC$$ phải song song và bằng $$AB$$ (cùng hướng từ $$D$$ sang $$C$$ như từ $$A$$ sang $$B$$). Do đó $$D$$ có cùng tung độ với $$C$$ ($$y_D = 5$$) và hoành độ nhỏ hơn hoành độ của $$C$$ đúng $$4$$ đơn vị:

$$x_D = 6 - 4 = 2.$$

Vậy $$D(2; 5)$$.

b) Chiều cao của hình bình hành $$ABCD$$ ứng với đáy $$AB$$ là khoảng cách giữa hai đường thẳng nằm ngang $$y = 2$$ và $$y = 5$$, bằng $$h = 5 - 2 = 3$$.
Diện tích hình bình hành là:

$$S_{ABCD} = AB \cdot h = 4 \cdot 3 = 12 \text{ (đơn vị diện tích)}.$$

</div>

## Ứng dụng

Hệ trục toạ độ $$Oxy$$ và khái niệm đồ thị hàm số xuất hiện ở hầu hết các lĩnh vực công nghệ và khoa học:

- **Đồ hoạ máy tính và Thiết kế game:** Màn hình điện thoại hay máy tính thực chất là một lưới toạ độ các điểm ảnh (pixel). Khi lập trình nhân vật di chuyển hoặc vẽ đường đạn bay theo công thức $$y = f(x)$$, máy tính liên tục tính toạ độ $$(x; y)$$ rồi tô màu lên các điểm ảnh tương ứng.
- **Định vị và Bản đồ số:** Kinh độ và vĩ độ trên Trái Đất chính là một hệ toạ độ cầu mở rộng từ ý tưởng của Descartes, giúp ứng dụng bản đồ xác định vị trí và chỉ đường chính xác.
- **Y học và Thể thao:** Máy đo điện tâm đồ (ECG) hay đồng hồ thông minh vẽ đồ thị nhịp tim theo thời gian $$t$$: trục hoành biểu diễn thời gian, trục tung biểu diễn cường độ tín hiệu hoặc nhịp tim, giúp bác sĩ phát hiện bất thường ngay lập tức.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa vị trí các điểm trên mặt phẳng tọa độ Oxy và 4 góc phần tư]({{ site.baseurl }}/public/images/chapter30/ex_19_02_quadrants_pts.svg)

**Bài 1.** Xác định góc phần tư hoặc trục toạ độ chứa các điểm sau: $$E(-5; 2)$$, $$F(3; -4)$$, $$G(0; 7)$$, $$H(-1; -6)$$, $$K(-3; 0)$$.

<details markdown="1">
<summary>Đáp án</summary>

- $$E(-5; 2)$$: góc phần tư thứ II.
- $$F(3; -4)$$: góc phần tư thứ IV.
- $$G(0; 7)$$: trục tung $$Oy$$.
- $$H(-1; -6)$$: góc phần tư thứ III.
- $$K(-3; 0)$$: trục hoành $$Ox$$.

</details>

**Bài 2.** Cho hàm số $$y = f(x) = x^2 - 2$$.
a) Tính $$f(-2), f(0), f(3)$$ rồi viết ra $$3$$ điểm thuộc đồ thị của hàm số.
b) Điểm $$A(2; 2)$$ và điểm $$B(-1; 1)$$ có thuộc đồ thị hàm số này không?

<details markdown="1">
<summary>Đáp án</summary>

a) $$f(-2) = (-2)^2 - 2 = 2$$; $$f(0) = -2$$; $$f(3) = 3^2 - 2 = 7$$. Ba điểm thuộc đồ thị là $$(-2; 2)$$, $$(0; -2)$$, $$(3; 7)$$.
b) Với $$A(2; 2)$$: $$f(2) = 2^2 - 2 = 2 \implies A$$ **thuộc** đồ thị.
Với $$B(-1; 1)$$: $$f(-1) = (-1)^2 - 2 = -1 \neq 1 \implies B$$ **không thuộc** đồ thị.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa đối xứng điểm M(3;-4) qua trục Ox, Oy và gốc O]({{ site.baseurl }}/public/images/chapter30/ex_19_02_symmetry_oxy.svg)

**Bài 3.** Trên mặt phẳng toạ độ $$Oxy$$, cho điểm $$M(3; -4)$$.
a) Tìm toạ độ điểm $$M_1$$ đối xứng với $$M$$ qua trục hoành $$Ox$$.
b) Tìm toạ độ điểm $$M_2$$ đối xứng với $$M$$ qua trục tung $$Oy$$.
c) Tìm toạ độ điểm $$M_3$$ đối xứng với $$M$$ qua gốc toạ độ $$O$$.

<details markdown="1">
<summary>Đáp án</summary>

- Đối xứng qua $$Ox$$: giữ nguyên hoành độ, đổi dấu tung độ $$\implies M_1(3; 4)$$.
- Đối xứng qua $$Oy$$: giữ nguyên tung độ, đổi dấu hoành độ $$\implies M_2(-3; -4)$$.
- Đối xứng qua gốc $$O$$: đổi dấu cả hai toạ độ $$\implies M_3(-3; 4)$$.

</details>

**Bài 4.** Tìm điều kiện của $$k$$ để điểm $$P(k - 2; 2k + 6)$$ nằm trên:
a) trục hoành $$Ox$$; $$\qquad$$ b) trục tung $$Oy$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$P \in Ox \iff y_P = 0 \iff 2k + 6 = 0 \iff k = -3$$ (khi đó $$P(-5; 0)$$).
b) $$P \in Oy \iff x_P = 0 \iff k - 2 = 0 \iff k = 2$$ (khi đó $$P(0; 10)$$).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Trên mặt phẳng toạ độ $$Oxy$$, chứng minh rằng không có đường thẳng nào đồng thời cắt trục $$Oy$$ tại hai điểm phân biệt $$A(0; y_1)$$ và $$B(0; y_2)$$ ($$y_1 \neq y_2$$) mà vẫn là đồ thị của một hàm số $$y = f(x)$$.

<details markdown="1">
<summary>Đáp án</summary>

Nếu một hình vẽ là đồ thị của hàm số $$y = f(x)$$ và chứa cả hai điểm $$A(0; y_1)$$ và $$B(0; y_2)$$ với $$y_1 \neq y_2$$, thì tại cùng một giá trị đầu vào $$x = 0$$, ta thu được **hai** giá trị đầu ra khác nhau là $$y_1$$ và $$y_2$$. Điều này mâu thuẫn với định nghĩa hàm số (mỗi $$x$$ chỉ ứng với duy nhất một $$y$$). Vậy không thể có hàm số $$y = f(x)$$ nào có đồ thị cắt $$Oy$$ tại hai điểm phân biệt.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 6.** Trong hình vẽ bên dưới (mô tả bằng lời), một đường tròn tâm $$O(0; 0)$$ bán kính $$R = 5$$ đi qua các điểm $$(5; 0)$$, $$(0; 5)$$, $$(-5; 0)$$, $$(0; -5)$$, $$(3; 4)$$, $$(3; -4)$$. Đường tròn này có phải là đồ thị của một hàm số $$y = f(x)$$ không? Hãy giải thích bằng quy tắc đường thẳng đứng (vẽ một đường thẳng song song với $$Oy$$).

<details markdown="1">
<summary>Đáp án</summary>

**Không phải đồ thị của một hàm số $$y = f(x)$$.** Đường thẳng đứng $$x = 3$$ (song song với $$Oy$$) cắt đường tròn tại hai điểm $$(3; 4)$$ và $$(3; -4)$$. Nghĩa là với cùng một giá trị $$x = 3$$ có hai giá trị $$y$$ khác nhau ($$4$$ và $$-4$$), vi phạm định nghĩa hàm số. (Tổng quát hơn: một đường cong trên mặt phẳng $$Oxy$$ là đồ thị của một hàm số $$y = f(x)$$ khi và chỉ khi mọi đường thẳng đứng đều cắt nó tại **tối đa một điểm**.)

</details>

### Bậc 5: Khám phá mở rộng

**Bài 7 (Câu hỏi mở).** Hãy tưởng tượng em đang thiết kế một trò chơi "Bắn tàu" (Battleship) trên mặt phẳng toạ độ $$Oxy$$ giới hạn từ $$-5$$ đến $$5$$ trên cả hai trục.
1. Nếu một chiếc tàu dài $$3$$ đơn vị đặt chéo qua các điểm $$(1; 1)$$, $$(2; 2)$$, $$(3; 3)$$, em có thể viết một công thức hàm số $$y = f(x)$$ đi qua cả $$3$$ điểm đó không?
2. Làm thế nào để viết công thức mô tả một chiếc tàu đặt thẳng đứng tại $$x = 2$$ từ $$y = -1$$ đến $$y = 2$$, và tại sao khi đó không viết được dưới dạng $$y = f(x)$$?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho các điểm $$A(3; -2)$$, $$B(0; 5)$$, $$C(-4; -1)$$, $$D(-2; 0)$$. Điểm nào nằm trên trục tung, điểm nào nằm trên trục hoành?

<details markdown="1">
<summary>Đáp án</summary>

- Điểm $$B(0; 5)$$ có hoành độ bằng $$0$$ nên nằm trên **trục tung $$Oy$$**.
- Điểm $$D(-2; 0)$$ có tung độ bằng $$0$$ nên nằm trên **trục hoành $$Ox$$**.

</details>

**Bài tập 2 (Thông hiểu).** Trong các điểm $$M(1; 3)$$, $$N(-2; -5)$$, $$P(2; 5)$$, điểm nào thuộc đồ thị hàm số $$y = 2x + 1$$?

<details markdown="1">
<summary>Đáp án</summary>

- $$M(1; 3)$$: $$2 \cdot 1 + 1 = 3$$ (đúng) $$\implies M$$ **thuộc** đồ thị.
- $$N(-2; -5)$$: $$2 \cdot (-2) + 1 = -3 \neq -5 \implies N$$ không thuộc.
- $$P(2; 5)$$: $$2 \cdot 2 + 1 = 5$$ (đúng) $$\implies P$$ **thuộc** đồ thị.

</details>

**Bài tập 3 (Vận dụng).** Trên mặt phẳng toạ độ $$Oxy$$, vẽ hình chữ nhật $$ABCD$$ biết $$A(1; 1)$$, $$B(5; 1)$$, $$C(5; 4)$$. Tìm toạ độ đỉnh $$D$$ và tính diện tích hình chữ nhật $$ABCD$$.

<details markdown="1">
<summary>Đáp án</summary>

Đỉnh $$D$$ có hoành độ bằng $$x_A = 1$$ và tung độ bằng $$y_C = 4$$, nên $$D(1; 4)$$.
Chiều dài $$AB = 5 - 1 = 4$$, chiều rộng $$BC = 4 - 1 = 3$$. Diện tích $$ABCD$$ bằng $$4 \cdot 3 = 12$$ (đơn vị diện tích).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Trên mặt phẳng toạ độ $$Oxy$$, toạ độ điểm $$M(x_0; y_0)$$ luôn viết **hoành độ $$x_0$$ trước, tung độ $$y_0$$ sau**.
- Điểm trên $$Ox$$ có tung độ $$y = 0$$; điểm trên $$Oy$$ có hoành độ $$x = 0$$; $$4$$ góc phần tư I, II, III, IV đánh số ngược chiều kim đồng hồ.
- **Đồ thị hàm số** $$y = f(x)$$ là tập hợp tất cả các điểm $$(x; f(x))$$ trên mặt phẳng $$Oxy$$; điểm $$M(x_0; y_0)$$ thuộc đồ thị $$\iff y_0 = f(x_0)$$.
</div>
