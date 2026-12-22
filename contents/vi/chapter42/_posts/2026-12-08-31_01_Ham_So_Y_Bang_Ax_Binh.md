---
layout: post
title: "Hàm số y = ax² (a ≠ 0)"
chapter: '42'
order: 1
lang: vi
categories:
- chapter42
lesson_type: required
excerpt: "Tính chất đồng biến, nghịch biến của hàm số y = ax² và cách vẽ đồ thị parabola đi qua gốc toạ độ O(0; 0)."
---

Quỹ đạo một quả bóng rổ bay vào rổ hay đường cong dây cáp của cây cầu treo không phải là đường thẳng, mà là một đường cong đối xứng tuyệt đẹp gọi là **parabol**. Dạng cơ bản và quan trọng nhất của đường cong này trong chương trình Toán lớp 9 chính là đồ thị hàm số $$y = ax^2$$ ($$a \neq 0$$).

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết tính chất đồng biến, nghịch biến của hàm số $$y = ax^2$$ ($$a \neq 0$$) trên hai khoảng $$x < 0$$ và $$x > 0$$;
- lập bảng giá trị và vẽ chính xác đồ thị **parabol** $$y = ax^2$$ ($$a \neq 0$$) qua $$5$$ điểm đối xứng;
- xác định trục đối xứng, đỉnh $$O(0; 0)$$, chiều bề lõm và giá trị lớn nhất / nhỏ nhất của hàm số trên một đoạn cho trước;
- vận dụng hàm số $$y = ax^2$$ để giải quyết một số bài toán thực tế về cầu vòm, cổng chào và quỹ đạo.

</div>

## Bài toán mở đầu

Một cây cầu vòm bằng thép bắc qua kênh đào có phần vòm cong hình parabol với phương trình $$y = -\dfrac{1}{10}x^2$$ (đơn vị mét), trong đó gốc toạ độ $$O(0; 0)$$ đặt tại điểm cao nhất của vòm cầu và trục $$Oy$$ hướng thẳng đứng lên trên. Hai chân vòm cầu đặt trên hai mố bê tông nằm ở độ cao $$y = -6{,}4\text{ m}$$ so với đỉnh vòm.

Một sà lan chở hàng có bề rộng thân tàu là $$18\text{ m}$$ muốn đi qua gầm cầu ngay giữa lòng kênh.

**Câu hỏi:** Khoảng cách giữa hai chân vòm cầu ở độ cao $$y = -6{,}4\text{ m}$$ là bao nhiêu mét, và chiếc sà lan rộng $$18\text{ m}$$ có đủ chỗ đi lọt qua gầm cầu hay không?

## Trực giác và Khám phá

Với hàm số bậc nhất $$y = ax + b$$, khi $$x$$ tăng thêm $$1$$ đơn vị thì $$y$$ luôn tăng (hoặc giảm) một lượng không đổi là $$a$$, nên đồ thị là một **đường thẳng** có độ dốc cố định.

Nhưng với $$y = ax^2$$, sự thay đổi diễn ra theo **bình phương** của $$x$$:
- Vì $$(-x)^2 = x^2$$ với mọi $$x$$, nên tại hai giá trị đối nhau $$x$$ và $$-x$$, tung độ $$y$$ luôn **bằng nhau**. Điều đó giải thích vì sao đồ thị luôn **đối xứng hoàn toàn qua trục tung $$Oy$$** — chỉ cần biết nhánh bên phải ($$x > 0$$), ta lật đối xứng qua $$Oy$$ là có ngay nhánh bên trái ($$x < 0$$).
- Khi $$\vert x\vert$$ tăng từ $$0$$ lên $$1, 2, 3, \dots$$, giá trị $$x^2$$ tăng rất nhanh ($$0, 1, 4, 9, \dots$$). Do đó đồ thị không đi thẳng mà uốn cong dần lên trên (nếu $$a > 0$$) hoặc cong chúc xuống dưới (nếu $$a < 0$$).
- Đặc biệt, dấu của hệ số $$a$$ quyết định toàn bộ "chiều mở" của parabol: $$a > 0$$ thì $$y \ge 0$$ (cả parabol nằm phía trên trục hoành $$Ox$$, đỉnh $$O(0; 0)$$ là đáy thấp nhất); $$a < 0$$ thì $$y \le 0$$ (cả parabol nằm phía dưới trục hoành $$Ox$$, đỉnh $$O(0; 0)$$ là đỉnh cao nhất).

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Tính chất biến thiên của hàm số $$y = ax^2$$, $$a \neq 0$$).** Hàm số $$y = ax^2$$ ($$a \neq 0$$) xác định với mọi giá trị của $$x$$ thuộc $$\mathbb{R}$$:

- Nếu **$$a > 0$$**: hàm số **nghịch biến** khi $$x < 0$$ và **đồng biến** khi $$x > 0$$. Giá trị nhỏ nhất của hàm số là $$y = 0$$ (đạt tại $$x = 0$$).
- Nếu **$$a < 0$$**: hàm số **đồng biến** khi $$x < 0$$ và **nghịch biến** khi $$x > 0$$. Giá trị lớn nhất của hàm số là $$y = 0$$ (đạt tại $$x = 0$$).
</div>

<div class="textbook-statement" markdown="1">
**Tính chất 2 (Đồ thị của hàm số $$y = ax^2$$, $$a \neq 0$$).** Đồ thị của hàm số $$y = ax^2$$ ($$a \neq 0$$) là một đường cong đi qua gốc toạ độ $$O(0; 0)$$ và nhận trục tung $$Oy$$ làm **trục đối xứng**. Đường cong đó gọi là một **parabol** với đỉnh $$O$$:

- Nếu **$$a > 0$$**: đồ thị nằm phía **trên** trục hoành (bề lõm hướng lên trên), $$O(0; 0)$$ là điểm **thấp nhất** của đồ thị.
- Nếu **$$a < 0$$**: đồ thị nằm phía **dưới** trục hoành (bề lõm hướng xuống dưới), $$O(0; 0)$$ là điểm **cao nhất** của đồ thị.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Nối các điểm bằng đoạn thẳng gấp khúc:** Parabol là một đường cong trơn đi qua gốc $$O$$, tuyệt đối không dùng thước thẳng nối $$5$$ điểm thành đường gấp khúc chữ V.
- **Tính nhầm bình phương số âm:** Với $$y = -2x^2$$ tại $$x = -3$$, ta có $$y = -2 \cdot (-3)^2 = -2 \cdot 9 = -18$$, không phải $$(-2 \cdot (-3))^2 = 36$$ hay $$-2 \cdot (-9) = 18$$.
- **Quên tính đối xứng khi tìm giá trị lớn nhất / nhỏ nhất trên đoạn $$[m; n]$$ chứa $$0$$:** Khi $$x \in [-2; 3]$$, giá trị cực trị tại đỉnh $$O(0; 0)$$ luôn nằm trong đoạn, không thể chỉ thay hai đầu mút $$x = -2$$ và $$x = 3$$ rồi kết luận ngay giá trị nhỏ nhất (hoặc lớn nhất).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Lập bảng giá trị và vẽ đồ thị parabol).** Vẽ đồ thị của hàm số $$y = \dfrac{1}{2}x^2$$.

*Lời giải.*

Lập bảng giá trị gồm $$5$$ điểm đối xứng qua trục $$Oy$$:

| $$x$$ | $$-2$$ | $$-1$$ | $$0$$ | $$1$$ | $$2$$ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| $$y = \dfrac{1}{2}x^2$$ | $$2$$ | $$0{,}5$$ | $$0$$ | $$0{,}5$$ | $$2$$ |

Trên mặt phẳng toạ độ $$Oxy$$, ta đánh dấu $$5$$ điểm $$(-2; 2)$$, $$(-1; 0{,}5)$$, $$(0; 0)$$, $$(1; 0{,}5)$$, $$(2; 2)$$ rồi vẽ đường cong trơn đi qua cả $$5$$ điểm đó, đỉnh ở $$O(0; 0)$$ và bề lõm quay lên trên (vì $$a = \dfrac{1}{2} > 0$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Xét chiều biến thiên và giá trị lớn nhất, nhỏ nhất).** Cho hàm số $$y = -x^2$$.
a) Hàm số đồng biến, nghịch biến trên những khoảng nào?
b) Tìm giá trị lớn nhất và giá trị nhỏ nhất của $$y$$ khi $$x \in [-2; 3]$$.

*Lời giải.*

a) Vì $$a = -1 < 0$$ nên hàm số **đồng biến** khi $$x < 0$$ và **nghịch biến** khi $$x > 0$$.

b) Khi $$x \in [-2; 3]$$:
- Trên đoạn $$[-2; 0]$$ hàm số đồng biến nên giá trị tăng từ $$y(-2) = -(-2)^2 = -4$$ lên $$y(0) = 0$$.
- Trên đoạn $$[0; 3]$$ hàm số nghịch biến nên giá trị giảm từ $$y(0) = 0$$ xuống $$y(3) = -3^2 = -9$$.

Vậy trên $$[-2; 3]$$, **giá trị lớn nhất** của hàm số là $$y_{\max} = 0$$ (tại $$x = 0$$) và **giá trị nhỏ nhất** là $$y_{\min} = -9$$ (tại $$x = 3$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Xác định hệ số $$a$$ và tìm điểm thuộc đồ thị).** Biết đồ thị hàm số $$y = ax^2$$ ($$a \neq 0$$) đi qua điểm $$A(2; -12)$$.
a) Tìm hệ số $$a$$.
b) Tìm toạ độ các điểm thuộc đồ thị có tung độ bằng $$-27$$.

*Lời giải.*

a) Vì đồ thị đi qua $$A(2; -12)$$ nên thay $$x = 2, y = -12$$ vào công thức hàm số:

$$-12 = a \cdot 2^2 = 4a \implies a = -3.$$

Vậy hàm số cần tìm là $$y = -3x^2$$.

b) Thay $$y = -27$$ vào $$y = -3x^2$$:

$$-3x^2 = -27 \iff x^2 = 9 \iff x = 3 \text{ hoặc } x = -3.$$

Vậy có hai điểm thoả mãn là $$B(3; -27)$$ và $$B'(-3; -27)$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Giải bài toán mở đầu — kiểm tra độ rộng vòm cầu).** Xét vòm cầu hình parabol $$y = -\dfrac{1}{10}x^2$$ với hai chân cầu ở độ cao $$y = -6{,}4\text{ m}$$. Tính khoảng cách giữa hai chân cầu và kết luận xem sà lan rộng $$18\text{ m}$$ có đi qua được không.

*Lời giải.*

Thay $$y = -6{,}4$$ vào phương trình parabol:

$$-\dfrac{1}{10}x^2 = -6{,}4 \iff x^2 = 64 \iff x = 8 \text{ hoặc } x = -8.$$

Hai chân vòm cầu nằm tại các hoành độ $$x = -8\text{ m}$$ và $$x = 8\text{ m}$$, nên khoảng cách giữa hai chân cầu là $$8 - (-8) = 16\text{ m}$$.

Vì $$16\text{ m} < 18\text{ m}$$ nên chiếc sà lan rộng $$18\text{ m}$$ **không thể** đi lọt qua gầm cầu này.
</div>

## Ứng dụng

- **Kiến trúc cầu vòm và cổng chào:** Dạng parabol giúp phân bổ lực nén dọc theo đường cong xuống hai mố cầu rất hiệu quả; phương trình $$y = ax^2$$ cho phép kĩ sư tính chính xác độ cao thông thuyền tại mọi vị trí ngang trên sông.
- **Chảo thu sóng vệ tinh và đèn pha ô tô:** Mặt cắt của gương phản xạ parabol có tính chất quang học đặc biệt: mọi tia sáng hoặc sóng vô tuyến chiếu song song với trục đối xứng $$Oy$$ sau khi phản xạ đều hội tụ về một điểm duy nhất (tiêu điểm).
- **Chuyển động rơi tự do và ném ngang:** Quãng đường rơi tự do của một vật bỏ qua sức cản không khí được mô tả bởi $$s = \dfrac{1}{2}gt^2$$ ($$g \approx 9{,}8\text{ m/s}^2$$), là một ứng dụng trực tiếp của hàm số $$y = ax^2$$ với $$t \ge 0$$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa giao điểm parabol y = x² và đường thẳng y = 2x + 3]({{ site.baseurl }}/public/images/chapter42/ex_31_01_parabola_line.svg)

1. Cho hàm số $$y = 3x^2$$. Tính giá trị của $$y$$ khi $$x = -2$$, $$x = 0$$ và $$x = \dfrac{1}{3}$$.

<details markdown="1">
<summary>Đáp án</summary>

- Với $$x = -2$$: $$y = 3 \cdot (-2)^2 = 12$$.
- Với $$x = 0$$: $$y = 3 \cdot 0^2 = 0$$.
- Với $$x = \dfrac{1}{3}$$: $$y = 3 \cdot \left(\dfrac{1}{3}\right)^2 = \dfrac{1}{3}$$.

</details>

2. Tìm toạ độ các giao điểm của parabol $$(P): y = x^2$$ và đường thẳng $$(d): y = 2x + 3$$.

<details markdown="1">
<summary>Đáp án</summary>

Phương trình hoành độ giao điểm: $$x^2 = 2x + 3 \iff x^2 - 2x - 3 = 0 \iff (x + 1)(x - 3) = 0$$.
- Với $$x = -1 \implies y = 1 \implies$$ giao điểm $$(-1; 1)$$.
- Với $$x = 3 \implies y = 9 \implies$$ giao điểm $$(3; 9)$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa bẫy tính đơn điệu của hàm y = 2x² khi x âm và x dương]({{ site.baseurl }}/public/images/chapter42/ex_31_01_parabola_mono_trap.svg)

1. Một học sinh khẳng định: *"Hàm số $$y = 2x^2$$ luôn đồng biến vì hệ số $$a = 2 > 0$$."* Khẳng định đó đúng hay sai? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

**Sai.** Hệ số $$a = 2 > 0$$ chỉ bảo đảm hàm số **đồng biến khi $$x > 0$$**; còn khi $$x < 0$$ thì hàm số **nghịch biến** (ví dụ $$x$$ tăng từ $$-2$$ lên $$-1$$ nhưng $$y$$ lại giảm từ $$8$$ xuống $$2$$).

</details>

2. Cho điểm $$A(x_0; y_0)$$ thuộc đồ thị $$(P): y = ax^2$$ ($$a \neq 0$$). Hỏi điểm $$A'(-x_0; y_0)$$ và điểm $$B(-x_0; -y_0)$$ có nhất thiết thuộc $$(P)$$ không?

<details markdown="1">
<summary>Đáp án</summary>

- Điểm $$A'(-x_0; y_0)$$ **luôn thuộc $$(P)$$** vì $$a(-x_0)^2 = ax_0^2 = y_0$$ (tính đối xứng qua $$Oy$$).
- Điểm $$B(-x_0; -y_0)$$ **không nhất thiết thuộc $$(P)$$**: để $$B$$ thuộc $$(P)$$ cần $$a(-x_0)^2 = -y_0 \iff y_0 = -y_0 \iff y_0 = 0$$, tức là chỉ đúng tại gốc toạ độ $$O(0; 0)$$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Cho parabol $$(P): y = -\dfrac{1}{2}x^2$$ và đường thẳng $$(d): y = x - 4$$. Tìm toạ độ hai giao điểm $$A, B$$ của $$(P)$$ và $$(d)$$, rồi tính diện tích $$\triangle OAB$$.

<details markdown="1">
<summary>Đáp án</summary>

Phương trình hoành độ giao điểm: $$-\dfrac{1}{2}x^2 = x - 4 \iff x^2 + 2x - 8 = 0 \iff (x - 2)(x + 4) = 0$$.
Suy ra hai giao điểm là $$A(2; -2)$$ và $$B(-4; -8)$$.
Đường thẳng $$(d): y = x - 4$$ cắt trục tung $$Oy$$ tại $$C(0; -4)$$, nên $$OC = 4$$.
Vì $$A$$ và $$B$$ nằm về hai phía của trục tung $$Oy$$:

$$S_{\triangle OAB} = S_{\triangle OAC} + S_{\triangle OBC} = \dfrac{1}{2} \cdot OC \cdot \lvert x_A \rvert + \dfrac{1}{2} \cdot OC \cdot \lvert x_B \rvert = \dfrac{1}{2} \cdot 4 \cdot 2 + \dfrac{1}{2} \cdot 4 \cdot 4 = 4 + 8 = 12\text{ (đvdt)}.$$

</details>

2. Tìm $$m$$ để đồ thị hàm số $$y = (2m - 1)x^2$$ nằm phía trên trục hoành và đi qua điểm $$M(-2; 12)$$.

<details markdown="1">
<summary>Đáp án</summary>

Đồ thị đi qua $$M(-2; 12) \implies 12 = (2m - 1) \cdot (-2)^2 = 4(2m - 1) \implies 2m - 1 = 3 \implies m = 2$$.
Kiểm tra điều kiện nằm phía trên trục hoành: $$a = 2m - 1 = 3 > 0$$ (thoả mãn). Vậy $$m = 2$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh hai hàm số cơ bản ở bậc THCS là $$y = ax$$ ($$a \neq 0$$) và $$y = ax^2$$ ($$a \neq 0$$) qua bảng sau, rồi giải thích vì sao $$y = ax$$ giữ nguyên chiều biến thiên trên toàn bộ $$\mathbb{R}$$, còn $$y = ax^2$$ luôn đổi chiều biến thiên tại $$x = 0$$:

| Tiêu chí | Hàm số $$y = ax$$ ($$a \neq 0$$) | Hàm số $$y = ax^2$$ ($$a \neq 0$$) |
| :--- | :--- | :--- |
| Hình dạng đồ thị | Đường thẳng qua $$O(0; 0)$$ | Đường cong parabol đỉnh $$O(0; 0)$$ |
| Tính đối xứng | Đối xứng qua gốc $$O(0; 0)$$ | Đối xứng qua trục tung $$Oy$$ |
| Chiều biến thiên | Luôn đồng biến ($$a > 0$$) hoặc luôn nghịch biến ($$a < 0$$) | Đổi chiều biến thiên tại $$x = 0$$ |

<details markdown="1">
<summary>Đáp án</summary>

Với $$y = ax$$, dấu của $$y$$ đổi khi $$x$$ đổi dấu (hàm bậc nhất có hệ số góc $$a$$ không đổi). Ngược lại, với $$y = ax^2$$, bình phương $$x^2$$ triệt tiêu dấu của $$x$$: khi $$x$$ tiến từ âm về $$0$$ thì $$\vert x\vert$$ giảm nên $$x^2$$ giảm; khi $$x$$ đi từ $$0$$ ra dương thì $$\vert x\vert$$ tăng nên $$x^2$$ tăng. Chính sự đảo chiều tăng – giảm của $$x^2$$ tại $$x = 0$$ khiến hàm số $$y = ax^2$$ luôn có điểm cực trị tại gốc $$O(0; 0)$$.

</details>

### Bậc 5: Khám phá mở rộng

Nếu ta tịnh tiến parabol $$y = ax^2$$ sang phải $$h$$ đơn vị và lên trên $$k$$ đơn vị, ta thu được hàm số bậc hai dạng $$y = a(x - h)^2 + k$$ có đỉnh tại $$I(h; k)$$. Hãy thử chọn $$a = 1, h = 2, k = -1$$, lập bảng $$5$$ điểm đối xứng quanh trục $$x = 2$$ và vẽ thử đồ thị để kiểm chứng xem trục đối xứng mới là đường thẳng nào.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho hàm số $$y = -2x^2$$. Điểm $$M(-2; -8)$$ có thuộc đồ thị hàm số không? Đồ thị quay bề lõm lên trên hay xuống dưới?

<details markdown="1">
<summary>Đáp án</summary>

Thay $$x = -2$$: $$y = -2 \cdot (-2)^2 = -8$$, nên $$M(-2; -8)$$ **thuộc** đồ thị.
Vì $$a = -2 < 0$$ nên đồ thị nằm dưới trục hoành (bề lõm quay xuống dưới).

</details>

**Bài tập 2 (Thông hiểu).** Tìm hệ số $$a$$ biết đồ thị hàm số $$y = ax^2$$ ($$a \neq 0$$) đi qua điểm $$A(3; 18)$$.

<details markdown="1">
<summary>Đáp án</summary>

Thay $$x = 3, y = 18$$: $$18 = a \cdot 3^2 = 9a \implies a = 2$$.

</details>

**Bài tập 3 (Vận dụng).** Một cổng chào có hình dạng parabola $$y = -\dfrac{1}{4}x^2$$ (đơn vị mét, gốc $$O$$ ở đỉnh cổng). Chiều rộng chân cổng trên mặt đất là $$8\text{ m}$$ (ứng với $$x$$ từ $$-4$$ đến $$4$$). Tính chiều cao của cổng chào.

<details markdown="1">
<summary>Đáp án</summary>

Tại mép chân cổng $$x = 4$$, ta có $$y = -\dfrac{1}{4} \cdot 4^2 = -4$$.
Vậy chiều cao từ mặt đất lên đỉnh cổng $$O$$ là $$4\text{ m}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Đồ thị $$y = ax^2$$ ($$a \neq 0$$):** Đường cong parabol đi qua $$O(0; 0)$$, nhận $$Oy$$ làm trục đối xứng.
- **Khi $$a > 0$$:** Đồ thị nằm trên $$Ox$$, $$O$$ là điểm thấp nhất; hàm số nghịch biến khi $$x < 0$$, đồng biến khi $$x > 0$$.
- **Khi $$a < 0$$:** Đồ thị nằm dưới $$Ox$$, $$O$$ là điểm cao nhất; hàm số đồng biến khi $$x < 0$$, nghịch biến khi $$x > 0$$.
</div>
