---
layout: post
title: "Chia đa thức một biến"
chapter: '22'
order: 5
lang: vi
categories:
- chapter22
lesson_type: required
excerpt: "Chia đơn thức cho đơn thức, chia đa thức cho đơn thức và thuật toán đặt chia đa thức một biến (chia hết và chia có dư)."
---

Phép chia đa thức một biến hoạt động theo đúng quy trình "đặt tính chia dài" của số tự nhiên ở tiểu học: chia hạng tử bậc cao nhất trước, nhân ngược lại, trừ đi để hạ bậc, rồi lặp lại cho tới khi phần dư có bậc nhỏ hơn đa thức chia.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện phép chia đơn thức cho đơn thức và chia đa thức cho đơn thức ($$x^m : x^n = x^{m-n}$$ với $$m \ge n$$);
- thực hiện thành thạo thuật toán đặt tính chia hai đa thức một biến đã sắp xếp (cả phép chia hết và phép chia có dư);
- viết đúng đẳng thức phép chia có dư $$A(x) = B(x) \cdot Q(x) + R(x)$$ với điều kiện bậc của $$R(x)$$;
- vận dụng phép chia đa thức để giải quyết các bài toán tìm tham số chia hết và hình học.

</div>

## Bài toán mở đầu

Ở bài học trước, ta biết một mảnh vườn hình chữ nhật có chiều dài $$2x + 3$$ và chiều rộng $$x + 2$$ thì có diện tích là $$2x^2 + 7x + 6$$. Bây giờ, hãy thử đảo ngược bài toán:

Một tấm bảng quảng cáo hình chữ nhật có diện tích biểu diễn bởi đa thức $$A(x) = 2x^2 + 7x + 6$$ và chiều rộng là $$B(x) = x + 2$$ (với $$x > 0$$). Người thợ cần biết biểu thức của chiều dài để cắt khung nhôm cho vừa khít.

**Câu hỏi:** Nếu biết đa thức tích $$A(x)$$ và một thừa số $$B(x)$$, làm thế nào để thực hiện phép toán ngược tìm lại đa thức chiều dài, và điều gì xảy ra nếu phép chia không hết?

## Trực giác và Khám phá

Để hiểu phép chia đa thức, hãy đặt phép chia số tự nhiên $$276 : 12$$ bên cạnh phép chia $$(2x^2 + 7x + 6) : (x + 2)$$ (lưu ý khi thay $$x = 10$$ thì $$2x^2 + 7x + 6 = 276$$ và $$x + 2 = 12$$).

Khi chia $$276$$ cho $$12$$, ta không đoán mò cả đáp số ngay một lúc mà làm từng hàng từ trái sang phải (từ hàng lớn nhất):
1. Lấy $$200 : 10 = 20$$ (tức lấy $$2x^2 : x = 2x$$).
2. Nhân ngược $$2x$$ với $$(x + 2)$$ được $$2x^2 + 4x$$.
3. Lấy $$(2x^2 + 7x + 6) - (2x^2 + 4x)$$ để triệt tiêu bậc cao nhất $$2x^2$$, còn lại $$3x + 6$$.
4. Tiếp tục lấy hạng tử bậc cao nhất của phần còn lại là $$3x$$ chia cho $$x$$, được $$+3$$. Nhân ngược $$3(x + 2) = 3x + 6$$, trừ đi còn $$0$$.

Vậy thương là $$2x + 3$$ (tại $$x = 10$$ là $$23$$) và dư $$0$$! Toàn bộ thuật toán chia đa thức chỉ là việc **liên tục triệt tiêu hạng tử bậc cao nhất** cho đến khi phần dư có bậc nhỏ hơn hẳn đa thức chia (nên không thể chia tiếp được nữa).

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Chia cho đơn thức).**
- **Chia đơn thức cho đơn thức:** $$(ax^m) : (bx^n) = \dfrac{a}{b} x^{m - n}$$ (với $$b \neq 0$$ và $$m \ge n$$).
- **Chia đa thức cho đơn thức:** Muốn chia đa thức $$A(x)$$ cho đơn thức $$B(x)$$ (khi mọi hạng tử của $$A(x)$$ đều chia hết cho $$B(x)$$), ta chia **từng hạng tử** của $$A(x)$$ cho $$B(x)$$ rồi cộng các kết quả lại.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Phép chia có dư đa thức).** Với hai đa thức một biến $$A(x)$$ và $$B(x) \neq 0$$ bất kì, tồn tại duy nhất hai đa thức thương $$Q(x)$$ và đa thức dư $$R(x)$$ sao cho:

$$A(x) = B(x) \cdot Q(x) + R(x),$$

trong đó $$R(x) = 0$$ (ta nói $$A(x)$$ **chia hết** cho $$B(x)$$) hoặc bậc của $$R(x)$$ **nhỏ hơn hẳn** bậc của $$B(x)$$.
</div>

<div class="textbook-statement" markdown="1">
**Quy trình đặt tính chia hai đa thức một biến:**
1. Thu gọn và sắp xếp cả đa thức bị chia $$A(x)$$ và đa thức chia $$B(x)$$ theo luỹ thừa giảm dần của $$x$$ (nếu $$A(x)$$ khuyết bậc nào thì chừa trống hoặc viết $$0x^k$$ ở vị trí đó).
2. Lấy hạng tử bậc cao nhất của $$A(x)$$ chia cho hạng tử bậc cao nhất của $$B(x)$$ để được hạng tử đầu tiên của thương.
3. Nhân hạng tử vừa tìm được với toàn bộ $$B(x)$$ rồi lấy $$A(x)$$ trừ đi tích đó để thu được **dư thứ nhất**.
4. Lặp lại các bước trên đối với phần dư vừa tìm được cho đến khi phần dư bằng $$0$$ hoặc có bậc nhỏ hơn bậc của $$B(x)$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Quên chừa cột cho bậc bị khuyết:** Khi chia $$x^3 - 1$$ cho $$x - 1$$, nếu viết liền $$x^3 - 1$$ mà không chừa chỗ cho $$0x^2$$ và $$0x$$, bạn sẽ rất dễ viết nhầm hạng tử $$x^2$$ hoặc $$x$$ thẳng cột với $$-1$$.
- **Trừ nhầm dấu ở bước hạ bậc:** Khi trừ $$-3x^2 - (-4x^2)$$, kết quả phải là $$+x^2$$ chứ không phải $$-7x^2$$. Mẹo an toàn là đổi dấu rồi cộng nhẩm cẩn thận từng cột.
- **Dừng chia quá sớm:** Nếu đang chia cho $$(x - 2)$$ (bậc $$1$$) mà phần dư vẫn còn bậc $$1$$ (như $$3x + 1$$), bạn vẫn **phải chia tiếp** vì bậc của dư chưa nhỏ hơn bậc của đa thức chia.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Chia đa thức cho đơn thức).** Thực hiện các phép chia sau:

1. $$(6x^4 - 9x^3 + 12x^2) : (3x^2)$$:

   $$(6x^4 : 3x^2) + (-9x^3 : 3x^2) + (12x^2 : 3x^2) = 2x^2 - 3x + 4.$$

2. $$(8x^3 - 4x^2 + 2x) : (-2x)$$:

   $$(8x^3 : (-2x)) + (-4x^2 : (-2x)) + (2x : (-2x)) = -4x^2 + 2x - 1.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Chia hết).** Chia đa thức $$A(x) = 2x^2 + 7x + 6$$ cho $$B(x) = x + 2$$.

- **Bước 1:** Lấy $$2x^2 : x = 2x$$. Nhân ngược: $$2x(x + 2) = 2x^2 + 4x$$.
  Trừ đi: $$(2x^2 + 7x + 6) - (2x^2 + 4x) = 3x + 6$$.
- **Bước 2:** Lấy $$3x : x = 3$$. Nhân ngược: $$3(x + 2) = 3x + 6$$.
  Trừ đi: $$(3x + 6) - (3x + 6) = 0$$.

Vậy $$(2x^2 + 7x + 6) : (x + 2) = 2x + 3$$ (phép chia hết). Chiều dài tấm bảng quảng cáo ở bài toán mở đầu là $$2x + 3$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chia có dư).** Chia $$A(x) = 2x^3 - 3x^2 - 3x + 5$$ cho $$B(x) = x - 2$$.

- **Bước 1:** $$2x^3 : x = 2x^2$$. Nhân ngược: $$2x^2(x - 2) = 2x^3 - 4x^2$$.
  Trừ đi: $$(2x^3 - 3x^2 - 3x + 5) - (2x^3 - 4x^2) = x^2 - 3x + 5$$.
- **Bước 2:** $$x^2 : x = x$$. Nhân ngược: $$x(x - 2) = x^2 - 2x$$.
  Trừ đi: $$(x^2 - 3x + 5) - (x^2 - 2x) = -x + 5$$.
- **Bước 3:** $$(-x) : x = -1$$. Nhân ngược: $$-1(x - 2) = -x + 2$$.
  Trừ đi: $$(-x + 5) - (-x + 2) = 3$$.

Vì bậc của $$3$$ (bậc $$0$$) nhỏ hơn bậc của $$x - 2$$ (bậc $$1$$) nên phép chia dừng lại.
Vậy thương là $$Q(x) = 2x^2 + x - 1$$ và dư là $$R(x) = 3$$. Ta viết:

$$2x^3 - 3x^2 - 3x + 5 = (x - 2)(2x^2 + x - 1) + 3.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Đa thức bị chia khuyết bậc).** Thực hiện phép chia $$(x^3 - 1) : (x - 1)$$.

Viết đầy đủ các bậc bị khuyết: $$A(x) = x^3 + 0x^2 + 0x - 1$$.
- **Bước 1:** $$x^3 : x = x^2$$. Nhân ngược $$x^2(x - 1) = x^3 - x^2$$. Trừ đi còn: $$x^2 + 0x - 1$$.
- **Bước 2:** $$x^2 : x = x$$. Nhân ngược $$x(x - 1) = x^2 - x$$. Trừ đi còn: $$x - 1$$.
- **Bước 3:** $$x : x = 1$$. Nhân ngược $$1(x - 1) = x - 1$$. Trừ đi còn: $$0$$.

Vậy $$(x^3 - 1) : (x - 1) = x^2 + x + 1$$.
</div>

## Ứng dụng

- **Hình học:** Tìm chiều dài hoặc chiều cao của hình hộp chữ nhật khi biết biểu thức thể tích $$V(x)$$ và diện tích đáy $$S(x)$$ thông qua phép chia $$h(x) = V(x) : S(x)$$.
- **Tin học và Viễn thông:** Mỗi gói dữ liệu truyền qua mạng Wi-Fi hay mã vạch QR đều đính kèm một mã kiểm tra lỗi gọi là **CRC** (Cyclic Redundancy Check). Máy tính coi chuỗi bit `0` và `1` là các hệ số của một đa thức rồi thực hiện **phép chia đa thức** lấy phần dư để phát hiện ngay xem dữ liệu có bị nhiễu trên đường truyền hay không!
- **Đại số:** Phép chia hết giúp tách một đa thức bậc cao thành tích các đa thức bậc thấp hơn để tìm toàn bộ các nghiệm của nó.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa chia đa thức cho đơn thức và chia đặt tính]({{ site.baseurl }}/public/images/chapter22/ex_11_05_poly_div.svg)

**Bài 1.** Thực hiện phép chia: $$(12x^4 - 6x^3 + 9x^2) : (3x^2)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$(12x^4 : 3x^2) + (-6x^3 : 3x^2) + (9x^2 : 3x^2) = 4x^2 - 2x + 3$$.

</details>

**Bài 2.** Thực hiện phép chia: $$(x^2 + 5x + 6) : (x + 3)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$x^2 : x = x$$; trừ $$x(x + 3) = x^2 + 3x$$ còn $$2x + 6$$.
$$2x : x = 2$$; trừ $$2(x + 3) = 2x + 6$$ còn $$0$$.
Kết quả: $$x + 2$$ (chia hết).

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Thực hiện phép chia $$A(x) = x^3 + 2x^2 - 5$$ cho $$B(x) = x + 1$$ rồi viết kết quả dưới dạng $$A(x) = B(x) \cdot Q(x) + R(x)$$.

<details markdown="1">
<summary>Đáp án</summary>

Viết $$A(x) = x^3 + 2x^2 + 0x - 5$$:
- $$x^3 : x = x^2$$, trừ $$x^2(x + 1) = x^3 + x^2$$ còn $$x^2 + 0x - 5$$.
- $$x^2 : x = x$$, trừ $$x(x + 1) = x^2 + x$$ còn $$-x - 5$$.
- $$(-x) : x = -1$$, trừ $$-1(x + 1) = -x - 1$$ còn $$-4$$.

Vậy thương $$Q(x) = x^2 + x - 1$$, dư $$R(x) = -4$$:

$$x^3 + 2x^2 - 5 = (x + 1)(x^2 + x - 1) - 4.$$

</details>

**Bài 4.** Khi chia một đa thức $$A(x)$$ cho đa thức $$B(x) = x^2 + 3x - 1$$, phần dư $$R(x)$$ có thể có bậc là bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

Vì $$B(x)$$ có bậc $$2$$ nên nếu $$R(x) \neq 0$$ thì bậc của $$R(x)$$ phải nhỏ hơn $$2$$, tức là $$R(x)$$ chỉ có thể có bậc **$$1$$** hoặc bậc **$$0$$** (hằng số), hoặc $$R(x) = 0$$ (không có bậc).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Tìm giá trị của $$a$$ để đa thức $$P(x) = 2x^3 - 5x^2 + x + a$$ chia hết cho $$x - 2$$.

<details markdown="1">
<summary>Đáp án</summary>

Thực hiện đặt chia $$(2x^3 - 5x^2 + x + a)$$ cho $$(x - 2)$$:
- $$2x^3 : x = 2x^2$$, trừ $$2x^2(x - 2) = 2x^3 - 4x^2$$ còn $$-x^2 + x + a$$.
- $$(-x^2) : x = -x$$, trừ $$-x(x - 2) = -x^2 + 2x$$ còn $$-x + a$$.
- $$(-x) : x = -1$$, trừ $$-1(x - 2) = -x + 2$$ còn $$a - 2$$.

Để phép chia hết thì dư phải bằng $$0$$, suy ra $$a - 2 = 0 \implies a = 2$$.

</details>

**Bài 6.** Tìm thương và dư trong phép chia $$(x^4 - 1)$$ cho $$(x^2 + 1)$$, rồi kiểm tra lại bằng phép nhân đa thức.

<details markdown="1">
<summary>Đáp án</summary>

Viết $$x^4 + 0x^3 + 0x^2 + 0x - 1$$:
- $$x^4 : x^2 = x^2$$, trừ $$x^2(x^2 + 1) = x^4 + x^2$$ còn $$-x^2 - 1$$.
- $$(-x^2) : x^2 = -1$$, trừ $$-1(x^2 + 1) = -x^2 - 1$$ còn $$0$$.

Thương là $$x^2 - 1$$, dư là $$0$$.
Kiểm tra lại: $$(x^2 + 1)(x^2 - 1) = x^4 - x^2 + x^2 - 1 = x^4 - 1$$ (đúng).

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Khi thực hiện phép chia $$(x^2 + 5x + 3) : (x + 1)$$, bạn Lan tìm được thương là $$x$$ và dư là $$4x + 3$$ rồi dừng lại và kết luận: $$x^2 + 5x + 3 = (x + 1) \cdot x + (4x + 3)$$. Theo em, đẳng thức bạn Lan viết có đúng không, nhưng vì sao đây chưa phải là kết quả đúng của phép chia đa thức?

<details markdown="1">
<summary>Đáp án</summary>

Về mặt cộng trừ thì đẳng thức $$(x + 1)x + (4x + 3) = x^2 + 5x + 3$$ là đúng, nhưng **kết quả phép chia chưa hợp lệ** vì đa thức dư $$4x + 3$$ có bậc $$1$$, **bằng** bậc của đa thức chia $$x + 1$$.
Ta phải chia tiếp $$4x : x = 4$$, khi đó thương đúng là $$x + 4$$ và dư đúng là $$-1$$ (bậc $$0 < 1$$).

</details>

**Bài 8.** So sánh phép chia đa thức có dư $$A(x) = B(x) \cdot Q(x) + R(x)$$ với phép chia có dư số tự nhiên $$a = b \cdot q + r$$. Điểm giống nhau về điều kiện của "phần dư" là gì?

<details markdown="1">
<summary>Đáp án</summary>

- Ở số tự nhiên: $$0 \le r < b$$ (số dư phải **nhỏ hơn** số chia về mặt giá trị).
- Ở đa thức: $$R(x) = 0$$ hoặc $$\text{bậc}(R) < \text{bậc}(B)$$ (đa thức dư phải **nhỏ hơn** đa thức chia về mặt bậc).

</details>

### Bậc 5: Khám phá mở rộng

**Bài 9.** Hãy thử thực hiện $$3$$ phép chia bất kì có dạng $$P(x) : (x - a)$$ (ví dụ chia cho $$x - 1$$, $$x - 2$$, $$x + 1$$), rồi so sánh **số dư $$R$$** thu được với giá trị **$$P(a)$$** (thay $$x = a$$ vào đa thức bị chia). Em phát hiện ra quy luật kì diệu nào? (Quy luật này trong toán học gọi là *Định lí Bézout*).

**Bài 10.** Khi nào thì một đa thức $$A(x)$$ chia hết cho đơn thức $$bx^n$$? Thử đặt điều kiện về số mũ của tất cả các hạng tử trong $$A(x)$$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính: $$(10x^5 - 5x^3 + 15x^2) : (-5x^2)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$-2x^3 + x - 3$$.

</details>

**Bài tập 2 (Thông hiểu).** Thực hiện phép chia: $$(x^2 - 5x + 6) : (x - 2)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$x^2 : x = x$$, trừ $$x(x - 2) = x^2 - 2x$$ còn $$-3x + 6$$; $$(-3x) : x = -3$$, trừ $$-3(x - 2)$$ còn $$0$$.
Kết quả: $$x - 3$$ (chia hết).

</details>

**Bài tập 3 (Vận dụng).** Tìm giá trị của $$a$$ để đa thức $$x^3 - 3x^2 + 5x + a$$ chia hết cho $$x - 2$$.

<details markdown="1">
<summary>Đáp án</summary>

Thực hiện chia hoặc thay $$x = 2$$:
Khi chia $$x^3 - 3x^2 + 5x + a$$ cho $$x - 2$$, thương là $$x^2 - x + 3$$ và dư là $$a + 6$$.
Để chia hết thì $$a + 6 = 0 \implies a = -6$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Trước khi đặt chia đa thức, luôn **sắp xếp giảm dần** theo luỹ thừa của $$x$$ và chừa cột cho các bậc bị khuyết.
- Quá trình chia dừng lại khi phần dư bằng $$0$$ (chia hết) hoặc có bậc **nhỏ hơn hẳn** bậc đa thức chia.
- Mọi phép chia đa thức đều viết được dưới dạng $$A(x) = B(x) \cdot Q(x) + R(x)$$.
</div>
