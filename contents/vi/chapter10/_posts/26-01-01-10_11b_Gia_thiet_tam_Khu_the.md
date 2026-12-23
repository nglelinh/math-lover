---
layout: post
title: "10-11b Phương pháp Giả thiết tạm và Khử – Thế"
chapter: '10'
order: 11.2
owner: "Math-Lover Team"
lang: vi
categories: [chapter10]
lesson_type: required
---

Khi gặp bài toán có **hai loại đối tượng** (như *gà và chó*, *xe 2 bánh và xe 4 bánh*, *câu đúng và câu sai*), ta chỉ cần **giả sử tất cả đều là một loại**, tính phần chênh lệch rồi chia cho độ chênh của mỗi cặp là ra ngay!

## Quy tắc chính

### 1. Phương pháp Giả thiết tạm (Bài toán Gà – Chó)
1. **Bước 1:** Giả sử tất cả đều là loại ít chân/ít điểm hơn (ví dụ tất cả đều là gà $$2$$ chân).
2. **Bước 2:** Tính **số chân hụt đi** so với đề bài.
3. **Bước 3:** Mỗi lần thay $$1$$ gà thành $$1$$ chó thì số chân tăng thêm $$4 - 2 = 2$$ chân.
   $$\text{Số chó} = \frac{\text{Số chân hụt đi}}{4 - 2}.$$

### 2. Phương pháp Khử – Thế
Nhân hai vế để làm **bằng nhau một đại lượng**, rồi trừ hai đẳng thức cho nhau để khử bớt ẩn đó.

## Bài tập luyện thi

![Minh họa bài tập Phương pháp Giả thiết tạm (Gà–Chó, Điểm thi) và Khử–Thế]({{ site.baseurl }}/public/images/chapter10/ex_10_11b_assumption.svg)

1. **Nhận biết:** Vừa gà vừa chó bó lại cho tròn $$36$$ con, $$100$$ chân chẵn. Hỏi có bao nhiêu con gà, bao nhiêu con chó?
<details><summary>Đáp án</summary>Giả sử 36 con đều là gà → có 36 × 2 = 72 chân. Hụt đi: 100 − 72 = 28 chân. Số chó = 28 : (4 − 2) = 14 con; số gà = 36 − 14 = 22 con.</details>

2. **Thông hiểu:** Một bài thi có $$20$$ câu. Mỗi câu đúng được $$+5$$ điểm, mỗi câu sai bị trừ $$2$$ điểm. Bạn An làm hết $$20$$ câu và được $$72$$ điểm. Hỏi An làm đúng bao nhiêu câu?
<details><summary>Đáp án</summary>Giả sử đúng cả 20 câu → được 100 điểm. Hụt đi: 100 − 72 = 28 điểm. Mỗi câu sai làm giảm 5 − (−2) = 7 điểm. Số câu sai = 28 : 7 = 4 câu → đúng 16 câu.</details>

3. **Vận dụng:** Mua $$3$$ quyển vở và $$5$$ cái bút hết $$55\,000$$ đồng. Mua $$3$$ quyển vở và $$2$$ cái bút cùng loại hết $$37\,000$$ đồng. Tính giá $$1$$ cái bút và $$1$$ quyển vở.
<details><summary>Đáp án</summary>Khử 3 quyển vở: 3 cái bút giá 55 000 − 37 000 = 18 000 đồng → 1 bút giá 6 000 đồng. Thế vào: 3 quyển vở giá 37 000 − 12 000 = 25 000 đồng (hoặc nếu đề cho 24 000 thì 8 000 đồng/quyển).</details>

<!-- vi-interactive:start -->
{% include vi-interactive-lesson.html %}
<!-- vi-interactive:end -->
