---
layout: post
title: "Quan hệ giữa góc và cạnh, đường xiên và đường vuông góc"
chapter: '24'
order: 6
lang: vi
categories:
- chapter24
lesson_type: required
excerpt: "Trong một tam giác, góc lớn hơn đối diện với cạnh lớn hơn; đường vuông góc là đường ngắn nhất từ một điểm đến đường thẳng."
---

Muốn bơi từ bờ sông ra một cái cọc cắm giữa đường thẳng đối diện sao cho **ngắn nhất**, ai cũng chọn bơi vuông góc với bờ chứ không bơi xiên chéo. Trong tam giác cũng vậy: cạnh dài nhất luôn nằm đối diện với góc lớn nhất!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- so sánh độ dài hai cạnh dựa vào hai góc đối diện (và ngược lại) trong một tam giác;
- phân biệt **đường vuông góc**, **đường xiên** và **hình chiếu** kẻ từ một điểm đến một đường thẳng;
- vận dụng định lí đường vuông góc luôn ngắn hơn mọi đường xiên để so sánh độ dài đoạn thẳng.

</div>

## Bài toán mở đầu

Một nhân viên cứu hộ đang đứng tại vị trí $$A$$ trên một phao nổi ngoài biển, cách bờ biển thẳng $$d$$ một khoảng cố định. Trên bờ biển có hai trạm y tế đặt tại $$H$$ (sao cho $$AH \perp d$$) và $$B$$ (cách $$H$$ một đoạn về phía phải). Khi có tín hiệu khẩn cấp, anh ta cần chọn đường bơi thẳng từ $$A$$ vào bờ ngắn nhất.

**Câu hỏi:** Anh ta phải bơi vào điểm nào trên bờ để quãng đường bơi là ngắn nhất, và trong một tam giác bất kì, làm sao biết ngay cạnh nào dài nhất mà không cần dùng thước đo?

## Trực giác và Khám phá

Hãy cầm một chiếc compa mở hai chân $$AB$$ và $$AC$$ có độ dài cố định. Khi bạn từ từ mở rộng góc $$\widehat{A}$$ ở đỉnh compa ra to hơn, khoảng cách giữa hai đầu nhọn $$B$$ và $$C$$ lập tức giãn dài theo; ngược lại, khép góc $$\widehat{A}$$ nhỏ lại thì cạnh đối diện $$BC$$ co ngắn lại. Trong một tam giác, góc và cạnh đối diện luôn "đồng hành" với nhau: góc mở càng rộng thì cạnh đối diện càng dài!

Từ quy luật tự nhiên ấy, hãy nhìn vào tình huống của nhân viên cứu hộ. Kẻ đoạn $$AH$$ vuông góc với bờ biển $$d$$ ($$H \in d$$). Nếu anh ta bơi xiên tới bất kì điểm $$B \neq H$$ nào khác trên bờ, ba điểm $$A, H, B$$ tạo thành một tam giác vuông tại $$H$$. Trong tam giác vuông này, góc $$\widehat{H} = 90^\circ$$ chắc chắn lớn hơn góc nhọn $$\widehat{B}$$. Vì góc lớn hơn đối diện với cạnh lớn hơn, cạnh $$AB$$ (đường xiên) bắt buộc phải dài hơn $$AH$$ (đường vuông góc). Bơi vuông góc luôn là lựa chọn ngắn nhất!

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Quan hệ giữa góc và cạnh đối diện trong một tam giác).** Trong một tam giác:
1. Góc đối diện với **cạnh lớn hơn** là **góc lớn hơn**.
2. Cạnh đối diện với **góc lớn hơn** là **cạnh lớn hơn**.
</div>

<div class="textbook-statement" markdown="1">
**Hệ quả.**
- Trong tam giác vuông, góc vuông là góc lớn nhất nên **cạnh huyền** là cạnh dài nhất.
- Trong tam giác tù, góc tù là góc lớn nhất nên **cạnh đối diện với góc tù** là cạnh dài nhất.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đường vuông góc, đường xiên và hình chiếu).** Từ điểm $$A$$ nằm ngoài đường thẳng $$d$$, kẻ $$AH \perp d$$ ($$H \in d$$) và lấy điểm $$B \in d$$ ($$B \neq H$$). Khi đó:
- Đoạn thẳng $$AH$$ là **đường vuông góc** kẻ từ $$A$$ đến $$d$$ (độ dài $$AH$$ gọi là **khoảng cách** từ điểm $$A$$ đến đường thẳng $$d$$).
- Đoạn thẳng $$AB$$ là **đường xiên** kẻ từ $$A$$ đến $$d$$.
- Đoạn thẳng $$HB$$ là **hình chiếu** của đường xiên $$AB$$ trên đường thẳng $$d$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Quan hệ giữa đường vuông góc và đường xiên).** Trong các đường xiên và đường vuông góc kẻ từ một điểm ở ngoài một đường thẳng đến đường thẳng đó, **đường vuông góc là đường ngắn nhất**:

$$AH < AB \quad (\forall B \in d, B \neq H).$$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter24/13_06_duong_xien_hinh_chieu.svg' | relative_url }}" alt="Đường vuông góc AH và các đường xiên AB, AC" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xét $$\triangle AHB$$ vuông tại $$H$$. Vì $$\widehat{H} = 90^\circ$$ là góc lớn nhất trong tam giác vuông nên cạnh đối diện với nó là $$AB$$ (cạnh huyền) dài hơn cạnh $$AH$$: $$AH < AB$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **So sánh góc và cạnh ở hai tam giác khác nhau:** Định lí 1 chỉ áp dụng trong **cùng một tam giác**. Không thể thấy $$\widehat{A} = 70^\circ$$ trong $$\triangle ABC$$ lớn hơn $$\widehat{D} = 50^\circ$$ trong $$\triangle DEF$$ mà kết luận $$BC > EF$$!
2. **Xác định nhầm cạnh đối diện:** Cạnh đối diện với đỉnh $$A$$ là $$BC$$ (chứa hai chữ cái còn lại).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Sắp xếp cạnh từ số đo góc).** Cho $$\triangle ABC$$ có $$\widehat{A} = 80^\circ$$, $$\widehat{B} = 45^\circ$$. Hãy sắp xếp độ dài ba cạnh của $$\triangle ABC$$ theo thứ tự tăng dần.

**Lời giải.**
Theo định lí tổng ba góc trong $$\triangle ABC$$:

$$\widehat{C} = 180^\circ - (80^\circ + 45^\circ) = 55^\circ.$$

Vì $$\widehat{B} < \widehat{C} < \widehat{A}$$ ($$45^\circ < 55^\circ < 80^\circ$$) nên các cạnh đối diện tương ứng thoả mãn:

$$AC < AB < BC.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Sắp xếp góc từ độ dài cạnh).** Cho $$\triangle MNP$$ có chu vi bằng $$24\text{ cm}$$, biết $$MN = 6\text{ cm}$$ và $$NP = 10\text{ cm}$$. Sắp xếp các góc $$\widehat{M}, \widehat{N}, \widehat{P}$$ theo thứ tự tăng dần.

**Lời giải.**
Độ dài cạnh còn lại là: $$MP = 24 - (6 + 10) = 8\text{ cm}$$.
Ta có $$MN < MP < NP$$ (vì $$6 < 8 < 10$$).
Theo định lí quan hệ giữa góc và cạnh đối diện, các góc đối diện tương ứng thoả mãn:

$$\widehat{P} < \widehat{N} < \widehat{M}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đường vuông góc và đường xiên).** Từ điểm $$A$$ nằm ngoài đường thẳng $$d$$, kẻ $$AH \perp d$$ ($$H \in d$$). Lấy hai điểm $$B$$ và $$C$$ trên $$d$$ sao cho $$H$$ nằm giữa $$B$$ và $$C$$. Chứng minh $$AB + AC > BC$$ bằng hai cách khác nhau, và so sánh $$AH$$ với $$\dfrac{AB + AC}{2}$$.

**Lời giải.**
- *Cách 1:* Áp dụng bất đẳng thức tam giác cho $$\triangle ABC$$, ta có ngay $$AB + AC > BC$$.
- *Cách 2:* Vì $$H$$ nằm giữa $$B$$ và $$C$$ nên $$BH + HC = BC$$. Trong các tam giác vuông $$\triangle AHB$$ và $$\triangle AHC$$, đường xiên luôn dài hơn hình chiếu (hoặc đường vuông góc): $$AB > BH$$ và $$AC > HC$$. Cộng lại được $$AB + AC > BH + HC = BC$$.
- Vì $$AH$$ là đường vuông góc còn $$AB, AC$$ là hai đường xiên nên $$AH < AB$$ và $$AH < AC$$. Cộng vế theo vế: $$2AH < AB + AC \implies AH < \dfrac{AB + AC}{2}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (So sánh đoạn thẳng trong tam giác vuông).** Cho $$\triangle ABC$$ vuông tại $$A$$. Trên cạnh $$AB$$ lấy điểm $$D$$ ($$D \neq A, B$$) và trên cạnh $$AC$$ lấy điểm $$E$$ ($$E \neq A, C$$). Chứng minh $$DE < BC$$.

**Lời giải.**
Nối $$D$$ với $$C$$.
- Xét $$\triangle ADC$$ vuông tại $$A$$, $$DC$$ là cạnh huyền nên $$DC > AC$$ và trong $$\triangle ADE$$ có $$\widehat{AED}$$ là góc nhọn, suy ra góc kề bù $$\widehat{DEC} > 90^\circ$$ (góc tù).
- Trong $$\triangle DEC$$ có góc $$\widehat{DEC}$$ là góc tù (lớn nhất) nên cạnh đối diện $$DC$$ là cạnh dài nhất $$\implies DE < DC$$.
- Tương tự, xét $$\triangle DBC$$ có $$\widehat{BDC}$$ kề bù với góc nhọn $$\widehat{ADC}$$ nên $$\widehat{BDC} > 90^\circ$$ (góc tù). Do đó trong $$\triangle DBC$$, cạnh đối diện $$BC$$ là cạnh dài nhất $$\implies DC < BC$$.

Từ hai bất đẳng thức trên, ta suy ra $$DE < DC < BC$$.
</div>

## Ứng dụng

- **Cứu hộ và quy hoạch hạ tầng:** Khi lắp đặt đường ống dẫn nước sạch, đường dây điện hay cáp quang từ một trạm chính $$A$$ nối ra trục đường quốc lộ thẳng $$d$$, các kĩ sư luôn ưu tiên kẻ đường vuông góc $$AH \perp d$$ để đạt độ dài ngắn nhất, tiết kiệm vật liệu và chi phí đào đắp.
- **Nhận diện thanh chịu lực chính:** Trong kết cấu giàn tam giác, góc đối diện với thanh giằng nào lớn nhất thì thanh đó dài nhất; nhờ vậy kĩ sư nhanh chóng kiểm tra độ võng và giới hạn chiều dài vật liệu chỉ qua bản vẽ góc.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa quan hệ góc-cạnh đối diện và đường vuông góc-đường xiên]({{ site.baseurl }}/public/images/chapter24/ex_13_06_angle_side_oblique.svg)

1. Cho $$\triangle ABC$$ có $$\widehat{A} = 62^\circ$$, $$\widehat{B} = 71^\circ$$. Tìm cạnh dài nhất và cạnh ngắn nhất của $$\triangle ABC$$.
2. Cho $$\triangle DEF$$ có $$DE = 7\text{ cm}$$, $$EF = 11\text{ cm}$$, $$DF = 9\text{ cm}$$. Sắp xếp các góc $$\widehat{D}, \widehat{E}, \widehat{F}$$ theo thứ tự giảm dần.

<details markdown="1">
<summary>Đáp án</summary>

1. $$\widehat{C} = 180^\circ - (62^\circ + 71^\circ) = 47^\circ$$. Vì $$\widehat{C} < \widehat{A} < \widehat{B}$$ ($$47^\circ < 62^\circ < 71^\circ$$) nên $$AB < BC < AC$$. Cạnh dài nhất là $$AC$$, cạnh ngắn nhất là $$AB$$.
2. Vì $$EF > DF > DE$$ ($$11 > 9 > 7$$) nên $$\widehat{D} > \widehat{E} > \widehat{F}$$.

</details>

### Bậc 2: Hiểu khái niệm

1. Cho $$\triangle ABC$$ có $$\widehat{A} = 50^\circ$$, $$BC = 6\text{ cm}$$ và $$\triangle MNP$$ có $$\widehat{M} = 80^\circ$$, $$NP = 4\text{ cm}$$. Tại sao ở đây $$\widehat{M} > \widehat{A}$$ nhưng cạnh đối diện $$NP < BC$$? Điều này có mâu thuẫn với Định lí 1 không?
2. Trong $$\triangle ABC$$ nhọn có đường cao $$AH$$ ($$H \in BC$$). So sánh $$AH$$ với $$AB$$ và $$AC$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Không hề mâu thuẫn, vì Định lí 1 chỉ áp dụng khi so sánh hai cạnh và hai góc đối diện trong **cùng một tam giác**, còn $$\triangle ABC$$ và $$\triangle MNP$$ là hai tam giác khác nhau.
2. $$AH$$ là đường vuông góc, còn $$AB$$ và $$AC$$ là các đường xiên kẻ từ $$A$$ đến $$BC$$ nên $$AH < AB$$ và $$AH < AC$$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Cho $$\triangle ABC$$ nhọn có ba đường cao $$AD, BE, CF$$. Chứng minh rằng tổng độ dài ba đường cao luôn nhỏ hơn chu vi của tam giác:

$$AD + BE + CF < AB + BC + CA.$$

2. Cho $$\triangle ABC$$ có $$AB < AC$$, gọi $$M$$ là trung điểm của $$BC$$. Trên tia đối của tia $$MA$$ lấy điểm $$D$$ sao cho $$MD = MA$$. Chứng minh $$\widehat{BAM} > \widehat{CAM}$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Vì đường vuông góc ngắn hơn đường xiên (cạnh huyền trong tam giác vuông tương ứng) nên: $$AD < AB$$, $$BE < BC$$, $$CF < CA$$. Cộng vế theo vế ba bất đẳng thức cùng chiều, ta được $$AD + BE + CF < AB + BC + CA$$.
2. Xét $$\triangle MAB$$ và $$\triangle MDC$$ có $$MA = MD$$, $$\widehat{AMB} = \widehat{DMC}$$ (đối đỉnh), $$MB = MC$$. Suy ra $$\triangle MAB = \triangle MDC$$ (c.g.c) $$\implies AB = DC$$ và $$\widehat{BAM} = \widehat{CDM}$$.
   Trong $$\triangle ADC$$, vì $$DC = AB < AC$$ nên góc đối diện thoả mãn $$\widehat{DAC} < \widehat{ADC}$$, tức $$\widehat{CAM} < \widehat{CDM} = \widehat{BAM}$$. Vậy $$\widehat{BAM} > \widehat{CAM}$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Bảng dưới đây xét các đường xiên kẻ từ điểm $$A$$ đến đường thẳng $$d$$ ($$AH \perp d$$) với hai điểm $$B, C$$ nằm cùng phía đối với $$H$$. Hãy hoàn thành cột so sánh giữa $$AB$$ và $$AC$$ và giải thích cơ sở (gợi ý: dùng góc tù ở tam giác $$\triangle ABC$$).

| Độ dài hình chiếu $$HB$$ và $$HC$$ | So sánh đường xiên $$AB$$ và $$AC$$ | Góc lớn hơn trong $$\triangle ABC$$ |
| :--- | :--- | :--- |
| $$HB < HC$$ ($$B$$ nằm giữa $$H$$ và $$C$$) | $$?$$ | $$\widehat{ABC}$$ (tù) $$> \widehat{ACB}$$ (nhọn) |
| $$HB = HC$$ | $$AB = AC$$ | $$\widehat{ABC} = \widehat{ACB}$$ |

<details markdown="1">
<summary>Đáp án</summary>

Khi $$HB < HC$$ ($$B$$ nằm giữa $$H$$ và $$C$$), góc $$\widehat{ABC}$$ kề bù với góc nhọn $$\widehat{ABH}$$ nên $$\widehat{ABC} > 90^\circ$$ (góc tù). Trong $$\triangle ABC$$, cạnh đối diện góc tù $$\widehat{ABC}$$ là cạnh lớn nhất, suy ra **$$AB < AC$$**. (Đường xiên nào có hình chiếu lớn hơn thì lớn hơn!)

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu đứng trong không gian $$3$$ chiều (chẳng hạn đỉnh $$A$$ là bóng đèn trên trần nhà và mặt sàn là một mặt phẳng), liệu đường đi ngắn nhất từ bóng đèn xuống mặt sàn có vẫn là đoạn vuông góc với mặt sàn không?
2. Trong một tam giác, đường trung tuyến xuất phát từ $$A$$ có nhất thiết lớn hơn đường cao xuất phát từ $$A$$ không? Khi nào hai đường đó bằng nhau?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $$\triangle MNP$$ có $$MN = 5\text{ cm}, NP = 8\text{ cm}, MP = 6\text{ cm}$$. Góc nào là góc lớn nhất của $$\triangle MNP$$?

<details markdown="1">
<summary>Đáp án</summary>

Cạnh dài nhất là $$NP = 8\text{ cm}$$, nên góc đối diện là **$$\widehat{M}$$** là góc lớn nhất.

</details>

**Bài tập 2 (Thông hiểu).** Cho $$\triangle ABC$$ vuông tại $$A$$. Trên cạnh $$AC$$ lấy điểm $$M$$ nằm giữa $$A$$ và $$C$$. So sánh $$AB$$ và $$BM$$.

<details markdown="1">
<summary>Đáp án</summary>

Xét $$\triangle ABM$$ vuông tại $$A$$, $$BM$$ là cạnh huyền nên $$BM > AB$$. (Hoặc $$AB$$ là đường vuông góc, $$BM$$ là đường xiên kẻ từ $$B$$ đến $$AC$$.)

</details>

**Bài tập 3 (Vận dụng).** Cho $$\triangle ABC$$ có $$M$$ là trung điểm của $$BC$$, biết $$AB < AC$$. Giải thích tại sao $$\widehat{AMB} < \widehat{AMC}$$ (hoặc so sánh đường cao với $$AM$$). Thử với bài toán khác: cho $$\triangle ABC$$ vuông tại $$A$$, tia phân giác của $$\widehat{B}$$ cắt $$AC$$ tại $$D$$. So sánh $$DA$$ và $$DC$$.

<details markdown="1">
<summary>Đáp án</summary>

Kẻ $$DH \perp BC$$ ($$H \in BC$$). Vì $$BD$$ là tia phân giác $$\widehat{ABC}$$ nên $$DA = DH$$ (tính chất điểm thuộc tia phân giác cách đều hai cạnh góc).
Trong tam giác vuông $$\triangle DHC$$ ($$\widehat{H} = 90^\circ$$), $$DC$$ là cạnh huyền nên $$DC > DH$$.
Suy ra $$DC > DA$$ (hay $$DA < DC$$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Trong một tam giác:** góc lớn hơn $$\iff$$ cạnh đối diện lớn hơn.
- **Đường vuông góc và đường xiên:** đường vuông góc ngắn hơn mọi đường xiên kẻ từ cùng một điểm đến đường thẳng ($$AH < AB$$).
</div>
