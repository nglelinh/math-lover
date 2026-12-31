---
layout: post
title: "Đường tròn ngoại tiếp và đường tròn nội tiếp tam giác"
chapter: '41'
order: 2
lang: vi
categories:
- chapter41
lesson_type: required
excerpt: "Cách xác định tâm và bán kính đường tròn ngoại tiếp, nội tiếp của tam giác thường, tam giác vuông và tam giác đều."
---

Mọi tam giác đều có hai đường tròn gắn bó mật thiết: một đường tròn rộng mở đi qua cả ba đỉnh gọi là **đường tròn ngoại tiếp**, và một đường tròn nằm gọn bên trong tiếp xúc cả ba cạnh gọi là **đường tròn nội tiếp**. Việc xác định đúng tâm và bán kính của hai đường tròn này là điều quan trọng cho hàng loạt bài toán tính toán và thiết kế hình học.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định tâm của **đường tròn ngoại tiếp** (giao điểm $$3$$ đường trung trực) và **đường tròn nội tiếp** (giao điểm $$3$$ đường phân giác trong) của một tam giác;
- nhận biết vị trí tâm đường tròn ngoại tiếp đối với tam giác nhọn, tam giác vuông và tam giác tù;
- tính nhanh bán kính ngoại tiếp $$R$$ và nội tiếp $$r$$ của **tam giác vuông** ($$R = \dfrac{c}{2}, r = \dfrac{a+b-c}{2}$$), **tam giác đều** ($$R = \dfrac{a\sqrt{3}}{3}, r = \dfrac{a\sqrt{3}}{6}$$) và tam giác thường ($$r = \dfrac{S}{p}$$).

</div>

## Bài toán mở đầu

Một kĩ sư cần đặt một trạm phát Wi-Fi phủ sóng đều tới ba ngôi nhà $$A, B, C$$ không thẳng hàng sao cho khoảng cách từ trạm đến cả ba ngôi nhà là **bằng nhau**. Cùng lúc đó, một kiến trúc sư cảnh quan lại muốn đặt một đài phun nước hình tròn lớn nhất có thể **nằm lọt thỏm bên trong** công viên hình tam giác $$ABC$$, chạm sát vào cả ba lối đi $$AB, BC, CA$$.

Liệu trạm phát Wi-Fi và đài phun nước có thể đặt tại cùng một vị trí không? Nếu không, mỗi công trình phải đặt ở giao điểm của bộ ba đường nào trong tam giác?

**Câu hỏi:** Tại sao mọi tam giác đều có duy nhất một đường tròn ngoại tiếp và duy nhất một đường tròn nội tiếp, và làm thế nào tính được bán kính $$R, r$$ của chúng?

## Trực giác và Khám phá

Hai bài toán đặt trạm Wi-Fi và đặt đài phun nước đòi hỏi hai tính chất cách đều hoàn toàn khác nhau:
- **Cách đều ba đỉnh $$A, B, C$$:** Tập hợp các điểm cách đều hai điểm $$A$$ và $$B$$ là **đường trung trực** của đoạn $$AB$$. Giao điểm $$O$$ của hai đường trung trực (của $$AB$$ và $$BC$$) tự động cách đều cả ba đỉnh $$OA = OB = OC$$, tức $$O$$ cũng nằm trên đường trung trực thứ ba! Vì vậy $$O$$ là tâm đường tròn đi qua ba đỉnh $$A, B, C$$ (**đường tròn ngoại tiếp**).
- **Cách đều ba cạnh $$AB, BC, CA$$:** Tập hợp các điểm nằm bên trong góc $$\widehat{A}$$ và cách đều hai cạnh $$AB, AC$$ là **tia phân giác** của góc $$\widehat{A}$$. Giao điểm $$I$$ của ba đường phân giác trong cách đều cả ba cạnh một khoảng bằng $$r$$, nên đường tròn tâm $$I$$ bán kính $$r$$ tiếp xúc vừa khít cả ba cạnh (**đường tròn nội tiếp**).

Hơn nữa, nếu nối tâm nội tiếp $$I$$ với ba đỉnh $$A, B, C$$, tam giác $$ABC$$ được tách làm ba tam giác nhỏ $$\triangle IAB, \triangle IBC, \triangle ICA$$ đều có chiều cao bằng $$r$$. Cộng diện tích ba tam giác nhỏ ta có ngay công thức đẹp như mơ:

$$S = \frac{1}{2}AB\cdot r + \frac{1}{2}BC\cdot r + \frac{1}{2}CA\cdot r = \frac{AB + BC + CA}{2}\cdot r = p \cdot r,$$

với $$p$$ là nửa chu vi tam giác!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đường tròn ngoại tiếp tam giác).** Đường tròn đi qua ba đỉnh của một tam giác gọi là **đường tròn ngoại tiếp** tam giác đó (khi đó tam giác gọi là tam giác nội tiếp đường tròn).

- **Tâm** $$O$$ là giao điểm ba đường **trung trực** của tam giác.
- **Vị trí tâm $$O$$:** nằm bên trong tam giác nếu tam giác nhọn; nằm tại **trung điểm cạnh huyền** nếu tam giác vuông ($$R = \dfrac{\text{cạnh huyền}}{2}$$); nằm bên ngoài tam giác nếu tam giác tù.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Đường tròn nội tiếp tam giác).** Đường tròn tiếp xúc với cả ba cạnh của một tam giác gọi là **đường tròn nội tiếp** tam giác đó (khi đó tam giác gọi là tam giác ngoại tiếp đường tròn).

- **Tâm** $$I$$ là giao điểm ba đường **phân giác trong** của tam giác (luôn nằm bên trong tam giác).
- **Bán kính $$r$$** chính là khoảng cách từ $$I$$ đến mỗi cạnh, liên hệ với diện tích $$S$$ và nửa chu vi $$p = \dfrac{a+b+c}{2}$$ qua công thức $$S = p \cdot r$$, tức $$r = \dfrac{S}{p}$$.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Tam giác đều cạnh $$a$$).** Trong một tam giác đều cạnh $$a$$, đường trung trực và đường phân giác trùng với đường trung tuyến và đường cao, nên tâm ngoại tiếp và tâm nội tiếp **trùng nhau** (trùng luôn trọng tâm $$G$$), với:

$$R = \frac{a\sqrt{3}}{3}, \qquad r = \frac{a\sqrt{3}}{6} = \frac{R}{2}.$$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter41/30_02_tam_giac_deu_R_r.svg' | relative_url }}" alt="Đường tròn ngoại tiếp và nội tiếp tam giác đều" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-proof" markdown="1">
**Chứng minh (công thức tam giác đều).** Đường cao của tam giác đều cạnh $$a$$ là $$h = \sqrt{a^2 - \left(\dfrac{a}{2}\right)^2} = \dfrac{a\sqrt{3}}{2}$$. Vì trọng tâm $$G$$ chia đường trung tuyến (đồng thời là đường cao) theo tỉ lệ $$2 : 1$$ kể từ đỉnh nên:

$$R = \frac{2}{3}h = \frac{2}{3}\cdot\frac{a\sqrt{3}}{2} = \frac{a\sqrt{3}}{3}, \qquad r = \frac{1}{3}h = \frac{1}{3}\cdot\frac{a\sqrt{3}}{2} = \frac{a\sqrt{3}}{6} = \frac{R}{2}.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Tránh nhầm lẫn hai tâm đường tròn!**

1. **Đừng nhầm trung trực với phân giác:** Tâm ngoại tiếp là giao ba đường **trung trực** (liên quan đến trung điểm cạnh và góc vuông); tâm nội tiếp là giao ba đường **phân giác** (luôn nằm bên trong tam giác). Chỉ trong **tam giác đều** hai tâm này mới trùng nhau!
2. **Kiểm tra tam giác vuông trước khi lấy nửa cạnh huyền:** Công thức $$R = \dfrac{c}{2}$$ chỉ đúng khi tam giác **vuông** tại đỉnh đối diện cạnh $$c$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tam giác vuông).** Cho $$\triangle ABC$$ vuông tại $$A$$ có $$AB = 6\text{ cm}$$, $$AC = 8\text{ cm}$$. Tính bán kính đường tròn ngoại tiếp $$R$$ và bán kính đường tròn nội tiếp $$r$$ của $$\triangle ABC$$.

**Lời giải.**
- Áp dụng định lí Pythagore cho $$\triangle ABC$$ vuông tại $$A$$:
  $$BC = \sqrt{AB^2 + AC^2} = \sqrt{6^2 + 8^2} = 10\text{ cm}.$$
- Vì $$\triangle ABC$$ vuông tại $$A$$ nên tâm ngoại tiếp là trung điểm $$BC$$ và bán kính ngoại tiếp là:
  $$R = \frac{BC}{2} = \frac{10}{2} = 5\text{ cm}.$$
- Diện tích tam giác: $$S = \dfrac{1}{2} \cdot 6 \cdot 8 = 24\text{ cm}^2$$; nửa chu vi: $$p = \dfrac{6 + 8 + 10}{2} = 12\text{ cm}$$.
- Dùng công thức $$S = p \cdot r$$:
  $$r = \frac{S}{p} = \frac{24}{12} = 2\text{ cm}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Hình vành khuyên giữa hai đường tròn của tam giác đều).** Cho tam giác đều $$ABC$$ cạnh $$a = 12\text{ cm}$$. Tính bán kính ngoại tiếp $$R$$, bán kính nội tiếp $$r$$ và diện tích phần hình phẳng nằm giữa đường tròn ngoại tiếp và đường tròn nội tiếp của tam giác đó.

**Lời giải.**
- Áp dụng công thức cho tam giác đều cạnh $$a = 12\text{ cm}$$:
  $$R = \frac{12\sqrt{3}}{3} = 4\sqrt{3}\text{ cm}, \qquad r = \frac{12\sqrt{3}}{6} = 2\sqrt{3}\text{ cm}.$$
- Vì hai đường tròn ngoại tiếp và nội tiếp của tam giác đều đồng tâm, phần nằm giữa chúng là một hình vành khuyên có diện tích:
  $$S_{\text{vành khuyên}} = \pi R^2 - \pi r^2 = \pi \left[(4\sqrt{3})^2 - (2\sqrt{3})^2\right] = \pi (48 - 12) = 36\pi\text{ cm}^2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính $$R$$ và $$r$$ cho tam giác cân).** Cho $$\triangle ABC$$ cân tại $$A$$ có $$AB = AC = 10\text{ cm}$$ và $$BC = 12\text{ cm}$$. Tính chiều cao $$AH$$, diện tích $$S$$, bán kính nội tiếp $$r$$ và bán kính ngoại tiếp $$R$$ của $$\triangle ABC$$.

**Lời giải.**
- Kẻ đường cao $$AH$$ ($$H \in BC$$). Vì $$\triangle ABC$$ cân tại $$A$$ nên $$H$$ là trung điểm $$BC$$, suy ra $$BH = HC = 6\text{ cm}$$.
- Áp dụng định lí Pythagore trong $$\triangle ABH$$ vuông tại $$H$$:
  $$AH = \sqrt{AB^2 - BH^2} = \sqrt{10^2 - 6^2} = 8\text{ cm}.$$
- Diện tích $$S = \dfrac{1}{2} \cdot BC \cdot AH = \dfrac{1}{2} \cdot 12 \cdot 8 = 48\text{ cm}^2$$; nửa chu vi $$p = \dfrac{10 + 10 + 12}{2} = 16\text{ cm}$$.
  Suy ra bán kính đường tròn nội tiếp:
  $$r = \frac{S}{p} = \frac{48}{16} = 3\text{ cm}.$$
- Vì $$\triangle ABC$$ cân tại $$A$$, đường cao $$AH$$ đồng thời là đường trung trực của $$BC$$ nên tâm ngoại tiếp $$O$$ nằm trên tia $$AH$$. Đặt $$OA = OB = R$$, khi đó $$OH = \lvert AH - OA\rvert = 8 - R$$ (do $$\triangle ABC$$ nhọn nên $$O$$ nằm giữa $$A$$ và $$H$$).
- Áp dụng định lí Pythagore trong $$\triangle OBH$$ vuông tại $$H$$:
  $$OB^2 = OH^2 + BH^2 \implies R^2 = (8 - R)^2 + 6^2$$
  $$R^2 = 64 - 16R + R^2 + 36 \implies 16R = 100 \implies R = 6{,}25\text{ cm}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Chứng minh công thức nhanh $$r = \dfrac{a + b - c}{2}$$ cho tam giác vuông).** Cho $$\triangle ABC$$ vuông tại $$A$$ có hai cạnh góc vuông $$AB = c'$$, $$AC = b'$$ và cạnh huyền $$BC = a'$$. Gọi $$(I; r)$$ là đường tròn nội tiếp tam giác, tiếp xúc với $$BC, CA, AB$$ lần lượt tại $$D, E, F$$. Chứng minh $$r = \dfrac{AB + AC - BC}{2}$$.

**Lời giải.**
- Vì $$IE \perp AC$$, $$IF \perp AB$$ và $$\widehat{A} = 90^\circ$$ nên tứ giác $$AEIF$$ có $$3$$ góc vuông, lại có $$IE = IF = r$$, suy ra $$AEIF$$ là **hình vuông** cạnh $$r$$. Do đó $$AE = AF = r$$.
- Theo tính chất hai tiếp tuyến cắt nhau tại một điểm:
  $$BF = BD = AB - AF = AB - r, \qquad CE = CD = AC - AE = AC - r.$$
- Mà $$BD + DC = BC$$, nên:
  $$(AB - r) + (AC - r) = BC \implies AB + AC - 2r = BC \implies r = \frac{AB + AC - BC}{2}.$$
</div>

## Ứng dụng

- **Quy hoạch hạ tầng và trạm phát sóng:** Bài toán đặt trạm cấp nước, trạm biến áp hay cột phát sóng phục vụ ba khu dân cư $$A, B, C$$ với chi phí đường dây bằng nhau sử dụng chính **tâm đường tròn ngoại tiếp** (giao điểm các đường trung trực).
- **Cắt vật liệu tiết kiệm và gia công cơ khí:** Khi muốn cắt một đĩa tròn có đường kính lớn nhất từ một tấm thép hình tam giác, kĩ sư xác định tâm đường tròn nội tiếp $$I$$ và bán kính $$r = \dfrac{S}{p}$$ để tối đa hoá kích thước đĩa cắt ra mà không bị hụt mép.
- **Nhận biết góc vuông bằng mắt trong thiết kế logo:** Đặt một tam giác nội tiếp hình tròn sao cho một cạnh đi qua tâm đường tròn sẽ tự động tạo ra một góc vuông hoàn hảo tại đỉnh đối diện — kĩ thuật dựng hình kinh điển trong thiết kế đồ họa vector.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa đường tròn ngoại tiếp và nội tiếp của tam giác vuông 5-12-13]({{ site.baseurl }}/public/images/chapter41/ex_30_02_right_tri_circles.svg)

Cho $$\triangle MNP$$ vuông tại $$M$$ có hai cạnh góc vuông $$MN = 5\text{ cm}$$, $$MP = 12\text{ cm}$$. Tính bán kính đường tròn ngoại tiếp $$R$$ và bán kính đường tròn nội tiếp $$r$$ của $$\triangle MNP$$.

<details markdown="1">
<summary>Đáp án</summary>

- Cạnh huyền $$NP = \sqrt{5^2 + 12^2} = \sqrt{169} = 13\text{ cm}$$.
- Bán kính đường tròn ngoại tiếp: $$R = \dfrac{NP}{2} = \dfrac{13}{2} = 6{,}5\text{ cm}$$.
- Bán kính đường tròn nội tiếp: $$r = \dfrac{MN + MP - NP}{2} = \dfrac{5 + 12 - 13}{2} = 2\text{ cm}$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa vị trí tâm ngoại tiếp O và tâm nội tiếp I trong tam giác tù]({{ site.baseurl }}/public/images/chapter41/ex_30_02_obtuse_centers.svg)

Một học sinh vẽ một tam giác $$ABC$$ có góc $$\widehat{A} = 110^\circ$$. Khi xác định tâm đường tròn ngoại tiếp $$O$$ và tâm đường tròn nội tiếp $$I$$ của $$\triangle ABC$$, em hãy cho biết hai điểm $$O$$ và $$I$$ nằm bên trong, trên cạnh hay bên ngoài $$\triangle ABC$$? Giải thích ngắn gọn.

<details markdown="1">
<summary>Đáp án</summary>

- **Tâm nội tiếp $$I$$** luôn nằm **bên trong** $$\triangle ABC$$ (vì là giao điểm ba tia phân giác trong của tam giác).
- **Tâm ngoại tiếp $$O$$** nằm **bên ngoài** $$\triangle ABC$$ (vì $$\triangle ABC$$ là tam giác tù tại $$A$$: góc $$\widehat{A} = 110^\circ > 90^\circ$$ chắn cung lớn $$\wideparen{BC}$$, nên tâm $$O$$ nằm khác phía với $$A$$ so với đường thẳng $$BC$$).

</details>

### Bậc 3: Phân tích và Chứng minh

Cho $$\triangle ABC$$ nhọn nội tiếp đường tròn $$(O)$$, các đường cao $$BD$$ và $$CE$$ cắt nhau tại $$H$$ ($$D \in AC, E \in AB$$). Gọi $$M$$ là trung điểm của $$BC$$. Chứng minh rằng tâm đường tròn ngoại tiếp của $$\triangle ADE$$ nằm trên $$AH$$ và có bán kính bằng $$\dfrac{AH}{2}$$, đồng thời $$M$$ là tâm đường tròn ngoại tiếp tứ giác $$BCDE$$.

<details markdown="1">
<summary>Đáp án</summary>

- Xét hai tam giác vuông $$\triangle AEH$$ (vuông tại $$E$$) và $$\triangle ADH$$ (vuông tại $$D$$) có chung cạnh huyền $$AH$$. Gọi $$K$$ là trung điểm của $$AH$$ thì $$KA = KD = KH = KE = \dfrac{AH}{2}$$. Vậy $$K$$ (nằm trên $$AH$$) là tâm đường tròn ngoại tiếp $$\triangle ADE$$ với bán kính $$\dfrac{AH}{2}$$.
- Xét hai tam giác vuông $$\triangle BEC$$ (vuông tại $$E$$) và $$\triangle BDC$$ (vuông tại $$D$$) có chung cạnh huyền $$BC$$. Vì $$M$$ là trung điểm $$BC$$ nên $$MB = MC = ME = MD = \dfrac{BC}{2}$$. Vậy $$M$$ là tâm đường tròn đi qua bốn điểm $$B, C, D, E$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh hai công thức tính bán kính đường tròn nội tiếp của một tam giác vuông có cạnh góc vuông $$a, b$$ và cạnh huyền $$c$$:
- Công thức tổng quát: $$r = \dfrac{S}{p}$$;
- Công thức riêng cho tam giác vuông: $$r = \dfrac{a + b - c}{2}$$.

Hãy chứng minh bằng biến đổi đại số rằng với tam giác vuông ($$a^2 + b^2 = c^2$$), hai công thức trên cho cùng một kết quả!

<details markdown="1">
<summary>Đáp án</summary>

Với tam giác vuông cạnh $$a, b, c$$ ($$a^2 + b^2 = c^2$$), ta có $$S = \dfrac{ab}{2}$$ và $$p = \dfrac{a + b + c}{2}$$.
Thay vào công thức tổng quát:
$$r = \frac{S}{p} = \frac{\dfrac{ab}{2}}{\dfrac{a+b+c}{2}} = \frac{ab}{a + b + c}.$$

Nhân cả tử và mẫu với $$(a + b - c)$$:
$$r = \frac{ab(a + b - c)}{(a + b)^2 - c^2} = \frac{ab(a + b - c)}{a^2 + 2ab + b^2 - c^2}.$$

Vì $$a^2 + b^2 = c^2$$, mẫu số rút gọn thành $$2ab$$. Do đó:
$$r = \frac{ab(a + b - c)}{2ab} = \frac{a + b - c}{2}.$$

</details>

### Bậc 5: Khám phá mở rộng

Với một tam giác đều thì $$R = 2r$$ (tỉ số $$\dfrac{R}{r} = 2$$). Liệu có tam giác nào mà $$R < 2r$$ không? Hãy thử tính $$\dfrac{R}{r}$$ cho một vài tam giác vuông và tam giác cân (như trong Ví dụ 1 và Ví dụ 3) để kiểm tra dự đoán của bạn! *(Gợi ý: đây chính là bất đẳng thức Euler nổi tiếng $$R \ge 2r$$.)*

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tâm đường tròn ngoại tiếp của một tam giác nằm trên một cạnh của tam giác đó thì tam giác ấy là tam giác gì?

<details markdown="1">
<summary>Đáp án</summary>

Là **tam giác vuông** (cạnh chứa tâm là cạnh huyền).

</details>

**Bài tập 2 (Thông hiểu).** Tính bán kính đường tròn ngoại tiếp và đường tròn nội tiếp của tam giác đều có cạnh $$a = 6\text{ cm}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$R = \dfrac{6\sqrt{3}}{3} = 2\sqrt{3}\text{ cm}$$; $$\;r = \dfrac{6\sqrt{3}}{6} = \sqrt{3}\text{ cm}$$.

</details>

**Bài tập 3 (Vận dụng).** Một mảnh đất hình tam giác có ba cạnh dài $$13\text{ cm}, 14\text{ cm}, 15\text{ cm}$$ (vẽ trên bản đồ) và diện tích $$84\text{ cm}^2$$. Tính bán kính đường tròn nội tiếp tam giác này.

<details markdown="1">
<summary>Đáp án</summary>

Nửa chu vi: $$p = \dfrac{13 + 14 + 15}{2} = 21\text{ cm}$$.
Bán kính nội tiếp: $$r = \dfrac{S}{p} = \dfrac{84}{21} = 4\text{ cm}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Đường tròn ngoại tiếp** $$\to$$ tâm là giao điểm $$3$$ đường **trung trực**; riêng tam giác vuông có tâm là trung điểm cạnh huyền và $$R = \dfrac{c}{2}$$.
- **Đường tròn nội tiếp** $$\to$$ tâm là giao điểm $$3$$ đường **phân giác trong**; bán kính tính nhanh qua $$r = \dfrac{S}{p}$$ (tam giác vuông: $$r = \dfrac{a + b - c}{2}$$).
- **Tam giác đều cạnh $$a$$:** tâm ngoại tiếp và nội tiếp trùng nhau, với $$R = \dfrac{a\sqrt{3}}{3}$$ và $$r = \dfrac{a\sqrt{3}}{6} = \dfrac{R}{2}$$.

</div>
