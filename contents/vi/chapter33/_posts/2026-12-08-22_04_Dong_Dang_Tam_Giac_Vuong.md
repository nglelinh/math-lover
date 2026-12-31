---
layout: post
title: "Các trường hợp đồng dạng của tam giác vuông"
chapter: '33'
order: 4
lang: vi
categories:
- chapter33
lesson_type: required
excerpt: "Ba trường hợp đồng dạng của hai tam giác vuông (một góc nhọn, hai cạnh góc vuông, cạnh huyền - cạnh góc vuông) và hệ thức đường cao."
---

Tam giác vuông đã có sẵn một góc $$90^\circ$$, nên việc chứng minh hai tam giác vuông đồng dạng gọn nhẹ hơn nhiều so với tam giác thường: chỉ cần thêm **một cặp góc nhọn bằng nhau** là đủ! Đặc biệt, khi kẻ đường cao ứng với cạnh huyền của một tam giác vuông, ta tạo ra bộ ba tam giác vuông đồng dạng với nhau — nguồn gốc của những hệ thức tính độ dài cực kì tiện lợi.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết và chứng minh hai tam giác vuông đồng dạng theo $$3$$ trường hợp (một góc nhọn, hai cạnh góc vuông tỉ lệ, cạnh huyền – cạnh góc vuông tỉ lệ);
- chứng minh hệ thức đường cao và hình chiếu trong tam giác vuông ($$AH^2 = HB \cdot HC$$, $$AB^2 = BH \cdot BC$$);
- vận dụng đồng dạng tam giác vuông để giải quyết các bài toán tính độ dài và đo đạc gián tiếp.

</div>

## Bài toán mở đầu

Một kĩ sư muốn đo chiều cao của một cột ăng-ten trên sân trường mà không thể trèo lên đỉnh. Anh đặt một chiếc gương phẳng nằm ngang trên mặt sân rồi bước lùi lại cho đến khi nhìn thấy đúng đỉnh cột ăng-ten phản chiếu trong gương. Theo định luật phản xạ ánh sáng, góc tới bằng góc phản xạ, nên tia sáng đi từ đỉnh cột tới gương và từ gương tới mắt người tạo với mặt đất hai góc nhọn bằng nhau.

**Câu hỏi:** Chỉ cần đo chiều cao tầm mắt của người quan sát, khoảng cách từ chân người đến gương và từ gương đến chân cột ăng-ten, vì sao người kĩ sư tính ngay được chiều cao của cột?

## Trực giác và Khám phá

Vì sao tam giác vuông lại có những dấu hiệu đồng dạng riêng ngắn gọn hơn?

Thứ nhất, mọi tam giác vuông đều đã có sẵn một góc $$90^\circ$$. Do đó nếu chỉ cần thêm **một cặp góc nhọn bằng nhau** nữa, hai tam giác vuông đã có đủ $$2$$ cặp góc bằng nhau nên đồng dạng theo trường hợp **g.g**.

Thứ hai, nếu hai cặp cạnh góc vuông tỉ lệ, góc xen giữa chúng đều là $$90^\circ$$, nên hai tam giác vuông đồng dạng ngay theo trường hợp **c.g.c**.

Thứ ba, điều gì xảy ra nếu biết **cạnh huyền và một cạnh góc vuông** tỉ lệ theo tỉ số $$k$$? Nhìn bề ngoài, góc $$90^\circ$$ không xen giữa hai cạnh này! Nhưng nhờ **định lí Pythagore**, khi cạnh huyền và một cạnh góc vuông đều nhân với $$k$$, cạnh góc vuông thứ hai cũng tự động nhân với $$k$$:

$$\sqrt{(kc)^2 - (ka)^2} = k\sqrt{c^2 - a^2} = kb.$$

Nhờ vậy cả ba cặp cạnh đều tỉ lệ theo $$k$$ và hai tam giác vuông đồng dạng theo **c.c.c**!

Một cấu hình kinh điển xuất hiện xuyên suốt trong hình học là tam giác vuông $$ABC$$ ($$\widehat{A} = 90^\circ$$) có đường cao $$AH$$ hạ xuống cạnh huyền $$BC$$. Đường cao $$AH$$ chia tam giác vuông lớn thành hai tam giác vuông nhỏ $$\triangle HBA$$ và $$\triangle HAC$$ đều đồng dạng với $$\triangle ABC$$ và đồng dạng với nhau, vì các góc nhọn của chúng đôi một bằng nhau hoặc cùng phụ với nhau.

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Ba trường hợp đồng dạng của hai tam giác vuông).** Hai tam giác vuông $$\triangle A'B'C'$$ ($$\widehat{A'} = 90^\circ$$) và $$\triangle ABC$$ ($$\widehat{A} = 90^\circ$$) đồng dạng với nhau nếu thỏa mãn **một trong ba** điều kiện sau:
1. **Một góc nhọn:** Một góc nhọn của tam giác vuông này bằng một góc nhọn của tam giác vuông kia ($$\widehat{B'} = \widehat{B}$$ hoặc $$\widehat{C'} = \widehat{C}$$).
2. **Hai cạnh góc vuông:** Hai cạnh góc vuông của tam giác vuông này tỉ lệ với hai cạnh góc vuông của tam giác vuông kia:

$$\dfrac{A'B'}{AB} = \dfrac{A'C'}{AC}.$$

3. **Cạnh huyền – cạnh góc vuông:** Cạnh huyền và một cạnh góc vuông của tam giác vuông này tỉ lệ với cạnh huyền và một cạnh góc vuông của tam giác vuông kia:

$$\dfrac{B'C'}{BC} = \dfrac{A'B'}{AB}.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh trường hợp cạnh huyền – cạnh góc vuông.** Giả sử $$\dfrac{B'C'}{BC} = \dfrac{A'B'}{AB} = k > 0$$, suy ra $$B'C' = k \cdot BC$$ và $$A'B' = k \cdot AB$$.
Áp dụng định lí Pythagore cho hai tam giác vuông:

$$(A'C')^2 = (B'C')^2 - (A'B')^2 = k^2 \left(BC^2 - AB^2\right) = k^2 \cdot AC^2 \implies A'C' = k \cdot AC.$$

Do đó $$\dfrac{A'C'}{AC} = k = \dfrac{A'B'}{AB} = \dfrac{B'C'}{BC}$$, suy ra $$\triangle A'B'C' \backsim \triangle ABC$$ (c.c.c).
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Hệ thức đường cao và hình chiếu trong tam giác vuông).** Cho $$\triangle ABC$$ vuông tại $$A$$, đường cao $$AH$$ ($$H \in BC$$). Khi đó $$\triangle HBA \backsim \triangle ABC$$, $$\triangle HAC \backsim \triangle ABC$$, $$\triangle HBA \backsim \triangle HAC$$, và ta có các hệ thức:

$$AB^2 = BH \cdot BC, \qquad AC^2 = CH \cdot BC, \qquad AH^2 = HB \cdot HC, \qquad AB \cdot AC = AH \cdot BC.$$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter33/22_04_he_thuc_duong_cao.svg' | relative_url }}" alt="Hệ thức đường cao trong tam giác vuông" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Viết sai thứ tự đỉnh khi ghép hai tam giác vuông nhỏ:** Khi $$\triangle ABC$$ vuông tại $$A$$ có đường cao $$AH$$, góc nhọn $$\widehat{B}$$ của $$\triangle HBA$$ phụ với $$\widehat{BAH}$$, còn $$\widehat{C}$$ cũng phụ với $$\widehat{B}$$, nên $$\widehat{B} = \widehat{HAC}$$ và $$\widehat{BAH} = \widehat{C}$$. Vì vậy phải viết đúng là $$\triangle HBA \backsim \triangle HAC$$ (tuyệt đối không viết nhầm thành $$\triangle HBA \backsim \triangle HCA$$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Chứng minh hệ thức đường cao trong tam giác vuông).** Cho $$\triangle ABC$$ vuông tại $$A$$, đường cao $$AH$$ ($$H \in BC$$). Chứng minh:
a) $$\triangle HBA \backsim \triangle ABC \implies AB^2 = BH \cdot BC$$;
b) $$\triangle HBA \backsim \triangle HAC \implies AH^2 = HB \cdot HC$$.

**Lời giải.**
a) Hai tam giác vuông $$\triangle HBA$$ ($$\widehat{H} = 90^\circ$$) và $$\triangle ABC$$ ($$\widehat{A} = 90^\circ$$) có chung góc nhọn $$\widehat{B}$$ nên $$\triangle HBA \backsim \triangle ABC$$ (trường hợp một góc nhọn).
Suy ra $$\dfrac{HB}{AB} = \dfrac{AB}{BC} \implies AB^2 = BH \cdot BC$$.

b) Ta có $$\widehat{BAH} = \widehat{C}$$ (vì cùng phụ với $$\widehat{B}$$). Hai tam giác vuông $$\triangle HBA$$ ($$\widehat{H} = 90^\circ$$) và $$\triangle HAC$$ ($$\widehat{H} = 90^\circ$$) có $$\widehat{BAH} = \widehat{C}$$ nên $$\triangle HBA \backsim \triangle HAC$$ (trường hợp một góc nhọn).
Suy ra $$\dfrac{HB}{HA} = \dfrac{HA}{HC} \implies AH^2 = HB \cdot HC$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Trường hợp cạnh huyền – cạnh góc vuông).** Cho $$\triangle ABC$$ vuông tại $$A$$ biết $$AB = 6\text{ cm}, BC = 10\text{ cm}$$ và $$\triangle DEF$$ vuông tại $$D$$ biết $$DE = 9\text{ cm}, EF = 15\text{ cm}$$. Chứng minh $$\triangle ABC \backsim \triangle DEF$$ và tính độ dài $$DF$$.

**Lời giải.**
Xét hai tam giác vuông $$\triangle ABC$$ ($$\widehat{A} = 90^\circ$$) và $$\triangle DEF$$ ($$\widehat{D} = 90^\circ$$), ta có tỉ số cạnh huyền và một cạnh góc vuông:

$$\dfrac{BC}{EF} = \dfrac{10}{15} = \dfrac{2}{3}, \qquad \dfrac{AB}{DE} = \dfrac{6}{9} = \dfrac{2}{3}.$$

Suy ra $$\triangle ABC \backsim \triangle DEF$$ (cạnh huyền – cạnh góc vuông) với tỉ số $$k = \dfrac{2}{3}$$.
Tính $$AC$$ theo định lí Pythagore: $$AC = \sqrt{10^2 - 6^2} = \sqrt{64} = 8\text{ cm}$$.
Do đó $$\dfrac{AC}{DF} = \dfrac{2}{3} \implies DF = \dfrac{3}{2} \cdot 8 = 12\text{ cm}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính toàn bộ các yếu tố của tam giác vuông).** Cho $$\triangle ABC$$ vuông tại $$A$$, đường cao $$AH$$. Biết $$BH = 9\text{ cm}$$ và $$CH = 16\text{ cm}$$. Tính $$BC, AH, AB, AC$$ và diện tích $$\triangle ABC$$.

**Lời giải.**
- Cạnh huyền: $$BC = BH + CH = 9 + 16 = 25\text{ cm}$$.
- Đường cao: $$AH^2 = BH \cdot CH = 9 \cdot 16 = 144 \implies AH = 12\text{ cm}$$.
- Hai cạnh góc vuông:

$$AB^2 = BH \cdot BC = 9 \cdot 25 = 225 \implies AB = 15\text{ cm},$$

$$AC^2 = CH \cdot BC = 16 \cdot 25 = 400 \implies AC = 20\text{ cm}.$$

- Diện tích: $$S_{\triangle ABC} = \dfrac{1}{2} \cdot AB \cdot AC = \dfrac{1}{2} \cdot 15 \cdot 20 = 150\text{ cm}^2$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Bài toán gương phẳng đo chiều cao).** Trong bài toán mở đầu, biết chiều cao từ mặt đất đến mắt người là $$1{,}6\text{ m}$$, khoảng cách từ chân người đến gương là $$2\text{ m}$$, và khoảng cách từ gương đến chân cột ăng-ten là $$10\text{ m}$$. Tính chiều cao của cột ăng-ten.

**Lời giải.**
Gọi $$h$$ là chiều cao cột ăng-ten. Hai tam giác vuông tạo bởi (người – khoảng cách đến gương) và (cột ăng-ten – khoảng cách đến gương) có hai góc nhọn tại mặt gương bằng nhau (góc tới bằng góc phản xạ), nên đồng dạng với nhau theo trường hợp một góc nhọn.
Do đó:

$$\dfrac{h}{1{,}6} = \dfrac{10}{2} = 5 \implies h = 1{,}6 \cdot 5 = 8\text{ m}.$$
</div>

## Ứng dụng

- **Đo chiều cao không thể với tới:** Phương pháp dùng gương phẳng hoặc giác kế (dựa trên hai tam giác vuông có một góc nhọn bằng nhau) được dùng phổ biến trong trắc địa học và hoạt động thực hành ngoài trời để đo chiều cao cây xanh, cột điện, tòa nhà.
- **Thiết kế độ dốc mái nhà và ram dốc:** Khi tạo đường dốc cho xe lăn hoặc cầu thang, các bậc thang hay thanh chống đứng tạo thành một chuỗi các tam giác vuông đồng dạng (chung góc dốc), đảm bảo độ nghiêng đồng nhất trên toàn bộ chiều dài.
- **Quang học và kính ngắm:** Hai tam giác vuông đồng dạng giúp xác định chính xác vùng quan sát (trường nhìn) của camera an ninh hay đèn pha ô tô theo khoảng cách chiếu sáng.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa đường cao trong tam giác vuông tạo các tam giác đồng dạng]({{ site.baseurl }}/public/images/chapter33/ex_22_04_right_altitude.svg)

Cho $$\triangle ABC$$ vuông tại $$A$$, đường cao $$AH$$. Biết $$AB = 12\text{ cm}$$ và $$BC = 20\text{ cm}$$. Tính độ dài các đoạn thẳng $$AC, AH, BH, CH$$.

<details markdown="1">
<summary>Đáp án</summary>

- Định lí Pythagore: $$AC = \sqrt{20^2 - 12^2} = \sqrt{400 - 144} = \sqrt{256} = 16\text{ cm}$$.
- Dùng $$AB \cdot AC = AH \cdot BC \implies AH = \dfrac{12 \cdot 16}{20} = 9{,}6\text{ cm}$$.
- Dùng $$AB^2 = BH \cdot BC \implies BH = \dfrac{144}{20} = 7{,}2\text{ cm}$$.
- Suy ra $$CH = BC - BH = 20 - 7{,}2 = 12{,}8\text{ cm}$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa trường hợp đồng dạng cạnh huyền - cạnh góc vuông]({{ site.baseurl }}/public/images/chapter33/ex_22_04_right_sim_hl.svg)

Hai tam giác vuông $$\triangle ABC$$ ($$\widehat{A} = 90^\circ$$) và $$\triangle DEF$$ ($$\widehat{D} = 90^\circ$$) có $$AB = 5\text{ cm}$$, $$AC = 12\text{ cm}$$, $$DE = 10\text{ cm}$$, $$EF = 26\text{ cm}$$. Hai tam giác vuông này có đồng dạng không? Nếu có, hãy chỉ ra theo trường hợp nào và tính tỉ số đồng dạng của $$\triangle DEF$$ đối với $$\triangle ABC$$.

<details markdown="1">
<summary>Đáp án</summary>

Tính cạnh huyền $$BC = \sqrt{5^2 + 12^2} = 13\text{ cm}$$.
Xét $$\triangle DEF$$ và $$\triangle ABC$$ có $$\dfrac{EF}{BC} = \dfrac{26}{13} = 2$$ và $$\dfrac{DE}{AB} = \dfrac{10}{5} = 2$$.
Vậy $$\triangle DEF \backsim \triangle ABC$$ theo trường hợp **cạnh huyền – cạnh góc vuông** với tỉ số đồng dạng $$k = 2$$.

</details>

### Bậc 3: Phân tích và Chứng minh

Cho hình chữ nhật $$ABCD$$ có $$AB = 8\text{ cm}$$, $$BC = 6\text{ cm}$$. Kẻ $$BH \perp AC$$ ($$H \in AC$$).
1. Chứng minh $$\triangle AHB \backsim \triangle BCD$$.
2. Tính độ dài đoạn thẳng $$BH$$ và $$AH$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Vì $$ABCD$$ là hình chữ nhật nên $$\triangle ABC = \triangle DCB$$ ($$AB = DC$$, $$\widehat{ABC} = \widehat{DCB} = 90^\circ$$, $$BC$$ chung), suy ra $$\widehat{BAC} = \widehat{CDB}$$, tức là $$\widehat{BAH} = \widehat{BDC}$$.
   Xét $$\triangle AHB$$ ($$\widehat{H} = 90^\circ$$) và $$\triangle BCD$$ ($$\widehat{C} = 90^\circ$$) có $$\widehat{BAH} = \widehat{BDC}$$, nên $$\triangle AHB \backsim \triangle BCD$$ (trường hợp một góc nhọn).
2. Theo định lí Pythagore trong $$\triangle ABC$$: $$AC = \sqrt{8^2 + 6^2} = 10\text{ cm}$$ (và $$BD = 10\text{ cm}$$).
   Từ $$\triangle AHB \backsim \triangle BCD \implies \dfrac{BH}{BC} = \dfrac{AB}{BD} \implies BH = \dfrac{8 \cdot 6}{10} = 4{,}8\text{ cm}$$,
   và $$\dfrac{AH}{CD} = \dfrac{AB}{BD} \implies AH = \dfrac{8 \cdot 8}{10} = 6{,}4\text{ cm}$$ (hoặc $$AB^2 = AH \cdot AC \implies AH = \dfrac{64}{10} = 6{,}4\text{ cm}$$).

</details>

### Bậc 4: So sánh và Tư duy phản biện

Hãy phát biểu lại cả $$3$$ trường hợp bằng nhau của tam giác vuông đã học ở lớp 7 (hai cạnh góc vuông; cạnh góc vuông – góc nhọn kề; cạnh huyền – góc nhọn; cạnh huyền – cạnh góc vuông) và đối chiếu với $$3$$ trường hợp đồng dạng của tam giác vuông ở lớp 8. Tại sao trường hợp "cạnh góc vuông – góc nhọn" ở lớp 7 lại tách thành chỉ còn "một góc nhọn" ở lớp 8?

<details markdown="1">
<summary>Đáp án</summary>

Ở lớp 7, để hai tam giác vuông **bằng nhau**, ngoài các góc bằng nhau ta bắt buộc phải có thêm **ít nhất một cặp cạnh bằng nhau** để khóa kích thước (nên có trường hợp cạnh góc vuông – góc nhọn, hoặc cạnh huyền – góc nhọn).
Sang lớp 8, hai tam giác vuông **đồng dạng** không cần cùng kích thước, nên điều kiện cạnh đi kèm góc nhọn bị lược bỏ: chỉ cần $$1$$ cặp góc nhọn bằng nhau là đủ đồng dạng! Tương ứng, hai trường hợp còn lại thay dấu "=" của cạnh bằng dấu tỉ lệ: hai cạnh góc vuông tỉ lệ, và cạnh huyền – cạnh góc vuông tỉ lệ.

</details>

### Bậc 5: Khám phá mở rộng

1. Từ hai hệ thức $$AB^2 = BH \cdot BC$$ và $$AC^2 = CH \cdot BC$$ trong Định lí 2, hãy cộng vế theo vế hai đẳng thức đó. Em thu được định lí nổi tiếng nào? (Đây chính là một cách chứng minh khác của định lí Pythagore dựa trên tam giác đồng dạng!)
2. Cho $$\triangle ABC$$ vuông tại $$A$$, đường cao $$AH$$. Biết tỉ số diện tích $$\dfrac{S_{\triangle HBA}}{S_{\triangle HAC}} = \dfrac{1}{4}$$. Tính tỉ số $$\dfrac{HB}{HC}$$ và tỉ số $$\dfrac{AB}{AC}$$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Hai tam giác vuông có hai cạnh góc vuông lần lượt là $$(3; 4)$$ và $$(9; 12)$$ có đồng dạng với nhau không?

<details markdown="1">
<summary>Đáp án</summary>

Có, vì $$\dfrac{9}{3} = \dfrac{12}{4} = 3$$ (hai cạnh góc vuông tỉ lệ).

</details>

**Bài tập 2 (Thông hiểu).** Cho $$\triangle ABC$$ vuông tại $$A$$, đường cao $$AH$$. Biết $$HB = 4\text{ cm}, HC = 9\text{ cm}$$. Tính đường cao $$AH$$.

<details markdown="1">
<summary>Đáp án</summary>

Áp dụng kết quả Ví dụ 1: $$AH^2 = HB \cdot HC = 4 \cdot 9 = 36 \implies AH = 6\text{ cm}$$.

</details>

**Bài tập 3 (Vận dụng).** Cho $$\triangle ABC$$ vuông tại $$A$$ có $$AB = 6\text{ cm}, AC = 8\text{ cm}$$, đường cao $$AH$$. Tính độ dài $$BC, AH, BH$$.

<details markdown="1">
<summary>Đáp án</summary>

- Định lí Pythagore: $$BC = \sqrt{6^2 + 8^2} = 10\text{ cm}$$.
- Tính $$AH$$ qua diện tích: $$AH \cdot BC = AB \cdot AC \implies AH = \dfrac{6 \cdot 8}{10} = 4{,}8\text{ cm}$$.
- Dùng $$AB^2 = BH \cdot BC \implies BH = \dfrac{36}{10} = 3{,}6\text{ cm}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Hai tam giác vuông đồng dạng nếu có: **1 cặp góc nhọn bằng nhau**, hoặc **hai cạnh góc vuông tỉ lệ**, hoặc **cạnh huyền và một cạnh góc vuông tỉ lệ**.
- Trong tam giác vuông $$ABC$$ ($$\widehat{A} = 90^\circ$$) có đường cao $$AH$$: $$\triangle HBA \backsim \triangle HAC \backsim \triangle ABC$$ và các hệ thức:

$$AH^2 = HB \cdot HC, \qquad AB^2 = BH \cdot BC, \qquad AC^2 = CH \cdot BC, \qquad AB \cdot AC = AH \cdot BC.$$
</div>
