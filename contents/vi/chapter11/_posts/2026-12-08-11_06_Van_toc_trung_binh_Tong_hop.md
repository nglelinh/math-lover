---
layout: post
title: "11-06 Vận tốc Trung bình và Bài toán Tổng hợp"
chapter: '11'
order: 6
owner: "Math-Lover Team"
lang: vi
categories: [chapter11]
lesson_type: required
---

Một người đi từ A đến B với vận tốc $$30\text{ km/giờ}$$, rồi quay về từ B về A với vận tốc $$60\text{ km/giờ}$$. Vận tốc trung bình cả đi và về có phải là $$(30 + 60) : 2 = 45\text{ km/giờ}$$ không? **Không phải đâu!** Vì thời gian đi chậm dài gấp đôi thời gian đi nhanh!

## Mục tiêu

- Tính đúng **vận tốc trung bình** trên cả hành trình:
  $$v_{\text{TB}} = \frac{\text{Tổng quãng đường}}{\text{Tổng thời gian}}.$$
- Giải các bài toán tổng hợp có nghỉ giữa đường hoặc đổi vận tốc theo từng chặng.

## Công thức cần nhớ

$$v_{\text{TB}} = \frac{s_1 + s_2 + \dots}{t_1 + t_2 + \dots}$$
**Cảnh báo:** Tuyệt đối **không** lấy trung bình cộng $$\frac{v_1 + v_2}{2}$$ khi thời gian các chặng khác nhau!

## Bài tập

![Minh họa bẫy tính vận tốc trung bình khi đi 30 km/h và về 60 km/h]({{ site.baseurl }}/public/images/chapter11/ex_11_06_avg_speed_trap.svg)

1. **Nhận biết:** Một ô tô đi $$60\text{ km}$$ đầu trong $$1\text{ giờ}$$, rồi đi $$90\text{ km}$$ sau trong $$2\text{ giờ}$$. Tính vận tốc trung bình cả chặng.
<details><summary>Đáp án</summary>v_TB = (60 + 90) : (1 + 2) = 150 : 3 = 50 km/giờ.</details>

2. **Thông hiểu:** Quãng đường AB dài $$60\text{ km}$$. Lúc đi chạy với vận tốc $$30\text{ km/giờ}$$, lúc về chạy với vận tốc $$60\text{ km/giờ}$$. Tính vận tốc trung bình cả đi lẫn về.
<details><summary>Đáp án</summary>Thời gian đi = 60 : 30 = 2 giờ; thời gian về = 60 : 60 = 1 giờ. Tổng quãng đường = 120 km; tổng thời gian = 3 giờ. Vậy v_TB = 120 : 3 = 40 km/giờ!</details>

3. **Vận dụng:** Một người đi xe máy trong $$2\text{ giờ}$$ với vận tốc $$40\text{ km/giờ}$$, nghỉ $$30\text{ phút}$$, rồi đi tiếp $$1{,}5\text{ giờ}$$ với vận tốc $$50\text{ km/giờ}$$. Tính vận tốc trung bình trên toàn bộ hành trình (kể cả thời gian nghỉ).
<details><summary>Đáp án</summary>Tổng quãng đường = 40 × 2 + 50 × 1,5 = 80 + 75 = 155 km. Tổng thời gian = 2 + 0,5 + 1,5 = 4 giờ. Vậy v_TB = 155 : 4 = 38,75 km/giờ.</details>

<!-- vi-interactive:start -->
{% include vi-interactive-lesson.html %}
<!-- vi-interactive:end -->
