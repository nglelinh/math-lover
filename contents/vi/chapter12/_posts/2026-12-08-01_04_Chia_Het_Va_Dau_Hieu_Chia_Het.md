---
layout: post
title: "Chia hết và dấu hiệu chia hết"
chapter: '12'
order: 4
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Quan hệ chia hết, ước và bội, tính chất chia hết của một tổng và dấu hiệu chia hết cho 2, 5, 3, 9."
---

Lớp 6A có $$36$$ học sinh. Cô giáo muốn chia đều lớp thành các nhóm có $$4$$ bạn thì có vừa khít không? Còn chia thành các nhóm $$5$$ bạn thì sao? Nhìn nhanh chữ số tận cùng hay tổng các chữ số sẽ giúp bạn trả lời ngay mà không cần đặt phép chia.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết quan hệ chia hết, tìm tập hợp ước và bội của một số tự nhiên;
- vận dụng tính chất chia hết của một tổng hoặc một hiệu để xét nhanh không cần tính giá trị;
- nhận biết và giải thích dấu hiệu chia hết cho $$2, 5, 3, 9$$.

</div>

## Bài toán mở đầu

Trong một xưởng đóng gói bánh kẹo, máy đếm báo hiệu lô hàng hôm nay sản xuất được $$2\,475$$ chiếc bánh. Quản lí xưởng cần xếp toàn bộ số bánh này vào các hộp loại $$5$$ chiếc, hoặc hộp loại $$9$$ chiếc, sao cho không thừa một chiếc bánh nào bên ngoài. Cô nhân viên thu ngân liếc qua con số $$2\,475$$ trong đúng hai giây rồi khẳng định ngay: "Xếp vào hộp $$5$$ chiếc hay hộp $$9$$ chiếc đều vừa khít!"

**Câu hỏi:** Không cần đặt phép chia dài dòng, làm thế nào chỉ nhìn vào các chữ số của một số tự nhiên rất lớn mà ta biết ngay nó có chia hết cho $$2, 5, 3$$ hay $$9$$ hay không?

## Trực giác và Khám phá

Khi ta viết $$36 = 4 \cdot 9$$, điều đó có nghĩa là $$36$$ tách đều được thành $$4$$ nhóm, mỗi nhóm $$9$$ bạn (hoặc $$9$$ nhóm, mỗi nhóm $$4$$ bạn). Trong toán học, số lớn hơn $$36$$ được gọi là **bội** của $$4$$ và $$9$$, còn các số chia đều được nó như $$4$$ và $$9$$ gọi là **ước** của $$36$$.

Tại sao dấu hiệu chia hết cho $$2$$ và $$5$$ chỉ cần nhìn **chữ số tận cùng**, trong khi chia hết cho $$3$$ và $$9$$ lại phải cộng **tất cả các chữ số**? Bí mật nằm ở con số $$10$$ của hệ thập phân!

- Vì $$10 = 2 \cdot 5$$ chia hết cho cả $$2$$ và $$5$$, nên mọi số tròn chục, tròn trăm, tròn nghìn đều tự động chia hết cho $$2$$ và $$5$$. Chẳng hạn $$1\,347 = 1\,340 + 7$$: phần $$1\,340$$ chắc chắn chia hết cho $$2$$ và $$5$$, nên số dư chỉ phụ thuộc vào chữ số tận cùng $$7$$.
- Còn với $$3$$ và $$9$$, số $$10$$ không chia hết cho $$3$$ hay $$9$$, nhưng $$10 = 9 + 1$$, $$100 = 99 + 1$$, $$1\,000 = 999 + 1$$. Khi tách một số như $$\overline{abc}$$ ra:
  $$\overline{abc} = a \cdot (99 + 1) + b \cdot (9 + 1) + c = (99a + 9b) + (a + b + c).$$
  Phần $$(99a + 9b)$$ luôn chia hết cho $$9$$ (và cho $$3$$). Do đó, cả số $$\overline{abc}$$ có chia hết cho $$3$$ hoặc $$9$$ hay không hoàn toàn do tổng các chữ số $$a + b + c$$ quyết định!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Quan hệ chia hết, ước và bội).** Cho hai số tự nhiên $$a$$ và $$b$$ ($$b \ne 0$$). Nếu có số tự nhiên $$q$$ sao cho $$a = b \cdot q$$ thì ta nói $$a$$ *chia hết* cho $$b$$, kí hiệu $$a \;\vdots\; b$$ (nếu không chia hết, kí hiệu $$a \not\vdots\; b$$). Khi đó:

- $$a$$ là *bội* của $$b$$ (tập hợp các bội của $$b$$ kí hiệu là $$\operatorname{B}(b)$$);
- $$b$$ là *ước* của $$a$$ (tập hợp các ước của $$a$$ kí hiệu là $$\operatorname{Ư}(a)$$).
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Tính chất chia hết của một tổng hoặc hiệu).** Cho $$a, b, m \in \mathbb{N}$$ ($$m \ne 0$$):

1. Nếu $$a \;\vdots\; m$$ và $$b \;\vdots\; m$$ thì $$(a + b) \;\vdots\; m$$ (và $$(a - b) \;\vdots\; m$$ với $$a \ge b$$).
2. Nếu chỉ có đúng một số hạng không chia hết cho $$m$$, các số hạng còn lại đều chia hết cho $$m$$ thì tổng (hoặc hiệu) **không chia hết** cho $$m$$.
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc (Dấu hiệu chia hết cho $$2, 5, 3, 9$$).**

| Chia hết cho | Dấu hiệu nhận biết | Ví dụ minh hoạ |
|---|---|---|
| $$2$$ | Chữ số tận cùng là số chẵn ($$0, 2, 4, 6, 8$$) | $$134, 2\,020$$ |
| $$5$$ | Chữ số tận cùng là $$0$$ hoặc $$5$$ | $$75, 190$$ |
| $$3$$ | Tổng các chữ số chia hết cho $$3$$ | $$126$$ ($$1+2+6=9 \;\vdots\; 3$$) |
| $$9$$ | Tổng các chữ số chia hết cho $$9$$ | $$729$$ ($$7+2+9=18 \;\vdots\; 9$$) |
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Chú ý quan hệ giữa chia hết cho $$3$$ và $$9$$.** Mọi số chia hết cho $$9$$ đều chia hết cho $$3$$ (vì $$9 \;\vdots\; 3$$). Nhưng điều ngược lại không chắc đúng: chẳng hạn $$12 \;\vdots\; 3$$ nhưng $$12 \not\vdots\; 9$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp.**
- Kết luận vội khi **cả hai** số hạng không chia hết cho $$m$$: chẳng hạn $$7 \not\vdots\; 5$$ và $$8 \not\vdots\; 5$$, nhưng tổng $$7 + 8 = 15$$ lại chia hết cho $$5$$! Tính chất không chia hết của một tổng chỉ chắc chắn khi có **đúng một** số hạng không chia hết cho $$m$$.
- Quên số $$0$$ là bội của mọi số tự nhiên khác $$0$$ ($$0 \in \operatorname{B}(b)$$ với mọi $$b \ne 0$$), nhưng $$0$$ không bao giờ là ước của bất kì số nào.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm ước và bội).**

1. Tìm tất cả các ước của $$24$$.
2. Tìm các bội $$x$$ của $$12$$ sao cho $$20 \le x \le 60$$.

**Lời giải.**

1. Chia lần lượt $$24$$ cho các số từ $$1$$ đến $$24$$ và ghép theo cặp ước: $$24 = 1 \cdot 24 = 2 \cdot 12 = 3 \cdot 8 = 4 \cdot 6$$. Vậy:
   $$\operatorname{Ư}(24) = \{1; 2; 3; 4; 6; 8; 12; 24\}.$$
2. Nhân $$12$$ lần lượt với $$0, 1, 2, 3, 4, 5, 6, \ldots$$ ta được các bội $$0, 12, 24, 36, 48, 60, 72, \ldots$$ Lọc theo điều kiện $$20 \le x \le 60$$, ta có $$x \in \{24; 36; 48; 60\}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Xét tính chia hết không cần tính tổng).** Không thực hiện phép cộng, xét xem:

1. $$A = 24 + 45 + 12$$ có chia hết cho $$3$$ không?
2. $$B = 35 + 18 + 70$$ có chia hết cho $$5$$ không?

**Lời giải.**

1. Vì $$24 \;\vdots\; 3$$, $$45 \;\vdots\; 3$$ và $$12 \;\vdots\; 3$$ nên theo tính chất chia hết của một tổng, $$A \;\vdots\; 3$$.
2. Ta có $$35 \;\vdots\; 5$$, $$70 \;\vdots\; 5$$, nhưng $$18 \not\vdots\; 5$$. Vì có đúng một số hạng không chia hết cho $$5$$ nên $$B \not\vdots\; 5$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm một chữ số chưa biết).** Tìm chữ số $$*$$ để số $$\overline{43*}$$ chia hết cho cả $$2$$ và $$9$$.

**Lời giải.**

- Để $$\overline{43*} \;\vdots\; 2$$, chữ số tận cùng $$*$$ phải thuộc $$\{0; 2; 4; 6; 8\}$$.
- Để $$\overline{43*} \;\vdots\; 9$$, tổng các chữ số $$4 + 3 + * = 7 + *$$ phải chia hết cho $$9$$.

Thử các giá trị chẵn của $$*$$ vào $$7 + *$$: chỉ có $$* = 2$$ cho $$7 + 2 = 9 \;\vdots\; 9$$. Vậy số cần tìm là $$432$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm hai chữ số chưa biết).** Tìm các chữ số $$a, b$$ để số $$\overline{2a3b}$$ chia hết cho cả $$5$$ và $$9$$.

**Lời giải.**

Vì $$\overline{2a3b} \;\vdots\; 5$$ nên $$b \in \{0; 5\}$$. Ta xét hai trường hợp:

- **Trường hợp 1 ($$b = 0$$):** Số có dạng $$\overline{2a30}$$. Tổng các chữ số là $$2 + a + 3 + 0 = 5 + a$$. Để chia hết cho $$9$$ (với $$0 \le a \le 9$$), ta được $$a = 4$$, cho số $$2\,430$$.
- **Trường hợp 2 ($$b = 5$$):** Số có dạng $$\overline{2a35}$$. Tổng các chữ số là $$2 + a + 3 + 5 = 10 + a$$. Để chia hết cho $$9$$ (với $$0 \le a \le 9$$), ta được $$a = 8$$ (khi đó $$10 + 8 = 18 \;\vdots\; 9$$), cho số $$2\,835$$.

Vậy có hai số thoả mãn là $$2\,430$$ và $$2\,835$$.
</div>

## Ứng dụng

- **Kiểm tra lỗi mã số (Checksum) trong tin học:** Các mã số ngân hàng, mã vạch sản phẩm trên siêu thị hay số sách quốc tế (ISBN) đều gắn thêm một chữ số kiểm tra ở cuối sao cho một tổng có trọng số của các chữ số chia hết cho $$9$$, $$10$$ hoặc $$11$$. Nếu bạn gõ nhầm một chữ số, tổng không còn chia hết nữa và máy tính lập tức báo lỗi.
- **Lập trình chia nhóm và phân trang:** Phép toán chia lấy dư (`%` trong Python, C++) giúp kiểm tra `n % 2 == 0` để tô màu xen kẽ các dòng trong bảng dữ liệu, hoặc phân chia đều công việc cho các máy chủ.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa dấu hiệu chia hết cho 3 và cho 9]({{ site.baseurl }}/public/images/chapter12/ex_01_04_divisibility.svg)

Trong các số $$1\,230$$, $$4\,515$$, $$7\,083$$, $$9\,108$$, những số nào chia hết cho $$3$$? Những số nào chia hết cho $$9$$?

<details markdown="1">
<summary>Đáp án</summary>

Tính tổng các chữ số:
- $$1\,230$$: $$1+2+3+0 = 6 \implies$$ chia hết cho $$3$$, không chia hết cho $$9$$.
- $$4\,515$$: $$4+5+1+5 = 15 \implies$$ chia hết cho $$3$$, không chia hết cho $$9$$.
- $$7\,083$$: $$7+0+8+3 = 18 \implies$$ chia hết cho cả $$3$$ và $$9$$.
- $$9\,108$$: $$9+1+0+8 = 18 \implies$$ chia hết cho cả $$3$$ và $$9$$.

</details>

### Bậc 2: Hiểu khái niệm

Điền "Đúng" hoặc "Sai" vào cột nhận xét của bảng sau:

| Khẳng định | Đúng / Sai |
|---|---|
| Số $$0$$ là bội của $$7$$ | $$\dots$$ |
| Nếu $$a \;\vdots\; 3$$ và $$b \;\vdots\; 3$$ thì $$(a + b) \;\vdots\; 9$$ | $$\dots$$ |
| Mọi số chia hết cho $$10$$ đều chia hết cho cả $$2$$ và $$5$$ | $$\dots$$ |
| Nếu $$a \not\vdots\; 2$$ và $$b \not\vdots\; 2$$ thì $$(a + b) \not\vdots\; 2$$ | $$\dots$$ |

<details markdown="1">
<summary>Đáp án</summary>

1. Đúng ($$0 = 7 \cdot 0$$).
2. Sai (ví dụ $$3 \;\vdots\; 3$$ và $$3 \;\vdots\; 3$$, nhưng $$3 + 3 = 6 \not\vdots\; 9$$).
3. Đúng (tận cùng là $$0$$).
4. Sai (tổng hai số lẻ luôn là số chẵn, chia hết cho $$2$$, ví dụ $$3 + 5 = 8 \;\vdots\; 2$$).

</details>

### Bậc 3: Phân tích và Chứng minh

Chứng tỏ rằng hiệu giữa một số tự nhiên có hai chữ số bất kì $$\overline{ab}$$ ($$a > b$$) và số viết theo thứ tự ngược lại $$\overline{ba}$$ luôn chia hết cho $$9$$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $$\overline{ab} - \overline{ba} = (10a + b) - (10b + a) = 9a - 9b = 9(a - b)$$. Vì $$a > b$$ nên $$a - b \in \mathbb{N}^*$$, do đó $$9(a - b)$$ luôn chia hết cho $$9$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

An bảo: "Để kiểm tra một số có chia hết cho $$6$$ hay không, ta chỉ cần kiểm tra xem chữ số tận cùng có chia hết cho $$6$$ (tức là $$0$$ hoặc $$6$$) hay không." Nhận định này đúng hay sai? Nếu sai, hãy nêu dấu hiệu đúng để nhận biết một số chia hết cho $$6$$.

<details markdown="1">
<summary>Đáp án</summary>

Nhận định của An **sai** (ví dụ số $$12$$ tận cùng là $$2$$, chia hết cho $$6$$; ngược lại số $$16$$ tận cùng là $$6$$ nhưng không chia hết cho $$6$$). Dấu hiệu đúng: một số chia hết cho $$6$$ khi và chỉ khi số đó **vừa chia hết cho $$2$$ vừa chia hết cho $$3$$** (tức là số chẵn có tổng các chữ số chia hết cho $$3$$).

</details>

### Bậc 5: Khám phá mở rộng

Tương tự cách chứng minh dấu hiệu chia hết cho $$2$$ và $$5$$ dựa vào $$10 \;\vdots\; 2$$ và $$10 \;\vdots\; 5$$, bạn hãy khám phá xem: muốn nhận biết nhanh một số rất lớn (như $$7\,345\,812$$) có chia hết cho $$4$$ hoặc cho $$25$$ hay không, ta chỉ cần nhìn vào **mấy chữ số tận cùng**? Vì sao?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tìm tập hợp các ước của $$18$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\text{Ư}(18) = \{1; 2; 3; 6; 9; 18\}$$.

</details>

**Bài tập 2 (Thông hiểu).** Trong các số $$125, 234, 450, 711$$, số nào chia hết cho cả $$2, 3, 5$$ và $$9$$?

<details markdown="1">
<summary>Đáp án</summary>

Số chia hết cho cả $$2$$ và $$5$$ phải tận cùng là $$0$$, chỉ có $$450$$. Kiểm tra tổng chữ số $$4 + 5 + 0 = 9 \;\vdots\; 9$$, nên $$450$$ chia hết cho cả $$2, 3, 5, 9$$.

</details>

**Bài tập 3 (Vận dụng).** Chứng tỏ rằng tổng của ba số tự nhiên liên tiếp luôn chia hết cho $$3$$.

<details markdown="1">
<summary>Đáp án</summary>

Gọi ba số tự nhiên liên tiếp là $$n$$, $$n + 1$$, $$n + 2$$ ($$n \in \mathbb{N}$$). Tổng của chúng là:

$$n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1) \;\vdots\; 3.$$

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nếu $$a = b \cdot q$$ ($$b \ne 0$$) thì $$a$$ là bội của $$b$$ và $$b$$ là ước của $$a$$ ($$a \;\vdots\; b$$).
- Chia hết cho $$2$$ và $$5$$ xét chữ số tận cùng; chia hết cho $$3$$ và $$9$$ xét tổng các chữ số.
- Mọi số chia hết cho $$9$$ đều chia hết cho $$3$$, nhưng điều ngược lại không chắc đúng.
</div>
