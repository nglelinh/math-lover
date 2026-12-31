---
layout: post
title: "Nhân đa thức một biến"
chapter: '22'
order: 4
lang: vi
categories:
- chapter22
lesson_type: required
excerpt: "Quy tắc nhân đơn thức với đa thức, nhân hai đa thức một biến và trực quan hoá bằng mô hình diện tích hình chữ nhật."
---

Tại sao $$(2x + 3)(x + 2)$$ lại cho kết quả $$2x^2 + 7x + 6$$ chứ không phải $$2x^2 + 6$$? Hãy tưởng tượng một mảnh vườn hình chữ nhật có chiều dài $$2x + 3$$ và chiều rộng $$x + 2$$: khi chia mảnh vườn thành bốn ô nhỏ, ta thấy ngay hai ô chéo ghép lại tạo nên $$7x$$ ở giữa!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện thành thạo phép nhân đơn thức với đơn thức và nhân đơn thức với đa thức;
- thực hiện phép nhân hai đa thức một biến theo quy tắc phân phối (nhân từng cặp hạng tử rồi thu gọn);
- hiểu rõ ý nghĩa hình học của phép nhân đa thức qua mô hình diện tích hình chữ nhật;
- vận dụng phép nhân đa thức để rút gọn biểu thức, tìm $$x$$ và giải quyết các bài toán hình học, thực tế.

</div>

## Bài toán mở đầu

Bác Nam có một mảnh đất hình chữ nhật dùng để trồng rau với chiều dài $$2x + 3\text{ (m)}$$ và chiều rộng $$x + 2\text{ (m)}$$. Khi cần tính diện tích mảnh đất để mua hạt giống, bạn An thử đoán: *"Lấy đầu nhân đầu, đuôi nhân đuôi thì diện tích là $$2x \cdot x + 3 \cdot 2 = 2x^2 + 6$$."*

Nhưng khi bác Nam đo thực tế ứng với $$x = 1\text{ m}$$, chiều dài mảnh đất là $$2(1) + 3 = 5\text{ m}$$ và chiều rộng là $$1 + 2 = 3\text{ m}$$, diện tích thật lên tới $$5 \cdot 3 = 15\text{ m}^2$$! Trong khi công thức của An chỉ ra $$2(1)^2 + 6 = 8\text{ m}^2$$.

**Câu hỏi:** $$7\text{ m}^2$$ diện tích bị "mất tích" trong phép tính của bạn An đã nằm ở đâu, và quy tắc đúng để nhân hai đa thức là gì?

## Trực giác và Khám phá

Để tìm phần diện tích bị thiếu, ta hãy chia mảnh vườn hình chữ nhật $$(2x + 3) \times (x + 2)$$ thành $$4$$ mảnh nhỏ bằng một đường cắt dọc và một đường cắt ngang:

- Chiều dài $$2x + 3$$ tách thành hai đoạn: $$2x$$ và $$3$$.
- Chiều rộng $$x + 2$$ tách thành hai đoạn: $$x$$ và $$2$$.

Khi đó, cả mảnh vườn được ghép từ đúng **$$4$$ hình chữ nhật nhỏ**:
1. Góc trên trái: $$2x \cdot x = 2x^2$$.
2. Góc trên phải: $$3 \cdot x = 3x$$.
3. Góc dưới trái: $$2x \cdot 2 = 4x$$.
4. Góc dưới phải: $$3 \cdot 2 = 6$$.

Cộng cả $$4$$ mảnh lại, ta thu được $$2x^2 + 3x + 4x + 6 = 2x^2 + 7x + 6$$. Hai mảnh "chéo" $$3x$$ và $$4x$$ cộng lại thành $$7x$$ chính là phần mà bạn An đã bỏ quên! Khi $$x = 1$$, $$7x = 7\text{ m}^2$$ — khớp hoàn toàn với $$15 - 8 = 7\text{ m}^2$$ thực tế.

Hãy thay đổi các hệ số $$a, b, c, d$$ trong mô hình tương tác dưới đây để quan sát $$4$$ mảnh hình chữ nhật ghép lại thành tích $$(ax + b)(cx + d)$$:

{% include interactive-frame.html path="interactives/chapter22/algebra-tiles.html" title="Minh hoạ: Nhân đa thức bằng mô hình diện tích" description="Thay đổi các hệ số để thấy 4 vùng diện tích cộng lại thành đa thức tích." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Nhân đơn thức với đơn thức và với đa thức).**
- **Nhân hai đơn thức:** Ta nhân các hệ số với nhau và **cộng** các số mũ của biến $$x$$:

  $$(ax^m) \cdot (bx^n) = (ab) x^{m+n}.$$

- **Nhân đơn thức với đa thức:** Muốn nhân một đơn thức với một đa thức, ta nhân đơn thức đó với **từng hạng tử** của đa thức rồi cộng các tích lại:

  $$A \cdot (B + C) = A \cdot B + A \cdot C.$$
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 2 (Nhân hai đa thức một biến).** Muốn nhân một đa thức với một đa thức, ta nhân **mỗi hạng tử** của đa thức này với **từng hạng tử** của đa thức kia rồi cộng các tích lại (sau đó thu gọn các hạng tử cùng bậc):

$$(A + B)(C + D) = AC + AD + BC + BD.$$
</div>

<div class="textbook-statement" markdown="1">
**Nhận xét (Bậc của đa thức tích).** Nếu $$P(x)$$ và $$Q(x)$$ là hai đa thức khác không có bậc lần lượt là $$m$$ và $$n$$, thì đa thức tích $$P(x) \cdot Q(x)$$ luôn có bậc bằng **$$m + n$$**.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Nhân thiếu hạng tử:** Không bao giờ viết $$(a + b)(c + d) = ac + bd$$. Nếu đa thức thứ nhất có $$m$$ hạng tử và đa thức thứ hai có $$n$$ hạng tử thì trước khi thu gọn phải có đủ $$m \cdot n$$ tích thành phần.
- **Nhân hai số mũ thay vì cộng:** $$x^2 \cdot x^3 = x^{2+3} = x^5$$, không phải $$x^6$$.
- **Sai dấu khi trước ngoặc có dấu trừ:** Trong biểu thức $$x^2 - 2x(x - 3)$$, cần nhân cả $$-2x$$ vào từng hạng tử trong ngoặc để được $$x^2 - 2x^2 + 6x$$, không được quên đổi dấu ở tích $$(-2x)(-3) = +6x$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Nhân đơn thức với đa thức).** Thực hiện các phép nhân sau:

1. $$3x^2(2x^2 - 5x + 1)$$:

   $$3x^2 \cdot 2x^2 + 3x^2 \cdot (-5x) + 3x^2 \cdot 1 = 6x^4 - 15x^3 + 3x^2.$$

2. $$-2x\left(x^3 - 4x + \dfrac{1}{2}\right)$$:

   $$(-2x) \cdot x^3 + (-2x) \cdot (-4x) + (-2x) \cdot \dfrac{1}{2} = -2x^4 + 8x^2 - x.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nhân hai đa thức).** Tính $$(2x - 3)(x^2 + 4x - 1)$$.

Ta nhân lần lượt từng hạng tử của đa thức thứ nhất ($$2x$$ và $$-3$$) với toàn bộ đa thức thứ hai:

$$
\begin{aligned}
(2x - 3)(x^2 + 4x - 1) &= 2x(x^2 + 4x - 1) - 3(x^2 + 4x - 1) \\
&= 2x^3 + 8x^2 - 2x - 3x^2 - 12x + 3 \\
&= 2x^3 + (8x^2 - 3x^2) + (-2x - 12x) + 3 \\
&= 2x^3 + 5x^2 - 14x + 3.
\end{aligned}
$$

Kiểm tra nhanh số hạng tử: đa thức thứ nhất có $$2$$ hạng tử, đa thức thứ hai có $$3$$ hạng tử nên trước khi thu gọn có đúng $$2 \cdot 3 = 6$$ tích thành phần.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Rút gọn biểu thức).** Rút gọn biểu thức $$A = (x - 2)(x + 5) - x(x + 3) + 10$$.

$$
\begin{aligned}
A &= (x^2 + 5x - 2x - 10) - (x^2 + 3x) + 10 \\
&= x^2 + 3x - 10 - x^2 - 3x + 10 \\
&= (x^2 - x^2) + (3x - 3x) + (-10 + 10) = 0.
\end{aligned}
$$

Vậy giá trị của $$A$$ luôn bằng $$0$$ với mọi $$x$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm $$x$$).** Tìm $$x$$ biết: $$(3x - 1)(x + 2) - 3x^2 = 8$$.

Khai triển vế trái:

$$(3x^2 + 6x - x - 2) - 3x^2 = 8 \implies (3x^2 - 3x^2) + 5x - 2 = 8.$$

Ta được $$5x - 2 = 8 \implies 5x = 10 \implies x = 2$$.
</div>

## Ứng dụng

- **Hình học:** Tính diện tích các hình phẳng (hình chữ nhật, hình thang) hoặc thể tích hình hộp chữ nhật khi các kích thước phụ thuộc vào biến $$x$$, chẳng hạn $$V(x) = x(x + 2)(x + 5)$$.
- **Kinh tế:** Một rạp chiếu phim bán vé giá $$50$$ nghìn đồng thì có $$100$$ khách. Nếu giảm giá $$2x$$ nghìn đồng mỗi vé thì lượng khách tăng thêm $$5x$$ người. Tổng doanh thu được mô tả bởi tích hai đa thức $$D(x) = (50 - 2x)(100 + 5x)$$.
- **Tính nhẩm nhanh trong số học:** Khi tính $$23 \times 12$$, ta tách thành $$(20 + 3)(10 + 2) = 200 + 40 + 30 + 6 = 276$$ — đây chính xác là quy tắc nhân hai đa thức tại $$x = 10$$!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa bảng diện tích nhân đa thức một biến]({{ site.baseurl }}/public/images/chapter22/ex_11_04_poly_mul.svg)

**Bài 1.** Thực hiện phép nhân:
a) $$4x(2x^2 - 3x + 5)$$;
b) $$(x - 4)(3x + 2)$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$4x(2x^2 - 3x + 5) = 8x^3 - 12x^2 + 20x$$.
b) $$(x - 4)(3x + 2) = 3x^2 + 2x - 12x - 8 = 3x^2 - 10x - 8$$.

</details>

**Bài 2.** Tìm $$x$$ biết: $$2x(x - 5) - 2x^2 = 20$$.

<details markdown="1">
<summary>Đáp án</summary>

$$(2x^2 - 10x) - 2x^2 = 20 \implies -10x = 20 \implies x = -2$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Không cần khai triển toàn bộ đa thức tích, hãy tìm hệ số của $$x^2$$ trong tích $$(x^2 - 3x + 2)(2x + 5)$$, sau đó khai triển đầy đủ để kiểm tra lại.

<details markdown="1">
<summary>Đáp án</summary>

Để tạo thành $$x^2$$, ta ghép các cặp hạng tử có tổng số mũ bằng $$2$$:
- $$x^2 \cdot 5 = 5x^2$$;
- $$(-3x) \cdot 2x = -6x^2$$.
Vậy hệ số của $$x^2$$ là $$5 - 6 = -1$$.
Kiểm tra bằng khai triển: $$(x^2 - 3x + 2)(2x + 5) = 2x^3 + 5x^2 - 6x^2 - 15x + 4x + 10 = 2x^3 - x^2 - 11x + 10$$. Hệ số của $$x^2$$ đúng là $$-1$$.

</details>

**Bài 4.** Nếu nhân một đa thức bậc $$3$$ với một đa thức bậc $$2$$ (đều khác đa thức không) thì đa thức tích có bậc là bao nhiêu? Có tối đa bao nhiêu hạng tử sau khi thu gọn?

<details markdown="1">
<summary>Đáp án</summary>

Đa thức tích có bậc là $$3 + 2 = 5$$.
Một đa thức bậc $$5$$ đầy đủ từ $$x^5$$ đến hệ số tự do ($$x^0$$) có tối đa $$5 + 1 = 6$$ hạng tử.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Chứng minh rằng với mọi số nguyên $$n$$, giá trị của biểu thức $$M = n(n + 5) - (n - 3)(n + 2)$$ luôn chia hết cho $$6$$.

<details markdown="1">
<summary>Đáp án</summary>

Khai triển và rút gọn $$M$$:

$$
\begin{aligned}
M &= (n^2 + 5n) - (n^2 + 2n - 3n - 6) \\
&= n^2 + 5n - (n^2 - n - 6) \\
&= n^2 + 5n - n^2 + n + 6 = 6n + 6 = 6(n + 1).
\end{aligned}
$$

Vì $$n$$ là số nguyên nên $$n + 1$$ là số nguyên, suy ra $$6(n + 1)$$ luôn chia hết cho $$6$$.

</details>

**Bài 6.** Chứng minh rằng giá trị của biểu thức $$P = (x - 1)(x^2 + x + 1) - x^3$$ không phụ thuộc vào giá trị của biến $$x$$.

<details markdown="1">
<summary>Đáp án</summary>

$$
\begin{aligned}
P &= x(x^2 + x + 1) - 1(x^2 + x + 1) - x^3 \\
&= x^3 + x^2 + x - x^2 - x - 1 - x^3 = -1.
\end{aligned}
$$

Vậy $$P = -1$$ với mọi $$x$$, không phụ thuộc vào biến $$x$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Khi khai triển $$(x + 3)^2$$, một học sinh viết $$(x + 3)^2 = x^2 + 9$$. Hãy chỉ ra lỗi sai bằng cả đại số và mô hình diện tích hình vuông cạnh $$x + 3$$.

<details markdown="1">
<summary>Đáp án</summary>

$$(x + 3)^2 = (x + 3)(x + 3) = x^2 + 3x + 3x + 9 = x^2 + 6x + 9$$.
Về mặt hình học, hình vuông cạnh $$x + 3$$ gồm hình vuông lớn $$x^2$$, hình vuông nhỏ $$9$$ và **hai hình chữ nhật** diện tích $$3x$$ bị bỏ sót.

</details>

**Bài 8.** Trong biểu thức $$3x - 2(x + 4)(x - 1)$$, bạn Mai thực hiện trừ trước: $$(3x - 2)(x + 4)(x - 1)$$. Theo em, bạn Mai làm đúng thứ tự phép toán không? Hãy tính kết quả đúng.

<details markdown="1">
<summary>Đáp án</summary>

Bạn Mai làm **sai** vì theo thứ tự thực hiện phép tính, ta phải thực hiện phép **nhân** $$2(x + 4)(x - 1)$$ trước phép **trừ**.
Kết quả đúng:

$$3x - 2(x^2 + 3x - 4) = 3x - 2x^2 - 6x + 8 = -2x^2 - 3x + 8.$$

</details>

### Bậc 5: Khám phá mở rộng

**Bài 9.** Hãy thử khai triển lần lượt các đa thức $$(x + 1)^1$$, $$(x + 1)^2$$, $$(x + 1)^3$$, $$(x + 1)^4$$ rồi xếp các hệ số của chúng thành từng hàng tạo thành một tam giác số. Em có nhận ra quy luật nào để viết ngay hàng tiếp theo (ứng với $$(x + 1)^5$$) mà không cần nhân thủ công không?

**Bài 10.** Chọn hai đa thức $$P(x)$$ và $$Q(x)$$ bất kì rồi tính tổng các hệ số của $$P(x)$$, tổng các hệ số của $$Q(x)$$, và tổng các hệ số của đa thức tích $$P(x) \cdot Q(x)$$. Em phát hiện ra mối liên hệ thú vị nào? (Gợi ý: nhớ lại ý nghĩa của $$P(1)$$ ở bài trước!).

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính: $$-2x(x^2 - 3x + 5)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$-2x \cdot x^2 + (-2x) \cdot (-3x) + (-2x) \cdot 5 = -2x^3 + 6x^2 - 10x$$.

</details>

**Bài tập 2 (Thông hiểu).** Rút gọn biểu thức: $$(x + 3)(x - 2) - x(x + 1)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$(x^2 - 2x + 3x - 6) - (x^2 + x) = (x^2 + x - 6) - x^2 - x = -6$$. (Giá trị không phụ thuộc vào $$x$$!)

</details>

**Bài tập 3 (Vận dụng).** Tìm $$x$$ biết: $$(2x - 1)(x + 3) - 2x^2 = 7$$.

<details markdown="1">
<summary>Đáp án</summary>

Khai triển vế trái: $$(2x^2 + 6x - x - 3) - 2x^2 = 5x - 3$$.
Ta có $$5x - 3 = 7 \implies 5x = 10 \implies x = 2$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhân hai đơn thức: nhân hệ số với hệ số, **cộng** số mũ của biến $$x$$.
- Nhân hai đa thức có $$m$$ hạng tử và $$n$$ hạng tử sẽ tạo ra $$m \cdot n$$ tích thành phần trước khi thu gọn.
- Luôn giữ dấu ngoặc khi phía trước tích hai đa thức có dấu trừ (ví dụ `-(x + 1)(x - 2)`).
</div>
