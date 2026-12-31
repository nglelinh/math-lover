---
layout: ttt_article
title: "Sử dụng nguyên lí cực hạn trong giải toán (Tiếp theo kì trước)"
slug: su-dung-nguyen-li-cuc-han-trong-giai-toan
section: "Dành cho các nhà toán học nhỏ"
author: "Cao Văn Dũng (Trường THPT chuyên Hà Nội – Amsterdam)"
issue: "208"
month: 5
year: 2020
order: 20
pages: "2-3"
magazine_pages: "2-3"
lang: vi
permalink: /ttt/208/su-dung-nguyen-li-cuc-han-trong-giai-toan/
---

*(Tiếp theo kì trước)*

## 3. Sử dụng nguyên lí cực hạn để giải phương trình nghiệm nguyên

**Bài toán 7.** Tìm các số nguyên dương $$x, y$$ thỏa mãn $$\frac{1}{x} + \frac{1}{y} = \frac{1}{3}$$.

**Lời giải.** Do vai trò bình đẳng của $$x, y$$ nên giả sử $$x \ge y \ge 1$$.

Ta có:

$$
\frac{1}{3} = \frac{1}{x} + \frac{1}{y} \le \frac{1}{y} + \frac{1}{y} = \frac{2}{y} \Rightarrow y \le 6. \quad (1)
$$

Mặt khác do $$x$$ nguyên dương nên:

$$
\frac{1}{y} < \frac{1}{3} \Leftrightarrow y > 3. \quad (2)
$$

Vì $$y$$ là số nguyên nên từ (1) và (2) ta suy ra $$4 \le y \le 6$$.

Từ đó ta có các nghiệm nguyên dương của phương trình là $$(x; y) \in \{(4; 12); (12; 4); (6; 6)\}$$.

**Bài toán 8.** Chứng minh phương trình $$x^2 + y^2 = 3z^2$$ không có nghiệm nguyên dương.

**Lời giải.** Giả sử phương trình có nghiệm nguyên dương $$(x_0, y_0, z_0)$$ với $$z_0$$ nhỏ nhất trong các giá trị $$z$$ thỏa mãn phương trình.

Khi đó ta có $$x_0^2 + y_0^2 = 3z_0^2$$ (1).

Nếu $$x_0$$ không chia hết cho $$3$$ thì $$x_0^2 \equiv 1 \pmod{3} \Rightarrow y_0^2 \equiv 2 \pmod{3}$$ (vô lí).

Do đó $$x_0$$ chia hết cho $$3$$ nên $$x_0 = 3x_1$$ ($$x_1 \in \mathbb{Z}_+$$). Thay vào (1) ta có $$9x_1^2 + y_0^2 = 3z_0^2$$ (2).

Suy ra $$y_0$$ chia hết cho $$3$$ nên $$y_0 = 3y_1$$ ($$y_1 \in \mathbb{Z}_+$$). Thay vào (2) ta có:

$$
9x_1^2 + 9y_1^2 = 3z_0^2 \Leftrightarrow 3x_1^2 + 3y_1^2 = z_0^2. \quad (3)
$$

Do đó $$z_0$$ chia hết cho $$3$$ nên $$z_0 = 3z_1$$ ($$z_1 \in \mathbb{Z}_+$$). Thay vào (3) ta có:

$$
3x_1^2 + 3y_1^2 = 9z_1^2 \Leftrightarrow x_1^2 + y_1^2 = 3z_1^2
$$

nên ta thu được nghiệm mới $$(x_1; y_1; z_1)$$ của phương trình, vô lí với cách chọn $$z_0$$.

Vậy phương trình không có nghiệm nguyên dương (đpcm).

## 4. Sử dụng nguyên lí cực hạn để giải các bài toán hình học

**Bài toán 9.** Chứng minh 4 hình tròn có đường kính là 4 cạnh của một tứ giác lồi thì phủ kín miền tứ giác đó.

**Lời giải.** Lấy $$M$$ là một điểm tùy ý của tứ giác lồi $$ABCD$$ có hai khả năng xảy ra:

- Nếu $$M$$ nằm trên một cạnh của tứ giác lồi $$ABCD$$. Khi đó $$M$$ nằm trong hình tròn có đường kính là cạnh ấy.
- Nếu $$M$$ nằm bên trong tứ giác lồi $$ABCD$$.

<figure class="ttt-figure">
  <img src="/public/ttt/208/figures/su-dung-nguyen-li-cuc-han-trong-giai-toan-fig1.svg" alt="Tứ giác lồi ABCD và bốn đường tròn có đường kính là bốn cạnh AB, BC, CD, DA cùng điểm M bên trong">
  <figcaption>Bốn hình tròn có đường kính là bốn cạnh của tứ giác lồi \(ABCD\) phủ kín điểm \(M\).</figcaption>
</figure>

Khi đó ta có:

$$
\widehat{AMB} + \widehat{BMC} + \widehat{CMD} + \widehat{DMA} = 360^\circ.
$$

Theo nguyên lí cực hạn, tồn tại $$\alpha = \max\{\widehat{AMB}, \widehat{BMC}, \widehat{CMD}, \widehat{DMA}\}$$. Khi đó $$\alpha \ge 90^\circ$$. Không mất tính tổng quát, ta giả sử $$\alpha = \widehat{AMB}$$. Suy ra $$M$$ nằm trong hình tròn đường kính $$AB$$. Vậy $$M$$ bị phủ kín bởi hình tròn này.

Do $$M$$ là điểm bất kì của tứ giác $$ABCD$$ và $$M$$ luôn thuộc một hình tròn nào đó có đường kính là một cạnh của tứ giác $$ABCD$$ nên tứ giác $$ABCD$$ sẽ bị phủ kín bởi 4 hình tròn có đường kính là bốn cạnh.

**Bài toán 10.** Chứng minh rằng nếu tất cả các cạnh của một tam giác nhỏ hơn $$1$$ thì diện tích tam giác nhỏ hơn $$\frac{\sqrt{3}}{4}$$.

**Lời giải.** Gọi $$A$$ là góc nhỏ nhất của tam giác $$ABC$$, khi đó $$\widehat{BAC} \le 60^\circ$$.

Ta có:

$$
S_{ABC} = \frac{1}{2} AB \cdot AC \cdot \sin A < \frac{1}{2} \cdot 1 \cdot 1 \cdot \sin 60^\circ = \frac{1}{2} \cdot \frac{\sqrt{3}}{2} = \frac{\sqrt{3}}{4} \quad \text{(đpcm)}.
$$

**Bài toán 11.** Cho tứ giác $$ABCD$$ ngoại tiếp đường tròn tâm $$O$$. Chứng minh rằng: Nếu các đường chéo $$AC$$ và $$BD$$ giao nhau tại $$O$$ thì tứ giác $$ABCD$$ là hình thoi.

**Lời giải.** Không mất tính tổng quát, ta giả sử $$OC \le OA, OB \le OD$$.

<figure class="ttt-figure">
  <img src="/public/ttt/208/figures/su-dung-nguyen-li-cuc-han-trong-giai-toan-fig2.svg" alt="Tứ giác ABCD ngoại tiếp đường tròn tâm O có hai đường chéo AC và BD cắt nhau tại O">
  <figcaption>Tứ giác \(ABCD\) ngoại tiếp đường tròn \((O)\) với hai đường chéo cắt nhau tại \(O\).</figcaption>
</figure>

Gọi $$B'$$ và $$C'$$ lần lượt là các điểm đối xứng của $$B$$ và $$C$$ qua $$O$$. Suy ra $$OB = OB', OC = OC'$$.

Vì $$BC$$ là tiếp tuyến của $$(O)$$ nên $$B'C'$$ cũng tiếp xúc với $$(O)$$. Do đó $$A \equiv C', D \equiv B' \Rightarrow OA = OC$$ và $$OB = OD$$. Do đó $$ABCD$$ là hình bình hành.

Mặt khác $$ABCD$$ ngoại tiếp đường tròn $$(O)$$ nên $$AB + CD = AD + BC \Leftrightarrow 2AB = 2AD \Leftrightarrow AB = AD$$.

Từ đó suy ra $$ABCD$$ là hình thoi.

**Bài toán 12.** Cho $$n$$ điểm ($$n \ge 3$$) nằm trên một mặt phẳng thỏa mãn tính chất sau: Nếu ta chọn ra từ đó ba điểm bất kì $$A, B, C$$ thì diện tích tam giác $$ABC$$ luôn nhỏ hơn $$1$$. Chứng minh rằng toàn bộ $$n$$ điểm đó nằm bên trong hoặc trên biên của một tam giác với diện tích nhỏ hơn $$4$$.

**Lời giải.** Gọi $$ABC$$ là tam giác có diện tích lớn nhất trong số các tam giác với ba đỉnh lấy từ $$n$$ điểm đã cho. Xét tam giác $$DEF$$ sao cho $$A, B, C$$ lần lượt là trung điểm của các cạnh $$DE, EF, FD$$.

<figure class="ttt-figure">
  <img src="/public/ttt/208/figures/su-dung-nguyen-li-cuc-han-trong-giai-toan-fig3.svg" alt="Tam giác DEF với trung điểm các cạnh là A, B, C và điểm P nằm ngoài tam giác DEF nối tới B và C">
  <figcaption>Tam giác \(DEF\) nhận \(A, B, C\) làm trung điểm các cạnh và điểm giả sử \(P\) nằm ngoài \(\triangle DEF\).</figcaption>
</figure>

Ta có $$S_{DEF} = 4 S_{ABC} < 4$$. Ta chứng minh $$n$$ điểm đã cho nằm bên trong hoặc trên biên của tam giác $$DEF$$.

Thật vậy, giả sử tồn tại điểm $$P$$ nằm ngoài tam giác $$DEF$$. Ta nối $$P$$ với hai đỉnh của tam giác $$ABC$$, chẳng hạn $$PB$$ và $$PC$$. Khi đó ta có $$S_{PBC} > S_{ABC}$$, mâu thuẫn với giả thiết diện tích tam giác $$ABC$$ là lớn nhất.

Vậy toàn bộ $$n$$ điểm đó nằm bên trong hoặc trên biên của một tam giác với diện tích nhỏ hơn $$4$$.
