---
layout: post
title: "Hai tam giác bằng nhau và trường hợp cạnh - cạnh - cạnh"
chapter: '24'
order: 2
lang: vi
categories:
- chapter24
lesson_type: required
excerpt: "Định nghĩa hai tam giác bằng nhau (viết đúng thứ tự đỉnh tương ứng) và trường hợp bằng nhau cạnh - cạnh - cạnh (c.c.c)."
---

Tại sao giàn giáo xây dựng hay khung cầu sắt luôn được ghép từ các hình **tam giác** chứ không phải hình chữ nhật? Vì một hình chữ nhật $$4$$ thanh gỗ có thể bị xô nghiêng thành hình bình hành, còn một tam giác với $$3$$ thanh gỗ có độ dài cố định thì **cứng tuyệt đối** — mọi tam giác có cùng $$3$$ cạnh đều y hệt nhau!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- hiểu định nghĩa hai tam giác bằng nhau và viết **đúng thứ tự các đỉnh tương ứng**;
- áp dụng trường hợp bằng nhau **cạnh – cạnh – cạnh (c.c.c)** để chứng minh hai tam giác bằng nhau;
- suy ra các góc tương ứng bằng nhau từ hai tam giác bằng nhau.

</div>

## Bài toán mở đầu

Trong một xưởng cơ khí, người thợ ghép $$4$$ thanh thép thành một khung cửa hình chữ nhật có bản lề lỏng ở $$4$$ góc. Chỉ cần đẩy nhẹ cạnh trên, khung lập tức bị méo xệch thành hình bình hành dù độ dài cả $$4$$ thanh thép không hề thay đổi. Thế nhưng khi anh ta bắt thêm một thanh giằng chéo chia khung thành hai **tam giác**, cả cánh cửa lập tức trở nên cứng cáp và không thể bị xô lệch nữa.

**Câu hỏi:** Tại sao khi cố định độ dài $$3$$ cạnh, hình dạng của một tam giác lại được khoá chặt duy nhất như vậy, và trong toán học ta dùng kí hiệu nào để khẳng định hai tam giác giống hệt nhau về cả hình dạng lẫn kích thước?

## Trực giác và Khám phá

Hãy thử dựng một tam giác có ba cạnh dài $$4\text{ cm}, 5\text{ cm}, 6\text{ cm}$$ bằng thước thẳng và compa. Đầu tiên, ta vẽ đoạn đáy $$BC = 6\text{ cm}$$. Để tìm đỉnh $$A$$ cách $$B$$ đúng $$4\text{ cm}$$ và cách $$C$$ đúng $$5\text{ cm}$$, ta quay hai cung tròn: một cung tâm $$B$$ bán kính $$4\text{ cm}$$ và một cung tâm $$C$$ bán kính $$5\text{ cm}$$. Ở phía trên đoạn $$BC$$, hai cung tròn này cắt nhau tại **duy nhất một điểm** $$A$$.

Điều đó có nghĩa là: một khi đã biết độ dài $$3$$ cạnh, vị trí của các đỉnh (và do đó số đo cả $$3$$ góc) đều bị cố định hoàn toàn! Bất kì hai tam giác nào có $$3$$ cạnh bằng nhau từng đôi một thì khi đặt chồng lên nhau, chúng sẽ trùng khít hoàn toàn.

Khi viết hai tam giác bằng nhau, chẳng hạn $$\triangle ABC = \triangle MNP$$, ta không được viết tuỳ tiện thứ tự các chữ cái. Hãy coi kí hiệu này như một **bảng ghép cặp $$1-1$$**: đỉnh thứ nhất ứng với đỉnh thứ nhất ($$A \leftrightarrow M$$), đỉnh thứ hai ứng với đỉnh thứ hai ($$B \leftrightarrow N$$), đỉnh thứ ba ứng với đỉnh thứ ba ($$C \leftrightarrow P$$). Nhờ quy ước nghiêm ngặt này, nhìn vào kí hiệu là ta đọc ngay được cạnh nào bằng cạnh nào và góc nào bằng góc nào mà không cần nhìn hình vẽ.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hai tam giác bằng nhau).** Hai tam giác gọi là **bằng nhau** nếu các cạnh tương ứng bằng nhau và các góc tương ứng bằng nhau.
Khi viết $$\triangle ABC = \triangle A'B'C'$$, quy ước các đỉnh viết theo **đúng thứ tự tương ứng**: $$A \leftrightarrow A'$$, $$B \leftrightarrow B'$$, $$C \leftrightarrow C'$$. Khi đó:

$$AB = A'B', \quad BC = B'C', \quad CA = C'A', \qquad \widehat{A} = \widehat{A'}, \quad \widehat{B} = \widehat{B'}, \quad \widehat{C} = \widehat{C'}.$$
</div>

<div class="textbook-statement" markdown="1">
**Tính chất 1 (Trường hợp bằng nhau cạnh – cạnh – cạnh: c.c.c).** Nếu **ba cạnh** của tam giác này bằng **ba cạnh** của tam giác kia thì hai tam giác đó bằng nhau.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter24/13_02_ccc.svg' | relative_url }}" alt="Hai tam giác bằng nhau theo trường hợp c.c.c" style="max-width:420px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Viết sai thứ tự đỉnh tương ứng:** Ví dụ với tứ giác $$ABCD$$ có $$AB = CD$$ và $$AD = CB$$, hai tam giác chia bởi đường chéo $$BD$$ phải viết là $$\triangle ABD = \triangle CDB$$ (chứ không phải $$\triangle ABD = \triangle CBD$$, vì cạnh $$AB$$ bằng $$CD$$ chứ không bằng $$CB$$).
2. **Quên điều kiện tồn tại tam giác:** Trước khi dựng tam giác biết $$3$$ cạnh, phải kiểm tra bộ ba độ dài có thoả mãn bất đẳng thức tam giác hay không.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Cho $$\triangle ABC = \triangle MNP$$, biết $$AB = 5\text{ cm}$$, $$BC = 7\text{ cm}$$, $$MP = 6\text{ cm}$$, $$\widehat{A} = 65^\circ$$ và $$\widehat{N} = 75^\circ$$. Tính chu vi $$\triangle ABC$$ và số đo $$\widehat{P}$$.

**Lời giải.**
Vì $$\triangle ABC = \triangle MNP$$ nên các đỉnh tương ứng là $$A \leftrightarrow M$$, $$B \leftrightarrow N$$, $$C \leftrightarrow P$$:
- $$AC = MP = 6\text{ cm}$$ (hai cạnh tương ứng). Chu vi $$\triangle ABC$$ là:

$$P_{\triangle ABC} = AB + BC + AC = 5 + 7 + 6 = 18\text{ cm}.$$

- $$\widehat{B} = \widehat{N} = 75^\circ$$ (hai góc tương ứng).
- Trong $$\triangle ABC$$: $$\widehat{C} = 180^\circ - (\widehat{A} + \widehat{B}) = 180^\circ - (65^\circ + 75^\circ) = 40^\circ$$.
- Do đó $$\widehat{P} = \widehat{C} = 40^\circ$$ (hai góc tương ứng).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Cho tứ giác $$ABCD$$ có $$AB = CD$$ và $$AD = CB$$. Chứng minh $$\triangle ABD = \triangle CDB$$, từ đó suy ra $$AB \parallel CD$$ và $$AD \parallel BC$$.

**Lời giải.**
Xét $$\triangle ABD$$ và $$\triangle CDB$$ có:
- $$AB = CD$$ (giả thiết),
- $$AD = CB$$ (giả thiết),
- $$BD$$ là cạnh chung.

Suy ra $$\triangle ABD = \triangle CDB$$ (c.c.c).
Từ đó suy ra các cặp góc tương ứng bằng nhau:
- $$\widehat{ABD} = \widehat{CDB}$$ (hai góc ở vị trí so le trong) $$\implies AB \parallel CD$$.
- $$\widehat{ADB} = \widehat{CBD}$$ (hai góc ở vị trí so le trong) $$\implies AD \parallel BC$$.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter24/13_02_vd2_hinh_binh_hanh.svg' | relative_url }}" alt="Tứ giác ABCD có AB bằng CD và AD bằng CB" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Cho góc $$\widehat{xOy}$$. Trên tia $$Ox$$ lấy điểm $$A$$, trên tia $$Oy$$ lấy điểm $$B$$ sao cho $$OA = OB$$. Lấy điểm $$C$$ nằm trong góc $$\widehat{xOy}$$ sao cho $$CA = CB$$. Chứng minh tia $$OC$$ là tia phân giác của $$\widehat{xOy}$$.

**Lời giải.**
Xét $$\triangle OAC$$ và $$\triangle OBC$$ có:
- $$OA = OB$$ (giả thiết),
- $$CA = CB$$ (giả thiết),
- $$OC$$ là cạnh chung.

Suy ra $$\triangle OAC = \triangle OBC$$ (c.c.c).
Do đó $$\widehat{AOC} = \widehat{BOC}$$ (hai góc tương ứng). Vì $$C$$ nằm trong $$\widehat{xOy}$$ nên tia $$OC$$ nằm giữa hai tia $$Ox, Oy$$. Vậy $$OC$$ là tia phân giác của $$\widehat{xOy}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4.** Cho hai tam giác bằng nhau $$\triangle ABC = \triangle DEF$$, biết $$AB = (3x - 1)\text{ cm}$$, $$DE = (x + 5)\text{ cm}$$, $$BC = 7\text{ cm}$$ và chu vi $$\triangle ABC$$ bằng $$20\text{ cm}$$. Tìm $$x$$ và độ dài cạnh $$DF$$.

**Lời giải.**
Vì $$\triangle ABC = \triangle DEF$$ nên $$AB = DE$$ và $$AC = DF$$.
- Từ $$AB = DE$$, ta có phương trình:

$$3x - 1 = x + 5 \implies 2x = 6 \implies x = 3.$$

- Thay $$x = 3$$ vào: $$AB = 3 \cdot 3 - 1 = 8\text{ cm}$$.
- Vì chu vi $$\triangle ABC$$ bằng $$20\text{ cm}$$ nên:

$$AC = 20 - (AB + BC) = 20 - (8 + 7) = 5\text{ cm}.$$

Vậy $$x = 3$$ và $$DF = AC = 5\text{ cm}$$.
</div>

## Ứng dụng

- **Kết cấu giàn không gian và cầu thép:** Các cây cầu sắt nổi tiếng như cầu Long Biên hay cầu Trường Tiền, cùng các tháp truyền tải điện và mái nhà xưởng đều được tạo từ hàng loạt tam giác ghép liền nhau. Nhờ tính chất c.c.c, chỉ cần chiều dài các thanh thép không đổi thì khung giàn không thể bị biến dạng dưới tải trọng nặng.
- **Cách sao chép góc không cần thước đo góc:** Trong nghề mộc hoặc vẽ kĩ thuật, để chép một góc $$\widehat{xOy}$$ sang vị trí mới, người thợ dùng compa dựng một tam giác có ba cạnh xác định trên góc mẫu rồi dựng lại đúng ba cạnh đó ở vị trí mới — dựa hoàn toàn vào trường hợp bằng nhau c.c.c.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Biết $$\triangle ABC = \triangle HIK$$, trong đó $$AB = 4\text{ cm}$$, $$AC = 6\text{ cm}$$, $$IK = 7\text{ cm}$$, $$\widehat{A} = 70^\circ$$, $$\widehat{I} = 50^\circ$$. Tính chu vi $$\triangle HIK$$ và số đo $$\widehat{C}$$.
2. Cho $$\triangle MNP = \triangle XYZ$$ có $$MN = 2x + 3$$, $$XY = 11$$, $$NP = 9$$. Tìm $$x$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Vì $$\triangle ABC = \triangle HIK$$ nên $$HI = AB = 4\text{ cm}$$, $$HK = AC = 6\text{ cm}$$. Chu vi $$\triangle HIK$$ là $$4 + 7 + 6 = 17\text{ cm}$$. Ta có $$\widehat{B} = \widehat{I} = 50^\circ$$, suy ra $$\widehat{C} = 180^\circ - (70^\circ + 50^\circ) = 60^\circ$$.
2. Vì $$MN = XY$$ nên $$2x + 3 = 11 \implies 2x = 8 \implies x = 4$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa chứng minh c.c.c trong tam giác cân]({{ site.baseurl }}/public/images/chapter24/ex_13_02_isosceles_sss.svg)

1. Cho hình chữ nhật $$ABCD$$ có đường chéo $$AC$$. Bạn Minh viết $$\triangle ABC = \triangle ADC$$. Bạn Minh viết đúng hay sai? Nếu sai, hãy sửa lại cho đúng.
2. Nêu sự khác nhau về "độ cứng" giữa một khung tam giác ghép bởi $$3$$ thanh gỗ và một khung tứ giác ghép bởi $$4$$ thanh gỗ có bản lề xoay được ở các đỉnh.

<details markdown="1">
<summary>Đáp án</summary>

1. Bạn Minh viết **sai** thứ tự đỉnh tương ứng. Trong hình chữ nhật $$ABCD$$, $$AB = CD$$ và $$BC = DA$$, còn $$AC$$ là cạnh chung. Do đó phải viết $$\triangle ABC = \triangle CDA$$.
2. Khung tam giác cố định $$3$$ cạnh thì cố định hoàn toàn $$3$$ góc (theo c.c.c) nên không thể biến dạng. Khung tứ giác cố định $$4$$ cạnh vẫn có thể thay đổi góc ở các đỉnh (ví dụ từ hình chữ nhật xô thành hình bình hành) nên không cứng.

</details>

### Bậc 3: Phân tích và Chứng minh

![Minh họa dựng tia phân giác bằng hai đường tròn cùng bán kính]({{ site.baseurl }}/public/images/chapter24/ex_13_02_two_circles.svg)

1. Cho $$\triangle ABC$$ có $$AB = AC$$. Gọi $$M$$ là trung điểm của cạnh $$BC$$. Chứng minh $$\triangle ABM = \triangle ACM$$, từ đó suy ra $$AM \perp BC$$.
2. Cho hai đường tròn tâm $$A$$ và tâm $$B$$ cùng bán kính cắt nhau tại hai điểm $$C$$ và $$D$$. Chứng minh $$AB$$ là tia phân giác của $$\widehat{CAD}$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Xét $$\triangle ABM$$ và $$\triangle ACM$$ có: $$AB = AC$$ (GT), $$MB = MC$$ ($$M$$ là trung điểm $$BC$$), $$AM$$ là cạnh chung. Suy ra $$\triangle ABM = \triangle ACM$$ (c.c.c).
   Suy ra $$\widehat{AMB} = \widehat{AMC}$$ (hai góc tương ứng). Mà $$\widehat{AMB} + \widehat{AMC} = 180^\circ$$ (hai góc kề bù) nên $$\widehat{AMB} = \widehat{AMC} = 90^\circ$$, tức $$AM \perp BC$$.
2. Vì hai đường tròn có cùng bán kính $$R$$ nên $$AC = AD = BC = BD = R$$.
   Xét $$\triangle ABC$$ và $$\triangle ABD$$ có: $$AC = AD$$ ($$= R$$), $$BC = BD$$ ($$= R$$), $$AB$$ là cạnh chung. Suy ra $$\triangle ABC = \triangle ABD$$ (c.c.c).
   Do đó $$\widehat{CAB} = \widehat{DAB}$$, mà tia $$AB$$ nằm giữa hai tia $$AC, AD$$ nên $$AB$$ là tia phân giác của $$\widehat{CAD}$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Bảng sau so sánh kết quả khi ghép các thanh thép có chốt xoay ở các đỉnh. Hãy giải thích vì sao khung lục giác (6 cạnh) cần ít nhất bao nhiêu thanh giằng chéo để trở nên cứng hoàn toàn?

| Loại khung | Số cạnh | Số thanh giằng chéo tối thiểu để cứng | Số tam giác tạo thành |
| :--- | :--- | :--- | :--- |
| Tam giác | $$3$$ | $$0$$ | $$1$$ |
| Tứ giác | $$4$$ | $$1$$ | $$2$$ |
| Ngũ giác | $$5$$ | $$2$$ | $$3$$ |
| Lục giác | $$6$$ | $$?$$ | $$?$$ |

<details markdown="1">
<summary>Đáp án</summary>

Để làm cứng một đa giác $$n$$ cạnh, ta cần chia đa giác đó thành các tam giác không giao nhau. Từ một đỉnh, các đường chéo chia lục giác ($$6$$ cạnh) thành $$6 - 2 = 4$$ tam giác, cần tối thiểu $$6 - 3 = 3$$ thanh giằng chéo.

</details>

### Bậc 5: Khám phá mở rộng

![Minh họa độ cứng khung tam giác vs tứ giác và lục giác]({{ site.baseurl }}/public/images/chapter24/ex_13_02_truss_rigidity.svg)

1. Nếu một hình tam giác giấy được cắt ra rồi lật úp mặt kia xuống bàn, nó vẫn trùng khít với bản gốc nếu ta biết xoay đúng hướng — trong hình học phẳng, ta vẫn gọi chúng bằng nhau. Thế trong không gian $$3$$ chiều, bàn tay trái và bàn tay phải của em có kích thước các ngón tay giống hệt nhau nhưng có đặt trùng khít lên nhau được không?
2. Ngoài hình tam giác trong mặt phẳng, một khối chóp tam giác (tứ diện) ghép từ $$6$$ thanh gỗ ở các cạnh có bị xô nghiêng trong không gian $$3$$ chiều không?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Biết $$\triangle DEF = \triangle HIK$$, trong đó $$DE = 6\text{ cm}, EF = 8\text{ cm}, HK = 10\text{ cm}$$. Tính chu vi $$\triangle DEF$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$\triangle DEF = \triangle HIK$$ nên $$DF = HK = 10\text{ cm}$$.
Chu vi $$\triangle DEF$$: $$6 + 8 + 10 = 24\text{ cm}$$.

</details>

**Bài tập 2 (Thông hiểu).** Cho đoạn thẳng $$AB$$, lấy hai điểm $$M$$ và $$N$$ nằm về hai phía của $$AB$$ sao cho $$MA = MB$$ và $$NA = NB$$. Chứng minh $$\triangle AMN = \triangle BMN$$.

<details markdown="1">
<summary>Đáp án</summary>

Xét $$\triangle AMN$$ và $$\triangle BMN$$ có: $$MA = MB$$ (GT), $$NA = NB$$ (GT), $$MN$$ là cạnh chung.
Suy ra $$\triangle AMN = \triangle BMN$$ (c.c.c).

</details>

**Bài tập 3 (Vận dụng).** Tiếp nối Bài tập 2, chứng minh $$MN$$ là tia phân giác của $$\widehat{AMB}$$.

<details markdown="1">
<summary>Đáp án</summary>

Từ $$\triangle AMN = \triangle BMN$$ (c.c.c), suy ra $$\widehat{AMN} = \widehat{BMN}$$ (hai góc tương ứng).
Vì $$M, N$$ thuộc đường thẳng cắt $$AB$$ (hay tia $$MN$$ nằm giữa hai cạnh $$MA, MB$$ của góc $$\widehat{AMB}$$) nên $$MN$$ là tia phân giác của $$\widehat{AMB}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Hai tam giác bằng nhau:** các cạnh tương ứng bằng nhau và các góc tương ứng bằng nhau; luôn viết tên hai tam giác theo **đúng thứ tự đỉnh tương ứng**.
- **Trường hợp c.c.c:** đủ $$3$$ cặp cạnh tương ứng bằng nhau $$\implies$$ hai tam giác bằng nhau $$\implies$$ suy ra các góc tương ứng bằng nhau.
</div>
