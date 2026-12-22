---
layout: post
title: "Giải bài toán bằng cách lập phương trình"
chapter: '29'
order: 2
lang: vi
categories:
- chapter29
lesson_type: required
excerpt: "Quy trình ba bước lập phương trình bậc nhất một ẩn để giải các bài toán chuyển động, năng suất và tỷ lệ phần trăm."
---

Toán học trở nên hữu ích nhất khi giải quyết những câu hỏi thực tế không viết sẵn công thức $$x$$: *"Mấy giờ hai xe gặp nhau?"*, *"Mỗi giờ tổ công nhân làm được bao nhiêu sản phẩm?"*, hay *"Giá gốc trước khi giảm là bao nhiêu?"*. Chìa khóa là chọn một đại lượng chưa biết làm ẩn $$x$$ rồi dịch các câu chữ trong đề bài thành một phương trình.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững **quy trình $$3$$ bước** giải bài toán bằng cách lập phương trình bậc nhất một ẩn;
- biết **chọn ẩn $$x$$** hợp lý (trực tiếp hoặc gián tiếp) và đặt **điều kiện thích hợp** cho ẩn (dương, nguyên dương, hoặc thuộc khoảng giới hạn);
- lập bảng phân tích đại lượng để thiết lập phương trình cho các dạng toán **chuyển động** ($$S = v \cdot t$$), **năng suất**, **tỉ lệ phần trăm**, **cấu tạo số** và **hình học**;
- đối chiếu nghiệm tìm được với điều kiện ban đầu và trả lời chính xác kèm đơn vị.

</div>

## Bài toán mở đầu

Lúc $$7\text{ giờ}$$ sáng, một xe máy xuất phát từ địa điểm A đi về B với vận tốc $$40\text{ km/h}$$. Đến $$7\text{ giờ } 30\text{ phút}$$, một ô tô cũng xuất phát từ A đi cùng con đường về B với vận tốc $$60\text{ km/h}$$. Vì ô tô đi nhanh hơn nên chắc chắn sẽ đuổi kịp xe máy trên đường.

Nếu chỉ đoán mò từng mốc thời gian rồi thử lại, ta rất dễ nhầm lẫn vì xe máy đã chạy trước nửa tiếng. Thế nhưng chỉ cần đặt đúng một chữ $$x$$ đại diện cho thời gian chuyển động, toàn bộ câu chuyện sẽ rút gọn về một đẳng thức rất đơn giản giữa hai quãng đường bằng nhau khi hai xe gặp nhau.

**Câu hỏi:** Nếu gọi $$x$$ (giờ) là thời gian ô tô đi kể từ lúc xuất phát đến khi đuổi kịp xe máy, ta cần đặt điều kiện gì cho $$x$$ và phải biến đổi mốc chênh lệch $$30$$ phút như thế nào để lập được phương trình chính xác?

## Trực giác và Khám phá

Giải bài toán bằng cách lập phương trình thực chất là **kỹ năng dịch thuật**: ta dịch câu văn tiếng Việt sang ngôn ngữ đại số. Thay vì đọc một đoạn văn dài rồi cố viết ngay ra phương trình, bạn hãy đi qua ba câu hỏi trực quan sau:

1. **Bài toán đang nói về công thức gốc nào?** Hầu hết bài toán thực tế đều xoay quanh một công thức tích $$A = B \cdot C$$:
   - Chuyển động: $$\text{Quãng đường} = \text{Vận tốc} \times \text{Thời gian}$$ ($$S = v \cdot t$$).
   - Năng suất công việc: $$\text{Tổng sản phẩm} = \text{Năng suất} \times \text{Thời gian}$$.
   - Tài chính – Phần trăm: $$\text{Giá bán} = \text{Giá niêm yết} \times (100\% - \text{tỉ lệ giảm})$$.
2. **Làm sao không bị rối giữa các đại lượng?** Hãy kẻ một **bảng phân tích $$3$$ cột** tương ứng với $$3$$ đại lượng trong công thức, mỗi dòng là một đối tượng hoặc một giai đoạn (ví dụ: *Lúc đi* và *Lúc về*, hoặc *Dự định* và *Thực tế*). Khi bạn điền $$x$$ vào một ô và điền dữ kiện đã cho vào cột thứ hai, cột thứ ba tự động suy ra theo công thức!
3. **Phương trình nằm ở đâu?** Trong đề bài luôn có một câu so sánh chưa dùng đến để điền bảng (ví dụ: *"quãng đường đi và về bằng nhau"*, *"thời gian về nhiều hơn thời gian đi $$0{,}5$$ giờ"*, hay *"hoàn thành sớm hơn $$2$$ ngày"*). Câu văn cuối cùng ấy chính là dấu "$$=$$" tạo nên phương trình.

Ngoài ra, không phải lúc nào gọi đại lượng đề bài hỏi làm $$x$$ cũng là cách nhanh nhất. Đôi khi **chọn ẩn gián tiếp** (ví dụ gọi thời gian thay vì gọi quãng đường, hoặc gọi chữ số hàng chục thay vì gọi cả số có hai chữ số) sẽ giúp phương trình gọn hơn và tránh được mẫu số cồng kềnh. Và sau khi giải ra $$x$$, luôn nhớ kiểm tra xem con số đó có hợp lý ngoài đời thực không: số áo không thể là $$12{,}5$$ và vận tốc không thể bằng $$-40\text{ km/h}$$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Quy trình 1 (Ba bước giải bài toán bằng cách lập phương trình).**

- **Bước 1: Lập phương trình.**
  1. Chọn ẩn số (thường kí hiệu là $$x$$) và đặt **điều kiện thích hợp** cho ẩn (ví dụ $$x > 0$$ với độ dài, vận tốc; $$x \in \mathbb{N}^*$$ với số người, số sản phẩm; $$1 \le x \le 9$$ với chữ số hàng chục...).
  2. Biểu diễn các đại lượng chưa biết khác theo ẩn $$x$$ và các đại lượng đã biết.
  3. Lập phương trình biểu thị mối quan hệ bằng nhau giữa các đại lượng.
- **Bước 2: Giải phương trình** vừa lập được.
- **Bước 3: Kết luận.** Kiểm tra xem nghiệm tìm được ở Bước 2 có **thỏa mãn điều kiện** của ẩn hay không, rồi đối chiếu với câu hỏi của bài toán để trả lời (kèm đơn vị đầy đủ).
</div>

Bảng dưới đây tổng hợp các mô hình lập phương trình phổ biến nhất ở lớp 8:

<div class="textbook-statement" markdown="1">
**Mô hình các dạng toán cơ bản.**

| Dạng toán | Công thức liên hệ | Đại lượng hay chọn làm ẩn | Lưu ý điều kiện và đơn vị |
| :--- | :--- | :--- | :--- |
| Chuyển động đều | $$S = v \cdot t$$ | Quãng đường $$S$$ hoặc thời gian $$t$$ | Đổi cùng đơn vị (phút $$\to$$ giờ; $$\text{m/s} \to \text{km/h}$$), $$x > 0$$ |
| Năng suất / Công việc | $$A = N \cdot t$$ | Tổng sản phẩm $$A$$ hoặc thời gian $$t$$ | Coi toàn bộ công việc là $$1$$ (nếu không cho số cụ thể) |
| Tỉ lệ phần trăm | $$\text{Mới} = \text{Gốc} \cdot (1 \pm p\%)$$ | Giá trị ban đầu (gốc) | Tăng $$p\%$$ nhân $$(1 + p\%)$$; giảm $$p\%$$ nhân $$(1 - p\%)$$ |
| Cấu tạo số tự nhiên | $$\overline{ab} = 10a + b$$ | Chữ số hàng chục $$a$$ hoặc đơn vị $$b$$ | $$a \in \mathbb{N}, 1 \le a \le 9$$; $$b \in \mathbb{N}, 0 \le b \le 9$$ |
| Hình học (Chu vi, diện tích) | $$P = 2(a + b)$$; $$S = ab$$ | Chiều rộng hoặc cạnh góc vuông | Độ dài cạnh dương ($$x > 0$$); kiểm tra cạnh nhỏ hơn nửa chu vi |

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Lệch đơn vị đo:** Vận tốc tính bằng $$\text{km/h}$$ nhưng thời gian chênh lệch $$30$$ phút lại viết thẳng là $$30$$ thay vì đổi thành $$0{,}5\text{ giờ}$$ ($$\dfrac{1}{2}\text{ giờ}$$).
- **Nhầm phần trăm tăng – giảm liên tiếp:** Giảm $$15\%$$ rồi giảm tiếp $$10\%$$ **không** phải là giảm $$25\%$$, vì lần giảm thứ hai tính trên mức giá đã giảm lần một: $$\text{Giá cuối} = \text{Giá gốc} \times 0{,}85 \times 0{,}90$$.
- **Quên điều kiện của ẩn hoặc trả lời nhầm đại lượng:** Khi chọn ẩn gián tiếp (ví dụ đặt $$x$$ là thời gian để tìm quãng đường), giải xong $$x$$ lại kết luận ngay $$x$$ là đáp số mà quên nhân với vận tốc.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Bài toán chuyển động).** Một ô tô đi từ A đến B với vận tốc $$50\text{ km/h}$$, lúc về đi với vận tốc $$40\text{ km/h}$$. Biết thời gian về nhiều hơn thời gian đi là $$30$$ phút ($$0{,}5$$ giờ). Tính độ dài quãng đường AB.

**Lời giải.**
Gọi độ dài quãng đường AB là $$x$$ ($$\text{km}$$, điều kiện $$x > 0$$). Ta lập bảng phân tích:

| Giai đoạn | Quãng đường ($$\text{km}$$) | Vận tốc ($$\text{km/h}$$) | Thời gian (giờ) |
| :--- | :---: | :---: | :---: |
| Lúc đi | $$x$$ | $$50$$ | $$\dfrac{x}{50}$$ |
| Lúc về | $$x$$ | $$40$$ | $$\dfrac{x}{40}$$ |

Vì thời gian về nhiều hơn thời gian đi $$30$$ phút $$= \dfrac{1}{2}$$ giờ nên ta có phương trình:

$$\dfrac{x}{40} - \dfrac{x}{50} = \dfrac{1}{2}.$$

Nhân cả hai vế với $$200$$:

$$5x - 4x = 100 \implies x = 100.$$

Giá trị $$x = 100$$ thỏa mãn điều kiện $$x > 0$$.
**Kết luận:** Quãng đường AB dài $$100\text{ km}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Bài toán năng suất).** Một tổ sản xuất theo kế hoạch mỗi ngày phải làm $$30$$ sản phẩm. Khi thực hiện, mỗi ngày tổ làm được $$40$$ sản phẩm nên đã hoàn thành trước kế hoạch $$3$$ ngày và còn làm thêm được $$20$$ sản phẩm. Tính số sản phẩm tổ phải làm theo kế hoạch.

**Lời giải.**
Gọi số sản phẩm tổ phải làm theo kế hoạch là $$x$$ (sản phẩm, điều kiện $$x \in \mathbb{N}^*$$).

| Giai đoạn | Số sản phẩm | Năng suất (sp/ngày) | Thời gian (ngày) |
| :--- | :---: | :---: | :---: |
| Theo kế hoạch | $$x$$ | $$30$$ | $$\dfrac{x}{30}$$ |
| Thực tế | $$x + 20$$ | $$40$$ | $$\dfrac{x + 20}{40}$$ |

Vì tổ hoàn thành trước kế hoạch $$3$$ ngày (tức thời gian dự định nhiều hơn thời gian thực tế $$3$$ ngày) nên ta có phương trình:

$$\dfrac{x}{30} - \dfrac{x + 20}{40} = 3.$$

Nhân cả hai vế với BCNN của $$30$$ và $$40$$ là $$120$$:

$$4x - 3(x + 20) = 360 \iff 4x - 3x - 60 = 360 \iff x = 420.$$

Giá trị $$x = 420$$ thỏa mãn điều kiện $$x \in \mathbb{N}^*$$.
**Kết luận:** Theo kế hoạch, tổ phải làm $$420$$ sản phẩm.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bài toán phần trăm – giảm giá liên tiếp).** Nhân dịp khai trương, một cửa hàng giảm giá $$15\%$$ trên giá niêm yết cho một chiếc ba lô. Khách hàng có thẻ thành viên được giảm tiếp $$10\%$$ trên giá đã giảm và phải trả $$306\,000$$ đồng. Tính giá niêm yết ban đầu của chiếc ba lô.

**Lời giải.**
Gọi giá niêm yết ban đầu của chiếc ba lô là $$x$$ (đồng, điều kiện $$x > 0$$).
- Sau khi giảm $$15\%$$, giá chiếc ba lô còn lại $$85\%$$ giá niêm yết: $$0{,}85x$$ (đồng).
- Giảm tiếp $$10\%$$ trên giá đã giảm, số tiền khách hàng phải trả bằng $$90\%$$ của $$0{,}85x$$:
  $$0{,}90 \cdot (0{,}85x) = 0{,}765x\text{ (đồng)}.$$

Theo đề bài, khách hàng trả $$306\,000$$ đồng nên ta có phương trình:

$$0{,}765x = 306\,000 \iff x = \dfrac{306\,000}{0{,}765} = 400\,000.$$

Giá trị $$x = 400\,000$$ thỏa mãn điều kiện $$x > 0$$.
**Kết luận:** Giá niêm yết ban đầu của chiếc ba lô là $$400\,000$$ đồng.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Bài toán cấu tạo số tự nhiên).** Một số tự nhiên có hai chữ số, tổng hai chữ số của nó bằng $$11$$. Nếu đổi chỗ hai chữ số cho nhau thì ta được một số mới lớn hơn số ban đầu $$27$$ đơn vị. Tìm số tự nhiên ban đầu.

**Lời giải.**
Gọi chữ số hàng chục của số ban đầu là $$x$$ ($$x \in \mathbb{N}$$, $$1 \le x \le 9$$).
Vì tổng hai chữ số bằng $$11$$ nên chữ số hàng đơn vị là $$11 - x$$ (với $$0 \le 11 - x \le 9 \implies 2 \le x \le 9$$).
- Số ban đầu là: $$10x + (11 - x) = 9x + 11$$.
- Khi đổi chỗ hai chữ số, ta được số mới là: $$10(11 - x) + x = 110 - 9x$$.

Vì số mới lớn hơn số ban đầu $$27$$ đơn vị nên ta có phương trình:

$$(110 - 9x) - (9x + 11) = 27 \iff 99 - 18x = 27 \iff -18x = -72 \iff x = 4.$$

Giá trị $$x = 4$$ thỏa mãn điều kiện $$2 \le x \le 9$$ ($$x \in \mathbb{N}$$). Chữ số hàng đơn vị là $$11 - 4 = 7$$.
**Kết luận:** Số tự nhiên ban đầu là $$47$$ (kiểm tra: $$74 - 47 = 27$$).
</div>

## Ứng dụng

Kỹ năng lập phương trình xuất hiện trực tiếp trong hóa học thực nghiệm, y tế và tài chính cá nhân:

1. **Pha chế dung dịch nước muối (nồng độ phần trăm):** Một phòng thí nghiệm có $$200\text{ g}$$ dung dịch muối nồng độ $$15\%$$ (tức là chứa $$200 \cdot 15\% = 30\text{ g}$$ muối nguyên chất). Cần pha thêm bao nhiêu gam nước tinh khiết để thu được dung dịch muối $$10\%$$?
   Gọi khối lượng nước cần thêm là $$x$$ ($$\text{g}, x > 0$$). Khi thêm nước, lượng muối nguyên chất vẫn là $$30\text{ g}$$, còn tổng khối lượng dung dịch tăng thành $$200 + x$$ ($$\text{g}$$). Nồng độ mới đạt $$10\%$$ nên:
   $$\dfrac{30}{200 + x} = 0{,}10 \implies 30 = 0{,}10(200 + x) \implies 30 = 20 + 0{,}1x \implies x = 100\text{ (g)}.$$
   Vậy cần pha thêm $$100\text{ g}$$ nước tinh khiết.

2. **Phân bổ vốn gửi tiết kiệm:** Bác Minh có $$50$$ triệu đồng muốn chia làm hai khoản gửi tiết kiệm trong $$1$$ năm: một khoản gửi kì hạn linh hoạt với lãi suất $$6\%$$/năm và phần còn lại gửi ngân hàng khác với lãi suất $$5\%$$/năm. Để tổng tiền lãi nhận được sau $$1$$ năm là $$2{,}8$$ triệu đồng, bác Minh cần gửi bao nhiêu tiền vào khoản lãi suất $$6\%$$?
   Gọi số tiền gửi với lãi suất $$6\%$$/năm là $$x$$ (triệu đồng, $$0 < x < 50$$). Số tiền còn lại là $$50 - x$$ (triệu đồng). Ta có phương trình:
   $$0{,}06x + 0{,}05(50 - x) = 2{,}8 \iff 0{,}01x + 2{,}5 = 2{,}8 \iff 0{,}01x = 0{,}3 \implies x = 30\text{ (triệu đồng)}.$$
   Vậy bác Minh cần gửi $$30$$ triệu đồng ở mức $$6\%$$/năm và $$20$$ triệu đồng ở mức $$5\%$$/năm.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa sơ đồ bài toán chuyển động lập phương trình]({{ site.baseurl }}/public/images/chapter29/ex_18_02_motion_eq.svg)

1. Một người đi xe đạp từ A đến B với vận tốc $$12\text{ km/h}$$, rồi quay về A với vận tốc $$15\text{ km/h}$$. Thời gian lúc đi nhiều hơn thời gian lúc về là $$24$$ phút. Tính độ dài quãng đường AB.

<details markdown="1">
<summary>Đáp án</summary>

Đổi $$24\text{ phút} = \dfrac{24}{60} = \dfrac{2}{5}$$ giờ. Gọi độ dài quãng đường AB là $$x$$ ($$\text{km}, x > 0$$).
Ta có phương trình: $$\dfrac{x}{12} - \dfrac{x}{15} = \dfrac{2}{5}$$.
Nhân cả hai vế với $$60$$: $$5x - 4x = 24 \implies x = 24$$ (thỏa mãn $$x > 0$$).
Vậy quãng đường AB dài $$24\text{ km}$$.

</details>

2. Năm nay tuổi mẹ gấp $$3$$ lần tuổi con. Sau $$12$$ năm nữa, tuổi mẹ chỉ còn gấp đôi tuổi con. Hỏi năm nay con bao nhiêu tuổi?

<details markdown="1">
<summary>Đáp án</summary>

Gọi tuổi con năm nay là $$x$$ (tuổi, $$x \in \mathbb{N}^*$$). Tuổi mẹ năm nay là $$3x$$.
Sau $$12$$ năm nữa: tuổi con là $$x + 12$$, tuổi mẹ là $$3x + 12$$.
Ta có phương trình: $$3x + 12 = 2(x + 12) \iff 3x + 12 = 2x + 24 \iff x = 12$$ (thỏa mãn).
Vậy năm nay con $$12$$ tuổi.

</details>

### Bậc 2: Hiểu khái niệm

3. Một hình chữ nhật có chu vi $$48\text{ cm}$$. Nếu gọi chiều rộng là $$x$$ ($$\text{cm}$$), hãy:
   a) Đặt điều kiện thích hợp cho $$x$$ (biết chiều rộng không vượt quá chiều dài).
   b) Biểu diễn chiều dài và diện tích hình chữ nhật đó theo $$x$$.

<details markdown="1">
<summary>Đáp án</summary>

Nửa chu vi hình chữ nhật là $$\dfrac{48}{2} = 24\text{ cm}$$.
a) Vì chiều rộng dương và không vượt quá chiều dài ($$x \le 24 - x \iff 2x \le 24$$), điều kiện thích hợp là $$0 < x \le 12$$.
b) Chiều dài là $$24 - x$$ ($$\text{cm}$$); diện tích là $$x(24 - x)$$ ($$\text{cm}^2$$).

</details>

4. Một cửa hàng bán một chiếc áo sau khi giảm giá $$20\%$$ thì giá bán còn lại là $$240\,000$$ đồng. Nếu gọi giá niêm yết ban đầu là $$x$$ (đồng, $$x > 0$$), biểu thức nào sau đây mô tả đúng bài toán: $$x - 0{,}2 = 240\,000$$, $$0{,}8x = 240\,000$$, hay $$1{,}2x = 240\,000$$? Từ đó tìm giá niêm yết ban đầu.

<details markdown="1">
<summary>Đáp án</summary>

Biểu thức đúng là $$0{,}8x = 240\,000$$ (vì giảm $$20\%$$ giá trị $$x$$ tức là còn lại $$100\% - 20\% = 80\% = 0{,}8$$ của $$x$$; phương án $$x - 0{,}2$$ sai vì trừ $$0{,}2$$ đồng chứ không phải $$20\%$$ của $$x$$).
Giải phương trình: $$x = \dfrac{240\,000}{0{,}8} = 300\,000$$ (đồng).

</details>

### Bậc 3: Phân tích và Chứng minh

5. Hai vòi nước cùng chảy vào một bể không có nước thì sau $$6$$ giờ đầy bể. Nếu mở vòi thứ nhất chảy trong $$2$$ giờ rồi khóa lại, sau đó mở vòi thứ hai chảy tiếp $$3$$ giờ thì được $$\dfrac{2}{5}$$ bể. Hỏi nếu chảy riêng một mình, mỗi vòi mất bao lâu để đầy bể?

<details markdown="1">
<summary>Đáp án</summary>

Gọi thời gian vòi thứ nhất chảy riêng đầy bể là $$x$$ (giờ, điều kiện $$x > 6$$).
Mỗi giờ, cả hai vòi chảy được $$\dfrac{1}{6}$$ bể; vòi thứ nhất chảy được $$\dfrac{1}{x}$$ bể, nên vòi thứ hai chảy được $$\dfrac{1}{6} - \dfrac{1}{x}$$ bể.
Theo đề bài ta có phương trình:
$$\dfrac{2}{x} + 3\left(\dfrac{1}{6} - \dfrac{1}{x}\right) = \dfrac{2}{5} \iff \dfrac{1}{2} - \dfrac{1}{x} = \dfrac{2}{5} \iff \dfrac{1}{x} = \dfrac{1}{10} \implies x = 10\text{ (thỏa mãn)}.$$
Khi đó mỗi giờ vòi thứ hai chảy được $$\dfrac{1}{6} - \dfrac{1}{10} = \dfrac{1}{15}$$ bể, tức chảy riêng mất $$15$$ giờ.
Vậy vòi thứ nhất chảy riêng đầy bể trong $$10$$ giờ, vòi thứ hai trong $$15$$ giờ.

</details>

6. Lúc $$6\text{ giờ}$$ sáng, một xe tải đi từ A đến B với vận tốc $$45\text{ km/h}$$. Cùng lúc đó, một xe con đi từ B về A với vận tốc $$55\text{ km/h}$$. Biết quãng đường AB dài $$250\text{ km}$$. Hỏi hai xe gặp nhau lúc mấy giờ và điểm gặp nhau cách A bao nhiêu ki-lô-mét?

<details markdown="1">
<summary>Đáp án</summary>

Gọi thời gian từ lúc xuất phát đến khi hai xe gặp nhau là $$x$$ (giờ, $$x > 0$$).
Khi gặp nhau, tổng quãng đường hai xe đi được bằng đúng quãng đường AB:
$$45x + 55x = 250 \iff 100x = 250 \iff x = 2{,}5\text{ (giờ)}.$$
Vậy hai xe gặp nhau lúc $$6 + 2{,}5 = 8{,}5\text{ giờ}$$, tức là $$8\text{ giờ } 30\text{ phút}$$ sáng.
Điểm gặp nhau cách A: $$45 \cdot 2{,}5 = 112{,}5\text{ km}$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Xét bài toán: *"Một phân số có mẫu số lớn hơn tử số $$5$$ đơn vị. Nếu tăng cả tử số và mẫu số thêm $$3$$ đơn vị thì được phân số mới bằng $$\dfrac{2}{3}$$. Tìm phân số ban đầu."*
   Bạn Minh gọi tử số ban đầu là $$x$$, còn bạn Lan gọi tử số *sau khi tăng* là $$y$$. Hãy viết phương trình theo cả hai cách, giải và nhận xét xem cách nào gọn hơn.

<details markdown="1">
<summary>Đáp án</summary>

- **Cách của Minh:** Tử số ban đầu $$x$$, mẫu số ban đầu $$x + 5$$ ($$x \neq -5, x \neq -8$$). Khi tăng thêm $$3$$ đơn vị: $$\dfrac{x + 3}{x + 8} = \dfrac{2}{3} \implies 3(x + 3) = 2(x + 8) \implies x = 7$$. Phân số ban đầu là $$\dfrac{7}{12}$$.
- **Cách của Lan (chọn ẩn gián tiếp):** Tử số mới là $$y$$, vì cùng tăng $$3$$ nên hiệu giữa mẫu và tử vẫn là $$5$$, suy ra mẫu số mới là $$y + 5$$ ($$y \neq -5$$). Phương trình: $$\dfrac{y}{y + 5} = \dfrac{2}{3} \implies 3y = 2y + 10 \implies y = 10$$. Tử ban đầu là $$10 - 3 = 7$$, mẫu ban đầu là $$12$$.
**Nhận xét:** Cách chọn ẩn gián tiếp của Lan cho phương trình gọn hơn ở bước nhân chéo, nhưng phải nhớ trừ lại $$3$$ ở Bước 3 để ra phân số ban đầu.

</details>

8. Một học sinh giải bài toán tìm số học sinh của lớp 8A và lập ra phương trình $$2x + 5 = 4x - 4$$, giải được $$x = 4{,}5$$ rồi kết luận: *"Vậy lớp 8A có $$4{,}5$$ học sinh"*. Sai lầm ở đây là gì và nó nhắc nhở chúng ta điều gì về Bước 3 của quy trình giải toán?

<details markdown="1">
<summary>Đáp án</summary>

Sai lầm là **quên đặt và đối chiếu điều kiện của ẩn** ở Bước 3. Số học sinh phải là số nguyên dương ($$x \in \mathbb{N}^*$$), nên $$x = 4{,}5$$ bị loại. Điều này nhắc nhở rằng không phải mọi nghiệm đại số đều có nghĩa trong thực tế; khi gặp nghiệm bị loại, cần kiểm tra lại xem mình đã lập phương trình đúng chưa hoặc bài toán thực tế có tồn tại đáp án hay không.

</details>

### Bậc 5: Khám phá mở rộng

9. Hãy tự nghĩ ra một tình huống thực tế (hoặc điều chỉnh dữ kiện của một bài toán chuyển động/năng suất) sao cho khi lập phương trình bậc nhất một ẩn, nghiệm tìm được lại bị loại ở bước đối chiếu điều kiện (ví dụ ra số âm hoặc số thập phân cho đại lượng nguyên dương). Khi đó, kết luận thực tế cho bài toán là gì?

10. Trong bài toán hai vòi nước (Bài 5), ta đã dùng $$1$$ ẩn $$x$$ bằng cách biểu diễn năng suất vòi thứ hai qua $$\dfrac{1}{6} - \dfrac{1}{x}$$. Nếu được phép dùng $$2$$ ẩn $$x, y$$ lần lượt là thời gian chảy riêng đầy bể của mỗi vòi, hệ thức giữa $$x$$ và $$y$$ sẽ trông như thế nào, và theo bạn cách nào dễ thiết lập hơn?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tổng của hai số tự nhiên liên tiếp bằng $$47$$. Tìm hai số đó.

<details markdown="1">
<summary>Đáp án</summary>

Gọi số nhỏ là $$x$$ ($$x \in \mathbb{N}$$), số lớn là $$x + 1$$.
Ta có $$x + (x + 1) = 47 \implies 2x = 46 \implies x = 23$$. Hai số cần tìm là $$23$$ và $$24$$.

</details>

**Bài tập 2 (Thông hiểu).** Một mảnh vườn hình chữ nhật có chiều dài hơn chiều rộng $$6\text{ m}$$ và chu vi bằng $$52\text{ m}$$. Tính diện tích mảnh vườn đó.

<details markdown="1">
<summary>Đáp án</summary>

Gọi chiều rộng là $$x$$ ($$\text{m}, x > 0$$), chiều dài là $$x + 6$$ ($$\text{m}$$).
Nửa chu vi: $$x + (x + 6) = \dfrac{52}{2} = 26 \implies 2x = 20 \implies x = 10\text{ m}$$.
Chiều dài là $$16\text{ m}$$. Diện tích mảnh vườn: $$10 \cdot 16 = 160\text{ m}^2$$.

</details>

**Bài tập 3 (Vận dụng).** Một xưởng may dự định mỗi ngày may $$40$$ chiếc áo. Nhờ cải tiến kĩ thuật, thực tế mỗi ngày xưởng may được $$50$$ chiếc áo nên đã hoàn thành sớm hơn dự định $$2$$ ngày. Hỏi theo kế hoạch xưởng phải may bao nhiêu chiếc áo?

<details markdown="1">
<summary>Đáp án</summary>

Gọi tổng số áo phải may theo kế hoạch là $$x$$ (chiếc, $$x \in \mathbb{N}^*$$).
Thời gian dự định: $$\dfrac{x}{40}$$ (ngày); thời gian thực tế: $$\dfrac{x}{50}$$ (ngày).
Phương trình: $$\dfrac{x}{40} - \dfrac{x}{50} = 2$$.
Nhân cả hai vế với $$200$$: $$5x - 4x = 400 \implies x = 400$$ (chiếc áo).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Quy trình $$3$$ bước giải bài toán bằng cách lập phương trình gồm: **(1) Lập phương trình** (chọn ẩn, đặt điều kiện, biểu diễn đại lượng, lập phương trình), **(2) Giải phương trình**, và **(3) Kiểm tra điều kiện và Kết luận**.
- Nên lập **bảng phân tích $$3$$ cột** (ví dụ: Quãng đường – Vận tốc – Thời gian, hoặc Sản lượng – Năng suất – Thời gian) trước khi viết phương trình để tránh nhầm lẫn.
- Luôn **đổi cùng đơn vị đo** (phút $$\to$$ giờ) trước khi lập phương trình và **đối chiếu điều kiện** ($$x > 0$$, $$x \in \mathbb{N}^*$$,...) trước khi kết luận đáp số kèm đơn vị.

</div>
