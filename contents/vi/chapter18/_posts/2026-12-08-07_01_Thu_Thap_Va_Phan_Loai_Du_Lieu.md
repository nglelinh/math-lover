---
layout: post
title: "Thu thập và phân loại dữ liệu"
chapter: '18'
order: 1
lang: vi
categories:
- chapter18
lesson_type: required
excerpt: "Cách thu thập dữ liệu qua quan sát, phỏng vấn, phân loại dữ liệu số liệu và dữ liệu chữ, kiểm tra tính hợp lí."
---

Trước khi vẽ biểu đồ hay đưa ra kết luận, người làm thống kê phải thu thập thông tin thô — từ chiều cao học sinh cả lớp đến món ăn yêu thích. Nhưng không phải mọi thông tin ghi lại đều là số, và cũng có những dữ liệu bị ghi sai cần lọc bỏ.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nêu được một số phương pháp thu thập dữ liệu phổ biến (quan sát, lập phiếu hỏi, đo đạc, tìm từ nguồn tin cậy);
- phân biệt **dữ liệu là số (số liệu)** và **dữ liệu không phải là số**;
- phát hiện dữ liệu không hợp lí (sai định dạng, vượt quá giới hạn thực tế, không nhất quán về tổng hoặc phần trăm);
- đánh giá bước đầu tính đại diện của một mẫu dữ liệu thu thập được.

</div>

## Bài toán mở đầu

Cuối học kì, lớp 6A chuẩn bị tổ chức chuyến dã ngoại kết hợp hoạt động ngoại khóa. Cô giáo chủ nhiệm nhờ tổ trưởng An thu thập thông tin của $$36$$ bạn trong lớp để ban tổ chức đặt áo đồng phục, chuẩn bị suất ăn trưa và sắp xếp xe đưa đón. An phát phiếu khảo sát gồm bốn mục: cân nặng ($$\text{kg}$$), món ăn trưa yêu thích, số quyển sách mang theo để trao đổi và số thứ tự của bạn trong danh sách lớp.

Khi thu phiếu về, An bắt gặp nhiều tình huống trớ trêu: có bạn ghi cân nặng là `420 kg`, có bạn ghi `-38`, có bạn điền món ăn là `12345`, lại có bạn ghi cùng lúc hai món dù phiếu yêu cầu chọn một món. Ngoài ra, An còn băn khoăn không biết có thể tính "trung bình cộng" của số thứ tự trên danh sách lớp hay không.

**Câu hỏi:** Làm thế nào để phân loại rạch ròi các loại thông tin thu được và phát hiện nhanh những dữ liệu vô lí trước khi đưa vào bảng thống kê?

## Trực giác và Khám phá

Mỗi câu hỏi khảo sát sinh ra một mảnh thông tin gọi là **dữ liệu**. Tuy nhiên, bản chất của các mảnh dữ liệu này không giống nhau. Nếu hỏi "Hôm nay lớp 6A có bao nhiêu bạn đi xe đạp?", câu trả lời là những con số đếm được và ta hoàn toàn có thể cộng, trừ hay tính trung bình. Ngược lại, nếu hỏi "Bạn thích đi xe đạp, đi bộ hay đi xe buýt?", câu trả lời là tên phương tiện — ta có thể đếm xem mỗi lựa chọn xuất hiện bao nhiêu lần, nhưng không thể lấy `"Xe đạp"` cộng với `"Đi bộ"` rồi chia đôi!

Tương tự, khi nhìn thấy một con số như `420 kg` cho cân nặng của một học sinh lớp 6, trực giác thực tế lập tức báo động cho ta biết đó là lỗi ghi chép (nhiều khả năng gõ thừa chữ số $$0$$ từ `42 kg`). Việc kiểm tra dữ liệu thô giống như bước "nhặt sạn" trước khi nấu cơm: nếu dữ liệu đầu vào sai lệch, mọi biểu đồ hay kết luận rút ra phía sau đều mất giá trị.

Cuối cùng, **cách thu thập** cũng quan trọng không kém nội dung ghi lại. Nếu muốn biết toàn trường thích ăn món gì nhất mà chỉ hỏi các bạn trong câu lạc bộ Bóng rổ ngay sau giờ tập, kết quả rất dễ nghiêng về những món nhiều năng lượng và không phản ánh đúng sở thích chung của cả trường. Một mẫu khảo sát tốt cần bao phủ được nhiều nhóm khác nhau.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Dữ liệu và hai loại dữ liệu cơ bản).**
Thông tin thu thập được dưới dạng chữ, số, hình ảnh,… phục vụ cho việc thống kê gọi chung là **dữ liệu**. Dựa vào khả năng thực hiện phép tính số học, dữ liệu thường được chia thành hai loại:

- **Dữ liệu là số (số liệu / dữ liệu định lượng):** biểu diễn bằng các con số đo đạc hoặc đếm được, có thể thực hiện phép cộng, trừ, so sánh hơn kém và tính trung bình (ví dụ: chiều cao $$152\text{ cm}$$, số quyển sách $$4$$, thời gian chạy $$15\text{ giây}$$).
- **Dữ liệu không phải là số (dữ liệu định tính):** biểu diễn bằng chữ, tên gọi, kí hiệu hoặc mức độ phân loại (ví dụ: môn thể thao yêu thích `"Bóng đá"`, phương tiện đi học `"Xe buýt"`, mức độ hài lòng `"Tốt"`). Trong nhóm này có những dữ liệu **có thể sắp thứ tự** (như xếp loại *Tốt, Khá, Đạt, Chưa đạt*) và những dữ liệu **không có thứ tự tự nhiên** (như màu sắc, tên tỉnh thành).
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc 1 (Các phương pháp thu thập dữ liệu phổ biến).**
Tùy vào câu hỏi nghiên cứu, ta có thể chọn một trong bốn cách thu thập dữ liệu sau:

1. **Quan sát trực tiếp:** nhìn và ghi nhận sự việc đang diễn ra (ví dụ: đếm số xe đi qua cổng trường trong $$15$$ phút).
2. **Đo đạc hoặc làm thí nghiệm:** dùng dụng cụ đo (thước, cân, đồng hồ bấm giây) hoặc thực hiện phép thử lặp lại.
3. **Lập phiếu hỏi hoặc phỏng vấn:** hỏi trực tiếp hoặc phát bảng câu hỏi cho người tham gia khảo sát.
4. **Thu thập từ nguồn có sẵn:** tra cứu sách báo, niên giám thống kê, cổng thông tin chính thống (như Tổng cục Thống kê, website của nhà trường).
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc 2 (Tiêu chí kiểm tra tính hợp lí của dữ liệu).**
Khi rà soát một bảng dữ liệu thô, ta đối chiếu theo bốn tiêu chí:

1. **Đúng định dạng câu hỏi:** hỏi tên phường/xã thì giá trị phải là chữ tên địa phương, không thể là số điện thoại hay ngày sinh.
2. **Nằm trong phạm vi thực tế:** tuổi học sinh lớp 6 không thể là $$150$$, cân nặng không thể âm hoặc lên tới hàng trăm ki-lô-gam, số học sinh vắng không thể vượt quá sĩ số lớp.
3. **Nhất quán về tổng và tỉ lệ:** nếu các nhóm không trùng nhau và bao phủ toàn bộ đối tượng khảo sát, tổng số lượng các nhóm phải bằng đúng kích thước mẫu, và tổng tỉ lệ phần trăm phải bằng $$100\%$$.
4. **Tính đại diện của mẫu:** đối tượng được hỏi phải phản ánh đa dạng các nhóm trong tập hợp cần tìm hiểu, tránh chỉ tập trung vào một nhóm đặc thù.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp.**
Không phải mọi thông tin viết bằng chữ số đều là **số liệu**! Các con số dùng để *định danh* hoặc *đánh mã* — như số báo danh `012`, số điện thoại `0912345678`, mã bưu chính `700000`, hay số áo cầu thủ `10` — thực chất là **dữ liệu không phải là số** (dù viết bằng chữ số), vì việc cộng hay tính trung bình cộng hai số điện thoại hoàn toàn vô nghĩa.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Phân loại dữ liệu trong phiếu khảo sát).**
Trong phiếu khảo sát học sinh lớp 6A thu được các cột thông tin sau:

1. Số anh chị em trong gia đình: `1, 2, 0, 1, 3`.
2. Phương tiện đi học: `Xe đạp, Đi bộ, Xe buýt`.
3. Số thứ tự trên danh sách lớp: `01, 02, 03, 04, 05`.
4. Cân nặng ($$\text{kg}$$): `42,5; 45,0; 39,8; 41,2`.

*Giải.*
- Mục (1) và (4) là **dữ liệu là số (số liệu)** vì các con số biểu thị số lượng đếm được hoặc kết quả đo đạc, có thể tính tổng hay trung bình cộng.
- Mục (2) là **dữ liệu không phải là số** vì biểu diễn bằng tên gọi.
- Mục (3) tuy viết bằng chữ số nhưng chỉ dùng làm mã đánh số thứ tự danh sách (tính trung bình cộng số thứ tự không mang ý nghĩa thực tế), nên xét về bản chất thống kê đây là **dữ liệu định danh (không phải số liệu đo đếm)**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phát hiện dữ liệu vượt phạm vi thực tế và tính lại trung bình).**
Bảng ghi lại chiều cao (đơn vị $$\text{cm}$$) của $$6$$ học sinh lớp 6: `145; 152; 1480; 149; -150; 154`.
Hãy chỉ ra các giá trị không hợp lí và tính chiều cao trung bình của các giá trị hợp lệ còn lại.

*Giải.*
- Hai giá trị không hợp lí là `1480` (lớn bất thường đối với chiều cao con người, có thể do gõ thừa chữ số $$0$$ từ $$148\text{ cm}$$) và `-150` (chiều cao không thể là số âm).
- Bốn giá trị hợp lệ là `145; 152; 149; 154`.
- Chiều cao trung bình của $$4$$ bạn hợp lệ là:

$$\dfrac{145 + 152 + 149 + 154}{4} = \dfrac{600}{4} = 150\text{ (cm)}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Kiểm tra tính nhất quán về tổng và phần trăm).**
Lớp 6C có $$40$$ học sinh. Mỗi bạn được chọn đúng $$1$$ loại sách yêu thích nhất. Bạn lớp trưởng tổng hợp bảng sau:

| Loại sách | Truyện tranh | Khoa học | Văn học | Kĩ năng |
|---|---|---|---|---|
| **Số bạn chọn** | $$18$$ | $$10$$ | $$8$$ | $$7$$ |

a) Dữ liệu trên có hợp lí không? Vì sao?
b) Sau khi kiểm tra lại phiếu, lớp trưởng phát hiện mình đếm nhầm mục Truyện tranh thành $$18$$ thay vì $$15$$. Hãy kiểm tra lại tổng số bạn và tính tỉ lệ phần trăm của từng loại sách sau khi sửa.

*Giải.*
a) Tổng số lượt chọn ban đầu là:

$$18 + 10 + 8 + 7 = 43 \ne 40.$$

Vì mỗi học sinh chỉ chọn đúng $$1$$ loại sách nên tổng phải bằng $$40$$. Vậy dữ liệu ban đầu **chưa hợp lí** (bị thừa $$3$$ lượt).

b) Sau khi sửa Truyện tranh từ $$18$$ thành $$15$$, tổng số bạn chọn là:

$$15 + 10 + 8 + 7 = 40\text{ (hợp lí)}.$$

Tỉ lệ phần trăm từng loại sách là:
- Truyện tranh: $$\dfrac{15}{40} \cdot 100\% = 37{,}5\%$$.
- Khoa học: $$\dfrac{10}{40} \cdot 100\% = 25\%$$.
- Văn học: $$\dfrac{8}{40} \cdot 100\% = 20\%$$.
- Kĩ năng: $$\dfrac{7}{40} \cdot 100\% = 17{,}5\%$$.

Kiểm tra tổng phần trăm: $$37{,}5\% + 25\% + 20\% + 17{,}5\% = 100\%$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Đánh giá tính đại diện của phương pháp thu thập).**
Để tìm hiểu xem học sinh toàn trường có thích tham gia câu lạc bộ Tin học hay không, bạn Nam đứng ở cửa phòng thực hành Tin học và phỏng vấn $$20$$ bạn vừa bước ra. Cách làm của Nam có đảm bảo tính đại diện không? Nên sửa thế nào?

*Giải.*
Cách làm của Nam **không đảm bảo tính đại diện** vì những bạn đang ở phòng thực hành Tin học vốn đã có hứng thú hoặc nhu cầu với môn Tin học, dẫn đến tỉ lệ "thích" bị đẩy lên cao hơn thực tế toàn trường. Để mẫu đại diện tốt hơn, Nam nên chọn ngẫu nhiên khoảng $$5$$–$$10$$ bạn ở mỗi lớp thuộc đủ các khối $$6, 7, 8, 9$$ tại sân trường vào giờ ra chơi.
</div>

## Ứng dụng

Việc thu thập, phân loại và làm sạch dữ liệu là bước khởi đầu không thể thiếu trong đời sống và khoa học hiện đại:

- **Điều tra dân số và quy hoạch đô thị:** Tổng cục Thống kê thu thập đồng thời số liệu (tuổi, thu nhập, số nhân khẩu) và dữ liệu không phải số (nghề nghiệp, tỉnh thành, trình độ học vấn) để hoạch định xây dựng trường học, bệnh viện.
- **Cảm biến và dự báo thời tiết:** Các trạm khí tượng tự động đo nhiệt độ, lượng mưa từng giờ. Hệ thống phần mềm luôn có bộ lọc kiểm tra tính hợp lí để loại bỏ ngay các tín hiệu nhiễu vô lí (như nhiệt độ $$-90^\circ\text{C}$$ hay $$+120^\circ\text{C}$$ tại vùng nhiệt đới) trước khi đưa vào mô hình dự báo.
- **Khoa học dữ liệu:** Trong thực tế phân tích dữ liệu, bước kiểm tra định dạng, phát hiện giá trị âm vô lí và chuẩn hóa phân loại (gọi là *làm sạch dữ liệu*) thường chiếm hơn một nửa thời gian của dự án trước khi có thể vẽ biểu đồ hay huấn luyện mô hình.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa phân loại dữ liệu là số và không phải là số]({{ site.baseurl }}/public/images/chapter18/ex_07_01_data_types.svg)

**Bài 1.** Phân loại các dữ liệu sau thành **dữ liệu là số (số liệu)** hoặc **dữ liệu không phải là số**:
a) Nhiệt độ cao nhất trong ngày tại Hà Nội ($$\,^\circ\text{C}$$): `28; 30; 31; 27`.
b) Tên các dòng sông lớn ở Việt Nam: `Sông Hồng, Sông Mê Kông, Sông Đồng Nai`.
c) Mã số học sinh trên thẻ thư viện: `HS015, HS042, HS108`.
d) Thời gian tự học ở nhà mỗi tối (phút): `90; 120; 75; 105`.

<details markdown="1">
<summary>Đáp án</summary>

a) Dữ liệu là số (số liệu).
b) Dữ liệu không phải là số.
c) Dữ liệu không phải là số (dữ liệu định danh/mã).
d) Dữ liệu là số (số liệu).

</details>

**Bài 2.** Một bảng khảo sát $$50$$ học sinh về màu áo đồng phục yêu thích thu được kết quả: Xanh dương ($$22$$), Trắng ($$15$$), Đỏ ($$8$$), Vàng ($$5$$). Hãy tính tỉ lệ phần trăm của từng màu và kiểm tra xem tổng phần trăm có bằng $$100\%$$ hay không.

<details markdown="1">
<summary>Đáp án</summary>

Tổng số bạn: $$22 + 15 + 8 + 5 = 50$$.
- Xanh dương: $$\dfrac{22}{50} \cdot 100\% = 44\%$$.
- Trắng: $$\dfrac{15}{50} \cdot 100\% = 30\%$$.
- Đỏ: $$\dfrac{8}{50} \cdot 100\% = 16\%$$.
- Vàng: $$\dfrac{5}{50} \cdot 100\% = 10\%$$.
Tổng phần trăm: $$44\% + 30\% + 16\% + 10\% = 100\%$$ (nhất quán và hợp lí).

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Hãy chỉ ra phương pháp thu thập dữ liệu phù hợp nhất cho mỗi tình huống sau:
a) Muốn biết chiều cao chính xác của các bạn trong tổ $$1$$.
b) Muốn biết số lượng học sinh lớp 6 đi học muộn trong tuần này.
c) Muốn biết diện tích các tỉnh thành ở Việt Nam năm vừa qua.

<details markdown="1">
<summary>Đáp án</summary>

a) Đo đạc trực tiếp bằng thước đo chiều cao.
b) Quan sát trực tiếp và ghi chép tại cổng trường hoặc sổ đầu bài mỗi ngày.
c) Tìm kiếm từ nguồn tin cậy có sẵn (niên giám thống kê, cổng thông tin của Tổng cục Thống kê).

</details>

**Bài 4.** Trong một bảng khảo sát có cột "Xếp loại học lực" gồm các giá trị: `Tốt, Khá, Đạt, Chưa đạt`. Dữ liệu này thuộc loại nào? Có điểm gì khác biệt so với dữ liệu "Tên món ăn yêu thích" (`Phở, Cơm tấm, Bún bò`)?

<details markdown="1">
<summary>Đáp án</summary>

Cả hai đều là **dữ liệu không phải là số**. Tuy nhiên, "Xếp loại học lực" là dữ liệu phân loại **có thứ tự** từ cao xuống thấp (`Tốt > Khá > Đạt > Chưa đạt`), còn "Tên món ăn yêu thích" là dữ liệu phân loại **không có thứ tự tự nhiên**.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Một trang tin đăng bảng khảo sát ý kiến $$200$$ khán giả về một bộ phim mới với kết quả tỉ lệ phần trăm: Rất hay ($$45\%$$), Bình thường ($$38\%$$), Không hay ($$22\%$$). Không cần biết số người cụ thể của từng nhóm, hãy chứng minh số liệu trên chắc chắn có sai sót (giả sử mỗi khán giả chỉ chọn đúng $$1$$ mức đánh giá).

<details markdown="1">
<summary>Đáp án</summary>

Nếu mỗi khán giả chọn đúng $$1$$ trong $$3$$ mức đánh giá không trùng nhau, tổng tỉ lệ phần trăm của $$3$$ nhóm bắt buộc phải bằng $$100\%$$.
Tuy nhiên, tổng tỉ lệ trong bảng là:

$$45\% + 38\% + 22\% = 105\% > 100\%.$$

Vì tổng vượt quá $$100\%$$, bảng số liệu chắc chắn bị sai sót trong khâu tính toán hoặc làm tròn/đếm trùng.

</details>

**Bài 6.** Bảng điểm kiểm tra $$15$$ phút môn Toán (thang điểm $$10$$) của một nhóm $$6$$ bạn được ghi lại là: `8; 9; 7,5; 15; -2; 8,5`. Hãy chỉ ra các điểm bất hợp lí, giải thích nguyên nhân có thể xảy ra và tính điểm trung bình cộng của các bạn có điểm hợp lệ.

<details markdown="1">
<summary>Đáp án</summary>

- Hai giá trị bất hợp lí là `15` (vượt quá thang điểm tối đa $$10$$, có thể do gõ nhầm từ $$1{,}5$$ hoặc $$5$$) và `-2` (điểm kiểm tra không thể âm, có thể do gõ nhầm dấu trừ trước số $$2$$).
- Bốn giá trị hợp lệ là `8; 9; 7,5; 8,5`.
- Điểm trung bình cộng của $$4$$ giá trị hợp lệ là:

$$\dfrac{8 + 9 + 7{,}5 + 8{,}5}{4} = \dfrac{33}{4} = 8{,}25.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Một ứng dụng học tập muốn biết "Học sinh THCS thích học qua video ngắn hay đọc bài viết hơn" nên đặt một nút bình chọn ngay bên dưới các video bài giảng. Theo em, kết quả thu được có đáng tin cậy để kết luận cho toàn bộ học sinh không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Kết quả không đáng tin cậy hoàn toàn vì bị thiên lệch vị trí đặt khảo sát: những bạn đang xem video bài giảng vốn đã có xu hướng thích học qua video hơn những bạn đang đọc bài viết. Để công bằng, cần đặt khảo sát ở trang chủ chung hoặc trên cả trang video lẫn trang bài viết.

</details>

**Bài 8.** So sánh ưu điểm và hạn chế của hai phương pháp thu thập dữ liệu: *phát phiếu hỏi trực tiếp trên giấy* và *tạo biểu mẫu trực tuyến (Google Form)*. Khi nào nên ưu tiên mỗi phương pháp?

<details markdown="1">
<summary>Đáp án</summary>

- **Phiếu hỏi giấy:** dễ tiếp cận mọi đối tượng (kể cả người không dùng điện thoại/mạng), tỉ lệ phản hồi tại lớp cao; nhưng mất công nhập liệu lại và dễ sai sót khi gõ tay. Phù hợp khi khảo sát tại lớp học hoặc người lớn tuổi.
- **Biểu mẫu trực tuyến:** thu thập nhanh, tự động kiểm tra định dạng (như bắt buộc nhập số dương) và tổng hợp ngay thành bảng; nhưng có thể bỏ sót nhóm không có thiết bị kết nối internet. Phù hợp với khảo sát quy mô lớn qua mạng.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 9.** Hãy thiết kế một phiếu khảo sát ngắn gồm $$4$$ câu hỏi để tìm hiểu thói quen đọc sách của học sinh lớp em, trong đó có ít nhất $$2$$ câu hỏi thu về **số liệu** và $$2$$ câu hỏi thu về **dữ liệu không phải là số**. Với mỗi câu hỏi, em sẽ đặt quy tắc kiểm tra tính hợp lí như thế nào?

**Bài 10.** Trong bóng đá, áo đấu của cầu thủ có ghi các số như `7`, `10`, `19`, `23`. Nếu một người tính "trung bình cộng số áo của $$11$$ cầu thủ trên sân", kết quả đó có ý nghĩa thống kê gì không? Em hãy tự nghĩ thêm $$3$$ ví dụ khác về "những con số nhưng không phải số liệu tính toán" trong đời sống hằng ngày.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Phân loại dữ liệu thu được khi hỏi các bạn cùng bàn: a) "Cân nặng của bạn"; b) "Màu sắc bạn thích nhất".

<details markdown="1">
<summary>Đáp án</summary>

a) Dữ liệu là số (số liệu).
b) Dữ liệu không phải là số.

</details>

**Bài tập 2 (Thông hiểu).** Trong bảng khảo sát môn thể thao yêu thích của $$40$$ học sinh lớp 6B, bạn lớp trưởng ghi: Bóng đá ($$18$$), Cầu lông ($$12$$), Bơi lội ($$8$$), Chạy bộ ($$5$$). Hãy chỉ ra điểm chưa hợp lí.

<details markdown="1">
<summary>Đáp án</summary>

Tổng số lượt chọn là $$18 + 12 + 8 + 5 = 43 > 40$$. Nếu mỗi học sinh chỉ được chọn $$1$$ môn thì dữ liệu này chưa hợp lí (cộng thừa $$3$$ lượt).

</details>

**Bài tập 3 (Vận dụng).** Để khảo sát xem học sinh toàn trường thích ăn món nào ở căn-tin, bạn An chỉ hỏi $$10$$ bạn trong đội bóng rổ. Cách thu thập này có đại diện tốt cho toàn trường không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Không đại diện tốt, vì mẫu khảo sát quá nhỏ ($$10$$ bạn) và chỉ tập trung vào một nhóm đặc thù (đội bóng rổ, thường có nhu cầu ăn uống khác với số đông học sinh các khối lớp khác).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Dữ liệu chia thành **dữ liệu là số (số liệu)** có thể đo đếm, tính toán và **dữ liệu không phải là số** (chữ, phân loại, mã định danh).
- Có bốn phương pháp thu thập dữ liệu phổ biến: quan sát trực tiếp, đo đạc/thí nghiệm, lập phiếu hỏi/phỏng vấn, và tìm từ nguồn tin cậy.
- Luôn kiểm tra tính hợp lí của dữ liệu (đúng định dạng, nằm trong phạm vi thực tế, tổng khớp kích thước mẫu hay $$100\%$$) và chú ý tính đại diện của mẫu trước khi lập bảng hay vẽ biểu đồ.
</div>
