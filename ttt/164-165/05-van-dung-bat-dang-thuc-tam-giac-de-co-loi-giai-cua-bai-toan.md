---
layout: ttt_article
title: "Vận dụng bất đẳng thức tam giác để có lời giải của bài toán"
slug: van-dung-bat-dang-thuc-tam-giac-de-co-loi-giai-cua-bai-toan
section: "Dành cho học sinh lớp 6 & 7"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
issue: "164-165"
month: 11
year: 2016
magazine_pages: "5-6"
lang: vi
permalink: /ttt/164-165/van-dung-bat-dang-thuc-tam-giac-de-co-loi-giai-cua-bai-toan/
---

*Vận dụng bất đẳng thức về cạnh trong tam giác không chỉ giúp ta có được lời giải bài toán mà đôi khi còn cho chúng ta lời giải đẹp. Sau đây, chúng tôi xin giới thiệu đến các bạn một số bài toán minh họa về phương pháp này.*

**Bất đẳng thức về các cạnh trong tam giác:** Trong một tam giác có độ dài ba cạnh là $$a, b, c$$ thì

$$\lvert b - c \rvert < a < b + c.$$

**Bài toán 1.** Cho $$a, b, c$$ là độ dài các cạnh của một tam giác. Chứng minh rằng

$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} < 2.$$

*Lời giải.* Theo bất đẳng thức tam giác, ta có $$b + c > a$$.

Do đó

$$\frac{a}{b + c} = \frac{2a}{b + c + b + c} < \frac{2a}{a + b + c}.$$

Tương tự, ta có

$$\frac{b}{c + a} < \frac{2b}{a + b + c} \quad \text{và} \quad \frac{c}{a + b} < \frac{2c}{a + b + c}.$$

Vậy

$$\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b} < \frac{2a + 2b + 2c}{a + b + c} = 2.$$

**Bài toán 2.** Cho $$x, y$$ là hai số dương. Chứng minh rằng $$\sqrt{x} + \sqrt{y} > \sqrt{x + y}$$.

*Lời giải.*

<figure class="ttt-figure">
  <img src="/public/ttt/164-165/figures/van-dung-bat-dang-thuc-tam-giac-de-co-loi-giai-cua-bai-toan-fig1.svg" alt="Tam giác ABC vuông tại A có AB = căn x và AC = căn y">
  <figcaption>Tam giác \(ABC\) vuông tại \(A\) với \(AB = \sqrt{x}\), \(AC = \sqrt{y}\)</figcaption>
</figure>

Xét $$\triangle ABC$$ vuông tại $$A$$ có $$AB = \sqrt{x}$$, $$AC = \sqrt{y}$$.

Vì $$\triangle ABC$$ vuông tại $$A$$ nên ta có $$BC^2 = AB^2 + AC^2$$ (theo định lí Pythagoras).

Do đó $$BC^2 = x + y$$ ($$BC > 0$$) $$\Rightarrow BC = \sqrt{x + y}$$.

Mà trong $$\triangle ABC$$ có $$AB + AC > BC$$ (bất đẳng thức tam giác).

Vậy $$\sqrt{x} + \sqrt{y} > \sqrt{x + y}$$.

**Bài toán 3.** Cho $$x, y$$ là hai số dương và $$x > y$$. Chứng minh rằng $$\sqrt{x} - \sqrt{y} < \sqrt{x - y}$$.

*Lời giải.*

<figure class="ttt-figure">
  <img src="/public/ttt/164-165/figures/van-dung-bat-dang-thuc-tam-giac-de-co-loi-giai-cua-bai-toan-fig2.svg" alt="Tam giác ABC vuông tại A có BC = căn x và AB = căn y">
  <figcaption>Tam giác \(ABC\) vuông tại \(A\) với \(BC = \sqrt{x}\), \(AB = \sqrt{y}\)</figcaption>
</figure>

Xét $$\triangle ABC$$ vuông tại $$A$$ có $$BC = \sqrt{x}$$, $$AB = \sqrt{y}$$.

Vì $$\triangle ABC$$ vuông tại $$A$$ nên $$AB^2 + AC^2 = BC^2$$ (theo định lí Pythagoras).

Do đó $$y + AC^2 = x \Rightarrow AC = \sqrt{x - y}$$ (vì $$x > y$$).

Lại có $$BC - AB < AC$$ (bất đẳng thức tam giác).

Vậy $$\sqrt{x} - \sqrt{y} < \sqrt{x - y}$$.

**Bài toán 4.** Cho tam giác $$ABC$$ có $$G$$ là trọng tâm. Chứng minh rằng

$$GA^2 + GB^2 + GC^2 < 2(GA \cdot GB + GB \cdot GC + GC \cdot GA).$$

*Lời giải.*

<figure class="ttt-figure">
  <img src="/public/ttt/164-165/figures/van-dung-bat-dang-thuc-tam-giac-de-co-loi-giai-cua-bai-toan-fig3.svg" alt="Tam giác ABC với trọng tâm G, trung điểm M của BC và điểm D đối xứng với G qua M">
  <figcaption>Dựng điểm \(D\) trên tia đối của tia \(MG\) sao cho \(MD = MG\)</figcaption>
</figure>

Gọi $$M$$ là giao điểm của $$AG$$ và $$BC$$. Trên tia đối của tia $$MG$$ lấy điểm $$D$$ sao cho $$MD = MG$$.

Ta có $$MG = \frac{1}{2} AG$$ (vì $$G$$ là trọng tâm của $$\triangle ABC$$) và $$MB = MC$$.

Mà $$GD = MG + MD$$ và $$MD = MG$$ (giả thiết) nên $$GD = GA$$.

Xét $$\triangle MGB$$ và $$\triangle MDC$$ có:

- $$MG = MD$$
- $$\widehat{GMB} = \widehat{DMC}$$ (hai góc đối đỉnh)
- $$MB = MC$$.

Vậy $$\triangle MGB = \triangle MDC$$ (c.g.c) $$\Rightarrow GB = CD$$.

Trong $$\triangle GCD$$ có $$GD < GC + CD$$, $$CD < GC + GD$$, $$GC < GD + CD$$ (bất đẳng thức tam giác).

Do đó $$GA < GC + GB$$, $$GB < GC + GA$$, $$GC < GA + GB$$.

$$\Rightarrow GA^2 < GA \cdot GC + GA \cdot GB, \quad GB^2 < GB \cdot GC + GA \cdot GB, \quad GC^2 < GC \cdot GA + GB \cdot GC.$$

Suy ra

$$GA^2 + GB^2 + GC^2 < 2(GA \cdot GB + GB \cdot GC + GC \cdot GA).$$

**Bài toán 5.** Cho hai điểm $$A, B$$ nằm ngoài đường thẳng $$d$$ và nằm cùng phía đối với đường thẳng $$d$$. Xác định vị trí điểm $$M$$ trên đường thẳng $$d$$ để $$MA + MB$$ đạt giá trị nhỏ nhất.

*Lời giải.*

<figure class="ttt-figure">
  <img src="/public/ttt/164-165/figures/van-dung-bat-dang-thuc-tam-giac-de-co-loi-giai-cua-bai-toan-fig4.svg" alt="Điểm C đối xứng với A qua đường thẳng d và giao điểm N của BC với d">
  <figcaption>Lấy điểm \(C\) đối xứng với \(A\) qua đường thẳng \(d\), gọi \(N = BC \cap d\)</figcaption>
</figure>

Vẽ $$AH \perp d$$ tại $$H$$. Trên tia đối của tia $$HA$$ lấy điểm $$C$$ sao cho $$HC = HA$$.

Ta có $$d$$ là đường trung trực của đoạn thẳng $$AC$$. Gọi $$N$$ là giao điểm của $$BC$$ và đường thẳng $$d$$.

Vì $$M, N \in d$$ nên $$NA = NC$$, $$MA = MC$$.

- Nếu $$M \equiv N$$ thì $$MA + MB = NC + NB = BC$$.
- Nếu $$M$$ không trùng với $$N$$ thì trong $$\triangle MBC$$ có $$MC + MB > BC$$ (bất đẳng thức tam giác).

Vậy khi điểm $$M$$ trùng với điểm $$N$$ thì $$MA + MB$$ đạt giá trị nhỏ nhất.

- **Cách dựng điểm $$M$$:**
  - Vẽ $$AH \perp d$$ tại $$H$$.
  - Trên tia đối của tia $$HA$$ lấy $$C$$ sao cho $$HC = HA$$.
  - Khi đó $$M$$ là giao điểm của $$BC$$ và $$d$$.
