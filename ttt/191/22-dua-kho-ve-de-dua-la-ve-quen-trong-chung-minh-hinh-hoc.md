---
layout: ttt_article
title: "Đưa khó về dễ, đưa lạ về quen trong chứng minh hình học (Tiếp theo số 190)"
slug: "22-dua-kho-ve-de-dua-la-ve-quen-trong-chung-minh-hinh-hoc"
section: "Dành cho các nhà toán học nhỏ"
author: "NGND. Vũ Hữu Bình"
issue: 191
month: 1
year: 2019
magazine_pages: "22–23"
lang: vi
permalink: /ttt/191/22-dua-kho-ve-de-dua-la-ve-quen-trong-chung-minh-hinh-hoc/
---

*Các phương pháp đưa bài toán hình học từ lạ về quen đã được chúng tôi giới thiệu trong TTT2 số 190. Bài viết này chúng tôi tiếp tục giới thiệu đến bạn đọc thêm một phương pháp nữa.*

## 4. Phương pháp thay đổi cách tiếp cận bài toán

**Bài toán 1.** Cho tứ giác $$ABCD$$ có $$AC = BD$$. Ở phía ngoài tứ giác vẽ các tam giác đều $$ADE, BCF$$. Gọi $$I, K$$ theo thứ tự là trung điểm của $$AD, BC$$. Chứng minh rằng $$IK$$ song song với $$EF$$.

- **Phân tích.** *Ta nghĩ đến $$IK$$ có thể là đường trung bình của một tam giác có một cạnh là $$EF$$. Gọi $$O$$ là giao điểm của $$EI$$ và $$FK$$, hình vẽ cho thấy $$I$$ không là trung điểm của $$OE$$, $$K$$ không là trung điểm của $$OF$$, ta chuyển hướng chứng minh $$IK \parallel EF$$ bằng cách dùng định lí Thales đảo.*

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/191/figures/p22-fig1.svg" alt="Tứ giác ABCD có AC = BD, các tam giác đều ADE và BCF ở phía ngoài, trung điểm I của AD, K của BC, giao điểm O của EI và FK"><figcaption>Hình vẽ minh họa lời giải Bài toán 1.</figcaption></figure>

Gọi $$O$$ là giao điểm của $$EI$$ và $$FK$$.

$$O$$ thuộc đường trung trực của $$AD$$ và $$BC$$ nên $$OA = OD, \; OB = OC$$.

Mặt khác $$AC = BD$$. Do đó $$\triangle AOC = \triangle DOB$$ (c.c.c).

Suy ra $$\widehat{AOC} = \widehat{DOB} \Rightarrow \widehat{BOC} = \widehat{AOD} \Rightarrow \widehat{KOC} = \dfrac{1}{2}\widehat{BOC} = \dfrac{1}{2}\widehat{AOD} = \widehat{IOD}$$.

Do đó $$\triangle IOD \sim \triangle KOC$$ (g.g). Suy ra $$\dfrac{OI}{OK} = \dfrac{ID}{KC}$$. $$(1)$$

Ta lại có $$\triangle IED \sim \triangle KFC$$ (g.g). Suy ra $$\dfrac{IE}{KF} = \dfrac{ID}{KC}$$. $$(2)$$

Từ $$(1), (2)$$ suy ra $$\dfrac{OI}{OK} = \dfrac{IE}{KF} \Rightarrow \dfrac{OI}{IE} = \dfrac{OK}{KF}$$.

Áp dụng định lí Thales đảo ta có $$IK \parallel EF$$.

**Bài toán 2.** Cho tam giác $$ABC$$ có $$\widehat{A} = 60^\circ$$. $$CE$$ là tia phân giác của góc $$ACB$$ ($$E \in AB$$). Trên cạnh $$AC$$ lấy điểm $$D$$ sao cho $$\widehat{CED} = 30^\circ$$. Chứng minh rằng $$BD$$ là tia phân giác của góc $$ABC$$.

<figure class="ttt-figure"><img src="/public/ttt/191/figures/p23-fig1.svg" alt="Tam giác ABC có góc A bằng 60 độ, các tia phân giác CE và BD' cắt nhau tại I, tia phân giác IK của góc BIC"><figcaption>Hình vẽ minh họa lời giải Bài toán 2.</figcaption></figure>

- **Phân tích.** *Bài toán nêu trên không dễ vì ta khó gắn các dữ kiện với nhau. Hướng đi thông thường mà nhiều người nghĩ đến đó là ta chứng minh trực tiếp $$BD$$ là tia phân giác của góc $$ABC$$.*

*Tuy nhiên trong bài toán này, ta nên thay đổi hướng chứng minh, bằng cách kẻ tia $$BD'$$ là tia phân giác của góc $$ABC$$ ($$D' \in AC$$), rồi chứng minh $$D' \equiv D$$. Tức là chứng minh $$\widehat{CED'} = 30^\circ$$.*

**Lời giải.** Kẻ $$BD'$$ là tia phân giác của $$\widehat{ABC}$$ ($$D' \in AC$$).

Gọi $$I$$ là giao điểm của $$BD'$$ và $$CE$$. Kẻ $$IK$$ là tia phân giác của $$\widehat{BIC}$$ ($$K \in BC$$).

Vì $$\widehat{BAC} = 60^\circ$$ nên $$\widehat{ABC} + \widehat{ACB} = 120^\circ$$

$$\Rightarrow \widehat{IBC} + \widehat{ICB} = \frac{\widehat{ABC} + \widehat{ACB}}{2} = \frac{120^\circ}{2} = 60^\circ$$

$$\Rightarrow \widehat{BIC} = 120^\circ \Rightarrow \widehat{EIB} = \widehat{CID'} = 60^\circ.$$

Do đó $$\triangle BIE = \triangle BIK$$ (g.c.g) $$\Rightarrow IE = IK$$. $$(3)$$

Chứng minh tương tự ta được $$ID' = IK$$. $$(4)$$

Từ $$(3), (4)$$ suy ra $$IE = ID'$$. Suy ra $$\triangle IED'$$ cân tại $$I$$.

Do đó

$$\widehat{IED'} = \frac{180^\circ - \widehat{EID'}}{2} = \frac{180^\circ - 120^\circ}{2} = 30^\circ \Rightarrow \widehat{CED'} = 30^\circ.$$

Ta có $$D'$$ thuộc cạnh $$AC$$ và $$\widehat{CED'} = 30^\circ$$ nên $$D'$$ trùng $$D$$. Vậy $$BD$$ là tia phân giác của $$\widehat{ABC}$$.

## Bài tập vận dụng

**Bài 1.** Cho tam giác $$ABC$$, điểm $$D$$ di chuyển trên cạnh $$AB$$, điểm $$E$$ di chuyển trên tia đối của tia $$CA$$ sao cho $$BD = CE$$. Chứng minh rằng đường trung trực của $$DE$$ luôn đi qua một điểm cố định.

**Bài 2.** Cho tam giác $$ABC$$ có $$\widehat{A} = 60^\circ$$, các đường phân giác $$BD$$ và $$CE$$. Gọi $$K$$ là điểm đối xứng với $$E$$ qua $$BD$$. Chứng minh rằng $$K$$ đối xứng với $$D$$ qua $$CE$$.

**Bài 3.** Cho đường tròn $$(O)$$, dây $$BC$$. Điểm $$A$$ di chuyển trên cung lớn $$BC$$ sao cho tam giác $$ABC$$ nhọn. Gọi $$AD, BE, CF$$ là các đường cao của tam giác $$ABC$$. Tìm vị trí của điểm $$A$$ để tam giác $$DEF$$ có chu vi lớn nhất.
