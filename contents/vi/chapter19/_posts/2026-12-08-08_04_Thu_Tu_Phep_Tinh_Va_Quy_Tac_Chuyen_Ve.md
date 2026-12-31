---
layout: post
title: "Thứ tự thực hiện phép tính và quy tắc chuyển vế"
chapter: '19'
order: 4
lang: vi
categories:
- chapter19
lesson_type: required
excerpt: "Thứ tự ưu tiên phép tính với số hữu tỉ, quy tắc dấu ngoặc và quy tắc chuyển vế đổi dấu để tìm x."
---

Một biểu thức vừa có dấu ngoặc, luỹ thừa, phân số và số thập phân cần được tính theo đúng thứ tự để mọi người luôn ra cùng một đáp số. Khi tìm $$x$$ trong một đẳng thức, **quy tắc chuyển vế** giúp chuyển hạng tử qua dấu bằng nhanh gọn mà không phải thử lại nhiều lần.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện đúng thứ tự phép tính trong $$\mathbb{Q}$$ (cả có ngoặc và không ngoặc);
- bỏ hoặc đặt dấu ngoặc đứng sau dấu `+` và dấu `-` chính xác;
- vận dụng **quy tắc chuyển vế** để giải các bài toán tìm $$x$$ dạng cơ bản và nâng cao.

</div>

## Bài toán mở đầu

Trên một chiếc cân thăng bằng hai đĩa, đĩa bên trái đặt một túi gạo nặng $$x\text{ kg}$$ và một quả cân $$\dfrac{2}{5}\text{ kg}$$; đĩa bên phải đặt một quả cân $$1{,}4\text{ kg}$$. Hai đĩa đang nằm ngang bằng nhau: $$x + \dfrac{2}{5} = 1{,}4$$. Nếu em nhấc bỏ quả cân $$\dfrac{2}{5}\text{ kg}$$ ở đĩa trái thì đĩa cân sẽ bị lệch, trừ khi em cũng bớt đi đúng $$\dfrac{2}{5}\text{ kg}$$ ở đĩa phải để giữ thăng bằng: $$x = 1{,}4 - \dfrac{2}{5}$$.

Cùng lúc đó, khi tính biểu thức $$5 - 3 \cdot \dfrac{1}{2} + \left(\dfrac{1}{2}\right)^2$$, nếu một người tính $$5 - 3 = 2$$ trước rồi mới nhân, còn người kia tính luỹ thừa và phép nhân trước, hai người sẽ ra hai kết quả hoàn toàn khác nhau.

**Câu hỏi:** Tại sao toán học phải quy ước một thứ tự ưu tiên chặt chẽ cho các phép tính, và cơ sở nào đứng sau mẹo "chuyển vế thì đổi dấu" khi giải bài toán tìm $$x$$?

## Trực giác và Khám phá

Ba quy tắc trong bài học này đều xuất phát từ những lí do rất tự nhiên:

- **Vì sao có thứ tự Luỹ thừa $$\to$$ Nhân/Chia $$\to$$ Cộng/Trừ?** Hãy xem bậc "đóng gói" của phép tính: luỹ thừa là phép nhân lặp lại (gói gọn nhiều phép nhân), phép nhân là phép cộng lặp lại (gói gọn nhiều phép cộng). Muốn tính giá trị, ta phải "mở gói" từ cấp cao nhất (luỹ thừa) xuống cấp trung gian (nhân/chia) rồi mới đến phép cộng/trừ cuối cùng. Dấu ngoặc là ngoại lệ dùng để chỉ định phần việc ưu tiên làm trước.
- **Vì sao dấu `-` trước ngoặc lại đổi dấu mọi số hạng bên trong?** Một dấu `-` đứng trước ngoặc thực chất là nhân toàn bộ phần trong ngoặc với $$-1$$:
  $$-(a - b + c) = (-1) \cdot (a - b + c) = -a + b - c.$$
- **Vì sao chuyển vế lại đổi dấu?** Giống như chiếc cân thăng bằng: muốn bỏ $$+a$$ ở vế trái của $$x + a = b$$, ta cộng thêm số đối $$-a$$ vào **cả hai vế** để giữ dấu bằng đúng:
  $$(x + a) - a = b - a \implies x = b - a.$$
  Nhìn ngắn gọn, ta thấy hạng tử $$+a$$ như vừa "nhảy" từ vế trái sang vế phải và đổi thành $$-a$$.

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**Quy ước (Thứ tự thực hiện các phép tính trong $$\mathbb{Q}$$).**

- **Biểu thức không có dấu ngoặc:** Thực hiện theo thứ tự:
  $$\text{Luỹ thừa} \longrightarrow \text{Nhân và Chia (từ trái sang phải)} \longrightarrow \text{Cộng và Trừ (từ trái sang phải)}.$$
- **Biểu thức có dấu ngoặc:** Tính trong ngoặc trước theo thứ tự từ trong ra ngoài:
  $$\text{Ngoặc tròn } (...) \longrightarrow \text{Ngoặc vuông } [...] \longrightarrow \text{Ngoặc nhọn } \{...\}.$$
</div>

<div class="textbook-definition" markdown="1">
**Quy tắc 1 (Quy tắc dấu ngoặc).**
- Khi bỏ dấu ngoặc có dấu **`+`** đằng trước, ta **giữ nguyên dấu** của các số hạng trong ngoặc:
  $$a + (b - c + d) = a + b - c + d.$$
- Khi bỏ dấu ngoặc có dấu **`-`** đằng trước, ta phải **đổi dấu tất cả** các số hạng trong ngoặc (`+` thành `-`, `-` thành `+`):
  $$a - (b - c + d) = a - b + c - d.$$
</div>

Ngược lại, khi đặt các số hạng vào trong ngoặc: nếu đặt dấu `+` trước ngoặc thì giữ nguyên dấu các số hạng; nếu đặt dấu `-` trước ngoặc thì phải đổi dấu tất cả các số hạng đưa vào ngoặc.

<div class="textbook-theorem" markdown="1">
**Quy tắc 2 (Quy tắc chuyển vế).** Khi chuyển một số hạng từ vế này sang vế kia của một đẳng thức, ta phải **đổi dấu** số hạng đó (`+` thành `-`, `-` thành `+`):

$$x + a = b \iff x = b - a, \qquad x - a = b \iff x = b + a.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý lỗi sai thường gặp.**

- **Quên đổi dấu các số hạng sau trong ngoặc:** Khi bỏ ngoặc $$5 - (2 - x)$$, nhiều bạn chỉ đổi dấu số $$2$$ thành $$5 - 2 - x$$ mà quên đổi $$-x$$ thành $$+x$$. Đáp án đúng phải là $$5 - 2 + x$$.
- **Nhầm chuyển vế của phép cộng với phép nhân:** Quy tắc chuyển vế đổi dấu chỉ áp dụng cho **số hạng** (phép cộng/trừ), **không** áp dụng cho thừa số (phép nhân/chia). Ví dụ với $$2x = 6$$, không được viết $$x = 6 - 2$$ mà phải chia hai vế cho $$2$$: $$x = 6 : 2 = 3$$.
- **Bị "dụ" bởi số tròn đẹp:** Trong biểu thức $$5 - 3 \cdot \dfrac{1}{2}$$, nhiều bạn thấy $$5 - 3 = 2$$ quá đẹp nên trừ trước. Phải luôn nhân trước: $$5 - \dfrac{3}{2} = \dfrac{7}{2}$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Thứ tự phép tính có ngoặc và luỹ thừa).** Tính giá trị biểu thức:
$$A = \dfrac{3}{4} - \left[0{,}25 + \left(\dfrac{1}{2}\right)^2\right] : \dfrac{1}{3} \qquad \text{và} \qquad B = 1{,}5 - \left[\dfrac{2}{3} - \left(-\dfrac{1}{2}\right)^2\right] \cdot \dfrac{12}{5}.$$

**Lời giải:**
- Với $$A$$: tính luỹ thừa trong ngoặc vuông, rồi cộng trong ngoặc, sau đó chia trước trừ sau:
  $$A = \dfrac{3}{4} - \left[\dfrac{1}{4} + \dfrac{1}{4}\right] \cdot 3 = \dfrac{3}{4} - \dfrac{1}{2} \cdot 3 = \dfrac{3}{4} - \dfrac{3}{2} = \dfrac{3}{4} - \dfrac{6}{4} = -\dfrac{3}{4}.$$
- Với $$B$$: tính $$\left(-\dfrac{1}{2}\right)^2 = \dfrac{1}{4}$$ trước:
  $$B = \dfrac{3}{2} - \left[\dfrac{2}{3} - \dfrac{1}{4}\right] \cdot \dfrac{12}{5} = \dfrac{3}{2} - \dfrac{5}{12} \cdot \dfrac{12}{5} = \dfrac{3}{2} - 1 = \dfrac{1}{2}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Bỏ dấu ngoặc để tính hợp lí).** Tính giá trị biểu thức:
$$C = \left(3{,}75 - \dfrac{5}{8}\right) - \left(1{,}75 - \dfrac{13}{8}\right).$$

**Lời giải:**
Bỏ dấu ngoặc (chú ý dấu `-` trước ngoặc thứ hai đổi dấu cả hai số hạng bên trong) rồi nhóm các cặp hợp lí:

$$C = 3{,}75 - \dfrac{5}{8} - 1{,}75 + \dfrac{13}{8} = (3{,}75 - 1{,}75) + \left(\dfrac{13}{8} - \dfrac{5}{8}\right) = 2 + 1 = 3.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Giải bài toán tìm $$x$$ bằng quy tắc chuyển vế).** Tìm $$x$$, biết:
1. $$\dfrac{2}{3} - \dfrac{5}{4}x = \dfrac{1}{6}$$; $$\qquad$$ 2. $$\dfrac{3}{5}x - \dfrac{1}{2} = \dfrac{2}{5}x + \dfrac{1}{4}$$.

**Lời giải:**
1. Chuyển $$\dfrac{2}{3}$$ sang vế phải và đổi dấu thành $$-\dfrac{2}{3}$$:
   $$-\dfrac{5}{4}x = \dfrac{1}{6} - \dfrac{2}{3} = \dfrac{1}{6} - \dfrac{4}{6} = -\dfrac{3}{6} = -\dfrac{1}{2}.$$
   Chia cả hai vế cho $$-\dfrac{5}{4}$$:
   $$x = \left(-\dfrac{1}{2}\right) : \left(-\dfrac{5}{4}\right) = \dfrac{1}{2} \cdot \dfrac{4}{5} = \dfrac{2}{5}.$$

2. Chuyển các hạng tử chứa $$x$$ sang vế trái, các số hạng tự do sang vế phải (đổi dấu khi chuyển):
   $$\dfrac{3}{5}x - \dfrac{2}{5}x = \dfrac{1}{4} + \dfrac{1}{2} \implies \dfrac{1}{5}x = \dfrac{3}{4} \implies x = \dfrac{3}{4} : \dfrac{1}{5} = \dfrac{15}{4}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm $$x$$ nâng cao có chứa luỹ thừa).** Tìm $$x$$, biết:
$$\left(2x - \dfrac{1}{3}\right)^2 = \dfrac{4}{9}.$$

**Lời giải:**
Vì $$\dfrac{4}{9} = \left(\dfrac{2}{3}\right)^2 = \left(-\dfrac{2}{3}\right)^2$$, nên biểu thức bên trong ngoặc có thể nhận hai giá trị đối nhau:
- Trường hợp 1: $$2x - \dfrac{1}{3} = \dfrac{2}{3} \implies 2x = \dfrac{2}{3} + \dfrac{1}{3} = 1 \implies x = \dfrac{1}{2}$$.
- Trường hợp 2: $$2x - \dfrac{1}{3} = -\dfrac{2}{3} \implies 2x = -\dfrac{2}{3} + \dfrac{1}{3} = -\dfrac{1}{3} \implies x = -\dfrac{1}{6}$$.

Vậy $$x \in \left\{\dfrac{1}{2}; \; -\dfrac{1}{6}\right\}$$.
</div>

## Ứng dụng

Thứ tự phép tính và quy tắc chuyển vế là bộ công cụ chính trong lập trình và khoa học:

- **Tin học và bảng tính (Excel/Python):** Mọi ngôn ngữ lập trình và phần mềm bảng tính đều tuân theo thứ tự `Luỹ thừa -> Nhân/Chia -> Cộng/Trừ`. Nếu muốn tính trung bình cộng của $$a$$ và $$b$$ mà quên ngoặc tròn thành `=A1+B1/2` thay vì `=(A1+B1)/2`, máy tính sẽ chỉ chia đôi `B1` rồi cộng với `A1`!
- **Tài chính và lập kế hoạch:** Khi biết ngân sách tổng $$T$$, chi phí cố định $$C$$ và đơn giá $$p$$ cho $$x$$ sản phẩm ($$px + C = T$$), quy tắc chuyển vế giúp tìm ngay số lượng sản phẩm tối đa $$x = \dfrac{T - C}{p}$$.
- **Vật lý và đời sống:** Từ công thức đổi nhiệt độ $$F = \dfrac{9}{5}C + 32$$, chuyển vế và chia hai vế giúp ta đảo ngược lại công thức đổi từ độ F sang độ C: $$C = \dfrac{5}{9}(F - 32)$$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa thứ tự thực hiện phép tính số hữu tỉ]({{ site.baseurl }}/public/images/chapter19/ex_08_04_order_ops.svg)

1. Tính giá trị các biểu thức sau:
   a) $$\dfrac{1}{2} - \dfrac{3}{4} \cdot \left(-\dfrac{2}{3}\right)^2$$; $$\quad$$ b) $$\left(1{,}2 - \dfrac{1}{5}\right) : \dfrac{2}{3} + \dfrac{1}{2}$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$\dfrac{1}{2} - \dfrac{3}{4} \cdot \dfrac{4}{9} = \dfrac{1}{2} - \dfrac{1}{3} = \dfrac{1}{6}$$.

b) $$\left(1{,}2 - 0{,}2\right) \cdot \dfrac{3}{2} + \dfrac{1}{2} = 1 \cdot \dfrac{3}{2} + \dfrac{1}{2} = 2$$.

</details>

2. Tìm $$x$$, biết:
   a) $$x - \dfrac{3}{4} = -\dfrac{5}{6}$$; $$\quad$$ b) $$\dfrac{1}{3}x + 0{,}5 = \dfrac{5}{6}$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$x = -\dfrac{5}{6} + \dfrac{3}{4} = \dfrac{-10}{12} + \dfrac{9}{12} = -\dfrac{1}{12}$$.

b) $$\dfrac{1}{3}x = \dfrac{5}{6} - \dfrac{1}{2} = \dfrac{1}{3} \implies x = 1$$.

</details>

### Bậc 2: Hiểu khái niệm

1. Bỏ dấu ngoặc rồi tính nhanh:
   $$M = \left(4{,}25 - \dfrac{7}{9}\right) - \left(2{,}25 - \dfrac{16}{9}\right).$$

<details markdown="1">
<summary>Đáp án</summary>

$$M = 4{,}25 - \dfrac{7}{9} - 2{,}25 + \dfrac{16}{9} = (4{,}25 - 2{,}25) + \left(\dfrac{16}{9} - \dfrac{7}{9}\right) = 2 + 1 = 3.$$

</details>

2. Hãy đặt dấu ngoặc thích hợp vào biểu thức $$8 - 4 : 2 + 2$$ để nhận được:
   a) kết quả lớn nhất có thể;
   b) kết quả nhỏ nhất có thể.

<details markdown="1">
<summary>Đáp án</summary>

a) $$(8 - 4) : 2 + 2 = 4 : 2 + 2 = 4$$ (hoặc $$8 - 4 : (2 + 2) = 7$$ — thực chất $$8 - 4 : (2 + 2) = 7$$ lớn hơn!). Kiểm tra: nếu không có ngoặc là $$8 - 2 + 2 = 8$$, lớn nhất chính là không cần ngoặc hoặc $$(8 - 4 : 2) + 2 = 8$$.

b) Để nhỏ nhất, ta làm số bị trừ nhỏ nhất hoặc số chia nhỏ nhất: $$8 - 4 : 2 + 2$$ không thể cho số âm, giá trị nhỏ nhất là $$(8 - 4) : (2 + 2) = 4 : 4 = 1$$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Tìm $$x$$, biết:
   $$\dfrac{2}{3}\left(x - \dfrac{1}{2}\right) - \dfrac{1}{4}\left(x + 2\right) = \dfrac{1}{6}.$$

<details markdown="1">
<summary>Đáp án</summary>

Nhân phân phối và bỏ ngoặc:

$$\dfrac{2}{3}x - \dfrac{1}{3} - \dfrac{1}{4}x - \dfrac{1}{2} = \dfrac{1}{6}.$$

Nhóm các hạng tử chứa $$x$$ và chuyển hằng số sang vế phải:

$$\left(\dfrac{2}{3} - \dfrac{1}{4}\right)x = \dfrac{1}{6} + \dfrac{1}{3} + \dfrac{1}{2} \implies \dfrac{5}{12}x = 1 \implies x = \dfrac{12}{5}.$$

</details>

2. Tìm $$x$$, biết: $$\left(\dfrac{1}{2}x + \dfrac{3}{4}\right)^2 + \left(y - \dfrac{1}{3}\right)^2 = 0$$ (tìm cả $$x$$ và $$y$$).

<details markdown="1">
<summary>Đáp án</summary>

Vì bình phương của mọi số hữu tỉ luôn lớn hơn hoặc bằng $$0$$, tổng của hai bình phương bằng $$0$$ khi và chỉ khi **cả hai** số hạng cùng bằng $$0$$:
- $$\dfrac{1}{2}x + \dfrac{3}{4} = 0 \implies \dfrac{1}{2}x = -\dfrac{3}{4} \implies x = -\dfrac{3}{2}$$.
- $$y - \dfrac{1}{3} = 0 \implies y = \dfrac{1}{3}$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Bạn Nam giải phương trình $$3 - 2x = 7$$ như sau:
   *"Chuyển $$3$$ sang vế phải được $$2x = 7 - 3 = 4$$, suy ra $$x = 2$$"*.
   Bạn Nam đã mắc lỗi sai gì? Hãy chỉ ra lỗi sai đó và giải lại cho đúng.

<details markdown="1">
<summary>Đáp án</summary>

Khi chuyển số $$3$$ từ vế trái sang vế phải, dấu trừ trước $$2x$$ vẫn thuộc về hạng tử $$-2x$$, nhưng bạn Nam đã làm mất dấu trừ đó!

Lời giải đúng: $$-2x = 7 - 3 = 4 \implies x = 4 : (-2) = -2$$.

</details>

2. Trong ngôn ngữ lập trình Python hoặc bảng tính Excel, phép chia `/` và phép nhân `*` có cùng độ ưu tiên và thực hiện từ trái sang phải. Theo em, biểu thức `1 / 2 * 4` trên máy tính sẽ ra kết quả là `2.0` hay `0.125`? Nếu muốn tính $$\dfrac{1}{2 \cdot 4}$$, ta phải gõ như thế nào?

<details markdown="1">
<summary>Đáp án</summary>

Vì thực hiện từ trái sang phải, `1 / 2 * 4` được tính thành `(1 / 2) * 4 = 0.5 * 4 = 2.0`.

Muốn tính $$\dfrac{1}{2 \cdot 4} = 0{,}125$$, ta bắt buộc phải thêm ngoặc ở mẫu: `1 / (2 * 4)`.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu ta thay dấu bằng `=` bằng dấu bất đẳng thức `<` (ví dụ $$x + \dfrac{1}{2} < 3$$), quy tắc chuyển vế đổi dấu có còn đúng không? Còn khi chia hai vế cho một số âm (như $$-2x < 4$$) thì sao?
2. Trên một số máy tính bỏ túi đời cũ (chỉ tính tuần tự theo thứ tự bấm phím) so với máy tính khoa học hiện đại (tuân theo thứ tự ưu tiên phép tính), kết quả của `2 + 3 * 4` khác nhau như thế nào?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tìm $$x$$ biết: $$x + \dfrac{3}{5} = -\dfrac{2}{5}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$x = -\dfrac{2}{5} - \dfrac{3}{5} = -\dfrac{5}{5} = -1$$.

</details>

**Bài tập 2 (Thông hiểu).** Bỏ dấu ngoặc rồi tính hợp lí: $$\left(3{,}75 - \dfrac{5}{8}\right) - \left(1{,}75 - \dfrac{13}{8}\right)$$.

<details markdown="1">
<summary>Đáp án</summary>

Bỏ ngoặc: $$3{,}75 - \dfrac{5}{8} - 1{,}75 + \dfrac{13}{8} = (3{,}75 - 1{,}75) + \left(\dfrac{13}{8} - \dfrac{5}{8}\right) = 2 + 1 = 3$$.

</details>

**Bài tập 3 (Vận dụng).** Tìm $$x$$ biết: $$\left(2x - \dfrac{1}{3}\right)^2 = \dfrac{4}{9}$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$\dfrac{4}{9} = \left(\dfrac{2}{3}\right)^2 = \left(-\dfrac{2}{3}\right)^2$$, nên có hai trường hợp:
- $$2x - \dfrac{1}{3} = \dfrac{2}{3} \implies 2x = 1 \implies x = \dfrac{1}{2}$$.
- $$2x - \dfrac{1}{3} = -\dfrac{2}{3} \implies 2x = -\dfrac{1}{3} \implies x = -\dfrac{1}{6}$$.
Vậy $$x \in \left\{\dfrac{1}{2}; \; -\dfrac{1}{6}\right\}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Thứ tự phép tính:** Luỹ thừa $$\to$$ Nhân/Chia (trái sang phải) $$\to$$ Cộng/Trừ (trái sang phải); nếu có ngoặc thì ưu tiên từ trong ra ngoài `(...)` $$\to$$ `[...]` $$\to$$ `{...}`.
- **Quy tắc dấu ngoặc:** Dấu `+` trước ngoặc giữ nguyên dấu; dấu `-` trước ngoặc đổi dấu **toàn bộ** các số hạng bên trong.
- **Quy tắc chuyển vế:** Chuyển một số hạng qua dấu `=` thì **đổi dấu** (`+` thành `-`, `-` thành `+`).
</div>
