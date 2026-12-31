---
layout: ttt_article
title: "Nguyên tắc toán học của máy soi"
slug: "04-nguyen-tac-toan-hoc-cua-may-soi"
section: "Toán quanh ta"
author: "GS. Nguyễn Tiến Dũng (Bài viết với sự hợp tác của Sputnik Education)"
issue: 141
month: 11
year: 2014
magazine_pages: "6"
lang: vi
permalink: /ttt/141/04-nguyen-tac-toan-hoc-cua-may-soi/
---

Các máy soi hiện đại (máy soi an ninh sân bay, máy chụp X-quang, MRI trong y học, máy dò mìn) không chụp ảnh trực tiếp mà đo "hàm mật độ" theo nhiều hướng chiếu khác nhau. Từ các dữ liệu gián tiếp này, toán học sử dụng **biến đổi Radon** (do nhà toán học Johann Radon nghiên cứu từ đầu thế kỉ XX) để dựng lại hình ảnh bên trong vật thể — đây là một ứng dụng tiêu biểu của **bài toán ngược**.

## Mô hình "Baby Radon Transform"

Xét một hình vuông $$3 \times 3$$ gồm $$9$$ ô với mật độ lần lượt là $$a, b, c, d, e, f, g, h, k$$:

![Lưới 3x3 mô phỏng biến đổi Radon](/public/ttt/141/figures/baby-radon-grid.svg)

Ta không được mở từng ô ra xem, nhưng có máy chiếu xiên qua hình vuông để đo tổng mật độ theo các hàng, cột và đường chéo:
- **Theo 3 hàng ngang:** $$a+b+c$$, $$d+e+f$$, $$g+h+k$$.
- **Theo 3 cột dọc:** $$a+d+g$$, $$b+e+h$$, $$c+f+k$$.
- **Xiên $$45^\circ$$:** $$d+b+a$$, $$g+e+c$$, $$h+k+f$$.
- **Xiên $$-45^\circ$$:** $$d+h+g$$, $$a+e+k$$, $$b+f+c$$.

**Câu hỏi:** Biết $$12$$ tổng trên, liệu có tìm được $$9$$ số $$a, b, \dots, k$$ hay không?

Vì tổng của mỗi nhóm 3 tia song song đều bằng tổng của cả $$9$$ ô, ta chỉ cần chọn 1 cách chiếu đủ 3 phương trình và 3 cách chiếu còn lại mỗi cách lấy 2 phương trình để lập hệ 9 phương trình bậc nhất 9 ẩn:

$$\begin{cases}
a+b+c = m_1, \quad d+e+f = m_2, \quad g+h+k = m_3, \\
a+d+g = m_4, \quad b+e+h = m_5, \quad d+b+a = m_6, \\
g+e+c = m_7, \quad d+h+g = m_8, \quad a+e+k = m_9.
\end{cases}$$

Giải hệ phương trình tuyến tính này sẽ khôi phục được mật độ tại từng ô.
