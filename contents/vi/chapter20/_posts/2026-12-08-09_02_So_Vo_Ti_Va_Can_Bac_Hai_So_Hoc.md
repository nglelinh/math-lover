---
layout: post
title: "Số vô tỉ và căn bậc hai số học"
chapter: '20'
order: 2
lang: vi
categories:
- chapter20
lesson_type: required
excerpt: "Khái niệm căn bậc hai số học, sự tồn tại của số thập phân vô hạn không tuần hoàn (số vô tỉ) và cách tính gần đúng."
---

Một hình vuông có diện tích $$9\text{ cm}^2$$ thì cạnh dài đúng $$3\text{ cm}$$. Nhưng nếu hình vuông có diện tích $$2\text{ cm}^2$$, độ dài cạnh của nó nằm giữa $$1{,}414$$ và $$1{,}415$$ mà không bao giờ viết hết được thành phân số $$\dfrac{a}{b}$$! Cuộc chạm trán với con số đặc biệt đó đã mở ra một thế giới số hoàn toàn mới: **số vô tỉ** và **căn bậc hai số học**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết **số vô tỉ** là số thập phân vô hạn **không tuần hoàn**;
- nắm vững định nghĩa và kí hiệu **căn bậc hai số học** ($$\sqrt{a}$$) của một số không âm $$a \ge 0$$;
- tính đúng căn bậc hai số học của số chính phương, phân số, số thập phân đơn giản và so sánh các căn bậc hai mà không cần máy tính;
- ước lượng giá trị gần đúng của căn bậc hai bằng phương pháp kẹp giá trị và máy tính cầm tay.

</div>

## Bài toán mở đầu

Hơn $$2500$$ năm trước ở Hy Lạp cổ đại, trường phái toán học Pythagoras tôn sùng niềm tin rằng *"vạn vật đều đo được bằng tỉ số của hai số nguyên"* — tức mọi độ dài trên đời đều là số hữu tỉ.

Một ngày nọ, học trò Hippasus đặt ra một bài toán hình học rất đơn giản: lấy hai tấm thảm vuông cạnh $$1\text{ m}$$, cắt mỗi tấm theo đường chéo rồi ghép $$4$$ tam giác vuông đó lại thành một hình vuông lớn có diện tích $$2\text{ m}^2$$. Độ dài cạnh hình vuông mới (chính là đường chéo của tấm thảm ban đầu) là một số dương $$x$$ thoả mãn $$x^2 = 2$$. Khi cố gắng tìm phân số tối giản $$\dfrac{a}{b}$$ sao cho $$\left(\dfrac{a}{b}\right)^2 = 2$$, các nhà toán học bàng hoàng nhận ra: **không tồn tại phân số nào như vậy!**

**Câu hỏi:** Nếu $$x$$ không thể viết thành phân số $$\dfrac{a}{b}$$, vậy $$x$$ có dạng thập phân như thế nào và ta kí hiệu nó ra sao?

## Trực giác và Khám phá

Dù không viết được thành phân số, độ dài đường chéo hình vuông cạnh $$1\text{ m}$$ là hoàn toàn có thật — ta có thể đo trực tiếp bằng thước kẻ hoặc compa. Hãy thử "săn tìm" giá trị của $$x$$ thoả mãn $$x^2 = 2$$ bằng cách kẹp giữa hai số thập phân ngày càng sát nhau:

- Vì $$1^2 = 1 < 2 < 4 = 2^2$$, nên $$1 < x < 2$$.
- Thử tiếp đến hàng phần mười: $$1{,}4^2 = 1{,}96 < 2 < 2{,}25 = 1{,}5^2$$, nên $$1{,}4 < x < 1{,}5$$.
- Thử đến hàng phần trăm: $$1{,}41^2 = 1{,}9881 < 2 < 2{,}0164 = 1{,}42^2$$, nên $$1{,}41 < x < 1{,}42$$.
- Thử đến hàng phần nghìn: $$1{,}414^2 = 1{,}999396 < 2 < 2{,}002225 = 1{,}415^2$$, nên $$1{,}414 < x < 1{,}415$$.

Quá trình này có thể tiếp tục mãi mãi: ta thu được $$x = 1{,}41421356237\ldots$$ — một dãy chữ số vô hạn **không hề lặp lại theo chu kì**. Vì ở bài trước ta đã biết mọi phân số đều tạo ra số thập phân hữu hạn hoặc vô hạn tuần hoàn, nên $$x$$ chắc chắn không phải số hữu tỉ. Ta gọi nó là **số vô tỉ** và đặt kí hiệu là $$\sqrt{2}$$.

Hãy bấm nút **"Phóng to $$\times 10$$"** nhiều lần trong mô phỏng dưới đây để tận mắt thấy $$\sqrt{2}$$ luôn lọt thỏm giữa các vạch chia thập phân nhưng không bao giờ trùng khít lên vạch nào:

{% include interactive-frame.html path="interactives/chapter20/sqrt-zoom.html" title="Minh hoạ: Phóng to trục số quanh căn bậc hai" description="Phóng to liên tiếp 10 lần để quan sát bản chất vô hạn không tuần hoàn của số vô tỉ." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Số vô tỉ).** **Số vô tỉ** là số viết được dưới dạng số thập phân vô hạn **không tuần hoàn**. Tập hợp các số vô tỉ kí hiệu là $$\mathbb{I}$$.

Ví dụ nổi tiếng: $$\sqrt{2} = 1{,}41421356\ldots$$, $$\sqrt{3} = 1{,}7320508\ldots$$, và số $$\pi = 3{,}14159265\ldots$$ (tỉ số giữa chu vi và đường kính của một đường tròn bất kì).
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Căn bậc hai số học).** **Căn bậc hai số học** của một số không âm $$a$$ ($$a \ge 0$$) là số $$x$$ **không âm** sao cho $$x^2 = a$$. Kí hiệu là $$\sqrt{a}$$.

$$\sqrt{a} = x \iff \begin{cases} x \ge 0, \\ x^2 = a. \end{cases}$$
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Các tính chất cơ bản của căn bậc hai số học).**
1. Với mọi $$a \ge 0$$, ta luôn có $$\sqrt{a} \ge 0$$, $$(\sqrt{a})^2 = a$$ và $$\sqrt{a^2} = a$$.
2. **So sánh hai căn bậc hai:** Với hai số không âm $$a, b \ge 0$$:
$$a < b \iff \sqrt{a} < \sqrt{b}.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (Vì sao $$\sqrt{2}$$ là số vô tỉ).** Giả sử $$\sqrt{2}$$ là số hữu tỉ, tức $$\sqrt{2} = \dfrac{a}{b}$$ với $$a, b$$ là hai số nguyên dương nguyên tố cùng nhau (phân số đã tối giản). Bình phương hai vế ta được $$2 = \dfrac{a^2}{b^2}$$, hay $$a^2 = 2b^2$$.

Vì $$2b^2$$ chẵn nên $$a^2$$ chẵn, suy ra $$a$$ phải là số chẵn (nếu $$a$$ lẻ thì $$a^2$$ cũng lẻ). Đặt $$a = 2k$$ ($$k \in \mathbb{Z}$$), thay vào ta có $$(2k)^2 = 2b^2 \implies 4k^2 = 2b^2 \implies b^2 = 2k^2$$.

Tương tự, $$b^2$$ chẵn nên $$b$$ cũng phải là số chẵn. Như vậy $$a$$ và $$b$$ đều chia hết cho $$2$$, mâu thuẫn với giả thiết $$\dfrac{a}{b}$$ là phân số tối giản! Do đó không có phân số nào bằng $$\sqrt{2}$$, tức $$\sqrt{2}$$ là số vô tỉ. $$\blacksquare$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Cảnh báo lỗi sai thường gặp.**
1. **Nhầm lẫn dấu của $$\sqrt{a}$$:** Có hai số bình phương lên bằng $$25$$ là $$5$$ và $$-5$$, nhưng kí hiệu $$\sqrt{25}$$ **chỉ nhận giá trị không âm** là $$5$$, tuyệt đối không viết $$\sqrt{25} = \pm 5$$! (Chỉ khi giải phương trình $$x^2 = 25$$ mới ra hai nghiệm $$x = 5$$ hoặc $$x = -5$$).
2. **Lấy căn của số âm:** Số âm **không có** căn bậc hai số học (không tồn tại $$\sqrt{-9}$$ trong tập số thực vì bình phương của mọi số thực đều $$\ge 0$$).
3. **Ngộ nhận $$\sqrt{a + b} = \sqrt{a} + \sqrt{b}$$:** Hãy kiểm tra ngay với $$a = 9, b = 16$$: $$\sqrt{9 + 16} = \sqrt{25} = 5$$, trong khi $$\sqrt{9} + \sqrt{16} = 3 + 4 = 7 \ne 5$$!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính căn bậc hai số học cơ bản).** Tính:
$$\sqrt{121}; \qquad \sqrt{0{,}04}; \qquad \sqrt{\frac{49}{64}}; \qquad \sqrt{(-9)^2}.$$

**Lời giải.**
- $$\sqrt{121} = 11$$ (vì $$11 \ge 0$$ và $$11^2 = 121$$).
- $$\sqrt{0{,}04} = 0{,}2$$ (vì $$0{,}2 \ge 0$$ và $$0{,}2^2 = 0{,}04$$).
- $$\sqrt{\dfrac{49}{64}} = \dfrac{7}{8}$$ (vì $$\dfrac{7}{8} \ge 0$$ và $$\left(\dfrac{7}{8}\right)^2 = \dfrac{49}{64}$$).
- $$\sqrt{(-9)^2} = \sqrt{81} = 9$$ (chú ý: kết quả phải là số dương $$9$$, không phải $$-9$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính giá trị biểu thức chứa căn).** Tính giá trị biểu thức:
$$A = 3\sqrt{16} - 2\sqrt{0{,}25} + \sqrt{\frac{9}{4}}.$$

**Lời giải.**
Ta tính từng căn bậc hai số học trước:
- $$\sqrt{16} = 4$$;
- $$\sqrt{0{,}25} = 0{,}5$$;
- $$\sqrt{\dfrac{9}{4}} = \dfrac{3}{2} = 1{,}5$$.

Thay vào biểu thức $$A$$:
$$A = 3 \cdot 4 - 2 \cdot 0{,}5 + 1{,}5 = 12 - 1 + 1{,}5 = 12{,}5.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm $$x$$ với phương trình chứa căn và bình phương).** Tìm $$x$$ biết:
a) $$\sqrt{x} = 6$$; $$\qquad$$ b) $$\sqrt{2x + 1} = 5$$ (với $$2x + 1 \ge 0$$); $$\qquad$$ c) $$x^2 = 81$$.

**Lời giải.**
a) $$\sqrt{x} = 6 \implies x = 6^2 = 36$$ (thoả mãn $$x \ge 0$$).
b) $$\sqrt{2x + 1} = 5 \implies 2x + 1 = 5^2 = 25 \implies 2x = 24 \implies x = 12$$.
c) $$x^2 = 81$$: có hai số bình phương bằng $$81$$ là $$9$$ và $$-9$$, nên $$x = 9$$ hoặc $$x = -9$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (So sánh không dùng máy tính).** So sánh:
a) $$\sqrt{23}$$ và $$5$$; $$\qquad$$ b) $$\sqrt{26} + 1$$ và $$6$$.

**Lời giải.**
a) Viết $$5 = \sqrt{25}$$. Vì $$23 < 25$$ nên $$\sqrt{23} < \sqrt{25}$$, tức là $$\sqrt{23} < 5$$.
b) Ta có $$26 > 25 \implies \sqrt{26} > \sqrt{25} = 5$$. Cộng $$1$$ vào hai vế:
$$\sqrt{26} + 1 > 5 + 1 = 6.$$
</div>

## Ứng dụng

- **Khổ giấy quốc tế A4 và tỉ lệ $$\sqrt{2}$$:** Tờ giấy A4 có kích thước $$210\text{ mm} \times 297\text{ mm}$$. Hãy thử chia $$\dfrac{297}{210} \approx 1{,}41428\ldots \approx \sqrt{2}$$! Nhờ chọn tỉ lệ chiều dài : chiều rộng đúng bằng $$\sqrt{2} : 1$$, khi gập đôi tờ A4 lại thành tờ A5 ($$148{,}5\text{ mm} \times 210\text{ mm}$$), tỉ lệ $$\dfrac{210}{148{,}5}$$ vẫn giữ nguyên bằng $$\sqrt{2}$$. Điều này giúp máy photocopy phóng to/thu nhỏ tài liệu giữa các khổ A3, A4, A5 mà không bị méo hay cắt xén lề.
- **Xây dựng và đo đạc vuông góc:** Thợ xây dựng tính đường chéo của khung cửa hoặc nền nhà hình chữ nhật cạnh $$a, b$$ bằng công thức Pythagore $$d = \sqrt{a^2 + b^2}$$.
- **Vật lí rơi tự do:** Thời gian một vật rơi từ độ cao $$h$$ xuống đất (bỏ qua sức cản không khí) được tính bởi $$t = \sqrt{\dfrac{2h}{g}}$$ (với $$g \approx 9{,}8\text{ m/s}^2$$).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa căn bậc hai số học và tính giá trị biểu thức chứa căn]({{ site.baseurl }}/public/images/chapter20/ex_09_02_arith_sqrt.svg)

**Bài 1.** Tính giá trị các biểu thức sau:
a) $$\sqrt{169} - \sqrt{100} + \sqrt{0{,}36}$$;
b) $$\left(\sqrt{7}\right)^2 + \sqrt{\dfrac{16}{81}} \cdot 9$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$13 - 10 + 0{,}6 = 3{,}6$$.
b) $$7 + \dfrac{4}{9} \cdot 9 = 7 + 4 = 11$$.

</details>

**Bài 2.** Tìm $$x$$ biết:
a) $$\sqrt{x} = 1{,}5$$; $$\qquad$$ b) $$\sqrt{x - 3} = 4$$ ($$x \ge 3$$); $$\qquad$$ c) $$x^2 = \dfrac{4}{49}$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$x = 1{,}5^2 = 2{,}25$$.
b) $$x - 3 = 4^2 = 16 \implies x = 19$$.
c) $$x = \dfrac{2}{7}$$ hoặc $$x = -\dfrac{2}{7}$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Trong các số sau, số nào là số hữu tỉ, số nào là số vô tỉ?
$$-3{,}5; \qquad \sqrt{16}; \qquad \sqrt{15}; \qquad 0{,}(21); \qquad \frac{\pi}{2}; \qquad 2{,}1010010001\ldots$$

<details markdown="1">
<summary>Đáp án</summary>

- **Số hữu tỉ:** $$-3{,}5$$; $$\sqrt{16} = 4$$; $$0{,}(21)$$.
- **Số vô tỉ:** $$\sqrt{15}$$; $$\dfrac{\pi}{2}$$; $$2{,}1010010001\ldots$$ (không tuần hoàn).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 4.** Không dùng máy tính, hãy chứng minh $$3 < \sqrt{10} < 3{,}2$$.

<details markdown="1">
<summary>Đáp án</summary>

Ta tính bình phương các mốc so sánh:
$$3^2 = 9$$ và $$3{,}2^2 = 10{,}24$$.
Vì $$9 < 10 < 10{,}24$$ nên $$\sqrt{9} < \sqrt{10} < \sqrt{10{,}24}$$, suy ra $$3 < \sqrt{10} < 3{,}2$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 5.** Bình khẳng định: *"Mọi căn bậc hai của một số tự nhiên đều là số vô tỉ."* Phát biểu của Bình đúng hay sai? Nếu sai, hãy đưa ra phản ví dụ và điều chỉnh lại phát biểu cho đúng.

<details markdown="1">
<summary>Đáp án</summary>

Phát biểu của Bình **sai**. Phản ví dụ: $$0, 1, 4, 9, 16, \ldots$$ là các số tự nhiên nhưng $$\sqrt{0} = 0$$, $$\sqrt{4} = 2$$, $$\sqrt{9} = 3$$ đều là các số nguyên (số hữu tỉ).
**Phát biểu đúng:** Căn bậc hai số học của một số tự nhiên $$n$$ là số vô tỉ **khi và chỉ khi** $$n$$ không phải là số chính phương.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 6.** Tìm hiểu **xoắn ốc Theodorus**: bắt đầu từ một tam giác vuông cân có hai cạnh góc vuông bằng $$1$$ (cạnh huyền là $$\sqrt{2}$$). Vẽ tiếp một tam giác vuông thứ hai có một cạnh góc vuông là cạnh huyền $$\sqrt{2}$$ vừa vẽ và cạnh góc vuông kia bằng $$1$$, cạnh huyền mới sẽ là bao nhiêu? Nếu vẽ liên tiếp $$16$$ tam giác như vậy, các cạnh huyền tạo thành dãy căn bậc hai nào và hình dạng tổng thể trông giống gì?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính: $$\sqrt{64}$$; $$\;\sqrt{144}$$; $$\;\sqrt{0{,}01}$$; $$\;\sqrt{\dfrac{9}{25}}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\sqrt{64} = 8$$; $$\;\sqrt{144} = 12$$; $$\;\sqrt{0{,}01} = 0{,}1$$; $$\;\sqrt{\dfrac{9}{25}} = \dfrac{3}{5}$$.

</details>

**Bài tập 2 (Thông hiểu).** Không dùng máy tính, hãy so sánh $$\sqrt{17}$$ và $$4$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$4 = \sqrt{16}$$ và $$17 > 16$$ nên $$\sqrt{17} > \sqrt{16} = 4$$.

</details>

**Bài tập 3 (Vận dụng).** Một mảnh đất hình vuông có diện tích $$196\text{ m}^2$$. Người ta muốn rào xung quanh mảnh đất đó, hỏi cần bao nhiêu mét hàng rào?

<details markdown="1">
<summary>Đáp án</summary>

Độ dài cạnh hình vuông là $$a = \sqrt{196} = 14\text{ m}$$.
Chu vi mảnh đất (chiều dài hàng rào) là $$4 \cdot 14 = 56\text{ m}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Số vô tỉ ($$\mathbb{I}$$)** là số thập phân vô hạn **không tuần hoàn** (như $$\sqrt{2}, \sqrt{3}, \pi$$).
- **Căn bậc hai số học $$\sqrt{a}$$** ($$a \ge 0$$) là số **không âm** duy nhất có bình phương bằng $$a$$.
- Với $$0 \le a < b$$ thì $$\sqrt{a} < \sqrt{b}$$; luôn nhớ $$\sqrt{a^2} = a$$ với $$a \ge 0$$.
</div>
