---
layout: ttt_article
title: "Toán học và bóng đá — Một số điều có thể bạn chưa biết"
issue: "188-189"
section: "Toán quanh ta"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
pages: "13–14"
order: 130
---

Trong bài viết này, chúng tôi muốn giới thiệu cũng như trao đổi với bạn đọc các bài toán liên quan đến bóng đá.

**Bài toán 1.** Một quả bóng đá có diện tích bề mặt là $$484\pi\text{ cm}^2$$. Tính thể tích của quả bóng đó.

**Lời giải.** Quả bóng đá có dạng một hình cầu, công thức tính diện tích mặt cầu là $$S = 4\pi r^2$$.

Suy ra $$4\pi r^2 = 484\pi \Leftrightarrow r = 11\text{ (cm)}$$.

Thể tích của quả bóng cũng chính là thể tích hình cầu bán kính $$r$$, có công thức sau:

$$V = \frac{4}{3}\pi r^3.$$

Do đó

$$V = \frac{4}{3}\pi \cdot 11^3 = \frac{5324\pi}{3}\text{ (cm}^3\text{)}.$$

**Thông tin dành cho bạn đọc**

Trong các giải bóng đá chuyên nghiệp và tại giải FIFA World Cup, quả bóng đá có các thông số sau:

- Bán kính 4,3 – 4,5 inch (11 – 11,5 cm).
- Trọng lượng 14 – 16 ounce (400 – 500 g).
- Áp suất 8,5 – 15,6 PS.

**Bài toán 2.** Có một quả bóng được khâu từ 32 miếng da: các miếng hình lục giác đều màu trắng và các miếng hình ngũ giác đều màu đen. Mỗi miếng màu đen chỉ giáp với 5 miếng màu trắng, mỗi miếng màu trắng giáp với 3 miếng màu đen. Hỏi có tất cả bao nhiêu miếng da màu trắng?

**Lời giải.** Gọi số miếng da màu trắng là $$x$$, $$x \in \mathbb{N}^*$$.

Số miếng da màu đen là $$32 - x$$.

Ta nhận thấy mỗi miếng da màu trắng và đen tiếp giáp nhau sẽ tạo ra một biên đen-trắng, gọi tắt là một biên.

Theo đề bài, mỗi miếng da màu đen chỉ giáp với 5 miếng da màu trắng, nên số biên đen-trắng sẽ là $$5(32 - x)$$. (1)

Mỗi miếng da màu trắng chỉ giáp với 3 miếng da màu đen, nên số biên đen-trắng là $$3x$$. (2)

Từ (1) và (2) suy ra $$5(32 - x) = 3x \Leftrightarrow x = 20$$ (thỏa mãn điều kiện).

Vậy số miếng da màu trắng là 20.

**Thông tin dành cho bạn đọc**

- Các vòng chung kết World Cup từ năm 1970 cho đến năm 2002, trái bóng chính thức được tạo bởi từ 20 mảnh ghép hình lục giác đều và 12 mảnh ghép hình ngũ giác đều như bài toán trên.
- Về sau các mảnh ghép của trái bóng chính thức đã được giảm dần, năm 2006 tại Đức, trái bóng còn 14 mảnh ghép, năm 2010 tại Nam Phi trái bóng còn 8 mảnh và năm 2014 ở Brasil, năm 2018 ở Nga là 6 mảnh.

**Bài toán 3.** Một sân bóng đá hình chữ nhật, chiều dài hơn chiều rộng 37 m, diện tích của sân bóng là $$7140\text{ m}^2$$. Tìm kích thước của sân bóng này.

**Lời giải.** Gọi chiều rộng sân bóng là $$x\text{ (m)}$$ ($$x > 0$$).

Khi đó chiều dài sân bóng là $$x + 37\text{ (m)}$$.

Diện tích sân bóng là $$x(x + 37)\text{ (m}^2\text{)}$$.

Suy ra $$x(x + 37) = 7140 \Leftrightarrow x = 68$$ hoặc $$x = -105$$ (loại).

Vậy chiều rộng của sân bóng là 68 m, chiều dài sân bóng là 105 m.

**Thông tin dành cho bạn đọc**

Kể từ năm 2007, để tiêu chuẩn hóa kích thước sân bóng đá nhân tạo dành cho các trận đấu quốc tế, IFAB - Ủy ban điều hành hiệp hội bóng đá thế giới đã quyết định đặt kích thước cố định của sân bóng đá là chiều dài 105 m, chiều rộng 68 m.

**Bài toán 4.** Chiều rộng của cầu môn trong bóng đá là 7,32 m. Biết chấm phạt đền trong bóng đá đặt cách cầu môn 11 m và ở chính giữa cầu môn. Hỏi góc sút của quả phạt đền 11 m là bao nhiêu độ?

**Lời giải.** Gọi vị trí đặt bóng để sút quả phạt đền là $$M$$ và hai đầu mút cầu môn là $$A, B$$. Gọi $$H$$ là trung điểm của $$AB$$.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/13-toan-hoc-va-bong-da-mot-so-dieu-co-the-ban-chua-biet-fig1.svg" alt="Tam giác cân MAB với đường cao MH minh họa góc sút phạt đền">
  <figcaption>Minh họa góc sút quả phạt đền từ chấm \(M\) tới cầu môn \(AB\).</figcaption>
</figure>

Vì $$M$$ nằm trên đường trung trực của $$AB$$ nên $$MH \perp AB$$.

Ta có

$$AH = \frac{AB}{2} = \frac{7,32}{2} = 3,66\text{ (m)}$$

$$\Rightarrow \tan\widehat{AMH} = \frac{AH}{MH} = \frac{3,66}{11}$$

$$\Rightarrow \widehat{AMH} \approx 18^\circ 24' \Rightarrow \widehat{AMB} = 2\widehat{AMH} \approx 36^\circ 48'.$$

Vậy góc sút của chấm phạt đền là $$36^\circ 48'$$.

**Thông tin dành cho bạn đọc**

Từ điểm cách cột dọc 16,5 m trên đường biên ngang của mỗi phần sân bóng đá, kẻ vào phía trong hai đoạn thẳng song song (cùng vuông góc với đường biên ngang) có độ dài 16,5 m. Tiếp theo lại kẻ đường nối liền hai đoạn thẳng đó và đường biên ngang gọi là khu phạt đền. Trong mỗi khu phạt đền có một điểm với đường kính 22 cm được đánh dấu rõ ràng cách điểm chính giữa đường biên ngang 11 m đó là điểm phạt đền. Lấy điểm phạt đền làm tâm, kẻ cung tròn có bán kính 9,15 m để xác định vị trí đứng của những cầu thủ khi có một cầu thủ thực hiện quả phạt đền 11 m.
