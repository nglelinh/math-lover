---
layout: ttt_article
title: "Từ một bài toán trong sách giáo khoa Hình học 6"
issue: "147-148"
order: 340
pages: "34–35"
section: "Bạn đọc phát hiện"
author: "Thái Hữu Huệ (GV. THCS Quang Lộc, Can Lộc, Hà Tĩnh)"
---

Khi được đọc, nghiên cứu mục “Học ra sao? Giải toán thế nào?” của Toán Tuổi thơ 2, tôi nhận thấy nội dung bài viết phong phú đa dạng khai thác nhiều mảng kiến thức hay, khó dành cho những độc giả thích môn toán. Đặc biệt là với những học sinh khá, giỏi muốn học tập, trau dồi, tích lũy kinh nghiệm vốn kiến thức cho bản thân. Trong chương trình hình học lớp 6 có nhiều bài toán hay, nếu chúng ta khai thác thì giúp học sinh hiểu sâu hơn và tạo hứng thú cho người học. Xuất phát từ suy nghĩ đó tôi đã khai thác một bài toán nhằm giúp học sinh học tốt hơn môn hình học.

**Bài toán 1.** *(Bài 17 trang 109 SGK Hình học 6)*  
Lấy $$4$$ điểm $$A, B, C, D$$ trong đó không có ba điểm nào thẳng hàng. Kẻ các đường thẳng đi qua các cặp điểm trong các điểm trên. Có tất cả bao nhiêu đường thẳng? Đó là những đường thẳng nào?

**Lời giải.** Qua các cặp điểm ta vẽ được $$6$$ đường thẳng. Đó là các đường thẳng $$AB, AC, AD, BC, BD, DC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/tu-mot-bai-toan-trong-sgk-hinh-hoc-6-fig1.svg" alt="Tứ giác ABCD cùng hai đường chéo AC, BD">
  <figcaption>Hình vẽ bài toán 1.</figcaption>
</figure>

**Bài toán 1.1.** Cho $$2012$$ điểm trong đó không có ba điểm nào thẳng hàng. Qua hai điểm ta kẻ một đường thẳng. Hỏi có tất cả bao nhiêu đường thẳng?

**Lời giải.** Ta có số đường thẳng là

$$2012(2012 - 1) : 2 = 2023066.$$

**Bài toán 1.2.** Cho $$2012$$ điểm trong đó $$1000$$ điểm thẳng hàng. Qua hai điểm ta kẻ một đường thẳng. Hỏi có tất cả bao nhiêu đường thẳng?

**Lời giải.** Qua $$2012$$ điểm trong đó không có $$3$$ điểm nào thẳng hàng ta vẽ được số đường thẳng là $$2012(2012 - 1) : 2 = 2023066$$.

Qua $$1000$$ điểm trong đó không có ba điểm nào thẳng hàng ta vẽ được số đường thẳng là $$1000(1000 - 1) : 2 = 499500$$.

Nhưng qua $$1000$$ điểm thẳng hàng ta vẽ được $$1$$ đường thẳng.

Vậy qua $$2012$$ điểm trong đó có $$1000$$ điểm thẳng hàng, ta vẽ được số đường thẳng là

$$2023066 - 499500 + 1 = 1523567.$$

**Tổng quát.**
- Khi có $$n$$ điểm ($$n > 1$$) trong đó không có ba điểm nào thẳng hàng thì ta có số đường thẳng là $$n(n - 1) : 2$$.
- Qua $$n$$ điểm ($$n > 1$$) trong đó có $$m$$ ($$m < n$$) điểm thẳng hàng thì ta có số đường thẳng là $$n(n - 1) : 2 - m(m - 1) : 2 + 1$$.
- Qua $$n$$ điểm ($$n > 1$$) ta vẽ được $$n(n - 1) : 2$$ đoạn thẳng.

**Bài toán 2.** Cho $$5$$ điểm trong đó không có $$3$$ điểm nào thẳng hàng. Cứ qua $$3$$ điểm ta vẽ được một tam giác. Hỏi có tất cả bao nhiêu tam giác?

**Lời giải.** Số đoạn thẳng tạo thành từ $$5$$ điểm là $$5(5 - 1) : 2 = 10$$.

Mỗi đoạn thẳng kết hợp với $$3$$ điểm còn lại được $$3$$ tam giác.

Số tam giác tạo thành là $$10 \cdot 3 = 30$$.

Vì mỗi tam giác được tính $$3$$ lần nên số tam giác vẽ từ $$5$$ điểm là $$30 : 3 = 10$$.

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/tu-mot-bai-toan-trong-sgk-hinh-hoc-6-fig2.svg" alt="Năm điểm và toàn bộ 10 đoạn thẳng nối từng cặp điểm">
  <figcaption>Hình vẽ bài toán 2.</figcaption>
</figure>

**Bài toán 2.1.** Cho $$2012$$ điểm trong đó không có $$3$$ điểm nào thẳng hàng. Qua $$3$$ điểm ta vẽ được một tam giác. Hỏi có tất cả bao nhiêu tam giác tạo thành?

**Lời giải.** Số đoạn thẳng tạo thành từ $$2012$$ điểm là $$2012(2012 - 1) : 2 = 2023066$$.

Mỗi đoạn thẳng kết hợp với $$2010$$ điểm còn lại được $$2010$$ tam giác.

Số tam giác tạo thành là $$2023066 \cdot 2010 = 4066362660$$.

Vì mỗi tam giác được tính $$3$$ lần nên số tam giác vẽ từ $$2012$$ điểm là

$$4066362660 : 3 = 1355454220.$$

**Tổng quát.** Qua $$n$$ điểm trong đó không có ba điểm nào thẳng hàng ta vẽ được số tam giác là $$n(n - 1)(n - 2) : 6$$.

**Bài toán 3.** *(Toán 8)*  
Cho lục giác lồi. Hỏi có tất cả bao nhiêu đường chéo?

**Lời giải.** Số đoạn thẳng được nối từ $$2$$ trong $$6$$ đỉnh là $$6(6 - 1) : 2 = 15$$.

Trong $$15$$ đoạn đó có $$6$$ đoạn là cạnh của lục giác. Vậy số đường chéo được tạo thành từ lục giác là $$15 - 6 = 9$$.

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/tu-mot-bai-toan-trong-sgk-hinh-hoc-6-fig3.svg" alt="Lục giác lồi và tất cả 9 đường chéo">
  <figcaption>Hình vẽ bài toán 3.</figcaption>
</figure>

**Bài toán 3.1.** Cho đa giác lồi $$2012$$ cạnh. Hỏi có tất cả bao nhiêu đường chéo?

**Lời giải.** Số đoạn thẳng được nối từ $$2$$ trong $$2012$$ điểm là $$2012(2012 - 1) : 2 = 2023066$$.

Trong $$2023066$$ đoạn thẳng đó có $$2012$$ đoạn thẳng là cạnh của đa giác.

Vậy số đường chéo được tạo thành từ đa giác $$2012$$ cạnh là $$2023066 - 2012 = 2021054$$.

**Tổng quát.** Số đường chéo của đa giác lồi $$n$$ cạnh ($$n > 3$$) là $$n(n - 1) : 2 - n$$.

Chúng ta tự tìm bài toán tổng quát của bài toán sau:

**Bài toán 4.** Cho hai tia đối nhau $$Ox$$ và $$Oy$$. Về nửa mặt phẳng có bờ chứa đường thẳng $$xy$$ vẽ $$2012$$ tia gốc $$O$$. Hỏi có tất cả bao nhiêu góc?

*Chúc các em học tập thành công.*
