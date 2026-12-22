---
layout: post
title: "Bất phương trình bậc nhất một ẩn"
chapter: '37'
order: 2
lang: vi
categories:
- chapter37
lesson_type: required
excerpt: "Định nghĩa bất phương trình bậc nhất một ẩn ax + b < 0, hai quy tắc giải và cách biểu diễn tập nghiệm trên trục số."
---

Khi giải một phương trình bậc nhất như $$60x + 120 = 600$$, ta tìm được đúng một con số $$x = 8$$. Nhưng trong thực tế, hầu hết các bài toán an toàn, ngân sách hay giới hạn thời gian đều cho phép cả một **miền giá trị** hợp lệ: miễn sao tổng khối lượng không vượt quá tải trọng cho phép ($$60x + 120 \le 600$$) thì thang máy vẫn vận hành an toàn. Đó chính là lúc **bất phương trình bậc nhất một ẩn** xuất hiện.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết **bất phương trình bậc nhất một ẩn** dạng $$ax + b < 0$$ (hoặc $$>, \le, \ge$$) với $$a \neq 0$$ và hiểu khái niệm nghiệm của bất phương trình;
- giải thành thạo bất phương trình bậc nhất một ẩn (kể cả dạng có ngoặc, có mẫu số) bằng quy tắc chuyển vế và quy tắc nhân;
- biểu diễn đúng tập nghiệm trên trục số và lập bất phương trình để giải các bài toán thực tế.

</div>

## Bài toán mở đầu

Một chiếc thang máy văn phòng chịu tải tối đa $$600\text{ kg}$$. Hiện trong thang máy đã có $$1$$ thùng hàng nặng $$120\text{ kg}$$ và có $$x$$ người cùng bước vào (mỗi người nặng trung bình $$60\text{ kg}$$). Điều kiện an toàn được viết thành hệ thức:

$$60x + 120 \le 600.$$

Khác với phương trình chỉ tìm đúng một giá trị $$x$$ làm cân bằng hai vế, ở đây $$x = 1, 2, \dots, 8$$ đều thỏa mãn. Nếu biểu diễn tập hợp tất cả các số thực $$x$$ thỏa mãn hệ thức này trên trục số, ta sẽ thu được một nửa đường thẳng (một tia) kéo dài vô hạn về phía bên trái của điểm $$8$$.

**Câu hỏi:** Những bước biến đổi nào giúp ta rút $$x$$ ra khỏi $$ax + b \le 0$$ một cách chính xác (đặc biệt khi hệ số $$a$$ mang dấu âm), và làm sao phân biệt được điểm đầu mút có được "lấy" vào tập nghiệm hay không trên trục số?

## Trực giác và Khám phá

Để giải bất phương trình bậc nhất một ẩn $$ax + b > 0$$, ta sử dụng đúng hai tính chất của bất đẳng thức vừa học ở bài trước:

1. **Chuyển $$b$$ sang vế phải** (thực chất là cộng hai vế với $$-b$$): thao tác này giống như dịch chuyển trục số, nên **không bao giờ làm đổi chiều** bất đẳng thức. Ta được $$ax > -b$$.
2. **Chia hai vế cho $$a$$:**
   - Nếu $$a > 0$$, trục số chỉ co giãn chứ không lật ngược, nên $$x > -\dfrac{b}{a}$$ (**giữ chiều**).
   - Nếu $$a < 0$$, trục số bị lật gương qua gốc $$0$$, nên $$x < -\dfrac{b}{a}$$ (**đảo chiều**)!

Trên trục số, dấu $$>$$ hay $$<$$ không lấy điểm đầu mút nên ta dùng **ngoặc tròn** `(` hoặc `)`; còn dấu $$\ge$$ hay $$\le$$ có lấy cả điểm đầu mút nên ta dùng **ngoặc vuông** `[` hoặc `]`, rồi gạch bỏ phần trục số không thuộc tập nghiệm.

Hãy thử đổi dấu $$a$$ từ dương sang âm trong minh họa tương tác dưới đây để quan sát trực tiếp khoảnh khắc tia nghiệm đảo ngược chiều trên trục số:

{% include interactive-frame.html path="interactives/chapter37/inequality-line.html" title="Minh hoạ: Miền nghiệm bất phương trình ax + b > 0" description="Thử đổi dấu a âm và dương để quan sát chiều của tia nghiệm đảo ngược trên trục số." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Bất phương trình bậc nhất một ẩn).** **Bất phương trình bậc nhất một ẩn** (ẩn $$x$$) là bất phương trình có một trong các dạng:

$$ax + b < 0,\quad ax + b > 0,\quad ax + b \le 0,\quad ax + b \ge 0,$$

trong đó $$a, b$$ là hai số đã cho và **$$a \neq 0$$**.
- Một số $$x_0$$ gọi là **nghiệm** của bất phương trình nếu khi thay $$x = x_0$$ vào bất phương trình, ta được một khẳng định đúng.
- Giải bất phương trình là tìm **tập nghiệm** (tập hợp tất cả các nghiệm) của nó.
</div>

<div class="textbook-statement" markdown="1">
**Hai quy tắc biến đổi tương đương để giải bất phương trình:**
1. **Quy tắc chuyển vế:** Khi chuyển một hạng tử từ vế này sang vế kia của một bất phương trình, ta phải **đổi dấu** hạng tử đó (chiều bất phương trình giữ nguyên).
2. **Quy tắc nhân (hoặc chia) với một số khác $$0$$:**
   - Nhân (hoặc chia) cả hai vế với một **số dương**: **giữ nguyên chiều** bất phương trình.
   - Nhân (hoặc chia) cả hai vế với một **số âm**: **đổi chiều** bất phương trình.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp nhất!**
1. **Chia cho hệ số âm mà quên đổi chiều:** Từ $$-3x \le 6$$, nhiều bạn viết vội thành $$x \le -2$$. Phải **đổi chiều** thành $$x \ge -2$$!
2. **Nhầm ngoặc tròn và ngoặc vuông:** Với $$x > 5$$, điểm $$5$$ **không** phải nghiệm (dùng ngoặc tròn `(`); với $$x \ge 5$$, điểm $$5$$ **là** nghiệm (dùng ngoặc vuông `[`).
3. **Bỏ mẫu số âm khi quy đồng:** Khi nhân cả hai vế với mẫu thức chung là số dương (ví dụ $$6 > 0$$), chiều giữ nguyên; tuyệt đối không nhân chéo với biểu thức chứa ẩn $$x$$ vì chưa biết dấu của nó.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải bất phương trình cơ bản và biểu diễn trên trục số).** Giải bất phương trình $$4 - 3x \le 10$$ và biểu diễn tập nghiệm trên trục số.

**Lời giải.**
- Chuyển $$4$$ sang vế phải và đổi dấu:
  $$-3x \le 10 - 4 \iff -3x \le 6.$$
- Chia cả hai vế cho $$-3 < 0$$ (**đổi chiều $$\le$$ thành $$\ge$$**):
  $$x \ge -2.$$

Vậy bất phương trình có nghiệm là $$x \ge -2$$. Trên trục số, tập nghiệm là nửa khoảng $$[-2; +\infty)$$: đặt dấu ngoặc vuông `[` tại điểm $$-2$$ quay về bên phải, và gạch bỏ phần trục số bên trái điểm $$-2$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Bất phương trình có mẫu số).** Giải bất phương trình:

$$\frac{2x + 1}{3} > \frac{x - 2}{2}.$$

**Lời giải.**
Nhân cả hai vế với mẫu thức chung $$6 > 0$$ (giữ nguyên chiều):

$$\begin{aligned}
2(2x + 1) &> 3(x - 2) \\
4x + 2 &> 3x - 6 \\
4x - 3x &> -6 - 2 \\
x &> -8.
\end{aligned}$$

Vậy nghiệm của bất phương trình là $$x > -8$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bất phương trình có dấu ngoặc và hệ số âm).** Giải bất phương trình:

$$3(x - 2) - 5x \le 2(x + 1) - 12.$$

**Lời giải.**
Bước 1: Phá ngoặc hai vế:

$$3x - 6 - 5x \le 2x + 2 - 12 \iff -2x - 6 \le 2x - 10.$$

Bước 2: Chuyển các hạng tử chứa $$x$$ sang vế trái, hằng số sang vế phải:

$$-2x - 2x \le -10 + 6 \iff -4x \le -4.$$

Bước 3: Chia cả hai vế cho $$-4 < 0$$ (**đổi chiều $$\le$$ thành $$\ge$$**):

$$x \ge 1.$$

Vậy nghiệm của bất phương trình là $$x \ge 1$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Bài toán thực tế chọn gói cước).** Một nhà mạng cung cấp hai gói cước di động mỗi tháng:
- **Gói A:** Phí cố định $$50\,000$$ đồng và $$1\,000$$ đồng cho mỗi $$\text{GB}$$ dữ liệu dùng thêm.
- **Gói B:** Phí cố định $$80\,000$$ đồng và $$400$$ đồng cho mỗi $$\text{GB}$$ dữ liệu dùng thêm.

Hỏi mỗi tháng người dùng cần sử dụng tối thiểu bao nhiêu $$\text{GB}$$ dữ liệu (làm tròn lên số nguyên) để chọn Gói B tiết kiệm hơn Gói A?

**Lời giải.**
Gọi $$x$$ ($$\text{GB}$$, $$x > 0$$) là lượng dữ liệu sử dụng mỗi tháng.
- Chi phí Gói A: $$50\,000 + 1\,000x$$ (đồng).
- Chi phí Gói B: $$80\,000 + 400x$$ (đồng).

Để Gói B tiết kiệm hơn (rẻ hơn hẳn) Gói A, ta lập bất phương trình:

$$\begin{aligned}
80\,000 + 400x &< 50\,000 + 1\,000x \\
400x - 1\,000x &< 50\,000 - 80\,000 \\
-600x &< -30\,000 \\
x &> 50 \quad (\text{chia cho } -600 < 0, \text{ đổi chiều}).
\end{aligned}$$

Vậy nếu dùng nhiều hơn $$50\text{ GB}$$/tháng (tức tối thiểu $$51\text{ GB}$$ nếu tính theo số nguyên $$\text{GB}$$) thì Gói B tiết kiệm hơn Gói A.
</div>

## Ứng dụng

- **Quản lí tài chính cá nhân và So sánh dịch vụ:** Như Ví dụ 4, bất phương trình bậc nhất là công cụ trực tiếp để tìm "điểm hòa vốn" giữa hai phương án thuê bao điện thoại, gói cước vận chuyển hay hình thức mua vé tháng so với vé lượt.
- **Kỹ thuật an toàn và Vật lí:** Tính số người tối đa trong thang máy ($$60x + 120 \le 600 \implies x \le 8$$), tốc độ tối thiểu để về đích đúng giờ, hay công suất tiêu thụ điện tối đa không làm nhảy cầu dao ($$220 \cdot I \le 3\,500$$).
- **Tin học (Điều kiện rẽ nhánh `if`):** Trong lập trình, mọi câu lệnh điều kiện như `if (hp <= 0)` hay `while (score < 100)` đều là bất phương trình bậc nhất. Khi thiết kế vòng lặp hoặc kiểm tra va chạm trong game, lập trình viên biến đổi các bất đẳng thức tuyến tính để xác định chính xác ngưỡng kích hoạt sự kiện.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa biểu diễn tập nghiệm bất phương trình bậc nhất trên trục số]({{ site.baseurl }}/public/images/chapter37/ex_26_02_ineq_numberline.svg)

**Bài 1.** Giải các bất phương trình sau:
a) $$3x + 5 < 17$$; $$\quad$$ b) $$10 - 2x \ge 4$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$3x < 12 \iff x < 4$$.
b) $$-2x \ge -6 \iff x \le 3$$ (chia cho $$-2 < 0$$, đổi chiều).

</details>

**Bài 2.** Giải bất phương trình: $$\dfrac{x - 3}{4} \le \dfrac{2x + 1}{3}$$.

<details markdown="1">
<summary>Đáp án</summary>

Nhân cả hai vế với $$12 > 0$$:

$$3(x - 3) \le 4(2x + 1) \iff 3x - 9 \le 8x + 4 \iff -5x \le 13 \iff x \ge -\frac{13}{5}.$$

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Trong các bất phương trình sau, bất phương trình nào là **bất phương trình bậc nhất một ẩn**? Giải thích đối với những trường hợp không phải.
a) $$5x - 1 > 0$$; $$\quad$$ b) $$0x + 3 < 0$$; $$\quad$$ c) $$x^2 - 4 \le 0$$; $$\quad$$ d) $$2x + y \ge 1$$.

<details markdown="1">
<summary>Đáp án</summary>

- Chỉ có **a)** $$5x - 1 > 0$$ là bất phương trình bậc nhất một ẩn ($$a = 5 \neq 0, b = -1$$).
- **b)** không phải vì hệ số $$a = 0$$.
- **c)** không phải vì ẩn $$x$$ có bậc $$2$$.
- **d)** không phải vì có tới hai ẩn $$x$$ và $$y$$.

</details>

**Bài 4.** Kiểm tra xem $$x = -3$$ có phải là nghiệm của bất phương trình $$2x + 5 < -x - 1$$ hay không.

<details markdown="1">
<summary>Đáp án</summary>

Thay $$x = -3$$ vào hai vế:
- Vế trái: $$2(-3) + 5 = -1$$.
- Vế phải: $$-(-3) - 1 = 2$$.
Vì $$-1 < 2$$ là khẳng định đúng, nên $$x = -3$$ **là nghiệm** của bất phương trình.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Tìm tất cả các số nguyên dương $$x$$ thỏa mãn bất phương trình:

$$\frac{3x - 1}{2} - \frac{x + 2}{3} < 2.$$

<details markdown="1">
<summary>Đáp án</summary>

Nhân cả hai vế với $$6 > 0$$:

$$3(3x - 1) - 2(x + 2) < 12 \iff 9x - 3 - 2x - 4 < 12 \iff 7x - 7 < 12 \iff 7x < 19 \iff x < \frac{19}{7} \approx 2{,}71.$$

Vì $$x$$ là số nguyên dương ($$x \in \mathbb{N}^*$$) nên $$x \in \{1; 2\}$$.

</details>

**Bài 6.** Một cuộc thi trắc nghiệm gồm $$20$$ câu hỏi. Mỗi câu trả lời đúng được cộng $$5$$ điểm, mỗi câu trả lời sai bị trừ $$2$$ điểm (không bỏ câu nào). Hỏi thí sinh cần trả lời đúng ít nhất bao nhiêu câu để đạt từ $$72$$ điểm trở lên?

<details markdown="1">
<summary>Đáp án</summary>

Gọi $$x$$ là số câu trả lời đúng ($$x \in \mathbb{N}, 0 \le x \le 20$$). Số câu trả lời sai là $$20 - x$$.
Tổng số điểm đạt được là $$5x - 2(20 - x)$$. Theo đề bài:

$$5x - 2(20 - x) \ge 72 \iff 5x - 40 + 2x \ge 72 \iff 7x \ge 112 \iff x \ge 16.$$

Vậy thí sinh cần trả lời đúng ít nhất **$$16$$ câu**.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Hoàn thành bảng so sánh giữa **phương trình bậc nhất** và **bất phương trình bậc nhất** (cùng lấy ví dụ $$a = -2, b = 6$$), đồng thời nêu điểm khác biệt quan trọng nhất khi giải:

| Tiêu chí | Phương trình $$-2x + 6 = 0$$ | Bất phương trình $$-2x + 6 > 0$$ |
| :--- | :--- | :--- |
| Bước chuyển vế | $$\dots$$ | $$\dots$$ |
| Bước chia cho $$a = -2$$ | $$\dots$$ | $$\dots$$ |
| Tập nghiệm | $$\dots$$ | $$\dots$$ |

<details markdown="1">
<summary>Đáp án</summary>

- **Chuyển vế:** $$-2x = -6$$ (phương trình); $$-2x > -6$$ (bất phương trình).
- **Chia cho $$a = -2$$:** $$x = 3$$ (phương trình); $$x < 3$$ (bất phương trình — **đổi chiều** $$>$$ thành $$<$$).
- **Tập nghiệm:** $$S = \{3\}$$ (một điểm duy nhất); $$x < 3$$, tức khoảng $$(-\infty; 3)$$ (vô số nghiệm).
Điểm khác biệt quan trọng nhất là dấu của hệ số $$a$$: khi chia cho số âm, dấu `=` giữ nguyên nhưng dấu bất đẳng thức phải đổi chiều.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8.** Trong định nghĩa bất phương trình bậc nhất $$ax + b > 0$$, ta luôn đòi hỏi $$a \neq 0$$. Nhưng điều gì sẽ xảy ra nếu ta xét bất phương trình chứa tham số $$m$$ có dạng $$(m - 1)x + 2 > 0$$ và lỡ rơi vào trường hợp $$m = 1$$ (khiến hệ số của $$x$$ bằng $$0$$)? Khi đó bất phương trình trở thành $$0x + 2 > 0$$: tập nghiệm của nó là gì? Và nếu thay $$+2$$ bằng $$-5$$ để được $$0x - 5 > 0$$ thì tập nghiệm lại thay đổi ra sao?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Giải bất phương trình: $$2x - 7 > 3$$.

<details markdown="1">
<summary>Đáp án</summary>

$$2x > 10 \implies x > 5$$.

</details>

**Bài tập 2 (Thông hiểu).** Giải bất phương trình: $$5(x - 1) - 7x \ge 9$$.

<details markdown="1">
<summary>Đáp án</summary>

$$5x - 5 - 7x \ge 9 \iff -2x \ge 14 \iff x \le -7$$ (chia $$-2 < 0$$, đổi chiều!).

</details>

**Bài tập 3 (Vận dụng).** Bạn Nam có $$150\,000$$ đồng. Nam muốn mua $$1$$ chiếc ba lô giá $$85\,000$$ đồng và một số quyển vở giá $$12\,000$$ đồng/quyển. Hỏi Nam mua được nhiều nhất bao nhiêu quyển vở?

<details markdown="1">
<summary>Đáp án</summary>

Gọi số quyển vở mua được là $$x$$ ($$x \in \mathbb{N}$$).
Tổng số tiền không vượt quá $$150\,000$$: $$85\,000 + 12\,000x \le 150\,000$$.
Suy ra $$12\,000x \le 65\,000 \implies x \le \dfrac{65}{12} \approx 5{,}41$$.
Vì $$x$$ là số tự nhiên nên Nam mua được nhiều nhất **$$5$$ quyển vở**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Bất phương trình bậc nhất một ẩn:** dạng $$ax + b < 0$$ (hoặc $$>, \le, \ge$$) với $$a \neq 0$$.
- **Giải bất phương trình:** áp dụng quy tắc chuyển vế đổi dấu và quy tắc nhân/chia — **luôn đổi chiều bất đẳng thức khi nhân hoặc chia cho số âm**.
- **Biểu diễn tập nghiệm trên trục số:** `<` hoặc `>` dùng ngoặc tròn `(` `)`; `≤` hoặc `≥` dùng ngoặc vuông `[` `]`.
</div>
