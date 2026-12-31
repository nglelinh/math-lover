---
layout: post
title: "11-03 Chuyển động Cùng chiều – Đuổi kịp nhau"
chapter: '11'
order: 3
owner: "Math-Lover Team"
lang: vi
categories: [chapter11]
lesson_type: required
---

Bạn A xuất phát trước, bạn B xuất phát sau trên cùng một con đường và đi nhanh hơn. Mỗi giờ, bạn B rút ngắn khoảng cách ban đầu đúng bằng **hiệu hai vận tốc** $$v_2 - v_1$$!

## Mục tiêu

- Hiểu ý nghĩa của **hiệu vận tốc** ($$v_{\text{nhanh}} - v_{\text{chậm}}$$).
- Giải bài toán đuổi kịp nhau khi xuất phát cùng lúc ở hai vị trí khác nhau hoặc xuất phát lệch giờ.

## Minh họa chuyển động

Bấm nút **Mode** để chuyển sang **Catch-Up (Cùng chiều)** và thử đặt $$v_1 > v_2$$ để xem xe xanh đuổi kịp xe đỏ:

{% include interactive-frame.html path="interactives/chapter10/motion-race.html" title="Minh họa: Đuổi kịp nhau (Cùng chiều)" badge="Hoạt hình" height="450px" %}

## Quy tắc chính

Nếu xe sau (vận tốc $$v_1$$) cách xe trước (vận tốc $$v_2$$, với $$v_1 > v_2$$) một khoảng $$S_{\text{cách}}$$:
$$t_{\text{đuổi kịp}} = \frac{S_{\text{cách}}}{v_1 - v_2}.$$

## Bài tập

![Minh họa hai xe đi cùng chiều đuổi kịp nhau]({{ site.baseurl }}/public/images/chapter11/ex_11_03_catchup_same.svg)

1. **Nhận biết:** Hai ô tô cách nhau $$40\text{ km}$$ đi cùng chiều. Xe sau đi $$65\text{ km/giờ}$$, xe trước đi $$45\text{ km/giờ}$$. Sau bao lâu xe sau đuổi kịp?
<details><summary>Đáp án</summary>Hiệu vận tốc = 65 − 45 = 20 km/giờ. Thời gian: 40 : 20 = 2 giờ.</details>

2. **Thông hiểu:** Lúc $$6\text{ giờ}$$, An đi bộ từ nhà với vận tốc $$5\text{ km/giờ}$$. Lúc $$6\text{ giờ } 30\text{ phút}$$, bố đi xe đạp đuổi theo với vận tốc $$15\text{ km/giờ}$$. Sau bao lâu bố đuổi kịp An?
<details><summary>Đáp án</summary>An đi trước 0,5 giờ được 5 × 0,5 = 2,5 km. Thời gian bố đuổi kịp: 2,5 : (15 − 5) = 0,25 giờ = 15 phút (lúc 6 giờ 45 phút).</details>

3. **Vận dụng:** Trên đường tròn dài $$400\text{ m}$$, hai bạn chạy cùng chiều từ một điểm với vận tốc $$6\text{ m/giây}$$ và $$4\text{ m/giây}$$. Sau bao lâu bạn nhanh hơn vượt bạn chậm đúng 1 vòng?
<details><summary>Đáp án</summary>Hiệu vận tốc = 6 − 4 = 2 m/giây. Thời gian: 400 : 2 = 200 giây (3 phút 20 giây).</details>

<!-- vi-interactive:start -->
{% include vi-interactive-lesson.html %}
<!-- vi-interactive:end -->
