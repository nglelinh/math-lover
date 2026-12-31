---
layout: post
title: "Mẫu số liệu ghép nhóm"
chapter: '44'
order: 2
lang: vi
categories:
- chapter44
lesson_type: required
excerpt: "Cách chia nhóm nửa khoảng [a; b), lập bảng tần số ghép nhóm, tần số tương đối ghép nhóm và vẽ biểu đồ cột ghép nhóm."
---

Khi đo chiều cao của $$500$$ học sinh hay thời gian hoàn thành bài thi của cả khối, các giá trị lẻ như $$152{,}3\text{ cm}$$, $$153{,}1\text{ cm}$$, $$154{,}8\text{ cm}$$ gần như khác nhau hoàn toàn. Nếu liệt kê từng giá trị riêng lẻ, bảng tần số sẽ dài hàng trăm dòng! Giải pháp là **gom các giá trị gần nhau vào các nhóm nửa khoảng $$[a; b)$$**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- hiểu quy ước nhóm nửa khoảng $$[a; b)$$ (chứa đầu mút trái $$a$$, không chứa đầu mút phải $$b$$);
- lập bảng tần số ghép nhóm và bảng tần số tương đối ghép nhóm từ một mẫu dữ liệu thô;
- đọc, giải thích và vẽ được **biểu đồ tần số ghép nhóm** và **biểu đồ tần số tương đối ghép nhóm** (các cột kề sát nhau).

</div>

## Bài toán mở đầu

Huấn luyện viên điền kinh ghi lại thời gian chạy $$100\text{ m}$$ (đơn vị: giây) của $$20$$ học sinh đội tuyển:
`13.2, 14.5, 15.8, 12.6, 14.0, 16.4, 15.1, 13.8, 17.0, 14.9, 14.2, 16.0, 13.5, 15.4, 14.7, 12.9, 16.8, 15.9, 13.9, 14.0`

Trong $$20$$ số đo này, hầu hết các em có thời gian khác nhau từng phần mười giây. Nếu lập bảng tần số thông thường, mỗi giá trị chỉ xuất hiện $$1$$ hoặc $$2$$ lần nên không thể nhìn ra đâu là nhóm tốc độ phổ biến nhất của đội. Để đánh giá mặt bằng chung, huấn luyện viên chia thành $$3$$ khung thành tích: từ $$12$$ đến dưới $$14$$ giây; từ $$14$$ đến dưới $$16$$ giây; và từ $$16$$ đến $$18$$ giây.

**Câu hỏi:** Hai bạn chạy đúng mốc biên $$14{,}0\text{ giây}$$ và $$16{,}0\text{ giây}$$ phải xếp vào nhóm nào để không bị đếm hai lần hoặc bỏ sót? Làm sao trình bày ranh giới các nhóm thật gọn gàng bằng kí hiệu toán học?

## Trực giác và Khám phá

Để xử lí bài toán phân nhóm trên, toán học dùng kí hiệu **nửa khoảng $$[a; b)$$**:
- Dấu ngoặc vuông `[` ở bên trái nghĩa là **lấy cả giá trị tại đầu mút $$a$$** ($$x \ge a$$).
- Dấu ngoặc tròn `)` ở bên phải nghĩa là **không lấy giá trị tại đầu mút $$b$$** ($$x < b$$).

Nhờ quy ước "lấy đầu trái, bỏ đầu phải", các nhóm liên tiếp $$[12; 14)$$, $$[14; 16)$$ khớp khít với nhau mà không giẫm chân lên nhau:
- Giá trị $$14{,}0$$ không thuộc $$[12; 14)$$ (vì $$14{,}0 \not< 14$$), mà tự động rơi vào $$[14; 16)$$ (vì $$14{,}0 \ge 14$$).
- Riêng nhóm cuối cùng, nếu có giá trị bằng đúng đầu mút cuối cùng (như $$18{,}0$$ hoặc $$10{,}0$$ trong thang điểm $$10$$), ta viết thành đoạn $$[16; 18]$$ (hai ngoặc vuông) hoặc mở rộng nửa khoảng cuối thành $$[16; 18)$$ nếu mọi số liệu đều nhỏ hơn $$18$$.

Hãy chỉnh sửa dãy số liệu bên dưới hoặc giữ nguyên mẫu rồi bấm **Ghép nhóm** để quan sát cách bảng tần số ghép nhóm và các cột biểu đồ kề sát nhau tự động dựng lại:

{% include interactive-frame.html path="interactives/chapter44/frequency-table.html" title="Minh hoạ: Bảng và biểu đồ tần số ghép nhóm" description="Nhập dãy số liệu thô để ghép nhóm vào các khoảng và xem biểu đồ tần số." height="450px" %}

Lưu ý một điểm khác biệt trực quan rất quan trọng: trên **biểu đồ cột của mẫu số liệu ghép nhóm**, các cột được vẽ **kề sát nhau** (không có khe hở giữa các cột) vì trục hoành biểu diễn một thang đo liên tục từ nhóm này sang nhóm kế tiếp!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Nhóm số liệu $$[a; b)$$ và bảng tần số ghép nhóm).**
- **Nhóm số liệu** thường được cho dưới dạng nửa khoảng $$[a; b)$$ gồm tất cả các số liệu $$x$$ thỏa mãn $$a \le x < b$$. Giá trị $$b - a$$ được gọi là **độ dài** của nhóm.
- **Tần số ghép nhóm** (gọi tắt là tần số) của nhóm $$[a_i; a_{i+1})$$ là số các giá trị của mẫu số liệu thuộc nhóm đó, kí hiệu $$m_i$$.
- **Tần số tương đối ghép nhóm** của nhóm thứ $$i$$ là tỉ số:
  $$f_i = \dfrac{m_i}{N} \cdot 100\%,$$
  trong đó $$N = m_1 + m_2 + \cdots + m_k$$ là cỡ mẫu.
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Quy trình ghép nhóm một mẫu số liệu thô).**
1. Tìm giá trị nhỏ nhất ($$x_{\min}$$) và lớn nhất ($$x_{\max}$$) để xác định phạm vi phủ kín toàn bộ mẫu.
2. Chia phạm vi thành các nhóm liên tiếp $$[a_1; a_2), [a_2; a_3), \ldots, [a_k; a_{k+1})$$ (thường chọn các nhóm có **độ dài bằng nhau** và khoảng $$4$$ đến $$7$$ nhóm để dễ quan sát).
3. Kiểm đếm số giá trị rơi vào từng nhóm (tuân thủ chặt $$a_i \le x < a_{i+1}$$), rồi tính $$f_i = \dfrac{m_i}{N} \cdot 100\%$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Đếm nhầm giá trị nằm ngay biên:** Ví dụ số $$6{,}0$$ phải xếp vào $$[6; 8)$$, **không** xếp vào $$[4; 6)$$. Chỉ nhóm cuối cùng mới có thể dùng ngoặc vuông $$[a_k; a_{k+1}]$$ nếu cần chứa cả giá trị lớn nhất $$a_{k+1}$$.
2. **Chia các nhóm có độ dài không đều rồi vẽ biểu đồ cột cao thấp tùy tiện:** Khi lập bảng ghép nhóm chuẩn ở lớp 9, các nhóm cần có **độ dài bằng nhau** ($$a_2 - a_1 = a_3 - a_2 = \cdots$$) để chiều cao các cột phản ánh đúng mật độ phân bố.
3. **Vẽ các cột tách rời nhau:** Biểu đồ tần số ghép nhóm dùng các cột hình chữ nhật **nằm sát cạnh nhau** trên trục hoành có đánh mốc $$a_1, a_2, \ldots, a_{k+1}$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đọc bảng ghép nhóm và nhận biết nhóm phổ biến nhất).** Thời gian chạy $$100\text{ m}$$ (giây) của $$20$$ học sinh ở bài toán mở đầu sau khi ghép nhóm thu được bảng sau:

| Nhóm thời gian (giây) | $$[12; 14)$$ | $$[14; 16)$$ | $$[16; 18]$$ | Cộng |
| :--- | :---: | :---: | :---: | :---: |
| **Tần số ($$m_i$$)** | $$6$$ | $$10$$ | $$4$$ | $$N = 20$$ |
| **Tần số tương đối ($$f_i$$)** | $$30\%$$ | $$50\%$$ | $$20\%$$ | $$100\%$$ |

- Có $$6$$ bạn chạy dưới $$14$$ giây (chiếm $$30\%$$).
- Nhóm có nhiều học sinh nhất là $$[14; 16)$$ với $$10$$ bạn, chiếm đúng một nửa ($$50\%$$) mẫu số liệu.
- Hai bạn chạy đúng $$14{,}0$$ giây nằm trong nhóm $$[14; 16)$$, còn bạn chạy $$16{,}0$$ giây và $$17{,}0$$ giây nằm trong nhóm $$[16; 18]$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính tần số tương đối ghép nhóm từ bảng tần số).** Đo chiều cao ($$\text{cm}$$) của $$30$$ học sinh lớp 9B, người ta thu được bảng tần số ghép nhóm:

| Chiều cao ($$\text{cm}$$) | $$[150; 155)$$ | $$[155; 160)$$ | $$[160; 165)$$ | $$[165; 170]$$ |
| :--- | :---: | :---: | :---: | :---: |
| **Số học sinh ($$m_i$$)** | $$6$$ | $$12$$ | $$9$$ | $$3$$ |

Tính tần số tương đối của từng nhóm và tỉ lệ phần trăm học sinh cao từ $$160\text{ cm}$$ trở lên.

- Cỡ mẫu: $$N = 6 + 12 + 9 + 3 = 30$$.
- Tần số tương đối từng nhóm:
  - $$[150; 155)$$: $$\dfrac{6}{30} \cdot 100\% = 20\%$$.
  - $$[155; 160)$$: $$\dfrac{12}{30} \cdot 100\% = 40\%$$.
  - $$[160; 165)$$: $$\dfrac{9}{30} \cdot 100\% = 30\%$$.
  - $$[165; 170]$$: $$\dfrac{3}{30} \cdot 100\% = 10\%$$.
- Số học sinh cao từ $$160\text{ cm}$$ trở lên thuộc hai nhóm cuối: $$9 + 3 = 12$$ bạn, chiếm $$30\% + 10\% = 40\%$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Ghép nhóm từ dãy số liệu thô có giá trị biên).** Thời gian tự học (giờ/tuần) của $$20$$ học sinh được ghi lại như sau:
`1.2, 0.5, 2.4, 3.0, 4.0, 2.0, 5.5, 6.0, 7.2, 1.8, 3.5, 4.8, 5.0, 6.5, 7.9, 2.8, 0.9, 4.2, 3.9, 6.0`

Hãy ghép mẫu số liệu trên thành $$4$$ nhóm: $$[0; 2)$$, $$[2; 4)$$, $$[4; 6)$$, $$[6; 8]$$ rồi lập bảng tần số và tần số tương đối ghép nhóm.

- Lọc từng nhóm theo quy tắc $$a \le x < b$$ (riêng nhóm cuối lấy $$6 \le x \le 8$$):
  - $$[0; 2)$$: `1.2, 0.5, 1.8, 0.9` $$\to m_1 = 4$$ ($$f_1 = \dfrac{4}{20} \cdot 100\% = 20\%$$).
  - $$[2; 4)$$: `2.4, 3.0, 2.0, 3.5, 2.8, 3.9` $$\to m_2 = 6$$ ($$f_2 = \dfrac{6}{20} \cdot 100\% = 30\%$$).
  - $$[4; 6)$$: `4.0, 5.5, 4.8, 5.0, 4.2` $$\to m_3 = 5$$ ($$f_3 = \dfrac{5}{20} \cdot 100\% = 25\%$$).
  - $$[6; 8]$$: `6.0, 7.2, 6.5, 7.9, 6.0` $$\to m_4 = 5$$ ($$f_4 = \dfrac{5}{20} \cdot 100\% = 25\%$$).
- Kiểm tra tổng: $$4 + 6 + 5 + 5 = 20$$ và $$20\% + 30\% + 25\% + 25\% = 100\%$$.
</div>

## Ứng dụng

Dữ liệu ghép nhóm là bước chuyển tiếp tất yếu khi làm việc với các tập dữ liệu lớn và biến đo lường liên tục (chiều cao, cân nặng, điểm số, thu nhập, thời gian):
- **Thống kê điểm thi tuyển sinh:** Sở Giáo dục công bố phổ điểm theo các khoảng $$[0; 1), [1; 2), \ldots, [9; 10]$$ giúp thí sinh nhìn rõ phân bố điểm chuẩn thay vì dò từng điểm lẻ $$7{,}25$$ hay $$7{,}5$$.
- **Phân tích khách hàng và nhân sự:** Chia độ tuổi thành các nhóm $$[18; 25), [25; 35), [35; 45)$$ hoặc chia mức thu nhập theo các bậc để thiết kế sản phẩm và chính sách phù hợp từng phân khúc.
- **Kĩ thuật và kiểm soát chất lượng:** Đo sai số đường kính của hàng nghìn linh kiện rồi ghép nhóm để kiểm tra xem tỉ lệ sản phẩm nằm trong vùng cho phép đạt bao nhiêu phần trăm.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa biểu đồ tần số ghép nhóm và quy ước chia khoảng nửa mở]({{ site.baseurl }}/public/images/chapter44/ex_33_02_grouped_freq.svg)

**Bài 1.** Cho mẫu số liệu ghép nhóm gồm $$4$$ nhóm $$[0; 5)$$, $$[5; 10)$$, $$[10; 15)$$, $$[15; 20]$$ với tần số tương ứng là $$4, 12, 16, 8$$. Tính cỡ mẫu $$N$$ và tần số tương đối của nhóm $$[10; 15)$$.

<details markdown="1">
<summary>Đáp án</summary>

Cỡ mẫu $$N = 4 + 12 + 16 + 8 = 40$$.
Tần số tương đối của nhóm $$[10; 15)$$ là $$\dfrac{16}{40} \cdot 100\% = 40\%$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Một bạn chia bảng điểm thành $$3$$ khoảng: $$[0; 5]$$, $$[5; 8]$$, $$[8; 10]$$. Cách chia này mắc lỗi gì? Hãy sửa lại cho đúng quy ước của mẫu số liệu ghép nhóm.

<details markdown="1">
<summary>Đáp án</summary>

Cách chia trên mắc lỗi **chồng chéo ở hai đầu mút $$5$$ và $$8$$** (nếu học sinh đạt $$5$$ điểm hoặc $$8$$ điểm thì bị đếm vào cả hai nhóm).
Cách sửa đúng: $$[0; 5)$$, $$[5; 8)$$, $$[8; 10]$$ (hoặc tốt hơn là chia các nhóm có độ dài bằng nhau nếu dữ liệu cho phép, chẳng hạn $$[0; 2{,}5), [2{,}5; 5), [5; 7{,}5), [7{,}5; 10]$$).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Điểm thi thử môn Toán của $$40$$ học sinh được ghép nhóm như sau: $$[4; 6)$$ có $$6$$ bạn, $$[6; 8)$$ có $$x$$ bạn, $$[8; 10]$$ có $$10$$ bạn.
a) Tìm $$x$$ và tần số tương đối của nhóm $$[6; 8)$$.
b) Tính tỉ lệ học sinh đạt điểm từ $$6{,}0$$ trở lên.

<details markdown="1">
<summary>Đáp án</summary>

a) $$x = 40 - 6 - 10 = 24$$ bạn. Tần số tương đối của nhóm $$[6; 8)$$ là $$\dfrac{24}{40} \cdot 100\% = 60\%$$.

b) Số học sinh đạt từ $$6{,}0$$ trở lên nằm ở hai nhóm $$[6; 8)$$ và $$[8; 10]$$, gồm $$24 + 10 = 34$$ bạn, chiếm $$\dfrac{34}{40} \cdot 100\% = 85\%$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** Khi chuyển một bảng điểm $$50$$ học sinh từ dạng **liệt kê từng điểm lẻ** sang **bảng tần số ghép nhóm** gồm $$5$$ khoảng, ta được lợi ích gì và bị mất đi thông tin gì?

<details markdown="1">
<summary>Đáp án</summary>

- **Lợi ích:** Bảng gọn gàng, nhìn thấy ngay tổng quan về xu hướng tập trung của điểm số (nhóm nào đông nhất, phân bố đều hay lệch).
- **Thông tin bị mất:** Không còn biết chính xác từng giá trị cụ thể bên trong mỗi nhóm (ví dụ biết nhóm $$[8; 10]$$ có $$12$$ bạn nhưng không biết trong đó có bao nhiêu điểm $$8{,}5$$ và bao nhiêu điểm $$9{,}5$$).

</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Cùng một dãy $$100$$ số liệu thô, nếu người thứ nhất chia thành $$3$$ nhóm rất rộng, còn người thứ hai chia thành $$25$$ nhóm rất hẹp, biểu đồ cột ghép nhóm của hai người sẽ trông khác nhau như thế nào? Theo em, vì sao thực hành thống kê thường chọn từ $$5$$ đến $$10$$ nhóm cho các mẫu dữ liệu vừa phải?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Điểm kiểm tra của một học sinh là $$8{,}0$$. Với các nhóm $$[4; 6)$$, $$[6; 8)$$, $$[8; 10]$$, điểm $$8{,}0$$ được xếp vào nhóm nào?

<details markdown="1">
<summary>Đáp án</summary>

Xếp vào nhóm **$$[8; 10]$$** (vì $$[6; 8)$$ không chứa đầu mút $$8$$).

</details>

**Bài tập 2 (Thông hiểu).** Một mẫu số liệu ghép nhóm có $$3$$ nhóm $$[10; 20)$$, $$[20; 30)$$, $$[30; 40]$$ với tần số lần lượt là $$8; 12; 5$$. Tính tần số tương đối của nhóm $$[20; 30)$$.

<details markdown="1">
<summary>Đáp án</summary>

Tổng cỡ mẫu $$N = 8 + 12 + 5 = 25$$. Tần số tương đối của $$[20; 30)$$ là $$\dfrac{12}{25} \cdot 100\% = 48\%$$.

</details>

**Bài tập 3 (Vận dụng).** Đo chiều cao ($$\text{cm}$$) của $$12$$ cây non: `11, 14, 15, 18, 19, 20, 21, 23, 25, 26, 28, 30`. Hãy ghép mẫu số liệu thành $$3$$ nhóm có độ dài bằng nhau: $$[10; 17)$$, $$[17; 24)$$, $$[24; 31)$$ và tìm tần số từng nhóm.

<details markdown="1">
<summary>Đáp án</summary>

- $$[10; 17)$$: `11, 14, 15` $$\to$$ tần số **$$3$$**.
- $$[17; 24)$$: `18, 19, 20, 21, 23` $$\to$$ tần số **$$5$$**.
- $$[24; 31)$$: `25, 26, 28, 30` $$\to$$ tần số **$$4$$**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Nửa khoảng $$[a; b)$$:** Chứa mọi giá trị $$x$$ thỏa mãn $$a \le x < b$$ (lấy đầu trái, bỏ đầu phải để không đếm trùng hay bỏ sót giá trị biên).
- **Tần số tương đối ghép nhóm:** $$f_i = \dfrac{m_i}{N} \cdot 100\%$$ với $$N = \sum m_i$$.
- **Biểu đồ tần số ghép nhóm:** Các cột hình chữ nhật vẽ **kề sát nhau** trên trục hoành liên tục.
</div>
