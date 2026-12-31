---
layout: post
title: "Tập hợp và số tự nhiên"
chapter: '12'
order: 1
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Cách mô tả tập hợp, tập hợp số tự nhiên, hệ thập phân và số La Mã."
---

Trên bàn học của bạn có chiếc bút mực, quyển vở, thước kẻ và compa. Nếu gom cả bốn món đồ đó lại thành một nhóm gọi là $$A$$, ta nói $$A$$ là một **tập hợp**, còn từng món đồ là một **phần tử** của $$A$$. Toán học dùng đúng ý tưởng "gom nhóm" đơn giản này làm nền tảng cho mọi con số và hình vẽ.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết tập hợp, phần tử thuộc ($$\in$$) hay không thuộc ($$\notin$$) tập hợp;
- viết một tập hợp bằng cách liệt kê phần tử hoặc chỉ ra tính chất đặc trưng;
- biểu diễn, so sánh số tự nhiên trên tia số, đọc viết số trong hệ thập phân và số La Mã đến $$30$$.

</div>

## Bài toán mở đầu

Vào cuối thế kỉ XIX, nhà toán học Georg Cantor đã mở đường cho lí thuyết tập hợp khi ông tìm cách sắp xếp các đối tượng toán học rời rạc vào chung một "chiếc hộp tư duy". Hãy tưởng tượng bạn được giao quản lí góc sách Toán của lớp 6A. Trên giá sách hiện có $$5$$ cuốn sách đánh số chương bằng chữ số La Mã từ $$\mathrm{I}$$ đến $$\mathrm{V}$$, một bộ thước kẻ và $$12$$ cuốn vở ô li. Để lập danh mục cho bạn bè dễ mượn, bạn cần phân loại rõ món nào thuộc nhóm "Sách tham khảo", món nào thuộc nhóm "Dụng cụ học tập", đồng thời ghi mã số và số trang của từng cuốn một cách chính xác.

**Câu hỏi:** Làm thế nào để mô tả gọn gàng một nhóm đối tượng mà không bị nhầm lẫn hay lặp lại, và làm sao quy ước cách ghi số sao cho từ một vài chữ số cơ bản ta viết được mọi số lượng lớn tuỳ ý?

## Trực giác và Khám phá

Hãy hình dung một tập hợp giống như một chiếc giỏ có dán nhãn tên, chẳng hạn nhãn $$A$$. Mọi vật nằm bên trong chiếc giỏ đó là **phần tử** của $$A$$. Hai chiếc giỏ được xem là giống hệt nhau nếu chúng chứa đúng những món đồ như nhau — không quan trọng bạn xếp món nào vào trước, món nào vào sau, và cũng không cần bỏ hai chiếc bút giống hệt nhau cùng một mã vào giỏ để tính hai lần.

Để nói cho người khác biết trong giỏ có gì, bạn có hai cách rất tự nhiên:

- **Mở giỏ ra và đọc tên từng món:** gọi là *liệt kê các phần tử*. Cách này nhanh gọn khi giỏ chỉ có vài món.
- **Đọc quy tắc chọn đồ bỏ vào giỏ:** gọi là *chỉ ra tính chất đặc trưng*. Chẳng hạn, thay vì đọc từng số tự nhiên nhỏ hơn $$1000$$, ta chỉ cần nói "các số tự nhiên nhỏ hơn $$1000$$".

Với các con số dùng để đếm đồ vật, loài người bắt đầu từ $$1, 2, 3, \ldots$$ rồi bổ sung thêm số $$0$$ để chỉ trạng thái "không có gì" trong giỏ. Khi xếp các số này cách đều nhau trên một tia thẳng hướng từ trái sang phải, ta thu được **tia số**: số đứng bên trái luôn nhỏ hơn số đứng bên phải.

Tại sao ta chỉ dùng đúng $$10$$ chữ số $$0, 1, 2, \ldots, 9$$ mà viết được hàng tỉ số khác nhau? Bí quyết nằm ở **hệ thập phân** (hệ cơ số $$10$$): giá trị của một chữ số không chỉ phụ thuộc vào bản thân nó mà còn phụ thuộc vào **vị trí** (hàng) mà nó đứng. Cứ đủ $$10$$ đơn vị ở một hàng thì gộp thành $$1$$ đơn vị ở hàng liền trước bên trái. Trong khi đó, người La Mã cổ đại lại dùng các kí hiệu cộng – trừ giá trị ($$\mathrm{I}, \mathrm{V}, \mathrm{X}$$), rất đẹp trên mặt đồng hồ và mục lục nhưng bất tiện hơn khi nhân chia các số lớn.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tập hợp và kí hiệu).** Một *tập hợp* (gọi tắt là *tập*) bao gồm những đối tượng nhất định; mỗi đối tượng đó là một *phần tử* của tập hợp. Người ta thường đặt tên tập hợp bằng các chữ cái in hoa $$A, B, C, \ldots$$

- $$x \in A$$: phần tử $$x$$ *thuộc* tập hợp $$A$$.
- $$y \notin A$$: phần tử $$y$$ *không thuộc* tập hợp $$A$$.

Có hai cách thường dùng để mô tả một tập hợp:

1. **Liệt kê các phần tử** của tập hợp bên trong cặp dấu ngoặc nhọn $$\{ \dots \}$$, cách nhau bởi dấu chấm phẩy `;` (hoặc dấu phẩy `,`). Mỗi phần tử chỉ viết một lần, thứ tự viết tuỳ ý.
2. **Chỉ ra tính chất đặc trưng** cho các phần tử của tập hợp dưới dạng $$\{x \mid x \text{ thoả mãn tính chất } \dots\}$$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Tập hợp số tự nhiên và thứ tự).**

- Tập hợp các **số tự nhiên**, kí hiệu là $$\mathbb{N} = \{0; 1; 2; 3; \ldots\}$$.
- Tập hợp các **số tự nhiên khác $$0$$**, kí hiệu là $$\mathbb{N}^* = \{1; 2; 3; \ldots\}$$.

Trên tia số nằm ngang gốc $$0$$ hướng sang phải, nếu điểm $$a$$ nằm bên trái điểm $$b$$ thì $$a < b$$ (hay $$b > a$$). Mỗi số tự nhiên $$a$$ có đúng một **số liền sau** là $$a + 1$$; mỗi số tự nhiên $$a \ge 1$$ có đúng một **số liền trước** là $$a - 1$$.
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc (Hệ thập phân và số La Mã).**

1. **Hệ thập phân:** Dùng mười chữ số $$0, 1, 2, 3, 4, 5, 6, 7, 8, 9$$. Cứ $$10$$ đơn vị ở một hàng làm thành $$1$$ đơn vị ở hàng liền trước. Số có ba chữ số $$\overline{abc}$$ biểu diễn:
   $$\overline{abc} = a \cdot 100 + b \cdot 10 + c \qquad (a \ne 0).$$
2. **Số La Mã đến $$30$$:** Dùng ba chữ số cơ bản $$\mathrm{I} = 1$$, $$\mathrm{V} = 5$$, $$\mathrm{X} = 10$$ cùng hai cụm trừ $$\mathrm{IV} = 4$$, $$\mathrm{IX} = 9$$. Ghép theo thứ tự giá trị giảm dần từ trái sang phải rồi cộng lại; mỗi chữ số $$\mathrm{I}$$ hoặc $$\mathrm{X}$$ viết liên tiếp không quá $$3$$ lần.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp.**
- Nhầm lẫn giữa $$\mathbb{N}$$ và $$\mathbb{N}^*$$: số $$0 \in \mathbb{N}$$ nhưng $$0 \notin \mathbb{N}^*$$.
- Viết lặp phần tử khi liệt kê tập hợp chữ cái, hoặc viết thiếu dấu gạch ngang trên đầu khi biểu diễn số có chữ $$\overline{ab}$$ (nếu viết $$ab$$ không có gạch ngang, toán học hiểu là phép nhân $$a \cdot b$$).
- Viết sai số La Mã kiểu $$19$$ thành $$\mathrm{IXX}$$ (sai; đúng phải tách hàng chục và hàng đơn vị: $$10 + 9 = \mathrm{X} + \mathrm{IX} = \mathrm{XIX}$$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Hai cách viết tập hợp).** Cho tập hợp $$M$$ gồm các số tự nhiên $$x$$ thoả mãn $$3 \le x < 9$$. Hãy viết $$M$$ bằng hai cách và điền kí hiệu $$\in$$ hoặc $$\notin$$ thích hợp cho các số $$3, 5, 9, 0$$.

**Lời giải.**

- **Cách 1 (liệt kê phần tử):** Vì $$x$$ là số tự nhiên từ $$3$$ đến nhỏ hơn $$9$$, ta có $$M = \{3; 4; 5; 6; 7; 8\}$$.
- **Cách 2 (tính chất đặc trưng):** $$M = \{x \in \mathbb{N} \mid 3 \le x < 9\}$$.
- **Kiểm tra phần tử:** $$3 \in M$$, $$5 \in M$$, $$9 \notin M$$ (vì $$9$$ không nhỏ hơn $$9$$), $$0 \notin M$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Cấu tạo số trong hệ thập phân).** Biểu diễn số $$2\,045$$ theo tổng giá trị các hàng và xác định chữ số hàng nghìn, hàng trăm, hàng chục, hàng đơn vị.

**Lời giải.**

$$2\,045 = 2 \cdot 1\,000 + 0 \cdot 100 + 4 \cdot 10 + 5.$$

Chữ số $$2$$ ở hàng nghìn có giá trị $$2\,000$$; chữ số $$0$$ ở hàng trăm có giá trị $$0$$; chữ số $$4$$ ở hàng chục có giá trị $$40$$; chữ số $$5$$ ở hàng đơn vị có giá trị $$5$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đọc và viết số La Mã).** Đọc các số La Mã $$\mathrm{XIV}$$, $$\mathrm{XIX}$$, $$\mathrm{XXVII}$$ và viết các số $$16, 24, 29$$ bằng số La Mã.

**Lời giải.**

- $$\mathrm{XIV} = 10 + 4 = 14$$ (vì $$\mathrm{IV} = 5 - 1 = 4$$).
- $$\mathrm{XIX} = 10 + 9 = 19$$ (vì $$\mathrm{IX} = 10 - 1 = 9$$).
- $$\mathrm{XXVII} = 10 + 10 + 5 + 1 + 1 = 27$$.
- $$16 = 10 + 6 = \mathrm{XVI}$$; $$\quad 24 = 20 + 4 = \mathrm{XXIV}$$; $$\quad 29 = 20 + 9 = \mathrm{XXIX}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Bài toán cấu tạo số).** Tìm số tự nhiên có hai chữ số $$\overline{ab}$$, biết rằng tổng của số đó với số viết theo thứ tự ngược lại bằng $$132$$ và chữ số hàng chục lớn hơn chữ số hàng đơn vị là $$4$$.

**Lời giải.**

Ta có $$\overline{ab} = 10a + b$$ và $$\overline{ba} = 10b + a$$ (với $$1 \le a \le 9$$, $$1 \le b \le 9$$). Theo đề bài:

$$\overline{ab} + \overline{ba} = (10a + b) + (10b + a) = 11a + 11b = 11(a + b) = 132.$$

Suy ra $$a + b = 132 : 11 = 12$$. Mặt khác, $$a - b = 4$$.

Do đó $$a = (12 + 4) : 2 = 8$$ và $$b = 12 - 8 = 4$$. Số cần tìm là $$84$$ (kiểm tra: $$84 + 48 = 132$$ và $$8 - 4 = 4$$).
</div>

## Ứng dụng

- **Tin học và lập trình:** Trong các ngôn ngữ lập trình như Python, kiểu dữ liệu `set` mô phỏng chính xác khái niệm tập hợp toán học — tự động loại bỏ các phần tử trùng lặp và cho phép kiểm tra cực nhanh một phần tử có nằm trong tập (`x in A`) hay không.
- **Hệ đếm trong máy tính:** Con người quen dùng hệ thập phân (cơ số $$10$$), còn máy tính lại dùng hệ nhị phân (cơ số $$2$$, chỉ gồm chữ số $$0$$ và $$1$$) theo đúng nguyên lí giá trị theo vị trí.
- **Đời sống hằng ngày:** Số La Mã vẫn xuất hiện trên mặt đồng hồ cổ điển, số thứ tự thế kỉ (thế kỉ $$\mathrm{XXI}$$), các kì đại hội thể thao hay tên các chương mục trong sách giáo khoa.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa liệt kê tập hợp trên trục số và đọc số La Mã]({{ site.baseurl }}/public/images/chapter12/ex_01_01_sets_roman.svg)

Viết tập hợp $$C = \{x \in \mathbb{N} \mid 12 < x \le 17\}$$ bằng cách liệt kê phần tử, đồng thời đọc các số La Mã $$\mathrm{XIII}$$ và $$\mathrm{XXIV}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$C = \{13; 14; 15; 16; 17\}$$. Số La Mã $$\mathrm{XIII} = 13$$ và $$\mathrm{XXIV} = 24$$.

</details>

### Bậc 2: Hiểu khái niệm

Cho bảng phân loại một số đối tượng vào các tập hợp dưới đây. Hãy điền kí hiệu $$\in$$ hoặc $$\notin$$ thích hợp vào chỗ chấm:

| Đối tượng | Tập hợp $$X$$ | Quan hệ |
|---|---|---|
| $$0$$ | $$\mathbb{N}^*$$ | $$0 \dots \mathbb{N}^*$$ |
| $$0$$ | $$\mathbb{N}$$ | $$0 \dots \mathbb{N}$$ |
| $$15$$ | $$\{x \in \mathbb{N} \mid x \text{ là số chẵn}\}$$ | $$15 \dots X$$ |
| $$2\,026$$ | $$\{x \in \mathbb{N} \mid x > 2\,000\}$$ | $$2\,026 \dots X$$ |

<details markdown="1">
<summary>Đáp án</summary>

Theo thứ tự từ trên xuống dưới: $$0 \notin \mathbb{N}^*$$; $$0 \in \mathbb{N}$$; $$15 \notin \{x \in \mathbb{N} \mid x \text{ là số chẵn}\}$$; $$2\,026 \in \{x \in \mathbb{N} \mid x > 2\,000\}$$.

</details>

### Bậc 3: Phân tích và Chứng minh

Giải thích vì sao tổng của một số tự nhiên có hai chữ số $$\overline{ab}$$ và số viết ngược lại $$\overline{ba}$$ luôn chia hết cho $$11$$.

<details markdown="1">
<summary>Đáp án</summary>

Ta viết $$\overline{ab} + \overline{ba} = (10a + b) + (10b + a) = 11a + 11b = 11(a + b)$$. Vì $$a + b$$ là số tự nhiên nên tích $$11(a + b)$$ luôn chia hết cho $$11$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Bạn Minh nói: "Tập hợp $$A = \{1; 2; 3\}$$ và tập hợp $$B = \{3; 1; 2; 1\}$$ là hai tập hợp khác nhau vì thứ tự phần tử khác nhau và $$B$$ có tới $$4$$ số." Nhận xét của bạn Minh đúng hay sai? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Nhận xét của bạn Minh **sai**. Trong tập hợp, thứ tự liệt kê không làm thay đổi tập hợp và mỗi phần tử chỉ được tính một lần (viết lặp số $$1$$ không tạo ra phần tử mới). Cả $$A$$ và $$B$$ đều gồm đúng ba phần tử là $$1, 2, 3$$, nên $$A = B$$.

</details>

### Bậc 5: Khám phá mở rộng

Nếu mỗi chữ số trong hệ thập phân đều có giá trị phụ thuộc vào luỹ thừa của $$10$$, vậy trong hệ nhị phân (chỉ dùng hai chữ số $$0$$ và $$1$$, cứ $$2$$ đơn vị ở một hàng làm thành $$1$$ đơn vị ở hàng liền trước), số $$1011_2$$ sẽ ứng với số tự nhiên nào trong hệ thập phân?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Viết tập hợp $$A$$ các chữ cái xuất hiện trong từ `"TOAN HOC"`.

<details markdown="1">
<summary>Đáp án</summary>

Mỗi phần tử chỉ liệt kê một lần: $$A = \{\mathrm{T}; \mathrm{O}; \mathrm{A}; \mathrm{N}; \mathrm{H}; \mathrm{C}\}$$.

</details>

**Bài tập 2 (Thông hiểu).** Viết tập hợp $$B = \{x \in \mathbb{N}^* \mid x \le 6\}$$ bằng cách liệt kê phần tử.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$x \in \mathbb{N}^*$$ nên $$x \ge 1$$. Do đó $$B = \{1; 2; 3; 4; 5; 6\}$$.

</details>

**Bài tập 3 (Vận dụng).** Tìm một số tự nhiên có hai chữ số, biết rằng nếu viết thêm chữ số $$0$$ vào giữa hai chữ số của nó thì được số mới gấp $$9$$ lần số ban đầu.

<details markdown="1">
<summary>Đáp án</summary>

Gọi số cần tìm là $$\overline{ab}$$ ($$1 \le a \le 9$$, $$0 \le b \le 9$$). Theo đề bài:

$$\overline{a0b} = 9 \cdot \overline{ab} \iff 100a + b = 9(10a + b) = 90a + 9b \iff 10a = 8b \iff 5a = 4b.$$

Vì $$a, b$$ là chữ số và $$a \ne 0$$, suy ra $$a = 4$$, $$b = 5$$. Số cần tìm là $$45$$ (kiểm tra: $$405 = 9 \cdot 45$$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Có hai cách mô tả tập hợp: liệt kê phần tử (mỗi phần tử viết một lần, thứ tự tuỳ ý) hoặc chỉ ra tính chất đặc trưng; dùng $$\in$$ (thuộc) và $$\notin$$ (không thuộc).
- $$\mathbb{N} = \{0; 1; 2; \ldots\}$$ và $$\mathbb{N}^* = \{1; 2; 3; \ldots\}$$; mỗi số tự nhiên có đúng một số liền sau, mọi số khác $$0$$ đều có số liền trước.
- Hệ thập phân dùng $$10$$ chữ số với giá trị theo hàng (cơ số $$10$$), còn số La Mã đến $$30$$ ghép từ $$\mathrm{I}, \mathrm{V}, \mathrm{X}$$ theo quy tắc cộng – trừ.
</div>
