---
layout: ttt_article
title: "Góc Olympic — Kì 84 & Kết quả Kì 82"
issue: "274"
section: "Góc Olympic"
author: "Nguyễn Đức Tấn, Nguyễn Quang Tuấn"
pages: "29–30"
order: 29
permalink: /ttt/274/29-goc-olympic-ki-84/
---

## Kì 84

*Nguyễn Đức Tấn*

**Bài 1.** Cho các số thực $$a, b, c$$ thỏa mãn

$$
\frac{1}{a^2 - ab} = \frac{1}{b^2 - bc} = \frac{1}{c^2 - ca}.
$$

Chứng minh rằng $$ab + bc + ca = 0$$.

**Bài 2.** Chứng minh rằng với mọi số thực $$a, b$$ ta luôn có

$$
\frac{a^2 + b^2}{2} \ge ab + \frac{123(a - b)^2}{a^2 + b^2 + 246}.
$$

**Bài 3.** Tìm tất cả cặp số nguyên $$(x, y)$$ thỏa mãn

$$
x^3 y^2 + x^2 y^3 = (x - 1)(y - 1) + 2.
$$

**Bài 4.** Bạn Quyên viết lên bảng một số nguyên dương không vượt quá $$2025$$. Tính xác suất của biến cố $$A$$ "Số được viết trên bảng là số không chia hết cho $$11$$".

**Bài 5.** Cho tam giác $$ABC$$ cân tại $$A$$, $$H$$ là trung điểm của cạnh $$BC$$. Vẽ $$HD$$ vuông góc với $$AB$$ tại $$D$$. Chứng minh rằng $$S_{ABC} \ge 2HD^2$$.

## Kết quả Kì 82 (TTT2 số 271)

**Bài 1.** Ta có

$$
\begin{aligned}
M &= \left(\frac{a}{18b + 24c} + \frac{1}{12}\right) + \left(\frac{b}{16c + 8a} + \frac{1}{12}\right) + \left(\frac{c}{6a + 9b} + \frac{1}{12}\right) - \frac{1}{4} \\
&= \frac{12a + 18b + 24c}{12(18b + 24c)} + \frac{12b + 16c + 8a}{12(16c + 8a)} + \frac{12c + 6a + 9b}{12(6a + 9b)} - \frac{1}{4} \\
&= \frac{6(2a + 3b + 4c)}{72(3b + 4c)} + \frac{4(2a + 3b + 4c)}{48(4c + 2a)} + \frac{3(2a + 3b + 4c)}{36(2a + 3b)} - \frac{1}{4} \\
&= \frac{1}{12}(2a + 3b + 4c)\left(\frac{1}{3b + 4c} + \frac{1}{4c + 2a} + \frac{1}{2a + 3b}\right) - \frac{1}{4} \\
&= \frac{1}{12} \cdot 2025 \cdot \frac{107}{47250} - \frac{1}{4} = \frac{37}{280}.
\end{aligned}
$$

**Bài 2.**

\* Tìm giá trị lớn nhất của $$P$$.

Từ giả thiết ta có

$$
4 - c^2 = a^2 + b^2 + abc \ge 2ab + abc = ab(2 + c)
$$

hay $$2 - c \ge ab$$ hay $$c \le 2 - ab$$.

Trong ba số $$a - 1, b - 1, c - 1$$ luôn có hai số nằm cùng phía so với điểm $$0$$ trên trục số, giả sử là $$a - 1, b - 1$$ thì ta có $$(a - 1)(b - 1) \ge 0$$ hay $$a + b \le ab + 1$$.

Từ đó ta có $$P = a + b + c \le ab + 1 + 2 - ab = 3$$.

Dấu đẳng thức xảy ra khi $$a = b = c = 1$$.

Vậy giá trị lớn nhất của $$P$$ là $$3$$.

\* Tìm giá trị nhỏ nhất của $$P$$.

Từ giả thiết ta có $$a \le 2$$. Do đó

$$
P^2 = (a + b + c)^2 = a^2 + b^2 + c^2 + 2ab + 2bc + 2ca \ge a^2 + b^2 + c^2 + 2bc \ge a^2 + b^2 + c^2 + abc = 4.
$$

Suy ra $$P \ge 2$$.

Dấu đẳng thức xảy ra khi chẳng hạn $$a = 2, b = c = 0$$.

Vậy giá trị nhỏ nhất của $$P$$ là $$2$$.

**Bài 3.** Tập $$S = \{100; 101; \ldots; 999\}$$ có $$900$$ phần tử.

Gọi $$A$$ là tập các số chính phương có ba chữ số thì $$A = \{n^2 \mid n \in \mathbb{N},\; 100 \le n^2 \le 999\}$$.

Ta có $$10 \le n \le 31$$ nên tập $$A$$ có $$22$$ phần tử.

Vậy xác suất cần tìm là $$P = \dfrac{22}{900} = \dfrac{11}{450}$$.

**Bài 4.** Chia các phần tử của tập hợp $$M$$ thành năm nhóm, mà tích hai số bất kì trong cùng một nhóm là số chính phương như sau:

- Nhóm 1 gồm các số: $$1, 4, 9, 16, 25$$.
- Nhóm 2 gồm các số: $$3, 12$$.
- Nhóm 3 gồm các số: $$2, 8, 18$$.
- Nhóm 4 gồm các số: $$6, 24$$.
- Nhóm 5 gồm các số: $$5, 20$$.

Như vậy còn lại $$11$$ số là: $$7, 10, 11, 13, 14, 15, 17, 19, 21, 22, 23$$ mà tích hai số bất kì trong chúng không là số chính phương. Do đó trong $$17$$ số bất kì trong tập hợp $$M$$ thì có ít nhất $$6$$ số thuộc năm nhóm số trên. Theo nguyên lí Dirichlet, có ít nhất hai số thuộc cùng một nhóm, tích hai số này là một số chính phương.

**Bài 5.** Vẽ hình bình hành $$DCEN$$.

<figure class="ttt-figure">
  <img src="/public/ttt/274/figures/29-goc-olympic-ki-84-fig1.svg" alt="Hình minh họa Bài 5 Kết quả Kì 82">
  <figcaption>Hình bình hành \(DCEN\) và tam giác \(BDN\) vuông cân tại \(B\)</figcaption>
</figure>

Ta có $$EN = CD = AB$$ và $$EN \perp AB$$.

$$\triangle EBN = \triangle ADB$$ (c.g.c) nên $$BN = DB$$ và $$\widehat{EBN} = \widehat{ADB}$$.

Suy ra $$\widehat{NBD} = \widehat{EBN} + \widehat{EBD} = \widehat{ADB} + \widehat{EBD} = 90^\circ$$.

Do đó tam giác $$BDN$$ vuông cân tại $$B$$ nên $$\widehat{BDN} = 45^\circ$$, dẫn đến $$\widehat{BME} = 45^\circ$$ (do $$ME \parallel DN$$).

Từ đó suy ra $$\widehat{BMC} = 135^\circ$$.

**Nhận xét.** Các bạn sau có lời giải tốt, được thưởng kì này: *Lê Nguyễn Ngọc Diệp*, 9A1, THCS Lê Văn Thịnh, Gia Bình; *Nguyễn Đức Chấn Phong*, *Nguyễn Tuấn Thành*, 8A1, THCS Nguyễn Đăng Đạo, Kinh Bắc, **Bắc Ninh**; *Đặng Ngọc Minh*, *Hoàng Đức Minh*, 8C, *Phan Khôi Nguyên*, 8D, THCS Đặng Thai Mai, Trường Vinh, **Nghệ An**.

**Nguyễn Quang Tuấn**
