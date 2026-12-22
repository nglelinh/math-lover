---
layout: post
title: "Hình có trục đối xứng"
chapter: '16'
order: 1
lang: vi
categories:
- chapter16
lesson_type: required
excerpt: "Nhận biết hình có trục đối xứng qua phép gấp giấy và xác định số trục đối xứng của các hình quen thuộc."
---

Khi gấp đôi một tờ giấy rồi cắt theo hình trái tim hoặc cánh bướm, lúc mở ra ta thấy hai nửa khớp khít lên nhau từng milimét. Đường nếp gấp đó chính là **trục đối xứng** — khái niệm nền tảng giúp ta nhận ra sự cân đối hài hòa trong hình học cũng như trong thế giới xung quanh.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết hình có trục đối xứng và chỉ ra được đường thẳng đóng vai trò trục đối xứng;
- xác định số trục đối xứng của các hình phẳng cơ bản và các chữ cái in hoa;
- vận dụng tính chất đối xứng để tính chu vi, xác định vị trí điểm đối xứng và vẽ nửa hình còn lại khi biết một nửa và trục đối xứng.

</div>

## Bài toán mở đầu

Từ ngàn xưa, các nghệ nhân làm gốm, thợ dệt thổ cẩm và kiến trúc sư đều tận dụng một bí quyết đơn giản để tạo ra các họa tiết cân đối: **chỉ cần thiết kế một nửa, rồi lật ngược qua một đường thẳng chuẩn để hoàn thiện nửa còn lại**. Trong nghệ thuật cắt giấy truyền thống, người thợ gấp tờ giấy làm đôi theo một đường thẳng, vẽ nửa hình cánh hoa lên một mặt rồi cắt theo nét vẽ. Khi mở tờ giấy ra, bông hoa hiện lên cân chỉnh hoàn hảo mà không cần đo đạc hai bên.

**Câu hỏi:** Đường nếp gấp trên tờ giấy có vai trò gì đối với hai nửa của hình cắt? Làm thế nào để kiểm tra một hình bất kỳ có tính chất "gấp đôi trùng khít" như vậy hay không, và một hình có thể có nhiều hơn một đường gấp như thế không?

## Trực giác và Khám phá

Hãy tưởng tượng bạn đặt một chiếc gương phẳng đứng thẳng trên mặt bàn, cắt ngang qua một hình vẽ. Nếu phần hình ở phía trước gương và hình ảnh phản chiếu trong gương ghép lại thành đúng hình ban đầu, thì đường chân gương chính là **trục đối xứng** của hình đó.

Vì sao phép gấp giấy lại trùng với phép soi gương? Khi gấp tờ giấy theo một đường thẳng $$d$$, mọi điểm nằm ở nửa bên này của $$d$$ sẽ di chuyển vuông góc sang nửa bên kia một khoảng đúng bằng khoảng cách từ điểm đó đến $$d$$. Nếu hình có hai nửa cân đối qua $$d$$, từng điểm bên trái sẽ rơi trúng vào một điểm tương ứng bên phải, khiến hai nửa **chồng khít lên nhau** không thừa không thiếu. Ngược lại, chỉ cần có một chi tiết lệch sang một bên hoặc nghiêng theo một hướng không khớp (như tay cầm của chiếc tách trà hay móc của chiếc ô), hai nửa sẽ không thể chồng khít khi gấp.

Hãy dùng chuột vẽ ở phần bên trái đường trục đỏ, hoặc thử các hình mẫu để xem phép gấp đối xứng tạo nên nửa còn lại:

{% include interactive-frame.html path="interactives/chapter16/symmetry-fold.html" title="Minh hoạ: Vẽ hình có trục đối xứng" description="Vẽ một nửa hình bên trái trục đối xứng để quan sát hình hoàn chỉnh và thử phép gấp." height="400px" %}

## Định nghĩa và Kết quả chính

Từ trải nghiệm gấp giấy và soi gương ở trên, ta phát biểu định nghĩa chính xác cho khái niệm hình có trục đối xứng.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hình có trục đối xứng).** Một hình được gọi là **có trục đối xứng** nếu tồn tại một đường thẳng $$d$$ sao cho khi gấp hình theo đường thẳng $$d$$, hai phần của hình chồng khít lên nhau. Đường thẳng $$d$$ gọi là **trục đối xứng** của hình đó.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter16/05_01_truc_doi_xung.svg' | relative_url }}" alt="Hình có trục đối xứng" style="max-width:430px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

Một hình có thể không có trục đối xứng nào (như hình bình hành tổng quát), có đúng $$1$$ trục, nhiều trục, hoặc thậm chí **vô số** trục đối xứng. Để xác định nhanh trục đối xứng của một đa giác, ta dựa vào nhận xét quan trọng sau.

<div class="textbook-statement" markdown="1">
**Tính chất cơ bản (Khoảng cách đến trục đối xứng).** Nếu hai điểm $$A$$ và $$A'$$ đối xứng với nhau qua đường thẳng $$d$$, thì $$d$$ đi qua trung điểm của đoạn thẳng $$AA'$$ và vuông góc với $$AA'$$. Nhờ tính chất này, hai phần hình đối xứng qua trục luôn có **các cạnh tương ứng bằng nhau**, **các góc tương ứng bằng nhau**, dẫn đến **chu vi và diện tích của hai nửa bằng nhau**.
</div>

Khi xét các tứ giác và tam giác quen thuộc, học sinh thường nhầm lẫn giữa đường chéo và trục đối xứng. Chú ý điểm khác biệt quan trọng dưới đây:

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp.** Đường chéo của hình chữ nhật (không phải hình vuông) **không** phải là trục đối xứng! Nếu gấp tờ giấy A4 theo đường chéo, hai đỉnh đối diện không khớp vào nhau mà lệch hẳn sang hai phía. Đường chéo chỉ là trục đối xứng khi hai cạnh kề nhau bằng nhau (tức là trong **hình thoi** và **hình vuông**).
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Quy tắc đếm trục đối xứng của đa giác đều.** Một đa giác đều có $$n$$ cạnh bằng nhau và $$n$$ góc bằng nhau (như tam giác đều $$n = 3$$, hình vuông $$n = 4$$, ngũ giác đều $$n = 5$$, lục giác đều $$n = 6$$) có đúng **$$n$$ trục đối xứng**. Nếu $$n$$ lẻ, mỗi trục đi qua $$1$$ đỉnh và trung điểm cạnh đối diện. Nếu $$n$$ chẵn, có $$\dfrac{n}{2}$$ trục nối hai đỉnh đối diện và $$\dfrac{n}{2}$$ trục nối trung điểm hai cặp cạnh đối diện.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Số trục đối xứng của các hình quen thuộc).**

Hãy xác định số trục đối xứng và mô tả vị trí các trục của từng hình sau:

1. **Tam giác cân** (không đều): có đúng **$$1$$ trục đối xứng** là đường thẳng đi qua đỉnh cân và trung điểm của cạnh đáy.
2. **Tam giác đều**: có **$$3$$ trục đối xứng**, mỗi trục đi qua một đỉnh và trung điểm cạnh đối diện.
3. **Hình chữ nhật** (không phải hình vuông): có **$$2$$ trục đối xứng** là hai đường thẳng đi qua trung điểm của hai cặp cạnh đối diện.
4. **Hình thoi** (không phải hình vuông): có **$$2$$ trục đối xứng**, chính là hai đường chéo của hình thoi.
5. **Hình vuông**: có **$$4$$ trục đối xứng**, gồm $$2$$ đường thẳng đi qua trung điểm cặp cạnh đối diện và $$2$$ đường chéo.
6. **Hình tròn**: có **vô số trục đối xứng**, vì mọi đường thẳng đi qua tâm hình tròn đều chia hình tròn thành hai nửa bằng nhau chồng khít lên nhau.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính chu vi hình hoàn chỉnh từ một nửa đối xứng).**

Trên mặt phẳng, đường thẳng $$d$$ là trục đối xứng của một đa giác khép kín. Nửa nằm bên trái trục $$d$$ gồm $$4$$ đoạn thẳng nối tiếp nhau, có độ dài lần lượt là $$3\text{ cm}$$, $$4\text{ cm}$$, $$2\text{ cm}$$ và $$5\text{ cm}$$, với điểm đầu và điểm cuối cùng nằm trên trục $$d$$. Tính chu vi của đa giác hoàn chỉnh.

**Lời giải.**
- **Bước 1:** Vì $$d$$ là trục đối xứng, nửa nằm bên phải trục $$d$$ là ảnh phản chiếu của nửa bên trái qua $$d$$. Do đó, nửa bên phải cũng gồm $$4$$ đoạn thẳng có độ dài tương ứng là $$3\text{ cm}$$, $$4\text{ cm}$$, $$2\text{ cm}$$ và $$5\text{ cm}$$.
- **Bước 2:** Độ dài đường biên của nửa bên trái là:
  $$3 + 4 + 2 + 5 = 14\text{ (cm)}.$$
- **Bước 3:** Chu vi của cả đa giác hoàn chỉnh bằng tổng độ dài hai nửa biên (lưu ý hai đầu mút nằm trên $$d$$ nên $$d$$ nằm ở phần trong của hình, không tính vào chu vi):
  $$2 \times 14 = 28\text{ (cm)}.$$

**Đáp số:** $$28\text{ cm}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Phân tích trục đối xứng của các biển số và chữ cái in hoa).**

Xét các chữ cái in hoa chuẩn nét đều: `A`, `C`, `E`, `H`, `I`, `M`, `T`, `W`, `X`. Hãy phân loại chúng theo số trục đối xứng: trục dọc, trục ngang, hoặc cả hai.

**Lời giải.**
- **Chỉ có $$1$$ trục đối xứng dọc** (gấp từ trái sang phải): `A`, `M`, `T`, `W`.
- **Chỉ có $$1$$ trục đối xứng ngang** (gấp từ trên xuống dưới): `C`, `E` (nếu thanh giữa nằm chính giữa và các nét trên dưới đối xứng nhau).
- **Có cả $$2$$ trục đối xứng (dọc và ngang):** `H`, `I`, `X` (nếu hai nét chéo của `X` vuông góc hoặc đối xứng đều qua hai trục).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Hoàn thiện hình đối xứng trên lưới ô vuông).**

Cho trục đối xứng thẳng đứng $$d$$ và một điểm $$A$$ nằm bên trái, cách $$d$$ đúng $$3$$ ô vuông. Điểm $$B$$ nằm bên trái, cách $$d$$ đúng $$5$$ ô vuông và thấp hơn $$A$$ đúng $$2$$ ô. Hãy xác định vị trí hai điểm đối xứng $$A', B'$$ ở bên phải trục $$d$$ và tính độ dài đoạn thẳng $$AA'$$, $$BB'$$ (biết cạnh mỗi ô vuông là $$1\text{ cm}$$).

**Lời giải.**
- **Vị trí $$A'$$:** nằm trên cùng đường nằm ngang với $$A$$, ở bên phải $$d$$ và cách $$d$$ đúng $$3$$ ô vuông. Độ dài đoạn $$AA'$$ là:
  $$AA' = 3 + 3 = 6\text{ (cm)}.$$
- **Vị trí $$B'$$:** nằm trên cùng đường nằm ngang với $$B$$ (tức thấp hơn $$A'$$ đúng $$2$$ ô), ở bên phải $$d$$ và cách $$d$$ đúng $$5$$ ô vuông. Độ dài đoạn $$BB'$$ là:
  $$BB' = 5 + 5 = 10\text{ (cm)}.$$
</div>

## Ứng dụng

Khái niệm trục đối xứng xuất hiện dày đặc trong tự nhiên và kỹ thuật:

- **Tự nhiên và sinh học:** Cơ thể con người, chim, cá và đa số loài động vật có một trục đối xứng dọc bên ngoài. Nhờ hai bên trái — phải cân xứng, lực đẩy của đôi cánh hay vây cá được phân bố đều, giúp sinh vật di chuyển thẳng và giữ thăng bằng dễ dàng.
- **Kiến trúc và hội họa:** Nhiều công trình nổi tiếng như Khuê Văn Các (Hà Nội), Ngọ Môn (Huế) hay đền Taj Mahal (Ấn Độ) đều được xây dựng đối xứng trục qua lối đi chính giữa, tạo cảm giác trang nghiêm, vững chãi và hài hòa thị giác.
- **Đồ họa máy tính và thiết kế 3D:** Khi dựng mô hình nhân vật, ô tô hoặc máy bay trong phần mềm 3D, họa sĩ thường bật chế độ *Mirror* (lật đối xứng qua trục) để chỉ cần nặn một nửa bên trái, phần mềm sẽ tự động sinh ra nửa bên phải khớp tuyệt đối và giảm một nửa thời gian thao tác.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài 1.** Một hình có trục đối xứng $$d$$. Nửa bên phải của hình gồm $$3$$ đoạn thẳng nối tiếp nhau với độ dài $$5\text{ cm}$$, $$7\text{ cm}$$, $$4\text{ cm}$$, hai đầu mút nằm trên trục $$d$$. Tính chu vi của hình hoàn chỉnh.

<details markdown="1">
<summary>Đáp án</summary>

Độ dài nửa biên bên phải là $$5 + 7 + 4 = 16\text{ (cm)}$$. Do tính đối xứng trục, nửa bên trái cũng có độ dài $$16\text{ cm}$$. Vậy chu vi của hình hoàn chỉnh là:
$$2 \times 16 = 32\text{ (cm)}.$$

</details>

**Bài 2.** Một hình chữ nhật có $$2$$ trục đối xứng chia hình chữ nhật thành $$4$$ hình chữ nhật nhỏ bằng nhau, mỗi hình chữ nhật nhỏ có chiều dài $$4\text{ cm}$$ và chiều rộng $$3\text{ cm}$$. Tính chu vi và diện tích của hình chữ nhật lớn ban đầu.

<details markdown="1">
<summary>Đáp án</summary>

- Chiều dài hình chữ nhật lớn: $$4 \times 2 = 8\text{ (cm)}$$.
- Chiều rộng hình chữ nhật lớn: $$3 \times 2 = 6\text{ (cm)}$$.
- Chu vi hình chữ nhật lớn: $$2 \times (8 + 6) = 28\text{ (cm)}$$.
- Diện tích hình chữ nhật lớn: $$8 \times 6 = 48\text{ (cm}^2\text{)}$$.

</details>

![Minh họa Bậc 1: Chu vi hình đối xứng trục và hình chữ nhật chia 4 bởi 2 trục đối xứng]({{ site.baseurl }}/public/images/chapter16/ex_05_01_b1_axis_perimeter.svg)

### Bậc 2: Hiểu khái niệm

**Bài 3.** Trong các hình sau đây, hình nào có đúng $$1$$ trục đối xứng, hình nào có nhiều hơn $$1$$ trục đối xứng, và hình nào không có trục đối xứng?
- (a) Hình thang cân có hai đáy không bằng nhau.
- (b) Hình bình hành có hai cạnh kề khác nhau và các góc không vuông.
- (c) Ngũ giác đều (đa giác có $$5$$ cạnh bằng nhau và $$5$$ góc bằng nhau).

<details markdown="1">
<summary>Đáp án</summary>

- **(a) Hình thang cân:** có đúng **$$1$$ trục đối xứng** (đường thẳng đi qua trung điểm hai đáy).
- **(b) Hình bình hành tổng quát:** **không** có trục đối xứng nào.
- **(c) Ngũ giác đều:** có **$$5$$ trục đối xứng** (mỗi trục đi qua một đỉnh và trung điểm cạnh đối diện).

</details>

**Bài 4.** Khi gấp đôi một tờ giấy hình chữ nhật dọc theo đường trục đối xứng dài của nó, ta thu được một hình chữ nhật nhỏ hơn. Nếu cắt vát một góc ở phía nếp gấp, khi mở tờ giấy ra, vết cắt tạo thành hình gì?

<details markdown="1">
<summary>Đáp án</summary>

Vết cắt ở phía nếp gấp tạo thành một tam giác cân (có cạnh đáy nằm trên nếp gấp khi cắt vát tạo thành hai nửa đối xứng nhau qua nếp gấp). Khi mở ra, hai tam giác vuông ghép lại theo nếp gấp tạo thành một **tam giác cân** nhận đường nếp gấp làm trục đối xứng.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Giải thích vì sao một hình thang cân có hai đáy không bằng nhau không thể có trục đối xứng nằm ngang (song song với hai đáy)?

<details markdown="1">
<summary>Đáp án</summary>

Nếu tồn tại một trục đối xứng song song với hai đáy, thì khi gấp theo trục đó, đáy nhỏ sẽ phải chồng khít lên đáy lớn. Điều này vô lý vì hai đáy có độ dài khác nhau, không thể trùng khít lên nhau được. Vậy hình thang cân (hai đáy khác nhau) không thể có trục đối xứng song song với hai đáy.

</details>

**Bài 6.** Cho bảng tổng hợp số trục đối xứng của một số tứ giác đặc biệt dưới đây. Hãy điền các giá trị còn thiếu và giải thích ngắn gọn:

| Tên hình | Số trục đối xứng | Mô tả trục đối xứng |
| :--- | :---: | :--- |
| Hình thang cân (hai đáy khác nhau) | $$1$$ | Đường thẳng nối trung điểm hai đáy |
| Hình chữ nhật (không vuông) | $$2$$ | Đường thẳng nối trung điểm cặp cạnh đối |
| Hình thoi (không vuông) | ? | ? |
| Hình vuông | ? | ? |

<details markdown="1">
<summary>Đáp án</summary>

- **Hình thoi (không vuông):** có **$$2$$** trục đối xứng, là **hai đường chéo**. (Hai đường thẳng nối trung điểm cạnh đối không phải trục đối xứng vì các góc của hình thoi không vuông).
- **Hình vuông:** có **$$4$$** trục đối xứng, gồm **hai đường chéo** và **hai đường thẳng nối trung điểm cặp cạnh đối** (vì hình vuông vừa là hình chữ nhật, vừa là hình thoi).

</details>

![Minh họa Bậc 2 & Bậc 3: Số trục đối xứng của hình thang cân, bình hành, thoi, vuông và ngũ giác đều]({{ site.baseurl }}/public/images/chapter16/ex_05_01_b2_b3_shapes_axes.svg)

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Bạn An nói: *"Hình nào có càng nhiều cạnh bằng nhau thì càng có nhiều trục đối xứng. Hình thoi có $$4$$ cạnh bằng nhau, hình chữ nhật chỉ có từng cặp cạnh đối bằng nhau, nên hình thoi phải có nhiều trục đối xứng hơn hình chữ nhật."* Nhận xét của bạn An đúng hay sai? Hãy giải thích.

<details markdown="1">
<summary>Đáp án</summary>

Nhận xét của bạn An **sai**.
- Hình thoi (không vuông) có $$4$$ cạnh bằng nhau nhưng chỉ có **$$2$$ trục đối xứng** (hai đường chéo).
- Hình chữ nhật (không vuông) cũng có đúng **$$2$$ trục đối xứng** (hai đường thẳng qua trung điểm các cặp cạnh đối).
Như vậy hai hình này có số trục đối xứng bằng nhau (đều bằng $$2$$), dù hình thoi có cả $$4$$ cạnh bằng nhau còn hình chữ nhật chỉ có hai cặp cạnh đối bằng nhau. Số trục đối xứng phụ thuộc vào cả sự bằng nhau của các cạnh lẫn các góc của hình.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8.** Trên một lưới ô vuông kích thước $$4 \times 4$$, người ta đã tô màu sẵn $$3$$ ô vuông. Theo em, cần tô màu thêm ít nhất bao nhiêu ô nữa để phần được tô màu tạo thành một hình có ít nhất $$1$$ trục đối xứng? Thử vẽ nhiều phương án khác nhau để tìm số ô ít nhất.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Trong các chữ cái in hoa sau: `A`, `B`, `F`, `H`, `N`, `O`, những chữ cái nào có trục đối xứng?

<details markdown="1">
<summary>Đáp án</summary>

- `A`: $$1$$ trục đối xứng (dọc).
- `B`: $$1$$ trục đối xứng (ngang, nếu hai bầu trên dưới bằng nhau).
- `H`: $$2$$ trục đối xứng (ngang và dọc).
- `O`: $$2$$ trục đối xứng (ngang và dọc; nếu là đường tròn thì vô số).
- `F` và `N`: **không** có trục đối xứng.

</details>

![Minh họa Luyện tập thêm: Chữ cái có trục đối xứng và 6 trục đối xứng của lục giác đều]({{ site.baseurl }}/public/images/chapter16/ex_05_01_lt_letters_hex.svg)

**Bài tập 2 (Thông hiểu).** Hình thang cân có bao nhiêu trục đối xứng? Hình bình hành tổng quát có trục đối xứng không?

<details markdown="1">
<summary>Đáp án</summary>

- Hình thang cân (hai đáy không bằng nhau) có **$$1$$ trục đối xứng** là đường thẳng đi qua trung điểm hai đáy.
- Hình bình hành tổng quát (không phải hình chữ nhật, không phải hình thoi) **không** có trục đối xứng nào.

</details>

**Bài tập 3 (Vận dụng).** Một lục giác đều $$ABCDEF$$ có bao nhiêu trục đối xứng? Hãy mô tả các trục đó.

<details markdown="1">
<summary>Đáp án</summary>

Lục giác đều có **$$6$$ trục đối xứng**:
- $$3$$ đường chéo chính $$AD, BE, CF$$;
- $$3$$ đường thẳng đi qua trung điểm của các cặp cạnh đối diện ($$AB$$ và $$DE$$; $$BC$$ và $$EF$$; $$CD$$ và $$FA$$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Đường thẳng $$d$$ là **trục đối xứng** của một hình nếu khi gấp hình theo $$d$$, hai phần của hình chồng khít lên nhau.
- Hai nửa đối xứng qua trục có các cạnh tương ứng bằng nhau, các góc tương ứng bằng nhau, nên chu vi và diện tích hai nửa bằng nhau.
- **Số trục đối xứng cần nhớ:** tam giác cân ($$1$$), tam giác đều ($$3$$), hình thang cân ($$1$$), hình chữ nhật không vuông ($$2$$ đường qua trung điểm cạnh đối), hình thoi không vuông ($$2$$ đường chéo), hình vuông ($$4$$), lục giác đều ($$6$$), hình tròn (vô số), hình bình hành tổng quát ($$0$$).
</div>
