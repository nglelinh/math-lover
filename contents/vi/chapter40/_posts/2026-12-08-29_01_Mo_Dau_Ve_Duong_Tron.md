---
layout: post
title: "Mở đầu về đường tròn"
chapter: '40'
order: 1
lang: vi
categories:
- chapter40
lesson_type: required
excerpt: "Định nghĩa đường tròn, vị trí của điểm đối với đường tròn, tâm đối xứng và trục đối xứng của đường tròn."
---

Trong muôn vàn hình học phẳng, **đường tròn** là hình cân đối hoàn hảo nhất: quay quanh tâm một góc bất kì hay gấp đôi theo bất kì đường kính nào, đường tròn vẫn trùng khít lên chính nó. Nhờ sự đối xứng tuyệt đối ấy, bánh xe có thể lăn êm trên mặt đường và mọi phép dựng hình cổ điển bằng thước và compa đều xoay quanh đường tròn.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phát biểu định nghĩa đường tròn và xác định vị trí tương đối của một điểm (nằm trong, nằm trên, nằm ngoài) đối với đường tròn $$(O; R)$$ qua khoảng cách $$OM$$ và bán kính $$R$$;
- nhận biết và vận dụng tính chất **tâm đối xứng** (chính là tâm $$O$$) và **trục đối xứng** (mọi đường kính) của đường tròn;
- chứng minh nhiều điểm (ba hoặc bốn điểm) cùng nằm trên một đường tròn bằng cách chỉ ra chúng cách đều một điểm cố định.

</div>

## Bài toán mở đầu

Một chiếc đồng hồ treo tường hình tròn có tâm $$O$$ và bán kính $$R = 20\text{ cm}$$. Khi xây dựng hệ thống phát sóng Wi-Fi tại một hội trường, kĩ sư đặt bộ phát tại điểm $$O$$ với vùng phủ sóng là hình tròn bán kính $$20\text{ m}$$. Ba học sinh An, Bình, Chi ngồi ở các vị trí $$A, B, C$$ có khoảng cách tới bộ phát lần lượt là $$OA = 14\text{ m}$$, $$OB = 20\text{ m}$$ và $$OC = 25\text{ m}$$.

**Câu hỏi:** Chỉ bằng phép so sánh khoảng cách với $$20\text{ m}$$, làm sao biết ngay bạn nào đang đứng trong vùng phủ sóng, bạn nào đứng đúng trên ranh giới, và bạn nào đứng ngoài vùng phủ sóng? Nếu cả bốn góc của một sân khấu hình chữ nhật cần được đặt vừa khít lên một vòng tròn đèn LED, tâm vòng tròn đó phải đặt ở đâu?

## Trực giác và Khám phá

Để tạo ra một đường tròn trên giấy, em chỉ cần ghim cố định đầu nhọn của compa tại tâm $$O$$, mở hai chân compa một khoảng đúng bằng $$R$$, rồi quay đầu chì một vòng. Tất cả các điểm mà đầu chì đi qua đều có chung một tính chất duy nhất: **khoảng cách tới $$O$$ luôn bằng đúng $$R$$**.

Từ hình ảnh compa đó, ta thấy ngay ba khả năng cho một điểm $$M$$ bất kì trên mặt phẳng:
- Nếu $$OM < R$$: điểm $$M$$ nằm **gần tâm hơn** đầu chì, tức là nằm **bên trong** đường tròn.
- Nếu $$OM = R$$: điểm $$M$$ nằm **đúng trên nét vẽ**, tức là **thuộc** đường tròn.
- Nếu $$OM > R$$: điểm $$M$$ nằm **xa tâm hơn** đầu chì, tức là nằm **bên ngoài** đường tròn.

Cũng chính vì mọi điểm trên đường tròn đều cách đều tâm $$O$$ một khoảng $$R$$, nên:
- Nếu lấy một điểm $$A \in (O; R)$$ rồi lấy đối xứng qua $$O$$ sang phía bên kia, điểm $$A'$$ vẫn cách $$O$$ một khoảng $$OA' = OA = R$$, nên $$A'$$ cũng nằm trên đường tròn. Vậy $$O$$ là **tâm đối xứng**.
- Nếu gấp tờ giấy theo một đường thẳng bất kì đi qua $$O$$ (chứa một đường kính), hai nửa đường tròn sẽ chồng khít lên nhau từng điểm một. Vậy **mọi đường kính** đều là **trục đối xứng** của đường tròn.

<div class="content-box insight-box textbook-block" markdown="1">
**Chìa khoá chứng minh nhiều điểm cùng thuộc một đường tròn:**
Muốn chứng minh các điểm $$A, B, C, D$$ cùng nằm trên một đường tròn, ta chỉ cần tìm một điểm $$O$$ sao cho $$OA = OB = OC = OD$$. Trong hình học lớp 9, điểm $$O$$ thường là **trung điểm của cạnh huyền chung** (với hai tam giác vuông) hoặc **giao điểm hai đường chéo** (với hình chữ nhật, hình vuông).
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đường tròn).** **Đường tròn tâm $$O$$ bán kính $$R$$** (với $$R > 0$$), kí hiệu là $$(O; R)$$ hoặc $$(O)$$, là hình gồm tất cả các điểm cách điểm $$O$$ một khoảng bằng $$R$$.
</div>

<div class="textbook-statement" markdown="1">
**Tính chất 1 (Vị trí tương đối của một điểm đối với đường tròn).** Cho đường tròn $$(O; R)$$ và điểm $$M$$ bất kì trong mặt phẳng:

| Vị trí của điểm $$M$$ đối với $$(O; R)$$ | Hệ thức giữa $$OM$$ và $$R$$ |
|---|---|
| Điểm $$M$$ nằm **bên trong** đường tròn | $$OM < R$$ |
| Điểm $$M$$ nằm **trên** (thuộc) đường tròn | $$OM = R$$ |
| Điểm $$M$$ nằm **bên ngoài** đường tròn | $$OM > R$$ |

</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter40/29_01_duong_tron.svg' | relative_url }}" alt="Đường tròn tâm O bán kính R và vị trí điểm" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Tính đối xứng của đường tròn).**
1. Đường tròn là hình có **tâm đối xứng**: tâm của đường tròn là tâm đối xứng duy nhất của nó.
2. Đường tròn là hình có **trục đối xứng**: bất kì **đường thẳng nào đi qua tâm** (chứa đường kính) đều là trục đối xứng của đường tròn.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi thường gặp cần tránh:**
1. **Nhầm lẫn "đường tròn" và "hình tròn":** **Đường tròn** $$(O; R)$$ chỉ là phần viền gồm các điểm cách $$O$$ đúng bằng $$R$$ ($$OM = R$$). Còn **hình tròn** gồm cả đường tròn và phần mặt phẳng bên trong nó ($$OM \le R$$).
2. **Nói "đường tròn có vô số tâm đối xứng":** Sai! Đường tròn có **vô số trục đối xứng** (mọi đường thẳng qua tâm), nhưng chỉ có **duy nhất một tâm đối xứng** là tâm $$O$$.
3. **Quên chỉ rõ tâm và bán kính khi kết luận:** Khi chứng minh bốn điểm $$A, B, C, D$$ cùng thuộc một đường tròn, cần nêu rõ: *"cùng thuộc đường tròn tâm $$O$$, bán kính $$R = \dots$$"* (hoặc đường kính $$BC$$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Chứng minh 4 đỉnh hình chữ nhật thuộc một đường tròn).** Cho hình chữ nhật $$ABCD$$ có $$AB = 6\text{ cm}, BC = 8\text{ cm}$$. Chứng minh $$4$$ đỉnh $$A, B, C, D$$ cùng thuộc một đường tròn và tính bán kính của đường tròn đó.

**Lời giải.** Gọi $$O$$ là giao điểm hai đường chéo $$AC$$ và $$BD$$ của hình chữ nhật $$ABCD$$.
Theo tính chất hình chữ nhật, hai đường chéo bằng nhau và cắt nhau tại trung điểm mỗi đường, nên:

$$OA = OB = OC = OD = \dfrac{AC}{2}.$$

Áp dụng định lí Pythagore trong $$\triangle ABC$$ vuông tại $$B$$:

$$AC = \sqrt{AB^2 + BC^2} = \sqrt{6^2 + 8^2} = \sqrt{36 + 64} = 10\text{ cm}.$$

Vậy $$4$$ điểm $$A, B, C, D$$ cùng thuộc đường tròn tâm $$O$$, bán kính $$R = \dfrac{10}{2} = 5\text{ cm}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Sử dụng tam giác có các đường cao).** Cho tam giác nhọn $$ABC$$ có hai đường cao $$BE$$ và $$CF$$ ($$E \in AC, F \in AB$$). Chứng minh rằng bốn điểm $$B, C, E, F$$ cùng nằm trên một đường tròn. Xác định tâm và bán kính của đường tròn đó.

**Lời giải.** Gọi $$M$$ là trung điểm của cạnh $$BC$$.
- Xét $$\triangle BEC$$ vuông tại $$E$$ ($$BE \perp AC$$), có $$EM$$ là đường trung tuyến ứng với cạnh huyền $$BC$$, nên $$ME = \dfrac{1}{2}BC$$.
- Xét $$\triangle BFC$$ vuông tại $$F$$ ($$CF \perp AB$$), có $$FM$$ là đường trung tuyến ứng với cạnh huyền $$BC$$, nên $$MF = \dfrac{1}{2}BC$$.

Mặt khác $$MB = MC = \dfrac{1}{2}BC$$. Suy ra $$MB = MC = ME = MF = \dfrac{1}{2}BC$$.
Vậy bốn điểm $$B, C, E, F$$ cùng thuộc đường tròn tâm $$M$$ (trung điểm của $$BC$$), bán kính $$R = \dfrac{BC}{2}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Vị trí của điểm trên mặt phẳng toạ độ đối với đường tròn).** Trên mặt phẳng toạ độ $$Oxy$$, xét đường tròn $$(O; 5)$$ (tâm tại gốc toạ độ $$O(0; 0)$$, bán kính $$R = 5$$). Xác định vị trí của các điểm $$A(3; 4)$$, $$B(-2; 4)$$ và $$C(4; 4)$$ đối với đường tròn $$(O; 5)$$.

**Lời giải.** Tính khoảng cách từ $$O(0; 0)$$ đến từng điểm bằng định lí Pythagore:
- $$OA = \sqrt{3^2 + 4^2} = \sqrt{25} = 5 = R \implies$$ điểm $$A$$ nằm **trên** đường tròn $$(O; 5)$$.
- $$OB = \sqrt{(-2)^2 + 4^2} = \sqrt{20} \approx 4{,}47 < 5 = R \implies$$ điểm $$B$$ nằm **bên trong** đường tròn $$(O; 5)$$.
- $$OC = \sqrt{4^2 + 4^2} = \sqrt{32} \approx 5{,}66 > 5 = R \implies$$ điểm $$C$$ nằm **bên ngoài** đường tròn $$(O; 5)$$.
</div>

## Ứng dụng

Tính chất đối xứng và định nghĩa đường tròn là nền tảng cho rất nhiều thiết kế kĩ thuật:

- **Cơ khí và Giao thông:** Bánh xe ô tô, bánh răng đồng hồ, ổ bi (vòng bi) đều có dạng đường tròn để khi quay quanh tâm $$O$$, khoảng cách từ tâm đến mặt đường luôn bằng $$R$$, giúp chuyển động êm ái không bị xóc.
- **Viễn thông và Hàng hải:** Trạm thu phát sóng (BTS), radar hàng hải hay vùng ảnh hưởng của tâm bão đều được mô hình hoá thành hình tròn $$(O; R)$$ trên bản đồ; chỉ cần đo khoảng cách $$OM$$ tới tâm $$O$$ là biết ngay một địa điểm có nằm trong vùng an toàn hay vùng phủ sóng không.
- **Kiến trúc và Nghệ thuật:** Các mái vòm, hoa văn cửa sổ tròn (rose window) trong kiến trúc cổ điển khai thác triệt để tính đối xứng tâm và trục đối xứng của đường tròn để tạo sự cân bằng thị giác.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa vị trí tương đối của điểm so với đường tròn (O; 10)]({{ site.baseurl }}/public/images/chapter40/ex_29_01_point_circle_pos.svg)

**Bài 1.** Trên mặt phẳng toạ độ $$Oxy$$, cho đường tròn tâm $$O(0; 0)$$ bán kính $$R = 10$$. Hãy kiểm tra xem các điểm $$M(6; -8)$$, $$N(-5; 7)$$, $$P(9; 5)$$ nằm trong, nằm trên hay nằm ngoài đường tròn $$(O; 10)$$.

<details markdown="1">
<summary>Đáp án</summary>

- $$OM = \sqrt{6^2 + (-8)^2} = \sqrt{100} = 10 = R \implies M$$ nằm **trên** đường tròn.
- $$ON = \sqrt{(-5)^2 + 7^2} = \sqrt{74} < 10 = R \implies N$$ nằm **bên trong** đường tròn.
- $$OP = \sqrt{9^2 + 5^2} = \sqrt{106} > 10 = R \implies P$$ nằm **bên ngoài** đường tròn.

</details>

**Bài 2.** Cho hình vuông $$ABCD$$ có cạnh bằng $$4\text{ cm}$$. Chứng minh bốn đỉnh $$A, B, C, D$$ cùng thuộc một đường tròn và tính bán kính đường tròn đó.

<details markdown="1">
<summary>Đáp án</summary>

Gọi $$O$$ là giao điểm hai đường chéo $$AC$$ và $$BD$$. Vì $$ABCD$$ là hình vuông nên $$OA = OB = OC = OD = \dfrac{AC}{2}$$.
Ta có $$AC = \sqrt{4^2 + 4^2} = \sqrt{32} = 4\sqrt{2}\text{ cm}$$.
Vậy $$4$$ đỉnh cùng thuộc đường tròn tâm $$O$$, bán kính $$R = \dfrac{4\sqrt{2}}{2} = 2\sqrt{2}\text{ cm}$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa đường tròn ngoại tiếp hình vuông ABCD cạnh 4 cm]({{ site.baseurl }}/public/images/chapter40/ex_29_01_square_circumcircle.svg)

**Bài 3.** Cho đường tròn $$(O; 4\text{ cm})$$ và đường thẳng $$d$$ là một trục đối xứng của đường tròn.
a) Đường thẳng $$d$$ có đặc điểm gì đối với điểm $$O$$?
b) Lấy điểm $$M$$ sao cho $$OM = 3\text{ cm}$$, gọi $$M'$$ là điểm đối xứng của $$M$$ qua $$d$$. Hỏi $$M'$$ nằm trong, trên hay ngoài đường tròn $$(O; 4\text{ cm})$$?

<details markdown="1">
<summary>Đáp án</summary>

a) Mọi trục đối xứng của đường tròn đều **đi qua tâm $$O$$** (chứa một đường kính).
b) Vì $$d$$ đi qua $$O$$ nên điểm đối xứng của $$O$$ qua $$d$$ là chính $$O$$. Phép đối xứng trục bảo toàn khoảng cách, suy ra $$OM' = OM = 3\text{ cm} < 4\text{ cm}$$, nên $$M'$$ vẫn nằm **bên trong** đường tròn.

</details>

**Bài 4.** Cho tam giác $$ABC$$ cân tại $$A$$ có góc ở đỉnh $$\widehat{BAC} = 90^\circ$$ và $$AB = 6\text{ cm}$$. Xác định tâm và bán kính đường tròn đi qua cả ba đỉnh $$A, B, C$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$\triangle ABC$$ vuông tại $$A$$ nên tâm đường tròn ngoại tiếp là **trung điểm $$M$$ của cạnh huyền $$BC$$**.
Ta có $$BC = \sqrt{6^2 + 6^2} = 6\sqrt{2}\text{ cm}$$, suy ra bán kính $$R = \dfrac{BC}{2} = 3\sqrt{2}\text{ cm}$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Cho hình thang cân $$ABCD$$ ($$AB \parallel CD$$, $$AD = BC$$) có $$\widehat{ADC} = 60^\circ$$, $$CD = 10\text{ cm}$$ và $$AD = 5\text{ cm}$$. Chứng minh rằng bốn đỉnh $$A, B, C, D$$ cùng thuộc một đường tròn và tính bán kính đường tròn đó.

<details markdown="1">
<summary>Đáp án</summary>

Gọi $$M$$ là trung điểm của đáy $$CD$$, suy ra $$MD = MC = 5\text{ cm}$$.
Xét $$\triangle AMD$$ có $$MD = AD = 5\text{ cm}$$ và $$\widehat{ADM} = 60^\circ$$, nên $$\triangle AMD$$ là tam giác đều $$\implies MA = 5\text{ cm}$$.
Tương tự, $$\widehat{BCD} = \widehat{ADC} = 60^\circ$$ và $$MC = BC = 5\text{ cm}$$ nên $$\triangle BMC$$ cũng là tam giác đều $$\implies MB = 5\text{ cm}$$.
Vậy $$MA = MB = MC = MD = 5\text{ cm}$$, suy ra bốn điểm $$A, B, C, D$$ cùng thuộc đường tròn tâm $$M$$ (trung điểm $$CD$$), bán kính $$R = 5\text{ cm}$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 6.** Hai bạn thảo luận về tâm và trục đối xứng của hình thoi $$ABCD$$ (không phải hình vuông) và đường tròn $$(O; R)$$:
- Hình thoi có hai trục đối xứng (hai đường chéo), còn đường tròn có vô số trục đối xứng.
- Theo em, một hình bình hành không phải hình chữ nhật có thể nội tiếp được một đường tròn (tức $$4$$ đỉnh cùng nằm trên một đường tròn) hay không? Giải thích vì sao.

<details markdown="1">
<summary>Đáp án</summary>

**Không thể.** Giả sử $$4$$ đỉnh của hình bình hành $$ABCD$$ cùng nằm trên một đường tròn tâm $$I$$. Khi đó $$I$$ cách đều $$A, C$$ (nên nằm trên trung trực $$AC$$) và cách đều $$B, D$$ (nên nằm trên trung trực $$BD$$). Hơn nữa, bằng tính chất đối xứng, tâm $$I$$ của hình bình hành chính là giao điểm $$O$$ của hai đường chéo. Khi đó $$OA = OB = OC = OD \implies AC = BD$$, buộc hình bình hành phải là **hình chữ nhật** (mâu thuẫn giả thiết!).

</details>

### Bậc 5: Khám phá mở rộng

**Bài 7 (Câu hỏi mở).** Một người thợ mộc nhặt được một mảnh gỗ hình tròn bị vỡ mất một phần (chỉ còn lại một phần đường viền cong, không còn tâm). Bằng thước thẳng và compa, làm thế nào để người thợ đó tìm lại được đúng vị trí tâm $$O$$ của chiếc đĩa tròn ban đầu?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho đường tròn $$(O; 5\text{ cm})$$ và ba điểm $$A, B, C$$ thoả mãn $$OA = 3\text{ cm}, OB = 5\text{ cm}, OC = 7\text{ cm}$$. Nêu vị trí của mỗi điểm đối với $$(O; 5\text{ cm})$$.

<details markdown="1">
<summary>Đáp án</summary>

$$A$$ nằm bên trong đường tròn ($$3 < 5$$); $$B$$ nằm trên đường tròn ($$5 = 5$$); $$C$$ nằm bên ngoài đường tròn ($$7 > 5$$).

</details>

**Bài tập 2 (Thông hiểu).** Cho hai tam giác vuông $$\triangle ABC$$ và $$\triangle DBC$$ có chung cạnh huyền $$BC$$. Chứng minh bốn điểm $$A, B, C, D$$ cùng nằm trên một đường tròn.

<details markdown="1">
<summary>Đáp án</summary>

Gọi $$M$$ là trung điểm cạnh huyền $$BC$$.
Trong $$\triangle ABC$$ vuông tại $$A$$, trung tuyến $$MA = \dfrac{1}{2}BC$$.
Trong $$\triangle DBC$$ vuông tại $$D$$, trung tuyến $$MD = \dfrac{1}{2}BC$$.
Suy ra $$MA = MB = MC = MD = \dfrac{1}{2}BC$$, nên bốn điểm $$A, B, C, D$$ cùng thuộc đường tròn tâm $$M$$ đường kính $$BC$$.

</details>

**Bài tập 3 (Vận dụng).** Cho đường tròn $$(O)$$ và hai điểm $$A, B$$ nằm trên $$(O)$$. Lấy $$A'$$ đối xứng với $$A$$ qua $$O$$. Hỏi $$A'$$ có nằm trên $$(O)$$ không? Tam giác $$ABA'$$ là tam giác gì (nếu $$B \neq A, A'$$)?

<details markdown="1">
<summary>Đáp án</summary>

Vì $$O$$ là tâm đối xứng nên $$OA' = OA = R \implies A' \in (O)$$, và $$AA'$$ là đường kính.
Khi đó trong $$\triangle ABA'$$, trung tuyến $$BO = \dfrac{1}{2}AA'$$, nên $$\triangle ABA'$$ **vuông tại $$B$$**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Đường tròn $$(O; R)$$ gồm mọi điểm cách $$O$$ đúng bằng $$R$$; điểm $$M$$ nằm trong nếu $$OM < R$$, nằm trên nếu $$OM = R$$, nằm ngoài nếu $$OM > R$$.
- Đường tròn có **một tâm đối xứng** (tâm $$O$$) và **vô số trục đối xứng** (mọi đường thẳng qua $$O$$).
- Để chứng minh $$4$$ điểm cùng thuộc một đường tròn, thường chỉ ra chúng cách đều trung điểm cạnh huyền chung hoặc giao điểm hai đường chéo của hình chữ nhật.
</div>
