---
layout: ttt_article
title: "Ba bài toán hay về chứng minh tam giác đều"
slug: "ba-bai-toan-hay-ve-chung-minh-tam-giac-deu"
issue: "202"
month: 12
year: 2019
order: 10
pages: "2–3"
magazine_pages: "2–3"
section: "Giải toán thế nào?"
author: "PGS. TS. Lê Quốc Hán (Khoa Toán, Đại học Vinh), Nguyễn Thanh Tùng (Trường THCS Đức Long, Đức Thọ, Hà Tĩnh)"
lang: vi
permalink: /ttt/202/ba-bai-toan-hay-ve-chung-minh-tam-giac-deu/
---

*Bài viết này chúng tôi xin giới thiệu ba bài toán hay về chứng minh tam giác đều.*

**Bài toán 1.** Cho hai đường thẳng $$xy, zt$$ cắt nhau tại $$O$$ sao cho $$\widehat{xOz} = 60^\circ$$. Trên các tia $$Ox, Oz, Oy, Ot$$ thứ tự lấy các điểm $$A, B, C, D$$ sao cho $$OA = OB, OC = OD$$. Gọi $$M, N, P$$ lần lượt là trung điểm của $$OA, OD, BC$$. Chứng minh rằng $$\triangle MNP$$ là tam giác đều.

**Lời giải.** *(Hình 1)*

<figure class="ttt-figure">
  <img src="/public/ttt/202/figures/ba-bai-toan-hay-ve-chung-minh-tam-giac-deu-fig1.svg" alt="Hình 1: Hai đường thẳng xy, zt cắt nhau tại O với góc 60 độ và tam giác đều MNP">
  <figcaption>Hình 1</figcaption>
</figure>

Ta chứng minh được hai tam giác $$AOB$$ và $$COD$$ là các tam giác đều.

Suy ra $$BM \perp OA$$; $$CN \perp OD$$.

Trong tam giác vuông $$BMC$$ có đường trung tuyến $$MP$$ nên

$$MP = \frac{1}{2}BC. \qquad (1)$$

Tương tự

$$NP = \frac{1}{2}BC. \qquad (2)$$

Mặt khác, $$MN$$ là đường trung bình tam giác $$AOD$$ nên

$$MN = \frac{AD}{2}. \qquad (3)$$

Xét hai tam giác $$AOD$$ và $$BOC$$ có $$OA = OB$$, $$OD = OC$$; $$\widehat{AOD} = \widehat{BOC}$$.

Suy ra $$\triangle AOD = \triangle BOC$$ (c.g.c).

Do đó $$AD = BC$$. $$(4)$$

Từ $$(1)$$, $$(2)$$, $$(3)$$ và $$(4)$$ suy ra $$PM = PN = MN$$.

Vậy $$\triangle MNP$$ là tam giác đều.

**Bài toán 2.** Trên đoạn thẳng $$AB$$ lấy điểm $$M$$ khác $$A, B$$. Dựng các tam giác đều $$AMC, BMD$$ ở về cùng một nửa mặt phẳng với bờ là đường thẳng $$AB$$. Gọi $$N, P$$ lần lượt là trung điểm của các đoạn thẳng $$AD, BC$$. Chứng minh rằng $$\triangle MNP$$ là tam giác đều.

**Lời giải.** *(Hình 2)*

<figure class="ttt-figure">
  <img src="/public/ttt/202/figures/ba-bai-toan-hay-ve-chung-minh-tam-giac-deu-fig2.svg" alt="Hình 2: Hai tam giác đều AMC, BMD dựng về cùng một phía đoạn thẳng AB và tam giác đều MNP">
  <figcaption>Hình 2</figcaption>
</figure>

Xét hai tam giác $$AMD$$ và $$CMB$$ có

$$AM = CM, \quad \widehat{AMD} = \widehat{CMB} \; (= 120^\circ), \quad MD = MB.$$

Suy ra $$\triangle AMD = \triangle CMB$$ (c.g.c).

Do đó $$AD = CB \Rightarrow AN = CP$$.

Ta lại có $$MN$$ và $$MP$$ lần lượt là đường trung tuyến của các tam giác $$AMD$$ và $$CMB$$ nên $$MN = MP$$.

Xét hai tam giác $$AMN$$ và $$CMP$$ có

$$AM = CM, \quad MN = MP, \quad AN = CP.$$

Suy ra $$\triangle AMN = \triangle CMP$$ (c.c.c).

Từ đó suy ra $$\widehat{AMN} = \widehat{CMP}$$.

Do đó $$\widehat{NMP} = \widehat{AMC} = 60^\circ$$.

Vậy $$\triangle MNP$$ là tam giác đều.

**Bài toán 3.** Cho tam giác $$ABC$$ có các góc nhỏ hơn $$120^\circ$$. Dựng ra ngoài tam giác $$ABC$$ các tam giác đều $$BCA_1, CAB_1, ABC_1$$ và gọi $$I, J, K$$ tương ứng là trực tâm của các tam giác đều đó. Chứng minh rằng $$\triangle IJK$$ là tam giác đều.

**Lời giải.** Trước hết ta nhận xét rằng $$AA_1, BB_1, CC_1$$ đồng quy tại điểm $$M$$ trong tam giác $$ABC$$ *(Hình 3a)* và ta có $$\widehat{AMB} = \widehat{BMC} = \widehat{AMC} = 120^\circ$$ (Xem TTT2 số 187, trang 7). Điểm $$M$$ này được gọi là *điểm Torixenli* của tam giác $$ABC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/202/figures/ba-bai-toan-hay-ve-chung-minh-tam-giac-deu-fig3.svg" alt="Hình 3a: Tam giác ABC với các tam giác đều dựng ra ngoài và điểm Torixenli M">
  <figcaption>Hình 3a</figcaption>
</figure>

Trên tia $$KM$$ lấy điểm $$M'$$ sao cho $$KM' = KA = KB$$.

Gọi $$Kx$$ là tia đối của tia $$KM$$ *(Hình 3b)*.

Khi đó hai tam giác $$AKM', BKM'$$ cân tại $$K$$ nên $$\widehat{AKx} = 2\widehat{AM'K}$$, $$\widehat{BKx} = 2\widehat{BM'K}$$.

Do đó

$$\widehat{AM'B} = \frac{1}{2}(\widehat{AKx} + \widehat{BKx}) = \frac{1}{2} \cdot 240^\circ = 120^\circ = \widehat{AMB}.$$

<figure class="ttt-figure">
  <img src="/public/ttt/202/figures/ba-bai-toan-hay-ve-chung-minh-tam-giac-deu-fig4.svg" alt="Hình 3b: Chứng minh tam giác IJK đều qua điểm Torixenli M">
  <figcaption>Hình 3b</figcaption>
</figure>

Kết hợp với $$M, M'$$ đều thuộc tia $$KM$$ nên $$M \equiv M'$$.

Từ đó suy ra $$KM = KA$$.

Tương tự ta có $$JA = JM$$ nên $$KJ$$ là đường trung trực của $$AM$$.

Do đó $$KJ \perp AM$$.

Tương tự ta có $$KI \perp BM$$.

Mà $$\widehat{AMB} = 120^\circ$$ nên suy ra $$\widehat{IKJ} = 60^\circ$$.

Tương tự ta có $$\widehat{KIJ} = 60^\circ$$.

Suy ra $$\triangle IJK$$ là tam giác đều.

## Bài tập vận dụng

**Bài 1.** Cho tam giác $$ABC$$ có $$\widehat{BAC} \neq 60^\circ$$. Dựng ra phía ngoài tam giác $$ABC$$ các tam giác đều $$ABD, ACE$$. Dựng hình bình hành $$DAEF$$. Chứng minh rằng $$\triangle FBC$$ là tam giác đều.

**Bài 2.** Cho hình vuông $$ABCD$$ và điểm $$M$$ nằm trong hình vuông sao cho $$\widehat{MAB} = \widehat{MBA} = 15^\circ$$. Chứng minh rằng $$\triangle MCD$$ là tam giác đều.
