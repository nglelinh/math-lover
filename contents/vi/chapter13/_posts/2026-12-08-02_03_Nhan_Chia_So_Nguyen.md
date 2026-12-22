---
layout: post
title: "Nhân, chia hết số nguyên"
chapter: '13'
order: 3
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Quy tắc dấu khi nhân và chia hết hai số nguyên, cùng tính chất phân phối để tính nhanh."
---

Mỗi ngày một kho lạnh giảm nhiệt độ đi $$2^\circ\text{C}$$ (tức thay đổi $$-2^\circ\text{C}$$). Sau $$4$$ ngày, nhiệt độ thay đổi tổng cộng là $$4 \cdot (-2) = -8^\circ\text{C}$$. Vậy còn tích của **hai số âm** như $$(-3) \cdot (-4)$$ tại sao lại bằng $$+12$$? Phép nhân và phép chia hết trong tập hợp số nguyên $$\mathbb{Z}$$ tuân theo một quy tắc dấu cực kì chặt chẽ mà ta sẽ khám phá ngay sau đây.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện thành thạo phép nhân và phép chia hết hai số nguyên;
- giải thích được quy tắc dấu của phép nhân dựa trên quy luật hoặc tính chất phân phối;
- vận dụng tính chất giao hoán, kết hợp, phân phối của phép nhân đối với phép cộng để tính hợp lí;
- xác định nhanh dấu của một tích gồm nhiều thừa số nguyên.

</div>

## Bài toán mở đầu

Một bể chứa nước đang bị rò rỉ đều đặn: mỗi giờ mực nước trong bể hạ xuống $$3\text{ cm}$$ (biểu diễn tốc độ thay đổi là $$-3\text{ cm/giờ}$$). Chọn thời điểm hiện tại là mốc thời gian $$0\text{ giờ}$$ và mực nước hiện tại là mốc $$0\text{ cm}$$.

- Sau $$2$$ giờ nữa ($$+2$$), mực nước thay đổi là $$(+2) \cdot (-3) = -6\text{ cm}$$ (thấp hơn hiện tại $$6\text{ cm}$$).
- Ngược lại, $$4$$ giờ **trước đây** (biểu diễn thời gian là $$-4$$), mực nước ở vị trí nào so với hiện tại?

**Câu hỏi:** Rõ ràng $$4$$ giờ trước, mực nước phải **cao hơn** hiện tại $$12\text{ cm}$$ (tức $$+12\text{ cm}$$). Làm thế nào để toán học giải thích một cách tự nhiên nhất rằng tích của hai số âm $$(-4) \cdot (-3)$$ lại bằng $$+12$$?

## Trực giác và Khám phá

Để thấy vì sao "âm nhân âm ra dương" không phải là một quy ước gượng ép mà là điều **bắt buộc** để toán học nhất quán, ta có thể nhìn theo hai cách:

1. **Quan sát quy luật dãy tích:** Giữ nguyên thừa số thứ hai là $$-4$$ và giảm dần thừa số thứ nhất đi $$1$$ đơn vị mỗi bước:
   - $$2 \cdot (-4) = -8$$
   - $$1 \cdot (-4) = -4$$ (tăng thêm $$4$$)
   - $$0 \cdot (-4) = 0$$ (tăng thêm $$4$$)
   Để quy luật "mỗi lần bớt thừa số đầu đi $$1$$, tích tăng thêm $$4$$" tiếp tục đúng khi đi qua số $$0$$, thì:
   - $$(-1) \cdot (-4) = 0 + 4 = 4$$
   - $$(-2) \cdot (-4) = 4 + 4 = 8$$
   - $$(-3) \cdot (-4) = 8 + 4 = 12$$
2. **Bảo toàn tính chất phân phối:** Xét tổng $$T = (-3) \cdot (-4) + (-3) \cdot 4$$. Nếu đặt thừa số chung $$-3$$, ta có:
   $$T = (-3) \cdot (-4 + 4) = (-3) \cdot 0 = 0.$$
   Vì $$(-3) \cdot 4 = -12$$, nên để tổng với $$(-12)$$ bằng $$0$$, số hạng $$(-3) \cdot (-4)$$ **bắt buộc** phải là số đối của $$-12$$, tức là $$+12$$!

Còn phép **chia hết** trong $$\mathbb{Z}$$ chính là phép toán ngược của phép nhân: nếu $$a = b \cdot q$$ (với $$b \ne 0$$) thì $$a : b = q$$. Vì vậy quy tắc dấu của phép chia hết hoàn toàn giống quy tắc dấu của phép nhân.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Quy tắc 1 (Nhân hai số nguyên).** Cho hai số nguyên $$a, b$$ khác $$0$$:
- **Nhân hai số nguyên khác dấu:** Nhân hai phần số tự nhiên của chúng rồi đặt dấu "$$-$$" trước kết quả:
  $$(+) \cdot (-) = (-), \qquad (-) \cdot (+) = (-).$$
- **Nhân hai số nguyên cùng dấu:** Nhân hai phần số tự nhiên của chúng (kết quả mang dấu "$$+$$"):
  $$(+) \cdot (+) = (+), \qquad (-) \cdot (-) = (+).$$
- **Nhân với $$0$$:** Mọi số nguyên nhân với $$0$$ đều bằng $$0$$: $$a \cdot 0 = 0 \cdot a = 0$$.
</div>

<div class="textbook-statement" markdown="1">
**Tính chất (Phép nhân các số nguyên).** Với mọi số nguyên $$a, b, c$$:
- **Giao hoán:** $$a \cdot b = b \cdot a$$.
- **Kết hợp:** $$(a \cdot b) \cdot c = a \cdot (b \cdot c)$$.
- **Nhân với $$1$$:** $$a \cdot 1 = 1 \cdot a = a$$.
- **Phân phối của phép nhân đối với phép cộng và phép trừ:**
  $$a \cdot (b + c) = a \cdot b + a \cdot c, \qquad a \cdot (b - c) = a \cdot b - a \cdot c.$$
</div>

<div class="textbook-definition" markdown="1">
**Quy tắc 2 (Phép chia hết hai số nguyên).** Cho $$a, b \in \mathbb{Z}$$ với $$b \ne 0$$. Nếu có số nguyên $$q$$ sao cho $$a = b \cdot q$$ thì ta nói $$a$$ chia hết cho $$b$$ và viết $$a : b = q$$.
- **Cùng dấu $$\rightarrow$$ thương dương:** $$(+) : (+) = (+)$$ và $$(-) : (-) = (+)$$.
- **Khác dấu $$\rightarrow$$ thương âm:** $$(+) : (-) = (-)$$ và $$(-) : (+) = (-)$$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Mẹo xét dấu tích nhiều thừa số.** Khi các thừa số đều khác $$0$$, hãy đếm số lượng thừa số **âm** trong tích:
- Nếu có **chẵn** thừa số âm ($$0, 2, 4, \ldots$$) thì tích mang dấu **dương** ($$+$$).
- Nếu có **lẻ** thừa số âm ($$1, 3, 5, \ldots$$) thì tích mang dấu **âm** ($$-$$).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Nhầm lẫn quy tắc dấu giữa phép cộng và phép nhân:** Nhiều bạn nhớ "âm với âm thành dương" rồi áp dụng nhầm cho phép cộng: $$(-3) + (-4) = +7$$ (sai! Đúng phải là $$-7$$).
2. **Phân biệt $$(-3)^2$$ và $$-3^2$$:** Với lũy thừa, $$(-3)^2 = (-3) \cdot (-3) = 9$$, còn $$-3^2 = -(3 \cdot 3) = -9$$. Dấu ngoặc quyết định dấu "$$-$$" có được bình phương cùng cơ số $$3$$ hay không.
3. **Phép chia cho $$0$$:** Tuyệt đối không được chia một số nguyên cho $$0$$ (phép chia cho $$0$$ không xác định).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Nhân và chia hết cơ bản).** Tính:
1. $$(-6) \cdot 7$$
2. $$(-5) \cdot (-8)$$
3. $$(-36) : 9$$
4. $$(-45) : (-15)$$

**Lời giải.**
1. Khác dấu: $$(-6) \cdot 7 = -(6 \cdot 7) = -42$$.
2. Cùng dấu âm: $$(-5) \cdot (-8) = 5 \cdot 8 = 40$$.
3. Khác dấu: $$(-36) : 9 = -(36 : 9) = -4$$.
4. Cùng dấu âm: $$(-45) : (-15) = 45 : 15 = 3$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính hợp lí bằng tính chất giao hoán, kết hợp, phân phối).** Tính nhanh:
1. $$A = (-8) \cdot 125 \cdot (-4) \cdot (-25)$$
2. $$B = (-25) \cdot 17 + (-25) \cdot 83$$
3. $$C = (-12) \cdot 37 - 12 \cdot 63$$

**Lời giải.**
1. Tích có $$3$$ thừa số âm (lẻ) nên kết quả mang dấu âm. Nhóm các cặp tích tròn nghìn, tròn trăm:
   $$A = -\big[(8 \cdot 125) \cdot (4 \cdot 25)\big] = -(1\,000 \cdot 100) = -100\,000.$$
2. Đặt thừa số chung $$-25$$:
   $$B = (-25) \cdot (17 + 83) = (-25) \cdot 100 = -2\,500.$$
3. Chú ý $$-12 \cdot 63 = (-12) \cdot 63$$, ta đặt thừa số chung $$-12$$:
   $$C = (-12) \cdot (37 + 63) = (-12) \cdot 100 = -1\,200.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Lũy thừa với cơ số nguyên âm).** Tính giá trị biểu thức:
$$P = (-2)^3 + (-3)^2 - 3^2.$$

**Lời giải.**
- $$(-2)^3 = (-2) \cdot (-2) \cdot (-2) = -8$$ (có $$3$$ thừa số âm nên kết quả âm).
- $$(-3)^2 = (-3) \cdot (-3) = 9$$.
- $$3^2 = 9$$.

Thay vào biểu thức:
$$P = -8 + 9 - 9 = -8.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm số nguyên $$x$$).** Tìm số nguyên $$x$$, biết:
1. $$4 \cdot (x - 3) + 20 = 8$$
2. $$(x - 2) \cdot (x + 5) = 0$$

**Lời giải.**
1. $$4 \cdot (x - 3) = 8 - 20 = -12 \implies x - 3 = (-12) : 4 = -3 \implies x = -3 + 3 = 0$$.
2. Một tích bằng $$0$$ khi ít nhất một thừa số bằng $$0$$:
   - Trường hợp 1: $$x - 2 = 0 \implies x = 2$$.
   - Trường hợp 2: $$x + 5 = 0 \implies x = -5$$.
   Vậy $$x \in \{-5; 2\}$$.
</div>

## Ứng dụng

Phép nhân và chia số nguyên giúp mô hình hóa các tốc độ thay đổi đều đặn trong tự nhiên và kinh tế:

- **Kho lạnh và Bảo quản thực phẩm:** Nếu nhiệt độ giảm đều $$-3^\circ\text{C}$$ mỗi giờ từ $$18^\circ\text{C}$$ xuống $$-6^\circ\text{C}$$ (tổng mức giảm là $$-6 - 18 = -24^\circ\text{C}$$), thời gian cần thiết là $$(-24) : (-3) = 8$$ giờ.
- **Kinh doanh và Đầu tư:** Một cổ phiếu giảm $$1\,500$$ đồng/ngày liên tiếp trong $$5$$ ngày thì tổng biến động là $$5 \cdot (-1\,500) = -7\,500$$ đồng.
- **Khoa học máy tính:** Trong xử lí ảnh số và đồ họa 2D, nhân tọa độ của một điểm với $$-1$$ tạo ra phép đối xứng qua trục tọa độ (lật ngược hình ảnh).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa quy tắc dấu nhân chia số nguyên]({{ site.baseurl }}/public/images/chapter13/ex_02_03_int_mul_div.svg)

**Bài 1.** Thực hiện các phép tính:
a) $$(-14) \cdot 5$$
b) $$(-9) \cdot (-11)$$
c) $$(-84) : 12$$
d) $$(-120) : (-15)$$

<details markdown="1">
<summary>Đáp án</summary>

a) $$-70$$
b) $$99$$
c) $$-7$$
d) $$8$$

</details>

**Bài 2.** Không thực hiện phép tính, hãy xác định dấu ($$+$$ hay $$-$$) của các tích sau:
a) $$(-3) \cdot (-5) \cdot 7 \cdot (-9)$$
b) $$(-1) \cdot (-2) \cdot (-3) \cdot (-4) \cdot 5$$

<details markdown="1">
<summary>Đáp án</summary>

a) Có $$3$$ thừa số âm (lẻ) $$\rightarrow$$ tích mang dấu **âm** ($$-$$).
b) Có $$4$$ thừa số âm (chẵn) $$\rightarrow$$ tích mang dấu **dương** ($$+$$).

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Tính hợp lí:
a) $$(-4) \cdot 17 \cdot (-25) \cdot (-3)$$
b) $$45 \cdot (-24) + (-45) \cdot 76$$

<details markdown="1">
<summary>Đáp án</summary>

a) Có $$3$$ thừa số âm nên kết quả âm: $$-\big[(4 \cdot 25) \cdot (17 \cdot 3)\big] = -(100 \cdot 51) = -5\,100$$.
b) Viết $$45 \cdot (-24) = (-45) \cdot 24$$, đặt thừa số chung $$-45$$: $$(-45) \cdot (24 + 76) = (-45) \cdot 100 = -4\,500$$.

</details>

**Bài 4.** Tìm số nguyên $$x$$, biết:
a) $$(-5) \cdot x + 15 = -35$$
b) $$(2x - 6) \cdot (x + 4) = 0$$

<details markdown="1">
<summary>Đáp án</summary>

a) $$(-5) \cdot x = -35 - 15 = -50 \implies x = (-50) : (-5) = 10$$.
b) $$2x - 6 = 0 \implies x = 3$$, hoặc $$x + 4 = 0 \implies x = -4$$. Vậy $$x \in \{-4; 3\}$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** So sánh (không tính trực tiếp kết quả cuối cùng):
$$A = (-1) \cdot (-2) \cdot (-3) \cdots (-2025) \quad \text{và} \quad 0.$$

<details markdown="1">
<summary>Đáp án</summary>

Tích $$A$$ gồm tất cả $$2\,025$$ thừa số đều là số nguyên âm. Vì $$2\,025$$ là số lẻ nên $$A$$ mang dấu âm, suy ra $$A < 0$$.

</details>

**Bài 6.** Tìm tất cả các cặp số nguyên $$(x; y)$$ thỏa mãn $$x \cdot y = -6$$ và $$x < y$$.

<details markdown="1">
<summary>Đáp án</summary>

Để $$x \cdot y = -6$$, hai số $$x, y$$ phải trái dấu và phần số tự nhiên của chúng có tích bằng $$6$$. Vì $$x < y$$ nên $$x$$ là số âm và $$y$$ là số dương. Các cặp $$(x; y)$$ thỏa mãn là: $$(-6; 1)$$, $$(-3; 2)$$, $$(-2; 3)$$, $$(-1; 6)$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Một bài kiểm tra trắc nghiệm có $$20$$ câu: mỗi câu trả lời đúng được $$+5$$ điểm, mỗi câu trả lời sai bị $$-2$$ điểm, câu bỏ trống được $$0$$ điểm. Bạn Nam trả lời $$14$$ câu đúng, $$4$$ câu sai và bỏ trống $$2$$ câu; bạn Lan trả lời $$15$$ câu đúng và $$5$$ câu sai (không bỏ trống câu nào). Hỏi bạn nào có điểm cao hơn và hơn bao nhiêu điểm?

<details markdown="1">
<summary>Đáp án</summary>

- Điểm của Nam: $$14 \cdot 5 + 4 \cdot (-2) + 2 \cdot 0 = 70 - 8 = 62$$ điểm.
- Điểm của Lan: $$15 \cdot 5 + 5 \cdot (-2) = 75 - 10 = 65$$ điểm.
Vậy bạn Lan cao điểm hơn bạn Nam là $$65 - 62 = 3$$ điểm.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8.** Khi tính lũy thừa bậc $$n$$ của số $$-1$$, tức là $$(-1)^n$$ với $$n \in \mathbb{N}^*$$, kết quả chỉ có thể là $$1$$ hoặc $$-1$$. Hãy dự đoán giá trị của tổng:
$$S = (-1)^1 + (-1)^2 + (-1)^3 + \dots + (-1)^{2026}$$
và giải thích cách nhóm cặp của em!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính: $$(-12) \cdot (-5)$$ và $$72 : (-8)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$(-12) \cdot (-5) = 60$$; $$72 : (-8) = -9$$.

</details>

**Bài tập 2 (Thông hiểu).** Tính nhanh: $$(-4) \cdot 19 \cdot (-25) \cdot (-1)$$.

<details markdown="1">
<summary>Đáp án</summary>

Có $$3$$ thừa số âm (lẻ) nên kết quả âm: $$-\,(4 \cdot 25) \cdot 19 \cdot 1 = -100 \cdot 19 = -1\,900$$.

</details>

**Bài tập 3 (Vận dụng).** Tìm số nguyên $$x$$ biết: $$3x - (-17) = 5$$.

<details markdown="1">
<summary>Đáp án</summary>

$$3x + 17 = 5 \implies 3x = 5 - 17 = -12 \implies x = (-12) : 3 = -4$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhân hoặc chia hết hai số nguyên **cùng dấu** cho kết quả **dương**; **khác dấu** cho kết quả **âm**.
- Số lượng thừa số âm chẵn $$\rightarrow$$ tích dương; số lượng thừa số âm lẻ $$\rightarrow$$ tích âm.
- Phép nhân trong $$\mathbb{Z}$$ giữ nguyên các tính chất giao hoán, kết hợp và phân phối đối với phép cộng, phép trừ.
</div>
