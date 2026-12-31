---
layout: post
title: "Biểu đồ đoạn thẳng"
chapter: '26'
order: 3
lang: vi
categories:
- chapter26
lesson_type: required
excerpt: "Cách đọc, vẽ biểu đồ đoạn thẳng và phân tích xu hướng tăng giảm của dữ liệu theo thời gian."
---

Để theo dõi nhiệt độ thay đổi qua từng giờ trong ngày, mực nước sông lên xuống trong mùa mưa, hay doanh thu của một cửa hàng qua $$12$$ tháng trong năm, ta không chia chiếc bánh phần trăm mà nối các điểm số liệu liên tiếp bằng những đoạn thẳng — tạo thành **biểu đồ đoạn thẳng** giúp nhìn thấy ngay xu hướng tăng lên hay giảm xuống.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- đọc giá trị tại từng mốc thời gian trên biểu đồ đoạn thẳng;
- vẽ biểu đồ đoạn thẳng từ bảng số liệu theo chuỗi thời gian với tỉ lệ chia trục hợp lí;
- phân tích xu hướng (tăng, giảm, ổn định), tìm mốc cao nhất, thấp nhất, độ biến thiên và tỉ lệ phần trăm tăng giảm giữa hai thời điểm;
- nhận biết các biểu đồ dễ gây hiểu nhầm khi trục đứng bị cắt gốc hoặc chọn sai loại biểu đồ.

</div>

## Bài toán mở đầu

Năm 1786 — tức $$15$$ năm trước khi phát minh ra biểu đồ hình quạt tròn — **William Playfair** đã tạo ra một bước ngoặt trong cách con người nhìn dữ liệu qua cuốn *The Commercial and Political Atlas*. Thay vì liệt kê hàng trăm con số khô khan về giá trị xuất khẩu và nhập khẩu của nước Anh từ năm 1700 đến 1780, ông đặt các năm dọc theo trục ngang, giá trị tiền tệ dọc theo trục đứng, chấm các điểm tương ứng rồi nối chúng lại bằng các đoạn thẳng.

Chỉ cần liếc nhìn độ dốc của đường gấp khúc, người xem lập tức nhận ra giai đoạn nào thương mại tăng vọt, giai đoạn nào sụt giảm vì chiến tranh, và năm nào đạt đỉnh cao nhất.

**Câu hỏi:** Tại sao chỉ bằng việc nối các điểm dữ liệu liên tiếp bằng những đoạn thẳng, ta lại đọc được ngay "tốc độ" thay đổi nhanh hay chậm của dữ liệu theo thời gian?

## Trực giác và Khám phá

Hãy tưởng tượng bạn đang đi bộ trên một con đường nối các trạm kiểm soát theo thời gian:
- Nếu đoạn đường nối từ mốc giờ thứ $$1$$ sang mốc giờ thứ $$2$$ **đi lên**, đại lượng đang **tăng**. Đường càng **dốc đứng**, tốc độ tăng càng **nhanh**.
- Nếu đoạn đường **nằm ngang**, đại lượng **không đổi** (ổn định).
- Nếu đoạn đường **đi xuống**, đại lượng đang **giảm**. Đường càng dốc xuống, mức giảm càng **mạnh**.

Một điểm rất quan trọng cần chú ý khi đọc biểu đồ đoạn thẳng là **khoảng cách thời gian giữa các mốc trên trục ngang** và **vạch chia trên trục đứng**:
- Các mốc thời gian trên trục ngang phải sắp xếp đúng thứ tự từ trái sang phải (từ quá khứ đến hiện tại). Nếu các mốc thời gian cách đều nhau (ví dụ đều là $$3$$ giờ một lần, hoặc từng tháng liên tiếp), thì độ dài chênh lệch theo phương thẳng đứng thể hiện trực tiếp tốc độ thay đổi!
- Trên trục đứng, các vạch chia phải **cách đều nhau** (ví dụ $$0, 5, 10, 15, \dots$$ hoặc $$0, 50, 100, 150, \dots$$). Nếu biểu đồ "cắt bỏ" đoạn từ $$0$$ đến $$100$$ mà không đánh dấu rõ, một mức tăng nhỏ xíu trông sẽ dốc đứng như tăng gấp đôi — đây là mẹo thường gặp trong quảng cáo dễ đánh lừa mắt nhìn!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Cấu tạo biểu đồ đoạn thẳng).** Biểu đồ đoạn thẳng dùng để biểu diễn sự thay đổi của một đại lượng theo thời gian, gồm các thành phần:
1. **Trục ngang:** biểu diễn **thời gian** (giờ, ngày, tháng, năm...) sắp xếp theo thứ tự liên tiếp từ trái sang phải.
2. **Trục đứng:** biểu diễn **giá trị của đại lượng** cần theo dõi với các vạch chia đều nhau và có ghi rõ đơn vị đo.
3. **Các điểm dữ liệu:** mỗi điểm biểu diễn một cặp $$(\text{thời gian}, \text{giá trị})$$.
4. **Các đoạn thẳng:** nối hai điểm dữ liệu liên tiếp nhau tạo thành đường gấp khúc thể hiện xu hướng biến thiên.
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Đo mức độ thay đổi giữa hai thời điểm).** Giả sử tại thời điểm $$t_1$$ đại lượng có giá trị $$y_1$$ và tại thời điểm $$t_2$$ (sau $$t_1$$) đại lượng có giá trị $$y_2$$ (với $$y_1 > 0$$). Khi đó:
- **Mức thay đổi tuyệt đối (độ biến thiên):**
  $$\Delta y = y_2 - y_1.$$
  Nếu $$\Delta y > 0$$ thì đại lượng tăng; nếu $$\Delta y < 0$$ thì đại lượng giảm; nếu $$\Delta y = 0$$ thì không đổi.
- **Tỉ lệ phần trăm tăng hoặc giảm (so với thời điểm ban đầu $$t_1$$):**
  $$\text{Tỉ lệ thay đổi} = \dfrac{y_2 - y_1}{y_1} \cdot 100\%.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Chọn sai mẫu số khi tính phần trăm tăng giảm:** Khi tính "Quý III tăng bao nhiêu phần trăm so với Quý II", mẫu số bắt buộc phải là giá trị của **Quý II** (mốc làm gốc so sánh), không phải Quý III!
- **Dùng biểu đồ đoạn thẳng cho dữ liệu không có thứ tự thời gian:** Không nối các điểm bằng đoạn thẳng nếu trục ngang là tên các loại trái cây (Cam, Táo, Xoài) hay tên các lớp (7A, 7B, 7C), vì đường nối giữa "Cam" và "Táo" không có ý nghĩa "xu hướng" nào cả — trong trường hợp đó phải dùng biểu đồ cột.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đọc xu hướng và tìm tốc độ tăng mạnh nhất).** Nhiệt độ ngoài trời ở Hà Nội đo được lúc $$6\text{h}, 9\text{h}, 12\text{h}, 15\text{h}, 18\text{h}$$ lần lượt là $$20^\circ\text{C}, 24^\circ\text{C}, 29^\circ\text{C}, 30^\circ\text{C}, 26^\circ\text{C}$$.
a) Lập bảng biến thiên nhiệt độ theo từng khoảng $$3$$ giờ.
b) Nhiệt độ đạt đỉnh lúc mấy giờ? Trong khoảng thời gian nào nhiệt độ tăng nhanh nhất?

**Lời giải.**
a) Ta tính độ thay đổi nhiệt độ qua từng khoảng thời gian đều nhau ($$3$$ giờ):
- Từ $$6\text{h}$$ đến $$9\text{h}$$: $$24 - 20 = +4^\circ\text{C}$$ (tăng).
- Từ $$9\text{h}$$ đến $$12\text{h}$$: $$29 - 24 = +5^\circ\text{C}$$ (tăng).
- Từ $$12\text{h}$$ đến $$15\text{h}$$: $$30 - 29 = +1^\circ\text{C}$$ (tăng nhẹ).
- Từ $$15\text{h}$$ đến $$18\text{h}$$: $$26 - 30 = -4^\circ\text{C}$$ (giảm).

b) Nhìn vào các giá trị và độ dốc từng đoạn:
- Nhiệt độ cao nhất là $$30^\circ\text{C}$$ lúc **$$15\text{h}$$**.
- Vì các khoảng thời gian đều dài $$3$$ giờ, nhiệt độ tăng nhanh nhất trong khoảng **$$9\text{h}$$ đến $$12\text{h}$$** (tăng $$5^\circ\text{C}$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính giá trị trung bình và tỉ lệ phần trăm tăng trưởng).** Số lượt khách đến tham quan một bảo tàng (đơn vị: nghìn lượt) từ tháng 1 đến tháng 5 lần lượt là: $$12;\ 15;\ 18;\ 15;\ 21$$.
a) Tính số lượt khách trung bình mỗi tháng trong $$5$$ tháng trên.
b) Tính tỉ lệ phần trăm tăng trưởng số lượt khách từ tháng 4 sang tháng 5.

**Lời giải.**
a) Tổng số lượt khách $$5$$ tháng: $$12 + 15 + 18 + 15 + 21 = 81$$ (nghìn lượt).
Số lượt khách trung bình mỗi tháng:
$$\dfrac{81}{5} = 16{,}2\text{ (nghìn lượt)} = 16\,200\text{ lượt}.$$

b) Từ tháng 4 ($$15$$ nghìn) sang tháng 5 ($$21$$ nghìn), mức tăng là $$21 - 15 = 6$$ (nghìn lượt).
Tỉ lệ phần trăm tăng trưởng so với tháng 4:
$$\dfrac{6}{15} \cdot 100\% = 40\%.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (So sánh hai mức giảm và chọn vạch chia trục đứng).** Một cửa hàng ghi lại số đôi giày bán được trong $$6$$ tháng đầu năm: Tháng 1 ($$80$$), Tháng 2 ($$60$$), Tháng 3 ($$60$$), Tháng 4 ($$75$$), Tháng 5 ($$90$$), Tháng 6 ($$108$$).
a) Giai đoạn nào doanh số giữ nguyên? Giai đoạn nào tăng từ $$90$$ lên $$108$$ đôi ứng với mức tăng bao nhiêu phần trăm?
b) Nếu vẽ biểu đồ đoạn thẳng trên giấy ô li, nên chọn mỗi ô theo trục đứng ứng với bao nhiêu đôi giày để biểu diễn gọn và dễ đọc nhất?

**Lời giải.**
a) Từ **Tháng 2 đến Tháng 3**, số giày bán được giữ nguyên ở mức $$60$$ đôi (đoạn thẳng nằm ngang).
Từ Tháng 5 ($$90$$ đôi) đến Tháng 6 ($$108$$ đôi), mức tăng là $$108 - 90 = 18$$ đôi.
Tỉ lệ phần trăm tăng là:
$$\dfrac{18}{90} \cdot 100\% = 20\%.$$

b) Giá trị lớn nhất là $$108$$, nhỏ nhất là $$60$$ (nhưng trục đứng nên bắt đầu từ $$0$$). Nếu chọn mỗi vạch chia cách nhau **$$10$$ đôi** (từ $$0$$ đến $$110$$ gồm $$11$$ khoảng) hoặc **$$20$$ đôi** (từ $$0$$ đến $$120$$ gồm $$6$$ khoảng), các điểm dữ liệu $$60, 80, 90$$ nằm đúng giao điểm ô li, còn $$75$$ và $$108$$ rất dễ xác định.
</div>

## Ứng dụng

Biểu đồ đoạn thẳng là công cụ không thể thiếu khi cần theo dõi diễn biến theo thời gian:
- **Dự báo thời tiết và khí hậu:** Các đài khí tượng vẽ đường nhiệt độ, lượng mưa và độ ẩm từng giờ hoặc qua nhiều thập kỷ để cảnh báo sóng nhiệt, bão lũ hoặc biến đổi khí hậu.
- **Y tế và học tập:** Bác sĩ theo dõi biểu đồ cân nặng, chiều cao của trẻ em qua từng tháng; chính bạn cũng có thể vẽ biểu đồ đoạn thẳng ghi lại điểm kiểm tra hoặc số phút tự học mỗi ngày để thấy sự tiến bộ của bản thân.
- **Kinh tế và khoa học dữ liệu:** Biểu đồ giá vàng, tỉ giá ngoại tệ, lượng truy cập một trang web theo từng ngày đều dùng biểu đồ đoạn thẳng để phát hiện giờ cao điểm hay chu kỳ tăng giảm.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa biểu đồ đoạn thẳng theo dõi điểm Toán qua 4 học kì]({{ site.baseurl }}/public/images/chapter26/ex_15_03_line_graph.svg)

**Bài 1.** Điểm trung bình môn Toán của bạn An trong $$4$$ học kỳ liên tiếp là: HK1 lớp 6 ($$7{,}5$$), HK2 lớp 6 ($$8{,}0$$), HK1 lớp 7 ($$7{,}8$$), HK2 lớp 7 ($$8{,}6$$).
a) Trong khoảng nào điểm của An giảm, và giảm bao nhiêu điểm?
b) Tính mức tăng điểm từ HK1 lớp 7 lên HK2 lớp 7.

<details markdown="1">
<summary>Đáp án</summary>

a) Điểm của An giảm từ HK2 lớp 6 ($$8{,}0$$) sang HK1 lớp 7 ($$7{,}8$$), mức giảm là $$8{,}0 - 7{,}8 = 0{,}2$$ điểm.

b) Mức tăng từ HK1 lớp 7 lên HK2 lớp 7 là $$8{,}6 - 7{,}8 = 0{,}8$$ điểm.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Một biểu đồ đoạn thẳng biểu diễn số lượng sách bán được của một nhà sách từ năm 2021 đến năm 2025. Giữa năm 2022 và năm 2023, đoạn thẳng nối hai điểm dữ liệu nằm hoàn toàn song song với trục ngang. Điều đó cho biết thông tin gì về số sách bán được trong năm 2022 và năm 2023?

<details markdown="1">
<summary>Đáp án</summary>

Đoạn thẳng nằm ngang (song song với trục thời gian) nghĩa là tung độ của hai điểm bằng nhau: số lượng sách bán được năm 2023 **bằng đúng** số lượng sách bán được năm 2022 (không tăng, không giảm).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Giá một chiếc ba-lô học sinh ở tháng 9 là $$200\,000$$ đồng. Sang tháng 10, cửa hàng tăng giá thêm $$20\%$$. Đến tháng 11, cửa hàng lại giảm giá $$20\%$$ so với giá tháng 10.
a) Tính giá chiếc ba-lô ở tháng 10 và tháng 11.
b) Nếu vẽ biểu đồ đoạn thẳng biểu diễn giá ba-lô qua $$3$$ tháng ($$9, 10, 11$$), điểm ở tháng 11 cao hơn, thấp hơn hay bằng điểm ở tháng 9? Giải thích vì sao "tăng $$20\%$$ rồi giảm $$20\%$$" không quay về giá ban đầu.

<details markdown="1">
<summary>Đáp án</summary>

a) Giá tháng 10: $$200\,000 \cdot (1 + 20\%) = 240\,000$$ (đồng).
Giá tháng 11: $$240\,000 \cdot (1 - 20\%) = 240\,000 \cdot 0{,}8 = 192\,000$$ (đồng).

b) Điểm ở tháng 11 ($$192\,000$$) **thấp hơn** điểm ở tháng 9 ($$200\,000$$). Nguyên nhân là vì lần tăng $$20\%$$ tính trên nền giá cũ ($$200\,000$$ đồng, tăng $$40\,000$$), nhưng lần giảm $$20\%$$ lại tính trên nền giá mới cao hơn ($$240\,000$$ đồng, giảm tới $$48\,000$$).

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** Một hãng nước giải khát đăng hai biểu đồ đoạn thẳng về doanh thu từ năm 2023 ($$100$$ tỉ đồng) đến năm 2024 ($$105$$ tỉ đồng):
- *Biểu đồ A:* Trục đứng bắt đầu từ $$0$$ đến $$120$$, mỗi vạch cách nhau $$20$$ tỉ đồng.
- *Biểu đồ B:* Trục đứng bắt đầu từ $$98$$ đến $$106$$, mỗi vạch cách nhau $$1$$ tỉ đồng.

Nhìn bằng mắt thường, biểu đồ nào tạo cảm giác doanh thu tăng vọt mạnh mẽ hơn? Theo em, cách vẽ như Biểu đồ B có thể gây hiểu nhầm gì cho người xem?

<details markdown="1">
<summary>Đáp án</summary>

- **Biểu đồ B** tạo cảm giác đoạn thẳng dốc đứng lên gần hết khung hình, như thể doanh thu tăng gấp nhiều lần.
- Thực tế mức tăng chỉ là $$\dfrac{105 - 100}{100} \cdot 100\% = 5\%$$. Việc cắt trục đứng bắt đầu từ $$98$$ (không từ $$0$$) mà không có ký hiệu ngắt trục rõ ràng dễ phóng đại sự thay đổi nhỏ, đánh lừa cảm giác trực quan của người đọc.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Hãy tra cứu hoặc tự đo nhiệt độ tại nơi em sinh sống vào lúc $$7\text{h}, 10\text{h}, 13\text{h}, 16\text{h}, 19\text{h}$$ trong một ngày. Vẽ biểu đồ đoạn thẳng ra vở có chia vạch đều nhau trên hai trục, sau đó mô tả ngắn gọn khoảng thời gian nào nhiệt độ thay đổi nhanh nhất và giải thích nguyên nhân tự nhiên (như nắng lên hay mặt trời lặn).

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Khi nào nên chọn **biểu đồ đoạn thẳng** thay vì **biểu đồ hình quạt tròn**?

<details markdown="1">
<summary>Đáp án</summary>

Khi muốn theo dõi **sự thay đổi (xu hướng tăng, giảm) của một đại lượng theo thời gian**. (Biểu đồ hình quạt tròn chỉ dùng để thể hiện tỉ trọng các phần trong một tổng thể tại một thời điểm.)

</details>

**Bài tập 2 (Thông hiểu).** Lượng mưa (mm) tại một trạm đo từ tháng 5 đến tháng 9 lần lượt là: $$150; 210; 280; 310; 240$$. Trong khoảng thời gian nào lượng mưa tăng mạnh nhất và tổng lượng mưa $$5$$ tháng này là bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

- Độ tăng từng tháng: T5$$\to$$T6 ($$+60\text{ mm}$$), T6$$\to$$T7 ($$+70\text{ mm}$$), T7$$\to$$T8 ($$+30\text{ mm}$$), T8$$\to$$T9 ($$-70\text{ mm}$$).
  Lượng mưa tăng mạnh nhất từ **tháng 6 đến tháng 7** ($$+70\text{ mm}$$).
- Tổng lượng mưa $$5$$ tháng: $$150 + 210 + 280 + 310 + 240 = 1\,190\text{ mm}$$.

</details>

**Bài tập 3 (Vận dụng).** Doanh thu (triệu đồng) của một cửa hàng sách trong $$4$$ quý của năm 2025 là: Quý I ($$120$$), Quý II ($$100$$), Quý III ($$180$$), Quý IV ($$200$$). Tính tỷ lệ phần trăm tăng trưởng của Quý III so với Quý II.

<details markdown="1">
<summary>Đáp án</summary>

Mức tăng từ Quý II lên Quý III: $$180 - 100 = 80$$ triệu đồng.
Tỷ lệ phần trăm tăng trưởng so với Quý II: $$\dfrac{80}{100} \cdot 100\% = 80\%$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Biểu đồ đoạn thẳng** dùng trục ngang biểu diễn **thời gian** và trục đứng biểu diễn **giá trị đại lượng** với vạch chia đều nhau.
- Độ dốc của đoạn thẳng cho thấy tốc độ thay đổi: đi lên là **tăng**, nằm ngang là **không đổi**, đi xuống là **giảm**.
- Tỉ lệ phần trăm thay đổi từ $$y_1$$ sang $$y_2$$ được tính theo công thức $$\dfrac{y_2 - y_1}{y_1} \cdot 100\%$$ (lấy giá trị ban đầu $$y_1$$ làm mẫu số).
</div>
