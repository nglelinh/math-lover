---
layout: ttt_article
title: "Kết quả trận đấu & Kết quả: Có chấp nhận được không? (TTT2 số 151)"
slug: "15-ket-qua-tran-dau"
section: "Compa vui tính"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh), Anh Kính Lúp"
issue: 153
month: 11
year: 2015
magazine_pages: "15"
lang: vi
permalink: /ttt/153/15-ket-qua-tran-dau/
---

## Kì này: Kết quả trận đấu

**Bài toán.** Trong giải cờ Ca-rô của một trường THCS có 12 học sinh tham dự. Ban tổ chức cho 12 học sinh này đấu vòng tròn một lượt (hai học sinh thi đấu với nhau đúng một ván), người thắng được 2 điểm, người thua được 0 điểm, nếu hòa mỗi người được 1 điểm. Xếp hạng $$1, 2, 3, \dots, 12$$ theo tổng điểm đạt được từ cao đến thấp. Kết thúc giải, học sinh xếp hạng 2 có số điểm bằng tổng số điểm của 5 học sinh xếp hạng cuối cùng và điểm của học sinh xếp hạng 9 không nhỏ hơn tổng số điểm của ba học sinh xếp hạng cuối cùng, không có hai học sinh nào có điểm bằng nhau. Hãy cho biết kết quả của ván đấu giữa học sinh xếp hạng 8 và học sinh xếp hạng 9.

*NGUYỄN ĐỨC TẤN (TP. Hồ Chí Minh)*

## Kết quả: Có chấp nhận được không? *(TTT2 số 151)*

Kết luận đã sai vì dấu bằng không xảy ra đồng thời ở mọi bất đẳng thức. Có một cách giải như sau:

Do $$x, y, z$$ có vai trò như nhau nên giả sử $$1 \le z \le y \le x \le 2$$. Đặt $$x = ay$$, $$y = bz$$ thì $$x = abz$$ và $$1 \le a \le 2$$, $$1 \le b \le 2$$, $$1 \le ab \le 2$$ với $$a$$ và $$b$$ phụ thuộc nhau. Lúc đó

$$
\begin{aligned}
A &= (x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) \\
&= (abz + bz + z)\left(\frac{1}{abz} + \frac{1}{bz} + \frac{1}{z}\right) \\
&= 3 + a + b + ab + \frac{1}{a} + \frac{1}{b} + \frac{1}{ab}.
\end{aligned}
$$

Ta có $$(u - 1)(v - 1) \ge 0 \Leftrightarrow u + v \le uv + 1$$, điều này đúng khi $$u = a$$, $$v = b$$ và khi $$u = \frac{1}{a}$$, $$v = \frac{1}{b}$$.

Từ đó

$$
A \le 5 + 2\left(ab + \frac{1}{ab}\right).
$$

Với $$1 \le v \le 2$$, ta có $$(v - 2)(v - 1) \le 0 \Leftrightarrow v^2 + 2 \le 3v$$, hay là $$v + \frac{2}{v} \le 3$$, từ đó

$$
v + \frac{1}{v} + \frac{1}{2} \le v + \frac{1}{v} + \frac{1}{v} \le 3
$$

nên $$v + \frac{1}{v} \le \frac{5}{2}$$. Điều này đúng khi $$v = ab$$, tức là $$ab + \frac{1}{ab} \le \frac{5}{2}$$. Suy ra

$$
A \le 5 + 2\left(ab + \frac{1}{ab}\right) \le 10.
$$

Đẳng thức xảy ra khi trong ba số $$x, y, z$$ có hai số bằng $$1$$ và một số bằng $$2$$, hoặc có hai số bằng $$2$$ và một số bằng $$1$$. Vậy giá trị lớn nhất của $$A$$ là $$10$$.

**Nhận xét.** *(Tài trợ bởi Văn phòng phẩm Hồng Hà)* Các bạn sau có lời giải đúng, được thưởng kì này: *Chu Thị Hằng*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Nguyễn Minh Nghĩa*, 9B, THCS Nguyễn Thượng Hiền, Ứng Hòa, **Hà Nội**; *Đặng Quang Anh*, 9A, THCS Nguyễn Chích, Đông Sơn, **Thanh Hóa**; *Trần Thị Diễm Quỳnh*, 9G, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**.

*ANH KÍNH LÚP*
