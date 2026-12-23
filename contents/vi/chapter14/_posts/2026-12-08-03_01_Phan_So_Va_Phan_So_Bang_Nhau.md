---
layout: post
title: "Phân số và phân số bằng nhau"
chapter: '14'
order: 1
lang: vi
categories:
- chapter14
lesson_type: required
excerpt: "Khái niệm phân số với tử và mẫu là số nguyên, hai phân số bằng nhau và cách rút gọn về phân số tối giản."
---

Ở tiểu học, $$\dfrac{3}{4}$$ chiếc bánh nghĩa là chia chiếc bánh thành $$4$$ phần bằng nhau rồi lấy $$3$$ phần. Nhưng nếu nhiệt độ giảm $$3^\circ\text{C}$$ đều đặn trong $$4$$ giờ, hoặc một thương phép chia có số âm như $$(-3) : 4$$, ta cần mở rộng khái niệm phân số cho cả số nguyên âm.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- viết được kết quả phép chia hai số nguyên dưới dạng phân số $$\dfrac{a}{b}$$ với $$b \neq 0$$;
- nhận biết và kiểm tra hai phân số bằng nhau bằng quy tắc tích chéo;
- vận dụng tính chất cơ bản để rút gọn phân số về dạng tối giản và viết phân số có mẫu dương.

</div>

## Bài toán mở đầu

Vào một buổi tối mùa đông ở Sa Pa, nhiệt độ ngoài trời giảm đều từ $$0^\circ\text{C}$$ xuống $$-3^\circ\text{C}$$ trong suốt $$4$$ giờ đồng hồ. Ở tiểu học, phép chia $$3 : 4$$ có thể viết thành $$\dfrac{3}{4}$$, nhưng khi mức thay đổi nhiệt độ là $$-3^\circ\text{C}$$, thương của phép chia $$(-3) : 4$$ không thể biểu diễn bằng phân số chỉ gồm các số tự nhiên nữa.

Cùng lúc đó, nếu một bản đồ thời tiết khác ghi mức giảm nhiệt độ là $$-6^\circ\text{C}$$ trong $$8$$ giờ, tốc độ giảm nhiệt độ ở hai nơi có giống nhau không?

**Câu hỏi:** Làm thế nào để biểu diễn thương của hai số nguyên bất kì (với số chia khác $$0$$) và nhận biết khi nào hai phân số có tử, mẫu là số nguyên biểu diễn cùng một giá trị?

## Trực giác và Khám phá

Để hiểu vì sao phân số cần mở rộng sang tập hợp số nguyên $$\mathbb{Z}$$, hãy xem phân số như một **phép chia chưa thực hiện hết**. Nếu có $$3$$ chiếc bánh chia đều cho $$4$$ người, mỗi người nhận $$\dfrac{3}{4}$$ chiếc bánh. Tương tự, nếu $$4$$ người cùng chia đều một khoản chi phí chung là $$3$$ triệu đồng (biểu diễn bằng số nguyên âm $$-3$$ khi tính số tiền bị trừ), phần thay đổi tài chính của mỗi người là $$(-3) : 4 = \dfrac{-3}{4}$$ triệu đồng.

Tại sao mẫu số bắt buộc phải khác $$0$$? Hãy thử nghĩ: nếu chia một số $$a \neq 0$$ cho $$0$$, ta phải tìm một số $$x$$ sao cho $$0 \cdot x = a$$. Điều này vô lí vì bất kì số nào nhân với $$0$$ cũng bằng $$0$$. Do đó, phép chia cho $$0$$ không có nghĩa, nên mẫu số luôn phải khác $$0$$.

Còn hai phân số như $$\dfrac{-3}{4}$$ và $$\dfrac{-6}{8}$$ tại sao lại bằng nhau? Khi cắt mỗi phần tư chiếc bánh thành $$2$$ phần nhỏ hơn, tổng số phần tăng gấp $$2$$ lần (từ $$4$$ lên $$8$$), đồng thời số phần lấy được cũng tăng gấp $$2$$ lần (từ $$3$$ lên $$6$$). Lượng bánh không đổi! Trên phương diện đại số, hai phân số $$\dfrac{a}{b}$$ và $$\dfrac{c}{d}$$ bằng nhau khi đưa về cùng mẫu chung $$b \cdot d$$ thì hai tử số mới là $$a \cdot d$$ và $$b \cdot c$$ phải bằng nhau. Đây chính là lí do quy tắc tích chéo xuất hiện.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phân số).** Với $$a, b \in \mathbb{Z}$$ và $$b \neq 0$$, ta gọi $$\dfrac{a}{b}$$ là một **phân số**, trong đó $$a$$ là **tử số** (tử) và $$b$$ là **mẫu số** (mẫu). Phân số $$\dfrac{a}{b}$$ là kết quả của phép chia $$a : b$$.
</div>

Mọi số nguyên $$a$$ đều viết được dưới dạng phân số có mẫu bằng $$1$$: $$a = \dfrac{a}{1}$$. Để thuận tiện cho việc so sánh và tính toán, ta luôn ưu tiên viết phân số dưới dạng **mẫu dương** nhờ quy ước đổi dấu cả tử và mẫu:

$$\dfrac{a}{-b} = \dfrac{-a}{b} \quad (b > 0), \qquad \dfrac{-a}{-b} = \dfrac{a}{b} \quad (b > 0).$$

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Hai phân số bằng nhau).** Hai phân số $$\dfrac{a}{b}$$ và $$\dfrac{c}{d}$$ ($$b \neq 0, d \neq 0$$) bằng nhau khi và chỉ khi tích chéo của chúng bằng nhau:

$$\dfrac{a}{b} = \dfrac{c}{d} \iff a \cdot d = b \cdot c.$$
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 2 (Tính chất cơ bản của phân số).**

1. Nếu nhân cả tử và mẫu của một phân số với cùng một số nguyên khác $$0$$ thì được một phân số bằng phân số đã cho:
   $$\dfrac{a}{b} = \dfrac{a \cdot m}{b \cdot m} \quad (m \in \mathbb{Z},\; m \neq 0).$$
2. Nếu chia cả tử và mẫu của một phân số cho một **ước chung** của chúng thì được một phân số bằng phân số đã cho:
   $$\dfrac{a}{b} = \dfrac{a : n}{b : n} \quad (n \in \operatorname{ƯC}(a, b)).$$
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Phân số tối giản).** Phân số $$\dfrac{a}{b}$$ ($$b \neq 0$$) gọi là **phân số tối giản** nếu tử số và mẫu số chỉ có ước chung là $$1$$ và $$-1$$, tức là $$\operatorname{ƯCLN}(\lvert a \rvert, \lvert b \rvert) = 1$$.
</div>

Muốn rút gọn một phân số về dạng tối giản có mẫu dương, ta viết phân số đó với mẫu dương trước, rồi chia cả tử và mẫu cho $$\operatorname{ƯCLN}(\lvert a \rvert, \lvert b \rvert)$$.

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Cộng hoặc trừ cùng một số vào tử và mẫu:** Tính chất cơ bản chỉ áp dụng cho phép *nhân* và phép *chia*, không áp dụng cho phép cộng hay trừ. Chẳng hạn, $$\dfrac{1}{2} \neq \dfrac{1+3}{2+3} = \dfrac{4}{5}$$.
- **Quên đổi dấu tử khi bỏ dấu trừ ở mẫu:** Chuyển $$\dfrac{5}{-7}$$ thành $$\dfrac{5}{7}$$ là sai; phải đổi dấu cả tử và mẫu để được $$\dfrac{-5}{7}$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Viết phép chia thành phân số mẫu dương).** Viết các phép chia sau dưới dạng phân số có mẫu dương:

1. $$(-5) : 7 = \dfrac{-5}{7}$$;
2. $$4 : (-9) = \dfrac{4}{-9} = \dfrac{-4}{9}$$;
3. $$(-6) : (-11) = \dfrac{-6}{-11} = \dfrac{6}{11}$$;
4. $$0 : (-8) = \dfrac{0}{-8} = \dfrac{0}{8} = 0$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Kiểm tra bằng nhau và tìm số nguyên chưa biết).**

1. Kiểm tra $$\dfrac{-3}{4}$$ và $$\dfrac{6}{-8}$$ có bằng nhau không:
   Ta tính hai tích chéo: $$(-3) \cdot (-8) = 24$$ và $$4 \cdot 6 = 24$$. Vì hai tích bằng nhau nên $$\dfrac{-3}{4} = \dfrac{6}{-8}$$.
2. Tìm $$x \in \mathbb{Z}$$ biết $$\dfrac{x}{6} = \dfrac{-10}{12}$$:
   Từ $$x \cdot 12 = 6 \cdot (-10) = -60$$, suy ra $$x = (-60) : 12 = -5$$.
3. Tìm $$y \in \mathbb{Z}$$ biết $$\dfrac{y - 1}{4} = \dfrac{-9}{12}$$:
   Từ $$(y - 1) \cdot 12 = 4 \cdot (-9) = -36$$, suy ra $$y - 1 = (-36) : 12 = -3$$, do đó $$y = -3 + 1 = -2$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Rút gọn về phân số tối giản).** Rút gọn các phân số sau về dạng tối giản có mẫu dương:

1. $$\dfrac{-36}{48}$$: ta có $$\operatorname{ƯCLN}(36, 48) = 12$$, nên
   $$\dfrac{-36}{48} = \dfrac{-36 : 12}{48 : 12} = \dfrac{-3}{4}.$$
2. $$\dfrac{25}{-75}$$: đổi sang mẫu dương được $$\dfrac{-25}{75}$$, với $$\operatorname{ƯCLN}(25, 75) = 25$$:
   $$\dfrac{25}{-75} = \dfrac{-25}{75} = \dfrac{-25 : 25}{75 : 25} = \dfrac{-1}{3}.$$
3. $$\dfrac{-42}{-63}$$: đổi sang mẫu dương được $$\dfrac{42}{63}$$, với $$\operatorname{ƯCLN}(42, 63) = 21$$:
   $$\dfrac{-42}{-63} = \dfrac{42}{63} = \dfrac{42 : 21}{63 : 21} = \dfrac{2}{3}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Rút gọn biểu thức phân số).** Rút gọn biểu thức sau về phân số tối giản:

$$A = \dfrac{12 \cdot 7 - 12 \cdot 2}{30 \cdot 4}.$$

Đặt thừa số chung $$12$$ ở tử số trước khi nhân tính:

- Tử số: $$12 \cdot (7 - 2) = 12 \cdot 5 = 60$$.
- Mẫu số: $$30 \cdot 4 = 120$$.
- Suy ra $$A = \dfrac{60}{120} = \dfrac{60 : 60}{120 : 60} = \dfrac{1}{2}$$.
</div>

## Ứng dụng

- **Đo đạc thời gian và khối lượng:** Trong đời sống, ta thường xuyên đổi đơn vị bằng cách viết phân số rồi rút gọn về dạng tối giản cho dễ hình dung. Chẳng hạn, một tiết học $$45\text{ phút}$$ chiếm $$\dfrac{45}{60} = \dfrac{3}{4}\text{ giờ}$$; một gói bột nặng $$250\text{ g}$$ bằng $$\dfrac{250}{1000} = \dfrac{1}{4}\text{ kg}$$.
- **Chia sẻ chi phí và theo dõi tài chính:** Nếu $$4$$ bạn cùng đặt chung một đơn hàng có phí vận chuyển $$24\,000$$ đồng (khoản chi được ghi nhận là $$-24\,000$$ đồng trong sổ thu chi), phần chi của mỗi người là $$\dfrac{-24\,000}{4} = -6\,000$$ đồng.
- **Nhịp điệu âm nhạc:** Kí hiệu trường độ nốt nhạc dựa trên phép chia đôi liên tiếp của một nốt tròn: nốt trắng bằng $$\dfrac{1}{2}$$, nốt đen bằng $$\dfrac{1}{4}$$, nốt móc đơn bằng $$\dfrac{1}{8}$$. Hai nốt móc đơn ghép lại có trường độ $$\dfrac{2}{8} = \dfrac{1}{4}$$, đúng bằng một nốt đen.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa đưa phân số về mẫu dương và rút gọn tối giản]({{ site.baseurl }}/public/images/chapter14/ex_03_01_fractions_reduce.svg)

1. Viết các phép chia sau dưới dạng phân số có mẫu dương: $$(-9) : 14$$; $$\; 5 : (-12)$$; $$\; (-7) : (-10)$$.
2. Rút gọn các phân số sau về phân số tối giản: $$\dfrac{-24}{36}$$; $$\; \dfrac{18}{-45}$$; $$\; \dfrac{-28}{-49}$$.

<details markdown="1">
<summary>Đáp án</summary>

1. $$(-9) : 14 = \dfrac{-9}{14}$$; $$\quad 5 : (-12) = \dfrac{-5}{12}$$; $$\quad (-7) : (-10) = \dfrac{7}{10}$$.
2. $$\dfrac{-24}{36} = \dfrac{-24 : 12}{36 : 12} = \dfrac{-2}{3}$$; $$\quad \dfrac{18}{-45} = \dfrac{-18}{45} = \dfrac{-18 : 9}{45 : 9} = \dfrac{-2}{5}$$; $$\quad \dfrac{-28}{-49} = \dfrac{28}{49} = \dfrac{28 : 7}{49 : 7} = \dfrac{4}{7}$$.

</details>

### Bậc 2: Hiểu khái niệm

1. Trong các phân số $$\dfrac{-4}{6}$$, $$\dfrac{6}{-9}$$, $$\dfrac{-8}{-12}$$, $$\dfrac{10}{-15}$$, những phân số nào bằng phân số $$\dfrac{-2}{3}$$?
2. Giải thích vì sao một số nguyên $$a$$ bất kì cũng là một phân số, nhưng không phải phân số nào cũng là số nguyên.

<details markdown="1">
<summary>Đáp án</summary>

1. Rút gọn từng phân số: $$\dfrac{-4}{6} = \dfrac{-2}{3}$$; $$\; \dfrac{6}{-9} = \dfrac{-2}{3}$$; $$\; \dfrac{-8}{-12} = \dfrac{2}{3}$$; $$\; \dfrac{10}{-15} = \dfrac{-2}{3}$$. Vậy các phân số bằng $$\dfrac{-2}{3}$$ là $$\dfrac{-4}{6}$$, $$\dfrac{6}{-9}$$ và $$\dfrac{10}{-15}$$.
2. Mọi số nguyên $$a$$ đều viết được dưới dạng $$\dfrac{a}{1}$$ (tử và mẫu đều là số nguyên, mẫu khác $$0$$) nên là phân số. Ngược lại, nhiều phân số như $$\dfrac{3}{4}$$ có tử không chia hết cho mẫu nên không phải là số nguyên.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Tìm tất cả các số nguyên $$x$$ sao cho $$\dfrac{x}{4} = \dfrac{9}{x}$$.
2. Tìm các số nguyên $$n$$ để phân số $$P = \dfrac{5}{n - 2}$$ có giá trị là một số nguyên.

<details markdown="1">
<summary>Đáp án</summary>

1. Điều kiện $$x \neq 0$$. Từ $$\dfrac{x}{4} = \dfrac{9}{x}$$ suy ra $$x \cdot x = 4 \cdot 9 = 36$$, tức là $$x^2 = 36$$. Vì $$x \in \mathbb{Z}$$ nên $$x = 6$$ hoặc $$x = -6$$.
2. Để $$P = \dfrac{5}{n - 2}$$ là số nguyên thì $$n - 2 \in \operatorname{Ư}(5) = \{-5; -1; 1; 5\}$$. Giải từng trường hợp ta được $$n \in \{-3; 1; 3; 7\}$$ (đều thỏa mãn $$n - 2 \neq 0$$).

</details>

### Bậc 4: So sánh và Tư duy phản biện

Khi rút gọn biểu thức $$\dfrac{3 + 6}{3 \cdot 5}$$, bạn Hùng gạch bỏ số $$3$$ ở tử và mẫu để kết luận $$\dfrac{3 + 6}{3 \cdot 5} = \dfrac{6}{5}$$. Lập luận của bạn Hùng đúng hay sai? Nếu sai, hãy giải thích lỗi sai và tính lại kết quả đúng.

<details markdown="1">
<summary>Đáp án</summary>

Lập luận của bạn Hùng là **sai**. Số $$3$$ trên tử là một *số hạng* của phép cộng $$3 + 6$$, không phải *thừa số chung* của cả tử số, nên không thể rút gọn trực tiếp với thừa số $$3$$ ở mẫu.

Cách làm đúng: $$\dfrac{3 + 6}{3 \cdot 5} = \dfrac{9}{15} = \dfrac{9 : 3}{15 : 3} = \dfrac{3}{5}$$ (hoặc $$\dfrac{3 \cdot (1 + 2)}{3 \cdot 5} = \dfrac{3}{5}$$).

</details>

### Bậc 5: Khám phá mở rộng

1. Người Ai Cập cổ đại (khoảng $$1650$$ TCN, ghi chép trên giấy cói Rhind) thường chỉ viết phân số dưới dạng tổng các phân số có tử số bằng $$1$$ khác nhau (gọi là phân số đơn vị), ví dụ $$\dfrac{2}{3} = \dfrac{1}{2} + \dfrac{1}{6}$$. Em hãy thử biểu diễn $$\dfrac{3}{4}$$ và $$\dfrac{5}{6}$$ thành tổng các phân số đơn vị khác nhau.
2. Hãy tìm một phân số bằng phân số $$\dfrac{-3}{5}$$ sao cho tổng của tử và mẫu bằng $$14$$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Viết các phân số sau dưới dạng phân số có mẫu dương: $$\dfrac{7}{-13}$$; $$\dfrac{-8}{-15}$$; $$\dfrac{0}{-5}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{7}{-13} = \dfrac{-7}{13}$$; $$\quad \dfrac{-8}{-15} = \dfrac{8}{15}$$; $$\quad \dfrac{0}{-5} = \dfrac{0}{5} = 0$$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm số nguyên $$x$$ biết $$\dfrac{-4}{9} = \dfrac{12}{x}$$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $$(-4) \cdot x = 9 \cdot 12 = 108 \implies x = 108 : (-4) = -27$$.

</details>

**Bài tập 3 (Vận dụng).** Rút gọn biểu thức $$\dfrac{15 \cdot 8 - 15 \cdot 3}{35 \cdot 2}$$ về phân số tối giản.

<details markdown="1">
<summary>Đáp án</summary>

Tử số: $$15 \cdot (8 - 3) = 15 \cdot 5 = 75$$. Mẫu số: $$35 \cdot 2 = 70$$.
Ta có $$\dfrac{75}{70} = \dfrac{75 : 5}{70 : 5} = \dfrac{15}{14}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Phân số $$\dfrac{a}{b}$$ ($$a, b \in \mathbb{Z}, b \neq 0$$) biểu diễn thương của phép chia $$a : b$$.
- Hai phân số bằng nhau khi và chỉ khi tích chéo bằng nhau: $$\dfrac{a}{b} = \dfrac{c}{d} \iff a \cdot d = b \cdot c$$.
- Nhân hoặc chia cả tử và mẫu cho cùng một số nguyên khác $$0$$ (là ước chung nếu chia) không làm thay đổi giá trị phân số.
- Để rút gọn về phân số tối giản có mẫu dương, đổi dấu mẫu thành dương rồi chia cả tử và mẫu cho $$\operatorname{ƯCLN}(\lvert a \rvert, \lvert b \rvert)$$.
</div>
