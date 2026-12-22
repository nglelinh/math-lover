---
layout: post
title: "Tứ giác nội tiếp"
chapter: '41'
order: 3
lang: vi
categories:
- chapter41
lesson_type: required
excerpt: "Định nghĩa tứ giác nội tiếp, định lí tổng hai góc đối bằng 180 độ và bốn dấu hiệu nhận biết tứ giác nội tiếp."
---

Mọi tam giác luôn nội tiếp được trong một đường tròn, nhưng không phải tứ giác nào cũng vậy — một hình thoi có góc nhọn $$60^\circ$$ không thể đặt cả bốn đỉnh nằm cùng lúc trên một đường tròn! Chỉ những tứ giác thoả mãn một điều kiện cực kì thanh lịch về góc mới có đường tròn đi qua cả bốn đỉnh: đó là **tứ giác nội tiếp**, thành phần cơ bản trong hầu hết các bài toán hình học lớp 9.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phát biểu định nghĩa và chứng minh định lí **tổng hai góc đối diện của tứ giác nội tiếp bằng $$180^\circ$$**;
- vận dụng thành thạo $$4$$ **dấu hiệu nhận biết tứ giác nội tiếp**;
- dùng tứ giác nội tiếp để suy ra các cặp góc bằng nhau (cùng chắn một cung), chứng minh tia phân giác, vuông góc hoặc thẳng hàng;
- tính số đo góc trong các tứ giác nội tiếp đặc biệt.

</div>

## Bài toán mở đầu

Trong một khu vườn hình tam giác nhọn $$ABC$$, người ta dựng hai lối đi thẳng từ $$B$$ vuông góc sang cạnh $$AC$$ (tại $$D$$) và từ $$C$$ vuông góc sang cạnh $$AB$$ (tại $$E$$), hai lối đi cắt nhau tại $$H$$. Kĩ sư thiết kế khẳng định rằng không cần đo đạc thêm, ta luôn vẽ được một bồn hoa hình tròn đi qua đúng bốn điểm $$B, C, D, E$$ và một bồn hoa hình tròn thứ hai đi qua bốn điểm $$A, D, H, E$$.

Làm sao chỉ dựa vào hai góc vuông tại $$D$$ và $$E$$ mà kĩ sư biết chắc chắn cả bốn điểm cùng nằm trên một đường tròn?

**Câu hỏi:** Điều kiện về góc nào quyết định một tứ giác bất kì có nội tiếp được đường tròn hay không?

## Trực giác và Khám phá

Giả sử bốn đỉnh $$A, B, C, D$$ cùng nằm trên đường tròn $$(O)$$. Khi đó, hai đỉnh đối diện $$A$$ và $$C$$ nhìn cạnh $$BD$$ từ **hai phía đối diện nhau**:
- Góc nội tiếp $$\widehat{BAD}$$ chắn một cung $$\wideparen{BCD}$$ nằm bên kia dây $$BD$$.
- Góc nội tiếp $$\widehat{BCD}$$ chắn phần cung còn lại $$\wideparen{BAD}$$ của đường tròn.

Hai cung $$\wideparen{BCD}$$ và $$\wideparen{BAD}$$ ghép lại vừa khít một đường tròn trọn vẹn $$360^\circ$$! Vì mỗi góc nội tiếp bằng nửa số đo cung bị chắn, tổng của hai góc đối diện $$\widehat{A} + \widehat{C}$$ bằng:

$$\frac{1}{2}\text{sđ}\;\wideparen{BCD} + \frac{1}{2}\text{sđ}\;\wideparen{BAD} = \frac{1}{2} \cdot 360^\circ = 180^\circ.$$

Điều thú vị nhất là tính chất này hoàn toàn **hai chiều**: hễ bạn tìm thấy một tứ giác có tổng hai góc đối bằng $$180^\circ$$ (ví dụ hai góc vuông $$90^\circ + 90^\circ = 180^\circ$$), thì đường tròn ngoại tiếp $$\triangle ABD$$ chắc chắn sẽ đi qua nốt đỉnh $$C$$ còn lại! Khi đã có đường tròn đi qua cả bốn đỉnh, ta lập tức mở khoá được "mỏ vàng" các góc nội tiếp cùng chắn một cung bằng nhau.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tứ giác nội tiếp).** Một tứ giác có **bốn đỉnh nằm trên một đường tròn** được gọi là **tứ giác nội tiếp** đường tròn đó.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Tính chất và điều kiện cần đủ).** Trong một tứ giác nội tiếp, **tổng số đo hai góc đối diện bằng $$180^\circ$$**:

$$\widehat{A} + \widehat{C} = 180^\circ \qquad \text{và} \qquad \widehat{B} + \widehat{D} = 180^\circ.$$

**Ngược lại**, nếu một tứ giác có tổng số đo hai góc đối diện bằng $$180^\circ$$ thì tứ giác đó nội tiếp được đường tròn.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter41/30_03_tu_giac_noi_tiep.svg' | relative_url }}" alt="Tứ giác nội tiếp ABCD" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-proof" markdown="1">
**Chứng minh (chiều thuận).** Xét tứ giác $$ABCD$$ nội tiếp đường tròn $$(O)$$. Theo định lí góc nội tiếp, ta có $$\widehat{A} = \dfrac{1}{2}\text{sđ}\;\wideparen{BCD}$$ và $$\widehat{C} = \dfrac{1}{2}\text{sđ}\;\wideparen{BAD}$$. Cộng vế theo vế:

$$\widehat{A} + \widehat{C} = \frac{1}{2}\left(\text{sđ}\;\wideparen{BCD} + \text{sđ}\;\wideparen{BAD}\right) = \frac{1}{2} \cdot 360^\circ = 180^\circ.$$

Vì tổng bốn góc của tứ giác bằng $$360^\circ$$ nên $$\widehat{B} + \widehat{D} = 360^\circ - (\widehat{A} + \widehat{C}) = 180^\circ$$.
</div>

<div class="textbook-statement" markdown="1">
**Bốn dấu hiệu nhận biết tứ giác nội tiếp hay dùng nhất:**

1. Tứ giác có **tổng hai góc đối bằng $$180^\circ$$** (trường hợp phổ biến nhất: hai góc đối đều bằng $$90^\circ$$).
2. Tứ giác có **hai đỉnh kề nhau cùng nhìn cạnh chứa hai đỉnh còn lại dưới một góc bằng nhau** ($$\widehat{DAC} = \widehat{DBC}$$, phổ biến nhất là cùng nhìn dưới góc $$90^\circ$$).
3. Tứ giác có **góc ngoài tại một đỉnh bằng góc trong tại đỉnh đối diện**.
4. Tứ giác có bốn đỉnh **cách đều một điểm cố định** (như hình chữ nhật, hình vuông, hình thang cân).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Cẩn thận hai lỗi sai phổ biến!**

1. **Dấu hiệu 2 đòi hỏi hai đỉnh kề nằm cùng một phía:** Để dùng $$\widehat{DAC} = \widehat{DBC}$$, hai đỉnh $$A$$ và $$B$$ phải là hai đỉnh **kề nhau** (tức nằm về **cùng một phía** của đường thẳng $$CD$$). Nếu hai đỉnh đối nhau mà góc bằng nhau (như góc nhọn đối diện trong hình bình hành) thì tứ giác không nội tiếp được!
2. **Đừng nhầm hình bình hành / hình thoi với tứ giác nội tiếp:** Hình bình hành có góc nhọn $$60^\circ$$ thì hai góc đối diện đều bằng $$60^\circ$$, tổng là $$120^\circ \ne 180^\circ$$ nên **không** nội tiếp được đường tròn. Chỉ có hình chữ nhật, hình vuông và hình thang cân mới luôn nội tiếp được!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Bài toán mở đầu — Hai đường cao trong tam giác).** Cho $$\triangle ABC$$ nhọn, hai đường cao $$BD$$ và $$CE$$ cắt nhau tại $$H$$ ($$D \in AC, E \in AB$$). Chứng minh:
1. Tứ giác $$BCDE$$ nội tiếp;
2. Tứ giác $$ADHE$$ nội tiếp.

**Lời giải.**
1. Xét tứ giác $$BCDE$$: có $$\widehat{BEC} = 90^\circ$$ ($$CE \perp AB$$) và $$\widehat{BDC} = 90^\circ$$ ($$BD \perp AC$$). Hai đỉnh kề nhau $$E, D$$ cùng nhìn đoạn $$BC$$ dưới góc $$90^\circ$$, nên tứ giác $$BCDE$$ nội tiếp đường tròn đường kính $$BC$$ (tâm là trung điểm $$BC$$).
2. Xét tứ giác $$ADHE$$: có $$\widehat{AEH} + \widehat{ADH} = 90^\circ + 90^\circ = 180^\circ$$ (tổng hai góc đối diện bằng $$180^\circ$$), nên tứ giác $$ADHE$$ nội tiếp đường tròn đường kính $$AH$$ (tâm là trung điểm $$AH$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính số đo các góc của tứ giác nội tiếp).** Cho tứ giác $$ABCD$$ nội tiếp đường tròn $$(O)$$, biết $$\widehat{A} = 2\widehat{C}$$ và $$\widehat{B} - \widehat{D} = 30^\circ$$. Tính số đo bốn góc của tứ giác $$ABCD$$.

**Lời giải.**
- Vì $$ABCD$$ là tứ giác nội tiếp nên $$\widehat{A} + \widehat{C} = 180^\circ$$ và $$\widehat{B} + \widehat{D} = 180^\circ$$.
- Thay $$\widehat{A} = 2\widehat{C}$$ vào hệ thức thứ nhất:
  $$2\widehat{C} + \widehat{C} = 180^\circ \implies 3\widehat{C} = 180^\circ \implies \widehat{C} = 60^\circ \implies \widehat{A} = 2 \cdot 60^\circ = 120^\circ.$$
- Từ $$\widehat{B} + \widehat{D} = 180^\circ$$ và $$\widehat{B} - \widehat{D} = 30^\circ$$:
  $$\widehat{B} = \frac{180^\circ + 30^\circ}{2} = 105^\circ, \qquad \widehat{D} = 180^\circ - 105^\circ = 75^\circ.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Góc ngoài của tứ giác nội tiếp và đường kính).** Cho tứ giác $$ABCD$$ nội tiếp đường tròn $$(O)$$ đường kính $$AB$$. Tia đối của tia $$BA$$ là $$Bx$$, biết $$\widehat{CBx} = 72^\circ$$ và $$\widehat{BCD} = 125^\circ$$. Tính $$\widehat{D}$$, $$\widehat{ABC}$$ và $$\widehat{ABD}$$.

**Lời giải.**
- Vì $$ABCD$$ là tứ giác nội tiếp và $$\widehat{CBx}$$ là góc ngoài tại đỉnh $$B$$, nên theo tính chất góc ngoài bằng góc trong tại đỉnh đối diện:
  $$\widehat{D} = \widehat{CBx} = 72^\circ.$$
- Vì $$\widehat{ABC}$$ kề bù với $$\widehat{CBx}$$ nên $$\widehat{ABC} = 180^\circ - 72^\circ = 108^\circ$$.
- Ta có $$\widehat{BAD} + \widehat{BCD} = 180^\circ \implies \widehat{BAD} = 180^\circ - 125^\circ = 55^\circ$$.
- Lại có $$\widehat{ADB} = 90^\circ$$ (góc nội tiếp chắn nửa đường tròn đường kính $$AB$$), nên trong $$\triangle ABD$$ vuông tại $$D$$:
  $$\widehat{ABD} = 90^\circ - \widehat{BAD} = 90^\circ - 55^\circ = 35^\circ.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Dùng tứ giác nội tiếp chứng minh tia phân giác).** Cho $$\triangle ABC$$ nhọn có ba đường cao $$AD, BE, CF$$ cắt nhau tại trực tâm $$H$$. Chứng minh rằng $$DA$$ là tia phân giác của $$\widehat{EDF}$$.

**Lời giải.**
- Tương tự Ví dụ 1, xét tứ giác $$CDHE$$: có $$\widehat{CDH} + \widehat{CEH} = 90^\circ + 90^\circ = 180^\circ$$, nên $$CDHE$$ nội tiếp. Suy ra $$\widehat{HDE} = \widehat{HCE}$$ (hai góc nội tiếp cùng chắn cung $$\wideparen{HE}$$).
- Xét tứ giác $$BDHF$$: có $$\widehat{BDH} + \widehat{BFH} = 90^\circ + 90^\circ = 180^\circ$$, nên $$BDHF$$ nội tiếp. Suy ra $$\widehat{HDF} = \widehat{HBF}$$ (hai góc nội tiếp cùng chắn cung $$\wideparen{HF}$$).
- Mặt khác, trong hai tam giác vuông $$\triangle BEC$$ và $$\triangle BFC$$, ta có $$\widehat{HCE} = 90^\circ - \widehat{ABC}$$ và $$\widehat{HBF} = 90^\circ - \widehat{ACB}$$... Khoan: trong $$\triangle ABE$$ ($$\widehat{E} = 90^\circ$$) và $$\triangle ACF$$ ($$\widehat{F} = 90^\circ$$), $$\widehat{HCE}$$ phụ với $$\widehat{BAC}$$ ($$\widehat{ACE} = 90^\circ - \widehat{BAC}$$) và $$\widehat{HBF}$$ cũng phụ với $$\widehat{BAC}$$ ($$\widehat{ABF} = 90^\circ - \widehat{BAC}$$).
- Vậy $$\widehat{HCE} = \widehat{HBF}$$, kéo theo $$\widehat{HDE} = \widehat{HDF}$$, tức $$DH$$ (hay $$DA$$) là tia phân giác của $$\widehat{EDF}$$.
</div>

## Ứng dụng

- **Chuyển đổi góc qua đường tròn trung gian trong trắc địa và đồ họa:** Khi bốn điểm nằm trên cùng một đường tròn (tứ giác nội tiếp), các kĩ sư dễ dàng chuyển một góc khó đo tại đỉnh này sang một góc cùng chắn một cung ở đỉnh thuận lợi hơn để tính khoảng cách gián tiếp.
- **Công thức Brahmagupta trong đo đạc ruộng đất:** Trong các tứ giác nội tiếp có độ dài bốn cạnh $$a, b, c, d$$ (với nửa chu vi $$p = \dfrac{a+b+c+d}{2}$$), diện tích đạt giá trị lớn nhất có thể với bộ bốn cạnh đó và được tính chính xác bằng công thức đẹp mắt $$S = \sqrt{(p-a)(p-b)(p-c)(p-d)}$$ (khi $$d = 0$$, công thức này trở thành công thức Heron cho tam giác).
- **Thiết kế khớp nối và khung cửa vòm:** Khi bố trí các điểm neo bu-lông trên vành tròn của mặt bích máy móc, bốn điểm neo tạo thành tứ giác nội tiếp giúp phân bố lực căng đối xứng quanh tâm.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa tính chất góc đối và góc ngoài của tứ giác nội tiếp]({{ site.baseurl }}/public/images/chapter41/ex_30_03_cyclic_quad.svg)

Cho tứ giác $$MNPQ$$ nội tiếp đường tròn $$(O)$$ có $$\widehat{M} = 82^\circ$$ và $$\widehat{N} = 115^\circ$$. Tính số đo các góc $$\widehat{P}, \widehat{Q}$$ và góc ngoài tại đỉnh $$P$$.

<details markdown="1">
<summary>Đáp án</summary>

- Vì $$MNPQ$$ là tứ giác nội tiếp nên:
  $$\widehat{P} = 180^\circ - \widehat{M} = 180^\circ - 82^\circ = 98^\circ, \qquad \widehat{Q} = 180^\circ - \widehat{N} = 180^\circ - 115^\circ = 65^\circ.$$
- Góc ngoài tại đỉnh $$P$$ kề bù với $$\widehat{P}$$ nên bằng $$180^\circ - 98^\circ = 82^\circ$$ (bằng đúng $$\widehat{M}$$).

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa dấu hiệu nhận biết tứ giác nội tiếp có tổng hai góc đối bằng 180°]({{ site.baseurl }}/public/images/chapter41/ex_30_03_cyclic_check.svg)

Một tứ giác $$ABCD$$ có $$\widehat{A} = 70^\circ, \widehat{B} = 100^\circ, \widehat{C} = 110^\circ$$. Tứ giác này có nội tiếp được đường tròn không? Nếu có, hãy tính $$\widehat{D}$$.

<details markdown="1">
<summary>Đáp án</summary>

**Có.** Ta kiểm tra tổng hai góc đối:
$$\widehat{A} + \widehat{C} = 70^\circ + 110^\circ = 180^\circ.$$
Theo định lí đảo về tứ giác nội tiếp, $$ABCD$$ nội tiếp được đường tròn. Khi đó $$\widehat{D} = 180^\circ - \widehat{B} = 180^\circ - 100^\circ = 80^\circ$$.

</details>

### Bậc 3: Phân tích và Chứng minh

Cho nửa đường tròn $$(O)$$ đường kính $$AB$$. Trên nửa đường tròn lấy hai điểm $$C, D$$ ($$C$$ nằm trên cung $$\wideparen{AD}$$). Gọi $$E$$ là giao điểm của $$AC$$ và $$BD$$, $$H$$ là giao điểm của $$AD$$ và $$BC$$. Chứng minh:
1. $$EH \perp AB$$;
2. Tứ giác $$ECDH$$ nội tiếp.

<details markdown="1">
<summary>Đáp án</summary>

1. Vì $$C, D$$ nằm trên nửa đường tròn đường kính $$AB$$ nên $$\widehat{ACB} = 90^\circ$$ ($$AC \perp BH$$) và $$\widehat{ADB} = 90^\circ$$ ($$BD \perp AH$$).
   Trong $$\triangle EAB$$, hai đường cao $$BC$$ và $$AD$$ cắt nhau tại $$H$$, nên $$H$$ là **trực tâm** của $$\triangle EAB$$. Do đó đường thẳng $$EH$$ đi qua đỉnh $$E$$ và trực tâm $$H$$ phải vuông góc với cạnh đối diện $$AB$$ ($$EH \perp AB$$).
2. Tứ giác $$ECDH$$ có $$\widehat{ECH} + \widehat{EDH} = 90^\circ + 90^\circ = 180^\circ$$ (tổng hai góc đối bằng $$180^\circ$$), nên tứ giác $$ECDH$$ nội tiếp đường tròn đường kính $$EH$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Hãy giải thích vì sao một **hình thang** muốn nội tiếp được đường tròn thì bắt buộc phải là **hình thang cân**, và một **hình bình hành** muốn nội tiếp được đường tròn thì bắt buộc phải là **hình chữ nhật**.

<details markdown="1">
<summary>Đáp án</summary>

- **Với hình thang $$ABCD$$ ($$AB \parallel CD$$):** Do $$AB \parallel CD$$ nên $$\widehat{A} + \widehat{D} = 180^\circ$$ (trong cùng phía). Nếu $$ABCD$$ nội tiếp đường tròn thì tổng hai góc đối $$\widehat{A} + \widehat{C} = 180^\circ$$. Suy ra $$\widehat{C} = \widehat{D}$$ (cùng bù với $$\widehat{A}$$), tức hình thang có hai góc kề đáy $$CD$$ bằng nhau nên là **hình thang cân**.
- **Với hình bình hành $$ABCD$$:** Hai góc đối bằng nhau ($$\widehat{A} = \widehat{C}$$). Nếu $$ABCD$$ nội tiếp đường tròn thì $$\widehat{A} + \widehat{C} = 180^\circ \implies 2\widehat{A} = 180^\circ \implies \widehat{A} = 90^\circ$$. Hình bình hành có một góc vuông là **hình chữ nhật**.

</details>

### Bậc 5: Khám phá mở rộng

Cho bốn đoạn thẳng có độ dài $$3\text{ cm}, 4\text{ cm}, 5\text{ cm}, 6\text{ cm}$$. Khi ghép bốn đoạn thẳng này thành một tứ giác có bản lề xoay được ở bốn đỉnh, diện tích của tứ giác thay đổi liên tục khi bạn bóp méo các góc. Theo định lí Brahmagupta, cấu hình tứ giác đạt **diện tích lớn nhất** đúng vào lúc bốn đỉnh cùng nằm trên một đường tròn (tứ giác nội tiếp)! Hãy thử tính diện tích lớn nhất đó bằng công thức $$S = \sqrt{(p-a)(p-b)(p-c)(p-d)}$$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Trong các hình sau: hình bình hành, hình chữ nhật, hình thoi, hình thang cân — những hình nào **luôn** nội tiếp được đường tròn?

<details markdown="1">
<summary>Đáp án</summary>

**Hình chữ nhật** (và hình vuông) cùng **hình thang cân** luôn có tổng hai góc đối bằng $$180^\circ$$ nên luôn nội tiếp được đường tròn. (Hình bình hành và hình thoi tổng quát không nội tiếp được.)

</details>

**Bài tập 2 (Thông hiểu).** Cho tứ giác $$ABCD$$ nội tiếp đường tròn $$(O)$$, biết $$\widehat{A} = 75^\circ, \widehat{B} = 105^\circ$$. Tính $$\widehat{C}$$ và $$\widehat{D}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\widehat{C} = 180^\circ - 75^\circ = 105^\circ$$; $$\;\widehat{D} = 180^\circ - 105^\circ = 75^\circ$$.

</details>

**Bài tập 3 (Vận dụng).** Từ điểm $$M$$ nằm ngoài $$(O)$$, kẻ hai tiếp tuyến $$MA, MB$$ ($$A, B$$ là tiếp điểm). Chứng minh tứ giác $$MAOB$$ nội tiếp và chỉ ra tâm, bán kính của đường tròn ngoại tiếp tứ giác đó.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$MA, MB$$ là tiếp tuyến nên $$\widehat{MAO} = 90^\circ$$ và $$\widehat{MBO} = 90^\circ$$.
Tứ giác $$MAOB$$ có $$\widehat{MAO} + \widehat{MBO} = 90^\circ + 90^\circ = 180^\circ$$ nên $$MAOB$$ nội tiếp đường tròn đường kính $$MO$$ (tâm là trung điểm của $$MO$$, bán kính $$\dfrac{MO}{2}$$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Tứ giác nội tiếp** có bốn đỉnh cùng nằm trên một đường tròn.
- **Điều kiện cần và đủ:** Tổng hai góc đối diện bằng $$180^\circ$$ ($$\widehat{A} + \widehat{C} = 180^\circ$$, $$\widehat{B} + \widehat{D} = 180^\circ$$).
- **Hai dấu hiệu dùng nhiều nhất trong chứng minh:** (1) tổng hai góc đối $$= 180^\circ$$ (thường là $$90^\circ + 90^\circ$$); (2) hai đỉnh kề nhau cùng nhìn cạnh đối diện dưới một góc bằng nhau (thường là $$90^\circ$$).
- **Góc ngoài** tại một đỉnh của tứ giác nội tiếp bằng **góc trong** tại đỉnh đối diện.

</div>
