---
layout: ttt_article
title: "Bài toán đong chất lỏng trong đời sống"
issue: "188-189"
section: "Toán học & đời sống"
author: "Nguyễn Hạ Hà Uyên (TP. Hồ Chí Minh)"
pages: "19–20"
order: 190
---

*Trong thực tế đời sống, đôi khi chúng ta không dùng dụng cụ chia vạch theo thể tích để đong một dung tích chất lỏng (nước, xăng, dầu, rượu,...), mà chỉ dùng các bình chứa có dung tích nhất định. Bài toán đặt ra là chúng ta cần tìm cách để có thể đong được lượng chất lỏng như ý muốn mặc dù không có công cụ chia thể tích chính xác.*

**Bài toán 1.** Cho một thùng chứa không ít hơn $$13\ l$$ nước, làm thế nào để lấy ra $$8\ l$$ nước mà chỉ có một chiếc bình $$9\ l$$ và một chiếc bình $$5\ l$$? Giả sử khi đong nước sự hao hụt là không đáng kể.

**Lời giải.** Giả sử trong thùng có $$a\ l$$ nước ($$a \ge 13$$).

Ta sẽ đong nước lần lượt theo các thứ tự sau

- Lần 1: Chuyển nước từ thùng qua bình $$9\ l$$ cho đầy.
- Lần 2: Chuyển nước từ bình $$9\ l$$ qua bình $$5\ l$$ cho đầy.

Lúc này bình $$9\ l$$ còn lại $$4\ l$$ nước.

- Lần 3: Chuyển nước từ bình $$5\ l$$ trở lại hết vào thùng.
- Lần 4: Chuyển số nước còn lại từ bình $$9\ l$$ ($$4\ l$$) vào bình $$5\ l$$.

Như vậy bình $$5\ l$$ lúc này chứa $$4\ l$$ nước.

- Lần 5: Chuyển nước từ thùng lớn qua đầy bình $$9\ l$$.
- Lần 6: Chuyển nước từ bình $$9\ l$$ sang qua cho đầy bình $$5\ l$$, lúc này bình $$5\ l$$ chỉ còn thiếu $$1\ l$$ là đầy.

Khi đó bình $$9\ l$$ còn lại $$9 - 1 = 8\ (l)$$.

Ta có thể minh họa cách chuyển nước của bài toán trên bằng bảng sau:

| | Thùng | Bình $$9\ l$$ | Bình $$5\ l$$ |
| --- | --- | --- | --- |
| Lúc đầu | $$a$$ | 0 | 0 |
| Lần 1 | $$a - 9$$ | 9 | 0 |
| Lần 2 | $$a - 9$$ | 4 | 5 |
| Lần 3 | $$a - 4$$ | 4 | 0 |
| Lần 4 | $$a - 4$$ | 0 | 4 |
| Lần 5 | $$a - 13$$ | 9 | 4 |
| Lần 6 | $$a - 13$$ | 8 | 5 |

**Bài toán 2.** Có hai chiếc bình $$5\ l$$ và $$7\ l$$. Làm thế nào đong được đúng $$4\ l$$ nước ở một vòi nước máy?

**Lời giải.** Ta minh họa cách đong nước bằng bảng tương tự bài toán 1.

| | Bình $$7\ l$$ | Bình $$5\ l$$ |
| --- | --- | --- |
| Lần 1 | 7 | 0 |
| Lần 2 | 2 | 5 |
| Lần 3 | 2 | 0 |
| Lần 4 | 0 | 2 |
| Lần 5 | 7 | 2 |
| Lần 6 | 4 | 5 |

**Bài toán 3.** Có ba chiếc bình có dung tích lần lượt là $$8\ l,\; 5\ l,\; 3\ l$$. Bình $$8\ l$$ chứa đầy sữa. Làm thế nào để chia số sữa đó thành hai phần bằng nhau mà chỉ dùng ba chiếc bình trên?

**Lời giải.** Ta minh họa các bước chuyển sữa bằng bảng sau

| | Bình $$8\ l$$ | Bình $$5\ l$$ | Bình $$3\ l$$ |
| --- | --- | --- | --- |
| Lúc đầu | 8 | 0 | 0 |
| Lần 1 | 3 | 5 | 0 |
| Lần 2 | 3 | 2 | 3 |
| Lần 3 | 6 | 2 | 0 |
| Lần 4 | 6 | 0 | 2 |
| Lần 5 | 1 | 5 | 2 |
| Lần 6 | 1 | 4 | 3 |
| Lần 7 | 4 | 4 | 0 |

**Nhận xét.** Xin giới thiệu một cách suy nghĩ khác để có lời giải trên.

Kí hiệu $$x, y$$ là lượng sữa chứa trong các bình $$8\ l,\; 5\ l$$ sau mỗi lần chuyển, lúc đó số lượng sữa trong bình $$3\ l$$ sẽ là $$8 - x - y\ (l)$$.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/19-bai-toan-dong-chat-long-trong-doi-song-fig1.svg" alt="Hình bình hành ABCD và đường gấp khúc BCFKLMNE trên hệ trục tọa độ Oxy">
  <figcaption>Đường gấp khúc \(BCFKLMNE\) trong hình bình hành \(ABCD\) biểu diễn các bước đong sữa.</figcaption>
</figure>

Trong hệ trục tọa độ $$Oxy$$ cặp $$(x, y)$$ ứng với một điểm, các điểm thỏa mãn điều kiện $$0 \le x \le 8$$, $$0 \le y \le 5$$, $$0 \le 8 - x - y \le 3$$ tạo thành hình bình hành $$ABCD$$.

Lượng sữa ban đầu ứng với điểm $$B(8;\; 0)$$, lượng sữa cần tìm ứng với $$E(4;\; 4)$$. Nối $$B$$ với $$E$$ bằng đường gấp khúc mà các đỉnh nằm trên hình bình hành $$ABCD$$, mỗi đoạn thẳng của đường gấp khúc song song với trục tọa độ hoặc với $$BC$$. Chúng ta có đường gấp khúc $$BCFKLMNE$$, mỗi điểm trên đường gấp khúc cho ta một giá trị của cặp $$(x, y)$$, từ đó ta biết được lượng sữa chứa trong các bình qua mỗi lần chuyển và nêu ra được các bước chuyển tương ứng.

## Bài tập vận dụng

**Bài 1.** Có ba chiếc bình có thể tích lần lượt là $$10\ l,\; 7\ l,\; 3\ l$$. Bình $$10\ l$$ chứa đầy dầu. Làm thế nào để chia số dầu đó thành hai phần bằng nhau mà chỉ dùng ba chiếc bình trên?

**Bài 2.** *(Poát-xông chia sữa)*

Một hôm Poát-xông (Nhà toán học người Pháp) ra chợ định mua $$6\ l$$ sữa. Người bán hàng có một bình $$12\ l$$ đựng đầy sữa và một bình trống có dung tích $$5\ l$$. Còn Poát-xông thì có một bình trống dung tích $$8\ l$$. Phải làm thế nào để Poát-xông lấy được đúng $$6\ l$$ sữa đem về?

**Bài 3.** Có ba chiếc bình có thể tích lần lượt là $$12\ l,\; 7\ l,\; 5\ l$$. Bình $$12\ l$$ đựng đầy nước mắm, làm cách nào để chia số nước mắm đó thành hai phần bằng nhau mà chỉ dùng ba chiếc bình trên?
