---
layout: post
title: "Tổng các góc trong tam giác và bất đẳng thức tam giác"
chapter: '24'
order: 1
lang: vi
categories:
- chapter24
lesson_type: required
excerpt: "Định lí tổng ba góc trong tam giác bằng 180 độ, góc ngoài tam giác và bất đẳng thức bộ ba cạnh tam giác."
---

Xé ba góc của bất kì tam giác giấy nào — dù nhọn hoắt, tù hay vuông — rồi ghép chung đỉnh lại, cả ba góc luôn nằm khít trên một đường thẳng ($$180^\circ$$). Không chỉ góc, ba cạnh của tam giác cũng không thể chọn tuỳ ý: tổng hai cạnh bất kì luôn phải lớn hơn cạnh thứ ba.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- chứng minh và áp dụng định lí **tổng ba góc trong tam giác bằng $$180^\circ$$**;
- tính **góc ngoài** của tam giác bằng tổng hai góc trong không kề với nó;
- kiểm tra ba độ dài cho trước có lập thành một tam giác không bằng **bất đẳng thức tam giác**.

</div>

## Bài toán mở đầu

Một người thợ mộc cần đóng khung mái nhà hình tam giác $$\triangle ABC$$. Đứng từ dưới sàn, bác thợ đo được hai góc ở chân mái là $$\widehat{B} = 38^\circ$$ và $$\widehat{C} = 42^\circ$$, nhưng đỉnh mái $$A$$ quá cao nên không thể đưa thước lên đo trực tiếp. Đồng thời, trong kho đang có sẵn ba thanh gỗ dài $$2{,}5\text{ m}$$, $$3{,}2\text{ m}$$ và $$6\text{ m}$$.

**Câu hỏi:** Làm thế nào để bác thợ tính chính xác góc đỉnh $$\widehat{A}$$ mà không cần trèo lên đo, và ba thanh gỗ có sẵn kia có thể ghép vừa khít thành một khung tam giác hay không?

## Trực giác và Khám phá

Tại sao ba góc của *mọi* tam giác — bất kể to nhỏ, nhọn hay tù — luôn cộng lại đúng bằng $$180^\circ$$? Hãy tưởng tượng bạn đang đi dạo dọc theo ba cạnh của một tam giác, bắt đầu từ cạnh đáy hướng sang phải. Khi đi hết vòng quanh tam giác để trở về hướng ban đầu, cơ thể bạn đã xoay tổng cộng một vòng tròn $$360^\circ$$. Tại mỗi đỉnh, góc bạn xoay chính là **góc ngoài** của tam giác. Một cách khác trực quan hơn: nếu kẻ một đường thẳng qua đỉnh $$A$$ song song với đáy $$BC$$, đường thẳng song song đó đóng vai trò như một "chiếc gương" chép nguyên hai góc $$\widehat{B}$$ và $$\widehat{C}$$ lên hai bên đỉnh $$A$$ (ở vị trí so le trong). Ba góc khi đó xếp khít thành một đường thẳng — đúng bằng góc bẹt $$180^\circ$$.

Cũng từ hình ảnh đường thẳng song song ấy, ta thấy ngay bí mật của **góc ngoài**: ở mỗi đỉnh, góc trong và góc ngoài kề bù với nhau nên có tổng bằng $$180^\circ$$. Vì ba góc trong cũng có tổng bằng $$180^\circ$$, phần bù của góc $$\widehat{C}$$ (tức góc ngoài tại $$C$$) bắt buộc phải bằng đúng tổng hai góc còn lại $$\widehat{A} + \widehat{B}$$.

Thế còn độ dài ba cạnh? Hãy nghĩ đến quy tắc tự nhiên nhất: *đường thẳng luôn là đường đi ngắn nhất giữa hai điểm*. Muốn đi từ $$B$$ đến $$C$$, đi thẳng theo cạnh $$BC$$ luôn ngắn hơn đi vòng qua đỉnh $$A$$ theo hai cạnh $$BA + AC$$. Nếu tổng hai cạnh ngắn bằng đúng cạnh dài nhất (như $$2{,}5\text{ m} + 3{,}2\text{ m} = 5{,}7\text{ m} < 6\text{ m}$$, hoặc $$3 + 4 = 7$$), ba thanh gỗ sẽ không thể khép kín hoặc bị duỗi thẳng bẹp xuống một đường thẳng, không tạo thành tam giác được.

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Tổng ba góc của tam giác).** Tổng ba góc của một tam giác bằng $$180^\circ$$:

$$\widehat{A} + \widehat{B} + \widehat{C} = 180^\circ.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Qua đỉnh $$A$$ kẻ đường thẳng $$xy \parallel BC$$.
- Vì $$xy \parallel BC$$ nên $$\widehat{xAB} = \widehat{B}$$ (hai góc so le trong) và $$\widehat{yAC} = \widehat{C}$$ (hai góc so le trong).
- Vì ba góc $$\widehat{xAB}$$, $$\widehat{BAC}$$, $$\widehat{yAC}$$ hợp thành góc bẹt $$\widehat{xAy}$$ nên:

$$\widehat{xAB} + \widehat{BAC} + \widehat{yAC} = 180^\circ.$$

Thay $$\widehat{xAB} = \widehat{B}$$ và $$\widehat{yAC} = \widehat{C}$$ vào, ta được $$\widehat{B} + \widehat{A} + \widehat{C} = 180^\circ$$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Góc ngoài của tam giác).** **Góc ngoài của tam giác** là góc kề bù với một góc của tam giác ấy.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter24/13_01_tong_ba_goc.svg' | relative_url }}" alt="Tam giác ABC và góc ngoài tại đỉnh C" style="max-width:410px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-statement" markdown="1">
**Hệ quả và Tính chất góc ngoài.**
- Trong một **tam giác vuông**, hai góc nhọn **phụ nhau** (có tổng bằng $$90^\circ$$).
- Mỗi **góc ngoài** của một tam giác bằng **tổng hai góc trong không kề với nó**. Do đó, góc ngoài của tam giác lớn hơn mỗi góc trong không kề với nó.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Bất đẳng thức tam giác).** Trong một tam giác, độ dài của một cạnh bất kì luôn **nhỏ hơn tổng** độ dài hai cạnh còn lại và **lớn hơn hiệu** độ dài hai cạnh còn lại:

$$\lvert b - c \rvert < a < b + c.$$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter24/13_01_bat_dang_thuc_tam_giac.svg' | relative_url }}" alt="Bất đẳng thức tam giác" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="content-box insight-box textbook-block" markdown="1">
**Mẹo kiểm tra nhanh.** Cho $$3$$ đoạn thẳng có độ dài dương, ta chỉ cần sắp xếp chúng và kiểm tra xem tổng của **hai đoạn ngắn nhất** có **lớn hơn hẳn** đoạn dài nhất hay không. Ví dụ: $$3\text{ cm}, 4\text{ cm}, 7\text{ cm}$$ không lập thành tam giác vì $$3 + 4 = 7$$ (bị duỗi thẳng hàng!).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Kiểm tra thiếu cặp cạnh:** Thấy $$4 + 9 > 3$$ rồi vội kết luận ba độ dài $$3, 4, 9$$ tạo thành tam giác là sai — vì hai cạnh ngắn nhất có tổng $$3 + 4 = 7 < 9$$.
2. **Nhầm góc ngoài:** Góc đối đỉnh với góc trong không phải là góc ngoài, và góc ngoài bằng tổng hai góc trong *không kề* chứ không phải cộng cả góc kề với nó.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Giải quyết bài toán mở đầu: Biết $$\triangle ABC$$ có $$\widehat{B} = 38^\circ$$ và $$\widehat{C} = 42^\circ$$. Tính $$\widehat{A}$$ và kiểm tra ba thanh gỗ $$2{,}5\text{ m}$$, $$3{,}2\text{ m}$$, $$6\text{ m}$$.

**Lời giải.**
1. Theo định lí tổng ba góc trong $$\triangle ABC$$:

$$\widehat{A} = 180^\circ - (\widehat{B} + \widehat{C}) = 180^\circ - (38^\circ + 42^\circ) = 180^\circ - 80^\circ = 100^\circ.$$

Vậy góc đỉnh mái là $$100^\circ$$ ($$\triangle ABC$$ là tam giác tù).
2. Kiểm tra ba thanh gỗ: hai thanh ngắn hơn có tổng độ dài $$2{,}5 + 3{,}2 = 5{,}7\text{ m} < 6\text{ m}$$. Theo bất đẳng thức tam giác, ba thanh gỗ này **không thể** ghép thành một tam giác (thanh $$6\text{ m}$$ quá dài).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Cho $$\triangle ABC$$ có các góc thoả mãn $$\widehat{A} : \widehat{B} : \widehat{C} = 2 : 3 : 4$$. Tính số đo ba góc của tam giác đó.

**Lời giải.**
Đặt $$\widehat{A} = 2x$$, $$\widehat{B} = 3x$$, $$\widehat{C} = 4x$$ (với $$x > 0$$).
Theo định lí tổng ba góc trong tam giác:

$$2x + 3x + 4x = 180^\circ \implies 9x = 180^\circ \implies x = 20^\circ.$$

Suy ra: $$\widehat{A} = 2 \cdot 20^\circ = 40^\circ$$, $$\widehat{B} = 3 \cdot 20^\circ = 60^\circ$$, $$\widehat{C} = 4 \cdot 20^\circ = 80^\circ$$.
Kiểm tra lại: $$40^\circ + 60^\circ + 80^\circ = 180^\circ$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Cho $$\triangle ABC$$ có góc ngoài tại đỉnh $$C$$ bằng $$125^\circ$$ và $$\widehat{A} - \widehat{B} = 15^\circ$$. Tính ba góc trong của $$\triangle ABC$$.

**Lời giải.**
- Vì góc ngoài tại đỉnh $$C$$ bằng tổng hai góc trong không kề nên:

$$\widehat{A} + \widehat{B} = 125^\circ.$$

- Kết hợp với $$\widehat{A} - \widehat{B} = 15^\circ$$, ta tìm được:

$$\widehat{A} = \frac{125^\circ + 15^\circ}{2} = 70^\circ, \qquad \widehat{B} = 125^\circ - 70^\circ = 55^\circ.$$

- Góc trong tại đỉnh $$C$$ kề bù với góc ngoài nên:

$$\widehat{C} = 180^\circ - 125^\circ = 55^\circ.$$

Vậy $$\widehat{A} = 70^\circ, \widehat{B} = 55^\circ, \widehat{C} = 55^\circ$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4.** Một tam giác có hai cạnh dài $$a = 5\text{ cm}$$ và $$b = 9\text{ cm}$$. Tìm tất cả các giá trị nguyên (đơn vị $$\text{cm}$$) có thể có của cạnh thứ ba $$c$$, từ đó suy ra chu vi nhỏ nhất và lớn nhất có thể của tam giác.

**Lời giải.**
Theo bất đẳng thức tam giác:

$$\lvert 9 - 5 \rvert < c < 9 + 5 \implies 4 < c < 14.$$

Vì $$c$$ là số nguyên nên $$c \in \{5; 6; 7; 8; 9; 10; 11; 12; 13\}$$ (có tất cả $$9$$ giá trị thoả mãn).
- Chu vi nhỏ nhất khi $$c = 5\text{ cm}$$: $$P_{\min} = 5 + 9 + 5 = 19\text{ cm}$$.
- Chu vi lớn nhất khi $$c = 13\text{ cm}$$: $$P_{\max} = 5 + 9 + 13 = 27\text{ cm}$$.
</div>

## Ứng dụng

- **Xây dựng mái nhà và giàn khung:** Thợ mộc và kĩ sư dùng định lí tổng ba góc để suy ra góc cắt ở những vị trí khó đo trực tiếp, đồng thời dùng bất đẳng thức tam giác để kiểm tra kích thước thanh giằng trước khi gia công, tránh lãng phí vật liệu.
- **Quy hoạch giao thông và mạng lưới phân phối:** Nếu ba trạm trung chuyển $$A, B, C$$ không nằm trên một đường thẳng, quãng đường vận chuyển trực tiếp từ $$A$$ đến $$C$$ luôn ngắn hơn đi vòng qua $$B$$ ($$AC < AB + BC$$). Nguyên lí này giúp tối ưu hoá tuyến đường bay và hệ thống cáp viễn thông.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa tam giác vuông DEF và góc ngoài tại F]({{ site.baseurl }}/public/images/chapter24/ex_13_01_right_ext_angle.svg)

1. Cho $$\triangle DEF$$ vuông tại $$D$$ có $$\widehat{E} = 37^\circ$$. Tính số đo $$\widehat{F}$$ và góc ngoài tại đỉnh $$F$$.
2. Bộ ba độ dài nào sau đây có thể là ba cạnh của một tam giác: $$(6\text{ cm}, 8\text{ cm}, 13\text{ cm})$$ hay $$(4\text{ cm}, 5\text{ cm}, 9\text{ cm})$$?

<details markdown="1">
<summary>Đáp án</summary>

1. Vì $$\triangle DEF$$ vuông tại $$D$$ nên $$\widehat{E} + \widehat{F} = 90^\circ \implies \widehat{F} = 90^\circ - 37^\circ = 53^\circ$$. Góc ngoài tại đỉnh $$F$$ bằng $$180^\circ - 53^\circ = 127^\circ$$ (hoặc $$\widehat{D} + \widehat{E} = 90^\circ + 37^\circ = 127^\circ$$).
2. Bộ $$(6\text{ cm}, 8\text{ cm}, 13\text{ cm})$$ lập thành tam giác vì $$6 + 8 = 14 > 13$$. Bộ $$(4\text{ cm}, 5\text{ cm}, 9\text{ cm})$$ không lập thành tam giác vì $$4 + 5 = 9$$.

</details>

### Bậc 2: Hiểu khái niệm

1. Một tam giác có thể có đồng thời **hai góc tù** hoặc **hai góc vuông** được không? Giải thích vì sao.
2. Cho $$\triangle ABC$$ có góc ngoài tại đỉnh $$A$$ bằng $$75^\circ$$. Hỏi $$\triangle ABC$$ là tam giác nhọn, tam giác vuông hay tam giác tù?

<details markdown="1">
<summary>Đáp án</summary>

1. Không. Nếu tam giác có hai góc vuông thì tổng hai góc đã bằng $$180^\circ$$, suy ra góc thứ ba bằng $$0^\circ$$ (vô lí). Nếu có hai góc tù thì tổng hai góc lớn hơn $$180^\circ$$, mâu thuẫn với tổng ba góc bằng $$180^\circ$$.
2. Góc trong tại đỉnh $$A$$ kề bù với góc ngoài nên $$\widehat{A} = 180^\circ - 75^\circ = 105^\circ > 90^\circ$$. Vậy $$\triangle ABC$$ là **tam giác tù**.

</details>

### Bậc 3: Phân tích và Chứng minh

![Minh họa giao điểm I của hai tia phân giác góc B và C]({{ site.baseurl }}/public/images/chapter24/ex_13_01_bisector_bic.svg)

1. Cho $$\triangle ABC$$ có tia phân giác góc $$\widehat{B}$$ và tia phân giác góc $$\widehat{C}$$ cắt nhau tại $$I$$. Chứng minh rằng $$\widehat{BIC} = 90^\circ + \dfrac{\widehat{A}}{2}$$.
2. Lấy một điểm $$M$$ nằm bên trong $$\triangle ABC$$. Chứng minh rằng:

$$MA + MB + MC > \frac{AB + BC + CA}{2}.$$

<details markdown="1">
<summary>Đáp án</summary>

1. Trong $$\triangle BIC$$, ta có $$\widehat{BIC} = 180^\circ - (\widehat{IBC} + \widehat{ICB}) = 180^\circ - \dfrac{\widehat{B} + \widehat{C}}{2}$$.
   Mà $$\widehat{B} + \widehat{C} = 180^\circ - \widehat{A}$$, thay vào ta được:

   $$\widehat{BIC} = 180^\circ - \frac{180^\circ - \widehat{A}}{2} = 180^\circ - 90^\circ + \frac{\widehat{A}}{2} = 90^\circ + \frac{\widehat{A}}{2}.$$

2. Áp dụng bất đẳng thức tam giác cho ba tam giác $$\triangle MAB$$, $$\triangle MBC$$, $$\triangle MCA$$:
   - $$MA + MB > AB$$,
   - $$MB + MC > BC$$,
   - $$MC + MA > CA$$.
   Cộng vế theo vế ba bất đẳng thức trên: $$2(MA + MB + MC) > AB + BC + CA$$. Chia hai vế cho $$2$$ ta có điều phải chứng minh.

</details>

### Bậc 4: So sánh và Tư duy phản biện

![Minh họa bất đẳng thức tam giác (3,4,9) vs (5,7,10)]({{ site.baseurl }}/public/images/chapter24/ex_13_01_triangle_ineq.svg)

1. Bảng dưới đây ghi kết quả kiểm tra hai cách thử bộ ba số $$(a, b, c)$$ của bạn An và bạn Bình. Hãy chỉ ra lỗi lập luận của bạn An và giải thích vì sao cách của bạn Bình chỉ cần đúng $$1$$ phép thử.

| Bộ ba số | Cách của An (thử $$a + b > c$$ bất kì) | Cách của Bình (sắp xếp $$x \le y \le z$$, thử $$x + y > z$$) |
| :--- | :--- | :--- |
| $$(3, 4, 9)$$ | $$4 + 9 = 13 > 3 \implies$$ Kết luận: Có | $$3 + 4 = 7 < 9 \implies$$ Kết luận: Không |
| $$(5, 7, 10)$$ | $$7 + 10 = 17 > 5 \implies$$ Kết luận: Có | $$5 + 7 = 12 > 10 \implies$$ Kết luận: Có |

<details markdown="1">
<summary>Đáp án</summary>

- **Lỗi của An:** Bất đẳng thức tam giác đòi hỏi tổng *hai cạnh bất kì* đều phải lớn hơn cạnh thứ ba (tức cả $$3$$ bất đẳng thức đều phải đúng). An chỉ kiểm tra một cặp chứa sẵn cạnh lớn nhất ($$9$$) nên luôn đúng một cách hiển nhiên và bỏ sót cặp nhỏ nhất $$(3, 4)$$.
- **Vì sao cách của Bình đủ:** Khi đã sắp xếp $$x \le y \le z$$, hai bất đẳng thức $$x + z > y$$ và $$y + z > x$$ luôn tự động đúng vì $$z \ge y$$ và $$z \ge x$$ (với $$x, y, z > 0$$). Do đó chỉ cần kiểm tra duy nhất điều kiện $$x + y > z$$.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu chia một hình tứ giác lồi hoặc ngũ giác lồi thành các tam giác bằng các đường chéo xuất phát từ một đỉnh, em có thể tìm ra công thức tính tổng các góc trong của một đa giác $$n$$ cạnh không?
2. Trên mặt phẳng, tổng ba góc của một tam giác bằng $$180^\circ$$. Nếu vẽ một tam giác lớn trên bề mặt Trái Đất (mặt cầu) — chẳng hạn nối Bắc Cực với hai điểm nằm trên đường Xích đạo — thì tổng ba góc khi đó bằng, lớn hơn hay nhỏ hơn $$180^\circ$$?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $$\triangle ABC$$ có $$\widehat{A} = 65^\circ, \widehat{B} = 45^\circ$$. Tính $$\widehat{C}$$ và góc ngoài tại đỉnh $$C$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\widehat{C} = 180^\circ - (65^\circ + 45^\circ) = 70^\circ$$.
Góc ngoài tại đỉnh $$C$$ bằng $$\widehat{A} + \widehat{B} = 65^\circ + 45^\circ = 110^\circ$$.

</details>

**Bài tập 2 (Thông hiểu).** Bộ ba độ dài nào sau đây có thể là độ dài ba cạnh của một tam giác?
a) $$4\text{ cm}, 5\text{ cm}, 10\text{ cm}$$; $$\quad$$ b) $$5\text{ cm}, 7\text{ cm}, 9\text{ cm}$$.

<details markdown="1">
<summary>Đáp án</summary>

a) Không, vì $$4 + 5 = 9 < 10$$.
b) Có, vì $$5 + 7 = 12 > 9$$.

</details>

**Bài tập 3 (Vận dụng).** Một tam giác có hai cạnh dài $$3\text{ cm}$$ và $$8\text{ cm}$$. Biết độ dài cạnh thứ ba là một số nguyên lẻ (đơn vị $$\text{cm}$$). Tìm độ dài cạnh thứ ba đó.

<details markdown="1">
<summary>Đáp án</summary>

Gọi cạnh thứ ba là $$c$$. Theo bất đẳng thức tam giác: $$8 - 3 < c < 8 + 3 \implies 5 < c < 11$$.
Vì $$c$$ là số nguyên lẻ nên $$c \in \{7; 9\}$$ (tức $$7\text{ cm}$$ hoặc $$9\text{ cm}$$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tổng ba góc trong tam giác:** $$\widehat{A} + \widehat{B} + \widehat{C} = 180^\circ$$. Trong tam giác vuông, hai góc nhọn phụ nhau ($$90^\circ$$).
- **Góc ngoài tam giác:** bằng tổng hai góc trong không kề với nó.
- **Bất đẳng thức tam giác:** $$\lvert b - c \rvert < a < b + c$$. Ba số dương lập thành ba cạnh tam giác khi và chỉ khi tổng hai số nhỏ hơn lớn hơn số lớn nhất.
</div>
