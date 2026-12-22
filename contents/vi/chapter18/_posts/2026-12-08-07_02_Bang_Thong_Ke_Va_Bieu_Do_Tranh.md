---
layout: post
title: "Bảng thống kê và biểu đồ tranh"
chapter: '18'
order: 2
lang: vi
categories:
- chapter18
lesson_type: required
excerpt: "Cách lập bảng thống kê tần số, đọc và vẽ biểu đồ tranh sử dụng biểu tượng quy ước."
---

Một danh sách dài ghi lại kết quả bầu chọn lớp trưởng hay số sách mượn mỗi ngày rất khó nhìn ra ngay ai nhiều nhất, ngày nào đông nhất. Sắp xếp chúng vào **bảng thống kê** hoặc đổi thành **biểu đồ tranh** giúp người đọc nắm bắt thông tin chỉ trong vài giây.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân loại, kiểm đếm chính xác số lần xuất hiện để lập bảng thống kê hoàn chỉnh;
- đọc và giải thích số liệu từ biểu đồ tranh có quy ước mỗi biểu tượng ứng với một số đơn vị (kể cả nửa biểu tượng);
- chọn quy ước hợp lí và vẽ được biểu đồ tranh từ bảng thống kê cho trước.

</div>

## Bài toán mở đầu

Trong sáng thứ Hai đầu tuần, cô thủ thư trường THCS ghi chép lại thể loại sách mà $$30$$ học sinh mượn thành một dãy chữ nối tiếp nhau: `Truyện, Khoa học, Truyện, Lịch sử, Truyện, Toán, ...`. Cuối buổi, thầy hiệu trưởng ghé qua và hỏi: "Thể loại nào được học sinh mượn nhiều nhất và nhiều hơn thể loại ít nhất bao nhiêu lượt?"

Nếu cứ dò mắt đếm đi đếm lại trên dãy chữ dài ngoằng đó, ta rất dễ đếm sót hoặc đếm trùng. Hơn nữa, nếu muốn dán kết quả lên bảng tin thư viện để các bạn học sinh nhìn qua là thấy ngay sự chênh lệch mà không cần đọc bảng số dày đặc, cô thủ thư cần một cách trình bày trực quan hơn nhiều.

**Câu hỏi:** Làm thế nào để sắp xếp dữ liệu thô thành bảng thống kê không bị sai sót, rồi biến bảng số đó thành biểu đồ tranh dễ đọc chỉ trong vài giây?

## Trực giác và Khám phá

Để đếm dữ liệu thô mà không bị nhầm, người ta thường dùng phương pháp **kiểm đếm theo nhóm $$5$$**: đọc đến giá trị nào thì gạch một nét vào dòng tương ứng; cứ bốn nét đứng thì gạch một nét chéo ngang để chốt một bó $$5$$. Sau khi đếm xong toàn bộ, ta cộng tất cả số lượng ở các dòng lại — nếu tổng khớp với số lượng dữ liệu ban đầu thì quá trình kiểm đếm đã an toàn.

Nhưng một **bảng thống kê** gồm toàn chữ và số vẫn đòi hỏi người xem phải đọc từng con số rồi tự so sánh trong đầu. Để mắt người nhận ra ngay "hàng nào dài nhất", ta thay con số bằng những **biểu tượng giống nhau** xếp thành hàng hoặc cột — đó chính là **biểu đồ tranh**.

Nếu có $$40$$ quyển sách, việc vẽ $$40$$ hình quyển sách sẽ rất tốn chỗ và rối mắt. Ý tưởng thông minh là dùng **quy ước tỉ lệ**: chẳng hạn cho $$1$$ biểu tượng quyển sách ứng với $$10$$ quyển thực tế (và nửa biểu tượng ứng với $$5$$ quyển). Khi đó, $$45$$ quyển sách chỉ cần vẽ gọn bằng $$4$$ hình nguyên và $$1$$ nửa hình!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Bảng thống kê).**
**Bảng thống kê** là bảng sắp xếp dữ liệu theo từng đối tượng hoặc nhóm phân loại, đi kèm với số lượng (tần số) tương ứng của mỗi nhóm, giúp đối chiếu, so sánh và tính tổng nhanh chóng.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Biểu đồ tranh).**
**Biểu đồ tranh** sử dụng các biểu tượng hoặc hình ảnh giống nhau về kích thước để biểu diễn số liệu của từng đối tượng. Một biểu đồ tranh đầy đủ bắt buộc phải có:

- **Tên biểu đồ** (nêu rõ nội dung thống kê);
- **Các đối tượng** và hàng/cột biểu tượng xếp thẳng hàng;
- **Chú thích quy ước** cho biết mỗi biểu tượng nguyên ứng với bao nhiêu đơn vị (và nửa biểu tượng ứng với một nửa giá trị đó).
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc (Chọn giá trị quy ước cho một biểu tượng).**
Để biểu đồ tranh vừa gọn mắt vừa không phải chia hình thành những phần lẻ quá nhỏ (như $$\frac{1}{3}$$ hay $$\frac{1}{7}$$ hình), ta thường chọn giá trị một biểu tượng là:

- ước chung lớn nhất ($$\operatorname{ƯCLN}$$) hoặc một ước chung tiện tính (như $$5$$, $$10$$, $$20$$, $$50$$) của tất cả các số liệu; hoặc
- một số sao cho mọi số liệu đều chia hết cho giá trị đó hoặc chia cho giá trị đó dư đúng một nửa (để dùng **nửa biểu tượng**).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp.**
1. **Quên chú thích quy ước:** nếu không ghi `1 biểu tượng = ... đơn vị`, người đọc sẽ hiểu nhầm $$1$$ hình chỉ ứng với $$1$$ đơn vị.
2. **Vẽ biểu tượng to nhỏ không đều:** nếu vẽ một biểu tượng to gấp đôi các biểu tượng khác, hàng có ít hình hơn lại trông dài hơn, làm sai lệch hoàn toàn thông tin trực quan.
3. **Quên cộng tổng kiểm tra:** khi lập bảng thống kê từ danh sách dài, luôn phải cộng cột số lượng để khớp với tổng số phần tử ban đầu.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Kiểm đếm và lập bảng thống kê).**
Ghi lại cỡ giày của $$15$$ bạn nam lớp 6A:
`38, 39, 38, 40, 39, 38, 39, 41, 39, 40, 38, 39, 40, 39, 38`.
Hãy lập bảng thống kê và cho biết cỡ giày nào phổ biến nhất.

*Giải.*
Ta đếm số lần xuất hiện của từng cỡ giày:
- Cỡ $$38$$: xuất hiện $$5$$ lần.
- Cỡ $$39$$: xuất hiện $$6$$ lần.
- Cỡ $$40$$: xuất hiện $$3$$ lần.
- Cỡ $$41$$: xuất hiện $$1$$ lần.

Kiểm tra tổng: $$5 + 6 + 3 + 1 = 15$$ (khớp với $$15$$ bạn ban đầu). Ta lập được bảng thống kê:

| Cỡ giày | $$38$$ | $$39$$ | $$40$$ | $$41$$ | Tổng |
|---|---|---|---|---|---|
| **Số bạn** | $$5$$ | $$6$$ | $$3$$ | $$1$$ | $$15$$ |

Cỡ giày phổ biến nhất là cỡ $$39$$ ($$6$$ bạn).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Đọc và vẽ biểu đồ tranh có nửa biểu tượng).**
Số sách quyên góp của bốn lớp khối 6 cho thư viện trường được ghi trong bảng sau:

| Lớp | 6A | 6B | 6C | 6D |
|---|---|---|---|---|
| **Số quyển sách** | $$45$$ | $$30$$ | $$55$$ | $$40$$ |

Hãy chọn quy ước phù hợp và vẽ biểu đồ tranh biểu diễn bảng số liệu trên.

*Giải.*
Các số $$45, 30, 55, 40$$ đều chia hết cho $$5$$, và nếu chọn mỗi biểu tượng `📕` ứng với $$10$$ quyển sách (nửa biểu tượng ứng với $$5$$ quyển) thì số lượng biểu tượng rất gọn:
- Lớp 6A: $$45 = 4 \cdot 10 + 5 \implies$$ vẽ $$4$$ biểu tượng nguyên và $$1$$ nửa biểu tượng.
- Lớp 6B: $$30 = 3 \cdot 10 \implies$$ vẽ $$3$$ biểu tượng nguyên.
- Lớp 6C: $$55 = 5 \cdot 10 + 5 \implies$$ vẽ $$5$$ biểu tượng nguyên và $$1$$ nửa biểu tượng.
- Lớp 6D: $$40 = 4 \cdot 10 \implies$$ vẽ $$4$$ biểu tượng nguyên.

Biểu đồ tranh: **Số sách quyên góp của các lớp khối 6**

| Lớp | Số sách quyên góp |
|---|---|
| 6A | 📕 📕 📕 📕 (nửa 📕) |
| 6B | 📕 📕 📕 |
| 6C | 📕 📕 📕 📕 📕 (nửa 📕) |
| 6D | 📕 📕 📕 📕 |

*Chú thích:* `📕` $$= 10$$ quyển sách; (nửa `📕`) $$= 5$$ quyển sách.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chọn quy ước cho số liệu lớn bằng ƯCLN).**
Một rạp chiếu phim thống kê số vé bán được trong $$4$$ ngày cuối tuần: Thứ Năm ($$120$$ vé), Thứ Sáu ($$180$$ vé), Thứ Bảy ($$300$$ vé), Chủ Nhật ($$240$$ vé). Nếu vẽ biểu đồ tranh, nên chọn $$1$$ biểu tượng chiếc vé ứng với bao nhiêu vé để gọn đẹp nhất?

*Giải.*
Nếu chọn $$1$$ biểu tượng $$= 10$$ vé thì riêng Thứ Bảy phải vẽ tới $$30$$ biểu tượng (quá dài).
Ta tìm ước chung lớn nhất của các số liệu:

$$\operatorname{ƯCLN}(120, 180, 300, 240) = 60.$$

Nếu chọn $$1$$ biểu tượng ứng với **$$60$$ vé**, số biểu tượng cần vẽ lần lượt là:
- Thứ Năm: $$120 : 60 = 2$$ biểu tượng.
- Thứ Sáu: $$180 : 60 = 3$$ biểu tượng.
- Thứ Bảy: $$300 : 60 = 5$$ biểu tượng.
- Chủ Nhật: $$240 : 60 = 4$$ biểu tượng.

Ngoài ra, có thể chọn $$1$$ biểu tượng $$= 30$$ vé (vẽ $$4, 6, 10, 8$$ biểu tượng), nhưng chọn **$$60$$ vé** là gọn nhất.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm quy ước bị ẩn từ tổng số liệu).**
Trong ngày hội trồng cây, $$3$$ tổ của lớp 6A trồng được tổng cộng $$110$$ cây. Trên biểu đồ tranh: Tổ 1 có $$4$$ biểu tượng cây, Tổ 2 có $$3$$ biểu tượng cây và $$1$$ nửa biểu tượng, Tổ 3 có $$3$$ biểu tượng cây và $$1$$ nửa biểu tượng. Hỏi mỗi tổ trồng được bao nhiêu cây?

*Giải.*
Tổng số biểu tượng cây trên biểu đồ là:

$$4 + 3{,}5 + 3{,}5 = 11\text{ (biểu tượng)}.$$

Giá trị của mỗi biểu tượng cây là:

$$110 : 11 = 10\text{ (cây)}.$$

Suy ra số cây mỗi tổ trồng được là:
- Tổ 1: $$4 \cdot 10 = 40$$ (cây).
- Tổ 2: $$3{,}5 \cdot 10 = 35$$ (cây).
- Tổ 3: $$3{,}5 \cdot 10 = 35$$ (cây).

Kiểm tra lại: $$40 + 35 + 35 = 110$$ (cây).
</div>

## Ứng dụng

Bảng thống kê và biểu đồ tranh xuất hiện hằng ngày quanh chúng ta:

- **Quản lí bán hàng và kho:** Bảng thống kê kích cỡ quần áo hoặc giày dép bán chạy nhất giúp cửa hàng biết nên nhập thêm cỡ nào (như cỡ $$39$$ ở Ví dụ 1) thay vì nhập đều tất cả các cỡ gây tồn kho.
- **Báo chí và truyền thông trực quan (Infographic):** Các áp phích tuyên truyền về môi trường thường dùng biểu đồ tranh (ví dụ: mỗi hình chai nhựa ứng với $$1\,000$$ chai được tái chế) giúp người qua đường nắm bắt thông điệp ngay lập tức.
- **Đánh giá dịch vụ:** Trên các ứng dụng đặt đồ ăn hay mua sắm, số ngôi sao (kể cả nửa ngôi sao) chính là một biến thể gần gũi của biểu đồ tranh giúp người dùng so sánh nhanh chất lượng sản phẩm.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa bảng thống kê và quy ước biểu đồ tranh]({{ site.baseurl }}/public/images/chapter18/ex_07_02_pictogram_table.svg)

**Bài 1.** Điểm kiểm tra môn Tin học của $$12$$ bạn tổ $$1$$ được ghi lại như sau: `8, 9, 7, 8, 10, 8, 9, 7, 8, 9, 10, 8`. Hãy lập bảng thống kê số lượng học sinh ứng với mỗi điểm số và kiểm tra tổng.

<details markdown="1">
<summary>Đáp án</summary>

| Điểm | $$7$$ | $$8$$ | $$9$$ | $$10$$ | Tổng |
|---|---|---|---|---|---|
| **Số học sinh** | $$2$$ | $$5$$ | $$3$$ | $$2$$ | $$12$$ |

Kiểm tra tổng: $$2 + 5 + 3 + 2 = 12$$ (khớp với $$12$$ học sinh).

</details>

**Bài 2.** Trong một biểu đồ tranh về số hộp sữa bán được trong $$3$$ ngày, mỗi biểu tượng hộp sữa ứng với $$20$$ hộp (nửa biểu tượng ứng với $$10$$ hộp). Ngày thứ Nhất có $$4$$ biểu tượng nguyên, ngày thứ Hai có $$3$$ biểu tượng nguyên và $$1$$ nửa biểu tượng, ngày thứ Ba có $$5$$ biểu tượng nguyên. Tính tổng số hộp sữa bán được trong $$3$$ ngày.

<details markdown="1">
<summary>Đáp án</summary>

- Ngày thứ Nhất: $$4 \cdot 20 = 80$$ (hộp).
- Ngày thứ Hai: $$3 \cdot 20 + 10 = 70$$ (hộp).
- Ngày thứ Ba: $$5 \cdot 20 = 100$$ (hộp).
Tổng số hộp sữa bán được: $$80 + 70 + 100 = 250$$ (hộp).

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Bạn Bình vẽ một biểu đồ tranh biểu diễn số học sinh giỏi của $$4$$ lớp, nhưng ở lớp 6A bạn vẽ các ngôi sao to gấp đôi ngôi sao ở lớp 6B để "trông cho nổi bật". Việc làm này có đúng quy tắc biểu đồ tranh không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Không đúng quy tắc. Trong biểu đồ tranh, các biểu tượng phải có **kích thước giống hệt nhau** để chiều dài của hàng biểu tượng tỉ lệ đúng với số lượng. Vẽ ngôi sao to nhỏ khác nhau sẽ làm người đọc đánh giá sai sự chênh lệch giữa các lớp.

</details>

**Bài 4.** Khi nào ta nên dùng nửa biểu tượng trong biểu đồ tranh, và vì sao không nên dùng những phần lẻ nhỏ hơn như $$\frac{1}{5}$$ hay $$\frac{1}{10}$$ biểu tượng?

<details markdown="1">
<summary>Đáp án</summary>

Ta dùng nửa biểu tượng khi có số liệu lẻ bằng đúng một nửa giá trị của $$1$$ biểu tượng (ví dụ $$1$$ hình $$= 10$$ và có số liệu là $$25$$ hay $$35$$). Không nên chia $$\frac{1}{5}$$ hay $$\frac{1}{10}$$ biểu tượng vì rất khó vẽ chính xác bằng tay và mắt người đọc cũng không thể ước lượng chính xác tỉ lệ đó bằng thị giác.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Một trang trại thu hoạch được lượng cam trong $$4$$ tuần như sau: Tuần 1 ($$150\text{ kg}$$), Tuần 2 ($$225\text{ kg}$$), Tuần 3 ($$175\text{ kg}$$), Tuần 4 ($$200\text{ kg}$$).
a) Nếu quy ước $$1$$ biểu tượng quả cam ứng với $$50\text{ kg}$$ (và nửa biểu tượng ứng với $$25\text{ kg}$$), hãy tính số biểu tượng cần vẽ cho mỗi tuần.
b) Nếu muốn tất cả các tuần đều vẽ bằng **biểu tượng nguyên** (không có nửa biểu tượng) với số lượng ít nhất, ta cần chọn $$1$$ biểu tượng ứng với bao nhiêu ki-lô-gam?

<details markdown="1">
<summary>Đáp án</summary>

a) Với quy ước $$1$$ hình $$= 50\text{ kg}$$:
- Tuần 1: $$150 : 50 = 3$$ hình nguyên.
- Tuần 2: $$225 = 4 \cdot 50 + 25 \implies 4$$ hình nguyên và $$1$$ nửa hình.
- Tuần 3: $$175 = 3 \cdot 50 + 25 \implies 3$$ hình nguyên và $$1$$ nửa hình.
- Tuần 4: $$200 : 50 = 4$$ hình nguyên.

b) Để chỉ dùng hình nguyên với số lượng ít nhất, giá trị của $$1$$ biểu tượng phải là $$\operatorname{ƯCLN}(150, 225, 175, 200) = 25\text{ (kg)}$$. Khi đó cần vẽ lần lượt $$6, 9, 7, 8$$ hình nguyên.

</details>

**Bài 6.** Một biểu đồ tranh ghi số sản phẩm làm được của $$3$$ công nhân An, Bình, Chi. Biết An nhiều hơn Bình $$15$$ sản phẩm và trên biểu đồ, An có nhiều hơn Bình $$3$$ biểu tượng. Chi có $$7$$ biểu tượng. Hỏi Chi làm được bao nhiêu sản phẩm?

<details markdown="1">
<summary>Đáp án</summary>

Vì An nhiều hơn Bình $$3$$ biểu tượng ứng với $$15$$ sản phẩm, nên $$1$$ biểu tượng ứng với:

$$15 : 3 = 5\text{ (sản phẩm)}.$$

Chi có $$7$$ biểu tượng nên số sản phẩm Chi làm được là:

$$7 \cdot 5 = 35\text{ (sản phẩm)}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Một cửa hàng có số liệu bán hàng trong $$3$$ ngày là $$103$$, $$247$$, $$89$$ sản phẩm. Theo em, có nên dùng biểu đồ tranh để biểu diễn chính xác bộ số liệu này không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Không nên dùng biểu đồ tranh. Vì $$\operatorname{ƯCLN}(103, 247, 89) = 1$$: nếu chọn $$1$$ hình $$= 1$$ sản phẩm thì phải vẽ hàng trăm hình, còn nếu chọn $$1$$ hình $$= 10$$ hay $$20$$ sản phẩm thì các số $$103, 247, 89$$ không chia hết cũng không tạo được nửa hình tròn trịa, buộc phải làm tròn gây mất độ chính xác. Với số liệu lẻ lớn như vậy, nên dùng **biểu đồ cột**.

</details>

**Bài 8.** So sánh ưu điểm của việc trình bày dữ liệu bằng **bảng thống kê** so với **biểu đồ tranh**. Trong trường hợp nào một báo cáo nên có cả hai?

<details markdown="1">
<summary>Đáp án</summary>

- **Bảng thống kê** cho biết con số chính xác tuyệt đối (kể cả số lẻ) và thuận tiện cho việc tính tổng, tỉ lệ phần trăm.
- **Biểu đồ tranh** giúp người đọc so sánh nhanh sự chênh lệch bằng mắt thường và tạo ấn tượng trực quan, sinh động.
Nên đặt cả hai cạnh nhau khi vừa cần truyền cảm hứng trực quan cho người đọc đại chúng, vừa cần lưu trữ số liệu chính xác để tra cứu hoặc tính toán.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 9.** Hãy khảo sát $$15$$–$$20$$ bạn xung quanh em về một chủ đề tùy chọn (ví dụ: loại trái cây yêu thích hoặc thời gian ngủ mỗi ngày), lập bảng thống kê có kiểm tra tổng và thiết kế một biểu đồ tranh hoàn chỉnh (có tiêu đề, biểu tượng, chú thích quy ước).

**Bài 10.** Theo em, vì sao trên nhiều trang báo hiện đại, người ta thường dùng biểu đồ cột hoặc biểu đồ tròn thay cho biểu đồ tranh, nhưng trong sách thiếu nhi hoặc áp phích tuyên truyền cộng đồng thì biểu đồ tranh lại xuất hiện rất nhiều?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Trong một biểu đồ tranh về số cây trồng được, mỗi biểu tượng cây ứng với $$5$$ cây. Lớp 6C có $$6$$ biểu tượng cây. Hỏi lớp 6C trồng được bao nhiêu cây?

<details markdown="1">
<summary>Đáp án</summary>

Số cây lớp 6C trồng được: $$6 \cdot 5 = 30$$ (cây).

</details>

**Bài tập 2 (Thông hiểu).** Một cửa hàng bán được trong $$4$$ ngày: Thứ Hai $$25$$ cái bánh, Thứ Ba $$40$$ cái, Thứ Tư $$15$$ cái, Thứ Năm $$30$$ cái. Nếu vẽ biểu đồ tranh, nên chọn mỗi biểu tượng ứng với bao nhiêu cái bánh để vẽ gọn và không bị lẻ quá nhỏ?

<details markdown="1">
<summary>Đáp án</summary>

Vì $$\operatorname{ƯCLN}(25, 40, 15, 30) = 5$$, chọn mỗi biểu tượng ứng với **$$5$$ cái bánh** (vẽ lần lượt $$5, 8, 3, 6$$ biểu tượng nguyên) hoặc **$$10$$ cái bánh** (vẽ $$2{,}5;\; 4;\; 1{,}5;\; 3$$ biểu tượng).

</details>

**Bài tập 3 (Vận dụng).** Tổng số học sinh giỏi của $$3$$ lớp 6A, 6B, 6C được biểu diễn bằng $$14$$ biểu tượng ngôi sao trên biểu đồ tranh. Biết lớp 6A có $$12$$ học sinh giỏi và được vẽ $$4$$ ngôi sao. Tính tổng số học sinh giỏi của cả $$3$$ lớp.

<details markdown="1">
<summary>Đáp án</summary>

Mỗi ngôi sao ứng với $$12 : 4 = 3$$ học sinh giỏi.
Tổng số học sinh giỏi của cả $$3$$ lớp: $$14 \cdot 3 = 42$$ học sinh.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Bảng thống kê** sắp xếp dữ liệu theo từng nhóm kèm số lượng tương ứng; sau khi kiểm đếm luôn phải cộng lại để khớp với tổng số mẫu ban đầu.
- **Biểu đồ tranh** dùng các biểu tượng giống hệt nhau về kích thước để biểu diễn số liệu, kèm **chú thích** quy ước giá trị của $$1$$ biểu tượng (và nửa biểu tượng).
- Biểu đồ tranh trực quan nhưng chỉ phù hợp khi các số liệu là bội số tròn trịa hoặc bằng nửa giá trị của biểu tượng quy ước.
</div>
