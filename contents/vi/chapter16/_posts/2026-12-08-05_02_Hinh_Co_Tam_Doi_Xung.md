---
layout: post
title: "Hình có tâm đối xứng"
chapter: '16'
order: 2
lang: vi
categories:
- chapter16
lesson_type: required
excerpt: "Nhận biết hình có tâm đối xứng qua phép quay nửa vòng và phân biệt tâm đối xứng với trục đối xứng."
---

Lá bài tây hay chữ cái in hoa `N`, `S`, `Z` không thể gấp đôi sao cho hai nửa khớp nhau — chúng **không có trục đối xứng**. Nhưng nếu đặt đinh ghim ở chính giữa và quay nửa vòng ($$180^\circ$$), hình thu được lại trùng khít với hình ban đầu. Đó chính là dấu hiệu nhận biết của **tâm đối xứng**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết hình có tâm đối xứng bằng phép quay nửa vòng ($$180^\circ$$) quanh một điểm;
- chỉ ra tâm đối xứng của các hình phẳng quen thuộc (đoạn thẳng, hình bình hành, hình chữ nhật, hình thoi, hình vuông, hình tròn, lục giác đều);
- phân biệt hình có tâm đối xứng, hình có trục đối xứng và hình có cả hai tính chất;
- xác định điểm đối xứng với một điểm cho trước qua tâm đối xứng và vận dụng tính chất đối xứng tâm vào tính toán.

</div>

## Bài toán mở đầu

Khi chơi bài tây, bạn có để ý rằng dù cầm lá bài J, Q, K hay lá bài số $$2, 6, 8$$ theo chiều thuận hay lật ngược đầu xuống dưới, hình vẽ trên lá bài vẫn trông giống hệt nhau? Thử lấy một chiếc chong chóng $$2$$ cánh hoặc một chiếc bàn xoay có dạng hình bình hành: nếu bạn thử gấp đôi chúng theo bất kỳ đường thẳng nào, hai nửa đều lệch nhau không khớp. Thế nhưng, chỉ cần cắm một chiếc đinh ghim vào chính giữa và xoay đúng nửa vòng, mọi chi tiết lại trở về đúng vị trí cũ như chưa từng xê dịch.

**Câu hỏi:** Phép biến đổi nào đã giúp các hình không thể gấp đôi như chữ `N`, chữ `Z` hay hình bình hành vẫn giữ được sự cân đối đặc biệt đó? Điểm đặt đinh ghim đóng vai trò gì, và có phải hình nào có trục đối xứng thì cũng có điểm cân đối như vậy không?

## Trực giác và Khám phá

Nếu **trục đối xứng** gắn liền với thao tác *gấp giấy* (lật qua một đường thẳng), thì **tâm đối xứng** gắn liền với thao tác *quay nửa vòng* ($$180^\circ$$) quanh một điểm cố định $$O$$ giống như quay kim đồng hồ từ số $$12$$ xuống số $$6$$.

Vì sao phép quay $$180^\circ$$ lại tạo ra sự đối xứng? Khi một điểm $$M$$ quay đúng nửa vòng quanh điểm $$O$$, nó đi theo nửa đường tròn để sang phía bên kia của $$O$$, sao cho $$O$$ nằm chính giữa đoạn nối vị trí cũ $$M$$ và vị trí mới $$M'$$. Nói cách khác, $$O$$ trở thành **trung điểm** của đoạn thẳng $$MM'$$. Nếu với mọi điểm $$M$$ của hình, điểm $$M'$$ ở phía đối diện qua $$O$$ cũng nằm trên hình đó, thì sau khi quay cả hình $$180^\circ$$, toàn bộ hình mới sẽ **trùng khít** với hình ban đầu.

Hãy thử hình dung điều này với tam giác đều: khi bạn đặt đinh ghim ở tâm tam giác đều có đỉnh hướng lên trên rồi quay $$180^\circ$$, đỉnh đó sẽ quay xuống dưới đáy, còn cạnh đáy lại quay lên trên. Hình mới nằm ngược chiều với hình ban đầu, không trùng khít được — vì vậy tam giác đều **không** có tâm đối xứng! Ngược lại, với hình chữ nhật hay hình bình hành, khi quay $$180^\circ$$ quanh giao điểm hai đường chéo, mỗi đỉnh chuyển sang vị trí đỉnh đối diện, mỗi cạnh chuyển sang cạnh đối diện song song và bằng nó, nên cả hình trùng khít hoàn toàn.

## Định nghĩa và Kết quả chính

Ta tổng kết trực giác quay nửa vòng thành định nghĩa chính xác sau đây.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hình có tâm đối xứng).** Một hình được gọi là **có tâm đối xứng** nếu có một điểm $$O$$ sao cho khi quay hình đó đúng nửa vòng ($$180^\circ$$) quanh điểm $$O$$, ta thu được hình trùng khít với hình ở vị trí ban đầu. Điểm $$O$$ gọi là **tâm đối xứng** của hình.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter16/05_02_tam_doi_xung.svg' | relative_url }}" alt="Tâm đối xứng O của hình bình hành ABCD" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

Từ định nghĩa trên, ta có cách kiểm tra theo từng điểm và một tính chất chia đôi diện tích rất hữu ích:

<div class="textbook-statement" markdown="1">
**Tính chất cơ bản (Trung điểm và chia đôi hình).**
1. Điểm $$O$$ là tâm đối xứng của hình khi và chỉ khi với mỗi điểm $$M$$ thuộc hình, điểm $$M'$$ sao cho $$O$$ là **trung điểm của đoạn thẳng $$MM'$$** (nằm trên tia đối của $$OM$$ và $$OM' = OM$$) cũng thuộc hình đó.
2. Mọi đường thẳng đi qua tâm đối xứng $$O$$ đều chia hình có tâm đối xứng thành **hai phần trùng khít với nhau** (khi quay nửa vòng quanh $$O$$, phần này biến thành phần kia), do đó **diện tích hai phần bằng nhau**.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**So sánh nhanh giữa hai loại đối xứng.**
- **Chỉ có tâm đối xứng, không có trục đối xứng:** hình bình hành tổng quát, chữ cái `N`, `S`, `Z`, cánh quạt $$2$$ cánh uốn cong cùng chiều.
- **Chỉ có trục đối xứng, không có tâm đối xứng:** tam giác cân, tam giác đều, hình thang cân, ngũ giác đều, chữ cái `A`, `M`, `T`, `W`.
- **Có cả trục đối xứng lẫn tâm đối xứng:** đoạn thẳng, hình chữ nhật, hình thoi, hình vuông, lục giác đều, hình tròn, chữ cái `H`, `I`, `O`, `X`.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp.** Nhiều bạn nghĩ rằng hình nào có nhiều trục đối xứng thì chắc chắn có tâm đối xứng. Điều này **chỉ đúng khi số cạnh của đa giác đều là số chẵn** (như hình vuông $$4$$ cạnh, lục giác đều $$6$$ cạnh). Với đa giác đều có **số cạnh lẻ** (như tam giác đều $$3$$ cạnh, ngũ giác đều $$5$$ cạnh), hình có $$3$$ hoặc $$5$$ trục đối xứng nhưng **không có tâm đối xứng**!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tâm đối xứng của các hình cơ bản).**

1. **Đoạn thẳng $$AB$$:** có tâm đối xứng là **trung điểm** $$O$$ của đoạn thẳng $$AB$$ (khi quay $$180^\circ$$ quanh $$O$$, đầu $$A$$ đổi chỗ cho đầu $$B$$).
2. **Hình bình hành, hình chữ nhật, hình thoi, hình vuông:** đều có tâm đối xứng là **giao điểm hai đường chéo** (vì hai đường chéo cắt nhau tại trung điểm của mỗi đường).
3. **Lục giác đều:** có tâm đối xứng là **giao điểm ba đường chéo chính**.
4. **Hình tròn:** có tâm đối xứng chính là **tâm của đường tròn**.
5. **Tam giác đều và hình thang cân:** **không** có tâm đối xứng (khi quay $$180^\circ$$, đỉnh hướng lên trên sẽ quay xuống dưới).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính chất đối xứng tâm trên mặt đồng hồ).**

Trên mặt đồng hồ kim truyền thống, các số từ $$1$$ đến $$12$$ được xếp đều quanh tâm $$O$$ của mặt đồng hồ.
1. Hai số nào đối xứng với nhau qua tâm $$O$$ của mặt đồng hồ?
2. Hiệu của số lớn trừ đi số bé trong mỗi cặp đối xứng đó bằng bao nhiêu?

**Lời giải.**
- **Bước 1:** Quay nửa vòng ($$180^\circ$$) tương ứng với nửa chu vi mặt đồng hồ, tức là đi qua $$\dfrac{12}{2} = 6$$ khoảng giờ.
- **Bước 2:** Do đó các cặp số đối xứng qua tâm $$O$$ là:
  $$(1\text{ và }7),\quad (2\text{ và }8),\quad (3\text{ và }9),\quad (4\text{ và }10),\quad (5\text{ và }11),\quad (6\text{ và }12).$$
- **Bước 3:** Trong mọi cặp đối xứng, hiệu giữa số lớn và số bé luôn bằng $$6$$ (ví dụ $$7 - 1 = 6$$, $$12 - 6 = 6$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Xác định điểm đối xứng và diện tích phần bị chia của hình chữ nhật).**

Cho hình chữ nhật $$ABCD$$ có chiều dài $$AB = 10\text{ cm}$$, chiều rộng $$BC = 6\text{ cm}$$ và tâm đối xứng $$O$$ là giao điểm hai đường chéo.
1. Trên cạnh $$AB$$, lấy điểm $$M$$ cách $$A$$ một đoạn $$3\text{ cm}$$. Kẻ đường thẳng qua $$M$$ và $$O$$, cắt cạnh $$CD$$ tại $$M'$$. Hỏi $$M'$$ cách đỉnh $$C$$ và đỉnh $$D$$ bao nhiêu centimet?
2. Đường thẳng $$MM'$$ chia hình chữ nhật $$ABCD$$ thành hai hình thang. Tính diện tích của mỗi hình thang đó.

**Lời giải.**
- **Bước 1:** Vì $$O$$ là tâm đối xứng của hình chữ nhật $$ABCD$$, khi quay nửa vòng quanh $$O$$, đỉnh $$A$$ biến thành $$C$$, đỉnh $$B$$ biến thành $$D$$, cạnh $$AB$$ biến thành cạnh $$CD$$. Do đó điểm $$M'$$ đối xứng với $$M$$ qua $$O$$ nằm trên cạnh $$CD$$ và cách $$C$$ đúng bằng khoảng cách từ $$M$$ đến $$A$$:
  $$CM' = AM = 3\text{ (cm)}.$$
  Vì $$CD = AB = 10\text{ cm}$$ nên khoảng cách từ $$M'$$ đến $$D$$ là:
  $$DM' = 10 - 3 = 7\text{ (cm)}.$$
- **Bước 2:** Diện tích hình chữ nhật $$ABCD$$ là:
  $$S_{ABCD} = 10 \times 6 = 60\text{ (cm}^2\text{)}.$$
  Vì đường thẳng $$MM'$$ đi qua tâm đối xứng $$O$$, nó chia hình chữ nhật thành hai phần có diện tích bằng nhau. Vậy diện tích mỗi hình thang là:
  $$\dfrac{60}{2} = 30\text{ (cm}^2\text{)}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm tâm đối xứng trên lưới ô vuông).**

Trên lưới ô vuông (cạnh mỗi ô bằng $$1$$ đơn vị), cho đoạn thẳng $$AB$$ biết điểm $$A$$ nằm ở cột $$2$$, hàng $$1$$ và điểm $$B$$ nằm ở cột $$6$$, hàng $$5$$. Hãy tìm vị trí cột và hàng của tâm đối xứng $$O$$ của đoạn thẳng $$AB$$.

**Lời giải.**
Tâm đối xứng của đoạn thẳng $$AB$$ chính là trung điểm $$O$$ của nó:
- Vị trí cột của $$O$$ là trung bình cộng hai cột: $$\dfrac{2 + 6}{2} = 4$$.
- Vị trí hàng của $$O$$ là trung bình cộng hai hàng: $$\dfrac{1 + 5}{2} = 3$$.

Vậy tâm đối xứng $$O$$ nằm ở **cột $$4$$, hàng $$3$$**.
</div>

## Ứng dụng

Tính đối xứng tâm đóng vai trò quan trọng trong cơ khí, thiết kế đồ họa và đời sống hằng ngày:

- **Chuyển động quay trong cơ khí:** Bánh xe đạp, đĩa CD, chong chóng hay cánh quạt trần $$2$$ cánh, $$4$$ cánh đều có tâm đối xứng trùng với trục quay. Nhờ khối lượng phân bố đối xứng qua tâm, lực ly tâm hai bên triệt tiêu nhau, giúp trục quay êm ái, không bị rung lắc hay gãy trục ở tốc độ cao.
- **Thiết kế trò chơi và giao diện:** Lá bài tây, quân cờ tướng (hình tròn) hay các biểu tượng nút xoay (như nút làm mới/tải lại trang web gồm hai mũi tên uốn cong đối xứng nhau) sử dụng tâm đối xứng để người dùng nhìn theo hướng nào cũng nhận ra ngay và dễ thao tác.
- **Hoa văn trang trí truyền thống:** Mặt trống đồng Đông Sơn, đĩa gốm cổ hay hoa văn gạch bông lát nền thường dùng tâm đối xứng ở chính giữa để bố cục tỏa tròn đồng đều ra các phía.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài 1.** Cho hình thoi $$ABCD$$ có chu vi bằng $$36\text{ cm}$$ và tâm đối xứng $$O$$. Trên cạnh $$AB$$, lấy điểm $$M$$ cách đỉnh $$A$$ là $$4\text{ cm}$$. Gọi $$M'$$ là điểm đối xứng với $$M$$ qua $$O$$. Hỏi $$M'$$ nằm trên cạnh nào, cách đỉnh $$C$$ và đỉnh $$D$$ bao nhiêu centimet?

<details markdown="1">
<summary>Đáp án</summary>

- Độ dài mỗi cạnh hình thoi là: $$\dfrac{36}{4} = 9\text{ (cm)}$$.
- Khi quay $$180^\circ$$ quanh $$O$$, đỉnh $$A$$ biến thành $$C$$ và cạnh $$AB$$ biến thành cạnh $$CD$$. Do đó $$M'$$ nằm trên cạnh **$$CD$$** và cách **$$C$$** đúng **$$4\text{ cm}$$**.
- Khoảng cách từ $$M'$$ đến đỉnh $$D$$ là: $$9 - 4 = 5\text{ (cm)}$$.

</details>

**Bài 2.** Một hình bình hành $$ABCD$$ có diện tích $$84\text{ cm}^2$$ và tâm đối xứng $$O$$. Kẻ một đường thẳng bất kỳ đi qua $$O$$ cắt hai cạnh đối của hình bình hành. Tính diện tích của mỗi phần hình được chia ra.

<details markdown="1">
<summary>Đáp án</summary>

Mọi đường thẳng đi qua tâm đối xứng $$O$$ của hình bình hành đều chia hình bình hành thành hai phần có diện tích bằng nhau. Do đó diện tích mỗi phần là:
$$\dfrac{84}{2} = 42\text{ (cm}^2\text{)}.$$

</details>

![Minh họa Bậc 1: Điểm M đối xứng qua tâm O trong hình thoi và đường thẳng chia đôi hình bình hành]({{ site.baseurl }}/public/images/chapter16/ex_05_02_b1_rhombus_para_center.svg)

### Bậc 2: Hiểu khái niệm

**Bài 3.** Hãy kể tên $$3$$ chữ số trong dãy `0, 1, 2, 3, 4, 5, 6, 7, 8, 9` (viết theo kiểu nét đơn đối xứng chuẩn) có tâm đối xứng khi quay $$180^\circ$$ quanh tâm của chữ số đó. Nếu ghép thành số có hai chữ số `69` và `96`, chúng có tâm đối xứng không?

<details markdown="1">
<summary>Đáp án</summary>

- Ba chữ số có tâm đối xứng tự thân là `0`, `1` (nếu viết bằng một nét thẳng đứng không gạch chân, không móc đầu), và `8` (nếu hai vòng trên dưới bằng nhau).
- Số `69` và `96` **có tâm đối xứng**: khi quay `69` đúng $$180^\circ$$ quanh điểm chính giữa, chữ số `6` biến thành `9` ở bên phải và `9` biến thành `6` ở bên trái, nên ta thu lại đúng số `69`! Tương tự với `96`.

</details>

**Bài 4.** Một bông hoa $$5$$ cánh đều nhau và một bông hoa $$6$$ cánh đều nhau: bông hoa nào có tâm đối xứng, bông hoa nào không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

- Bông hoa **$$6$$ cánh** có tâm đối xứng: khi quay $$180^\circ$$, mỗi cánh xoay đi $$3$$ vị trí và trùng khít vào cánh đối diện.
- Bông hoa **$$5$$ cánh** **không** có tâm đối xứng: khi quay $$180^\circ$$, cánh ở đỉnh trên cùng quay xuống vị trí khe giữa hai cánh dưới cùng, không trùng khít với vị trí cánh nào.

</details>

![Minh họa Bậc 2: Số 69 quay 180° và so sánh hoa 6 cánh với hoa 5 cánh]({{ site.baseurl }}/public/images/chapter16/ex_05_02_b2_flowers_numbers.svg)

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Vì sao giao điểm hai đường chéo của hình bình hành $$ABCD$$ lại là tâm đối xứng của hình bình hành, còn trong hình thang cân (hai đáy không bằng nhau) thì giao điểm hai đường chéo lại không phải tâm đối xứng?

<details markdown="1">
<summary>Đáp án</summary>

- Trong hình bình hành $$ABCD$$, hai đường chéo $$AC$$ và $$BD$$ cắt nhau tại trung điểm $$O$$ của mỗi đường ($$OA = OC$$ và $$OB = OD$$). Khi quay $$180^\circ$$ quanh $$O$$, đỉnh $$A$$ biến thành $$C$$, $$C$$ biến thành $$A$$, $$B$$ biến thành $$D$$, $$D$$ biến thành $$B$$. Do đó các cạnh biến thành các cạnh đối diện tương ứng và cả hình trùng khít với chính nó.
- Trong hình thang cân có hai đáy không bằng nhau, nếu quay $$180^\circ$$ quanh một điểm bất kỳ, đáy nhỏ sẽ phải đổi chỗ cho đáy lớn — điều này không thể trùng khít vì hai đáy có độ dài khác nhau. Vậy hình thang cân không có tâm đối xứng nào.

</details>

**Bài 6.** Hoàn thành bảng phân loại sau cho các hình quen thuộc (chỉ cần điền *Có* hoặc *Không*):

| Hình | Có trục đối xứng | Có tâm đối xứng |
| :--- | :---: | :---: |
| Tam giác đều | Có ($$3$$ trục) | ? |
| Hình bình hành tổng quát | ? | Có |
| Hình thoi | ? | ? |
| Lục giác đều | Có ($$6$$ trục) | ? |

<details markdown="1">
<summary>Đáp án</summary>

- Tam giác đều: Có trục đối xứng ($$3$$ trục); **Không** có tâm đối xứng.
- Hình bình hành tổng quát: **Không** có trục đối xứng; Có tâm đối xứng.
- Hình thoi: **Có** trục đối xứng ($$2$$ trục); **Có** tâm đối xứng.
- Lục giác đều: Có trục đối xứng ($$6$$ trục); **Có** tâm đối xứng.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Một chiếc chong chóng gồm $$4$$ cánh giống hệt nhau gắn đều quanh trục quay giữa, nhưng mỗi cánh đều hơi vát cong sang bên phải để đón gió. Bạn Bình nói: *"Vì chong chóng có $$4$$ cánh đều nhau giống hình vuông nên nó vừa có tâm đối xứng, vừa có $$4$$ trục đối xứng."* Nhận định của bạn Bình có chính xác không?

<details markdown="1">
<summary>Đáp án</summary>

Nhận định của bạn Bình **chỉ đúng một nửa**:
- Chong chóng **có tâm đối xứng** tại trục quay: khi quay $$180^\circ$$, mỗi cánh vát sang phải vẫn chuyển sang vị trí cánh đối diện cũng vát sang phải, nên trùng khít.
- Chong chóng **không có trục đối xứng** nào: khi gấp (soi gương) qua một đường thẳng, cánh vát cong sang phải sẽ bị lật thành vát cong sang trái, không khớp với hình ban đầu.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8.** Trong hình chữ nhật lớn được ghép bởi $$2 \times 3 = 6$$ ô vuông đơn vị, người ta muốn tô màu một số ô vuông sao cho hình gồm các ô được tô màu **có tâm đối xứng nhưng không có trục đối xứng**. Em hãy tìm và vẽ ít nhất hai cách tô màu thỏa mãn yêu cầu đó (gợi ý: thử tô $$2$$ hoặc $$4$$ ô vuông nằm chéo nhau).

![Minh họa Bậc 4 & Bậc 5: Chong chóng 4 cánh và lưới 2×3 chỉ có tâm đối xứng]({{ site.baseurl }}/public/images/chapter16/ex_05_02_b4_pinwheel_grid.svg)

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Trong các chữ cái `H`, `I`, `M`, `N`, `S`, `W`, những chữ cái nào có tâm đối xứng?

<details markdown="1">
<summary>Đáp án</summary>

Các chữ cái có tâm đối xứng (quay $$180^\circ$$ vẫn giữ nguyên hình dạng): `H`, `I`, `N`, `S`.
Chữ `M` quay $$180^\circ$$ thành `W` (và ngược lại), nên `M` và `W` không có tâm đối xứng.

</details>

**Bài tập 2 (Thông hiểu).** Trong các hình sau: hình tam giác đều, hình thang cân, hình bình hành, hình vuông, hình tròn — có bao nhiêu hình có tâm đối xứng?

<details markdown="1">
<summary>Đáp án</summary>

Có $$3$$ hình có tâm đối xứng: **hình bình hành**, **hình vuông** và **hình tròn**. (Tam giác đều và hình thang cân không có tâm đối xứng.)

</details>

**Bài tập 3 (Vận dụng).** Trên lưới ô vuông, một hình chữ nhật $$ABCD$$ có $$A$$ và $$C$$ là hai đỉnh đối diện, tâm đối xứng $$O$$ nằm trên đoạn $$AC$$. Nếu dịch chuyển điểm $$M$$ trên cạnh $$AB$$ đi $$2\text{ cm}$$ từ $$A$$ về $$B$$, thì điểm $$M'$$ đối xứng với $$M$$ qua $$O$$ nằm trên cạnh nào và cách $$C$$ bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

Khi quay nửa vòng quanh $$O$$, đỉnh $$A$$ biến thành $$C$$ và cạnh $$AB$$ biến thành cạnh $$CD$$. Do đó điểm $$M'$$ nằm trên cạnh **$$CD$$** và cách đỉnh **$$C$$** đúng **$$2\text{ cm}$$**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Một hình có **tâm đối xứng** $$O$$ nếu khi quay hình nửa vòng ($$180^\circ$$) quanh $$O$$, hình thu được trùng khít với hình ban đầu.
- Điểm $$O$$ là tâm đối xứng khi với mọi điểm $$M$$ trên hình, điểm $$M'$$ sao cho $$O$$ là trung điểm của $$MM'$$ cũng thuộc hình. Mọi đường thẳng qua $$O$$ chia đôi diện tích hình.
- **Nhận diện nhanh:** đoạn thẳng, hình bình hành, hình chữ nhật, hình thoi, hình vuông, lục giác đều và hình tròn đều có tâm đối xứng; tam giác đều, hình thang cân và ngũ giác đều **không** có tâm đối xứng.
</div>
