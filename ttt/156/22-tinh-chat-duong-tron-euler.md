---
layout: ttt_article
title: "Tính chất đường tròn Euler và một số bài toán áp dụng"
slug: "tinh-chat-duong-tron-euler"
issue: "156"
order: 220
pages: "22-23"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Vũ Công Minh"
lang: vi
permalink: /ttt/156/tinh-chat-duong-tron-euler/
---

*Vũ Công Minh (GV. THCS Hồng Bàng, Hải Phòng)*

- *Đường thẳng Euler là đường thẳng đi qua ba điểm: trọng tâm $$G$$, trực tâm $$H$$, tâm đường tròn ngoại tiếp $$O$$ của tam giác.*
- *Đường tròn Euler của tam giác là đường tròn đi qua chín điểm gồm: trung điểm của ba cạnh, trung điểm của ba đoạn thẳng nối trực tâm với các đỉnh, chân của ba đường cao.*

Bài viết này trình bày một số bài toán liên quan đến đường tròn đặc biệt này. Đường tròn Euler có các tính chất sau đây.

### Tính chất 1

Cho tam giác $$ABC$$, các đường cao $$AA_1, BB_1, CC_1$$ cắt nhau tại $$H$$. Gọi $$A', B', C', M, N, P$$ lần lượt là trung điểm của $$BC, AC, AB, HA, HB, HC$$. Khi đó chín điểm $$A_1, B_1, C_1, A', B', C', M, N, P$$ cùng nằm trên một đường tròn (gọi là *đường tròn Euler* hay *đường tròn chín điểm* của tam giác $$ABC$$).

**Chứng minh.** *(Hình 1)*

<figure class="ttt-figure">
  <img src="/public/ttt/156/figures/tinh-chat-duong-tron-euler-fig1.svg" alt="Hình 1: Đường tròn Euler (đường tròn chín điểm) và đường thẳng Euler của tam giác ABC">
  <figcaption>Hình 1: Đường tròn Euler và đường thẳng Euler đi qua \(H, J, G, O\).</figcaption>
</figure>

Ta có $$MN \parallel AB$$, $$NA' \parallel CH$$. Từ đó $$MN \perp NA'$$ hay $$\widehat{MNA'} = 90^\circ$$. Chứng minh tương tự $$\widehat{MPA'} = 90^\circ$$; $$\widehat{MB'A'} = 90^\circ$$; $$\widehat{MC'A'} = 90^\circ$$.

Mặt khác theo tính chất đường trung tuyến thuộc cạnh huyền trong tam giác vuông ta có $$MA = MB_1$$, $$A'B_1 = A'C$$ nên tam giác $$MAB_1$$ cân tại $$M$$ và tam giác $$A'B_1C$$ cân tại $$A'$$. Do đó:

$$\widehat{AB_1M} + \widehat{A'B_1C} = \widehat{MAB_1} + \widehat{B_1CA'} = 90^\circ.$$

Suy ra $$\widehat{MB_1A'} = 90^\circ$$.

Chứng minh tương tự $$\widehat{MC_1A'} = 90^\circ$$. Như vậy bảy điểm $$A_1, B_1, C_1, B', C', N, P$$ cùng nhìn $$MA'$$ dưới một góc vuông. Vậy chín điểm $$A_1, B_1, C_1, A', B', C', M, N, P$$ cùng nằm trên một đường tròn đường kính $$MA'$$.

**Nhận xét.**

- Tương tự trên $$NB', PC'$$ là đường kính đường tròn Euler của tam giác $$ABC$$. Như vậy các đường thẳng $$A'M, B'N, C'P$$ đồng quy tại tâm đường tròn Euler của tam giác $$ABC$$.
- Chứng minh trên vẫn đúng khi $$\triangle ABC$$ tù. Khi $$\triangle ABC$$ vuông thì một số điểm trong $$9$$ điểm trùng nhau. Việc chứng minh dành cho bạn đọc.

### Tính chất 2

Tâm đường tròn Euler của tam giác là trung điểm của đoạn thẳng nối tâm đường tròn ngoại tiếp và trực tâm của tam giác đó.

**Chứng minh.** *(Hình 1)* Gọi $$J$$ và $$O$$ lần lượt là tâm đường tròn Euler và tâm đường tròn ngoại tiếp tam giác $$ABC$$. Dễ dàng chứng minh hai tam giác $$HAB$$ và $$OA'B'$$ đồng dạng (g.g). Từ đó:

$$\frac{OA'}{HA} = \frac{A'B'}{AB} = \frac{1}{2}$$

hay $$OA' = MH$$. Do đó tứ giác $$MOA'H$$ là hình bình hành mà $$J$$ là trung điểm của $$MA'$$ nên $$J$$ là trung điểm của $$OH$$.

**Nhận xét.**

- Theo tính chất 2, tâm đường tròn Euler của tam giác nằm trên đường thẳng Euler của tam giác đó.
- Bán kính đường tròn Euler của tam giác bằng một nửa bán kính đường tròn ngoại tiếp tam giác đó (do $$MA' = AO$$).

*Ta sử dụng các tính chất đường tròn Euler để giải một số bài toán.*

### Một số bài toán áp dụng

**Bài toán 1.** Cho tam giác $$ABC$$ vuông tại $$A$$. Gọi $$M$$ là trung điểm của $$BC$$. Lấy điểm $$D$$ trên đoạn thẳng $$BM$$. Đường thẳng qua $$D$$ vuông góc với $$BC$$ cắt đoạn thẳng $$AC$$ tại $$E$$. Gọi $$F$$ là giao điểm của tia $$BE$$ và đường tròn ngoại tiếp tam giác $$ADM$$ sao cho $$E$$ nằm giữa $$B$$ và $$F$$. Chứng minh rằng $$\widehat{DAE} = \widehat{FAE}$$.

**Lời giải.** *(Hình 2)*

<figure class="ttt-figure">
  <img src="/public/ttt/156/figures/tinh-chat-duong-tron-euler-fig2.svg" alt="Hình 2: Tam giác ABC vuông tại A, đường tròn ngoại tiếp tam giác ADM là đường tròn Euler của tam giác BNC">
  <figcaption>Hình 2: Minh họa Bài toán 1 với đường tròn Euler của tam giác \(BNC\).</figcaption>
</figure>

Gọi $$N$$ là giao điểm của $$DE$$ và $$AB$$. Ta có $$E$$ là trực tâm tam giác $$BCN$$ nên $$BE \perp NC$$. Đường tròn đi qua ba điểm $$A, D, M$$ chính là đường tròn Euler của tam giác $$BNC$$ mà $$BE$$ cắt đường tròn trên tại $$F$$ suy ra $$BF$$ là đường cao của tam giác $$BNC$$.

Các tứ giác $$BDEA, BDFN, AEFN$$ nội tiếp nên:

$$\widehat{DAE} = \widehat{DBE} = \widehat{FNE} = \widehat{FAE}.$$

Vậy $$\widehat{DAE} = \widehat{FAE}$$.

**Nhận xét.** Tương tự ta có $$DE$$ là phân giác của góc $$ADF$$. Vậy $$E$$ là tâm đường tròn nội tiếp, $$DB$$ và $$DC$$ lần lượt là tia phân giác ngoài góc $$D$$ của tam giác $$ADF$$. Từ đó $$B$$ và $$C$$ lần lượt là tâm đường tròn bàng tiếp góc $$F$$ và góc $$A$$ của tam giác $$ADF$$. Ta có tính chất: *"Đường tròn ngoại tiếp của một tam giác đi qua trung điểm của đoạn thẳng nối tâm hai đường tròn bàng tiếp của tam giác đó"*.

**Bài toán 2.** Cho tam giác $$ABC$$ có trực tâm $$H$$ và một đường thẳng $$d$$ nào đó qua tâm đường tròn Euler của tam giác sao cho $$A$$ và $$H$$ nằm về một phía so với $$d$$, $$B$$ và $$C$$ nằm về một phía so với $$d$$. Chứng minh tổng khoảng cách từ $$A$$ và $$H$$ tới $$d$$ bằng tổng khoảng cách từ $$B$$ và $$C$$ tới $$d$$.

**Lời giải.** *(Hình 3)*

<figure class="ttt-figure">
  <img src="/public/ttt/156/figures/tinh-chat-duong-tron-euler-fig3.svg" alt="Hình 3: Đường thẳng d đi qua tâm đường tròn Euler của tam giác ABC và các hình chiếu">
  <figcaption>Hình 3: Minh họa Bài toán 2 với các hình chiếu của \(A, B, C, H, A', M\) lên đường thẳng \(d\).</figcaption>
</figure>

Gọi $$A', M$$ lần lượt là trung điểm của $$BC, HA$$; gọi $$I, K, I_1, K_1, I_2, K_2$$ lần lượt là hình chiếu của $$A', M, B, C, H, A$$ trên $$d$$. Theo tính chất đường trung bình của hình thang ta có:

$$BI_1 + CK_1 = 2A'I, \qquad HI_2 + AK_2 = 2MK.$$

Để ý rằng vì $$d$$ đi qua tâm đường tròn Euler của tam giác $$ABC$$ cũng là trung điểm của $$MA'$$ nên $$MK = A'I$$. Từ đó $$BI_1 + CK_1 = HI_2 + AK_2$$.

**Bài toán 3.** Cho tam giác $$ABC$$ nhọn, có trực tâm $$H$$, nội tiếp đường tròn $$(O)$$. Vẽ đường kính $$AD$$. Gọi $$M$$ là trung điểm của $$BC$$; $$I, J, K$$ theo thứ tự là hình chiếu của $$D$$ trên $$BH, CH$$ và $$BC$$. Chứng minh bốn điểm $$I, M, K, J$$ cùng nằm trên một đường tròn.

**Lời giải.** *(Hình 4)*

<figure class="ttt-figure">
  <img src="/public/ttt/156/figures/tinh-chat-duong-tron-euler-fig4.svg" alt="Hình 4: Tam giác ABC nhọn nội tiếp (O), đường kính AD, các hình chiếu I, J, K">
  <figcaption>Hình 4: Minh họa Bài toán 3 với bốn điểm \(I, M, K, J\) cùng thuộc đường tròn đường kính \(RM\).</figcaption>
</figure>

Gọi $$P$$ là giao điểm của $$DJ$$ và $$BH$$, $$Q$$ là giao điểm của $$DI$$ và $$CH$$. Thấy rằng $$Q$$ là trực tâm của tam giác $$PHD$$. Mặt khác do tứ giác $$BHCD$$ là hình bình hành nên $$M$$ là trung điểm của $$HD$$. Gọi $$R$$ là trung điểm của $$PQ$$, khi đó theo tính chất đường tròn Euler của tam giác $$HPD$$, các điểm $$M, I, J$$ nằm trên đường tròn đường kính $$RM$$.

Lại có $$\triangle HCD \sim \triangle PDQ$$ (g.g), $$CM$$ và $$DR$$ là hai trung tuyến tương ứng của hai tam giác đồng dạng này nên $$\triangle PRD \sim \triangle HMC$$. Từ đó $$\widehat{RDP} = \widehat{MCH}$$. Vì tứ giác $$KJCD$$ nội tiếp nên $$\widehat{KDP} = \widehat{MCH}$$. Vậy $$\widehat{RDP} = \widehat{KDP}$$ hay $$R, K, D$$ thẳng hàng. Do đó $$\widehat{MKR} = 90^\circ$$ nên $$K$$ nằm trên đường tròn đường kính $$MR$$. Từ đó ta có điều phải chứng minh.

### Bài tập

**Bài 1.** Cho đường tròn $$(O)$$ ngoại tiếp tam giác $$ABC$$ và $$MN$$ là một đường kính thay đổi của đường tròn. Gọi $$M_1, M_2$$ lần lượt là hình chiếu của $$M$$ trên $$AB, AC$$; $$N_1, N_2$$ lần lượt là hình chiếu của $$N$$ lên $$AB, AC$$. Các đường thẳng $$M_1M_2$$ và $$N_1N_2$$ cắt nhau tại $$I$$. Chứng minh $$I$$ nằm trên một đường tròn cố định.

**Bài 2.** Cho tam giác $$ABC$$ có trực tâm $$H$$. Gọi $$I$$ là tâm đường tròn Euler của tam giác. Đường thẳng $$d$$ bất kì sao cho $$A, B, C, H$$ nằm về cùng một phía so với $$d$$. Chứng minh rằng tổng khoảng cách từ $$A, B, C, H$$ tới $$d$$ bằng $$4$$ lần khoảng cách từ $$I$$ tới $$d$$.
