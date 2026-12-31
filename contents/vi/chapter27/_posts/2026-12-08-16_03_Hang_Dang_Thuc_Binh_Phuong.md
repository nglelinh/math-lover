---
layout: post
title: "Hằng đẳng thức bình phương và hiệu hai bình phương"
chapter: '27'
order: 3
lang: vi
categories:
- chapter27
lesson_type: required
excerpt: "Ba hằng đẳng thức đáng nhớ đầu tiên: bình phương của một tổng, bình phương của một hiệu và hiệu hai bình phương."
---

Tính nhẩm $$103^2$$ hay $$99 \cdot 101$$ trong vài giây mà không cần máy tính? Bí mật nằm ở ba "công thức đường tắt" bậc hai kinh điển của đại số: **bình phương của một tổng**, **bình phương của một hiệu** và **hiệu hai bình phương**. Thay vì nhân đa thức từng bước từ đầu mỗi lần gặp biểu thức quen thuộc, ta ghi nhớ kết quả tổng quát để đi thẳng tới đáp số — theo cả hai chiều xuôi và ngược.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết chính xác và vận dụng theo **cả hai chiều** ba hằng đẳng thức bậc hai: $$(A + B)^2$$, $$(A - B)^2$$ và $$A^2 - B^2$$;
- giải thích ý nghĩa hình học của $$(a + b)^2$$ và $$a^2 - b^2$$ thông qua mô hình diện tích hình vuông;
- áp dụng ba hằng đẳng thức để tính nhẩm nhanh, rút gọn biểu thức và tìm giá trị nhỏ nhất (hoặc lớn nhất) của biểu thức bậc hai.

</div>

## Bài toán mở đầu

Từ thời Hy Lạp cổ đại, các nhà toán học như Euclid (trong bộ *Cơ sở*, Quyển II) đã giải nhiều bài toán đại số bằng cách cắt ghép các hình vuông và hình chữ nhật. Giả sử bạn có một mảnh đất hình vuông cạnh $$a\text{ (m)}$$, nay bạn muốn mở rộng cả chiều dài lẫn chiều rộng thêm một đoạn $$b\text{ (m)}$$ để tạo thành một hình vuông lớn cạnh $$a + b$$.

Nhiều người vội vàng cho rằng diện tích mới chỉ đơn giản là diện tích hình vuông cũ $$a^2$$ cộng thêm diện tích hình vuông nhỏ $$b^2$$. Nhưng nếu vẽ hình ra, bạn sẽ thấy ngay hai phần đất hình chữ nhật bị bỏ sót!

**Câu hỏi:** Diện tích phần đất hình vuông cạnh $$a + b$$ thực sự gồm những mảnh nào ghép lại, và làm thế nào mô hình hình học này giải thích được cả công thức tính nhẩm $$103^2 = 10\,609$$ lẫn $$99 \cdot 101 = 9\,999$$?

## Trực giác và Khám phá

Nếu nhân trực tiếp $$(A + B)(A + B)$$ theo quy tắc nhân đa thức, ta thu được:

$$(A + B)(A + B) = A^2 + AB + BA + B^2 = A^2 + 2AB + B^2.$$

Về mặt hình học (khi $$a, b > 0$$), hình vuông cạnh $$a + b$$ được chia thành đúng $$4$$ mảnh:
1. Một hình vuông lớn diện tích $$a^2$$.
2. Một hình vuông nhỏ ở góc diện tích $$b^2$$.
3. **Hai hình chữ nhật** giống hệt nhau kích thước $$a \times b$$, mỗi hình có diện tích $$ab$$.

Chính $$2$$ hình chữ nhật $$ab$$ ở hai cạnh là phần tạo nên hạng tử **$$2ab$$** ở giữa! Tương tự, khi cắt bỏ một hình vuông nhỏ $$b^2$$ ra khỏi góc hình vuông lớn $$a^2$$, phần diện tích hình chữ L còn lại $$a^2 - b^2$$ có thể cắt và ghép lại thành một hình chữ nhật kích thước $$(a - b) \times (a + b)$$.

Hãy kéo thanh trượt $$a$$ và $$b$$, và chuyển giữa hai chế độ trong minh họa tương tác dưới đây để quan sát trực tiếp $$4$$ mảnh diện tích của $$(a + b)^2$$ và cách ghép hình của $$a^2 - b^2$$:

{% include interactive-frame.html path="interactives/chapter27/area-identity.html" title="Minh hoạ: Hằng đẳng thức qua diện tích" description="Kéo a, b để quan sát 4 mảnh diện tích của (a+b)² và cách ghép hình của a² − b²." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hằng đẳng thức).** Nếu hai biểu thức $$P$$ và $$Q$$ nhận giá trị như nhau tại **mọi** giá trị của biến thì đẳng thức $$P = Q$$ được gọi là một **hằng đẳng thức** (hay đồng nhất thức).
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Ba hằng đẳng thức bậc hai đầu tiên).** Với hai biểu thức tùy ý $$A$$ và $$B$$:

1. **Bình phương của một tổng:** $$(A + B)^2 = A^2 + 2AB + B^2$$.
2. **Bình phương của một hiệu:** $$(A - B)^2 = A^2 - 2AB + B^2$$.
3. **Hiệu hai bình phương:** $$A^2 - B^2 = (A - B)(A + B)$$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Ta khai triển trực tiếp vế phải hoặc vế trái bằng quy tắc nhân đa thức:
- $$(A + B)^2 = (A + B)(A + B) = A^2 + AB + BA + B^2 = A^2 + 2AB + B^2$$.
- $$(A - B)^2 = \bigl[A + (-B)\bigr]^2 = A^2 + 2A(-B) + (-B)^2 = A^2 - 2AB + B^2$$.
- $$(A - B)(A + B) = A^2 + AB - BA - B^2 = A^2 - B^2$$. $$\blacksquare$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp nhất!**
1. **Quên hạng tử $$2AB$$:** $$(A + B)^2$$ **không** bằng $$A^2 + B^2$$, và $$(A - B)^2$$ **không** bằng $$A^2 - B^2$$! Ví dụ $$(3 + 2)^2 = 25$$, còn $$3^2 + 2^2 = 13$$.
2. **Quên bình phương hệ số:** Khi gặp $$(2x)^2$$, phải bình phương cả $$2$$ lẫn $$x$$ để được $$4x^2$$, **không** phải $$2x^2$$.
3. **Nhầm dấu ở $$(A - B)^2$$:** Hạng tử cuối cùng luôn là $$+B^2$$ (vì $$(-B)^2 = B^2 \ge 0$$), chỉ có hạng tử ở giữa mang dấu trừ $$-2AB$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Khai triển theo chiều xuôi).** Khai triển các biểu thức sau:
1. $$(2x - 3y)^2$$;
2. $$\left(x + \dfrac{1}{2}\right)^2$$;
3. $$(5x - 2)(5x + 2)$$.

**Lời giải.**
1. Áp dụng $$(A - B)^2$$ với $$A = 2x$$, $$B = 3y$$:
   $$(2x - 3y)^2 = (2x)^2 - 2(2x)(3y) + (3y)^2 = 4x^2 - 12xy + 9y^2.$$
2. Áp dụng $$(A + B)^2$$ với $$A = x$$, $$B = \dfrac{1}{2}$$:
   $$\left(x + \frac{1}{2}\right)^2 = x^2 + 2 \cdot x \cdot \frac{1}{2} + \left(\frac{1}{2}\right)^2 = x^2 + x + \frac{1}{4}.$$
3. Áp dụng $$(A - B)(A + B) = A^2 - B^2$$ với $$A = 5x$$, $$B = 2$$:
   $$(5x - 2)(5x + 2) = (5x)^2 - 2^2 = 25x^2 - 4.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Viết ngược lại thành bình phương hoặc tích).**
1. Viết $$x^2 + 10x + 25$$ dưới dạng bình phương của một tổng.
2. Viết $$9x^2 - 12xy + 4y^2$$ dưới dạng bình phương của một hiệu.
3. Viết $$49a^2 - 16b^2$$ dưới dạng tích.

**Lời giải.**
1. $$x^2 + 10x + 25 = x^2 + 2 \cdot x \cdot 5 + 5^2 = (x + 5)^2$$.
2. $$9x^2 - 12xy + 4y^2 = (3x)^2 - 2 \cdot (3x) \cdot (2y) + (2y)^2 = (3x - 2y)^2$$.
3. $$49a^2 - 16b^2 = (7a)^2 - (4b)^2 = (7a - 4b)(7a + 4b)$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính nhẩm nhanh).** Không dùng máy tính, hãy tính:
1. $$103^2$$;
2. $$98^2$$;
3. $$55^2 - 45^2$$ và $$99 \cdot 101$$.

**Lời giải.**
1. $$103^2 = (100 + 3)^2 = 100^2 + 2 \cdot 100 \cdot 3 + 3^2 = 10\,000 + 600 + 9 = 10\,609$$.
2. $$98^2 = (100 - 2)^2 = 100^2 - 2 \cdot 100 \cdot 2 + 2^2 = 10\,000 - 400 + 4 = 9\,604$$.
3. $$55^2 - 45^2 = (55 - 45)(55 + 45) = 10 \cdot 100 = 1\,000$$.
4. $$99 \cdot 101 = (100 - 1)(100 + 1) = 100^2 - 1^2 = 10\,000 - 1 = 9\,999$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Kỹ thuật tách bình phương để tìm giá trị nhỏ nhất).** Chứng minh biểu thức $$M = x^2 - 4x + 7$$ luôn nhận giá trị dương với mọi $$x$$, và tìm giá trị nhỏ nhất của $$M$$.

**Lời giải.**
Ta tách số $$7 = 4 + 3$$ để ba hạng tử đầu tạo thành bình phương của một hiệu:

$$M = (x^2 - 4x + 4) + 3 = (x - 2)^2 + 3.$$

Vì $$(x - 2)^2 \ge 0$$ với mọi $$x$$, suy ra $$M = (x - 2)^2 + 3 \ge 3 > 0$$ với mọi $$x$$.
Dấu bằng xảy ra khi $$x - 2 = 0 \iff x = 2$$. Vậy giá trị nhỏ nhất của $$M$$ là $$3$$, đạt được tại $$x = 2$$.
</div>

## Ứng dụng

- **Tính nhẩm và Kiểm tra nhanh trong đời sống:** Trong buôn bán hoặc ước lượng vật liệu (gạch lát nền vuông, tấm tôn vuông), công thức $$(a \pm b)^2$$ giúp tính nhanh bình phương các số gần tròn chục, tròn trăm mà không cần bấm máy.
- **Tối ưu hóa diện tích (Bài toán hàng rào):** Giả sử bạn có $$40\text{ m}$$ lưới rào để quây một khu vườn hình chữ nhật dựa vào hai cạnh đối diện nhau — nói cách khác, nửa chu vi là $$20\text{ m}$$, tức chiều dài $$10 + x$$ và chiều rộng $$10 - x$$. Khi đó diện tích vườn là $$(10 + x)(10 - x) = 100 - x^2 \le 100\text{ (m}^2\text{)}$$. Diện tích đạt cực đại bằng $$100\text{ m}^2$$ đúng lúc $$x = 0$$, tức khu vườn là **hình vuông** cạnh $$10\text{ m}$$!
- **Thuật toán và Mật mã học:** Hiệu hai bình phương $$N = a^2 - b^2 = (a - b)(a + b)$$ chính là nền tảng của **phương pháp phân tích thừa số Fermat** (Fermat's factorization method) — một kỹ thuật cổ điển nhưng vẫn được nhắc tới khi kiểm tra độ an toàn của các khóa mã hóa RSA có hai thừa số nguyên tố quá gần nhau.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa hình học hằng đẳng thức bình phương của một tổng]({{ site.baseurl }}/public/images/chapter27/ex_16_03_sq_identities.svg)

**Bài 1.** Khai triển các biểu thức sau:
a) $$(3x + 2y)^2$$; $$\quad$$ b) $$(x - 5y)^2$$; $$\quad$$ c) $$(4a - 3b)(4a + 3b)$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$9x^2 + 12xy + 4y^2$$;
b) $$x^2 - 10xy + 25y^2$$;
c) $$16a^2 - 9b^2$$.

</details>

**Bài 2.** Viết các biểu thức sau dưới dạng bình phương của một tổng hoặc một hiệu:
a) $$4x^2 + 4x + 1$$; $$\quad$$ b) $$x^2 - 14xy + 49y^2$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$(2x + 1)^2$$; $$\quad$$ b) $$(x - 7y)^2$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Tìm đơn thức $$A$$ thích hợp điền vào dấu `?` để được hằng đẳng thức đúng:
a) $$9x^2 + \,?\, + 16y^2 = (3x + 4y)^2$$;
b) $$x^2 - 8x + \,?\, = (x - 4)^2$$.

<details markdown="1">
<summary>Đáp án</summary>

a) Hạng tử ở giữa là $$2 \cdot (3x) \cdot (4y) = 24xy$$.
b) Hạng tử cuối là $$4^2 = 16$$.

</details>

**Bài 4.** Chứng minh rằng $$(a - b)^2 = (b - a)^2$$ với mọi số thực $$a, b$$. Ý nghĩa của đẳng thức này khi thu gọn biểu thức là gì?

<details markdown="1">
<summary>Đáp án</summary>

Ta có $$(a - b)^2 = a^2 - 2ab + b^2$$ và $$(b - a)^2 = b^2 - 2ba + a^2 = a^2 - 2ab + b^2$$, nên hai vế luôn bằng nhau.
Nhờ tính chất này, khi gặp hiệu trong bình phương (ví dụ $$(2 - x)^2$$), ta có thể đổi thứ tự thành $$(x - 2)^2$$ cho thuận mắt mà không cần thêm dấu trừ phía trước.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Rút gọn biểu thức: $$E = (x + 2)^2 - (x - 2)^2 - 8x$$.

<details markdown="1">
<summary>Đáp án</summary>

$$E = (x^2 + 4x + 4) - (x^2 - 4x + 4) - 8x = x^2 + 4x + 4 - x^2 + 4x - 4 - 8x = 0.$$

</details>

**Bài 6.** Tìm giá trị lớn nhất của biểu thức $$Q = -x^2 + 8x - 5$$.

<details markdown="1">
<summary>Đáp án</summary>

$$Q = -(x^2 - 8x + 16) + 16 - 5 = -(x - 4)^2 + 11.$$

Vì $$(x - 4)^2 \ge 0$$ với mọi $$x$$, nên $$-(x - 4)^2 \le 0$$, suy ra $$Q \le 11$$.
Dấu bằng xảy ra khi $$x = 4$$. Vậy giá trị lớn nhất của $$Q$$ là $$11$$ tại $$x = 4$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Bảng sau đối chiếu hai hằng đẳng thức thường bị viết nhầm: $$(A - B)^2$$ và $$A^2 - B^2$$. Hãy hoàn thành các ô trống và giải thích khi nào thì $$(A - B)^2 = A^2 - B^2$$ xảy ra (chỉ trong một trường hợp đặc biệt nào đó chứ không phải với mọi $$A, B$$)?

| Hằng đẳng thức | Dạng khai triển / Dạng tích | Giá trị khi $$A = 5, B = 2$$ |
| :--- | :--- | :--- |
| $$(A - B)^2$$ | $$\dots$$ | $$\dots$$ |
| $$A^2 - B^2$$ | $$\dots$$ | $$\dots$$ |

<details markdown="1">
<summary>Đáp án</summary>

- $$(A - B)^2 = A^2 - 2AB + B^2$$; khi $$A = 5, B = 2$$ cho giá trị $$(5 - 2)^2 = 9$$.
- $$A^2 - B^2 = (A - B)(A + B)$$; khi $$A = 5, B = 2$$ cho giá trị $$25 - 4 = 21$$.
- Hai biểu thức chỉ bằng nhau khi $$(A - B)^2 = (A - B)(A + B) \iff 2B^2 - 2AB = 0 \iff 2B(B - A) = 0$$, tức là chỉ khi $$B = 0$$ hoặc $$A = B$$.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8.** Hãy thử đoán xem hiệu giữa bình phương của hai số nguyên liên tiếp $$(n + 1)^2 - n^2$$ luôn có mối liên hệ gì đặc biệt với tổng của hai số đó? Chẳng hạn $$5^2 - 4^2 = 9 = 4 + 5$$, $$11^2 - 10^2 = 21 = 10 + 11$$. Hãy dùng hằng đẳng thức hiệu hai bình phương để giải thích quy luật này, rồi tự hỏi: nếu biết một số lẻ bất kỳ (như $$37$$), liệu em có thể viết ngay số đó thành hiệu hai bình phương của hai số nguyên liên tiếp không?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Khai triển: a) $$(x + 4)^2$$; $$\quad$$ b) $$(3x - 1)(3x + 1)$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$x^2 + 8x + 16$$; $$\quad$$ b) $$9x^2 - 1$$.

</details>

**Bài tập 2 (Thông hiểu).** Tính nhanh không dùng máy tính: $$201^2$$ và $$73^2 - 27^2$$.

<details markdown="1">
<summary>Đáp án</summary>

- $$201^2 = (200 + 1)^2 = 40\,000 + 400 + 1 = 40\,401$$.
- $$73^2 - 27^2 = (73 - 27)(73 + 27) = 46 \cdot 100 = 4\,600$$.

</details>

**Bài tập 3 (Vận dụng).** Tìm giá trị nhỏ nhất của biểu thức $$P = x^2 - 6x + 11$$.

<details markdown="1">
<summary>Đáp án</summary>

$$P = (x^2 - 6x + 9) + 2 = (x - 3)^2 + 2$$.
Vì $$(x - 3)^2 \ge 0$$ với mọi $$x$$, nên $$P \ge 2$$. Dấu bằng xảy ra khi $$x = 3$$. Vậy giá trị nhỏ nhất của $$P$$ là $$2$$ tại $$x = 3$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Bình phương của một tổng / hiệu:** $$(A \pm B)^2 = A^2 \pm 2AB + B^2$$ (luôn có hạng tử $$2AB$$ ở giữa và $$+B^2$$ ở cuối).
- **Hiệu hai bình phương:** $$A^2 - B^2 = (A - B)(A + B)$$ (cực hữu ích khi tính nhẩm nhanh và phân tích đa thức thành nhân tử).
- **Kỹ thuật tách bình phương:** viết $$x^2 + bx + c = \left(x + \dfrac{b}{2}\right)^2 + \text{hằng số}$$ để chứng minh biểu thức luôn dương hoặc tìm giá trị nhỏ nhất, lớn nhất.
</div>
