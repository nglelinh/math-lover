---
layout: post
title: "Đơn thức và đa thức nhiều biến"
chapter: '27'
order: 1
lang: vi
categories:
- chapter27
lesson_type: required
excerpt: "Đơn thức nhiều biến, đơn thức đồng dạng, đa thức nhiều biến, cách thu gọn và xác định bậc của đơn thức, đa thức."
---

Ở lớp 7, chúng ta đã làm quen với biểu thức đại số và đa thức một biến $$x$$. Tuy nhiên, thế giới thực hiếm khi chỉ phụ thuộc vào một đại lượng duy nhất: diện tích hình thang là $$\dfrac{1}{2}(a + b)h$$, còn thể tích một chiếc hộp hình chữ nhật là $$abc$$. Khi nhiều đại lượng cùng thay đổi, ta bước vào thế giới của **đơn thức và đa thức nhiều biến**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết **đơn thức nhiều biến**, viết đơn thức ở dạng **thu gọn** và xác định phần hệ số, phần biến, cũng như bậc của đơn thức;
- nhận biết các **đơn thức đồng dạng** và thực hiện phép cộng, trừ các đơn thức đồng dạng;
- nhận biết **đa thức nhiều biến**, thu gọn đa thức và xác định đúng bậc của đa thức sau khi thu gọn.

</div>

## Bài toán mở đầu

Một xưởng mộc nhận làm các khung tranh hình chữ nhật và các bệ gỗ hình hộp chữ nhật. Với mỗi khung tranh có chiều dài $$x\text{ (cm)}$$ và chiều rộng $$y\text{ (cm)}$$, xưởng tính chi phí gỗ viền theo diện tích mặt phẳng $$xy$$, còn với bệ gỗ hình hộp chữ nhật đáy vuông cạnh $$x\text{ (cm)}$$ và chiều cao $$y\text{ (cm)}$$, thể tích gỗ cần dùng là $$x^2 y$$. Trong một đơn hàng gồm $$3$$ khung tranh, $$2$$ bệ gỗ và $$1$$ phần đế phụ có thể tích bằng $$5x^2 y$$ rồi bớt đi $$x^2 y$$ gỗ khoét rỗng, kỹ sư viết tổng đại lượng gỗ tính toán là:

$$T = 3xy + 2x^2 y + 5x^2 y - x^2 y + 4xy.$$

Nếu cứ giữ nguyên biểu thức dài như vậy để thay số liệu hàng trăm đơn hàng mỗi ngày thì vừa chậm vừa dễ nhầm lẫn.

**Câu hỏi:** Làm thế nào để gộp gọn biểu thức $$T$$ thành ít hạng tử nhất mà giá trị vẫn hoàn toàn không đổi, và vì sao ta có thể gộp $$2x^2 y$$ với $$5x^2 y$$ nhưng lại không thể gộp $$3xy$$ với $$2x^2 y$$?

## Trực giác và Khám phá

Để hiểu vì sao chỉ một số hạng tử mới gộp được với nhau, hãy tưởng tượng **phần biến** giống như **đơn vị đo** hay **loại hàng hóa** khác nhau:

- Biểu thức $$3xy$$ giống như $$3$$ chiếc *khung loại $$xy$$*.
- Biểu thức $$2x^2 y$$ giống như $$2$$ chiếc *bệ loại $$x^2 y$$*.

Ta hoàn toàn có thể cộng $$2$$ bệ loại $$x^2 y$$ với $$5$$ bệ loại $$x^2 y$$ để được $$7$$ bệ loại $$x^2 y$$ (tức $$2x^2 y + 5x^2 y = 7x^2 y$$). Nhưng ta không thể cộng $$3$$ chiếc khung $$xy$$ với $$7$$ chiếc bệ $$x^2 y$$ thành "10 cái" cùng một loại được, vì $$xy$$ và $$x^2 y$$ có cấu trúc biến khác nhau (một bên $$x$$ mũ $$1$$, bên kia $$x$$ mũ $$2$$).

Mặt khác, trong một đơn thức như $$3x^2 y \cdot (-2xy^3)$$, phép nhân có tính chất giao hoán và kết hợp. Do đó ta có thể "gom" các con số về một phía và gom các lũy thừa cùng cơ số $$x$$, $$y$$ về một phía để viết đơn thức thật gọn trước khi tính toán hay so sánh.

Còn về **bậc**, nếu $$x, y$$ đại diện cho độ dài (đơn vị mét), thì $$xy$$ có số mũ tổng cộng $$1 + 1 = 2$$ (tương ứng diện tích $$\text{m}^2$$), còn $$x^2 y$$ có số mũ tổng cộng $$2 + 1 = 3$$ (tương ứng thể tích $$\text{m}^3$$). Tổng số mũ của tất cả các biến chính là "chiều kích" đại số của đơn thức đó.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đơn thức và đơn thức thu gọn).**
- **Đơn thức** là biểu thức đại số chỉ gồm một số, hoặc một biến, hoặc một tích giữa các số và các biến.
- **Đơn thức thu gọn** là đơn thức chỉ gồm một số, hoặc có dạng tích của một số với những biến, mỗi biến chỉ xuất hiện một lần dưới dạng nâng lên lũy thừa với số mũ nguyên dương.
- Trong một đơn thức thu gọn (với hệ số khác $$0$$), số nói trên gọi là **hệ số**, phần còn lại gồm các biến kèm số mũ gọi là **phần biến**, và **bậc** của đơn thức là **tổng số mũ của tất cả các biến** có trong đơn thức đó.
</div>

<div class="textbook-statement" markdown="1">
**Quy ước về bậc của hằng số.** Một số thực khác $$0$$ (như $$7$$, $$-\dfrac{3}{4}$$) được xem là đơn thức có bậc bằng $$0$$. Riêng số $$0$$ được gọi là đơn thức không và **không có bậc**.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Đơn thức đồng dạng).** Hai **đơn thức đồng dạng** là hai đơn thức có hệ số khác $$0$$ và có **cùng phần biến**.
- Để cộng (hay trừ) các đơn thức đồng dạng, ta cộng (hay trừ) các **hệ số** với nhau và **giữ nguyên phần biến**.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Đa thức nhiều biến).**
- **Đa thức** là một tổng của những đơn thức; mỗi đơn thức trong tổng gọi là một **hạng tử** của đa thức đó.
- **Đa thức thu gọn** là đa thức không có hai hạng tử nào đồng dạng.
- **Bậc của đa thức** là bậc của hạng tử có bậc cao nhất trong dạng **thu gọn** của đa thức đó. (Đa thức không cũng không có bậc.)
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp nhất!**
1. **Nhầm lẫn điều kiện đồng dạng:** Hai đơn thức $$4x^2 y$$ và $$4xy^2$$ **không** đồng dạng vì phần biến $$x^2 y \neq xy^2$$. Chỉ phần biến giống hệt nhau (cùng tên biến và cùng số mũ tương ứng) mới đồng dạng; thứ tự viết như $$xy^2$$ và $$y^2 x$$ thì vẫn đồng dạng vì phép nhân giao hoán.
2. **Tìm bậc trước khi thu gọn:** Với $$P = 2x^3 - 2x^3 + 5xy$$, nếu nhìn ngay vào $$2x^3$$ mà kết luận bậc $$3$$ là **sai**, vì $$2x^3 - 2x^3 = 0$$. Sau khi thu gọn còn $$5xy$$, nên bậc của $$P$$ là $$2$$.
3. **Biểu thức có biến ở mẫu hoặc dưới dấu căn không phải đơn thức:** Các biểu thức như $$\dfrac{3x}{y}$$ hay $$\sqrt{x}y$$ **không** phải là đơn thức (và cũng không phải đa thức).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Thu gọn đơn thức và xác định hệ số, phần biến, bậc).** Thu gọn đơn thức $$A = 3x^2 y \cdot (-2 x y^3)$$ và chỉ rõ hệ số, phần biến, bậc của $$A$$.

**Lời giải.**
Áp dụng tính chất giao hoán và kết hợp của phép nhân cùng quy tắc nhân hai lũy thừa cùng cơ số ($$a^m \cdot a^n = a^{m+n}$$):

$$A = \bigl[3 \cdot (-2)\bigr] (x^2 \cdot x)(y \cdot y^3) = -6 x^{2+1} y^{1+3} = -6 x^3 y^4.$$

Vậy đơn thức $$A$$ ở dạng thu gọn có:
- **Hệ số:** $$-6$$.
- **Phần biến:** $$x^3 y^4$$.
- **Bậc:** $$3 + 4 = 7$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Cộng, trừ đơn thức đồng dạng).** Tính tổng và hiệu của các đơn thức đồng dạng sau:

$$B = 5x^2 y z - 8x^2 y z + \frac{1}{2} x^2 y z.$$

**Lời giải.**
Cả ba hạng tử đều có chung phần biến $$x^2 y z$$ nên chúng đồng dạng. Ta cộng trừ các hệ số và giữ nguyên phần biến:

$$B = \left(5 - 8 + \frac{1}{2}\right) x^2 y z = \left(-3 + \frac{1}{2}\right) x^2 y z = -\frac{5}{2} x^2 y z.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Thu gọn đa thức và tìm bậc khi có hạng tử triệt tiêu).** Thu gọn và tìm bậc của đa thức:

$$P = 2x^2 y - 3xy + 5x^2 y + xy - 7x^2 y + 4.$$

**Lời giải.**
Bước 1: Nhóm các hạng tử đồng dạng với nhau:

$$P = (2x^2 y + 5x^2 y - 7x^2 y) + (-3xy + xy) + 4.$$

Bước 2: Cộng trừ hệ số trong từng nhóm:

$$P = (2 + 5 - 7)x^2 y + (-3 + 1)xy + 4 = 0 \cdot x^2 y - 2xy + 4 = -2xy + 4.$$

Bước 3: Xác định bậc trên dạng thu gọn $$-2xy + 4$$:
- Hạng tử $$-2xy$$ có bậc $$1 + 1 = 2$$.
- Hạng tử $$4$$ có bậc $$0$$.

Vậy đa thức $$P$$ có dạng thu gọn là $$-2xy + 4$$ và có **bậc $$2$$**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Thu gọn trước khi tính giá trị).** Quay lại biểu thức đơn hàng ở bài toán mở đầu:

$$T = 3xy + 2x^2 y + 5x^2 y - x^2 y + 4xy.$$

Hãy thu gọn $$T$$ và tính giá trị của $$T$$ tại $$x = 10$$, $$y = 2$$.

**Lời giải.**
Nhóm các hạng tử đồng dạng:

$$T = (3 + 4)xy + (2 + 5 - 1)x^2 y = 7xy + 6x^2 y.$$

Thay $$x = 10$$, $$y = 2$$ vào dạng thu gọn của $$T$$:

$$T = 7 \cdot 10 \cdot 2 + 6 \cdot 10^2 \cdot 2 = 140 + 6 \cdot 100 \cdot 2 = 140 + 1\,200 = 1\,340.$$

Nhờ thu gọn trước, ta chỉ cần thực hiện $$2$$ phép tính nhân thay vì $$5$$ phép tính như biểu thức ban đầu.
</div>

## Ứng dụng

Khái niệm đơn thức và đa thức nhiều biến là ngôn ngữ nền tảng để mô tả các đại lượng phụ thuộc nhiều yếu tố trong đời sống và khoa học:

- **Hình học và Thiết kế:** Diện tích toàn phần của hình hộp chữ nhật kích thước $$a, b, c$$ là đa thức ba biến $$S_{\text{tp}} = 2ab + 2bc + 2ca$$ (bậc $$2$$). Khi thiết kế bao bì, kỹ sư thu gọn các đa thức chi phí vật liệu theo chiều dài, rộng, cao để ước lượng ngân sách nhanh chóng.
- **Kinh tế và Hóa đơn bán hàng:** Nếu một cửa hàng bán $$x$$ cuốn vở giá $$8\,000$$ đồng và $$y$$ chiếc bút giá $$5\,000$$ đồng, tổng tiền trước thuế là $$8\,000x + 5\,000y$$ (đa thức bậc $$1$$). Nếu áp dụng giảm giá $$1\,000x$$ cho vở, tổng thu gọn ngay thành $$7\,000x + 5\,000y$$.
- **Tin học và Đồ họa máy tính:** Trong lập trình game 3D hay xử lý ảnh, mỗi điểm ảnh có tọa độ $$(x, y)$$ và màu sắc $$(R, G, B)$$. Các bộ lọc làm mịn hoặc ánh sáng thường tính toán bằng đa thức nhiều biến theo $$x, y$$; việc thu gọn các biểu thức đồng dạng giúp bộ xử lý (CPU/GPU) giảm đáng kể số phép nhân cần chạy mỗi khung hình.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa thu gọn đơn thức nhiều biến và xác định bậc]({{ site.baseurl }}/public/images/chapter27/ex_16_01_monomial.svg)

**Bài 1.** Thu gọn đơn thức $$M = \left(-\dfrac{2}{3} x^3 y^2\right) \cdot \left(6 x y^4 z\right)$$, sau đó xác định hệ số, phần biến và bậc của $$M$$.

<details markdown="1">
<summary>Đáp án</summary>

$$M = \left(-\frac{2}{3} \cdot 6\right)(x^3 \cdot x)(y^2 \cdot y^4)z = -4 x^4 y^6 z.$$

Hệ số: $$-4$$; phần biến: $$x^4 y^6 z$$; bậc: $$4 + 6 + 1 = 11$$.

</details>

**Bài 2.** Thu gọn đa thức $$A = 4x^2 y - 3xy^2 + 7 - 2x^2 y + 5xy^2 - 11$$ và tìm bậc của $$A$$.

<details markdown="1">
<summary>Đáp án</summary>

$$A = (4 - 2)x^2 y + (-3 + 5)xy^2 + (7 - 11) = 2x^2 y + 2xy^2 - 4.$$

Các hạng tử $$2x^2 y$$ và $$2xy^2$$ đều có bậc $$3$$, hạng tử $$-4$$ có bậc $$0$$. Vậy đa thức $$A$$ có bậc $$3$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Trong các biểu thức sau, biểu thức nào là đơn thức, biểu thức nào là đa thức nhưng không phải đơn thức, và biểu thức nào không phải đa thức? Giải thích ngắn gọn.

$$-7,\quad 3x^2 y,\quad x^2 - \frac{1}{2}y,\quad \frac{5x}{y},\quad x(y + 1).$$

<details markdown="1">
<summary>Đáp án</summary>

- **Đơn thức:** $$-7$$ (một số) và $$3x^2 y$$ (tích của số và các biến). Lưu ý mọi đơn thức đều là một đa thức đặc biệt.
- **Đa thức (không phải đơn thức):** $$x^2 - \dfrac{1}{2}y$$ (tổng của hai đơn thức $$x^2$$ và $$-\dfrac{1}{2}y$$); $$x(y + 1) = xy + x$$ (tổng của hai đơn thức $$xy$$ và $$x$$).
- **Không phải đa thức:** $$\dfrac{5x}{y}$$ vì có biến $$y$$ nằm ở mẫu số.

</details>

**Bài 4.** Hãy sắp xếp các đơn thức sau thành từng nhóm các đơn thức đồng dạng:

$$2x^2 y,\quad -5xy^2,\quad \frac{1}{3}y x^2,\quad 7x^2 y^2,\quad 0{,}5 y^2 x,\quad -x^2 y.$$

<details markdown="1">
<summary>Đáp án</summary>

- Nhóm 1 (phần biến $$x^2 y$$): $$2x^2 y$$, $$\dfrac{1}{3}y x^2$$, $$-x^2 y$$.
- Nhóm 2 (phần biến $$xy^2$$): $$-5xy^2$$, $$0{,}5 y^2 x$$.
- Đơn thức $$7x^2 y^2$$ không đồng dạng với các đơn thức còn lại.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Cho đa thức $$K = ax^3 y + 5x^2 y^2 - 4x^3 y + 2xy - 5x^2 y^2 + 3$$, trong đó $$a$$ là hằng số. Tìm giá trị của $$a$$ để đa thức $$K$$ có bậc bằng $$2$$.

<details markdown="1">
<summary>Đáp án</summary>

Thu gọn $$K$$:

$$K = (a - 4)x^3 y + (5 - 5)x^2 y^2 + 2xy + 3 = (a - 4)x^3 y + 2xy + 3.$$

Hạng tử $$2xy$$ có bậc $$2$$, hạng tử $$3$$ có bậc $$0$$. Hạng tử $$(a - 4)x^3 y$$ có bậc $$4$$ nếu hệ số khác $$0$$. Để $$K$$ có bậc $$2$$, hạng tử bậc $$4$$ bắt buộc phải triệt tiêu, tức là:

$$a - 4 = 0 \implies a = 4.$$

</details>

**Bài 6.** Chứng minh rằng giá trị của biểu thức $$S = (3x^2 y - 5xy + 1) + (2xy - 3x^2 y + 4) + (3xy - 5)$$ không phụ thuộc vào giá trị của các biến $$x$$ và $$y$$.

<details markdown="1">
<summary>Đáp án</summary>

Thu gọn $$S$$:

$$S = (3 - 3)x^2 y + (-5 + 2 + 3)xy + (1 + 4 - 5) = 0 + 0 + 0 = 0.$$

Vì $$S = 0$$ với mọi $$x, y$$ nên giá trị của $$S$$ luôn bằng $$0$$, không phụ thuộc vào $$x$$ và $$y$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Bảng sau liệt kê hai đơn thức $$U = -4x^2 y^3$$ và $$V = 6x^3 y^2$$. Hãy điền vào chỗ trống để so sánh chúng và giải thích vì sao bạn An nói "$$U + V = 2x^5 y^5$$" là sai hoàn toàn.

| Thuộc tính | Đơn thức $$U = -4x^2 y^3$$ | Đơn thức $$V = 6x^3 y^2$$ |
| :--- | :--- | :--- |
| Hệ số | $$\dots$$ | $$\dots$$ |
| Phần biến | $$\dots$$ | $$\dots$$ |
| Bậc | $$\dots$$ | $$\dots$$ |

<details markdown="1">
<summary>Đáp án</summary>

- Đơn thức $$U$$: hệ số $$-4$$, phần biến $$x^2 y^3$$, bậc $$2 + 3 = 5$$.
- Đơn thức $$V$$: hệ số $$6$$, phần biến $$x^3 y^2$$, bậc $$3 + 2 = 5$$.
- Bạn An sai ở hai chỗ: thứ nhất, $$U$$ và $$V$$ tuy **cùng bậc $$5$$** nhưng **không đồng dạng** (vì $$x^2 y^3 \neq x^3 y^2$$) nên không thể cộng gộp hệ số thành một đơn thức; thứ hai, ngay cả khi cộng hai đơn thức đồng dạng thì ta giữ nguyên phần biến chứ không bao giờ cộng số mũ của biến. Tổng đúng chỉ có thể viết là $$-4x^2 y^3 + 6x^3 y^2$$.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8.** Giả sử em có hai đa thức $$P$$ bậc $$3$$ và $$Q$$ bậc $$3$$ (cùng theo hai biến $$x, y$$). Khi cộng $$P + Q$$, bậc của đa thức tổng $$P + Q$$ có thể bằng những giá trị nào? Có khi nào $$P + Q$$ có bậc lớn hơn $$3$$ không, và có khi nào bậc của $$P + Q$$ nhỏ hơn $$3$$ (thậm chí không có bậc) không? Hãy lấy ví dụ minh họa cho mỗi trường hợp có thể xảy ra.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tìm hệ số và bậc của đơn thức $$-5x^2 y z^3$$.

<details markdown="1">
<summary>Đáp án</summary>

Hệ số: $$-5$$; bậc: $$2 + 1 + 3 = 6$$.

</details>

**Bài tập 2 (Thông hiểu).** Thu gọn biểu thức: $$3xy^2 - 7xy^2 + 2x^2 y + xy^2 - x^2 y$$.

<details markdown="1">
<summary>Đáp án</summary>

$$(3 - 7 + 1)xy^2 + (2 - 1)x^2 y = -3xy^2 + x^2 y$$.

</details>

**Bài tập 3 (Vận dụng).** Tính giá trị của đa thức $$Q = x^3 y - 2x^2 y^2 + x^3 y + 2x^2 y^2 - 5$$ tại $$x = -1, y = 2$$.

<details markdown="1">
<summary>Đáp án</summary>

Thu gọn trước khi thay số: $$Q = 2x^3 y - 5$$.
Thay $$x = -1, y = 2$$: $$Q = 2 \cdot (-1)^3 \cdot 2 - 5 = -4 - 5 = -9$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Đơn thức thu gọn:** tích của một số (hệ số) với các biến, mỗi biến nâng lên lũy thừa nguyên dương một lần. **Bậc** = tổng số mũ của tất cả các biến (số khác $$0$$ có bậc $$0$$; số $$0$$ không có bậc).
- **Đơn thức đồng dạng:** hệ số khác $$0$$ và **cùng phần biến**. Khi cộng trừ, cộng trừ hệ số và giữ nguyên phần biến.
- **Đa thức:** luôn **thu gọn** các hạng tử đồng dạng trước khi tìm bậc hoặc thay số tính giá trị. Bậc của đa thức là bậc lớn nhất trong các hạng tử của dạng thu gọn.
</div>
