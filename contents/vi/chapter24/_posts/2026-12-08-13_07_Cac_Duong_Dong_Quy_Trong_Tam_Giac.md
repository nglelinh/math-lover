---
layout: post
title: "Các đường đồng quy trong tam giác"
chapter: '24'
order: 7
lang: vi
categories:
- chapter24
lesson_type: required
excerpt: "Tính chất đồng quy của ba đường trung tuyến (trọng tâm), ba đường phân giác, ba đường trung trực và ba đường cao (trực tâm) trong tam giác."
---

Vẽ một tam giác bất kì, dù nhọn, vuông hay tù, rồi kẻ ba đường trung tuyến nối mỗi đỉnh với trung điểm cạnh đối diện: thật kì diệu, cả ba đường luôn cắt nhau chính xác tại **cùng một điểm**! Không chỉ trung tuyến, cả phân giác, trung trực và đường cao đều có điểm chung kì diệu này.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt bốn loại đường đặc biệt trong tam giác: **trung tuyến**, **phân giác**, **trung trực**, **đường cao**;
- nắm vững vị trí và tính chất của **trọng tâm** (tỉ lệ $$\dfrac{2}{3}$$), **tâm đường tròn nội tiếp**, **tâm đường tròn ngoại tiếp** và **trực tâm**;
- vận dụng tính chất trọng tâm và các đường đồng quy để tính độ dài đoạn thẳng và chứng minh hình học.

</div>

## Bài toán mở đầu

Ba khu dân cư $$A, B, C$$ không thẳng hàng muốn cùng góp quỹ xây một trạm y tế đặt tại vị trí sao cho **cách đều cả ba khu dân cư**. Trong khi đó, ở một xưởng thủ công gần đó, bác thợ muốn treo một tấm kính hình tam giác nằm ngang thăng bằng tuyệt đối chỉ bằng một sợi dây gắn vào một điểm duy nhất.

**Câu hỏi:** Những điểm đặc biệt như vậy có luôn tồn tại trong mọi tam giác bất kì hay không, và ta phải kẻ những đường nào trong tam giác để tìm chính xác từng điểm?

## Trực giác và Khám phá

Bình thường, nếu vẽ ba đường thẳng tuỳ ý trên mặt giấy, chúng sẽ cắt nhau tạo thành $$3$$ giao điểm tạo thành một tam giác nhỏ chứ hiếm khi gặp nhau tại đúng một điểm. Khi $$3$$ đường thẳng cùng đi qua một điểm duy nhất, ta nói chúng **đồng quy**. Sự đồng quy của bốn bộ đường đặc biệt trong tam giác là một trong những phép màu đẹp nhất của hình học phẳng:

- **Ba đường trung tuyến** (nối đỉnh với trung điểm cạnh đối diện): mỗi đường chia tam giác thành hai phần có diện tích bằng nhau. Giao điểm $$G$$ là **trọng tâm** — chính là điểm cân bằng vật lí để treo tấm bìa tam giác nằm ngang!
- **Ba đường phân giác**: mọi điểm trên đường phân giác cách đều hai cạnh của góc. Giao điểm $$I$$ cách đều cả $$3$$ cạnh tam giác, trở thành tâm của hình tròn lớn nhất nằm gọn bên trong tam giác (**tâm đường tròn nội tiếp**).
- **Ba đường trung trực**: mọi điểm trên đường trung trực cách đều hai đầu mút. Giao điểm $$O$$ cách đều cả $$3$$ đỉnh $$A, B, C$$, trở thành tâm của đường tròn đi qua cả $$3$$ đỉnh (**tâm đường tròn ngoại tiếp**).
- **Ba đường cao** (kẻ từ đỉnh vuông góc xuống cạnh đối diện): cùng gặp nhau tại **trực tâm** $$H$$.

Hãy kéo $$3$$ đỉnh $$A, B, C$$ (thử tạo tam giác nhọn, tam giác vuông và tam giác tù!) và bật tắt $$G, H, O$$ trong minh hoạ dưới đây để quan sát vị trí của chúng thay đổi ra sao:

{% include interactive-frame.html path="interactives/chapter24/triangle-centers.html" title="Minh hoạ: Các đường đồng quy trong tam giác" description="Kéo các đỉnh A, B, C và bật tắt trọng tâm G, trực tâm H, tâm ngoại tiếp O." height="350px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Bốn đường đặc biệt trong tam giác).** Trong $$\triangle ABC$$:
- **Đường trung tuyến** xuất phát từ $$A$$ là đoạn thẳng nối đỉnh $$A$$ với trung điểm $$M$$ của cạnh $$BC$$.
- **Đường phân giác** xuất phát từ $$A$$ là đoạn thẳng nằm trên tia phân giác của $$\widehat{A}$$ nối đỉnh $$A$$ với cạnh $$BC$$.
- **Đường trung trực** của cạnh $$BC$$ là đường thẳng vuông góc với $$BC$$ tại trung điểm của $$BC$$ (không nhất thiết đi qua $$A$$).
- **Đường cao** xuất phát từ $$A$$ là đoạn thẳng kẻ từ $$A$$ vuông góc với đường thẳng chứa cạnh $$BC$$.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Trọng tâm — Ba đường trung tuyến).** Ba đường trung tuyến của một tam giác cùng đi qua một điểm gọi là **trọng tâm** $$G$$. Trọng tâm $$G$$ cách mỗi đỉnh một khoảng bằng **$$\dfrac{2}{3}$$** độ dài đường trung tuyến đi qua đỉnh ấy:

$$GA = \dfrac{2}{3} AM, \qquad GB = \dfrac{2}{3} BN, \qquad GC = \dfrac{2}{3} CP.$$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter24/13_07_trong_tam.svg' | relative_url }}" alt="Ba đường trung tuyến đồng quy tại trọng tâm G" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Tính chất 2 (Ba đường phân giác).** Ba đường phân giác của một tam giác cùng đi qua một điểm $$I$$. Điểm $$I$$ **cách đều ba cạnh** của tam giác (là tâm đường tròn nội tiếp tam giác).
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 3 (Ba đường trung trực).** Ba đường trung trực của ba cạnh tam giác cùng đi qua một điểm $$O$$. Điểm $$O$$ **cách đều ba đỉnh** của tam giác ($$OA = OB = OC$$, là tâm đường tròn ngoại tiếp tam giác).
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter24/13_07_noi_ngoai_tiep.svg' | relative_url }}" alt="Tâm đường tròn nội tiếp I và ngoại tiếp O" style="max-width:430px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Tính chất 4 (Trực tâm — Ba đường cao).** Ba đường cao của một tam giác cùng đi qua một điểm $$H$$ gọi là **trực tâm** của tam giác.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter24/13_07_truc_tam.svg' | relative_url }}" alt="Ba đường cao đồng quy tại trực tâm H" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Nhầm tỉ lệ trọng tâm:** $$GA = \dfrac{2}{3}AM$$ (từ đỉnh đến $$G$$ chiếm $$2$$ phần), còn $$GM = \dfrac{1}{3}AM$$ (từ $$G$$ đến cạnh chỉ chiếm $$1$$ phần), suy ra $$GA = 2GM$$.
2. **Nghĩ $$O$$ và $$H$$ luôn nằm bên trong tam giác:** $$G$$ và $$I$$ luôn nằm bên trong mọi tam giác, nhưng với **tam giác tù**, cả tâm ngoại tiếp $$O$$ và trực tâm $$H$$ đều nằm **bên ngoài** tam giác! Còn với **tam giác vuông**, trực tâm $$H$$ trùng ngay đỉnh góc vuông và tâm ngoại tiếp $$O$$ là trung điểm cạnh huyền.
3. **Nhầm $$I$$ và $$O$$:** $$I$$ (phân giác) cách đều $$3$$ **cạnh**; $$O$$ (trung trực) cách đều $$3$$ **đỉnh**.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính đoạn thẳng từ đường trung tuyến).** Cho $$\triangle ABC$$ có đường trung tuyến $$AM = 12\text{ cm}$$ và trọng tâm $$G$$. Tính độ dài $$AG$$ và $$GM$$.

**Lời giải.**
Vì $$G$$ là trọng tâm của $$\triangle ABC$$ nên:
- $$AG = \dfrac{2}{3} AM = \dfrac{2}{3} \cdot 12 = 8\text{ cm}$$.
- $$GM = AM - AG = 12 - 8 = 4\text{ cm}$$ (hoặc $$GM = \dfrac{1}{3} AM = 4\text{ cm}$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính ngược độ dài trung tuyến).** Cho $$\triangle ABC$$ có trọng tâm $$G$$, đường trung tuyến $$AM$$ biết $$AG = 10\text{ cm}$$. Tính $$GM$$ và $$AM$$.

**Lời giải.**
Vì $$G$$ là trọng tâm nên $$AG = 2GM \implies GM = \dfrac{10}{2} = 5\text{ cm}$$.
Do đó độ dài đường trung tuyến là $$AM = AG + GM = 10 + 5 = 15\text{ cm}$$.
Kiểm tra: $$\dfrac{2}{3} \cdot 15 = 10\text{ cm}$$ (chính xác!).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tâm ngoại tiếp và trực tâm của tam giác vuông).** Cho $$\triangle ABC$$ vuông tại $$A$$ có $$AB = 6\text{ cm}$$, $$AC = 8\text{ cm}$$, $$BC = 10\text{ cm}$$. Xác định vị trí trực tâm $$H$$ và tính bán kính đường tròn ngoại tiếp $$R = OA$$ của $$\triangle ABC$$.

**Lời giải.**
- Vì $$AB \perp AC$$ nên $$AB$$ chính là đường cao hạ từ $$B$$ xuống $$AC$$, và $$AC$$ chính là đường cao hạ từ $$C$$ xuống $$AB$$. Hai đường cao này cắt nhau tại đỉnh $$A$$, nên **trực tâm $$H$$ trùng với đỉnh $$A$$**.
- Gọi $$O$$ là trung điểm của cạnh huyền $$BC$$. Khi đó trên đường trung trực của $$AB$$ và $$AC$$ (song song với $$AC, AB$$ đi qua trung điểm), chúng cắt nhau tại đúng trung điểm $$O$$ của $$BC$$. Suy ra $$OA = OB = OC = \dfrac{BC}{2} = \dfrac{10}{2} = 5\text{ cm}$$.
Vậy $$R = 5\text{ cm}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tam giác đều).** Cho tam giác đều $$ABC$$ có đường cao $$AH = 9\text{ cm}$$. Tính khoảng cách từ trọng tâm $$G$$ đến đỉnh $$A$$ và khoảng cách từ $$G$$ đến ba cạnh của tam giác.

**Lời giải.**
Trong tam giác đều $$ABC$$, đường cao $$AH$$ đồng thời là đường trung tuyến, đường phân giác và đường trung trực. Do đó bốn điểm $$G, I, O, H_{\text{trực}}$$ trùng khít tại một điểm duy nhất là $$G$$:
- Khoảng cách từ $$G$$ đến đỉnh $$A$$: $$GA = \dfrac{2}{3} AH = \dfrac{2}{3} \cdot 9 = 6\text{ cm}$$.
- Khoảng cách từ $$G$$ đến cạnh $$BC$$ chính là $$GH = AH - GA = 9 - 6 = 3\text{ cm}$$. Vì $$G \equiv I$$ (tâm nội tiếp) nên khoảng cách từ $$G$$ đến cả ba cạnh đều bằng $$3\text{ cm}$$.
</div>

## Ứng dụng

- **Chọn vị trí đặt công trình công cộng (Bài toán mở đầu):** Để đặt trạm y tế cách đều $$3$$ khu dân cư $$A, B, C$$, ta tìm giao điểm $$O$$ của hai đường trung trực của $$AB$$ và $$BC$$ (**tâm đường tròn ngoại tiếp**). Ngược lại, nếu muốn đặt cột đèn chiếu sáng cách đều $$3$$ con đường thẳng cắt nhau tạo thành một tam giác, ta chọn giao điểm $$I$$ của các đường phân giác (**tâm đường tròn nội tiếp**).
- **Cân bằng vật lí và thiết kế:** Khi treo tấm kính hay làm chân bàn hình tam giác chỉ có một trụ đỡ ở giữa, điểm đặt trụ chính là **trọng tâm $$G$$** (giao điểm các đường trung tuyến) để tấm bảng cân bằng hoàn hảo.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Cho $$\triangle ABC$$ có hai đường trung tuyến $$AM = 15\text{ cm}$$ và $$BN = 18\text{ cm}$$ cắt nhau tại $$G$$. Tính $$GA$$, $$GM$$, $$GB$$, $$GN$$.
2. Điền tên gọi thích hợp:
   a) Giao điểm của ba đường phân giác cách đều ba $$\ldots$$ của tam giác.
   b) Giao điểm của ba đường trung trực cách đều ba $$\ldots$$ của tam giác.

<details markdown="1">
<summary>Đáp án</summary>

1. $$GA = \dfrac{2}{3} \cdot 15 = 10\text{ cm}$$, $$GM = 15 - 10 = 5\text{ cm}$$; $$GB = \dfrac{2}{3} \cdot 18 = 12\text{ cm}$$, $$GN = 18 - 12 = 6\text{ cm}$$.
2. a) **cạnh**; $$\quad$$ b) **đỉnh**.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa trọng tâm G chia trung tuyến 2:1 và tâm nội tiếp I]({{ site.baseurl }}/public/images/chapter24/ex_13_07_centroid_wifi.svg)

1. Hoàn thành bảng vị trí của $$4$$ điểm đặc biệt trong tam giác nhọn, tam giác vuông và tam giác tù:

| Điểm đồng quy | Tam giác nhọn | Tam giác vuông | Tam giác tù |
| :--- | :--- | :--- | :--- |
| Trọng tâm $$G$$ | Bên trong | Bên trong | Bên trong |
| Tâm nội tiếp $$I$$ | Bên trong | Bên trong | Bên trong |
| Tâm ngoại tiếp $$O$$ | Bên trong | $$?$$ | $$?$$ |
| Trực tâm $$H$$ | Bên trong | $$?$$ | $$?$$ |

2. Chỉ dùng $$2$$ đường phân giác vẽ được giao điểm $$I$$, tại sao đường phân giác thứ ba tự động đi qua $$I$$?

<details markdown="1">
<summary>Đáp án</summary>

1. Với tam giác vuông: $$O$$ là **trung điểm cạnh huyền**, $$H$$ **trùng đỉnh góc vuông**. Với tam giác tù: cả $$O$$ và $$H$$ đều nằm **bên ngoài** tam giác.
2. Nếu $$I$$ là giao điểm của phân giác góc $$B$$ và góc $$C$$, thì $$I$$ cách đều $$BA, BC$$ và cách đều $$CB, CA$$. Suy ra $$I$$ cách đều $$AB$$ và $$AC$$, nên theo tính chất đảo tia phân giác, $$I$$ bắt buộc phải nằm trên tia phân giác góc $$A$$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Cho $$\triangle ABC$$ có hai đường cao $$BD$$ ($$D \in AC$$) và $$CE$$ ($$E \in AB$$) cắt nhau tại $$H$$. Chứng minh $$AH \perp BC$$.
2. Cho $$\triangle ABC$$ cân tại $$A$$, gọi $$M$$ là trung điểm của $$BC$$. Chứng minh bốn điểm $$G, I, O, H$$ (trọng tâm, tâm nội tiếp, tâm ngoại tiếp, trực tâm) của $$\triangle ABC$$ đều nằm trên đường thẳng $$AM$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Trong $$\triangle ABC$$, $$BD$$ và $$CE$$ là hai đường cao cắt nhau tại $$H$$, nên $$H$$ là **trực tâm** của $$\triangle ABC$$. Theo định lí đồng quy của ba đường cao, đường cao xuất phát từ $$A$$ phải đi qua $$H$$. Vậy $$AH \perp BC$$.
2. Vì $$\triangle ABC$$ cân tại $$A$$ và $$M$$ là trung điểm $$BC$$, ta có $$\triangle ABM = \triangle ACM$$ (c.c.c). Suy ra $$AM$$ vừa là trung tuyến (chứa $$G$$), vừa là tia phân giác $$\widehat{BAC}$$ (chứa $$I$$), vừa là đường cao (chứa $$H$$), vừa là đường trung trực của $$BC$$ (chứa $$O$$). Vậy cả bốn điểm $$G, I, O, H$$ cùng nằm trên đường thẳng $$AM$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Một thành phố muốn đặt một trạm phát sóng Wi-Fi công cộng ở giữa công viên hình tam giác $$ABC$$ để:
   - *Phương án 1:* khoảng cách tới $$3$$ cổng ra vào ở $$3$$ đỉnh $$A, B, C$$ bằng nhau;
   - *Phương án 2:* khoảng cách tới $$3$$ con đường bao quanh $$AB, BC, CA$$ bằng nhau.
   Hãy cho biết mỗi phương án tương ứng với điểm đồng quy nào, và có khi nào hai phương án trùng nhau không?

<details markdown="1">
<summary>Đáp án</summary>

- Phương án 1: chọn **tâm đường tròn ngoại tiếp $$O$$** (giao điểm $$3$$ đường trung trực).
- Phương án 2: chọn **tâm đường tròn nội tiếp $$I$$** (giao điểm $$3$$ đường phân giác).
Hai phương án trùng nhau khi và chỉ khi công viên $$ABC$$ có hình dạng là một **tam giác đều** ($$O \equiv I$$).

</details>

### Bậc 5: Khám phá mở rộng

![Minh họa đường thẳng Euler đi qua trực tâm H, trọng tâm G, tâm ngoại tiếp O]({{ site.baseurl }}/public/images/chapter24/ex_13_07_euler_line.svg)

1. Trong minh hoạ tương tác ở trên, khi em bật cả ba điểm $$G, H, O$$ rồi kéo đỉnh $$A$$ di chuyển tuỳ ý (miễn sao tam giác không đều), em có nhận xét gì về vị trí tương đối của ba điểm $$G, H, O$$? Chúng có luôn thẳng hàng (tạo thành **đường thẳng Euler**) và tỉ lệ độ dài $$GH : GO$$ có không đổi không?
2. Làm thế nào để chứng minh trực tâm $$H$$ là giao điểm của ba đường cao bằng cách kẻ qua ba đỉnh của $$\triangle ABC$$ các đường thẳng song song với ba cạnh đối diện để tạo thành một tam giác lớn gấp đôi?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Điền tên điểm thích hợp:
a) Giao điểm ba đường trung tuyến là $$\ldots$$; $$\quad$$ b) Giao điểm ba đường cao là $$\ldots$$; $$\quad$$ c) Điểm cách đều ba đỉnh của tam giác là giao điểm ba đường $$\ldots$$

<details markdown="1">
<summary>Đáp án</summary>

a) **trọng tâm**; $$\quad$$ b) **trực tâm**; $$\quad$$ c) **trung trực**.

</details>

**Bài tập 2 (Thông hiểu).** Tam giác $$ABC$$ có hai đường trung tuyến $$BM$$ và $$CN$$ cắt nhau tại $$G$$. Biết $$BG = 6\text{ cm}$$, tính độ dài $$GM$$ và $$BM$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$G$$ là trọng tâm nên $$BG = \dfrac{2}{3} BM \implies BM = 6 : \dfrac{2}{3} = 9\text{ cm}$$, và $$GM = 9 - 6 = 3\text{ cm}$$.

</details>

**Bài tập 3 (Vận dụng).** Cho $$\triangle ABC$$ cân tại $$A$$ ($$AB = AC$$). Đường trung tuyến $$AM$$ đồng thời có phải là đường phân giác, đường cao và đường trung trực của $$BC$$ không?

<details markdown="1">
<summary>Đáp án</summary>

Có! Trong tam giác cân tại $$A$$, đường xuất phát từ đỉnh $$A$$ (trung tuyến $$AM$$) đồng thời là đường phân giác, đường cao và đường trung trực ứng với cạnh đáy $$BC$$. Do đó trong tam giác cân, cả $$4$$ điểm $$G, I, O, H$$ đều nằm trên trục đối xứng $$AM$$ (và trong **tam giác đều**, cả $$4$$ điểm đó trùng khít vào nhau!).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Trung tuyến $$\to$$ Trọng tâm ($$G$$):** luôn nằm trong tam giác, tỉ lệ $$\dfrac{2}{3}$$ từ đỉnh.
- **Phân giác $$\to$$ Tâm đường tròn nội tiếp ($$I$$):** luôn nằm trong tam giác, cách đều $$3$$ cạnh.
- **Trung trực $$\to$$ Tâm đường tròn ngoại tiếp ($$O$$):** cách đều $$3$$ đỉnh (có thể nằm ngoài nếu tam giác tù).
- **Đường cao $$\to$$ Trực tâm ($$H$$):** giao điểm $$3$$ đường cao (có thể nằm ngoài nếu tam giác tù).
</div>
