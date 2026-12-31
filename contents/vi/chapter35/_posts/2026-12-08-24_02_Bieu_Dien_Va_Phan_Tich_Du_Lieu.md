---
layout: post
title: "Biểu diễn và phân tích dữ liệu"
chapter: '35'
order: 2
lang: vi
categories:
- chapter35
lesson_type: required
excerpt: "Cách lựa chọn biểu đồ phù hợp với mục đích phân tích và nhận diện biểu đồ bị bóp méo gây hiểu lầm."
---

Cùng một bảng số liệu, nếu vẽ biểu đồ cột bắt đầu từ $$0$$ sẽ cho thấy sự tăng nhẹ nhàng, nhưng chỉ cần cắt bỏ phần dưới và cho trục đứng bắt đầu từ $$95$$, một mức tăng $$2\%$$ nhỏ xíu bỗng trông như nhảy vọt gấp năm lần! Học cách **chọn biểu đồ đúng** và **đọc biểu đồ tỉnh táo** giúp ta trình bày thông tin rõ ràng và không bị đánh lừa bởi những con số.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- lựa chọn loại biểu đồ phù hợp nhất (biểu đồ tranh, cột, cột kép, hình quạt tròn, đoạn thẳng) cho từng mục đích phân tích;
- chuyển đổi chính xác dữ liệu giữa bảng thống kê và các dạng biểu đồ, đặc biệt là tính góc ở tâm của biểu đồ hình quạt tròn;
- phát hiện các yếu tố gây hiểu lầm trên biểu đồ (cắt gốc $$0$$, chia tỉ lệ trục không đều, phóng to diện tích hình vẽ sai tỉ lệ).

</div>

## Bài toán mở đầu

Hai cửa hàng bán sách trực tuyến cùng công bố mức độ hài lòng của khách hàng trong quý I: cửa hàng A đạt $$92\%$$, cửa hàng B đạt $$94\%$$. Khi đưa lên poster quảng cáo, cửa hàng B vẽ một biểu đồ cột trong đó trục đứng bắt đầu từ mốc $$90\%$$ thay vì $$0\%$$. Nhìn thoáng qua bức ảnh, cột của cửa hàng B cao gấp đôi cột của cửa hàng A, khiến nhiều khách hàng tưởng rằng chất lượng dịch vụ của họ vượt trội gấp đôi!

**Câu hỏi:** Tại sao một biểu đồ không hề viết sai số liệu lại có thể tạo ra ấn tượng sai lệch như vậy, và khi đứng trước một bảng dữ liệu, ta nên chọn dạng biểu đồ nào để vừa trung thực vừa dễ hiểu nhất?

## Trực giác và Khám phá

Bộ não con người tiếp nhận **hình ảnh** nhanh hơn rất nhiều so với việc đọc từng con số trong bảng. Khi nhìn biểu đồ, mắt ta tự động so sánh ba yếu tố hình học:
1. **Chiều cao** (ở biểu đồ cột);
2. **Độ dốc** của đường nối (ở biểu đồ đoạn thẳng);
3. **Diện tích hoặc góc ở tâm** (ở biểu đồ hình quạt tròn và biểu đồ tranh).

Chính vì mắt tin vào hình học trước khi kịp đọc trục số, mọi biểu đồ tốt đều phải tuân theo một nguyên tắc vàng: **tỉ lệ hình học trên hình vẽ phải khớp đúng với tỉ lệ số học trong bảng dữ liệu**. Nếu số lượng gấp $$1{,}05$$ lần thì cột chỉ được cao gấp $$1{,}05$$ lần; nếu thời gian trôi qua $$5$$ năm thì khoảng cách ngang phải rộng gấp $$5$$ lần khoảng cách $$1$$ năm.

Bên cạnh tính trung thực, mỗi loại biểu đồ sinh ra để kể một "câu chuyện" khác nhau. Nếu bạn muốn xem một đại lượng tăng giảm thế nào qua từng tháng, nối các điểm thành một đường liền mạch (biểu đồ đoạn thẳng) sẽ giúp mắt thấy ngay xu hướng lên xuống. Ngược lại, nếu bạn muốn biết lớp mình dành bao nhiêu phần trăm quỹ cho từng khoản chi, một hình tròn chia thành các miếng bánh (biểu đồ hình quạt tròn) sẽ cho thấy ngay miếng nào chiếm gần nửa chiếc bánh.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Lựa chọn biểu đồ phù hợp với mục đích phân tích).**

| Mục tiêu trình bày | Loại biểu đồ nên chọn | Ghi chú sử dụng |
|---|---|---|
| Trình bày số lượng đơn giản, trực quan cho trẻ em hoặc truyền thông | **Biểu đồ tranh** | Dùng khi số lượng tròn, dễ quy ước mỗi biểu tượng ứng với một số đơn vị cố định |
| So sánh số lượng giữa các nhóm độc lập | **Biểu đồ cột** | Trục đứng phải bắt đầu từ $$0$$ để giữ đúng tỉ lệ chiều cao |
| So sánh song song hai bộ dữ liệu trên cùng các đối tượng | **Biểu đồ cột kép** | Mỗi đối tượng có $$2$$ cột đứng cạnh nhau kèm chú giải màu rõ ràng |
| Thể hiện tỉ trọng (%) các thành phần trong một tổng thể | **Biểu đồ hình quạt tròn** | Tổng tỉ lệ các hình quạt phải đúng bằng $$100\%$$ (góc ở tâm tổng cộng $$360^\circ$$) |
| Theo dõi xu hướng thay đổi liên tục theo thời gian | **Biểu đồ đoạn thẳng** | Khoảng cách trên trục thời gian phải chia tỉ lệ đều theo đúng số năm/tháng |

</div>

<div class="textbook-statement" markdown="1">
**Quy tắc (Chuyển đổi bảng số liệu sang biểu đồ hình quạt tròn).**
Cho bảng thống kê có tổng cộng $$N$$ đối tượng, trong đó nhóm thứ $$i$$ có tần số là $$f_i$$. Khi biểu diễn nhóm này trên biểu đồ hình quạt tròn:
- **Tỉ lệ phần trăm:** $$p_i = \dfrac{f_i}{N} \cdot 100\%$$.
- **Số đo góc ở tâm hình quạt:**
  $$\alpha_i = \dfrac{f_i}{N} \cdot 360^\circ = p_i\% \cdot 360^\circ.$$
Kiểm tra lại: tổng các góc $$\alpha_1 + \alpha_2 + \cdots + \alpha_m = 360^\circ$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Ba cái bẫy hay gặp trên biểu đồ gây hiểu lầm:**
1. **Trục đứng không bắt đầu từ $$0$$:** cắt bỏ phần gốc làm phóng đại mức chênh lệch giữa các cột.
2. **Khoảng chia thời gian trên trục ngang không đều:** đặt các mốc $$2020, 2021, 2025$$ cách đều nhau làm sai lệch độ dốc và tốc độ tăng trưởng trên biểu đồ đoạn thẳng.
3. **Phóng to hình ảnh theo cả chiều rộng lẫn chiều cao:** trên biểu đồ tranh hoặc biểu tượng 2D, nếu số lượng gấp $$k$$ lần mà ta phóng to cả chiều cao lẫn chiều rộng gấp $$k$$ lần, **diện tích** hình vẽ sẽ phóng đại lên tới $$k^2$$ lần!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Lập bảng tính góc cho biểu đồ hình quạt tròn).**
Kết quả xếp loại học lực cuối năm của $$40$$ học sinh lớp 8A gồm: Tốt ($$12$$ bạn), Khá ($$18$$ bạn), Đạt ($$8$$ bạn), Chưa đạt ($$2$$ bạn). Hãy chọn loại biểu đồ thích hợp để thể hiện cơ cấu học lực và tính số đo góc ở tâm của từng hình quạt.

**Lời giải:**
- Để thể hiện **tỉ trọng (cơ cấu)** từng mức học lực trong cả lớp, ta chọn **biểu đồ hình quạt tròn**.
- Tổng số học sinh: $$N = 12 + 18 + 8 + 2 = 40$$.
- Tính tỉ lệ phần trăm và góc ở tâm từng nhóm:
  - **Tốt:** $$\dfrac{12}{40} = 30\% \implies \alpha_1 = 30\% \cdot 360^\circ = 108^\circ$$.
  - **Khá:** $$\dfrac{18}{40} = 45\% \implies \alpha_2 = 45\% \cdot 360^\circ = 162^\circ$$.
  - **Đạt:** $$\dfrac{8}{40} = 20\% \implies \alpha_3 = 20\% \cdot 360^\circ = 72^\circ$$.
  - **Chưa đạt:** $$\dfrac{2}{40} = 5\% \implies \alpha_4 = 5\% \cdot 360^\circ = 18^\circ$$.
- Kiểm tra lại: $$30\% + 45\% + 20\% + 5\% = 100\%$$ và $$108^\circ + 162^\circ + 72^\circ + 18^\circ = 360^\circ$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Định lượng mức độ bóp méo khi cắt gốc $$0$$).**
Doanh thu của một công ti năm 2024 là $$100$$ tỉ đồng và năm 2025 là $$105$$ tỉ đồng. Nếu một biểu đồ cột bắt đầu trục đứng ở mốc $$98$$ tỉ đồng:
- Chiều cao biểu kiến trên hình của cột 2024 là $$100 - 98 = 2$$ đơn vị; cột 2025 là $$105 - 98 = 7$$ đơn vị.
- Tỉ lệ chiều cao nhìn bằng mắt:
  $$\dfrac{7}{2} = 3{,}5 \text{ (lần)}.$$
- Trong khi tỉ lệ thực tế giữa hai năm chỉ là:
  $$\dfrac{105}{100} = 1{,}05 \text{ (tức tăng } 5\%\text{)}.$$
Như vậy, chỉ bằng thao tác cắt gốc từ $$0$$ lên $$98$$, mức tăng $$5\%$$ đã bị phóng đại thành cảm giác tăng gấp $$3{,}5$$ lần!
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bẫy diện tích trong biểu đồ tranh phóng đại 2 chiều).**
Trong chiến dịch *Trường học xanh*, tổ 1 trồng được $$20$$ cây và tổ 2 trồng được $$60$$ cây (gấp $$3$$ lần tổ 1). Người vẽ dùng biểu tượng một cái cây hình chữ nhật có kích thước $$1\text{ cm} \times 1\text{ cm}$$ cho tổ 1. Để minh họa cho tổ 2, người đó không xếp $$3$$ cái cây giống nhau mà vẽ một cái cây lớn cao gấp $$3$$ lần và rộng gấp $$3$$ lần ($$3\text{ cm} \times 3\text{ cm}$$). Hãy tính tỉ lệ diện tích giữa hai hình vẽ.

**Lời giải:**
- Diện tích biểu tượng của tổ 1: $$1 \times 1 = 1\text{ cm}^2$$.
- Diện tích biểu tượng của tổ 2: $$3 \times 3 = 9\text{ cm}^2$$.
- Tỉ lệ diện tích trên hình vẽ là $$\dfrac{9}{1} = 9$$ lần, trong khi số cây thực tế của tổ 2 chỉ gấp $$\dfrac{60}{20} = 3$$ lần tổ 1.
- Cách vẽ đúng là giữ nguyên kích thước mỗi biểu tượng và lặp lại $$3$$ lần (hoặc dùng biểu đồ cột có cùng độ rộng).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Sai lệch xu hướng do chia trục thời gian không đều).**
Một biểu đồ đoạn thẳng biểu diễn số lượng thành viên của một câu lạc bộ qua các năm $$2018$$, $$2019$$ và $$2024$$ với số lượng lần lượt là $$20$$, $$25$$ và $$50$$ bạn. Trên trục ngang, người vẽ đặt ba mốc $$2018$$, $$2019$$, $$2024$$ cách đều nhau $$2\text{ cm}$$. Hãy chỉ ra sự hiểu lầm mà cách vẽ này gây ra.

**Lời giải:**
- Giai đoạn $$2018 \to 2019$$ (chỉ $$1$$ năm) tăng thêm $$25 - 20 = 5$$ bạn (tốc độ $$5$$ bạn/năm).
- Giai đoạn $$2019 \to 2024$$ (tới $$5$$ năm) tăng thêm $$50 - 25 = 25$$ bạn (tốc độ trung bình cũng là $$\dfrac{25}{5} = 5$$ bạn/năm).
- Tốc độ tăng trưởng thực tế ở hai giai đoạn là **như nhau** ($$5$$ bạn/năm). Tuy nhiên, do đặt mốc $$2019$$ và $$2024$$ cách nhau chỉ $$2\text{ cm}$$ bằng đúng khoảng cách $$1$$ năm trước đó, đoạn thẳng giai đoạn $$2019 \to 2024$$ dựng đứng gấp $$5$$ lần độ dốc thực, khiến người xem tưởng câu lạc bộ vừa có một bước nhảy vọt đột biến!
</div>

## Ứng dụng

Kĩ năng chọn biểu đồ và đọc biểu đồ phản biện được dùng hằng ngày trong nhiều lĩnh vực:

- **Báo chí và truyền thông dữ liệu:** Các tờ báo uy tín dùng biểu đồ đường (đoạn thẳng) có trục thời gian đều nhau để theo dõi diễn biến giá vàng, lượng mưa hay chỉ số ô nhiễm không khí qua từng tháng.
- **Kiểm chứng thông tin (Fact-checking):** Khi xem quảng cáo, bài đăng mạng xã hội về "doanh thu tăng vọt" hay "tỉ lệ ủng hộ áp đảo", người đọc có tư duy phản biện luôn kiểm tra ngay ba điểm: *Trục đứng có bắt đầu từ $$0$$ không? Khoảng cách các năm trên trục ngang có đều không? Tổng các phần trên biểu đồ tròn có đủ $$100\%$$ không?*
- **Quản trị và học tập:** Trong các dự án nhóm, dùng biểu đồ cột kép giúp so sánh rõ ràng kết quả trước và sau khi áp dụng một phương pháp học tập mới.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa biểu đồ hình quạt tròn khảo sát trái cây yêu thích]({{ site.baseurl }}/public/images/chapter35/ex_24_02_fruit_pie.svg)

Kết quả khảo sát $$50$$ học sinh về loại trái cây yêu thích nhất thu được: Cam ($$15$$ bạn), Táo ($$20$$ bạn), Xoài ($$10$$ bạn), Dưa hấu ($$5$$ bạn). Hãy tính tỉ lệ phần trăm và số đo góc ở tâm của từng loại trái cây để vẽ biểu đồ hình quạt tròn.

<details markdown="1">
<summary>Đáp án</summary>

Tổng số học sinh: $$N = 15 + 20 + 10 + 5 = 50$$.
- **Cam:** $$\dfrac{15}{50} = 30\%$$, góc ở tâm $$= 30\% \cdot 360^\circ = 108^\circ$$.
- **Táo:** $$\dfrac{20}{50} = 40\%$$, góc ở tâm $$= 40\% \cdot 360^\circ = 144^\circ$$.
- **Xoài:** $$\dfrac{10}{50} = 20\%$$, góc ở tâm $$= 20\% \cdot 360^\circ = 72^\circ$$.
- **Dưa hấu:** $$\dfrac{5}{50} = 10\%$$, góc ở tâm $$= 10\% \cdot 360^\circ = 36^\circ$$.

Kiểm tra: $$30\% + 40\% + 20\% + 10\% = 100\%$$ và $$108^\circ + 144^\circ + 72^\circ + 36^\circ = 360^\circ$$.

</details>

### Bậc 2: Hiểu khái niệm

Nên chọn loại biểu đồ nào cho mỗi mục đích sau và giải thích ngắn gọn vì sao:
a) Theo dõi nhiệt độ trung bình hằng tháng tại Thành phố Hồ Chí Minh từ tháng 1 đến tháng 12.
b) So sánh tỉ lệ phần trăm thời gian trong một ngày ($$24$$ giờ) của một học sinh dành cho ngủ, học tập, giải trí và sinh hoạt khác.
c) So sánh số huy chương Vàng và Bạc của $$5$$ đoàn thể thao trong hội khỏe Phù Đổng.

<details markdown="1">
<summary>Đáp án</summary>

- a) **Biểu đồ đoạn thẳng:** dùng để quan sát sự thay đổi và xu hướng lên xuống liên tục theo mốc thời gian các tháng.
- b) **Biểu đồ hình quạt tròn:** thể hiện cơ cấu phần trăm các phần trong cùng một tổng thể ($$24$$ giờ $$= 100\%$$).
- c) **Biểu đồ cột kép:** cần so sánh song song hai bộ số liệu (huy chương Vàng và huy chương Bạc) trên cùng $$5$$ đối tượng là $$5$$ đoàn thể thao.

</details>

### Bậc 3: Phân tích và Chứng minh

Một biểu đồ tranh dùng hình vuông có cạnh $$a$$ để biểu diễn đại lượng $$A$$. Khi biểu diễn đại lượng $$B$$ lớn gấp $$k$$ lần $$A$$ ($$k > 0$$), một người đã vẽ hình vuông có cạnh bằng $$k \cdot a$$.
a) Chứng minh rằng diện tích hình biểu diễn $$B$$ lớn gấp $$k^2$$ lần diện tích hình biểu diễn $$A$$.
b) Áp dụng tính tỉ lệ diện tích sai lệch khi $$k = 2{,}5$$.

<details markdown="1">
<summary>Đáp án</summary>

a) Diện tích hình vuông biểu diễn $$A$$ là $$S_A = a^2$$.
Diện tích hình vuông biểu diễn $$B$$ là $$S_B = (k \cdot a)^2 = k^2 \cdot a^2$$.
Suy ra tỉ số diện tích là:
$$\dfrac{S_B}{S_A} = \dfrac{k^2 \cdot a^2}{a^2} = k^2.$$
b) Khi $$k = 2{,}5$$, giá trị thực chỉ gấp $$2{,}5$$ lần nhưng diện tích hình vẽ gấp tới $$2{,}5^2 = 6{,}25$$ lần.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Một trang tin đăng biểu đồ đoạn thẳng về giá điện trung bình qua các năm $$2015, 2020, 2021, 2022$$ và đặt khoảng cách giữa bốn mốc năm này trên trục ngang đều bằng nhau (mỗi khoảng cách $$1\text{ cm}$$).
a) Cách vẽ trên mắc lỗi gì?
b) Nếu đoạn $$2015 \to 2020$$ tăng $$100$$ đồng và đoạn $$2021 \to 2022$$ cũng tăng $$100$$ đồng, hình vẽ sẽ khiến người đọc hiểu nhầm điều gì và phải sửa trục ngang như thế nào cho trung thực?

<details markdown="1">
<summary>Đáp án</summary>

- a) Mắc lỗi **chia khoảng thời gian trên trục ngang không đều**: khoảng đầu dài $$5$$ năm ($$2015 \to 2020$$) nhưng lại được vẽ ngắn bằng đúng khoảng $$1$$ năm ($$2020 \to 2021$$ và $$2021 \to 2022$$).
- b) Trên hình vẽ, hai đoạn đều đi lên với độ cao bằng nhau trên cùng bề ngang $$1\text{ cm}$$, khiến người xem tưởng tốc độ tăng giá ở cả hai giai đoạn là giống nhau; thực tế giai đoạn $$2021 \to 2022$$ tăng nhanh gấp $$5$$ lần giai đoạn $$2015 \to 2020$$ (tính theo mức tăng mỗi năm).
- **Cách sửa:** giữ đúng tỉ lệ trục thời gian (nếu $$1$$ năm ứng với $$1\text{ cm}$$ thì khoảng $$2015 \to 2020$$ phải dài $$5\text{ cm}$$).

</details>

### Bậc 5: Khám phá mở rộng

Hãy chọn một bảng số liệu thật gồm $$3$$ đến $$4$$ nhóm (ví dụ: điểm trung bình các môn học kì I của bạn, hoặc số lượng rác thải nhựa lớp bạn thu gom được trong $$4$$ tuần). Hãy thử phác thảo ra giấy **hai** biểu đồ cột cho cùng bảng số liệu đó: một biểu đồ trung thực bắt đầu từ $$0$$, và một biểu đồ cố tình cắt gốc $$0$$ để "thổi phồng" sự chênh lệch. Quan sát cảm giác thị giác khác biệt giữa hai hình vẽ.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Nên chọn biểu đồ nào để biểu diễn: a) Tỷ lệ phần trăm các loại khí trong không khí; b) Sự thay đổi số người dùng internet ở Việt Nam từ 2015 đến 2025?

<details markdown="1">
<summary>Đáp án</summary>

a) Biểu đồ hình quạt tròn.
b) Biểu đồ đoạn thẳng (theo dõi xu hướng qua các năm).

</details>

**Bài tập 2 (Thông hiểu).** Một biểu đồ cột vẽ doanh số tháng 1 ($$50$$ triệu) và tháng 2 ($$60$$ triệu), nhưng người vẽ cho trục đứng bắt đầu từ $$40$$ triệu. Tỷ lệ chiều cao trên hình vẽ giữa tháng 2 và tháng 1 là bao nhiêu, trong khi tỷ lệ thực tế là bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

- Trên hình vẽ: $$\dfrac{60 - 40}{50 - 40} = \dfrac{20}{10} = 2$$ (cao gấp $$2$$ lần).
- Thực tế: $$\dfrac{60}{50} = 1{,}2$$ (chỉ nhiều hơn $$20\%$$).

</details>

**Bài tập 3 (Vận dụng).** Để so sánh điểm trung bình $$4$$ môn (Toán, Văn, Anh, KHTN) của học kì I và học kì II của lớp 8A, nên dùng loại biểu đồ nào và cần vẽ mấy trục?

<details markdown="1">
<summary>Đáp án</summary>

Nên dùng **biểu đồ cột kép** (mỗi môn gồm $$2$$ cột đứng cạnh nhau cho HK I và HK II, có màu khác nhau và chú giải rõ), vẽ trên hệ $$2$$ trục vuông góc (trục ngang ghi tên $$4$$ môn, trục đứng ghi điểm số từ $$0$$ đến $$10$$).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Chọn biểu đồ theo mục đích: **cột** (so sánh nhóm), **cột kép** (so sánh $$2$$ bộ dữ liệu), **quạt tròn** (cơ cấu %), **đoạn thẳng** (xu hướng theo thời gian).
- Với biểu đồ hình quạt tròn, số đo góc ở tâm của nhóm chiếm $$p\%$$ là $$\alpha = p\% \cdot 360^\circ$$.
- Luôn kiểm tra **gốc $$0$$**, **độ đều của vạch chia thời gian** và **tỉ lệ diện tích hình vẽ** trước khi tin vào ấn tượng thị giác của biểu đồ.

</div>
