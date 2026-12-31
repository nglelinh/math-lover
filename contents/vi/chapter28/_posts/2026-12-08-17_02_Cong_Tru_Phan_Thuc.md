---
layout: post
title: "Cộng và trừ phân thức đại số"
chapter: '28'
order: 2
lang: vi
categories:
- chapter28
lesson_type: required
excerpt: "Cách tìm mẫu thức chung, quy đồng mẫu thức và thực hiện phép cộng, phép trừ các phân thức đại số."
---

Cộng, trừ hai phân thức có cùng nguyên tắc như cộng, trừ hai phân số: cùng mẫu thì giữ nguyên mẫu và cộng trừ tử; khác mẫu thì tìm **mẫu thức chung (MTC)** rồi quy đồng trước.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân tích các mẫu thức thành nhân tử để tìm **mẫu thức chung** gọn nhất;
- quy đồng mẫu thức và thực hiện phép cộng, phép trừ các phân thức đại số;
- sử dụng **phân thức đối** và quy tắc đổi dấu $$(B - A) = -(A - B)$$ để biến các mẫu đối nhau về cùng mẫu.

</div>

## Bài toán mở đầu

Hai đội công nhân cùng nhận sửa chữa một đoạn đường. Nếu làm một mình, đội A hoàn thành toàn bộ đoạn đường trong $$x$$ ngày ($$x > 0$$). Đội B có ít người hơn nên làm chậm hơn đội A đúng $$3$$ ngày, tức là mất $$x + 3$$ ngày mới xong một mình.

- Trong $$1$$ ngày, đội A làm được $$\dfrac{1}{x}$$ công việc.
- Trong $$1$$ ngày, đội B làm được $$\dfrac{1}{x + 3}$$ công việc.

Khi cả hai đội cùng hợp sức, phần công việc cả hai đội làm được trong $$1$$ ngày là tổng:

$$\dfrac{1}{x} + \dfrac{1}{x + 3}.$$

Tương tự, phần công việc chênh lệch mỗi ngày giữa đội A và đội B là hiệu $$\dfrac{1}{x} - \dfrac{1}{x + 3}$$.

**Câu hỏi:** Làm sao gộp hai phân thức có mẫu khác nhau như $$\dfrac{1}{x}$$ và $$\dfrac{1}{x + 3}$$ thành một phân thức duy nhất? Vì sao ta không thể đơn giản cộng tử với tử, mẫu với mẫu để ra $$\dfrac{2}{2x + 3}$$?

## Trực giác và Khám phá

Hãy thử kiểm tra ý tưởng "cộng thẳng tử với tử, mẫu với mẫu" bằng một con số cụ thể, chẳng hạn $$x = 2$$:
- Thực tế: $$\dfrac{1}{2} + \dfrac{1}{2 + 3} = \dfrac{1}{2} + \dfrac{1}{5} = \dfrac{5}{10} + \dfrac{2}{10} = \dfrac{7}{10} = 0{,}7$$.
- Nếu cộng nhầm: $$\dfrac{1 + 1}{2 + 5} = \dfrac{2}{7} \approx 0{,}286$$ — hoàn toàn sai!

Để cộng được hai phân số khác mẫu $$\dfrac{1}{2}$$ và $$\dfrac{1}{5}$$, ta phải chia nhỏ cả hai về cùng một đơn vị chung là $$\dfrac{1}{10}$$. Với phân thức đại số, vai trò đó thuộc về **mẫu thức chung (MTC)**.

Điểm chính để làm gọn phép tính là **phân tích các mẫu thức thành nhân tử trước khi tìm MTC**. Hãy tưởng tượng hai mẫu $$x^2 - 4$$ và $$x^2 + 2x$$:
- Nếu nhân thẳng hai mẫu với nhau, ta thu được đa thức bậc $$4$$ rất cồng kềnh.
- Nếu phân tích thành nhân tử: $$x^2 - 4 = (x - 2)(x + 2)$$ và $$x^2 + 2x = x(x + 2)$$, ta nhận ra chúng đã dùng chung khối $$(x + 2)$$ rồi! Vậy MTC chỉ cần là $$x(x - 2)(x + 2)$$ (bậc $$3$$), gọn hơn nhiều.

Đặc biệt, nếu gặp hai mẫu đối nhau như $$(x - 2)$$ và $$(2 - x)$$, ta không cần nhân chúng với nhau. Chỉ cần đổi dấu một phân thức (vì $$2 - x = -(x - 2)$$), hai mẫu lập tức trở nên giống hệt nhau!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phân thức đối).** Hai phân thức gọi là **đối nhau** nếu tổng của chúng bằng $$0$$. Phân thức đối của phân thức $$\dfrac{A}{B}$$ được ký hiệu là $$-\dfrac{A}{B}$$:

$$-\dfrac{A}{B} = \dfrac{-A}{B} = \dfrac{A}{-B}, \qquad \dfrac{A}{B} + \left(-\dfrac{A}{B}\right) = 0.$$
</div>

<div class="textbook-statement" markdown="1">
**Quy trình 1 (Tìm mẫu thức chung và quy đồng mẫu thức).** Muốn quy đồng mẫu thức nhiều phân thức, ta thực hiện theo $$3$$ bước:
1. **Phân tích các mẫu thức thành nhân tử** (nếu cần, đổi dấu để làm xuất hiện nhân tử chung) rồi tìm **MTC**: lấy tích của BCNN các hệ số dương với mọi nhân tử chung và riêng (mỗi nhân tử lấy số mũ **lớn nhất**).
2. **Tìm nhân tử phụ** của mỗi mẫu bằng cách chia MTC cho mẫu thức đó.
3. **Nhân cả tử và mẫu** của mỗi phân thức với nhân tử phụ tương ứng.
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Cộng, trừ hai phân thức).**
- **Cùng mẫu:** Muốn cộng (hoặc trừ) hai phân thức có cùng mẫu thức, ta cộng (hoặc trừ) các tử thức với nhau và giữ nguyên mẫu thức:

  $$\dfrac{A}{M} + \dfrac{B}{M} = \dfrac{A + B}{M}, \qquad \dfrac{A}{M} - \dfrac{B}{M} = \dfrac{A - B}{M} = \dfrac{A}{M} + \left(-\dfrac{B}{M}\right).$$

- **Khác mẫu:** Muốn cộng (hoặc trừ) hai phân thức có mẫu thức khác nhau, ta **quy đồng mẫu thức** rồi thực hiện phép cộng (hoặc trừ) các phân thức có cùng mẫu thức vừa tìm được, cuối cùng rút gọn kết quả (nếu có thể).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp khi trừ phân thức.**
Khi trừ hai phân thức cùng mẫu, nhiều học sinh quên đóng ngoặc cho **toàn bộ tử thức bị trừ**, dẫn đến chỉ đổi dấu hạng tử đầu tiên:
- **Sai:** $$\dfrac{2x}{x - 1} - \dfrac{x - 3}{x - 1} = \dfrac{2x - x - 3}{x - 1} = \dfrac{x - 3}{x - 1}$$.
- **Đúng:** $$\dfrac{2x}{x - 1} - \dfrac{x - 3}{x - 1} = \dfrac{2x - (x - 3)}{x - 1} = \dfrac{2x - x + 3}{x - 1} = \dfrac{x + 3}{x - 1}$$.

Hãy luôn **bọc tử thức bị trừ trong dấu ngoặc** trước khi phá ngoặc!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm MTC và quy đồng mẫu thức).** Quy đồng mẫu thức hai phân thức $$\dfrac{1}{x^2 - 4}$$ và $$\dfrac{3}{x^2 + 2x}$$ ($$x \neq 0, x \neq \pm 2$$).

*Lời giải.*
- Phân tích các mẫu thành nhân tử: $$x^2 - 4 = (x - 2)(x + 2)$$ và $$x^2 + 2x = x(x + 2)$$.
- Chọn mẫu thức chung: $$\text{MTC} = x(x - 2)(x + 2)$$.
- Nhân tử phụ của mẫu thứ nhất là $$x$$; nhân tử phụ của mẫu thứ hai là $$(x - 2)$$.
- Quy đồng:

  $$\dfrac{1}{x^2 - 4} = \dfrac{1 \cdot x}{(x - 2)(x + 2) \cdot x} = \dfrac{x}{x(x - 2)(x + 2)},$$

  $$\dfrac{3}{x^2 + 2x} = \dfrac{3(x - 2)}{x(x + 2)(x - 2)} = \dfrac{3x - 6}{x(x - 2)(x + 2)}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Cộng phân thức có mẫu đối nhau).** Tính: $$\dfrac{x}{x - 2} + \dfrac{4}{2 - x}$$ ($$x \neq 2$$).

*Lời giải.*
Nhận thấy $$2 - x = -(x - 2)$$, ta đổi dấu cả tử và mẫu của phân thức thứ hai:

$$\dfrac{4}{2 - x} = \dfrac{-4}{-(2 - x)} = -\dfrac{4}{x - 2}.$$

Khi đó hai phân thức đã có cùng mẫu $$(x - 2)$$:

$$\dfrac{x}{x - 2} + \dfrac{4}{2 - x} = \dfrac{x}{x - 2} - \dfrac{4}{x - 2} = \dfrac{x - 4}{x - 2}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Phép tính phối hợp cộng, trừ và rút gọn kết quả).** Rút gọn biểu thức:

$$P = \dfrac{x + 1}{x - 1} - \dfrac{x - 1}{x + 1} - \dfrac{4}{1 - x^2} \qquad (x \neq \pm 1).$$

*Lời giải.*
Đổi dấu phân thức cuối: $$-\dfrac{4}{1 - x^2} = +\dfrac{4}{x^2 - 1} = \dfrac{4}{(x - 1)(x + 1)}$$.
Chọn $$\text{MTC} = (x - 1)(x + 1)$$. Quy đồng và tính:

$$\begin{aligned}
P &= \dfrac{(x + 1)^2}{(x - 1)(x + 1)} - \dfrac{(x - 1)^2}{(x - 1)(x + 1)} + \dfrac{4}{(x - 1)(x + 1)} \\
&= \dfrac{(x^2 + 2x + 1) - (x^2 - 2x + 1) + 4}{(x - 1)(x + 1)} \\
&= \dfrac{4x + 4}{(x - 1)(x + 1)} = \dfrac{4(x + 1)}{(x - 1)(x + 1)} = \dfrac{4}{x - 1}.
\end{aligned}$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Cộng, trừ đa thức với phân thức).** Thực hiện phép tính: $$Q = x + 1 - \dfrac{x^2 + 1}{x - 1}$$ ($$x \neq 1$$).

*Lời giải.*
Coi đa thức $$(x + 1)$$ là phân thức $$\dfrac{x + 1}{1}$$, chọn $$\text{MTC} = x - 1$$:

$$Q = \dfrac{(x + 1)(x - 1)}{x - 1} - \dfrac{x^2 + 1}{x - 1} = \dfrac{(x^2 - 1) - (x^2 + 1)}{x - 1} = \dfrac{x^2 - 1 - x^2 - 1}{x - 1} = -\dfrac{2}{x - 1}.$$
</div>

## Ứng dụng

1. **Quay lại bài toán làm chung công việc.** Tổng phần công việc hai đội làm được trong $$1$$ ngày là:

   $$\dfrac{1}{x} + \dfrac{1}{x + 3} = \dfrac{x + 3}{x(x + 3)} + \dfrac{x}{x(x + 3)} = \dfrac{2x + 3}{x(x + 3)}.$$

   Nếu đội A làm một mình hết $$x = 6$$ ngày (đội B hết $$9$$ ngày), trong $$1$$ ngày cả hai đội làm được $$\dfrac{2 \cdot 6 + 3}{6 \cdot 9} = \dfrac{15}{54} = \dfrac{5}{18}$$ công việc. Như vậy cả hai đội cùng làm sẽ hoàn thành công việc trong $$\dfrac{18}{5} = 3{,}6$$ ngày.

2. **Mạch điện mắc song song trong Vật lí.** Khi mắc song song hai điện trở $$R_1$$ và $$R_2$$, điện trở tương đương $$R_{\text{tđ}}$$ thỏa mãn:

   $$\dfrac{1}{R_{\text{tđ}}} = \dfrac{1}{R_1} + \dfrac{1}{R_2} = \dfrac{R_2 + R_1}{R_1 R_2} \implies R_{\text{tđ}} = \dfrac{R_1 R_2}{R_1 + R_2}.$$

   Nhờ phép cộng phân thức, ta thu ngay công thức tính nhanh điện trở song song mà không cần tính qua giá trị nghịch đảo trung gian.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa quy đồng mẫu thức chung để cộng trừ phân thức]({{ site.baseurl }}/public/images/chapter28/ex_17_02_rat_add_sub.svg)

1. Thực hiện phép tính: $$\dfrac{2}{x + 3} + \dfrac{3}{x - 3} - \dfrac{5x + 3}{x^2 - 9}$$ ($$x \neq \pm 3$$).
2. Thực hiện phép trừ: $$\dfrac{3x - 2}{2x - 1} - \dfrac{x - 1}{2x - 1}$$ ($$x \neq \dfrac{1}{2}$$).

<details markdown="1">
<summary>Đáp án</summary>

1. $$\text{MTC} = (x + 3)(x - 3) = x^2 - 9$$:

   $$\dfrac{2(x - 3) + 3(x + 3) - (5x + 3)}{(x + 3)(x - 3)} = \dfrac{2x - 6 + 3x + 9 - 5x - 3}{x^2 - 9} = \dfrac{0}{x^2 - 9} = 0.$$

2. $$\dfrac{(3x - 2) - (x - 1)}{2x - 1} = \dfrac{3x - 2 - x + 1}{2x - 1} = \dfrac{2x - 1}{2x - 1} = 1$$.

</details>

### Bậc 2: Hiểu khái niệm

1. Tìm mẫu thức chung gọn nhất của ba phân thức: $$\dfrac{1}{4x^2 - 4}$$, $$\dfrac{1}{6x + 6}$$, $$\dfrac{1}{3x^2 - 3x}$$.
2. Viết phân thức đối của mỗi phân thức sau dưới hai dạng khác nhau: $$\dfrac{x - 5}{x + 2}$$ và $$\dfrac{-3}{x^2 + 1}$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Phân tích mẫu: $$4x^2 - 4 = 4(x - 1)(x + 1)$$; $$6x + 6 = 6(x + 1)$$; $$3x^2 - 3x = 3x(x - 1)$$.
   BCNN của $$(4; 6; 3)$$ là $$12$$. Vậy $$\text{MTC} = 12x(x - 1)(x + 1)$$.
2. - Phân thức đối của $$\dfrac{x - 5}{x + 2}$$ là $$-\dfrac{x - 5}{x + 2} = \dfrac{5 - x}{x + 2}$$ (hoặc $$\dfrac{x - 5}{-x - 2}$$).
   - Phân thức đối của $$\dfrac{-3}{x^2 + 1}$$ là $$\dfrac{3}{x^2 + 1} = -\dfrac{-3}{x^2 + 1}$$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Rút gọn tổng sau bằng cách tách mỗi phân thức thành hiệu hai phân thức đơn giản:

   $$S = \dfrac{1}{x(x + 1)} + \dfrac{1}{(x + 1)(x + 2)} + \dfrac{1}{(x + 2)(x + 3)} \qquad (x \notin \{0; -1; -2; -3\}).$$

2. Chứng minh rằng biểu thức $$M = \dfrac{x}{x - y} + \dfrac{y}{y - x}$$ luôn nhận một giá trị hằng số với mọi $$x \neq y$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Nhận thấy $$\dfrac{1}{x(x + 1)} = \dfrac{1}{x} - \dfrac{1}{x + 1}$$, tương tự cho hai số hạng sau:

   $$S = \left(\dfrac{1}{x} - \dfrac{1}{x + 1}\right) + \left(\dfrac{1}{x + 1} - \dfrac{1}{x + 2}\right) + \left(\dfrac{1}{x + 2} - \dfrac{1}{x + 3}\right) = \dfrac{1}{x} - \dfrac{1}{x + 3} = \dfrac{3}{x(x + 3)}.$$

2. Đổi dấu phân thức thứ hai: $$M = \dfrac{x}{x - y} - \dfrac{y}{x - y} = \dfrac{x - y}{x - y} = 1$$ (hằng số với mọi $$x \neq y$$).

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Để tính $$\dfrac{1}{x - 1} + \dfrac{1}{x + 1} + \dfrac{2}{x^2 + 1}$$, bạn Hà quy đồng cả ba phân thức cùng lúc với $$\text{MTC} = (x - 1)(x + 1)(x^2 + 1)$$, còn bạn Nam cộng hai phân thức đầu trước rồi mới cộng với phân thức thứ ba. Theo em, cách nào tính nhanh và ít nhầm dấu hơn? Hãy thử thực hiện theo cách của bạn Nam.
2. Cho phân thức $$\dfrac{2x + 1}{x - 3}$$. Có phải cứ hiệu của hai phân thức có tử dương thì kết quả luôn dương không? Lấy phản ví dụ minh họa.

<details markdown="1">
<summary>Đáp án</summary>

1. Cách của bạn Nam gọn hơn rất nhiều vì hai phân thức đầu cộng lại ra mẫu $$(x^2 - 1)$$, kết hợp với $$(x^2 + 1)$$ thành $$(x^4 - 1)$$:

   $$\left(\dfrac{1}{x - 1} + \dfrac{1}{x + 1}\right) + \dfrac{2}{x^2 + 1} = \dfrac{2x}{x^2 - 1} + \dfrac{2}{x^2 + 1} = \dfrac{2x(x^2 + 1) + 2(x^2 - 1)}{x^4 - 1} = \dfrac{2x^3 + 2x^2 + 2x - 2}{x^4 - 1}.$$

2. Không! Vì dấu của phân thức phụ thuộc vào cả tử và mẫu, hoặc tử sau khi quy đồng có thể âm. Ví dụ với $$x > 0$$: $$\dfrac{1}{x + 2} - \dfrac{1}{x + 1} = \dfrac{-1}{(x + 1)(x + 2)} < 0$$ dù cả hai phân thức ban đầu đều có tử dương ($$1 > 0$$).

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu tổng quát hóa bài toán ở Bậc 3 thành $$n$$ phân thức $$\dfrac{1}{x(x+1)} + \dfrac{1}{(x+1)(x+2)} + \dots + \dfrac{1}{(x+n-1)(x+n)}$$, em dự đoán kết quả rút gọn sẽ có dạng như thế nào?
2. Trong mạch điện gồm ba điện trở $$R_1, R_2, R_3$$ mắc song song, hãy viết biểu thức tính điện trở tương đương $$R_{\text{tđ}}$$ dưới dạng một phân thức duy nhất theo $$R_1, R_2, R_3$$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Thực hiện phép tính: $$\dfrac{3x + 1}{x + 2} + \dfrac{x + 7}{x + 2}$$ ($$x \neq -2$$).

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{(3x + 1) + (x + 7)}{x + 2} = \dfrac{4x + 8}{x + 2} = \dfrac{4(x + 2)}{x + 2} = 4$$.

</details>

**Bài tập 2 (Thông hiểu).** Tính: $$\dfrac{1}{x - 1} - \dfrac{1}{x + 1}$$ ($$x \neq \pm 1$$).

<details markdown="1">
<summary>Đáp án</summary>

$$\text{MTC} = (x - 1)(x + 1)$$.
$$\dfrac{x + 1}{(x - 1)(x + 1)} - \dfrac{x - 1}{(x - 1)(x + 1)} = \dfrac{(x + 1) - (x - 1)}{x^2 - 1} = \dfrac{2}{x^2 - 1}$$.

</details>

**Bài tập 3 (Vận dụng).** Rút gọn biểu thức: $$P = \dfrac{x^2}{x^2 - 9} + \dfrac{3}{x + 3}$$ ($$x \neq \pm 3$$).

<details markdown="1">
<summary>Đáp án</summary>

$$\text{MTC} = (x - 3)(x + 3)$$.
$$P = \dfrac{x^2 + 3(x - 3)}{(x - 3)(x + 3)} = \dfrac{x^2 + 3x - 9}{x^2 - 9}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Quy đồng mẫu thức:** Phân tích các mẫu thành nhân tử $$\to$$ lập **MTC** (BCNN các hệ số và các nhân tử với số mũ lớn nhất) $$\to$$ nhân cả tử và mẫu với nhân tử phụ.
- **Cộng, trừ cùng mẫu:** Giữ nguyên mẫu, cộng hoặc trừ tử thức.
- **Đổi dấu mẫu đối nhau:** Dùng $$B - A = -(A - B)$$ để đưa hai mẫu đối nhau về cùng một mẫu, tránh nhân mẫu cồng kềnh.
- Khi **trừ hai phân thức**, luôn bọc toàn bộ tử thức bị trừ trong dấu ngoặc để tránh sai dấu!
</div>
