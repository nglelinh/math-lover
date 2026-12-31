---
layout: post
title: "Phân tích đa thức thành nhân tử"
chapter: '27'
order: 5
lang: vi
categories:
- chapter27
lesson_type: required
excerpt: "Ba phương pháp cơ bản phân tích đa thức thành nhân tử: đặt nhân tử chung, dùng hằng đẳng thức và nhóm hạng tử."
---

Nếu phép nhân đa thức là "mở gói" một tích thành tổng, thì **phân tích đa thức thành nhân tử** là quá trình đi ngược lại: biến một tổng cồng kềnh thành tích của các đa thức đơn giản hơn. Giống như việc phân tích một số tự nhiên ra thừa số nguyên tố giúp tìm ước chung và rút gọn phân số, phân tích đa thức thành nhân tử là điều quan trọng để rút gọn phân thức đại số và giải phương trình bậc cao.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- sử dụng thành thạo $$3$$ phương pháp cơ bản: **đặt nhân tử chung**, **dùng hằng đẳng thức** và **nhóm hạng tử**;
- biết phối hợp nhiều phương pháp (kể cả tách hạng tử) cho tới khi các nhân tử không thể phân tích tiếp được nữa;
- vận dụng phân tích đa thức thành nhân tử để tính nhanh và giải phương trình tích.

</div>

## Bài toán mở đầu

Giả sử bạn cần giải phương trình $$x^3 - 4x = 0$$ hoặc tính nhanh giá trị của biểu thức $$37 \cdot 68 + 37 \cdot 32$$. Nếu giữ nguyên $$x^3 - 4x = 0$$, việc thử mò từng số rõ ràng có thể bỏ sót nghiệm. Nhưng khi viết lại thành tích $$x(x - 2)(x + 2) = 0$$, bài toán lập tức trở nên trong suốt: một tích bằng $$0$$ khi và chỉ khi có ít nhất một thừa số bằng $$0$$!

Tương tự, với một đa thức nhiều biến như $$x^2 - y^2 + 4x + 4$$, thoạt nhìn bốn hạng tử không hề có chung biến nào. Nhưng nếu biết cách "ghép nhóm" khéo léo, ta vẫn tách được nó thành tích gọn gàng.

**Câu hỏi:** Khi đứng trước một đa thức bất kỳ, ta nên thử phương pháp nào trước, phương pháp nào sau để không bị rối, và làm sao biết khi nào việc phân tích đã "triệt để"?

## Trực giác và Khám phá

Để hiểu bản chất hình học của việc phân tích thành nhân tử, hãy nghĩ đến những **miếng gạch đại số** có diện tích $$x^2$$ (hình vuông cạnh $$x$$), $$x$$ (hình chữ nhật $$x \times 1$$) và $$1$$ (hình vuông đơn vị $$1 \times 1$$).

- Một đa thức như $$x^2 + 5x + 6$$ giống như một đống gạch rời gồm $$1$$ viên $$x^2$$, $$5$$ thanh $$x$$ và $$6$$ viên nhỏ $$1$$.
- **Phân tích thành nhân tử** chính là trò chơi xếp toàn bộ các miếng gạch đó sao cho chúng **khít thành một hình chữ nhật lớn**! Khi xếp được, chiều dài và chiều rộng của hình chữ nhật đó chính là hai nhân tử $$(x + 2)$$ và $$(x + 3)$$.

Còn về chiến lược đại số, có một "thứ tự vàng" rất dễ nhớ:
1. Luôn nhìn xem tất cả các hạng tử có chung cái gì không (**đặt nhân tử chung**) — giống như gom phần lề chung ra ngoài trước.
2. Sau khi đặt nhân tử chung, nhìn xem biểu thức còn lại có khớp mẫu $$7$$ hằng đẳng thức không (**dùng hằng đẳng thức**).
3. Nếu vẫn có $$4$$ hạng tử (hoặc tam thức bậc hai $$ax^2 + bx + c$$), ta chia nhóm $$2+2$$ hoặc $$3+1$$ (**nhóm hạng tử**), hoặc tách hạng tử giữa để làm xuất hiện nhân tử chung mới.

Hãy chọn một đa thức bậc hai trong minh họa tương tác dưới đây để quan sát cách các miếng diện tích $$x^2$$, $$x$$ và $$1$$ ghép vừa khít thành một hình chữ nhật có hai cạnh là hai nhân tử:

{% include interactive-frame.html path="interactives/chapter27/factor-tiles.html" title="Minh hoạ: Phân tích đa thức thành nhân tử" description="Quan sát cách ghép các miếng đa thức thành hình chữ nhật để tìm hai nhân tử." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phân tích đa thức thành nhân tử).** **Phân tích đa thức thành nhân tử** (hay thừa số) là biến đổi đa thức đó thành một **tích** của những đa thức.
</div>

<div class="textbook-statement" markdown="1">
**Quy trình 3 phương pháp cơ bản (theo thứ tự ưu tiên):**
1. **Đặt nhân tử chung:** Tìm ước chung lớn nhất của các hệ số (nếu nguyên) và lũy thừa có số mũ nhỏ nhất của các biến có mặt ở **mọi** hạng tử, rồi áp dụng $$AB + AC = A(B + C)$$.
2. **Dùng hằng đẳng thức:** Nhận diện và áp dụng theo chiều ngược các hằng đẳng thức quen thuộc như $$A^2 - B^2$$, $$A^2 \pm 2AB + B^2$$, $$A^3 \pm B^3$$, $$(A \pm B)^3$$.
3. **Nhóm hạng tử (và tách hạng tử):** Chia các hạng tử thành từng nhóm (thường là $$2+2$$ hoặc $$3+1$$) sao cho mỗi nhóm phân tích được và xuất hiện **nhân tử chung mới** (hoặc dạng $$A^2 - B^2$$).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp nhất!**
1. **Dừng lại quá sớm (chưa phân tích triệt để):** Ví dụ phân tích $$6x^3 - 24x = 6x(x^2 - 4)$$ rồi dừng. Nhân tử $$x^2 - 4$$ vẫn tách tiếp được thành $$(x - 2)(x + 2)$$!
2. **Quên đổi dấu khi đặt dấu trừ trước ngoặc hoặc đổi chiều hiệu:** Khi nhóm $$x^2 - 2xy - 3x + 6y = (x^2 - 2xy) - (3x - 6y)$$, nhiều bạn viết nhầm thành $$-(3x + 6y)$$. Hãy nhớ dùng tính chất $$B - A = -(A - B)$$ khi cần làm xuất hiện nhân tử chung $$(A - B)$$.
3. **Đặt nhân tử chung bị thiếu số $$1$$:** $$5x^2 y + 5xy = 5xy(x + 1)$$, **không** phải $$5xy(x)$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Phối hợp đặt nhân tử chung và hằng đẳng thức).** Phân tích các đa thức sau thành nhân tử:
1. $$6x^3 - 24x$$;
2. $$2x^3 y - 4x^2 y^2 + 2xy^3$$.

**Lời giải.**
1. Bước 1: Đặt nhân tử chung $$6x$$; Bước 2: Dùng hiệu hai bình phương:
   $$6x^3 - 24x = 6x(x^2 - 4) = 6x(x - 2)(x + 2).$$
2. Bước 1: Đặt nhân tử chung $$2xy$$; Bước 2: Dùng bình phương của một hiệu:
   $$2x^3 y - 4x^2 y^2 + 2xy^3 = 2xy(x^2 - 2xy + y^2) = 2xy(x - y)^2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nhóm hạng tử kiểu $$2 + 2$$ và $$3 + 1$$).** Phân tích các đa thức sau thành nhân tử:
1. $$x^2 - xy + 3x - 3y$$;
2. $$x^2 - y^2 + 4x + 4$$.

**Lời giải.**
1. Nhóm $$2 + 2$$:
   $$x^2 - xy + 3x - 3y = (x^2 - xy) + (3x - 3y) = x(x - y) + 3(x - y) = (x - y)(x + 3).$$
2. Nhóm $$3 + 1$$ để tạo bình phương của một tổng rồi dùng hiệu hai bình phương:
   $$x^2 - y^2 + 4x + 4 = (x^2 + 4x + 4) - y^2 = (x + 2)^2 - y^2 = (x + 2 - y)(x + 2 + y).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tách hạng tử cho tam thức bậc hai).** Phân tích đa thức $$x^2 + 5x + 6$$ thành nhân tử.

**Lời giải.**
Ta tìm hai số có tổng bằng $$5$$ và tích bằng $$6$$: đó là $$2$$ và $$3$$. Ta tách $$5x = 2x + 3x$$ rồi nhóm $$2 + 2$$:

$$x^2 + 5x + 6 = x^2 + 2x + 3x + 6 = x(x + 2) + 3(x + 2) = (x + 2)(x + 3).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Ứng dụng giải phương trình tích).** Tìm $$x$$, biết: $$x^2(x - 3) - 4x + 12 = 0$$.

**Lời giải.**
Nhóm hai hạng tử cuối và đặt $$-4$$ làm nhân tử chung:

$$x^2(x - 3) - 4(x - 3) = 0 \iff (x - 3)(x^2 - 4) = 0 \iff (x - 3)(x - 2)(x + 2) = 0.$$

Một tích bằng $$0$$ khi ít nhất một nhân tử bằng $$0$$:
- $$x - 3 = 0 \iff x = 3$$;
- $$x - 2 = 0 \iff x = 2$$;
- $$x + 2 = 0 \iff x = -2$$.

Vậy $$x \in \{-2; 2; 3\}$$.
</div>

## Ứng dụng

- **Giải phương trình bậc cao:** Khi chưa có công thức nghiệm bậc 3 hay bậc 4, cách hiệu quả nhất để tìm nghiệm chính xác của một phương trình đa thức là phân tích vế trái thành tích các nhân tử bậc nhất.
- **Tính nhẩm và Kiểm tra tính chia hết trong số học:** Chẳng hạn muốn chứng minh $$n^3 - n$$ luôn chia hết cho $$6$$, ta phân tích ngay $$n^3 - n = n(n - 1)(n + 1)$$ — tích của $$3$$ số nguyên liên tiếp luôn chia hết cho $$6$$. Hoặc tính nhanh $$85^2 - 15^2 = (85 - 15)(85 + 15) = 70 \cdot 100 = 7\,000$$.
- **Tin học và Tối ưu hóa biểu thức (Compiler):** Các trình biên dịch (compiler) tự động tìm "nhân tử chung" trong code như biến đổi `a*x + a*y` thành `a*(x + y)` (gọi là *factoring* hay *common subexpression elimination*) để giảm số phép nhân dấu phẩy động, giúp chương trình chạy nhanh hơn và tiết kiệm năng lượng.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa ba kĩ thuật phân tích đa thức thành nhân tử]({{ site.baseurl }}/public/images/chapter27/ex_16_05_factor_poly.svg)

**Bài 1.** Phân tích các đa thức sau thành nhân tử:
a) $$12x^3 y^2 - 18x^2 y^3$$; $$\quad$$ b) $$3x(x - 2) + 5(2 - x)$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$6x^2 y^2 (2x - 3y)$$;
b) $$3x(x - 2) - 5(x - 2) = (x - 2)(3x - 5)$$.

</details>

**Bài 2.** Phân tích các đa thức sau thành nhân tử:
a) $$2x^2 - 50$$; $$\quad$$ b) $$x^3 + 2x^2 y + xy^2$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$2(x^2 - 25) = 2(x - 5)(x + 5)$$;
b) $$x(x^2 + 2xy + y^2) = x(x + y)^2$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Phân tích đa thức $$P = x^2 - 6x + 9 - 4y^2$$ thành nhân tử. Vì sao ở bài này ta nhóm $$3$$ hạng tử đầu với nhau chứ không nhóm $$x^2 - 4y^2$$ với $$-6x + 9$$?

<details markdown="1">
<summary>Đáp án</summary>

$$P = (x^2 - 6x + 9) - (2y)^2 = (x - 3)^2 - (2y)^2 = (x - 3 - 2y)(x - 3 + 2y).$$

Nếu nhóm $$(x^2 - 4y^2) - (6x - 9) = (x - 2y)(x + 2y) - 3(2x - 3)$$, hai nhóm không xuất hiện nhân tử chung nào nên không thể ghép tiếp thành tích.

</details>

**Bài 4.** Phân tích tam thức $$x^2 - 7x + 12$$ thành nhân tử bằng cách tách hạng tử giữa.

<details markdown="1">
<summary>Đáp án</summary>

Tìm hai số có tổng bằng $$-7$$ và tích bằng $$12$$: đó là $$-3$$ và $$-4$$.

$$x^2 - 7x + 12 = x^2 - 3x - 4x + 12 = x(x - 3) - 4(x - 3) = (x - 3)(x - 4).$$

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Tìm $$x$$, biết: $$x^3 - 2x^2 + x = 0$$.

<details markdown="1">
<summary>Đáp án</summary>

$$x(x^2 - 2x + 1) = 0 \iff x(x - 1)^2 = 0.$$

Suy ra $$x = 0$$ hoặc $$x - 1 = 0 \iff x = 1$$. Vậy $$x \in \{0; 1\}$$.

</details>

**Bài 6.** Chứng minh rằng với mọi số tự nhiên $$n$$, biểu thức $$A = (2n + 3)^2 - 9$$ luôn chia hết cho $$4$$.

<details markdown="1">
<summary>Đáp án</summary>

Áp dụng hiệu hai bình phương:

$$A = (2n + 3)^2 - 3^2 = (2n + 3 - 3)(2n + 3 + 3) = 2n(2n + 6) = 4n(n + 3).$$

Vì $$n(n + 3)$$ là số nguyên nên $$4n(n + 3)$$ luôn chia hết cho $$4$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Một bạn học sinh giải phương trình $$x(x - 5) = 2(x - 5)$$ bằng cách chia cả hai vế cho $$(x - 5)$$ để được $$x = 2$$. Lời giải này bị thiếu nghiệm nào, và cách giải đúng bằng phân tích đa thức thành nhân tử là gì?

<details markdown="1">
<summary>Đáp án</summary>

Bạn học sinh đã **mất nghiệm $$x = 5$$**, vì khi $$x = 5$$ thì $$x - 5 = 0$$ (không được phép chia hai vế cho $$0$$).
Cách giải đúng: chuyển vế rồi đặt nhân tử chung:

$$x(x - 5) - 2(x - 5) = 0 \iff (x - 5)(x - 2) = 0 \implies x \in \{2; 5\}.$$

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8.** Trong tập số nguyên, số $$x^2 + 1$$ không thể phân tích thành tích của hai đa thức bậc nhất có hệ số thực. Vậy còn đa thức bậc $$4$$ là $$x^4 + 4$$ thì sao — thoạt nhìn nó là tổng hai bình phương $$(x^2)^2 + 2^2$$, liệu nó có phân tích được thành tích của hai đa thức bậc hai có hệ số nguyên không? (Gợi ý: thử thêm và bớt cùng một hạng tử $$4x^2$$ để tạo dạng $$A^2 - B^2$$ — đây chính là **hằng đẳng thức Sophie Germain** nổi tiếng!)

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Phân tích thành nhân tử: $$5x^2 y - 10xy^2$$.

<details markdown="1">
<summary>Đáp án</summary>

$$5xy(x - 2y)$$.

</details>

**Bài tập 2 (Thông hiểu).** Phân tích thành nhân tử: $$x^2 - 2xy + y^2 - 9$$.

<details markdown="1">
<summary>Đáp án</summary>

$$(x^2 - 2xy + y^2) - 3^2 = (x - y)^2 - 3^2 = (x - y - 3)(x - y + 3)$$.

</details>

**Bài tập 3 (Vận dụng).** Tìm $$x$$ biết: $$x^3 - 4x = 0$$.

<details markdown="1">
<summary>Đáp án</summary>

Phân tích vế trái: $$x(x^2 - 4) = x(x - 2)(x + 2) = 0$$.
Suy ra $$x = 0$$, hoặc $$x = 2$$, hoặc $$x = -2$$. Vậy $$x \in \{0; 2; -2\}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Thứ tự ưu tiên phân tích:** **1. Đặt nhân tử chung** $$\to$$ **2. Dùng hằng đẳng thức** $$\to$$ **3. Nhóm hoặc tách hạng tử**.
- Luôn kiểm tra lại các nhân tử thu được ở bước cuối để chắc chắn không còn nhân tử nào phân tích tiếp được nữa (như $$x^2 - 4$$ tách tiếp thành $$(x - 2)(x + 2)$$).
- Khi giải phương trình, luôn chuyển hết sang một vế để phân tích thành tích $$A \cdot B = 0$$, tuyệt đối không chia hai vế cho biểu thức chứa biến nếu chưa xét trường hợp biểu thức đó bằng $$0$$.
</div>
