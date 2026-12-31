---
layout: post
title: "Đại lượng tỷ lệ thuận"
chapter: '21'
order: 3
lang: vi
categories:
- chapter21
lesson_type: required
excerpt: "Định nghĩa đại lượng tỷ lệ thuận y = kx, tính chất bảo toàn tỉ số và đồ thị tia đi qua gốc toạ độ."
---

Một chiếc ô tô chạy đều với vận tốc $$60\text{ km/h}$$: đi $$1$$ giờ được $$60\text{ km}$$, $$2$$ giờ được $$120\text{ km}$$, $$3$$ giờ được $$180\text{ km}$$. Khi thời gian tăng gấp bao nhiêu lần thì quãng đường cũng tăng gấp bấy nhiêu lần — hai đại lượng này gọi là **tỷ lệ thuận**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết hai đại lượng tỷ lệ thuận qua công thức $$y = kx$$ ($$k \neq 0$$) hoặc qua bảng giá trị tương ứng;
- xác định hệ số tỷ lệ $$k$$ của $$y$$ đối với $$x$$ và hệ số tỷ lệ $$\dfrac{1}{k}$$ của $$x$$ đối với $$y$$;
- vận dụng tính chất $$\dfrac{y_1}{x_1} = \dfrac{y_2}{x_2}$$ và $$\dfrac{x_1}{x_2} = \dfrac{y_1}{y_2}$$ để giải các bài toán thực tế;
- phân biệt đồ thị tỷ lệ thuận (đường thẳng đi qua gốc tọa độ) với đồ thị tỷ lệ nghịch.

</div>

## Bài toán mở đầu

Trong phòng thí nghiệm vật lý, nhà khoa học Robert Hooke (thế kỉ XVII) treo lần lượt các quả cân có khối lượng khác nhau vào một lò xo thẳng đứng và đo độ dãn thêm của lò xo. Ông thu được bảng số liệu sau:

| Khối lượng $$m$$ (g) | $$100$$ | $$200$$ | $$300$$ | $$500$$ |
| :--- | :---: | :---: | :---: | :---: |
| Độ dãn thêm $$\Delta l$$ (cm) | $$1{,}5$$ | $$3{,}0$$ | $$4{,}5$$ | $$7{,}5$$ |

Nhìn vào bảng, khi khối lượng tăng gấp $$2$$ lần (từ $$100\text{ g}$$ lên $$200\text{ g}$$), độ dãn cũng tăng gấp $$2$$ lần (từ $$1{,}5\text{ cm}$$ lên $$3{,}0\text{ cm}$$).

**Câu hỏi:** Nếu treo một quả cân nặng $$750\text{ g}$$ (trong giới hạn đàn hồi của lò xo), độ dãn thêm sẽ là bao nhiêu, và quy luật toán học chung liên hệ giữa $$m$$ và $$\Delta l$$ là gì?

## Trực giác và Khám phá

Để hiểu bản chất của **tỷ lệ thuận**, hãy nghĩ đến khái niệm **"đơn giá"** hay **"tốc độ không đổi"**. Nếu mỗi phút máy bơm chảy được $$15$$ lít nước ($$k = 15$$), thì sau $$x$$ phút lượng nước bơm được là $$y = 15x$$ lít.

Điều gì xảy ra nếu ta xét tỉ số $$\dfrac{y}{x}$$ ở mọi thời điểm ($$x \neq 0$$)?
- Tại $$x = 1$$: $$\dfrac{15}{1} = 15$$.
- Tại $$x = 4$$: $$\dfrac{60}{4} = 15$$.
- Tại $$x = 10$$: $$\dfrac{150}{10} = 15$$.

Tỉ số $$\dfrac{y}{x}$$ luôn bằng hằng số $$k = 15$$. Chính vì thương số không đổi nên nếu $$x$$ tăng gấp $$m$$ lần thì $$y$$ bắt buộc phải tăng gấp $$m$$ lần theo để thương số không bị phá vỡ. Trên mặt phẳng tọa độ, tập hợp các điểm $$(x; y)$$ thỏa mãn $$y = kx$$ tạo thành một đường thẳng đi qua gốc tọa độ $$O(0; 0)$$ (với $$x = 0$$ thì $$y = 0$$).

Hãy kéo thanh trượt hệ số $$k$$ và chuyển đổi giữa hai chế độ để so sánh trực quan đường biểu diễn của tỷ lệ thuận ($$y = kx$$) và tỷ lệ nghịch ($$y = \dfrac{k}{x}$$):

{% include interactive-frame.html path="interactives/chapter21/proportion-graph.html" title="Minh hoạ: Tỉ lệ thuận và tỉ lệ nghịch" description="Thay đổi hệ số k để xem đồ thị và bảng giá trị của tỉ lệ thuận và tỉ lệ nghịch." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đại lượng tỷ lệ thuận).** Nếu đại lượng $$y$$ liên hệ với đại lượng $$x$$ theo công thức:

$$y = kx \qquad (\text{với } k \text{ là hằng số khác } 0)$$

thì ta nói **$$y$$ tỷ lệ thuận với $$x$$ theo hệ số tỷ lệ $$k$$**.

Khi đó, $$x = \dfrac{1}{k}y$$, nên $$x$$ cũng tỷ lệ thuận với $$y$$ theo hệ số tỷ lệ $$\dfrac{1}{k}$$.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1.** Nếu hai đại lượng $$x$$ và $$y$$ tỷ lệ thuận với nhau thì:
1. **Tỉ số hai giá trị tương ứng luôn không đổi:**
   $$\dfrac{y_1}{x_1} = \dfrac{y_2}{x_2} = \dfrac{y_3}{x_3} = \ldots = k.$$
2. **Tỉ số hai giá trị bất kì của đại lượng này bằng tỉ số hai giá trị tương ứng của đại lượng kia:**
   $$\dfrac{x_1}{x_2} = \dfrac{y_1}{y_2}, \qquad \dfrac{x_1}{x_3} = \dfrac{y_1}{y_3}, \qquad \ldots$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Vì $$y$$ tỷ lệ thuận với $$x$$ theo hệ số $$k \neq 0$$, ta có $$y_1 = kx_1$$ và $$y_2 = kx_2$$.
- Chia hai vế cho $$x_1, x_2$$ (khác $$0$$): $$\dfrac{y_1}{x_1} = k$$ và $$\dfrac{y_2}{x_2} = k$$, suy ra $$\dfrac{y_1}{x_1} = \dfrac{y_2}{x_2}$$.
- Từ tỷ lệ thức $$\dfrac{y_1}{x_1} = \dfrac{y_2}{x_2}$$, đổi chỗ trung tỉ ta được $$\dfrac{x_1}{x_2} = \dfrac{y_1}{y_2}$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Nhầm quan hệ cộng thêm hằng số $$y = kx + b$$ ($$b \neq 0$$) là tỷ lệ thuận:** Ví dụ tiền cước taxi gồm $$12\,000$$ đồng mở cửa cộng thêm $$15\,000$$ đồng mỗi km: $$y = 15\,000x + 12\,000$$. Đi $$1\text{ km}$$ trả $$27\,000$$ đồng, đi $$2\text{ km}$$ trả $$42\,000$$ đồng (không phải $$54\,000$$ đồng). Dù quãng đường tăng thì tiền cũng tăng, nhưng **không** phải tỷ lệ thuận vì có phần cố định $$12\,000$$ đồng!
2. **Nhầm lẫn chiều của hệ số tỷ lệ:** Đề cho $$y = -3x$$ rồi hỏi "$$x$$ tỷ lệ thuận với $$y$$ theo hệ số nào?" — đáp án phải là $$-\dfrac{1}{3}$$, không phải $$-3$$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Mẹo kiểm tra bảng giá trị.** Để kiểm tra xem $$x$$ và $$y$$ trong một bảng số liệu có tỷ lệ thuận hay không, hãy tính thương $$\dfrac{y}{x}$$ ở **tất cả** các cột (trừ cột $$x = 0$$ nếu có, lúc đó $$y$$ cũng phải bằng $$0$$). Chỉ cần một cột cho thương khác đi thì hai đại lượng đó **không** tỷ lệ thuận.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm hệ số tỷ lệ và công thức).** Cho biết $$y$$ tỷ lệ thuận với $$x$$ theo hệ số tỷ lệ $$k$$. Khi $$x = 4$$ thì $$y = -12$$.

a) Tìm $$k$$ và viết công thức biểu diễn $$y$$ theo $$x$$.  
b) Tính $$y$$ khi $$x = -5$$, và tính $$x$$ khi $$y = 24$$.

**Lời giải.**

a) Vì $$y = kx$$ nên $$k = \dfrac{y}{x} = \dfrac{-12}{4} = -3$$. Công thức: $$y = -3x$$.

b) Khi $$x = -5$$: $$y = (-3) \cdot (-5) = 15$$.  
Khi $$y = 24$$: $$24 = -3x \implies x = \dfrac{24}{-3} = -8$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Điền bảng giá trị).** Biết $$x$$ và $$y$$ là hai đại lượng tỷ lệ thuận. Điền các số thích hợp vào ô trống trong bảng sau:

| $$x$$ | $$-3$$ | $$-1$$ | $$2$$ | $$?$$ |
| :--- | :---: | :---: | :---: | :---: |
| $$y$$ | $$12$$ | $$?$$ | $$?$$ | $$-20$$ |

**Lời giải.**

Từ cột đầu tiên ($$x_1 = -3, y_1 = 12$$), ta tìm được hệ số tỷ lệ của $$y$$ đối với $$x$$:
$$k = \dfrac{y_1}{x_1} = \dfrac{12}{-3} = -4 \implies y = -4x.$$

- Khi $$x = -1$$: $$y = (-4) \cdot (-1) = 4$$.
- Khi $$x = 2$$: $$y = (-4) \cdot 2 = -8$$.
- Khi $$y = -20$$: $$x = \dfrac{-20}{-4} = 5$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bài toán khối lượng riêng).** Một thanh kim loại đồng chất có thể tích $$12\text{ cm}^3$$ thì nặng $$93{,}6\text{ g}$$. Hỏi một thanh kim loại cùng chất đó có thể tích $$25\text{ cm}^3$$ thì nặng bao nhiêu gam?

**Lời giải.**

Vì thanh kim loại đồng chất nên khối lượng $$m$$ (g) và thể tích $$V$$ ($$\text{cm}^3$$) là hai đại lượng tỷ lệ thuận ($$m = D \cdot V$$).

Gọi $$m_2$$ (g) là khối lượng thanh kim loại có thể tích $$25\text{ cm}^3$$. Áp dụng tính chất tỷ lệ thuận:

$$\dfrac{m_2}{25} = \dfrac{93{,}6}{12} = 7{,}8 \implies m_2 = 25 \cdot 7{,}8 = 195\text{ g}.$$

Vậy thanh kim loại đó nặng $$195\text{ g}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Chia một số theo tỷ lệ thuận).** Chia số $$180$$ thành ba phần tỷ lệ thuận với $$3; 5; 7$$.

**Lời giải.**

Gọi ba phần lần lượt là $$a, b, c$$. Vì chúng tỷ lệ thuận với $$3; 5; 7$$ nên:

$$\dfrac{a}{3} = \dfrac{b}{5} = \dfrac{c}{7}.$$

Áp dụng tính chất dãy tỉ số bằng nhau:

$$\dfrac{a}{3} = \dfrac{b}{5} = \dfrac{c}{7} = \dfrac{a + b + c}{3 + 5 + 7} = \dfrac{180}{15} = 12.$$

Suy ra $$a = 3 \cdot 12 = 36$$, $$b = 5 \cdot 12 = 60$$, $$c = 7 \cdot 12 = 84$$.
</div>

## Ứng dụng

- **Định luật Hooke và cân lò xo:** Trong bài toán mở đầu, $$\dfrac{\Delta l}{m} = \dfrac{1{,}5}{100} = 0{,}015\text{ cm/g}$$. Khi treo quả cân $$750\text{ g}$$, lò xo dãn thêm $$\Delta l = 0{,}015 \cdot 750 = 11{,}25\text{ cm}$$. Đây chính là nguyên lí hoạt động của cân lò xo và lực kế.
- **Tính toán nguyên liệu nấu ăn:** Một công thức làm bánh cho $$4$$ người ăn cần $$300\text{ g}$$ bột mì. Khi làm cho $$10$$ người ăn, lượng bột cần dùng tỷ lệ thuận với số người: $$\dfrac{x}{10} = \dfrac{300}{4} \implies x = 750\text{ g}$$.
- **Chuyển đổi tiền tệ và đơn vị đo:** Khi đổi từ mét sang centimet ($$y = 100x$$) hoặc đổi ngoại tệ theo tỉ giá niêm yết không kèm phí cố định, số tiền quy đổi tỷ lệ thuận với số tiền gốc.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa đồ thị đại lượng tỉ lệ thuận y = -3/4 x]({{ site.baseurl }}/public/images/chapter21/ex_10_03_direct_prop.svg)

**Bài 1.** Cho biết $$y$$ tỷ lệ thuận với $$x$$ theo công thức $$y = -\dfrac{3}{4}x$$.
a) Tính $$y$$ khi $$x = -8$$.  
b) Tìm hệ số tỷ lệ của $$x$$ đối với $$y$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$y = -\dfrac{3}{4} \cdot (-8) = 6$$.  
b) Từ $$y = -\dfrac{3}{4}x \implies x = -\dfrac{4}{3}y$$. Vậy hệ số tỷ lệ của $$x$$ đối với $$y$$ là $$-\dfrac{4}{3}$$.

</details>

**Bài 2.** Một máy in in được $$135$$ trang trong $$3$$ phút. Hỏi với tốc độ đó, máy in in được bao nhiêu trang trong $$8$$ phút?

<details markdown="1">
<summary>Đáp án</summary>

Số trang in được tỷ lệ thuận với thời gian in. Gọi $$n$$ là số trang in được trong $$8$$ phút:
$$\dfrac{n}{8} = \dfrac{135}{3} = 45 \implies n = 8 \cdot 45 = 360\text{ trang}.$$

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Trong các bảng giá trị dưới đây, bảng nào biểu diễn hai đại lượng $$x$$ và $$y$$ tỷ lệ thuận với nhau? Giải thích.

*Bảng A:*

| $$x$$ | $$1$$ | $$2$$ | $$3$$ | $$4$$ |
| :--- | :---: | :---: | :---: | :---: |
| $$y$$ | $$5$$ | $$10$$ | $$15$$ | $$20$$ |

*Bảng B:*

| $$x$$ | $$1$$ | $$2$$ | $$3$$ | $$4$$ |
| :--- | :---: | :---: | :---: | :---: |
| $$y$$ | $$7$$ | $$12$$ | $$17$$ | $$22$$ |

<details markdown="1">
<summary>Đáp án</summary>

- **Bảng A tỷ lệ thuận**, vì mọi cột đều có $$\dfrac{y}{x} = 5$$ ($$y = 5x$$).
- **Bảng B không tỷ lệ thuận**, vì $$\dfrac{7}{1} = 7 \neq \dfrac{12}{2} = 6$$ (thực chất công thức của Bảng B là $$y = 5x + 2$$).

</details>

**Bài 4.** Chu vi $$C$$ và cạnh $$a$$ của một hình vuông có tỷ lệ thuận với nhau không? Còn diện tích $$S$$ và cạnh $$a$$ của hình vuông thì sao?

<details markdown="1">
<summary>Đáp án</summary>

- **Chu vi $$C$$ và cạnh $$a$$ tỷ lệ thuận** vì $$C = 4a$$ (hệ số tỷ lệ $$k = 4$$).
- **Diện tích $$S$$ và cạnh $$a$$ không tỷ lệ thuận** vì $$S = a^2$$, tỉ số $$\dfrac{S}{a} = a$$ thay đổi theo $$a$$ chứ không phải hằng số.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Một công nhân làm việc được trả lương tỷ lệ thuận với số giờ làm. Trong $$12$$ giờ, người đó nhận được $$960\,000$$ đồng. Hỏi người đó cần làm thêm bao nhiêu giờ nữa để tổng tiền lương nhận được là $$1\,440\,000$$ đồng?

<details markdown="1">
<summary>Đáp án</summary>

Tiền lương mỗi giờ là: $$\dfrac{960\,000}{12} = 80\,000$$ đồng/giờ.  
Tổng số giờ cần làm để nhận $$1\,440\,000$$ đồng là: $$\dfrac{1\,440\,000}{80\,000} = 18$$ giờ.  
Số giờ cần làm thêm là: $$18 - 12 = 6$$ giờ.

</details>

**Bài 6.** Ba đơn vị kinh doanh góp vốn theo tỷ lệ $$3; 5; 7$$. Hỏi mỗi đơn vị nhận được bao nhiêu tiền lãi nếu tổng số tiền lãi là $$450$$ triệu đồng và tiền lãi chia tỷ lệ thuận với số vốn góp?

<details markdown="1">
<summary>Đáp án</summary>

Gọi tiền lãi ba đơn vị nhận được là $$x, y, z$$ (triệu đồng).  
$$\dfrac{x}{3} = \dfrac{y}{5} = \dfrac{z}{7} = \dfrac{x + y + z}{3 + 5 + 7} = \dfrac{450}{15} = 30.$$
Vậy ba đơn vị nhận được lần lượt $$90$$ triệu, $$150$$ triệu và $$210$$ triệu đồng.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Một nhà mạng viễn thông đưa ra hai gói cước gọi điện thoại hằng tháng:
- **Gói A:** Không có thuê bao cố định, mỗi phút gọi tính $$1\,500$$ đồng.
- **Gói B:** Phí thuê bao cố định $$50\,000$$ đồng/tháng, mỗi phút gọi tính $$1\,000$$ đồng.

Gói cước nào biểu diễn quan hệ tỷ lệ thuận giữa số tiền phải trả và số phút gọi? Nếu một tháng bạn gọi $$120$$ phút, nên chọn gói nào có lợi hơn?

<details markdown="1">
<summary>Đáp án</summary>

- **Gói A** là quan hệ tỷ lệ thuận ($$y = 1\,500x$$), còn **Gói B** không phải tỷ lệ thuận ($$y = 1\,000x + 50\,000$$) do có phí thuê bao cố định.
- Với $$x = 120$$ phút:
  - Gói A tốn: $$1\,500 \cdot 120 = 180\,000$$ đồng.
  - Gói B tốn: $$1\,000 \cdot 120 + 50\,000 = 170\,000$$ đồng.
  Vậy nếu gọi $$120$$ phút thì chọn **Gói B** tiết kiệm hơn $$10\,000$$ đồng.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8 (Tính chất bắc cầu của tỷ lệ thuận).** Giả sử đại lượng $$z$$ tỷ lệ thuận với đại lượng $$y$$ theo hệ số tỷ lệ $$k_1$$, và đại lượng $$y$$ tỷ lệ thuận với đại lượng $$x$$ theo hệ số tỷ lệ $$k_2$$ ($$k_1, k_2 \neq 0$$). Hỏi $$z$$ có tỷ lệ thuận với $$x$$ không? Nếu có, hệ số tỷ lệ là bao nhiêu? Hãy lấy một ví dụ thực tế (chẳng hạn đổi từ giờ $$\to$$ phút $$\to$$ giây) để minh họa.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $$y = \dfrac{2}{5}x$$. Hỏi $$y$$ tỷ lệ thuận với $$x$$ theo hệ số tỷ lệ nào, và $$x$$ tỷ lệ thuận với $$y$$ theo hệ số tỷ lệ nào?

<details markdown="1">
<summary>Đáp án</summary>

$$y$$ tỷ lệ thuận với $$x$$ theo hệ số $$k = \dfrac{2}{5}$$; $$x$$ tỷ lệ thuận với $$y$$ theo hệ số $$\dfrac{1}{k} = \dfrac{5}{2}$$.

</details>

**Bài tập 2 (Thông hiểu).** Cứ $$100\text{ kg}$$ thóc thì cho $$65\text{ kg}$$ gạo. Hỏi $$3{,}2$$ tấn thóc thì cho bao nhiêu tấn gạo?

<details markdown="1">
<summary>Đáp án</summary>

Số gạo tỷ lệ thuận với số thóc.
Gọi $$x$$ (tấn) là số gạo thu được: $$\dfrac{x}{3{,}2} = \dfrac{65}{100} = 0{,}65 \implies x = 3{,}2 \cdot 0{,}65 = 2{,}08$$ tấn gạo.

</details>

**Bài tập 3 (Vận dụng).** Ba đội công nhân trồng được tổng cộng $$140$$ cây xanh. Số cây mỗi đội trồng được tỷ lệ thuận với số công nhân của mỗi đội, biết ba đội có lần lượt $$6, 8$$ và $$14$$ người. Tính số cây mỗi đội trồng được.

<details markdown="1">
<summary>Đáp án</summary>

Gọi số cây ba đội trồng là $$a, b, c$$. Ta có $$\dfrac{a}{6} = \dfrac{b}{8} = \dfrac{c}{14} = \dfrac{a + b + c}{6 + 8 + 14} = \dfrac{140}{28} = 5$$.
Suy ra đội 1 trồng $$30$$ cây, đội 2 trồng $$40$$ cây, đội 3 trồng $$70$$ cây.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Định nghĩa:** $$y$$ tỷ lệ thuận với $$x$$ theo hệ số $$k$$ ($$k \neq 0$$) $$\iff y = kx \iff \dfrac{y}{x} = k$$ không đổi. Khi đó $$x$$ tỷ lệ thuận với $$y$$ theo hệ số $$\dfrac{1}{k}$$.
- **Tính chất:** $$\dfrac{y_1}{x_1} = \dfrac{y_2}{x_2} = k$$ và $$\dfrac{x_1}{x_2} = \dfrac{y_1}{y_2}$$.
- **Đồ thị:** Đường biểu diễn của $$y = kx$$ là một đường thẳng đi qua gốc tọa độ $$O(0; 0)$$.

</div>
