---
layout: post
title: "11-04 Chuyển động trên Dòng nước – Xuôi và Ngược dòng"
chapter: '11'
order: 4
owner: "Math-Lover Team"
lang: vi
categories: [chapter11]
lesson_type: required
---

Khi ca nô chạy **xuôi dòng**, dòng nước đẩy thêm nên ca nô đi nhanh hơn. Khi chạy **ngược dòng**, dòng nước cản lại nên ca nô đi chậm đi!

## Mục tiêu

- Tính vận tốc xuôi dòng và ngược dòng từ vận tốc thực của thuyền và vận tốc dòng nước.
- Tìm vận tốc dòng nước khi biết $$v_{\text{xuôi}}$$ và $$v_{\text{ngược}}$$.

## Minh họa chuyển động

Thay đổi **v_boat** và **v_water** để xem chiếc thuyền xuôi dòng lao đi nhanh hơn hẳn thuyền ngược dòng:

{% include interactive-frame.html path="interactives/chapter11/river-boat.html" title="Minh họa: Thuyền Xuôi dòng & Ngược dòng" badge="Hoạt hình" height="450px" %}

## Quy tắc chính

- $$v_{\text{xuôi}} = v_{\text{thuyền}} + v_{\text{nước}}$$
- $$v_{\text{ngược}} = v_{\text{thuyền}} - v_{\text{nước}}$$
- Từ bài toán Tổng – Hiệu suy ra ngay:
  $$v_{\text{nước}} = \frac{v_{\text{xuôi}} - v_{\text{ngược}}}{2}, \qquad v_{\text{thuyền}} = \frac{v_{\text{xuôi}} + v_{\text{ngược}}}{2}.$$

## Bài tập

![Minh họa vận tốc xuôi dòng và ngược dòng của ca nô]({{ site.baseurl }}/public/images/chapter11/ex_11_04_river_flow.svg)

1. **Nhận biết:** Một ca nô có vận tốc riêng $$22\text{ km/giờ}$$, dòng nước chảy $$3\text{ km/giờ}$$. Tính vận tốc xuôi dòng và ngược dòng.
<details><summary>Đáp án</summary>Xuôi dòng: 22 + 3 = 25 km/giờ. Ngược dòng: 22 − 3 = 19 km/giờ.</details>

2. **Thông hiểu:** Một thuyền đi xuôi dòng hết $$3\text{ giờ}$$ và ngược dòng hết $$5\text{ giờ}$$ trên cùng khúc sông dài $$60\text{ km}$$. Tính vận tốc dòng nước.
<details><summary>Đáp án</summary>v_xuôi = 60 : 3 = 20 km/giờ; v_ngược = 60 : 5 = 12 km/giờ. Vận tốc dòng nước = (20 − 12) : 2 = 4 km/giờ.</details>

3. **Vận dụng:** Một cụm bèo trôi theo dòng nước với vận tốc $$2\text{ km/giờ}$$ thì mất bao lâu để trôi hết khúc sông $$10\text{ km}$$?
<details><summary>Đáp án</summary>Cụm bèo tự đứng yên trên mặt nước (v_bèo = 0), nên trôi đúng bằng vận tốc nước: 10 : 2 = 5 giờ.</details>

<!-- vi-interactive:start -->
{% include vi-interactive-lesson.html %}
<!-- vi-interactive:end -->
