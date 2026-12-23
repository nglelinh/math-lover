---
layout: post
title: "10-11c Tỷ lệ diện tích Tam giác trong đề thi vào lớp 6"
chapter: '10'
order: 11.3
owner: "Math-Lover Team"
lang: vi
categories: [chapter10]
lesson_type: required
---

Đây là "vũ khí bí mật" của hầu hết các bài hình học phân loại trong đề thi Amsterdam, Cầu Giấy, Nguyễn Tất Thành, Lương Thế Vinh! Chỉ cần nhận ra hai tam giác có **chung chiều cao** (hoặc **chung đáy**), ta suy ra ngay tỉ số diện tích mà không cần biết độ dài chiều cao!

## Minh họa chuyển động

Thử kéo thanh trượt **Base Split (BM : MC)** và trượt đỉnh **A** sang trái/phải để thấy chiều cao không đổi và tỷ lệ diện tích luôn bằng đúng tỷ lệ hai đáy:

{% include interactive-frame.html path="interactives/chapter10/triangle-ratio.html" title="Minh họa: Tỉ lệ diện tích Tam giác chung chiều cao" badge="Hoạt hình" height="450px" %}

## Quy tắc chính

1. **Chung chiều cao:** Nếu hai tam giác $$ABM$$ và $$AMC$$ có chung đường cao hạ từ $$A$$, thì:
   $$\frac{S_{ABM}}{S_{AMC}} = \frac{BM}{MC}.$$
   Đặc biệt, nếu $$M$$ là trung điểm $$BC$$ thì $$S_{ABM} = S_{AMC} = \frac{1}{2} S_{ABC}$$.
2. **Chung đáy:** Hai tam giác chung đáy thì tỉ số diện tích bằng tỉ số hai chiều cao.
3. **Hình thang:** Hai tam giác tạo bởi hai cạnh bên và hai đường chéo của hình thang luôn có diện tích **bằng nhau** (vì chung đáy lớn/nhỏ và cùng chiều cao hình thang).

## Bài tập luyện thi

![Minh họa bài tập Tỷ lệ diện tích tam giác và tính chất hai cánh bướm trong hình thang]({{ site.baseurl }}/public/images/chapter10/ex_10_11c_tri_area_ratio.svg)

1. **Nhận biết:** Cho tam giác $$ABC$$ có diện tích $$60\text{ cm}^2$$. Điểm $$M$$ trên $$BC$$ sao cho $$BM = \frac{1}{3} BC$$. Tính diện tích tam giác $$ABM$$.
<details><summary>Đáp án</summary>Hai tam giác ABM và ABC chung chiều cao từ A, đáy BM = 1/3 BC nên S(ABM) = 1/3 × 60 = 20 cm².</details>

2. **Thông hiểu:** Cho tam giác $$ABC$$ có diện tích $$48\text{ cm}^2$$. Gọi $$M$$ là trung điểm $$BC$$, $$N$$ là trung điểm $$AM$$. Tính diện tích tam giác $$ABN$$.
<details><summary>Đáp án</summary>S(ABM) = 1/2 S(ABC) = 24 cm². Vì N là trung điểm AM nên S(ABN) = 1/2 S(ABM) = 12 cm².</details>

3. **Vận dụng:** Cho hình thang $$ABCD$$ có hai đường chéo $$AC$$ và $$BD$$ cắt nhau tại $$O$$. Biết $$S_{AOB} = 9\text{ cm}^2$$ và $$S_{AOD} = 15\text{ cm}^2$$. Tính $$S_{BOC}$$.
<details><summary>Đáp án</summary>S(ABD) = S(ACD) (chung đáy AD, chiều cao hình thang) → bớt S(AOD) ở cả hai vế được S(AOB) = S(DOC) = 9 cm². Lại có S(AOB)/S(AOD) = OB/OD = 9/15 = 3/5. Mặt khác S(BOC)/S(DOC) = OB/OD = 3/5 → S(BOC) = 9 × 3/5 = 5,4 cm² (nếu lấy BOC và AOD ngược tỷ lệ; kiểm tra lại: S(AOB)×S(DOC) = S(AOD)×S(BOC) → 9 × 9 = 15 × S(BOC) → S(BOC) = 81/15 = 5,4 cm²).</details>

<!-- vi-interactive:start -->
{% include vi-interactive-lesson.html %}
<!-- vi-interactive:end -->
