---
layout: ttt_article
title: "Ôn tập chương II: Đa giác và diện tích đa giác"
slug: "04-on-tap-chuong-ii-da-giac-va-dien-tich-da-giac"
section: "Học ra sao? Giải toán thế nào?"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
issue: 166
month: 12
year: 2016
magazine_pages: "4–5"
lang: vi
permalink: /ttt/166/04-on-tap-chuong-ii-da-giac-va-dien-tich-da-giac/
---

## A. Kiến thức cần nhớ

1. Đa giác đều là đa giác lồi có tất cả các cạnh bằng nhau và tất cả các góc bằng nhau.
2. Tổng số đo các góc trong của đa giác $$n$$ cạnh ($$n \in \mathbb{N},\ n \ge 3$$) là $$(n - 2) \cdot 180^\circ$$.
3. Số đo mỗi góc của đa giác đều $$n$$ cạnh ($$n \in \mathbb{N},\ n \ge 3$$) là $$\frac{(n - 2) \cdot 180^\circ}{n}$$.
4. Số đường chéo của đa giác $$n$$ cạnh ($$n \in \mathbb{N},\ n \ge 3$$) là $$\frac{n(n - 3)}{2}$$.
5. Công thức tính diện tích của một số đa giác đặc biệt:

<figure class="ttt-figure"><img src="/public/ttt/166/figures/04-on-tap-chuong-ii-da-giac-va-dien-tich-da-giac-fig1.svg" alt="Công thức diện tích hình chữ nhật, hình vuông, tam giác, hình thang, hình bình hành và tứ giác có hai đường chéo vuông góc"><figcaption>Công thức tính diện tích của một số đa giác đặc biệt: hình chữ nhật \(S = ab\), hình vuông \(S = a^2\), tam giác \(S = \frac{1}{2}ah\), hình thang \(S = \frac{1}{2}(a + b)h\), hình bình hành \(S = ah\) và tứ giác có hai đường chéo vuông góc \(S = \frac{1}{2}d_1d_2\).</figcaption></figure>

## B. Bài tập

**Bài toán 1.** Tìm đa giác có tổng số đo các góc trong bằng tổng số đo các góc ngoài (ở mỗi đỉnh chỉ lấy một góc ngoài).

**Lời giải.** Xét đa giác $$n$$ cạnh ($$n \in \mathbb{N},\ n \ge 3$$).

Theo bài ra ta có

$$
(n - 2) \cdot 180^\circ = 360^\circ \Leftrightarrow n = 4.
$$

**Bài toán 2.** Gọi $$\alpha, \beta$$ là số đo mỗi góc trong của đa giác đều có số cạnh lần lượt là $$m$$ và $$n$$. Tìm $$m$$ và $$n$$, biết rằng $$\frac{\alpha}{\beta} = \frac{5}{7}$$.

**Lời giải.** Ta có

$$
\frac{\alpha}{\beta} = \frac{(m - 2) \cdot 180^\circ}{m} : \frac{(n - 2) \cdot 180^\circ}{n}.
$$

Mà $$\frac{\alpha}{\beta} = \frac{5}{7}$$ nên $$(m - 7)(n + 5) = -35$$.

Vì $$m \ge 3;\ n \ge 3$$ nên $$m - 7 \ge -4,\ n + 5 \ge 8$$.

Từ đó $$m - 7 = -1$$ và $$n + 5 = 35$$.

Suy ra $$m = 6,\ n = 30$$.

**Bài toán 3.** Đa giác nào có số đường chéo bằng số cạnh.

**Lời giải.** Gọi $$n$$ là số cạnh của đa giác cần tìm ($$n \in \mathbb{N},\ n \ge 3$$).

Theo bài ra ta có

$$
\frac{n(n - 3)}{2} = n \Rightarrow n(n - 5) = 0.
$$

Vì $$n \ge 3$$ nên $$n = 5$$.

Vậy đa giác cần tìm là ngũ giác.

**Bài toán 4.** Cho hình vuông $$ABCD$$ có cạnh $$AB = 6\text{ cm}$$. Trên cạnh $$AB, AD$$ lần lượt lấy các điểm $$E, F$$ sao cho $$AE = DF = x\text{ (cm)}$$.

a) Tính diện tích hình $$EBCDF$$ theo $$x$$.

b) Tìm $$x$$ biết $$S_{EBCDF} = 32\text{ cm}^2$$.

c) Tìm $$x$$ để diện tích hình $$EBCDF$$ đạt giá trị nhỏ nhất.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/166/figures/04-on-tap-chuong-ii-da-giac-va-dien-tich-da-giac-fig2.svg" alt="Hình vuông ABCD với E trên AB và F trên AD"><figcaption>Hình vẽ minh họa Bài toán 4: Hình vuông \(ABCD\) với \(AE = DF = x\).</figcaption></figure>

a) Ta có

$$
S_{EBCDF} = S_{ABCD} - S_{AEF} = 36 - \frac{1}{2}x(6 - x) = \frac{1}{2}x^2 - 3x + 36 \text{ (cm}^2\text{)}.
$$

b) $$S_{EBCDF} = 32\text{ cm}^2$$ nên ta có

$$
\frac{1}{2}x^2 - 3x + 36 = 32 \Leftrightarrow x = 4 \text{ hoặc } x = 2.
$$

c) Ta có

$$
\frac{1}{2}x^2 - 3x + 36 = \frac{1}{2}(x - 3)^2 + \frac{63}{2} \ge \frac{63}{2}.
$$

Vậy hình $$EBCDF$$ có diện tích nhỏ nhất là $$\frac{63}{2}\text{ cm}^2$$ khi $$x = 3$$.

**Bài toán 5.** Cho tam giác nhọn $$ABC$$ có các đường cao $$AD, BE, CF$$ cắt nhau tại $$H$$.

a) Biết $$BC > AC > AB$$. So sánh $$AD, BE, CF$$.

b) Chứng minh rằng $$\frac{AH}{AD} + \frac{BH}{BE} + \frac{CH}{CF} = 2$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/166/figures/04-on-tap-chuong-ii-da-giac-va-dien-tich-da-giac-fig3.svg" alt="Tam giác nhọn ABC với ba đường cao AD, BE, CF cắt nhau tại H"><figcaption>Hình vẽ minh họa Bài toán 5: Tam giác nhọn \(ABC\) có trực tâm \(H\).</figcaption></figure>

a) Ta có $$2S_{ABC} = AD \cdot BC = BE \cdot AC = CF \cdot AB$$.

Mà $$BC > AC > AB$$ nên $$AD < BE < CF$$.

b) Ta có

$$
\frac{AH}{AD} = 1 - \frac{HD}{AD} = 1 - \frac{S_{HBC}}{S_{ABC}}.
$$

Tương tự $$\frac{BH}{BE} = 1 - \frac{S_{HAC}}{S_{ABC}},\ \frac{CH}{CF} = 1 - \frac{S_{HAB}}{S_{ABC}}$$.

Do vậy

$$
\frac{AH}{AD} + \frac{BH}{BE} + \frac{CH}{CF} = 3 - \frac{S_{ABC}}{S_{ABC}} = 2.
$$

**Bài toán 6.** Cho lục giác lồi $$ABCDEF$$ có các cạnh đối song song với nhau. Chứng minh rằng

$$
S_{ABCDEF} \le 2S_{ACE}.
$$

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/166/figures/04-on-tap-chuong-ii-da-giac-va-dien-tich-da-giac-fig4.svg" alt="Lục giác lồi ABCDEF có các cạnh đối song song và các điểm G, H, K bên trong"><figcaption>Hình vẽ minh họa Bài toán 6: Lục giác lồi \(ABCDEF\) có các cạnh đối song song.</figcaption></figure>

Qua $$A, C$$ theo thứ tự vẽ các đường thẳng song song với $$BC, DE$$, chúng cắt nhau tại $$H$$. Đường thẳng qua $$E$$ song song với $$AF$$ cắt $$AH$$ tại $$G$$ và cắt $$CH$$ tại $$K$$.

Các tứ giác $$AGEF, ABCH, EKCD$$ là các hình bình hành.

Do đó $$S_{ABC} = S_{AHC};\ S_{CDE} = S_{KEC};\ S_{AEF} = S_{AGE}$$.

Xét hai trường hợp:

- TH1. Nếu $$AG \le AH$$ thì $$CH \le CK$$ và $$EK \le EG$$.
- TH2. Nếu $$AG \ge AH$$ thì $$CH \ge CK$$ và $$EK \ge EG$$.

Trong cả 2 trường hợp trên ta đều có

$$
S_{ABCDEF} = 2S_{ACE} - S_{GHK} \le 2S_{ACE}.
$$

Dấu “$$=$$” xảy ra $$\Leftrightarrow S_{GHK} = 0 \Leftrightarrow G, H, K$$ thẳng hàng.

## Bài tập tự luyện

**Bài 1.** Cho tam giác đều $$ABC$$. $$M$$ là điểm nằm trong tam giác. Gọi $$x, y, z$$ lần lượt là khoảng cách từ $$M$$ đến các cạnh $$BC, CA, AB$$.

a) Biết $$S_{ABC} = 12\sqrt{3}$$. Tính $$x + y + z$$.

b) Biết $$x = 1, y = 2, z = 3$$. Tính diện tích tam giác $$ABC$$.

**Bài 2.** Cho tứ giác lồi $$ABCD$$. Gọi $$O$$ là giao điểm của $$AC$$ và $$BD$$.

a) Chứng minh rằng $$S_{OAB} \cdot S_{OCD} = S_{OBC} \cdot S_{OAD}$$.

b) Cho biết $$S_{OAB} = 4\text{ cm}^2,\ S_{OCD} = 9\text{ cm}^2$$. Tính giá trị nhỏ nhất của diện tích tứ giác $$ABCD$$.
