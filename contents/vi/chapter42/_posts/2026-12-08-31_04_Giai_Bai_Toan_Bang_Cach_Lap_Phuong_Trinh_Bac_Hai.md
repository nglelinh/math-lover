---
layout: post
title: "Giải bài toán bằng cách lập phương trình bậc hai"
chapter: '42'
order: 4
lang: vi
categories:
- chapter42
lesson_type: required
excerpt: "Áp dụng phương trình bậc hai giải các bài toán thực tế về diện tích, chuyển động, năng suất và làm chung công việc."
---

Một mảnh vườn hình chữ nhật có diện tích $$180\text{ m}^2$$ và chiều dài hơn chiều rộng $$3\text{ m}$$. Khi đặt chiều rộng là $$x$$, ta lập tức thu được $$x(x + 3) = 180 \iff x^2 + 3x - 180 = 0$$. Từ hình học, chuyển động, cho tới bài toán năng suất và làm chung công việc, phương trình bậc hai là ngôn ngữ giúp ta chuyển các tình huống thực tế thành phép tính chính xác.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững quy trình $$3$$ bước để chuyển một bài toán có lời văn về phương trình bậc hai;
- biết lập bảng phân tích đại lượng cho ba nhóm bài toán kinh điển: **hình học**, **chuyển động** và **năng suất / làm chung công việc**;
- đặt **điều kiện của ẩn** chặt chẽ (số tự nhiên, khác $$0$$, lớn hơn vận tốc dòng nước...) và kiểm tra để loại nghiệm không phù hợp.

</div>

## Bài toán mở đầu

Một bác nông dân có một mảnh vườn hình chữ nhật với diện tích $$180\text{ m}^2$$. Bác nhớ rằng chiều dài mảnh vườn hơn chiều rộng đúng $$3\text{ m}$$, nhưng lại quên mang theo thước để đo lại kích thước cụ thể trước khi ra cửa hàng mua lưới rào xung quanh vườn.

**Câu hỏi:** Chỉ từ hai dữ kiện "diện tích $$180\text{ m}^2$$" và "dài hơn rộng $$3\text{ m}$$", làm thế nào bác nông dân tính chính xác chiều dài, chiều rộng và chu vi mảnh vườn, và vì sao khi giải phương trình bậc hai ta lại thu được tới hai giá trị $$x$$ nhưng chỉ chọn một?

## Trực giác và Khám phá

Điểm chính của dạng toán lập phương trình là **dịch từ ngôn ngữ đời thường sang ngôn ngữ đại số**. Khi đặt một đại lượng chưa biết là $$x$$, ta không giải ngay mà dùng các công thức quen thuộc (diện tích $$= \text{dài} \cdot \text{rộng}$$, quãng đường $$= \text{vận tốc} \cdot \text{thời gian}$$, khối lượng công việc $$= \text{năng suất} \cdot \text{thời gian}$$) để biểu diễn mọi đại lượng còn lại theo $$x$$.

Một thói quen cực kì hiệu quả là **lập bảng $$2 \times 3$$** (gồm hai trạng thái: *Dự định* và *Thực tế*, hoặc *Xuôi dòng* và *Ngược dòng*, *Vòi 1* và *Vòi 2*, cùng $$3$$ cột đại lượng liên hệ). Khi điền đủ hai cột đầu tiên vào bảng, cột thứ ba tự động cho ra biểu thức cần thiết để nối thành phương trình.

Cuối cùng, toán học thuần tuý không biết đến ngữ cảnh thực tế: phương trình bậc hai thường cho hai nghiệm đối dấu hoặc một nghiệm thập phân, trong khi độ dài phải dương, còn số xe hay số người bắt buộc phải là số nguyên dương. Bước **đối chiếu điều kiện** chính là bộ lọc cuối cùng để giữ lại nghiệm có nghĩa thực tiễn.

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**Quy trình 3 bước giải bài toán bằng cách lập phương trình bậc hai.**

1. **Bước 1 (Lập phương trình):**
   - Chọn ẩn số và đặt **điều kiện thích hợp** cho ẩn (kèm đơn vị).
   - Biểu diễn các đại lượng chưa biết theo ẩn và các đại lượng đã biết.
   - Lập phương trình biểu thị mối quan hệ giữa các đại lượng.
2. **Bước 2 (Giải phương trình):** Đưa phương trình về dạng $$ax^2 + bx + c = 0$$ ($$a \neq 0$$) rồi giải bằng công thức nghiệm (hoặc tách nhân tử).
3. **Bước 3 (Kiểm tra và kết luận):** Kiểm tra từng nghiệm tìm được xem có thoả mãn **điều kiện của ẩn** hay không, loại nghiệm không phù hợp rồi trả lời đúng câu hỏi của đề bài.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Đặt điều kiện quá lỏng:** Nếu ẩn $$x$$ là số xe hoặc số người thì phải đặt $$x \in \mathbb{N}^*$$ (nguyên dương), không chỉ ghi $$x > 0$$ (vì $$x = 5{,}5$$ cũng dương nhưng không thể có $$5{,}5$$ chiếc xe!). Tương tự, vận tốc riêng $$x$$ của ca nô ngược dòng phải lớn hơn vận tốc dòng nước $$v_n$$ ($$x > v_n$$).
- **Lệch đơn vị đo:** Thời gian cho bằng *phút* (ví dụ $$20$$ phút) nhưng vận tốc tính theo *$$\text{km/h}$$* — bắt buộc phải đổi $$20\text{ phút} = \dfrac{1}{3}\text{ giờ}$$ trước khi lập phương trình.
- **Trả lời sai đối tượng được hỏi:** Đề hỏi "chiều dài" hoặc "chu vi", nhưng sau khi giải ra chiều rộng $$x$$ lại kết luận luôn $$x$$ mà quên tính bước cuối.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải bài toán mở đầu — bài toán hình học).** Một mảnh vườn hình chữ nhật có diện tích $$180\text{ m}^2$$ và chiều dài hơn chiều rộng $$3\text{ m}$$. Tính chu vi mảnh vườn đó.

*Lời giải.*

Gọi chiều rộng mảnh vườn là $$x$$ ($$\text{m}$$, điều kiện $$x > 0$$). Khi đó chiều dài mảnh vườn là $$x + 3$$ ($$\text{m}$$).

Vì diện tích bằng $$180\text{ m}^2$$ nên ta có phương trình:

$$x(x + 3) = 180 \iff x^2 + 3x - 180 = 0.$$

Tính $$\Delta = 3^2 - 4 \cdot 1 \cdot (-180) = 9 + 720 = 729 = 27^2 > 0$$:

$$x_1 = \dfrac{-3 + 27}{2} = 12\text{ (nhận)}, \qquad x_2 = \dfrac{-3 - 27}{2} = -15\text{ (loại vì } x > 0\text{)}.$$

Vậy chiều rộng là $$12\text{ m}$$, chiều dài là $$12 + 3 = 15\text{ m}$$, và chu vi mảnh vườn là $$2 \cdot (12 + 15) = 54\text{ m}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Bài toán năng suất).** Một đội xe dự định chở $$120$$ tấn hàng. Đến ngày khởi hành có $$2$$ xe bị hỏng nên mỗi xe còn lại phải chở thêm $$3$$ tấn hàng so với dự định. Hỏi ban đầu đội có bao nhiêu xe (biết mỗi xe chở khối lượng bằng nhau)?

*Lời giải.*

Gọi số xe ban đầu của đội là $$x$$ (xe, điều kiện $$x \in \mathbb{N}^*, x > 2$$).

- Theo dự định, mỗi xe chở $$\dfrac{120}{x}$$ (tấn).
- Thực tế còn $$x - 2$$ xe nên mỗi xe chở $$\dfrac{120}{x - 2}$$ (tấn).

Vì thực tế mỗi xe chở nhiều hơn dự định $$3$$ tấn nên ta có phương trình:

$$\dfrac{120}{x - 2} - \dfrac{120}{x} = 3.$$

Chia cả hai vế cho $$3$$ rồi quy đồng khử mẫu $$x(x - 2) \neq 0$$:

$$\dfrac{40}{x - 2} - \dfrac{40}{x} = 1 \implies 40x - 40(x - 2) = x(x - 2) \iff x^2 - 2x - 80 = 0.$$

Giải phương trình ($$\Delta' = 1 + 80 = 81 = 9^2$$): $$x_1 = 1 + 9 = 10$$ (nhận), $$x_2 = 1 - 9 = -8$$ (loại).

Vậy ban đầu đội có **$$10$$ xe**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bài toán chuyển động có dòng nước).** Một ca nô chạy xuôi dòng một khúc sông dài $$36\text{ km}$$ rồi chạy ngược dòng trở về hết tổng cộng $$5$$ giờ. Biết vận tốc của dòng nước là $$3\text{ km/h}$$, tính vận tốc riêng của ca nô.

*Lời giải.*

Gọi vận tốc riêng của ca nô là $$x$$ ($$\text{km/h}$$, điều kiện $$x > 3$$).

- Vận tốc xuôi dòng là $$x + 3$$ ($$\text{km/h}$$), thời gian xuôi dòng là $$\dfrac{36}{x + 3}$$ (giờ).
- Vận tốc ngược dòng là $$x - 3$$ ($$\text{km/h}$$), thời gian ngược dòng là $$\dfrac{36}{x - 3}$$ (giờ).

Tổng thời gian cả đi và về là $$5$$ giờ nên:

$$\dfrac{36}{x + 3} + \dfrac{36}{x - 3} = 5 \implies 36(x - 3 + x + 3) = 5(x^2 - 9) \iff 5x^2 - 72x - 45 = 0.$$

Tính $$\Delta' = (-36)^2 - 5 \cdot (-45) = 1296 + 225 = 1521 = 39^2$$:

$$x_1 = \dfrac{36 + 39}{5} = 15\text{ (nhận)}, \qquad x_2 = \dfrac{36 - 39}{5} = -\dfrac{3}{5}\text{ (loại)}.$$

Vậy vận tốc riêng của ca nô là **$$15\text{ km/h}$$**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Bài toán làm chung công việc).** Hai công nhân cùng làm chung một công việc thì sau $$6$$ giờ xong. Nếu làm riêng thì người thứ nhất hoàn thành nhanh hơn người thứ hai $$5$$ giờ. Hỏi mỗi người làm riêng trong bao lâu thì xong công việc?

*Lời giải.*

Gọi thời gian người thứ nhất làm riêng xong công việc là $$x$$ (giờ, điều kiện $$x > 6$$). Khi đó người thứ hai làm riêng hết $$x + 5$$ (giờ).

Trong $$1$$ giờ: người thứ nhất làm được $$\dfrac{1}{x}$$ công việc, người thứ hai làm được $$\dfrac{1}{x + 5}$$ công việc, cả hai người làm chung được $$\dfrac{1}{6}$$ công việc. Ta có phương trình:

$$\dfrac{1}{x} + \dfrac{1}{x + 5} = \dfrac{1}{6} \implies 6(2x + 5) = x(x + 5) \iff x^2 - 7x - 30 = 0.$$

Tính $$\Delta = (-7)^2 - 4 \cdot 1 \cdot (-30) = 49 + 120 = 169 = 13^2$$:

$$x_1 = \dfrac{7 + 13}{2} = 10\text{ (nhận)}, \qquad x_2 = \dfrac{7 - 13}{2} = -3\text{ (loại)}.$$

Vậy người thứ nhất làm riêng hết **$$10$$ giờ**, người thứ hai làm riêng hết **$$15$$ giờ**.
</div>

## Ứng dụng

- **Hoạch định vận tải và logistics:** Tính số lượng xe cần điều động hoặc tốc độ trung bình cần thiết khi có sự cố hỏng xe hoặc thay đổi lộ trình để kịp tiến độ giao hàng.
- **Quy hoạch đất đai và xây dựng:** Thiết kế sân vườn, lối đi, bể bơi có diện tích định sẵn khi biết trước phần chênh lệch giữa chiều dài và chiều rộng.
- **Điều phối nhân lực và máy móc:** Dự tính thời gian hoàn thành khi kết hợp nhiều dây chuyền sản xuất hoặc nhiều tổ công nhân có năng suất khác nhau.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa bài toán hình chữ nhật chu vi 34 cm và diện tích 60 cm²]({{ site.baseurl }}/public/images/chapter42/ex_31_04_rect_area60.svg)

1. Tìm hai số tự nhiên liên tiếp có tổng các bình phương bằng $$85$$.

<details markdown="1">
<summary>Đáp án</summary>

Gọi số nhỏ là $$x$$ ($$x \in \mathbb{N}$$), số lớn là $$x + 1$$.
Ta có $$x^2 + (x + 1)^2 = 85 \iff 2x^2 + 2x - 84 = 0 \iff x^2 + x - 42 = 0$$.
Giải ra $$x = 6$$ (nhận) hoặc $$x = -7$$ (loại). Vậy hai số cần tìm là $$6$$ và $$7$$.

</details>

2. Một hình chữ nhật có chu vi $$34\text{ cm}$$ và diện tích $$60\text{ cm}^2$$. Tính hai kích thước của hình chữ nhật đó.

<details markdown="1">
<summary>Đáp án</summary>

Nửa chu vi là $$17\text{ cm}$$. Gọi một cạnh là $$x$$ ($$\text{cm}, 0 < x < 17$$), cạnh kia là $$17 - x$$.
Ta có $$x(17 - x) = 60 \iff x^2 - 17x + 60 = 0 \iff (x - 5)(x - 12) = 0$$.
Vậy hai kích thước là $$5\text{ cm}$$ và $$12\text{ cm}$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa đối chiếu điều kiện nguyên dương của nghiệm bài toán thực tế]({{ site.baseurl }}/public/images/chapter42/ex_31_04_root_filter.svg)

1. Khi giải bài toán tìm *số xe ban đầu* của một đội vận tải, bạn Hùng giải phương trình và thu được hai nghiệm $$x_1 = 8$$ và $$x_2 = 5{,}5$$. Thấy cả hai số đều dương, bạn Hùng kết luận có $$2$$ đáp số. Bạn Hùng đã mắc lỗi gì?

<details markdown="1">
<summary>Đáp án</summary>

Số xe phải là một **số nguyên dương** ($$x \in \mathbb{N}^*$$), nên nghiệm $$x_2 = 5{,}5$$ tuy dương nhưng không hợp lí về mặt thực tế và phải bị loại. Chỉ có $$x = 8$$ xe là đáp số đúng.

</details>

2. Trong bài toán ca nô chạy xuôi và ngược dòng với vận tốc dòng nước là $$3\text{ km/h}$$, vì sao điều kiện của vận tốc riêng $$x$$ của ca nô phải là $$x > 3$$ chứ không chỉ $$x > 0$$?

<details markdown="1">
<summary>Đáp án</summary>

Khi ca nô đi ngược dòng, vận tốc thực tế là $$x - 3$$. Để ca nô có thể tiến lên ngược dòng (và mẫu thức $$x - 3$$ có nghĩa, dương), bắt buộc phải có $$x - 3 > 0 \iff x > 3$$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Một người đi xe máy từ $$A$$ đến $$B$$ cách nhau $$120\text{ km}$$ với vận tốc dự định không đổi. Sau khi đi được $$1$$ giờ, người đó dừng lại nghỉ $$20$$ phút rồi tăng vận tốc thêm $$8\text{ km/h}$$ trên quãng đường còn lại nên đã đến $$B$$ đúng giờ dự định. Tính vận tốc dự định ban đầu.

<details markdown="1">
<summary>Đáp án</summary>

Gọi vận tốc dự định là $$x$$ ($$\text{km/h}, x > 0$$). Đổi $$20\text{ phút} = \dfrac{1}{3}\text{ giờ}$$.
- Thời gian dự định: $$\dfrac{120}{x}$$ (giờ).
- Sau $$1$$ giờ đầu đi được $$x\text{ km}$$, quãng đường còn lại là $$120 - x$$ ($$\text{km}$$), đi với vận tốc $$x + 8$$.
- Phương trình: $$1 + \dfrac{1}{3} + \dfrac{120 - x}{x + 8} = \dfrac{120}{x} \iff \dfrac{120 - x}{x} - \dfrac{120 - x}{x + 8} = \dfrac{4}{3}$$?
  Kiểm tra kĩ: thời gian còn lại theo dự định là $$\dfrac{120 - x}{x}$$, thực tế gồm nghỉ $$\dfrac{1}{3}$$ giờ và chạy $$\dfrac{120 - x}{x + 8}$$, nên:
  $$\dfrac{120 - x}{x} - \dfrac{120 - x}{x + 8} = \dfrac{1}{3} \iff \dfrac{8(120 - x)}{x(x + 8)} = \dfrac{1}{3} \iff x^2 + 8x = 24(120 - x) \iff x^2 + 32x - 2880 = 0.$$
- Tính $$\Delta' = 16^2 + 2880 = 256 + 2880 = 3136 = 56^2 \implies x = -16 + 56 = 40\text{ km/h}$$ (nhận) hoặc $$x = -72$$ (loại).

Vậy vận tốc dự định ban đầu là $$40\text{ km/h}$$.

</details>

2. Một phòng họp có $$120$$ chỗ ngồi được xếp thành các dãy ghế có số chỗ bằng nhau. Nếu bớt đi $$2$$ dãy và xếp thêm $$3$$ chỗ vào mỗi dãy còn lại thì tổng số chỗ ngồi trong phòng vẫn không đổi. Tính số dãy ghế ban đầu.

<details markdown="1">
<summary>Đáp án</summary>

Gọi số dãy ghế ban đầu là $$x$$ (dãy, $$x \in \mathbb{N}^*, x > 2$$).
Số chỗ mỗi dãy ban đầu là $$\dfrac{120}{x}$$; sau khi bớt $$2$$ dãy còn $$x - 2$$ dãy, mỗi dãy có $$\dfrac{120}{x - 2}$$ chỗ.
Phương trình: $$\dfrac{120}{x - 2} - \dfrac{120}{x} = 3 \iff x^2 - 2x - 80 = 0 \implies x = 10$$ (nhận) hoặc $$x = -8$$ (loại).
Vậy ban đầu phòng họp có $$10$$ dãy ghế.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Quan sát bảng tóm tắt các công thức liên hệ cho ba dạng toán quen thuộc sau và trả lời câu hỏi:

| Dạng bài toán | Ba đại lượng liên hệ | Lưu ý khi lập phương trình |
| :--- | :--- | :--- |
| Hình học (hình chữ nhật) | Chiều dài, chiều rộng, diện tích / chu vi | Chú ý đơn vị độ dài và điều kiện dương |
| Chuyển động | $$s = v \cdot t$$ | Đổi phút sang giờ; xuôi dòng $$v + v_n$$, ngược dòng $$v - v_n$$ |
| Làm chung công việc | Khối lượng ($$1$$), năng suất ($$\dfrac{1}{t}$$), thời gian ($$t$$) | Cộng năng suất trong $$1$$ đơn vị thời gian |

Tại sao trong bài toán "hai vòi nước cùng chảy" hoặc "hai người làm chung", ta **không thể** cộng trực tiếp thời gian làm riêng của hai người để ra thời gian làm chung, mà phải quy về đại lượng $$\dfrac{1}{x} + \dfrac{1}{y}$$?

<details markdown="1">
<summary>Đáp án</summary>

Nếu cộng thời gian ($$x + y$$) thì hai người làm chung lại **lâu hơn** từng người làm riêng — điều này hoàn toàn vô lí! Đại lượng cộng được khi hợp tác cùng lúc là **năng suất** (phần công việc hoàn thành trong $$1$$ giờ). Nếu người thứ nhất làm xong trong $$x$$ giờ thì mỗi giờ làm được $$\dfrac{1}{x}$$ công việc, người thứ hai làm được $$\dfrac{1}{y}$$ công việc, nên làm chung mỗi giờ hoàn thành $$\dfrac{1}{x} + \dfrac{1}{y}$$ công việc.

</details>

### Bậc 5: Khám phá mở rộng

Một người dùng một cuộn lưới rào dài đúng $$40\text{ m}$$ để rào ba cạnh của một khu vườn hình chữ nhật sát một bức tường thẳng có sẵn (cạnh thứ tư tận dụng bức tường nên không cần rào). Nếu gọi độ dài cạnh vuông góc với bức tường là $$x$$ ($$\text{m}$$), hãy viết biểu thức tính diện tích khu vườn $$S(x)$$ theo $$x$$ và thử tìm xem kích thước nào giúp bác nông dân rào được khu vườn có **diện tích lớn nhất**.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tích của hai số tự nhiên liên tiếp bằng $$132$$. Tìm hai số đó.

<details markdown="1">
<summary>Đáp án</summary>

Gọi số nhỏ là $$x$$ ($$x \in \mathbb{N}$$). Ta có $$x(x + 1) = 132 \iff x^2 + x - 132 = 0$$.
$$\Delta = 1 + 528 = 529 = 23^2 \implies x = 11$$ (nhận) hoặc $$x = -12$$ (loại). Hai số cần tìm là $$11$$ và $$12$$.

</details>

**Bài tập 2 (Thông hiểu).** Một tam giác vuông có cạnh huyền bằng $$13\text{ cm}$$ và hai cạnh góc vuông hơn kém nhau $$7\text{ cm}$$. Tính độ dài hai cạnh góc vuông.

<details markdown="1">
<summary>Đáp án</summary>

Gọi cạnh góc vuông nhỏ là $$x$$ ($$\text{cm}, x > 0$$), cạnh kia là $$x + 7$$.
Theo định lí Pythagore: $$x^2 + (x + 7)^2 = 13^2 \iff 2x^2 + 14x + 49 = 169 \iff x^2 + 7x - 60 = 0$$.
Giải ra $$x = 5$$ (nhận) hoặc $$x = -12$$ (loại). Vậy hai cạnh góc vuông dài $$5\text{ cm}$$ và $$12\text{ cm}$$.

</details>

**Bài tập 3 (Vận dụng).** Hai vòi nước cùng chảy vào một bể thì sau $$4{,}8$$ giờ ($$4$$ giờ $$48$$ phút) đầy bể. Nếu chảy riêng thì vòi thứ nhất chảy nhanh hơn vòi thứ hai $$4$$ giờ. Hỏi mỗi vòi chảy riêng bao lâu thì đầy bể?

<details markdown="1">
<summary>Đáp án</summary>

Gọi thời gian vòi 1 chảy riêng đầy bể là $$x$$ (giờ, $$x > 4{,}8$$), vòi 2 là $$x + 4$$ (giờ).
Phương trình: $$\dfrac{1}{x} + \dfrac{1}{x + 4} = \dfrac{1}{4{,}8} = \dfrac{5}{24}$$.
Quy đồng khử mẫu: $$24(2x + 4) = 5x(x + 4) \iff 5x^2 - 28x - 96 = 0$$.
$$\Delta' = 14^2 - 5(-96) = 196 + 480 = 676 = 26^2 \implies x = \dfrac{14 + 26}{5} = 8$$ (nhận) hoặc $$x = -\dfrac{12}{5}$$ (loại).
Vậy vòi 1 chảy riêng hết $$8$$ giờ, vòi 2 chảy riêng hết $$12$$ giờ.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Quy trình $$3$$ bước:** Đặt ẩn & điều kiện $$\to$$ Lập & giải phương trình bậc hai $$\to$$ Đối chiếu điều kiện & kết luận.
- **Công cụ hỗ trợ:** Lập bảng phân tích đại lượng theo $$2$$ trạng thái và $$3$$ cột công thức ($$s = v \cdot t$$, $$A = N \cdot t$$).
- **Kiểm tra nghiệm:** Luôn loại nghiệm âm, nghiệm không nguyên (nếu đếm vật/người) hoặc nghiệm vi phạm điều kiện thực tế.
</div>
