---
layout: post
title: "10-11a Công việc chung và Vòi nước chảy vào bể"
chapter: '10'
order: 11.1
owner: "Math-Lover Team"
lang: vi
categories: [chapter10]
lesson_type: required
---

Đây là dạng toán xuất hiện trong hơn **1/3 tổng số đề thi vào lớp 6** (Amsterdam, Cầu Giấy, Nguyễn Tất Thành, Trần Đại Nghĩa…). Bí quyết rất gọn: coi cả công việc hoặc cả bể nước là **$$1$$ đơn vị**, rồi tính xem mỗi giờ mỗi người/mỗi vòi làm được **bao nhiêu phần**!

## Minh họa chuyển động

Thay đổi thời gian chảy riêng của Vòi A và Vòi B để xem khi mở cả hai vòi thì bể đầy nhanh hơn như thế nào:

{% include interactive-frame.html path="interactives/chapter10/pipes-work.html" title="Minh họa: Hai vòi nước cùng chảy vào bể" badge="Hoạt hình" height="450px" %}

## Quy tắc chính

- Nếu vòi A chảy một mình đầy bể trong $$a$$ giờ thì $$1$$ giờ vòi A chảy được $$\frac{1}{a}$$ bể.
- Nếu vòi B chảy một mình đầy bể trong $$b$$ giờ thì $$1$$ giờ vòi B chảy được $$\frac{1}{b}$$ bể.
- Khi mở cả hai vòi cùng lúc: $$1$$ giờ chảy được $$\frac{1}{a} + \frac{1}{b}$$ bể, nên thời gian đầy bể là:
  $$T = \frac{1}{\frac{1}{a} + \frac{1}{b}}.$$
- Nếu có vòi C tháo ra mất $$c$$ giờ, ta **trừ đi** $$\frac{1}{c}$$.

## Bài tập luyện thi

![Minh họa bài tập Công việc chung và vòi nước chảy vào bể quy về năng suất 1 giờ]({{ site.baseurl }}/public/images/chapter10/ex_10_11a_work_pipes.svg)

1. **Nhận biết:** Vòi thứ nhất chảy đầy bể trong $$4$$ giờ, vòi thứ hai chảy đầy bể trong $$12$$ giờ. Mở cả hai vòi cùng lúc thì sau bao lâu đầy bể?
<details><summary>Đáp án</summary>1 giờ cả hai vòi chảy được 1/4 + 1/12 = 4/12 = 1/3 bể. Vậy sau 3 giờ bể đầy.</details>

2. **Thông hiểu:** Hai bạn cùng quét một sân trường hết $$6$$ giờ. Nếu An làm một mình thì hết $$10$$ giờ. Hỏi Bình làm một mình hết bao lâu?
<details><summary>Đáp án</summary>1 giờ Bình làm được 1/6 − 1/10 = 2/30 = 1/15 sân. Vậy Bình làm một mình hết 15 giờ.</details>

3. **Vận dụng:** Một bể không có nước. Vòi 1 chảy đầy trong $$6$$ giờ, vòi 2 chảy đầy trong $$4$$ giờ, còn vòi 3 tháo cạn bể đầy trong $$12$$ giờ. Mở cả ba vòi cùng lúc thì sau bao lâu đầy bể?
<details><summary>Đáp án</summary>1 giờ lượng nước tăng thêm là 1/6 + 1/4 − 1/12 = 4/12 = 1/3 bể. Vậy sau 3 giờ bể đầy.</details>

<!-- vi-interactive:start -->
{% include vi-interactive-lesson.html %}
<!-- vi-interactive:end -->
