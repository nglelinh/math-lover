---
layout: post
title: "Đa thức một biến"
chapter: '22'
order: 2
lang: vi
categories:
- chapter22
lesson_type: required
excerpt: "Đơn thức, đa thức một biến, cách thu gọn và sắp xếp theo luỹ thừa giảm dần, xác định bậc, hệ số và nghiệm."
---

Những biểu thức gọn gàng như $$3x^2 - 5x + 2$$ hay $$x^3 + 4x$$ — chỉ chứa một chữ cái $$x$$ với các số mũ tự nhiên — gọi là **đa thức một biến**. Chúng xuất hiện ở khắp nơi: từ quỹ đạo quả bóng bay trong vật lí đến đường cong thiết kế thân ô tô.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết được đơn thức một biến và đa thức một biến;
- thu gọn và sắp xếp đa thức theo luỹ thừa giảm dần (hoặc tăng dần) của biến;
- xác định đúng **bậc**, **hệ số cao nhất**, **hệ số tự do** của một đa thức sau khi thu gọn;
- kiểm tra một số có phải là **nghiệm** của đa thức hay không và tìm nghiệm của các đa thức đơn giản.

</div>

## Bài toán mở đầu

Trong một trận bóng đá, thủ môn phát bóng mạnh lên không trung từ độ cao $$1\text{ m}$$ so với mặt sân. Các nhà vật lí mô tả độ cao $$h$$ (tính bằng mét) của quả bóng sau $$t$$ giây bởi biểu thức:

$$h(t) = -5t^2 + 12t + 1.$$

Nhìn vào biểu thức này, ta thấy chỉ có một biến duy nhất là thời gian $$t$$, với các số mũ tự nhiên $$2, 1, 0$$. Muốn biết lúc nào quả bóng lên cao nhất, lúc nào nó ở độ cao $$1\text{ m}$$, hay chính xác giây thứ mấy thì bóng chạm mặt đất ($$h(t) = 0$$), ta cần làm việc với cấu trúc của loại biểu thức đặc biệt này.

**Câu hỏi:** Biểu thức $$-5t^2 + 12t + 1$$ được cấu tạo từ những thành phần nào, làm sao đọc nhanh các đặc trưng của nó, và giá trị $$t$$ làm cho $$h(t) = 0$$ được gọi là gì?

## Trực giác và Khám phá

Hãy tưởng tượng một **đa thức một biến** giống như một **đoàn tàu hỏa** chỉ chở duy nhất loại hàng mang tên $$x$$, nhưng chia làm nhiều toa theo kích thước luỹ thừa: toa $$x^3$$, toa $$x^2$$, toa $$x$$, và toa cuối cùng là toa "số tự do" (tức $$x^0 = 1$$).

- Mỗi toa hàng riêng lẻ có dạng $$ax^k$$ được gọi là một **đơn thức một biến**.
- Nếu trên đoàn tàu có hai toa cùng loại $$x^3$$ (chẳng hạn $$-2x^3$$ và $$+4x^3$$), ta hoàn toàn có thể gộp chúng lại thành một toa duy nhất là $$2x^3$$. Quá trình gộp các hạng tử cùng số mũ đó gọi là **thu gọn đa thức**.
- Sau khi gộp xong, ta thường xếp toa đầu tàu có số mũ lớn nhất lên trước, rồi nhỏ dần về phía sau (gọi là **sắp xếp theo luỹ thừa giảm dần**). Lúc này, nhìn vào toa đầu tiên là biết ngay sức mạnh (bậc) của cả đoàn tàu!

Còn **nghiệm** của đa thức $$P(x)$$ là gì? Đó chính là con số $$x = a$$ đặc biệt làm cho toàn bộ biểu thức "cân bằng về đúng số $$0$$", tức là $$P(a) = 0$$ — giống như thời điểm quả bóng chạm mặt đất có độ cao bằng $$0$$ vậy.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đơn thức và đa thức một biến).**
- **Đơn thức một biến** (biến $$x$$) là biểu thức đại số có dạng tích của một số thực với một luỹ thừa của biến $$x$$, tức là dạng $$a x^k$$, với $$a \in \mathbb{R}$$ là **hệ số** và $$k \in \mathbb{N}$$ là **số mũ** (cũng là **bậc** của đơn thức nếu $$a \neq 0$$).
- **Đa thức một biến** là tổng của những đơn thức của cùng một biến đó. Mỗi đơn thức trong tổng gọi là một **hạng tử** của đa thức.

*Lưu ý:* Mỗi số thực khác $$0$$ được coi là một đơn thức bậc $$0$$. Số $$0$$ được gọi là **đa thức không** và **không có bậc**.
</div>

Để thuận tiện khi tính toán và so sánh, ta thường **thu gọn** đa thức (cộng trừ các hạng tử có cùng số mũ của biến) và **sắp xếp** các hạng tử theo luỹ thừa giảm dần của biến:

$$P(x) = a_n x^n + a_{n-1} x^{n-1} + \ldots + a_1 x + a_0 \qquad (a_n \neq 0).$$

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Bậc, hệ số cao nhất và hệ số tự do).** Với đa thức $$P(x)$$ khác đa thức không đã viết ở dạng thu gọn:
- **Bậc** của đa thức $$P(x)$$ là số mũ lớn nhất $$n$$ của biến có hệ số khác $$0$$.
- **Hệ số cao nhất** là hệ số $$a_n$$ của hạng tử có bậc cao nhất.
- **Hệ số tự do** là hệ số $$a_0$$ (hạng tử không chứa biến).
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Nghiệm của đa thức một biến).** Nếu tại $$x = a$$, giá trị của đa thức $$P(x)$$ bằng $$0$$ (tức là $$P(a) = 0$$) thì ta nói $$a$$ (hoặc $$x = a$$) là một **nghiệm** của đa thức $$P(x)$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Xác định bậc trước khi thu gọn:** Với $$P(x) = 2x^3 + x^2 - 2x^3 + 5$$, nếu nhìn vội có thể tưởng bậc là $$3$$. Nhưng sau khi thu gọn $$(2x^3 - 2x^3) + x^2 + 5 = x^2 + 5$$, bậc thực sự của $$P(x)$$ là **$$2$$**.
- **Quên dấu âm của hệ số:** Trong đa thức $$3x^2 - 5x - 7$$, hệ số của $$x$$ là **$$-5$$** (không phải $$5$$) và hệ số tự do là **$$-7$$** (không phải $$7$$).
- **Nhầm $$x = 0$$ luôn là nghiệm:** Giá trị $$P(0)$$ chính là hệ số tự do $$a_0$$. Do đó, $$x = 0$$ chỉ là nghiệm của $$P(x)$$ khi và chỉ khi hệ số tự do bằng $$0$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Thu gọn và sắp xếp đa thức $$P(x) = 3x - 2x^3 + 5 + 4x^3 - 3x + x^2$$ theo luỹ thừa giảm dần của $$x$$, rồi chỉ ra bậc, hệ số cao nhất và hệ số tự do.

Nhóm các hạng tử có cùng số mũ của $$x$$:

$$P(x) = (-2x^3 + 4x^3) + x^2 + (3x - 3x) + 5 = 2x^3 + x^2 + 5.$$

Từ dạng thu gọn này, ta đọc ngay được:
- **Bậc** của $$P(x)$$ là $$3$$.
- **Hệ số cao nhất** là $$2$$ (hệ số của $$x^3$$).
- **Hệ số tự do** là $$5$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Thu gọn đa thức $$M(x) = 5x^4 - 3x^2 + 2x - 5x^4 + 7x^2 - 2x + 8$$ và tìm bậc của nó.

$$M(x) = (5x^4 - 5x^4) + (-3x^2 + 7x^2) + (2x - 2x) + 8 = 4x^2 + 8.$$

Hai hạng tử bậc $$4$$ và bậc $$1$$ đã triệt tiêu hoàn toàn. Vậy $$M(x)$$ có **bậc $$2$$**, hệ số cao nhất là $$4$$ và hệ số tự do là $$8$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Cho đa thức $$Q(x) = x^2 - x - 2$$. Kiểm tra xem các số $$x = 2$$, $$x = -1$$ và $$x = 0$$ có phải là nghiệm của $$Q(x)$$ hay không.

- Tại $$x = 2$$: $$Q(2) = 2^2 - 2 - 2 = 4 - 2 - 2 = 0 \implies x = 2$$ là **nghiệm** của $$Q(x)$$.
- Tại $$x = -1$$: $$Q(-1) = (-1)^2 - (-1) - 2 = 1 + 1 - 2 = 0 \implies x = -1$$ cũng là **nghiệm** của $$Q(x)$$.
- Tại $$x = 0$$: $$Q(0) = 0^2 - 0 - 2 = -2 \neq 0 \implies x = 0$$ **không phải** là nghiệm của $$Q(x)$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4.** Tìm nghiệm của các đa thức sau:
1. $$f(x) = 4x - 10$$:
   Ta giải $$f(x) = 0 \iff 4x - 10 = 0 \iff 4x = 10 \iff x = \dfrac{10}{4} = 2{,}5$$.
   Vậy nghiệm của $$f(x)$$ là $$x = 2{,}5$$.

2. $$g(x) = (x - 3)(2x + 4)$$:
   Một tích bằng $$0$$ khi ít nhất một thừa số bằng $$0$$:
   - $$x - 3 = 0 \implies x = 3$$;
   - $$2x + 4 = 0 \implies 2x = -4 \implies x = -2$$.
   Vậy $$g(x)$$ có hai nghiệm là $$x = 3$$ và $$x = -2$$.
</div>

## Ứng dụng

Đa thức một biến xuất hiện trong nhiều bài toán mô hình hoá thực tế:

- **Vật lí:** Quỹ đạo chuyển động thẳng đứng $$h(t) = -5t^2 + 12t + 1$$ giúp dự đoán độ cao vật thể tại bất kì thời điểm $$t$$ nào. Tại $$t = 0$$, $$h(0) = 1\text{ m}$$ chính là hệ số tự do — độ cao ban đầu lúc phát bóng.
- **Kinh tế:** Một xưởng sản xuất có hàm lợi nhuận (nghìn đồng) theo số sản phẩm $$x$$ là $$L(x) = -2x^2 + 120x - 1000$$. Nghiệm của đa thức $$L(x)$$ chính là **điểm hoà vốn** (bắt đầu từ mốc sản lượng đó xưởng không bị lỗ).
- **Đồ họa máy tính:** Các đường cong mượt mà dùng để vẽ phông chữ trên màn hình và thiết kế vỏ máy bay, ô tô (đường cong Bézier) được lập trình từ các đa thức một biến theo tham số $$t$$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa bậc, hệ số cao nhất và hệ số tự do của đa thức một biến]({{ site.baseurl }}/public/images/chapter22/ex_11_02_poly_1var.svg)

**Bài 1.** Thu gọn và sắp xếp đa thức $$A(x) = 3x^2 - 7x + 1 - 5x^2 + 7x + 4x^3 - 6$$ theo luỹ thừa giảm dần của $$x$$. Chỉ ra bậc, hệ số cao nhất và hệ số tự do.

<details markdown="1">
<summary>Đáp án</summary>

$$A(x) = 4x^3 + (3x^2 - 5x^2) + (-7x + 7x) + (1 - 6) = 4x^3 - 2x^2 - 5.$$

Đa thức $$A(x)$$ có bậc $$3$$, hệ số cao nhất là $$4$$, hệ số tự do là $$-5$$.

</details>

**Bài 2.** Cho $$P(x) = x^3 - 4x^2 + 3x$$. Kiểm tra xem $$x = 0$$, $$x = 1$$, $$x = 2$$ có phải là nghiệm của $$P(x)$$ không.

<details markdown="1">
<summary>Đáp án</summary>

- $$P(0) = 0^3 - 4 \cdot 0^2 + 3 \cdot 0 = 0 \implies x = 0$$ là nghiệm.
- $$P(1) = 1^3 - 4 \cdot 1^2 + 3 \cdot 1 = 1 - 4 + 3 = 0 \implies x = 1$$ là nghiệm.
- $$P(2) = 2^3 - 4 \cdot 2^2 + 3 \cdot 2 = 8 - 16 + 6 = -2 \neq 0 \implies x = 2$$ không phải là nghiệm.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Cho đa thức $$P(x) = 3x^4 - 5x^2 + 7x - 2$$. Hãy tính $$P(0)$$ và $$P(1)$$, rồi nhận xét mối liên hệ giữa $$P(0), P(1)$$ với các hệ số của đa thức.

<details markdown="1">
<summary>Đáp án</summary>

- $$P(0) = -2$$, đúng bằng **hệ số tự do** của $$P(x)$$.
- $$P(1) = 3 \cdot 1^4 - 5 \cdot 1^2 + 7 \cdot 1 - 2 = 3 - 5 + 7 - 2 = 3$$, đúng bằng **tổng tất cả các hệ số** của $$P(x)$$.

</details>

**Bài 4.** Viết một đa thức một biến $$x$$ có bậc $$4$$, có đúng $$3$$ hạng tử, hệ số cao nhất là $$-2$$ và hệ số tự do là $$9$$.

<details markdown="1">
<summary>Đáp án</summary>

Ví dụ: $$P(x) = -2x^4 + 5x^2 + 9$$ (hoặc $$-2x^4 + x + 9$$, miễn là hạng tử bậc cao nhất là $$-2x^4$$, hệ số tự do là $$9$$ và có thêm đúng $$1$$ hạng tử khác $$0$$ bậc $$1, 2$$ hoặc $$3$$).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Chứng minh rằng đa thức $$H(x) = x^2 + 5$$ không có nghiệm nào (trong tập số thực).

<details markdown="1">
<summary>Đáp án</summary>

Với mọi số thực $$x$$, ta luôn có $$x^2 \ge 0$$.
Do đó $$H(x) = x^2 + 5 \ge 0 + 5 = 5 > 0$$ với mọi $$x$$.
Vì $$H(x)$$ không bao giờ bằng $$0$$ nên đa thức $$H(x)$$ vô nghiệm.

</details>

**Bài 6.** Tìm giá trị của $$m$$ để $$x = -1$$ là nghiệm của đa thức $$P(x) = 2x^2 + mx - 3$$.

<details markdown="1">
<summary>Đáp án</summary>

Để $$x = -1$$ là nghiệm của $$P(x)$$, ta cần $$P(-1) = 0$$:

$$P(-1) = 2 \cdot (-1)^2 + m \cdot (-1) - 3 = 2 - m - 3 = -m - 1.$$

Suy ra $$-m - 1 = 0 \implies m = -1$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Bạn Hùng phát biểu: *"Mọi đa thức bậc $$2$$ đều có đúng $$2$$ nghiệm."* Theo em, bạn Hùng nói đúng hay sai? Hãy đưa ra ví dụ minh họa.

<details markdown="1">
<summary>Đáp án</summary>

Bạn Hùng nói **sai**. Một đa thức bậc $$2$$ có thể có $$2$$ nghiệm, $$1$$ nghiệm, hoặc **không có nghiệm nào** (trên tập số thực):
- $$x^2 - 1$$ có $$2$$ nghiệm là $$x = 1$$ và $$x = -1$$.
- $$x^2$$ chỉ có $$1$$ nghiệm là $$x = 0$$.
- $$x^2 + 1$$ không có nghiệm nào vì $$x^2 + 1 \ge 1 > 0$$ với mọi $$x$$.

</details>

**Bài 8.** So sánh đa thức $$A(x) = x^2 - 4$$ và $$B(x) = (x - 2)(x + 2)$$ về bậc, hệ số cao nhất và tập hợp các nghiệm.

<details markdown="1">
<summary>Đáp án</summary>

Nếu khai triển $$B(x) = (x - 2)(x + 2) = x^2 + 2x - 2x - 4 = x^2 - 4$$, ta thấy $$A(x)$$ và $$B(x)$$ thực chất là cùng một đa thức!
Cả hai đều có bậc $$2$$, hệ số cao nhất là $$1$$, hệ số tự do là $$-4$$ và cùng có hai nghiệm là $$x = 2$$ và $$x = -2$$.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 9.** Ở Bài 3, ta đã thấy $$P(1)$$ bằng tổng các hệ số của $$P(x)$$. Vậy giá trị $$P(-1)$$ nói lên điều gì về các hệ số của đa thức $$P(x)$$? Từ đó, hãy thử tìm nhanh một nghiệm của đa thức $$R(x) = 3x^5 - 7x^2 + 4$$ và $$S(x) = 2x^3 + 5x^2 + 3x$$ mà không cần đặt phép giải phức tạp.

**Bài 10.** Theo em, một đa thức khác không có bậc $$n$$ thì có thể có tối đa bao nhiêu nghiệm? Nếu có một đa thức bậc $$2$$ mà nhận tới $$3$$ giá trị khác nhau làm nghiệm thì điều gì buộc phải xảy ra với các hệ số của nó?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tìm bậc, hệ số cao nhất và hệ số tự do của đa thức $$A(x) = -4x^5 + 2x^2 - 7$$.

<details markdown="1">
<summary>Đáp án</summary>

Bậc: $$5$$; hệ số cao nhất: $$-4$$; hệ số tự do: $$-7$$.

</details>

**Bài tập 2 (Thông hiểu).** Thu gọn đa thức $$B(x) = 5x^3 - 2x^2 + 4x - 5x^3 + 7x^2 - 1$$ rồi tìm bậc của $$B(x)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$B(x) = (5x^3 - 5x^3) + (-2x^2 + 7x^2) + 4x - 1 = 5x^2 + 4x - 1$$. Vậy $$B(x)$$ có bậc $$2$$.

</details>

**Bài tập 3 (Vận dụng).** Tìm nghiệm của các đa thức sau: a) $$f(x) = 3x - 12$$; b) $$g(x) = x^2 - 9$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$3x - 12 = 0 \implies x = 4$$.
b) $$x^2 - 9 = 0 \implies x^2 = 9 \implies x = 3$$ hoặc $$x = -3$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Luôn **thu gọn** đa thức trước khi xác định bậc, hệ số cao nhất và hệ số tự do.
- Đa thức $$0$$ gọi là đa thức không và **không có bậc**; mỗi số khác $$0$$ là đa thức bậc $$0$$.
- $$x = a$$ là nghiệm của đa thức $$P(x) \iff P(a) = 0$$.
</div>
