---
layout: ttt_article
title: "Một số bài toán tối ưu"
slug: mot-so-bai-toan-toi-uu
section: "Dạy - Học"
author: "Phạm Minh Đức, Trần Thanh Tra"
issue: "268"
month: 5
year: 2025
pages: "10–13"
magazine_pages: "10–13"
order: 100
lang: vi
permalink: /ttt/268/10-mot-so-bai-toan-toi-uu/
---

**DẠY - HỌC CHƯƠNG TRÌNH GIÁO DỤC PHỔ THÔNG MỚI - CHƯƠNG TRÌNH 2018**

*PHẠM MINH ĐỨC (Trường THCS Hoàng Mai, Hà Nội)*
*TRẦN THANH TRA (Trường THCS Chu Văn An, Ngô Quyền, Hải Phòng)*

Những năm gần đây, chương trình môn Toán cấp THCS đã chú trọng tăng cường các bài toán có yếu tố thực tiễn như: toán về chi tiêu, hình học gắn với đo đạc – xây dựng, bài toán tỉ lệ – phần trăm trong mua bán, thống kê số liệu, cũng như các bài toán tối ưu, nơi học sinh phải tìm phương án tốt nhất trong những điều kiện ràng buộc cụ thể. Chính vì vậy, việc rèn luyện tư duy qua các bài toán tối ưu không chỉ giúp học sinh hiểu sâu bản chất toán học, tăng khả năng lập luận mà còn phát triển năng lực giải quyết vấn đề – một trong những năng lực cốt lõi của chương trình giáo dục hiện nay. Điều này đòi hỏi giáo viên cần thiết kế bài giảng theo hướng phát triển năng lực, lựa chọn bài toán gần gũi với đời sống, giúp học sinh thấy được tính ứng dụng của toán học. Trong bài viết này, chúng ta sẽ tìm hiểu thế nào là bài toán tối ưu và tìm lời giải một số bài toán tối ưu.

### Bài toán tối ưu

Bài toán tối ưu là những bài toán vận dụng kiến thức toán học để giải quyết một tình huống thực tế với điều kiện tối ưu. Bài toán tối ưu có vai trò rất quan trọng trong nhiều lĩnh vực của cuộc sống, khoa học, kĩ thuật và kinh tế. Cụ thể:

- Giải quyết các vấn đề thực tiễn hiệu quả: Giúp tìm ra phương án tốt nhất trong nhiều lựa chọn: tối ưu hóa chi phí sản xuất, tối ưu hóa thời gian vận chuyển, phân bổ nguồn lực hợp lí.
- Nâng cao hiệu quả hoạt động: Tối ưu hóa lợi nhuận, giảm chi phí; phân phối công việc, lịch trình, nhân sự hiệu quả; thiết kế hệ thống hoạt động với hiệu suất cao nhất.

Khi làm bài toán có yếu tố thực tế, học sinh phải đọc kĩ đề bài và làm một số công việc như sau:

Thứ nhất, từ tình huống thực tế học sinh phải chuyển sang mô hình toán học.

Thứ hai, dùng kiến thức toán học để giải quyết bài toán và kết luận bài toán.

Chính vì vậy kĩ năng đọc hiểu của học sinh rất quan trọng. Học sinh phải hiểu được biểu thức cần xây dựng là gì, khi xây dựng biểu thức thì biến số của biểu thức là biến nào, biểu thức và biến là giá trị thực tế nào trong bài toán.

## Bài toán tối ưu trong hình học và xây dựng

**Bài toán 1.** Bạn Quân dự định trang trí bảng tin của lớp bằng các họa tiết hình vuông. Để tạo ra các hình vuông, bạn Quân cắt đoạn dây dài $$90\text{ cm}$$ thành ba đoạn nhỏ. Sau đó mỗi đoạn nhỏ được uốn lại thành một hình vuông (hình bên dưới). Hỏi phải chia đoạn dây thành ba phần có độ dài như thế nào để tổng diện tích các hình vuông có giá trị nhỏ nhất?

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/mot-so-bai-toan-toi-uu-fig1.svg" alt="Đoạn dây AD chia thành ba phần uốn thành ba hình vuông">
  <figcaption>Hình vẽ bài toán 1.</figcaption>
</figure>

**Lời giải.** Gọi chiều dài các đoạn dây sau khi cắt lần lượt là $$a, b, c \ (\text{cm})$$ $$(0 < a, b, c < 90)$$.

Khi uốn các sợi dây thành các hình vuông thì chiều dài cạnh hình vuông là $$\frac{a}{4}, \frac{b}{4}, \frac{c}{4} \ (\text{cm})$$.

Gọi $$S$$ là tổng diện tích các hình vuông thì

$$
S = \frac{1}{16}(a^2 + b^2 + c^2) \ (\text{cm}^2).
$$

Do $$a + b + c = 90$$ nên ta có

$$
a^2 + b^2 + c^2 = a^2 + b^2 + (90 - a - b)^2
$$

$$
= a^2 + b^2 + 90^2 + a^2 + b^2 - 180a - 180b + 2ab
$$

$$
= (a^2 - 60a + 900) + (b^2 - 60b + 900) + (a^2 + 2ab + b^2 - 120a - 120b + 3600) + 2700
$$

$$
= (a - 30)^2 + (b - 30)^2 + (a + b - 60)^2 + 2700 \ge 2700.
$$

Do đó $$S \ge \frac{1}{16} \cdot 2700 = 168{,}75$$.

Dấu đẳng thức xảy ra khi $$a = b = c = 30$$.

Vậy cần chia đoạn dây thành ba phần, mỗi phần bằng $$30\text{ cm}$$ thì tổng diện tích các hình vuông thu được có giá trị nhỏ nhất.

**Bài toán 2.** Tại một góc nhỏ của hồ nước hình chữ nhật, người ta đóng một cái cọc ở vị trí $$K$$ cách bờ $$AB$$ là $$1$$ mét và cách bờ $$AC$$ là $$8$$ mét, rồi dùng một cây sào ngăn một góc nhỏ của hồ để thả bèo. Tính chiều dài ngắn nhất của cây sào để cây sào có thể chạm vào hai bờ $$AB, AC$$ và cây cọc $$K$$ (coi đường kính của cây sào là không đáng kể).

**Lời giải.** Giả sử cây sào chạm vào bờ $$AB, AC$$ lần lượt tại vị trí $$P, Q$$ như hình vẽ.

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/mot-so-bai-toan-toi-uu-fig2.svg" alt="Góc hồ chữ nhật BAC với cọc K và cây sào PQ">
  <figcaption>Hình vẽ bài toán 2.</figcaption>
</figure>

Đặt $$AP = x \ (\text{m})$$, $$AQ = y \ (\text{m})$$ $$(x > 0, y > 0)$$.

Gọi $$E, F$$ theo thứ tự là chân đường vuông góc kẻ từ $$K$$ xuống $$AB, AC$$ thì $$KE = 1 \ (\text{m})$$, $$KF = 8 \ (\text{m})$$.

Dễ thấy các tam giác $$PEK$$ và $$PAQ$$ đồng dạng nên ta có

$$
\frac{EK}{AQ} = \frac{PE}{PA}, \quad \text{suy ra } \frac{1}{y} = \frac{x - 8}{x} \quad \text{hay } \frac{8}{x} + \frac{1}{y} = 1.
$$

Áp dụng định lí Pythagore cho tam giác $$PAQ$$ vuông tại $$A$$, ta có

$$
PQ^2 = AP^2 + AQ^2 = x^2 + y^2 = (x - 10)^2 + (y - 5)^2 + 20x + 10y - 125
$$

$$
\ge 20x + 10y - 125 = (20x + 10y)\left(\frac{8}{x} + \frac{1}{y}\right) - 125
$$

$$
= \frac{20x}{y} + \frac{80y}{x} + 45 \ge 2\sqrt{\frac{20x}{y} \cdot \frac{80y}{x}} + 45 = 125.
$$

Suy ra $$PQ \ge 5\sqrt{5}$$.

Dấu đẳng thức xảy ra khi $$x = 10, y = 5$$.

Vậy chiều dài ngắn nhất của cây sào là $$5\sqrt{5} \ (\text{m})$$.

**Bài toán 3.** Người ta muốn thiết kế một bể cá bằng kính không có nắp và có một vách ngăn cùng bằng kính ở giữa để chia bể cá thành hai ngăn. Biết thể tích bể là $$72\text{ dm}^3$$ và chiều rộng là $$a \ (\text{dm})$$, chiều dài là $$b \ (\text{dm})$$, chiều cao là $$3 \ (\text{dm})$$ như hình vẽ.

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/mot-so-bai-toan-toi-uu-fig3.svg" alt="Bể cá bằng kính không nắp có vách ngăn ở giữa">
  <figcaption>Hình vẽ bài toán 3.</figcaption>
</figure>

Tính độ dài $$a, b$$ để vật liệu làm bể cá là ít nhất (tính cả tấm kính ở giữa), coi bề dày các tấm kính như nhau và không ảnh hưởng đến thể tích của bể.

**Lời giải.** Vì bể cá có thể tích bằng $$72\text{ dm}^3$$ nên $$3ab = 72$$ hay $$ab = 24$$.

Để vật liệu làm bể cá là ít nhất thì tổng diện tích của bốn mặt bên, mặt đáy và tấm kính ở giữa phải nhỏ nhất. Gọi diện tích đó là $$S$$ thì

$$
S = 2(a + b) \cdot 3 + ab + 3a \ (\text{dm}^2).
$$

Ta có

$$
S = 9a + 6b + 24 \ge 2\sqrt{9a \cdot 6b} + 24 = 2\sqrt{54ab} + 24 = 2\sqrt{54 \cdot 24} + 24 = 96.
$$

Dấu đẳng thức xảy ra khi $$9a = 6b$$, $$ab = 24$$, suy ra $$a = 4, b = 6$$.

Vậy để vật liệu làm bể cá là ít nhất thì $$a = 4 \ (\text{dm})$$, $$b = 6 \ (\text{dm})$$.

**Bài toán 4.** Tại vị trí một khu đất có sẵn một bức tường cũ dài $$12\text{ m}$$, người ta dự định xây một cái bể nền hình chữ nhật với diện tích $$112\text{ m}^2$$. Biết rằng giá để sửa $$1\text{ m}$$ chiều dài của bức tường cũ bằng $$25\%$$ giá xây $$1\text{ m}$$ chiều dài bức tường mới; giá công phá dỡ $$1\text{ m}$$ chiều dài bức tường cũ và tận dụng vật liệu đã gỡ ra để xây $$1\text{ m}$$ chiều dài mới bằng $$50\%$$ của giá xây dựng $$1\text{ m}$$ chiều dài với vật liệu mới. Hỏi trong điều kiện như vậy, nên tận dụng giữ lại bao nhiêu mét tường cũ để kinh phí xây dựng là ít nhất?

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/mot-so-bai-toan-toi-uu-fig4.svg" alt="Sơ đồ bức tường cũ và nền bể hình chữ nhật kích thước x và y">
  <figcaption>Hình vẽ bài toán 4.</figcaption>
</figure>

**Lời giải.** Gọi chiều dài giữ lại của bức tường cũ là $$x \ (\text{m})$$ $$(0 \le x \le 12)$$ thì chiều dài phá đi là $$12 - x \ (\text{m})$$.

Nếu $$a$$ là giá xây $$1 \ (\text{m})$$ chiều dài bức tường với vật liệu mới thì giá sửa chữa $$x \ (\text{m})$$ dài tường cũ là $$\frac{ax}{4}$$; giá xây $$12 - x \ (\text{m})$$ bằng tận dụng vật liệu cũ là $$\frac{a(12 - x)}{2}$$.

Để hoàn thành việc xây cạnh $$y$$ phải xây $$y - (12 - x) \ (\text{m})$$ dài nữa và tốn thêm $$a(x + y - 12)$$.

Giá xây hai bức tường còn lại là $$a(x + y)$$.

Gọi $$T$$ là tổng số tiền xây tường thì

$$
T = \frac{ax}{4} + \frac{a(12 - x)}{2} + a(x + y - 12) + ax + ay = \frac{a(7x + 8y)}{4} - 6a.
$$

Biểu thức này nhỏ nhất khi $$7x + 8y$$ nhỏ nhất, với $$xy = 112$$.

Ta có

$$
7x + 8y \ge 2\sqrt{7x \cdot 8y} = 2\sqrt{56xy} = 112\sqrt{2}.
$$

Dấu đẳng thức xảy ra khi $$7x = 8y$$, $$xy = 112$$, suy ra $$x = \sqrt{128} \approx 11{,}3 \ (\text{m})$$.

Vậy nên tận dụng giữ lại $$11{,}3 \ (\text{m})$$ chiều dài của bức tường.

## Bài toán tối ưu quãng đường, thời gian, nhiên liệu

**Bài toán 5.** Trong hình bên dưới, quãng đường $$AB$$ dài $$5\text{ km}$$, quãng đường $$BC$$ dài $$26\text{ km}$$, góc $$ABC$$ là góc vuông.

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/mot-so-bai-toan-toi-uu-fig5.svg" alt="Tam giác vuông ABC tại B với điểm M trên BC">
  <figcaption>Hình vẽ bài toán 5.</figcaption>
</figure>

Một người có kế hoạch đi xe đạp từ vị trí $$A$$ đến một vị trí $$M$$ trên quãng đường $$BC$$ với vận tốc $$12\text{ km/h}$$, sau đó lại đi từ $$M$$ đến $$C$$ với vận tốc $$13\text{ km/h}$$. Người đó cần chọn vị trí $$M$$ cách $$B$$ một khoảng bằng bao nhiêu km để tổng thời gian đi từ $$A$$ đến $$M$$ và từ $$M$$ đến $$C$$ là ít nhất?

*(Trích đề thi thử THPT chuyên ĐHSP Hà Nội, năm 2025)*

**Lời giải.** Gọi khoảng cách từ $$M$$ đến $$B$$ là $$x \ (\text{km})$$ $$(0 < x < 26)$$.

Khoảng cách từ $$M$$ đến $$A$$ là $$\sqrt{x^2 + 25} \ (\text{km})$$.

Khoảng cách từ $$M$$ đến $$C$$ là $$26 - x \ (\text{km})$$.

Gọi $$T$$ là thời gian đi từ $$A$$ đến $$C$$ thì

$$
T = \frac{\sqrt{x^2 + 25}}{12} + \frac{26 - x}{13} = \frac{13\sqrt{x^2 + 25} + 12(26 - x)}{156} \quad (\text{giờ}).
$$

Ta có

$$
13\sqrt{x^2 + 25} = \sqrt{169x^2 + 4225} = \sqrt{144x^2 + (25x^2 + 3600) + 625}
$$

$$
\ge \sqrt{144x^2 + 600x + 625} = \sqrt{(12x + 25)^2} = 12x + 25.
$$

Do đó

$$
T \ge \frac{12x + 25 + 12(26 - x)}{156} = \frac{337}{156}.
$$

Dấu đẳng thức xảy ra khi $$25x^2 = 3600$$ hay $$x = 12$$.

Vậy ta cần chọn điểm $$M$$ cách $$B$$ một khoảng $$12\text{ km}$$ thì tổng thời gian đi là ít nhất.

**Bài toán 6.** Một đường dây điện được nối từ một nhà máy điện ở vị trí $$A$$ đến một hòn đảo ở vị trí $$C$$. Khoảng cách ngắn nhất từ $$C$$ đến đường bờ biển $$AB$$ là $$1\text{ km}$$, khoảng cách từ $$B$$ đến $$A$$ là $$4\text{ km}$$. Chi phí lắp đặt mỗi km dây điện trên biển là $$5000\text{ USD}$$, còn trên đất liền là $$3000\text{ USD}$$. Hỏi điểm $$S$$ nằm trên đường bờ biển $$AB$$ cách vị trí $$A$$ bao nhiêu km để khi mắc dây điện từ $$A$$ qua $$S$$, rồi từ $$S$$ đến $$C$$ có chi phí thấp nhất? (coi đường dây nối giữa các điểm là một đoạn thẳng).

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/mot-so-bai-toan-toi-uu-fig6.svg" alt="Đường dây điện từ nhà máy A qua điểm S trên bờ biển AB đến đảo C">
  <figcaption>Hình vẽ bài toán 6.</figcaption>
</figure>

**Lời giải.** Gọi khoảng cách từ $$S$$ đến $$C$$ là $$x \ (\text{km})$$ $$(x = SC > BC = 1)$$.

Khi đó $$SB = \sqrt{SC^2 - BC^2} = \sqrt{x^2 - 1} \ (\text{km})$$.

Suy ra $$SA = AB - SB = 4 - \sqrt{x^2 - 1} \ (\text{km})$$.

Gọi $$T$$ là chi phí lắp đặt đường dây điện nối từ vị trí $$A$$ qua $$S$$ rồi từ $$S$$ đến vị trí $$C$$ thì

$$
T = 5000x + 3000(4 - \sqrt{x^2 - 1}) \quad (\text{USD}).
$$

Ta có

$$
T = 5000x - 3000\sqrt{(x - 1)(x + 1)} + 12000
$$

$$
= 500\bigl[10x - 6\sqrt{(x - 1)(x + 1)}\bigr] + 12000
$$

$$
= 500\bigl[9x - 9 - 2\sqrt{(9x - 9)(x + 1)} + x + 1\bigr] + 16000
$$

$$
= 500\bigl(\sqrt{9x - 9} - \sqrt{x + 1}\bigr)^2 + 16000 \ge 16000.
$$

Dấu đẳng thức xảy ra khi $$\sqrt{9x - 9} = \sqrt{x + 1}$$ hay $$x = \frac{5}{4}$$.

Khi đó

$$
SA = 4 - \sqrt{\left(\frac{5}{4}\right)^2 - 1} = \frac{13}{4} \ (\text{km}).
$$

Vậy chi phí lắp đặt thấp nhất là $$16000\text{ USD}$$ và điểm $$S$$ trên đường bờ biển, cách $$A$$ một khoảng bằng $$\frac{13}{4} \ (\text{km})$$.

## Bài toán tối ưu chi phí hoặc lợi nhuận

**Bài toán 7.** *"Sắc Xuân Hoàng Mai"* là chương trình do trường THCS Hoàng Mai tổ chức hàng năm vào dịp Tết, nhằm tạo sân chơi bổ ích giúp học sinh hiểu hơn về truyền thống Tết của dân tộc Việt Nam. "Hội chợ Xuân" là một trong những hoạt động hấp dẫn thuộc chương trình này. Trong hội chợ, một lớp dự định bán lạp xưởng nướng để gây quỹ từ thiện. Lớp nhập mỗi chiếc lạp xưởng với giá $$10$$ nghìn đồng và bán ra với giá $$15$$ nghìn đồng. Với mức giá này, lớp dự đoán sẽ bán được $$150$$ chiếc trong ngày hội chợ. Nhằm thu hút thêm khách hàng, lớp dự định giảm giá bán. Theo ước tính, nếu cứ giảm giá mỗi chiếc $$1$$ nghìn đồng thì số lượng bán ra sẽ tăng thêm $$50$$ chiếc. Hỏi lớp nên bán với giá mới là bao nhiêu để sau khi giảm giá lợi nhuận thu được sẽ cao nhất?

**Lời giải.** Gọi số tiền mà lớp đó dự định giảm giá là $$x$$ (nghìn đồng) $$(0 \le x < 5)$$.

Lợi nhuận khi bán được một chiếc lạp xưởng là $$5 - x$$ (nghìn đồng).

Số lạp xưởng mà lớp sẽ bán được trong ngày hội chợ là $$150 + 50x$$ (chiếc).

Gọi $$T$$ là lợi nhuận mà lớp đó thu được thì

$$
T = (5 - x)(150 + 50x) \quad (\text{nghìn đồng}).
$$

Để có doanh thu lớn nhất thì $$T$$ đạt giá trị lớn nhất.

Ta có

$$
T = 50(5 - x)(3 + x) \le 50 \cdot \left(\frac{5 - x + 3 + x}{2}\right)^2 = 800.
$$

Dấu đẳng thức xảy ra khi $$5 - x = 3 + x$$ hay $$x = 1$$.

Vậy lợi nhuận thu được lớn nhất là $$800$$ nghìn đồng và lớp đó nên bán mỗi chiếc lạp xưởng với giá $$14$$ nghìn đồng.

**Bài toán 8.** Một rạp chiếu phim có $$120$$ ghế, giá vé hiện tại là $$100$$ nghìn đồng mỗi vé. Với giá này thì rạp sẽ bán hết $$120$$ vé cho mỗi lần chiếu. Ban quản lý rạp chiếu phim đang xem xét việc tăng giá vé để tối ưu hóa doanh thu. Sau khi thử nghiệm, người ta nhận thấy cứ mỗi lần tăng giá thêm $$5$$ nghìn đồng mỗi vé thì số ghế bị bỏ trống sẽ tăng thêm $$4$$ ghế. Hỏi mức giá vé mới là bao nhiêu để rạp phim đạt doanh thu lớn nhất?

**Lời giải.** Gọi số lần tăng giá là $$x$$ (lần) ($$x$$ nguyên dương).

Giá mỗi vé sau $$x$$ lần tăng là $$100 + 5x$$ (nghìn đồng).

Số vé bán được sau $$x$$ lần tăng giá là $$120 - 4x$$.

Gọi $$T$$ là tổng số tiền thu được thì

$$
T = (100 + 5x)(120 - 4x) \quad (\text{nghìn đồng}).
$$

Để có doanh thu lớn nhất thì $$T$$ đạt giá trị lớn nhất.

Ta có

$$
T = -20x^2 + 200x + 12000 = -20(x^2 - 10x + 25) + 12500 = -20(x - 5)^2 + 12500 \le 12500.
$$

Dấu đẳng thức xảy ra khi $$x = 5$$.

Vậy rạp chiếu phim cần bán với mức giá mới cho mỗi vé là $$125000$$ đồng thì doanh thu cho mỗi lần chiếu phim là lớn nhất, giá trị lớn nhất đó là $$12500000$$ đồng.
