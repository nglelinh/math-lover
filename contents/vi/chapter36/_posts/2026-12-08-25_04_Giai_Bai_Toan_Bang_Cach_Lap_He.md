---
layout: post
title: "Giải bài toán bằng cách lập hệ phương trình"
chapter: '36'
order: 4
lang: vi
categories:
- chapter36
lesson_type: required
excerpt: "Sử dụng hai ẩn x, y để lập hệ hai phương trình giải các bài toán thực tế về số tự nhiên, chuyển động, làm chung công việc và phần trăm."
---

Nhiều bài toán thực tế có **hai đại lượng chưa biết** (như vận tốc riêng của ca nô và vận tốc dòng nước, hay thời gian hoàn thành công việc của hai vòi nước). Đặt cả hai làm ẩn $$x$$ và $$y$$ giúp ta dịch các câu văn mô tả thành phương trình tự nhiên, mạch lạc hơn nhiều so với việc chỉ đặt một ẩn.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện đúng quy trình $$3$$ bước **giải bài toán bằng cách lập hệ phương trình**;
- chọn hai ẩn $$x, y$$ và đặt **điều kiện thích hợp** (tập hợp số, đơn vị, ràng buộc thực tế) cho từng ẩn;
- dịch hai dữ kiện độc lập trong bài toán thành hai phương trình và giải thành thạo các dạng kinh điển: **chuyển động dòng nước**, **làm chung công việc**, **tìm số**, **tỉ lệ phần trăm và pha chế**.

</div>

## Bài toán mở đầu

Trong kho tàng câu đố dân gian Việt Nam có bài thơ quen thuộc:

> *Vừa gà vừa chó,*  
> *Bó lại cho tròn,*  
> *Ba mươi sáu con,*  
> *Một trăm chân chẵn.*

Nếu chỉ dùng một ẩn, ta phải xoay xở biểu diễn số chân chó theo $$(36 - x)$$. Nhưng nếu mạnh dạn gọi số gà là $$x$$ và số chó là $$y$$ ($$x, y \in \mathbb{N}^*$$), thì hai câu cuối của bài thơ lập tức biến thành hai phương trình cực kì trong sáng: tổng số con $$x + y = 36$$ và tổng số chân $$2x + 4y = 100$$. Giải hệ này cho ngay $$x = 22$$ con gà và $$y = 14$$ con chó!

**Câu hỏi:** Quy trình chuẩn nào giúp ta chuyển một bài toán thực tế bằng lời văn thành hệ hai phương trình hai ẩn, và làm thế nào để không đặt thiếu điều kiện cho ẩn?

## Trực giác và Khám phá

Bí quyết chính khi lập hệ phương trình là nguyên tắc: **"Hai ẩn cần hai mối quan hệ độc lập."** Để không bị rối trước đề bài dài, các em hãy rèn thói quen:

- **Tách dữ kiện thành hai lớp:** Đọc đề và gạch chân hai thông tin số lượng riêng biệt (ví dụ: một thông tin về *tổng* hoặc *hiệu*, thông tin còn lại về *tổng giá trị*, *thời gian* hay *tỉ lệ thay đổi*). Mỗi dữ kiện độc lập sẽ sinh ra đúng một phương trình.
- **Lập bảng $$3$$ cột để nhìn thấu cấu trúc:** Với hầu hết các bài toán thực tế, các đại lượng luôn gắn với một công thức tích $$A = B \times C$$:
  - *Chuyển động:* Quãng đường ($$s$$) $$=$$ Vận tốc ($$v$$) $$\times$$ Thời gian ($$t$$).
  - *Làm chung công việc:* Khối lượng công việc $$=$$ Năng suất $$\times$$ Thời gian.
  - *Phần trăm / Pha chế:* Lượng chất nguyên chất $$=$$ Tổng khối lượng $$\times$$ Nồng độ (tỉ lệ).

Khi điền hai đại lượng đã chọn làm ẩn và các số liệu đề bài vào bảng, phương trình thứ nhất và thứ hai sẽ tự hiện ra một cách rõ ràng.

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**Quy trình 3 bước giải bài toán bằng cách lập hệ phương trình.**

1. **Bước 1: Lập hệ phương trình.**
   - Chọn hai ẩn $$x, y$$ và đặt **điều kiện thích hợp** cho ẩn (kèm theo đơn vị rõ ràng).
   - Biểu diễn các đại lượng chưa biết khác theo $$x, y$$ và các đại lượng đã biết.
   - Lập hai phương trình biểu thị mối quan hệ giữa các đại lượng từ hai dữ kiện độc lập của đề bài.
2. **Bước 2: Giải hệ phương trình** vừa lập được (bằng phương pháp thế, cộng đại số hoặc đặt ẩn phụ).
3. **Bước 3: Kiểm tra và kết luận.** Đối chiếu nghiệm tìm được với điều kiện của ẩn ở Bước 1, rồi trả lời đúng câu hỏi của bài toán (kèm đơn vị).
</div>

<div class="textbook-definition" markdown="1">
**Các mô hình bài toán thường gặp.**

- **Chuyển động trên dòng nước:** Gọi vận tốc riêng (vận tốc khi nước yên lặng) của tàu/ca nô là $$x$$, vận tốc dòng nước là $$y$$ ($$x > y > 0$$). Khi đó:
  $$v_{\text{xuôi}} = x + y, \qquad v_{\text{ngược}} = x - y.$$
- **Làm chung công việc (năng suất):** Coi toàn bộ công việc là $$1$$ đơn vị. Nếu đội 1 làm riêng xong trong $$x$$ giờ (ngày), đội 2 làm riêng xong trong $$y$$ giờ (ngày) (với $$x, y > 0$$), thì trong $$1$$ giờ (ngày) hai đội lần lượt làm được $$\dfrac{1}{x}$$ và $$\dfrac{1}{y}$$ công việc. Khi làm chung, năng suất tổng bằng $$\dfrac{1}{x} + \dfrac{1}{y}$$.
- **Số tự nhiên có hai chữ số:** Số $$\overline{ab}$$ (với $$a \in \{1; 2; \dots; 9\}$$, $$b \in \{0; 1; \dots; 9\}$$) có giá trị bằng $$10a + b$$.
- **Thay đổi theo phần trăm:** Đại lượng $$x$$ tăng thêm $$p\%$$ sẽ thành $$(1 + 0{,}01p)x$$; giảm đi $$p\%$$ sẽ thành $$(1 - 0{,}01p)x$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp.**

- **Đổi sai đơn vị thời gian:** $$40$$ phút bằng $$\dfrac{40}{60} = \dfrac{2}{3}$$ giờ, tuyệt đối không viết là $$0{,}4$$ giờ! Tương tự, $$1$$ giờ $$15$$ phút $$= 1{,}25$$ giờ.
- **Cộng trực tiếp thời gian làm riêng:** Nếu vòi 1 chảy riêng đầy bể trong $$x$$ giờ và vòi 2 chảy riêng trong $$y$$ giờ thì thời gian chảy chung **không phải** $$x + y$$, mà phải cộng **năng suất**: $$\dfrac{1}{x} + \dfrac{1}{y} = \dfrac{1}{T_{\text{chung}}}$$.
- **Đặt thiếu điều kiện của ẩn:** Số người, số sản phẩm, số con phải nguyên dương ($$\in \mathbb{N}^*$$); vận tốc ca nô phải lớn hơn vận tốc dòng nước ($$x > y > 0$$) để ca nô đi ngược dòng được; thời gian làm riêng phải lớn hơn thời gian làm chung ($$x, y > T_{\text{chung}}$$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Bài toán làm chung công việc).** Hai vòi nước cùng chảy vào một bể không có nước thì sau $$6$$ giờ đầy bể. Nếu mở riêng vòi 1 trong $$2$$ giờ rồi khoá lại, mở tiếp vòi 2 trong $$3$$ giờ thì chỉ được $$\dfrac{2}{5}$$ bể. Hỏi mỗi vòi chảy riêng bao lâu đầy bể?

- Gọi thời gian chảy riêng đầy bể của vòi 1 và vòi 2 lần lượt là $$x$$ và $$y$$ (giờ, $$x > 6, y > 6$$).
- Trong $$1$$ giờ, vòi 1 chảy được $$\dfrac{1}{x}$$ bể, vòi 2 chảy được $$\dfrac{1}{y}$$ bể. Hai vòi cùng chảy trong $$6$$ giờ đầy bể nên trong $$1$$ giờ cả hai chảy được $$\dfrac{1}{6}$$ bể. Ta có hệ phương trình:
  $$\begin{cases} \dfrac{1}{x} + \dfrac{1}{y} = \dfrac{1}{6} \\[4pt] \dfrac{2}{x} + \dfrac{3}{y} = \dfrac{2}{5}. \end{cases}$$
- Đặt ẩn phụ $$u = \dfrac{1}{x}$$, $$v = \dfrac{1}{y}$$ ($$u, v > 0$$), hệ trở thành:
  $$\begin{cases} u + v = \dfrac{1}{6} \\ 2u + 3v = \dfrac{2}{5}. \end{cases}$$
- Nhân phương trình (1) với $$2$$ rồi lấy (2) trừ đi:
  $$v = \dfrac{2}{5} - \dfrac{1}{3} = \dfrac{1}{15} \implies y = 15\text{ (thỏa mãn } y > 6\text{)}.$$
- Suy ra $$u = \dfrac{1}{6} - \dfrac{1}{15} = \dfrac{1}{10} \implies x = 10\text{ (thỏa mãn } x > 6\text{)}$$.
- Vậy vòi 1 chảy riêng hết $$10$$ giờ, vòi 2 chảy riêng hết $$15$$ giờ.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Chuyển động trên dòng nước).** Một ca nô chạy xuôi dòng $$80\text{ km}$$ và ngược dòng $$64\text{ km}$$ hết tổng cộng $$8$$ giờ. Một lần khác, ca nô đó chạy xuôi dòng $$40\text{ km}$$ và ngược dòng $$48\text{ km}$$ hết $$5$$ giờ. Tính vận tốc riêng của ca nô và vận tốc dòng nước.

- Gọi vận tốc riêng của ca nô là $$x$$ ($$\text{km/h}$$) và vận tốc dòng nước là $$y$$ ($$\text{km/h}$$, $$x > y > 0$$).
- Vận tốc xuôi dòng là $$x + y$$, vận tốc ngược dòng là $$x - y$$. Theo hai lần chạy của ca nô, ta có hệ:
  $$\begin{cases} \dfrac{80}{x + y} + \dfrac{64}{x - y} = 8 \\[4pt] \dfrac{40}{x + y} + \dfrac{48}{x - y} = 5. \end{cases}$$
- Đặt $$u = \dfrac{1}{x + y}$$ và $$v = \dfrac{1}{x - y}$$ ($$u, v > 0$$):
  $$\begin{cases} 80u + 64v = 8 \\ 40u + 48v = 5. \end{cases}$$
- Nhân phương trình (2) với $$2$$ được $$80u + 96v = 10$$, rồi trừ cho (1):
  $$32v = 2 \implies v = \dfrac{1}{16} \implies x - y = 16.$$
- Thay $$v = \dfrac{1}{16}$$ vào (1): $$80u + 4 = 8 \implies u = \dfrac{1}{20} \implies x + y = 20$$.
- Giải hệ mới $$\begin{cases} x + y = 20 \\ x - y = 16 \end{cases}$$ bằng cách cộng từng vế: $$2x = 36 \implies x = 18$$, suy ra $$y = 2$$ (thỏa mãn $$18 > 2 > 0$$).
- Vậy vận tốc riêng của ca nô là $$18\text{ km/h}$$ và vận tốc dòng nước là $$2\text{ km/h}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm số tự nhiên có hai chữ số).** Tìm một số tự nhiên có hai chữ số, biết rằng tổng hai chữ số của nó bằng $$11$$, và nếu đổi chỗ hai chữ số cho nhau thì được số mới lớn hơn số ban đầu $$27$$ đơn vị.

- Gọi chữ số hàng chục là $$a$$, chữ số hàng đơn vị là $$b$$ ($$a \in \{1; 2; \dots; 9\}$$, $$b \in \{0; 1; \dots; 9\}$$).
- Số ban đầu là $$10a + b$$; số mới sau khi đổi chỗ là $$10b + a$$.
- Theo đề bài ta có hệ:
  $$\begin{cases} a + b = 11 \\ (10b + a) - (10a + b) = 27 \end{cases} \iff \begin{cases} a + b = 11 \\ -9a + 9b = 27 \end{cases} \iff \begin{cases} a + b = 11 \\ -a + b = 3. \end{cases}$$
- Cộng từng vế hai phương trình: $$2b = 14 \implies b = 7$$. Suy ra $$a = 11 - 7 = 4$$ (thỏa mãn điều kiện).
- Vậy số cần tìm là $$47$$ (kiểm tra: $$74 - 47 = 27$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Bài toán pha chế dung dịch).** Trong phòng thí nghiệm hóa học, để có $$600\text{ g}$$ dung dịch nước muối nồng độ $$15\%$$, người ta trộn lẫn một lượng dung dịch nước muối nồng độ $$25\%$$ với một lượng dung dịch nước muối nồng độ $$10\%$$. Hỏi cần dùng bao nhiêu gam mỗi loại dung dịch?

- Gọi khối lượng dung dịch $$25\%$$ và $$10\%$$ cần dùng lần lượt là $$x$$ và $$y$$ (gam, $$0 < x, y < 600$$).
- Tổng khối lượng dung dịch sau khi trộn là $$600\text{ g}$$: $$x + y = 600$$.
- Tổng khối lượng muối nguyên chất có trong hai dung dịch bằng lượng muối trong $$600\text{ g}$$ dung dịch $$15\%$$:
  $$0{,}25x + 0{,}1y = 0{,}15 \times 600 = 90.$$
- Ta có hệ: $$\begin{cases} x + y = 600 \\ 0{,}25x + 0{,}1y = 90. \end{cases}$$
- Nhân phương trình (2) với $$10$$ được $$2{,}5x + y = 900$$, rồi trừ cho (1):
  $$1{,}5x = 300 \implies x = 200\text{ (thỏa mãn)}.$$
- Suy ra $$y = 600 - 200 = 400$$ (thỏa mãn).
- Vậy cần dùng $$200\text{ g}$$ dung dịch $$25\%$$ và $$400\text{ g}$$ dung dịch $$10\%$$.
</div>

## Ứng dụng

Mô hình hệ phương trình hai ẩn xuất hiện dày đặc trong bài toán **phối trộn nguyên liệu và tối ưu hóa chi phí** ở các ngành công nghiệp thực phẩm, nông nghiệp và logistics:

**Phối trộn hạt cà phê:** Một cửa hàng muốn tạo ra $$50\text{ kg}$$ hỗn hợp cà phê bán với giá $$220\,000\text{ đồng/kg}$$ bằng cách trộn hạt Robusta giá $$180\,000\text{ đồng/kg}$$ và hạt Arabica giá $$280\,000\text{ đồng/kg}$$ (sao cho tổng giá trị hỗn hợp không đổi). Gọi khối lượng Robusta là $$x$$ ($$\text{kg}$$) và Arabica là $$y$$ ($$\text{kg}$$), ta có hệ:

$$\begin{cases} x + y = 50 \\ 180x + 280y = 220 \times 50 = 11\,000. \end{cases}$$

Nhân phương trình (1) với $$180$$ rồi trừ cho (2) ta được $$100y = 2\,000 \implies y = 20\text{ kg}$$ Arabica và $$x = 30\text{ kg}$$ Robusta. Chỉ với hai phép tính hệ phương trình, người pha chế đã xác định chính xác tỉ lệ trộn đạt đúng mức giá mục tiêu.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa bài toán lập hệ phương trình mảnh vườn hình chữ nhật]({{ site.baseurl }}/public/images/chapter36/ex_25_04_garden_sys.svg)

**Câu 1.** Một mảnh vườn hình chữ nhật có chu vi bằng $$64\text{ m}$$. Chiều dài hơn chiều rộng $$8\text{ m}$$. Tính chiều dài và chiều rộng của mảnh vườn.

<details markdown="1">
<summary>Đáp án</summary>

Gọi chiều dài là $$x$$ ($$\text{m}$$) và chiều rộng là $$y$$ ($$\text{m}$$, $$x > y > 0$$).
Nửa chu vi bằng $$\dfrac{64}{2} = 32\text{ m}$$, nên ta có hệ: $$\begin{cases} x + y = 32 \\ x - y = 8. \end{cases}$$
Cộng hai phương trình: $$2x = 40 \implies x = 20\text{ m}$$, suy ra $$y = 12\text{ m}$$.

</details>

**Câu 2.** Hai người đi xe đạp khởi hành cùng lúc từ hai địa điểm $$A$$ và $$B$$ cách nhau $$54\text{ km}$$, đi ngược chiều nhau và gặp nhau sau $$2$$ giờ. Biết vận tốc của người đi từ $$A$$ lớn hơn vận tốc của người đi từ $$B$$ là $$3\text{ km/h}$$. Tính vận tốc mỗi người.

<details markdown="1">
<summary>Đáp án</summary>

Gọi vận tốc của người đi từ $$A$$ và $$B$$ lần lượt là $$x, y$$ ($$\text{km/h}$$, $$x > y > 0$$).
Sau $$2$$ giờ tổng quãng đường hai người đi được là $$54\text{ km}$$, nên:
$$\begin{cases} 2x + 2y = 54 \\ x - y = 3 \end{cases} \iff \begin{cases} x + y = 27 \\ x - y = 3. \end{cases}$$
Cộng từng vế: $$2x = 30 \implies x = 15\text{ km/h}$$ và $$y = 12\text{ km/h}$$.

</details>

### Bậc 2: Hiểu khái niệm

**Câu 3.** Trong bài toán: *"Hai tổ công nhân cùng làm một công việc trong $$12$$ giờ thì xong. Nếu tổ I làm trong $$4$$ giờ và tổ II làm trong $$6$$ giờ thì hoàn thành được $$40\%$$ công việc"*, hãy giải thích vì sao ta đặt điều kiện cho thời gian làm riêng của hai tổ là $$x > 12$$ và $$y > 12$$ chứ không chỉ là $$x > 0, y > 0$$?

<details markdown="1">
<summary>Đáp án</summary>

Vì cả hai tổ cùng làm thì mất $$12$$ giờ mới xong, nên nếu chỉ có một tổ làm riêng (năng suất giảm đi so với làm chung), thời gian để tổ đó tự hoàn thành toàn bộ công việc bắt buộc phải **lớn hơn** $$12$$ giờ (tức là $$\dfrac{1}{x} < \dfrac{1}{12} \iff x > 12$$ và tương tự $$y > 12$$). Đặt điều kiện chặt $$x > 12, y > 12$$ giúp loại ngay các nghiệm bất hợp lí nếu có sai sót khi tính toán.

</details>

**Câu 4.** Một bạn học sinh viết hệ phương trình cho bài toán chuyển động ngược chiều nhưng quên đổi $$15$$ phút sang giờ và viết là $$0{,}15$$ giờ. Sai số thời gian của bạn ấy là bao nhiêu phút?

<details markdown="1">
<summary>Đáp án</summary>

Đổi đúng: $$15\text{ phút} = \dfrac{15}{60} = 0{,}25\text{ giờ}$$.
Nếu viết $$0{,}15$$ giờ thì ứng với $$0{,}15 \times 60 = 9$$ phút, tức là đã làm hụt mất $$15 - 9 = 6$$ phút.

</details>

### Bậc 3: Phân tích và Chứng minh

**Câu 5.** Hai công nhân cùng sơn một bức tường trong $$4$$ giờ thì xong. Nếu người thứ nhất sơn một mình trong $$3$$ giờ rồi nghỉ, người thứ hai sơn tiếp một mình trong $$6$$ giờ thì xong bức tường. Hỏi mỗi người sơn một mình thì sau bao lâu xong bức tường?

<details markdown="1">
<summary>Đáp án</summary>

Gọi thời gian sơn riêng xong bức tường của người thứ nhất và thứ hai là $$x, y$$ (giờ, $$x, y > 4$$).
Ta có hệ: $$\begin{cases} \dfrac{1}{x} + \dfrac{1}{y} = \dfrac{1}{4} \\[4pt] \dfrac{3}{x} + \dfrac{6}{y} = 1. \end{cases}$$
Đặt $$u = \dfrac{1}{x}, v = \dfrac{1}{y}$$: $$\begin{cases} u + v = \dfrac{1}{4} \\ 3u + 6v = 1. \end{cases}$$
Nhân (1) với $$3$$ rồi lấy (2) trừ đi: $$3v = 1 - \dfrac{3}{4} = \dfrac{1}{4} \implies v = \dfrac{1}{12} \implies y = 12$$ giờ.
Suy ra $$u = \dfrac{1}{4} - \dfrac{1}{12} = \dfrac{1}{6} \implies x = 6$$ giờ (cả hai đều thỏa mãn $$> 4$$).

</details>

**Câu 6.** Chứng minh rằng nếu đổi chỗ hai chữ số của một số tự nhiên có hai chữ số bất kì $$\overline{ab}$$ (với $$a, b \in \{1; \dots; 9\}$$), thì tổng của số ban đầu và số mới luôn chia hết cho $$11$$, còn hiệu của chúng luôn chia hết cho $$9$$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $$\overline{ab} = 10a + b$$ và $$\overline{ba} = 10b + a$$.
- Tổng: $$(10a + b) + (10b + a) = 11a + 11b = 11(a + b)$$, luôn chia hết cho $$11$$.
- Hiệu: $$(10a + b) - (10b + a) = 9a - 9b = 9(a - b)$$, luôn chia hết cho $$9$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Câu 7.** Giải bài toán sau bằng **hai cách** (lập phương trình một ẩn và lập hệ phương trình hai ẩn), sau đó nhận xét ưu điểm của từng cách: *"Một hình chữ nhật có chiều dài gấp đôi chiều rộng và diện tích bằng $$72\text{ cm}^2$$. Tính các kích thước của hình chữ nhật."*

<details markdown="1">
<summary>Đáp án</summary>

- *Cách 1 (Một ẩn):* Gọi chiều rộng là $$x$$ ($$x > 0$$), chiều dài là $$2x$$. Phương trình $$x \cdot 2x = 72 \iff x^2 = 36 \implies x = 6\text{ cm}$$, chiều dài $$12\text{ cm}$$.
- *Cách 2 (Hệ hai ẩn):* Gọi chiều dài $$x$$, chiều rộng $$y$$ ($$x > y > 0$$). Hệ $$\begin{cases} x = 2y \\ xy = 72. \end{cases}$$ Thế $$x = 2y$$ vào phương trình dưới cũng được $$2y^2 = 72 \implies y = 6, x = 12$$.
- *Nhận xét:* Khi mối quan hệ giữa hai đại lượng đơn giản (như "gấp đôi"), đặt $$1$$ ẩn rất gọn. Khi bài toán có hai mối quan hệ phức tạp hơn (tổng hiệu kết hợp tỉ lệ, làm chung công việc, chuyển động hai chiều), đặt $$2$$ ẩn giúp mô hình hóa rõ ràng và ít nhầm lẫn hơn.

</details>

**Câu 8.** Giả sử trong một bài toán chuyển động dòng nước, giải hệ ra kết quả $$x = 12\text{ km/h}$$ và $$y = -2\text{ km/h}$$ (hoặc $$x = 3\text{ km/h}, y = 5\text{ km/h}$$). Về mặt toán học đó là nghiệm của hệ phương trình đại số, nhưng về mặt thực tế điều này có ý nghĩa gì?

<details markdown="1">
<summary>Đáp án</summary>

Cả hai trường hợp đều vi phạm điều kiện thực tế $$x > y > 0$$:
- Nếu $$y = -2 < 0$$, vận tốc dòng nước âm (vô lí với quy ước chiều dòng nước).
- Nếu $$x = 3 < y = 5$$, vận tốc riêng của ca nô nhỏ hơn vận tốc dòng nước, tức là ca nô **không thể đi ngược dòng** (sẽ bị nước cuốn trôi lùi). Vì vậy kết quả phải bị loại và cần kiểm tra lại đề bài hoặc quá trình lập hệ.

</details>

### Bậc 5: Khám phá mở rộng

**Câu 9.** Hãy sáng tác một bài toán thực tế về **mua sắm có giảm giá** (hoặc **gửi tiết kiệm hai kì hạn**) mà khi giải cần lập một hệ hai phương trình bậc nhất hai ẩn có nghiệm là số nguyên đẹp.

**Câu 10.** Nếu một bài toán có **ba đại lượng chưa biết** (ví dụ: ba vòi nước A, B, C cùng chảy vào bể; biết thời gian chảy chung của cặp A+B, cặp B+C và cặp C+A), em sẽ lập hệ phương trình như thế nào để tìm thời gian chảy riêng của từng vòi? (Gợi ý: cộng cả ba phương trình lại theo từng vế!).

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tổng của hai số bằng $$50$$ và hiệu của chúng bằng $$14$$. Tìm hai số đó bằng cách lập hệ phương trình.

<details markdown="1">
<summary>Đáp án</summary>

$$\begin{cases} x + y = 50 \\ x - y = 14 \end{cases} \implies x = 32, \; y = 18$$.

</details>

**Bài tập 2 (Thông hiểu).** Một chiếc ca nô đi xuôi dòng một khúc sông dài $$60\text{ km}$$ hết $$2$$ giờ và đi ngược dòng khúc sông đó hết $$3$$ giờ. Tính vận tốc riêng của ca nô và vận tốc dòng nước.

<details markdown="1">
<summary>Đáp án</summary>

Gọi $$x, y$$ ($$\text{km/h}$$) lần lượt là vận tốc riêng và vận tốc dòng nước ($$x > y > 0$$).
Ta có $$v_{\text{xuôi}} = x + y = \dfrac{60}{2} = 30$$, và $$v_{\text{ngược}} = x - y = \dfrac{60}{3} = 20$$.
Cộng hai phương trình: $$2x = 50 \implies x = 25\text{ km/h}$$ và $$y = 5\text{ km/h}$$.

</details>

**Bài tập 3 (Vận dụng).** Hai trường A và B có tổng cộng $$420$$ học sinh tham gia quyên góp. Biết số học sinh tham gia của trường A tăng $$10\%$$ và trường B giảm $$10\%$$ so với đợt trước, nên tổng số học sinh đợt này nhiều hơn đợt trước $$2$$ em (tức đợt trước có $$418$$ em; hay nói cách khác: biết đợt 1 cả hai trường có $$420$$ em, đợt 2 trường A tăng $$10\%$$, trường B tăng $$20\%$$ nên có $$480$$ em). Tính số học sinh mỗi trường ở đợt 1.

<details markdown="1">
<summary>Đáp án</summary>

Gọi số học sinh đợt 1 của trường A và B lần lượt là $$x, y$$ ($$x, y \in \mathbb{N}^*$$).
Ta có hệ: $$\begin{cases} x + y = 420 \\ 1{,}1x + 1{,}2y = 480. \end{cases}$$
Nhân (1) với $$1{,}1$$: $$1{,}1x + 1{,}1y = 462$$. Trừ (2) cho (1'): $$0{,}1y = 18 \implies y = 180$$ em, và $$x = 240$$ em.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Quy trình $$3$$ bước:** Chọn $$2$$ ẩn kèm **điều kiện và đơn vị** $$\to$$ lập $$2$$ phương trình từ $$2$$ dữ kiện độc lập và giải hệ $$\to$$ **đối chiếu điều kiện** rồi kết luận.
- **Kĩ thuật quan trọng:**
  - Chú ý đổi đúng đơn vị (đặc biệt là phút $$\to$$ giờ).
  - Với bài toán năng suất / chuyển động dòng nước có dạng $$\dfrac{a}{x}, \dfrac{b}{y}$$ (hoặc $$\dfrac{a}{x+y}, \dfrac{b}{x-y}$$), đặt **ẩn phụ** để đưa về hệ bậc nhất quen thuộc.
</div>
