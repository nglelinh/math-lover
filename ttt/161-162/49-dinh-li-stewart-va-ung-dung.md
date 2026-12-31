---
layout: ttt_article
title: "Định lí Stewart và ứng dụng"
slug: "dinh-li-stewart-va-ung-dung"
issue: "161-162"
month: 9
year: 2016
order: 490
pages: "49–50"
magazine_pages: "49–50"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Thái Nhật Phượng (GV. THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
lang: vi
permalink: /ttt/161-162/dinh-li-stewart-va-ung-dung/
---

*Stewart (1717 - 1785) là nhà toán học và thiên văn học người Scotland. Bài viết này sẽ tìm hiểu định lí Stewart, các hệ quả và ứng dụng của định lí này.*

## 1. Định lí Stewart

Cho tam giác $$ABC$$. Gọi $$D$$ là một điểm tùy ý trên cạnh $$BC$$ thì ta có hệ thức

$$AB^2 \cdot CD + AC^2 \cdot BD - AD^2 \cdot BC = BC \cdot CD \cdot BD. \qquad (1)$$

<figure class="ttt-figure">
  <img src="/public/ttt/161-162/figures/dinh-li-stewart-va-ung-dung-fig1.svg" alt="Tam giác ABC với đường cao AH và điểm D trên cạnh BC">
  <figcaption>Minh họa chứng minh định lí Stewart</figcaption>
</figure>

**Chứng minh.**

- Nếu $$D \equiv B$$ hoặc $$D \equiv C$$ thì ta có đpcm.
- Nếu $$D$$ nằm giữa $$B$$ và $$C$$. Kẻ $$AH \perp BC$$. Giả sử $$H$$ nằm giữa $$B$$ và $$D$$ (chứng minh tương tự khi $$H$$ nằm ở vị trí khác).

Ta có

$$\begin{aligned}
AB^2 \cdot CD + AC^2 \cdot BD - AD^2 \cdot BC
&= (AH^2 + BH^2)CD + (AH^2 + CH^2)BD - (AH^2 + DH^2)BC \\
&= BH^2 \cdot CD + CH^2 \cdot BD + AH^2(CD + BD - BC) - DH^2 \cdot BC \\
&= (BD - DH)^2 \cdot CD + (CD + DH)^2 \cdot BD - DH^2 \cdot BC \\
&= BD^2 \cdot CD + CD^2 \cdot BD + DH^2(CD + BD - BC) \\
&= BD \cdot CD \cdot (BD + CD) = BD \cdot CD \cdot BC.
\end{aligned}$$

## 2. Các hệ quả

Đặt $$a = BC, b = CA, c = AB$$.

**1.** Nếu $$AD = m_a$$ là đường trung tuyến của $$\triangle ABC$$ thì $$BD = DC = \frac{a}{2}$$.

Hệ thức $$(1)$$ trở thành

$$c^2 + b^2 - 2m_a^2 = \frac{a^2}{2} \Rightarrow m_a^2 = \frac{b^2 + c^2}{2} - \frac{a^2}{4}.$$

**2.** Nếu $$AD = d_a$$ là đường phân giác của $$\triangle ABC$$ thì

$$\frac{BD}{c} = \frac{CD}{b} = \frac{a}{c + b}.$$

Suy ra $$BD = \frac{ac}{b + c}; CD = \frac{ab}{b + c}$$.

Hệ thức $$(1)$$ trở thành

$$\frac{bc^2}{b + c} + \frac{b^2c}{b + c} - d_a^2 = \frac{a^2bc}{(b + c)^2} \Leftrightarrow bc - d_a^2 = \frac{a^2bc}{(b + c)^2}$$

$$\Leftrightarrow d_a^2 = bc\left[1 - \left(\frac{a}{b + c}\right)^2\right] = \frac{bc(b + c + a)(b + c - a)}{(b + c)^2}.$$

**3.** Nếu $$AD = h_a$$ là chiều cao của $$\triangle ABC$$ thì $$(1)$$ trở thành

$$c^2\sqrt{b^2 - h_a^2} + b^2\left[a - \sqrt{b^2 - h_a^2}\right] - ah_a^2 = a\sqrt{b^2 - h_a^2}\left(a - \sqrt{b^2 - h_a^2}\right)$$

$$\Leftrightarrow 2a\sqrt{b^2 - h_a^2} = a^2 + b^2 - c^2 \quad \text{hay} \quad 2a \cdot CH = a^2 + b^2 - c^2 \qquad (2)$$

$$\Leftrightarrow b^2 - h_a^2 = \frac{(a^2 + b^2 - c^2)^2}{4a^2} \Leftrightarrow h_a^2 = \frac{(2ab)^2 - (a^2 + b^2 - c^2)^2}{4a^2}$$

$$\Leftrightarrow h_a^2 = (a + b + c)(a + b - c)(b + c - a)(c + a - b) : (4a^2). \qquad (3)$$

**4.** Đặt $$p = (a + b + c) : 2$$ thì $$a + b - c = 2(p - c)$$; $$b + c - a = 2(p - a)$$; $$c + a - b = 2(p - b)$$.

Từ $$(3)$$ suy ra $$a^2 h_a^2 : 4 = p(p - a)(p - b)(p - c)$$

$$\Leftrightarrow S = \frac{1}{2}a h_a = \sqrt{p(p - a)(p - b)(p - c)}.$$

**5.**

- Nếu $$\widehat{C} < 90^\circ$$. Từ $$(2)$$ ta có $$2a \cdot CH = a^2 + b^2 - c^2 \Leftrightarrow c^2 = a^2 + b^2 - 2a \cdot CH$$.
- Nếu $$\widehat{C} > 90^\circ$$. Tương tự từ $$(2)$$ ta được $$c^2 = a^2 + b^2 + 2a \cdot CH$$.
- Nếu $$\widehat{C} = 90^\circ$$ thì từ $$(2)$$ có $$c^2 = a^2 + b^2$$.

**6.** Xét $$\widehat{C} < 90^\circ$$ thì $$CH = b \cdot \cos C$$ và từ $$(2)$$ có

$$c^2 = a^2 + b^2 - 2ab \cdot \cos C.$$

Xét $$\widehat{C} > 90^\circ$$, chứng minh tương tự ta được

$$c^2 = a^2 + b^2 + 2ab \cos(180^\circ - \widehat{C}).$$

**Nhận xét.** *Từ hệ thức $$(1)$$ ta suy ra được nhiều hệ thức quen thuộc mà chúng ta thường xuyên sử dụng. Sau đây là một số ứng dụng của định lí Stewart.*

## 3. Bài tập áp dụng

**Bài toán 1.** Cho 3 điểm $$A, B, C$$ cố định với $$B$$ nằm giữa $$A$$ và $$C$$, hai điểm $$D$$ và $$E$$ không thuộc đường thẳng $$AC$$ thỏa mãn $$BD = BE$$ và $$CE \neq CD$$.

a) Chứng minh rằng $$\frac{AD^2 - AE^2}{CE^2 - CD^2}$$ không đổi.

b) Chứng minh rằng $$AD < AE \Leftrightarrow CD > CE$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/161-162/figures/dinh-li-stewart-va-ung-dung-fig2.svg" alt="Hình vẽ Bài toán 1: Ba điểm A, B, C thẳng hàng và hai điểm D, E với BD = BE">
  <figcaption>Hình vẽ Bài toán 1</figcaption>
</figure>

a) Áp dụng định lí Stewart với $$\triangle ADC$$ và $$\triangle AEC$$ ta có

$$DA^2 \cdot BC + DC^2 \cdot BA - DB^2 \cdot AC = AC \cdot BA \cdot BC,$$

$$EA^2 \cdot BC + EC^2 \cdot BA - EB^2 \cdot AC = AC \cdot BA \cdot BC.$$

Kết hợp với $$BD = BE$$, suy ra

$$DA^2 \cdot BC + DC^2 \cdot BA = EA^2 \cdot BC + EC^2 \cdot BA$$

$$\Leftrightarrow (DA^2 - EA^2) \cdot BC = (EC^2 - DC^2) \cdot BA$$

$$\Leftrightarrow \frac{DA^2 - EA^2}{EC^2 - DC^2} = \frac{BA}{BC} \quad (\text{không đổi}).$$

b) Từ $$(DA^2 - EA^2) \cdot BC = (EC^2 - DC^2) \cdot BA$$, suy ra

$$DA < EA \Leftrightarrow EC < DC.$$

**Bài toán 2.** Cho $$\triangle ABC$$ ($$AB \neq AC$$) có $$H$$ là trực tâm, $$O$$ là tâm đường tròn ngoại tiếp. Chứng minh rằng

$$HA^2 + HB^2 + HC^2 = \frac{1}{3}(a^2 + b^2 + c^2 + 4HO^2).$$

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/161-162/figures/dinh-li-stewart-va-ung-dung-fig3.svg" alt="Hình vẽ Bài toán 2: Tam giác ABC với trung điểm M của BC và đường thẳng Euler H, G, O">
  <figcaption>Hình vẽ Bài toán 2</figcaption>
</figure>

Gọi $$M$$ là trung điểm của $$BC$$, $$G$$ là trọng tâm của $$\triangle ABC$$. Theo định lí Euler thì $$H, G, O$$ thẳng hàng và $$HG = 2GO$$. Theo định lí Stewart cho $$\triangle AHM$$ ta có

$$HA^2 \cdot GM + HM^2 \cdot GA - HG^2 \cdot AM = AM \cdot GA \cdot GM$$

$$\Leftrightarrow HA^2 + 2HM^2 - 3HG^2 = \frac{2}{3}AM^2$$

$$\Leftrightarrow HA^2 + 2\left(\frac{HB^2 + HC^2}{2} - \frac{BC^2}{4}\right) - 3\left(\frac{2}{3}HO\right)^2 = \frac{2}{3}\left(\frac{b^2 + c^2}{2} - \frac{a^2}{4}\right)$$

$$\Leftrightarrow HA^2 + HB^2 + HC^2 = \frac{1}{3}(a^2 + b^2 + c^2 + 4HO^2).$$
