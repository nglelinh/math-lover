---
layout: post
title: "Cộng, trừ, nhân, chia số hữu tỉ"
chapter: '19'
order: 2
lang: vi
categories:
- chapter19
lesson_type: required
excerpt: "Quy tắc cộng, trừ, nhân, chia số hữu tỉ và cách vận dụng tính chất giao hoán, kết hợp, phân phối để tính nhanh."
---

Mọi số hữu tỉ đều viết được dưới dạng phân số, nên bốn phép tính trên tập $$\mathbb{Q}$$ thừa hưởng toàn bộ quy tắc cộng, trừ, nhân, chia phân số, kết hợp với quy tắc dấu của số nguyên.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện thành thạo phép cộng, trừ, nhân, chia hai số hữu tỉ viết dưới dạng phân số hoặc số thập phân;
- biết chọn dạng viết (phân số hay thập phân) thuận lợi nhất cho từng phép tính;
- áp dụng tính chất giao hoán, kết hợp, phân phối để tính hợp lí.

</div>

## Bài toán mở đầu

Trong mùa mưa bão, trạm thủy văn ghi nhận mực nước sông Hồng thay đổi qua ba ngày liên tiếp: ngày thứ nhất dâng lên $$+0{,}45\text{ m}$$, ngày thứ hai tiếp tục tăng thêm $$\dfrac{3}{5}\text{ m}$$, nhưng đến ngày thứ ba nước rút xuống $$-\dfrac{3}{4}\text{ m}$$. Sau đó, trong $$1{,}5$$ giờ tiếp theo, mực nước rút đều tổng cộng $$-0{,}9\text{ m}$$.

Để tính tổng mức thay đổi mực nước sau ba ngày và tìm tốc độ nước rút mỗi giờ ở giai đoạn cuối, ta phải phối hợp cả số thập phân lẫn phân số mang dấu dương và âm.

**Câu hỏi:** Khi một biểu thức có cả số thập phân lẫn phân số âm dương, ta nên giữ nguyên số thập phân hay đổi tất cả về phân số để kết quả luôn chính xác tuyệt đối?

## Trực giác và Khám phá

Hãy hình dung mỗi phép tính trên tập $$\mathbb{Q}$$ thông qua ý nghĩa trực quan của nó:

- **Tại sao cộng, trừ phải quy đồng mẫu dương?** Khi em cộng $$\dfrac{1}{4}$$ và $$\dfrac{1}{6}$$, hai phân số đang dùng hai "thước chia" khác nhau (một thước chia $$4$$ phần, một thước chia $$6$$ phần). Quy đồng về mẫu chung $$12$$ giống như đổi cả hai về cùng một đơn vị đo $$\dfrac{1}{12}$$, nhờ đó ta chỉ cần cộng hai tử số lại với nhau.
- **Tại sao chia cho $$\dfrac{c}{d}$$ lại là nhân với $$\dfrac{d}{c}$$?** Hãy hỏi: *"Có bao nhiêu phần $$\dfrac{1}{3}$$ nằm trong $$2$$ đơn vị?"* Vì mỗi đơn vị có $$3$$ phần $$\dfrac{1}{3}$$, nên $$2$$ đơn vị có $$2 \cdot 3 = 6$$ phần. Tương tự, chia cho $$\dfrac{c}{d}$$ chính là nhân với số nghịch đảo $$\dfrac{d}{c}$$.
- **Khi nào giữ thập phân, khi nào đổi về phân số?** Nếu mọi số đều có mẫu chỉ chứa thừa số nguyên tố $$2$$ hoặc $$5$$ (như $$0{,}25 = \dfrac{1}{4}$$ hay $$0{,}4 = \dfrac{2}{5}$$), ta có thể tính bằng số thập phân rất gọn. Ngược lại, chỉ cần xuất hiện một phân số có mẫu $$3, 7, 9, 11, \ldots$$ như $$\dfrac{1}{3} = 0{,}333\ldots$$, việc đổi sang số thập phân sẽ bị **làm tròn gây sai số**. Khi đó, **đổi hết về phân số** là lựa chọn an toàn duy nhất!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Quy tắc 1 (Cộng, trừ số hữu tỉ).** Viết hai số hữu tỉ dưới dạng hai phân số có cùng mẫu dương $$\dfrac{a}{m}$$ và $$\dfrac{b}{m}$$ ($$m > 0$$), khi đó:

$$\dfrac{a}{m} + \dfrac{b}{m} = \dfrac{a + b}{m}, \qquad \dfrac{a}{m} - \dfrac{b}{m} = \dfrac{a - b}{m}.$$
</div>

Phép cộng số hữu tỉ giữ nguyên đầy đủ các tính chất quen thuộc với mọi $$x, y, z \in \mathbb{Q}$$:
- **Giao hoán:** $$x + y = y + x$$.
- **Kết hợp:** $$(x + y) + z = x + (y + z)$$.
- **Cộng với số $$0$$:** $$x + 0 = 0 + x = x$$.
- **Cộng với số đối:** $$x + (-x) = 0$$.

<div class="textbook-definition" markdown="1">
**Quy tắc 2 (Nhân, chia số hữu tỉ).** Với $$x = \dfrac{a}{b}$$ và $$y = \dfrac{c}{d}$$ ($$b, d \neq 0$$):

$$x \cdot y = \dfrac{a \cdot c}{b \cdot d}, \qquad x : y = \dfrac{a}{b} \cdot \dfrac{d}{c} = \dfrac{a \cdot d}{b \cdot c} \quad (y \neq 0).$$
</div>

Phép nhân số hữu tỉ cũng có đủ bốn tính chất với mọi $$x, y, z \in \mathbb{Q}$$:
- **Giao hoán:** $$x \cdot y = y \cdot x$$.
- **Kết hợp:** $$(x \cdot y) \cdot z = x \cdot (y \cdot z)$$.
- **Nhân với số $$1$$:** $$x \cdot 1 = 1 \cdot x = x$$.
- **Số nghịch đảo:** Với mọi $$x \neq 0$$, tồn tại số nghịch đảo $$\dfrac{1}{x}$$ sao cho $$x \cdot \dfrac{1}{x} = 1$$.
- **Tính chất phân phối của phép nhân đối với phép cộng:** $$x \cdot (y + z) = x \cdot y + x \cdot z$$.

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý lỗi sai thường gặp.**

- **Làm tròn sớm số thập phân vô hạn tuần hoàn:** Ví dụ $$\dfrac{1}{3} \cdot 3 = 1$$, nhưng nếu bấm hoặc đổi $$\dfrac{1}{3} \approx 0{,}33$$ rồi nhân $$3$$ lại ra $$0{,}99$$! Luôn giữ dạng phân số $$\dfrac{1}{3}$$ khi tính toán.
- **Nhầm tính chất phân phối với phép chia:** Ta có $$(a + b) : c = a : c + b : c$$ (chia một tổng cho một số — đúng vì tương đương $$(a + b) \cdot \dfrac{1}{c}$$), nhưng **tuyệt đối không** viết $$c : (a + b) = c : a + c : b$$!
- **Nhầm dấu khi nhân hoặc chia hai số âm:** Tích hoặc thương của hai số hữu tỉ **cùng dấu** luôn **dương**, còn **trái dấu** luôn **âm**.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Cộng, trừ hỗn hợp phân số và số thập phân).** Tính:
$$-0{,}75 + \dfrac{5}{6}.$$

**Lời giải:**
Vì mẫu số $$6$$ có thừa số nguyên tố $$3$$, nên $$\dfrac{5}{6}$$ là số thập phân vô hạn tuần hoàn. Ta đổi $$-0{,}75$$ về phân số rồi quy đồng mẫu chung $$12$$:

$$-0{,}75 + \dfrac{5}{6} = \dfrac{-3}{4} + \dfrac{5}{6} = \dfrac{-9}{12} + \dfrac{10}{12} = \dfrac{1}{12}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính hợp lí bằng giao hoán và kết hợp).** Tính giá trị biểu thức:
$$S = \dfrac{3}{7} + \left(-1{,}25\right) + \dfrac{4}{7} - 0{,}75.$$

**Lời giải:**
Nhóm các phân số cùng mẫu $$7$$ và nhóm các số thập phân tròn chẵn với nhau:

$$S = \left(\dfrac{3}{7} + \dfrac{4}{7}\right) - (1{,}25 + 0{,}75) = \dfrac{7}{7} - 2 = 1 - 2 = -1.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Nhân, chia liên tiếp số hữu tỉ).** Tính:
$$\left(-\dfrac{3}{5}\right) \cdot \dfrac{10}{9} : \left(-0{,}5\right).$$

**Lời giải:**
Thực hiện từ trái sang phải, rút gọn chéo trước khi nhân và đổi $$-0{,}5 = -\dfrac{1}{2}$$:

$$\left(-\dfrac{3}{5}\right) \cdot \dfrac{10}{9} : \left(-0{,}5\right) = \left(-\dfrac{2}{3}\right) : \left(-\dfrac{1}{2}\right) = \left(-\dfrac{2}{3}\right) \cdot (-2) = \dfrac{4}{3}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Vận dụng tính chất phân phối để tính nhanh).** Tính:
$$P = \dfrac{7}{12} \cdot \left(-\dfrac{3}{5}\right) + \dfrac{7}{12} \cdot \left(-\dfrac{2}{5}\right) \qquad \text{và} \qquad Q = \left(\dfrac{1}{3} + \dfrac{1}{2}\right) : \dfrac{5}{6} - \dfrac{3}{4}.$$

**Lời giải:**
- Với $$P$$, đặt thừa số chung $$\dfrac{7}{12}$$ ra ngoài:
  $$P = \dfrac{7}{12} \cdot \left(-\dfrac{3}{5} - \dfrac{2}{5}\right) = \dfrac{7}{12} \cdot (-1) = -\dfrac{7}{12}.$$
- Với $$Q$$, tính trong ngoặc trước rồi chia (nhân nghịch đảo):
  $$Q = \left(\dfrac{2}{6} + \dfrac{3}{6}\right) : \dfrac{5}{6} - \dfrac{3}{4} = \dfrac{5}{6} \cdot \dfrac{6}{5} - \dfrac{3}{4} = 1 - \dfrac{3}{4} = \dfrac{1}{4}.$$
</div>

## Ứng dụng

Bốn phép tính với số hữu tỉ là nền tảng cho hầu hết các tính toán hằng ngày:

- **Tài chính cá nhân:** Khi theo dõi thu chi theo tuần (chẳng hạn thu $$+1{,}5$$ triệu, chi $$-\dfrac{3}{4}$$ triệu cho tiền sách, chia đều hóa đơn ăn uống $$240$$ nghìn đồng cho $$4$$ người), các phép cộng trừ âm dương và chia phân số giúp xác định chính xác số dư ròng.
- **Khoa học và chuyển động:** Tính vận tốc trung bình trên nhiều chặng đường có độ dài và thời gian là phân số hoặc số thập phân (ví dụ $$v_{\text{tb}} = \dfrac{s_1 + s_2}{t_1 + t_2}$$), hoặc tính nồng độ dung dịch khi trộn hai bình hóa chất.
- **Ẩm thực và xây dựng:** Khi điều chỉnh công thức làm bánh từ $$4$$ phần ăn lên $$6$$ phần ăn (nhân mọi nguyên liệu với $$\dfrac{6}{4} = 1{,}5$$), hoặc chia đều thanh gỗ dài $$2{,}4\text{ m}$$ thành các đoạn $$\dfrac{3}{10}\text{ m}$$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa bốn phép tính cộng, trừ, nhân, chia số hữu tỉ]({{ site.baseurl }}/public/images/chapter19/ex_08_02_rational_ops.svg)

1. Tính:
   a) $$\dfrac{-5}{8} + \dfrac{7}{12}$$; $$\quad$$ b) $$1{,}25 - \dfrac{5}{6}$$; $$\quad$$ c) $$\left(-\dfrac{4}{9}\right) \cdot \left(-1{,}5\right)$$; $$\quad$$ d) $$\left(-\dfrac{7}{10}\right) : \dfrac{14}{15}$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$\dfrac{-15}{24} + \dfrac{14}{24} = -\dfrac{1}{24}$$.

b) $$\dfrac{5}{4} - \dfrac{5}{6} = \dfrac{15}{12} - \dfrac{10}{12} = \dfrac{5}{12}$$.

c) $$\left(-\dfrac{4}{9}\right) \cdot \left(-\dfrac{3}{2}\right) = \dfrac{2}{3}$$.

d) $$\left(-\dfrac{7}{10}\right) \cdot \dfrac{15}{14} = -\dfrac{3}{4}$$.

</details>

2. Tính bằng cách hợp lí:
   $$A = \left(-2{,}35\right) + \dfrac{5}{9} + \left(-0{,}65\right) + \dfrac{4}{9}.$$

<details markdown="1">
<summary>Đáp án</summary>

$$A = \left(-2{,}35 - 0{,}65\right) + \left(\dfrac{5}{9} + \dfrac{4}{9}\right) = -3 + 1 = -2.$$

</details>

### Bậc 2: Hiểu khái niệm

1. Tìm số nghịch đảo của các số hữu tỉ sau: $$-\dfrac{3}{7}$$; $$\;0{,}4$$; $$\;-1\dfrac{2}{3}$$. Số $$0$$ có số nghịch đảo không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

- Nghịch đảo của $$-\dfrac{3}{7}$$ là $$-\dfrac{7}{3}$$.
- Vì $$0{,}4 = \dfrac{2}{5}$$ nên nghịch đảo của $$0{,}4$$ là $$\dfrac{5}{2} = 2{,}5$$.
- Vì $$-1\dfrac{2}{3} = -\dfrac{5}{3}$$ nên nghịch đảo là $$-\dfrac{3}{5} = -0{,}6$$.
- Số $$0$$ **không** có số nghịch đảo vì không tồn tại số $$y$$ nào sao cho $$0 \cdot y = 1$$.

</details>

2. Giải thích vì sao khi tính $$\dfrac{2}{7} + 0{,}5$$, ta nên đổi $$0{,}5$$ thành $$\dfrac{1}{2}$$ thay vì đổi $$\dfrac{2}{7}$$ sang số thập phân.

<details markdown="1">
<summary>Đáp án</summary>

Vì mẫu số $$7$$ không chỉ chứa các thừa số nguyên tố $$2$$ và $$5$$, nên $$\dfrac{2}{7} = 0{,}285714285714\ldots$$ là số thập phân vô hạn tuần hoàn. Nếu đổi sang thập phân và làm tròn, kết quả sẽ bị sai lệch; ngược lại $$0{,}5 = \dfrac{1}{2}$$ giúp kết quả $$\dfrac{2}{7} + \dfrac{1}{2} = \dfrac{11}{14}$$ chính xác tuyệt đối.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Cho $$x, y$$ là hai số hữu tỉ bất kì khác $$0$$. Chứng minh rằng số nghịch đảo của tích $$x \cdot y$$ bằng tích hai số nghịch đảo của $$x$$ và $$y$$, tức là:
   $$\dfrac{1}{x \cdot y} = \dfrac{1}{x} \cdot \dfrac{1}{y}.$$

<details markdown="1">
<summary>Đáp án</summary>

Đặt $$x = \dfrac{a}{b}$$ và $$y = \dfrac{c}{d}$$ với $$a, b, c, d \neq 0$$. Khi đó $$x \cdot y = \dfrac{ac}{bd} \neq 0$$.

Nghịch đảo của tích $$x \cdot y$$ là $$\dfrac{bd}{ac}$$.

Mặt khác, $$\dfrac{1}{x} \cdot \dfrac{1}{y} = \dfrac{b}{a} \cdot \dfrac{d}{c} = \dfrac{bd}{ac}$$. Hai vế bằng nhau (đpcm).

</details>

2. Tính nhanh tổng sau bằng cách tách từng phân số theo quy luật:
   $$M = \dfrac{1}{1 \cdot 2} + \dfrac{1}{2 \cdot 3} + \dfrac{1}{3 \cdot 4} + \cdots + \dfrac{1}{99 \cdot 100}.$$

<details markdown="1">
<summary>Đáp án</summary>

Áp dụng $$\dfrac{1}{k(k+1)} = \dfrac{1}{k} - \dfrac{1}{k+1}$$:

$$M = \left(1 - \dfrac{1}{2}\right) + \left(\dfrac{1}{2} - \dfrac{1}{3}\right) + \cdots + \left(\dfrac{1}{99} - \dfrac{1}{100}\right) = 1 - \dfrac{1}{100} = \dfrac{99}{100}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Để tính $$B = \dfrac{5}{6} : \left(\dfrac{1}{2} + \dfrac{1}{3}\right)$$, bạn An viết:
   $$B = \dfrac{5}{6} : \dfrac{1}{2} + \dfrac{5}{6} : \dfrac{1}{3} = \dfrac{5}{3} + \dfrac{5}{2} = \dfrac{25}{6}.$$
   Bạn An đã sai ở bước nào? Hãy tính lại kết quả đúng.

<details markdown="1">
<summary>Đáp án</summary>

Bạn An áp dụng sai tính chất phân phối cho phép chia khi số chia là một tổng ($$c : (a + b) \neq c : a + c : b$$).

Cách làm đúng là tính trong ngoặc trước:

$$B = \dfrac{5}{6} : \left(\dfrac{3}{6} + \dfrac{2}{6}\right) = \dfrac{5}{6} : \dfrac{5}{6} = 1.$$

</details>

2. Hai bạn cùng giải bài toán mở đầu: *"Mực nước ngày 1 tăng $$+0{,}45\text{ m}$$, ngày 2 tăng $$+\dfrac{3}{5}\text{ m}$$, ngày 3 giảm $$-\dfrac{3}{4}\text{ m}$$"*. Bạn Hùng tính bằng phân số, bạn Lan tính bằng số thập phân. Trong bài toán cụ thể này, cả hai bạn có ra cùng một kết quả chính xác không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Có, cả hai bạn đều ra kết quả chính xác là $$+0{,}3\text{ m}$$ (hay $$\dfrac{3}{10}\text{ m}$$), vì các mẫu số $$5$$ và $$4$$ đều viết được thành số thập phân hữu hạn ($$\dfrac{3}{5} = 0{,}6$$ và $$-\dfrac{3}{4} = -0{,}75$$). Do đó $$0{,}45 + 0{,}6 - 0{,}75 = 0{,}3\text{ m}$$ không bị sai số làm tròn.

</details>

### Bậc 5: Khám phá mở rộng

1. Tập hợp số nguyên $$\mathbb{Z}$$ **không đóng** với phép chia (ví dụ $$3 : 4 \notin \mathbb{Z}$$). Tập hợp số hữu tỉ $$\mathbb{Q}$$ thì sao: nếu cộng, trừ, nhân, hoặc chia hai số hữu tỉ bất kì (với số chia khác $$0$$), kết quả có luôn nằm trong $$\mathbb{Q}$$ không?
2. Hãy thử tìm một tình huống thực tế mà tính chất phân phối $$x(y + z) = xy + xz$$ giúp em nhẩm nhanh hóa đơn siêu thị mà không cần máy tính.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính: a) $$\dfrac{-2}{5} + \dfrac{3}{4}$$; b) $$\left(-1{,}5\right) \cdot \dfrac{4}{9}$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$\dfrac{-8}{20} + \dfrac{15}{20} = \dfrac{7}{20}$$.
b) $$\dfrac{-3}{2} \cdot \dfrac{4}{9} = \dfrac{-2}{3}$$.

</details>

**Bài tập 2 (Thông hiểu).** Tính bằng cách hợp lí: $$\dfrac{5}{13} \cdot \left(-\dfrac{7}{9}\right) - \dfrac{5}{13} \cdot \dfrac{2}{9}$$.

<details markdown="1">
<summary>Đáp án</summary>

Đặt $$\dfrac{5}{13}$$ làm nhân tử chung:
$$\dfrac{5}{13} \cdot \left(-\dfrac{7}{9} - \dfrac{2}{9}\right) = \dfrac{5}{13} \cdot (-1) = -\dfrac{5}{13}$$.

</details>

**Bài tập 3 (Vận dụng).** Một ô tô đi từ A đến B. Giờ thứ nhất đi được $$\dfrac{2}{5}$$ quãng đường, giờ thứ hai đi được $$0{,}35$$ quãng đường. Hỏi sau hai giờ ô tô còn cách B bao nhiêu phần quãng đường?

<details markdown="1">
<summary>Đáp án</summary>

Đổi $$0{,}35 = \dfrac{7}{20}$$ và $$\dfrac{2}{5} = \dfrac{8}{20}$$.
Quãng đường đã đi: $$\dfrac{8}{20} + \dfrac{7}{20} = \dfrac{15}{20} = \dfrac{3}{4}$$ quãng đường.
Phần còn lại: $$1 - \dfrac{3}{4} = \dfrac{1}{4}$$ quãng đường.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Cộng, trừ:** Đưa về phân số cùng mẫu dương rồi cộng/trừ tử số, giữ nguyên mẫu dương.
- **Nhân, chia:** Nhân tử với tử, mẫu với mẫu; chia cho $$y \neq 0$$ là nhân với số nghịch đảo $$\dfrac{1}{y}$$.
- **Chọn dạng viết thông minh:** Khi biểu thức có phân số mẫu $$3, 7, 9, \ldots$$, hãy đổi hết về phân số để giữ kết quả chính xác tuyệt đối, và tận dụng tính chất giao hoán, kết hợp, phân phối để tính nhanh.
</div>
