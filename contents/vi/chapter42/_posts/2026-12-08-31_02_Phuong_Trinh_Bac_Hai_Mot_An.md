---
layout: post
title: "Phương trình bậc hai một ẩn"
chapter: '42'
order: 2
lang: vi
categories:
- chapter42
lesson_type: required
excerpt: "Định nghĩa phương trình bậc hai ax² + bx + c = 0, công thức nghiệm theo biệt thức Delta và công thức nghiệm thu gọn."
---

Phương trình bậc nhất $$ax + b = 0$$ ($$a \neq 0$$) chỉ có một nghiệm duy nhất. Khi nâng lên bậc hai $$ax^2 + bx + c = 0$$ ($$a \neq 0$$), bức tranh trở nên phong phú hơn hẳn: phương trình có thể có hai nghiệm phân biệt, một nghiệm kép hoặc vô nghiệm trên tập số thực — và tất cả đều được quyết định chỉ bởi một biểu thức duy nhất là **biệt thức $$\Delta$$**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết phương trình bậc hai một ẩn $$ax^2 + bx + c = 0$$ ($$a \neq 0$$) và xác định chính xác các hệ số $$a, b, c$$;
- thiết lập và vận dụng **công thức nghiệm** ($$\Delta = b^2 - 4ac$$) cùng **công thức nghiệm thu gọn** ($$\Delta' = b'^2 - ac$$) để giải mọi phương trình bậc hai;
- hiểu mối liên hệ hình học giữa dấu của $$\Delta$$ và số giao điểm của parabol với trục hoành.

</div>

## Bài toán mở đầu

Một tấm bìa hình chữ nhật có chiều dài $$14\text{ cm}$$ và chiều rộng $$10\text{ cm}$$. Người ta cắt bỏ bốn hình vuông bằng nhau có cạnh $$x$$ ($$\text{cm}$$) ở bốn góc rồi gập các mép lên để tạo thành một chiếc hộp không nắp.

Yêu cầu đặt ra là diện tích đáy của chiếc hộp phải đúng bằng $$60\text{ cm}^2$$. Vì đáy hộp là hình chữ nhật có kích thước $$(14 - 2x)$$ và $$(10 - 2x)$$, ta thu được phương trình:

$$(14 - 2x)(10 - 2x) = 60 \iff 4x^2 - 48x + 80 = 0 \iff x^2 - 12x + 20 = 0.$$

**Câu hỏi:** Nếu gặp một phương trình bậc hai tổng quát $$ax^2 + bx + c = 0$$ ($$a \neq 0$$) mà các hệ số không dễ nhẩm nhân tử, có một công thức chung nào luôn cho ra nghiệm ngay lập tức không — và khi nào thì phương trình ấy không có nghiệm thực nào?

## Trực giác và Khám phá

Để giải $$ax^2 + bx + c = 0$$ ($$a \neq 0$$), ý chính là **biến đổi vế trái thành một bình phương hoàn chỉnh** (còn gọi là phương pháp thêm bớt để tạo hằng đẳng thức), nhằm đưa ẩn $$x$$ về xuất hiện đúng một lần:

Nhân hai vế với $$4a$$ rồi cộng thêm $$b^2$$ vào hai vế:

$$4a^2 x^2 + 4abx + 4ac = 0 \iff (2ax + b)^2 = b^2 - 4ac.$$

Đặt $$\Delta = b^2 - 4ac$$ (đọc là *đen-ta*). Lúc này toàn bộ số phận của phương trình nằm ở dấu của $$\Delta$$:
- Vì bình phương $$(2ax + b)^2$$ luôn không âm, nếu $$\Delta < 0$$ thì phương trình lập tức **vô nghiệm** thực.
- Nếu $$\Delta = 0$$, vế phải bằng $$0$$ nên $$2ax + b = 0$$, cho ra **một nghiệm kép** $$x = -\dfrac{b}{2a}$$.
- Nếu $$\Delta > 0$$, khai căn hai vế cho hai giá trị đối nhau $$\pm\sqrt{\Delta}$$, dẫn đến **hai nghiệm phân biệt**.

Về mặt hình học, nghiệm của $$ax^2 + bx + c = 0$$ chính là hoành độ giao điểm của parabol $$y = ax^2 + bx + c$$ với trục hoành $$Ox$$. Hãy bấm **Tạm dừng / Chạy tự động** hoặc kéo $$a, b, c$$ trong mô phỏng dưới đây để quan sát khi parabol dịch lên xuống, $$\Delta$$ đổi dấu làm hai giao điểm tách ra ($$\Delta > 0$$), chập lại ($$\Delta = 0$$) rồi biến mất ($$\Delta < 0$$):

{% include interactive-frame.html path="interactives/chapter42/parabola-delta.html" title="Minh hoạ: Parabola và biệt thức Delta" description="Theo dõi số nghiệm của phương trình bậc hai thay đổi theo dấu của biệt thức Delta." height="330px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phương trình bậc hai một ẩn).** **Phương trình bậc hai một ẩn** (nói gọn là *phương trình bậc hai*) là phương trình có dạng:

$$ax^2 + bx + c = 0,$$

trong đó $$x$$ là ẩn; $$a, b, c$$ là những số cho trước gọi là các hệ số và **$$a \neq 0$$**.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Công thức nghiệm của phương trình bậc hai).** Cho phương trình bậc hai $$ax^2 + bx + c = 0$$ ($$a \neq 0$$). Đặt **biệt thức** $$\Delta = b^2 - 4ac$$:

- Nếu **$$\Delta > 0$$**: phương trình có **hai nghiệm phân biệt**:
  $$x_1 = \dfrac{-b + \sqrt{\Delta}}{2a}, \qquad x_2 = \dfrac{-b - \sqrt{\Delta}}{2a}.$$
- Nếu **$$\Delta = 0$$**: phương trình có **nghiệm kép**:
  $$x_1 = x_2 = -\dfrac{b}{2a}.$$
- Nếu **$$\Delta < 0$$**: phương trình **vô nghiệm** (trên $$\mathbb{R}$$).
</div>

<div class="textbook-statement" markdown="1">
**Công thức nghiệm thu gọn (khi $$b = 2b'$$ chẵn).** Đặt $$b' = \dfrac{b}{2}$$ và $$\Delta' = b'^2 - ac$$:

- Nếu **$$\Delta' > 0$$**: phương trình có hai nghiệm phân biệt $$x_1 = \dfrac{-b' + \sqrt{\Delta'}}{a}$$, $$x_2 = \dfrac{-b' - \sqrt{\Delta'}}{a}$$.
- Nếu **$$\Delta' = 0$$**: phương trình có nghiệm kép $$x_1 = x_2 = -\dfrac{b'}{a}$$.
- Nếu **$$\Delta' < 0$$**: phương trình vô nghiệm.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Quên dấu của hệ số $$b$$ và $$c$$:** Trong phương trình $$2x^2 - 5x - 3 = 0$$, ta có $$b = -5$$ và $$c = -3$$ (không phải $$b = 5, c = 3$$). Khi tính $$\Delta = (-5)^2 - 4 \cdot 2 \cdot (-3) = 25 + 24 = 49$$, chú ý dấu trừ nhân dấu trừ thành cộng!
- **Nhầm lẫn công thức giữa $$\Delta$$ và $$\Delta'$$:** Khi dùng $$\Delta' = b'^2 - ac$$, mẫu số ở nghiệm là **$$a$$** (không phải $$2a$$) và tử số dùng **$$-b'$$** (không phải $$-b$$).
- **Quên kiểm tra điều kiện $$a \neq 0$$ ở bài toán tham số:** Với phương trình $$(m - 1)x^2 - 2mx + m + 2 = 0$$, phải xét riêng trường hợp $$m - 1 = 0$$ ($$m = 1$$) trước khi dùng $$\Delta$$!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải bằng công thức nghiệm tổng quát).** Giải phương trình $$2x^2 - 5x + 2 = 0$$.

*Lời giải.*

Ta có $$a = 2$$, $$b = -5$$, $$c = 2$$. Tính biệt thức:

$$\Delta = (-5)^2 - 4 \cdot 2 \cdot 2 = 25 - 16 = 9 > 0.$$

Vì $$\Delta > 0$$ nên phương trình có hai nghiệm phân biệt:

$$x_1 = \dfrac{-(-5) + \sqrt{9}}{2 \cdot 2} = \dfrac{5 + 3}{4} = 2, \qquad x_2 = \dfrac{-(-5) - \sqrt{9}}{2 \cdot 2} = \dfrac{5 - 3}{4} = \dfrac{1}{2}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dùng công thức nghiệm thu gọn $$\Delta'$$).** Giải các phương trình sau:
a) $$3x^2 - 12x + 12 = 0$$; $$\qquad$$ b) $$5x^2 + 4x + 1 = 0$$.

*Lời giải.*

a) Có $$a = 3$$, $$b = -12 \implies b' = -6$$, $$c = 12$$.
Tính $$\Delta' = (-6)^2 - 3 \cdot 12 = 36 - 36 = 0$$.
Vậy phương trình có nghiệm kép: $$x_1 = x_2 = -\dfrac{-6}{3} = 2$$.

b) Có $$a = 5$$, $$b = 4 \implies b' = 2$$, $$c = 1$$.
Tính $$\Delta' = 2^2 - 5 \cdot 1 = 4 - 5 = -1 < 0$$.
Vậy phương trình **vô nghiệm**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm tham số $$m$$ theo số nghiệm).** Tìm giá trị của $$m$$ để phương trình $$x^2 - 2mx + m^2 - m + 3 = 0$$ có nghiệm.

*Lời giải.*

Phương trình có $$a = 1 \neq 0$$, $$b' = -m$$, $$c = m^2 - m + 3$$. Tính $$\Delta'$$:

$$\Delta' = (-m)^2 - 1 \cdot (m^2 - m + 3) = m^2 - m^2 + m - 3 = m - 3.$$

Phương trình có nghiệm khi và chỉ khi $$\Delta' \ge 0 \iff m - 3 \ge 0 \iff m \ge 3$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Giải bài toán mở đầu — cắt hộp bìa).** Giải phương trình $$x^2 - 12x + 20 = 0$$ với điều kiện cạnh hình vuông cắt bỏ $$0 < x < 5$$.

*Lời giải.*

Ta có $$a = 1$$, $$b' = -6$$, $$c = 20 \implies \Delta' = (-6)^2 - 1 \cdot 20 = 36 - 20 = 16 > 0$$.

Phương trình có hai nghiệm phân biệt:

$$x_1 = 6 + \sqrt{16} = 10, \qquad x_2 = 6 - \sqrt{16} = 2.$$

Đối chiếu điều kiện $$0 < x < 5$$ (vì chiều rộng tấm bìa chỉ $$10\text{ cm}$$), ta loại $$x_1 = 10$$ và nhận $$x_2 = 2\text{ cm}$$. Vậy cạnh hình vuông cần cắt bỏ là $$2\text{ cm}$$.
</div>

## Ứng dụng

- **Tính thời điểm vật đạt độ cao cho trước:** Khi ném thẳng đứng một vật lên cao với vận tốc ban đầu $$v_0$$, độ cao theo thời gian có dạng $$h(t) = v_0 t - \dfrac{1}{2}gt^2$$. Muốn biết vật ở độ cao $$h_0$$ vào những lúc nào, ta giải phương trình bậc hai theo $$t$$: $$\Delta > 0$$ ứng với hai thời điểm (lúc bay lên và lúc rơi xuống), $$\Delta = 0$$ ứng với đỉnh cao nhất, và $$\Delta < 0$$ ứng với độ cao mà vật không thể vươn tới.
- **Thiết kế kích thước bao bì và xây dựng:** Các bài toán cắt gấp hộp, tính bề rộng lối đi quanh sân vườn hay xác định kích thước khung thép có diện tích định sẵn đều quy về giải phương trình bậc hai.
- **Tính toán điểm hoà vốn trong kinh tế:** Khi doanh thu hoặc chi phí biến đổi phi tuyến theo sản lượng $$x$$, việc tìm mức sản lượng để lợi nhuận bằng $$0$$ dẫn trực tiếp tới phương trình bậc hai $$ax^2 + bx + c = 0$$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa ý nghĩa hình học 3 trường hợp biệt thức Delta]({{ site.baseurl }}/public/images/chapter42/ex_31_02_quad_roots.svg)

1. Giải phương trình $$x^2 - 7x + 10 = 0$$ bằng công thức nghiệm.

<details markdown="1">
<summary>Đáp án</summary>

$$\Delta = (-7)^2 - 4 \cdot 1 \cdot 10 = 49 - 40 = 9 > 0$$.
Phương trình có hai nghiệm phân biệt: $$x_1 = \dfrac{7 + 3}{2} = 5$$, $$x_2 = \dfrac{7 - 3}{2} = 2$$.

</details>

2. Giải phương trình $$4x^2 + 4x + 1 = 0$$ bằng công thức nghiệm thu gọn.

<details markdown="1">
<summary>Đáp án</summary>

$$a = 4, b' = 2, c = 1 \implies \Delta' = 2^2 - 4 \cdot 1 = 0$$.
Phương trình có nghiệm kép $$x_1 = x_2 = -\dfrac{2}{4} = -\dfrac{1}{2}$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa quy tắc a và c trái dấu luôn cho hai nghiệm phân biệt]({{ site.baseurl }}/public/images/chapter42/ex_31_02_ac_neg_rule.svg)

1. Xác định các hệ số $$a, b, c$$ của phương trình $$5 - 3x^2 = 2x$$ khi đưa về dạng chuẩn $$ax^2 + bx + c = 0$$.

<details markdown="1">
<summary>Đáp án</summary>

Chuyển vế ta được $$-3x^2 - 2x + 5 = 0$$ (nên $$a = -3, b = -2, c = 5$$), hoặc $$3x^2 + 2x - 5 = 0$$ (khi đó $$a = 3, b = 2, c = -5$$).

</details>

2. Giải thích vì sao nếu hai hệ số $$a$$ và $$c$$ **trái dấu** ($$a \cdot c < 0$$) thì phương trình $$ax^2 + bx + c = 0$$ **luôn có hai nghiệm phân biệt**, bất kể $$b$$ nhận giá trị nào.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$a \cdot c < 0$$ nên $$-4ac > 0$$. Do $$b^2 \ge 0$$ với mọi $$b \in \mathbb{R}$$, suy ra $$\Delta = b^2 - 4ac \ge -4ac > 0$$. Vì $$\Delta > 0$$ nên phương trình luôn có hai nghiệm phân biệt.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Chứng minh rằng phương trình $$(m^2 + 1)x^2 - 2mx - 3 = 0$$ luôn có hai nghiệm phân biệt với mọi giá trị của tham số $$m$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$a = m^2 + 1 \ge 1 > 0$$ với mọi $$m$$, phương trình luôn là phương trình bậc hai.
Lại có $$c = -3 < 0$$, nên $$a \cdot c = -3(m^2 + 1) < 0$$.
Do đó $$\Delta' = (-m)^2 - (m^2 + 1)(-3) = 4m^2 + 3 > 0$$ với mọi $$m$$, suy ra phương trình luôn có hai nghiệm phân biệt.

</details>

2. Tìm giá trị của $$m$$ để phương trình $$(m - 1)x^2 - 2mx + m + 2 = 0$$ có **đúng một nghiệm** (tính cả trường hợp bậc nhất có $$1$$ nghiệm và bậc hai có nghiệm kép).

<details markdown="1">
<summary>Đáp án</summary>

- **Trường hợp 1:** $$m - 1 = 0 \iff m = 1$$. Khi đó phương trình trở thành $$-2x + 3 = 0 \iff x = \dfrac{3}{2}$$ (có đúng một nghiệm, **nhận** $$m = 1$$).
- **Trường hợp 2:** $$m \neq 1$$. Phương trình là bậc hai, có đúng một nghiệm (nghiệm kép) khi $$\Delta' = 0$$:
  $$\Delta' = (-m)^2 - (m - 1)(m + 2) = m^2 - (m^2 + m - 2) = -m + 2 = 0 \iff m = 2\text{ (thoả } m \neq 1\text{)}.$$

Vậy $$m \in \{1; 2\}$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh hai dạng công thức nghiệm trong bảng sau và cho biết khi nào nên ưu tiên công thức nghiệm thu gọn ($$\Delta'$$) thay vì công thức tổng quát ($$\Delta$$):

| Tiêu chí | Công thức tổng quát ($$\Delta$$) | Công thức thu gọn ($$\Delta'$$) |
| :--- | :--- | :--- |
| Điều kiện dùng thuận tiện | Mọi phương trình bậc hai | Khi $$b$$ chẵn hoặc có thừa số $$2$$ rõ |
| Biệt thức | $$\Delta = b^2 - 4ac$$ | $$\Delta' = b'^2 - ac$$ (với $$b' = \dfrac{b}{2}$$) |
| Công thức nghiệm ($$\Delta > 0$$) | $$x_{1,2} = \dfrac{-b \pm \sqrt{\Delta}}{2a}$$ | $$x_{1,2} = \dfrac{-b' \pm \sqrt{\Delta'}}{a}$$ |

<details markdown="1">
<summary>Đáp án</summary>

Nên ưu tiên dùng $$\Delta'$$ khi $$b$$ là số chẵn hoặc chứa nhân tử $$2$$ (như $$b = -2(m - 1)$$), vì $$\Delta' = \dfrac{\Delta}{4}$$ giúp các con số nhỏ gọn hơn $$4$$ lần, giảm sai sót tính nhẩm và không cần rút gọn phân số ở bước cuối. Ngược lại, nếu $$b$$ lẻ (ví dụ $$b = 5$$), dùng $$\Delta$$ sẽ tránh phân số ở $$b'$$.

</details>

### Bậc 5: Khám phá mở rộng

Khi $$\Delta < 0$$, trên tập số thực $$\mathbb{R}$$ phương trình bậc hai $$x^2 + 1 = 0$$ vô nghiệm vì bình phương mọi số thực đều không âm. Tuy nhiên, vào thế kỉ XVI, các nhà toán học đã mở rộng tập số bằng cách định nghĩa đơn vị ảo $$i$$ thoả mãn $$i^2 = -1$$. Với quy ước $$\sqrt{-1} = i$$, hãy thử dùng công thức nghiệm để viết hai nghiệm của phương trình $$x^2 - 2x + 5 = 0$$ dưới dạng $$a \pm bi$$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Giải phương trình khuyết $$b$$: $$3x^2 - 27 = 0$$ và phương trình khuyết $$c$$: $$2x^2 + 6x = 0$$.

<details markdown="1">
<summary>Đáp án</summary>

- $$3x^2 = 27 \iff x^2 = 9 \iff x = \pm 3$$.
- $$2x(x + 3) = 0 \iff x = 0$$ hoặc $$x = -3$$.

</details>

**Bài tập 2 (Thông hiểu).** Giải phương trình bằng công thức nghiệm thu gọn: $$x^2 - 6x + 9 = 0$$ và $$x^2 + 4x + 5 = 0$$.

<details markdown="1">
<summary>Đáp án</summary>

- $$x^2 - 6x + 9 = 0$$: $$b' = -3$$, $$\Delta' = (-3)^2 - 1 \cdot 9 = 0 \implies$$ nghiệm kép $$x_1 = x_2 = 3$$.
- $$x^2 + 4x + 5 = 0$$: $$b' = 2$$, $$\Delta' = 2^2 - 1 \cdot 5 = -1 < 0 \implies$$ phương trình **vô nghiệm**.

</details>

**Bài tập 3 (Vận dụng).** Tìm giá trị của $$m$$ để phương trình $$x^2 - 2(m - 1)x + m^2 = 0$$ có $$2$$ nghiệm phân biệt.

<details markdown="1">
<summary>Đáp án</summary>

$$a = 1, b' = -(m - 1), c = m^2$$.
$$\Delta' = [-(m - 1)]^2 - 1 \cdot m^2 = (m^2 - 2m + 1) - m^2 = -2m + 1$$.
Để phương trình có $$2$$ nghiệm phân biệt: $$\Delta' > 0 \iff -2m + 1 > 0 \iff m < \dfrac{1}{2}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Biệt thức $$\Delta = b^2 - 4ac$$:** $$\Delta > 0$$ có $$2$$ nghiệm phân biệt; $$\Delta = 0$$ có nghiệm kép $$x = -\dfrac{b}{2a}$$; $$\Delta < 0$$ vô nghiệm trên $$\mathbb{R}$$.
- **Công thức thu gọn ($$b = 2b'$$):** $$\Delta' = b'^2 - ac$$, giúp tính toán gọn hơn $$4$$ lần.
- **Lưu ý tham số:** Luôn kiểm tra hệ số $$a = 0$$ trước khi kết luận bằng $$\Delta$$.
</div>
