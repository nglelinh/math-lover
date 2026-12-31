---
layout: post
title: "Các phép tính với đa thức nhiều biến"
chapter: '27'
order: 2
lang: vi
categories:
- chapter27
lesson_type: required
excerpt: "Cộng, trừ hai đa thức nhiều biến; nhân đơn thức với đa thức, nhân hai đa thức và chia đa thức cho đơn thức."
---

Sau khi biết cách thu gọn một đa thức nhiều biến, câu hỏi tự nhiên tiếp theo là: làm thế nào để cộng, trừ, nhân và chia chúng với nhau? Tin vui là mọi quy tắc bỏ dấu ngoặc, tính chất phân phối và quy tắc chia lũy thừa từ số học đều tiếp tục hoạt động trơn tru — chỉ cần ta cẩn thận theo dõi riêng từng biến ($$x$$ đi với $$x$$, $$y$$ đi với $$y$$).

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện phép **cộng và trừ** hai đa thức nhiều biến;
- thực hiện phép **nhân đơn thức với đa thức** và **nhân hai đa thức nhiều biến** rồi thu gọn kết quả;
- nhận biết điều kiện chia hết và thực hiện phép **chia đa thức cho đơn thức** (trong trường hợp chia hết).

</div>

## Bài toán mở đầu

Một mảnh đất hình chữ nhật ban đầu có chiều dài $$2x\text{ (m)}$$ và chiều rộng $$y\text{ (m)}$$. Người chủ quyết định mở rộng mảnh đất thêm $$3y\text{ (m)}$$ theo chiều dài và bớt đi $$y\text{ (m)}$$... khoan đã, nếu bớt chiều rộng đi $$y$$ thì chiều rộng bằng $$0$$ mất! Giả sử mảnh đất ban đầu có chiều dài $$2x$$ và chiều rộng $$x + 3y$$, nay người ta mở rộng chiều dài thành $$2x - y$$ (tức cắt bớt $$y$$ ở chiều dài) và giữ chiều rộng là $$x + 3y$$, thì diện tích mới là tích $$(2x - y)(x + 3y)$$.

Ở một khu vườn khác, tổng diện tích của ba luống rau hình chữ nhật là $$6x^3 y^2 - 9x^2 y^3 + 3xy^2$$ và người ta muốn chia đều vào các khay có diện tích đáy là $$3xy^2$$.

**Câu hỏi:** Làm sao tính được diện tích $$(2x - y)(x + 3y)$$ dưới dạng một đa thức thu gọn, và làm sao chia đa thức $$6x^3 y^2 - 9x^2 y^3 + 3xy^2$$ cho đơn thức $$3xy^2$$ một cách chính xác?

## Trực giác và Khám phá

Để hình dung phép **nhân hai đa thức**, hãy nghĩ đến diện tích của một sân chơi hình chữ nhật được ghép từ các mảnh nhỏ. Nếu chiều dài chia làm hai đoạn $$a$$ và $$b$$, còn chiều rộng chia làm hai đoạn $$c$$ và $$d$$, thì toàn bộ hình chữ nhật $$(a + b)(c + d)$$ bị chia thành đúng $$4$$ hình chữ nhật con có diện tích lần lượt là $$ac$$, $$ad$$, $$bc$$ và $$bd$$. Vì vậy:

$$(a + b)(c + d) = ac + ad + bc + bd.$$

Khi có dấu trừ, chẳng hạn $$(2x - y)(x + 3y)$$, ta chỉ việc xem $$-y$$ như $$+(-y)$$: mỗi hạng tử của ngoặc thứ nhất "bắt tay" nhân với từng hạng tử của ngoặc thứ hai, sau đó thu gọn các hạng tử đồng dạng nếu có.

Còn với phép **chia đa thức cho đơn thức**, hãy liên hệ với phân số: muốn chia một tổng cho một số khác $$0$$, ta chia từng số hạng cho số đó rồi cộng lại:

$$\frac{A + B + C}{D} = \frac{A}{D} + \frac{B}{D} + \frac{C}{D}.$$

Tuy nhiên, trong thế giới đa thức (nơi số mũ của biến phải là số nguyên không âm), đơn thức $$A$$ chỉ **chia hết** cho đơn thức $$B$$ khi mọi biến có mặt ở $$B$$ đều phải có mặt ở $$A$$ với số mũ lớn hơn hoặc bằng số mũ ở $$B$$ — để sau khi trừ số mũ, không có biến nào bị rơi xuống mẫu số với số mũ âm!

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**Quy tắc 1 (Cộng, trừ hai đa thức).** Để cộng hay trừ hai đa thức $$P$$ và $$Q$$, ta viết chúng trong dấu ngoặc rồi thực hiện:
1. **Bỏ dấu ngoặc:** giữ nguyên dấu mọi hạng tử nếu trước ngoặc là dấu `+`; **đổi dấu tất cả** các hạng tử trong ngoặc nếu trước ngoặc là dấu `-`.
2. **Thu gọn:** nhóm các hạng tử đồng dạng và cộng trừ các hệ số của chúng.
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc 2 (Nhân đơn thức với đa thức; Nhân hai đa thức).**
- **Nhân đơn thức với đa thức:** Muốn nhân một đơn thức với một đa thức, ta nhân đơn thức đó với từng hạng tử của đa thức rồi cộng các tích với nhau:
  $$A(B + C) = AB + AC.$$
- **Nhân hai đa thức:** Muốn nhân một đa thức với một đa thức, ta nhân mỗi hạng tử của đa thức này với từng hạng tử của đa thức kia rồi cộng các tích với nhau:
  $$(A + B)(C + D) = AC + AD + BC + BD.$$
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 3 (Chia đơn thức cho đơn thức và chia đa thức cho đơn thức).**
- Đơn thức $$A$$ chia hết cho đơn thức $$B$$ ($$B \neq 0$$) khi **mỗi biến** của $$B$$ đều là biến của $$A$$ với **số mũ không lớn hơn** số mũ của nó trong $$A$$. Khi đó, ta chia hệ số của $$A$$ cho hệ số của $$B$$, rồi chia từng lũy thừa của cùng một biến bằng cách trừ số mũ ($$x^m : x^n = x^{m-n}$$ với $$m \ge n$$).
- Muốn chia đa thức $$P$$ cho đơn thức $$B$$ (trường hợp **mỗi hạng tử** của $$P$$ đều chia hết cho $$B$$), ta chia **từng hạng tử** của $$P$$ cho $$B$$ rồi cộng các kết quả lại.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp nhất!**
1. **Quên đổi dấu khi trừ đa thức:** Khi tính $$A - (x^2 - 3xy + y^2)$$, rất nhiều bạn chỉ đổi dấu hạng tử đầu thành $$-x^2 - 3xy + y^2$$. Đúng phải là $$-x^2 + 3xy - y^2$$.
2. **Bỏ sót hạng tử bằng $$1$$ khi chia:** Với $$(6x^2 y + 3xy^2) : (3xy^2)$$ — khoan, $$6x^2 y$$ không chia hết cho $$3xy^2$$ vì mũ của $$y$$ là $$1 < 2$$. Còn với $$(6x^3 y^2 + 3xy^2) : (3xy^2)$$, kết quả là $$2x^2 + 1$$, **không** phải $$2x^2$$ (vì $$3xy^2 : 3xy^2 = 1$$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Cộng và trừ hai đa thức).** Cho hai đa thức $$P = 3x^2 y - 2xy + 5y^2 - 1$$ và $$Q = x^2 y + 4xy - 5y^2 + 3$$. Tính $$P + Q$$ và $$P - Q$$.

**Lời giải.**
- Tính $$P + Q$$:

$$\begin{aligned}
P + Q &= (3x^2 y - 2xy + 5y^2 - 1) + (x^2 y + 4xy - 5y^2 + 3) \\
&= (3 + 1)x^2 y + (-2 + 4)xy + (5 - 5)y^2 + (-1 + 3) \\
&= 4x^2 y + 2xy + 2.
\end{aligned}$$

- Tính $$P - Q$$ (lưu ý đổi dấu toàn bộ các hạng tử của $$Q$$):

$$\begin{aligned}
P - Q &= (3x^2 y - 2xy + 5y^2 - 1) - (x^2 y + 4xy - 5y^2 + 3) \\
&= 3x^2 y - 2xy + 5y^2 - 1 - x^2 y - 4xy + 5y^2 - 3 \\
&= (3 - 1)x^2 y + (-2 - 4)xy + (5 + 5)y^2 + (-1 - 3) \\
&= 2x^2 y - 6xy + 10y^2 - 4.
\end{aligned}$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nhân hai đa thức).** Thực hiện phép nhân: $$(2x - y)(x + 3y)$$.

**Lời giải.**
Nhân từng hạng tử của $$(2x - y)$$ với đa thức $$(x + 3y)$$:

$$\begin{aligned}
(2x - y)(x + 3y) &= 2x(x + 3y) - y(x + 3y) \\
&= 2x^2 + 6xy - xy - 3y^2 \\
&= 2x^2 + 5xy - 3y^2.
\end{aligned}$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chia đa thức cho đơn thức).** Thực hiện phép chia:

$$(6x^3 y^2 - 9x^2 y^3 + 3xy^2) : (3xy^2).$$

**Lời giải.**
Kiểm tra điều kiện chia hết: ở cả ba hạng tử, số mũ của $$x$$ lần lượt là $$3, 2, 1$$ (đều $$\ge 1$$) và số mũ của $$y$$ là $$2, 3, 2$$ (đều $$\ge 2$$). Vậy đa thức chia hết cho $$3xy^2$$. Chia từng hạng tử:

$$\begin{aligned}
(6x^3 y^2 - 9x^2 y^3 + 3xy^2) : (3xy^2) &= \frac{6x^3 y^2}{3xy^2} - \frac{9x^2 y^3}{3xy^2} + \frac{3xy^2}{3xy^2} \\
&= 2x^{3-1} y^{2-2} - 3x^{2-1} y^{3-2} + 1 \\
&= 2x^2 - 3xy + 1.
\end{aligned}$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Phối hợp nhiều phép tính để rút gọn).** Rút gọn biểu thức:

$$K = (x - 2y)(x^2 + 2xy + 4y^2) - x(x^2 - y^2) + 8y^3.$$

**Lời giải.**
Bước 1: Nhân hai đa thức đầu tiên:

$$(x - 2y)(x^2 + 2xy + 4y^2) = x^3 + 2x^2 y + 4xy^2 - 2x^2 y - 4xy^2 - 8y^3 = x^3 - 8y^3.$$

Bước 2: Nhân đơn thức $$-x$$ với $$(x^2 - y^2)$$:

$$-x(x^2 - y^2) = -x^3 + xy^2.$$

Bước 3: Cộng các kết quả và thu gọn:

$$K = (x^3 - 8y^3) + (-x^3 + xy^2) + 8y^3 = (x^3 - x^3) + (-8y^3 + 8y^3) + xy^2 = xy^2.$$
</div>

## Ứng dụng

- **Tính diện tích và thể tích biến thiên (Hình học):** Khi làm khung viền hoặc lối đi rộng $$d$$ xung quanh một khu vườn kích thước $$a \times b$$, diện tích phần lối đi chính là hiệu diện tích hai hình chữ nhật: $$(a + 2d)(b + 2d) - ab = 2ad + 2bd + 4d^2$$. Nhờ nhân đa thức, ta thu ngay công thức tính lượng gạch lát cần mua chỉ từ $$a, b$$ và $$d$$.
- **Tìm kích thước còn lại (Bài toán ngược):** Khi biết thể tích một hình hộp chữ nhật là đa thức $$V = 12x^3 y + 18x^2 y^2$$ và diện tích đáy là $$S = 6x^2 y$$, phép chia đa thức cho đơn thức cho ngay chiều cao $$h = V : S = 2x + 3y$$.
- **Tin học và Mật mã học:** Trong các thuật toán kiểm tra lỗi dữ liệu (như mã CRC dùng trong mạng máy tính và ổ cứng) hoặc xử lý tín hiệu số, dữ liệu được biểu diễn thành đa thức và truyền đi bằng cách nhân, chia đa thức với tốc độ hàng tỉ phép tính mỗi giây.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa nhân đa thức nhiều biến và chia cho đơn thức]({{ site.baseurl }}/public/images/chapter27/ex_16_02_poly_multi_ops.svg)

**Bài 1.** Thực hiện phép nhân: $$(3x + 2y)(x - 4y)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$(3x + 2y)(x - 4y) = 3x^2 - 12xy + 2xy - 8y^2 = 3x^2 - 10xy - 8y^2.$$

</details>

**Bài 2.** Thực hiện phép chia: $$(15x^4 y^2 - 10x^3 y^3 + 5x^2 y^2) : (-5x^2 y^2)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$-3x^2 + 2xy - 1.$$

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Không cần thực hiện phép chia, hãy giải thích vì sao đa thức $$P = 8x^4 y^3 - 4x^3 y^2 + 6x^2 y$$ **không** chia hết cho đơn thức $$B = 2x^2 y^2$$. Cần sửa hạng tử nào (hoặc sửa số mũ ở $$B$$ như thế nào) để phép chia thực hiện được?

<details markdown="1">
<summary>Đáp án</summary>

Xét hạng tử cuối cùng của $$P$$ là $$6x^2 y$$: số mũ của $$y$$ là $$1$$, nhỏ hơn số mũ của $$y$$ trong $$B = 2x^2 y^2$$ (là $$2$$). Do đó $$6x^2 y$$ không chia hết cho $$2x^2 y^2$$, kéo theo $$P$$ không chia hết cho $$B$$.
Để chia hết, ta có thể sửa hạng tử cuối thành $$6x^2 y^2$$ (hoặc đổi đơn thức chia thành $$B = 2x^2 y$$).

</details>

**Bài 4.** Cho một đa thức $$M$$ sao cho $$M + (2x^2 - 3xy + y^2) = 5x^2 + xy - 2y^2$$. Tìm đa thức $$M$$.

<details markdown="1">
<summary>Đáp án</summary>

$$M = (5x^2 + xy - 2y^2) - (2x^2 - 3xy + y^2) = 3x^2 + 4xy - 3y^2.$$

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Chứng minh rằng giá trị của biểu thức sau không phụ thuộc vào giá trị của biến $$x$$ và $$y$$:

$$N = (2x - 3y)(x + 2y) - x(2x + y) + 6y^2 - 5.$$

<details markdown="1">
<summary>Đáp án</summary>

$$\begin{aligned}
N &= (2x^2 + 4xy - 3xy - 6y^2) - (2x^2 + xy) + 6y^2 - 5 \\
&= 2x^2 + xy - 6y^2 - 2x^2 - xy + 6y^2 - 5 \\
&= -5.
\end{aligned}$$

Vì $$N = -5$$ với mọi $$x, y$$ nên giá trị của $$N$$ không phụ thuộc vào $$x$$ và $$y$$.

</details>

**Bài 6.** Tìm $$x$$, biết: $$(x + 2)(x - 3) - x(x - 5) = 10$$.

<details markdown="1">
<summary>Đáp án</summary>

Khai triển vế trái:

$$(x^2 - 3x + 2x - 6) - (x^2 - 5x) = 10 \iff x^2 - x - 6 - x^2 + 5x = 10 \iff 4x - 6 = 10.$$

Suy ra $$4x = 16 \iff x = 4$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Một học sinh thực hiện phép tính sau:

$$(12x^3 y^2 - 6x^2 y) : (6x^2 y) = 2xy - 0 = 2xy.$$

Hãy chỉ ra chỗ sai trong lời giải trên, giải thích nguyên nhân tâm lý thường dẫn đến lỗi này và viết lại phép chia đúng.

<details markdown="1">
<summary>Đáp án</summary>

Chỗ sai nằm ở phép chia thứ hai: $$-6x^2 y : 6x^2 y = -1$$, chứ **không** phải $$0$$.
Nhiều bạn nhầm rằng hai biểu thức giống hệt nhau thì triệt tiêu thành $$0$$ (như phép trừ $$A - A = 0$$), trong khi ở phép chia thì $$A : A = 1$$ (với $$A \neq 0$$).
Kết quả đúng là $$2xy - 1$$.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8.** Trong số học, nếu lấy một số có $$2$$ chữ số nhân với một số có $$3$$ chữ số thì tích tối đa có thể có bao nhiêu chữ số? Tương tự, nếu nhân một đa thức thu gọn có $$3$$ hạng tử với một đa thức thu gọn có $$4$$ hạng tử (chưa xét trường hợp có hạng tử triệt tiêu hay đồng dạng), phép nhân tạo ra bao nhiêu tích con? Khi thu gọn lại, kết quả có thể chỉ còn ít hơn $$12$$ hạng tử không — chẳng hạn chỉ còn $$2$$ hạng tử? Hãy thử thiết kế một cặp đa thức như vậy!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính tổng và hiệu của $$A = 2x^2 - 3xy + y^2$$ và $$B = x^2 + 3xy - 2y^2$$.

<details markdown="1">
<summary>Đáp án</summary>

$$A + B = 3x^2 - y^2$$; $$\quad A - B = x^2 - 6xy + 3y^2$$.

</details>

**Bài tập 2 (Thông hiểu).** Thực hiện phép chia: $$(12x^4 y^3 - 8x^3 y^2 + 4x^2 y) : (4x^2 y)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$3x^2 y^2 - 2xy + 1$$.

</details>

**Bài tập 3 (Vận dụng).** Chứng minh giá trị của biểu thức $$M = (x - 2y)(x + 3y) - x(x + y) + 6y^2$$ luôn bằng $$0$$ với mọi $$x, y$$.

<details markdown="1">
<summary>Đáp án</summary>

$$M = (x^2 + 3xy - 2xy - 6y^2) - (x^2 + xy) + 6y^2 = x^2 + xy - 6y^2 - x^2 - xy + 6y^2 = 0$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Cộng, trừ đa thức:** bỏ ngoặc đúng quy tắc dấu (đổi toàn bộ dấu khi trước ngoặc là dấu `-`), sau đó nhóm các hạng tử đồng dạng.
- **Nhân đa thức:** nhân từng hạng tử của đa thức này với từng hạng tử của đa thức kia rồi thu gọn kết quả.
- **Chia đa thức cho đơn thức:** kiểm tra mọi hạng tử của đa thức bị chia đều có số mũ từng biến $$\ge$$ số mũ tương ứng ở đơn thức chia, rồi chia từng hạng tử và cộng kết quả (chú ý $$A : A = 1$$).
</div>
