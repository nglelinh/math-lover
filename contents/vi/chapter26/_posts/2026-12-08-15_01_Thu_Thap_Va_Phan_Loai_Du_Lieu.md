---
layout: post
title: "Thu thập, phân loại và tính đại diện của dữ liệu"
chapter: '26'
order: 1
lang: vi
categories:
- chapter26
lesson_type: required
excerpt: "Phân biệt dữ liệu định tính và định lượng, cách chọn mẫu ngẫu nhiên để đảm bảo tính đại diện của dữ liệu."
---

Mỗi ngày chúng ta đều bắt gặp hàng loạt con số và thông tin: tỉ lệ học sinh thích môn Toán, nhiệt độ dự báo trong tuần, hay kết quả bình chọn mẫu đồng phục mới của trường. Nhưng làm thế nào để thu thập dữ liệu đúng cách, phân loại chúng mạch lạc và biết được khi nào một mẫu khảo sát thực sự phản ánh đúng bức tranh của cả tập thể?

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết các phương pháp thu thập dữ liệu phù hợp trong thực tế;
- phân loại dữ liệu **định tính** (không phải số) và dữ liệu **định lượng** (số liệu), đồng thời nhận ra các dữ liệu số chỉ mang tính định danh;
- đánh giá **tính đại diện** của một mẫu dữ liệu đối với tổng thể cần khảo sát;
- đề xuất cách chọn mẫu ngẫu nhiên, công bằng, tránh thiên lệch trong các tình huống thực tiễn.

</div>

## Bài toán mở đầu

Năm 1936, trước cuộc bầu cử Tổng thống Mỹ giữa Franklin D. Roosevelt và Alf Landon, tạp chí danh tiếng *Literary Digest* đã thực hiện một cuộc thăm dò dư luận lớn nhất lịch sử thời bấy giờ. Họ gửi tới $$10$$ triệu phiếu khảo sát và nhận lại được $$2{,}4$$ triệu phiếu trả lời — một con số khổng lồ! Dựa trên $$2{,}4$$ triệu phiếu đó, tạp chí tự tin dự đoán ông Landon sẽ thắng áp đảo với $$57\%$$ số phiếu.

Cùng thời điểm đó, nhà thống kê trẻ George Gallup chỉ khảo sát khoảng $$50\,000$$ người — ít hơn gần $$50$$ lần so với *Literary Digest* — nhưng lại dự đoán ông Roosevelt sẽ chiến thắng. Kết quả bầu cử chính thức: ông Roosevelt thắng vang dội với hơn $$60\%$$ số phiếu phổ thông, còn *Literary Digest* sụp đổ uy tín chỉ sau một đêm.

**Câu hỏi:** Tại sao một cuộc khảo sát với $$2{,}4$$ triệu người lại dự đoán sai hoàn toàn, trong khi cuộc khảo sát chỉ với $$50\,000$$ người lại đoán đúng?

## Trực giác và Khám phá

Bí mật nằm ở **cách chọn người để hỏi**, chứ không chỉ nằm ở số lượng người được hỏi. Năm 1936, nước Mỹ vừa trải qua cuộc Đại suy thoái. Tạp chí *Literary Digest* đã lấy địa chỉ gửi phiếu từ **danh bạ điện thoại và danh sách đăng ký sở hữu ô tô**. Thời đó, chỉ những gia đình khá giả mới có điện thoại và ô tô, nên ý kiến của hàng triệu người lao động bình dân đã bị bỏ sót hoàn toàn. Mẫu $$2{,}4$$ triệu phiếu tuy rất lớn nhưng bị **thiên lệch** nghiêm trọng về một nhóm người. Ngược lại, George Gallup cố gắng chọn một nhóm nhỏ nhưng có đầy đủ đại diện của mọi tầng lớp, vùng miền theo đúng tỉ lệ dân số.

Tương tự ở trường học: nếu muốn biết học sinh toàn trường thích đọc thể loại sách nào, nhưng bạn chỉ đứng ở cổng sân bóng đá vào giờ ra chơi để hỏi các bạn đang đi đá bóng, thì kết quả chắc chắn sẽ nghiêng về sở thích của nhóm học sinh thích thể thao và bỏ sót nhiều bạn khác.

Trước khi phân tích bất kỳ bảng số liệu nào, ta cũng cần hiểu **bản chất của từng loại thông tin** mình vừa thu thập. Có thông tin là chữ hoặc nhãn phân loại (như *truyện tranh, khoa học, lịch sử*), có thông tin là con số đo đếm được (như *số trang sách, số giờ đọc mỗi tuần*). Phân biệt rõ hai loại này giúp ta chọn phép toán và biểu đồ phù hợp ở các bài học sau.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Dữ liệu định tính và dữ liệu định lượng).** Khi thu thập dữ liệu về một đối tượng hoặc hiện tượng, ta chia dữ liệu thành hai loại chính:
- **Dữ liệu định tính** (dữ liệu không phải là số): biểu thị thuộc tính, tên gọi, danh mục hoặc mức độ xếp loại (ví dụ: tên phương tiện đi học, màu mắt, xếp loại học lực *Tốt, Khá, Đạt*).
- **Dữ liệu định lượng** (số liệu): biểu thị các giá trị bằng số thu được từ việc đếm hoặc đo lường, có thể thực hiện các phép toán cộng, trừ hoặc tính trung bình (ví dụ: số buổi nghỉ học, chiều cao tính bằng $$\text{cm}$$, điểm kiểm tra).
</div>

<div class="textbook-statement" markdown="1">
**Phân loại chi tiết hơn.** Trong dữ liệu định lượng, người ta thường phân biệt hai dạng:
- **Số liệu rời rạc:** nhận các giá trị đếm được (thường là số tự nhiên), ví dụ: số thành viên trong gia đình, số bàn thắng ghi được.
- **Số liệu liên tục:** có thể nhận mọi giá trị trong một khoảng đo, ví dụ: cân nặng, thời gian chạy $$100\text{ m}$$, nhiệt độ không khí.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp (Số định danh).** Không phải dữ liệu nào viết bằng chữ số cũng là dữ liệu định lượng! Mã số học sinh (`20260715`), số căn cước công dân, số điện thoại, số áo cầu thủ hay biển số xe tuy viết bằng các chữ số nhưng chỉ dùng để **gọi tên / phân biệt**, không có ý nghĩa cộng trừ hay tính trung bình cộng. Do đó, chúng là **dữ liệu định tính**.
</div>

<div class="textbook-definition" markdown="1">
**Nguyên tắc 1 (Tính đại diện của mẫu).** Tập hợp toàn bộ các đối tượng cần tìm hiểu gọi là **tổng thể**. Một phần của tổng thể được chọn ra để khảo sát gọi là **mẫu**.

Một mẫu dữ liệu có **tính đại diện** cho tổng thể nếu:
1. được chọn một cách **ngẫu nhiên** (mọi đối tượng trong tổng thể đều có cơ hội được chọn);
2. có **quy mô đủ lớn**;
3. **bao quát** được các nhóm đối tượng khác nhau (theo lớp, độ tuổi, khu vực, giới tính...) có trong tổng thể đó.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Lưu ý về phương pháp thu thập.** Có $$4$$ cách thu thập dữ liệu phổ biến: (1) *Quan sát trực tiếp* (đếm số xe qua cổng trường); (2) *Làm thí nghiệm* (gieo hạt đậu và đo chiều cao từng ngày); (3) *Lập phiếu hỏi / phỏng vấn* (khảo sát ý kiến bạn học); (4) *Thu thập từ nguồn có sẵn* (Niên giám thống kê, cổng thông tin của Tổng cục Thống kê). Dù dùng cách nào, ta luôn phải kiểm tra tính hợp lí (ví dụ: không thể có số học sinh là $$-3$$ hoặc $$12{,}5$$ bạn) và tính đại diện trước khi rút ra kết luận.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Phân loại dữ liệu).** Trong hồ sơ khám sức khỏe học sinh lớp 7A có các cột thông tin sau:
1. Họ và tên học sinh;
2. Mã số bảo hiểm y tế;
3. Chiều cao ($$\text{cm}$$);
4. Nhóm máu ($$A, B, AB, O$$);
5. Số răng sâu.

Hãy phân loại từng thông tin trên thành dữ liệu định tính hoặc dữ liệu định lượng.

**Lời giải.**
- (1) *Họ và tên* là chữ gọi tên $$\to$$ **dữ liệu định tính**.
- (2) *Mã số bảo hiểm y tế* tuy viết bằng chữ số nhưng chỉ để định danh từng người, không tính trung bình cộng được $$\to$$ **dữ liệu định tính**.
- (3) *Chiều cao ($$\text{cm}$$)* là số đo được $$\to$$ **dữ liệu định lượng** (liên tục).
- (4) *Nhóm máu* là tên phân loại $$\to$$ **dữ liệu định tính**.
- (5) *Số răng sâu* là số đếm được $$\to$$ **dữ liệu định lượng** (rời rạc).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Đánh giá tính đại diện của mẫu).** Trường THCS Bình Minh có $$4$$ khối $$6, 7, 8, 9$$ với sĩ số tương đương nhau (mỗi khối khoảng $$250$$ học sinh, tổng toàn trường là $$1\,000$$ học sinh). Để khảo sát thời gian tự học mỗi tối của học sinh toàn trường, ban đại diện đưa ra hai phương án:
- **Phương án A:** Hỏi $$30$$ học sinh trong đội tuyển học sinh giỏi khối 9.
- **Phương án B:** Từ danh sách từng khối, bốc thăm ngẫu nhiên mỗi khối $$25$$ học sinh (tổng cộng $$100$$ học sinh).

Phương án nào đảm bảo tính đại diện?

**Lời giải.**
- **Phương án A không có tính đại diện:** Mẫu chỉ gồm học sinh giỏi (thường có thời gian tự học cao hơn mức trung bình) và chỉ nằm ở khối 9, bỏ sót hoàn toàn các khối 6, 7, 8 và học sinh đại trà.
- **Phương án B có tính đại diện:** Mẫu chiếm $$\dfrac{100}{1\,000} \cdot 100\% = 10\%$$ tổng thể, được chọn ngẫu nhiên và phân bổ đều qua cả $$4$$ khối lớp.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chọn mẫu phân tầng theo đúng tỉ lệ).** Một trường học có tổng cộng $$800$$ học sinh gồm $$240$$ học sinh khối 6, $$200$$ học sinh khối 7, $$200$$ học sinh khối 8 và $$160$$ học sinh khối 9. Nhà trường muốn khảo sát một mẫu gồm $$80$$ học sinh sao cho số học sinh được chọn ở mỗi khối tỉ lệ thuận với sĩ số của khối đó. Hỏi cần chọn ngẫu nhiên bao nhiêu học sinh ở mỗi khối?

**Lời giải.**
Tỉ lệ lấy mẫu so với toàn trường là:
$$\dfrac{80}{800} = \dfrac{1}{10} = 10\%.$$
Do đó, số học sinh cần chọn ngẫu nhiên ở từng khối là:
- Khối 6: $$240 \cdot \dfrac{1}{10} = 24$$ (học sinh).
- Khối 7: $$200 \cdot \dfrac{1}{10} = 20$$ (học sinh).
- Khối 8: $$200 \cdot \dfrac{1}{10} = 20$$ (học sinh).
- Khối 9: $$160 \cdot \dfrac{1}{10} = 16$$ (học sinh).

Kiểm tra tổng: $$24 + 20 + 20 + 16 = 80$$ (học sinh). Cách chọn này giúp mẫu phản ánh chính xác cơ cấu từng khối lớp trong trường.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Kiểm tra tính hợp lí của dữ liệu thu thập).** Một nhóm học sinh lập bảng thống kê phương tiện đi học của $$40$$ bạn lớp 7B như sau:

| Phương tiện | Đi bộ | Xe đạp | Xe buýt | Phụ huynh chở | Tổng |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Số học sinh | $$8$$ | $$18$$ | $$6$$ | $$10$$ | $$42$$ |

Chỉ ra điểm chưa hợp lí trong bảng dữ liệu trên.

**Lời giải.**
Lớp 7B chỉ có $$40$$ học sinh (nếu mỗi bạn chỉ chọn một phương tiện chính), nhưng tổng số liệu cộng lại là $$8 + 18 + 6 + 10 = 42 > 40$$. Như vậy bảng số liệu có sai sót (nhập nhầm số liệu, đếm trùng hoặc tổng ghi sai) và cần kiểm tra lại trước khi vẽ biểu đồ.
</div>

## Ứng dụng

Trong thực tế, nguyên tắc thu thập và chọn mẫu đại diện đóng vai trò quan trọng trong nhiều lĩnh vực:
- **Kiểm soát chất lượng sản xuất:** Khi một nhà máy sản xuất $$10\,000$$ bóng đèn mỗi ngày, kỹ sư không thể bật thử hết cả $$10\,000$$ bóng đến lúc hỏng. Họ chọn ngẫu nhiên các lô mẫu ở nhiều ca làm việc khác nhau để kiểm tra tuổi thọ và tỉ lệ lỗi.
- **Y tế và dịch tễ học:** Trước khi cấp phép một loại vắc-xin, các nhà khoa học phải thử nghiệm trên nhóm tình nguyện viên gồm nhiều độ tuổi, giới tính và tình trạng sức khỏe khác nhau, chứ không thể chỉ thử trên một nhóm vận động viên trẻ khỏe.
- **Khoa học dữ liệu và trí tuệ nhân tạo:** Khi huấn luyện một mô hình nhận diện giọng nói tiếng Việt, nếu chỉ thu âm giọng nói ở một vùng miền duy nhất, mô hình sẽ gặp lỗi khi nghe người vùng miền khác nói. Dữ liệu huấn luyện bắt buộc phải đa dạng và đại diện cho người dùng thực tế.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa khảo sát môn thể thao yêu thích và tỉ lệ phần trăm]({{ site.baseurl }}/public/images/chapter26/ex_15_01_sport_survey.svg)

**Bài 1.** Trong một cuộc khảo sát về môn thể thao yêu thích của $$120$$ học sinh khối 7, kết quả ghi nhận: Bóng đá ($$45$$ bạn), Cầu lông ($$30$$ bạn), Bơi lội ($$25$$ bạn), Bóng rổ ($$20$$ bạn).
a) Dữ liệu về "tên môn thể thao yêu thích" thuộc loại nào? Dữ liệu về "số bạn lựa chọn" thuộc loại nào?
b) Tính tỉ lệ phần trăm số học sinh thích môn Bóng đá và môn Bơi lội.

<details markdown="1">
<summary>Đáp án</summary>

a) "Tên môn thể thao yêu thích" là **dữ liệu định tính**; "số bạn lựa chọn" là **dữ liệu định lượng** (rời rạc).

b) Tổng số học sinh là $$45 + 30 + 25 + 20 = 120$$.
- Tỉ lệ thích Bóng đá: $$\dfrac{45}{120} \cdot 100\% = 37{,}5\%$$.
- Tỉ lệ thích Bơi lội: $$\dfrac{25}{120} \cdot 100\% \approx 20{,}83\%$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Một cửa hàng bán giày thu thập thông tin của khách hàng gồm: *(1) Cỡ giày ($$36, 37, 38, 39$$); (2) Màu sắc yêu thích; (3) Số điện thoại liên hệ; (4) Số tiền chi trả cho một đôi giày*. Hỏi thông tin nào là dữ liệu định tính, thông tin nào là dữ liệu định lượng? Giải thích trường hợp dễ nhầm lẫn.

<details markdown="1">
<summary>Đáp án</summary>

- **Dữ liệu định tính:** Màu sắc yêu thích, Số điện thoại liên hệ (dù viết bằng chữ số nhưng chỉ dùng để gọi/định danh, không có ý nghĩa cộng trừ hay tính trung bình).
- **Dữ liệu định lượng:** Số tiền chi trả; Cỡ giày (biểu thị độ dài bàn chân theo quy ước số đo, dùng để sắp thứ tự và thống kê kích cỡ).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Một quận có $$3$$ trường THCS với số học sinh lần lượt là $$1\,200$$, $$900$$ và $$900$$. Để khảo sát thói quen sử dụng mạng xã hội của học sinh toàn quận, nhóm nghiên cứu muốn chọn một mẫu gồm $$150$$ học sinh theo đúng tỉ lệ sĩ số từng trường. Hãy tính số học sinh cần chọn ở mỗi trường và giải thích vì sao không nên lấy mỗi trường đúng $$50$$ học sinh.

<details markdown="1">
<summary>Đáp án</summary>

Tổng số học sinh toàn quận: $$1\,200 + 900 + 900 = 3\,000$$ (học sinh).
Tỉ lệ lấy mẫu: $$\dfrac{150}{3\,000} = \dfrac{1}{20} = 5\%$$.
Số học sinh cần chọn ở từng trường:
- Trường 1 ($$1\,200$$ học sinh): $$1\,200 \cdot 5\% = 60$$ (học sinh).
- Trường 2 ($$900$$ học sinh): $$900 \cdot 5\% = 45$$ (học sinh).
- Trường 3 ($$900$$ học sinh): $$900 \cdot 5\% = 45$$ (học sinh).

Nếu lấy mỗi trường $$50$$ học sinh, Trường 1 đông hơn nhưng lại bị giảm tỉ trọng đóng góp ý kiến, còn Trường 2 và Trường 3 lại bị phóng đại tỉ trọng, làm giảm tính đại diện của mẫu chung toàn quận.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** Một trang tin công nghệ đăng bài khảo sát: *"Bạn có sẵn sàng mua điện thoại mới giá trên $$30$$ triệu đồng không?"* ngay trên một diễn đàn chuyên về dòng điện thoại cao cấp và nhận được $$5\,000$$ lượt bình chọn với $$78\%$$ trả lời "Có". Trang tin kết luận: *"Phần lớn người dân Việt Nam sẵn sàng mua điện thoại giá trên $$30$$ triệu đồng"*. Hãy chỉ ra $$2$$ lỗ hổng khiến kết luận này không đáng tin cậy.

<details markdown="1">
<summary>Đáp án</summary>

1. **Thiên lệch đối tượng (chọn mẫu không đại diện):** Người tham gia diễn đàn điện thoại cao cấp là nhóm có thu nhập hoặc sở thích đặc thù về công nghệ đắt tiền, không đại diện cho toàn bộ người dân Việt Nam.
2. **Thiên lệch tự nguyện phản hồi:** Chỉ những người quan tâm đến chủ đề điện thoại mới bấm vào bình chọn, nên dù mẫu có $$5\,000$$ người vẫn không phản ánh được ý kiến của số đông còn lại.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Giả sử em là lớp trưởng lớp 7A và muốn khảo sát xem các bạn thích điểm đến nào nhất cho chuyến dã ngoại cuối kỳ (Công viên nước, Bảo tàng lịch sử, Khu sinh thái hay Làng gốm). Em hãy thiết kế một quy trình thu thập dữ liệu ngắn gọn (gồm đối tượng hỏi, cách hỏi để bạn không ngại nói thật, và cách kiểm tra số liệu thu về không bị sai sót).

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Phân loại các dữ liệu sau thành định tính hoặc định lượng:
a) Số tin nhắn nhận được trong một ngày; $$\quad$$ b) Tên các quốc gia Đông Nam Á; $$\quad$$ c) Nhiệt độ cao nhất trong tuần.

<details markdown="1">
<summary>Đáp án</summary>

a) Định lượng (số liệu); $$\quad$$ b) Định tính (chữ); $$\quad$$ c) Định lượng (số liệu).

</details>

**Bài tập 2 (Thông hiểu).** Để tìm hiểu tỷ lệ học sinh thích ăn sáng tại căn-tin trường, bạn Bình đứng trước cửa căn-tin vào giờ ra chơi và hỏi $$40$$ bạn bước vào đó. Kết quả cho thấy $$95\%$$ thích ăn sáng tại căn-tin. Nhận xét về tính đại diện của mẫu này.

<details markdown="1">
<summary>Đáp án</summary>

Mẫu **không có tính đại diện**, vì những bạn đã bước vào căn-tin vốn là nhóm có xu hướng thích ăn ở căn-tin; khảo sát này bỏ sót tất cả những học sinh không vào căn-tin.

</details>

**Bài tập 3 (Vận dụng).** Một công ty muốn biết ý kiến khách hàng về giao diện mới của ứng dụng điện thoại. Họ nên lấy ý kiến bằng cách nào để kết quả khách quan?

<details markdown="1">
<summary>Đáp án</summary>

Chọn ngẫu nhiên một nhóm khách hàng từ danh sách người dùng ở nhiều độ tuổi và khu vực khác nhau (ví dụ gửi khảo sát ngẫu nhiên cho $$5\%$$ người dùng đang hoạt động), thay vì chỉ hỏi người thân hoặc chỉ hỏi những người đánh giá $$5$$ sao.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Dữ liệu chia thành **dữ liệu định tính** (phân loại, tên gọi, mã số định danh) và **dữ liệu định lượng** (đo đếm bằng số).
- Muốn kết luận đúng cho cả tổng thể, mẫu khảo sát phải đủ lớn, được chọn **ngẫu nhiên** và bao quát các nhóm đối tượng, tránh thiên lệch một nhóm.
- Luôn kiểm tra tính hợp lí của bảng dữ liệu thu được trước khi tính toán hay vẽ biểu đồ.
</div>
