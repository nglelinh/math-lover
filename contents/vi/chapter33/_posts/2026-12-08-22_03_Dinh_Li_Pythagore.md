---
layout: post
title: "Định lí Pythagore"
chapter: '33'
order: 3
lang: vi
categories:
- chapter33
lesson_type: required
excerpt: "Phát biểu và chứng minh định lí Pythagore thuận – đảo qua ghép hình diện tích và ứng dụng đo đạc."
---

Một chiếc thang dài $$5\text{ m}$$ đặt dựa vào tường sao cho chân thang cách chân tường $$3\text{ m}$$. Đầu thang chạm tường ở độ cao bao nhiêu mét? Bài toán đo đạc quen thuộc này dẫn thẳng tới một trong những kết quả nổi tiếng và hữu ích nhất của toàn bộ hình học: **định lí Pythagore**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- giải thích được định lí Pythagore bằng cách ghép hình và tính diện tích;
- tính độ dài một cạnh của tam giác vuông khi biết hai cạnh còn lại;
- vận dụng định lí Pythagore đảo để nhận biết tam giác vuông và giải các bài toán thực tế.

</div>

## Bài toán mở đầu

Hằng năm, sau mỗi mùa nước lũ sông Nile rút đi, ranh giới các thửa ruộng ở Ai Cập cổ đại đều bị xóa nhòa. Những người thợ đo đạc cổ đại (gọi là *harpedonaptae* — "người căng dây") phải chia lại ruộng đất với các góc vuông $$90^\circ$$ chuẩn xác dù trong tay không có thước êke hiện đại. Họ sử dụng một sợi dây dài có thắt $$12$$ nút chia sợi dây thành $$12$$ đoạn bằng nhau, rồi đóng $$3$$ chiếc cọc để căng sợi dây thành một hình tam giác có độ dài ba cạnh lần lượt là $$3$$, $$4$$ và $$5$$ đơn vị.

**Câu hỏi:** Tại sao một tam giác có ba cạnh $$3$$, $$4$$ và $$5$$ đơn vị lại tự động tạo ra một góc vuông $$90^\circ$$, và mối liên hệ nào giữa ba con số $$3, 4, 5$$ đã đảm bảo điều đó?

## Trực giác và Khám phá

Để hiểu vì sao bình phương cạnh huyền $$c^2$$ lại đúng bằng $$a^2 + b^2$$, hãy thực hiện một thí nghiệm cắt ghép diện tích cực kì trực quan.

Lấy bốn tam giác vuông giống hệt nhau, mỗi tam giác có hai cạnh góc vuông $$a$$, $$b$$ và cạnh huyền $$c$$. Xếp cả bốn tam giác vào bốn góc của một hình vuông lớn cạnh $$a + b$$. Phần khoảng trống ở giữa là một tứ giác có bốn cạnh đều bằng $$c$$. Nhờ tổng hai góc nhọn của tam giác vuông bằng $$90^\circ$$, mỗi góc của tứ giác ở giữa bằng $$180^\circ - 90^\circ = 90^\circ$$, nên phần trống ở giữa chính là một **hình vuông diện tích $$c^2$$**.

Bây giờ, giữ nguyên hình vuông lớn cạnh $$a + b$$, ta trượt bốn tam giác vuông đó lại thành hai hình chữ nhật kích thước $$a \times b$$. Tổng diện tích của bốn tam giác không đổi, diện tích hình vuông lớn không đổi, nên phần khoảng trống còn lại (lúc này tách thành hai hình vuông cạnh $$a$$ và cạnh $$b$$) phải có diện tích đúng bằng $$c^2$$. Vậy $$c^2 = a^2 + b^2$$!

Kéo thanh trượt **Trượt ghép hình** từ $$0\%$$ sang $$100\%$$ trong mô phỏng dưới đây để quan sát phần diện tích màu vàng $$c^2$$ biến thành $$a^2 + b^2$$ mà không đổi tổng diện tích:

{% include interactive-frame.html path="interactives/chapter33/pythagoras-proof.html" title="Minh hoạ: Chứng minh định lí Pythagore bằng ghép hình" description="Điều chỉnh cạnh a, b và kéo thanh trượt ghép hình từ 0% đến 100%." height="450px" %}

Còn chiều ngược lại thì sao? Hãy hình dung hai thanh gỗ dài $$a$$ và $$b$$ nối với nhau bằng một bản lề. Khi góc giữa hai thanh gỗ mở rộng dần từ $$0^\circ$$ đến $$180^\circ$$, khoảng cách $$c$$ giữa hai đầu thanh gỗ tăng liên tục. Khi góc đúng bằng $$90^\circ$$, ta có $$c^2 = a^2 + b^2$$; nếu góc nhỏ hơn $$90^\circ$$ thì $$c$$ ngắn hơn, nếu góc lớn hơn $$90^\circ$$ thì $$c$$ dài hơn. Vì thế chỉ có duy nhất góc $$90^\circ$$ mới cho $$c^2 = a^2 + b^2$$ — đó chính là **định lí Pythagore đảo**.

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Định lí Pythagore).** Trong một tam giác vuông, bình phương độ dài của cạnh huyền bằng tổng các bình phương độ dài của hai cạnh góc vuông:

$$c^2 = a^2 + b^2$$

(trong đó $$c$$ là độ dài cạnh huyền, $$a$$ và $$b$$ là độ dài hai cạnh góc vuông).
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter33/22_03_pythagore.svg' | relative_url }}" alt="Định lí Pythagore" style="max-width:410px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-proof" markdown="1">
**Chứng minh (theo diện tích).** Xét hình vuông lớn cạnh $$a + b$$ có diện tích $$(a + b)^2$$. Khi đặt bốn tam giác vuông $$(a, b, c)$$ ở bốn góc, phần ở giữa là hình vuông cạnh $$c$$ có diện tích $$c^2$$. Tổng diện tích hình vuông lớn bằng tổng diện tích bốn tam giác vuông cộng với diện tích hình vuông ở giữa:

$$(a + b)^2 = c^2 + 4 \cdot \frac{1}{2}ab = c^2 + 2ab.$$

Mặt khác, khai triển hằng đẳng thức ta có $$(a + b)^2 = a^2 + 2ab + b^2$$. So sánh hai vế và rút gọn $$2ab$$, ta thu được $$c^2 = a^2 + b^2$$.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Định lí Pythagore đảo).** Nếu một tam giác có bình phương độ dài của một cạnh bằng tổng các bình phương độ dài của hai cạnh kia thì tam giác đó là **tam giác vuông** (vuông tại đỉnh đối diện với cạnh lớn nhất đó).
</div>

<div class="textbook-definition" markdown="1">
**Khái niệm (Bộ ba Pythagore).** Ba số nguyên dương $$(a, b, c)$$ thỏa mãn $$a^2 + b^2 = c^2$$ gọi là một **bộ ba Pythagore**. Một số bộ ba Pythagore cơ bản thường gặp là $$(3, 4, 5)$$, $$(5, 12, 13)$$, $$(8, 15, 17)$$, $$(7, 24, 25)$$ cùng các bội nguyên dương của chúng như $$(6, 8, 10)$$ hay $$(9, 12, 15)$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Nhầm cạnh huyền với cạnh góc vuông:** Khi tính một cạnh góc vuông (chẳng hạn $$b$$) từ cạnh huyền $$c$$ và cạnh góc vuông $$a$$, phải dùng phép **trừ** $$b^2 = c^2 - a^2$$, không được cộng $$c^2 + a^2$$. Luôn xác định đỉnh vuông để chỉ rõ cạnh nào là cạnh huyền trước khi thế số.
- **Quên lấy căn bậc hai:** Sau khi tính được $$c^2 = 100$$, nhớ lấy $$c = \sqrt{100} = 10$$ (do độ dài cạnh luôn dương).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Chiếc thang dựa tường).** Một chiếc thang dài $$5\text{ m}$$ đặt dựa vào tường sao cho chân thang cách chân tường $$3\text{ m}$$.
a) Tính độ cao của đầu thang trên tường.
b) Nếu chân thang bị trượt ra xa tường thêm $$1\text{ m}$$ thì đầu thang tụt xuống bao nhiêu mét?

**Lời giải.**
a) Chiếc thang là cạnh huyền $$c = 5\text{ m}$$, khoảng cách chân thang tới tường là $$a = 3\text{ m}$$. Độ cao $$b$$ của đầu thang thỏa mãn:

$$b^2 = c^2 - a^2 = 5^2 - 3^2 = 25 - 9 = 16 \implies b = \sqrt{16} = 4\text{ m}.$$

b) Khi chân thang trượt ra xa thêm $$1\text{ m}$$, khoảng cách mới là $$a' = 3 + 1 = 4\text{ m}$$, chiều dài thang vẫn là $$c = 5\text{ m}$$. Độ cao mới $$b'$$ thỏa mãn:

$$(b')^2 = 5^2 - 4^2 = 25 - 16 = 9 \implies b' = 3\text{ m}.$$

Vậy đầu thang tụt xuống $$4 - 3 = 1\text{ m}$$.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter33/22_03_vd1_thang_dua_tuong.svg' | relative_url }}" alt="Chiếc thang dài 5m dựa tường" style="max-width:380px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Đường cao và diện tích tam giác cân).** Cho $$\triangle ABC$$ cân tại $$A$$ có $$AB = AC = 13\text{ cm}$$ và $$BC = 10\text{ cm}$$. Kẻ đường cao $$AH$$ ($$H \in BC$$). Tính độ dài $$AH$$ và diện tích $$\triangle ABC$$.

**Lời giải.**
Vì $$\triangle ABC$$ cân tại $$A$$ nên đường cao $$AH$$ đồng thời là đường trung tuyến, suy ra $$HB = HC = \dfrac{BC}{2} = 5\text{ cm}$$.
Áp dụng định lí Pythagore cho $$\triangle AHB$$ vuông tại $$H$$:

$$AH^2 = AB^2 - HB^2 = 13^2 - 5^2 = 169 - 25 = 144 \implies AH = 12\text{ cm}.$$

Diện tích $$\triangle ABC$$ là:

$$S_{\triangle ABC} = \frac{1}{2} \cdot BC \cdot AH = \frac{1}{2} \cdot 10 \cdot 12 = 60\text{ cm}^2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Kiểm tra tam giác vuông bằng định lí Pythagore đảo).** Kiểm tra xem các tam giác có độ dài ba cạnh sau đây có phải là tam giác vuông không:
a) $$(5\text{ cm}; 12\text{ cm}; 13\text{ cm})$$;
b) $$(6\text{ cm}; 8\text{ cm}; 9\text{ cm})$$.

**Lời giải.**
a) Cạnh lớn nhất là $$13\text{ cm}$$. Ta có $$5^2 + 12^2 = 25 + 144 = 169 = 13^2$$. Theo định lí Pythagore đảo, tam giác này **là tam giác vuông** (vuông tại đỉnh đối diện cạnh $$13\text{ cm}$$).
b) Cạnh lớn nhất là $$9\text{ cm}$$. Ta có $$6^2 + 8^2 = 36 + 64 = 100 \neq 81 = 9^2$$. Vậy tam giác này **không phải** là tam giác vuông.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Khoảng cách đường chim bay).** Một người đi bộ $$600\text{ m}$$ theo hướng Đông, sau đó rẽ vuông góc đi tiếp $$800\text{ m}$$ theo hướng Bắc. Tính khoảng cách đường chim bay từ điểm xuất phát đến điểm dừng.

**Lời giải.**
Hai hướng Đông và Bắc vuông góc với nhau, nên quãng đường đi tạo thành hai cạnh góc vuông dài $$600\text{ m}$$ và $$800\text{ m}$$. Khoảng cách thẳng $$d$$ là cạnh huyền:

$$d = \sqrt{600^2 + 800^2} = \sqrt{360\,000 + 640\,000} = \sqrt{1\,000\,000} = 1\,000\text{ m} = 1\text{ km}.$$
</div>

## Ứng dụng

Định lí Pythagore là một trong những công thức được dùng nhiều nhất trong đời sống và kĩ thuật:

- **Lấy góc vuông trong xây dựng:** Thợ xây thường đánh dấu trên hai cạnh góc tường các đoạn dài $$60\text{ cm}$$ và $$80\text{ cm}$$, rồi kiểm tra khoảng cách chéo nối hai điểm đánh dấu. Nếu đúng bằng $$100\text{ cm}$$ ($$60^2 + 80^2 = 100^2$$) thì góc tường đạt chuẩn $$90^\circ$$.
- **Kích thước màn hình thiết bị điện tử:** Thông số màn hình tivi, máy tính, điện thoại (như $$55\text{ inch}$$, $$14\text{ inch}$$) là độ dài **đường chéo** của hình chữ nhật màn hình, được tính trực tiếp từ chiều rộng và chiều cao bằng định lí Pythagore.
- **Định vị GPS và bản đồ số:** Để tính khoảng cách thẳng giữa hai điểm có tọa độ $$(x_1, y_1)$$ và $$(x_2, y_2)$$ trên mặt phẳng bản đồ, hệ thống dùng công thức $$d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$ — thực chất chính là định lí Pythagore!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa định lí Pythagore và các bộ ba Pythagore]({{ site.baseurl }}/public/images/chapter33/ex_22_03_pythagore_triples.svg)

Tính độ dài $$x$$ trong mỗi tam giác vuông sau:
1. Hai cạnh góc vuông dài $$8\text{ cm}$$ và $$15\text{ cm}$$, cạnh huyền dài $$x$$.
2. Cạnh huyền dài $$25\text{ cm}$$, một cạnh góc vuông dài $$7\text{ cm}$$, cạnh góc vuông còn lại dài $$x$$.

<details markdown="1">
<summary>Đáp án</summary>

1. $$x = \sqrt{8^2 + 15^2} = \sqrt{64 + 225} = \sqrt{289} = 17\text{ cm}$$.
2. $$x = \sqrt{25^2 - 7^2} = \sqrt{625 - 49} = \sqrt{576} = 24\text{ cm}$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa định lí Pythagore đảo nhận diện tam giác vuông]({{ site.baseurl }}/public/images/chapter33/ex_22_03_pythagore_converse.svg)

Một tam giác có độ dài ba cạnh lần lượt là $$10\text{ cm}$$, $$24\text{ cm}$$, $$26\text{ cm}$$.
1. Tam giác này có vuông không? Nếu có, vuông tại đỉnh đối diện cạnh nào?
2. Diện tích của tam giác này bằng bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

1. Ta có $$10^2 + 24^2 = 100 + 576 = 676 = 26^2$$. Theo định lí Pythagore đảo, tam giác này là tam giác vuông và vuông tại đỉnh đối diện với cạnh dài $$26\text{ cm}$$.
2. Hai cạnh góc vuông là $$10\text{ cm}$$ và $$24\text{ cm}$$, nên diện tích là $$S = \dfrac{1}{2} \cdot 10 \cdot 24 = 120\text{ cm}^2$$.

</details>

### Bậc 3: Phân tích và Chứng minh

Cho hình vuông $$ABCD$$ có cạnh bằng $$a$$. Chứng minh độ dài đường chéo $$AC$$ bằng $$a\sqrt{2}$$. Từ đó, hãy tính độ dài cạnh của một hình vuông có đường chéo dài $$10\text{ cm}$$ (làm tròn đến một chữ số thập phân).

<details markdown="1">
<summary>Đáp án</summary>

Xét $$\triangle ABC$$ vuông tại $$B$$ có $$AB = BC = a$$. Theo định lí Pythagore:

$$AC^2 = AB^2 + BC^2 = a^2 + a^2 = 2a^2 \implies AC = \sqrt{2a^2} = a\sqrt{2}.$$

Áp dụng với $$AC = 10\text{ cm}$$, ta có $$a\sqrt{2} = 10 \implies a = \dfrac{10}{\sqrt{2}} = 5\sqrt{2} \approx 7{,}1\text{ cm}$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Trong một tam giác tù $$\triangle ABC$$ (góc $$\widehat{A} > 90^\circ$$) có độ dài ba cạnh là $$a = BC$$, $$b = AC$$, $$c = AB$$. Hãy so sánh $$a^2$$ với $$b^2 + c^2$$ ($$a^2 > b^2 + c^2$$, $$a^2 = b^2 + c^2$$ hay $$a^2 < b^2 + c^2$$) và giải thích trực quan vì sao. Phát biểu sau đúng hay sai: *"Nếu một tam giác có ba cạnh là $$3k, 4k, 5k$$ với $$k > 0$$ bất kì thì tam giác đó luôn vuông"*?

<details markdown="1">
<summary>Đáp án</summary>

- Với $$\widehat{A} > 90^\circ$$, khi giữ nguyên độ dài $$b, c$$ và mở rộng góc $$A$$ lớn hơn $$90^\circ$$, cạnh đối diện $$a$$ dài hơn cạnh huyền của tam giác vuông tương ứng, nên $$a^2 > b^2 + c^2$$.
- Phát biểu trên **đúng**. Vì $$(3k)^2 + (4k)^2 = 9k^2 + 16k^2 = 25k^2 = (5k)^2$$ với mọi $$k > 0$$, nên theo định lí Pythagore đảo, tam giác đó luôn vuông.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu dựng trên ba cạnh của một tam giác vuông ba **nửa hình tròn** (với đường kính lần lượt là $$a, b, c$$), tổng diện tích hai nửa hình tròn trên hai cạnh góc vuông có bằng diện tích nửa hình tròn trên cạnh huyền không? Điều tương tự có đúng nếu thay nửa hình tròn bằng ba tam giác đều không?
2. Một con kiến bò trên bề mặt một chiếc hộp hình hộp chữ nhật kích thước $$3\text{ cm} \times 4\text{ cm} \times 5\text{ cm}$$ từ một đỉnh tới đỉnh đối diện xa nhất. Bằng cách trải phẳng hai mặt hộp kề nhau, em hãy tìm đường đi ngắn nhất cho con kiến.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính cạnh huyền của tam giác vuông có hai cạnh góc vuông dài $$6\text{ cm}$$ và $$8\text{ cm}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$c = \sqrt{6^2 + 8^2} = \sqrt{36 + 64} = \sqrt{100} = 10\text{ cm}.$$

</details>

**Bài tập 2 (Thông hiểu).** Tam giác có độ dài ba cạnh là $$7\text{ cm}$$, $$9\text{ cm}$$, $$12\text{ cm}$$ có phải tam giác vuông không?

<details markdown="1">
<summary>Đáp án</summary>

Không, vì $$7^2 + 9^2 = 49 + 81 = 130 \ne 144 = 12^2$$.

</details>

**Bài tập 3 (Vận dụng).** Một màn hình tivi hình chữ nhật có chiều rộng $$80\text{ cm}$$ và chiều cao $$60\text{ cm}$$. Tính độ dài đường chéo màn hình theo đơn vị inch (biết $$1\text{ inch} \approx 2{,}54\text{ cm}$$, làm tròn đến hàng đơn vị).

<details markdown="1">
<summary>Đáp án</summary>

Độ dài đường chéo theo $$\text{cm}$$ là $$\sqrt{80^2 + 60^2} = \sqrt{10\,000} = 100\text{ cm}$$.
Đổi sang inch: $$100 : 2{,}54 \approx 39{,}37 \approx 39\text{ inch}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Định lí Pythagore thuận:** Trong tam giác vuông có cạnh huyền $$c$$ và hai cạnh góc vuông $$a, b$$, ta luôn có $$c^2 = a^2 + b^2$$.
- **Định lí Pythagore đảo:** Nếu một tam giác có $$c^2 = a^2 + b^2$$ thì tam giác đó vuông tại đỉnh đối diện với cạnh $$c$$.
- Các bộ ba Pythagore hay gặp: $$(3, 4, 5)$$, $$(5, 12, 13)$$, $$(8, 15, 17)$$, $$(7, 24, 25)$$ và các bội của chúng.
</div>
