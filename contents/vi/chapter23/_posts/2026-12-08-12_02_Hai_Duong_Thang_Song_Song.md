---
layout: post
title: "Hai đường thẳng song song và dấu hiệu nhận biết"
chapter: '23'
order: 2
lang: vi
categories:
- chapter23
lesson_type: required
excerpt: "Các cặp góc so le trong, đồng vị tạo bởi cát tuyến và dấu hiệu nhận biết hai đường thẳng song song."
---

Làm thế nào người thợ mộc kiểm tra hai thanh gỗ đặt xa nhau có thực sự **song song** không mà không thể kéo dài chúng vô tận? Họ chỉ cần đặt một thước chéo cắt ngang cả hai thanh gỗ và đo góc tại hai giao điểm! Chỉ một phép đo gián tiếp qua "đường liên kết" ấy lại cho ta câu trả lời chính xác tuyệt đối.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận diện đúng các cặp **góc so le trong**, **góc đồng vị** và **góc trong cùng phía** khi một đường thẳng cắt hai đường thẳng;
- vận dụng dấu hiệu nhận biết để chứng minh hai đường thẳng song song;
- biết cách vẽ một đường thẳng đi qua điểm cho trước và song song với đường thẳng đã cho bằng ê ke.

</div>

## Bài toán mở đầu

Trên công trường đường sắt, hai kỹ sư cần kiểm tra xem hai thanh ray thép $$a$$ và $$b$$ đặt cách nhau gần $$1{,}5\text{ m}$$ có thực sự song song với nhau trên một đoạn thẳng dài hay không. Rõ ràng họ không thể kéo dài hai thanh ray ra vô tận để xem chúng có cắt nhau không! Thay vào đó, họ đặt một thanh thước thẳng $$c$$ cắt chéo qua cả hai thanh ray tại $$A$$ và $$B$$, rồi đo một góc ở mỗi giao điểm.

**Câu hỏi:** Nếu góc tạo bởi thước $$c$$ và thanh ray $$a$$ ở phía trên bên phải bằng $$68^\circ$$, thì góc ở vị trí tương ứng (hoặc so le bên trong) tại thanh ray $$b$$ phải bằng bao nhiêu để khẳng định chắc chắn hai thanh ray song song?

## Trực giác và Khám phá

Khi một đường thẳng $$c$$ (gọi là **cát tuyến**) cắt hai đường thẳng $$a$$ và $$b$$ lần lượt tại $$A$$ và $$B$$, đường thẳng $$c$$ đóng vai trò như một đường trung gian cho phép ta so sánh "độ nghiêng" của $$a$$ và $$b$$:

- Nếu $$a$$ và $$b$$ nghiêng theo **cùng một góc** so với đường thẳng $$c$$ (tức là cặp góc **đồng vị** bằng nhau), thì khi trượt dọc theo đường $$c$$, đường thẳng $$a$$ giống như được tịnh tiến thẳng sang $$b$$ mà không hề xoay đi chút nào. Do đó $$a$$ và $$b$$ không bao giờ cắt nhau.
- Nhờ tính chất hai góc đối đỉnh bằng nhau, khi một cặp góc đồng vị bằng nhau thì cặp góc **so le trong** tương ứng cũng tự động bằng nhau, và cặp góc **trong cùng phía** sẽ bù nhau (tổng bằng $$180^\circ$$).

Hãy kéo thanh trượt trong mô phỏng dưới đây để thay đổi độ nghiêng của đường cắt và quan sát mối quan hệ giữa các góc so le trong và trong cùng phía:

{% include interactive-frame.html path="interactives/chapter23/parallel-angles.html" title="Minh hoạ: Góc tạo bởi hai đường thẳng song song" description="Thay đổi góc nghiêng cát tuyến để kiểm tra cặp góc so le trong bằng nhau và trong cùng phía bù nhau." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hai đường thẳng song song).** Hai đường thẳng **song song** là hai đường thẳng không có điểm chung. Ký hiệu: $$a \parallel b$$.

*(Trong hình học phẳng, hai đường thẳng phân biệt chỉ có thể cắt nhau tại một điểm hoặc song song với nhau.)*
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Các cặp góc tạo bởi một đường thẳng cắt hai đường thẳng).** Khi đường thẳng $$c$$ cắt hai đường thẳng $$a$$ và $$b$$ lần lượt tại $$A$$ và $$B$$, tại mỗi giao điểm có $$4$$ góc (tổng cộng $$8$$ góc). Xét dải miền nằm giữa $$a$$ và $$b$$ (gọi là miền trong):

- **Hai góc so le trong:** nằm ở miền *bên trong* giữa $$a$$ và $$b$$, ở hai phía khác nhau của đường cắt $$c$$ (tạo thành hình chữ **Z**).
- **Hai góc đồng vị:** nằm ở *cùng một phía* của đường cắt $$c$$, và cùng nằm phía trên (hoặc cùng phía dưới) đối với $$a$$ và $$b$$ (tạo thành hình chữ **F**).
- **Hai góc trong cùng phía:** nằm ở miền *bên trong* giữa $$a$$ và $$b$$ và ở *cùng một phía* của đường cắt $$c$$ (tạo thành hình chữ **U**).
</div>

<figure style="text-align:center;margin:1.25rem 0;">
  <img src="{{ '/public/images/chapter23/12_02_goc_cat_tuyen.svg' | relative_url }}" alt="Đường thẳng c cắt hai đường thẳng a và b tại A và B tạo 8 góc" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Dấu hiệu nhận biết hai đường thẳng song song).** Nếu đường thẳng $$c$$ cắt hai đường thẳng $$a, b$$ và trong các góc tạo thành có:

1. một cặp **góc so le trong bằng nhau**, hoặc
2. một cặp **góc đồng vị bằng nhau**,

thì $$a$$ và $$b$$ **song song** với nhau ($$a \parallel b$$).
</div>

<div class="textbook-theorem" markdown="1">
**Hệ quả (Hai góc trong cùng phía bù nhau).** Nếu đường thẳng $$c$$ cắt hai đường thẳng $$a, b$$ và trong các góc tạo thành có một cặp **góc trong cùng phía bù nhau** (tổng số đo bằng $$180^\circ$$) thì $$a \parallel b$$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Giả sử $$\widehat{A_1}$$ và $$\widehat{B_2}$$ là hai góc trong cùng phía có $$\widehat{A_1} + \widehat{B_2} = 180^\circ$$.

Gọi $$\widehat{A_2}$$ là góc kề bù với $$\widehat{A_1}$$ và nằm ở vị trí đồng vị với $$\widehat{B_2}$$. Khi đó:
$$\widehat{A_2} = 180^\circ - \widehat{A_1} = \widehat{B_2}.$$
Vì $$\widehat{A_2}$$ và $$\widehat{B_2}$$ là cặp góc đồng vị bằng nhau nên theo Dấu hiệu nhận biết, ta kết luận $$a \parallel b$$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Mẹo nhận diện nhanh "Z – F – U".**

| Tên cặp góc | Hình chữ cái gợi nhớ | Cách nhận biết trên hình | Điều kiện để suy ra $$a \parallel b$$ |
| :--- | :--- | :--- | :--- |
| So le trong | Chữ **Z** (hoặc Z ngược) | Nằm trong $$a, b$$ và khác phía với $$c$$ | Bằng nhau |
| Đồng vị | Chữ **F** (hoặc F lật) | Cùng phía với $$c$$, cùng trên hoặc dưới $$a, b$$ | Bằng nhau |
| Trong cùng phía | Chữ **U** (hoặc C) | Nằm trong $$a, b$$ và cùng phía với $$c$$ | Cộng lại bằng $$180^\circ$$ |
</div>

<figure style="text-align:center;margin:1.25rem 0;">
  <img src="{{ '/public/images/chapter23/12_02_z_f_u.svg' | relative_url }}" alt="Mẹo nhận diện nhanh Z F U cho các cặp góc so le trong, đồng vị và trong cùng phía" style="max-width:540px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

1. **Nhầm vị trí khi hình vẽ bị xoay:** Không phải lúc nào $$a$$ và $$b$$ cũng nằm ngang! Hãy luôn xác định *đâu là đường cắt (cát tuyến)* trước, rồi mới xét hai đường thẳng bị cắt.
2. **So sánh hai góc không thuộc cùng một cát tuyến:** Muốn áp dụng dấu hiệu nhận biết cho $$a$$ và $$b$$, hai góc được xét bắt buộc phải tạo bởi *cùng một đường thẳng $$c$$* cắt cả $$a$$ và $$b$$.
3. **Thấy cặp góc trong cùng phía bằng nhau liền kết luận song song:** Sai (trừ trường hợp cả hai cùng bằng $$90^\circ$$)! Cặp góc trong cùng phía phải *bù nhau* (tổng $$180^\circ$$), không phải bằng nhau.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Dùng góc đồng vị).** Đường thẳng $$c$$ cắt hai đường thẳng $$a, b$$ tại $$A, B$$. Biết góc tạo thành phía trên bên phải tại $$A$$ bằng $$70^\circ$$, và góc phía trên bên phải tại $$B$$ cũng bằng $$70^\circ$$. Chứng tỏ $$a \parallel b$$.

**Lời giải.**
Hai góc đã cho nằm ở cùng một phía (bên phải) của đường cắt $$c$$ và cùng ở phía trên của hai đường thẳng $$a, b$$, nên chúng là cặp góc **đồng vị**. Vì cặp góc đồng vị này bằng nhau (cùng bằng $$70^\circ$$), theo dấu hiệu nhận biết hai đường thẳng song song, ta kết luận $$a \parallel b$$.
</div>

<figure style="text-align:center;margin:1.0rem 0;">
  <img src="{{ '/public/images/chapter23/12_02_vd1_dong_vi_70.svg' | relative_url }}" alt="Ví dụ 1: hai góc đồng vị cùng bằng 70 độ suy ra a song song b" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Kết hợp kề bù và so le trong).** Đường thẳng $$c$$ cắt hai đường thẳng $$a, b$$ tại $$A$$ và $$B$$. Biết tại $$A$$, góc phía trên bên trái là $$\widehat{A_1} = 115^\circ$$; tại $$B$$, góc ở miền trong phía bên phải (cùng phía trên $$b$$) là $$\widehat{B_1} = 65^\circ$$, còn góc so le trong với góc kề bù của $$\widehat{A_1}$$ có số đo $$65^\circ$$. Hãy chứng minh $$a \parallel b$$.

**Lời giải.**
- Gọi $$\widehat{A_2}$$ là góc kề bù với $$\widehat{A_1}$$ và nằm ở miền trong bên trái của $$c$$:
  $$\widehat{A_2} = 180^\circ - \widehat{A_1} = 180^\circ - 115^\circ = 65^\circ.$$
- Xét $$\widehat{A_2}$$ và $$\widehat{B_1}$$: đây là hai góc ở vị trí **so le trong** (cùng nằm giữa $$a, b$$ và ở hai phía của $$c$$) và có $$\widehat{A_2} = \widehat{B_1} = 65^\circ$$.
- Vậy $$a \parallel b$$.
</div>

<figure style="text-align:center;margin:1.0rem 0;">
  <img src="{{ '/public/images/chapter23/12_02_vd2_so_le_trong_65.svg' | relative_url }}" alt="Ví dụ 2: góc kề bù 65 độ và góc so le trong 65 độ suy ra a song song b" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Dùng góc trong cùng phía).** Cho tứ giác $$ABCD$$ có $$\widehat{A} = 128^\circ$$ và $$\widehat{D} = 52^\circ$$. Chứng minh rằng $$AB \parallel CD$$.

**Lời giải.**
- Xét đường thẳng $$AD$$ cắt hai đường thẳng $$AB$$ và $$CD$$.
- Hai góc $$\widehat{BAD}$$ và $$\widehat{CDA}$$ nằm ở vị trí **trong cùng phía**.
- Ta tính tổng của chúng:
  $$\widehat{BAD} + \widehat{CDA} = 128^\circ + 52^\circ = 180^\circ.$$
- Vì hai góc trong cùng phía bù nhau nên suy ra $$AB \parallel CD$$.
</div>

<figure style="text-align:center;margin:1.25rem 0;">
  <img src="{{ '/public/images/chapter23/12_02_tu_giac_128_52.svg' | relative_url }}" alt="Tứ giác ABCD có góc A bằng 128 độ và góc D bằng 52 độ suy ra AB song song CD" style="max-width:380px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Kết hợp tia phân giác).** Cho $$\widehat{xOy} = 80^\circ$$. Trên tia $$Ox$$ lấy điểm $$A$$ ($$A \ne O$$), vẽ tia $$Az$$ nằm trong $$\widehat{xOy}$$ sao cho $$\widehat{OAz} = 100^\circ$$. Gọi $$Om$$ là tia phân giác của $$\widehat{xOy}$$ và $$An$$ là tia phân giác của $$\widehat{xAz}$$. Chứng minh rằng $$Om \parallel An$$.

**Lời giải.**
- Vì $$Om$$ là tia phân giác của $$\widehat{xOy}$$ nên $$\widehat{xOm} = \dfrac{1}{2}\widehat{xOy} = \dfrac{80^\circ}{2} = 40^\circ$$.
- Vì $$\widehat{OAz}$$ và $$\widehat{xAz}$$ là hai góc kề bù nên:
  $$\widehat{xAz} = 180^\circ - \widehat{OAz} = 180^\circ - 100^\circ = 80^\circ.$$
- Vì $$An$$ là tia phân giác của $$\widehat{xAz}$$ nên $$\widehat{xAn} = \dfrac{1}{2}\widehat{xAz} = \dfrac{80^\circ}{2} = 40^\circ$$.
- Xét đường thẳng $$Ox$$ cắt hai tia $$Om$$ và $$An$$: hai góc $$\widehat{xOm}$$ và $$\widehat{xAn}$$ ở vị trí **đồng vị** và cùng bằng $$40^\circ$$.
- Suy ra $$Om \parallel An$$.
</div>

<figure style="text-align:center;margin:1.0rem 0;">
  <img src="{{ '/public/images/chapter23/12_02_vd4_om_an_song_song.svg' | relative_url }}" alt="Ví dụ 4: hai tia phân giác Om và An tạo hai góc đồng vị 40 độ nên song song" style="max-width:440px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

*(Cách vẽ đường thẳng $$b$$ đi qua điểm $$M$$ nằm ngoài đường thẳng $$a$$ sao cho $$b \parallel a$$: Đặt một cạnh góc vuông của ê ke áp sát đường thẳng $$a$$, dùng thước thẳng áp sát cạnh góc vuông kia làm đường ray, rồi trượt ê ke dọc theo thước thẳng cho đến khi cạnh góc vuông đi qua $$M$$ — phương pháp này tạo ra hai góc đồng vị cùng bằng $$90^\circ$$ nên đảm bảo $$b \parallel a$$.)*

## Ứng dụng

- **Ngành mộc và xây dựng:** Khi đóng khung cửa sổ hay bậc cầu thang, thợ mộc dùng thước đo góc (thước đo độ chéo) đặt tựa lên hai thanh đứng để kiểm tra cặp góc đồng vị hoặc so le trong có bằng nhau không, từ đó căn chỉnh hai thanh hoàn toàn song song.
- **Kỹ thuật vẽ và thiết kế đồ họa:** Cách trượt ê ke dọc theo thước thẳng để kẻ các đường song song thực chất là ứng dụng trực tiếp dấu hiệu nhận biết hai đường thẳng song song bằng cặp góc đồng vị bằng nhau (thường là $$90^\circ$$ hoặc $$60^\circ$$).
- **Quy hoạch giao thông:** Khi thiết kế làn đường và vạch kẻ đường song song giao với một ngã tư chéo, kỹ sư đo góc giao tại một bên lề đường và sao chép đúng góc đồng vị ấy sang lề đường đối diện để hai mép đường không bị thu hẹp hoặc phình ra.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài 1.** Đường thẳng $$c$$ cắt hai đường thẳng $$a, b$$ tại $$A$$ và $$B$$. Biết một cặp góc so le trong tạo thành đều bằng $$57^\circ$$. Hỏi $$a$$ và $$b$$ có song song với nhau không?

<details markdown="1">
<summary>Đáp án</summary>

Có, $$a \parallel b$$ vì tồn tại một cặp góc so le trong bằng nhau (cùng bằng $$57^\circ$$).

</details>

**Bài 2.** Đường thẳng $$c$$ cắt $$a, b$$ tại $$A$$ và $$B$$. Biết tại $$A$$ có $$\widehat{A_1} = 135^\circ$$, còn góc trong cùng phía với nó tại $$B$$ là $$\widehat{B_2} = 45^\circ$$. Tính góc kề bù với $$\widehat{A_1}$$ và kết luận về vị trí tương đối của $$a$$ và $$b$$.

<details markdown="1">
<summary>Đáp án</summary>

Góc kề bù với $$\widehat{A_1}$$ bằng $$180^\circ - 135^\circ = 45^\circ$$. Góc này ở vị trí đồng vị (hoặc so le trong) với $$\widehat{B_2} = 45^\circ$$ nên suy ra $$a \parallel b$$. (Hoặc tính trực tiếp $$\widehat{A_1} + \widehat{B_2} = 135^\circ + 45^\circ = 180^\circ$$, hai góc trong cùng phía bù nhau nên $$a \parallel b$$.)

</details>

![Minh họa Bậc 1: Dấu hiệu so le trong 57° (chữ Z) và trong cùng phía 135° + 45° = 180° (chữ U)]({{ site.baseurl }}/public/images/chapter23/ex_12_02_b1_b2_z_f_u.svg)

### Bậc 2: Hiểu khái niệm

**Bài 3.** Quan sát hình ảnh một chiếc thang chữ A hoặc một chữ **Z**. Trong chữ Z, hai nét ngang trên và dưới có quan hệ gì nếu hai góc nhọn ở hai góc chữ Z bằng nhau? Nếu hai góc ở hai đầu chữ Z bằng $$38^\circ$$ và $$40^\circ$$ thì hai nét ngang đó có song song không?

<details markdown="1">
<summary>Đáp án</summary>

Hai góc ở hai góc chữ Z là cặp góc **so le trong**. Nếu chúng bằng nhau thì hai nét ngang song song với nhau. Nếu một góc bằng $$38^\circ$$ và góc kia bằng $$40^\circ$$ (khác nhau) thì hai nét ngang đó **không** song song (nếu kéo dài, chúng sẽ cắt nhau).

</details>

**Bài 4.** Cho đường thẳng $$a$$ và điểm $$M$$ nằm ngoài $$a$$. Có thể dùng ê ke có góc nhọn $$60^\circ$$ để vẽ đường thẳng đi qua $$M$$ và song song với $$a$$ được không? Giải thích cách làm.

<details markdown="1">
<summary>Đáp án</summary>

Được. Ta đặt một cạnh của góc $$60^\circ$$ nằm trên đường thẳng $$a$$, cạnh còn lại tạo thành một đường cắt $$c$$ đi qua $$M$$. Sau đó trượt ê ke dọc theo đường $$c$$ lên điểm $$M$$ và vạch theo cạnh kia của góc $$60^\circ$$ để tạo một cặp góc đồng vị bằng $$60^\circ$$. Khi đó đường thẳng vừa vẽ song song với $$a$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Cho $$\widehat{xOy} = 120^\circ$$ có $$Ot$$ là tia phân giác. Trên tia $$Oy$$ lấy điểm $$A$$ ($$A \ne O$$). Qua $$A$$ vẽ tia $$Az$$ nằm trong $$\widehat{xOy}$$ sao cho $$\widehat{OAz} = 120^\circ$$. Chứng minh rằng $$Ot \parallel Az$$ bằng hai cách khác nhau (một cách dùng đồng vị/so le trong, một cách dùng trong cùng phía).

<details markdown="1">
<summary>Đáp án</summary>

Ta có $$Ot$$ là tia phân giác của $$\widehat{xOy}$$ nên $$\widehat{xOt} = \widehat{tOy} = \dfrac{120^\circ}{2} = 60^\circ$$.
- **Cách 1 (Trong cùng phía):** Xét đường thẳng $$Oy$$ cắt $$Ot$$ và $$Az$$. Hai góc $$\widehat{tOy}$$ và $$\widehat{OAz}$$ ở vị trí trong cùng phía và $$\widehat{tOy} + \widehat{OAz} = 60^\circ + 120^\circ = 180^\circ$$. Suy ra $$Ot \parallel Az$$.
- **Cách 2 (Đồng vị):** Kéo dài tia $$Oy$$ qua $$A$$ thành tia $$Ay'$$. Khi đó $$\widehat{y'Az} = 180^\circ - \widehat{OAz} = 60^\circ$$. Hai góc $$\widehat{tOy}$$ và $$\widehat{y'Az}$$ ở vị trí đồng vị và cùng bằng $$60^\circ$$, suy ra $$Ot \parallel Az$$.

</details>

**Bài 6.** Cho hình bình hành hoặc hai đoạn thẳng $$AB$$ và $$CD$$ cắt đoạn $$BD$$ tại $$B$$ và $$D$$. Biết $$\widehat{ABD} = 42^\circ$$ và $$\widehat{BDC} = 42^\circ$$ (với $$A$$ và $$C$$ nằm ở hai phía khác nhau của đường thẳng $$BD$$). Hỏi $$AB$$ và $$CD$$ có song song không? Nếu lấy thêm điểm $$E$$ trên tia đối của tia $$BA$$ sao cho $$\widehat{EBD} = 138^\circ$$, hãy kiểm tra lại kết quả qua cặp góc trong cùng phía.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$A$$ và $$C$$ nằm ở hai phía của $$BD$$ nên $$\widehat{ABD}$$ và $$\widehat{BDC}$$ là hai góc so le trong. Chúng cùng bằng $$42^\circ$$ nên $$AB \parallel CD$$.
Nếu lấy tia đối $$BE$$ của $$BA$$, ta có $$\widehat{EBD} = 180^\circ - 42^\circ = 138^\circ$$. Hai góc $$\widehat{EBD}$$ và $$\widehat{BDC}$$ nằm trong cùng phía và có tổng $$138^\circ + 42^\circ = 180^\circ$$, một lần nữa khẳng định $$AB \parallel CD$$.

</details>

![Minh họa Bậc 3: Chứng minh Ot // Az bằng tia phân giác và AB // CD qua so le trong 42°]({{ site.baseurl }}/public/images/chapter23/ex_12_02_b3_parallel_proofs.svg)

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Một học sinh phát biểu: *"Nếu đường thẳng $$c$$ cắt hai đường thẳng $$a$$ và $$b$$ mà tồn tại một góc tại giao điểm này bằng một góc bất kỳ tại giao điểm kia thì $$a \parallel b$$."* Phát biểu này đúng hay sai? Nếu sai, hãy chỉ ra lỗ hổng và đưa ra ví dụ minh họa.

<details markdown="1">
<summary>Đáp án</summary>

Phát biểu này **sai** vì thiếu điều kiện về **vị trí cặp góc** (phải là cặp góc *so le trong* hoặc *đồng vị*).
**Ví dụ:** Giả sử $$\widehat{A_1} = 60^\circ$$ và góc *trong cùng phía* với nó là $$\widehat{B_2} = 60^\circ$$. Hai góc này bằng nhau nhưng không phải so le trong hay đồng vị; tổng của chúng là $$120^\circ \ne 180^\circ$$ nên $$a$$ và $$b$$ không song song (chúng sẽ cắt nhau về phía chứa hai góc đó).

</details>

![Minh họa Bậc 4 & Luyện tập thêm: Phản ví dụ trong cùng phía 60° cắt nhau và đồng vị 55° trong tam giác]({{ site.baseurl }}/public/images/chapter23/ex_12_02_b4_lt_counter_tri.svg)

### Bậc 5: Khám phá mở rộng

**Bài 8.** Trong không gian 3 chiều (ví dụ hai cạnh của hai bức tường hoặc hai thanh sắt bắt chéo nhau ở hai tầng khác nhau như cầu vượt và đường bên dưới), hai đường thẳng **không có điểm chung** có nhất thiết phải song song với nhau không? Em hãy tìm một ví dụ trong phòng học của mình.

**Bài 9.** Hãy tưởng tượng một bàn bi-a hình chữ nhật. Khi đánh một viên bi chạm vào băng dài ở góc $$35^\circ$$, nó nảy sang băng đối diện. Dựa vào quy tắc góc phản xạ và kiến thức góc so le trong, đường đi trước và sau khi chạm băng đối diện của viên bi có gì đặc biệt?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Nếu đường thẳng $$c$$ cắt hai đường thẳng $$a$$ và $$b$$ mà $$c \perp a$$ và $$c \perp b$$, hỏi $$a$$ và $$b$$ có song song với nhau không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Có, vì khi đó tồn tại cặp góc đồng vị (hoặc so le trong) cùng bằng $$90^\circ$$, suy ra $$a \parallel b$$.

</details>

**Bài tập 2 (Thông hiểu).** Đường thẳng $$c$$ cắt $$a, b$$ tại $$A$$ và $$B$$. Biết $$\widehat{A_1} = 120^\circ$$, còn góc trong cùng phía với nó là $$\widehat{B_2} = 60^\circ$$. Chứng tỏ $$a \parallel b$$.

<details markdown="1">
<summary>Đáp án</summary>

Gọi $$\widehat{A_2}$$ là góc kề bù với $$\widehat{A_1}$$ và đồng vị với $$\widehat{B_2}$$.
Ta có $$\widehat{A_2} = 180^\circ - 120^\circ = 60^\circ = \widehat{B_2}$$.
Vì cặp góc đồng vị $$\widehat{A_2}$$ và $$\widehat{B_2}$$ bằng nhau nên $$a \parallel b$$. (Tổng quát: hai góc trong cùng phía bù nhau cũng suy ra song song!)

</details>

**Bài tập 3 (Vận dụng).** Cho $$\triangle ABC$$ có $$\widehat{B} = 55^\circ$$. Trên cạnh $$AB$$ lấy điểm $$M$$, vẽ tia $$Mx$$ nằm trong $$\triangle ABC$$ sao cho $$\widehat{AMx} = 55^\circ$$ (tia $$Mx$$ cùng phía với $$BC$$ so với $$AB$$). Hỏi $$Mx$$ có song song với $$BC$$ không?

<details markdown="1">
<summary>Đáp án</summary>

Xét đường thẳng $$AB$$ cắt hai đường thẳng $$Mx$$ và $$BC$$. Hai góc $$\widehat{AMx}$$ và $$\widehat{ABC}$$ ở vị trí **đồng vị** và cùng bằng $$55^\circ$$. Do đó $$Mx \parallel BC$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Khi một đường thẳng cắt hai đường thẳng, các cặp góc đặc biệt cần nhận diện là **so le trong** (hình chữ Z), **đồng vị** (hình chữ F) và **trong cùng phía** (hình chữ U).
- Muốn chứng minh $$a \parallel b$$, chỉ ra một trong các dấu hiệu:
  1. Một cặp góc **so le trong** bằng nhau;
  2. Một cặp góc **đồng vị** bằng nhau;
  3. Một cặp góc **trong cùng phía** bù nhau ($$180^\circ$$), hoặc hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thứ ba.

</div>
