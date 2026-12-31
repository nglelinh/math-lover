---
layout: post
title: "Cộng, trừ đa thức một biến"
chapter: '22'
order: 3
lang: vi
categories:
- chapter22
lesson_type: required
excerpt: "Hai cách cộng, trừ đa thức một biến (hàng ngang và đặt cột dọc) và cách tìm đa thức chưa biết."
---

Cộng hai đa thức thực chất giống như gộp hai giỏ trái cây cùng loại: cam cộng với cam ($$x^2$$ với $$x^2$$), táo cộng với táo ($$x$$ với $$x$$), số cộng với số. Chỉ cần giữ đúng dấu của từng hạng tử, đặc biệt là khi thực hiện phép trừ!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- cộng, trừ hai đa thức một biến theo hàng ngang (bỏ dấu ngoặc và nhóm hạng tử cùng bậc);
- đặt tính cộng, trừ theo cột dọc bằng cách xếp thẳng hàng các đơn thức cùng bậc (biết chừa chỗ trống cho bậc bị khuyết);
- tìm được đa thức chưa biết $$M(x)$$ trong các đẳng thức như $$M(x) + A(x) = B(x)$$ hoặc $$A(x) - M(x) = B(x)$$;
- nhận xét được mối liên hệ giữa bậc của tổng, hiệu với bậc của hai đa thức ban đầu.

</div>

## Bài toán mở đầu

Một cửa hàng bán văn phòng phẩm theo dõi doanh thu và chi phí mỗi tuần phụ thuộc vào số lượng gói hàng $$x$$ bán ra. Trong tuần thứ nhất, doanh thu (nghìn đồng) được biểu diễn bởi đa thức $$D(x) = 5x^2 + 12x + 30$$, còn tổng chi phí nhập hàng và vận hành là $$C(x) = 2x^2 + 7x + 15$$.

Để biết cửa hàng lời hay lỗ khi bán được $$x$$ gói hàng, người quản lí cần tính biểu thức **lợi nhuận**:

$$L(x) = D(x) - C(x) = (5x^2 + 12x + 30) - (2x^2 + 7x + 15).$$

**Câu hỏi:** Làm thế nào để cộng hoặc trừ hai đa thức một biến nhanh chóng, chính xác mà không bị nhầm dấu giữa các hạng tử?

## Trực giác và Khám phá

Hãy nhớ lại cách ta cộng hai số tự nhiên ở tiểu học, chẳng hạn $$105 + 23$$: ta cộng hàng đơn vị với hàng đơn vị, hàng chục với hàng chục, hàng trăm với hàng trăm. Ở số $$105$$, chữ số $$0$$ ở hàng chục giúp giữ đúng "cột" cho hàng trăm.

Đa thức một biến hoạt động theo đúng nguyên lí đó, chỉ thay các hàng đơn vị, chục, trăm ($$1, 10, 100$$) bằng các luỹ thừa của $$x$$ ($$1, x, x^2, x^3, \ldots$$). Nhờ tính chất giao hoán, kết hợp của phép cộng và tính chất phân phối $$ax^k + bx^k = (a + b)x^k$$, ta chỉ được phép cộng hoặc trừ **các hạng tử có cùng số mũ của biến $$x$$**.

Ta có hai cách trình bày linh hoạt:
- **Cách hàng ngang:** Viết liền trên một dòng, bỏ dấu ngoặc rồi gom các hạng tử cùng bậc lại với nhau. Cách này rất nhanh khi đa thức ngắn.
- **Cách cột dọc:** Xếp các hạng tử cùng bậc thẳng một cột (giống đặt tính cộng trừ ở tiểu học). Nếu một đa thức bị khuyết bậc nào (ví dụ không có $$x^2$$), ta **chừa trống** vị trí đó để các cột không bị lệch hàng!

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Cộng, trừ hai đa thức theo hàng ngang).** Để tính $$P(x) + Q(x)$$ hoặc $$P(x) - Q(x)$$ theo hàng ngang:
1. Viết hai đa thức trong dấu ngoặc đơn, nối với nhau bằng dấu $$+$$ hoặc dấu $$-$$.
2. Áp dụng quy tắc bỏ dấu ngoặc (giữ nguyên dấu nếu trước ngoặc là dấu $$+$$; **đổi dấu tất cả** các hạng tử trong ngoặc nếu trước ngoặc là dấu $$-$$).
3. Nhóm các hạng tử có cùng bậc rồi cộng, trừ hệ số của chúng.
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 2 (Đặt tính cộng, trừ theo cột dọc).**
1. Thu gọn và sắp xếp cả hai đa thức theo luỹ thừa giảm dần (hoặc tăng dần) của biến $$x$$.
2. Đặt đa thức này dưới đa thức kia sao cho các đơn thức cùng bậc nằm **thẳng cột** với nhau (chừa trống hoặc viết $$0x^k$$ ở các bậc bị khuyết).
3. Cộng hoặc trừ các hệ số theo từng cột dọc.
</div>

<div class="textbook-statement" markdown="1">
**Nhận xét (Bậc của tổng và hiệu).** Bậc của đa thức tổng $$P(x) + Q(x)$$ và đa thức hiệu $$P(x) - Q(x)$$ (nếu khác đa thức không) luôn **nhỏ hơn hoặc bằng** bậc lớn nhất trong hai đa thức $$P(x), Q(x)$$. Bậc có thể bị giảm xuống nếu các hạng tử bậc cao nhất của hai đa thức triệt tiêu nhau.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Mẹo tránh sai dấu khi trừ.** Thay vì trừ trực tiếp từng cột dễ nhầm dấu (như $$-5x - (+x)$$ hay $$4 - (-7)$$), bạn có thể viết **đa thức đối** $$-Q(x)$$ (đổi dấu toàn bộ các hạng tử của $$Q(x)$$) rồi thực hiện phép **cộng** $$P(x) + [-Q(x)]$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Chỉ đổi dấu hạng tử đầu tiên khi trừ:** Viết $$(3x^2 - 5x + 4) - (2x^2 + x - 7) = 3x^2 - 5x + 4 - 2x^2 + x - 7$$ là **sai**. Phải đổi dấu cả ba hạng tử trong ngoặc thứ hai thành $$-2x^2 - x + 7$$.
- **Xếp lệch cột khi khuyết bậc:** Khi đặt cột dọc cho $$4x^3 - 2x + 5$$ và $$2x^3 + 3x^2 - 4$$, nếu viết $$-2x$$ thẳng cột với $$+3x^2$$ thì phép tính sẽ hỏng hoàn toàn.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Cách hàng ngang).** Cho $$P(x) = 3x^2 - 5x + 4$$ và $$Q(x) = 2x^2 + x - 7$$. Tính $$P(x) + Q(x)$$ và $$P(x) - Q(x)$$.

- Tính tổng:

  $$
  \begin{aligned}
  P(x) + Q(x) &= (3x^2 - 5x + 4) + (2x^2 + x - 7) \\
  &= (3 + 2)x^2 + (-5 + 1)x + (4 - 7) = 5x^2 - 4x - 3.
  \end{aligned}
  $$

- Tính hiệu (đổi dấu toàn bộ hạng tử của $$Q(x)$$):

  $$
  \begin{aligned}
  P(x) - Q(x) &= (3x^2 - 5x + 4) - (2x^2 + x - 7) \\
  &= 3x^2 - 5x + 4 - 2x^2 - x + 7 \\
  &= (3 - 2)x^2 + (-5 - 1)x + (4 + 7) = x^2 - 6x + 11.
  \end{aligned}
  $$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Đặt tính cột dọc với đa thức khuyết bậc).** Cho $$A(x) = 4x^3 - 2x + 5$$ (khuyết bậc $$x^2$$) và $$B(x) = 2x^3 + 3x^2 - 4$$ (khuyết bậc $$x$$). Tính $$A(x) + B(x)$$ và $$A(x) - B(x)$$ bằng cách đặt cột dọc.

Ta xếp thẳng cột theo các bậc $$x^3, x^2, x, \text{số tự do}$$ (chừa trống hoặc điền $$0$$ ở vị trí khuyết):

| Phép tính | $$x^3$$ | $$x^2$$ | $$x$$ | Hệ số tự do |
| :--- | :---: | :---: | :---: | :---: |
| $$A(x)$$ | $$4x^3$$ | | $$-2x$$ | $$+5$$ |
| $$+ \, B(x)$$ | $$+2x^3$$ | $$+3x^2$$ | | $$-4$$ |
| **$$A(x) + B(x)$$** | **$$6x^3$$** | **$$+3x^2$$** | **$$-2x$$** | **$$+1$$** |

Vậy $$A(x) + B(x) = 6x^3 + 3x^2 - 2x + 1$$.

Để tính $$A(x) - B(x)$$, ta cộng $$A(x)$$ với đa thức đối $$-B(x) = -2x^3 - 3x^2 + 4$$:

| Phép tính | $$x^3$$ | $$x^2$$ | $$x$$ | Hệ số tự do |
| :--- | :---: | :---: | :---: | :---: |
| $$A(x)$$ | $$4x^3$$ | | $$-2x$$ | $$+5$$ |
| $$+ \, [-B(x)]$$ | $$-2x^3$$ | $$-3x^2$$ | | $$+4$$ |
| **$$A(x) - B(x)$$** | **$$2x^3$$** | **$$-3x^2$$** | **$$-2x$$** | **$$+9$$** |

Vậy $$A(x) - B(x) = 2x^3 - 3x^2 - 2x + 9$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm đa thức chưa biết).** Tìm đa thức $$M(x)$$ biết:

$$(4x^2 - 3x + 7) - M(x) = 2x^2 + 5x - 1.$$

Ở đây $$M(x)$$ đóng vai trò là **số trừ**. Muốn tìm số trừ, ta lấy **số bị trừ** trừ đi **hiệu**:

$$
\begin{aligned}
M(x) &= (4x^2 - 3x + 7) - (2x^2 + 5x - 1) \\
&= 4x^2 - 3x + 7 - 2x^2 - 5x + 1 \\
&= (4 - 2)x^2 + (-3 - 5)x + (7 + 1) = 2x^2 - 8x + 8.
\end{aligned}
$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Quay lại bài toán mở đầu).** Với doanh thu $$D(x) = 5x^2 + 12x + 30$$ và chi phí $$C(x) = 2x^2 + 7x + 15$$, biểu thức lợi nhuận là:

$$L(x) = (5x^2 + 12x + 30) - (2x^2 + 7x + 15) = 3x^2 + 5x + 15.$$

Nếu tuần đó cửa hàng bán được $$x = 10$$ gói hàng thì lợi nhuận thu về là $$L(10) = 3 \cdot 10^2 + 5 \cdot 10 + 15 = 365$$ (nghìn đồng).
</div>

## Ứng dụng

- **Kinh tế học:** Phép trừ đa thức là công thức chuẩn để tính lợi nhuận ròng ($$\text{Lợi nhuận} = \text{Doanh thu} - \text{Chi phí}$$) hoặc tính tổng doanh thu nhiều quý bằng phép cộng đa thức.
- **Hình học:** Một hình tam giác có chu vi là $$P(x) = 7x^2 + 5x + 10$$, biết hai cạnh có độ dài lần lượt là $$2x^2 + x + 3$$ và $$3x^2 + 2x + 4$$. Để tìm cạnh thứ ba, ta chỉ cần lấy chu vi trừ đi tổng hai cạnh đã biết: $$2x^2 + 2x + 3$$.
- **Xử lý tín hiệu và Âm thanh:** Khi hai sóng âm gặp nhau tại cùng một điểm, sóng tổng hợp thu được bằng phép cộng các hàm mô tả hai sóng đó; tai nghe chống ồn chủ động tạo ra "sóng ngược dấu" để cộng lại triệt tiêu tiếng ồn.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa cộng và trừ đa thức một biến theo cột dọc]({{ site.baseurl }}/public/images/chapter22/ex_11_03_poly_add_sub.svg)

**Bài 1.** Cho $$P(x) = 5x^2 - 3x + 2$$ và $$Q(x) = -2x^2 + 7x - 5$$. Tính $$P(x) + Q(x)$$ và $$P(x) - Q(x)$$.

<details markdown="1">
<summary>Đáp án</summary>

- $$P(x) + Q(x) = (5 - 2)x^2 + (-3 + 7)x + (2 - 5) = 3x^2 + 4x - 3$$.
- $$P(x) - Q(x) = (5x^2 - 3x + 2) - (-2x^2 + 7x - 5) = 5x^2 - 3x + 2 + 2x^2 - 7x + 5 = 7x^2 - 10x + 7$$.

</details>

**Bài 2.** Tìm đa thức $$K(x)$$ biết $$K(x) + (3x^2 - 4x + 1) = 5x^2 + 2x - 6$$.

<details markdown="1">
<summary>Đáp án</summary>

$$K(x) = (5x^2 + 2x - 6) - (3x^2 - 4x + 1) = 5x^2 + 2x - 6 - 3x^2 + 4x - 1 = 2x^2 + 6x - 7$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Đặt tính theo cột dọc để tính tổng $$M(x) + N(x)$$ với $$M(x) = 3x^4 - 2x^2 + 7$$ và $$N(x) = -3x^4 + 5x^3 + 2x^2 - 4x$$.

<details markdown="1">
<summary>Đáp án</summary>

Sắp xếp và xếp thẳng cột các bậc $$x^4, x^3, x^2, x, \text{số tự do}$$:
- Bậc $$x^4$$: $$3x^4 + (-3x^4) = 0$$.
- Bậc $$x^3$$: $$0 + 5x^3 = 5x^3$$.
- Bậc $$x^2$$: $$-2x^2 + 2x^2 = 0$$.
- Bậc $$x$$: $$0 + (-4x) = -4x$$.
- Hệ số tự do: $$7 + 0 = 7$$.

Vậy $$M(x) + N(x) = 5x^3 - 4x + 7$$.

</details>

**Bài 4.** Cho hai đa thức $$A(x)$$ và $$B(x)$$ có bậc lần lượt là $$5$$ và $$3$$. Hỏi đa thức $$A(x) + B(x)$$ có bậc là bao nhiêu? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

Đa thức $$A(x) + B(x)$$ chắc chắn có bậc **$$5$$**. Vì $$B(x)$$ chỉ có bậc $$3$$ nên không chứa hạng tử $$x^5$$, do đó hạng tử bậc $$5$$ của $$A(x)$$ không thể bị triệt tiêu khi cộng với $$B(x)$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Chứng minh rằng tổng của ba đa thức $$P(x) = 2x^2 - 3x + 5$$, $$Q(x) = -5x^2 + 7x - 1$$ và $$R(x) = 3x^2 - 4x + 6$$ luôn là một hằng số không phụ thuộc vào $$x$$.

<details markdown="1">
<summary>Đáp án</summary>

$$
\begin{aligned}
P(x) + Q(x) + R(x) &= (2 - 5 + 3)x^2 + (-3 + 7 - 4)x + (5 - 1 + 6) \\
&= 0 \cdot x^2 + 0 \cdot x + 10 = 10.
\end{aligned}
$$

Vì tổng luôn bằng $$10$$ với mọi $$x$$ nên giá trị không phụ thuộc vào $$x$$.

</details>

**Bài 6.** Cho $$A(x) = x^3 - 2x^2 + 4x - 1$$. Tìm đa thức $$B(x)$$ sao cho $$A(x) + B(x) = 2x^2 - 5$$.

<details markdown="1">
<summary>Đáp án</summary>

$$B(x) = (2x^2 - 5) - (x^3 - 2x^2 + 4x - 1) = 2x^2 - 5 - x^3 + 2x^2 - 4x + 1 = -x^3 + 4x^2 - 4x - 4.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Bạn An khẳng định: *"Tổng của hai đa thức bậc $$3$$ bất kì luôn là một đa thức bậc $$3$$."* Khẳng định này đúng hay sai? Nếu sai, hãy nêu một ví dụ phản bác.

<details markdown="1">
<summary>Đáp án</summary>

Khẳng định này **sai**. Nếu hai đa thức bậc $$3$$ có hệ số của $$x^3$$ đối nhau thì khi cộng lại hạng tử bậc $$3$$ sẽ triệt tiêu.
Ví dụ: $$P(x) = 2x^3 + x + 1$$ (bậc $$3$$) và $$Q(x) = -2x^3 + x^2$$ (bậc $$3$$), khi đó $$P(x) + Q(x) = x^2 + x + 1$$ chỉ có bậc $$2$$.

</details>

**Bài 8.** So sánh ưu điểm và hạn chế của phương pháp cộng trừ theo hàng ngang và phương pháp đặt tính theo cột dọc. Khi nào em nên chọn cách nào?

<details markdown="1">
<summary>Đáp án</summary>

- **Hàng ngang:** Nhanh, gọn, phù hợp với đa thức có ít hạng tử hoặc khi cần rút gọn nhiều biểu thức nối tiếp nhau (như tìm đa thức $$M(x)$$). Dễ nhầm nếu đa thức dài.
- **Cột dọc:** Dễ kiểm soát, trực quan, rất hiệu quả khi đa thức có bậc cao và nhiều hạng tử; tuy nhiên mất công viết lại và phải cẩn thận chừa trống bậc khuyết.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 9.** Nếu $$P(x)$$ là đa thức bậc $$4$$ và $$Q(x)$$ cũng là đa thức bậc $$4$$ thì hiệu $$P(x) - Q(x)$$ có thể có bậc là những số nào? Hãy đưa ra ví dụ minh họa cho từng trường hợp có thể xảy ra.

**Bài 10.** Hãy viết số $$425$$ và số $$132$$ dưới dạng giá trị tại $$x = 10$$ của hai đa thức $$A(x) = 4x^2 + 2x + 5$$ và $$B(x) = x^2 + 3x + 2$$. Thử cộng hai đa thức rồi thay $$x = 10$$, sau đó suy nghĩ xem điều gì xảy ra nếu phép cộng hai số tự nhiên có "nhớ" sang hàng bên trái (như $$428 + 135$$).

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $$A(x) = 4x^3 - 2x + 1$$ và $$B(x) = -4x^3 + 5x^2 + 2x - 3$$. Tính $$A(x) + B(x)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$A(x) + B(x) = (4x^3 - 4x^3) + 5x^2 + (-2x + 2x) + (1 - 3) = 5x^2 - 2$$.

</details>

**Bài tập 2 (Thông hiểu).** Với $$A(x)$$ và $$B(x)$$ ở Bài tập 1, tính $$A(x) - B(x)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$A(x) - B(x) = (4x^3 - 2x + 1) - (-4x^3 + 5x^2 + 2x - 3) = 8x^3 - 5x^2 - 4x + 4$$.

</details>

**Bài tập 3 (Vận dụng).** Tìm đa thức $$M(x)$$ biết: $$M(x) - (2x^2 - 3x + 5) = x^2 + 4x - 2$$.

<details markdown="1">
<summary>Đáp án</summary>

$$M(x) = (x^2 + 4x - 2) + (2x^2 - 3x + 5) = 3x^2 + x + 3$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Chỉ cộng hoặc trừ được các hạng tử có **cùng số mũ** của biến $$x$$.
- Phép trừ đa thức: đổi dấu **tất cả** mọi hạng tử của đa thức bị trừ rồi cộng lại.
- Khi đặt tính cột dọc, luôn sắp xếp theo cùng một thứ tự (thường là giảm dần) và **chừa trống** vị trí của bậc bị khuyết.
</div>
