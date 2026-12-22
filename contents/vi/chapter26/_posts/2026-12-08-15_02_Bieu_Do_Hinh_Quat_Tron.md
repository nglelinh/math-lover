---
layout: post
title: "Biểu đồ hình quạt tròn"
chapter: '26'
order: 2
lang: vi
categories:
- chapter26
lesson_type: required
excerpt: "Cách đọc tỷ lệ phần trăm, tính góc ở tâm và vẽ biểu đồ hình quạt tròn để biểu diễn cơ cấu thành phần trong một tổng thể."
---

Khi muốn biết mỗi thành phần chiếm **bao nhiêu phần trăm trong cả chiếc bánh $$100\%$$** — như cơ cấu chi tiêu gia đình, tỉ lệ các nguồn năng lượng hay phân bố học lực của một khối lớp — **biểu đồ hình quạt tròn** là lựa chọn trực quan nhất.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- đọc tỉ lệ phần trăm và tính số lượng thực tế từ biểu đồ hình quạt tròn khi biết tổng;
- quy đổi từ số lượng hoặc tỉ lệ phần trăm sang **góc ở tâm** (trên $$360^\circ$$) để vẽ biểu đồ hình quạt tròn, và ngược lại tính được tỉ lệ phần trăm từ góc ở tâm;
- giải bài toán ngược tìm tổng thể khi biết một phần trăm hoặc góc ở tâm cùng số lượng tương ứng;
- nhận biết khi nào nên dùng biểu đồ hình quạt tròn thay cho biểu đồ cột hoặc đoạn thẳng.

</div>

## Bài toán mở đầu

Năm 1801, kỹ sư kiêm nhà kinh tế học người Scotland **William Playfair** xuất bản cuốn *The Statistical Breviary*. Khi muốn trình bày cho người đọc thấy ngay phần diện tích và dân số của các quốc gia châu Âu so với toàn châu lục, ông nhận ra rằng những bảng số liệu dài dằng dặc rất khó để so sánh tỉ trọng trong nháy mắt.

Playfair nảy ra một ý tưởng táo bạo: vẽ một hình tròn tượng trưng cho toàn bộ tổng thể, rồi chia nó thành các miếng hình quạt giống như cắt một chiếc bánh tròn. Miếng nào lớn hơn thì góc ở tâm rộng hơn và chiếm phần trăm cao hơn. Đó chính là **biểu đồ hình quạt tròn** (pie chart) đầu tiên trong lịch sử nhân loại.

**Câu hỏi:** Nếu một chiếc bánh hình tròn tượng trưng cho $$100\%$$ tổng thể, làm sao biết chính xác một thành phần chiếm $$25\%$$ hay $$40\%$$ phải cắt một góc ở tâm bao nhiêu độ?

## Trực giác và Khám phá

Ý chính của biểu đồ hình quạt tròn nằm ở phép tỉ lệ thuận cực kỳ tự nhiên: **một vòng tròn đầy đủ luôn có góc ở tâm là $$360^\circ$$**, tương ứng với **$$100\%$$** của toàn bộ dữ liệu.

Do đó, nếu ta chia đều hình tròn thành $$100$$ phần bằng nhau, thì mỗi $$1\%$$ sẽ ứng với đúng:
$$\dfrac{360^\circ}{100} = 3{,}6^\circ.$$
Nhìn vào con số $$3{,}6^\circ$$ này, ta hiểu ngay vì sao:
- $$50\%$$ ứng với nửa hình tròn: $$50 \cdot 3{,}6^\circ = 180^\circ$$ (góc bẹt);
- $$25\%$$ ứng với một phần tư hình tròn: $$25 \cdot 3{,}6^\circ = 90^\circ$$ (góc vuông);
- $$10\%$$ ứng với một phần mười hình tròn: $$10 \cdot 3{,}6^\circ = 36^\circ$$.

Hãy thay đổi các số liệu trong bảng tương tác dưới đây để quan sát tỉ lệ phần trăm, góc ở tâm và các miếng quạt tròn tự động tính toán lại ngay lập tức:

{% include interactive-frame.html path="interactives/chapter26/pie-chart-builder.html" title="Minh hoạ: Vẽ biểu đồ hình quạt tròn" description="Nhập số lượng từng nhóm để xem tỉ lệ phần trăm, góc ở tâm và hình quạt tròn tương ứng." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Biểu đồ hình quạt tròn).** Biểu đồ hình quạt tròn dùng một hình tròn (tương ứng $$100\%$$ và góc ở tâm $$360^\circ$$) chia thành nhiều hình quạt không chồng lấn lên nhau; mỗi hình quạt biểu diễn một thành phần của tổng thể và có diện tích (cũng như góc ở tâm) tỉ lệ thuận với tỉ lệ phần trăm của thành phần đó.
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Công thức quy đổi trên biểu đồ hình quạt tròn).** Giả sử tổng thể có $$N$$ đối tượng, trong đó thành phần $$A$$ có số lượng $$n$$, chiếm tỉ lệ $$p\%$$ và được biểu diễn bởi hình quạt có góc ở tâm $$\alpha$$ (tính bằng độ). Khi đó:

1. **Tính tỉ lệ phần trăm:**
   $$p = \dfrac{n}{N} \cdot 100 \quad (\text{tức là } p\% = \dfrac{n}{N} \cdot 100\%).$$
2. **Tính góc ở tâm:**
   $$\alpha = \dfrac{p}{100} \cdot 360^\circ = p \cdot 3{,}6^\circ = \dfrac{n}{N} \cdot 360^\circ.$$
3. **Tính số lượng từ tỉ lệ hoặc góc ở tâm:**
   $$n = N \cdot \dfrac{p}{100} = N \cdot \dfrac{\alpha}{360^\circ}.$$
4. **Tính ngược tỉ lệ phần trăm từ góc ở tâm:**
   $$p\% = \dfrac{\alpha}{360^\circ} \cdot 100\%.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Nhầm giữa độ ($$^\circ$$) và phần trăm ($$\%$$):** Một hình quạt có góc ở tâm $$45^\circ$$ không phải là $$45\%$$! Vì $$45^\circ$$ chỉ chiếm $$\dfrac{45^\circ}{360^\circ} \cdot 100\% = 12{,}5\%$$ của hình tròn.
- **Tổng không bằng $$100\%$$ hoặc $$360^\circ$$:** Các hình quạt phải phủ kín đúng $$100\%$$ ($$360^\circ$$). Khi các tỉ lệ lẻ phải làm tròn, ta điều chỉnh nhẹ ở khâu làm tròn sao cho tổng vẫn khớp $$100\%$$.
- **Dùng sai ngữ cảnh:** Không dùng biểu đồ hình quạt tròn để so sánh giá trị tuyệt đối qua nhiều năm (như doanh thu từ 2020 đến 2025) — khi đó hãy dùng biểu đồ cột hoặc biểu đồ đoạn thẳng.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Lập bảng tính tỉ lệ và góc ở tâm).** Khảo sát $$40$$ học sinh lớp 7A về phương tiện đi học: Đi bộ ($$12$$ bạn), Xe đạp ($$18$$ bạn), Xe buýt ($$6$$ bạn), Phụ huynh chở ($$4$$ bạn). Tính tỉ lệ phần trăm và góc ở tâm của từng nhóm.

**Lời giải.**
Tổng số học sinh là $$N = 12 + 18 + 6 + 4 = 40$$. Ta tính từng nhóm bằng công thức $$p\% = \dfrac{n}{40} \cdot 100\%$$ và $$\alpha = p \cdot 3{,}6^\circ$$:
- **Đi bộ:** $$\dfrac{12}{40} \cdot 100\% = 30\%$$, góc ở tâm $$\alpha_1 = 30 \cdot 3{,}6^\circ = 108^\circ$$.
- **Xe đạp:** $$\dfrac{18}{40} \cdot 100\% = 45\%$$, góc ở tâm $$\alpha_2 = 45 \cdot 3{,}6^\circ = 162^\circ$$.
- **Xe buýt:** $$\dfrac{6}{40} \cdot 100\% = 15\%$$, góc ở tâm $$\alpha_3 = 15 \cdot 3{,}6^\circ = 54^\circ$$.
- **Phụ huynh chở:** $$\dfrac{4}{40} \cdot 100\% = 10\%$$, góc ở tâm $$\alpha_4 = 10 \cdot 3{,}6^\circ = 36^\circ$$.

Kiểm tra tổng: $$30\% + 45\% + 15\% + 10\% = 100\%$$, và $$108^\circ + 162^\circ + 54^\circ + 36^\circ = 360^\circ$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Đọc số liệu và so sánh từ biểu đồ).** Một biểu đồ hình quạt tròn biểu diễn cơ cấu sách trong thư viện trường gồm $$1\,500$$ cuốn: Sách giáo khoa ($$40\%$$), Sách tham khảo ($$28\%$$), Truyện thiếu nhi ($$22\%$$), Sách khoa học thường thức ($$10\%$$).
a) Tính số cuốn sách ở mỗi loại.
b) Sách giáo khoa nhiều hơn Truyện thiếu nhi bao nhiêu cuốn?

**Lời giải.**
a) Số lượng từng loại sách với $$N = 1\,500$$:
- Sách giáo khoa: $$1\,500 \cdot 40\% = 600$$ (cuốn).
- Sách tham khảo: $$1\,500 \cdot 28\% = 420$$ (cuốn).
- Truyện thiếu nhi: $$1\,500 \cdot 22\% = 330$$ (cuốn).
- Sách khoa học: $$1\,500 \cdot 10\% = 150$$ (cuốn).
(Kiểm tra: $$600 + 420 + 330 + 150 = 1\,500$$ cuốn.)

b) Sách giáo khoa nhiều hơn Truyện thiếu nhi: $$600 - 330 = 270$$ (cuốn). *(Hoặc tính nhanh: $$(40\% - 22\%) \cdot 1\,500 = 18\% \cdot 1\,500 = 270$$ cuốn.)*
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bài toán ngược: Tìm tổng thể từ góc ở tâm).** Trên biểu đồ hình quạt tròn thống kê các loại trái cây bán được trong ngày của một cửa hàng, hình quạt biểu diễn "Xoài" có góc ở tâm bằng $$108^\circ$$. Biết cửa hàng bán được $$45\text{ kg}$$ xoài. Hỏi tổng khối lượng trái cây cửa hàng bán được trong ngày là bao nhiêu ki-lô-gam?

**Lời giải.**
Tỉ lệ phần trăm của Xoài trong tổng lượng trái cây là:
$$p\% = \dfrac{108^\circ}{360^\circ} \cdot 100\% = 30\%.$$
Vì $$30\%$$ tổng lượng trái cây ứng với $$45\text{ kg}$$, nên tổng khối lượng trái cây bán được là:
$$N = 45 : 30\% = \dfrac{45 \cdot 100}{30} = 150\text{ (kg)}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Quy đổi khi số đo góc cho sẵn).** Một biểu đồ hình quạt tròn chia thời gian $$24$$ giờ trong ngày của bạn Minh thành $$4$$ phần: Ngủ ($$135^\circ$$), Học ở trường ($$90^\circ$$), Tự học ($$45^\circ$$), Sinh hoạt và giải trí (phần còn lại). Tính số giờ Minh dành cho việc tự học và sinh hoạt giải trí.

**Lời giải.**
- Góc ở tâm cho Sinh hoạt và giải trí: $$360^\circ - (135^\circ + 90^\circ + 45^\circ) = 90^\circ$$.
- Số giờ Tự học: $$24 \cdot \dfrac{45^\circ}{360^\circ} = 24 \cdot \dfrac{1}{8} = 3$$ (giờ).
- Số giờ Sinh hoạt và giải trí: $$24 \cdot \dfrac{90^\circ}{360^\circ} = 24 \cdot \dfrac{1}{4} = 6$$ (giờ).
</div>

## Ứng dụng

Biểu đồ hình quạt tròn xuất hiện dày đặc trong báo cáo dữ liệu và đời sống hiện đại:
- **Quản lý tài chính cá nhân:** Các ứng dụng ngân hàng thường tự động vẽ biểu đồ hình quạt tròn cuối tháng để bạn thấy rõ mình đã chi bao nhiêu phần trăm cho ăn uống, học tập, đi lại và tiết kiệm.
- **Báo cáo kinh tế và môi trường:** Cơ cấu nguồn điện quốc gia (thủy điện, nhiệt điện than, điện khí, năng lượng tái tạo) hay cơ cấu xuất khẩu nông sản thường được trình bày bằng biểu đồ hình quạt tròn để thấy ngay tỉ trọng đóng góp của từng ngành.
- **Thống kê sử dụng thiết bị:** Mục "Dung lượng bộ nhớ" hay "Thời gian sử dụng màn hình" trên điện thoại của bạn cũng dùng biểu đồ tròn/quạt để chỉ ra ứng dụng nào đang chiếm phần lớn bộ nhớ hoặc thời gian.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa biểu đồ hình quạt tròn và quy đổi góc ở tâm]({{ site.baseurl }}/public/images/chapter26/ex_15_02_pie_chart.svg)

**Bài 1.** Một đội văn nghệ có $$50$$ thành viên, gồm $$20$$ bạn hát, $$15$$ bạn múa, $$10$$ bạn chơi nhạc cụ và $$5$$ bạn dẫn chương trình. Hãy tính tỉ lệ phần trăm và số đo góc ở tâm của mỗi nhóm trên biểu đồ hình quạt tròn.

<details markdown="1">
<summary>Đáp án</summary>

Tổng số thành viên $$N = 50$$:
- Hát: $$\dfrac{20}{50} \cdot 100\% = 40\% \implies \alpha = 40 \cdot 3{,}6^\circ = 144^\circ$$.
- Múa: $$\dfrac{15}{50} \cdot 100\% = 30\% \implies \alpha = 30 \cdot 3{,}6^\circ = 108^\circ$$.
- Nhạc cụ: $$\dfrac{10}{50} \cdot 100\% = 20\% \implies \alpha = 20 \cdot 3{,}6^\circ = 72^\circ$$.
- Dẫn chương trình: $$\dfrac{5}{50} \cdot 100\% = 10\% \implies \alpha = 10 \cdot 3{,}6^\circ = 36^\circ$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Biểu đồ hình quạt tròn biểu diễn kết quả bình chọn món ăn yêu thích của học sinh khối 7 cho thấy: Phở ($$90^\circ$$), Bánh mì ($$126^\circ$$), Cơm tấm ($$108^\circ$$), còn lại là Bún bò. Hỏi Bún bò chiếm bao nhiêu phần trăm số học sinh bình chọn?

<details markdown="1">
<summary>Đáp án</summary>

Góc ở tâm của nhóm Bún bò là:
$$360^\circ - (90^\circ + 126^\circ + 108^\circ) = 360^\circ - 324^\circ = 36^\circ.$$
Tỉ lệ phần trăm tương ứng:
$$\dfrac{36^\circ}{360^\circ} \cdot 100\% = 10\%.$$

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Hai trường A và B đều vẽ biểu đồ hình quạt tròn về tỉ lệ học sinh đạt loại Tốt trong kỳ kiểm tra Toán. Trên biểu đồ của trường A, hình quạt "Tốt" có góc ở tâm $$144^\circ$$. Trên biểu đồ của trường B, hình quạt "Tốt" chiếm $$35\%$$.
a) Trường nào có tỉ lệ học sinh đạt loại Tốt cao hơn?
b) Biết trường A có $$300$$ học sinh và trường B có $$400$$ học sinh. Hỏi trường nào có *số lượng* học sinh đạt loại Tốt nhiều hơn? Từ đó rút ra nhận xét gì khi đọc biểu đồ hình quạt tròn?

<details markdown="1">
<summary>Đáp án</summary>

a) Tỉ lệ loại Tốt ở trường A là $$\dfrac{144^\circ}{360^\circ} \cdot 100\% = 40\%$$, cao hơn trường B ($$35\%$$).

b) Số học sinh loại Tốt thực tế:
- Trường A: $$300 \cdot 40\% = 120$$ (học sinh).
- Trường B: $$400 \cdot 35\% = 140$$ (học sinh).
Vậy trường B lại có *số lượng* học sinh đạt loại Tốt nhiều hơn trường A ($$140 > 120$$).

**Nhận xét:** Biểu đồ hình quạt tròn chỉ phản ánh **tỉ trọng (phần trăm)** trong từng tổng thể riêng, muốn so sánh **số lượng tuyệt đối** giữa hai biểu đồ khác nhau thì nhất thiết phải biết quy mô tổng thể $$N$$ của mỗi biểu đồ.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** Một bạn học sinh muốn dùng biểu đồ hình quạt tròn để biểu diễn chiều cao trung bình của mình qua $$5$$ năm từ lớp 3 đến lớp 7 ($$132\text{ cm}, 138\text{ cm}, 145\text{ cm}, 152\text{ cm}, 160\text{ cm}$$). Theo em, lựa chọn biểu đồ này có hợp lí không? Vì sao? Nên thay bằng biểu đồ nào?

<details markdown="1">
<summary>Đáp án</summary>

**Không hợp lí.** Chiều cao qua các năm không phải là các "phần" gộp lại thành một "tổng thể chung $$100\%$$" — việc cộng chiều cao của 5 năm lại không mang ý nghĩa thực tế nào. Thay vào đó, bạn nên dùng **biểu đồ đoạn thẳng** (hoặc biểu đồ cột) để thể hiện sự tăng trưởng chiều cao theo thời gian.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Hãy tự ghi chép cách em sử dụng $$24$$ giờ trong một ngày cuối tuần (chia thành $$4$$ đến $$5$$ hoạt động chính như Ngủ, Học bài, Giúp việc nhà, Thể thao/Giải trí, Ăn uống/Di chuyển). Tính tỉ lệ phần trăm và góc ở tâm cho từng hoạt động, sau đó nhập vào công cụ tương tác ở phần Khám phá để vẽ biểu đồ hình quạt tròn cho riêng mình và nhận xét xem thời gian biểu của em đã cân đối chưa.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Trên một biểu đồ hình quạt tròn biểu diễn kết quả học lực của $$200$$ học sinh, nhóm "Tốt" chiếm $$35\%$$, nhóm "Khá" chiếm $$45\%$$, còn lại là nhóm "Đạt". Hỏi nhóm "Đạt" có bao nhiêu học sinh?

<details markdown="1">
<summary>Đáp án</summary>

Tỷ lệ nhóm "Đạt": $$100\% - (35\% + 45\%) = 20\%$$.
Số học sinh nhóm "Đạt": $$200 \cdot 20\% = 40$$ học sinh.

</details>

**Bài tập 2 (Thông hiểu).** Một hình quạt tròn trên biểu đồ có góc ở tâm bằng $$72^\circ$$. Hình quạt đó biểu diễn bao nhiêu phần trăm của tổng thể?

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{72^\circ}{360^\circ} \cdot 100\% = 20\%$$.

</details>

**Bài tập 3 (Vận dụng).** Thu nhập hàng tháng của một gia đình là $$24\,000\,000$$ đồng, được chia vào $$4$$ mục trên biểu đồ hình quạt tròn: Ăn uống ($$40\%$$), Nhà ở ($$25\%$$), Giáo dục ($$20\%$$) và Tiết kiệm. Tính số tiền Tiết kiệm mỗi tháng và góc ở tâm của mục Tiết kiệm.

<details markdown="1">
<summary>Đáp án</summary>

- Tỷ lệ Tiết kiệm: $$100\% - (40\% + 25\% + 20\%) = 15\%$$.
- Số tiền Tiết kiệm: $$24\,000\,000 \cdot 15\% = 3\,600\,000$$ đồng.
- Góc ở tâm: $$15\% \cdot 360^\circ = 54^\circ$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cả hình tròn tượng trưng cho **$$100\%$$** tổng thể và góc ở tâm **$$360^\circ$$**.
- Quy đổi nhanh: mỗi $$1\%$$ ứng với **$$3{,}6^\circ$$**, nên $$\alpha = p \cdot 3{,}6^\circ$$ và $$p\% = \dfrac{\alpha}{360^\circ} \cdot 100\%$$.
- Chỉ dùng biểu đồ hình quạt tròn khi muốn biểu diễn **cơ cấu thành phần** của một tổng thể tại một thời điểm, không dùng để theo dõi xu hướng qua nhiều mốc thời gian.
</div>
