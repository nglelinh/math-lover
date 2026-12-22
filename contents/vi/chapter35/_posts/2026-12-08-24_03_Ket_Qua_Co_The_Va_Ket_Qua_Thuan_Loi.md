---
layout: post
title: "Kết quả có thể và kết quả thuận lợi"
chapter: '35'
order: 3
lang: vi
categories:
- chapter35
lesson_type: required
excerpt: "Liệt kê không gian các kết quả có thể, đếm kết quả thuận lợi cho một biến cố và tính xác suất lí thuyết của biến cố."
---

Khi rút ngẫu nhiên một lá bài từ bộ thẻ hay quay một vòng quay may mắn $$8$$ ô, bước quan trọng nhất để không tính sai xác suất là **liệt kê đủ** tất cả các kết quả có thể (đồng khả năng) và **nhặt đúng** những kết quả làm biến cố xảy ra.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- liệt kê đầy đủ tập hợp các **kết quả có thể** của một phép thử ngẫu nhiên;
- xác định và đếm chính xác số **kết quả thuận lợi** cho một biến cố cho trước;
- tính **xác suất lí thuyết** của biến cố bằng tỉ số $$\dfrac{k}{n}$$ trong mô hình các kết quả đồng khả năng.

</div>

## Bài toán mở đầu

Vào thế kỉ XVII, một tay chơi quý tộc người Pháp tên là Chevalier de Méré đặt câu hỏi cho nhà toán học lừng danh Blaise Pascal về trò chơi gieo xúc xắc: làm sao đo lường được chính xác mức độ may rủi của một sự kiện trước khi thực hiện phép thử? Ngay cả trong hội chợ trường học hôm nay, giả sử bạn đứng trước một vòng quay chia $$8$$ ô bằng nhau đánh số từ $$1$$ đến $$8$$ và chỉ được nhận quà nếu kim dừng ở số chẵn lớn hơn $$3$$. Bạn không thể đoán mò, mà cần một con số chính xác cho biết cơ hội thắng của mình là bao nhiêu.

**Câu hỏi:** Khi thực hiện một hành động ngẫu nhiên như quay vòng quay hay rút thẻ, ta cần đếm hai đại lượng nào để biến cảm giác "may rủi" thành một tỉ số toán học chính xác?

## Trực giác và Khám phá

Để đo lường cơ hội xảy ra của một sự kiện (gọi là **biến cố**), hãy hình dung trò chơi giống như một chiếc hộp kín chứa các quả bóng giống hệt nhau về kích thước và khối lượng:

1. **Bước 1 — Liệt kê toàn bộ chiếc hộp (Các kết quả có thể):** Trước hết, bạn phải biết bên trong hộp có tất cả bao nhiêu khả năng riêng biệt có thể xảy ra khi thò tay rút ngẫu nhiên $$1$$ quả. Tập hợp này giống như "vũ trụ thu nhỏ" của phép thử.
2. **Bước 2 — Kiểm tra sự công bằng (Tính đồng khả năng):** Công thức đếm đơn giản chỉ đúng khi **mỗi quả bóng có cơ hội được rút ngang nhau** — tức là các kết quả *đồng khả năng*. Nếu có một quả bóng to gấp đôi các quả khác, hoặc một vòng quay có ô số $$1$$ chiếm nửa hình tròn còn $$7$$ ô kia chia nhau nửa còn lại, ta không thể coi mọi kết quả có vai trò như nhau.
3. **Bước 3 — Nhặt đúng những quả bóng thắng cuộc (Kết quả thuận lợi):** Trong toàn bộ các kết quả có thể đó, những kết quả nào làm cho điều ta mong muốn (biến cố $$E$$) xảy ra thì gọi là **kết quả thuận lợi** cho $$E$$.

Khi mọi kết quả đều công bằng như nhau, cơ hội của biến cố $$E$$ chính là **tỉ lệ** giữa số kết quả thuận lợi ($$k$$) và tổng số kết quả có thể ($$n$$): $$\dfrac{k}{n}$$. Nếu không có kết quả nào thuận lợi ($$k = 0$$), biến cố không thể xảy ra ($$P = 0$$); nếu mọi kết quả đều thuận lợi ($$k = n$$), biến cố chắc chắn xảy ra ($$P = 1$$).

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Kết quả có thể và kết quả thuận lợi).**
- Trong một phép thử ngẫu nhiên, mọi kết cục riêng biệt có thể xuất hiện được gọi là một **kết quả có thể**.
- Một kết quả có thể của phép thử làm cho biến cố $$E$$ xảy ra được gọi là một **kết quả thuận lợi** cho biến cố $$E$$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Xác suất lí thuyết trong mô hình đồng khả năng).**
Khi mọi kết quả có thể của một phép thử ngẫu nhiên đều **đồng khả năng**, gọi $$n$$ là tổng số kết quả có thể ($$n > 0$$) và $$k$$ là số kết quả thuận lợi cho biến cố $$E$$. Khi đó, **xác suất** của biến cố $$E$$ được tính bằng:
$$P(E) = \dfrac{k}{n}.$$
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Khoảng giá trị của xác suất).**
Vì $$0 \le k \le n$$ và $$n > 0$$, xác suất của mọi biến cố $$E$$ luôn thỏa mãn:
$$0 \le P(E) \le 1.$$
- Nếu $$E$$ là **biến cố không thể** ($$k = 0$$) thì $$P(E) = 0$$.
- Nếu $$E$$ là **biến cố chắc chắn** ($$k = n$$) thì $$P(E) = 1$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Ba lỗi sai thường gặp khi tính xác suất:**
1. **Quên điều kiện đồng khả năng:** Áp dụng công thức $$\dfrac{k}{n}$$ cho những phép thử không công bằng (ví dụ: tung một chiếc nắp chai nhựa chỉ có $$2$$ kết quả "sấp" hoặc "ngửa" nhưng hai mặt nặng nhẹ khác nhau nên xác suất không phải $$\dfrac{1}{2}$$).
2. **Nhầm lẫn số $$1$$:** Số $$1$$ **không phải số nguyên tố** và **cũng không phải hợp số**. Rất nhiều bạn đếm nhầm số $$1$$ vào một trong hai nhóm này khi giải bài rút thẻ số.
3. **Đếm thiếu hoặc gộp nhầm khi gieo $$2$$ vật:** Khi gieo đồng thời hai đồng xu (hoặc hai xúc xắc), kết quả "(Đồng 1 Ngửa, Đồng 2 Sấp)" và "(Đồng 1 Sấp, Đồng 2 Ngửa)" là **hai kết quả có thể khác nhau**, không được gộp làm một!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Rút thẻ số và phân biệt số nguyên tố, hợp số).**
Một hộp có $$12$$ chiếc thẻ giống nhau được đánh số $$1, 2, \ldots, 12$$. Rút ngẫu nhiên $$1$$ thẻ. Tính xác suất của các biến cố:
- $$A$$: *"Số trên thẻ là hợp số"*;
- $$B$$: *"Số trên thẻ chia hết cho $$3$$"*;
- $$C$$: *"Số trên thẻ là số nguyên tố"*.

**Lời giải:**
- Vì $$12$$ chiếc thẻ giống nhau, có $$n = 12$$ kết quả có thể đồng khả năng: $$\{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12\}$$.
- Các hợp số trong tập trên gồm $$\{4, 6, 8, 9, 10, 12\}$$ (lưu ý $$1$$ không phải hợp số): $$k_A = 6 \implies P(A) = \dfrac{6}{12} = 0{,}5$$.
- Các số chia hết cho $$3$$ gồm $$\{3, 6, 9, 12\}$$: $$k_B = 4 \implies P(B) = \dfrac{4}{12} = \dfrac{1}{3}$$.
- Các số nguyên tố trong tập trên gồm $$\{2, 3, 5, 7, 11\}$$: $$k_C = 5 \implies P(C) = \dfrac{5}{12}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Gieo đồng thời hai đồng xu cân đối).**
Gieo đồng thời hai đồng xu cân đối (kí hiệu $$N$$ là mặt Ngửa, $$S$$ là mặt Sấp). Tính xác suất của biến cố $$D$$: *"Có đúng một đồng xu xuất hiện mặt Ngửa"* và biến cố $$F$$: *"Có ít nhất một đồng xu xuất hiện mặt Ngửa"*.

**Lời giải:**
- Liệt kê đầy đủ các cặp kết quả theo thứ tự (Đồng 1, Đồng 2):
  $$\{NN,\; NS,\; SN,\; SS\}.$$
  Vậy tổng số kết quả đồng khả năng là $$n = 4$$.
- Kết quả thuận lợi cho biến cố $$D$$ (đúng $$1$$ mặt Ngửa): $$\{NS, SN\}$$ gồm $$k_D = 2$$ kết quả.
  $$P(D) = \dfrac{2}{4} = \dfrac{1}{2} = 0{,}5.$$
- Kết quả thuận lợi cho biến cố $$F$$ (ít nhất $$1$$ mặt Ngửa): $$\{NN, NS, SN\}$$ gồm $$k_F = 3$$ kết quả.
  $$P(F) = \dfrac{3}{4} = 0{,}75.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chọn ngẫu nhiên từ nhiều nhóm đối tượng).**
Một túi đựng $$5$$ viên bi đỏ, $$7$$ viên bi xanh và $$8$$ viên bi vàng có cùng kích thước và khối lượng. Lấy ngẫu nhiên $$1$$ viên bi từ túi. Tính xác suất để viên bi lấy ra **không phải màu đỏ**.

**Lời giải:**
- Tổng số viên bi (số kết quả có thể đồng khả năng):
  $$n = 5 + 7 + 8 = 20.$$
- Biến cố "viên bi không phải màu đỏ" xảy ra khi lấy được bi xanh hoặc bi vàng. Số kết quả thuận lợi là:
  $$k = 7 + 8 = 15.$$
- Xác suất của biến cố là:
  $$P = \dfrac{15}{20} = \dfrac{3}{4} = 0{,}75 \text{ (hay } 75\%\text{)}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Biến cố chắc chắn và biến cố không thể).**
Gieo một con xúc xắc cân đối $$6$$ mặt (ghi $$1$$ đến $$6$$ chấm). Tính xác suất của:
- Biến cố $$M$$: *"Số chấm xuất hiện nhỏ hơn $$7$$"*;
- Biến cố $$K$$: *"Số chấm xuất hiện là bội của $$7$$"*.

**Lời giải:**
- Tập hợp các kết quả có thể là $$\{1, 2, 3, 4, 5, 6\}$$ ($$n = 6$$).
- Mọi số từ $$1$$ đến $$6$$ đều nhỏ hơn $$7$$, nên số kết quả thuận lợi cho $$M$$ là $$k_M = 6$$. Do đó $$M$$ là biến cố chắc chắn và $$P(M) = \dfrac{6}{6} = 1$$.
- Không có số nào trong tập $$\{1, 2, 3, 4, 5, 6\}$$ chia hết cho $$7$$, nên $$k_K = 0$$. Do đó $$K$$ là biến cố không thể và $$P(K) = \dfrac{0}{6} = 0$$.
</div>

## Ứng dụng

Việc liệt kê kết quả có thể và đếm kết quả thuận lợi là nền tảng cho rất nhiều hệ thống trong cuộc sống hiện đại:

- **Thiết kế trò chơi công bằng:** Người tạo trò chơi (vòng quay thưởng, bốc thăm trúng thưởng) phải chia các phần bằng nhau và tính đúng xác suất $$\dfrac{k}{n}$$ để cân đối giữa tỉ lệ trúng giải và ngân sách phần thưởng.
- **Bảo mật mật khẩu và mã PIN:** Một mã PIN $$4$$ chữ số (mỗi chữ số từ $$0$$ đến $$9$$) có $$10\,000$$ kết quả có thể. Nếu một người đoán ngẫu nhiên $$1$$ lần, xác suất đoán đúng chỉ là $$\dfrac{1}{10\,000} = 0{,}01\%$$, giải thích vì sao ngân hàng thường khóa thẻ sau $$3$$–$$5$$ lần nhập sai.
- **Kiểm tra chất lượng ngẫu nhiên:** Trong dây chuyền sản xuất, người ta đánh số lô hàng và bốc ngẫu nhiên một số sản phẩm (đồng khả năng) để kiểm tra lỗi thay vì phải đập bỏ hay thử toàn bộ lô hàng.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa chọn chữ cái từ THONGKE và tính xác suất nguyên âm]({{ site.baseurl }}/public/images/chapter35/ex_24_03_thongke_cards.svg)

Viết ngẫu nhiên một chữ cái trong từ `THONGKE` (gồm $$7$$ chữ cái khác nhau).
a) Liệt kê tất cả các kết quả có thể.
b) Tính xác suất của biến cố *"Chữ cái viết ra là nguyên âm"* (biết các nguyên âm tiếng Việt ở đây gồm $$\text{O}$$ và $$\text{E}$$).

<details markdown="1">
<summary>Đáp án</summary>

a) Tập các kết quả có thể: $$\{\text{T}, \text{H}, \text{O}, \text{N}, \text{G}, \text{K}, \text{E}\}$$ ($$n = 7$$ kết quả đồng khả năng).
b) Các kết quả thuận lợi (nguyên âm): $$\{\text{O}, \text{E}\}$$ ($$k = 2$$).
Xác suất: $$P = \dfrac{2}{7}$$.

</details>

### Bậc 2: Hiểu khái niệm

Trong hai phép thử sau, phép thử nào có các kết quả **đồng khả năng**, phép thử nào **không**? Vì sao?
a) Rút ngẫu nhiên $$1$$ lá bài từ một bộ thẻ gồm $$10$$ tấm bìa cùng chất liệu, kích thước, được ghi số từ $$1$$ đến $$10$$.
b) Tung một chiếc ghim bấm (đinh ghim giấy) lên mặt bàn và quan sát xem mũi nhọn hướng lên trên hay nằm ngang.

<details markdown="1">
<summary>Đáp án</summary>

- a) **Có tính đồng khả năng**, vì $$10$$ tấm bìa giống hệt nhau về chất liệu và kích thước nên mọi lá bài đều có cơ hội được rút như nhau.
- b) **Không đồng khả năng**, vì cấu tạo chiếc ghim bấm không đối xứng (một đầu có đế nặng, một đầu nhọn nhẹ), nên khả năng nằm ngang và hướng mũi lên trên không bằng nhau; không thể gán xác suất $$\dfrac{1}{2}$$.

</details>

### Bậc 3: Phân tích và Chứng minh

Gieo đồng thời một con xúc xắc cân đối $$6$$ mặt và một đồng xu cân đối (mặt Ngửa $$N$$, mặt Sấp $$S$$).
a) Hãy liệt kê đầy đủ tất cả các kết quả có thể dưới dạng cặp `(mặt đồng xu, số chấm xúc xắc)` và cho biết tổng số kết quả $$n$$.
b) Tính xác suất của biến cố $$E$$: *"Đồng xu ra mặt Ngửa và xúc xắc ra số chấm là số nguyên tố"*.

<details markdown="1">
<summary>Đáp án</summary>

a) Tập hợp các kết quả có thể ($$n = 2 \times 6 = 12$$ kết quả đồng khả năng):
$$\{(N, 1), (N, 2), (N, 3), (N, 4), (N, 5), (N, 6), (S, 1), (S, 2), (S, 3), (S, 4), (S, 5), (S, 6)\}.$$
b) Trong các số từ $$1$$ đến $$6$$, các số nguyên tố là $$\{2, 3, 5\}$$.
Do đó, các kết quả thuận lợi cho biến cố $$E$$ là:
$$\{(N, 2), (N, 3), (N, 5)\} \implies k = 3.$$
Xác suất của biến cố $$E$$:
$$P(E) = \dfrac{3}{12} = \dfrac{1}{4} = 0{,}25.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

Khi gieo đồng thời hai đồng xu giống nhau, An và Bình tranh luận về xác suất của biến cố *"Có một mặt Ngửa và một mặt Sấp"*:
- **An nói:** "Chỉ có $$3$$ tình huống xảy ra là: cả hai Ngửa, cả hai Sấp, hoặc một Ngửa một Sấp. Vậy xác suất là $$\dfrac{1}{3}$$."
- **Bình nói:** "Phải phân biệt đồng xu thứ nhất và đồng xu thứ hai, nên có $$4$$ kết quả đồng khả năng là $$NN, NS, SN, SS$$. Vậy xác suất là $$\dfrac{2}{4} = \dfrac{1}{2}$$."

Theo em, bạn nào đúng và chỗ sai trong lập luận của bạn còn lại là gì?

<details markdown="1">
<summary>Đáp án</summary>

**Bình đúng**, còn **An sai**.
Chỗ sai của An là đã gộp $$NS$$ và $$SN$$ làm một rồi coi $$3$$ tình huống đó là đồng khả năng. Thực tế, tình huống "một Ngửa một Sấp" xuất hiện bằng $$2$$ con đường ($$NS$$ hoặc $$SN$$) nên có khả năng xảy ra gấp đôi tình huống "cả hai Ngửa" ($$NN$$) hoặc "cả hai Sấp" ($$SS$$). Do đó chỉ mô hình $$4$$ kết quả $$\{NN, NS, SN, SS\}$$ của Bình mới đồng khả năng, cho xác suất đúng là $$\dfrac{1}{2}$$.

</details>

### Bậc 5: Khám phá mở rộng

Hãy tự thiết kế một vòng quay may mắn hình tròn chia thành $$12$$ hình quạt có diện tích bằng nhau, gồm $$3$$ mức kết quả: *Giải Đặc biệt*, *Giải Khuyến khích* và *Chúc bạn may mắn lần sau*. Hãy chọn số ô cho mỗi mức sao cho:
- Xác suất trúng *Giải Đặc biệt* nhỏ hơn xác suất trúng *Giải Khuyến khích*;
- Tổng xác suất trúng giải (Đặc biệt hoặc Khuyến khích) đúng bằng $$\dfrac{1}{3}$$.

Có bao nhiêu cách phân chia thỏa mãn yêu cầu trên?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Viết ngẫu nhiên một số tự nhiên có $$1$$ chữ số khác $$0$$. Liệt kê các kết quả thuận lợi cho biến cố *"Số viết ra là số nguyên tố"*.

<details markdown="1">
<summary>Đáp án</summary>

Tập các số có thể: $$\{1, 2, 3, 4, 5, 6, 7, 8, 9\}$$ ($$9$$ kết quả).
Các kết quả thuận lợi (số nguyên tố): $$\{2, 3, 5, 7\}$$ ($$4$$ kết quả). Xác suất là $$\dfrac{4}{9}$$.

</details>

**Bài tập 2 (Thông hiểu).** Một vòng quay chia thành $$8$$ hình quạt bằng nhau ghi các số $$1, 2, 3, 4, 5, 6, 7, 8$$. Quay vòng quay một lần. Tính xác suất để kim chỉ vào ô ghi số chẵn lớn hơn $$3$$.

<details markdown="1">
<summary>Đáp án</summary>

Các kết quả thuận lợi (chẵn và $$> 3$$): $$\{4, 6, 8\}$$ gồm $$3$$ kết quả.
Xác suất: $$P = \dfrac{3}{8} = 0{,}375$$.

</details>

**Bài tập 3 (Vận dụng).** Chọn ngẫu nhiên một bạn trong danh sách lớp 8A gồm $$18$$ bạn nam và $$22$$ bạn nữ để làm trực nhật. Tính xác suất để bạn được chọn là nữ.

<details markdown="1">
<summary>Đáp án</summary>

Tổng số học sinh: $$n = 18 + 22 = 40$$. Số kết quả thuận lợi (nữ): $$k = 22$$.
Xác suất: $$P = \dfrac{22}{40} = \dfrac{11}{20} = 0{,}55$$ ($$55\%$$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Khi các kết quả của phép thử **đồng khả năng**, xác suất của biến cố $$E$$ là $$P(E) = \dfrac{k}{n}$$ với $$k$$ là số kết quả thuận lợi và $$n$$ là tổng số kết quả có thể.
- Luôn có $$0 \le P(E) \le 1$$; biến cố không thể có $$P = 0$$, biến cố chắc chắn có $$P = 1$$.
- Đếm thật cẩn thận để không sót và không trùng kết quả (lưu ý: số $$1$$ không phải số nguyên tố cũng không phải hợp số, và cặp $$(A, B)$$ khác $$(B, A)$$ khi có $$2$$ vật phân biệt).

</div>
