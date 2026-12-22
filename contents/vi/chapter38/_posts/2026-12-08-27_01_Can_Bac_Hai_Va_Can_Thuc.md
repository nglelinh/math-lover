---
layout: post
title: "Căn bậc hai và căn thức bậc hai"
chapter: '38'
order: 1
lang: vi
categories:
- chapter38
lesson_type: required
excerpt: "Căn bậc hai của số không âm, điều kiện xác định của căn thức bậc hai và hằng đẳng thức căn A bình bằng giá trị tuyệt đối của A."
---

Ở lớp 7, $$\sqrt{25} = 5$$ là căn bậc hai số học của một con số. Nhưng khi bên trong dấu căn là một biểu thức chứa $$x$$ như $$\sqrt{2x - 6}$$ hoặc $$\sqrt{(x - 3)^2}$$, ta có **căn thức bậc hai** — và ta phải cực kì cẩn thận với hai điều: điều kiện để biểu thức trong căn **không âm** và dấu **giá trị tuyệt đối** khi phá căn của một bình phương!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt hai căn bậc hai của số $$a > 0$$ ($$\sqrt{a}$$ và $$-\sqrt{a}$$) với căn bậc hai số học ($$\sqrt{a}$$);
- tìm **điều kiện xác định** của $$\sqrt{A}$$ (tức $$A \ge 0$$);
- áp dụng chính xác hằng đẳng thức $$\sqrt{A^2} = \lvert A \rvert$$ để rút gọn biểu thức và giải phương trình cơ bản.

</div>

## Bài toán mở đầu

Một mảnh sân hình vuông có diện tích biểu diễn theo tham số $$x$$ bởi công thức $$S = x^2 - 6x + 9\text{ (m}^2\text{)}$$. Vì $$x^2 - 6x + 9 = (x - 3)^2$$, cạnh của mảnh sân là $$\sqrt{(x - 3)^2}$$.

Nếu vội vàng bỏ dấu căn và viết cạnh sân bằng $$x - 3$$, ta sẽ gặp rắc rối lớn khi thử $$x = 1$$: khi đó diện tích là $$(1 - 3)^2 = 4\text{ m}^2$$, nhưng $$x - 3 = 1 - 3 = -2\text{ m}$$ — một độ dài âm vô lí! Trong khi đó, một công thức khác là $$v = \sqrt{20d}$$ dùng để ước lượng vận tốc xe (m/s) theo độ dài vết phanh $$d$$ (m) lại chỉ có nghĩa khi $$d \ge 0$$.

**Câu hỏi:** Vì sao biểu thức dưới dấu căn bậc hai không được phép nhận giá trị âm, và tại sao khi lấy căn bậc hai của một bình phương $$\sqrt{A^2}$$ ta phải giữ lại dấu giá trị tuyệt đối $$\lvert A \rvert$$ thay vì viết ngay thành $$A$$?

## Trực giác và Khám phá

Để hiểu hai quy tắc chính của căn thức bậc hai, hãy quay lại phép bình phương $$x^2$$:
1. **Không có số thực nào bình phương lên ra số âm:** Dù $$x$$ dương hay âm, $$x^2$$ luôn lớn hơn hoặc bằng $$0$$. Do đó, tìm $$\sqrt{A}$$ nghĩa là tìm số không âm có bình phương bằng $$A$$ — điều này bất khả thi nếu $$A < 0$$. Đó là lí do $$\sqrt{A}$$ chỉ xác định khi $$A \ge 0$$.
2. **Phép bình phương "xóa mất" dấu âm:** Cả $$5^2$$ và $$(-5)^2$$ đều cho cùng kết quả là $$25$$. Khi đi ngược lại bằng **căn bậc hai số học** $$\sqrt{25}$$, quy ước toán học chọn duy nhất đại diện **không âm** là $$5$$. Vì vậy, nếu bắt đầu từ $$(-5)$$, bình phương lên rồi lấy căn, ta không quay về $$-5$$ mà nhận được $$\lvert -5 \rvert = 5$$.

Nói cách khác, $$\sqrt{\cdot}$$ đóng vai trò như một "bộ lọc không âm": mọi bình phương đi qua nó đều trở thành $$\lvert A \rvert$$, buộc ta phải kiểm tra dấu của $$A$$ trước khi bỏ dấu giá trị tuyệt đối.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Căn bậc hai, căn bậc hai số học và căn thức bậc hai).**
- **Căn bậc hai** của một số thực không âm $$a$$ là số thực $$x$$ sao cho $$x^2 = a$$.
  - Mỗi số dương $$a$$ có đúng hai căn bậc hai đối nhau là $$\sqrt{a}$$ (dương) và $$-\sqrt{a}$$ (âm); trong đó $$\sqrt{a}$$ gọi là **căn bậc hai số học** của $$a$$.
  - Số $$0$$ có đúng một căn bậc hai là $$0$$. Số âm không có căn bậc hai.
- Với $$A$$ là một biểu thức đại số, $$\sqrt{A}$$ được gọi là **căn thức bậc hai** của $$A$$, và $$A$$ là **biểu thức lấy căn** (hay *biểu thức dưới dấu căn*).
- Biểu thức $$\sqrt{A}$$ **xác định (có nghĩa)** khi và chỉ khi **$$A \ge 0$$**.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Hằng đẳng thức $$\sqrt{A^2} = \lvert A \rvert$$).** Với mọi biểu thức $$A$$:

$$\sqrt{A^2} = \lvert A \rvert = \begin{cases} A & \text{nếu } A \ge 0, \\ -A & \text{nếu } A < 0. \end{cases}$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Sai lầm kinh điển cần tránh.**
1. **Bỏ quên dấu giá trị tuyệt đối:** Viết $$\sqrt{(-5)^2} = -5$$ là **sai hoàn toàn**, vì căn bậc hai số học không bao giờ âm! Đúng phải là $$\sqrt{(-5)^2} = \lvert -5 \rvert = 5$$. Tương tự, $$\sqrt{(1 - \sqrt{2})^2} = \lvert 1 - \sqrt{2} \rvert = \sqrt{2} - 1$$ (vì $$1 < \sqrt{2}$$ nên $$1 - \sqrt{2} < 0$$).
2. **Quên điều kiện khác $$0$$ khi căn nằm dưới mẫu:** $$\sqrt{A}$$ cần $$A \ge 0$$, nhưng $$\dfrac{1}{\sqrt{A}}$$ phải cần **$$A > 0$$** (loại bỏ dấu $$=$$ vì mẫu số không được bằng $$0$$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm điều kiện xác định của căn thức).** Tìm điều kiện xác định của mỗi biểu thức sau:
1. $$\sqrt{3x - 6}$$; $$\qquad$$ 2. $$\dfrac{1}{\sqrt{5 - x}}$$; $$\qquad$$ 3. $$\sqrt{x^2 + 1}$$.

*Lời giải.*
1. $$\sqrt{3x - 6}$$ xác định khi $$3x - 6 \ge 0 \iff 3x \ge 6 \iff x \ge 2$$.
2. $$\dfrac{1}{\sqrt{5 - x}}$$ vừa có căn bậc hai vừa nằm ở mẫu nên cần $$5 - x > 0 \iff x < 5$$.
3. Vì $$x^2 \ge 0$$ với mọi $$x \in \mathbb{R}$$ nên $$x^2 + 1 \ge 1 > 0$$ với mọi $$x$$. Vậy $$\sqrt{x^2 + 1}$$ xác định với mọi số thực $$x$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Rút gọn biểu thức chứa biến nhờ $$\sqrt{A^2} = \lvert A \rvert$$).** Rút gọn biểu thức $$\sqrt{x^2 - 6x + 9}$$ với $$x < 3$$.

*Lời giải.*
Đưa biểu thức dưới dấu căn về dạng bình phương của một hiệu:

$$\sqrt{x^2 - 6x + 9} = \sqrt{(x - 3)^2} = \lvert x - 3 \rvert.$$

Vì $$x < 3$$ nên $$x - 3 < 0$$, do đó $$\lvert x - 3 \rvert = -(x - 3) = 3 - x$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Rút gọn biểu thức số chứa căn lồng nhau).** Tính giá trị biểu thức:

$$B = \sqrt{6 - 2\sqrt{5}} - \sqrt{6 + 2\sqrt{5}}.$$

*Lời giải.*
Nhận xét rằng $$6 - 2\sqrt{5} = 5 - 2\sqrt{5} + 1 = (\sqrt{5} - 1)^2$$ và $$6 + 2\sqrt{5} = (\sqrt{5} + 1)^2$$.

Áp dụng hằng đẳng thức $$\sqrt{A^2} = \lvert A \rvert$$:

$$B = \sqrt{(\sqrt{5} - 1)^2} - \sqrt{(\sqrt{5} + 1)^2} = \lvert \sqrt{5} - 1 \rvert - \lvert \sqrt{5} + 1 \rvert.$$

Vì $$\sqrt{5} > \sqrt{1} = 1$$ nên $$\sqrt{5} - 1 > 0$$ và $$\sqrt{5} + 1 > 0$$. Suy ra:

$$B = (\sqrt{5} - 1) - (\sqrt{5} + 1) = \sqrt{5} - 1 - \sqrt{5} - 1 = -2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Giải phương trình dạng $$\sqrt{A^2} = B$$).** Giải phương trình: $$\sqrt{x^2 - 4x + 4} = 2x - 1$$.

*Lời giải.*
Phương trình tương đương với $$\sqrt{(x - 2)^2} = 2x - 1 \iff \lvert x - 2 \rvert = 2x - 1$$.
Vì vế trái $$\lvert x - 2 \rvert \ge 0$$, điều kiện để phương trình có nghiệm là $$2x - 1 \ge 0 \iff x \ge \dfrac{1}{2}$$.
Với điều kiện đó, ta có hai trường hợp:
- Trường hợp 1: $$x - 2 = 2x - 1 \iff x = -1$$ (loại vì $$-1 < \dfrac{1}{2}$$).
- Trường hợp 2: $$x - 2 = -(2x - 1) \iff x - 2 = -2x + 1 \iff 3x = 3 \iff x = 1$$ (thỏa mãn $$1 \ge \dfrac{1}{2}$$).

Vậy phương trình có nghiệm duy nhất $$x = 1$$.
</div>

## Ứng dụng

1. **Thời gian vật rơi tự do trong Vật lí.** Một vật thả rơi tự do từ độ cao $$h\text{ (m)}$$ (bỏ qua sức cản không khí) chạm đất sau thời gian:

   $$t = \sqrt{\dfrac{2h}{g}}\text{ (giây)},$$

   trong đó $$g \approx 9{,}8\text{ m/s}^2$$. Điều kiện xác định $$h \ge 0$$ mang ý nghĩa thực tế rõ ràng: độ cao không thể âm. Nếu thả một viên sỏi từ tầng thượng cao $$h = 19{,}6\text{ m}$$, thời gian rơi là $$t = \sqrt{\dfrac{2 \cdot 19{,}6}{9{,}8}} = \sqrt{4} = 2$$ giây.

2. **Tầm nhìn tới đường chân trời.** Đứng ở độ cao $$h\text{ (m)}$$ so với mặt biển, khoảng cách xa nhất có thể nhìn thấy tới đường chân trời được xấp xỉ bởi công thức $$d \approx 3{,}57\sqrt{h}\text{ (km)}$$. Nếu đứng trên ngọn hải đăng cao $$h = 25\text{ m}$$, bạn có thể nhìn xa khoảng $$3{,}57 \cdot \sqrt{25} = 3{,}57 \cdot 5 = 17{,}85\text{ km}$$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa điều kiện xác định căn thức và hằng đẳng thức căn A bình]({{ site.baseurl }}/public/images/chapter38/ex_27_01_sqrt_domain.svg)

1. Tìm điều kiện xác định của các căn thức sau:
   a) $$\sqrt{5x + 15}$$; $$\qquad$$ b) $$\sqrt{-3x + 9}$$; $$\qquad$$ c) $$\dfrac{2}{\sqrt{x - 4}}$$.
2. Tính giá trị các biểu thức:
   a) $$\sqrt{(-7)^2} - \sqrt{3^2}$$; $$\qquad$$ b) $$\sqrt{(3 - \sqrt{10})^2} + \sqrt{(4 - \sqrt{10})^2}$$.

<details markdown="1">
<summary>Đáp án</summary>

1. a) $$5x + 15 \ge 0 \iff x \ge -3$$.
   b) $$-3x + 9 \ge 0 \iff 3x \le 9 \iff x \le 3$$.
   c) $$x - 4 > 0 \iff x > 4$$.
2. a) $$\lvert -7 \rvert - \lvert 3 \rvert = 7 - 3 = 4$$.
   b) Vì $$3 = \sqrt{9} < \sqrt{10} < \sqrt{16} = 4$$, nên $$3 - \sqrt{10} < 0$$ và $$4 - \sqrt{10} > 0$$:

   $$\lvert 3 - \sqrt{10} \rvert + \lvert 4 - \sqrt{10} \rvert = (\sqrt{10} - 3) + (4 - \sqrt{10}) = 1.$$

</details>

### Bậc 2: Hiểu khái niệm

1. Trong các khẳng định sau, khẳng định nào đúng, khẳng định nào sai? Giải thích ngắn gọn:
   a) Căn bậc hai của $$16$$ là $$4$$.
   b) Căn bậc hai số học của $$16$$ là $$4$$.
   c) $$\sqrt{x^2}$$ luôn bằng $$x$$ với mọi số thực $$x$$.
2. Cho biểu thức $$M = \sqrt{x^2 + 4x + 4} + x$$. Với giá trị nào của $$x$$ thì $$M$$ có giá trị không đổi?

<details markdown="1">
<summary>Đáp án</summary>

1. a) **Sai** — $$16$$ có hai căn bậc hai là $$4$$ và $$-4$$.
   b) **Đúng** — căn bậc hai số học là giá trị không âm duy nhất.
   c) **Sai** — $$\sqrt{x^2} = \lvert x \rvert$$, chỉ bằng $$x$$ khi $$x \ge 0$$.
2. $$M = \sqrt{(x + 2)^2} + x = \lvert x + 2 \rvert + x$$. Khi $$x \le -2$$, $$x + 2 \le 0$$ nên $$M = -(x + 2) + x = -2$$ (hằng số không đổi).

</details>

### Bậc 3: Phân tích và Chứng minh

1. Chứng minh rằng biểu thức $$K = \sqrt{9 + 4\sqrt{5}} - \sqrt{9 - 4\sqrt{5}}$$ có giá trị là một số nguyên dương.
2. Tìm điều kiện xác định của biểu thức $$P = \sqrt{x^2 - 4}$$ (gợi ý: xét dấu tích $$(x - 2)(x + 2) \ge 0$$).

<details markdown="1">
<summary>Đáp án</summary>

1. Nhận thấy $$9 + 4\sqrt{5} = 5 + 4\sqrt{5} + 4 = (\sqrt{5} + 2)^2$$ và $$9 - 4\sqrt{5} = (\sqrt{5} - 2)^2$$.
   Vì $$\sqrt{5} > \sqrt{4} = 2$$ nên $$\sqrt{5} - 2 > 0$$. Do đó:

   $$K = \lvert \sqrt{5} + 2 \rvert - \lvert \sqrt{5} - 2 \rvert = (\sqrt{5} + 2) - (\sqrt{5} - 2) = 4 \in \mathbb{Z}^+.$$

2. $$(x - 2)(x + 2) \ge 0$$ khi hai thừa số cùng dấu:
   - Cùng không âm: $$x - 2 \ge 0$$ và $$x + 2 \ge 0 \implies x \ge 2$$.
   - Cùng không dương: $$x - 2 \le 0$$ và $$x + 2 \le 0 \implies x \le -2$$.
   Vậy ĐKXĐ là $$x \ge 2$$ hoặc $$x \le -2$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Bạn Hùng giải phương trình $$\sqrt{(x - 5)^2} = x - 5$$ và kết luận: "Phương trình có nghiệm duy nhất $$x = 5$$ vì... thử $$x = 5$$ thấy đúng". Bạn Lan lại nói: "Phương trình này có vô số nghiệm!". Ai đúng? Tìm tập nghiệm đầy đủ.
2. So sánh hai biểu thức $$\sqrt{x^2 - 1}$$ và $$\sqrt{x - 1} \cdot \sqrt{x + 1}$$. Chúng có cùng điều kiện xác định không? Tại sao?

<details markdown="1">
<summary>Đáp án</summary>

1. Bạn Lan đúng! $$\sqrt{(x - 5)^2} = \lvert x - 5 \rvert$$. Phương trình trở thành $$\lvert x - 5 \rvert = x - 5$$, điều này xảy ra khi và chỉ khi $$x - 5 \ge 0 \iff x \ge 5$$ (vô số nghiệm!).
2. Không cùng ĐKXĐ! $$\sqrt{x^2 - 1}$$ xác định khi $$x \ge 1$$ hoặc $$x \le -1$$. Trong khi đó $$\sqrt{x - 1} \cdot \sqrt{x + 1}$$ đòi hỏi cả $$x - 1 \ge 0$$ và $$x + 1 \ge 0$$, tức chỉ xác định khi $$x \ge 1$$. Ví dụ tại $$x = -2$$, $$\sqrt{(-2)^2 - 1} = \sqrt{3}$$ vẫn tính được, còn $$\sqrt{-2 - 1}$$ vô nghĩa.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu ta cho trước một số thực bất kỳ $$x$$, hãy vẽ phác thảo trong đầu đồ thị của hàm số $$y = \sqrt{x^2}$$ trên mặt phẳng tọa độ $$Oxy$$: nó có hình dạng giống chữ cái nào và đối xứng qua trục nào?
2. Tìm giá trị nhỏ nhất của biểu thức $$A = \sqrt{(x - 1)^2} + \sqrt{(x - 5)^2}$$ khi $$x$$ thay đổi trên toàn bộ trục số thực (gợi ý: liên hệ $$\lvert x - 1 \rvert + \lvert x - 5 \rvert$$ với tổng khoảng cách từ điểm $$x$$ đến hai điểm $$1$$ và $$5$$).

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tìm điều kiện xác định của căn thức $$\sqrt{4 - 2x}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$4 - 2x \ge 0 \iff 2x \le 4 \iff x \le 2$$.

</details>

**Bài tập 2 (Thông hiểu).** Rút gọn biểu thức: $$A = \sqrt{(2 - \sqrt{5})^2} + \sqrt{(3 - \sqrt{5})^2}$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$2 = \sqrt{4} < \sqrt{5} < \sqrt{9} = 3$$, nên $$2 - \sqrt{5} < 0$$ và $$3 - \sqrt{5} > 0$$.
$$A = \lvert 2 - \sqrt{5} \rvert + \lvert 3 - \sqrt{5} \rvert = (\sqrt{5} - 2) + (3 - \sqrt{5}) = 1$$.

</details>

**Bài tập 3 (Vận dụng).** Giải phương trình: $$\sqrt{4x^2 - 4x + 1} = 5$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\sqrt{(2x - 1)^2} = 5 \iff \lvert 2x - 1 \rvert = 5$$.
Suy ra $$2x - 1 = 5 \implies x = 3$$, hoặc $$2x - 1 = -5 \implies x = -2$$. Vậy $$x \in \{-2; 3\}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Số dương $$a$$ có hai căn bậc hai là $$\sqrt{a}$$ và $$-\sqrt{a}$$; trong đó $$\sqrt{a}$$ là **căn bậc hai số học** ($$\sqrt{a} \ge 0$$).
- Căn thức $$\sqrt{A}$$ xác định (có nghĩa) $$\iff A \ge 0$$ (nếu nằm ở mẫu $$\dfrac{1}{\sqrt{A}}$$ thì cần $$A > 0$$).
- **Hằng đẳng thức chính:** $$\sqrt{A^2} = \lvert A \rvert$$ — luôn giữ giá trị tuyệt đối trước khi xét dấu của $$A$$ để phá ngoặc!
</div>
