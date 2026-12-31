---
layout: post
title: "Xác suất thực nghiệm và xác suất lí thuyết"
chapter: '35'
order: 4
lang: vi
categories:
- chapter35
lesson_type: required
excerpt: "Mối liên hệ giữa xác suất thực nghiệm (khi số lần thử lớn) và xác suất lí thuyết, ứng dụng ước lượng số lượng tổng thể."
---

Nếu một đồng xu cân đối có xác suất lí thuyết ra mặt Ngửa là $$0{,}5$$, tại sao tung $$10$$ lần có thể chỉ ra $$3$$ lần Ngửa ($$0{,}3$$)? Nhưng nếu tung $$10\,000$$ lần, tỉ lệ đó gần như chắc chắn nằm rất sát $$0{,}5$$. Liên kết giữa lí thuyết và thực nghiệm này chính là quy luật nền tảng của xác suất thống kê: **Luật số lớn**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt **xác suất lí thuyết** $$P(E)$$ (tính bằng mô hình đếm) và **xác suất thực nghiệm** (tính từ kết quả quan sát $$n$$ lần thử);
- hiểu rằng khi số lần thử $$n$$ càng lớn thì xác suất thực nghiệm càng dao động hẹp và tiến sát tới xác suất lí thuyết;
- ứng dụng mối liên hệ này để ước lượng xác suất chưa biết, dự đoán số lần xảy ra hoặc ước lượng kích thước một tập hợp lớn.

</div>

## Bài toán mở đầu

Trong Chiến tranh thế giới thứ hai, khi bị giam giữ tại Đan Mạch, nhà toán học người Anh **John Kerrich** đã thực hiện một thí nghiệm nổi tiếng: ông tung một đồng xu đúng $$10\,000$$ lần và kiên nhẫn ghi lại kết quả từng lần tung. Sau $$10\,000$$ lượt, ông đếm được $$5\,067$$ lần mặt Ngửa, tức tỉ lệ $$50{,}67\%$$. Điều thú vị là ở $$10$$ lần đầu tiên, tỉ lệ mặt Ngửa từng nhảy lên tận $$70\%$$ rồi tụt xuống $$40\%$$, nhưng càng về sau đường biểu diễn tỉ lệ càng bám chặt lấy vạch $$50\%$$.

**Câu hỏi:** Vì sao ở số lần thử nhỏ kết quả lại "nhảy múa" thất thường, còn khi số lần thử đủ lớn thì tỉ lệ quan sát được lại hội tụ ổn định quanh xác suất lí thuyết — và ta tận dụng quy luật này để giải quyết những bài toán thực tế nào khi không thể mở tung đối tượng ra để đếm?

## Trực giác và Khám phá

Hãy phân biệt hai cách nhìn về xác suất:
- **Xác suất lí thuyết** được tính *trước khi* làm thí nghiệm, dựa trên tính đối xứng của vật (như đồng xu cân đối $$2$$ mặt, xúc xắc $$6$$ mặt). Nó là một hằng số cố định (ví dụ $$0{,}5$$ cho mặt Ngửa).
- **Xác suất thực nghiệm** được tính *sau khi* thực hiện phép thử lặp đi lặp lại $$n$$ lần và đếm số lần $$k$$ biến cố xảy ra: $$\dfrac{k}{n}$$.

Tại sao với $$n = 10$$, $$\dfrac{k}{n}$$ dễ lệch xa $$0{,}5$$? Bởi vì khi mẫu nhỏ, chỉ cần "hơi may" hoặc "hơi xui" lệch đi $$2$$ lần tung đã làm tỉ lệ nhảy tới $$\pm 20\%$$. Nhưng khi $$n = 10\,000$$, các đợt lệch ngẫu nhiên lên rồi xuống dần tự triệt tiêu lẫn nhau; ngay cả một chuỗi lệch $$20$$ lần cũng chỉ làm tỉ lệ thay đổi $$\dfrac{20}{10\,000} = 0{,}2\%$$.

Hãy tự mình quan sát hiện tượng hội tụ này ngay dưới đây bằng cách bấm nút tung nhiều lần liên tiếp!

{% include interactive-frame.html path="interactives/chapter35/experimental-prob.html" title="Minh hoạ: Xác suất thực nghiệm hội tụ về lí thuyết" description="Bấm Tung 100 lần để xem tần suất mặt Ngửa tiến sát vạch lí thuyết 50%." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Xác suất thực nghiệm).**
Khi thực hiện một phép thử ngẫu nhiên lặp đi lặp lại $$n$$ lần trong những điều kiện giống nhau, gọi $$k$$ là số lần biến cố $$E$$ xảy ra. Tỉ số:
$$\dfrac{k}{n}$$
được gọi là **xác suất thực nghiệm** của biến cố $$E$$ sau $$n$$ lần thử.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Ổn định khi số lần thử lớn).**
Khi thực hiện phép thử lặp đi lặp lại $$n$$ lần, nếu số lần thử $$n$$ **càng lớn** thì **xác suất thực nghiệm** $$\dfrac{k}{n}$$ của biến cố $$E$$ càng gần với **xác suất lí thuyết** $$P(E)$$.
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc (Dự đoán và ước lượng).**
1. **Khi đã biết xác suất lí thuyết $$P(E)$$:** trong $$N$$ phép thử sắp thực hiện, số lần biến cố $$E$$ dự kiến xảy ra vào khoảng:
   $$k_{\text{dự kiến}} \approx N \cdot P(E).$$
2. **Khi chưa biết mô hình đồng khả năng (không tính được $$P(E)$$ trước):** thực hiện thí nghiệm $$n$$ lần đủ lớn, dùng xác suất thực nghiệm $$\dfrac{k}{n}$$ làm giá trị ước lượng cho $$P(E)$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Hai hiểu lầm phổ biến cần tránh:**
1. **Nhầm lẫn "gần bằng" thành "bắt buộc bằng":** Tung đồng xu $$10$$ lần không hề bắt buộc phải ra đúng $$5$$ Ngửa, $$5$$ Sấp; thậm chí tung $$100$$ lần ra $$53$$ Ngửa vẫn hoàn toàn bình thường.
2. **Ngụy biện con bạc (*Gambler's fallacy*):** Nếu tung một đồng xu cân đối $$5$$ lần liên tiếp đều ra Sấp, nhiều người tưởng lần thứ $$6$$ xác suất ra Ngửa phải cao hơn $$50\%$$ để "bù lại". Thực tế, đồng xu không có trí nhớ — ở lần tung thứ $$6$$, xác suất lí thuyết ra Ngửa vẫn là $$0{,}5$$!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Ước lượng số lượng phần tử trong hộp kín).**
Một hộp kín đựng $$100$$ viên bi gồm bi xanh và bi đỏ có kích thước giống nhau. Thực hiện lặp lại $$200$$ lần việc lấy ngẫu nhiên $$1$$ viên bi, ghi lại màu rồi trả lại hộp, thấy có $$62$$ lần lấy được bi đỏ. Hãy ước lượng số viên bi đỏ có trong hộp.

**Lời giải:**
- Xác suất thực nghiệm lấy được bi đỏ sau $$200$$ lần thử là:
  $$\dfrac{62}{200} = 0{,}31 = 31\%.$$
- Vì số lần thử $$n = 200$$ khá lớn, ta ước lượng xác suất lí thuyết lấy được bi đỏ là $$P(\text{đỏ}) \approx 0{,}31$$.
- Số viên bi đỏ ước lượng trong hộp gồm $$100$$ viên:
  $$100 \cdot 0{,}31 = 31 \text{ (viên bi đỏ)}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Dự đoán số lần trúng thưởng từ xác suất lí thuyết).**
Một vòng quay may mắn chia thành $$10$$ hình quạt bằng nhau, trong đó có $$3$$ ô ghi "Trúng quà". Nếu trong ngày hội trường có $$400$$ lượt học sinh tham gia quay, ban tổ chức nên chuẩn bị khoảng bao nhiêu phần quà?

**Lời giải:**
- Xác suất lí thuyết của biến cố trúng quà trong mỗi lượt quay là:
  $$P(\text{trúng}) = \dfrac{3}{10} = 0{,}3.$$
- Số lượt trúng quà dự kiến trong $$N = 400$$ lượt quay là:
  $$400 \cdot 0{,}3 = 120 \text{ (phần quà)}.$$
(Trong thực tế ban tổ chức thường chuẩn bị dư thêm một ít để phòng trường hợp dao động ngẫu nhiên).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Ước lượng tỉ lệ nảy mầm trong nông nghiệp).**
Một trạm giống gieo thử nghiệm $$800$$ hạt ngô và đếm được $$696$$ hạt nảy mầm.
a) Hãy ước lượng xác suất nảy mầm của lô hạt giống này.
b) Nếu bác nông dân gieo $$2\,500$$ hạt từ cùng lô giống đó, dự kiến có khoảng bao nhiêu hạt nảy mầm?

**Lời giải:**
- a) Xác suất thực nghiệm của biến cố hạt nảy mầm là:
  $$\dfrac{696}{800} = 0{,}87 = 87\%.$$
  Với cỡ mẫu $$n = 800$$ lớn, ta ước lượng xác suất nảy mầm của lô giống là $$0{,}87$$.
- b) Số hạt dự kiến nảy mầm khi gieo $$2\,500$$ hạt:
  $$2\,500 \cdot 0{,}87 = 2\,175 \text{ (hạt)}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (So sánh độ tin cậy của cỡ mẫu nhỏ và cỡ mẫu lớn).**
Hai bạn cùng kiểm tra một đồng xu xem có bị lệch trọng tâm hay không:
- Bạn A tung $$10$$ lần, thấy ra $$7$$ lần Ngửa (xác suất thực nghiệm $$70\%$$).
- Bạn B tung $$1\,000$$ lần, thấy ra $$700$$ lần Ngửa (xác suất thực nghiệm $$70\%$$).

Cùng có tỉ lệ $$70\%$$ lệch $$20\%$$ so với $$50\%$$, nhưng kết quả của bạn nào cho bằng chứng mạnh hơn để kết luận đồng xu không cân đối?

**Lời giải:**
- Ở cỡ mẫu rất nhỏ ($$n = 10$$), việc ra $$7$$ Ngửa thay vì $$5$$ Ngửa chỉ chênh lệch đúng $$2$$ lần tung — điều này hoàn toàn dễ xảy ra do ngẫu nhiên ngay cả với một đồng xu bình thường.
- Ở cỡ mẫu lớn ($$n = 1\,000$$), theo tính chất ổn định, xác suất thực nghiệm phải bám rất sát $$50\%$$ (quanh khoảng $$500$$ lần Ngửa). Việc ra tới $$700$$ lần (vượt mức kì vọng tới $$200$$ lần!) là cực kì khó xảy ra ngẫu nhiên. Do đó thí nghiệm của **bạn B** là bằng chứng thuyết phục rằng đồng xu đã bị lệch.
</div>

## Ứng dụng

Mối liên hệ giữa xác suất thực nghiệm và xác suất lí thuyết là công cụ giải quyết hàng loạt bài toán thực tế mà ta không thể biết trước mô hình đếm:

- **Kiểm soát chất lượng (QC) trong nhà máy:** Không nhà máy nào đập thử toàn bộ $$100\,000$$ chiếc bóng đèn hay $$50\,000$$ viên pin; kĩ sư chỉ chọn ngẫu nhiên một mẫu $$500$$–$$1\,000$$ sản phẩm để đo tỉ lệ lỗi thực nghiệm, từ đó ước lượng tỉ lệ lỗi của cả lô hàng.
- **Ước lượng số cá trong hồ (phương pháp bắt – đánh dấu – thả lại):** Các nhà sinh thái học bắt một số lượng cá, gắn thẻ đánh dấu rồi thả lại hồ. Sau một thời gian cá hòa lẫn đều, họ bắt lại một mẫu mới và dùng tỉ lệ cá có dấu (xác suất thực nghiệm) để suy ra tổng số cá trong hồ mà không cần tát cạn nước.
- **Thử nghiệm A/B trong công nghệ:** Khi thiết kế hai giao diện nút bấm mới trên ứng dụng học tập, các kĩ sư cho hàng chục nghìn người dùng thử ngẫu nhiên và đo tỉ lệ nhấp chuột thực nghiệm để chọn phương án tốt hơn.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa xác suất thực nghiệm quay vòng trúng thưởng]({{ site.baseurl }}/public/images/chapter35/ex_24_04_wheel_prob.svg)

Tại một gian hàng hội chợ, trong $$300$$ lượt khách quay vòng quay trúng thưởng có $$75$$ lượt trúng quà.
a) Tính xác suất thực nghiệm của biến cố *"Khách quay trúng quà"*.
b) Nếu dự kiến cả ngày có $$1\,200$$ lượt khách tham gia, gian hàng nên chuẩn bị khoảng bao nhiêu phần quà?

<details markdown="1">
<summary>Đáp án</summary>

a) Xác suất thực nghiệm: $$\dfrac{75}{300} = 0{,}25 = 25\%$$.
b) Số phần quà dự kiến: $$1\,200 \cdot 0{,}25 = 300$$ (phần quà).

</details>

### Bậc 2: Hiểu khái niệm

Bạn Lan muốn biết xác suất để một chiếc nắp chai nhựa sau khi tung lên bàn rơi ở trạng thái **ngửa** (mặt lõm hướng lên trên).
a) Lan có thể dùng công thức xác suất lí thuyết $$\dfrac{1}{2}$$ ngay từ đầu được không? Vì sao?
b) Lan nên làm gì để có được giá trị ước lượng đáng tin cậy cho xác suất này?

<details markdown="1">
<summary>Đáp án</summary>

a) **Không thể**, vì chiếc nắp chai nhựa không đối xứng giữa mặt trên và mặt dưới nên hai kết quả "ngửa" và "sấp" **không đồng khả năng**.
b) Lan cần thực hiện phép thử **tung nắp chai lặp đi lặp lại nhiều lần** (ví dụ $$n = 200$$ hoặc $$500$$ lần trong cùng điều kiện) rồi tính **xác suất thực nghiệm** $$\dfrac{k}{n}$$ để ước lượng cho xác suất cần tìm.

</details>

### Bậc 3: Phân tích và Chứng minh

Để ước lượng số cá có trong một ao nuôi, người ta đánh bắt $$50$$ con cá, gắn thẻ đánh dấu lên vây rồi thả lại xuống ao. Vài ngày sau, khi cá đã bơi phân bố đều, người ta kéo lưới bắt ngẫu nhiên $$120$$ con cá và đếm thấy có $$6$$ con mang thẻ đánh dấu. Hãy ước lượng tổng số cá đang có trong ao.

<details markdown="1">
<summary>Đáp án</summary>

- Tỉ lệ (xác suất thực nghiệm) bắt được cá có đánh dấu trong mẫu $$120$$ con là:
  $$\dfrac{6}{120} = 0{,}05 = 5\%.$$
- Gọi $$N$$ là tổng số cá ước lượng trong ao. Trong ao có tất cả $$50$$ con cá mang thẻ, nên xác suất lí thuyết bắt được cá có thẻ là $$\dfrac{50}{N}$$.
- Khi cỡ mẫu $$120$$ đủ lớn, ta xấp xỉ $$\dfrac{50}{N} \approx 0{,}05$$, suy ra:
  $$N \approx \dfrac{50}{0{,}05} = 1\,000 \text{ (con cá)}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

Minh tung một đồng xu cân đối $$4$$ lần liên tiếp và cả $$4$$ lần đều ra mặt Sấp. Minh reo lên: *"Lần thứ $$5$$ chắc chắn tỉ lệ ra mặt Ngửa phải lên tới $$90\%$$ vì đồng xu cần bù lại cho cân bằng!"*
Hãy chỉ ra chỗ sai trong suy nghĩ của Minh và giải thích lại cho đúng dựa trên kiến thức đã học.

<details markdown="1">
<summary>Đáp án</summary>

Suy nghĩ của Minh mắc lỗi **ngụy biện con bạc**.
- Đồng xu cân đối không có "trí nhớ" về $$4$$ lần tung trước; mỗi lần tung là độc lập nên ở lần thứ $$5$$, xác suất lí thuyết ra mặt Ngửa vẫn đúng bằng $$\dfrac{1}{2} = 50\%$$.
- Quy luật "khi $$n$$ lớn thì tỉ lệ tiến gần về $$50\%$$" xảy ra không phải bằng cách ép lần sau bù cho lần trước, mà vì khi $$n$$ ngày càng lớn (ví dụ $$1\,000$$ hay $$10\,000$$ lần), sai lệch nhỏ ở vài lần đầu bị pha loãng đi rất nhanh trong tổng số lần thử khổng lồ.

</details>

### Bậc 5: Khám phá mở rộng

Hãy lấy một đồng xu (hoặc gieo một con xúc xắc) và tự thực hiện $$50$$ lần thử tại nhà. Ghi lại bảng theo dõi số lần xuất hiện mặt Ngửa (hoặc mặt $$6$$ chấm) và tính xác suất thực nghiệm sau các mốc $$n = 10, 20, 30, 40, 50$$. Vẽ một biểu đồ đoạn thẳng nối $$5$$ điểm đó cùng đường nằm ngang biểu diễn xác suất lí thuyết để quan sát hành trình hội tụ ngay trên số liệu của chính bạn!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Gieo một con xúc xắc cân đối $$6$$ mặt. Xác suất lí thuyết xuất hiện mặt $$4$$ chấm là bao nhiêu? Nếu gieo $$120$$ lần, dự kiến mặt $$4$$ chấm xuất hiện khoảng bao nhiêu lần?

<details markdown="1">
<summary>Đáp án</summary>

Xác suất lí thuyết: $$P = \dfrac{1}{6}$$.
Số lần dự kiến trong $$120$$ lần gieo: $$120 \cdot \dfrac{1}{6} = 20$$ lần.

</details>

**Bài tập 2 (Thông hiểu).** Một nhà máy kiểm tra ngẫu nhiên $$500$$ chiếc bóng đèn sản xuất trong ngày và phát hiện $$15$$ bóng bị lỗi. Hãy ước lượng xác suất một bóng đèn xuất xưởng bị lỗi, và dự đoán trong lô $$2\,000$$ bóng đèn có khoảng bao nhiêu bóng bị lỗi.

<details markdown="1">
<summary>Đáp án</summary>

Xác suất thực nghiệm bóng lỗi: $$\dfrac{15}{500} = 0{,}03 = 3\%$$.
Dự đoán trong $$2\,000$$ bóng có khoảng: $$2\,000 \cdot 0{,}03 = 60$$ bóng bị lỗi.

</details>

**Bài tập 3 (Vận dụng).** Bạn An gieo một con xúc xắc không rõ có cân đối hay không $$600$$ lần và thấy mặt $$6$$ chấm xuất hiện $$250$$ lần. Con xúc xắc này có khả năng cân đối không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Nếu xúc xắc cân đối thì xác suất lí thuyết của mặt $$6$$ chấm là $$\dfrac{1}{6} \approx 16{,}7\%$$ (trong $$600$$ lần chỉ nên ra khoảng $$100$$ lần).
Thực tế mặt $$6$$ chấm ra tới $$\dfrac{250}{600} \approx 41{,}7\%$$ (gấp $$2{,}5$$ lần mức kì vọng ở cỡ mẫu lớn $$600$$). Do đó con xúc xắc này **rất có thể không cân đối** (bị lệch trọng tâm).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Xác suất thực nghiệm** sau $$n$$ lần thử là $$\dfrac{k}{n}$$; khi $$n$$ càng lớn, $$\dfrac{k}{n}$$ càng tiến sát **xác suất lí thuyết** $$P(E)$$.
- Khi đã biết $$P(E)$$, số lần xảy ra dự kiến trong $$N$$ phép thử là $$N \cdot P(E)$$.
- Khi chưa biết $$P(E)$$ (mô hình không đồng khả năng hoặc hộp kín), dùng xác suất thực nghiệm ở cỡ mẫu lớn để ước lượng xác suất và quy mô tổng thể.
- Trong khóa **Xác suất và Thống kê**, quy luật hội tụ khi $$n$$ lớn này được phát biểu chặt chẽ thành **Luật số lớn**.

</div>
