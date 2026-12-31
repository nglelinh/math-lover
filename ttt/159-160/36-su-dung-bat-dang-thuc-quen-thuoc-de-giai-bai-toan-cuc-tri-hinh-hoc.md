---
layout: ttt_article
title: "Sử dụng bất đẳng thức quen thuộc để giải bài toán cực trị hình học"
slug: "36-su-dung-bat-dang-thuc-quen-thuoc-de-giai-bai-toan-cuc-tri-hinh-hoc"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "PGS. TS. Lê Quốc Hán"
issue: "159-160"
month: "05+06"
year: 2016
magazine_pages: "36–38"
lang: vi
permalink: /ttt/159-160/36-su-dung-bat-dang-thuc-quen-thuoc-de-giai-bai-toan-cuc-tri-hinh-hoc/
---

*PGS. TS. Lê Quốc Hán (Khoa Toán Đại học Vinh)*

Khi giải toán cực trị hình học, chúng ta thường sử dụng các bất đẳng thức đại số quen thuộc. Sau đây chúng tôi sẽ giới thiệu một số bài toán minh họa.

## 1. Bất đẳng thức AM-GM với hai số

- Cho $$a, b$$ là hai số không âm thì $$\frac{a + b}{2} \ge \sqrt{ab}$$. Đẳng thức xảy ra khi và chỉ khi $$a = b$$.

**Bài toán 1.** Cho đường tròn tâm $$O$$ bán kính $$R$$ và dây cung $$BC$$ (với $$BC < 2R$$). Hãy xác định vị trí điểm $$A$$ trên cung lớn $$BC$$ và điểm $$D$$ trên cung nhỏ $$BC$$ để tổng $$\frac{1}{DA} + \frac{1}{DB} + \frac{1}{DC}$$ đạt giá trị nhỏ nhất.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/159-160/figures/p36-fig1.svg" alt="Đường tròn (O) với dây cung BC, đường kính EF vuông góc với BC và đường kính DA"><figcaption>Hình vẽ lời giải Bài toán 1.</figcaption></figure>

**Nhận xét.** Vì $$AD \le 2R$$ nên với mỗi điểm $$D$$ trên cung nhỏ $$BC$$ luôn chọn được điểm $$A$$ trên cung lớn $$BC$$ sao cho $$AD = 2R$$ để $$\frac{1}{AD} = \frac{1}{2R}$$ nhỏ nhất. Do đó chỉ cần xác định vị trí của $$A, D$$ sao cho $$AD$$ là đường kính của đường tròn và $$\frac{1}{DB} + \frac{1}{DC}$$ đạt giá trị nhỏ nhất.

Theo bất đẳng thức AM-GM ta có

$$\frac{1}{DB} + \frac{1}{DC} \ge 2\sqrt{\frac{1}{DB} \cdot \frac{1}{DC}}.$$

Kẻ đường kính $$EF$$ của đường tròn $$(O)$$ vuông góc với $$BC$$ tại $$K$$, gọi $$H$$ là chân đường vuông góc hạ từ $$D$$ xuống $$BC$$. Khi đó $$E, K, F$$ cố định. Vẽ đường kính $$DA$$.

Vì $$\widehat{ABD} = \widehat{CHD} = 90^\circ$$, $$\widehat{DAB} = \widehat{DCB}$$ (cùng chắn cung $$DB$$) nên $$\triangle ABD \sim \triangle CHD$$ (g.g).

Từ đó $$\frac{DB}{DA} = \frac{DH}{DC} \Rightarrow DB \cdot DC = 2R \cdot DH$$.

Kẻ $$DJ \perp OE$$ tại $$J$$ thì $$DH = KJ \le KE$$.

Từ đó

$$\frac{1}{DA} + \frac{1}{DB} + \frac{1}{DC} \ge \frac{1}{2R} + \frac{2}{\sqrt{2R \cdot EK}} = \frac{1}{2R} + \frac{2}{BE}$$

(vì trong tam giác vuông $$EBF$$ với đường cao $$BK$$ có $$2R \cdot EK = EF \cdot EK = BE^2$$).

Vậy giá trị nhỏ nhất của $$\frac{1}{DA} + \frac{1}{DB} + \frac{1}{DC}$$ là $$\frac{1}{2R} + \frac{2}{BE}$$ đạt được khi và chỉ khi $$DA$$ trùng với đường kính $$EF$$, nghĩa là $$DA$$ là đường kính vuông góc với $$BC$$.

- **Bất đẳng thức quen thuộc.** Với mọi $$x, y, z$$ thì
  - $$x^2 + y^2 + z^2 \ge xy + yz + zx$$.
  - $$(x + y + z)^2 \ge 3(xy + yz + zx)$$.
  Đẳng thức xảy ra khi và chỉ khi $$x = y = z$$.

**Bài toán 2.** Cho tam giác đều $$ABC$$ cạnh bằng $$a$$. $$M$$ là một điểm nào đó nằm trong tam giác. Đường thẳng qua $$M$$, song song với $$BC$$ cắt $$AB$$ và $$AC$$ tương ứng tại $$E$$ và $$D'$$. Đường thẳng qua $$M$$, song song với $$AC$$ cắt $$BC$$ và $$AB$$ tương ứng tại $$F$$ và $$E'$$. Đường thẳng qua $$M$$, song song với $$AB$$ cắt $$AC$$ và $$BC$$ tương ứng tại $$D$$ và $$F'$$. Hãy xác định vị trí của điểm $$M$$ để diện tích tam giác $$DEF$$ đạt giá trị lớn nhất và tìm giá trị lớn nhất đó.

**Lời giải.** Đặt $$MD = x$$, $$ME = y$$, $$MF = z$$.

Do tính chất tam giác đều ta có $$x + y + z = DD' + DA + D'C = AC = a$$.

Ta lại có $$\frac{S_{ADE}}{S_{ABC}} = \frac{AE \cdot AD}{AB \cdot AC} = \frac{AD \cdot AE}{a^2}$$.

Tương tự $$\frac{S_{BEF}}{S_{ABC}} = \frac{BE \cdot BF}{a^2}$$, $$\frac{S_{CFD}}{S_{ABC}} = \frac{CF \cdot CD}{a^2}$$.

<figure class="ttt-figure"><img src="/public/ttt/159-160/figures/p37-fig1.svg" alt="Tam giác đều ABC với điểm M bên trong và các đường thẳng qua M song song với ba cạnh"><figcaption>Hình vẽ lời giải Bài toán 2.</figcaption></figure>

Từ đó

$$\begin{aligned}
S_{DEF} &= S_{ABC} - (S_{ADE} + S_{BEF} + S_{CFD}) \\
\Rightarrow \frac{S_{DEF}}{S_{ABC}} &= 1 - \left(\frac{AD \cdot AE}{a^2} + \frac{BE \cdot BF}{a^2} + \frac{CF \cdot CD}{a^2}\right) \\
&= \frac{a^2 - (x(a - x) + y(a - y) + z(a - z))}{a^2} \\
&= \frac{xy + xz + yz}{(x + y + z)^2} \le \frac{1}{3} \Rightarrow S_{DEF} \le \frac{1}{3} S_{ABC} = \frac{\sqrt{3}}{12} a^2.
\end{aligned}$$

Vậy giá trị lớn nhất của $$S_{DEF}$$ bằng $$\frac{\sqrt{3}}{12} a^2$$, đạt được khi và chỉ khi $$x = y = z = \frac{a}{3} \Leftrightarrow M$$ là tâm của tam giác đều $$ABC$$.

## 2. Bất đẳng thức AM-GM với ba số

- Nếu $$a, b, c$$ là ba số không âm thì $$\frac{a + b + c}{3} \ge \sqrt[3]{abc}$$. Đẳng thức xảy ra khi và chỉ khi $$a = b = c$$.
- Nếu $$a, b, c$$ là ba số dương thì $$(a + b + c)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) \ge 9$$. Đẳng thức xảy ra khi và chỉ khi $$a = b = c$$.

**Bài toán 3.** Cho tam giác $$ABC$$ và một điểm $$M$$ trong tam giác. Gọi $$A', B', C'$$ tương ứng là giao điểm của các đường thẳng $$AM, BM, CM$$ với $$BC, CA, AB$$. Xác định vị trí $$M$$ để

a) $$\frac{AA'}{MA'} + \frac{BB'}{MB'} + \frac{CC'}{MC'}$$ đạt giá trị nhỏ nhất.

b) $$\frac{MA}{MA'} \cdot \frac{MB}{MB'} \cdot \frac{MC}{MC'}$$ đạt giá trị nhỏ nhất.

**Lời giải.**

a) Gọi $$H$$ và $$K$$ thứ tự là chân đường vuông góc hạ từ $$A$$ và $$M$$ xuống $$BC$$.

Theo định lí Ta-lét có $$\frac{MA'}{AA'} = \frac{MK}{AH} = \frac{S_{MBC}}{S_{ABC}}$$.

Tương tự $$\frac{MB'}{BB'} = \frac{S_{MAC}}{S_{ABC}}$$, $$\frac{MC'}{CC'} = \frac{S_{MAB}}{S_{ABC}}$$.

Mà $$S_{MBC} + S_{MAC} + S_{MAB} = S_{ABC}$$ nên

$$\frac{MA'}{AA'} + \frac{MB'}{BB'} + \frac{MC'}{CC'} = 1.$$

<figure class="ttt-figure"><img src="/public/ttt/159-160/figures/p37-fig2.svg" alt="Tam giác ABC với điểm M bên trong, các đường AA', BB', CC' và hai đường cao AH, MK"><figcaption>Hình vẽ lời giải Bài toán 3.</figcaption></figure>

Theo bất đẳng thức AM-GM, ta có

$$\frac{AA'}{MA'} + \frac{BB'}{MB'} + \frac{CC'}{MC'} = \left(\frac{AA'}{MA'} + \frac{BB'}{MB'} + \frac{CC'}{MC'}\right)\left(\frac{MA'}{AA'} + \frac{MB'}{BB'} + \frac{MC'}{CC'}\right) \ge 9.$$

Do đó giá trị nhỏ nhất của $$\frac{AA'}{MA'} + \frac{BB'}{MB'} + \frac{CC'}{MC'}$$ bằng $$9$$, đạt được khi và chỉ khi $$\frac{MA'}{AA'} = \frac{MB'}{BB'} = \frac{MC'}{CC'} = \frac{1}{3} \Leftrightarrow M$$ là trọng tâm của $$\triangle ABC$$.

b) Đặt $$\frac{AA'}{MA'} = x$$, $$\frac{BB'}{MB'} = y$$, $$\frac{CC'}{MC'} = z$$.

Khi đó $$x, y, z > 1$$ và

$$\frac{MA}{MA'} = \frac{AA'}{MA'} - 1 = x - 1; \quad \frac{MB}{MB'} = y - 1; \quad \frac{MC}{MC'} = z - 1.$$

Ta lại có $$\frac{1}{x} + \frac{1}{y} + \frac{1}{z} = 1 \Rightarrow xy + yz + zx = xyz$$.

Từ đó

$$\begin{aligned}
\frac{MA}{MA'} \cdot \frac{MB}{MB'} \cdot \frac{MC}{MC'} &= (x - 1)(y - 1)(z - 1) \\
&= xyz - (xy + yz + zx) + x + y + z - 1 = x + y + z - 1 \\
&= (x + y + z)\left(\frac{1}{x} + \frac{1}{y} + \frac{1}{z}\right) - 1 \ge 8.
\end{aligned}$$

Do đó giá trị nhỏ nhất của biểu thức $$\frac{MA}{MA'} \cdot \frac{MB}{MB'} \cdot \frac{MC}{MC'}$$ bằng $$8$$, đạt được khi và chỉ khi $$x = y = z = 3 \Leftrightarrow \frac{MA'}{AA'} = \frac{MB'}{BB'} = \frac{MC'}{CC'} = \frac{1}{3} \Leftrightarrow M$$ là trọng tâm $$\triangle ABC$$.

## 3. Bất đẳng thức Bunhiacốpxki với hai cặp số

- Với mọi $$a, b, x, y$$ khác không thì $$(ax + by)^2 \le (a^2 + b^2)(x^2 + y^2)$$. Đẳng thức xảy ra khi và chỉ khi $$a : x = b : y$$.

**Bài toán 4.** Cho góc vuông $$xAy$$. Tìm giá trị nhỏ nhất của biểu thức $$\frac{BC}{AB + AC\sqrt{3}}$$, với các điểm $$B, C$$ khác $$A$$ di động trên các tia $$Ax, Ay$$ tương ứng.

**Lời giải.** Áp dụng bất đẳng thức Bunhiacốpxki ta có

$$(AB + AC\sqrt{3})^2 \le 4(AB^2 + AC^2) = 4BC^2.$$

Suy ra $$AB + AC\sqrt{3} \le 2BC$$. Do đó $$\frac{BC}{AB + AC\sqrt{3}} \ge \frac{1}{2}$$.

Đẳng thức xảy ra khi và chỉ khi

$$\frac{AB}{1} = \frac{AC}{\sqrt{3}} \Leftrightarrow AC = AB\sqrt{3}.$$

Vậy giá trị nhỏ nhất của biểu thức $$\frac{BC}{AB + AC\sqrt{3}}$$ bằng $$\frac{1}{2}$$, khi đó $$\triangle ABC$$ vuông tại $$A$$ có $$\widehat{C} = 30^\circ$$.

## 4. Bất đẳng thức Bunhiacốpxki với ba cặp số

- Với mọi $$a, b, c, x, y, z$$ khác không thì $$(ax + by + cz)^2 \le (a^2 + b^2 + c^2)(x^2 + y^2 + z^2)$$. Đẳng thức xảy ra khi và chỉ khi $$a : b : c = x : y : z$$.
- Đặc biệt khi $$x = y = z = 1$$ thì $$(a + b + c)^2 \le 3(a^2 + b^2 + c^2)$$. Đẳng thức xảy ra khi và chỉ khi $$a = b = c$$.

**Bài toán 5.** Cho $$\triangle ABC$$ có các cạnh là $$BC = a$$, $$CA = b$$, $$AB = c$$ và một điểm $$M$$ nào đó nằm trong tam giác. Gọi $$x, y, z$$ là các khoảng cách từ $$M$$ đến các cạnh $$BC, CA, AB$$. Xác định vị trí của điểm $$M$$ để biểu thức $$\frac{a}{x} + \frac{b}{y} + \frac{c}{z}$$ đạt giá trị nhỏ nhất và tìm giá trị nhỏ nhất đó.

**Lời giải.** Đặt $$S = S_{ABC}$$ (không đổi).

Khi đó $$S = S_{MBC} + S_{MAB} + S_{MAC} = \frac{1}{2}(ax + by + cz)$$.

<figure class="ttt-figure"><img src="/public/ttt/159-160/figures/p38-fig1.svg" alt="Tam giác ABC với điểm M bên trong và các khoảng cách x, y, z đến ba cạnh"><figcaption>Hình vẽ lời giải Bài toán 5.</figcaption></figure>

Suy ra $$ax + by + cz = 2S$$.

Theo bất đẳng thức Bunhiacốpxki ta có

$$(a + b + c)^2 = \left(\sqrt{ax} \cdot \sqrt{\frac{a}{x}} + \sqrt{by} \cdot \sqrt{\frac{b}{y}} + \sqrt{cz} \cdot \sqrt{\frac{c}{z}}\right)^2 \le (ax + by + cz)\left(\frac{a}{x} + \frac{b}{y} + \frac{c}{z}\right) = 2S\left(\frac{a}{x} + \frac{b}{y} + \frac{c}{z}\right).$$

Từ đó $$\frac{a}{x} + \frac{b}{y} + \frac{c}{z} \ge \frac{(a + b + c)^2}{2S}$$.

Vậy giá trị nhỏ nhất của $$\frac{a}{x} + \frac{b}{y} + \frac{c}{z}$$ bằng $$\frac{(a + b + c)^2}{2S}$$, đạt được khi và chỉ khi $$x = y = z$$, hay $$M$$ là tâm đường tròn nội tiếp $$\triangle ABC$$.

## Bài tập tự luyện

**Bài 1.** Cho tam giác $$ABC$$ và một điểm $$M$$ nào đó nằm trong tam giác. Các đường thẳng $$AM, BM, CM$$ cắt các cạnh $$BC, CA, AB$$ tương ứng tại $$D, E, F$$. Tìm giá trị nhỏ nhất của các biểu thức

a) $$\left(\frac{MA}{AD}\right)^2 + \left(\frac{MB}{BE}\right)^2 + \left(\frac{MC}{CF}\right)^2$$;

b) $$\sqrt{\frac{AM}{MD}} + \sqrt{\frac{BM}{ME}} + \sqrt{\frac{CM}{MF}}$$.

**Bài 2.** Cho tam giác $$ABC$$ và một điểm $$M$$ nào đó nằm trong tam giác. Các đường thẳng đi qua $$M$$ song song với các cạnh $$BC, CA, AB$$ tạo thành ba tam giác nhỏ có diện tích $$S_1, S_2, S_3$$. Xác định vị trí điểm $$M$$ để tổng $$S_1 + S_2 + S_3$$ đạt giá trị nhỏ nhất.
