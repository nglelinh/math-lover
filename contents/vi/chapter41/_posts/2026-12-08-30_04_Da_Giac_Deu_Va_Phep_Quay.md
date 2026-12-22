---
layout: post
title: "Đa giác đều và phép quay"
chapter: '41'
order: 4
lang: vi
categories:
- chapter41
lesson_type: required
excerpt: "Khái niệm đa giác đều n cạnh, công thức góc của đa giác đều và phép quay tâm O giữ nguyên đa giác đều."
---

Tam giác đều ($$3$$ cạnh), hình vuông ($$4$$ cạnh), ngũ giác đều ($$5$$ cạnh), lục giác đều ($$6$$ cạnh)... đều sở hữu một vẻ đẹp đối xứng xoay tuyệt đối: đặt một chiếc ghim cố định ở tâm và xoay hình đi một góc $$\dfrac{360^\circ}{n}$$, toàn bộ hình lại khớp khít vào chính vị trí ban đầu của nó như chưa từng dịch chuyển.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phát biểu định nghĩa **đa giác đều $$n$$ cạnh** và tính chính xác tổng góc, số đo mỗi góc ở đỉnh và góc ở tâm;
- hiểu định nghĩa **phép quay** tâm $$O$$ với góc quay $$\alpha$$ (thuận chiều kim đồng hồ hoặc ngược chiều kim đồng hồ);
- xác định các phép quay **giữ nguyên** một đa giác đều $$n$$ cạnh và tìm ảnh của một đỉnh qua phép quay cho trước;
- tính cạnh, chu vi, diện tích một số đa giác đều quen thuộc nội tiếp đường tròn bán kính $$R$$.

</div>

## Bài toán mở đầu

Mặt dưới của một chiếc bu-lông lục giác (hình $$6$$ cạnh đều) cần vặn chặt bằng cờ-lê. Nếu không gian xung quanh bu-lông bị vướng tường khiến bạn không thể xoay cờ-lê trọn một vòng $$360^\circ$$, bạn chỉ cần xoay được tối thiểu bao nhiêu độ để có thể rút cờ-lê ra và đút lại vào vị trí khớp tiếp theo? Và với một chiếc bánh xe có $$5$$ chấu đối xứng đều nhau như ngôi sao năm cánh, mỗi góc quay tối thiểu để các chấu trùng khít lại vị trí cũ là bao nhiêu độ?

**Câu hỏi:** Công thức nào cho ta biết số đo mỗi góc của đa giác đều $$n$$ cạnh và các góc quay giữ nguyên đa giác đều đó?

## Trực giác và Khám phá

Hãy đặt một đa giác đều $$n$$ cạnh nội tiếp trong đường tròn tâm $$O$$. Vì $$n$$ cạnh của đa giác đều bằng nhau, $$n$$ đỉnh của đa giác chia đường tròn $$(O)$$ thành đúng **$$n$$ cung nhỏ bằng nhau**!

Mỗi cung nhỏ ứng với một góc ở tâm bằng $$\dfrac{360^\circ}{n}$$. Do đó:
- Khi bạn giữ cố định tâm $$O$$ và quay cả đa giác đi đúng một góc $$\dfrac{360^\circ}{n}$$ (theo chiều thuận hoặc ngược chiều kim đồng hồ), đỉnh $$A_1$$ nhảy sang đúng vị trí cũ của đỉnh $$A_2$$, đỉnh $$A_2$$ nhảy sang vị trí cũ của $$A_3$$,..., và đỉnh $$A_n$$ nhảy về vị trí của $$A_1$$. Đa giác trùng khít lên chính nó!
- Tương tự, nếu quay $$2$$ bước, $$3$$ bước,..., $$k$$ bước (mỗi bước $$\dfrac{360^\circ}{n}$$), đa giác vẫn giữ nguyên hình dạng và vị trí tổng thể.

Còn về số đo **góc ở đỉnh** của đa giác đều $$n$$ cạnh: bằng cách nối một đỉnh với $$(n-3)$$ đỉnh không kề với nó, ta chia đa giác lồi $$n$$ cạnh thành $$(n - 2)$$ tam giác, nên tổng $$n$$ góc trong bằng $$(n - 2)\cdot 180^\circ$$. Vì $$n$$ góc đều bằng nhau, mỗi góc bằng $$\dfrac{(n - 2)\cdot 180^\circ}{n}$$.

Hãy chọn số cạnh $$n$$ và bấm **Quay thêm 1 bước** trong minh hoạ dưới đây để thấy đa giác đều xoay đúng góc $$\dfrac{360^\circ}{n}$$ và khớp khít lại vị trí cũ:

{% include interactive-frame.html path="interactives/chapter41/regular-polygon-rotate.html" title="Minh hoạ: Phép quay đa giác đều" description="Thay đổi số cạnh n và thực hiện phép quay góc 360°/n giữ nguyên đa giác đều." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đa giác đều).** **Đa giác đều** $$n$$ cạnh ($$n \ge 3$$) là đa giác lồi có **tất cả các cạnh bằng nhau** và **tất cả các góc bằng nhau**.

- Tổng số đo các góc trong của đa giác đều $$n$$ cạnh bằng $$(n - 2) \cdot 180^\circ$$.
- Số đo **mỗi góc ở đỉnh** của đa giác đều $$n$$ cạnh là: $$\dfrac{(n - 2) \cdot 180^\circ}{n} = 180^\circ - \dfrac{360^\circ}{n}$$.
- Mọi đa giác đều đều có một đường tròn ngoại tiếp và một đường tròn nội tiếp đồng tâm $$O$$ (gọi là **tâm** của đa giác đều).
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Phép quay).** Cho điểm $$O$$ cố định và góc lượng giác (hoặc góc hình học kèm chiều quay) $$\alpha$$. **Phép quay tâm $$O$$ góc $$\alpha$$** (thuận chiều kim đồng hồ hoặc ngược chiều kim đồng hồ) biến điểm $$O$$ thành chính nó, và biến mỗi điểm $$M \ne O$$ thành điểm $$M'$$ sao cho:

$$OM' = OM \qquad \text{và} \qquad \widehat{MOM'} = \alpha$$

(theo chiều quay đã chọn).
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Phép quay giữ nguyên đa giác đều).** Phép quay tâm $$O$$ (thuận hoặc ngược chiều kim đồng hồ) biến đa giác đều $$n$$ cạnh thành **chính nó** khi và chỉ khi góc quay $$\alpha$$ là bội của $$\dfrac{360^\circ}{n}$$:

$$\alpha = k \cdot \frac{360^\circ}{n} \qquad (k \in \{1, 2, \ldots, n\}).$$
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Bảng tra nhanh một số đa giác đều quen thuộc:**

| Tên đa giác đều | Số cạnh $$n$$ | Góc ở đỉnh | Góc quay nhỏ nhất |
| :--- | :--- | :--- | :--- |
| Tam giác đều | $$3$$ | $$60^\circ$$ | $$120^\circ$$ |
| Hình vuông | $$4$$ | $$90^\circ$$ | $$90^\circ$$ |
| Ngũ giác đều | $$5$$ | $$108^\circ$$ | $$72^\circ$$ |
| Lục giác đều | $$6$$ | $$120^\circ$$ | $$60^\circ$$ |
| Bát giác đều | $$8$$ | $$135^\circ$$ | $$45^\circ$$ |
| Thập giác đều | $$10$$ | $$144^\circ$$ | $$36^\circ$$ |

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Hai nhầm lẫn thường gặp!**

1. **Nhầm góc ở đỉnh với góc quay nhỏ nhất:** Góc ở đỉnh của lục giác đều là $$120^\circ$$, nhưng góc quay nhỏ nhất giữ nguyên lục giác đều là $$\dfrac{360^\circ}{6} = 60^\circ$$ (chính là **góc ngoài** tại mỗi đỉnh và cũng bằng **góc ở tâm** chắn một cạnh!).
2. **Nhầm chiều quay:** Phép quay $$90^\circ$$ **ngược chiều** kim đồng hồ và **cùng chiều** kim đồng hồ đưa một đỉnh về hai đỉnh đối diện khác nhau (trừ khi góc quay là $$180^\circ$$ hoặc $$360^\circ$$). Luôn đọc kĩ chiều quay đề bài yêu cầu!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Ngũ giác đều).** Tính số đo mỗi góc ở đỉnh và liệt kê các góc quay (từ $$1^\circ$$ đến $$360^\circ$$) giữ nguyên một **ngũ giác đều** ($$n = 5$$) quanh tâm $$O$$.

**Lời giải.**
- Số đo mỗi góc ở đỉnh của ngũ giác đều ($$n = 5$$):
  $$\frac{(5 - 2) \cdot 180^\circ}{5} = \frac{540^\circ}{5} = 108^\circ.$$
- Góc quay nhỏ nhất giữ nguyên ngũ giác đều là $$\dfrac{360^\circ}{5} = 72^\circ$$.
- Các phép quay giữ nguyên ngũ giác đều quanh tâm $$O$$ (theo một chiều xác định) có góc quay là các bội của $$72^\circ$$:
  $$72^\circ, \quad 144^\circ, \quad 216^\circ, \quad 288^\circ, \quad 360^\circ.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Lục giác đều nội tiếp đường tròn).** Cho lục giác đều $$ABCDEF$$ nội tiếp đường tròn $$(O)$$ bán kính $$R = 8\text{ cm}$$. Tính số đo mỗi góc ở đỉnh, độ dài cạnh, chu vi và diện tích của lục giác đều đó.

**Lời giải.**
- Mỗi góc ở đỉnh của lục giác đều ($$n = 6$$) bằng $$\dfrac{(6 - 2) \cdot 180^\circ}{6} = 120^\circ$$.
- Các đường chéo chính $$AD, BE, CF$$ đi qua tâm $$O$$ chia lục giác đều thành $$6$$ tam giác nhỏ ($$\triangle OAB, \triangle OBC, \ldots$$). Mỗi tam giác cân tại $$O$$ ($$OA = OB = R = 8\text{ cm}$$) và có góc ở đỉnh $$\widehat{AOB} = \dfrac{360^\circ}{6} = 60^\circ$$, nên đều là **tam giác đều** cạnh $$a = R = 8\text{ cm}$$.
- Chu vi lục giác đều: $$C = 6 \cdot 8 = 48\text{ cm}$$.
- Diện tích mỗi tam giác đều cạnh $$8\text{ cm}$$ là $$\dfrac{8^2\sqrt{3}}{4} = 16\sqrt{3}\text{ cm}^2$$. Vậy diện tích lục giác đều là:
  $$S = 6 \cdot 16\sqrt{3} = 96\sqrt{3}\text{ cm}^2.$$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter41/30_04_luc_giac_deu.svg' | relative_url }}" alt="Lục giác đều ABCDEF nội tiếp đường tròn tâm O" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Xác định ảnh của đỉnh qua phép quay).** Cho thập giác đều $$A_1A_2\ldots A_{10}$$ tâm $$O$$, các đỉnh được đánh số liên tiếp theo chiều **ngược chiều kim đồng hồ**.
1. Phép quay tâm $$O$$ góc $$108^\circ$$ ngược chiều kim đồng hồ biến đỉnh $$A_1$$ thành đỉnh nào?
2. Phép quay tâm $$O$$ góc $$72^\circ$$ cùng chiều kim đồng hồ biến đỉnh $$A_2$$ thành đỉnh nào?

**Lời giải.**
- Góc ở tâm chắn mỗi cạnh của thập giác đều ($$n = 10$$) là $$\dfrac{360^\circ}{10} = 36^\circ$$.
1. Quay $$108^\circ$$ ngược chiều kim đồng hồ tương ứng với $$\dfrac{108^\circ}{36^\circ} = 3$$ bước theo thứ tự tăng chỉ số:
   $$A_1 \to A_2 \to A_3 \to A_4.$$
   Vậy đỉnh $$A_1$$ biến thành đỉnh **$$A_4$$**.
2. Quay $$72^\circ$$ cùng chiều kim đồng hồ tương ứng với $$\dfrac{72^\circ}{36^\circ} = 2$$ bước theo thứ tự giảm chỉ số:
   $$A_2 \to A_1 \to A_{10}.$$
   Vậy đỉnh $$A_2$$ biến thành đỉnh **$$A_{10}$$**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm số cạnh khi biết góc ở đỉnh).** Một đa giác đều có số đo mỗi góc ở đỉnh bằng $$140^\circ$$. Hỏi đa giác đều đó có bao nhiêu cạnh và góc quay nhỏ nhất giữ nguyên đa giác là bao nhiêu độ?

**Lời giải.**
- Tại mỗi đỉnh, góc ngoài của đa giác đều bằng $$180^\circ - 140^\circ = 40^\circ$$.
- Vì tổng các góc ngoài của mọi đa giác lồi luôn bằng $$360^\circ$$ và $$n$$ góc ngoài của đa giác đều bằng nhau, nên số cạnh là:
  $$n = \frac{360^\circ}{40^\circ} = 9 \text{ cạnh (cửu giác đều)}.$$
- Góc quay nhỏ nhất giữ nguyên cửu giác đều là $$\dfrac{360^\circ}{9} = 40^\circ$$.
</div>

## Ứng dụng

- **Tổ ong lục giác đều và lát gạch không khe hở:** Trong tự nhiên, ong mật xây tổ bằng các ô lục giác đều vì với cùng một diện tích chứa mật, lục giác đều dùng ít sáp ong (chu vi nhỏ nhất) và ghép khít mặt phẳng không chừa khe hở. Thực tế chỉ có đúng $$3$$ loại đa giác đều lát kín được mặt phẳng là tam giác đều ($$60^\circ \cdot 6 = 360^\circ$$), hình vuông ($$90^\circ \cdot 4 = 360^\circ$$) và lục giác đều ($$120^\circ \cdot 3 = 360^\circ$$).
- **Cơ khí bu-lông, ốc vít và bánh răng:** Trả lời cho bài toán mở đầu, đầu bu-lông lục giác có $$n = 6$$ nên góc quay tối thiểu để khớp lại vị trí mới là $$\dfrac{360^\circ}{6} = 60^\circ$$ — vừa đủ nhỏ để dễ vặn trong góc hẹp, vừa đủ lớn để cạnh dày không bị trượt đầu cờ-lê.
- **Thiết kế hoa văn, đồng hồ và đồ họa đối xứng:** Trong thiết kế logo hay mặt đồng hồ ($$n = 12$$, bước quay $$30^\circ$$), các hoạ sĩ đồ họa chỉ cần vẽ một cánh hoa rồi thực hiện phép quay liên tiếp quanh tâm $$O$$ góc $$\dfrac{360^\circ}{n}$$ để tạo ra hoạ tiết đối xứng hoàn mỹ.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa thập nhị giác đều có góc đỉnh 150° và góc quay nhỏ nhất 30°]({{ site.baseurl }}/public/images/chapter41/ex_30_04_dodecagon_rot.svg)

Tính số đo mỗi góc ở đỉnh và góc quay nhỏ nhất giữ nguyên một **thập nhị giác đều** ($$12$$ cạnh).

<details markdown="1">
<summary>Đáp án</summary>

- Số đo mỗi góc ở đỉnh: $$\dfrac{(12 - 2) \cdot 180^\circ}{12} = \dfrac{10 \cdot 180^\circ}{12} = 150^\circ$$.
- Góc quay nhỏ nhất giữ nguyên đa giác: $$\dfrac{360^\circ}{12} = 30^\circ$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa phân biệt hình thoi, hình chữ nhật và hình vuông về tính đều]({{ site.baseurl }}/public/images/chapter41/ex_30_04_rhombus_rect_trap.svg)

Một hình thoi có bốn cạnh bằng nhau có phải là **đa giác đều** không? Một hình chữ nhật có bốn góc bằng nhau (đều bằng $$90^\circ$$) có phải là **đa giác đều** không? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

- **Hình thoi** tổng quát **không phải** đa giác đều, vì dù $$4$$ cạnh bằng nhau nhưng các góc có thể khác nhau (góc nhọn và góc tù).
- **Hình chữ nhật** tổng quát **không phải** đa giác đều, vì dù $$4$$ góc bằng nhau nhưng hai cặp cạnh kề có thể dài ngắn khác nhau.
- Đa giác đều $$4$$ cạnh phải thoả mãn **cả hai** điều kiện (vừa bằng cạnh, vừa bằng góc) — đó chính là **hình vuông**.

</details>

### Bậc 3: Phân tích và Chứng minh

Cho lục giác đều $$ABCDEF$$ tâm $$O$$. Chứng minh rằng tứ giác $$ABCO$$ là một **hình thoi** và tam giác $$\triangle ACE$$ là một **tam giác đều**.

<details markdown="1">
<summary>Đáp án</summary>

- Như đã biết ở Ví dụ 2, các tam giác $$\triangle OAB$$ và $$\triangle OBC$$ đều là tam giác đều cạnh bằng cạnh lục giác đều ($$OA = AB = BC = CO$$). Tứ giác $$ABCO$$ có bốn cạnh bằng nhau nên là **hình thoi**.
- Xét $$\triangle ABC, \triangle CDE, \triangle EFA$$: chúng có $$AB = BC = CD = DE = EF = FA$$ và $$\widehat{B} = \widehat{D} = \widehat{F} = 120^\circ$$, nên $$\triangle ABC = \triangle CDE = \triangle EFA$$ (c.g.c). Suy ra $$AC = CE = EA$$, tức $$\triangle ACE$$ là **tam giác đều**.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Vì sao **ngũ giác đều** ($$n = 5$$) có mỗi góc ở đỉnh là $$108^\circ$$ lại **không thể** tự lát kín mặt phẳng (không chừa khe hở) như tam giác đều, hình vuông và lục giác đều?

<details markdown="1">
<summary>Đáp án</summary>

Để các viên gạch đa giác đều lát kín xung quanh một điểm chung đỉnh mà không bị chồng lên nhau hay hở khe, tổng số đo các góc chụm lại tại đỉnh đó phải bằng đúng $$360^\circ$$, tức là $$360^\circ$$ phải **chia hết** cho số đo mỗi góc ở đỉnh.
- Tam giác đều: $$\dfrac{360^\circ}{60^\circ} = 6$$ (chia hết).
- Hình vuông: $$\dfrac{360^\circ}{90^\circ} = 4$$ (chia hết).
- Lục giác đều: $$\dfrac{360^\circ}{120^\circ} = 3$$ (chia hết).
- Ngũ giác đều: $$\dfrac{360^\circ}{108^\circ} = \dfrac{10}{3} = 3{,}33\ldots$$ (không nguyên! Đặt $$3$$ ngũ giác đều chụm lại chỉ được $$324^\circ$$, còn hở một khe $$36^\circ$$; đặt $$4$$ cái thì bị chồng lên nhau $$72^\circ$$).

</details>

### Bậc 5: Khám phá mở rộng

Archimedes đã tính xấp xỉ số $$\pi$$ bằng cách kẹp chu vi đường tròn bán kính $$R = 1$$ giữa chu vi một đa giác đều $$n$$ cạnh nội tiếp và một đa giác đều $$n$$ cạnh ngoại tiếp (bắt đầu từ lục giác đều $$n = 6$$, rồi nhân đôi số cạnh lên $$12, 24, 48, 96$$). Với $$n = 6$$ (lục giác đều nội tiếp bán kính $$R = 1$$), chu vi lục giác đều là $$6$$, nên nửa chu vi là $$3$$ — cho ta cận dưới đầu tiên $$\pi > 3$$! Hãy thử tự tính xem với hình vuông nội tiếp ($$n = 4, R = 1$$), nửa chu vi bằng bao nhiêu và so với $$\pi \approx 3{,}1416$$ còn cách bao xa?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính số đo mỗi góc ở đỉnh của một bát giác đều ($$8$$ cạnh).

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{(8 - 2) \cdot 180^\circ}{8} = \dfrac{6 \cdot 180^\circ}{8} = 135^\circ$$.

</details>

**Bài tập 2 (Thông hiểu).** Một đa giác đều có góc quay nhỏ nhất giữ nguyên đa giác là $$40^\circ$$. Hỏi đa giác đều đó có bao nhiêu cạnh?

<details markdown="1">
<summary>Đáp án</summary>

Số cạnh là $$n = \dfrac{360^\circ}{40^\circ} = 9$$ cạnh (cửu giác đều).

</details>

**Bài tập 3 (Vận dụng).** Cho hình vuông $$ABCD$$ tâm $$O$$. Phép quay ngược chiều kim đồng hồ tâm $$O$$ góc $$90^\circ$$ biến đỉnh $$A$$ thành đỉnh $$B$$. Hỏi phép quay tâm $$O$$ góc $$270^\circ$$ ngược chiều kim đồng hồ biến đỉnh $$A$$ thành đỉnh nào?

<details markdown="1">
<summary>Đáp án</summary>

Quay $$90^\circ$$: $$A \to B$$; quay $$180^\circ$$: $$A \to C$$; quay $$270^\circ$$: $$A \to D$$. Vậy đỉnh $$A$$ biến thành đỉnh **$$D$$**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Đa giác đều $$n$$ cạnh:** có tất cả các cạnh bằng nhau và tất cả các góc bằng nhau; tổng góc $$(n - 2) \cdot 180^\circ$$, mỗi góc bằng $$\dfrac{(n - 2) \cdot 180^\circ}{n}$$.
- **Phép quay tâm $$O$$ góc $$\alpha$$** bảo toàn khoảng cách đến $$O$$ và quay mọi điểm đi một góc $$\alpha$$ theo chiều đã chọn.
- **Góc quay nhỏ nhất** giữ nguyên đa giác đều $$n$$ cạnh là $$\dfrac{360^\circ}{n}$$; mọi góc quay giữ nguyên đa giác đều đều có dạng $$k \cdot \dfrac{360^\circ}{n}$$.

</div>
