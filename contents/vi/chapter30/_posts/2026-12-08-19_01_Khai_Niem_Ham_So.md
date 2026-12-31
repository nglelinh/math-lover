---
layout: post
title: "Khái niệm hàm số"
chapter: '30'
order: 1
lang: vi
categories:
- chapter30
lesson_type: required
excerpt: "Định nghĩa hàm số, biến số, cách cho hàm số bằng bảng và công thức, tính giá trị hàm số f(x)."
---

Trong cuộc sống hằng ngày, ta thường xuyên bắt gặp những đại lượng thay đổi phụ thuộc vào nhau: tiền cước taxi phụ thuộc vào số kilômét đi được; nhiệt độ ngoài trời thay đổi theo từng giờ trong ngày; diện tích hình vuông $$S = a^2$$ phụ thuộc vào độ dài cạnh $$a$$. Khi mỗi giá trị của đại lượng đầu vào $$x$$ cho **duy nhất một** giá trị đầu ra $$y$$, toán học gọi mối liên hệ đó là một **hàm số**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết được khi nào một bảng số liệu, mô tả bằng lời hoặc công thức xác định một **hàm số**;
- phân biệt rõ **biến số** ($$x$$) và **hàm số** ($$y = f(x)$$);
- tính được giá trị $$f(a)$$ của hàm số tại $$x = a$$ khi biết công thức của $$y = f(x)$$;
- vận dụng khái niệm hàm số để mô tả các mối liên hệ thực tế đơn giản.

</div>

## Bài toán mở đầu

Một trạm quan trắc khí tượng tự động tại Thành phố Hồ Chí Minh ghi lại nhiệt độ không khí tại một số thời điểm trong ngày như bảng dưới đây:

| Thời điểm $$x$$ (giờ) | $$6$$ | $$9$$ | $$12$$ | $$15$$ | $$18$$ |
|---|---|---|---|---|---|
| Nhiệt độ $$y$$ ($$^\circ\text{C}$$) | $$25$$ | $$29$$ | $$33$$ | $$33$$ | $$28$$ |

Cùng lúc đó, một cửa hàng bán nước ép niêm yết bảng chọn đồ uống: ở mức giá $$25\,000$$ đồng, khách hàng có thể chọn nước cam hoặc nước dứa.

**Câu hỏi:** Tại sao bảng nhiệt độ theo giờ ở trên lại biểu diễn được một quy luật xác định rõ ràng (mỗi giờ chỉ đo được một nhiệt độ), còn việc "biết giá tiền $$25\,000$$ đồng $$\to$$ đoán đúng loại nước khách gọi" lại không thể xác định duy nhất?

## Trực giác và Khám phá

Hãy hình dung hàm số giống như một **cỗ máy đầu vào – đầu ra** (hoặc một chiếc máy bán hàng tự động chuẩn xác):

1. Bạn đưa vào cỗ máy một giá trị đầu vào $$x$$ hợp lệ (gọi là **biến số**).
2. Cỗ máy xử lí theo một quy tắc cố định (công thức hoặc bảng tra).
3. Cỗ máy trả ra **đúng một** kết quả $$y$$ tương ứng (gọi là **giá trị của hàm số**).

Tại sao quy tắc "mỗi đầu vào chỉ cho duy nhất một đầu ra" lại quan trọng đến vậy? Hãy tưởng tượng nếu bạn bấm nút số `A1` trên máy bán nước mà lúc thì máy rơi ra chai nước lọc, lúc lại rơi ra lon nước ngọt — cỗ máy đó bị hỏng vì thiếu tính **xác định duy nhất**. Trong toán học và khoa học cũng vậy: khi ta viết $$y = f(x)$$, ta cần biết chắc rằng với mỗi $$x$$, giá trị $$y$$ được xác định hoàn toàn không mơ hồ.

Ngược lại, hai đầu vào **khác nhau** hoàn toàn có thể cho **cùng một** đầu ra! Chẳng hạn trong bảng nhiệt độ mở đầu, lúc $$12$$ giờ và lúc $$15$$ giờ nhiệt độ đều là $$33^\circ\text{C}$$. Điều này hoàn toàn bình thường, giống như hai nút bấm khác nhau trên bàn phím máy tính cùng có thể gõ ra cùng một kết quả nếu được lập trình như thế, miễn là **mỗi nút không tự mâu thuẫn với chính nó**.

<div class="content-box insight-box textbook-block" markdown="1">
**Quy tắc vàng "1 đầu vào $$\to$$ tối đa 1 đầu ra":**
- Mỗi $$x$$ chỉ ứng với **đúng 1** giá trị $$y$$ $$\implies$$ $$y$$ **là hàm số** của $$x$$.
- Có một $$x$$ ứng với **từ 2 giá trị $$y$$ trở lên** $$\implies$$ $$y$$ **không phải là hàm số** của $$x$$.
- Nhiều $$x$$ khác nhau có cùng một giá trị $$y$$ $$\implies$$ vẫn **là hàm số** bình thường.
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hàm số và biến số).** Nếu đại lượng $$y$$ phụ thuộc vào đại lượng thay đổi $$x$$ sao cho với **mỗi giá trị của $$x$$** ta luôn xác định được **chỉ một giá trị tương ứng của $$y$$** thì $$y$$ được gọi là **hàm số** của $$x$$, và $$x$$ gọi là **biến số**.

Khi $$y$$ là hàm số của $$x$$, ta thường viết $$y = f(x)$$, $$y = g(x)$$, $$y = h(x)$$,...
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Giá trị của hàm số và các cách cho hàm số).**
- Cho hàm số $$y = f(x)$$. Nếu tại $$x = a$$, đại lượng $$y$$ nhận giá trị tương ứng là $$b$$ thì $$b$$ được gọi là **giá trị của hàm số $$f$$ tại $$a$$**, kí hiệu là $$f(a) = b$$.
- Một hàm số có thể được cho bằng **bảng** (liệt kê các cặp $$(x; y)$$), bằng **công thức** (ví dụ $$y = 2x + 1$$, $$y = \dfrac{12}{x}$$ với $$x \neq 0$$), hoặc bằng **mô tả lời văn / biểu đồ**.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi thường gặp cần tránh:**
1. **Nhầm lẫn chiều phụ thuộc:** Nếu $$y = x^2$$ thì $$y$$ là hàm số của $$x$$ (mỗi $$x$$ cho một $$y = x^2$$). Tuy nhiên, nếu xét ngược lại, một giá trị $$y = 4$$ ứng với **hai** giá trị $$x = 2$$ và $$x = -2$$, nên ở đây $$x$$ **không** phải là hàm số của $$y$$.
2. **Quên điều kiện xác định của biến $$x$$:** Với các hàm số có mẫu chứa biến (như $$f(x) = \dfrac{12}{x - 1}$$), biến số $$x$$ chỉ nhận các giá trị làm mẫu khác $$0$$ (ở đây $$x \neq 1$$). Không được thay $$x = 1$$ vào công thức.
3. **Tính sai dấu khi bình phương số âm:** Khi tính $$f(-2)$$ với $$f(x) = 2x^2 - 3$$, phải viết $$2 \cdot (-2)^2 - 3 = 2 \cdot 4 - 3 = 5$$, không viết $$-2^2 = -4$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Nhận biết hàm số từ bảng).** Trong hai bảng sau, bảng nào cho $$y$$ là hàm số của $$x$$? Vì sao?

**Bảng A:**

| $$x$$ | $$-3$$ | $$-1$$ | $$0$$ | $$1$$ | $$3$$ |
|---|---|---|---|---|---|
| $$y$$ | $$5$$ | $$5$$ | $$2$$ | $$5$$ | $$5$$ |

**Bảng B:**

| $$x$$ | $$1$$ | $$2$$ | $$2$$ | $$4$$ | $$5$$ |
|---|---|---|---|---|---|
| $$y$$ | $$3$$ | $$6$$ | $$-6$$ | $$12$$ | $$15$$ |

**Lời giải.**
- **Bảng A:** Mỗi giá trị $$x \in \{-3; -1; 0; 1; 3\}$$ đều chỉ ứng với **duy nhất một** giá trị $$y$$ (dù nhiều giá trị $$x$$ cùng cho $$y = 5$$). Vậy bảng A **cho $$y$$ là hàm số của $$x$$**.
- **Bảng B:** Tại $$x = 2$$, có tới **hai** giá trị $$y$$ tương ứng là $$y = 6$$ và $$y = -6$$. Vi phạm quy tắc "mỗi $$x$$ chỉ một $$y$$". Vậy bảng B **không** cho $$y$$ là hàm số của $$x$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính giá trị của hàm số đa thức).** Cho hàm số $$y = f(x) = 2x^2 - 3$$. Tính $$f(0)$$, $$f(2)$$, $$f(-2)$$ và $$f\left(-\dfrac{1}{2}\right)$$.

**Lời giải.** Thay lần lượt từng giá trị của $$x$$ vào công thức $$f(x) = 2x^2 - 3$$:
- $$f(0) = 2 \cdot 0^2 - 3 = 0 - 3 = -3$$.
- $$f(2) = 2 \cdot 2^2 - 3 = 2 \cdot 4 - 3 = 5$$.
- $$f(-2) = 2 \cdot (-2)^2 - 3 = 2 \cdot 4 - 3 = 5$$.
- $$f\left(-\dfrac{1}{2}\right) = 2 \cdot \left(-\dfrac{1}{2}\right)^2 - 3 = 2 \cdot \dfrac{1}{4} - 3 = \dfrac{1}{2} - 3 = -\dfrac{5}{2} = -2{,}5$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính giá trị và tìm biến số với hàm phân thức).** Cho hàm số $$y = g(x) = \dfrac{15}{x - 1}$$ với $$x \neq 1$$.
a) Tính $$g(-2)$$ và $$g(4)$$.
b) Tìm giá trị của $$x$$ để $$g(x) = 3$$.

**Lời giải.**
a) Vì $$-2 \neq 1$$ và $$4 \neq 1$$ nên cả hai giá trị đều hợp lệ:
- $$g(-2) = \dfrac{15}{-2 - 1} = \dfrac{15}{-3} = -5$$.
- $$g(4) = \dfrac{15}{4 - 1} = \dfrac{15}{3} = 5$$.

b) Để $$g(x) = 3$$, ta có:

$$\dfrac{15}{x - 1} = 3 \implies x - 1 = \dfrac{15}{3} = 5 \implies x = 6.$$

Kiểm tra lại: $$6 \neq 1$$ và $$g(6) = \dfrac{15}{6 - 1} = 3$$ (đúng). Vậy $$x = 6$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Thiết lập công thức hàm số từ bài toán thực tế).** Một bể đang chứa sẵn $$120\text{ lít}$$ nước. Người ta mở vòi xả đều đặn với tốc độ $$15\text{ lít/phút}$$.
a) Viết công thức tính lượng nước $$V$$ (lít) còn lại trong bể sau $$t$$ phút ($$0 \le t \le 8$$).
b) Tính $$V(0)$$, $$V(5)$$ và cho biết sau bao lâu thì bể cạn hết nước.

**Lời giải.**
a) Sau $$t$$ phút, lượng nước chảy ra là $$15t$$ (lít). Do đó lượng nước còn lại trong bể là:

$$V(t) = 120 - 15t \quad (0 \le t \le 8).$$

Mỗi giá trị $$t$$ xác định duy nhất một giá trị $$V$$, nên $$V$$ là hàm số của $$t$$.
b)
- $$V(0) = 120 - 15 \cdot 0 = 120$$ (lít) — lượng nước ban đầu.
- $$V(5) = 120 - 15 \cdot 5 = 120 - 75 = 45$$ (lít).
- Bể cạn hết nước khi $$V(t) = 0 \implies 120 - 15t = 0 \implies t = 8$$ (phút).
</div>

## Ứng dụng

Khái niệm hàm số là ngôn ngữ chung của khoa học, kĩ thuật và đời sống hiện đại:

- **Giao thông và Logistics:** Cước phí giao hàng hoặc tiền taxi được lập trình dưới dạng hàm số của quãng đường $$x$$: $$T(x) = ax + b$$. Khi nhập điểm đi và điểm đến, ứng dụng gọi xe tính ngay ra một mức giá duy nhất.
- **Vật lí và Thời tiết:** Công thức chuyển đổi giữa độ C ($$C$$) và độ F ($$F$$) là một hàm số: $$F(C) = 1{,}8C + 32$$. Chẳng hạn $$30^\circ\text{C}$$ ứng với $$F(30) = 1{,}8 \cdot 30 + 32 = 86^\circ\text{F}$$.
- **Chuyển động thẳng đều:** Với vận tốc không đổi $$v = 45\text{ km/h}$$, quãng đường đi được là hàm số của thời gian $$t$$: $$s(t) = 45t$$.
- **Khoa học dữ liệu và Trí tuệ nhân tạo:** Mọi mô hình dự báo (dự báo giá nhà, nhận diện chữ viết, gợi ý video) về bản chất đều là đi tìm một hàm số $$y = f(x)$$ phức tạp nhận dữ liệu đầu vào $$x$$ và trả về dự đoán $$y$$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa cỗ máy hàm số biến đầu vào x thành đầu ra h(x)]({{ site.baseurl }}/public/images/chapter30/ex_19_01_func_machine.svg)

**Bài 1.** Cho hàm số $$y = h(x) = -3x + 7$$. Tính $$h(0)$$, $$h(-2)$$ và $$h\left(\dfrac{4}{3}\right)$$.

<details markdown="1">
<summary>Đáp án</summary>

- $$h(0) = -3 \cdot 0 + 7 = 7$$.
- $$h(-2) = -3 \cdot (-2) + 7 = 6 + 7 = 13$$.
- $$h\left(\dfrac{4}{3}\right) = -3 \cdot \dfrac{4}{3} + 7 = -4 + 7 = 3$$.

</details>

**Bài 2.** Cho hàm số $$y = f(x) = x^2 - 4x + 1$$.
a) Tính $$f(1)$$, $$f(-1)$$ và $$f(3)$$.
b) Tìm $$x$$ biết $$f(x) = x^2 - 7$$.

<details markdown="1">
<summary>Đáp án</summary>

a)
- $$f(1) = 1^2 - 4 \cdot 1 + 1 = -2$$.
- $$f(-1) = (-1)^2 - 4 \cdot (-1) + 1 = 1 + 4 + 1 = 6$$.
- $$f(3) = 3^2 - 4 \cdot 3 + 1 = 9 - 12 + 1 = -2$$.

b) $$x^2 - 4x + 1 = x^2 - 7 \implies -4x = -8 \implies x = 2$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa tiêu chuẩn hàm số: mỗi x ứng duy nhất một y]({{ site.baseurl }}/public/images/chapter30/ex_19_01_func_test.svg)

**Bài 3.** Trong các tương quan sau, tương quan nào xác định $$y$$ là hàm số của $$x$$? Giải thích ngắn gọn.
a) $$x$$ là số báo danh của mỗi thí sinh trong phòng thi, $$y$$ là điểm bài thi Toán của thí sinh đó.
b) $$x$$ là điểm bài thi Toán ($$0 \le x \le 10$$), $$y$$ là tên thí sinh đạt được số điểm đó.
c) Công thức $$y^2 = x$$ với $$x > 0$$.

<details markdown="1">
<summary>Đáp án</summary>

a) **Là hàm số**, vì mỗi số báo danh (mỗi thí sinh) chỉ có duy nhất một điểm bài thi Toán.
b) **Không phải hàm số**, vì một mức điểm (ví dụ $$8$$ điểm) có thể có nhiều thí sinh khác nhau cùng đạt được.
c) **Không phải hàm số**, vì với $$x = 9 > 0$$ ta có hai giá trị $$y = 3$$ và $$y = -3$$ cùng thỏa mãn $$y^2 = 9$$.

</details>

**Bài 4.** Cho bảng giá trị sau đây. Hãy tìm giá trị của $$m$$ để bảng **không** xác định $$y$$ là hàm số của $$x$$, rồi tìm $$m$$ để bảng **có** xác định $$y$$ là hàm số của $$x$$:

| $$x$$ | $$1$$ | $$3$$ | $$m$$ | $$7$$ |
|---|---|---|---|---|
| $$y$$ | $$2$$ | $$5$$ | $$9$$ | $$11$$ |

<details markdown="1">
<summary>Đáp án</summary>

- Để bảng **không** phải hàm số, cần có cùng một giá trị $$x$$ nhưng cho hai giá trị $$y$$ khác nhau. Vì $$9 \notin \{2; 5; 11\}$$, ta chỉ cần $$m \in \{1; 3; 7\}$$ (ví dụ $$m = 1$$ thì $$x = 1$$ vừa ứng với $$y = 2$$ vừa ứng với $$y = 9$$).
- Để bảng **là** hàm số, mọi giá trị $$x$$ phải khác nhau (hoặc nếu trùng thì $$y$$ phải bằng nhau, điều không xảy ra ở đây), nên $$m \notin \{1; 3; 7\}$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Cho hàm số $$f(x) = ax + b$$ (với $$a, b$$ là các hằng số). Chứng minh rằng với mọi $$x_1, x_2$$, ta luôn có:

$$f(x_1) - f(x_2) = a(x_1 - x_2).$$

Từ đó giải thích vì sao nếu $$x$$ tăng thêm $$2$$ đơn vị thì $$f(x)$$ thay đổi đúng $$2a$$ đơn vị.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $$f(x_1) = ax_1 + b$$ và $$f(x_2) = ax_2 + b$$. Trừ theo từng vế:

$$f(x_1) - f(x_2) = (ax_1 + b) - (ax_2 + b) = a(x_1 - x_2).$$

Khi $$x$$ tăng từ $$x_2$$ lên $$x_1 = x_2 + 2$$ thì $$x_1 - x_2 = 2$$, suy ra $$f(x_2 + 2) - f(x_2) = 2a$$. Vậy giá trị của hàm số thay đổi đúng $$2a$$ đơn vị.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 6.** Bạn An cho rằng: *"Hàm số $$y = 5$$ (với mọi $$x$$ đều cho $$y = 5$$) không phải là hàm số vì $$y$$ có thay đổi theo $$x$$ đâu!"*
Bạn Bình phản bác: *"Nó vẫn là hàm số, gọi là hàm hằng."*
Theo em, bạn nào đúng? Hãy dùng định nghĩa hàm số để phân tích.

<details markdown="1">
<summary>Đáp án</summary>

**Bạn Bình đúng.** Theo định nghĩa, chỉ cần **với mỗi giá trị của $$x$$, ta xác định được duy nhất một giá trị của $$y$$**. Với $$y = 5$$, khi $$x = 1 \implies y = 5$$; khi $$x = -100 \implies y = 5$$;... Không có giá trị $$x$$ nào bị mâu thuẫn hay cho ra từ hai giá trị $$y$$ trở lên. Nhiều $$x$$ cho cùng một $$y$$ là hoàn toàn hợp lệ, nên $$y = 5$$ là một hàm số (gọi là **hàm hằng**).

</details>

### Bậc 5: Khám phá mở rộng

**Bài 7 (Câu hỏi mở).** Hãy tìm trong thực tế đời sống hoặc trong các môn học khác (Vật lí, Hóa học, Sinh học, Tin học):
1. Một đại lượng $$y$$ là hàm số của $$x$$, và nêu rõ điều kiện hợp lệ của biến $$x$$.
2. Một mối liên hệ giữa hai đại lượng $$x, y$$ nhưng $$y$$ **không** phải là hàm số của $$x$$, và giải thích cách đặt thêm điều kiện để biến nó thành một hàm số.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Bảng dưới đây có cho $$y$$ là hàm số của $$x$$ không?

| $$x$$ | $$-2$$ | $$-1$$ | $$0$$ | $$1$$ | $$2$$ |
|---|---|---|---|---|---|
| $$y$$ | $$4$$ | $$1$$ | $$0$$ | $$1$$ | $$4$$ |

<details markdown="1">
<summary>Đáp án</summary>

**Có**, vì ứng với mỗi giá trị của $$x$$ chỉ có **duy nhất một** giá trị tương ứng của $$y$$. (Dù $$x = -2$$ và $$x = 2$$ cùng cho $$y = 4$$, điều đó vẫn hoàn toàn hợp lệ.)

</details>

**Bài tập 2 (Thông hiểu).** Cho hàm số $$y = f(x) = \dfrac{12}{x}$$ ($$x \neq 0$$). Tính $$f(-3)$$, $$f(4)$$ và tìm $$x$$ để $$f(x) = 6$$.

<details markdown="1">
<summary>Đáp án</summary>

$$f(-3) = \dfrac{12}{-3} = -4$$; $$\;f(4) = \dfrac{12}{4} = 3$$.
Để $$f(x) = 6 \implies \dfrac{12}{x} = 6 \implies x = 2$$.

</details>

**Bài tập 3 (Vận dụng).** Một hãng taxi tính giá mở cửa $$12\,000$$ đồng và thêm $$15\,000$$ đồng cho mỗi kilômét di chuyển. Viết công thức tính tổng tiền $$T$$ (nghìn đồng) theo số kilômét $$x$$ ($$x > 0$$) và tính tiền cho chuyến đi $$8\text{ km}$$.

<details markdown="1">
<summary>Đáp án</summary>

Công thức: $$T(x) = 15x + 12$$ (nghìn đồng).
Với $$x = 8$$: $$T(8) = 15 \cdot 8 + 12 = 132$$ (nghìn đồng), tức $$132\,000$$ đồng.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $$y$$ là **hàm số** của biến số $$x$$ $$\iff$$ mỗi giá trị của $$x$$ xác định **duy nhất một** giá trị của $$y$$ (nhiều $$x$$ khác nhau có thể cho cùng một $$y$$).
- Giá trị của hàm số $$y = f(x)$$ tại $$x = a$$ là $$f(a)$$, tính bằng cách thay $$x = a$$ vào công thức (sau khi kiểm tra $$a$$ thỏa điều kiện xác định).
- Hàm số có thể được biểu diễn bằng công thức, bảng số liệu, mô tả lời văn hoặc đồ thị.
</div>
