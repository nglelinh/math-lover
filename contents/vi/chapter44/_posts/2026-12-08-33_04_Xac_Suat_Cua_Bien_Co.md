---
layout: post
title: "Xác suất của biến cố trong mô hình đồng khả năng"
chapter: '44'
order: 4
lang: vi
categories:
- chapter44
lesson_type: required
excerpt: "Tính xác suất của biến cố P(A) = n(A) / n(Omega) cho phép thử một hoặc hai giai đoạn (tung 2 đồng xu, gieo 2 xúc xắc, rút 2 thẻ)."
---

Khi đã có không gian mẫu $$\Omega$$ gồm $$n(\Omega)$$ kết quả **đồng khả năng**, việc tính xác suất cho mọi biến cố $$A$$ chỉ còn là hai bước gọn nhẹ: đếm số phần tử $$n(A)$$ của biến cố $$A$$, rồi lập tỉ số $$\dfrac{n(A)}{n(\Omega)}$$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phát biểu và áp dụng công thức xác suất cổ điển $$P(A) = \dfrac{n(A)}{n(\Omega)}$$ cho phép thử $$1$$ bước và $$2$$ bước;
- kiểm tra điều kiện **đồng khả năng** của các kết quả trong không gian mẫu trước khi tính xác suất;
- sử dụng bảng $$2$$ chiều, liệt kê có thứ tự hoặc phương pháp đếm phần bù để tính nhanh xác suất các biến cố phức tạp.

</div>

## Bài toán mở đầu

Trong một trò chơi hội chợ, người chơi gieo đồng thời $$2$$ con xúc xắc cân đối. Nếu tổng số chấm trên hai mặt bằng $$8$$, người chơi nhận được phần thưởng; nếu tổng bằng $$7$$, người chơi thua cuộc. Một người chơi phân vân: *"Từ $$2$$ đến $$12$$ có $$11$$ tổng khác nhau, vậy khả năng ra tổng $$8$$ chắc là $$\dfrac{1}{11}$$ và ngang bằng với tổng $$7$$?"*

**Câu hỏi:** Xác suất để tổng số chấm bằng $$8$$ có đúng là $$\dfrac{1}{11}$$ không? Tổng $$7$$ và tổng $$8$$ có cơ hội xuất hiện ngang nhau hay không?

## Trực giác và Khám phá

Lí do khiến phỏng đoán $$\dfrac{1}{11}$$ bị sai nằm ở chỗ: $$11$$ giá trị tổng $$\{2; 3; \ldots; 12\}$$ **không đồng khả năng**!
- Tổng bằng $$2$$ chỉ có **duy nhất $$1$$ cách** xảy ra: $$(1; 1)$$.
- Tổng bằng $$8$$ có tới **$$5$$ cách** xảy ra: $$(2; 6), (3; 5), (4; 4), (5; 3), (6; 2)$$.
- Tổng bằng $$7$$ có tận **$$6$$ cách** xảy ra: $$(1; 6), (2; 5), (3; 4), (4; 3), (5; 2), (6; 1)$$.

Thay vì đếm các tổng, ta phải đếm trên không gian mẫu gồm $$36$$ cặp $$(i; j)$$ — vì mỗi con xúc xắc cân đối nên từng cặp $$(i; j)$$ thực sự có cơ hội xuất hiện **như nhau** (mỗi cặp chiếm đúng $$\dfrac{1}{36}$$). Do đó:
- Xác suất tổng bằng $$8$$ là $$\dfrac{5}{36}$$ (chứ không phải $$\dfrac{1}{11}$$).
- Xác suất tổng bằng $$7$$ là $$\dfrac{6}{36} = \dfrac{1}{6}$$, nhỉnh hơn một chút so với tổng $$8$$.

Nhận diện được **tính đồng khả năng** chính là bước biến mọi bài toán xác suất ở lớp 9 thành bài toán đếm tỉ lệ $$\dfrac{n(A)}{n(\Omega)}$$.

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định nghĩa 1 (Xác suất của biến cố trong mô hình đồng khả năng).** Giả sử một phép thử ngẫu nhiên có không gian mẫu $$\Omega$$ gồm hữu hạn các kết quả **đồng khả năng** (mỗi kết quả đều có khả năng xảy ra như nhau). Khi đó, xác suất của biến cố $$A$$, kí hiệu $$P(A)$$, được tính bằng công thức:

$$P(A) = \dfrac{n(A)}{n(\Omega)},$$

trong đó $$n(A)$$ là số kết quả thuận lợi cho $$A$$ và $$n(\Omega)$$ là số phần tử của không gian mẫu $$\Omega$$.
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Tính chất cơ bản của xác suất).**
- Với mọi biến cố $$A$$, ta luôn có $$0 \le P(A) \le 1$$.
- **Biến cố không thể** ($$\varnothing$$) có xác suất $$P(\varnothing) = 0$$.
- **Biến cố chắc chắn** ($$\Omega$$) có xác suất $$P(\Omega) = 1$$.
- **Quy tắc phần bù:** Nếu biến cố $$\overline{A}$$ gồm tất cả các kết quả trong $$\Omega$$ *không* thuộc $$A$$ ("biến cố đối" của $$A$$), thì $$n(A) + n(\overline{A}) = n(\Omega)$$, suy ra:
  $$P(A) = 1 - P(\overline{A}).$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Áp dụng $$\dfrac{n(A)}{n(\Omega)}$$ cho không gian mẫu không đồng khả năng:** Chẳng hạn một túi có $$3$$ bi đỏ và $$1$$ bi xanh (cùng kích thước); nếu chọn không gian mẫu là $$\{\text{Đỏ}; \text{Xanh}\}$$ rồi kết luận $$P(\text{Xanh}) = \dfrac{1}{2}$$ là sai, vì bi Đỏ nhiều gấp $$3$$ lần bi Xanh! Phải đánh số $$\{\text{Đ}_1; \text{Đ}_2; \text{Đ}_3; \text{X}\}$$ để $$4$$ viên bi đồng khả năng, suy ra $$P(\text{Xanh}) = \dfrac{1}{4}$$.
2. **Đếm thiếu hoặc đếm trùng cặp đối xứng:** Với cặp $$(4; 4)$$ trên $$2$$ xúc xắc, đảo hai mặt vẫn là $$(4; 4)$$ nên chỉ tính **$$1$$ kết quả**, còn $$(3; 5)$$ và $$(5; 3)$$ là **$$2$$ kết quả** khác nhau.
3. **Viết xác suất lớn hơn $$1$$ hoặc âm:** Nếu tính ra $$P(A) > 1$$, chắc chắn bạn đã đếm thừa $$n(A)$$ hoặc đếm thiếu $$n(\Omega)$$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Khi nào nên dùng phần bù?** Khi đề bài có các cụm từ *"ít nhất một..."*, *"có ít nhất..."*, *"tích là số chẵn..."* (nhiều trường hợp thuận lợi), hãy đếm biến cố ngược lại (*"không có cái nào..."*, *"tích là số lẻ..."*) rồi lấy $$1 - P(\overline{A})$$ sẽ nhanh và ít sai sót hơn rất nhiều.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải quyết Bài toán mở đầu).** Gieo đồng thời $$2$$ con xúc xắc cân đối. Tính xác suất để tổng số chấm trên hai mặt bằng $$8$$.

- **Bước 1 — Đếm không gian mẫu:** Mỗi con xúc xắc có $$6$$ mặt đồng khả năng, nên số phần tử không gian mẫu là:
  $$n(\Omega) = 6 \cdot 6 = 36.$$
- **Bước 2 — Liệt kê kết quả thuận lợi cho biến cố $$A$$:**
  Các cặp $$(i; j)$$ có $$i + j = 8$$ là: $$(2; 6), (3; 5), (4; 4), (5; 3), (6; 2)$$.
  Suy ra $$n(A) = 5$$.
- **Bước 3 — Tính xác suất:**
  $$P(A) = \dfrac{n(A)}{n(\Omega)} = \dfrac{5}{36}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Đánh số để tạo các kết quả đồng khả năng).** Một hộp đựng $$3$$ quả bóng đỏ, $$2$$ quả bóng xanh và $$5$$ quả bóng vàng có cùng kích thước và khối lượng. Lấy ngẫu nhiên $$1$$ quả bóng từ hộp. Tính xác suất của các biến cố:
a) $$A$$: *"Quả bóng lấy ra có màu xanh"*.
b) $$B$$: *"Quả bóng lấy ra không có màu vàng"*.

- Tổng số quả bóng trong hộp là $$n(\Omega) = 3 + 2 + 5 = 10$$ (cùng kích thước và khối lượng nên $$10$$ quả bóng đồng khả năng).
- **a)** Có $$2$$ quả bóng xanh nên $$n(A) = 2 \implies P(A) = \dfrac{2}{10} = \dfrac{1}{5} = 0{,}2$$.
- **b)** Số quả bóng *không* phải màu vàng (tức màu đỏ hoặc xanh) là $$n(B) = 3 + 2 = 5 \implies P(B) = \dfrac{5}{10} = \dfrac{1}{2} = 0{,}5$$.
  *(Cách khác dùng phần bù: $$P(\text{Vàng}) = \dfrac{5}{10} = \dfrac{1}{2} \implies P(B) = 1 - \dfrac{1}{2} = \dfrac{1}{2}$$.)*
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Dùng phần bù khi gieo hai xúc xắc).** Gieo đồng thời $$2$$ con xúc xắc cân đối. Tính xác suất của biến cố $$C$$: *"Tích số chấm trên hai mặt là một số chẵn"*.

- Không gian mẫu gồm $$n(\Omega) = 36$$ cặp $$(i; j)$$ đồng khả năng.
- Tích $$i \cdot j$$ là số **lẻ** khi và chỉ khi **cả $$i$$ và $$j$$ đều là số lẻ** (tức $$i, j \in \{1; 3; 5\}$$).
- Số cặp $$(i; j)$$ mà cả hai đều lẻ là $$3 \cdot 3 = 9$$ cặp, nên xác suất để tích là số lẻ là:
  $$P(\overline{C}) = \dfrac{9}{36} = \dfrac{1}{4}.$$
- Do đó, xác suất để tích là số chẵn là:
  $$P(C) = 1 - \dfrac{1}{4} = \dfrac{3}{4} = 0{,}75.$$
</div>

## Ứng dụng

Mô hình xác suất đồng khả năng tuy đơn giản nhưng là cơ sở cho nhiều quyết định trong đời sống:
- **Chọn ngẫu nhiên minh bạch (bốc thăm, quay số):** Khi chia bảng đấu thể thao hay bốc thăm thứ tự thuyết trình, việc bảo đảm các lá thăm có kích thước giống hệt nhau giúp mô hình đồng khả năng được thỏa mãn, mọi người đều có xác suất như nhau là $$\dfrac{1}{N}$$.
- **Kiểm tra chất lượng lô hàng:** Nếu một lô $$100$$ sản phẩm có $$4$$ sản phẩm lỗi, xác suất lấy ngẫu nhiên $$1$$ sản phẩm bị lỗi là $$\dfrac{4}{100} = 4\%$$.
- **Nền tảng cho xác suất bậc cao:** Công thức $$P(A) = \dfrac{n(A)}{n(\Omega)}$$ ở lớp 9 là bước chuẩn bị trực tiếp cho quy tắc cộng, quy tắc nhân xác suất và xác suất có điều kiện ở THPT.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa tìm 8 số nguyên tố trong 1 đến 20 để tính xác suất]({{ site.baseurl }}/public/images/chapter44/ex_33_04_primes_20.svg)

**Bài 1.** Chọn ngẫu nhiên một số tự nhiên từ $$1$$ đến $$20$$. Tính xác suất để số được chọn là số nguyên tố.

<details markdown="1">
<summary>Đáp án</summary>

Không gian mẫu có $$n(\Omega) = 20$$ số đồng khả năng.
Các số nguyên tố từ $$1$$ đến $$20$$ là $$\{2; 3; 5; 7; 11; 13; 17; 19\}$$, có $$n(A) = 8$$ số.
Xác suất là $$P(A) = \dfrac{8}{20} = \dfrac{2}{5} = 0{,}4$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Một bạn gieo một con xúc xắc cân đối $$1$$ lần và nói: *"Vì mặt $$6$$ chấm khó ra nhất nên xác suất ra mặt $$6$$ nhỏ hơn xác suất ra mặt $$1$$."* Nhận định này đúng hay sai? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

Nhận định này **sai**. Vì con xúc xắc là cân đối và đồng chất, cả $$6$$ mặt $$\{1; 2; 3; 4; 5; 6\}$$ đều đồng khả năng, nên mỗi mặt đều có xác suất xuất hiện bằng nhau và bằng $$\dfrac{1}{6}$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Một hộp có $$4$$ viên bi gồm $$2$$ bi đỏ ($$\text{Đ}_1, \text{Đ}_2$$) và $$2$$ bi xanh ($$\text{X}_1, \text{X}_2$$) cùng kích thước. Lấy ngẫu nhiên đồng thời $$2$$ viên bi. Tính xác suất để $$2$$ viên bi lấy ra có **cùng màu**.

<details markdown="1">
<summary>Đáp án</summary>

Không gian mẫu gồm $$6$$ cặp đồng khả năng:
$$\Omega = \{\{\text{Đ}_1; \text{Đ}_2\}, \{\text{Đ}_1; \text{X}_1\}, \{\text{Đ}_1; \text{X}_2\}, \{\text{Đ}_2; \text{X}_1\}, \{\text{Đ}_2; \text{X}_2\}, \{\text{X}_1; \text{X}_2\}\}$$ ($$n(\Omega) = 6$$).
Các cặp cùng màu là $$\{\text{Đ}_1; \text{Đ}_2\}$$ và $$\{\text{X}_1; \text{X}_2\}$$ ($$n(A) = 2$$).
Xác suất: $$P(A) = \dfrac{2}{6} = \dfrac{1}{3}$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** Trò chơi A: Tung $$2$$ đồng xu cân đối, thắng nếu có *ít nhất một mặt Ngửa*. Trò chơi B: Gieo $$1$$ con xúc xắc cân đối, thắng nếu ra *số chấm lớn hơn $$1$$*. Trò chơi nào có xác suất thắng cao hơn?

<details markdown="1">
<summary>Đáp án</summary>

- Ở **Trò chơi A**, $$\Omega_A = \{\text{SS, SN, NS, NN}\}$$, biến cố thắng $$A = \{\text{SN, NS, NN}\}$$ có xác suất $$P(A) = \dfrac{3}{4} = 0{,}75$$.
- Ở **Trò chơi B**, $$\Omega_B = \{1; 2; 3; 4; 5; 6\}$$, biến cố thắng $$B = \{2; 3; 4; 5; 6\}$$ có xác suất $$P(B) = \dfrac{5}{6} \approx 0{,}833$$.

Vì $$\dfrac{5}{6} > \dfrac{3}{4}$$ ($$\dfrac{10}{12} > \dfrac{9}{12}$$), **Trò chơi B** có xác suất thắng cao hơn.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Khi thực hiện một phép thử lặp lại rất nhiều lần (chẳng hạn tung đồng xu $$1\,000$$ lần), **tần số tương đối** xuất hiện mặt Ngửa trong thực nghiệm và **xác suất lí thuyết** $$P(\text{Ngửa}) = 0{,}5$$ có mối liên hệ gì với nhau? Điều gì xảy ra với tần số tương đối nếu một đồng xu bị làm cong vênh (không còn cân đối)?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tung hai đồng xu cân đối một lần. Tính xác suất để xuất hiện $$1$$ mặt Sấp và $$1$$ mặt Ngửa.

<details markdown="1">
<summary>Đáp án</summary>

$$\Omega = \{\text{SS, SN, NS, NN}\}$$ ($$n(\Omega) = 4$$). Kết quả thuận lợi: $$\{\text{SN, NS}\}$$ ($$n(A) = 2$$).
$$P(A) = \dfrac{2}{4} = \dfrac{1}{2} = 0{,}5$$.

</details>

**Bài tập 2 (Thông hiểu).** Một hộp có $$4$$ tấm thẻ đánh số $$1, 2, 3, 4$$. Lấy ngẫu nhiên lần lượt $$2$$ thẻ (không hoàn lại) ghép thành một số có $$2$$ chữ số (thẻ đầu hàng chục, thẻ sau hàng đơn vị). Tính xác suất để số tạo thành chia hết cho $$3$$.

<details markdown="1">
<summary>Đáp án</summary>

Số các số tạo thành: $$4 \cdot 3 = 12$$ số (`12, 13, 14, 21, 23, 24, 31, 32, 34, 41, 42, 43`).
Các số chia hết cho $$3$$ (tổng chữ số chia hết cho $$3$$): `12, 21, 24, 42` ($$4$$ số).
Xác suất: $$P = \dfrac{4}{12} = \dfrac{1}{3}$$.

</details>

**Bài tập 3 (Vận dụng).** Chọn ngẫu nhiên một cặp số $$(x; y)$$ trong đó $$x \in \{1; 2; 3\}$$ và $$y \in \{2; 4; 6\}$$. Tính xác suất để $$x + y$$ là số lẻ.

<details markdown="1">
<summary>Đáp án</summary>

Tổng số cặp: $$n(\Omega) = 3 \cdot 3 = 9$$.
Vì $$y$$ luôn chẵn ($$2, 4, 6$$), để $$x + y$$ lẻ thì $$x$$ phải lẻ $$\implies x \in \{1; 3\}$$.
Số cặp thuận lợi: $$2 \cdot 3 = 6$$ cặp. Xác suất: $$P = \dfrac{6}{9} = \dfrac{2}{3}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Công thức xác suất:** $$P(A) = \dfrac{n(A)}{n(\Omega)}$$ với điều kiện các phần tử trong $$\Omega$$ phải **đồng khả năng**.
- **Giới hạn giá trị:** $$0 \le P(A) \le 1$$, trong đó $$P(\varnothing) = 0$$ và $$P(\Omega) = 1$$.
- **Quy tắc phần bù:** $$P(A) = 1 - P(\overline{A})$$ rất hữu ích cho các biến cố *"ít nhất một..."*.
</div>
