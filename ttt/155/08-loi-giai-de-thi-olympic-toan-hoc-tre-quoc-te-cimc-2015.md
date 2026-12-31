---
layout: ttt_article
title: "Lời giải đề thi Olympic Toán học trẻ quốc tế CIMC tại Trung Quốc 2015 (Tiếp theo kì trước)"
issue: "155"
order: 80
pages: "8–9"
section: "Nhìn ra thế giới"
author: "ThS. Phùng Kim Dung, Cai Việt Long (GV. THPT chuyên Hà Nội - Amsterdam), TS. Nguyễn Viết Hải (Hà Nội)"
---

*(Tiếp theo kì trước — Sưu tầm và giới thiệu)*

## Bài 11

Gọi ba số đang xét là $$n_1 = \overline{aa},\ n_2 = \overline{ba},\ n_3 = b$$ với $$a, b$$ là các chữ số khác 0.

- Giả sử $$n_1$$ là số nguyên tố thì $$n_1 = 11$$. Giả sử $$n_3$$ là số nguyên tố thì $$n_3$$ có thể bằng 2 hoặc 5 vì 21 và 51 không phải là số nguyên tố, nhưng không phải là 3 hay 7 vì 31 và 71 là số nguyên tố. Giả sử $$n_2$$ là số nguyên tố thì $$n_3$$ không là số nguyên tố. Vì thế $$n_3$$ có thể là 4 hoặc 6 vì 41 và 61 là số nguyên tố, nhưng không phải 8 hoặc 9 vì 81 và 91 không phải là số nguyên tố. Ta đã có 4 cách chọn.
- Giả sử $$n_1$$ không phải là số nguyên tố thì $$n_2$$ và $$n_3$$ đều là số nguyên tố. Nếu $$n_3 = 2$$ thì $$n_2$$ là 23 hoặc 29. Nếu $$n_3 = 3$$ thì $$n_2 = 37$$ vì $$n_1 \ne 11$$. Nếu $$n_3 = 5$$, thì $$n_2$$ là 53 hoặc 59. Nếu $$n_3 = 7$$ thì $$n_2$$ có thể là 73 hoặc 79. Ta có thêm 7 cách chọn. Vậy tổng cộng có 11 cách chọn.

## Bài 12

Theo giả thiết $$a = 5b + r = 3r + b$$ với $$1 \le b \le 2$$ và $$1 \le r \le 4$$. Từ đó $$2r = 4b \Leftrightarrow r = 2b$$. Điều này xảy ra khi và chỉ khi $$(b, r)$$ bằng $$(1, 2)$$ hoặc $$(2, 4)$$, tức là $$a$$ có thể bằng 7 hoặc 14. Tích cần tìm là $$7 \cdot 14 = 98$$.

## Bài 13

<figure class="ttt-figure"><img src="{{ '/public/ttt/155/figures/08-loi-giai-de-thi-olympic-toan-hoc-tre-quoc-te-cimc-2015-fig1.svg' | relative_url }}" alt="Hình chữ nhật ABCD với E trên AB, Z trên BC và miền tô màu MEBZN" loading="lazy"><figcaption>Hình vẽ minh họa Bài 13: Hình chữ nhật \(ABCD\) với \(AB = 3BE\), \(BC = 2BZ\).</figcaption></figure>

Ta có $$S_{DEZ} = 2S_{DEN} = 4S_{MEN} = 20\text{ (cm}^2\text{)}$$ và $$S_{MEZN} = S_{DEZ} - S_{DMN} = S_{DEZ} - S_{EMN} = 15\text{ (cm}^2\text{)}$$.

Do $$AB = 3BE$$ và $$BC = 2BZ$$ nên $$S_{ABCD} = 2S_{ADB} = 3S_{AED}$$ và $$S_{ABCD} = 2S_{BCD} = 4S_{ZCD}$$ còn $$S_{ABCD} = 2S_{ABC} = 6S_{BCE} = 12S_{BEZ}$$.

Từ đó

$$
S_{DEZ} = S_{ABCD} - S_{ADE} - S_{ZCD} - S_{BEZ} = S_{ABCD}\left(1 - \frac{1}{3} - \frac{1}{4} - \frac{1}{12}\right) = \frac{1}{3}S_{ABCD}.
$$

Suy ra $$S_{ABCD} = 3S_{DEZ} = 60\text{ (cm}^2\text{)}$$ và $$S_{BEZ} = 5\text{ (cm}^2\text{)}$$.

Vậy $$S_{MEBZN} = S_{MEZN} + S_{BEZ} = 15 + 5 = 20\text{ (cm}^2\text{)}$$.

## Bài 14

Ta chia 12 số thành 3 lớp. Lớp $$A$$ gồm 4 số $$x_1, x_2, x_3, x_4$$ có dạng $$3k$$ với $$k = 1, 2, 3, 4$$. Lớp $$B$$ gồm 4 số $$y_1, y_2, y_3, y_4$$ có dạng $$3k + 1$$ với $$k = 0, 1, 2, 3$$. Lớp $$C$$ gồm 4 số $$z_1, z_2, z_3, z_4$$ có dạng $$3k + 2$$ với $$k = 0, 1, 2, 3$$.

Để chia 12 số thành 4 nhóm, mỗi nhóm gồm 3 số có tổng chia hết cho 3 thì trong một nhóm bất kì chỉ có thể có 1 số hoặc 3 số thuộc lớp $$A$$. Cách chia thứ nhất có dạng $$\{x_1, x_2, x_3\};\ \{x_2, y_2, z_2\};\ \{x_3, y_3, z_4\};\ \{x_4, y_4, z_4\}$$. Lúc đó có $$4 \cdot 4 \cdot 4 = 64$$ cách chọn nhóm đầu tiên và ba nhóm còn lại được xác định. Cách chia thứ hai có dạng $$\{x_1, x_2, x_3\};\ \{x_4, y_1, z_1\};\ \{y_2, z_2, z_3\};\ \{y_3, y_4, z_4\}$$. Lúc đó có $$4 \cdot 4 \cdot 4 = 64$$ cách chọn nhóm $$\{x_4, y_1, z_1\}$$, 3 cách chọn $$y_2$$ và 3 cách chọn $$\{z_3, z_4\}$$ nên có tất cả $$64 \cdot 3 \cdot 3 = 576$$ cách chọn.

Vậy tổng số có $$64 + 576 = 640$$ cách chọn.

## Bài 15

Kí hiệu số $$b$$ “theo sau” số $$a$$ là $$b = s(a)$$. Theo giả thiết $$b = s(a)$$ nếu: $$1 \le b - a \le 9$$ tức là $$b - 9 \le a \le b - 1$$ (*) hoặc $$10 \le a - b \le 18$$ tức là $$b + 10 \le a \le b + 18$$ (**).

a) Với mỗi số $$b$$ mà $$10 \le b \le 19$$ thì có 9 số “theo sau” $$b$$ là $$b - 9,\ b - 8,\ \dots,\ b - 1$$.

Với mỗi số $$b$$ mà $$1 \le b \le 9$$ thì có 9 số “theo sau” $$b$$ là $$b + 10,\ b + 11,\ \dots,\ b + 18$$.

b) Trong 9 số “theo sau” số $$b$$ ban đầu ta chọn ra hai số $$a = s(b)$$ và $$c = s(b)$$. Xét các trường hợp sau:

- Nếu $$1 \le a < c < b \le 19$$ thì xảy ra (*) đối với $$a, b$$ và (*) đối với $$b, c$$ nên có $$1 \le c - a \le (b - 1) - (b - 9) = 8$$, do đó $$c = s(a)$$.
- Nếu $$1 \le b < a < c \le 19$$ thì xảy ra (**) đối với $$a, b$$ và (**) đối với $$b, c$$ nên có $$1 \le c - a \le (b + 18) - (b + 10) = 8$$, do đó $$c = s(a)$$.
- Nếu $$1 \le a < b < c \le 19$$ thì xảy ra (*) đối với $$a, b$$ và (**) đối với $$b, c$$ nên có $$c - a \ge (b + 10) - (b - 1) = 11$$ và $$c - a \le 18$$, do đó $$a = s(c)$$.

c) Như vậy khi chọn hai số bất kì trong 9 số mà chúng đều “theo sau” $$b$$ thì luôn có bộ ba số thỏa mãn $$a = s(b),\ c = s(b)$$ và $$c = s(a)$$ hoặc $$a = s(c)$$, do đó có $$C_9^2 = 9 \cdot 4 = 36$$ cách chọn. Kết hợp với lấy 19 số $$b$$ ban đầu thì có tất cả $$19 \cdot 36 = 684$$ cách chọn.
