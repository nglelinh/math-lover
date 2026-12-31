---
layout: post
title: "Nhân và chia phân thức đại số"
chapter: '28'
order: 3
lang: vi
categories:
- chapter28
lesson_type: required
excerpt: "Quy tắc nhân, chia hai phân thức đại số, phân thức nghịch đảo và rút gọn biểu thức hữu tỉ tổng hợp."
---

Khác với phép cộng trừ phải quy đồng vất vả, phép **nhân** và **chia** phân thức lại gọn hơn nhiều: nhân tử với tử, mẫu với mẫu, rồi chém bỏ các nhân tử chung ở trên tử và dưới mẫu trước khi nhân bung ra!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện phép nhân hai phân thức đại số và vận dụng tính chất giao hoán, kết hợp, phân phối;
- tìm **phân thức nghịch đảo** và thực hiện phép chia phân thức (kèm đầy đủ điều kiện xác định);
- rút gọn các biểu thức hữu tỉ phối hợp nhiều phép toán (cộng, trừ, nhân, chia).

</div>

## Bài toán mở đầu

Một mảnh vườn hình chữ nhật có diện tích được biểu diễn bởi phân thức $$S = \dfrac{x^2 - 9}{x + 2}\text{ (m}^2\text{)}$$ và chiều dài là $$d = \dfrac{x + 3}{x^2 - 4}\text{ (m)}$$ (với $$x > 3$$).

Để đặt mua lưới rào cho hai cạnh còn lại, bác nông dân cần biết chiều rộng $$r$$ của mảnh vườn bằng công thức $$r = S : d$$, tức là:

$$r = \dfrac{x^2 - 9}{x + 2} : \dfrac{x + 3}{x^2 - 4}.$$

Thoạt nhìn, phép chia hai phân thức bậc hai này có vẻ phức tạp. Thế nhưng nếu biết cách "lật ngược" phân thức chia và phân tích thành nhân tử, kết quả cuối cùng lại đơn giản đến bất ngờ — thậm chí không còn chứa mẫu số nữa!

**Câu hỏi:** Phép nhân và phép chia phân thức đại số hoạt động theo quy tắc nào, tại sao ta nên phân tích thành nhân tử *trước* khi nhân bung các đa thức, và phép chia làm phát sinh thêm điều kiện xác định gì?

## Trực giác và Khám phá

Nếu phép cộng trừ giống như việc gộp hai đoạn thẳng phải đo bằng **cùng một đơn vị thước** (nên cần quy đồng mẫu), thì phép nhân lại giống như **phóng đại hoặc thu nhỏ** theo hai chiều độc lập: chiều ngang nhân với chiều ngang (tử nhân tử), chiều dọc nhân với chiều dọc (mẫu nhân mẫu). Vì vậy phép nhân phân thức hoàn toàn **không cần quy đồng mẫu thức**.

Còn phép chia thì sao? Chia cho $$\dfrac{3}{4}$$ nghĩa là hỏi "có bao nhiêu phần $$\dfrac{3}{4}$$", điều này tương đương với nhân cho $$\dfrac{4}{3}$$. Với phân thức cũng vậy: nếu ta nhân cả tử số bị chia và mẫu số chia cho $$\dfrac{D}{C}$$, mẫu chia $$\dfrac{C}{D} \cdot \dfrac{D}{C}$$ sẽ triệt tiêu thành $$1$$:

$$\dfrac{A}{B} : \dfrac{C}{D} = \dfrac{\dfrac{A}{B} \cdot \dfrac{D}{C}}{\dfrac{C}{D} \cdot \dfrac{D}{C}} = \dfrac{A}{B} \cdot \dfrac{D}{C}.$$

Một bí quyết cực kỳ quan trọng khi làm phép nhân là **"rút gọn chéo trước, nhân bung sau"**. Nếu bạn nhân bung $$(x^2 - 9)(x^2 - 4)$$ ra đa thức bậc $$4$$ rồi mới chia thì rất dễ nhầm lẫn. Ngược lại, nếu tách thành $$(x - 3)(x + 3)(x - 2)(x + 2)$$ ngay từ đầu, những nhân tử giống nhau ở tử và mẫu sẽ tự triệt tiêu nhau ngay lập tức.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phân thức nghịch đảo).** Hai phân thức gọi là **nghịch đảo** của nhau nếu tích của chúng bằng $$1$$. Với $$\dfrac{C}{D}$$ khác $$0$$ (tức cả $$C$$ và $$D$$ đều khác đa thức không), phân thức $$\dfrac{D}{C}$$ là **phân thức nghịch đảo** của $$\dfrac{C}{D}$$:

$$\dfrac{C}{D} \cdot \dfrac{D}{C} = 1.$$
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Nhân và chia phân thức).**
- **Phép nhân:** Muốn nhân hai phân thức, ta nhân các tử thức với nhau, các mẫu thức với nhau:

  $$\dfrac{A}{B} \cdot \dfrac{C}{D} = \dfrac{A \cdot C}{B \cdot D} \qquad (B \neq 0,\; D \neq 0).$$

- **Phép chia:** Muốn chia phân thức $$\dfrac{A}{B}$$ cho phân thức $$\dfrac{C}{D}$$ khác $$0$$, ta nhân $$\dfrac{A}{B}$$ với **phân thức nghịch đảo** $$\dfrac{D}{C}$$:

  $$\dfrac{A}{B} : \dfrac{C}{D} = \dfrac{A}{B} \cdot \dfrac{D}{C} = \dfrac{A \cdot D}{B \cdot C} \qquad (B \neq 0,\; D \neq 0,\; C \neq 0).$$
</div>

<div class="textbook-statement" markdown="1">
**Tính chất (Tính chất của phép nhân và thứ tự phép tính).**
- Phép nhân phân thức có đầy đủ các tính chất: **giao hoán**, **kết hợp**, **phân phối** đối với phép cộng ($$\dfrac{A}{B}\left(\dfrac{C}{D} + \dfrac{E}{F}\right) = \dfrac{A}{B}\cdot\dfrac{C}{D} + \dfrac{A}{B}\cdot\dfrac{E}{F}$$).
- Trong biểu thức hữu tỉ không có dấu ngoặc: thực hiện phép nhân, chia trước; cộng, trừ sau. Nếu chỉ có nhân và chia, thực hiện **từ trái sang phải**.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp cần tránh.**
1. **Quên điều kiện của tử thức phân thức chia:** Trong phép chia $$\dfrac{A}{B} : \dfrac{C}{D}$$, nhiều bạn chỉ đặt điều kiện $$B \neq 0$$ và $$D \neq 0$$ mà quên mất $$C \neq 0$$. Nếu $$C = 0$$, ta đang chia cho số $$0$$!
2. **Sai thứ tự khi có phép chia liên tiếp:** Biểu thức $$P : Q \cdot R$$ phải tính từ trái sang phải là $$(P : Q) \cdot R = P \cdot \dfrac{1}{Q} \cdot R$$, **tuyệt đối không** nhóm thành $$P : (Q \cdot R)$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Chia phân thức bằng cách phân tích nhân tử).** Tính: $$\dfrac{x^2 - 4}{x + 1} : \dfrac{x - 2}{x^2 - 1}$$ (với $$x \neq \pm 1, x \neq 2$$).

*Lời giải.*
Đổi phép chia thành nhân với phân thức nghịch đảo $$\dfrac{x^2 - 1}{x - 2}$$, rồi phân tích các đa thức thành nhân tử trước khi rút gọn:

$$\dfrac{x^2 - 4}{x + 1} \cdot \dfrac{x^2 - 1}{x - 2} = \dfrac{(x - 2)(x + 2)}{x + 1} \cdot \dfrac{(x - 1)(x + 1)}{x - 2} = (x + 2)(x - 1) = x^2 + x - 2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nhân phân thức dùng hằng đẳng thức bậc ba).** Rút gọn:

$$M = \dfrac{x^3 - 8}{x^2 - 4} \cdot \dfrac{x + 2}{x^2 + 2x + 4} \qquad (x \neq \pm 2).$$

*Lời giải.*
Áp dụng hằng đẳng thức hiệu hai lập phương $$x^3 - 8 = (x - 2)(x^2 + 2x + 4)$$ và hiệu hai bình phương $$x^2 - 4 = (x - 2)(x + 2)$$:

$$M = \dfrac{(x - 2)(x^2 + 2x + 4)}{(x - 2)(x + 2)} \cdot \dfrac{x + 2}{x^2 + 2x + 4} = 1.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Phép chia liên tiếp từ trái sang phải).** Tính:

$$N = \dfrac{x + 1}{x + 2} : \dfrac{x + 2}{x + 3} : \dfrac{x + 3}{x + 1} \qquad (x \notin \{-1; -2; -3\}).$$

*Lời giải.*
Thực hiện lần lượt từ trái sang phải (mỗi phép chia đều đổi thành nhân nghịch đảo):

$$N = \dfrac{x + 1}{x + 2} \cdot \dfrac{x + 3}{x + 2} \cdot \dfrac{x + 1}{x + 3} = \dfrac{(x + 1) \cdot (x + 3) \cdot (x + 1)}{(x + 2) \cdot (x + 2) \cdot (x + 3)} = \dfrac{(x + 1)^2}{(x + 2)^2}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Rút gọn biểu thức hữu tỉ tổng hợp).** Rút gọn biểu thức:

$$B = \left(\dfrac{x}{x - 2} + \dfrac{2}{x + 2}\right) : \dfrac{x^2 + 4x - 4}{x^2 - 2x}$$

(với $$x \neq 0, x \neq \pm 2$$ và $$x^2 + 4x - 4 \neq 0$$).

*Lời giải.*
- **Bước 1 (Tính trong ngoặc):** Quy đồng với $$\text{MTC} = (x - 2)(x + 2)$$:

  $$\dfrac{x}{x - 2} + \dfrac{2}{x + 2} = \dfrac{x(x + 2) + 2(x - 2)}{(x - 2)(x + 2)} = \dfrac{x^2 + 2x + 2x - 4}{(x - 2)(x + 2)} = \dfrac{x^2 + 4x - 4}{(x - 2)(x + 2)}.$$

- **Bước 2 (Thực hiện phép chia):** Nhân với nghịch đảo và phân tích $$x^2 - 2x = x(x - 2)$$:

  $$B = \dfrac{x^2 + 4x - 4}{(x - 2)(x + 2)} \cdot \dfrac{x(x - 2)}{x^2 + 4x - 4} = \dfrac{x}{x + 2}.$$
</div>

## Ứng dụng

1. **Giải bài toán mảnh vườn hình chữ nhật ở phần mở đầu.** Chiều rộng $$r$$ của mảnh vườn là:

   $$r = \dfrac{x^2 - 9}{x + 2} : \dfrac{x + 3}{x^2 - 4} = \dfrac{(x - 3)(x + 3)}{x + 2} \cdot \dfrac{(x - 2)(x + 2)}{x + 3} = (x - 3)(x - 2)\text{ (m)}.$$

   Kiểm tra lại bằng một giá trị cụ thể, ví dụ $$x = 5$$: diện tích là $$\dfrac{25 - 9}{7} = \dfrac{16}{7}\text{ m}^2$$, chiều dài là $$\dfrac{8}{21}\text{ m}$$, còn chiều rộng theo công thức rút gọn là $$(5 - 3)(5 - 2) = 6\text{ m}$$. Thử nhân lại: $$6 \cdot \dfrac{8}{21} = \dfrac{48}{21} = \dfrac{16}{7}\text{ m}^2$$ — hoàn toàn chính xác!

2. **So sánh tỉ số năng suất hai máy.** Một máy cũ hoàn thành lô hàng trong $$x + 2$$ giờ (năng suất $$\dfrac{1}{x + 2}$$ lô/giờ), còn máy mới chỉ mất $$x$$ giờ (năng suất $$\dfrac{1}{x}$$ lô/giờ, $$x > 0$$). Tỉ số năng suất giữa máy mới và máy cũ là:

   $$\dfrac{1}{x} : \dfrac{1}{x + 2} = \dfrac{1}{x} \cdot \dfrac{x + 2}{1} = \dfrac{x + 2}{x} = 1 + \dfrac{2}{x}.$$

   Chẳng hạn với $$x = 4$$ giờ, máy mới nhanh gấp $$1 + \dfrac{2}{4} = 1{,}5$$ lần máy cũ.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa nhân và chia phân thức bằng phân tích nhân tử]({{ site.baseurl }}/public/images/chapter28/ex_17_03_rat_mul_div.svg)

1. Thực hiện phép nhân: $$\dfrac{x^2 - 9}{2x + 4} \cdot \dfrac{x + 2}{x - 3}$$ ($$x \neq -2, x \neq 3$$).
2. Thực hiện phép chia: $$\dfrac{5x - 10}{x^2 + 4x + 4} : \dfrac{x - 2}{x + 2}$$ ($$x \neq \pm 2$$).

<details markdown="1">
<summary>Đáp án</summary>

1. $$\dfrac{(x - 3)(x + 3)}{2(x + 2)} \cdot \dfrac{x + 2}{x - 3} = \dfrac{x + 3}{2}$$.
2. $$\dfrac{5(x - 2)}{(x + 2)^2} \cdot \dfrac{x + 2}{x - 2} = \dfrac{5}{x + 2}$$.

</details>

### Bậc 2: Hiểu khái niệm

1. Tìm phân thức nghịch đảo của các phân thức sau: $$\dfrac{2x - 1}{x + 3}$$; $$\quad x - 5$$ (với $$x \neq 5$$); $$\quad \dfrac{1}{x^2 + 1}$$.
2. Tìm điều kiện xác định của biểu thức $$K = \dfrac{x + 1}{x - 2} : \dfrac{x - 3}{x + 4}$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Phân thức nghịch đảo lần lượt là: $$\dfrac{x + 3}{2x - 1}$$ ($$x \neq \dfrac{1}{2}, -3$$); $$\quad \dfrac{1}{x - 5}$$; $$\quad x^2 + 1$$.
2. Cần tất cả các mẫu thức khác $$0$$ và tử thức của phân thức chia khác $$0$$: $$x - 2 \neq 0$$, $$x + 4 \neq 0$$ và $$x - 3 \neq 0$$, tức là $$x \notin \{2; -4; 3\}$$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Chứng minh rằng giá trị của biểu thức sau không phụ thuộc vào biến $$x$$ (với ĐKXĐ được thỏa mãn):

   $$P = \left(\dfrac{x}{x + 1} + \dfrac{1}{x - 1}\right) : \dfrac{x^2 + 1}{x^2 - 1}.$$

2. Tìm đa thức $$M$$ thỏa mãn đẳng thức: $$\dfrac{x^2 - 16}{x + 1} \cdot M = \dfrac{x - 4}{x^2 + 2x + 1}$$ ($$x \neq -1, x \neq -4$$).

<details markdown="1">
<summary>Đáp án</summary>

1. Với $$x \neq \pm 1$$:

   $$\dfrac{x}{x + 1} + \dfrac{1}{x - 1} = \dfrac{x(x - 1) + (x + 1)}{(x + 1)(x - 1)} = \dfrac{x^2 + 1}{x^2 - 1}.$$

   Suy ra $$P = \dfrac{x^2 + 1}{x^2 - 1} : \dfrac{x^2 + 1}{x^2 - 1} = 1$$, không phụ thuộc vào $$x$$.
2. Chia hai vế cho $$\dfrac{x^2 - 16}{x + 1}$$:

   $$M = \dfrac{x - 4}{(x + 1)^2} : \dfrac{(x - 4)(x + 4)}{x + 1} = \dfrac{x - 4}{(x + 1)^2} \cdot \dfrac{x + 1}{(x - 4)(x + 4)} = \dfrac{1}{(x + 1)(x + 4)}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Bạn Khoa tính biểu thức $$T = \dfrac{x}{x + 1} : \dfrac{x}{x + 2} \cdot \dfrac{x + 2}{x + 1}$$ bằng cách nhân hai phân thức sau trước: $$\dfrac{x}{x + 2} \cdot \dfrac{x + 2}{x + 1} = \dfrac{x}{x + 1}$$, rồi lấy phân thức đầu chia cho kết quả đó để ra $$1$$. Bạn Khoa làm đúng hay sai? Nếu sai, hãy tính lại kết quả đúng.
2. Cho biểu thức $$E = \dfrac{x^2 - 1}{x} \cdot \dfrac{x^2}{x + 1}$$. Có thể dùng tính chất phân phối của phép nhân đối với phép cộng để tính nhanh $$\dfrac{x^2 - 1}{x} \cdot \left(\dfrac{x}{x - 1} + \dfrac{x}{x + 1}\right)$$ mà không cần quy đồng trong ngoặc trước không?

<details markdown="1">
<summary>Đáp án</summary>

1. Bạn Khoa làm **sai** thứ tự thực hiện phép tính (phép chia và phép nhân cùng bậc ưu tiên phải tính từ trái sang phải). Kết quả đúng là:

   $$T = \left(\dfrac{x}{x + 1} \cdot \dfrac{x + 2}{x}\right) \cdot \dfrac{x + 2}{x + 1} = \dfrac{x + 2}{x + 1} \cdot \dfrac{x + 2}{x + 1} = \dfrac{(x + 2)^2}{(x + 1)^2}.$$

2. Có! Nhân phân phối vào trong ngoặc giúp rút gọn ngay lập tức mà không cần quy đồng:

   $$\dfrac{(x - 1)(x + 1)}{x} \cdot \dfrac{x}{x - 1} + \dfrac{(x - 1)(x + 1)}{x} \cdot \dfrac{x}{x + 1} = (x + 1) + (x - 1) = 2x \quad (x \neq 0, x \neq \pm 1).$$

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu ta định nghĩa lũy thừa bậc $$n$$ ($$n \in \mathbb{N}^*$$) của phân thức $$\dfrac{A}{B}$$ là $$\left(\dfrac{A}{B}\right)^n = \dfrac{A^n}{B^n}$$, thì tích rút gọn của dãy $$\left(1 - \dfrac{1}{2^2}\right)\left(1 - \dfrac{1}{3^2}\right)\cdots\left(1 - \dfrac{1}{n^2}\right)$$ có mối liên hệ gì với phép nhân phân thức $$\dfrac{k^2 - 1}{k^2} = \dfrac{k - 1}{k} \cdot \dfrac{k + 1}{k}$$?
2. Hãy tự đặt một bài toán thực tế (về chuyển động, hình học hoặc pha chế) mà lời giải bắt buộc phải dùng phép chia hai phân thức đại số.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính tích: $$\dfrac{3x}{x + 2} \cdot \dfrac{x^2 - 4}{6x^2}$$ ($$x \neq 0, x \neq -2$$).

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{3x \cdot (x - 2)(x + 2)}{(x + 2) \cdot 6x^2} = \dfrac{x - 2}{2x}$$.

</details>

**Bài tập 2 (Thông hiểu).** Thực hiện phép chia: $$\dfrac{x^2 + 4x + 4}{3x - 3} : \dfrac{x + 2}{x - 1}$$ ($$x \neq 1, x \neq -2$$).

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{(x + 2)^2}{3(x - 1)} \cdot \dfrac{x - 1}{x + 2} = \dfrac{x + 2}{3}$$.

</details>

**Bài tập 3 (Vận dụng).** Rút gọn biểu thức: $$A = \left(\dfrac{1}{x - 1} - \dfrac{1}{x + 1}\right) \cdot \dfrac{x^2 - 1}{2}$$ ($$x \neq \pm 1$$).

<details markdown="1">
<summary>Đáp án</summary>

Trong ngoặc: $$\dfrac{(x + 1) - (x - 1)}{(x - 1)(x + 1)} = \dfrac{2}{x^2 - 1}$$.
Nhân với $$\dfrac{x^2 - 1}{2}$$: $$A = \dfrac{2}{x^2 - 1} \cdot \dfrac{x^2 - 1}{2} = 1$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Phép nhân:** $$\dfrac{A}{B} \cdot \dfrac{C}{D} = \dfrac{A \cdot C}{B \cdot D}$$ ($$B, D \neq 0$$).
- **Phép chia:** Chia cho $$\dfrac{C}{D}$$ là nhân với **phân thức nghịch đảo** $$\dfrac{D}{C}$$ (điều kiện thêm $$C \neq 0$$).
- Luôn **phân tích thành nhân tử** để rút gọn trước khi nhân bung các đa thức.
- Khi rút gọn biểu thức hữu tỉ có nhiều phép toán, thực hiện trong ngoặc trước, nhân chia trước cộng trừ sau, và tính từ trái sang phải nếu chỉ có nhân và chia.
</div>
