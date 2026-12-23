---
layout: post
title: 07-47 Toán Học Trong Trò Chơi
chapter: '03'
order: 47
owner: Math-Lover Team
lang: vi
categories:
- chapter03
lesson_type: optional
---

Đằng sau mỗi trò chơi cờ vua, tung xúc xắc hay trò chơi điện tử đều ẩn chứa những quy luật toán học thông minh: đếm nước đi, tính xác suất thắng và tìm chiến thuật chắc chắn thắng!

## Mục tiêu

- Áp dụng tư duy đếm và xác suất đơn giản vào trò chơi.
- Khám phá chiến thuật thắng trong trò chơi bốc sỏi (trò chơi Nim).

## Khám phá toán học

### 1. Xác suất khi tung hai viên xúc xắc
Mỗi viên xúc xắc có $$6$$ mặt ($$1$$ đến $$6$$), nên tung $$2$$ viên có $$6 \times 6 = 36$$ kết quả. Tổng bằng $$7$$ dễ ra nhất vì có tận $$6$$ cặp: $$(1,6), (2,5), (3,4), (4,3), (5,2), (6,1)$$.

### 2. Chiến thuật trò chơi bốc sỏi
Trên bàn có $$10$$ viên sỏi. Hai bạn lần lượt bốc $$1$$ hoặc $$2$$ viên; ai bốc viên cuối cùng sẽ **thắng**.
- Nếu đến lượt bạn còn **$$3$$ viên**, đối thủ bốc $$1$$ thì bạn bốc $$2$$; đối thủ bốc $$2$$ thì bạn bốc $$1$$ $$\implies$$ bạn thắng!
- Tương tự, các mốc an toàn là **$$3, 6, 9$$** (bội của $$3$$). Người đi trước chỉ cần bốc **$$1$$ viên** để đưa về mốc $$9$$!

## Bài tập

![Minh họa bài tập Toán học trò chơi: xác suất tung đồng xu và rút thẻ trong hộp]({{ site.baseurl }}/public/images/chapter03/ex_03_47_games.svg)

1. **Nhận biết:** Tung $$1$$ đồng xu $$1$$ lần. Khả năng ra mặt ngửa là bao nhiêu?
<details><summary>Đáp án</summary>1/2 (50%).</details>

2. **Thông hiểu:** Trong hộp có $$3$$ thẻ đỏ và $$5$$ thẻ xanh. Rút ngẫu nhiên $$1$$ thẻ, xác suất rút được thẻ đỏ là bao nhiêu?
<details><summary>Đáp án</summary>3 / (3 + 5) = 3/8.</details>

3. **Vận dụng:** Trò chơi bốc sỏi có $$13$$ viên, mỗi lượt bốc $$1, 2$$ hoặc $$3$$ viên, ai bốc viên cuối thắng. Người đi trước nên bốc mấy viên ở lượt đầu để chắc thắng?
<details><summary>Đáp án</summary>Mốc an toàn là bội của (1 + 3) = 4, tức là 4, 8, 12. Người đi trước bốc 1 viên để còn lại 12 viên!</details>

## Video tham khảo

Xem thêm trên YouTube để củng cố bài học:

- [Probability explained &#124; Independent and dependent events &#124; Probability and Statistics &#124; Khan Academy](https://www.youtube.com/watch?v=uzkc-qNVoOk) — Khan Academy, English. **xem trước**. Xem trước để nắm xác suất là khả năng một kết quả xảy ra; phần này gắn với bài «07-47 Toán Học Trong Trò Chơi».
- [Math Antics - Number Patterns](https://www.youtube.com/watch?v=vV7C7bXm4VI) — mathantics, English. Xem để nắm cách tìm quy luật mẫu hình số; phần này gắn với bài «07-47 Toán Học Trong Trò Chơi».
- [Basic multiplication &#124; Multiplication and division &#124; Arithmetic &#124; Khan Academy](https://www.youtube.com/watch?v=mvOkMYCygps) — Khan Academy, English. Xem để nắm phép nhân cơ bản; phần này gắn với bài «07-47 Toán Học Trong Trò Chơi».

*Video: YouTube — kênh giáo dục; đã kiểm tra bằng oEmbed.*

<!-- vi-interactive:start -->
{% include vi-interactive-lesson.html %}
<!-- vi-interactive:end -->
