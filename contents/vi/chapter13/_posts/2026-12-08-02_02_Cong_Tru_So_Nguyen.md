---
layout: post
title: "Cộng, trừ số nguyên và quy tắc dấu ngoặc"
chapter: '13'
order: 2
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Cộng, trừ hai số nguyên trên trục số và quy tắc bỏ dấu ngoặc."
---

Sáng sớm ở Mẫu Sơn nhiệt độ là $$-2^\circ\text{C}$$, đến trưa tăng thêm $$5^\circ\text{C}$$ thì nhiệt độ lúc trưa là bao nhiêu? Hãy hình dung bạn đứng tại vạch $$-2$$ trên trục số rồi bước sang phải $$5$$ bước: bạn dừng đúng ở vạch $$+3$$. Đó chính là phép cộng $$(-2) + 5 = 3$$. Bài học này giúp ta làm chủ phép cộng, phép trừ số nguyên và quy tắc dấu ngoặc để tính nhanh mọi tổng đại số.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện thành thạo phép cộng hai số nguyên cùng dấu và khác dấu;
- vận dụng tính chất giao hoán, kết hợp của phép cộng số nguyên để tính hợp lí;
- chuyển phép trừ $$a - b$$ thành phép cộng với số đối $$a + (-b)$$;
- áp dụng quy tắc dấu ngoặc để rút gọn và tính nhanh biểu thức.

</div>

## Bài toán mở đầu

Trong một tuần kinh doanh thử nghiệm ở hội chợ trường, gian hàng đồ uống của lớp 6A ghi nhận biến động quỹ lớp như sau: thứ Hai lỗ $$120\,000$$ đồng, thứ Ba lãi $$85\,000$$ đồng, thứ Tư lãi thêm $$135\,000$$ đồng, thứ Năm phải bù thêm $$50\,000$$ đồng tiền đá lạnh. Đến cuối tuần, lớp muốn kiểm tra tổng số tiền thực tế thu về và thử xóa bỏ một khoản chi đã ghi nhầm là $$-30\,000$$ đồng.

**Câu hỏi:** Nếu biểu diễn tiền lãi bằng số dương và tiền lỗ bằng số âm, làm thế nào để cộng dồn các khoản lãi, lỗ trái dấu một cách chính xác, và tại sao "bỏ đi một khoản lỗ" lại khiến tổng số tiền của lớp **tăng lên**?

## Trực giác và Khám phá

Có hai mô hình trực quan rất dễ nhớ giúp ta hiểu bản chất của phép cộng và phép trừ số nguyên:

1. **Mô hình bước đi trên trục số:** Cộng một số dương $$b > 0$$ nghĩa là bước sang **phải** $$b$$ đơn vị; cộng một số âm là bước sang **trái**. Vì vậy, khi cộng hai số nguyên âm, bạn đi sang trái hai lần liên tiếp nên kết quả chắc chắn nằm sâu hơn về phía âm. Khi cộng hai số khác dấu, bạn đi sang phải rồi quay đầu sang trái (hoặc ngược lại): hai đoạn đường ngược chiều sẽ triệt tiêu một phần của nhau, phần còn dư quyết định dấu của kết quả.
2. **Mô hình "Có và Nợ":** Hai số đối nhau như $$+5$$ và $$-5$$ triệt tiêu nhau hoàn toàn vì có $$5$$ đồng mà nợ $$5$$ đồng thì coi như bằng $$0$$. Điều này cũng giải thích phép trừ số âm: phép tính $$10 - (-3)$$ giống như bạn đang có $$10$$ đồng và được **xóa đi** một món nợ $$3$$ đồng — thực chất là bạn có thêm $$3$$ đồng, tức $$10 + 3 = 13$$!

Hãy kéo thanh trượt **Điểm đầu $$a$$** và **Bước nhảy $$b$$** dưới đây để quan sát trực tiếp chuyển động trên trục số: cộng số dương là bước sang phải (mũi tên xanh), cộng số âm là bước sang trái (mũi tên đỏ).

{% include interactive-frame.html path="interactives/chapter13/number-line.html" title="Minh hoạ: Cộng trừ số nguyên trên trục số" description="Thay đổi điểm đầu a và bước nhảy b để quan sát phép cộng số nguyên." height="280px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Quy tắc 1 (Cộng hai số nguyên).**
1. **Cộng hai số nguyên cùng dấu:** Cộng hai phần số tự nhiên của chúng rồi đặt dấu chung trước kết quả:
   - Nếu $$a, b > 0$$: $$(+a) + (+b) = a + b$$.
   - Nếu $$a, b > 0$$: $$(-a) + (-b) = -(a + b)$$.
2. **Cộng hai số nguyên khác dấu:**
   - Hai số đối nhau có tổng bằng $$0$$: $$a + (-a) = 0$$.
   - Nếu hai số không đối nhau: lấy phần số tự nhiên lớn hơn trừ đi phần nhỏ hơn, rồi đặt dấu của số có phần số tự nhiên lớn hơn trước kết quả.
</div>

<div class="textbook-statement" markdown="1">
**Tính chất (Phép cộng các số nguyên).** Phép cộng trong $$\mathbb{Z}$$ có đầy đủ các tính chất như trong $$\mathbb{N}$$:
- **Giao hoán:** $$a + b = b + a$$.
- **Kết hợp:** $$(a + b) + c = a + (b + c)$$.
- **Cộng với số $$0$$:** $$a + 0 = 0 + a = a$$.
- **Cộng với số đối:** $$a + (-a) = 0$$.
</div>

<div class="textbook-definition" markdown="1">
**Quy tắc 2 (Phép trừ hai số nguyên).** Muốn trừ số nguyên $$a$$ cho số nguyên $$b$$, ta cộng $$a$$ với số đối của $$b$$:
$$a - b = a + (-b).$$
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 3 (Quy tắc dấu ngoặc).**
- Khi bỏ dấu ngoặc có dấu "$$+$$" đằng trước, ta **giữ nguyên dấu** của tất cả các số hạng trong ngoặc:
  $$a + (b - c + d) = a + b - c + d.$$
- Khi bỏ dấu ngoặc có dấu "$$-$$" đằng trước, ta phải **đổi dấu** tất cả các số hạng trong ngoặc (dấu "$$+$$" đổi thành "$$-$$", dấu "$$-$$" đổi thành "$$+$$"):
  $$a - (b - c + d) = a - b + c - d.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Quên đổi dấu các số hạng sau khi bỏ ngoặc có dấu "$$-$$":** Ví dụ viết nhầm $$10 - (4 - 7) = 10 - 4 - 7$$. Đúng phải là $$10 - 4 + 7 = 13$$ (cả số $$4$$ lẫn số $$-7$$ đều phải đổi dấu).
2. **Nhầm phép trừ với số âm:** Viết nhầm $$5 - (-3) = 5 - 3 = 2$$. Đúng phải là $$5 - (-3) = 5 + 3 = 8$$.
3. **Nhầm dấu khi cộng hai số âm:** Viết nhầm $$(-4) + (-6) = +10$$. Cộng hai số âm vẫn cho kết quả âm: $$(-4) + (-6) = -10$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Cộng, trừ hai số nguyên).** Thực hiện các phép tính:
1. $$(-15) + (-25)$$
2. $$(-34) + 19$$
3. $$12 - (-8)$$
4. $$(-7) - 15$$

**Lời giải.**
1. Hai số cùng âm: $$(-15) + (-25) = -(15 + 25) = -40$$.
2. Hai số khác dấu, $$34 > 19$$: $$(-34) + 19 = -(34 - 19) = -15$$.
3. Đổi phép trừ thành cộng số đối: $$12 - (-8) = 12 + 8 = 20$$.
4. Đổi phép trừ thành cộng số đối: $$(-7) - 15 = (-7) + (-15) = -(7 + 15) = -22$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính hợp lí bằng tính chất giao hoán và kết hợp).** Tính nhanh:
$$S = (-125) + 47 + (-75) + 53.$$

**Lời giải.**
Nhóm các cặp số có tổng tròn chục, tròn trăm:
$$S = \big[(-125) + (-75)\big] + (47 + 53) = (-200) + 100 = -100.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Áp dụng quy tắc dấu ngoặc).** Tính hợp lí các biểu thức sau:
1. $$A = (27 + 65) - (346 + 27 - 35)$$
2. $$B = 248 - (148 - 79) + (-79 + 12)$$

**Lời giải.**
1. Bỏ dấu ngoặc (chú ý dấu "$$-$$" trước ngoặc thứ hai):
   $$A = 27 + 65 - 346 - 27 + 35 = (27 - 27) + (65 + 35) - 346 = 0 + 100 - 346 = -246.$$
2. Bỏ dấu ngoặc và nhóm các số đối hoặc tròn trăm:
   $$B = 248 - 148 + 79 - 79 + 12 = (248 - 148) + (79 - 79) + 12 = 100 + 0 + 12 = 112.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tổng đại số có quy luật).** Tính tổng $$M = 1 - 2 + 3 - 4 + 5 - 6 + \dots + 99 - 100$$.

**Lời giải.**
Tổng $$M$$ có $$100$$ số hạng. Ta nhóm từng cặp $$2$$ số liên tiếp (được $$50$$ cặp):
$$M = (1 - 2) + (3 - 4) + (5 - 6) + \dots + (99 - 100).$$
Mỗi cặp đều có giá trị bằng $$-1$$. Với $$50$$ cặp như vậy, ta có:
$$M = \underbrace{(-1) + (-1) + \dots + (-1)}_{50\text{ số hạng}} = -50.$$
</div>

## Ứng dụng

Phép cộng và phép trừ số nguyên là công cụ tính toán chênh lệch trong nhiều tình huống thực tế:

- **Biên độ nhiệt và Khí hậu:** Ở vùng núi cao hoặc sa mạc, ban đêm nhiệt độ có thể xuống $$-6^\circ\text{C}$$, ban ngày lên tới $$18^\circ\text{C}$$. Độ chênh lệch nhiệt độ trong ngày là $$18 - (-6) = 18 + 6 = 24^\circ\text{C}$$.
- **Hàng không và Hàng hải:** Máy bay đang ở độ cao $$1\,500\text{ m}$$, tàu ngầm ở độ sâu $$-250\text{ m}$$. Khoảng cách theo phương thẳng đứng giữa máy bay và tàu ngầm là $$1\,500 - (-250) = 1\,750\text{ m}$$.
- **Quản lí chi tiêu:** Số dư mới của tài khoản luôn bằng `Số dư cũ + Khoản thu - Khoản chi`, còn việc hoàn tiền một đơn hàng bị hủy chính là trừ đi một khoản chi âm, làm số dư tăng trở lại.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa quy tắc cộng trừ số nguyên]({{ site.baseurl }}/public/images/chapter13/ex_02_02_int_add_sub.svg)

**Bài 1.** Thực hiện các phép tính sau:
a) $$(-23) + (-17)$$
b) $$14 + (-29)$$
c) $$(-18) - (-12)$$
d) $$0 - 35$$

<details markdown="1">
<summary>Đáp án</summary>

a) $$(-23) + (-17) = -(23 + 17) = -40$$.
b) $$14 + (-29) = -(29 - 14) = -15$$.
c) $$(-18) - (-12) = (-18) + 12 = -6$$.
d) $$0 - 35 = 0 + (-35) = -35$$.

</details>

**Bài 2.** Tìm số nguyên $$x$$, biết:
a) $$x + 15 = 6$$
b) $$x - 12 = -20$$

<details markdown="1">
<summary>Đáp án</summary>

a) $$x = 6 - 15 = -9$$.
b) $$x = -20 + 12 = -8$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Bỏ dấu ngoặc rồi tính hợp lí:
a) $$(145 - 87) - (45 + 13)$$
b) $$-328 + (328 - 175) - (25 - 100)$$

<details markdown="1">
<summary>Đáp án</summary>

a) $$145 - 87 - 45 - 13 = (145 - 45) - (87 + 13) = 100 - 100 = 0$$.
b) $$-328 + 328 - 175 - 25 + 100 = 0 - (175 + 25) + 100 = -200 + 100 = -100$$.

</details>

**Bài 4.** Nhiệt độ lúc $$6$$ giờ sáng ở một trạm quan trắc là $$-5^\circ\text{C}$$. Đến $$12$$ giờ trưa nhiệt độ tăng thêm $$11^\circ\text{C}$$, rồi đến $$22$$ giờ đêm lại giảm đi $$8^\circ\text{C}$$. Hỏi nhiệt độ lúc $$22$$ giờ đêm là bao nhiêu độ C?

<details markdown="1">
<summary>Đáp án</summary>

Nhiệt độ lúc $$22$$ giờ là: $$-5 + 11 - 8 = 6 - 8 = -2^\circ\text{C}$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Tính tổng tất cả các số nguyên $$x$$ thỏa mãn $$-10 < x \le 9$$.

<details markdown="1">
<summary>Đáp án</summary>

Các số nguyên $$x$$ thỏa mãn là: $$-9; -8; \ldots; -1; 0; 1; \ldots; 8; 9$$.
Nhóm từng cặp hai số đối nhau:
$$(-9 + 9) + (-8 + 8) + \dots + (-1 + 1) + 0 = 0 + 0 + \dots + 0 = 0.$$
Vậy tổng bằng $$0$$.

</details>

**Bài 6.** Chứng tỏ rằng với mọi số nguyên $$a, b$$, số đối của hiệu $$a - b$$ luôn bằng $$b - a$$.

<details markdown="1">
<summary>Đáp án</summary>

Áp dụng quy tắc dấu ngoặc có dấu "$$-$$" đằng trước:
$$-(a - b) = -a + b = b - a.$$
(Hoặc kiểm tra $$(a - b) + (b - a) = a - b + b - a = 0$$, nên $$b - a$$ chính là số đối của $$a - b$$.)

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Một bạn học sinh cho rằng: *"Trong tập hợp số nguyên $$\mathbb{Z}$$, phép trừ hai số bao giờ cũng cho kết quả nhỏ hơn số bị trừ"*. Nhận định này đúng trong $$\mathbb{N}$$ (khi số trừ khác $$0$$), nhưng còn đúng trong $$\mathbb{Z}$$ không? Hãy cho một ví dụ phản bác.

<details markdown="1">
<summary>Đáp án</summary>

Nhận định đó **sai** trong tập hợp số nguyên $$\mathbb{Z}$$. Khi trừ đi một số nguyên âm, kết quả lại **lớn hơn** số bị trừ. Ví dụ: $$5 - (-3) = 8 > 5$$.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8.** Trong một trò chơi, mỗi bước di chuyển bạn chỉ được phép cộng thêm $$+3$$ hoặc $$-5$$ vào điểm số hiện tại (bắt đầu từ $$0$$). Hỏi bạn có thể đạt được chính xác điểm số $$1$$ sau một số bước di chuyển hay không? Nếu có, hãy chỉ ra một cách đạt được ít bước nhất!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính: $$(-18) + 7$$ và $$5 - 19$$.

<details markdown="1">
<summary>Đáp án</summary>

$$(-18) + 7 = -(18 - 7) = -11$$; $$5 - 19 = 5 + (-19) = -14$$.

</details>

**Bài tập 2 (Thông hiểu).** Bỏ dấu ngoặc rồi tính: $$135 - (135 - 48) + (-48 + 12)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$135 - 135 + 48 - 48 + 12 = 12$$.

</details>

**Bài tập 3 (Vận dụng).** Một chiếc tàu ngầm đang ở độ sâu $$120\text{ m}$$ (tức $$-120\text{ m}$$). Tàu nổi lên $$45\text{ m}$$, rồi lại lặn xuống thêm $$30\text{ m}$$. Hỏi sau hai lần di chuyển, tàu ngầm ở độ sâu nào?

<details markdown="1">
<summary>Đáp án</summary>

$$-120 + 45 - 30 = -75 - 30 = -105\text{ m}$$ (tức độ sâu $$105\text{ m}$$ dưới mực nước biển).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cộng hai số nguyên âm: cộng phần số tự nhiên rồi đặt dấu "$$-$$". Cộng hai số khác dấu: lấy phần tự nhiên lớn trừ phần nhỏ rồi đặt dấu của số có phần tự nhiên lớn hơn.
- Phép trừ $$a - b$$ luôn đổi thành phép cộng với số đối: $$a - b = a + (-b)$$.
- Quy tắc dấu ngoặc: trước ngoặc là "$$+$$" thì giữ nguyên dấu mọi số hạng bên trong; trước ngoặc là "$$-$$" thì phải đổi dấu **tất cả** các số hạng bên trong.
</div>
