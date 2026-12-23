---
layout: post
title: "Phép tính và luỹ thừa với số mũ tự nhiên"
chapter: '12'
order: 2
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Tính chất bốn phép tính trong N, định nghĩa luỹ thừa và quy tắc nhân chia hai luỹ thừa cùng cơ số."
---

Một người gửi tin nhắn cho $$2$$ người bạn; mỗi người bạn đó lại gửi tiếp cho $$2$$ người khác, cứ như vậy qua $$5$$ lượt. Ở lượt thứ $$5$$ có bao nhiêu tin nhắn được gửi đi? Thay vì viết $$2 \cdot 2 \cdot 2 \cdot 2 \cdot 2$$ thật dài, toán học viết gọn thành $$2^5$$ — đó là **luỹ thừa**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- vận dụng tính chất giao hoán, kết hợp, phân phối để tính nhẩm, tính hợp lí trong $$\mathbb{N}$$;
- thực hiện phép chia hết và phép chia có dư trong bài toán thực tế;
- đọc, viết, tính giá trị luỹ thừa với số mũ tự nhiên và vận dụng quy tắc nhân, chia hai luỹ thừa cùng cơ số.

</div>

## Bài toán mở đầu

Theo truyền thuyết Ấn Độ cổ đại, người phát minh ra bàn cờ vua $$64$$ ô được nhà vua ban thưởng và xin nhận số hạt thóc đặt lên bàn cờ theo quy luật: ô thứ nhất $$1$$ hạt, ô thứ hai $$2$$ hạt, ô thứ ba $$4$$ hạt, ô thứ tư $$8$$ hạt, cứ ô sau gấp đôi ô trước. Ban đầu nhà vua bật cười vì tưởng phần thưởng quá nhỏ bé, nhưng các quan tính toán mới hoảng hốt nhận ra chỉ riêng ô thứ $$64$$ đã cần tới $$2^{63}$$ hạt thóc — nhiều hơn sản lượng lúa mì toàn thế giới trong hàng nghìn năm!

**Câu hỏi:** Phép nhân lặp lại nhiều lần tạo ra sự tăng trưởng khổng lồ như thế nào, và làm sao viết gọn cũng như nhân, chia nhanh các tích lặp lại cùng một thừa số ấy?

## Trực giác và Khám phá

Khi cộng hoặc nhân nhiều số tự nhiên, việc đổi chỗ hoặc bắt cặp khéo léo giống như sắp xếp lại các hộp hàng trước khi cân: tổng khối lượng không đổi nhưng bạn cân nhanh hơn hẳn. Cụ thể, các cặp số "ăn ý" như $$25 \cdot 4 = 100$$, $$125 \cdot 8 = 1\,000$$ hay các số có tổng tròn chục, tròn trăm giúp tính nhẩm chính xác mà không cần đặt tính dài dòng.

Với phép chia $$a : b$$ ($$b \ne 0$$), không phải lúc nào cũng chia vừa khít. Khi chia $$135$$ chiếc kẹo cho $$29$$ bạn, mỗi bạn nhận $$4$$ chiếc và còn dư $$19$$ chiếc (nhỏ hơn $$29$$ nên không thể chia thêm cho mỗi bạn $$1$$ chiếc nữa). Đó chính là bản chất của **phép chia có dư**: số dư bao giờ cũng nhỏ hơn số chia.

Còn khi gặp phép nhân nhiều thừa số giống hệt nhau, chẳng hạn $$2 \cdot 2 \cdot 2 \cdot 2 \cdot 2$$, ta dùng kí hiệu $$2^5$$: số $$2$$ ở dưới gọi là **cơ số** (thừa số được lặp lại), số $$5$$ nhỏ ở trên gọi là **số mũ** (số lần lặp lại).

Tại sao khi nhân hai luỹ thừa cùng cơ số ta lại **cộng** số mũ? Hãy nhìn trực giác:

$$2^3 \cdot 2^2 = \underbrace{(2 \cdot 2 \cdot 2)}_{3 \text{ thừa số}} \cdot \underbrace{(2 \cdot 2)}_{2 \text{ thừa số}} = \underbrace{2 \cdot 2 \cdot 2 \cdot 2 \cdot 2}_{3 + 2 = 5 \text{ thừa số}} = 2^5.$$

Tương tự, khi chia $$2^5 : 2^2$$, ta rút gọn bớt $$2$$ thừa số $$2$$ ở cả hai phía, nên chỉ còn lại $$5 - 2 = 3$$ thừa số $$2$$, tức là $$2^3$$. Riêng trường hợp $$a^m : a^m = 1$$ (với $$a \ne 0$$), theo quy tắc trừ số mũ ta được $$a^{m - m} = a^0$$, đó là lí do toán học quy ước $$a^0 = 1$$ ($$a \ne 0$$).

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Tính chất phép cộng và phép nhân trong $$\mathbb{N}$$).** Với mọi $$a, b, c \in \mathbb{N}$$:

- **Giao hoán:** $$a + b = b + a$$ và $$a \cdot b = b \cdot a$$.
- **Kết hợp:** $$(a + b) + c = a + (b + c)$$ và $$(a \cdot b) \cdot c = a \cdot (b \cdot c)$$.
- **Phân phối của phép nhân đối với phép cộng:** $$a \cdot (b + c) = a \cdot b + a \cdot c$$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phép chia hết và phép chia có dư).** Cho hai số tự nhiên $$a$$ và $$b$$ ($$b \ne 0$$). Luôn tồn tại duy nhất cặp số tự nhiên $$q$$ (thương) và $$r$$ (số dư) sao cho:

$$a = b \cdot q + r \qquad (0 \le r < b).$$

- Nếu $$r = 0$$, ta có **phép chia hết** ($$a : b = q$$).
- Nếu $$r \ne 0$$, ta có **phép chia có dư** ($$a$$ chia $$b$$ được thương $$q$$, dư $$r$$).
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Luỹ thừa bậc $$n$$).** *Luỹ thừa bậc $$n$$ của cơ số $$a$$*, kí hiệu $$a^n$$, là tích của $$n$$ thừa số bằng nhau, mỗi thừa số bằng $$a$$:

$$a^n = \underbrace{a \cdot a \cdots a}_{n \text{ thừa số}} \qquad (n \in \mathbb{N}^*).$$

Trong đó $$a$$ gọi là *cơ số*, $$n$$ gọi là *số mũ*. Quy ước: $$a^1 = a$$ và $$a^0 = 1$$ (với $$a \ne 0$$).
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Nhân và chia hai luỹ thừa cùng cơ số).** Với $$a \ne 0$$ và $$m, n \in \mathbb{N}$$:

- **Nhân hai luỹ thừa cùng cơ số:** $$a^m \cdot a^n = a^{m + n}$$ (giữ nguyên cơ số, cộng các số mũ).
- **Chia hai luỹ thừa cùng cơ số:** $$a^m : a^n = a^{m - n}$$ với $$m \ge n$$ (giữ nguyên cơ số, trừ các số mũ).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp.**
- Nhầm lẫn $$a^n$$ với $$a \cdot n$$: chẳng hạn viết $$2^3 = 2 \cdot 3 = 6$$ (sai; đúng là $$2^3 = 2 \cdot 2 \cdot 2 = 8$$) hoặc $$3^2 = 6$$ (sai; đúng là $$3^2 = 3 \cdot 3 = 9$$).
- Cộng sai khi nhân luỹ thừa: $$2^3 \cdot 2^4 = 4^7$$ (sai — giữ nguyên cơ số $$2$$, đúng phải là $$2^{3+4} = 2^7$$).
- Quên rằng $$a^0 = 1$$ (chứ không phải $$0$$) khi $$a \ne 0$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính hợp lí).** Tính nhanh các biểu thức sau:

1. $$25 \cdot 37 \cdot 4$$
2. $$48 \cdot 73 + 48 \cdot 27$$
3. $$125 \cdot 19 \cdot 8$$

**Lời giải.**

1. $$25 \cdot 37 \cdot 4 = (25 \cdot 4) \cdot 37 = 100 \cdot 37 = 3\,700$$.
2. $$48 \cdot 73 + 48 \cdot 27 = 48 \cdot (73 + 27) = 48 \cdot 100 = 4\,800$$.
3. $$125 \cdot 19 \cdot 8 = (125 \cdot 8) \cdot 19 = 1\,000 \cdot 19 = 19\,000$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phép chia có dư trong thực tế).** Trường tổ chức cho $$135$$ học sinh đi tham quan bằng loại xe $$29$$ chỗ ngồi (không kể tài xế). Cần thuê ít nhất bao nhiêu xe để chở hết số học sinh đó?

**Lời giải.**

Thực hiện phép chia có dư:

$$135 = 29 \cdot 4 + 19.$$

Như vậy $$4$$ xe chỉ chở được $$29 \cdot 4 = 116$$ học sinh, còn dư $$19$$ học sinh chưa có chỗ. Do đó cần thuê thêm $$1$$ xe nữa, tổng cộng ít nhất là $$4 + 1 = 5$$ xe.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Viết kết quả dưới dạng một luỹ thừa và tính giá trị).**

1. $$3^4 \cdot 3^2$$
2. $$5^7 : 5^4$$
3. Tính số tin nhắn ở lượt thứ $$5$$ trong bài toán mở đầu trang: $$2^5$$.

**Lời giải.**

1. $$3^4 \cdot 3^2 = 3^{4 + 2} = 3^6 = 729$$.
2. $$5^7 : 5^4 = 5^{7 - 4} = 5^3 = 125$$.
3. $$2^5 = 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 = 32$$ (tin nhắn).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm số tự nhiên $$x$$ ở số mũ).** Tìm $$x \in \mathbb{N}$$ biết:

1. $$3^{x - 1} = 81$$
2. $$2^x \cdot 2^3 = 128$$

**Lời giải.**

1. Ta viết $$81 = 3 \cdot 3 \cdot 3 \cdot 3 = 3^4$$. Từ $$3^{x - 1} = 3^4$$, suy ra $$x - 1 = 4 \implies x = 5$$.
2. Vế trái bằng $$2^{x + 3}$$, vế phải là $$128 = 2^7$$. Từ $$2^{x + 3} = 2^7$$, suy ra $$x + 3 = 7 \implies x = 4$$.
</div>

## Ứng dụng

- **Khoa học máy tính:** Dung lượng bộ nhớ máy tính đo bằng luỹ thừa của $$2$$: $$1\text{ KiB} = 2^{10} = 1\,024\text{ byte}$$, $$1\text{ MiB} = 2^{20}\text{ byte}$$.
- **Sinh học:** Quá trình nguyên phân của tế bào vi khuẩn cứ sau một chu kì lại nhân đôi số lượng, tạo nên cấp số luỹ thừa $$2^n$$.
- **Kĩ thuật và đo lường:** Trong hệ đo lường quốc tế SI, các tiền tố như ki-lô ($$10^3 = 1\,000$$), mê-ga ($$10^6$$), gi-ga ($$10^9$$) giúp viết gọn các đại lượng rất lớn như khoảng cách giữa các hành tinh hay tốc độ xử lí của bộ vi xử lí.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa nhân và chia hai luỹ thừa cùng cơ số]({{ site.baseurl }}/public/images/chapter12/ex_01_02_powers_nat.svg)

Tính giá trị và viết gọn dưới dạng luỹ thừa (nếu có): $$7^5 : 7^3$$ và $$10^2 \cdot 10^3$$.

<details markdown="1">
<summary>Đáp án</summary>

$$7^5 : 7^3 = 7^{5-3} = 7^2 = 49$$; $$\quad 10^2 \cdot 10^3 = 10^{2+3} = 10^5 = 100\,000$$.

</details>

### Bậc 2: Hiểu khái niệm

Điền vào bảng sau dạng luỹ thừa và giá trị tương ứng (không dùng kí hiệu phép nhân dài):

| Biểu thức | Viết gọn một luỹ thừa | Giá trị |
|---|---|---|
| $$4 \cdot 4 \cdot 4$$ | $$4^3$$ | $$64$$ |
| $$5^2 \cdot 5^1$$ | $$\dots$$ | $$\dots$$ |
| $$6^4 : 6^2$$ | $$\dots$$ | $$\dots$$ |
| $$2026^0 \cdot 3^2$$ | $$3^2$$ | $$\dots$$ |

<details markdown="1">
<summary>Đáp án</summary>

Dòng 2: $$5^3$$, giá trị $$125$$. Dòng 3: $$6^2$$, giá trị $$36$$. Dòng 4: giá trị $$9$$.

</details>

### Bậc 3: Phân tích và Chứng minh

Chứng tỏ rằng tổng $$S = 2 + 2^2 + 2^3 + 2^4$$ chia hết cho $$3$$ mà không cần tính hết giá trị của $$S$$.

<details markdown="1">
<summary>Đáp án</summary>

Nhóm hai số hạng liên tiếp và dùng tính chất phân phối:

$$S = (2 + 2^2) + (2^3 + 2^4) = 2 \cdot (1 + 2) + 2^3 \cdot (1 + 2) = 2 \cdot 3 + 2^3 \cdot 3 = 3 \cdot (2 + 2^3).$$

Vì một thừa số là $$3$$ nên $$S$$ chia hết cho $$3$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh hai số $$2^{30}$$ và $$3^{20}$$ mà không cần tính ra toàn bộ các chữ số của chúng.

<details markdown="1">
<summary>Đáp án</summary>

Ta tách mỗi luỹ thừa về cùng số mũ $$10$$:

$$2^{30} = (2^3)^{10} = 8^{10}, \qquad 3^{20} = (3^2)^{10} = 9^{10}.$$

Vì $$8 < 9$$ nên $$8^{10} < 9^{10}$$, suy ra $$2^{30} < 3^{20}$$.

</details>

### Bậc 5: Khám phá mở rộng

Tính nhanh hiệu $$2^{10} - (2^9 + 2^8 + \dots + 2^1 + 2^0)$$ và từ đó thử dự đoán công thức tổng quát cho $$1 + 2 + 2^2 + \dots + 2^n$$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính $$4^3$$, $$10^4$$ và $$2026^0$$.

<details markdown="1">
<summary>Đáp án</summary>

$$4^3 = 4 \cdot 4 \cdot 4 = 64$$; $$10^4 = 10\,000$$; $$2026^0 = 1$$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm số tự nhiên $$x$$ biết $$2^x = 64$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$64 = 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 = 2^6$$ nên $$x = 6$$.

</details>

**Bài tập 3 (Vận dụng).** Một tế bào vi khuẩn cứ sau $$20$$ phút lại tự tách đôi thành $$2$$ tế bào mới. Ban đầu có $$1$$ tế bào. Sau $$2$$ giờ có tất cả bao nhiêu tế bào?

<details markdown="1">
<summary>Đáp án</summary>

$$2$$ giờ $$= 120$$ phút, nên có $$120 : 20 = 6$$ lần tách đôi. Số tế bào sau $$2$$ giờ là $$2^6 = 64$$ (tế bào).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Vận dụng tính chất giao hoán, kết hợp, phân phối giúp nhóm các cặp số tròn chục, tròn trăm để tính nhẩm nhanh.
- Trong phép chia có dư $$a = b \cdot q + r$$, số dư luôn thoả mãn $$0 \le r < b$$.
- $$a^n$$ là tích $$n$$ thừa số $$a$$; khi nhân cùng cơ số ta cộng số mũ ($$a^m \cdot a^n = a^{m+n}$$), khi chia cùng cơ số ta trừ số mũ ($$a^m : a^n = a^{m-n}$$ với $$a \ne 0, m \ge n$$) và $$a^0 = 1$$ ($$a \ne 0$$).
</div>
