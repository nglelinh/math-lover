---
layout: post
title: "Luỹ thừa với số mũ tự nhiên của một số hữu tỉ"
chapter: '19'
order: 3
lang: vi
categories:
- chapter19
lesson_type: required
excerpt: "Định nghĩa luỹ thừa số hữu tỉ, các quy tắc nhân chia hai luỹ thừa cùng cơ số, luỹ thừa của luỹ thừa, tích và thương."
---

Ở lớp 6 ta đã quen với $$2^5$$ hay $$10^3$$. Khi cơ số không còn là số nguyên mà là phân số như $$\left(\dfrac{1}{2}\right)^{10}$$ hay $$\left(-0{,}5\right)^4$$, các quy tắc luỹ thừa giúp rút gọn phép tính hàng chục bước xuống còn vài dòng.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính luỹ thừa với số mũ tự nhiên của một số hữu tỉ âm hoặc dương;
- vận dụng năm công thức luỹ thừa: nhân/chia cùng cơ số, luỹ thừa của luỹ thừa, luỹ thừa của một tích và một thương;
- rút gọn các biểu thức phân số chứa nhiều luỹ thừa bằng cách đưa về cùng cơ số nhỏ nhất.

</div>

## Bài toán mở đầu

Gấp đôi một tờ giấy mỏng dày $$0{,}1\text{ mm}$$. Sau $$1$$ lần gấp, độ dày tăng gấp đôi; sau $$2$$ lần gấp, độ dày gấp $$4$$ lần; mỗi lần gấp tiếp theo, bề dày lại nhân thêm $$2$$. Trong một thí nghiệm khác, một quả bóng cao su được thả từ độ cao $$16\text{ m}$$, mỗi lần chạm đất lại nảy lên độ cao bằng $$\dfrac{1}{2}$$ lần trước đó: lần thứ nhất đạt $$16 \cdot \dfrac{1}{2}$$, lần thứ hai đạt $$16 \cdot \left(\dfrac{1}{2}\right)^2$$, lần thứ năm đạt $$16 \cdot \left(\dfrac{1}{2}\right)^5$$.

Tương tự như phép nhân là cách viết gọn của phép cộng nhiều số hạng giống nhau, **luỹ thừa** là cách viết gọn của phép nhân nhiều thừa số hữu tỉ giống nhau.

**Câu hỏi:** Làm thế nào để tính nhanh các tích lặp lại của phân số và số thập phân âm dương như $$\left(-\dfrac{2}{3}\right)^4$$, hoặc rút gọn gọn nhẹ những biểu thức đồ sộ kiểu $$\dfrac{4^5 \cdot 9^4}{6^8}$$ mà không cần nhân tung ra các số hàng triệu?

## Trực giác và Khám phá

Ba ý tưởng trực quan giúp em nắm trọn quy tắc luỹ thừa mà không phải học vẹt:

- **Vì sao số âm mũ chẵn lại dương, mũ lẻ lại âm?** Hai dấu trừ nhân với nhau tạo thành một dấu cộng: $$(-1) \cdot (-1) = +1$$. Với số mũ chẵn, mọi thừa số âm đều ghép cặp vừa khít nên kết quả dương. Với số mũ lẻ, sau khi ghép cặp hết vẫn dư ra đúng $$1$$ thừa số mang dấu trừ, kéo toàn bộ tích về âm.
- **Vì sao quy ước $$x^0 = 1$$ (với $$x \neq 0$$)?** Hãy nhìn dãy số mũ giảm dần của $$x$$: $$x^3 \to x^2 \to x^1$$. Mỗi lần giảm số mũ đi $$1$$, ta chia cho $$x$$. Vậy giảm tiếp từ $$x^1$$ xuống $$x^0$$, ta thực hiện phép chia $$x^1 : x = 1$$.
- **Bí quyết "phá" biểu thức luỹ thừa phức tạp:** Các số như $$4, 6, 8, 9, 12, 15$$ đều là hợp số. Khi tách chúng về các **cơ số nguyên tố** ($$4 = 2^2$$, $$6 = 2 \cdot 3$$, $$9 = 3^2$$, $$15 = 3 \cdot 5$$), tử và mẫu sẽ lộ ra cùng cơ số để triệt tiêu ngay lập tức.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Luỹ thừa với số mũ tự nhiên).** Với số hữu tỉ $$x$$ và số tự nhiên $$n > 1$$:

$$x^n = \underbrace{x \cdot x \cdot \ldots \cdot x}_{n\text{ thừa số}}.$$

Trong đó $$x$$ là **cơ số**, $$n$$ là **số mũ**. Quy ước: $$x^1 = x$$, và với $$x \neq 0$$ thì $$x^0 = 1$$.
</div>

Nếu $$x = \dfrac{a}{b}$$ ($$b \neq 0$$), thì $$\left(\dfrac{a}{b}\right)^n = \dfrac{a^n}{b^n}$$. Đặc biệt, với số hữu tỉ âm:
- Luỹ thừa bậc **chẵn** của số âm là số **dương**;
- Luỹ thừa bậc **lẻ** của số âm là số **âm**.

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Năm quy tắc luỹ thừa).** Với $$x, y \in \mathbb{Q}$$ và $$m, n \in \mathbb{N}$$:

1. **Nhân hai luỹ thừa cùng cơ số:** $$x^m \cdot x^n = x^{m + n}$$.
2. **Chia hai luỹ thừa cùng cơ số** ($$x \neq 0, m \ge n$$): $$x^m : x^n = x^{m - n}$$.
3. **Luỹ thừa của luỹ thừa:** $$\left(x^m\right)^n = x^{m \cdot n}$$.
4. **Luỹ thừa của một tích:** $$(x \cdot y)^n = x^n \cdot y^n$$.
5. **Luỹ thừa của một thương** ($$y \neq 0$$): $$\left(\dfrac{x}{y}\right)^n = \dfrac{x^n}{y^n}$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý lỗi sai thường gặp.**

- **Phân biệt $$(-2)^4$$ và $$-2^4$$:** Dấu ngoặc quyết định cơ số! $$(-2)^4 = (-2)(-2)(-2)(-2) = 16$$, còn $$-2^4 = -(2^4) = -16$$. Với phân số cũng vậy: $$\left(\dfrac{2}{3}\right)^2 = \dfrac{4}{9}$$, không phải $$\dfrac{2^2}{3} = \dfrac{4}{3}$$!
- **Nhầm cộng và nhân số mũ:** $$x^2 \cdot x^3 = x^{2+3} = x^5$$, còn $$\left(x^2\right)^3 = x^{2 \cdot 3} = x^6$$.
- **Tuyệt đối không tách luỹ thừa của tổng:** $$(x + y)^n \neq x^n + y^n$$. Chẳng hạn $$(1 + 2)^2 = 9$$, còn $$1^2 + 2^2 = 5$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính giá trị luỹ thừa).** Tính:
$$\left(-\dfrac{2}{3}\right)^2, \qquad \left(-\dfrac{2}{3}\right)^3, \qquad \left(-0{,}5\right)^4, \qquad \left(-2026\right)^0.$$

**Lời giải:**
- $$\left(-\dfrac{2}{3}\right)^2 = \dfrac{(-2)^2}{3^2} = \dfrac{4}{9}$$ (mũ chẵn nên kết quả dương).
- $$\left(-\dfrac{2}{3}\right)^3 = \dfrac{(-2)^3}{3^3} = -\dfrac{8}{27}$$ (mũ lẻ nên kết quả âm).
- $$\left(-0{,}5\right)^4 = \left(-\dfrac{1}{2}\right)^4 = \dfrac{(-1)^4}{2^4} = \dfrac{1}{16}$$.
- $$\left(-2026\right)^0 = 1$$ (vì cơ số khác $$0$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dùng quy tắc cùng cơ số và luỹ thừa tầng).** Viết kết quả dưới dạng một luỹ thừa rồi tính giá trị:
1. $$\left[\left(-\dfrac{1}{2}\right)^2\right]^3$$; $$\qquad$$ 2. $$\left(\dfrac{3}{4}\right)^5 \cdot \left(\dfrac{3}{4}\right)^2 : \left(\dfrac{3}{4}\right)^4$$.

**Lời giải:**
1. Áp dụng $$\left(x^m\right)^n = x^{m \cdot n}$$:
   $$\left[\left(-\dfrac{1}{2}\right)^2\right]^3 = \left(-\dfrac{1}{2}\right)^{2 \cdot 3} = \left(-\dfrac{1}{2}\right)^6 = \dfrac{1}{64}.$$
2. Áp dụng nhân và chia cùng cơ số:
   $$\left(\dfrac{3}{4}\right)^5 \cdot \left(\dfrac{3}{4}\right)^2 : \left(\dfrac{3}{4}\right)^4 = \left(\dfrac{3}{4}\right)^{5 + 2 - 4} = \left(\dfrac{3}{4}\right)^3 = \dfrac{27}{64}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Rút gọn phân số bằng cách đưa về cơ số nguyên tố).** Rút gọn:
$$A = \dfrac{4^5 \cdot 9^4}{6^8} \qquad \text{và} \qquad B = \dfrac{8^3 \cdot 15^4}{12^4 \cdot 5^3}.$$

**Lời giải:**
- Phân tích $$4 = 2^2$$, $$9 = 3^2$$, $$6 = 2 \cdot 3$$:
  $$A = \dfrac{(2^2)^5 \cdot (3^2)^4}{(2 \cdot 3)^8} = \dfrac{2^{10} \cdot 3^8}{2^8 \cdot 3^8} = 2^{10 - 8} \cdot 1 = 2^2 = 4.$$
- Phân tích $$8 = 2^3$$, $$15 = 3 \cdot 5$$, $$12 = 2^2 \cdot 3$$:
  $$B = \dfrac{(2^3)^3 \cdot (3 \cdot 5)^4}{(2^2 \cdot 3)^4 \cdot 5^3} = \dfrac{2^9 \cdot 3^4 \cdot 5^4}{2^8 \cdot 3^4 \cdot 5^3} = 2^{9 - 8} \cdot 1 \cdot 5^{4 - 3} = 2 \cdot 5 = 10.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm số tự nhiên $$n$$ hoặc tìm $$x$$).**
1. Tìm $$n \in \mathbb{N}$$ biết: $$\left(\dfrac{2}{3}\right)^n = \dfrac{16}{81}$$.
2. Tìm $$x \in \mathbb{Q}$$ biết: $$\left(x - \dfrac{1}{2}\right)^3 = -\dfrac{8}{27}$$.

**Lời giải:**
1. Vì $$16 = 2^4$$ và $$81 = 3^4$$ nên $$\dfrac{16}{81} = \left(\dfrac{2}{3}\right)^4$$. Từ $$\left(\dfrac{2}{3}\right)^n = \left(\dfrac{2}{3}\right)^4$$, suy ra $$n = 4$$.
2. Vì $$-\dfrac{8}{27} = \left(-\dfrac{2}{3}\right)^3$$, nên:
   $$x - \dfrac{1}{2} = -\dfrac{2}{3} \implies x = -\dfrac{2}{3} + \dfrac{1}{2} = -\dfrac{4}{6} + \dfrac{3}{6} = -\dfrac{1}{6}.$$
</div>

## Ứng dụng

Luỹ thừa số hữu tỉ là công cụ mô tả mọi quá trình tăng trưởng hoặc suy giảm theo tỉ lệ cố định:

- **Tài chính (Lãi kép):** Nếu gửi $$10$$ triệu đồng vào ngân hàng với lãi suất $$6\%/\text{năm}$$ ($$0{,}06$$) và nhập lãi vào vốn mỗi năm, sau $$n$$ năm số tiền nhận được là $$10 \cdot (1 + 0{,}06)^n = 10 \cdot (1{,}06)^n$$ triệu đồng.
- **Tin học:** Bộ nhớ máy tính tính theo luỹ thừa của $$2$$: $$1\text{ KiB} = 2^{10} = 1024\text{ byte}$$, $$1\text{ MiB} = (2^{10})^2 = 2^{20}\text{ byte}$$. Khi nén ảnh hoặc âm thanh, độ phân giải giảm theo các luỹ thừa của $$\dfrac{1}{2}$$.
- **Sinh học và Vật lý:** Một tế bào phân đôi sau mỗi $$20$$ phút sẽ tạo ra $$2^n$$ tế bào sau $$n$$ chu kì; ngược lại, ánh sáng đi qua $$n$$ tấm kính lọc mờ (mỗi tấm giữ lại $$\dfrac{3}{4}$$ cường độ sáng) sẽ còn lại $$\left(\dfrac{3}{4}\right)^n$$ cường độ ban đầu.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa quy tắc dấu luỹ thừa số hữu tỉ]({{ site.baseurl }}/public/images/chapter19/ex_08_03_rational_pow.svg)

1. Tính giá trị các luỹ thừa sau:
   a) $$\left(-\dfrac{3}{4}\right)^3$$; $$\quad$$ b) $$\left(-1{,}2\right)^2$$; $$\quad$$ c) $$\left(\dfrac{2026}{2027}\right)^0$$; $$\quad$$ d) $$\left(-1\dfrac{1}{2}\right)^4$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$-\dfrac{27}{64}$$; $$\quad$$ b) $$1{,}44$$; $$\quad$$ c) $$1$$; $$\quad$$ d) $$\left(-\dfrac{3}{2}\right)^4 = \dfrac{81}{16}$$.

</details>

2. Viết các biểu thức sau dưới dạng một luỹ thừa:
   a) $$\left(-\dfrac{2}{5}\right)^3 \cdot \left(-\dfrac{2}{5}\right)^4$$; $$\quad$$ b) $$\left(0{,}7\right)^9 : \left(0{,}7\right)^3$$; $$\quad$$ c) $$\left[\left(\dfrac{1}{3}\right)^4\right]^2$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$\left(-\dfrac{2}{5}\right)^7$$; $$\quad$$ b) $$\left(0{,}7\right)^6$$; $$\quad$$ c) $$\left(\dfrac{1}{3}\right)^8$$.

</details>

### Bậc 2: Hiểu khái niệm

1. So sánh giá trị của $$-3^4$$ và $$(-3)^4$$; của $$-\left(\dfrac{1}{2}\right)^3$$ và $$\left(-\dfrac{1}{2}\right)^3$$.

<details markdown="1">
<summary>Đáp án</summary>

- $$-3^4 = -81$$, còn $$(-3)^4 = 81$$, nên $$-3^4 < (-3)^4$$.
- $$-\left(\dfrac{1}{2}\right)^3 = -\dfrac{1}{8}$$ và $$\left(-\dfrac{1}{2}\right)^3 = -\dfrac{1}{8}$$, nên hai biểu thức này **bằng nhau** (vì số mũ $$3$$ là số lẻ).

</details>

2. Dùng quy tắc luỹ thừa của một tích hoặc một thương theo chiều ngược lại để tính nhanh:
   $$P = 12^3 \cdot \left(\dfrac{1}{6}\right)^3 \qquad \text{và} \qquad Q = \dfrac{15^4}{3^4}.$$

<details markdown="1">
<summary>Đáp án</summary>

- $$P = \left(12 \cdot \dfrac{1}{6}\right)^3 = 2^3 = 8$$.
- $$Q = \left(\dfrac{15}{3}\right)^4 = 5^4 = 625$$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Rút gọn biểu thức:
   $$C = \dfrac{27^2 \cdot 8^5}{6^6 \cdot 32^2}.$$

<details markdown="1">
<summary>Đáp án</summary>

Đưa về cơ số nguyên tố $$2$$ và $$3$$:
$$27^2 = (3^3)^2 = 3^6$$; $$8^5 = (2^3)^5 = 2^{15}$$; $$6^6 = 2^6 \cdot 3^6$$; $$32^2 = (2^5)^2 = 2^{10}$$.

$$C = \dfrac{3^6 \cdot 2^{15}}{2^6 \cdot 3^6 \cdot 2^{10}} = \dfrac{2^{15} \cdot 3^6}{2^{16} \cdot 3^6} = \dfrac{1}{2}.$$

</details>

2. So sánh $$2^{300}$$ và $$3^{200}$$ mà không dùng máy tính.

<details markdown="1">
<summary>Đáp án</summary>

Đưa cả hai luỹ thừa về cùng số mũ $$100$$:

$$2^{300} = (2^3)^{100} = 8^{100}, \qquad 3^{200} = (3^2)^{100} = 9^{100}.$$

Vì $$8 < 9$$ nên $$8^{100} < 9^{100}$$, suy ra $$2^{300} < 3^{200}$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Bạn Khoa làm bài rút gọn $$\left(2^3\right)^2$$ và viết $$\left(2^3\right)^2 = 2^{3^2} = 2^9 = 512$$. Bạn Khoa đã nhầm lẫn giữa hai biểu thức nào? Kết quả đúng phải là bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

Bạn Khoa nhầm $$\left(2^3\right)^2$$ (luỹ thừa của luỹ thừa, lấy $$3 \cdot 2 = 6$$) với $$2^{(3^2)}$$ (tính tầng mũ $$3^2 = 9$$ trước).

Kết quả đúng là $$\left(2^3\right)^2 = 2^{3 \cdot 2} = 2^6 = 64$$.

</details>

2. Giả sử một loại vi khuẩn tăng gấp đôi sau mỗi giờ. Lúc đầu có $$1$$ con vi khuẩn, sau $$10$$ giờ có $$2^{10}$$ con. Nếu ta tăng tốc độ nhân đôi lên gấp ba (mỗi giờ tăng gấp $$3$$ lần) trong $$6$$ giờ, trường hợp nào tạo ra nhiều vi khuẩn hơn?

<details markdown="1">
<summary>Đáp án</summary>

- Trường hợp 1: $$2^{10} = 1024$$ con.
- Trường hợp 2: $$3^6 = 729$$ con.

Vậy nhân đôi trong $$10$$ giờ tạo ra nhiều vi khuẩn hơn ($$1024 > 729$$).

</details>

### Bậc 5: Khám phá mở rộng

1. Từ quy tắc chia hai luỹ thừa cùng cơ số $$x^m : x^n = x^{m - n}$$, điều gì xảy ra nếu ta thử cho $$m < n$$, chẳng hạn $$2^3 : 2^5 = \dfrac{8}{32} = \dfrac{1}{4} = \dfrac{1}{2^2}$$? Theo em, kí hiệu $$2^{-2}$$ nên được hiểu như thế nào (kiến thức lớp trên)?
2. Với quả bóng cao su nảy cao $$\left(\dfrac{1}{2}\right)^n$$ độ cao ban đầu ở lần thứ $$n$$, liệu quả bóng có bao giờ đạt độ cao bằng $$0$$ tuyệt đối về mặt toán học không, và tổng quãng đường đi được của nó có vượt quá một con số hữu hạn nào không?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Viết kết quả dưới dạng một luỹ thừa: a) $$\left(\dfrac{3}{5}\right)^4 \cdot \left(\dfrac{3}{5}\right)^3$$; b) $$\left(-0{,}2\right)^7 : \left(-0{,}2\right)^5$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$\left(\dfrac{3}{5}\right)^{4 + 3} = \left(\dfrac{3}{5}\right)^7$$.
b) $$\left(-0{,}2\right)^{7 - 5} = \left(-0{,}2\right)^2 = 0{,}04$$.

</details>

**Bài tập 2 (Thông hiểu).** Tính nhanh: $$8^4 \cdot \left(\dfrac{1}{4}\right)^4$$.

<details markdown="1">
<summary>Đáp án</summary>

Dùng quy tắc $$(x \cdot y)^n = x^n \cdot y^n$$ theo chiều ngược lại:
$$8^4 \cdot \left(\dfrac{1}{4}\right)^4 = \left(8 \cdot \dfrac{1}{4}\right)^4 = 2^4 = 16$$.

</details>

**Bài tập 3 (Vận dụng).** Tìm số tự nhiên $$n$$ biết $$\left(\dfrac{1}{2}\right)^n = \dfrac{1}{64}$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$64 = 2^6$$ nên $$\dfrac{1}{64} = \left(\dfrac{1}{2}\right)^6$$. Suy ra $$n = 6$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Định nghĩa và dấu:** $$x^n$$ là tích của $$n$$ thừa số $$x$$, với $$x^1 = x$$ và $$x^0 = 1$$ ($$x \neq 0$$). Số âm mũ chẵn ra dương, mũ lẻ ra âm.
- **Quy tắc cùng cơ số:** Nhân thì **cộng** số mũ ($$x^m \cdot x^n = x^{m+n}$$), chia thì **trừ** số mũ ($$x^m : x^n = x^{m-n}$$), luỹ thừa của luỹ thừa thì **nhân** số mũ ($$\left(x^m\right)^n = x^{mn}$$).
- **Quy tắc cùng số mũ:** $$(xy)^n = x^n y^n$$ và $$\left(\dfrac{x}{y}\right)^n = \dfrac{x^n}{y^n}$$; khi rút gọn phân số phức tạp, hãy phân tích các cơ số về thừa số nguyên tố.
</div>
