---
layout: post
title: "Hệ thức giữa cạnh và góc trong tam giác vuông"
chapter: '39'
order: 2
lang: vi
categories:
- chapter39
lesson_type: required
excerpt: "Công thức tính cạnh góc vuông qua cạnh huyền và cạnh góc vuông còn lại; bài toán giải tam giác vuông."
---

Khi đã biết định nghĩa $$\sin, \cos, \tan, \cot$$, chỉ cần biết một cạnh và một góc nhọn của tam giác vuông (hoặc biết hai cạnh), ta có thể tìm ra **toàn bộ các cạnh và các góc còn lại** — bài toán đó gọi là **giải tam giác vuông**. Đây là liên kết trực tiếp biến các tỉ số lượng giác trừu tượng thành công cụ tính kích thước trong hình học và kĩ thuật.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phát biểu và chứng minh $$4$$ hệ thức liên hệ giữa cạnh và góc trong tam giác vuông;
- giải tam giác vuông thành thạo trong hai trường hợp cơ bản: biết **hai cạnh**, hoặc biết **một cạnh và một góc nhọn**;
- sử dụng máy tính cầm tay để tính giá trị lượng giác của góc bất kì và tìm góc nhọn khi biết giá trị lượng giác;
- biết kẻ thêm đường cao để đưa bài toán tam giác thường về tam giác vuông (tính cạnh, đường cao, diện tích $$S = \dfrac{1}{2}ab\sin C$$).

</div>

## Bài toán mở đầu

Để thiết kế một cầu trượt nước thẳng trong công viên, kĩ sư cần mặt trượt dài vừa đủ để đạt độ cao $$4\text{ m}$$ so với mặt hồ, đồng thời góc nghiêng của máng trượt so với mặt nước nằm ngang phải đúng $$30^\circ$$ để bảo đảm tốc độ trượt an toàn. Trước khi cắt vật liệu, kĩ sư cần biết chính xác chiều dài của máng trượt và khoảng cách chiếm chỗ theo phương ngang.

Lúc này, ta chỉ biết độ dài một cạnh góc vuông ($$4\text{ m}$$) và một góc nhọn ($$30^\circ$$) của tam giác vuông.

**Câu hỏi:** Làm thế nào từ định nghĩa $$\sin, \cos, \tan, \cot$$, ta viết nhanh được công thức tính trực tiếp một cạnh bất kì của tam giác vuông mà không cần lập lại tỉ số từ đầu mỗi lần giải toán?

## Trực giác và Khám phá

Thực chất, các hệ thức giữa cạnh và góc trong tam giác vuông **không phải công thức mới** — chúng chỉ là kết quả của phép **nhân chéo** từ định nghĩa $$\sin, \cos, \tan, \cot$$!

Xét $$\triangle ABC$$ vuông tại $$A$$ (cạnh huyền $$a = BC$$, cạnh góc vuông $$b = AC$$, $$c = AB$$). Chẳng hạn:
- Từ $$\sin B = \dfrac{b}{a}$$, nhân cả hai vế với $$a$$ ta thu ngay $$b = a \sin B$$.
- Từ $$\tan B = \dfrac{b}{c}$$, nhân cả hai vế với $$c$$ ta thu ngay $$b = c \tan B$$.

Một câu hỏi tự nhiên tiếp theo là: **Cần biết ít nhất bao nhiêu thông tin để giải được một tam giác vuông?**
Một tam giác vuông có $$6$$ yếu tố ($$3$$ cạnh và $$3$$ góc), trong đó góc vuông $$90^\circ$$ đã biết sẵn. Nếu ta chỉ biết thêm **hai góc nhọn** (ví dụ $$30^\circ$$ và $$60^\circ$$), có vô số tam giác đồng dạng lớn nhỏ khác nhau cùng thỏa mãn — ta không thể tìm được độ dài cạnh nào cả! Ngược lại, chỉ cần biết thêm **$$2$$ yếu tố trong đó có ít nhất $$1$$ cạnh** (hoặc $$2$$ cạnh, hoặc $$1$$ cạnh và $$1$$ góc nhọn), hình dạng và kích thước tam giác vuông được xác định duy nhất.

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lí (Hệ thức giữa cạnh và góc trong tam giác vuông).**
Trong tam giác vuông $$ABC$$ vuông tại $$A$$ (cạnh huyền $$a = BC$$, hai cạnh góc vuông $$b = AC$$ và $$c = AB$$):

1. Mỗi **cạnh góc vuông** bằng cạnh huyền nhân với $$\sin$$ góc đối hoặc nhân với $$\cos$$ góc kề:
   $$b = a \sin B = a \cos C, \qquad c = a \sin C = a \cos B.$$
2. Mỗi **cạnh góc vuông** bằng cạnh góc vuông kia nhân với $$\tan$$ góc đối hoặc nhân với $$\cot$$ góc kề:
   $$b = c \tan B = c \cot C, \qquad c = b \tan C = b \cot B.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Theo định nghĩa tỉ số lượng giác của góc nhọn trong $$\triangle ABC$$ vuông tại $$A$$:
$$\sin B = \dfrac{b}{a}, \quad \cos C = \dfrac{b}{a} \implies b = a \sin B = a \cos C.$$
Tương tự, $$\sin C = \dfrac{c}{a} = \cos B \implies c = a \sin C = a \cos B$$.
Với hai cạnh góc vuông:
$$\tan B = \dfrac{b}{c}, \quad \cot C = \dfrac{b}{c} \implies b = c \tan B = c \cot C,$$
và $$\tan C = \dfrac{c}{b} = \cot B \implies c = b \tan C = b \cot B$$. $$\blacksquare$$
</div>

<div class="textbook-definition" markdown="1">
**Khái niệm (Giải tam giác vuông).**
**Giải tam giác vuông** là tìm tất cả độ dài các cạnh và số đo các góc chưa biết của tam giác vuông đó khi biết trước độ dài hai cạnh hoặc biết độ dài một cạnh và số đo một góc nhọn.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Nhầm nhân với chia khi tìm cạnh huyền:** Muốn tìm cạnh góc vuông từ cạnh huyền thì **nhân** ($$\text{cạnh góc vuông} = \text{huyền} \cdot \sin\text{ đối}$$); nhưng muốn tìm **cạnh huyền** khi biết cạnh góc vuông thì phải **chia** ($$\text{huyền} = \dfrac{\text{cạnh góc vuông}}{\sin\text{ đối}}$$), vì cạnh huyền luôn dài hơn cạnh góc vuông!
- **Làm tròn trung gian quá sớm:** Khi tìm góc hoặc cạnh ở bước 1 rồi dùng tiếp cho bước 2, không nên lấy kết quả đã làm tròn để tính tiếp mà hãy dùng trực tiếp dữ kiện ban đầu hoặc giữ nhiều chữ số thập phân ở bước trung gian.
- **Nhầm phím tính góc trên máy tính cầm tay:** Để tìm góc nhọn $$B$$ khi biết $$\sin B = 0{,}6$$, phải bấm `SHIFT` + `sin` (tức $$\sin^{-1}(0{,}6)$$), không bấm $$\sin(0{,}6)$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Biết cạnh huyền và một góc nhọn).** Giải tam giác vuông $$ABC$$ vuông tại $$A$$ biết cạnh huyền $$BC = 10\text{ cm}$$ và $$\widehat{B} = 30^\circ$$.

**Lời giải.**
- Vì $$\triangle ABC$$ vuông tại $$A$$ nên $$\widehat{C} = 90^\circ - \widehat{B} = 90^\circ - 30^\circ = 60^\circ$$.
- Tính hai cạnh góc vuông:
  $$AC = BC \cdot \sin B = 10 \cdot \sin 30^\circ = 10 \cdot \dfrac{1}{2} = 5\text{ (cm)},$$
  $$AB = BC \cdot \cos B = 10 \cdot \cos 30^\circ = 10 \cdot \dfrac{\sqrt{3}}{2} = 5\sqrt{3}\text{ (cm)} \approx 8{,}66\text{ cm}.$$

Vậy tam giác có $$\widehat{C} = 60^\circ$$, $$AC = 5\text{ cm}$$ và $$AB = 5\sqrt{3}\text{ cm}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Biết một cạnh góc vuông và một góc nhọn bất kì).** Giải tam giác vuông $$ABC$$ vuông tại $$A$$ biết $$AB = 7\text{ cm}$$ và $$\widehat{C} = 38^\circ$$ (làm tròn độ dài đến hàng phần trăm).

**Lời giải.**
- Số đo góc nhọn còn lại: $$\widehat{B} = 90^\circ - 38^\circ = 52^\circ$$.
- Tính cạnh góc vuông $$AC$$ (đối diện góc $$B$$, kề góc $$C$$):
  $$AC = AB \cdot \tan B = 7 \cdot \tan 52^\circ \approx 7 \cdot 1{,}2799 \approx 8{,}96\text{ (cm)}.$$
- Tính cạnh huyền $$BC$$ (dùng $$AB = BC \cdot \sin C$$):
  $$BC = \dfrac{AB}{\sin C} = \dfrac{7}{\sin 38^\circ} \approx \dfrac{7}{0{,}6157} \approx 11{,}37\text{ (cm)}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Biết hai cạnh, tìm cạnh và góc còn lại).** Giải tam giác vuông $$DEF$$ vuông tại $$D$$ biết $$DE = 5\text{ cm}$$ và cạnh huyền $$EF = 13\text{ cm}$$ (làm tròn số đo góc đến độ).

**Lời giải.**
- Áp dụng định lí Pythagore:
  $$DF = \sqrt{EF^2 - DE^2} = \sqrt{13^2 - 5^2} = \sqrt{169 - 25} = 12\text{ (cm)}.$$
- Tính $$\widehat{F}$$: $$\sin F = \dfrac{DE}{EF} = \dfrac{5}{13} \implies \widehat{F} \approx 23^\circ$$ (chính xác hơn là $$22{,}62^\circ$$).
- Suy ra $$\widehat{E} = 90^\circ - \widehat{F} \approx 90^\circ - 23^\circ = 67^\circ$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Kẻ đường cao đưa tam giác thường về tam giác vuông).** Cho $$\triangle ABC$$ nhọn có $$AB = 6\text{ cm}$$, $$AC = 8\text{ cm}$$ và $$\widehat{A} = 60^\circ$$. Tính đường cao $$BH$$ ($$H \in AC$$), diện tích $$\triangle ABC$$ và độ dài cạnh $$BC$$ (làm tròn kết quả thập phân đến hàng phần trăm).

**Lời giải.**
- Kẻ đường cao $$BH \perp AC$$. Trong tam giác vuông $$ABH$$:
  $$BH = AB \cdot \sin 60^\circ = 6 \cdot \dfrac{\sqrt{3}}{2} = 3\sqrt{3} \approx 5{,}20\text{ (cm)},$$
  $$AH = AB \cdot \cos 60^\circ = 6 \cdot \dfrac{1}{2} = 3\text{ (cm)}.$$
- Suy ra $$HC = AC - AH = 8 - 3 = 5\text{ (cm)}$$.
- Diện tích $$\triangle ABC$$:
  $$S_{\triangle ABC} = \dfrac{1}{2} BH \cdot AC = \dfrac{1}{2} \cdot 3\sqrt{3} \cdot 8 = 12\sqrt{3} \approx 20{,}78\text{ (cm}^2\text{)}.$$
- Áp dụng định lí Pythagore trong $$\triangle BHC$$ vuông tại $$H$$:
  $$BC = \sqrt{BH^2 + HC^2} = \sqrt{(3\sqrt{3})^2 + 5^2} = \sqrt{27 + 25} = \sqrt{52} = 2\sqrt{13} \approx 7{,}21\text{ (cm)}.$$
</div>

## Ứng dụng

Hệ thức cạnh – góc là công cụ tính toán nhanh trong thiết kế và hàng hải:

1. **Tính diện tích mảnh đất tam giác khi biết hai cạnh và góc xen giữa:** Tương tự Ví dụ 4, diện tích của mọi tam giác $$ABC$$ luôn tính được bằng công thức $$S = \dfrac{1}{2} b c \sin A$$. Nếu một thửa đất hình tam giác có hai cạnh giáp đường dài $$20\text{ m}$$ và $$15\text{ m}$$, góc kẹp giữa hai cạnh là $$45^\circ$$, diện tích đất là:
   $$S = \dfrac{1}{2} \cdot 20 \cdot 15 \cdot \sin 45^\circ = 150 \cdot \dfrac{\sqrt{2}}{2} = 75\sqrt{2} \approx 106{,}07\text{ m}^2.$$
2. **Định hướng trong hàng hải:** Một con tàu rời cảng chạy thẳng theo hướng lệch $$35^\circ$$ về phía Đông so với hướng Bắc với vận tốc $$20\text{ hải lí/giờ}$$. Sau $$2$$ giờ, tàu đi được $$40$$ hải lí. Độ dịch chuyển của tàu theo phương Bắc và phương Đông lần lượt là:
   $$d_{\text{Bắc}} = 40 \cdot \cos 35^\circ \approx 32{,}77\text{ hải lí}, \qquad d_{\text{Đông}} = 40 \cdot \sin 35^\circ \approx 22{,}94\text{ hải lí}.$$

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa giải tam giác vuông bằng hệ thức cạnh và góc]({{ site.baseurl }}/public/images/chapter39/ex_28_02_solve_right_tri.svg)

1. Cho $$\triangle ABC$$ vuông tại $$A$$ biết cạnh huyền $$BC = 12\text{ cm}$$ và $$\widehat{C} = 45^\circ$$. Tính $$AB$$, $$AC$$ và $$\widehat{B}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\widehat{B} = 90^\circ - 45^\circ = 45^\circ$$ (tam giác vuông cân tại $$A$$).
$$AB = AC = 12 \cdot \sin 45^\circ = 12 \cdot \dfrac{\sqrt{2}}{2} = 6\sqrt{2}\text{ cm} \approx 8{,}49\text{ cm}$$.

</details>

2. Giải tam giác vuông $$ABC$$ vuông tại $$A$$ biết $$AB = 9\text{ cm}, AC = 12\text{ cm}$$ (làm tròn số đo góc đến độ).

<details markdown="1">
<summary>Đáp án</summary>

- Cạnh huyền: $$BC = \sqrt{9^2 + 12^2} = 15\text{ cm}$$.
- $$\tan B = \dfrac{AC}{AB} = \dfrac{12}{9} = \dfrac{4}{3} \implies \widehat{B} \approx 53^\circ$$ (chính xác hơn là $$53{,}13^\circ$$).
- $$\widehat{C} = 90^\circ - \widehat{B} \approx 37^\circ$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa phân biệt nhân hay chia với sin và cos khi tính cạnh huyền]({{ site.baseurl }}/public/images/chapter39/ex_28_02_divide_trap.svg)

3. Trong $$\triangle ABC$$ vuông tại $$A$$ biết $$AC = 8\text{ cm}$$ và $$\widehat{B} = 40^\circ$$. Để tính cạnh huyền $$BC$$, một bạn viết $$BC = 8 \cdot \sin 40^\circ$$, bạn khác viết $$BC = \dfrac{8}{\sin 40^\circ}$$. Ai viết đúng? Giải thích ngắn gọn mà không cần bấm máy tính.

<details markdown="1">
<summary>Đáp án</summary>

Bạn viết $$BC = \dfrac{8}{\sin 40^\circ}$$ là **đúng**. Vì $$AC$$ là cạnh góc vuông đối diện góc $$B$$ nên $$AC = BC \cdot \sin B \implies BC = \dfrac{AC}{\sin B} = \dfrac{8}{\sin 40^\circ}$$. Hơn nữa, vì $$\sin 40^\circ < 1$$ nên phép chia cho số nhỏ hơn $$1$$ mới cho $$BC > 8\text{ cm}$$ (cạnh huyền luôn dài hơn cạnh góc vuông).

</details>

4. Tại sao khi chỉ biết số đo hai góc nhọn của một tam giác vuông (ví dụ $$\widehat{B} = 35^\circ, \widehat{C} = 55^\circ$$), ta không thể giải được tam giác vuông đó?

<details markdown="1">
<summary>Đáp án</summary>

Vì mọi tam giác vuông có hai góc nhọn $$35^\circ$$ và $$55^\circ$$ đều **đồng dạng** với nhau. Có vô số tam giác lớn nhỏ khác nhau cùng có cặp góc nhọn này, nên độ dài ba cạnh không xác định được nếu thiếu ít nhất một dữ kiện về độ dài cạnh.

</details>

### Bậc 3: Phân tích và Chứng minh

5. Cho $$\triangle ABC$$ nhọn có đường cao $$AH = 6\text{ cm}$$, $$\widehat{B} = 60^\circ$$ và $$\widehat{C} = 45^\circ$$. Tính độ dài các cạnh $$AB$$, $$AC$$ và $$BC$$ (làm tròn đến hàng phần trăm nếu cần).

<details markdown="1">
<summary>Đáp án</summary>

- Trong $$\triangle AHB$$ vuông tại $$H$$: $$AB = \dfrac{AH}{\sin 60^\circ} = \dfrac{6}{\sqrt{3}/2} = 4\sqrt{3} \approx 6{,}93\text{ cm}$$; $$\;BH = \dfrac{AH}{\tan 60^\circ} = \dfrac{6}{\sqrt{3}} = 2\sqrt{3} \approx 3{,}46\text{ cm}$$.
- Trong $$\triangle AHC$$ vuông tại $$H$$ có $$\widehat{C} = 45^\circ$$ nên vuông cân: $$HC = AH = 6\text{ cm}$$, và $$AC = 6\sqrt{2} \approx 8{,}49\text{ cm}$$.
- Vậy $$BC = BH + HC = 2\sqrt{3} + 6 \approx 9{,}46\text{ cm}$$.

</details>

6. Chứng minh rằng với mọi tam giác $$ABC$$ có góc $$A$$ nhọn, diện tích tam giác luôn được tính bởi công thức $$S = \dfrac{1}{2} AB \cdot AC \cdot \sin A$$. (Gợi ý: kẻ đường cao từ $$B$$ xuống $$AC$$.)

<details markdown="1">
<summary>Đáp án</summary>

Kẻ đường cao $$BH \perp AC$$ ($$H \in AC$$). Trong $$\triangle ABH$$ vuông tại $$H$$, ta có $$BH = AB \cdot \sin A$$.
Khi đó diện tích tam giác là $$S = \dfrac{1}{2} BH \cdot AC = \dfrac{1}{2} AB \cdot AC \cdot \sin A$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Để tính cạnh $$AC$$ trong $$\triangle ABC$$ vuông tại $$A$$ biết $$AB = 5\text{ cm}$$ và $$\widehat{B} = 37^\circ$$:
   - Cách 1: Dùng hệ thức $$AC = AB \cdot \tan 37^\circ$$.
   - Cách 2: Tính $$BC = \dfrac{AB}{\cos 37^\circ}$$ trước (làm tròn đến $$1$$ chữ số thập phân), rồi dùng Pythagore $$AC = \sqrt{BC^2 - AB^2}$$.
   Cách nào chính xác hơn và nhanh hơn? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

**Cách 1** vừa nhanh hơn vừa chính xác hơn. Cách 1 dùng trực tiếp hai dữ kiện gốc ($$AB$$ và $$\widehat{B}$$) qua một phép nhân duy nhất. Cách 2 phải trải qua hai bước, lại làm tròn $$BC$$ ở bước trung gian khiến sai số bị khuếch đại khi bình phương trong định lí Pythagore.

</details>

8. Trong Ví dụ 4 ($$AB = 6, AC = 8, \widehat{A} = 60^\circ$$), một học sinh không kẻ đường cao từ $$B$$ xuống $$AC$$ mà kẻ đường cao $$CK \perp AB$$ từ $$C$$ xuống $$AB$$. Kết quả diện tích $$\triangle ABC$$ có thay đổi không? Cách kẻ nào cho số đẹp hơn khi tính bằng tay?

<details markdown="1">
<summary>Đáp án</summary>

Diện tích tam giác không đổi (vẫn bằng $$12\sqrt{3}\text{ cm}^2$$). Cả hai cách đều dùng $$\sin 60^\circ$$ và $$\cos 60^\circ$$ nên độ dài tính ra đều đẹp ($$CK = 8\sin 60^\circ = 4\sqrt{3}$$, $$AK = 4$$, $$KB = 2 \implies BC = \sqrt{48 + 4} = \sqrt{52} = 2\sqrt{13}$$).

</details>

### Bậc 5: Khám phá mở rộng

9. Trong Ví dụ 4, ta đã tính được cạnh $$BC = \sqrt{52}$$ của tam giác thường khi biết $$AB = 6, AC = 8$$ và $$\widehat{A} = 60^\circ$$. Hãy thử lặp lại cách kẻ đường cao đó với các chữ tổng quát $$b = AC, c = AB$$ và góc nhọn $$A$$ để tự khám phá xem $$BC^2$$ liên hệ với $$b^2, c^2$$ và $$\cos A$$ như thế nào!

10. Khi giải bài toán Bài 5 ($$\triangle ABC$$ có $$\widehat{B} = 60^\circ, \widehat{C} = 45^\circ$$), giả sử $$\widehat{C}$$ không phải góc nhọn mà là góc tù $$\widehat{C} = 120^\circ$$, thì chân đường cao $$H$$ từ $$A$$ xuống đường thẳng $$BC$$ sẽ nằm ở đâu, và biểu thức tính $$BC$$ từ $$BH$$ và $$HC$$ thay đổi như thế nào?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $$\triangle ABC$$ vuông tại $$A$$ có $$AB = 6\text{ cm}$$ và $$\widehat{B} = 60^\circ$$. Tính cạnh $$AC$$ và $$BC$$.

<details markdown="1">
<summary>Đáp án</summary>

$$AC = AB \cdot \tan 60^\circ = 6\sqrt{3}\text{ cm}$$.
$$BC = \dfrac{AB}{\cos 60^\circ} = \dfrac{6}{0{,}5} = 12\text{ cm}$$.

</details>

**Bài tập 2 (Thông hiểu).** Giải tam giác vuông $$\triangle MNP$$ vuông tại $$M$$ biết $$MN = 4\text{ cm}, MP = 4\sqrt{3}\text{ cm}$$.

<details markdown="1">
<summary>Đáp án</summary>

- Định lí Pythagore: $$NP = \sqrt{4^2 + (4\sqrt{3})^2} = \sqrt{16 + 48} = 8\text{ cm}$$.
- $$\tan P = \dfrac{MN}{MP} = \dfrac{4}{4\sqrt{3}} = \dfrac{\sqrt{3}}{3} \implies \widehat{P} = 30^\circ$$.
- $$\widehat{N} = 90^\circ - 30^\circ = 60^\circ$$.

</details>

**Bài tập 3 (Vận dụng).** Tính diện tích $$\triangle ABC$$ biết $$AB = 8\text{ cm}, AC = 10\text{ cm}$$ và $$\widehat{A} = 30^\circ$$.

<details markdown="1">
<summary>Đáp án</summary>

Kẻ đường cao $$BH \perp AC$$. Trong tam giác vuông $$\triangle ABH$$: $$BH = AB \cdot \sin 30^\circ = 8 \cdot 0{,}5 = 4\text{ cm}$$.
Diện tích $$\triangle ABC$$: $$S = \dfrac{1}{2} BH \cdot AC = \dfrac{1}{2} \cdot 4 \cdot 10 = 20\text{ cm}^2$$.
*(Tổng quát: $$S_{\triangle ABC} = \dfrac{1}{2} ab \sin C$$!)*

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Trong tam giác vuông: **cạnh góc vuông** $$=$$ cạnh huyền $$\times \sin(\text{góc đối}) =$$ cạnh huyền $$\times \cos(\text{góc kề})$$.
- Giữa hai cạnh góc vuông: **cạnh góc vuông** $$=$$ cạnh góc vuông kia $$\times \tan(\text{góc đối}) =$$ cạnh góc vuông kia $$\times \cot(\text{góc kề})$$.
- **Giải tam giác vuông** cần biết ít nhất $$2$$ yếu tố trong đó có tối thiểu $$1$$ cạnh; ưu tiên tính từ dữ kiện gốc để tránh sai số làm tròn trung gian.

</div>
