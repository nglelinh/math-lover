---
layout: ttt_article
title: "Một số bài toán liên quan đến điểm Torricelli trong tam giác"
slug: "06-mot-so-bai-toan-lien-quan-den-diem-torricelli-trong-tam-giac"
section: "Giải toán thế nào?"
author: "PGS.TS. Lê Quốc Hán (Khoa Toán, Đại học Vinh, Nghệ An)"
issue: 187
month: 10
year: 2018
magazine_pages: "6–7"
lang: vi
permalink: /ttt/187/06-mot-so-bai-toan-lien-quan-den-diem-torricelli-trong-tam-giac/
---

**Điểm Torricelli trong tam giác:** *Cho tam giác $$ABC$$ có các góc nhỏ hơn $$120^\circ$$. Có duy nhất một điểm $$T$$ nằm trong tam giác $$ABC$$ thỏa mãn $$\widehat{ATB} = \widehat{ATC} = \widehat{BTC} = 120^\circ$$. Điểm $$T$$ đó gọi là điểm Torricelli của tam giác $$ABC$$. Trước tiên ta xét hai bài toán sau mà chỉ cần sử dụng kiến thức toán lớp 7 để chứng minh:*

**Bài toán 1.** Cho hai tam giác $$ABC$$ và $$ABD$$ có $$\widehat{ACB} + \widehat{ADB} = 180^\circ$$, $$BC = BD$$. Hai điểm $$C$$ và $$D$$ thuộc hai nửa mặt phẳng bờ $$AB$$. Chứng minh rằng $$AB$$ là tia phân giác của góc $$CAD$$.

**Lời giải.**

- Nếu $$\widehat{ACB} = \widehat{ADB} = 90^\circ$$ thì $$\triangle ABC = \triangle ABD$$ (cạnh huyền - cạnh góc vuông).

Suy ra $$\widehat{CAB} = \widehat{DAB}$$.

<figure class="ttt-figure"><img src="/public/ttt/187/figures/p06-fig1.svg" alt="Hình vẽ hai tam giác vuông ABC và ABD chung cạnh huyền AB với BC = BD"><figcaption>Trường hợp \(\widehat{ACB} = \widehat{ADB} = 90^\circ\).</figcaption></figure>

- Nếu $$\widehat{ACB} \neq \widehat{ADB}$$, không mất tổng quát giả sử $$\widehat{ACB} < \widehat{ADB}$$. Khi đó $$\widehat{ACB} < 90^\circ < \widehat{ADB}$$.

<figure class="ttt-figure"><img src="/public/ttt/187/figures/p06-fig2.svg" alt="Hình vẽ tứ giác ACBD với BH vuông góc AC và BK vuông góc AD"><figcaption>Trường hợp \(\widehat{ACB} < 90^\circ < \widehat{ADB}\): kẻ \(BH \perp AC\), \(BK \perp AD\).</figcaption></figure>

Kẻ $$BH \perp AC$$, $$BK \perp AD$$.

Vì $$\widehat{ACB} < 90^\circ < \widehat{ADB}$$ nên $$H$$ thuộc đoạn $$AC$$ và $$K$$ thuộc tia đối của tia $$DA$$.

Ta có $$\widehat{BDK} = 180^\circ - \widehat{ADB} = \widehat{BCH}$$.

Suy ra $$\triangle DBK = \triangle CBH$$ (cạnh huyền - góc nhọn).

Do đó $$BH = BK$$.

Suy ra $$\triangle ABH = \triangle ABK$$ (cạnh huyền - cạnh góc vuông).

Suy ra $$\widehat{HAB} = \widehat{KAB}$$.

**Bài toán 2.** Cho tam giác đều $$ABC$$. Gọi $$M$$ là điểm nằm trong tam giác. Gọi $$H, I, K$$ lần lượt là hình chiếu vuông góc của $$M$$ trên $$AB, BC, CA$$. Chứng minh rằng $$MH + MI + MK$$ không phụ thuộc vào vị trí của điểm $$M$$.

**Lời giải.** Gọi chiều cao của tam giác đều $$ABC$$ là $$h$$ và độ dài cạnh của tam giác $$ABC$$ là $$a$$.

<figure class="ttt-figure"><img src="/public/ttt/187/figures/p06-fig3.svg" alt="Tam giác đều ABC với điểm M bên trong và các đường vuông góc MH, MI, MK"><figcaption>Tam giác đều \(ABC\) và các hình chiếu \(H, I, K\) của \(M\) lên ba cạnh.</figcaption></figure>

Ta có

$$2S_{ABC} = 2S_{AMB} + 2S_{AMC} + 2S_{BMC} = MH \cdot AB + MK \cdot AC + MI \cdot BC = a(MH + MK + MI).$$

Mà $$2S_{ABC} = h \cdot a$$.

Suy ra $$MH + MK + MI = h$$.

*Sau đây là hai bài toán giải bằng cách vẽ thêm điểm Torricelli và sử dụng kết quả của bài toán 1 và bài toán 2 mà chỉ cần dùng kiến thức toán lớp 7 để giải quyết:*

**Bài toán 3.** Cho tam giác $$ABC$$ có ba góc nhọn. Vẽ ra phía ngoài tam giác $$ABC$$ các tam giác đều $$BCA_1$$, $$CAB_1$$, $$ABC_1$$. Chứng minh rằng các đường thẳng $$AA_1$$, $$BB_1$$, $$CC_1$$ đồng quy.

**Lời giải.**

*Cách 1. Chỉ dùng kiến thức lớp 7 để giải.*

Vì tam giác $$ABC$$ nhọn nên trong tam giác $$ABC$$ tồn tại điểm $$M$$ sao cho $$\widehat{AMB} = \widehat{AMC} = 120^\circ$$.

Ta có

$$\widehat{BMC} = 360^\circ - \widehat{AMC} - \widehat{AMB} = 360^\circ - 120^\circ - 120^\circ = 120^\circ.$$

<figure class="ttt-figure"><img src="/public/ttt/187/figures/p07-fig1.svg" alt="Tam giác ABC với ba tam giác đều dựng ra ngoài BCA1, CAB1, ABC1 và điểm đồng quy M"><figcaption>Minh họa Bài toán 3 (Cách 1): các đường thẳng \(AA_1, BB_1, CC_1\) đồng quy tại điểm \(M\).</figcaption></figure>

Các tam giác $$BMA_1$$ và $$CMA_1$$; $$AMC_1$$ và $$BMC_1$$; $$AMB_1$$ và $$CMB_1$$ thỏa mãn bài toán 1.

Do đó

$$\widehat{BMA_1} = \widehat{CMA_1} = \frac{1}{2} \cdot 120^\circ = 60^\circ.$$

Suy ra $$\widehat{BMA_1} + \widehat{AMB} = 60^\circ + 120^\circ = 180^\circ$$.

Vậy ba điểm $$A, M, A_1$$ thẳng hàng.

Tương tự $$B, M, B_1$$ thẳng hàng; $$C, M, C_1$$ thẳng hàng.

Suy ra điều phải chứng minh.

*Cách 2. Sử dụng kiến thức lớp 9 để giải.*

<figure class="ttt-figure"><img src="/public/ttt/187/figures/p07-fig2.svg" alt="Giao điểm M của hai đường tròn ngoại tiếp tam giác CAB1 và ABC1"><figcaption>Minh họa Bài toán 3 (Cách 2): điểm \(M\) là giao điểm hai đường tròn ngoại tiếp \(\triangle CAB_1\) và \(\triangle ABC_1\).</figcaption></figure>

Gọi $$M$$ là giao điểm đường tròn ngoại tiếp các tam giác $$CAB_1$$ và $$ABC_1$$.

Ta có các tứ giác $$CMAB_1$$, $$AMBC_1$$ nội tiếp.

Vì các cặp tam giác $$BCA_1$$, $$CAB_1$$, $$ABC_1$$ là tam giác đều nên $$\widehat{AB_1C} = \widehat{BA_1C} = \widehat{AC_1B} = 60^\circ$$.

Do đó

$$\begin{aligned}
\widehat{AMC} &= 180^\circ - \widehat{AB_1C} = 180^\circ - 60^\circ = 120^\circ. \\
\widehat{AMB} &= 180^\circ - \widehat{AC_1B} = 180^\circ - 60^\circ = 120^\circ.
\end{aligned}$$

Từ đó kết hợp với tam giác $$ABC$$ nhọn ta được điểm $$M$$ nằm trong tam giác $$ABC$$ và

$$\widehat{BMC} = 360^\circ - \widehat{AMC} - \widehat{AMB} = 360^\circ - 120^\circ - 120^\circ = 120^\circ.$$

Do đó $$\widehat{BMC} + \widehat{BA_1C} = 120^\circ + 60^\circ = 180^\circ$$.

Suy ra tứ giác $$BMCA_1$$ nội tiếp.

Do đó $$\widehat{BMA_1} = \widehat{BCA_1} = 60^\circ$$.

Từ đó $$\widehat{BMA_1} + \widehat{AMB} = 60^\circ + 120^\circ = 180^\circ$$.

Suy ra ba điểm $$A, M, A_1$$ thẳng hàng.

Vậy các đường thẳng $$AA_1$$, $$BB_1$$, $$CC_1$$ đồng quy.

**Bài toán 4.** Cho tam giác $$ABC$$ có ba góc nhỏ hơn $$120^\circ$$ và điểm $$M$$ nằm trong tam giác. Xác định vị trí của điểm $$M$$ sao cho $$MA + MB + MC$$ nhỏ nhất.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/187/figures/p07-fig3.svg" alt="Tam giác ABC với điểm Torricelli T, tam giác đều DEF ngoại tiếp và các hình chiếu H, I, K của M"><figcaption>Minh họa Bài toán 4: tam giác đều \(DEF\) dựng qua \(A, B, C\) vuông góc với \(TA, TB, TC\).</figcaption></figure>

Gọi $$T$$ là điểm Torricelli của tam giác $$ABC$$.

Qua $$A, B, C$$ lần lượt vẽ các đường thẳng vuông góc với $$TA, TB, TC$$, các đường thẳng đó cắt nhau tại $$D, E, F$$. Ta có $$\triangle DEF$$ là tam giác đều có chiều cao là $$h$$.

Gọi $$H, I, K$$ lần lượt là hình chiếu vuông góc của $$M$$ trên $$EF, FD, DE$$.

Theo bài toán 2 thì

$$MA + MB + MC \ge MH + MI + MK = h = TA + TB + TC.$$

Vậy $$MA + MB + MC$$ nhỏ nhất khi $$M$$ trùng với $$T$$.
