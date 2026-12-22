---
layout: post
title: "Đoạn thẳng và độ dài đoạn thẳng"
chapter: '17'
order: 2
lang: vi
categories:
- chapter17
lesson_type: required
excerpt: "Định nghĩa đoạn thẳng, cách đo độ dài bằng thước thẳng, tính chất cộng đoạn thẳng và trung điểm của đoạn thẳng."
---

Đường thẳng kéo dài vô tận về hai phía nên ta không thể đo xem nó "dài bao nhiêu". Khi giới hạn đường thẳng lại giữa hai đầu mút $$A$$ và $$B$$ — giống như một sợi dây căng thẳng giữa hai chiếc cọc — ta thu được **đoạn thẳng** và hoàn toàn có thể đo được độ dài chính xác của nó.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết đoạn thẳng $$AB$$, hai đầu mút và đo độ dài đoạn thẳng bằng thước có chia vạch;
- so sánh độ dài hai đoạn thẳng và vận dụng tính chất cộng đoạn thẳng ($$AM + MB = AB$$) khi có điểm nằm giữa;
- nhận biết và xác định **trung điểm** của đoạn thẳng thông qua hai điều kiện cần và đủ.

</div>

## Bài toán mở đầu

Trong buổi thực hành đo đạc ngoài sân trường, thầy giáo giao cho nhóm của Minh đo chiều dài một bồn hoa thẳng tắp. Không may, chiếc thước thẳng bằng nhựa của nhóm bị gãy mất phần đầu từ vạch $$0\text{ cm}$$ đến vạch $$2{,}5\text{ cm}$$. Minh lo lắng: *"Không có vạch $$0\text{ cm}$$ thì làm sao đặt đầu thước vào mép bồn hoa để đo được?"* Bạn Lan mỉm cười bảo: *"Không sao đâu, mình vẫn đo chính xác được mà!"*

Tại sao chiếc thước bị gãy mất đầu vẫn có thể dùng để đo chính xác độ dài một đoạn thẳng, và mối liên hệ giữa các đoạn thẳng nối tiếp nhau giúp chúng ta tính toán độ dài như thế nào?

**Câu hỏi:** Nếu đặt đầu mút $$A$$ tại vạch $$2{,}5\text{ cm}$$ và đầu mút $$B$$ ở vạch $$11{,}8\text{ cm}$$, độ dài đoạn thẳng $$AB$$ là bao nhiêu, và điều gì đảm bảo phép tính đó luôn đúng?

## Trực giác và Khám phá

Để hiểu vì sao thước gãy vẫn đo được, ta hãy nghĩ về ý nghĩa của **độ dài** và **điểm nằm giữa**:

- **Đoạn thẳng $$AB$$ là phần đường thẳng bị "cắt gọn":** Nó chỉ gồm hai điểm đầu mút $$A, B$$ và tất cả những điểm nằm giữa $$A$$ và $$B$$. Vì bị chặn ở cả hai đầu, đoạn thẳng có một chiều dài xác định (là một số dương; riêng khi $$A$$ và $$B$$ trùng nhau thì độ dài bằng $$0$$).
- **Vì sao khi $$M$$ nằm giữa $$A$$ và $$B$$ thì $$AM + MB = AB$$?** Hãy tưởng tượng bạn đi bộ thẳng từ nhà ($$A$$) đến trường ($$B$$), giữa đường có ghé qua tiệm sách ($$M$$). Tổng quãng đường từ nhà tới tiệm sách ($$AM$$) cộng với quãng đường từ tiệm sách tới trường ($$MB$$) chính bằng toàn bộ quãng đường từ nhà tới trường ($$AB$$).
- **Trở lại bài toán chiếc thước gãy:** Ta có thể coi vạch $$0$$ (dù đã bị gãy mất) là điểm $$O$$, vạch $$2{,}5\text{ cm}$$ là điểm $$A$$ và vạch $$11{,}8\text{ cm}$$ là điểm $$B$$. Vì $$A$$ nằm giữa $$O$$ và $$B$$, ta có $$OA + AB = OB$$, nên $$AB = OB - OA = 11{,}8 - 2{,}5 = 9{,}3\text{ cm}$$!

Còn khi muốn chia đôi một sợi dây hay một thanh gỗ thành hai phần bằng nhau chỉ bằng cách gấp đôi hai đầu mút lại với nhau, nếp gấp ở chính giữa chính là hình ảnh trực quan của **trung điểm**.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đoạn thẳng).** **Đoạn thẳng $$AB$$** là hình gồm điểm $$A$$, điểm $$B$$ và tất cả các điểm nằm giữa $$A$$ và $$B$$. Hai điểm $$A$$ và $$B$$ gọi là hai **mút** (hay **đầu mút**) của đoạn thẳng $$AB$$.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter17/06_02_trung_diem.svg' | relative_url }}" alt="Trung điểm M của đoạn thẳng AB" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

Mỗi đoạn thẳng có một **độ dài**. Độ dài đoạn thẳng là một số lớn hơn $$0$$ (khi hai đầu mút trùng nhau, độ dài bằng $$0$$). Ta thường dùng cùng kí hiệu $$AB$$ để chỉ đoạn thẳng $$AB$$ hoặc độ dài của nó (chẳng hạn viết $$AB = 5\text{ cm}$$).

Để so sánh hai đoạn thẳng $$AB$$ và $$CD$$, ta so sánh độ dài của chúng:
- Nếu độ dài $$AB$$ bằng độ dài $$CD$$, ta viết $$AB = CD$$.
- Nếu độ dài $$AB$$ lớn hơn độ dài $$CD$$, ta viết $$AB > CD$$.
- Nếu độ dài $$AB$$ nhỏ hơn độ dài $$CD$$, ta viết $$AB < CD$$.

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Cộng đoạn thẳng).** Nếu điểm $$M$$ nằm giữa hai điểm $$A$$ và $$B$$ thì:

$$AM + MB = AB.$$

Ngược lại, nếu $$AM + MB = AB$$ thì điểm $$M$$ nằm giữa hai điểm $$A$$ và $$B$$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Trung điểm của đoạn thẳng).** **Trung điểm $$I$$** của đoạn thẳng $$AB$$ là điểm nằm giữa $$A, B$$ và cách đều $$A, B$$ ($$IA = IB$$). Khi đó:

$$IA = IB = \dfrac{AB}{2}.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Cẩn thận lỗi sai thường gặp!** Chỉ có điều kiện $$IA = IB$$ là **chưa đủ** để kết luận $$I$$ là trung điểm của đoạn thẳng $$AB$$. Ví dụ, đỉnh $$I$$ của một tam giác cân $$IAB$$ thoả mãn $$IA = IB$$, nhưng $$I$$ không nằm trên đoạn thẳng $$AB$$ (không nằm giữa $$A$$ và $$B$$) nên $$I$$ **không phải** trung điểm của $$AB$$. Phải kiểm tra đủ **hai điều kiện**:
1. $$I$$ nằm giữa $$A$$ và $$B$$ (hay $$IA + IB = AB$$);
2. $$IA = IB$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính độ dài khi biết điểm nằm giữa).** Cho đoạn thẳng $$AB = 11{,}5\text{ cm}$$. Lấy điểm $$M$$ nằm giữa $$A$$ và $$B$$ sao cho $$AM = 4{,}2\text{ cm}$$. Tính độ dài đoạn thẳng $$MB$$.

**Lời giải.**
Vì điểm $$M$$ nằm giữa hai điểm $$A$$ và $$B$$ nên theo tính chất cộng đoạn thẳng, ta có:
$$AM + MB = AB$$
Thay $$AM = 4{,}2\text{ cm}$$ và $$AB = 11{,}5\text{ cm}$$, ta được:
$$MB = AB - AM = 11{,}5 - 4{,}2 = 7{,}3\text{ (cm).}$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Điểm trên tia và trung điểm).** Trên tia $$Ox$$ lấy hai điểm $$A$$ và $$B$$ sao cho $$OA = 3{,}5\text{ cm}$$ và $$OB = 8{,}5\text{ cm}$$.
a) Tính độ dài đoạn thẳng $$AB$$.
b) Gọi $$M$$ là trung điểm của $$OA$$, $$N$$ là trung điểm của $$OB$$. Tính độ dài đoạn thẳng $$MN$$.

**Lời giải.**
a) Trên cùng tia $$Ox$$, vì $$OA < OB$$ ($$3{,}5 < 8{,}5$$) nên điểm $$A$$ nằm giữa $$O$$ và $$B$$. Suy ra:
$$OA + AB = OB \implies AB = 8{,}5 - 3{,}5 = 5\text{ (cm).}$$
b) Vì $$M$$ là trung điểm của $$OA$$ nên $$OM = \dfrac{OA}{2} = \dfrac{3{,}5}{2} = 1{,}75\text{ cm}$$.
Vì $$N$$ là trung điểm của $$OB$$ nên $$ON = \dfrac{OB}{2} = \dfrac{8{,}5}{2} = 4{,}25\text{ cm}$$.
Trên tia $$Ox$$ có $$OM < ON$$ ($$1{,}75 < 4{,}25$$) nên $$M$$ nằm giữa $$O$$ và $$N$$. Do đó:
$$MN = ON - OM = 4{,}25 - 1{,}75 = 2{,}5\text{ (cm).}$$
*(Nhận xét thú vị: $$MN = 2{,}5\text{ cm}$$ đúng bằng một nửa của $$AB = 5\text{ cm}$$!)*
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chia đôi liên tiếp bằng trung điểm).** Cho đoạn thẳng $$PQ = 16\text{ cm}$$. Gọi $$M$$ là trung điểm của $$PQ$$, $$N$$ là trung điểm của $$PM$$, và $$K$$ là trung điểm của $$MQ$$. Tính độ dài đoạn thẳng $$NK$$.

**Lời giải.**
- $$M$$ là trung điểm của $$PQ$$ nên $$PM = MQ = \dfrac{16}{2} = 8\text{ cm}$$.
- $$N$$ là trung điểm của $$PM$$ nên $$NM = \dfrac{PM}{2} = \dfrac{8}{2} = 4\text{ cm}$$.
- $$K$$ là trung điểm của $$MQ$$ nên $$MK = \dfrac{MQ}{2} = \dfrac{8}{2} = 4\text{ cm}$$.
- Vì $$M$$ nằm giữa $$P$$ và $$Q$$, còn $$N$$ thuộc $$PM$$ và $$K$$ thuộc $$MQ$$, nên $$M$$ nằm giữa $$N$$ và $$K$$. Vậy:
  $$NK = NM + MK = 4 + 4 = 8\text{ (cm).}$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Giải quyết bài toán thước gãy).** Khi đo một thanh gỗ bằng thước thẳng bị gãy mất phần đầu, một đầu thanh gỗ đặt trùng vạch $$2{,}5\text{ cm}$$ và đầu kia ở vạch $$11{,}8\text{ cm}$$. Độ dài thanh gỗ bằng:
$$11{,}8 - 2{,}5 = 9{,}3\text{ (cm).}$$
</div>

## Ứng dụng

- **Đo đạc và xây dựng:** Thợ mộc dùng thước dây xác định **trung điểm** của một thanh gỗ bằng cách đo tổng chiều dài rồi chia đôi, hoặc gập đôi sợi dây đo để tìm chính xác vị trí đóng bản lề, móc treo tranh.
- **Khoảng cách trên bản đồ và lộ trình giao thông:** Nếu một tuyến đường cao tốc đi thẳng qua các trạm $$A, B, C$$ theo thứ tự đó, tổng quãng đường từ $$A$$ đến $$C$$ luôn bằng tổng hai chặng $$AB + BC$$. Điều này giúp tính nhanh khoảng cách còn lại khi biết tổng lộ trình và quãng đường đã đi.
- **Thiết kế cân đòn:** Thanh đòn của một chiếc cân đĩa thăng bằng được đặt tại **trung điểm** của thanh ngang để hai bên cánh tay đòn có độ dài bằng nhau.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa đoạn thẳng AB = 10 cm, điểm M và trung điểm I]({{ site.baseurl }}/public/images/chapter17/ex_06_02_segment_mid.svg)

Cho điểm $$M$$ nằm giữa hai điểm $$A$$ và $$B$$, biết $$AM = 6{,}4\text{ cm}$$ và $$MB = 3{,}6\text{ cm}$$.
a) Tính độ dài đoạn thẳng $$AB$$.
b) Gọi $$I$$ là trung điểm của đoạn thẳng $$AB$$. Tính độ dài $$IA$$ và $$IB$$.

<details markdown="1">
<summary>Đáp án</summary>

a) Vì $$M$$ nằm giữa $$A$$ và $$B$$ nên $$AB = AM + MB = 6{,}4 + 3{,}6 = 10\text{ cm}$$.
b) Vì $$I$$ là trung điểm của $$AB$$ nên $$IA = IB = \dfrac{AB}{2} = \dfrac{10}{2} = 5\text{ cm}$$.

</details>

### Bậc 2: Hiểu khái niệm

Trên đường thẳng $$d$$ lấy ba điểm $$A, B, C$$ sao cho $$AB = 5\text{ cm}$$, $$BC = 3\text{ cm}$$ và $$AC = 8\text{ cm}$$. Trong ba điểm $$A, B, C$$, điểm nào nằm giữa hai điểm còn lại? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Ta thấy $$AB + BC = 5 + 3 = 8 = AC$$. Theo tính chất cộng đoạn thẳng (chiều ngược lại), điểm $$B$$ nằm giữa hai điểm $$A$$ và $$C$$.

</details>

### Bậc 3: Phân tích và Chứng minh

![Minh họa chứng minh khoảng cách hai trung điểm MN = AB/2]({{ site.baseurl }}/public/images/chapter17/ex_06_02_mn_half_ab.svg)

Cho điểm $$O$$ nằm giữa hai điểm $$A$$ và $$B$$. Gọi $$M$$ là trung điểm của đoạn thẳng $$OA$$, $$N$$ là trung điểm của đoạn thẳng $$OB$$. Chứng minh rằng:
$$MN = \dfrac{AB}{2}.$$

<details markdown="1">
<summary>Đáp án</summary>

- Vì $$O$$ nằm giữa $$A$$ và $$B$$ nên $$OA + OB = AB$$.
- Vì $$M$$ là trung điểm của $$OA$$ nên $$M$$ nằm giữa $$O, A$$ và $$MO = \dfrac{OA}{2}$$.
- Vì $$N$$ là trung điểm của $$OB$$ nên $$N$$ nằm giữa $$O, B$$ và $$ON = \dfrac{OB}{2}$$.
- Do $$M$$ và $$N$$ nằm về hai phía đối với $$O$$ (vì $$O$$ nằm giữa $$A$$ và $$B$$), nên $$O$$ nằm giữa $$M$$ và $$N$$.
- Suy ra:
  $$MN = MO + ON = \dfrac{OA}{2} + \dfrac{OB}{2} = \dfrac{OA + OB}{2} = \dfrac{AB}{2}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

![Minh họa phản biện hai bẫy nhận biết trung điểm]({{ site.baseurl }}/public/images/chapter17/ex_06_02_midpoint_trap.svg)

Hai bạn Bình và Chi tranh luận về khái niệm trung điểm của đoạn thẳng $$AB$$:
- Bình nói: *"Chỉ cần $$IA = IB$$ là đủ kết luận $$I$$ là trung điểm của $$AB$$."*
- Chi nói: *"Chỉ cần $$IA + IB = AB$$ là đủ kết luận $$I$$ là trung điểm của $$AB$$."*

Em hãy nhận xét phát biểu của cả hai bạn. Cả hai bạn đúng hay sai ở điểm nào?

<details markdown="1">
<summary>Đáp án</summary>

Cả hai bạn đều **chưa đúng (thiếu điều kiện)**:
- Phát biểu của Bình chỉ có điều kiện "cách đều" ($$IA = IB$$) nhưng thiếu điều kiện "$$I$$ nằm giữa $$A$$ và $$B$$" (ví dụ $$I$$ nằm ngoài đường thẳng $$AB$$ tạo tam giác cân $$IAB$$).
- Phát biểu của Chi chỉ có điều kiện "$$I$$ nằm giữa $$A$$ và $$B$$" ($$IA + IB = AB$$) nhưng thiếu điều kiện "cách đều" ($$IA = IB$$), ví dụ $$AB = 10\text{ cm}$$, $$IA = 2\text{ cm}$$, $$IB = 8\text{ cm}$$ thì $$I$$ không phải trung điểm.
Để $$I$$ là trung điểm của $$AB$$, cần đồng thời **cả hai điều kiện** của Bình và Chi.

</details>

### Bậc 5: Khám phá mở rộng

1. Trên một đoạn thẳng $$AB$$ lấy thêm $$n$$ điểm phân biệt nằm giữa $$A$$ và $$B$$ (không trùng với $$A$$ và $$B$$). Hỏi trên hình có tất cả bao nhiêu đoạn thẳng phân biệt? Thử kiểm tra với $$n = 1, 2, 3$$.
2. Nếu bạn có một sợi dây dài $$64\text{ cm}$$, sau đó liên tiếp đánh dấu trung điểm của một nửa sợi dây, rồi lại đánh dấu trung điểm của phần vừa thu được... Sau $$5$$ lần chia đôi như vậy, đoạn dây nhỏ nhất dài bao nhiêu xăng-ti-mét?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho đoạn thẳng $$CD = 14\text{ cm}$$, gọi $$O$$ là trung điểm của $$CD$$. Tính độ dài $$OC$$ và $$OD$$.

<details markdown="1">
<summary>Đáp án</summary>

$$OC = OD = \dfrac{CD}{2} = \dfrac{14}{2} = 7\text{ cm}$$.

</details>

**Bài tập 2 (Thông hiểu).** Trên tia $$Ox$$ lấy hai điểm $$A$$ và $$B$$ sao cho $$OA = 4\text{ cm}$$ và $$OB = 10\text{ cm}$$. Điểm nào nằm giữa? Tính độ dài $$AB$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì trên cùng tia $$Ox$$ có $$OA < OB$$ ($$4 < 10$$) nên điểm $$A$$ nằm giữa $$O$$ và $$B$$.
Suy ra $$OA + AB = OB \implies AB = 10 - 4 = 6\text{ cm}$$.

</details>

**Bài tập 3 (Vận dụng).** Dùng số liệu của Bài tập 2 ($$OA = 4\text{ cm}, OB = 10\text{ cm}$$). Gọi $$I$$ là trung điểm của đoạn $$AB$$. Tính độ dài $$OI$$.

<details markdown="1">
<summary>Đáp án</summary>

$$AB = 6\text{ cm}$$, $$I$$ là trung điểm $$AB$$ nên $$AI = \dfrac{6}{2} = 3\text{ cm}$$.
Vì $$A$$ nằm giữa $$O$$ và $$I$$ nên $$OI = OA + AI = 4 + 3 = 7\text{ cm}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Đoạn thẳng $$AB$$** gồm điểm $$A$$, điểm $$B$$ và tất cả các điểm nằm giữa $$A$$ và $$B$$.
- **Tính chất cộng đoạn thẳng:** Nếu $$M$$ nằm giữa $$A$$ và $$B$$ thì $$AM + MB = AB$$ (và ngược lại).
- **Trung điểm $$I$$** của đoạn thẳng $$AB$$ là điểm **nằm giữa** $$A, B$$ và **cách đều** hai đầu mút: $$IA = IB = \dfrac{AB}{2}$$.
</div>
