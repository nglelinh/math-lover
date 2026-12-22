---
layout: post
title: "Tập hợp các số hữu tỉ"
chapter: '19'
order: 1
lang: vi
categories:
- chapter19
lesson_type: required
excerpt: "Khái niệm số hữu tỉ, tập hợp Q, số đối và cách biểu diễn, so sánh số hữu tỉ trên trục số."
---

Ở lớp 6, ta đã gặp số nguyên âm $$-3$$, phân số $$\dfrac{3}{4}$$ và số thập phân $$-1{,}5$$. Tất cả những số viết được dưới dạng phân số $$\dfrac{a}{b}$$ (với $$a, b \in \mathbb{Z}, b \neq 0$$) hợp thành một tập hợp số chung: **tập hợp số hữu tỉ** $$\mathbb{Q}$$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết số hữu tỉ và viết được số nguyên, số thập phân, hỗn số dưới dạng phân số $$\dfrac{a}{b}$$;
- biểu diễn một số hữu tỉ trên trục số và tìm số đối của nó;
- so sánh hai số hữu tỉ bất kì bằng trục số hoặc quy đồng mẫu dương.

</div>

## Bài toán mở đầu

Trong một chuyến dã ngoại lên đỉnh Mẫu Sơn vào mùa đông, nhóm học sinh lớp 7 ghi nhận nhiệt độ lúc $$6$$ giờ sáng là $$-3^\circ\text{C}$$. Đến $$9$$ giờ sáng, nắng nhẹ lên làm nhiệt độ tăng thêm một chút, đạt mức $$-1{,}5^\circ\text{C}$$. Giờ nghỉ trưa, cả nhóm chia đều $$3$$ thanh sô-cô-la cho $$4$$ bạn, mỗi bạn nhận được $$\dfrac{3}{4}$$ thanh; một bạn khác mang theo bình nước dung tích $$1\dfrac{2}{5}$$ lít.

Từ thời Ai Cập và Hy Lạp cổ đại, con người đã dùng các **tỉ số** (tiếng Anh là *ratio* — nguồn gốc của từ *rational*) giữa hai số nguyên để chia phần lương thực, đo đạc ruộng đất sau mỗi mùa nước lũ sông Nin và ghi nhận các đại lượng nhỏ hơn đơn vị hoặc mang dấu âm.

**Câu hỏi:** Những con số có hình dạng rất khác nhau như $$-3$$, $$-1{,}5$$, $$\dfrac{3}{4}$$ và $$1\dfrac{2}{5}$$ có điểm chung nào về mặt cấu tạo, và làm thế nào để ta đặt chúng lên cùng một thước đo duy nhất để so sánh?

## Trực giác và Khám phá

Để hiểu *vì sao* toán học cần đến số hữu tỉ, hãy nhìn lại hành trình mở rộng các tập hợp số mà em đã học:

- **Tập số tự nhiên $$\mathbb{N} = \{0; 1; 2; 3; \ldots\}$$** đủ để đếm số bạn trong lớp hay số quyển vở, nhưng lại bó tay khi cần ghi nhận "nợ $$3$$ nghìn đồng" hay "nhiệt độ dưới $$0^\circ\text{C}$$".
- **Tập số nguyên $$\mathbb{Z} = \{\ldots; -2; -1; 0; 1; 2; \ldots\}$$** giải quyết được chiều âm và chiều dương, nhưng vẫn chưa thể biểu diễn kết quả của phép chia $$3 : 4$$ hay một nửa cái bánh.
- **Tập số hữu tỉ $$\mathbb{Q}$$** ra đời để lấp đầy những khoảng trống đó: bất cứ đại lượng nào thu được từ phép chia hai số nguyên (với số chia khác $$0$$) đều thuộc về $$\mathbb{Q}$$.

Trên trục số nằm ngang, số nguyên chỉ đánh dấu những "cột mốc" cách đều nhau $$1$$ đơn vị. Khi ta chia mỗi đoạn đơn vị thành $$b$$ phần bằng nhau, ta tạo ra một thước chia nhỏ hơn với bước nhảy $$\dfrac{1}{b}$$. Nhờ vậy, mọi phân số $$\dfrac{a}{b}$$, số thập phân hữu hạn như $$-1{,}5 = -\dfrac{3}{2}$$, hay hỗn số như $$-1\dfrac{2}{5} = -\dfrac{7}{5}$$ đều tìm được đúng một vị trí xác định trên trục số.

Thú vị hơn nữa, giữa hai cột mốc số nguyên $$0$$ và $$1$$ không có số nguyên nào khác, nhưng giữa hai số hữu tỉ phân biệt $$x$$ và $$y$$ bất kì, ta luôn tìm được trung điểm $$\dfrac{x + y}{2}$$ nằm chính giữa chúng. Quá trình chia đôi này có thể lặp lại mãi mãi, nên giữa hai số hữu tỉ luôn có **vô số** số hữu tỉ khác chen vào.

{% include interactive-frame.html path="interactives/chapter19/rational-number-line.html" title="Minh hoạ: Trục số hữu tỉ Q" description="Thay đổi tử số a và mẫu số b để quan sát vị trí số hữu tỉ a/b trên trục số." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Số hữu tỉ).** **Số hữu tỉ** là số viết được dưới dạng phân số $$\dfrac{a}{b}$$ với $$a, b \in \mathbb{Z}$$ và $$b \neq 0$$.

Tập hợp các số hữu tỉ được kí hiệu là $$\mathbb{Q}$$.
</div>

Vì mọi số nguyên $$n$$ đều viết được thành $$\dfrac{n}{1}$$, nên ta có quan hệ bao hàm quen thuộc:

$$\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q}.$$

Một số hữu tỉ có thể biểu diễn bởi nhiều phân số bằng nhau, ví dụ $$\dfrac{3}{4} = \dfrac{6}{8} = \dfrac{-3}{-4} = 0{,}75$$. Khi biểu diễn trên trục số, ta thường rút gọn phân số về dạng **tối giản có mẫu dương**.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Số đối của một số hữu tỉ).** Trên trục số, hai số hữu tỉ (khác $$0$$) có điểm biểu diễn nằm về hai phía của điểm $$0$$ và cách đều điểm $$0$$ được gọi là hai **số đối nhau**.

- Số đối của số hữu tỉ $$x$$ kí hiệu là $$-x$$.
- Số đối của $$0$$ là $$0$$.
- Với phân số $$\dfrac{a}{b}$$ ($$b \neq 0$$), số đối của nó có thể viết linh hoạt theo ba cách:
  $$-\dfrac{a}{b} = \dfrac{-a}{b} = \dfrac{a}{-b}.$$
</div>

Để biểu diễn số hữu tỉ $$\dfrac{a}{b}$$ ($$b > 0$$) trên trục số nằm ngang:
1. Chia mỗi đoạn đơn vị (từ $$0$$ đến $$1$$, hoặc từ $$0$$ đến $$-1$$, ...) thành $$b$$ phần bằng nhau; mỗi phần nhỏ ứng với $$\dfrac{1}{b}$$ đơn vị.
2. Nếu $$a > 0$$, lấy điểm nằm **bên phải** điểm $$0$$ một đoạn bằng $$a$$ phần nhỏ. Nếu $$a < 0$$, lấy điểm nằm **bên trái** điểm $$0$$ một đoạn bằng $$\lvert a \rvert$$ phần nhỏ.

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Thứ tự và tính trù mật trên trục số).** Với hai số hữu tỉ bất kì $$x, y \in \mathbb{Q}$$, luôn xảy ra đúng một trong ba trường hợp: $$x = y$$, $$x < y$$, hoặc $$x > y$$.

- Trên trục số nằm ngang, nếu $$x < y$$ thì điểm $$x$$ nằm **bên trái** điểm $$y$$.
- Số hữu tỉ lớn hơn $$0$$ gọi là **số hữu tỉ dương** (tử và mẫu cùng dấu); số hữu tỉ nhỏ hơn $$0$$ gọi là **số hữu tỉ âm** (tử và mẫu trái dấu); số $$0$$ không là số hữu tỉ dương cũng không là số hữu tỉ âm.
- **Tính trù mật:** Giữa hai số hữu tỉ phân biệt bất kì luôn có vô số số hữu tỉ khác.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý lỗi sai thường gặp.**

- **Đếm nhầm hướng của số hữu tỉ âm:** Chẳng hạn với $$-\dfrac{5}{4} = -1\dfrac{1}{4}$$, nhiều bạn đếm từ $$-1$$ ngược về bên phải đến $$0$$ nên đặt nhầm vào giữa $$-1$$ và $$0$$. Hãy luôn đếm từ gốc $$0$$ đi sang **bên trái** đủ $$5$$ phần tư đơn vị, điểm này nằm giữa $$-2$$ và $$-1$$.
- **So sánh tử số khi mẫu chưa dương:** Muốn so sánh tử số của hai phân số cùng mẫu, mẫu chung bắt buộc phải **dương**. Ví dụ $$\dfrac{2}{-5} = \dfrac{-2}{5} > \dfrac{-3}{5}$$ (vì $$-2 > -3$$).
- **Nhầm lẫn thứ tự hai số âm:** Số âm có phần độ lớn càng lớn thì càng nằm xa $$0$$ về bên trái nên càng **nhỏ**. Ví dụ: $$-\dfrac{2}{3} < -0{,}6$$ vì $$\lvert -\frac{2}{3}\rvert = 0{,}666\ldots > 0{,}6$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Nhận biết và viết dạng phân số).** Viết các số sau dưới dạng phân số có mẫu dương và tìm số đối của mỗi số: $$-5$$; $$\;0{,}75$$; $$\;-1\dfrac{2}{5}$$; $$\;\dfrac{-4}{-9}$$.

**Lời giải:**
- $$-5 = \dfrac{-5}{1}$$, số đối là $$5$$ (hay $$\dfrac{5}{1}$$).
- $$0{,}75 = \dfrac{75}{100} = \dfrac{3}{4}$$, số đối là $$-0{,}75 = -\dfrac{3}{4}$$.
- $$-1\dfrac{2}{5} = -\dfrac{1 \cdot 5 + 2}{5} = \dfrac{-7}{5}$$, số đối là $$1\dfrac{2}{5} = \dfrac{7}{5}$$.
- $$\dfrac{-4}{-9} = \dfrac{4}{9}$$ (vì tử và mẫu cùng dấu âm), số đối là $$-\dfrac{4}{9}$$.

Tất cả các số trên đều thuộc $$\mathbb{Q}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Biểu diễn trên trục số).** Biểu diễn các số hữu tỉ $$-\dfrac{3}{4}$$ và $$\dfrac{5}{4}$$ trên cùng một trục số.

**Lời giải:**
- Mẫu số chung là $$4 > 0$$, nên ta chia mỗi đoạn đơn vị (từ $$-1$$ đến $$0$$, từ $$0$$ đến $$1$$, từ $$1$$ đến $$2$$) thành $$4$$ phần bằng nhau. Mỗi vạch chia ứng với $$\dfrac{1}{4}$$.
- Số $$-\dfrac{3}{4}$$: từ điểm $$0$$, đi về phía **bên trái** $$3$$ phần bằng nhau, ta được điểm biểu diễn $$-\dfrac{3}{4}$$ (nằm giữa $$-1$$ và $$0$$).
- Số $$\dfrac{5}{4} = 1\dfrac{1}{4}$$: từ điểm $$0$$, đi về phía **bên phải** $$5$$ phần bằng nhau (qua điểm $$1$$ thêm $$1$$ phần), ta được điểm biểu diễn $$\dfrac{5}{4}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (So sánh bằng cách quy đồng mẫu dương).** So sánh: a) $$-0{,}6$$ và $$-\dfrac{2}{3}$$; b) $$-\dfrac{5}{6}$$ và $$-\dfrac{7}{8}$$.

**Lời giải:**
- a) Đổi $$-0{,}6 = \dfrac{-6}{10} = \dfrac{-3}{5}$$. Quy đồng với mẫu dương chung là $$15$$:
  $$\dfrac{-3}{5} = \dfrac{-9}{15}, \qquad -\dfrac{2}{3} = \dfrac{-10}{15}.$$
  Vì $$-10 < -9$$ nên $$\dfrac{-10}{15} < \dfrac{-9}{15}$$, suy ra $$-\dfrac{2}{3} < -0{,}6$$.

- b) Quy đồng $$-\dfrac{5}{6}$$ và $$-\dfrac{7}{8}$$ với mẫu dương chung $$\text{BCNN}(6, 8) = 24$$:
  $$-\dfrac{5}{6} = \dfrac{-20}{24}, \qquad -\dfrac{7}{8} = \dfrac{-21}{24}.$$
  Vì $$-21 < -20$$ nên $$-\dfrac{7}{8} < -\dfrac{5}{6}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (So sánh qua số trung gian và tìm số ở giữa).**
1. So sánh $$-\dfrac{11}{12}$$ và $$\dfrac{1}{100}$$; so sánh $$\dfrac{2025}{2026}$$ và $$\dfrac{2027}{2026}$$.
2. Tìm hai số hữu tỉ nằm giữa $$-\dfrac{1}{3}$$ và $$-\dfrac{1}{4}$$.

**Lời giải:**
1. - Vì $$-\dfrac{11}{12} < 0 < \dfrac{1}{100}$$ nên $$-\dfrac{11}{12} < \dfrac{1}{100}$$ (dùng số trung gian $$0$$).
   - Hai phân số $$\dfrac{2025}{2026}$$ và $$\dfrac{2027}{2026}$$ cùng mẫu dương $$2026$$ và $$2025 < 2027$$, nên $$\dfrac{2025}{2026} < \dfrac{2027}{2026}$$.
2. Quy đồng mẫu dương chung $$24$$ (hoặc $$36$$):
   $$-\dfrac{1}{3} = \dfrac{-8}{24} = \dfrac{-16}{48}, \qquad -\dfrac{1}{4} = \dfrac{-6}{24} = \dfrac{-12}{48}.$$
   Ta có thể chọn ngay hai số ở giữa là $$\dfrac{-15}{48} = -\dfrac{5}{16}$$ và $$\dfrac{-13}{48}$$, vì:
   $$-\dfrac{1}{3} < -\dfrac{5}{16} < -\dfrac{13}{48} < -\dfrac{1}{4}.$$
</div>

## Ứng dụng

Khái niệm số hữu tỉ xuất hiện dày đặc trong đời sống và khoa học:

- **Tài chính và thị trường:** Mức biến động cổ phiếu trong ngày hay tỉ lệ lạm phát được ghi bằng số hữu tỉ âm hoặc dương như $$+1{,}25\%$$ hay $$-0{,}75\%$$. Khi so sánh các gói lãi suất tiết kiệm ($$5{,}4\%/\text{năm}$$ và $$5\dfrac{3}{8}\%/\text{năm}$$), việc quy đổi về cùng dạng thập phân hoặc phân số giúp người gửi chọn phương án lợi nhất.
- **Khoa học tự nhiên và địa lý:** Độ cao địa hình so với mực nước biển (ví dụ rãnh Mariana khoảng $$-10{,}994\text{ km}$$), thang nhiệt độ Celsius, hay tỉ lệ pha chế dung dịch trong phòng thí nghiệm đều dùng số hữu tỉ.
- **Tin học và âm nhạc:** Màn hình máy tính chuẩn dùng tỉ lệ khung hình hữu tỉ như $$16:9$$ hay $$4:3$$. Trong âm nhạc cổ điển, các quãng hòa âm đẹp nhất tương ứng với tỉ số tần số đơn giản như quãng tám ($$2:1$$) hay quãng năm đúng ($$3:2$$). Đặc biệt, máy tính lưu trữ các số thực gần đúng dưới dạng số hữu tỉ nhị phân (dạng $$\dfrac{a}{2^k}$$).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa biểu diễn số hữu tỉ dưới dạng phân số tối giản và số đối trên trục số]({{ site.baseurl }}/public/images/chapter19/ex_08_01_rational_frac.svg)

1. Viết các số sau dưới dạng phân số tối giản có mẫu dương: $$0{,}125$$; $$\;-2{,}4$$; $$\;3\dfrac{1}{4}$$; $$\;-7$$.

<details markdown="1">
<summary>Đáp án</summary>

- $$0{,}125 = \dfrac{125}{1000} = \dfrac{1}{8}$$.
- $$-2{,}4 = \dfrac{-24}{10} = \dfrac{-12}{5}$$.
- $$3\dfrac{1}{4} = \dfrac{13}{4}$$.
- $$-7 = \dfrac{-7}{1}$$.

</details>

2. Tìm số đối của mỗi số hữu tỉ sau: $$-\dfrac{7}{11}$$; $$\;1{,}8$$; $$\;\dfrac{-5}{-12}$$; $$\;0$$.

<details markdown="1">
<summary>Đáp án</summary>

Số đối lần lượt là: $$\dfrac{7}{11}$$; $$\;-1{,}8$$; $$\;-\dfrac{5}{12}$$ (vì $$\dfrac{-5}{-12} = \dfrac{5}{12}$$); và $$0$$.

</details>

3. So sánh các cặp số hữu tỉ sau:
   a) $$-\dfrac{3}{4}$$ và $$-\dfrac{5}{6}$$; $$\quad$$ b) $$-1{,}25$$ và $$-\dfrac{6}{5}$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$-\dfrac{3}{4} = \dfrac{-9}{12}$$ và $$-\dfrac{5}{6} = \dfrac{-10}{12}$$. Vì $$-9 > -10$$ nên $$-\dfrac{3}{4} > -\dfrac{5}{6}$$.

b) $$-1{,}25 = -\dfrac{5}{4} = \dfrac{-25}{20}$$ và $$-\dfrac{6}{5} = \dfrac{-24}{20}$$. Vì $$-25 < -24$$ nên $$-1{,}25 < -\dfrac{6}{5}$$.

</details>

### Bậc 2: Hiểu khái niệm

1. Xác định các khẳng định sau đúng hay sai và giải thích ngắn gọn:
   a) Mọi số nguyên đều là số hữu tỉ.
   b) Phân số $$\dfrac{5}{0}$$ là một số hữu tỉ dương.
   c) Nếu $$a, b \in \mathbb{Z}$$, $$b \neq 0$$ và $$a, b$$ khác dấu thì $$\dfrac{a}{b} < 0$$.

<details markdown="1">
<summary>Đáp án</summary>

a) **Đúng**, vì mọi số nguyên $$n$$ đều viết được thành $$\dfrac{n}{1} \in \mathbb{Q}$$.

b) **Sai**, vì theo định nghĩa số hữu tỉ $$\dfrac{a}{b}$$, mẫu số $$b$$ bắt buộc phải khác $$0$$ (phép chia cho $$0$$ không xác định).

c) **Đúng**, vì thương của hai số nguyên khác dấu luôn là một số âm.

</details>

2. Trên trục số nằm ngang, điểm $$A$$ biểu diễn số $$-\dfrac{7}{3}$$ và điểm $$B$$ biểu diễn số $$-\dfrac{9}{4}$$. Hỏi điểm nào nằm bên trái điểm còn lại?

<details markdown="1">
<summary>Đáp án</summary>

Quy đồng mẫu dương $$12$$: $$-\dfrac{7}{3} = \dfrac{-28}{12}$$ và $$-\dfrac{9}{4} = \dfrac{-27}{12}$$.

Vì $$-28 < -27$$ nên $$-\dfrac{7}{3} < -\dfrac{9}{4}$$. Vậy điểm $$A$$ (biểu diễn $$-\dfrac{7}{3}$$) nằm **bên trái** điểm $$B$$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Chứng tỏ rằng nếu $$x = \dfrac{a}{b}$$ và $$y = \dfrac{c}{d}$$ là hai số hữu tỉ phân biệt với $$x < y$$, thì trung bình cộng $$m = \dfrac{x + y}{2}$$ luôn là một số hữu tỉ thỏa mãn $$x < m < y$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$x < y$$, cộng $$x$$ vào cả hai vế ta được $$2x < x + y$$, chia cho $$2$$ thu được $$x < \dfrac{x + y}{2}$$.

Tương tự, cộng $$y$$ vào cả hai vế của $$x < y$$ ta được $$x + y < 2y$$, suy ra $$\dfrac{x + y}{2} < y$$.

Hơn nữa, $$\dfrac{x + y}{2} = \dfrac{\frac{a}{b} + \frac{c}{d}}{2} = \dfrac{ad + bc}{2bd}$$ là thương của hai số nguyên với mẫu $$2bd \neq 0$$, nên $$m \in \mathbb{Q}$$ và $$x < m < y$$.

</details>

2. Cho các số nguyên dương $$a, b$$ thỏa mãn $$a < b$$. Hãy so sánh $$\dfrac{a}{b}$$ và $$\dfrac{a + 1}{b + 1}$$.

<details markdown="1">
<summary>Đáp án</summary>

Quy đồng hai phân số với mẫu dương chung $$b(b + 1)$$:

$$\dfrac{a}{b} = \dfrac{a(b + 1)}{b(b + 1)} = \dfrac{ab + a}{b(b + 1)}, \qquad \dfrac{a + 1}{b + 1} = \dfrac{b(a + 1)}{b(b + 1)} = \dfrac{ab + b}{b(b + 1)}.$$

Vì $$a < b$$ nên $$ab + a < ab + b$$, mà $$b(b + 1) > 0$$, suy ra $$\dfrac{a}{b} < \dfrac{a + 1}{b + 1}$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Bạn Minh nói: *"Số hữu tỉ $$-\dfrac{5}{4}$$ nằm giữa $$-1$$ và $$0$$ trên trục số, giống như $$\dfrac{5}{4}$$ nằm giữa $$0$$ và $$1$$"*. Nhận xét của Minh có hai lỗi sai nào? Hãy sửa lại cho đúng.

<details markdown="1">
<summary>Đáp án</summary>

Minh mắc hai lỗi sai:
- $$\dfrac{5}{4} = 1\dfrac{1}{4} > 1$$, nên $$\dfrac{5}{4}$$ nằm giữa $$1$$ và $$2$$, **không** nằm giữa $$0$$ và $$1$$.
- Tương ứng qua gốc $$0$$, số đối $$-\dfrac{5}{4} = -1\dfrac{1}{4} < -1$$, nên $$-\dfrac{5}{4}$$ nằm giữa $$-2$$ và $$-1$$, **không** nằm giữa $$-1$$ và $$0$$.

</details>

2. Bảng sau so sánh nhiệt độ đóng băng (theo độ C) của bốn dung dịch muối pha loãng:

| Dung dịch | A | B | C | D |
| :--- | :---: | :---: | :---: | :---: |
| Nhiệt độ đóng băng ($$^\circ\text{C}$$) | $$-\dfrac{7}{2}$$ | $$-3{,}25$$ | $$-3\dfrac{4}{5}$$ | $$-\dfrac{17}{5}$$ |

Dung dịch nào đóng băng ở nhiệt độ **thấp nhất** và dung dịch nào đóng băng ở nhiệt độ **cao nhất**?

<details markdown="1">
<summary>Đáp án</summary>

Đổi tất cả về số thập phân (hoặc phân số cùng mẫu $$20$$):
- A: $$-\dfrac{7}{2} = -3{,}5^\circ\text{C}$$
- B: $$-3{,}25^\circ\text{C}$$
- C: $$-3\dfrac{4}{5} = -3{,}8^\circ\text{C}$$
- D: $$-\dfrac{17}{5} = -3{,}4^\circ\text{C}$$

Vì $$-3{,}8 < -3{,}5 < -3{,}4 < -3{,}25$$, dung dịch **C** đóng băng ở nhiệt độ thấp nhất ($$-3{,}8^\circ\text{C}$$) và dung dịch **B** đóng băng ở nhiệt độ cao nhất ($$-3{,}25^\circ\text{C}$$).

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu ta định nghĩa một số hữu tỉ bằng cách chọn hai số nguyên $$a, b$$ ($$b \neq 0$$), liệu có số nào trên trục số mà **không thể** viết được dưới dạng phân số $$\dfrac{a}{b}$$ hay không? (Gợi ý: thử nghĩ đến độ dài đường chéo của hình vuông có cạnh bằng $$1$$.)
2. Tại sao máy tính khi tính `0.1 + 0.2` đôi khi cho kết quả `0.30000000000000004` thay vì `0.3`? Hãy tìm hiểu xem phân số $$\dfrac{1}{10}$$ khi đổi sang hệ nhị phân (cơ số $$2$$) có đặc điểm gì.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Điền kí hiệu $$\in$$ hoặc $$\notin$$ thích hợp: $$-3 \ldots \mathbb{N}$$; $$\;-3 \ldots \mathbb{Z}$$; $$\;-0{,}25 \ldots \mathbb{Q}$$; $$\;\dfrac{4}{7} \ldots \mathbb{Z}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$-3 \notin \mathbb{N}$$; $$\;-3 \in \mathbb{Z}$$; $$\;-0{,}25 \in \mathbb{Q}$$; $$\;\dfrac{4}{7} \notin \mathbb{Z}$$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm số đối của các số hữu tỉ sau: $$\dfrac{5}{9}$$; $$\;-2{,}4$$; $$\;\dfrac{-3}{-7}$$.

<details markdown="1">
<summary>Đáp án</summary>

Số đối lần lượt là: $$-\dfrac{5}{9}$$; $$\;2{,}4$$; $$\;-\dfrac{3}{7}$$ (vì $$\dfrac{-3}{-7} = \dfrac{3}{7}$$).

</details>

**Bài tập 3 (Vận dụng).** Sắp xếp các số hữu tỉ sau theo thứ tự từ nhỏ đến lớn: $$0{,}4; \; -\dfrac{3}{4}; \; -0{,}8; \; \dfrac{2}{5}$$.

<details markdown="1">
<summary>Đáp án</summary>

Đổi ra phân số cùng mẫu $$20$$:
$$0{,}4 = \dfrac{2}{5} = \dfrac{8}{20}$$; $$\;-\dfrac{3}{4} = \dfrac{-15}{20}$$; $$\;-0{,}8 = \dfrac{-4}{5} = \dfrac{-16}{20}$$.
Thứ tự tăng dần: $$-0{,}8 < -\dfrac{3}{4} < 0{,}4 = \dfrac{2}{5}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tập hợp $$\mathbb{Q}$$:** Gồm các số viết được dưới dạng phân số $$\dfrac{a}{b}$$ ($$a, b \in \mathbb{Z}, b \neq 0$$), thỏa mãn $$\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q}$$.
- **Số đối và trục số:** Mỗi số hữu tỉ $$x$$ có số đối $$-x$$ đối xứng qua $$0$$. Trên trục số nằm ngang, $$x < y$$ nghĩa là điểm $$x$$ nằm bên trái điểm $$y$$.
- **So sánh và tính trù mật:** Đưa về phân số cùng mẫu dương hoặc số thập phân để so sánh; giữa hai số hữu tỉ phân biệt luôn có vô số số hữu tỉ khác.
</div>
