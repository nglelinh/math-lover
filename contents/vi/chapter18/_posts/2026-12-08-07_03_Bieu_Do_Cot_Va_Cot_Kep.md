---
layout: post
title: "Biểu đồ cột và biểu đồ cột kép"
chapter: '18'
order: 3
lang: vi
categories:
- chapter18
lesson_type: required
excerpt: "Cách đọc, vẽ biểu đồ cột và biểu đồ cột kép để so sánh số liệu giữa các nhóm hoặc qua các mốc thời gian."
---

Khi số liệu lớn hoặc lẻ (như $$137$$, $$248$$, $$92$$) thì biểu đồ tranh trở nên khó vẽ và khó đọc chính xác. Lúc này, **biểu đồ cột** là công cụ chuẩn xác nhất — và khi muốn so sánh hai đối tượng song song (như điểm trung bình năm ngoái và năm nay), ta ghép hai cột cạnh nhau thành **biểu đồ cột kép**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- đọc chính xác số liệu từ biểu đồ cột và biểu đồ cột kép;
- vẽ biểu đồ cột với trục đứng chia đều vạch từ $$0$$, các cột có chiều rộng và khoảng cách bằng nhau;
- so sánh, nhận xét xu hướng tăng giảm hoặc chênh lệch giữa hai nhóm trên biểu đồ cột kép;
- nhận biết các lỗi trình bày (như cắt trục đứng không bắt đầu từ $$0$$) khiến biểu đồ gây hiểu nhầm.

</div>

## Bài toán mở đầu

Tại Hội khỏe Phù Đổng của trường, lớp 6A giành được $$4$$ huy chương Vàng, $$5$$ Bạc, $$3$$ Đồng; trong khi lớp 6B giành được $$3$$ Vàng, $$6$$ Bạc, $$5$$ Đồng. Cô tổng phụ trách muốn đặt thành tích của cả hai lớp lên cùng một hình vẽ để thầy cô và học sinh dễ dàng so sánh từng loại huy chương.

Cùng lúc đó, nhà sách trường học cần thống kê số sách bán được trong tháng vừa qua với các con số lẻ như $$137$$ quyển Toán, $$248$$ quyển Truyện, $$92$$ quyển Khoa học. Nếu dùng biểu đồ tranh, ta gần như không thể biểu diễn chính xác các số lẻ này mà không phải làm tròn.

**Câu hỏi:** Biểu đồ cột và biểu đồ cột kép giải quyết hai bài toán trên bằng cách nào, và vì sao trục đứng của biểu đồ cột cần tuân theo một quy tắc chia vạch nghiêm ngặt?

## Trực giác và Khám phá

Thay vì đếm từng biểu tượng rời rạc như ở biểu đồ tranh, **biểu đồ cột** quy đổi mỗi con số thành **chiều cao** của một hình chữ nhật dựng trên trục số liên tục. Nhờ có trục số chia vạch rõ ràng, một cột có thể cao tới $$137$$ hay $$248$$ đơn vị một cách chính xác mà không cần làm tròn. Mắt người so sánh chiều cao hai cột đứng cạnh nhau cực kì nhạy bén: chỉ cần liếc qua là biết ngay nhóm nào cao nhất, nhóm nào thấp nhất.

Khi muốn so sánh hai bộ số liệu trên cùng các đối tượng (chẳng hạn lớp 6A và lớp 6B ở cùng ba loại huy chương Vàng, Bạc, Đồng), ta chỉ việc đặt hai cột đại diện cho 6A và 6B **đứng sát cạnh nhau** với **hai màu sắc khác nhau**. Sự ghép cặp này tạo thành **biểu đồ cột kép**, giúp ta thấy ngay cả tổng quan lẫn sự chênh lệch ở từng mục.

Hãy thử thay đổi tên nhóm và giá trị trong bảng bên trái của công cụ tương tác dưới đây để quan sát chiều cao các cột và tỉ lệ trục đứng tự động cập nhật như thế nào:

{% include interactive-frame.html path="interactives/chapter18/bar-chart-builder.html" title="Minh hoạ: Vẽ biểu đồ cột từ bảng số liệu" description="Nhập số liệu và quan sát biểu đồ cột tự động dựng theo trục chia đều." height="420px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Biểu đồ cột).**
**Biểu đồ cột** dùng các hình chữ nhật (cột) có **chiều rộng bằng nhau** dựng trên cùng một trục ngang, với chiều cao của mỗi cột biểu diễn số liệu tương ứng của đối tượng đo trên trục đứng.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Biểu đồ cột kép).**
**Biểu đồ cột kép** đặt hai cột có **màu sắc (hoặc hoa văn) khác nhau** đứng sát cạnh nhau cho mỗi đối tượng để so sánh trực tiếp hai bộ số liệu của hai nhóm hoặc tại hai mốc thời gian khác nhau, đi kèm bảng **chú giải** màu sắc.
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc (Các bước vẽ biểu đồ cột và cột kép chuẩn).**
Để vẽ một biểu đồ cột rõ ràng, trung thực, ta thực hiện theo $$4$$ bước:

1. **Vẽ hai trục vuông góc:** trục ngang ghi tên các đối tượng/nhóm; trục đứng biểu diễn số liệu, **bắt đầu từ $$0$$** với các khoảng chia vạch đều nhau (ví dụ: $$0, 20, 40, 60,\dots$$).
2. **Dựng các cột:** các cột có **chiều rộng bằng nhau** và khoảng cách giữa các nhóm cột đều nhau. Với biểu đồ cột kép, hai cột trong cùng một nhóm đặt sát nhau và tô hai màu phân biệt.
3. **Ghi số liệu:** ghi giá trị cụ thể lên đỉnh mỗi cột để người đọc vừa nhìn trực quan vừa tra được số chính xác.
4. **Hoàn thiện nhãn:** ghi rõ **tên biểu đồ**, **đơn vị** ở đầu trục đứng (và trục ngang nếu cần), cùng **chú giải** màu sắc đối với biểu đồ cột kép.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp (Biểu đồ gây hiểu nhầm).**
Lỗi phổ biến và nguy hiểm nhất khi vẽ biểu đồ cột là **cắt trục đứng không bắt đầu từ $$0$$** (ví dụ: trục đứng bắt đầu từ $$90$$). Khi đó, một sự chênh lệch rất nhỏ như $$95$$ so với $$100$$ (chỉ hơn nhau khoảng $$5{,}3\%$$) sẽ hiện lên thành cột cao $$5$$ đơn vị và cột cao $$10$$ đơn vị — trông như cao **gấp đôi**! Ngoài ra, vẽ các cột có độ rộng không đều cũng khiến người đọc bị đánh lừa về mặt diện tích.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đọc và phân tích biểu đồ cột kép).**
Số huy chương của hai lớp 6A và 6B tại Hội khỏe Phù Đổng được biểu diễn bằng biểu đồ cột kép với bảng số liệu tương ứng:

| Loại huy chương | Vàng | Bạc | Đồng |
|---|---|---|---|
| **Lớp 6A** | $$4$$ | $$5$$ | $$3$$ |
| **Lớp 6B** | $$3$$ | $$6$$ | $$5$$ |

a) Tính tổng số huy chương của mỗi lớp.
b) Loại huy chương nào có sự chênh lệch lớn nhất giữa hai lớp?
c) Tính tỉ lệ phần trăm huy chương Vàng trong tổng số huy chương của mỗi lớp (làm tròn đến hàng phần mười).

*Giải.*
a) Tổng số huy chương của lớp 6A là $$4 + 5 + 3 = 12$$ (huy chương); của lớp 6B là $$3 + 6 + 5 = 14$$ (huy chương). Lớp 6B nhiều hơn lớp 6A là $$2$$ huy chương.

b) Độ chênh lệch ở từng loại:
- Vàng: $$\lvert 4 - 3 \rvert = 1$$ (huy chương).
- Bạc: $$\lvert 5 - 6 \rvert = 1$$ (huy chương).
- Đồng: $$\lvert 3 - 5 \rvert = 2$$ (huy chương).
Vậy huy chương **Đồng** có sự chênh lệch lớn nhất ($$2$$ huy chương).

c) Tỉ lệ phần trăm huy chương Vàng:
- Lớp 6A: $$\dfrac{4}{12} \cdot 100\% \approx 33{,}3\%$$.
- Lớp 6B: $$\dfrac{3}{14} \cdot 100\% \approx 21{,}4\%$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Chọn khoảng chia vạch trục đứng và tính toán từ bảng số liệu).**
Cửa hàng đồng phục thống kê số áo bán được trong $$4$$ tháng: Tháng 8 ($$140$$ chiếc), Tháng 9 ($$260$$ chiếc), Tháng 10 ($$95$$ chiếc), Tháng 11 ($$185$$ chiếc).
a) Khi vẽ biểu đồ cột, nên chọn khoảng chia vạch trên trục đứng như thế nào?
b) Tính tổng số áo và trung bình mỗi tháng bán được bao nhiêu chiếc?

*Giải.*
a) Giá trị lớn nhất là $$260$$. Ta nên vẽ trục đứng bắt đầu từ $$0$$ đến $$300$$, chia mỗi vạch cách nhau **$$50$$ chiếc** ($$0; 50; 100; 150; 200; 250; 300$$) hoặc **$$20$$ chiếc** nếu muốn đọc vạch chi tiết hơn, rồi ghi rõ số liệu cụ thể ($$140, 260, 95, 185$$) lên đỉnh từng cột.

b) Tổng số áo bán được trong $$4$$ tháng là:

$$140 + 260 + 95 + 185 = 680\text{ (chiếc)}.$$

Trung bình mỗi tháng cửa hàng bán được:

$$680 : 4 = 170\text{ (chiếc)}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (So sánh hai nhóm qua thời gian trên biểu đồ cột kép).**
Một biểu đồ cột kép thống kê số lượng sách Toán và sách Văn bán được tại hiệu sách trong $$3$$ tháng:
- Tháng 1: Toán $$120$$, Văn $$95$$.
- Tháng 2: Toán $$150$$, Văn $$110$$.
- Tháng 3: Toán $$140$$, Văn $$130$$.

a) Nhận xét xu hướng bán của sách Văn qua $$3$$ tháng.
b) Tổng số sách bán được trong cả $$3$$ tháng của môn nào nhiều hơn và nhiều hơn bao nhiêu quyển?

*Giải.*
a) Số sách Văn bán được tăng đều qua cả $$3$$ tháng: từ $$95$$ quyển (Tháng 1) lên $$110$$ quyển (Tháng 2) và đạt $$130$$ quyển (Tháng 3).

b) Tổng số sách Toán bán được là: $$120 + 150 + 140 = 410$$ (quyển).
Tổng số sách Văn bán được là: $$95 + 110 + 130 = 335$$ (quyển).
Sách Toán bán được nhiều hơn sách Văn: $$410 - 335 = 75$$ (quyển).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Phát hiện sự bóp méo thị giác khi cắt trục đứng).**
Điểm hài lòng của khách hàng đối với sản phẩm A là $$95$$ điểm và sản phẩm B là $$100$$ điểm.
- Nếu vẽ biểu đồ cột có trục đứng bắt đầu từ $$0$$, chiều cao cột B gấp bao nhiêu lần cột A?
- Nếu một quảng cáo vẽ biểu đồ cột có trục đứng bắt đầu từ $$90$$, chiều cao phần cột hiển thị của B sẽ gấp bao nhiêu lần phần cột hiển thị của A?

*Giải.*
- Khi trục đứng bắt đầu từ $$0$$: tỉ số chiều cao của B so với A là $$\dfrac{100}{95} \approx 1{,}05$$ (chỉ nhỉnh hơn khoảng $$5{,}3\%$$).
- Khi trục đứng bắt đầu từ $$90$$: phần cột hiển thị của A cao $$95 - 90 = 5$$ đơn vị, còn của B cao $$100 - 90 = 10$$ đơn vị. Tỉ số chiều cao trên hình lúc này là $$\dfrac{10}{5} = 2$$ (trông như B tốt gấp **đôi** A!).

Đây là ví dụ kinh điển cho thấy vì sao cần kiểm tra vạch gốc $$0$$ trước khi tin vào hình ảnh của một biểu đồ cột.
</div>

## Ứng dụng

Biểu đồ cột và biểu đồ cột kép là hai dạng biểu đồ xuất hiện nhiều nhất trong báo cáo, tin tức và khoa học dữ liệu:

- **Kinh doanh và tài chính:** So sánh doanh thu theo từng quý giữa năm nay và năm trước bằng biểu đồ cột kép giúp ban giám đốc nhận ra ngay quý nào tăng trưởng, quý nào sụt giảm.
- **Khí tượng và môi trường:** Biểu đồ cột biểu diễn lượng mưa trung bình $$12$$ tháng trong năm giúp nông dân và kĩ sư thủy lợi xác định rõ mùa mưa, mùa khô.
- **Tư duy phản biện khi đọc tin tức:** Hiểu quy tắc vạch gốc $$0$$ và độ rộng cột giúp người đọc nhanh chóng phát hiện các biểu đồ "thổi phồng" số liệu trong quảng cáo hoặc tin giả.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa đọc số liệu từ biểu đồ cột]({{ site.baseurl }}/public/images/chapter18/ex_07_03_bar_chart.svg)

**Bài 1.** Trên một biểu đồ cột biểu diễn số học sinh tham gia ngoại khóa của $$4$$ lớp: 6A ($$32$$), 6B ($$28$$), 6C ($$35$$), 6D ($$25$$).
a) Lớp nào có số học sinh tham gia nhiều nhất, ít nhất? Chênh lệch giữa hai lớp đó là bao nhiêu?
b) Tính trung bình số học sinh tham gia ngoại khóa của mỗi lớp.

<details markdown="1">
<summary>Đáp án</summary>

a) Lớp 6C nhiều nhất ($$35$$ bạn), lớp 6D ít nhất ($$25$$ bạn). Chênh lệch: $$35 - 25 = 10$$ (bạn).
b) Trung bình mỗi lớp: $$\dfrac{32 + 28 + 35 + 25}{4} = \dfrac{120}{4} = 30$$ (bạn).

</details>

**Bài 2.** Một biểu đồ cột kép ghi lại số cây trồng được của lớp 6A và 6B trong hai đợt: Đợt 1 (6A: $$24$$, 6B: $$20$$), Đợt 2 (6A: $$30$$, 6B: $$36$$). Tính tổng số cây mỗi lớp trồng được sau cả hai đợt.

<details markdown="1">
<summary>Đáp án</summary>

- Lớp 6A: $$24 + 30 = 54$$ (cây).
- Lớp 6B: $$20 + 36 = 56$$ (cây).

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Khi vẽ biểu đồ cột kép để so sánh số học sinh nam và nữ ở $$4$$ câu lạc bộ, hai cột trong cùng một câu lạc bộ nên đặt cách nhau hay đặt sát nhau? Có thể dùng cùng một màu cho cả hai cột không?

<details markdown="1">
<summary>Đáp án</summary>

Hai cột thuộc cùng một câu lạc bộ phải **đặt sát nhau** (chỉ tách khoảng trống giữa các câu lạc bộ khác nhau) để người đọc dễ ghép cặp so sánh, và bắt buộc phải dùng **hai màu khác nhau** kèm **chú giải** để phân biệt nam và nữ.

</details>

**Bài 4.** Nếu bảng số liệu gồm toàn các giá trị lớn như $$1\,200;\; 1\,550;\; 1\,800;\; 1\,350$$, khoảng chia giữa hai vạch liên tiếp trên trục đứng nên chọn là $$1$$, $$10$$ hay $$200$$? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

Nên chọn khoảng chia là **$$200$$** (từ $$0$$ đến $$2\,000$$ gồm $$10$$ khoảng chia đều) hoặc $$250$$, vì nếu chọn $$1$$ hay $$10$$ thì trên trục đứng sẽ có hàng trăm vạch chia chi chít không thể đọc được. Số liệu chính xác sẽ được ghi thêm trên đỉnh mỗi cột.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Một biểu đồ cột kép so sánh lượng điện tiêu thụ ($$\text{kWh}$$) của hai gia đình A và B trong $$3$$ tháng:
- Tháng 5: A ($$210$$), B ($$190$$).
- Tháng 6: A ($$260$$), B ($$230$$).
- Tháng 7: A ($$240$$), B ($$270$$).

a) Trong tháng nào tổng lượng điện tiêu thụ của cả hai gia đình cao nhất?
b) Tính phần trăm tăng thêm của gia đình B từ Tháng 5 lên Tháng 7 (làm tròn đến hàng phần mười).

<details markdown="1">
<summary>Đáp án</summary>

a) Tổng từng tháng:
- Tháng 5: $$210 + 190 = 400\text{ kWh}$$.
- Tháng 6: $$260 + 230 = 490\text{ kWh}$$.
- Tháng 7: $$240 + 270 = 510\text{ kWh}$$.
Tháng 7 có tổng lượng điện tiêu thụ cao nhất ($$510\text{ kWh}$$).

b) Từ Tháng 5 lên Tháng 7, gia đình B tăng $$270 - 190 = 80\text{ kWh}$$.
Tỉ lệ phần trăm tăng thêm:

$$\dfrac{80}{190} \cdot 100\% \approx 42{,}1\%.$$

</details>

**Bài 6.** Một nhà máy vẽ biểu đồ cột sản lượng năm 2024 ($$500$$ tấn) và năm 2025 ($$550$$ tấn). Trên bản in, cột năm 2024 cao $$4\text{ cm}$$ và trục đứng bắt đầu từ $$0$$. Hỏi cột năm 2025 trên bản in phải cao bao nhiêu xăng-ti-mét?

<details markdown="1">
<summary>Đáp án</summary>

Vì trục đứng bắt đầu từ $$0$$ và chia đều, $$1\text{ cm}$$ ứng với:

$$500 : 4 = 125\text{ (tấn)}.$$

Chiều cao cột năm 2025 phải là:

$$550 : 125 = 4{,}4\text{ (cm)}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Một bảng quảng cáo so sánh tốc độ tải mạng của nhà mạng X ($$102\text{ Mbps}$$) và nhà mạng Y ($$100\text{ Mbps}$$) bằng biểu đồ cột có trục đứng bắt đầu từ $$99\text{ Mbps}$$. Hãy giải thích vì sao biểu đồ này dễ gây hiểu nhầm cho khách hàng, dù các con số ghi trên cột đều đúng sự thật.

<details markdown="1">
<summary>Đáp án</summary>

Dù con số $$102$$ và $$100$$ ghi đúng sự thật, việc cắt trục đứng bắt đầu từ $$99$$ khiến phần cột hiển thị của X cao $$102 - 99 = 3$$ đơn vị còn của Y chỉ cao $$100 - 99 = 1$$ đơn vị. Trên hình vẽ, cột của X cao **gấp $$3$$ lần** cột của Y, tạo cảm giác tốc độ của X nhanh gấp ba lần Y, trong khi thực tế chỉ nhanh hơn đúng $$2\%$$!

</details>

**Bài 8.** Khi cần so sánh doanh thu của $$3$$ cửa hàng qua $$4$$ quý trong năm (tức có $$3$$ nhóm tại mỗi mốc thời gian), ta có thể mở rộng ý tưởng biểu đồ cột kép như thế nào? Có nhược điểm gì nếu ghép quá nhiều cột (ví dụ $$7$$–$$8$$ cột) vào cùng một nhóm?

<details markdown="1">
<summary>Đáp án</summary>

Ta có thể ghép $$3$$ cột sát nhau (biểu đồ cột ghép $$3$$ nhóm) với $$3$$ màu khác nhau và bảng chú giải tương ứng. Tuy nhiên, nếu ghép quá nhiều cột ($$7$$–$$8$$ cột) trong một nhóm thì hình sẽ rất rối, màu sắc khó phân biệt và mắt người khó đối chiếu các cột ở xa nhau.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 9.** Hãy dùng công cụ tương tác ở mục **Trực giác và Khám phá** phía trên để nhập một bảng số liệu thực tế của em (ví dụ: điểm trung bình $$5$$ môn học kì I hoặc số bước chân đi bộ trong $$7$$ ngày), sau đó tự nhận xét xem nên đặt trục đứng chia vạch bước nhảy bằng bao nhiêu để biểu đồ cân đối nhất.

**Bài 10.** Hãy tìm một biểu đồ cột trên báo chí hoặc mạng xã hội, kiểm tra xem biểu đồ đó có đủ $$4$$ yếu tố (tên biểu đồ, trục đứng từ $$0$$, đơn vị, số liệu/chú giải) hay không và viết một đoạn ngắn đánh giá độ trung thực của biểu đồ ấy.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Vì sao trục đứng của biểu đồ cột thông thường nên bắt đầu từ số $$0$$?

<details markdown="1">
<summary>Đáp án</summary>

Nếu trục đứng không bắt đầu từ $$0$$ (ví dụ cắt từ $$50$$), sự chênh lệch chiều cao giữa cột $$52$$ và cột $$56$$ sẽ bị phóng đại gấp nhiều lần so với thực tế, dễ gây hiểu nhầm cho người đọc.

</details>

**Bài tập 2 (Thông hiểu).** Một biểu đồ cột kép thống kê số lượng sách Toán và Văn bán được trong $$3$$ tháng: Tháng 1 (Toán $$120$$, Văn $$95$$), Tháng 2 (Toán $$150$$, Văn $$110$$), Tháng 3 (Toán $$140$$, Văn $$130$$). Tháng nào chênh lệch giữa số sách Toán và Văn là lớn nhất?

<details markdown="1">
<summary>Đáp án</summary>

- Tháng 1: $$120 - 95 = 25$$ quyển.
- Tháng 2: $$150 - 110 = 40$$ quyển.
- Tháng 3: $$140 - 130 = 10$$ quyển.
Chênh lệch lớn nhất là ở **Tháng 2** ($$40$$ quyển).

</details>

**Bài tập 3 (Vận dụng).** Tổng số học sinh tham gia câu lạc bộ của một khối là $$120$$ bạn, gồm $$4$$ câu lạc bộ: Tin học ($$35$$ bạn), Robotics ($$25$$ bạn), Mỹ thuật ($$20$$ bạn) và Thể thao. Tính số học sinh tham gia câu lạc bộ Thể thao và tỷ lệ phần trăm của nhóm này.

<details markdown="1">
<summary>Đáp án</summary>

Số học sinh câu lạc bộ Thể thao: $$120 - (35 + 25 + 20) = 40$$ bạn.
Tỷ lệ phần trăm: $$\dfrac{40}{120} \cdot 100\% \approx 33{,}3\%$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Biểu đồ cột** dùng các cột rộng bằng nhau dựng trên trục ngang; trục đứng chia vạch đều và nên **bắt đầu từ $$0$$** để phản ánh trung thực tỉ lệ chênh lệch.
- **Biểu đồ cột kép** đặt hai cột khác màu đứng sát cạnh nhau cho mỗi đối tượng kèm chú giải để so sánh trực tiếp hai bộ số liệu.
- Luôn ghi đầy đủ tên biểu đồ, đơn vị trục và số liệu trên đỉnh cột.
</div>
