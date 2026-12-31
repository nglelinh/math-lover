---
layout: post
title: "Trường hợp bằng nhau c.g.c và g.c.g"
chapter: '24'
order: 3
lang: vi
categories:
- chapter24
lesson_type: required
excerpt: "Hai trường hợp bằng nhau cạnh - góc - cạnh (c.g.c) và góc - cạnh - góc (g.c.g), lưu ý về góc xen giữa và cạnh xen giữa."
---

Không cần biết đủ cả $$3$$ cạnh, đôi khi ta chỉ đo được $$2$$ cạnh và góc kẹp giữa (ví dụ khoảng cách từ bờ tới hai cột mốc và cách nhìn), hoặc $$1$$ cạnh đáy và $$2$$ góc ở hai đầu. Hai tam giác khi đó vẫn bị khoá chặt duy nhất!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- áp dụng trường hợp **cạnh – góc – cạnh (c.g.c)**, luôn kiểm tra góc phải **xen giữa** hai cạnh;
- áp dụng trường hợp **góc – cạnh – góc (g.c.g)**, luôn kiểm tra cạnh phải **kẹp giữa** hai góc;
- nhận biết vì sao trường hợp góc – góc – góc (g.g.g) và cạnh – cạnh – góc (c.c.g) không chứng minh được hai tam giác bằng nhau.

</div>

## Bài toán mở đầu

Để đo khoảng cách giữa hai cây cọc $$A$$ và $$B$$ nằm bên kia một hồ nước rộng (không thể kéo thước dây trực tiếp qua mặt nước), một người trắc đạc đứng trên bờ tại điểm $$O$$, đo được hai khoảng cách $$OA$$, $$OB$$ và cách nhìn $$\widehat{AOB}$$. Sau đó, bác đi ra một bãi cỏ phẳng gần đó, đo lại hai đoạn $$OA' = OA$$, $$OB' = OB$$ với góc kẹp giữa $$\widehat{A'O'B'} = \widehat{AOB}$$, rồi dùng thước đo đoạn $$A'B'$$ trên cỏ.

**Câu hỏi:** Vì sao chỉ cần giữ nguyên $$2$$ cạnh và góc kẹp giữa là độ dài $$A'B'$$ trên bãi cỏ bằng chính xác khoảng cách $$AB$$ bên kia hồ nước, trong khi nếu giữ nguyên cả $$3$$ góc (g.g.g) thì lại không đo được khoảng cách?

## Trực giác và Khám phá

Hãy tưởng tượng hai thanh thước $$AB$$ và $$AC$$ gắn với nhau bằng một bản lề tại đỉnh $$A$$. Nếu bạn giữ độ dài hai thanh không đổi và vặn ốc khoá chặt góc $$\widehat{A}$$ lại, khoảng cách giữa hai đầu mút $$B$$ và $$C$$ lập tức cố định — chỉ có một cách duy nhất nối $$B$$ với $$C$$ thành tam giác. Đó chính là trực giác của trường hợp **cạnh – góc – cạnh (c.g.c)**.

Tương tự, với trường hợp **góc – cạnh – góc (g.c.g)**: hãy cố định một đoạn đáy $$BC$$ trên mặt giấy, rồi từ $$B$$ và $$C$$ bắn ra hai tia tạo các góc $$\widehat{B}$$ và $$\widehat{C}$$ cố định (với $$\widehat{B} + \widehat{C} < 180^\circ$$). Hai tia này chỉ có thể cắt nhau tại đúng một đỉnh $$A$$ duy nhất! Ngược lại, nếu chỉ biết $$3$$ góc (**g.g.g**), bạn có thể phóng to hay thu nhỏ tam giác giống như thao tác zoom một bức ảnh: mọi góc vẫn giữ nguyên nhưng độ dài các cạnh thay đổi hoàn toàn.

Hãy bấm chọn từng trường hợp (`c.c.c`, `c.g.c`, `g.c.g` và `g.g.g`) trong minh hoạ tương tác dưới đây để quan sát trực tiếp điều kiện nào khoá chặt tam giác và tại sao `g.g.g` thì không:

{% include interactive-frame.html path="interactives/chapter24/triangle-congruence.html" title="Minh hoạ: Các trường hợp bằng nhau của tam giác" description="So sánh trực quan c.c.c, c.g.c, g.c.g với g.g.g." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**Tính chất 1 (Trường hợp cạnh – góc – cạnh: c.g.c).** Nếu **hai cạnh** và **góc xen giữa** của tam giác này bằng hai cạnh và góc xen giữa của tam giác kia thì hai tam giác đó bằng nhau.
</div>

<div class="textbook-statement" markdown="1">
**Tính chất 2 (Trường hợp góc – cạnh – góc: g.c.g).** Nếu **một cạnh** và **hai góc kề** của tam giác này bằng một cạnh và hai góc kề của tam giác kia thì hai tam giác đó bằng nhau.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter24/13_03_cgc_gcg.svg' | relative_url }}" alt="Trường hợp bằng nhau c.g.c và g.c.g" style="max-width:430px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp (Bẫy c.c.g và vị trí xen giữa).**
1. **Góc không xen giữa (c.c.g):** Khi biết $$AB = DE$$, $$BC = EF$$ và $$\widehat{A} = \widehat{D}$$, góc $$\widehat{A}$$ không nằm giữa $$AB$$ và $$BC$$. Với một góc nhọn $$\widehat{A}$$, cung tròn tâm $$B$$ bán kính $$BC$$ có thể cắt tia $$Ax$$ tại **hai** điểm $$C_1, C_2$$ khác nhau, tạo ra hai tam giác khác hẳn nhau!
2. **Cạnh không kẹp giữa hai góc:** Để dùng trực tiếp g.c.g, cạnh bằng nhau phải là cạnh kề với cả hai góc. Nếu đề bài cho cạnh và một góc kề, một góc đối, hãy dùng định lí tổng ba góc ($$180^\circ$$) để tính góc kề còn lại trước khi kết luận g.c.g.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Trường hợp c.g.c).** Cho hai đoạn thẳng $$AB$$ và $$CD$$ cắt nhau tại trung điểm $$O$$ của mỗi đoạn. Chứng minh $$AC = BD$$ và $$AC \parallel BD$$.

**Lời giải.**
Xét $$\triangle OAC$$ và $$\triangle OBD$$ có:
- $$OA = OB$$ ($$O$$ là trung điểm $$AB$$),
- $$\widehat{AOC} = \widehat{BOD}$$ (hai góc đối đỉnh — góc xen giữa hai cạnh $$OA, OC$$ và $$OB, OD$$),
- $$OC = OD$$ ($$O$$ là trung điểm $$CD$$).

Suy ra $$\triangle OAC = \triangle OBD$$ (c.g.c).
Do đó $$AC = BD$$ (hai cạnh tương ứng) và $$\widehat{OAC} = \widehat{OBD}$$ (hai góc tương ứng). Vì hai góc này ở vị trí so le trong nên $$AC \parallel BD$$.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter24/13_03_vd1_cgc_cat_nhau.svg' | relative_url }}" alt="Hai đoạn thẳng AB và CD cắt nhau tại trung điểm O" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Trường hợp g.c.g).** Cho góc nhọn $$\widehat{xOy}$$ có tia phân giác $$Oz$$. Lấy điểm $$M$$ thuộc $$Oz$$ ($$M \neq O$$). Qua $$M$$ kẻ đường thẳng vuông góc với $$Oz$$ cắt $$Ox$$ tại $$A$$ và cắt $$Oy$$ tại $$B$$. Chứng minh $$OA = OB$$ và $$MA = MB$$.

**Lời giải.**
Xét $$\triangle OMA$$ và $$\triangle OMB$$ có:
- $$\widehat{AOM} = \widehat{BOM}$$ ($$Oz$$ là tia phân giác của $$\widehat{xOy}$$),
- $$OM$$ là cạnh chung,
- $$\widehat{OMA} = \widehat{OMB} = 90^\circ$$ ($$AB \perp Oz$$ tại $$M$$).

Suy ra $$\triangle OMA = \triangle OMB$$ (g.c.g).
Từ đó $$OA = OB$$ và $$MA = MB$$ (các cặp cạnh tương ứng).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Suy ra góc kề trước khi dùng g.c.g).** Cho $$\triangle ABC$$ và $$\triangle DEF$$ có $$BC = EF = 8\text{ cm}$$, $$\widehat{B} = \widehat{E} = 50^\circ$$ và $$\widehat{A} = \widehat{D} = 70^\circ$$. Chứng minh $$\triangle ABC = \triangle DEF$$.

**Lời giải.**
Ở đây góc $$\widehat{A}$$ đối diện với cạnh $$BC$$, chưa phải hai góc kề cạnh $$BC$$. Ta tính góc thứ ba:
- Trong $$\triangle ABC$$: $$\widehat{C} = 180^\circ - (70^\circ + 50^\circ) = 60^\circ$$.
- Trong $$\triangle DEF$$: $$\widehat{F} = 180^\circ - (70^\circ + 50^\circ) = 60^\circ$$.

Bây giờ xét $$\triangle ABC$$ và $$\triangle DEF$$ có:
- $$\widehat{B} = \widehat{E} = 50^\circ$$,
- $$BC = EF = 8\text{ cm}$$,
- $$\widehat{C} = \widehat{F} = 60^\circ$$.

Suy ra $$\triangle ABC = \triangle DEF$$ (g.c.g).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Phản ví dụ c.c.g).** Vì sao hai tam giác $$\triangle ABC$$ và $$\triangle ABD$$ có chung cạnh $$AB = 6\text{ cm}$$, chung góc $$\widehat{A} = 30^\circ$$, và $$BC = BD = 4\text{ cm}$$ nhưng không nhất thiết bằng nhau?

**Lời giải.**
Vẽ đoạn $$AB = 6\text{ cm}$$ và tia $$Ax$$ tạo với $$AB$$ góc $$\widehat{xAB} = 30^\circ$$. Đường tròn tâm $$B$$ bán kính $$4\text{ cm}$$ cắt tia $$Ax$$ tại **hai điểm phân biệt** $$C$$ và $$D$$ (vì khoảng cách từ $$B$$ đến $$Ax$$ là $$3\text{ cm} < 4\text{ cm} < 6\text{ cm}$$).
Hai tam giác $$\triangle ABC$$ và $$\triangle ABD$$ có chung $$AB$$, chung $$\widehat{A}$$ và $$BC = BD$$, nhưng cạnh $$AC \neq AD$$ và góc $$\widehat{ACB}$$ tù trong khi $$\widehat{ADB}$$ nhọn. Điều này chứng tỏ điều kiện **c.c.g** không đảm bảo hai tam giác bằng nhau.
</div>

## Ứng dụng

- **Đo khoảng cách gián tiếp qua sông hoặc chướng ngại vật:** Phương pháp dựng tam giác bằng nhau trên bờ theo **c.g.c** (như bài toán mở đầu) hoặc **g.c.g** (ngắm góc từ hai điểm $$M, N$$ trên bờ tới cọc $$A$$ bên kia sông rồi lật đối xứng góc ngắm sang phía bờ bên này) là kĩ thuật trắc đạc kinh điển từ thời Hy Lạp cổ đại.
- **Thiết kế cơ cấu đối xứng:** Khi lắp đặt cánh cửa, giá đỡ hoặc các cặp thanh chống chữ V trong đồ gỗ, chỉ cần cố định khoảng cách hai đầu gắn và góc mở là kích thước thanh nối tự động khớp chính xác.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Cho $$\triangle ABC$$ và $$\triangle MNP$$ có $$AB = MN$$, $$\widehat{A} = \widehat{M}$$. Để kết luận $$\triangle ABC = \triangle MNP$$ theo trường hợp **c.g.c**, cần thêm điều kiện nào?
2. Cho $$\triangle HIK = \triangle PQR$$ (g.c.g) biết $$HI = 5\text{ cm}$$, $$\widehat{H} = 45^\circ$$, $$\widehat{I} = 65^\circ$$. Tính độ dài $$PQ$$ và số đo $$\widehat{R}$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Cần thêm điều kiện cạnh kẹp còn lại của góc $$\widehat{A}$$ và $$\widehat{M}$$ bằng nhau: **$$AC = MP$$**.
2. $$PQ = HI = 5\text{ cm}$$. $$\widehat{K} = 180^\circ - (45^\circ + 65^\circ) = 70^\circ \implies \widehat{R} = \widehat{K} = 70^\circ$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa hai trường hợp bằng nhau c.g.c và g.c.g]({{ site.baseurl }}/public/images/chapter24/ex_13_03_sas_asa.svg)

1. Cho hai tam giác có ba góc lần lượt là $$40^\circ, 60^\circ, 80^\circ$$, nhưng một tam giác có cạnh lớn nhất dài $$5\text{ cm}$$ và tam giác kia có cạnh lớn nhất dài $$10\text{ cm}$$. Hai tam giác này có bằng nhau không? Vì sao?
2. Khi viết điều kiện trường hợp g.c.g cho $$\triangle ABC$$ và $$\triangle DEF$$ với cạnh $$BC = EF$$, bạn Lan viết cặp góc $$\widehat{B} = \widehat{E}$$ và $$\widehat{A} = \widehat{D}$$. Bạn Lan có thể kết luận ngay g.c.g không, hay cần thêm bước nào?

<details markdown="1">
<summary>Đáp án</summary>

1. Không. Chúng có $$3$$ góc bằng nhau (g.g.g) nhưng cạnh tương ứng không bằng nhau ($$5\text{ cm} \neq 10\text{ cm}$$). Đây là hai tam giác có cùng hình dạng (đồng dạng) nhưng kích thước khác nhau.
2. Không nên kết luận ngay g.c.g vì $$\widehat{A}$$ và $$\widehat{D}$$ không kề cạnh $$BC$$ và $$EF$$. Cần viết thêm bước suy ra $$\widehat{C} = 180^\circ - (\widehat{A} + \widehat{B}) = 180^\circ - (\widehat{D} + \widehat{E}) = \widehat{F}$$, rồi mới kết luận $$\triangle ABC = \triangle DEF$$ (g.c.g).

</details>

### Bậc 3: Phân tích và Chứng minh

1. Cho $$\triangle ABC$$ có $$AB = AC$$. Trên cạnh $$AB$$ lấy điểm $$D$$, trên cạnh $$AC$$ lấy điểm $$E$$ sao cho $$AD = AE$$. Gọi $$I$$ là giao điểm của $$BE$$ và $$CD$$. Chứng minh $$BE = CD$$.
2. Cho đoạn thẳng $$AB$$ có $$M$$ là trung điểm. Qua $$A$$ và $$B$$ kẻ hai đường thẳng song song $$Ax$$ và $$By$$ nằm về hai phía của $$AB$$. Một đường thẳng đi qua $$M$$ cắt $$Ax$$ tại $$C$$ và cắt $$By$$ tại $$D$$. Chứng minh $$M$$ là trung điểm của $$CD$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Xét $$\triangle ABE$$ và $$\triangle ACD$$ có: $$AB = AC$$ (GT), $$\widehat{A}$$ là góc chung, $$AE = AD$$ (GT). Suy ra $$\triangle ABE = \triangle ACD$$ (c.g.c) $$\implies BE = CD$$ (hai cạnh tương ứng).
2. Vì $$Ax \parallel By$$ nên $$\widehat{CAM} = \widehat{DBM}$$ (hai góc so le trong).
   Xét $$\triangle AMC$$ và $$\triangle BMD$$ có: $$\widehat{CAM} = \widehat{DBM}$$, $$MA = MB$$ ($$M$$ là trung điểm $$AB$$), $$\widehat{AMC} = \widehat{BMD}$$ (hai góc đối đỉnh).
   Suy ra $$\triangle AMC = \triangle BMD$$ (g.c.g), dẫn đến $$MC = MD$$, hay $$M$$ là trung điểm của $$CD$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

![Minh họa phản ví dụ vì sao không có c.c.g và g.g.g]({{ site.baseurl }}/public/images/chapter24/ex_13_03_ssa_counterex.svg)

1. Bảng dưới đây tóm tắt các bộ $$3$$ yếu tố để xét hai tam giác bằng nhau. Hãy giải thích vì sao thiếu tính "xen giữa" ở **c.c.g** thì sai hẳn, còn nếu biết $$2$$ góc và $$1$$ cạnh không xen giữa (**g.g.c**) thì ta vẫn cứu được bằng định lí tổng ba góc?

| Bộ điều kiện | Có chứng minh được bằng nhau không? | Lí do chính |
| :--- | :--- | :--- |
| c.g.c (góc xen giữa) | Có | Hai đầu mút của hai cạnh cố định tạo ra cạnh thứ ba duy nhất |
| c.c.g (góc không xen giữa) | Không | Cung tròn có thể cắt cạnh còn lại tại $$2$$ điểm |
| g.c.g (cạnh xen giữa) | Có | Hai tia cắt nhau tại $$1$$ đỉnh duy nhất |
| g.g.g (chỉ có $$3$$ góc) | Không | Phóng to / thu nhỏ vẫn giữ nguyên $$3$$ góc |

<details markdown="1">
<summary>Đáp án</summary>

Khi biết $$2$$ góc bất kì của một tam giác, góc thứ ba được xác định **duy nhất** bằng $$180^\circ$$ trừ tổng hai góc đã biết. Nhờ đó ta luôn tìm được cả hai góc kề với cạnh đã cho để đưa về trường hợp **g.c.g**. Ngược lại, trong **c.c.g**, ta chỉ biết $$1$$ góc nên không thể suy ra các góc còn lại, dẫn đến khả năng tồn tại $$2$$ tam giác không bằng nhau.

</details>

### Bậc 5: Khám phá mở rộng

![Minh họa đo chiều rộng con kênh bằng tam giác bằng nhau g.c.g]({{ site.baseurl }}/public/images/chapter24/ex_13_03_canal_width.svg)

1. Giả sử em đứng ở bờ bên này một con kênh thẳng và chỉ có một cây thước dây cùng vài chiếc cọc gỗ. Em hãy thiết kế một quy trình đo chiều rộng con kênh mà không cần lội qua nước, chỉ dùng trường hợp bằng nhau **g.c.g**.
2. Trong trường hợp **c.c.g**, nếu cạnh đối diện với góc đã biết **lớn hơn hoặc bằng** cạnh kề còn lại ($$BC \ge AB$$ trong Ví dụ 4), liệu lúc đó hai tam giác có còn bị "hai đáp án" nữa không? Hãy thử vẽ bằng compa để kiểm chứng!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Để chứng minh $$\triangle ABC = \triangle DEF$$ theo trường hợp **c.g.c**, biết $$AB = DE$$ và $$AC = DF$$, ta cần thêm điều kiện góc nào bằng nhau?

<details markdown="1">
<summary>Đáp án</summary>

Cần thêm **góc xen giữa** hai cạnh đó: $$\widehat{A} = \widehat{D}$$.

</details>

**Bài tập 2 (Thông hiểu).** Cho góc $$\widehat{xOy}$$ có tia phân giác $$Oz$$. Trên $$Ox$$ lấy $$A$$, trên $$Oy$$ lấy $$B$$ sao cho $$OA = OB$$. Lấy điểm $$M$$ thuộc $$Oz$$ ($$M \neq O$$). Chứng minh $$\triangle OAM = \triangle OBM$$ và $$MA = MB$$.

<details markdown="1">
<summary>Đáp án</summary>

Xét $$\triangle OAM$$ và $$\triangle OBM$$ có: $$OA = OB$$ (GT), $$\widehat{AOM} = \widehat{BOM}$$ ($$Oz$$ là tia phân giác), $$OM$$ là cạnh chung.
Suy ra $$\triangle OAM = \triangle OBM$$ (c.g.c), suy ra $$MA = MB$$.

</details>

**Bài tập 3 (Vận dụng).** Cho $$\triangle ABC$$, $$M$$ là trung điểm của $$BC$$. Đường thẳng qua $$B$$ song song với $$AC$$ cắt tia $$AM$$ tại $$D$$. Chứng minh $$\triangle AMC = \triangle DMB$$ và $$B$$ là một đầu mút của đoạn $$BD = AC$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$BD \parallel AC$$ nên $$\widehat{C} = \widehat{MBD}$$ (so le trong).
Xét $$\triangle AMC$$ và $$\triangle DMB$$ có: $$\widehat{C} = \widehat{MBD}$$, $$MC = MB$$ ($$M$$ là trung điểm $$BC$$), $$\widehat{AMC} = \widehat{DMB}$$ (đối đỉnh).
Suy ra $$\triangle AMC = \triangle DMB$$ (g.c.g), suy ra $$AC = BD$$ (hai cạnh tương ứng).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **c.g.c:** hai cạnh và **góc xen giữa** bằng nhau $$\implies$$ hai tam giác bằng nhau.
- **g.c.g:** một cạnh và **hai góc kề** bằng nhau $$\implies$$ hai tam giác bằng nhau.
- **c.c.g** và **g.g.g** không đủ để kết luận hai tam giác bằng nhau.
</div>
