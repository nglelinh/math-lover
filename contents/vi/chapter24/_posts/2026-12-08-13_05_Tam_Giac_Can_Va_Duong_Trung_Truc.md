---
layout: post
title: "Tam giác cân và đường trung trực của đoạn thẳng"
chapter: '24'
order: 5
lang: vi
categories:
- chapter24
lesson_type: required
excerpt: "Tính chất và dấu hiệu nhận biết tam giác cân, tam giác đều; định nghĩa và tính chất đường trung trực của một đoạn thẳng."
---

Mái nhà chữ A hay tháp Eiffel đều mang hình dáng **tam giác cân** — hai cạnh bên bằng nhau tạo nên sự đối xứng vững chãi. Và đường thẳng đứng chia đôi đáy mái nhà một góc $$90^\circ$$ chính là **đường trung trực** của cạnh đáy.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững định nghĩa, tính chất góc ở đáy và dấu hiệu nhận biết tam giác cân, tam giác đều;
- tính các góc của tam giác cân khi biết góc ở đỉnh hoặc một góc ở đáy;
- hiểu định nghĩa và tính chất cách đều hai đầu mút của **đường trung trực**.

</div>

## Bài toán mở đầu

Hai ngôi làng $$A$$ và $$B$$ nằm cạnh một tuyến đường sắt thẳng $$d$$. Chính quyền địa phương muốn xây một nhà ga ngay trên tuyến đường $$d$$ sao cho khoảng cách đường chim bay từ nhà ga tới hai ngôi làng bằng nhau.

**Câu hỏi:** Làm thế nào để xác định chính xác vị trí đặt nhà ga trên đường thẳng $$d$$ chỉ bằng thước và compa, và vì sao tam giác tạo bởi nhà ga với hai ngôi làng $$A, B$$ luôn có hai góc ở đáy bằng nhau?

## Trực giác và Khám phá

Hãy cắt một tam giác giấy có hai cạnh bên $$AB = AC$$, rồi gấp đôi tam giác sao cho đỉnh $$B$$ chạm khít vào đỉnh $$C$$. Bạn sẽ thấy nếp gấp đi qua đỉnh $$A$$ và trung điểm $$M$$ của cạnh đáy $$BC$$, đồng thời vuông góc với $$BC$$ ($$AM \perp BC$$). Khi gấp đôi như vậy, hai nửa tam giác trùng khít lên nhau — nghĩa là góc $$\widehat{B}$$ trùng khít lên góc $$\widehat{C}$$ ($$\widehat{B} = \widehat{C}$$). Sự đối xứng gương hoàn hảo này chính là phần chính của **tam giác cân**.

Còn nếp gấp $$AM$$ ấy là gì? Nó đi qua trung điểm của đoạn $$BC$$ và vuông góc với $$BC$$ — ta gọi nó là **đường trung trực** của đoạn $$BC$$. Nhìn từ nếp gấp đó, mọi điểm $$P$$ nằm trên đường trung trực đều nhìn hai đầu mút $$B$$ và $$C$$ hoàn toàn bình đẳng đối xứng qua trục, nên khoảng cách $$PB$$ luôn bằng $$PC$$. Ngược lại, chỉ cần bạn bước lệch sang bên phải một chút, bạn lập tức gần $$C$$ hơn $$B$$ ngay ($$PC < PB$$). Vì vậy, đường trung trực là "ranh giới công bằng" tập hợp tất cả các điểm cách đều hai đầu mút của một đoạn thẳng.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tam giác cân và tam giác đều).**
- **Tam giác cân** là tam giác có **hai cạnh bằng nhau**. Hai cạnh bằng nhau gọi là **hai cạnh bên**, cạnh còn lại gọi là **cạnh đáy**, góc đối diện cạnh đáy là **góc ở đỉnh**, hai góc kề cạnh đáy là **hai góc ở đáy**.
- **Tam giác đều** là tam giác có **ba cạnh bằng nhau**.
- **Tam giác vuông cân** là tam giác vuông có hai cạnh góc vuông bằng nhau.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Tam giác cân và tam giác đều).**
- Trong một tam giác cân, **hai góc ở đáy bằng nhau**. Ngược lại, nếu một tam giác có **hai góc bằng nhau** thì tam giác đó là tam giác cân.
- Trong một tam giác đều, cả **ba góc bằng nhau và đều bằng $$60^\circ$$**. Một tam giác cân có một góc bằng $$60^\circ$$ (ở đỉnh hoặc ở đáy) là **tam giác đều**.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter24/13_05_tam_giac_can_deu.svg' | relative_url }}" alt="Tam giác cân và tam giác đều" style="max-width:430px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Đường trung trực).** Đường thẳng **vuông góc** với một đoạn thẳng tại **trung điểm** của nó gọi là **đường trung trực** của đoạn thẳng ấy.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 2 (Tính chất đường trung trực).**
- Điểm nằm trên đường trung trực của một đoạn thẳng thì **cách đều hai mút** của đoạn thẳng đó ($$MA = MB$$).
- Ngược lại, điểm cách đều hai mút của một đoạn thẳng thì **nằm trên đường trung trực** của đoạn thẳng đó.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter24/13_05_duong_trung_truc.svg' | relative_url }}" alt="Đường trung trực d của đoạn thẳng AB" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Nhầm đỉnh cân:** Nếu đề bài nói $$\triangle ABC$$ cân tại $$B$$ thì $$BA = BC$$ và $$\widehat{A} = \widehat{C}$$ (không phải luôn luôn cân tại $$A$$!).
2. **Bỏ sót trường hợp khi đề không nêu rõ góc ở đỉnh hay góc ở đáy:** Nếu đề chỉ cho "$$\triangle ABC$$ cân có một góc bằng $$70^\circ$$" mà không nói cân tại đâu, ta phải xét cả $$2$$ trường hợp ($$70^\circ$$ là góc ở đỉnh, hoặc $$70^\circ$$ là góc ở đáy).
3. **Nhầm đường trung trực với đường trung tuyến:** Đường trung trực phải vừa **đi qua trung điểm** vừa **vuông góc** với đoạn thẳng (không nhất thiết đi qua đỉnh đối diện của tam giác).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính góc tam giác cân).**
a) Cho $$\triangle ABC$$ cân tại $$A$$ biết $$\widehat{A} = 50^\circ$$. Tính $$\widehat{B}$$ và $$\widehat{C}$$.
b) Cho một tam giác cân có một góc bằng $$70^\circ$$. Tính các góc còn lại của tam giác đó.

**Lời giải.**
a) Vì $$\triangle ABC$$ cân tại $$A$$ nên $$\widehat{B} = \widehat{C}$$. Ta có:

$$\widehat{B} = \widehat{C} = \frac{180^\circ - \widehat{A}}{2} = \frac{180^\circ - 50^\circ}{2} = 65^\circ.$$

b) Vì chưa biết $$70^\circ$$ là góc ở đỉnh hay góc ở đáy, ta chia $$2$$ trường hợp:
- *Trường hợp 1:* Góc ở đỉnh bằng $$70^\circ$$. Khi đó mỗi góc ở đáy bằng $$\dfrac{180^\circ - 70^\circ}{2} = 55^\circ$$. Bộ ba góc là $$(70^\circ, 55^\circ, 55^\circ)$$.
- *Trường hợp 2:* Góc ở đáy bằng $$70^\circ$$. Khi đó góc ở đáy còn lại cũng bằng $$70^\circ$$, và góc ở đỉnh bằng $$180^\circ - 2 \cdot 70^\circ = 40^\circ$$. Bộ ba góc là $$(40^\circ, 70^\circ, 70^\circ)$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Nhận biết tam giác đều).** Cho $$\triangle ABC$$ cân tại $$A$$ có $$\widehat{B} = 60^\circ$$. Chứng minh $$\triangle ABC$$ là tam giác đều.

**Lời giải.**
Vì $$\triangle ABC$$ cân tại $$A$$ nên $$\widehat{C} = \widehat{B} = 60^\circ$$.
Suy ra $$\widehat{A} = 180^\circ - (\widehat{B} + \widehat{C}) = 180^\circ - 120^\circ = 60^\circ$$.
Xét tam giác có $$\widehat{A} = \widehat{B} = 60^\circ$$ (cân tại $$C$$) nên $$CA = CB$$; kết hợp $$AB = AC$$ (cân tại $$A$$), ta được $$AB = BC = CA$$. Vậy $$\triangle ABC$$ là tam giác đều.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đường trung trực).** Cho đoạn thẳng $$AB = 8\text{ cm}$$. Đường trung trực $$d$$ của $$AB$$ cắt $$AB$$ tại $$M$$. Lấy điểm $$C$$ trên $$d$$ sao cho $$CA = 5\text{ cm}$$. Tính độ dài $$MB$$, $$CB$$ và số đo góc $$\widehat{CMB}$$.

**Lời giải.**
- Vì $$d$$ là đường trung trực của $$AB$$ tại $$M$$ nên $$M$$ là trung điểm của $$AB$$ và $$d \perp AB$$.
- Do đó $$MB = \dfrac{AB}{2} = \dfrac{8}{2} = 4\text{ cm}$$ và $$\widehat{CMB} = 90^\circ$$.
- Vì $$C$$ nằm trên đường trung trực $$d$$ của $$AB$$ nên $$C$$ cách đều $$A$$ và $$B$$, suy ra $$CB = CA = 5\text{ cm}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tam giác cân và đường song song).** Cho $$\triangle ABC$$ cân tại $$A$$. Trên cạnh $$AB$$ lấy điểm $$D$$, trên cạnh $$AC$$ lấy điểm $$E$$ sao cho $$AD = AE$$. Chứng minh $$DE \parallel BC$$.

**Lời giải.**
- Trong $$\triangle ABC$$ cân tại $$A$$: $$\widehat{B} = \dfrac{180^\circ - \widehat{A}}{2}$$.
- Vì $$AD = AE$$ nên $$\triangle ADE$$ cũng cân tại $$A$$, suy ra $$\widehat{ADE} = \dfrac{180^\circ - \widehat{A}}{2}$$.
- Do đó $$\widehat{ADE} = \widehat{B}$$. Mà hai góc này ở vị trí đồng vị nên $$DE \parallel BC$$.
</div>

## Ứng dụng

- **Kiến trúc mái nhà và cầu dây văng:** Hình dáng tam giác cân giúp phân bổ trọng lực đồng đều sang hai bên tường trụ, tạo sự cân bằng thẩm mĩ và kết cấu bền vững cho mái nhà chữ A hay các tháp cầu.
- **Định vị trạm phát sóng và nhà ga (Bài toán mở đầu):** Để đặt một nhà ga hoặc trạm phát Wi-Fi trên hành lang thẳng $$d$$ sao cho khoảng cách tới hai địa điểm $$A$$ và $$B$$ bằng nhau, ta chỉ cần dựng **đường trung trực** của đoạn $$AB$$ bằng thước và compa rồi lấy giao điểm của nó với đường thẳng $$d$$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Cho $$\triangle ABC$$ cân tại $$B$$ biết $$\widehat{A} = 52^\circ$$. Tính $$\widehat{C}$$ và $$\widehat{B}$$.
2. Cho đoạn thẳng $$PQ = 12\text{ cm}$$ và đường trung trực $$d$$ cắt $$PQ$$ tại $$I$$. Lấy $$K \in d$$ sao cho $$KP = 10\text{ cm}$$. Tính $$IQ$$ và $$KQ$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Vì $$\triangle ABC$$ cân tại $$B$$ nên $$\widehat{C} = \widehat{A} = 52^\circ$$, suy ra $$\widehat{B} = 180^\circ - 2 \cdot 52^\circ = 76^\circ$$.
2. $$IQ = \dfrac{PQ}{2} = 6\text{ cm}$$; $$KQ = KP = 10\text{ cm}$$.

</details>

### Bậc 2: Hiểu khái niệm

1. Một tam giác cân có một góc bằng $$100^\circ$$. Tại sao bài toán này chỉ có **một** bộ đáp án duy nhất chứ không phải hai trường hợp như khi góc bằng $$70^\circ$$?
2. Trong một tam giác bất kì, đường trung trực của cạnh $$BC$$ có nhất thiết đi qua đỉnh $$A$$ không? Khi nào thì nó đi qua đỉnh $$A$$?

<details markdown="1">
<summary>Đáp án</summary>

1. Vì tam giác không thể có hai góc tù ($$100^\circ + 100^\circ = 200^\circ > 180^\circ$$), nên góc $$100^\circ$$ bắt buộc phải là **góc ở đỉnh**. Hai góc ở đáy mỗi góc bằng $$\dfrac{180^\circ - 100^\circ}{2} = 40^\circ$$.
2. Không nhất thiết. Đường trung trực của $$BC$$ chỉ đi qua đỉnh $$A$$ khi $$A$$ cách đều $$B$$ và $$C$$, tức là khi $$AB = AC$$ ($$\triangle ABC$$ cân tại $$A$$).

</details>

### Bậc 3: Phân tích và Chứng minh

![Minh họa đường trung trực đoạn thẳng và điểm cách đều 3 ngôi làng]({{ site.baseurl }}/public/images/chapter24/ex_13_05_perp_bisector.svg)

1. Cho $$\triangle ABC$$ cân tại $$A$$. Trên tia đối của tia $$BC$$ lấy điểm $$D$$, trên tia đối của tia $$CB$$ lấy điểm $$E$$ sao cho $$BD = CE$$. Chứng minh $$\triangle ADE$$ là tam giác cân.
2. Cho $$\triangle ABC$$ nhọn ($$AB < AC$$). Đường trung trực của cạnh $$BC$$ cắt $$AC$$ tại $$D$$ và cắt $$BC$$ tại $$M$$. Chứng minh $$AD + DB = AC$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Vì $$\triangle ABC$$ cân tại $$A$$ nên $$AB = AC$$ và $$\widehat{ABC} = \widehat{ACB}$$.
   Ta có $$\widehat{ABD} = 180^\circ - \widehat{ABC}$$ (kề bù) và $$\widehat{ACE} = 180^\circ - \widehat{ACB}$$ (kề bù), suy ra $$\widehat{ABD} = \widehat{ACE}$$.
   Xét $$\triangle ABD$$ và $$\triangle ACE$$ có: $$AB = AC$$, $$\widehat{ABD} = \widehat{ACE}$$, $$BD = CE$$. Suy ra $$\triangle ABD = \triangle ACE$$ (c.g.c) $$\implies AD = AE$$. Vậy $$\triangle ADE$$ cân tại $$A$$.
2. Vì $$D$$ nằm trên đường trung trực của $$BC$$ nên $$DB = DC$$.
   Vì $$D$$ nằm trên đoạn $$AC$$ nên $$AD + DC = AC$$. Thay $$DC = DB$$ vào ta được $$AD + DB = AC$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Bảng dưới đây so sánh ba loại tam giác đặc biệt. Hãy hoàn thành các giá trị còn thiếu và giải thích vì sao tam giác đều có nhiều trục đối xứng hơn tam giác cân.

| Loại tam giác | Số cạnh bằng nhau | Số đo các góc | Số trục đối xứng |
| :--- | :--- | :--- | :--- |
| Tam giác cân (không đều) | $$2$$ | Hai góc đáy bằng nhau ($$< 90^\circ$$) | $$1$$ |
| Tam giác vuông cân | $$2$$ | $$?$$ | $$1$$ |
| Tam giác đều | $$3$$ | $$?$$ | $$?$$ |

<details markdown="1">
<summary>Đáp án</summary>

- **Tam giác vuông cân:** các góc là $$90^\circ, 45^\circ, 45^\circ$$.
- **Tam giác đều:** cả ba góc đều bằng $$60^\circ$$, có **$$3$$ trục đối xứng** (vì cả ba đường trung trực của ba cạnh đều đi qua đỉnh đối diện tương ứng). Tam giác cân không đều chỉ có đúng $$1$$ đường trung trực của cạnh đáy đi qua đỉnh cân nên chỉ có $$1$$ trục đối xứng.

</details>

### Bậc 5: Khám phá mở rộng

1. Ở bài toán mở đầu, đường trung trực giúp tìm điểm trên đường thẳng $$d$$ cách đều $$2$$ ngôi làng $$A$$ và $$B$$. Nếu có **ba** ngôi làng $$A, B, C$$ không thẳng hàng và muốn đặt một bệnh viện cách đều cả $$3$$ ngôi làng đó, ta phải dùng mấy đường trung trực để tìm ra vị trí ấy?
2. Nếu một tam giác cân có hai góc ở đáy bằng $$60^\circ$$ thì thành tam giác đều; còn nếu tam giác cân có góc ở đỉnh gần tiến tới $$180^\circ$$ thì hình dáng của nó sẽ biến đổi như thế nào?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $$\triangle MNP$$ cân tại $$M$$, biết $$\widehat{N} = 70^\circ$$. Tính góc ở đỉnh $$\widehat{M}$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$\triangle MNP$$ cân tại $$M$$ nên $$\widehat{P} = \widehat{N} = 70^\circ$$.
Suy ra $$\widehat{M} = 180^\circ - (70^\circ + 70^\circ) = 40^\circ$$.

</details>

**Bài tập 2 (Thông hiểu).** Một tam giác vuông cân có góc ở đỉnh bằng $$90^\circ$$. Tính hai góc nhọn ở đáy.

<details markdown="1">
<summary>Đáp án</summary>

Hai góc ở đáy bằng nhau và có tổng bằng $$90^\circ$$, nên mỗi góc bằng $$45^\circ$$.

</details>

**Bài tập 3 (Vận dụng).** Cho $$\triangle ABC$$ cân tại $$A$$, $$M$$ là trung điểm của $$BC$$. Chứng minh $$AM$$ là đường trung trực của $$BC$$ và là tia phân giác của $$\widehat{BAC}$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$AB = AC$$ nên điểm $$A$$ cách đều $$B$$ và $$C$$, suy ra $$A$$ nằm trên đường trung trực của $$BC$$.
Mà $$M$$ là trung điểm $$BC$$ nên đường thẳng $$AM$$ chính là đường trung trực của $$BC$$ (do đó $$AM \perp BC$$).
Hơn nữa $$\triangle ABM = \triangle ACM$$ (c.c.c) $$\implies \widehat{BAM} = \widehat{CAM}$$, vậy $$AM$$ là tia phân giác của $$\widehat{BAC}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tam giác cân:** $$2$$ cạnh bên bằng nhau $$\iff$$ $$2$$ góc ở đáy bằng nhau. Tam giác cân có một góc $$60^\circ$$ là **tam giác đều**.
- **Đường trung trực của $$AB$$:** vuông góc với $$AB$$ tại trung điểm của $$AB$$. Mọi điểm nằm trên đó đều cách đều $$A$$ và $$B$$ (và ngược lại).
</div>
