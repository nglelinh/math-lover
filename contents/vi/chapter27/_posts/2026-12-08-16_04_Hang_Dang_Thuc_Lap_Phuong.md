---
layout: post
title: "Hằng đẳng thức lập phương và tổng, hiệu hai lập phương"
chapter: '27'
order: 4
lang: vi
categories:
- chapter27
lesson_type: required
excerpt: "Bốn hằng đẳng thức bậc ba: lập phương của một tổng, lập phương của một hiệu, tổng hai lập phương và hiệu hai lập phương."
---

Mở rộng từ hình vuông hai chiều sang khối lập phương ba chiều cạnh $$a + b$$, ta thu được bốn hằng đẳng thức bậc ba còn lại trong bộ bảy hằng đẳng thức đáng nhớ. Đây là công cụ quen thuộc để khai triển nhanh, rút gọn biểu thức phức tạp và giải phương trình từ lớp 8 lên tận chương trình THPT.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết chính xác và áp dụng $$4$$ hằng đẳng thức bậc ba: $$(A + B)^3$$, $$(A - B)^3$$, $$A^3 + B^3$$ và $$A^3 - B^3$$;
- phân biệt rõ **bình phương thiếu** ($$A^2 \mp AB + B^2$$) với bình phương đủ ($$A^2 \mp 2AB + B^2$$);
- vận dụng phối hợp cả $$7$$ hằng đẳng thức để khai triển, rút gọn và tính giá trị biểu thức.

</div>

## Bài toán mở đầu

Giả sử bạn có một khối rubik gỗ đặc hình lập phương cạnh $$a\text{ (cm)}$$. Nếu bạn muốn bọc thêm gỗ vào cả ba chiều (dài, rộng, cao) mỗi chiều thêm $$b\text{ (cm)}$$ để tạo thành một khối lập phương lớn hơn có cạnh $$a + b$$, thể tích khối mới sẽ là $$(a + b)^3$$.

Nhiều bạn dễ đoán nhầm rằng thể tích tăng thêm chỉ là một khối lập phương nhỏ $$b^3$$, tức $$(a + b)^3 = a^3 + b^3$$. Thực tế, để lấp đầy không gian $$3$$ chiều xung quanh khối $$a^3$$, ta phải ghép thêm tới $$7$$ mảnh gỗ nữa!

**Câu hỏi:** Ngoài khối lập phương lớn $$a^3$$ và khối lập phương góc $$b^3$$, $$6$$ mảnh gỗ còn lại có hình dạng và thể tích như thế nào để tổng thể tích đúng bằng $$(a + b)^3$$?

## Trực giác và Khám phá

Hãy tưởng tượng khối lập phương cạnh $$a + b$$ được cắt theo $$3$$ nhát dao song song với ba mặt (mỗi nhát chia cạnh $$a + b$$ thành đoạn $$a$$ và đoạn $$b$$). Khi đó toàn bộ khối lập phương tách thành đúng $$8$$ khối hộp chữ nhật con:

- $$1$$ khối lập phương lớn kích thước $$a \times a \times a$$ (thể tích $$a^3$$).
- $$3$$ tấm hộp dẹt kích thước $$a \times a \times b$$ áp vào $$3$$ mặt của khối lớn (tổng thể tích $$3a^2 b$$).
- $$3$$ thanh hộp dài kích thước $$a \times b \times b$$ lấp vào $$3$$ cạnh giao nhau (tổng thể tích $$3ab^2$$).
- $$1$$ khối lập phương nhỏ kích thước $$b \times b \times b$$ ở góc ngoài cùng (thể tích $$b^3$$).

Cộng cả $$8$$ mảnh lại, ta thấy ngay hệ số $$1, 3, 3, 1$$ xuất hiện hoàn toàn tự nhiên:

$$(a + b)^3 = a^3 + 3a^2 b + 3ab^2 + b^3.$$

Còn với **tổng hai lập phương** $$A^3 + B^3$$ và **hiệu hai lập phương** $$A^3 - B^3$$, nếu ta nhân thử $$(A + B)(A^2 - AB + B^2)$$, các hạng tử chéo $$-A^2 B$$ với $$+A^2 B$$ và $$+AB^2$$ với $$-AB^2$$ sẽ triệt tiêu lẫn nhau sạch sẽ, chỉ còn lại đúng $$A^3 + B^3$$!

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Bốn hằng đẳng thức bậc ba).** Với hai biểu thức tùy ý $$A$$ và $$B$$:

4. **Lập phương của một tổng:** $$(A + B)^3 = A^3 + 3A^2 B + 3AB^2 + B^3$$.
5. **Lập phương của một hiệu:** $$(A - B)^3 = A^3 - 3A^2 B + 3AB^2 - B^3$$.
6. **Tổng hai lập phương:** $$A^3 + B^3 = (A + B)(A^2 - AB + B^2)$$.
7. **Hiệu hai lập phương:** $$A^3 - B^3 = (A - B)(A^2 + AB + B^2)$$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Ta kiểm tra nhanh bằng phép nhân đa thức:
- $$(A + B)^3 = (A + B)(A + B)^2 = (A + B)(A^2 + 2AB + B^2) = A^3 + 2A^2 B + AB^2 + A^2 B + 2AB^2 + B^3 = A^3 + 3A^2 B + 3AB^2 + B^3$$.
- Thay $$B$$ bởi $$-B$$ vào công thức trên, ta được:
  $$(A - B)^3 = A^3 + 3A^2(-B) + 3A(-B)^2 + (-B)^3 = A^3 - 3A^2 B + 3AB^2 - B^3$$.
- $$(A + B)(A^2 - AB + B^2) = A^3 - A^2 B + AB^2 + A^2 B - AB^2 + B^3 = A^3 + B^3$$.
- $$(A - B)(A^2 + AB + B^2) = A^3 + A^2 B + AB^2 - A^2 B - AB^2 - B^3 = A^3 - B^3$$. $$\blacksquare$$
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Mẹo nhớ dấu dễ dàng:**
- Ở $$(A - B)^3$$: dấu đan xen **`+ , - , + , -`** (hệ số $$1, 3, 3, 1$$).
- Ở $$A^3 \pm B^3$$: ngoặc nhỏ $$(A \pm B)$$ **cùng dấu** với vế trái; còn ngoặc lớn — gọi là **bình phương thiếu** ($$A^2 \mp AB + B^2$$) — thì dấu ở tích $$AB$$ **ngược dấu** với ngoặc nhỏ!
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp nhất!**
1. **Nhầm bình phương thiếu với bình phương đủ:** Trong $$A^3 - B^3 = (A - B)(A^2 + AB + B^2)$$, ở ngoặc lớn **không** có số $$2$$ trước $$AB$$. Nếu viết $$A^2 + 2AB + B^2$$ thì tích sẽ ra khác hoàn toàn.
2. **Quên lập phương hệ số:** $$(2x)^3 = 2^3 x^3 = 8x^3$$, **không** phải $$2x^3$$. Tương tự $$(3y)^3 = 27y^3$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Khai triển lập phương của tổng, hiệu).**
1. Khai triển $$(x + 2)^3$$.
2. Khai triển $$(3x - 2y)^3$$.

**Lời giải.**
1. Áp dụng hằng đẳng thức (4) với $$A = x$$, $$B = 2$$:
   $$(x + 2)^3 = x^3 + 3x^2 \cdot 2 + 3x \cdot 2^2 + 2^3 = x^3 + 6x^2 + 12x + 8.$$
2. Áp dụng hằng đẳng thức (5) với $$A = 3x$$, $$B = 2y$$:
   $$\begin{aligned}
   (3x - 2y)^3 &= (3x)^3 - 3(3x)^2(2y) + 3(3x)(2y)^2 - (2y)^3 \\
   &= 27x^3 - 3 \cdot 9x^2 \cdot 2y + 3 \cdot 3x \cdot 4y^2 - 8y^3 \\
   &= 27x^3 - 54x^2 y + 36xy^2 - 8y^3.
   \end{aligned}$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Viết ngược lại thành lập phương hoặc tích).**
1. Viết $$x^3 - 3x^2 + 3x - 1$$ dưới dạng lập phương của một hiệu.
2. Viết $$8x^3 - 27$$ dưới dạng tích.
3. Viết $$27y^3 + 64$$ dưới dạng tích.

**Lời giải.**
1. $$x^3 - 3x^2 + 3x - 1 = x^3 - 3 \cdot x^2 \cdot 1 + 3 \cdot x \cdot 1^2 - 1^3 = (x - 1)^3$$.
2. $$8x^3 - 27 = (2x)^3 - 3^3 = (2x - 3)\bigl((2x)^2 + 2x \cdot 3 + 3^2\bigr) = (2x - 3)(4x^2 + 6x + 9)$$.
3. $$27y^3 + 64 = (3y)^3 + 4^3 = (3y + 4)(9y^2 - 12y + 16)$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Thu gọn biểu thức bằng nhận diện tổng, hiệu hai lập phương).** Rút gọn các biểu thức:
1. $$A = (x + 1)(x^2 - x + 1)$$;
2. $$B = (2x - 3)(4x^2 + 6x + 9) - (2x)^3$$.

**Lời giải.**
1. Nhận thấy $$(x^2 - x + 1) = x^2 - x \cdot 1 + 1^2$$ là bình phương thiếu của hiệu, nên:
   $$A = (x + 1)(x^2 - x + 1) = x^3 + 1^3 = x^3 + 1.$$
2. Nhận thấy $$4x^2 + 6x + 9 = (2x)^2 + (2x) \cdot 3 + 3^2$$, nên:
   $$B = \bigl[(2x)^3 - 3^3\bigr] - 8x^3 = 8x^3 - 27 - 8x^3 = -27.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tính giá trị biểu thức bằng cách thu gọn trước).** Tính giá trị của $$C = x^3 + 6x^2 + 12x + 8$$ tại $$x = 98$$.

**Lời giải.**
Nếu thay trực tiếp $$x = 98$$ vào $$98^3 + 6 \cdot 98^2 + 12 \cdot 98 + 8$$ sẽ rất dễ tính nhầm. Ta nhận diện dạng lập phương của một tổng:

$$C = x^3 + 3 \cdot x^2 \cdot 2 + 3 \cdot x \cdot 2^2 + 2^3 = (x + 2)^3.$$

Thay $$x = 98$$:

$$C = (98 + 2)^3 = 100^3 = 1\,000\,000.$$
</div>

## Ứng dụng

- **Tính thể tích và thiết kế bao bì $$3$$D:** Khi thiết kế hộp đựng hàng hoặc bể chứa hình lập phương có lớp vỏ cách nhiệt dày $$b$$, công thức $$(a + 2b)^3 - a^3$$ giúp kỹ sư tính chính xác thể tích vật liệu làm vỏ mà không cần đo đạc từng mảnh ghép.
- **Số học cổ điển (Con số taxi 1729):** Trong lịch sử toán học, số $$1\,729$$ nổi tiếng là số tự nhiên nhỏ nhất biểu diễn được thành tổng hai lập phương theo hai cách khác nhau: $$1\,729 = 1^3 + 12^3 = 9^3 + 10^3$$. Dùng hằng đẳng thức $$A^3 + B^3 = (A + B)(A^2 - AB + B^2)$$, ta thấy ngay $$1 + 12 = 13$$ và $$9 + 10 = 19$$ đều là ước của $$1\,729$$ ($$1\,729 = 13 \cdot 133 = 19 \cdot 91$$).
- **Đồ họa máy tính và Đường cong Bézier:** Trong thiết kế phông chữ và hoạt hình, các đường cong mượt (cubic Bézier curves) được xây dựng dựa trên khai triển $$(t + (1 - t))^3 = t^3 + 3t^2(1 - t) + 3t(1 - t)^2 + (1 - t)^3$$ — chính là hằng đẳng thức lập phương của một tổng!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa bốn hằng đẳng thức lập phương]({{ site.baseurl }}/public/images/chapter27/ex_16_04_cube_identities.svg)

**Bài 1.** Khai triển các biểu thức sau:
a) $$(x + 3)^3$$; $$\quad$$ b) $$(3x - 2)^3$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$x^3 + 9x^2 + 27x + 27$$;
b) $$27x^3 - 54x^2 + 36x - 8$$.

</details>

**Bài 2.** Viết các biểu thức sau dưới dạng tích:
a) $$x^3 - 64$$; $$\quad$$ b) $$8y^3 + 1$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$x^3 - 4^3 = (x - 4)(x^2 + 4x + 16)$$;
b) $$(2y)^3 + 1^3 = (2y + 1)(4y^2 - 2y + 1)$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Không cần nhân khai triển, hãy cho biết biểu thức nào sau đây bằng $$x^3 - 27$$ và giải thích vì sao biểu thức còn lại không bằng:
a) $$(x - 3)(x^2 + 6x + 9)$$; $$\quad$$ b) $$(x - 3)(x^2 + 3x + 9)$$.

<details markdown="1">
<summary>Đáp án</summary>

Biểu thức **b)** bằng $$x^3 - 27$$ vì $$(x^2 + 3x + 9)$$ đúng là bình phương thiếu của tổng $$x$$ và $$3$$.
Biểu thức **a)** có $$(x^2 + 6x + 9) = (x + 3)^2$$, nên $$(x - 3)(x + 3)^2 \neq x^3 - 27$$ (có dư hạng tử $$3x^2 - 9x$$).

</details>

**Bài 4.** Tính nhanh giá trị của biểu thức $$D = x^3 - 9x^2 + 27x - 27$$ tại $$x = 13$$.

<details markdown="1">
<summary>Đáp án</summary>

$$D = (x - 3)^3$$. Thay $$x = 13$$: $$D = (13 - 3)^3 = 10^3 = 1\,000$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Rút gọn biểu thức: $$P = (x + 2)^3 - (x - 2)^3 - 12x^2$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\begin{aligned}
P &= (x^3 + 6x^2 + 12x + 8) - (x^3 - 6x^2 + 12x - 8) - 12x^2 \\
&= x^3 + 6x^2 + 12x + 8 - x^3 + 6x^2 - 12x + 8 - 12x^2 \\
&= 16.
\end{aligned}$$

</details>

**Bài 6.** Chứng minh rằng với mọi số nguyên $$n$$, biểu thức $$n^3 - n$$ luôn chia hết cho $$6$$, và từ đó suy ra $$(a + b)^3 - a^3 - b^3$$ luôn chia hết cho $$3$$ với mọi số nguyên $$a, b$$.

<details markdown="1">
<summary>Đáp án</summary>

- $$n^3 - n = n(n^2 - 1) = (n - 1)n(n + 1)$$ là tích của ba số nguyên liên tiếp, nên luôn có ít nhất một số chia hết cho $$2$$ và một số chia hết cho $$3$$. Vì $$\gcd(2, 3) = 1$$, tích này luôn chia hết cho $$6$$.
- $$(a + b)^3 - a^3 - b^3 = 3a^2 b + 3ab^2 = 3ab(a + b)$$, luôn chia hết cho $$3$$ với mọi $$a, b \in \mathbb{Z}$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Hoàn thành bảng so sánh cấu trúc $$4$$ hằng đẳng thức bậc ba dưới đây, sau đó trả lời: vì sao bình phương thiếu $$A^2 - AB + B^2$$ luôn không âm với mọi $$A, B$$ (và chỉ bằng $$0$$ khi $$A = B = 0$$)?

| Hằng đẳng thức | Số hạng tử khi khai triển | Dấu của $$AB$$ (hay $$A^2 B, AB^2$$) |
| :--- | :--- | :--- |
| $$(A + B)^3$$ | $$4$$ | $$+, +, +, +$$ |
| $$(A - B)^3$$ | $$\dots$$ | $$\dots$$ |
| $$A^3 + B^3$$ | $$2$$ (tích $$2$$ ngoặc) | $$\dots$$ |
| $$A^3 - B^3$$ | $$\dots$$ | $$\dots$$ |

<details markdown="1">
<summary>Đáp án</summary>

- $$(A - B)^3$$: $$4$$ hạng tử, dấu $$+, -, +, -$$.
- $$A^3 + B^3 = (A + B)(A^2 - AB + B^2)$$: dấu của $$AB$$ trong bình phương thiếu là $$-$$ (ngược dấu ngoặc nhỏ $$+$$).
- $$A^3 - B^3 = (A - B)(A^2 + AB + B^2)$$: $$2$$ ngoặc, dấu của $$AB$$ trong bình phương thiếu là $$+$$ (ngược dấu ngoặc nhỏ $$-$$).
- Ta có $$A^2 - AB + B^2 = \left(A - \dfrac{B}{2}\right)^2 + \dfrac{3}{4}B^2 \ge 0$$ với mọi $$A, B$$. Dấu bằng chỉ xảy ra khi $$B = 0$$ và $$A - \dfrac{B}{2} = 0$$, tức $$A = B = 0$$.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8.** Hãy viết ra dãy hệ số của $$(A + B)^n$$ với $$n = 0, 1, 2, 3$$:
- $$n = 0$$: $$1$$
- $$n = 1$$: $$1,\; 1$$
- $$n = 2$$: $$1,\; 2,\; 1$$
- $$n = 3$$: $$1,\; 3,\; 3,\; 1$$

Em có nhận ra quy luật để tạo ra hàng tiếp theo ($$n = 4$$, tức $$(A + B)^4$$) từ hàng $$n = 3$$ không? (Gợi ý: thử cộng hai số đứng cạnh nhau ở hàng trên — đây chính là **Tam giác Pascal** nổi tiếng!)

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Khai triển $$(2x - 1)^3$$.

<details markdown="1">
<summary>Đáp án</summary>

$$(2x)^3 - 3(2x)^2 \cdot 1 + 3(2x) \cdot 1^2 - 1^3 = 8x^3 - 12x^2 + 6x - 1$$.

</details>

**Bài tập 2 (Thông hiểu).** Viết biểu thức $$x^3 + 125$$ dưới dạng tích.

<details markdown="1">
<summary>Đáp án</summary>

$$x^3 + 5^3 = (x + 5)(x^2 - 5x + 25)$$.

</details>

**Bài tập 3 (Vận dụng).** Rút gọn biểu thức: $$Q = (x - 2)(x^2 + 2x + 4) - x(x^2 - 1)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$Q = (x^3 - 8) - (x^3 - x) = x - 8$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Lập phương của một tổng / hiệu:** $$(A \pm B)^3 = A^3 \pm 3A^2 B + 3AB^2 \pm B^3$$ (bộ hệ số $$1 - 3 - 3 - 1$$).
- **Tổng / hiệu hai lập phương:** $$A^3 \pm B^3 = (A \pm B)(A^2 \mp AB + B^2)$$ (ngoặc nhỏ cùng dấu vế trái; ngoặc lớn dùng **bình phương thiếu** ngược dấu ở tích $$AB$$).
- Luôn kiểm tra kỹ việc nâng lũy thừa $$3$$ cho cả phần hệ số (ví dụ $$(2x)^3 = 8x^3$$).
</div>
