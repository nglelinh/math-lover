---
layout: ttt_article
title: "Ứng dụng bất đẳng thức để giải bài toán thực tế"
issue: "267"
order: 100
pages: "10–15"
section: "Dạy - Học"
author: "Phạm Văn Tưởng (TP. Hồ Chí Minh)"
permalink: /ttt/267/10-ung-dung-bat-dang-thuc-de-giai-bai-toan-thuc-te/
---

*Chương trình giáo dục phổ thông mới - Chương trình 2018*

Chương trình GDPT 2018 đã đưa Toán học gắn với thực tiễn đời sống qua những bài toán có nội dung thực tế. Trong quá trình giảng dạy, chúng tôi thấy rằng học sinh rất hứng thú với những bài toán này. Tuy nhiên, khi tiếp cận lớp bài toán có vận dụng bất đẳng thức để giải quyết, học sinh còn gặp nhiều khó khăn. Do đó, chúng tôi viết bài này mong giúp các bạn học sinh có hướng tiếp cận tốt hơn khi gặp những bài toán như vậy. Dưới đây là một số bài toán được chúng tôi sưu tầm trong một số đề minh họa của các trường trên cả nước để bạn đọc tham khảo.

Trước tiên, ta dễ dàng chứng minh được các bất đẳng thức sau:

Với $$a, b, c$$ là các số thực không âm, ta có:

- $$a + b \ge 2\sqrt{ab}$$. Dấu đẳng thức xảy ra khi $$a = b$$.
- $$a + b + c \ge 3\sqrt[3]{abc}$$. Dấu đẳng thức xảy ra khi $$a = b = c$$.

## Bài toán 1

Sân nhà bác Hai có dạng hình vuông $$ABCD$$ cạnh là $$8\text{ m}$$. Bác muốn lát gạch màu khác để trang trí phần sân hình vuông $$MNPQ$$ nội tiếp trong sân hình vuông $$ABCD$$ như hình sau. Tìm vị trí của $$M, N, P, Q$$ tương ứng trên các cạnh $$AB, BC, CD, DA$$ để phần sân hình vuông $$MNPQ$$ có diện tích nhỏ nhất.

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/ung-dung-bat-dang-thuc-de-giai-bai-toan-thuc-te-fig1.svg" alt="Hình vuông MNPQ nội tiếp trong hình vuông ABCD">
  <figcaption>Hình vẽ Bài toán 1: Hình vuông \(MNPQ\) nội tiếp hình vuông \(ABCD\).</figcaption>
</figure>

**Hướng dẫn.** Ta dễ chứng minh được $$\triangle AMQ = \triangle BNM = \triangle CPN = \triangle DQP$$ nên $$AM = DQ$$. Do đó $$AM + AQ = 8$$.

Hình vuông $$MNPQ$$ có diện tích nhỏ nhất khi tổng diện tích bốn tam giác vuông $$AMQ, BNM, CPN, DQP$$ là lớn nhất.

Gọi $$S$$ là tổng diện tích bốn tam giác đó, ta có

$$S = 2AM \cdot AQ \le \frac{(AM + AQ)^2}{2} = \frac{8^2}{2} = 32.$$

Dấu đẳng thức xảy ra khi $$AM = AQ = MB$$ hay $$M$$ là trung điểm $$AB$$.

Vậy khi $$M, N, P, Q$$ lần lượt là trung điểm của các cạnh $$AB, BC, CD, DA$$ thì hình vuông $$MNPQ$$ có diện tích nhỏ nhất bằng $$S_{ABCD} - S = 64 - 32 = 32\text{ (m}^2\text{)}$$.

## Bài toán 2

Bạn An muốn làm một chiếc hộp không có nắp dạng hình hộp chữ nhật, mặt đáy chiếc hộp là hình vuông. Hãy tìm độ dài cạnh đáy và chiều cao của chiếc hộp để tổng diện tích các mặt của chiếc hộp là nhỏ nhất, biết rằng thể tích chiếc hộp là $$4\text{ dm}^3$$.

**Hướng dẫn.** Gọi độ dài cạnh đáy và chiều cao của chiếc hộp lần lượt là $$x\text{ (dm)}$$ và $$y\text{ (dm)}$$.

Do thể tích của chiếc hộp là $$4\text{ dm}^3$$ nên $$x^2 y = 4$$ hay $$y = \frac{4}{x^2}$$.

Tổng diện tích các mặt của chiếc hộp là $$S = x^2 + 4xy = x^2 + \frac{16}{x}$$. Ta có

$$S = x^2 + \frac{16}{x} = x^2 + \frac{8}{x} + \frac{8}{x} \ge 3\sqrt[3]{x^2 \cdot \frac{8}{x} \cdot \frac{8}{x}} = 12.$$

Dấu đẳng thức xảy ra khi $$x = 2$$, $$y = 1$$.

Vậy khi độ dài cạnh đáy và chiều cao của chiếc hộp lần lượt là $$2\text{ dm}$$ và $$1\text{ dm}$$ thì tổng diện tích các mặt của chiếc hộp là nhỏ nhất và bằng $$12\text{ dm}^2$$.

## Bài toán 3

Bạn Nam làm một chiếc hộp dạng hình lăng trụ đứng $$ABCD.A'B'C'D'$$, đáy là hình thoi. Biết thể tích của chiếc hộp là $$1280\text{ cm}^3$$ và chiều cao là $$20\text{ cm}$$. Hỏi diện tích xung quanh nhỏ nhất của chiếc hộp mà bạn Nam làm là bao nhiêu?

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/ung-dung-bat-dang-thuc-de-giai-bai-toan-thuc-te-fig2.svg" alt="Hình lăng trụ đứng ABCD.A'B'C'D' đáy là hình thoi">
  <figcaption>Hình vẽ Bài toán 3: Hình lăng trụ đứng \(ABCD.A'B'C'D'\) đáy hình thoi.</figcaption>
</figure>

**Hướng dẫn.** Đặt $$AC = 2x\text{ (cm)}$$, $$BD = 2y\text{ (cm)}$$.

Diện tích đáy $$ABCD$$ là $$S = \frac{1}{2} \cdot 2x \cdot 2y = 2xy$$.

Mặt khác $$S = \frac{V}{h} = \frac{1280}{20} = 64\text{ (cm}^2\text{)}$$ nên $$2xy = 64$$.

Diện tích xung quanh của chiếc hộp là $$S_{xq} = 4AB \cdot 20 = 80AB$$. Do đó $$S_{xq}$$ nhỏ nhất khi $$AB$$ nhỏ nhất.

Gọi $$O$$ là giao điểm của $$AC$$ và $$BD$$ thì $$AC$$ vuông góc với $$BD$$ tại $$O$$. Khi đó ta có

$$AB^2 = OA^2 + OB^2 = x^2 + y^2 \ge 2xy = 64,$$

suy ra $$AB \ge 8$$.

Dấu đẳng thức xảy ra khi $$x = y$$ tức là khi $$ABCD$$ là hình vuông.

Vậy diện tích xung quanh nhỏ nhất của chiếc hộp là $$S_{xq} = 80 \cdot 8 = 640\text{ (cm}^2\text{)}$$.

## Bài toán 4

Người ta giăng lưới để nuôi riêng một loại cá trên một góc hồ. Biết rằng lưới được giăng theo một đường thẳng từ một vị trí trên bờ ngang đến một vị trí trên bờ dọc và phải đi qua một cái cọc đã cắm sẵn ở vị trí $$A$$ như hình sau. Hỏi diện tích nhỏ nhất có thể giăng lưới là bao nhiêu? Biết rằng khoảng cách từ cọc đến bờ ngang là $$5\text{ m}$$ và khoảng cách từ cọc đến bờ dọc là $$12\text{ m}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/ung-dung-bat-dang-thuc-de-giai-bai-toan-thuc-te-fig3.svg" alt="Khu nuôi cá ở góc hồ và mô hình tam giác vuông OBC">
  <figcaption>Hình vẽ Bài toán 4: Khu nuôi cá ở góc hồ với khoảng cách \(AK = 12\text{ m}\), \(AH = 5\text{ m}\).</figcaption>
</figure>

**Hướng dẫn.** Đặt $$CK = x\text{ (m)}$$.

Dễ thấy các tam giác $$AKC$$ và $$BHA$$ đồng dạng nên ta có $$\frac{CK}{AH} = \frac{AK}{BH}$$ hay $$\frac{x}{5} = \frac{12}{BH}$$, suy ra $$BH = \frac{60}{x}$$.

Diện tích của khu nuôi cá là

$$S = \frac{1}{2}(x + 5)\left(\frac{60}{x} + 12\right) = 6x + \frac{150}{x} + 60.$$

Ta có

$$S = 6x + \frac{150}{x} + 60 \ge 2\sqrt{6x \cdot \frac{150}{x}} + 60 = 120.$$

Dấu đẳng thức xảy ra khi $$6x = \frac{150}{x} \Leftrightarrow x = 5$$.

Vậy diện tích nhỏ nhất có thể giăng lưới nuôi cá là $$120\text{ m}^2$$.

## Bài toán 5

Từ một tấm nhôm dạng hình tam giác đều có cạnh bằng $$20\text{ cm}$$. Người ta cắt ở ba góc của tấm nhôm đó ba tam giác để được hình chữ nhật $$MNPQ$$ như hình vẽ dưới đây. Tìm độ dài đoạn thẳng $$MB$$ để hình chữ nhật $$MNPQ$$ có diện tích lớn nhất.

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/ung-dung-bat-dang-thuc-de-giai-bai-toan-thuc-te-fig4.svg" alt="Tam giác đều ABC cắt ba góc để được hình chữ nhật MNPQ">
  <figcaption>Hình vẽ Bài toán 5: Cắt ba góc tam giác đều \(ABC\) được hình chữ nhật \(MNPQ\).</figcaption>
</figure>

**Hướng dẫn.** Gọi độ dài đoạn $$MB$$ là $$x\text{ (cm)}$$ thì $$NC = x\text{ (cm)}$$, $$MN = 20 - 2x\text{ (cm)}$$.

Tam giác $$BMQ$$ vuông tại $$M$$ nên ta có $$QM = BM \tan B = x \tan 60^\circ = x\sqrt{3}\text{ (cm)}$$.

Diện tích hình chữ nhật $$MNPQ$$ là $$S = QM \cdot MN = \sqrt{3}x(20 - 2x)\text{ (cm}^2\text{)}$$.

Ta có

$$S = \sqrt{3}x(20 - 2x) = 2\sqrt{3}x(10 - x) \le 2\sqrt{3} \cdot \frac{(x + 10 - x)^2}{4} = 50\sqrt{3}.$$

Dấu đẳng thức xảy ra khi $$x = 10 - x \Leftrightarrow x = 5$$.

Vậy để hình chữ nhật $$MNPQ$$ có diện tích lớn nhất thì độ dài đoạn $$MB$$ bằng $$5\text{ cm}$$.

## Bài toán 6

Từ một miếng bìa có dạng nửa hình tròn $$(O)$$, An muốn cắt một hình chữ nhật $$MNPQ$$ như hình vẽ bên dưới. Tìm diện tích lớn nhất của hình chữ nhật $$MNPQ$$ mà An cắt được, biết rằng nửa hình tròn $$(O)$$ có bán kính là $$10\text{ cm}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/ung-dung-bat-dang-thuc-de-giai-bai-toan-thuc-te-fig5.svg" alt="Hình chữ nhật MNPQ nội tiếp nửa hình tròn (O)">
  <figcaption>Hình vẽ Bài toán 6: Hình chữ nhật \(MNPQ\) cắt từ nửa hình tròn \((O)\).</figcaption>
</figure>

**Hướng dẫn.** Đặt $$MN = x\text{ (cm)}$$, $$0 < x < 10$$.

Khi đó ta có $$MQ = 2OQ = 2\sqrt{100 - x^2}\text{ (cm)}$$.

Diện tích hình chữ nhật $$MNPQ$$ là $$S = 2x\sqrt{100 - x^2}\text{ (cm}^2\text{)}$$. Ta có

$$S = 2\sqrt{x^2(100 - x^2)} \le x^2 + (100 - x^2) = 100.$$

Dấu đẳng thức xảy ra khi $$x^2 = 100 - x^2$$ hay $$x = 5\sqrt{2}$$.

Vậy diện tích lớn nhất của hình chữ nhật $$MNPQ$$ mà An cắt được là $$100\text{ cm}^2$$.

## Bài toán 7

Người ta muốn làm một vườn rau có dạng hình chữ nhật, diện tích là $$640\text{ m}^2$$. Để tạo thêm cảnh quan xung quanh đẹp hơn, người ta mở rộng thêm bốn phần diện tích để trồng hoa, tạo thành một đường tròn như hình vẽ. Biết tâm hình tròn trùng với giao điểm hai đường chéo của hình chữ nhật. Hỏi phải chọn kích thước của hình chữ nhật như thế nào để diện tích của bốn phần đất trồng hoa là nhỏ nhất?

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/ung-dung-bat-dang-thuc-de-giai-bai-toan-thuc-te-fig6.svg" alt="Hình chữ nhật ABCD nội tiếp đường tròn tâm O">
  <figcaption>Hình vẽ Bài toán 7: Vườn rau hình chữ nhật \(ABCD\) nội tiếp đường tròn tâm \(O\).</figcaption>
</figure>

**Hướng dẫn.** Đặt $$AB = x\text{ (m)}$$, $$BC = y\text{ (m)}$$ ($$x > 0, y > 0$$).

Gọi diện tích hình tròn là $$S_1$$, ta có

$$S_1 = \pi \cdot \frac{AC^2}{4} = \pi \cdot \frac{x^2 + y^2}{4}\text{ (m}^2\text{)}.$$

Gọi diện tích của hình chữ nhật $$ABCD$$ là $$S_2$$, ta có $$S_2 = xy = 640\text{ (m}^2\text{)}$$.

Gọi diện tích phần đất trồng hoa là $$S$$, ta có

$$S = S_1 - S_2 = \pi \cdot \frac{x^2 + y^2}{4} - xy\text{ (m}^2\text{)}.$$

Ta có

$$S = \pi \cdot \frac{x^2 + y^2}{4} - xy \ge \pi \cdot \frac{2xy}{4} - xy = 320\pi - 640.$$

Dấu đẳng thức xảy ra khi $$x = y = 8\sqrt{10}$$.

Vậy để diện tích của bốn phần đất trồng hoa nhỏ nhất thì kích thước của hình chữ nhật là $$AB = BC = 8\sqrt{10}\text{ (m)}$$.

## Bài toán 8

Từ một tấm nhôm hình vuông cạnh $$12\text{ cm}$$, người ta cắt ở bốn góc của tấm nhôm đó bốn hình vuông bằng nhau, mỗi hình vuông có cạnh bằng $$x\text{ (cm)}$$, rồi gấp tấm nhôm lại để được một cái hộp không nắp như hình vẽ dưới đây. Tìm $$x$$ để thể tích của hộp là lớn nhất.

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/ung-dung-bat-dang-thuc-de-giai-bai-toan-thuc-te-fig7.svg" alt="Tấm nhôm hình vuông cắt bốn góc và chiếc hộp không nắp">
  <figcaption>Hình vẽ Bài toán 8: Cắt bốn góc hình vuông cạnh \(x\) để gấp thành hộp không nắp.</figcaption>
</figure>

**Hướng dẫn.** Chiếc hộp tạo thành là một hình hộp có đáy là hình vuông cạnh $$12 - 2x\text{ (cm)}$$ và chiều cao là $$x\text{ (cm)}$$.

Thể tích của chiếc hộp là $$V = x(12 - 2x)^2\text{ (cm}^3\text{)}$$ với $$(0 < x < 6)$$.

Ta có

$$V = \frac{1}{4} \cdot 4x(12 - 2x)(12 - 2x) \le \frac{1}{4}\left(\frac{12 - 2x + 12 - 2x + 4x}{3}\right)^3 = 128.$$

Dấu đẳng thức xảy ra khi $$4x = 12 - 2x$$ hay $$x = 2$$.

Vậy khi $$x = 2\text{ cm}$$ thì thể tích của chiếc hộp là lớn nhất và bằng $$128\text{ cm}^3$$.

## Bài toán 9

Một công ty muốn thiết kế bao bì đựng sữa với thể tích $$100\text{ ml}$$. Bao bì được thiết kế dạng hình trụ hoặc hình hộp chữ nhật có đáy là hình vuông. Hỏi công ty nên thiết kế bao bì theo dạng nào thì tiết kiệm nguyên vật liệu nhất?

**Hướng dẫn.** Đổi $$100\text{ ml} = 100\text{ cm}^3$$.

*Trường hợp 1:* Nếu thiết kế bao bì dạng hình trụ.

Gọi $$R$$ là bán kính và $$h$$ là chiều cao hình trụ.

Thể tích của hình trụ là $$V_t = \pi R^2 h = 100\text{ (cm}^3\text{)}$$.

Diện tích toàn phần của hình trụ là $$S_t = 2\pi Rh + 2\pi R^2\text{ (cm}^2\text{)}$$.

Ta có

$$S_t = \pi Rh + \pi Rh + 2\pi R^2 \ge 3\sqrt[3]{\pi Rh \cdot \pi Rh \cdot 2\pi R^2} = 3\sqrt[3]{2\pi (\pi R^2 h)^2} = 3\sqrt[3]{2\pi \cdot 100^2} \approx 119,27\text{ (cm}^2\text{)}.$$

Dấu đẳng thức xảy ra khi $$\pi Rh = 2\pi R^2$$ hay $$h = 2R$$.

*Trường hợp 2:* Nếu thiết kế bao bì dạng hình hộp chữ nhật có đáy là hình vuông.

Gọi $$x$$ là độ dài cạnh đáy và $$a$$ là chiều cao của hình hộp chữ nhật.

Thể tích của hình hộp chữ nhật là $$V_h = x^2 a = 100\text{ (cm}^3\text{)}$$.

Diện tích toàn phần của hình hộp chữ nhật là $$S_h = 2x^2 + 4xa\text{ (cm}^2\text{)}$$. Ta có

$$S_h = 2x^2 + 2xa + 2xa \ge 3\sqrt[3]{2x^2 \cdot 2xa \cdot 2xa} = 6\sqrt[3]{(x^2 a)^2} = 6\sqrt[3]{100^2} \approx 129,27\text{ (cm}^2\text{)}.$$

Dấu đẳng thức xảy ra khi $$2x^2 = 2xa \Leftrightarrow x = a$$.

Từ hai trường hợp trên, ta thấy rằng công ty nên thiết kế hộp sữa dạng hình trụ có chiều cao gấp hai lần bán kính đáy thì tiết kiệm nguyên vật liệu hơn.

## Bài toán 10

Cửa hầm lò khai thác than có dạng một phần parabol, khoảng cách từ điểm cao nhất của cửa đến mặt đất là $$4\text{ m}$$, khoảng cách giữa hai chân cửa là $$4\text{ m}$$. Người ta muốn gia cố cho cửa lò bằng một khung thép hình chữ nhật sao cho hai đỉnh dưới của khung thép chạm đất, hai đỉnh trên của khung thép chống vào mái hầm như hình vẽ. Tìm kích thước của khung thép để diện tích của hình chữ nhật tạo bởi khung thép là lớn nhất.

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/ung-dung-bat-dang-thuc-de-giai-bai-toan-thuc-te-fig8.svg" alt="Cửa hầm lò dạng parabol rộng 4 m cao 4 m với khung thép hình chữ nhật">
  <figcaption>Hình vẽ Bài toán 10a: Cửa hầm lò dạng parabol và khung thép hình chữ nhật.</figcaption>
</figure>

**Hướng dẫn.** Đặt hệ trục tọa độ $$Oxy$$ như hình vẽ, xem khung sắt là hình chữ nhật $$ABCD$$.

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/ung-dung-bat-dang-thuc-de-giai-bai-toan-thuc-te-fig9.svg" alt="Hệ trục tọa độ Oxy với parabol y = -x^2 và hình chữ nhật ABCD">
  <figcaption>Hình vẽ Bài toán 10b: Parabol \((P): y = -x^2\) và hình chữ nhật \(ABCD\) trên hệ trục \(Oxy\).</figcaption>
</figure>

Parabol $$(P)$$ có phương trình $$y = -x^2$$ và đi qua các điểm $$(0; 0)$$, $$(-2; -4)$$, $$(2; -4)$$.

Do $$C$$ thuộc $$(P)$$ nên $$C(t; -t^2)$$ (với $$0 < t < 2$$).

Khi đó $$BC = 2t$$, $$CD = 4 - t^2$$ (độ dài $$CD$$ được tính theo độ dài hình học là một số dương).

Do đó $$S_{ABCD} = 2t(4 - t^2)$$. Ta có

$$S_{ABCD}^2 = 4t^2(4 - t^2)^2 = 16t^2 \cdot \frac{4 - t^2}{2} \cdot \frac{4 - t^2}{2} \le \frac{16}{27}\left(t^2 + \frac{4 - t^2}{2} + \frac{4 - t^2}{2}\right)^3 = \frac{1024}{27} \Rightarrow S_{ABCD} \le \frac{32\sqrt{3}}{9}.$$

Dấu đẳng thức xảy ra khi $$t = \frac{2\sqrt{3}}{3}$$.

Vậy kích thước của khung thép có chiều rộng là $$\frac{4\sqrt{3}}{3}\text{ (m)}$$ và chiều dài là $$\frac{8}{3}\text{ (m)}$$.

## Bài toán 11

Một cửa hàng xăng dầu cần làm một bồn chứa dầu dạng hình trụ bằng thép có thể tích là $$V = 54\pi\text{ (m}^3\text{)}$$. Giá làm mỗi mét vuông bồn là $$500\,000$$ đồng. Hỏi số tiền ít nhất mà cửa hàng phải trả để làm chiếc bồn là bao nhiêu? (kết quả làm tròn đến hàng đơn vị).

**Hướng dẫn.** Gọi $$R\text{ (m)}$$ là bán kính đáy và $$h\text{ (m)}$$ là chiều cao bồn chứa.

Ta có $$h = \frac{V}{\pi R^2} = \frac{54\pi}{\pi R^2} = \frac{54}{R^2}\text{ (m)}$$.

Diện tích toàn phần của bồn chứa là

$$S_{tp} = 2\pi R^2 + 2\pi Rh = 2\pi R^2 + \frac{108\pi}{R}\text{ (m}^2\text{)}.$$

Chi phí làm bồn thấp nhất khi diện tích toàn phần của bồn là nhỏ nhất.

Ta có

$$S_{tp} = 2\pi R^2 + \frac{54\pi}{R} + \frac{54\pi}{R} \ge 3\sqrt[3]{2\pi R^2 \cdot \frac{54\pi}{R} \cdot \frac{54\pi}{R}} = 54\pi.$$

Dấu đẳng thức xảy ra khi $$2\pi R^2 = \frac{54\pi}{R}$$ hay $$R = 3$$.

Vậy $$S_{tp}$$ đạt giá trị nhỏ nhất bằng $$54\pi\text{ (m}^2\text{)}$$ khi $$R = 3\text{ (m)}$$ và $$h = 6\text{ (m)}$$.

Khi đó số tiền làm bồn ít nhất mà cửa hàng phải trả là $$54\pi \cdot 500\,000 \approx 84\,823\,002$$ (đồng).

## Bài toán 12

Cho hình vuông $$ABCD$$ có cạnh $$30\text{ cm}$$. Trên cạnh $$AB$$ lấy hai điểm $$E, G$$ sao cho $$AE = GB = x\text{ (cm)}$$ và điểm $$E$$ nằm giữa điểm $$A$$ và điểm $$G$$. Qua $$E$$ kẻ đường thẳng vuông góc với $$AB$$ cắt $$CD$$ tại $$F$$. Qua $$G$$ kẻ đường thẳng vuông góc với $$AB$$ cắt $$CD$$ tại $$H$$. Người ta gấp hình vuông theo hai cạnh $$EF$$ và $$GH$$ sao cho cạnh $$AD$$ trùng cạnh $$BC$$ để tạo thành hình lăng trụ đứng khuyết đáy như hình vẽ. Tìm $$x$$ để thể tích hình lăng trụ lớn nhất.

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/ung-dung-bat-dang-thuc-de-giai-bai-toan-thuc-te-fig10.svg" alt="Gấp hình vuông ABCD theo EF và GH thành hình lăng trụ đứng tam giác">
  <figcaption>Hình vẽ Bài toán 12a: Gấp hình vuông \(ABCD\) thành lăng trụ đứng khuyết đáy.</figcaption>
</figure>

**Hướng dẫn.** Kẻ đường cao $$AK$$ của tam giác $$AGE$$. Ta có

$$EG = 30 - 2x\text{ (cm)},\; KE = \frac{EG}{2} = 15 - x\text{ (cm)},$$

$$AK = \sqrt{x^2 - (15 - x)^2} = \sqrt{30x - 225}\text{ (cm)}.$$

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/ung-dung-bat-dang-thuc-de-giai-bai-toan-thuc-te-fig11.svg" alt="Tam giác cân AGE với đường cao AK">
  <figcaption>Hình vẽ Bài toán 12b: Tam giác đáy \(AGE\) với đường cao \(AK\).</figcaption>
</figure>

Diện tích đáy tam giác $$AGE$$ là

$$S_{AGE} = \frac{1}{2} GE \cdot AK = (15 - x)\sqrt{30x - 225}\text{ (cm}^2\text{)}.$$

Thể tích lăng trụ là $$V = 30(15 - x)\sqrt{30x - 225}\text{ (cm}^3\text{)}$$.

Ta có

$$\sqrt[3]{(2x - 15)(15 - x)(15 - x)} \le \frac{(2x - 15) + (15 - x) + (15 - x)}{3} = 5,$$

suy ra $$(2x - 15)(15 - x)(15 - x) \le 125$$.

Do đó $$\sqrt{(2x - 15)(15 - x)(15 - x)} \le 5\sqrt{5}$$.

Vậy

$$V = 30\sqrt{15}\sqrt{(2x - 15)(15 - x)(15 - x)} \le 30\sqrt{15} \cdot 5\sqrt{5} = 750\sqrt{3}.$$

Dấu đẳng thức xảy ra khi $$2x - 15 = 15 - x$$ hay $$x = 10$$.

Vậy với $$x = 10\text{ (cm)}$$ thì thể tích hình lăng trụ lớn nhất và bằng $$750\sqrt{3}\text{ (cm}^3\text{)}$$.

## Bài toán 13

Một công ty sản xuất dụng cụ thể thao nhận được một đơn đặt hàng sản xuất $$8000$$ quả bóng tennis. Công ty này sở hữu một số máy, mỗi máy có thể sản xuất $$30$$ quả bóng trong một giờ. Chi phí thiết lập các máy này là $$200$$ nghìn đồng cho mỗi máy. Khi được thiết lập, hoạt động sản xuất sẽ hoàn toàn diễn ra tự động dưới sự giám sát. Số tiền phải trả cho người giám sát là $$192$$ nghìn đồng một giờ (người này sẽ giám sát tất cả các máy hoạt động). Hỏi số máy công ty nên sử dụng là bao nhiêu để chi phí sản xuất là thấp nhất?

**Hướng dẫn.** Gọi số máy công ty nên sử dụng là $$x$$ (máy) với $$x$$ nguyên dương.

Trong một giờ, số quả bóng tennis sản xuất được là $$30x$$ (quả).

Như vậy, số giờ để sản xuất $$8000$$ quả bóng là $$\frac{8000}{30x}$$ (giờ).

Mỗi giờ phải trả $$192$$ nghìn đồng cho người giám sát và chi phí thiết lập cho mỗi máy là $$200$$ nghìn đồng nên tổng chi phí sản xuất là

$$200000x + \frac{8000}{30x} \cdot 192000\text{ (đồng)}.$$

Ta có

$$200000x + \frac{8000}{30x} \cdot 192000 \ge 2\sqrt{200000x \cdot \frac{51200000}{x}} = 6400000.$$

Dấu đẳng thức xảy ra khi $$200000x = \frac{51200000}{x}$$ hay $$x = 16$$.

Vậy để chi phí sản xuất là thấp nhất thì công ty nên sử dụng $$16$$ máy.

## Bài toán 14

Để thiết kế bể bơi phù hợp với cả người lớn và trẻ em, người ta thường thiết kế phần đáy của bể có độ dốc khoảng $$5$$ độ so với phương nằm ngang. Biết rằng mặt trên của bể là một hình chữ nhật có diện tích là $$400\text{ m}^2$$, chỗ nông nhất của bể bằng $$\frac{1}{16}$$ chiều rộng của bể. Khi xây dựng, người ta thường tính tiền công dựa vào thể tích của bể. Hỏi kích thước của bể là bao nhiêu để thể tích của bể là nhỏ nhất? Nếu người ta bơm nước cách thành của bể là $$50\text{ cm}$$ thì mực nước sâu nhất của bể là bao nhiêu? Để cảnh báo về độ sâu của bể cho người dùng mà không làm ảnh hưởng đến hoạt động bơi lội thì ta nên làm gì? Cho biết $$\tan 5^\circ = 0,09$$.

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/ung-dung-bat-dang-thuc-de-giai-bai-toan-thuc-te-fig12.svg" alt="Mô hình bể bơi dạng hình lăng trụ đứng ABCD.A'B'C'D' đáy hình thang vuông">
  <figcaption>Hình vẽ Bài toán 14: Bể bơi dạng lăng trụ đứng \(ABCD.A'B'C'D'\) nằm ngang với độ dốc đáy \(5^\circ\).</figcaption>
</figure>

**Hướng dẫn.** Gọi chiều rộng của bể là $$a$$, chiều dài của bể là $$b$$, chỗ nông nhất của bể là $$h$$, chỗ sâu nhất của bể là $$h'$$, $$V$$ là thể tích của bể (các kí hiệu trên bể như hình vẽ).

Bể có dạng lăng trụ đứng $$ABCD.A'B'C'D'$$ đặt nằm ngang, đáy của lăng trụ là hình thang vuông $$ABCD$$, chiều cao của lăng trụ là chiều rộng của bể.

Theo bài ra ta có $$ab = 400$$, $$h = \frac{a}{16}$$.

$$h' - h = b \cdot \tan 5^\circ = \frac{400}{a} \cdot 0,09 = \frac{36}{a} \Rightarrow h' = \frac{a}{16} + \frac{36}{a}.$$

$$S_{ABCD} = \frac{1}{2}(h + h')b = \frac{1}{2}\left(\frac{2a}{16} + \frac{36}{a}\right) \cdot \frac{400}{a} = \left(\frac{2a}{16} + \frac{36}{a}\right) \cdot \frac{200}{a}\text{ (m}^2\text{)}.$$

$$V = S_{ABCD} \cdot a = \left(\frac{2a}{16} + \frac{36}{a}\right) \cdot \frac{200}{a} \cdot a = 200\left(\frac{2a}{16} + \frac{36}{a}\right) \ge 200 \cdot 2\sqrt{\frac{2a}{16} \cdot \frac{36}{a}} = 600\sqrt{2}.$$

Dấu đẳng thức xảy ra khi $$\frac{2a}{16} = \frac{36}{a}$$

$$\Leftrightarrow a = 12\sqrt{2} \approx 17\text{ (m)},\; b = \frac{400}{a} = \frac{50\sqrt{2}}{3} \approx 23,6\text{ (m)},$$

$$h = \frac{a}{16} = \frac{3\sqrt{2}}{4} \approx 1,06\text{ (m)},\; h' = \frac{a}{16} + \frac{36}{a} = \frac{9\sqrt{2}}{4} \approx 3,18\text{ (m)}.$$

Vậy thể tích của bể nhỏ nhất là $$600\sqrt{2}\text{ (m}^3\text{)}$$ khi chiều rộng của bể là $$17\text{ (m)}$$, chiều dài của bể là $$23,6\text{ (m)}$$, chỗ nông nhất của bể là $$1,06\text{ (m)}$$, chỗ sâu nhất của bể là $$3,18\text{ (m)}$$.

Khi mực nước cách thành bể là $$50\text{ cm}$$ thì mực nước sâu nhất của bể là $$3,18 - 0,5 = 2,68\text{ (m)}$$.

Để cảnh báo về độ sâu của bể cho người dùng mà không làm ảnh hưởng đến hoạt động bơi lội thì ta có thể viết độ sâu của bể lên phía trong của hai thành bể dọc theo chiều dài theo thứ tự tăng dần. Ngoài ra người ta có thể cảnh báo về độ sâu của bể bằng hệ thống cảm biến laser tự động kết hợp với âm thanh nhắc nhở khi người bơi đến các vùng nước sâu,...
