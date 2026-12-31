---
layout: post
title: "Bội và ước của một số nguyên"
chapter: '13'
order: 4
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Mở rộng khái niệm chia hết, bội và ước sang tập hợp số nguyên Z."
---

Ở chương trước, tập các ước của $$6$$ trong $$\mathbb{N}$$ là $$\{1; 2; 3; 6\}$$. Nhưng khi sang tập số nguyên $$\mathbb{Z}$$, vì $$6 = (-2) \cdot (-3)$$ nên $$-1, -2, -3, -6$$ cũng là ước của $$6$$. Việc mở rộng bội và ước sang tập số nguyên $$\mathbb{Z}$$ giúp ta giải trọn vẹn nhiều bài toán tìm $$x \in \mathbb{Z}$$ mà tập số tự nhiên bị bỏ sót nghiệm.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết được quan hệ chia hết, khái niệm bội và ước trong tập hợp số nguyên $$\mathbb{Z}$$;
- liệt kê đầy đủ các ước nguyên (cả âm và dương) và các bội của một số nguyên;
- vận dụng tính chất chia hết trong $$\mathbb{Z}$$ để giải bài toán tìm số nguyên $$x$$ hoặc $$n$$.

</div>

## Bài toán mở đầu

Một câu lạc bộ STEM có $$12$$ chiếc huy hiệu kỉ niệm và muốn chia đều vào các túi quà sao cho số lượng túi là một số nguyên, đồng thời muốn tìm tất cả các số nguyên $$x$$ để biểu thức $$\dfrac{12}{x - 2}$$ nhận giá trị nguyên. Nếu chỉ tìm trong tập số tự nhiên, học sinh thường chỉ thử $$x - 2 \in \{1; 2; 3; 4; 6; 12\}$$ và thu được $$x \in \{3; 4; 5; 6; 8; 14\}$$. Thế nhưng khi thay $$x = 1$$ hoặc $$x = -4$$, ta có $$12 : (1 - 2) = -12$$ và $$12 : (-4 - 2) = -2$$ — đều là các phép chia hết!

**Câu hỏi:** Khi mở rộng từ tập số tự nhiên $$\mathbb{N}$$ sang tập số nguyên $$\mathbb{Z}$$, tập hợp các ước và các bội của một số thay đổi như thế nào, và làm sao để không bao giờ bỏ sót nghiệm âm?

## Trực giác và Khám phá

Trong $$\mathbb{Z}$$, phép chia hết $$a \;\vdots\; b$$ chỉ đòi hỏi tồn tại một **số nguyên** $$q$$ sao cho $$a = b \cdot q$$. Điều kì diệu của dấu âm là chúng luôn đi thành cặp: nếu $$6 = 2 \cdot 3$$ thì lập tức ta cũng có $$6 = (-2) \cdot (-3)$$. Nói cách khác, **mỗi ước dương $$d$$ của $$a$$ luôn có một "người anh em song sinh" là $$-d$$ cũng là ước của $$a$$**.

Nhờ tính đối xứng hoàn hảo này, để tìm mọi ước nguyên của một số $$a \ne 0$$, ta chỉ cần:
1. Tìm các ước tự nhiên (dương) của phần số tự nhiên của $$a$$ (như ở Chương 1).
2. Thêm dấu "$$-$$" vào mỗi ước dương vừa tìm được để có đầy đủ tập ước nguyên.

Tương tự, với bài toán tìm số nguyên $$n$$ để biểu thức $$(n + 5)$$ chia hết cho $$(n + 1)$$, trực giác rất giống việc chia kẹo: ta tách $$n + 5 = (n + 1) + 4$$. Phần $$(n + 1)$$ chắc chắn chia hết cho chính nó, nên toàn bộ biểu thức chia hết cho $$(n + 1)$$ khi và chỉ khi phần "dư" $$4$$ cũng chia hết cho $$(n + 1)$$!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chia hết, bội và ước trong $$\mathbb{Z}$$).** Cho $$a, b \in \mathbb{Z}$$ với $$b \ne 0$$. Ta nói $$a$$ **chia hết** cho $$b$$ (kí hiệu $$a \;\vdots\; b$$) nếu tồn tại số nguyên $$q$$ sao cho:
$$a = b \cdot q.$$
Khi đó, $$a$$ gọi là **bội** của $$b$$, còn $$b$$ gọi là **ước** của $$a$$. Tập hợp các ước của $$a$$ kí hiệu là $$\operatorname{Ư}(a)$$, tập hợp các bội của $$b$$ kí hiệu là $$\operatorname{B}(b)$$.
</div>

<div class="textbook-statement" markdown="1">
**Tính chất đối xứng và các trường hợp đặc biệt.**
- Nếu $$d$$ là một ước nguyên dương của $$a$$ thì $$-d$$ cũng là ước của $$a$$. Do đó $$\operatorname{Ư}(a) = \operatorname{Ư}(-a)$$.
- Số $$0$$ là bội của mọi số nguyên khác $$0$$ (vì $$0 = b \cdot 0$$), nhưng số $$0$$ **không** là ước của bất kì số nguyên nào (vì không thể chia cho $$0$$).
- Số $$1$$ và $$-1$$ là ước của mọi số nguyên.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Tính chất chia hết trong $$\mathbb{Z}$$).** Cho $$a, b, c \in \mathbb{Z}$$ ($$b, c \ne 0$$):
1. **Tính bắc cầu:** Nếu $$a \;\vdots\; b$$ và $$b \;\vdots\; c$$ thì $$a \;\vdots\; c$$.
2. **Chia hết của tích:** Nếu $$a \;\vdots\; b$$ thì $$a \cdot k \;\vdots\; b$$ với mọi $$k \in \mathbb{Z}$$.
3. **Chia hết của tổng, hiệu:** Nếu $$a \;\vdots\; c$$ và $$b \;\vdots\; c$$ thì $$(a + b) \;\vdots\; c$$ và $$(a - b) \;\vdots\; c$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Quên các ước âm:** Khi đề bài yêu cầu tìm ước của $$6$$ trong $$\mathbb{Z}$$ hoặc tìm $$x \in \mathbb{Z}$$ sao cho $$6 \;\vdots\; x$$, rất nhiều bạn chỉ liệt kê $$\{1; 2; 3; 6\}$$ mà bỏ sót $$\{-6; -3; -2; -1\}$$.
2. **Nhầm lẫn vai trò của số $$0$$:** Viết $$0 \;\vdots\; 5$$ là **đúng** (thương bằng $$0$$), nhưng viết $$5 \;\vdots\; 0$$ là **sai** (không chia được cho $$0$$).
3. **Quên điều kiện mẫu khác $$0$$:** Khi xét $$a \;\vdots\; (x - 2)$$, phải nhớ $$x - 2 \ne 0$$ (tức $$x \ne 2$$); may mắn là $$0$$ không bao giờ nằm trong tập ước của $$a \ne 0$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Liệt kê ước và bội trong $$\mathbb{Z}$$).**
1. Tìm tập hợp tất cả các ước nguyên của $$6$$ và của $$-9$$.
2. Viết $$5$$ bội của $$-4$$ và tìm tất cả các bội của $$-5$$ lớn hơn $$-16$$ và nhỏ hơn $$16$$.

**Lời giải.**
1. Các ước dương của $$6$$ là $$1; 2; 3; 6$$. Thêm các số đối, ta được:
   $$\operatorname{Ư}(6) = \{-6; -3; -2; -1; 1; 2; 3; 6\}.$$
   Tương tự, $$\operatorname{Ư}(-9) = \operatorname{Ư}(9) = \{-9; -3; -1; 1; 3; 9\}$$.
2. Nhân $$-4$$ với các số nguyên $$0; 1; -1; 2; -2; \ldots$$, ta có năm bội của $$-4$$ là $$0; -4; 4; -8; 8$$.
   Các bội của $$-5$$ nằm giữa $$-16$$ và $$16$$ là: $$-15; -10; -5; 0; 5; 10; 15$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tìm $$x \in \mathbb{Z}$$ dạng cơ bản).**
1. Tìm số nguyên $$x$$ biết $$(x + 1)$$ là ước của $$5$$.
2. Tìm số nguyên $$x$$ biết $$12 \;\vdots\; (2x - 1)$$.

**Lời giải.**
1. Tập các ước nguyên của $$5$$ là $$\operatorname{Ư}(5) = \{-5; -1; 1; 5\}$$. Ta lần lượt giải từng trường hợp:
   - $$x + 1 = -5 \implies x = -6$$
   - $$x + 1 = -1 \implies x = -2$$
   - $$x + 1 = 1 \implies x = 0$$
   - $$x + 1 = 5 \implies x = 4$$
   Vậy $$x \in \{-6; -2; 0; 4\}$$.
2. Vì $$2x - 1$$ là số nguyên lẻ (do $$2x$$ chẵn nên $$2x - 1$$ luôn lẻ), nên $$2x - 1$$ chỉ có thể nhận các **ước lẻ** của $$12$$.
   Tập các ước của $$12$$ là $$\{\pm 1; \pm 2; \pm 3; \pm 4; \pm 6; \pm 12\}$$, trong đó các ước lẻ là $$\{-3; -1; 1; 3\}$$.
   - $$2x - 1 = -3 \implies 2x = -2 \implies x = -1$$
   - $$2x - 1 = -1 \implies 2x = 0 \implies x = 0$$
   - $$2x - 1 = 1 \implies 2x = 2 \implies x = 1$$
   - $$2x - 1 = 3 \implies 2x = 4 \implies x = 2$$
   Vậy $$x \in \{-1; 0; 1; 2\}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Kĩ thuật tách hằng số).** Tìm các số nguyên $$n$$ sao cho $$(2n + 7) \;\vdots\; (n + 1)$$.

**Lời giải.**
Ta tách tử theo bội của $$n + 1$$:
$$2n + 7 = 2(n + 1) + 5.$$
Vì $$2(n + 1) \;\vdots\; (n + 1)$$ với mọi $$n \ne -1$$, theo tính chất chia hết của tổng, để $$(2n + 7) \;\vdots\; (n + 1)$$ thì $$5 \;\vdots\; (n + 1)$$, tức là $$n + 1 \in \operatorname{Ư}(5) = \{-5; -1; 1; 5\}$$.

Lập bảng giá trị:

| $$n + 1$$ | $$-5$$ | $$-1$$ | $$1$$ | $$5$$ |
| :--- | :---: | :---: | :---: | :---: |
| $$n$$ | $$-6$$ | $$-2$$ | $$0$$ | $$4$$ |

Thử lại với $$n = -6$$: $$(2(-6) + 7) : (-6 + 1) = (-5) : (-5) = 1$$ (đúng). Tương tự cả bốn giá trị đều thỏa mãn.
Vậy $$n \in \{-6; -2; 0; 4\}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Vận dụng tính chất chia hết của tổng, hiệu).** Cho hai số nguyên $$a$$ và $$b$$. Biết $$a$$ chia cho $$5$$ dư $$2$$ và $$b$$ chia cho $$5$$ dư $$3$$. Chứng tỏ rằng $$(a + b) \;\vdots\; 5$$.

**Lời giải.**
Vì $$a$$ chia $$5$$ dư $$2$$ nên $$(a - 2) \;\vdots\; 5$$; tương tự $$b$$ chia $$5$$ dư $$3$$ nên $$(b - 3) \;\vdots\; 5$$.
Áp dụng tính chất chia hết của tổng:
$$\big[(a - 2) + (b - 3)\big] \;\vdots\; 5 \implies (a + b - 5) \;\vdots\; 5.$$
Vì $$5 \;\vdots\; 5$$, suy ra $$(a + b) \;\vdots\; 5$$.
</div>

## Ứng dụng

Quan hệ bội và ước trong $$\mathbb{Z}$$ là nền tảng của số học mô-đun (đồng dư) trong nhiều lĩnh vực:

- **Lịch và Chu kì thời gian:** Một tuần có $$7$$ ngày. Hai ngày cách nhau một số ngày là **bội của $$7$$** (kể cả tiến tới $$+7, +14$$ hay lùi về $$-7, -14$$ ngày trước) luôn rơi vào cùng một thứ trong tuần.
- **Tin học và Mật mã học:** Phép toán chia lấy dư (`%`) với số nguyên âm trong các ngôn ngữ lập trình và thuật toán mã hóa RSA dựa trực tiếp trên tính chất chia hết trong $$\mathbb{Z}$$.
- **Sắp xếp và Chia nhóm:** Khi cần chia đều một lượng hàng hóa hoặc điều chỉnh các bước nhảy trên trục số sao cho đi qua đúng điểm gốc $$0$$, bước nhảy phải là ước của vị trí ban đầu.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa ước và bội trong tập số nguyên Z]({{ site.baseurl }}/public/images/chapter13/ex_02_04_int_divisors.svg)

**Bài 1.** Tìm tập hợp tất cả các ước nguyên của:
a) $$10$$
b) $$-15$$

<details markdown="1">
<summary>Đáp án</summary>

a) $$\operatorname{Ư}(10) = \{-10; -5; -2; -1; 1; 2; 5; 10\}$$.
b) $$\operatorname{Ư}(-15) = \{-15; -5; -3; -1; 1; 3; 5; 15\}$$.

</details>

**Bài 2.** Tìm tất cả các số nguyên $$x$$ là bội của $$-6$$ và thỏa mãn $$-18 \le x < 18$$.

<details markdown="1">
<summary>Đáp án</summary>

$$x \in \{-18; -12; -6; 0; 6; 12\}$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Tìm các số nguyên $$x$$, biết:
a) $$-8 \;\vdots\; x$$ và $$x < 0$$
b) $$(x - 3) \in \operatorname{Ư}(7)$$

<details markdown="1">
<summary>Đáp án</summary>

a) Các ước âm của $$-8$$ là $$x \in \{-8; -4; -2; -1\}$$.
b) $$x - 3 \in \{-7; -1; 1; 7\} \implies x \in \{-4; 2; 4; 10\}$$.

</details>

**Bài 4.** Không tính kết quả của tổng hay hiệu, hãy xét xem biểu thức sau có chia hết cho $$7$$ không:
a) $$49 - 21 + (-14)$$
b) $$(-35) + 70 - 15$$

<details markdown="1">
<summary>Đáp án</summary>

a) Vì $$49 \;\vdots\; 7$$, $$21 \;\vdots\; 7$$ và $$-14 \;\vdots\; 7$$ nên $$(49 - 21 - 14) \;\vdots\; 7$$.
b) Vì $$-35 \;\vdots\; 7$$, $$70 \;\vdots\; 7$$ nhưng $$15$$ không chia hết cho $$7$$, nên $$(-35 + 70 - 15)$$ **không** chia hết cho $$7$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Tìm các số nguyên $$n$$ sao cho $$(3n + 10) \;\vdots\; (n + 2)$$.

<details markdown="1">
<summary>Đáp án</summary>

Ta viết $$3n + 10 = 3(n + 2) + 4$$. Để $$(3n + 10) \;\vdots\; (n + 2)$$ thì $$4 \;\vdots\; (n + 2)$$, tức $$n + 2 \in \{-4; -2; -1; 1; 2; 4\}$$.
Suy ra $$n \in \{-6; -4; -3; -1; 0; 2\}$$.

</details>

**Bài 6.** Chứng tỏ rằng nếu $$a \;\vdots\; b$$ và $$b \;\vdots\; a$$ (với $$a, b \in \mathbb{Z}$$ khác $$0$$) thì $$a = b$$ hoặc $$a = -b$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$a \;\vdots\; b$$ nên $$a = b \cdot q_1$$ và vì $$b \;\vdots\; a$$ nên $$b = a \cdot q_2$$ ($$q_1, q_2 \in \mathbb{Z}$$).
Thay vào ta có $$a = a \cdot q_2 \cdot q_1$$. Vì $$a \ne 0$$ nên $$q_1 \cdot q_2 = 1$$.
Trong $$\mathbb{Z}$$, tích hai số bằng $$1$$ chỉ xảy ra khi $$q_1 = q_2 = 1$$ (suy ra $$a = b$$) hoặc $$q_1 = q_2 = -1$$ (suy ra $$a = -b$$).

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Bạn Bình khẳng định: *"Mọi số nguyên bất kì đều có ít nhất $$4$$ ước nguyên phân biệt"*. Bạn Bình nói đúng hay sai? Nếu sai, hãy chỉ ra tất cả các số nguyên vi phạm khẳng định đó.

<details markdown="1">
<summary>Đáp án</summary>

Bạn Bình nói **sai**.
- Số $$1$$ và số $$-1$$ chỉ có đúng $$2$$ ước nguyên là $$\{1; -1\}$$.
- Số $$0$$ lại có **vô số** ước nguyên (mọi số nguyên khác $$0$$ đều là ước của $$0$$).
Còn mọi số nguyên khác $$0, 1, -1$$ đều có ít nhất $$4$$ ước ($$\pm 1$$ và $$\pm a$$).

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8.** Trong $$\mathbb{N}$$, ước chung lớn nhất $$\operatorname{ƯCLN}(12, 18) = 6$$. Nếu mở rộng định nghĩa $$\operatorname{ƯCLN}$$ sang tập số nguyên $$\mathbb{Z}$$, liệu $$\operatorname{ƯCLN}(-12, 18)$$ có thay đổi không? Còn bội chung nhỏ nhất $$\operatorname{BCNN}$$ trong $$\mathbb{Z}$$ thì sao — tại sao người ta lại yêu cầu $$\operatorname{BCNN}$$ phải là một số **nguyên dương** thay vì lấy số nguyên âm nhỏ nhất?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Liệt kê tất cả các ước nguyên của $$-8$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\operatorname{Ư}(-8) = \{-8; -4; -2; -1; 1; 2; 4; 8\}$$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm các số nguyên $$x$$ thoả mãn $$6 \;\vdots\; (x - 2)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$x - 2 \in \{-6; -3; -2; -1; 1; 2; 3; 6\} \implies x \in \{-4; -1; 0; 1; 3; 4; 5; 8\}$$.

</details>

**Bài tập 3 (Vận dụng).** Tìm các số nguyên $$n$$ sao cho $$n + 5$$ chia hết cho $$n + 1$$.

<details markdown="1">
<summary>Đáp án</summary>

Ta viết $$n + 5 = (n + 1) + 4$$. Vì $$(n + 1) \;\vdots\; (n + 1)$$, để $$(n + 5) \;\vdots\; (n + 1)$$ thì $$4 \;\vdots\; (n + 1)$$.
Suy ra $$n + 1 \in \{-4; -2; -1; 1; 2; 4\} \implies n \in \{-5; -3; -2; 0; 1; 3\}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cho $$a, b \in \mathbb{Z}$$ ($$b \ne 0$$): nếu $$a = b \cdot q$$ ($$q \in \mathbb{Z}$$) thì $$a$$ là bội của $$b$$ và $$b$$ là ước của $$a$$.
- Trong $$\mathbb{Z}$$, mỗi ước dương $$d$$ luôn đi kèm ước đối $$-d$$; số $$0$$ là bội của mọi số khác $$0$$ nhưng không là ước của số nào.
- Để tìm $$n \in \mathbb{Z}$$ sao cho biểu thức chứa $$n$$ chia hết cho $$n + k$$, ta tách phần chia hết cho $$n + k$$ để đưa về dạng hằng số chia hết cho $$n + k$$.
</div>
