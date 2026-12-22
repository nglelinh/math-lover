---
layout: post
title: "Xác suất của biến cố"
chapter: '26'
order: 5
lang: vi
categories:
- chapter26
lesson_type: required
excerpt: "Khái niệm khả năng đồng khả năng, cách tính xác suất lí thuyết của biến cố trong trò chơi tung đồng xu, gieo xúc xắc, rút thẻ."
---

Ở lớp 6, để ước lượng khả năng xuất hiện mặt Ngửa của một đồng xu, ta phải tung thử thật nhiều lần rồi lập tỉ số giữa số lần xuất hiện với tổng số lần tung (gọi là *xác suất thực nghiệm*). Nhưng khi đồng xu cân đối hoặc các tấm thẻ giống hệt nhau (**đồng khả năng**), ta có thể **tính ngay xác suất chính xác** bằng phép đếm mà không cần tung thử một lần nào!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết khi nào các kết quả của một phép thử là **đồng khả năng** (cùng khả năng xảy ra);
- tính **xác suất của biến cố** theo công thức đếm số kết quả thuận lợi chia cho tổng số kết quả có thể;
- nắm vững các tính chất $$0 \le P(A) \le 1$$, xác suất của biến cố chắc chắn ($$= 1$$), biến cố không thể ($$= 0$$) và mối liên hệ với xác suất thực nghiệm.

</div>

## Bài toán mở đầu

Vào năm 1654, một quý tộc người Pháp mê trò chơi xúc xắc tên là **Chevalier de Méré** viết thư hỏi nhà toán học thiên tài **Blaise Pascal** một bài toán hóc búa về cách chia tiền thưởng công bằng khi trò chơi tung đồng xu hoặc gieo xúc xắc bị dừng giữa chừng. Pascal đã trao đổi thư từ với nhà toán học **Pierre de Fermat** để giải quyết câu hỏi này.

Từ những bức thư lịch sử năm 1654 ấy, **Lí thuyết xác suất** chính thức ra đời! Ý tưởng đột phá của Pascal và Fermat là: thay vì đoán mò hay tung thử hàng nghìn lần, hãy liệt kê tất cả các trường hợp *công bằng như nhau* có thể xảy ra, rồi đếm xem có bao nhiêu trường hợp mang lại chiến thắng.

**Câu hỏi:** Nếu một chiếc túi đựng $$5$$ viên bi xanh và $$3$$ viên bi đỏ có cùng kích thước, khối lượng, làm thế nào để ta đo lường chính xác bằng một con số xem khả năng lấy được bi xanh cao hơn bi đỏ bao nhiêu?

## Trực giác và Khám phá

Hãy nghĩ về tính **đối xứng** của một con xúc xắc cân đối $$6$$ mặt: vì $$6$$ mặt hoàn toàn như nhau về hình dáng, trọng lượng và chất liệu, con xúc xắc không có lí do gì để "ưu tiên" mặt nào hơn mặt nào. Nói cách khác, khi gieo xuống, cả $$6$$ mặt $$\{1; 2; 3; 4; 5; 6\}$$ đều có **khả năng xuất hiện như nhau** — toán học gọi đó là các kết quả **đồng khả năng**.

Khi mọi kết quả đều đồng khả năng, mỗi kết quả đơn lẻ chiếm một phần công bằng là $$\dfrac{1}{6}$$. Nếu một biến cố $$A$$ (chẳng hạn *"ra số chẵn"*) gồm $$3$$ kết quả thuận lợi $$\{2; 4; 6\}$$, thì khả năng xảy ra của $$A$$ chính bằng $$3$$ phần trên tổng số $$6$$ phần, tức là:
$$\dfrac{3}{6} = \dfrac{1}{2} = 0{,}5 \text{ (hay } 50\%\text{)}.$$

Nhưng điều gì xảy ra nếu con xúc xắc bị mài lệch hoặc nhét chì ở mặt $$1$$ chấm? Khi đó các mặt không còn đồng khả năng nữa, và ta **không thể** áp dụng công thức chia đều $$\dfrac{k}{n}$$ một cách máy móc! Việc kiểm tra điều kiện *đồng khả năng* luôn là bước đầu tiên trước khi đặt bút tính xác suất.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Xác suất trong mô hình đồng khả năng).** Nếu một phép thử có $$n$$ kết quả có thể **cùng khả năng xảy ra** (đồng khả năng) và có $$k$$ kết quả thuận lợi cho biến cố $$A$$, thì **xác suất** của biến cố $$A$$, kí hiệu là $$P(A)$$, được tính bằng công thức:

$$P(A) = \dfrac{k}{n} = \dfrac{\text{Số kết quả thuận lợi cho } A}{\text{Tổng số kết quả có thể}}.$$
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Khoảng giá trị và hai biến cố đặc biệt).** Với mọi biến cố $$A$$ của phép thử:
1. Vì $$0 \le k \le n$$ (với $$n > 0$$), ta luôn có:
   $$0 \le P(A) \le 1.$$
2. Nếu $$A$$ là **biến cố không thể** ($$k = 0$$) thì $$P(A) = 0$$.
3. Nếu $$A$$ là **biến cố chắc chắn** ($$k = n$$) thì $$P(A) = \dfrac{n}{n} = 1$$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Liên hệ giữa xác suất lí thuyết và xác suất thực nghiệm.** Khi bạn tung một đồng xu cân đối chỉ $$10$$ lần, có thể bạn gặp $$7$$ lần Ngửa ($$0{,}7$$), chưa giống hẳn xác suất lí thuyết $$0{,}5$$. Nhưng nếu bạn kiên trì tung $$1\,000$$ hay $$10\,000$$ lần, tỉ số thực nghiệm $$\dfrac{\text{số lần Ngửa}}{\text{tổng số lần tung}}$$ sẽ tiến rất sát đến $$0{,}5$$. Xác suất lí thuyết chính là giá trị mà xác suất thực nghiệm hội tụ về khi số lần thử rất lớn.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Áp dụng công thức $$\dfrac{k}{n}$$ khi các kết quả KHÔNG đồng khả năng:** Ví dụ, khi tung một chiếc nắp chai nhựa, nó có thể rơi ở tư thế ngửa, sấp hoặc dựng nghiêng. Ba kết quả này không có khả năng như nhau do hình dạng chiếc nắp không đối xứng, nên xác suất ra mặt ngửa *không* phải là $$\dfrac{1}{3}$$.
- **Đếm thiếu khi gieo $$2$$ vật:** Khi gieo $$2$$ đồng xu, tập kết quả đồng khả năng gồm **$$4$$** trường hợp $$\{SS; SN; NS; NN\}$$, chứ không phải $$3$$ trường hợp $$\{2\text{ Sấp}; 2\text{ Ngửa}; 1\text{ Sấp } 1\text{ Ngửa}\}$$!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Gieo một con xúc xắc cân đối).** Gieo ngẫu nhiên một con xúc xắc cân đối $$6$$ mặt. Tính xác suất của các biến cố:
a) $$A$$: *"Mặt xuất hiện có số chấm là số nguyên tố"*;
b) $$B$$: *"Mặt xuất hiện có số chấm lớn hơn $$4$$"*.

**Lời giải.**
Tập hợp tất cả kết quả có thể là $$\Omega = \{1; 2; 3; 4; 5; 6\}$$, gồm $$n = 6$$ kết quả đồng khả năng.
a) Các kết quả thuận lợi cho $$A$$ (số nguyên tố) là $$\{2; 3; 5\}$$, gồm $$k_A = 3$$ kết quả.
Vậy $$P(A) = \dfrac{3}{6} = \dfrac{1}{2} = 0{,}5$$.

b) Các kết quả thuận lợi cho $$B$$ (lớn hơn $$4$$) là $$\{5; 6\}$$, gồm $$k_B = 2$$ kết quả.
Vậy $$P(B) = \dfrac{2}{6} = \dfrac{1}{3}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Rút thẻ từ hộp).** Một hộp chứa $$15$$ tấm thẻ giống hệt nhau được đánh số từ $$1$$ đến $$15$$. Rút ngẫu nhiên $$1$$ thẻ từ hộp. Tính xác suất của biến cố $$C$$: *"Số ghi trên thẻ là số chia hết cho $$4$$ hoặc $$5$$"*.

**Lời giải.**
Vì các tấm thẻ giống hệt nhau nên $$n = 15$$ kết quả là đồng khả năng.
Các số từ $$1$$ đến $$15$$:
- Chia hết cho $$4$$: $$4, 8, 12$$.
- Chia hết cho $$5$$: $$5, 10, 15$$.
(Không có số nào trong khoảng $$1..15$$ chia hết cho cả $$4$$ và $$5$$ để bị đếm trùng.)
Vậy tập kết quả thuận lợi cho $$C$$ là $$\{4; 5; 8; 10; 12; 15\}$$, gồm $$k = 6$$ kết quả.
Xác suất của biến cố $$C$$:
$$P(C) = \dfrac{6}{15} = \dfrac{2}{5} = 0{,}4.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tung hai đồng xu cân đối).** Tung đồng thời $$2$$ đồng xu cân đối, đồng chất. Tính xác suất của biến cố $$D$$: *"Hai đồng xu xuất hiện khác mặt nhau (một Sấp, một Ngửa)"*.

**Lời giải.**
Liệt kê đầy đủ $$n = 4$$ kết quả đồng khả năng của phép thử:
$$\Omega = \{SS;\ SN;\ NS;\ NN\}.$$
Các kết quả thuận lợi cho biến cố $$D$$ là $$\{SN;\ NS\}$$, gồm $$k = 2$$ kết quả.
Vậy xác suất của biến cố $$D$$ là:
$$P(D) = \dfrac{2}{4} = \dfrac{1}{2} = 0{,}5.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm số lượng khi biết xác suất).** Một túi kín đựng $$6$$ viên bi trắng và một số viên bi đen có cùng kích thước, khối lượng. Lấy ngẫu nhiên $$1$$ viên bi, biết xác suất lấy được viên bi trắng là $$\dfrac{3}{5}$$. Hỏi trong túi có bao nhiêu viên bi đen?

**Lời giải.**
Gọi tổng số viên bi trong túi là $$n$$ ($$n > 6$$). Vì các viên bi có cùng kích thước, khối lượng nên các kết quả là đồng khả năng.
Theo công thức xác suất:
$$P(\text{bi trắng}) = \dfrac{6}{n} = \dfrac{3}{5}.$$
Suy ra $$n = \dfrac{6 \cdot 5}{3} = 10$$ (viên bi).
Vậy số viên bi đen trong túi là: $$10 - 6 = 4$$ (viên).
</div>

## Ứng dụng

Công thức xác suất đồng khả năng là nền tảng của nhiều ứng dụng thực tế:
- **Trò chơi và bốc thăm công bằng:** Trong các giải đấu thể thao (như bốc thăm chia bảng bóng đá) hay quay số trúng thưởng, ban tổ chức dùng các quả bóng có kích thước và khối lượng hệt nhau để đảm bảo mọi đội, mọi người chơi đều có xác suất đồng đều.
- **Di truyền học (Sinh học):** Khi lai hai cơ thể dị hợp tử (ví dụ $$Aa \times Aa$$), xác suất đời con mang kiểu gen $$AA, Aa, aa$$ được tính hệt như mô hình tung $$2$$ đồng xu cân đối ($$P(AA) = \dfrac{1}{4}$$, $$P(Aa) = \dfrac{2}{4} = \dfrac{1}{2}$$, $$P(aa) = \dfrac{1}{4}$$).
- **Bảo mật và mã hóa:** Khi bạn đặt mật khẩu PIN gồm $$4$$ chữ số từ `0000` đến `9999`, có $$10\,000$$ khả năng đồng đều nhau, nên xác suất một người đoán ngẫu nhiên trúng ngay lần đầu chỉ là $$\dfrac{1}{10\,000} = 0{,}0001$$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa tính xác suất rút thẻ chia hết cho 3 từ 1 đến 20]({{ site.baseurl }}/public/images/chapter26/ex_15_05_prob_cards20.svg)

**Bài 1.** Viết các số tự nhiên từ $$1$$ đến $$20$$ lên $$20$$ tấm thẻ giống nhau. Rút ngẫu nhiên $$1$$ thẻ. Tính xác suất của biến cố *"Số ghi trên thẻ là số chia hết cho $$3$$"*.

<details markdown="1">
<summary>Đáp án</summary>

Có $$n = 20$$ kết quả đồng khả năng.
Các số từ $$1$$ đến $$20$$ chia hết cho $$3$$ là $$\{3; 6; 9; 12; 15; 18\}$$, gồm $$k = 6$$ số.
Xác suất cần tìm: $$P = \dfrac{6}{20} = \dfrac{3}{10} = 0{,}3$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Một hộp có $$4$$ quả bóng xanh, $$4$$ quả bóng đỏ và $$2$$ quả bóng vàng có cùng kích thước, khối lượng. Chọn ngẫu nhiên $$1$$ quả bóng.
a) Các biến cố *"Lấy được bóng xanh"*, *"Lấy được bóng đỏ"*, *"Lấy được bóng vàng"* có đồng khả năng không?
b) Tính xác suất của biến cố *"Lấy được bóng vàng"*.

<details markdown="1">
<summary>Đáp án</summary>

a) **Không đồng khả năng.** Tuy từng quả bóng riêng lẻ có cơ hội được chọn như nhau, nhưng số lượng bóng vàng ($$2$$ quả) ít hơn bóng xanh ($$4$$ quả) và bóng đỏ ($$4$$ quả), nên biến cố *"Lấy được bóng vàng"* có xác suất thấp hơn.

b) Tổng số bóng là $$n = 4 + 4 + 2 = 10$$. Số bóng vàng là $$k = 2$$.
Xác suất lấy được bóng vàng: $$P = \dfrac{2}{10} = \dfrac{1}{5} = 0{,}2$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Gieo đồng thời $$2$$ con xúc xắc cân đối $$6$$ mặt (một con màu trắng, một con màu đỏ) và tính tổng số chấm trên hai mặt xuất hiện.
a) Tổng cộng có bao nhiêu kết quả có thể xảy ra? Các kết quả dạng cặp $$(a, b)$$ này có đồng khả năng không?
b) Tính xác suất của biến cố $$M$$: *"Tổng số chấm bằng $$7$$"* và biến cố $$N$$: *"Tổng số chấm bằng $$2$$"*. So sánh khả năng xảy ra của hai biến cố này.

<details markdown="1">
<summary>Đáp án</summary>

a) Mỗi con xúc xắc có $$6$$ mặt nên tổng số cặp $$(a, b)$$ có thể tạo thành là $$n = 6 \cdot 6 = 36$$ kết quả, và tất cả $$36$$ cặp này đều **đồng khả năng**.

b)
- Các cặp có tổng bằng $$7$$ gồm $$(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)$$: có $$k_M = 6$$ kết quả.
  Vậy $$P(M) = \dfrac{6}{36} = \dfrac{1}{6}$$.
- Chỉ có duy nhất một cặp có tổng bằng $$2$$ là $$(1,1)$$: $$k_N = 1$$ kết quả.
  Vậy $$P(N) = \dfrac{1}{36}$$.

Nhận xét: Xác suất ra tổng $$7$$ cao gấp $$6$$ lần xác suất ra tổng $$2$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** Một chiếc vòng quay may mắn có hình tròn được chia thành $$3$$ hình quạt: phần thưởng A có góc ở tâm $$180^\circ$$, phần thưởng B có góc ở tâm $$120^\circ$$, phần thưởng C có góc ở tâm $$60^\circ$$. Bạn Hùng tính: *"Có $$3$$ phần thưởng nên xác suất trúng phần thưởng A là $$\dfrac{1}{3}$$"*. Bạn Hùng tính đúng hay sai? Nếu sai, hãy tính lại xác suất đúng cho từng phần thưởng.

<details markdown="1">
<summary>Đáp án</summary>

**Bạn Hùng tính sai**, vì $$3$$ ô phần thưởng có diện tích (góc ở tâm) không bằng nhau nên $$3$$ kết quả này **không đồng khả năng**.
Xác suất trúng từng phần thưởng tỉ lệ thuận với góc ở tâm của ô đó trên $$360^\circ$$:
- $$P(A) = \dfrac{180^\circ}{360^\circ} = \dfrac{1}{2} = 0{,}5$$.
- $$P(B) = \dfrac{120^\circ}{360^\circ} = \dfrac{1}{3}$$.
- $$P(C) = \dfrac{60^\circ}{360^\circ} = \dfrac{1}{6}$$.
(Kiểm tra: $$\dfrac{1}{2} + \dfrac{1}{3} + \dfrac{1}{6} = 1$$.)

</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Hãy thực hiện một thí nghiệm nhỏ tại nhà: tung đồng thời $$2$$ đồng xu giống nhau (hoặc $$2$$ nắp chai có dán nhãn phân biệt) $$40$$ lần và ghi lại số lần xuất hiện: $$2$$ Sấp, $$2$$ Ngửa, và $$1$$ Sấp $$1$$ Ngửa. Tính xác suất thực nghiệm của biến cố *"Xuất hiện $$1$$ Sấp $$1$$ Ngửa"* sau $$40$$ lần tung và so sánh với xác suất lí thuyết $$0{,}5$$ mà ta đã tính ở Ví dụ 3.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Một hộp có $$10$$ tấm thẻ giống nhau đánh số từ $$1$$ đến $$10$$. Rút ngẫu nhiên $$1$$ thẻ. Tính xác suất của biến cố *"Rút được thẻ ghi số $$7$$"*.

<details markdown="1">
<summary>Đáp án</summary>

Có $$n = 10$$ kết quả đồng khả năng và $$k = 1$$ kết quả thuận lợi (số $$7$$), nên $$P = \dfrac{1}{10} = 0{,}1$$.

</details>

**Bài tập 2 (Thông hiểu).** Chọn ngẫu nhiên một số tự nhiên trong tập $$\{10, 11, 12, \ldots, 19\}$$. Tính xác suất để số được chọn chia hết cho $$3$$.

<details markdown="1">
<summary>Đáp án</summary>

Từ $$10$$ đến $$19$$ có $$n = 10$$ số. Các số chia hết cho $$3$$ là $$\{12, 15, 18\}$$ gồm $$k = 3$$ số.
Xác suất cần tìm: $$P = \dfrac{3}{10} = 0{,}3$$.

</details>

**Bài tập 3 (Vận dụng).** Một túi đựng $$5$$ viên bi xanh, $$3$$ viên bi đỏ và $$2$$ viên bi vàng có cùng kích thước và khối lượng. Lấy ngẫu nhiên $$1$$ viên bi. Tính xác suất của biến cố *"Viên bi lấy ra không phải màu vàng"*.

<details markdown="1">
<summary>Đáp án</summary>

Tổng số viên bi: $$n = 5 + 3 + 2 = 10$$ viên.
Số viên bi không phải màu vàng (gồm xanh và đỏ): $$k = 5 + 3 = 8$$ viên.
Xác suất: $$P = \dfrac{8}{10} = \dfrac{4}{5} = 0{,}8$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Khi phép thử có $$n$$ kết quả **đồng khả năng** và $$k$$ kết quả thuận lợi cho biến cố $$A$$, thì $$P(A) = \dfrac{k}{n}$$.
- Với mọi biến cố $$A$$: $$0 \le P(A) \le 1$$; $$P(\text{biến cố không thể}) = 0$$; $$P(\text{biến cố chắc chắn}) = 1$$.
- Luôn kiểm tra điều kiện **đồng khả năng** trước khi áp dụng công thức đếm $$\dfrac{k}{n}$$.
</div>
