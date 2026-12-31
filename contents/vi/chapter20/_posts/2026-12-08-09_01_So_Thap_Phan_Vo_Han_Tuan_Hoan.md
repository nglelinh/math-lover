---
layout: post
title: "Số thập phân vô hạn tuần hoàn"
chapter: '20'
order: 1
lang: vi
categories:
- chapter20
lesson_type: required
excerpt: "Nhận biết phân số nào viết được dưới dạng số thập phân hữu hạn, vô hạn tuần hoàn và cách biểu diễn chu kì."
---

Khi chia $$3$$ cho $$8$$, phép chia dừng lại gọn gàng ở $$0{,}375$$. Thế nhưng khi chia $$1$$ cho $$3$$, phép chia cứ kéo dài mãi $$0{,}3333\ldots$$ không bao giờ dứt. Vì sao cùng là phân số mà có phân số viết được thành số thập phân dừng lại, còn có phân số lại lặp vô tận theo một **chu kì**?

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt số thập phân **hữu hạn** và số thập phân **vô hạn tuần hoàn**;
- nhận biết nhanh một phân số tối giản viết được thành số thập phân hữu hạn hay vô hạn tuần hoàn chỉ nhờ phân tích mẫu số;
- viết gọn số thập phân vô hạn tuần hoàn bằng dấu ngoặc ghi chu kì và đổi ngược lại thành phân số;
- giải thích được vì sao mọi phép chia hai số nguyên luôn dừng lại hoặc lặp theo chu kì.

</div>

## Bài toán mở đầu

Trong giờ thực hành làm mộc, thầy giáo đưa cho hai nhóm học sinh mỗi nhóm một thanh gỗ dài $$1\text{ m}$$ ($$1000\text{ mm}$$). Nhóm thứ nhất cần chia thanh gỗ thành $$8$$ đoạn bằng nhau, còn nhóm thứ hai cần chia thanh gỗ thành $$3$$ đoạn bằng nhau.

Nhóm thứ nhất tính ngay được mỗi đoạn dài $$\dfrac{1}{8}\text{ m} = 0{,}125\text{ m} = 125\text{ mm}$$ — đo và cắt chính xác đến từng mi-li-mét. Nhóm thứ hai lại bối rối khi bấm máy tính: $$\dfrac{1}{3}\text{ m} = 0{,}333333\ldots\text{ m}$$. Dù đổi sang mi-li-mét ($$333{,}333\ldots\text{ mm}$$) hay mi-crô-mét, con số $$3$$ vẫn nối đuôi nhau không có điểm dừng.

**Câu hỏi:** Không cần thực hiện phép chia dài, làm thế nào để nhìn vào mẫu số của một phân số là biết ngay kết quả thập phân sẽ dừng lại hay lặp lại vô hạn?

## Trực giác và Khám phá

Để hiểu *vì sao* phép chia hai số nguyên chỉ có thể xảy ra đúng hai trường hợp — hoặc dừng lại, hoặc lặp lại theo chu kì — hãy quan sát cơ chế của phép chia dài.

Giả sử ta chia tử số nguyên cho mẫu số nguyên dương $$b$$. Ở mỗi bước chia, **số dư** luôn nhỏ hơn $$b$$, tức là chỉ có thể nhận một trong $$b$$ giá trị: $$0, 1, 2, \ldots, b - 1$$.
- Nếu tại một bước nào đó số dư bằng $$0$$, phép chia kết thúc ngay: ta nhận được **số thập phân hữu hạn**.
- Nếu số dư không bao giờ bằng $$0$$, thì chỉ còn $$b - 1$$ số dư khả dĩ ($$1, 2, \ldots, b - 1$$). Khi thực hiện quá $$b - 1$$ bước chia, chắc chắn sẽ có một **số dư bị lặp lại** lần thứ hai! Từ đúng thời điểm số dư cũ quay lại, mọi bước chia tiếp theo giống hệt như trước, khiến các chữ số ở thương lặp đi lặp lại mãi mãi.

Còn *vì sao* các mẫu số chỉ chứa thừa số $$2$$ và $$5$$ lại dừng được? Bí mật nằm ở hệ đếm thập phân dùng cơ số $$10 = 2 \cdot 5$$. Bất kì phân số tối giản nào có mẫu dạng $$2^m \cdot 5^n$$ đều có thể nhân cả tử và mẫu với luỹ thừa thích hợp của $$5$$ hoặc $$2$$ để biến mẫu thành $$10^k$$, chẳng hạn:

$$\frac{3}{8} = \frac{3}{2^3} = \frac{3 \cdot 5^3}{2^3 \cdot 5^3} = \frac{375}{1000} = 0{,}375.$$

Ngược lại, nếu mẫu số tối giản có ước nguyên tố khác $$2$$ và $$5$$ (như $$3, 7, 11, \ldots$$) thì không thể nhân thêm số nguyên nào để biến mẫu thành $$10^k$$, nên phép chia không bao giờ có số dư bằng $$0$$.

Hãy thử nhập tử số và mẫu số bất kì vào mô phỏng dưới đây để theo dõi từng bước chia dài và bắt trọn khoảnh khắc số dư lặp lại:

{% include interactive-frame.html path="interactives/chapter20/decimal-expansion.html" title="Minh hoạ: Chia dài phát hiện chu kì" description="Quan sát quá trình chia dài và số dư lặp lại tạo nên chu kì." height="400px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Số thập phân hữu hạn và vô hạn tuần hoàn).**
- **Số thập phân hữu hạn** là số thập phân có hữu hạn chữ số khác $$0$$ ở phần thập phân (ví dụ: $$0{,}375$$; $$-1{,}25$$; $$4{,}08$$).
- **Số thập phân vô hạn tuần hoàn** là số thập phân mà ở phần thập phân, bắt đầu từ một hàng nào đó, có một nhóm chữ số gồm một hay nhiều chữ số lặp đi lặp lại mãi mãi. Nhóm chữ số lặp lại đó gọi là **chu kì**, viết trong dấu ngoặc đơn:
$$0{,}333\ldots = 0{,}(3), \qquad 0{,}41666\ldots = 0{,}41(6), \qquad 0{,}142857142857\ldots = 0{,}(142857).$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Dấu hiệu nhận biết từ mẫu số).** Cho một **phân số tối giản** với mẫu dương:
- Nếu mẫu **không có ước nguyên tố nào khác $$2$$ và $$5$$** thì phân số đó viết được dưới dạng **số thập phân hữu hạn**.
- Nếu mẫu **có ít nhất một ước nguyên tố khác $$2$$ và $$5$$** thì phân số đó viết được dưới dạng **số thập phân vô hạn tuần hoàn**.
</div>

<div class="textbook-statement" markdown="1">
**Tính chất 1 (Mối liên hệ với số hữu tỉ).** Mỗi số hữu tỉ đều được biểu diễn bởi một số thập phân hữu hạn hoặc vô hạn tuần hoàn. Ngược lại, mỗi số thập phân hữu hạn hoặc vô hạn tuần hoàn đều biểu diễn một số hữu tỉ (tức là đều đổi ngược lại được thành phân số $$\dfrac{a}{b}$$).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Cảnh báo lỗi sai thường gặp.**
1. **Quên rút gọn phân số trước khi xét mẫu:** Phân số $$\dfrac{6}{15}$$ có mẫu $$15 = 3 \cdot 5$$ (chứa thừa số $$3$$), nhưng $$\dfrac{6}{15}$$ chưa tối giản! Sau khi rút gọn thành $$\dfrac{2}{5}$$, mẫu chỉ còn thừa số $$5$$ nên $$\dfrac{6}{15} = 0{,}4$$ là số thập phân **hữu hạn**.
2. **Đặt nhầm vị trí dấu ngoặc chu kì:** Với $$0{,}41666\ldots$$, chỉ có chữ số $$6$$ lặp lại còn $$41$$ đứng trước không lặp, nên viết là $$0{,}41(6)$$, tuyệt đối không viết $$0{,}(416)$$.
3. **Ngộ nhận về $$0{,}(9)$$:** Đặt $$x = 0{,}(9)$$, khi đó $$10x = 9{,}(9)$$, suy ra $$10x - x = 9 \implies 9x = 9 \implies x = 1$$. Vậy $$0{,}(9) = 1$$ đúng bằng số nguyên $$1$$!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Nhận biết không cần chia).** Trong các phân số sau, phân số nào viết được dưới dạng số thập phân hữu hạn, phân số nào viết được dưới dạng số thập phân vô hạn tuần hoàn?
$$\frac{9}{25}; \qquad \frac{-14}{35}; \qquad \frac{7}{18}; \qquad \frac{15}{28}.$$

**Lời giải.**
- $$\dfrac{9}{25}$$ đã tối giản, mẫu $$25 = 5^2$$ chỉ có ước nguyên tố là $$5 \implies$$ **số thập phân hữu hạn** ($$\dfrac{9}{25} = \dfrac{36}{100} = 0{,}36$$).
- $$\dfrac{-14}{35}$$ chưa tối giản; rút gọn cho $$7$$ được $$\dfrac{-2}{5}$$. Mẫu $$5$$ chỉ có ước nguyên tố là $$5 \implies$$ **số thập phân hữu hạn** ($$-0{,}4$$).
- $$\dfrac{7}{18}$$ đã tối giản, mẫu $$18 = 2 \cdot 3^2$$ có ước nguyên tố $$3 \ne 2, 5 \implies$$ **số thập phân vô hạn tuần hoàn**.
- $$\dfrac{15}{28}$$ đã tối giản, mẫu $$28 = 2^2 \cdot 7$$ có ước nguyên tố $$7 \ne 2, 5 \implies$$ **số thập phân vô hạn tuần hoàn**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Thực hiện phép chia tìm chu kì).** Viết các phân số $$\dfrac{5}{12}$$ và $$\dfrac{3}{11}$$ dưới dạng số thập phân vô hạn tuần hoàn bằng cách chia dài.

**Lời giải.**
- Chia $$5$$ cho $$12$$:
  - $$5 : 12 = 0$$ dư $$5$$; viết dấu phẩy, hạ $$0$$ được $$50$$.
  - $$50 : 12 = 4$$ dư $$2$$; hạ $$0$$ được $$20$$.
  - $$20 : 12 = 1$$ dư $$8$$; hạ $$0$$ được $$80$$.
  - $$80 : 12 = 6$$ dư $$8$$ — số dư $$8$$ lặp lại! Từ đây thương luôn là $$6$$.
  Vậy $$\dfrac{5}{12} = 0{,}41(6)$$.
- Chia $$3$$ cho $$11$$:
  - $$30 : 11 = 2$$ dư $$8$$.
  - $$80 : 11 = 7$$ dư $$3$$ — số dư $$3$$ ban đầu quay trở lại!
  Vậy $$\dfrac{3}{11} = 0{,}(27)$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đổi số thập phân vô hạn tuần hoàn ra phân số).** Viết các số sau dưới dạng phân số tối giản: $$a = 0{,}(36)$$ và $$b = 0{,}2(45)$$.

**Lời giải.**
- Với $$a = 0{,}(36) = 0{,}363636\ldots$$ (chu kì có $$2$$ chữ số):
  Nhân hai vế với $$100$$: $$100a = 36{,}363636\ldots = 36 + a$$.
  Suy ra $$99a = 36 \implies a = \dfrac{36}{99} = \dfrac{4}{11}$$.
- Với $$b = 0{,}2(45) = 0{,}2454545\ldots$$ (có $$1$$ chữ số $$2$$ trước chu kì và $$2$$ chữ số trong chu kì):
  Nhân với $$10$$ để đưa chu kì sát dấu phẩy: $$10b = 2{,}454545\ldots$$
  Nhân với $$1000$$ ($$10 \cdot 100$$): $$1000b = 245{,}454545\ldots$$
  Trừ theo vế: $$1000b - 10b = 245 - 2 \implies 990b = 243 \implies b = \dfrac{243}{990} = \dfrac{27}{110}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm chữ số ở vị trí lớn trong chu kì).** Cho $$\dfrac{2}{7} = 0{,}(285714)$$. Tìm chữ số thập phân thứ $$2026$$ sau dấu phẩy của số này.

**Lời giải.**
Chu kì `285714` gồm đúng $$6$$ chữ số lặp lại liên tiếp.
Ta thực hiện phép chia có dư $$2026$$ cho $$6$$:
$$2026 = 6 \cdot 337 + 4.$$
Điều này có nghĩa là từ chữ số đầu tiên đến chữ số thứ $$2026$$, chu kì `285714` lặp trọn vẹn $$337$$ lần rồi đi thêm $$4$$ chữ số nữa.
Đếm $$4$$ chữ số đầu của chu kì `285714`: chữ số thứ nhất là $$2$$, thứ hai là $$8$$, thứ ba là $$5$$, thứ tư là $$7$$.
Vậy chữ số thập phân thứ $$2026$$ sau dấu phẩy là **$$7$$**.
</div>

## Ứng dụng

- **Khoa học máy tính và lỗi `0.1 + 0.2`:** Máy tính không đếm theo cơ số $$10$$ mà dùng hệ **nhị phân** (cơ số $$2$$). Trong hệ thập phân, $$\dfrac{1}{10} = 0{,}1$$ là số hữu hạn vì $$10 = 2 \cdot 5$$. Nhưng trong hệ nhị phân, mẫu số $$10$$ có thừa số nguyên tố $$5 \ne 2$$, nên $$\dfrac{1}{10}$$ lại trở thành **số nhị phân vô hạn tuần hoàn** $$0{,}0001100110011\ldots_2$$! Khi máy tính cắt bớt phần vô hạn này để lưu vào bộ nhớ, một sai số rất nhỏ xuất hiện — đó là lí do khi gõ `0.1 + 0.2` trong Python hay JavaScript, kết quả hiện ra `0.30000000000000004`.
- **Kĩ thuật và đo lường:** Trong thiết kế cơ khí, người ta ưu tiên chia kích thước theo tỉ lệ có mẫu số là luỹ thừa của $$2$$ (như $$\frac{1}{2}, \frac{1}{4}, \frac{1}{8}, \frac{1}{16}$$ inch) hoặc $$2^m \cdot 5^n$$ để số đo thập phân dừng gọn, tránh tích luỹ sai số khi gia công nhiều chi tiết lắp ghép.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa nhận biết số thập phân hữu hạn và vô hạn tuần hoàn]({{ site.baseurl }}/public/images/chapter20/ex_09_01_recurring_dec.svg)

**Bài 1.** Viết các phân số sau dưới dạng số thập phân (dùng dấu ngoặc đơn nếu vô hạn tuần hoàn):
$$\frac{11}{16}; \qquad \frac{-5}{9}; \qquad \frac{7}{15}; \qquad \frac{13}{22}.$$

<details markdown="1">
<summary>Đáp án</summary>

- $$\dfrac{11}{16} = 0{,}6875$$ (vì $$16 = 2^4$$).
- $$\dfrac{-5}{9} = -0{,}(5)$$.
- $$\dfrac{7}{15} = 0{,}4(6)$$.
- $$\dfrac{13}{22} = 0{,}5(90)$$.

</details>

**Bài 2.** Đổi các số thập phân vô hạn tuần hoàn sau ra phân số tối giản: $$0{,}(8)$$; $$\;1{,}(27)$$; $$\;0{,}3(6)$$.

<details markdown="1">
<summary>Đáp án</summary>

- $$0{,}(8) = \dfrac{8}{9}$$.
- $$1{,}(27) = 1 + \dfrac{27}{99} = 1 + \dfrac{3}{11} = \dfrac{14}{11}$$.
- $$0{,}3(6) = \dfrac{36 - 3}{90} = \dfrac{33}{90} = \dfrac{11}{30}$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Không thực hiện phép chia, hãy giải thích vì sao phân số $$\dfrac{21}{60}$$ viết được dưới dạng số thập phân hữu hạn, còn $$\dfrac{21}{75}$$ cũng viết được dưới dạng số thập phân hữu hạn, nhưng $$\dfrac{21}{70}$$ thì sao?

<details markdown="1">
<summary>Đáp án</summary>

Ta phải rút gọn về phân số tối giản trước khi xét mẫu:
- $$\dfrac{21}{60} = \dfrac{7}{20}$$, mẫu $$20 = 2^2 \cdot 5 \implies$$ hữu hạn ($$0{,}35$$).
- $$\dfrac{21}{75} = \dfrac{7}{25}$$, mẫu $$25 = 5^2 \implies$$ hữu hạn ($$0{,}28$$).
- $$\dfrac{21}{70} = \dfrac{3}{10}$$, mẫu $$10 = 2 \cdot 5 \implies$$ hữu hạn ($$0{,}3$$).
Cả ba phân số đều viết được dưới dạng số thập phân hữu hạn!

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 4.** Cho phân số tối giản $$\dfrac{a}{b}$$ với $$b > 0$$ và $$b$$ không chia hết cho $$2$$ và $$5$$. Giải thích vì sao độ dài chu kì của $$\dfrac{a}{b}$$ luôn nhỏ hơn $$b$$.

<details markdown="1">
<summary>Đáp án</summary>

Khi chia $$a$$ cho $$b$$, vì $$b$$ có ước nguyên tố khác $$2$$ và $$5$$ nên phép chia không bao giờ có số dư bằng $$0$$. Do đó, các số dư chỉ có thể nhận tối đa $$b - 1$$ giá trị là $$\{1; 2; \ldots; b - 1\}$$. Theo nguyên lí lặp số dư, sau nhiều nhất $$b - 1$$ bước chia liên tiếp, phải có ít nhất một số dư lặp lại. Khoảng cách giữa hai lần xuất hiện đầu tiên của số dư đó chính là độ dài chu kì, nên độ dài chu kì luôn $$\le b - 1 < b$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 5.** An nói: *"Số $$0{,}101001000100001\ldots$$ (số chữ số $$0$$ giữa hai chữ số $$1$$ tăng dần: $$1, 2, 3, 4, \ldots$$) là số thập phân vô hạn tuần hoàn vì nó chỉ lặp đi lặp lại hai chữ số $$0$$ và $$1$$."* Theo em, An nói đúng hay sai? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

An nói **sai**. Dù chỉ dùng hai chữ số $$0$$ và $$1$$, nhưng khoảng cách giữa các chữ số $$1$$ cứ tăng dần mãi ($$1$$ số $$0$$, rồi $$2$$ số $$0$$, $$3$$ số $$0$$,...) nên không tồn tại bất kì một nhóm chữ số cố định nào lặp lại liên tiếp từ một hàng trở đi. Đây là số thập phân vô hạn **không tuần hoàn** (số vô tỉ), không phải số thập phân vô hạn tuần hoàn.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 6.** Quan sát họ phân số $$\dfrac{1}{7} = 0{,}(142857)$$, $$\dfrac{2}{7} = 0{,}(285714)$$, $$\dfrac{3}{7} = 0{,}(428571)$$. Hãy tính $$\dfrac{4}{7}, \dfrac{5}{7}, \dfrac{6}{7}$$ và nhận xét về sự xoay vòng của $$6$$ chữ số `142857`. Thử kiểm tra xem $$\dfrac{1}{13}$$ hoặc $$\dfrac{1}{17}$$ có tính chất "chu kì xoay vòng" thú vị như vậy không?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Trong các phân số sau, phân số nào viết được dưới dạng số thập phân hữu hạn: $$\dfrac{3}{8}; \; \dfrac{5}{6}; \; \dfrac{-7}{14}; \; \dfrac{11}{30}$$?

<details markdown="1">
<summary>Đáp án</summary>

- $$\dfrac{3}{8}$$ ($$8 = 2^3$$): **hữu hạn** ($$0{,}375$$).
- $$\dfrac{-7}{14} = \dfrac{-1}{2}$$ (mẫu $$2$$): **hữu hạn** ($$-0{,}5$$).
- $$\dfrac{5}{6}$$ và $$\dfrac{11}{30}$$ (mẫu tối giản có ước $$3$$): vô hạn tuần hoàn.

</details>

**Bài tập 2 (Thông hiểu).** Viết các phân số sau dưới dạng số thập phân vô hạn tuần hoàn (dùng ngoặc chu kì): $$\dfrac{4}{9}$$ và $$\dfrac{5}{11}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{4}{9} = 0{,}(4)$$; $$\quad \dfrac{5}{11} = 0{,}(45)$$.

</details>

**Bài tập 3 (Vận dụng).** Tìm chữ số thập phân thứ $$100$$ sau dấu phẩy của phân số $$\dfrac{1}{7} = 0{,}(142857)$$.

<details markdown="1">
<summary>Đáp án</summary>

Chu kì `142857` có độ dài $$6$$ chữ số.
Chia $$100$$ cho $$6$$: $$100 = 6 \cdot 16 + 4$$ (dư $$4$$).
Chữ số thứ $$100$$ trùng với chữ số thứ $$4$$ trong chu kì `142857`, tức là chữ số **$$8$$**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Mọi số hữu tỉ đều viết được dưới dạng số thập phân hữu hạn hoặc vô hạn tuần hoàn (và ngược lại).
- Phân số **tối giản** có mẫu dương chỉ chứa ước nguyên tố $$2$$ và $$5$$ $$\iff$$ số thập phân hữu hạn; nếu có ước nguyên tố khác $$2$$ và $$5$$ $$\iff$$ số thập phân vô hạn tuần hoàn.
- Để đổi số thập phân vô hạn tuần hoàn về phân số, ta nhân với luỹ thừa thích hợp của $$10$$ rồi trừ theo vế để triệt tiêu phần chu kì vô hạn.
</div>
