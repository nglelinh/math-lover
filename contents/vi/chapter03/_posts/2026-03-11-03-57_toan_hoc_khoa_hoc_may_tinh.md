---
layout: post
title: 07-57 Toán Học Trong Khoa Học Máy Tính
chapter: '03'
order: 57
owner: Math-Lover Team
lang: vi
categories:
- chapter03
lesson_type: optional
---

Mọi bức ảnh, bản nhạc hay trò chơi trên máy tính đều được xây dựng từ hai con số **$$0$$ và $$1$$** cùng các **thuật toán** — tức là các bước giải toán thật rõ ràng và có thứ tự!

## Mục tiêu

- Hiểu khái niệm **thuật toán** (dãy các bước rõ ràng) và **vòng lặp**.
- Biết cách máy tính đếm bằng hệ nhị phân ($$0$$ và $$1$$).

## Khám phá toán học

### 1. Thuật toán tìm số lớn nhất
Cho dãy số: `14, 29, 8, 42, 19`. Máy tính giữ một biến `max = 14`, rồi lần lượt so sánh với từng số tiếp theo; hễ gặp số lớn hơn thì cập nhật `max`!

### 2. Đếm bước nhảy trong vòng lặp
Nếu viết lệnh: *"Lặp lại $$5$$ lần: cộng thêm $$3$$ vào tổng"*, bắt đầu từ $$0$$, kết quả sẽ là $$0 \to 3 \to 6 \to 9 \to 12 \to 15$$.

## Bài tập

![Minh họa bài tập Toán học khoa học máy tính: vòng lặp và đổi số nhị phân 1011 sang thập phân]({{ site.baseurl }}/public/images/chapter03/ex_03_57_cs_binary.svg)

1. **Nhận biết:** Một vòng lặp chạy $$8$$ lần, mỗi lần vẽ $$3$$ ngôi sao. Có tất cả bao nhiêu ngôi sao được vẽ?
<details><summary>Đáp án</summary>8 × 3 = 24 ngôi sao.</details>

2. **Thông hiểu:** Trong hệ nhị phân với các cột giá trị $$8, 4, 2, 1$$, số nhị phân `1011` bằng số thập phân nào?
<details><summary>Đáp án</summary>1×8 + 0×4 + 1×2 + 1×1 = 8 + 2 + 1 = 11.</details>

3. **Vận dụng:** Một robot đi thẳng $$4$$ bước rồi rẽ phải $$90^\circ$$, lặp lại quy trình đó $$4$$ lần. Robot vẽ ra hình gì và đi tổng cộng bao nhiêu bước?
<details><summary>Đáp án</summary>Robot vẽ ra một hình vuông và đi tổng cộng 4 × 4 = 16 bước.</details>

## Video tham khảo

Xem thêm trên YouTube để củng cố bài học:

- [Multiply and Divide by Powers of 10 - Math Antics Extras](https://www.youtube.com/watch?v=qJB19dAZPpY) — mathantics, English. **xem trước**. Xem trước để nắm nhân và chia cho 10, 100, 1000; phần này gắn với bài «07-57 Toán Học Trong Khoa Học Máy Tính».
- [Math Antics - Number Patterns](https://www.youtube.com/watch?v=vV7C7bXm4VI) — mathantics, English. Xem để nắm cách tìm quy luật mẫu hình số; phần này gắn với bài «07-57 Toán Học Trong Khoa Học Máy Tính».
- [Math Antics - Decimal Place Value](https://www.youtube.com/watch?v=KG6ILNOiMgM) — mathantics, English. Xem để nắm hàng của số thập phân; phần này gắn với bài «07-57 Toán Học Trong Khoa Học Máy Tính».

*Video: YouTube — kênh giáo dục; đã kiểm tra bằng oEmbed.*

<!-- vi-interactive:start -->
{% include vi-interactive-lesson.html %}
<!-- vi-interactive:end -->
