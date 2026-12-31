---
layout: post
title: "Hình chữ nhật, hình thoi và hình vuông"
chapter: '31'
order: 4
lang: vi
categories:
- chapter31
lesson_type: required
excerpt: "Mối quan hệ kế thừa từ hình bình hành sang hình chữ nhật, hình thoi và hình vuông cùng các dấu hiệu nhận biết."
---

Hình chữ nhật, hình thoi và hình vuông không phải là những hình tách rời nhau — cả ba đều là **hình bình hành được gắn thêm điều kiện đặc biệt** về góc vuông hoặc cạnh bằng nhau. Nhìn theo sơ đồ phả hệ này, mọi tính chất và dấu hiệu nhận biết trở nên mạch lạc và tự nhiên như một gia phả hình học.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững định nghĩa, tính chất và các dấu hiệu nhận biết **hình chữ nhật**, **hình thoi** và **hình vuông**;
- chứng minh và vận dụng tính chất **đường trung tuyến ứng với cạnh huyền** trong tam giác vuông ($$AM = \dfrac{1}{2}BC$$);
- nhận ra mối quan hệ bao hàm và chuyển hoá: hình bình hành $$\to$$ hình chữ nhật / hình thoi $$\to$$ hình vuông;
- tính độ dài đường chéo, cạnh, chu vi, diện tích và giải quyết các bài toán thực tế về đo đạc vuông góc.

</div>

## Bài toán mở đầu

Khi đóng một khung cửa gỗ hình chữ nhật có chiều rộng $$0{,}9\text{ m}$$ và chiều cao $$2\text{ m}$$, bác thợ mộc không chỉ dùng ê-ke nhỏ đặt vào một góc — vì thước ê-ke ngắn dễ bị sai lệch khi kéo dài ra cả cánh cửa $$2\text{ m}$$. Thay vào đó, bác kéo thước dây đo hai đường chéo của khung cửa: nếu hai đường chéo bằng nhau tăm tắp, bác yên tâm đóng cố định vì bốn góc chắc chắn đã vuông $$90^\circ$$.

Tại sao một khung cửa có các cạnh đối bằng nhau lại trở thành hình chữ nhật vuông vức chỉ nhờ kiểm tra hai đường chéo bằng nhau?

**Câu hỏi:** Khi thêm điều kiện vuông góc hay bằng nhau về cạnh vào hình bình hành, ta thu được những tứ giác đặc biệt nào và chúng kế thừa tính chất của nhau ra sao?

## Trực giác và Khám phá

Hãy hình dung một "cây phả hệ" bắt đầu từ **hình bình hành**:
- Nếu bạn giữ nguyên bốn cạnh không đổi độ dài và dựng thẳng các góc lên thành $$90^\circ$$, hình bình hành trở thành **hình chữ nhật**. Vì mọi tính chất của hình bình hành đều được giữ nguyên, hình chữ nhật có thêm nét đặc trưng mới: **hai đường chéo bằng nhau**.
- Nếu không ép góc vuông mà chỉ ép bốn cạnh bằng nhau, hình bình hành trở thành **hình thoi**. Lúc này hai đường chéo không còn bằng nhau nữa, nhưng bù lại chúng **vuông góc** với nhau và chia đôi các góc tại đỉnh.
- Nếu kết hợp cả hai điều kiện — vừa có góc vuông như hình chữ nhật, vừa có bốn cạnh bằng nhau như hình thoi — ta thu được hình hoàn hảo nhất: **hình vuông**.

Hãy bấm qua từng loại tứ giác trong minh hoạ dưới đây để quan sát sự thay đổi của các cạnh và hai đường chéo màu đỏ:

{% include interactive-frame.html path="interactives/chapter31/quadrilateral-explorer.html" title="Minh hoạ: Phân loại các loại tứ giác" description="So sánh trực quan tính chất cạnh và đường chéo của 5 tứ giác đặc biệt." height="310px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hình chữ nhật).** **Hình chữ nhật** là tứ giác có bốn góc vuông.

- Hình chữ nhật vừa là một hình bình hành, vừa là một hình thang cân nên có đầy đủ tính chất của cả hai hình đó; đặc biệt **hai đường chéo bằng nhau và cắt nhau tại trung điểm của mỗi đường**.
</div>

<div class="textbook-theorem" markdown="1">
**Dấu hiệu nhận biết hình chữ nhật.** Một hình là hình chữ nhật nếu thoả mãn một trong bốn dấu hiệu:

1. Tứ giác có $$3$$ góc vuông.
2. Hình thang cân có $$1$$ góc vuông.
3. Hình bình hành có $$1$$ góc vuông.
4. Hình bình hành có **hai đường chéo bằng nhau**.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Đường trung tuyến ứng với cạnh huyền của tam giác vuông).**

- **Chiều thuận:** Trong một **tam giác vuông**, đường trung tuyến ứng với cạnh huyền bằng **nửa cạnh huyền**.
- **Chiều đảo:** Nếu một tam giác có đường trung tuyến ứng với một cạnh bằng **nửa cạnh ấy** thì tam giác đó là **tam giác vuông**.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter31/20_04_trung_tuyen_huyen.svg' | relative_url }}" alt="Đường trung tuyến ứng với cạnh huyền" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-proof" markdown="1">
**Chứng minh (ý chính).** Cho $$\triangle ABC$$ vuông tại $$A$$, $$AM$$ là đường trung tuyến ($$M$$ là trung điểm $$BC$$). Lấy điểm $$D$$ đối xứng với $$A$$ qua $$M$$. Khi đó tứ giác $$ABDC$$ có hai đường chéo $$AD$$ và $$BC$$ cắt nhau tại trung điểm $$M$$ của mỗi đường nên là hình bình hành. Lại có $$\widehat{BAC} = 90^\circ$$ nên $$ABDC$$ là **hình chữ nhật**. Vì hai đường chéo hình chữ nhật bằng nhau nên $$AD = BC$$, suy ra $$AM = \dfrac{1}{2}AD = \dfrac{1}{2}BC$$.

Ngược lại, nếu $$AM = \dfrac{1}{2}BC$$ thì dựng $$D$$ tương tự sẽ được hình bình hành $$ABDC$$ có $$AD = BC$$, suy ra là hình chữ nhật, nên $$\widehat{BAC} = 90^\circ$$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Hình thoi và hình vuông).**

- **Hình thoi** là tứ giác có bốn cạnh bằng nhau. Trong hình thoi, hai đường chéo **vuông góc** với nhau và là **đường phân giác** của các góc của hình thoi.
- **Hình vuông** là tứ giác có bốn góc vuông và bốn cạnh bằng nhau (vừa là hình chữ nhật, vừa là hình thoi).
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter31/20_04_hcn_thoi_vuong.svg' | relative_url }}" alt="Hình chữ nhật, hình thoi và hình vuông" style="max-width:510px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Dấu hiệu nhận biết hình thoi và hình vuông.**

- **Hình thoi:** Tứ giác có $$4$$ cạnh bằng nhau; hoặc **hình bình hành** có $$2$$ cạnh kề bằng nhau, hoặc $$2$$ đường chéo vuông góc, hoặc $$1$$ đường chéo là đường phân giác của một góc.
- **Hình vuông:** **Hình chữ nhật** có $$2$$ cạnh kề bằng nhau, hoặc $$2$$ đường chéo vuông góc, hoặc $$1$$ đường chéo là đường phân giác của một góc; hoặc **hình thoi** có $$1$$ góc vuông, hoặc $$2$$ đường chéo bằng nhau.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Bảng đối chiếu nhanh 5 tứ giác đặc biệt:**

| Loại tứ giác | Cạnh đối | Góc | Hai đường chéo |
| :--- | :--- | :--- | :--- |
| Hình thang cân | $$1$$ cặp song song; $$2$$ cạnh bên bằng nhau | $$2$$ góc kề mỗi đáy bằng nhau | Bằng nhau |
| Hình bình hành | Song song và bằng nhau từng cặp | Các góc đối bằng nhau | Cắt nhau tại trung điểm mỗi đường |
| Hình chữ nhật | Song song và bằng nhau từng cặp | Bốn góc vuông ($$90^\circ$$) | Bằng nhau và cắt nhau tại trung điểm |
| Hình thoi | Song song; bốn cạnh bằng nhau | Các góc đối bằng nhau | Vuông góc tại trung điểm và là phân giác |
| Hình vuông | Song song; bốn cạnh bằng nhau | Bốn góc vuông ($$90^\circ$$) | Bằng nhau, vuông góc tại trung điểm, là phân giác |

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Những nhầm lẫn cần tránh!**

1. **Không quên bước "là hình bình hành":** Một tứ giác chỉ có $$2$$ đường chéo bằng nhau (hoặc chỉ có $$2$$ đường chéo vuông góc) **chưa đủ** để kết luận là hình chữ nhật (hoặc hình thoi). Đường chéo phải **cắt nhau tại trung điểm mỗi đường** nữa thì mới đúng!
2. **Đừng đảo lộn tính chất đường chéo:** Hình chữ nhật có hai đường chéo **bằng nhau** (không vuông góc nếu hai cạnh khác nhau); hình thoi có hai đường chéo **vuông góc** (không bằng nhau nếu góc không vuông). Chỉ có **hình vuông** mới có cả hai!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính cạnh huyền và đường trung tuyến).** Cho $$\triangle ABC$$ vuông tại $$A$$ có $$AB = 6\text{ cm}$$, $$AC = 8\text{ cm}$$. Gọi $$M$$ là trung điểm của cạnh huyền $$BC$$. Tính độ dài $$BC$$ và $$AM$$.

**Lời giải.**
- Áp dụng định lí Pythagore cho $$\triangle ABC$$ vuông tại $$A$$:
  $$BC = \sqrt{AB^2 + AC^2} = \sqrt{6^2 + 8^2} = \sqrt{36 + 64} = \sqrt{100} = 10\text{ cm}.$$
- Vì $$AM$$ là đường trung tuyến ứng với cạnh huyền $$BC$$ nên:
  $$AM = \frac{1}{2}BC = \frac{1}{2} \cdot 10 = 5\text{ cm}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính cạnh, chu vi và diện tích hình thoi).** Cho hình thoi $$ABCD$$ có hai đường chéo $$AC = 12\text{ cm}$$ và $$BD = 16\text{ cm}$$ cắt nhau tại $$O$$. Tính độ dài cạnh $$AB$$, chu vi và diện tích của hình thoi $$ABCD$$.

**Lời giải.**
- Trong hình thoi $$ABCD$$, hai đường chéo vuông góc với nhau tại trung điểm $$O$$ của mỗi đường, nên:
  $$OA = \frac{AC}{2} = \frac{12}{2} = 6\text{ cm}, \qquad OB = \frac{BD}{2} = \frac{16}{2} = 8\text{ cm}, \qquad \widehat{AOB} = 90^\circ.$$
- Áp dụng định lí Pythagore trong $$\triangle OAB$$ vuông tại $$O$$:
  $$AB = \sqrt{OA^2 + OB^2} = \sqrt{6^2 + 8^2} = 10\text{ cm}.$$
- Chu vi hình thoi là $$4 \cdot AB = 4 \cdot 10 = 40\text{ cm}$$.
- Diện tích hình thoi bằng nửa tích hai đường chéo:
  $$S_{ABCD} = \frac{1}{2} \cdot AC \cdot BD = \frac{1}{2} \cdot 12 \cdot 16 = 96\text{ cm}^2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chứng minh hình vuông từ tam giác vuông cân).** Cho $$\triangle ABC$$ vuông cân tại $$A$$ ($$AB = AC$$). Gọi $$M$$ là trung điểm của $$BC$$; kẻ $$MD \perp AB$$ ($$D \in AB$$) và $$ME \perp AC$$ ($$E \in AC$$). Chứng minh tứ giác $$ADME$$ là hình vuông.

**Lời giải.**
- Tứ giác $$ADME$$ có $$\widehat{DAE} = \widehat{MDA} = \widehat{MEA} = 90^\circ$$ (có $$3$$ góc vuông) nên $$ADME$$ là **hình chữ nhật**.
- Vì $$\triangle ABC$$ vuông cân tại $$A$$ và $$AM$$ là đường trung tuyến ứng với cạnh đáy $$BC$$, nên $$AM$$ đồng thời là đường phân giác của $$\widehat{BAC}$$.
- Hình chữ nhật $$ADME$$ có đường chéo $$AM$$ là đường phân giác của góc $$\widehat{DAE}$$ nên $$ADME$$ là **hình vuông**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Độ dài đường chéo hình vuông).** Một viên gạch men lát nền hình vuông có cạnh $$a = 60\text{ cm}$$. Tính độ dài đường chéo của viên gạch (làm tròn đến hàng phần mười) và cho biết hai đường chéo chia viên gạch thành bốn tam giác loại gì.

**Lời giải.**
- Độ dài đường chéo $$d$$ của hình vuông cạnh $$60\text{ cm}$$ là cạnh huyền của tam giác vuông cân có hai cạnh góc vuông bằng $$60\text{ cm}$$:
  $$d = \sqrt{60^2 + 60^2} = \sqrt{2 \cdot 60^2} = 60\sqrt{2} \approx 84{,}9\text{ cm}.$$
- Vì hai đường chéo hình vuông bằng nhau, vuông góc và cắt nhau tại trung điểm $$O$$ của mỗi đường ($$OA = OB = OC = OD$$ và $$\widehat{AOB} = 90^\circ$$), nên chúng chia viên gạch thành **$$4$$ tam giác vuông cân bằng nhau**.
</div>

## Ứng dụng

- **Kiểm tra độ vuông góc trong xây dựng và mộc:** Như ở bài toán mở đầu, thợ mộc ghép khung cửa đối xứng (hai cạnh đối bằng nhau $$\implies$$ hình bình hành) rồi đo hai đường chéo: nếu $$AC = BD$$ thì khung cửa chắc chắn là hình chữ nhật vuông góc chuẩn $$90^\circ$$.
- **Kích nâng ô tô hình thoi (Con đội cắt kéo):** Con đội cơ học đặt dưới gầm xe là một hình thoi có trục ren vặn nằm dọc theo đường chéo ngang. Khi bạn quay tay vặn để rút ngắn đường chéo ngang, bốn cạnh vẫn giữ nguyên độ dài nên đường chéo thẳng đứng tự động vươn dài ra và nâng gầm xe lên thẳng tắp theo phương vuông góc.
- **Chuẩn hoá màn hình và gạch lát:** Màn hình tivi, điện thoại (được đo theo độ dài đường chéo inch) là các hình chữ nhật; còn gạch lát nền, bàn cờ vua hay khung ảnh vuông tận dụng tính chất đối xứng hoàn hảo cả ngang, dọc và chéo của hình vuông.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa hình chữ nhật 9x12 cm và hai đường chéo bằng nhau]({{ site.baseurl }}/public/images/chapter31/ex_20_04_rect_diag.svg)

Cho hình chữ nhật $$ABCD$$ có $$AB = 9\text{ cm}$$, $$BC = 12\text{ cm}$$, hai đường chéo cắt nhau tại $$O$$. Tính độ dài đường chéo $$AC$$ và khoảng cách từ $$O$$ đến bốn đỉnh của hình chữ nhật.

<details markdown="1">
<summary>Đáp án</summary>

- Áp dụng định lí Pythagore cho $$\triangle ABC$$ vuông tại $$B$$:
  $$AC = \sqrt{AB^2 + BC^2} = \sqrt{9^2 + 12^2} = \sqrt{81 + 144} = \sqrt{225} = 15\text{ cm}.$$
- Trong hình chữ nhật, hai đường chéo bằng nhau và cắt nhau tại trung điểm của mỗi đường nên:
  $$OA = OB = OC = OD = \frac{AC}{2} = \frac{15}{2} = 7{,}5\text{ cm}.$$

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa sơ đồ Venn quan hệ giữa hình bình hành, chữ nhật, thoi, vuông]({{ site.baseurl }}/public/images/chapter31/ex_20_04_quad_hierarchy.svg)

Giải thích vì sao mọi **hình vuông** đều là hình thoi và đều là hình chữ nhật, nhưng một hình thoi chưa chắc là hình chữ nhật. Cần thêm điều kiện gì để một hình chữ nhật trở thành hình vuông?

<details markdown="1">
<summary>Đáp án</summary>

- Hình vuông có bốn góc vuông (thoả mãn định nghĩa hình chữ nhật) và có bốn cạnh bằng nhau (thoả mãn định nghĩa hình thoi), nên mọi hình vuông đều đồng thời là hình chữ nhật và hình thoi.
- Một hình thoi chỉ bắt buộc có bốn cạnh bằng nhau, các góc có thể nhọn hoặc tù (không cần vuông $$90^\circ$$), nên chưa chắc là hình chữ nhật.
- Để một hình chữ nhật trở thành hình vuông, ta chỉ cần thêm **một** trong các điều kiện: hai cạnh kề bằng nhau, hoặc hai đường chéo vuông góc, hoặc một đường chéo là phân giác của một góc.

</details>

### Bậc 3: Phân tích và Chứng minh

![Minh họa trung điểm bốn cạnh hình chữ nhật tạo thành hình thoi]({{ site.baseurl }}/public/images/chapter31/ex_20_04_rect_mid_rhombus.svg)

Cho hình chữ nhật $$ABCD$$. Gọi $$M, N, P, Q$$ lần lượt là trung điểm của các cạnh $$AB, BC, CD, DA$$. Chứng minh tứ giác $$MNPQ$$ là hình thoi.

<details markdown="1">
<summary>Đáp án</summary>

- Vì $$ABCD$$ là hình chữ nhật nên $$AB = CD$$, $$BC = DA$$ và $$\widehat{A} = \widehat{B} = \widehat{C} = \widehat{D} = 90^\circ$$.
- Do $$M, N, P, Q$$ là trung điểm các cạnh nên $$AM = MB = CP = PD = \dfrac{AB}{2}$$ và $$AQ = QD = BN = NC = \dfrac{AD}{2}$$.
- Xét bốn tam giác vuông $$\triangle MAQ$$, $$\triangle MBN$$, $$\triangle PCN$$, $$\triangle PDQ$$: chúng bằng nhau từng đôi một theo trường hợp hai cạnh góc vuông (c.g.c).
- Suy ra bốn cạnh huyền tương ứng bằng nhau: $$MQ = MN = NP = PQ$$.
- Tứ giác $$MNPQ$$ có bốn cạnh bằng nhau nên là **hình thoi**.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Hãy phân biệt ba tứ giác sau dựa vào tính chất của hai đường chéo $$AC$$ và $$BD$$:
1. Tứ giác có hai đường chéo **bằng nhau** và cắt nhau tại **trung điểm** mỗi đường.
2. Tứ giác có hai đường chéo **vuông góc** và cắt nhau tại **trung điểm** mỗi đường.
3. Tứ giác có hai đường chéo **vừa bằng nhau, vừa vuông góc**, lại cắt nhau tại **trung điểm** mỗi đường.

<details markdown="1">
<summary>Đáp án</summary>

1. Cắt nhau tại trung điểm mỗi đường $$\implies$$ hình bình hành; thêm hai đường chéo bằng nhau $$\implies$$ **hình chữ nhật**.
2. Cắt nhau tại trung điểm mỗi đường $$\implies$$ hình bình hành; thêm hai đường chéo vuông góc $$\implies$$ **hình thoi**.
3. Đáp ứng cả hai điều kiện trên nên là **hình vuông**.

</details>

### Bậc 5: Khám phá mở rộng

Từ một tờ giấy A4 hình chữ nhật kích thước $$210\text{ mm} \times 297\text{ mm}$$, nếu bạn gấp chéo mép cạnh ngắn lên trùng khít với mép cạnh dài để cắt bỏ phần thừa và thu được **hình vuông lớn nhất có thể**, hỏi phần giấy thừa cắt ra có phải là hình chữ nhật không và kích thước của nó là bao nhiêu? Hãy giải thích cách gấp đó dựa trên dấu hiệu nhận biết hình vuông.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho tam giác vuông $$\triangle ABC$$ vuông tại $$A$$ có cạnh huyền $$BC = 10\text{ cm}$$, $$M$$ là trung điểm của $$BC$$. Tính độ dài đoạn $$AM$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$AM$$ là đường trung tuyến ứng với cạnh huyền $$BC$$ nên $$AM = \dfrac{1}{2}BC = 5\text{ cm}$$.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình bình hành $$ABCD$$, hai đường chéo cắt nhau tại $$O$$, biết $$AC = BD$$ và $$AC \perp BD$$. Tứ giác $$ABCD$$ là hình gì?

<details markdown="1">
<summary>Đáp án</summary>

- Hình bình hành có $$AC = BD \implies$$ hình chữ nhật.
- Hình chữ nhật có $$AC \perp BD \implies$$ **hình vuông**.

</details>

**Bài tập 3 (Vận dụng).** Cho $$\triangle ABC$$ vuông tại $$A$$, $$M$$ là trung điểm của $$BC$$. Gọi $$D, E$$ lần lượt là hình chiếu của $$M$$ trên $$AB$$ và $$AC$$ ($$MD \perp AB, ME \perp AC$$). Chứng minh $$AM = DE$$.

<details markdown="1">
<summary>Đáp án</summary>

Tứ giác $$ADME$$ có $$\widehat{A} = \widehat{D} = \widehat{E} = 90^\circ$$ (có $$3$$ góc vuông) nên $$ADME$$ là **hình chữ nhật**.
Vì hai đường chéo của hình chữ nhật bằng nhau nên $$AM = DE$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Hình bình hành** + ($$1$$ góc vuông hoặc $$2$$ đường chéo bằng nhau) $$\to$$ **Hình chữ nhật**.
- **Hình bình hành** + ($$2$$ cạnh kề bằng nhau, hoặc $$2$$ đường chéo vuông góc, hoặc $$1$$ đường chéo là phân giác) $$\to$$ **Hình thoi**.
- **Hình vuông** vừa là hình chữ nhật, vừa là hình thoi (hội tụ đủ tính chất về cạnh bằng nhau, góc vuông và hai đường chéo bằng nhau, vuông góc tại trung điểm).
- **Tam giác vuông $$\iff$$** đường trung tuyến ứng với một cạnh bằng nửa cạnh ấy.

</div>
