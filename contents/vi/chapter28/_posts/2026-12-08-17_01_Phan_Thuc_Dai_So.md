---
layout: post
title: "Phân thức đại số và tính chất cơ bản"
chapter: '28'
order: 1
lang: vi
categories:
- chapter28
lesson_type: required
excerpt: "Định nghĩa phân thức đại số, điều kiện xác định của phân thức, hai phân thức bằng nhau và cách rút gọn phân thức."
---

Mở rộng từ phân số $$\dfrac{a}{b}$$ (tử và mẫu là số nguyên) sang biểu thức đại số $$\dfrac{A}{B}$$ (tử và mẫu là đa thức), ta thu được **phân thức đại số** — ví dụ công thức thời gian $$t = \dfrac{120}{v + 5}$$ khi xuôi dòng. Nhưng vì phép chia cho $$0$$ vô nghĩa, ta luôn phải chú ý **điều kiện xác định** của mẫu thức.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết phân thức đại số và tìm **điều kiện xác định** (ĐKXĐ) của phân thức;
- kiểm tra hai phân thức bằng nhau bằng tích chéo $$A \cdot D = B \cdot C$$;
- vận dụng tính chất cơ bản (nhân hoặc chia cả tử và mẫu cho cùng một đa thức khác đa thức không) và quy tắc đổi dấu để **rút gọn phân thức**.

</div>

## Bài toán mở đầu

Một chiếc ca nô chạy trên sông Tiền quãng đường $$120\text{ km}$$ từ bến $$A$$ đến bến $$B$$ rồi quay trở lại bến $$A$$. Biết vận tốc dòng nước là $$5\text{ km/h}$$ và vận tốc thực của ca nô (khi nước yên lặng) là $$v\text{ (km/h)}$$.

Khi đi xuôi dòng, vận tốc của ca nô là $$v + 5\text{ (km/h)}$$, nên thời gian đi xuôi dòng là:

$$t_{\text{xuôi}} = \dfrac{120}{v + 5}\text{ (giờ).}$$

Khi quay về ngược dòng, vận tốc của ca nô chỉ còn $$v - 5\text{ (km/h)}$$, nên thời gian đi ngược dòng là:

$$t_{\text{ngược}} = \dfrac{120}{v - 5}\text{ (giờ).}$$

Nếu thử thay $$v = 5\text{ km/h}$$ (tức ca nô chạy vừa đúng bằng tốc độ nước chảy) vào biểu thức $$t_{\text{ngược}}$$, mẫu số lập tức bằng $$0$$ và biểu thức không còn ý nghĩa toán học nữa. Mặt khác, trong nhiều bài toán, một biểu thức cồng kềnh như $$\dfrac{v^2 - 25}{v + 5}$$ lại có thể thu gọn thành $$v - 5$$ để tính toán nhanh hơn rất nhiều.

**Câu hỏi:** Biểu thức dạng $$\dfrac{A}{B}$$ với $$A, B$$ là các đa thức cần điều kiện gì để có nghĩa, khi nào hai biểu thức như vậy được xem là bằng nhau, và làm thế nào để rút gọn chúng một cách hợp lệ mà không làm sai lệch bản chất?

## Trực giác và Khám phá

Ở tiểu học và lớp 6, ta quen với **phân số** $$\dfrac{a}{b}$$, trong đó $$a, b$$ là các số nguyên và $$b \neq 0$$. Khi thay số nguyên bằng **đa thức**, ta bước sang **phân thức đại số** $$\dfrac{A}{B}$$. Ngay cả một đa thức quen thuộc như $$x^2 - 3x + 1$$ cũng có thể xem là phân thức $$\dfrac{x^2 - 3x + 1}{1}$$ với mẫu thức bằng $$1$$.

Tại sao điều kiện $$B \neq 0$$ lại quan trọng đến vậy? Vì phép chia cho $$0$$ không xác định: khi giá trị của biến $$x$$ tiến càng gần một nghiệm làm mẫu thức bằng $$0$$, giá trị của phân thức tăng vọt ra vô cùng (hoặc giảm sâu xuống âm vô cùng), khiến đồ thị bị "xé đôi" tại đường thẳng đứng đó. Hãy tương tác với mô hình dưới đây để quan sát trực quan hiện tượng này:

{% include interactive-frame.html path="interactives/chapter28/rational-expr.html" title="Minh hoạ: Điều kiện xác định & Tiệm cận của phân thức" description="Trượt tham số a để thấy đường thẳng x = a nơi mẫu số bằng 0 và đồ thị bị tách đôi." height="450px" %}

Khi đã đảm bảo mẫu khác $$0$$, phân thức đại số thừa hưởng trọn vẹn trực giác của phân số:
- **Hai phân thức bằng nhau:** Cũng như $$\dfrac{2}{3} = \dfrac{4}{6}$$ vì $$2 \cdot 6 = 3 \cdot 4$$, hai phân thức $$\dfrac{A}{B}$$ và $$\dfrac{C}{D}$$ bằng nhau khi tích chéo $$A \cdot D = B \cdot C$$.
- **Phóng đại hoặc thu gọn cùng tỉ lệ:** Nếu nhân (hoặc chia) cả tử và mẫu cho cùng một đa thức khác $$0$$, tỉ số giữa tử và mẫu không đổi. Ví dụ, trong $$\dfrac{v^2 - 25}{v + 5}$$, vì $$v^2 - 25 = (v - 5)(v + 5)$$, ta có thể chia cả tử và mẫu cho nhân tử chung $$(v + 5)$$ (với điều kiện $$v \neq -5$$) để còn lại $$v - 5$$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phân thức đại số và điều kiện xác định).** Một **phân thức đại số** (hay nói gọn là *phân thức*) là một biểu thức có dạng $$\dfrac{A}{B}$$, trong đó $$A, B$$ là những đa thức và $$B$$ khác đa thức không.
- $$A$$ được gọi là **tử thức** (hay *tử*), $$B$$ được gọi là **mẫu thức** (hay *mẫu*).
- Mỗi đa thức cũng được coi là một phân thức với mẫu thức bằng $$1$$.
- **Điều kiện xác định (ĐKXĐ)** của phân thức $$\dfrac{A}{B}$$ là điều kiện của biến để giá trị của mẫu thức $$B \neq 0$$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Hai phân thức bằng nhau).** Hai phân thức $$\dfrac{A}{B}$$ và $$\dfrac{C}{D}$$ gọi là bằng nhau nếu $$A \cdot D = B \cdot C$$ (với điều kiện $$B \neq 0$$ và $$D \neq 0$$). Ta viết:

$$\dfrac{A}{B} = \dfrac{C}{D} \iff A \cdot D = B \cdot C.$$
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Tính chất cơ bản của phân thức và Quy tắc đổi dấu).**
- **Nhân cả tử và mẫu:** Nếu nhân cả tử và mẫu của một phân thức với cùng một đa thức $$M$$ khác đa thức không thì được một phân thức bằng phân thức đã cho:

  $$\dfrac{A}{B} = \dfrac{A \cdot M}{B \cdot M}.$$

- **Chia cho nhân tử chung:** Nếu chia cả tử và mẫu của một phân thức cho một nhân tử chung $$N$$ của chúng thì được một phân thức bằng phân thức đã cho:

  $$\dfrac{A}{B} = \dfrac{A : N}{B : N}.$$

- **Quy tắc đổi dấu:** Nếu đổi dấu cả tử và mẫu của một phân thức thì được một phân thức bằng phân thức đã cho:

  $$\dfrac{A}{B} = \dfrac{-A}{-B} \quad \text{và} \quad \dfrac{-A}{B} = \dfrac{A}{-B} = -\dfrac{A}{B}.$$
</div>

Để **rút gọn một phân thức**, ta thực hiện hai bước:
1. Phân tích tử thức và mẫu thức thành nhân tử để tìm nhân tử chung.
2. Chia cả tử và mẫu cho nhân tử chung đó (có thể kết hợp quy tắc đổi dấu nếu hai nhân tử đối nhau, chẳng hạn $$B - A = -(A - B)$$).

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp cần tránh.**
1. **Rút gọn nhầm hạng tử trong phép cộng:** Tuyệt đối không gạch bỏ các số hạng đứng riêng lẻ trong tổng hoặc hiệu! Chẳng hạn:

   $$\dfrac{x + 2}{x + 3} \neq \dfrac{2}{3} \quad \text{và} \quad \dfrac{x^2 + 4}{x^2} \neq 4.$$

   Chỉ được rút gọn **nhân tử chung** khi tử và mẫu đã viết dưới dạng **tích**.
2. **Quên điều kiện xác định của phân thức ban đầu:** Khi rút gọn $$\dfrac{x^2 - 1}{x - 1} = x + 1$$, đẳng thức chỉ đúng với điều kiện $$x \neq 1$$. Tại $$x = 1$$, vế trái không xác định dù vế phải bằng $$2$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm điều kiện xác định và tính giá trị).** Cho phân thức $$P = \dfrac{x + 2}{x^2 - 9}$$.
1. Tìm điều kiện xác định của $$P$$.
2. Tính giá trị của $$P$$ tại $$x = 5$$ và giải thích vì sao không tính được giá trị của $$P$$ tại $$x = 3$$.

*Lời giải.*
1. Phân thức xác định khi mẫu thức khác $$0$$:

   $$x^2 - 9 \neq 0 \iff (x - 3)(x + 3) \neq 0 \iff x - 3 \neq 0 \text{ và } x + 3 \neq 0 \iff x \neq 3 \text{ và } x \neq -3.$$

2. Tại $$x = 5$$ (thỏa mãn ĐKXĐ vì $$5 \neq \pm 3$$), thay vào $$P$$ ta được:

   $$P = \dfrac{5 + 2}{5^2 - 9} = \dfrac{7}{25 - 9} = \dfrac{7}{16}.$$

   Tại $$x = 3$$, mẫu thức $$3^2 - 9 = 0$$ nên $$x = 3$$ không thỏa mãn ĐKXĐ, do đó phân thức $$P$$ không xác định tại $$x = 3$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Kiểm tra hai phân thức bằng nhau).** Hai phân thức $$\dfrac{x - 1}{x + 1}$$ và $$\dfrac{x^2 - 2x + 1}{x^2 - 1}$$ có bằng nhau không (với $$x \neq \pm 1$$)?

*Lời giải.*
Ta kiểm tra tích chéo $$A \cdot D$$ và $$B \cdot C$$:
- $$A \cdot D = (x - 1)(x^2 - 1) = (x - 1)(x - 1)(x + 1) = (x - 1)^2(x + 1)$$.
- $$B \cdot C = (x + 1)(x^2 - 2x + 1) = (x + 1)(x - 1)^2$$.

Vì $$A \cdot D = B \cdot C$$ nên hai phân thức đã cho bằng nhau: $$\dfrac{x - 1}{x + 1} = \dfrac{x^2 - 2x + 1}{x^2 - 1}$$ (với $$x \neq \pm 1$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Rút gọn phân thức bằng hằng đẳng thức).** Rút gọn phân thức $$\dfrac{x^2 - 4}{x^2 + 4x + 4}$$ (với $$x \neq -2$$).

*Lời giải.*
Phân tích tử và mẫu thành nhân tử dựa vào hằng đẳng thức hiệu hai bình phương và bình phương của một tổng:
- Tử thức: $$x^2 - 4 = (x - 2)(x + 2)$$.
- Mẫu thức: $$x^2 + 4x + 4 = (x + 2)^2$$.

Chia cả tử và mẫu cho nhân tử chung $$(x + 2)$$:

$$\dfrac{x^2 - 4}{x^2 + 4x + 4} = \dfrac{(x - 2)(x + 2)}{(x + 2)^2} = \dfrac{x - 2}{x + 2}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Rút gọn kết hợp quy tắc đổi dấu).** Rút gọn phân thức $$\dfrac{9 - x^2}{x^2 - 6x + 9}$$ (với $$x \neq 3$$).

*Lời giải.*
Ta thấy $$9 - x^2 = (3 - x)(3 + x)$$ và $$x^2 - 6x + 9 = (x - 3)^2$$. Để xuất hiện nhân tử chung $$(x - 3)$$, ta đổi dấu tử thức: $$9 - x^2 = -(x^2 - 9) = -(x - 3)(x + 3)$$.

Khi đó:

$$\dfrac{9 - x^2}{x^2 - 6x + 9} = \dfrac{-(x - 3)(x + 3)}{(x - 3)^2} = -\dfrac{x + 3}{x - 3}.$$
</div>

## Ứng dụng

1. **Vận tốc trung bình trên hai chặng đường bằng nhau.** Một người đi xe máy từ nhà đến trường dài $$S\text{ (km)}$$ với vận tốc $$v_1\text{ (km/h)}$$, rồi quay về theo đường cũ với vận tốc $$v_2\text{ (km/h)}$$. Thời gian đi là $$\dfrac{S}{v_1}$$ và thời gian về là $$\dfrac{S}{v_2}$$. Vận tốc trung bình cả đi lẫn về là:

   $$v_{\text{tb}} = \dfrac{2S}{\dfrac{S}{v_1} + \dfrac{S}{v_2}} = \dfrac{2S}{S\left(\dfrac{1}{v_1} + \dfrac{1}{v_2}\right)} = \dfrac{2}{\dfrac{v_1 + v_2}{v_1 v_2}} = \dfrac{2 v_1 v_2}{v_1 + v_2}.$$

   Nhờ tính chất rút gọn nhân tử chung $$S$$, công thức $$v_{\text{tb}}$$ không hề phụ thuộc vào quãng đường $$S$$! Thử với $$v_1 = 40\text{ km/h}$$ và $$v_2 = 60\text{ km/h}$$:

   $$v_{\text{tb}} = \dfrac{2 \cdot 40 \cdot 60}{40 + 60} = \dfrac{4800}{100} = 48\text{ km/h},$$

   nhỏ hơn mức trung bình cộng $$50\text{ km/h}$$ vì xe mất nhiều thời gian hơn ở chặng đi chậm.

2. **Pha chế dung dịch trong hóa học.** Một bình đang chứa $$200\text{ g}$$ nước đường nồng độ $$10\%$$ (tức có $$20\text{ g}$$ đường). Nếu hòa tan thêm $$x\text{ g}$$ đường nguyên chất vào bình ($$x \ge 0$$), khối lượng đường mới là $$20 + x$$ và tổng khối lượng dung dịch là $$200 + x$$. Nồng độ phần trăm mới của dung dịch được biểu diễn bởi phân thức:

   $$C(x) = \dfrac{20 + x}{200 + x} \cdot 100\%.$$

   Dễ thấy mẫu thức $$200 + x > 0$$ với mọi $$x \ge 0$$ nên công thức luôn xác định trong thực tế pha chế.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa điều kiện xác định và rút gọn phân thức đại số]({{ site.baseurl }}/public/images/chapter28/ex_17_01_rat_expr.svg)

1. Tìm điều kiện xác định của mỗi phân thức sau:
   a) $$\dfrac{2x + 1}{x - 5}$$; $$\qquad$$ b) $$\dfrac{x - 3}{x^2 - 16}$$; $$\qquad$$ c) $$\dfrac{5}{x^2 + 4}$$.
2. Rút gọn các phân thức sau (giả sử các mẫu thức đều khác $$0$$):
   a) $$\dfrac{3x^2 - 12}{x^2 - 4x + 4}$$; $$\qquad$$ b) $$\dfrac{x^3 - 1}{x^2 + x + 1}$$.

<details markdown="1">
<summary>Đáp án</summary>

1. a) $$x - 5 \neq 0 \iff x \neq 5$$.
   b) $$x^2 - 16 \neq 0 \iff (x - 4)(x + 4) \neq 0 \iff x \neq 4$$ và $$x \neq -4$$.
   c) Vì $$x^2 \ge 0$$ với mọi $$x$$ nên $$x^2 + 4 \ge 4 > 0$$ với mọi $$x$$. Vậy phân thức xác định với mọi số thực $$x$$.
2. a) $$\dfrac{3(x^2 - 4)}{(x - 2)^2} = \dfrac{3(x - 2)(x + 2)}{(x - 2)^2} = \dfrac{3(x + 2)}{x - 2}$$.
   b) $$\dfrac{(x - 1)(x^2 + x + 1)}{x^2 + x + 1} = x - 1$$.

</details>

### Bậc 2: Hiểu khái niệm

1. Cho đa thức $$P = x^2 - 5x$$. Liệu $$P$$ có phải là một phân thức đại số không? Nếu có, hãy chỉ ra tử thức và mẫu thức.
2. Điền đa thức thích hợp vào chỗ trống để hai phân thức bằng nhau (với ĐKXĐ được thỏa mãn):

   $$\dfrac{x - 3}{x + 2} = \dfrac{x^2 - 9}{\;\boxed{\phantom{xx}}\;}.$$

<details markdown="1">
<summary>Đáp án</summary>

1. Có. Mọi đa thức đều là một phân thức đại số với mẫu thức bằng $$1$$: $$P = \dfrac{x^2 - 5x}{1}$$, tử thức là $$x^2 - 5x$$ và mẫu thức là $$1$$.
2. Vì $$x^2 - 9 = (x - 3)(x + 3)$$, tử thức đã được nhân thêm $$(x + 3)$$. Theo tính chất cơ bản, ta nhân mẫu thức với $$(x + 3)$$ để được $$(x + 2)(x + 3) = x^2 + 5x + 6$$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Chứng minh rằng giá trị của phân thức $$Q = \dfrac{x^2 - 4x + 4}{x^2 - 2x}$$ (với $$x \neq 0, x \neq 2$$) và phân thức $$R = \dfrac{x^2 - 4}{x^2 + 2x}$$ (với $$x \neq 0, x \neq -2$$) luôn bằng nhau tại mọi giá trị $$x \notin \{0; 2; -2\}$$.
2. Tìm tất cả các giá trị nguyên của $$x$$ để phân thức $$A = \dfrac{2x + 5}{x + 1}$$ nhận giá trị nguyên.

<details markdown="1">
<summary>Đáp án</summary>

1. Với $$x \notin \{0; 2; -2\}$$, ta rút gọn từng phân thức:
   - $$Q = \dfrac{(x - 2)^2}{x(x - 2)} = \dfrac{x - 2}{x}$$.
   - $$R = \dfrac{(x - 2)(x + 2)}{x(x + 2)} = \dfrac{x - 2}{x}$$.
   Do đó $$Q = R$$ với mọi $$x \notin \{0; 2; -2\}$$.
2. Với $$x \neq -1$$, tách tử theo mẫu:

   $$A = \dfrac{2(x + 1) + 3}{x + 1} = 2 + \dfrac{3}{x + 1}.$$

   Để $$A \in \mathbb{Z}$$ (với $$x \in \mathbb{Z}$$) thì $$x + 1$$ phải là ước nguyên của $$3$$, tức $$x + 1 \in \{-3; -1; 1; 3\}$$.
   Suy ra $$x \in \{-4; -2; 0; 2\}$$ (tất cả đều thỏa mãn $$x \neq -1$$).

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Bạn An viết: "$$\dfrac{x^2 - 1}{x - 1}$$ và $$x + 1$$ là hai biểu thức hoàn toàn giống nhau với mọi $$x$$". Bạn Bình phản bác: "Không đúng, tại $$x = 1$$ thì một bên có giá trị bằng $$2$$, còn một bên không tính được!". Em đồng ý với bạn nào? Vì sao?
2. Hai bạn cùng rút gọn phân thức $$\dfrac{x - y}{y^2 - x^2}$$ ($$x \neq \pm y$$):
   - Bạn Lan làm: $$\dfrac{x - y}{(y - x)(y + x)} = \dfrac{-(y - x)}{(y - x)(y + x)} = -\dfrac{1}{x + y}$$.
   - Bạn Minh làm: $$\dfrac{x - y}{-(x^2 - y^2)} = \dfrac{x - y}{-(x - y)(x + y)} = \dfrac{1}{-(x + y)}$$.
   Hai kết quả này có giống nhau không? Nhận xét ưu điểm của từng cách trình bày.

<details markdown="1">
<summary>Đáp án</summary>

1. Đồng ý với bạn Bình. Hai biểu thức chỉ nhận giá trị bằng nhau khi $$x \neq 1$$. Khi rút gọn phân thức, tập xác định có thể mở rộng ra nếu ta bỏ đi nhân tử $$(x - 1)$$ ở mẫu, nên ta luôn phải giữ điều kiện $$x \neq 1$$ của phân thức ban đầu.
2. Hai kết quả hoàn toàn bằng nhau vì theo quy tắc đổi dấu, $$-\dfrac{1}{x + y} = \dfrac{1}{-(x + y)}$$. Cách của bạn Lan đưa dấu trừ ra trước phân thức giúp biểu thức cuối cùng gọn gàng và chuẩn mực hơn.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu ta cứ liên tục đổ thêm nước lọc vào một ly nước muối có sẵn $$10\text{ g}$$ muối trong $$100\text{ g}$$ nước (tức nồng độ $$C(x) = \dfrac{10}{100 + x} \cdot 100\%$$ với $$x$$ là khối lượng nước thêm vào), nồng độ muối thay đổi thế nào khi $$x$$ rất lớn? Liệu nồng độ có bao giờ chạm đúng $$0\%$$ không?
2. Hãy tự sáng tác một phân thức đại số có điều kiện xác định là $$x \neq 1$$ và $$x \neq -4$$, sao cho sau khi rút gọn chỉ còn lại một phân thức có mẫu là $$x + 4$$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tìm ĐKXĐ của phân thức $$\dfrac{3x - 1}{2x - 6}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$2x - 6 \neq 0 \iff x \neq 3$$.

</details>

**Bài tập 2 (Thông hiểu).** Rút gọn phân thức: $$\dfrac{5x^2 - 5y^2}{x^2 - 2xy + y^2}$$ ($$x \neq y$$).

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{5(x - y)(x + y)}{(x - y)^2} = \dfrac{5(x + y)}{x - y}$$.

</details>

**Bài tập 3 (Vận dụng).** Dùng quy tắc đổi dấu để rút gọn phân thức $$\dfrac{4 - x^2}{x^2 - 2x}$$ ($$x \neq 0, x \neq 2$$).

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{-(x^2 - 4)}{x(x - 2)} = \dfrac{-(x - 2)(x + 2)}{x(x - 2)} = \dfrac{-(x + 2)}{x} = -\dfrac{x + 2}{x}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Phân thức đại số** có dạng $$\dfrac{A}{B}$$ với $$A, B$$ là đa thức và $$B$$ khác đa thức không; **ĐKXĐ** là điều kiện của biến để $$B \neq 0$$.
- **Hai phân thức bằng nhau:** $$\dfrac{A}{B} = \dfrac{C}{D} \iff A \cdot D = B \cdot C$$.
- **Tính chất cơ bản:** Nhân hoặc chia cả tử và mẫu cho cùng một đa thức khác $$0$$; đổi dấu cả tử và mẫu thì phân thức không đổi ($$\dfrac{A}{B} = \dfrac{-A}{-B}$$).
- Muốn **rút gọn phân thức**, phải **phân tích tử và mẫu thành nhân tử** rồi mới chia cho nhân tử chung (tuyệt đối không rút gọn các hạng tử ở phép cộng!).
</div>
