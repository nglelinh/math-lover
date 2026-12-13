---
layout: ttt_article
title: "Chứng minh định lí Pythagoras bằng nhiều cách"
slug: chung-minh-dinh-li-pythagoras-bang-nhieu-cach
section: "Dành cho các nhà toán học nhỏ"
author: "Hà Văn Nhân (GV. THCS Hoằng Xuân, Hoằng Hóa, Thanh Hóa)"
issue: "188-189"
month: 11
year: 2018
order: 460
pages: "46-49"
magazine_pages: "46-49"
lang: vi
permalink: /ttt/188-189/chung-minh-dinh-li-pythagoras-bang-nhieu-cach/
---

*Định lí Pythagoras có nhiều ứng dụng khi giải các bài toán hình học. Nhiều bạn yêu toán đã tìm nhiều cách chứng minh định lí này. Việc chứng minh một bài toán hay một định lí theo nhiều cách giúp các bạn học sinh có thói quen nghiên cứu sâu các bài toán, từ đó rút ra những bài học bổ ích. Sau đây chúng tôi xin giới thiệu một số cách chứng minh định lí nổi tiếng này.*

**Định lí Pythagoras.** *Trong một tam giác vuông tổng bình phương hai cạnh góc vuông bằng bình phương cạnh huyền.*

**Chứng minh.** Xét tam giác $$ABC$$ vuông tại $$A$$ có $$BC = a, AB = c, AC = b$$. Ta sẽ chứng minh $$a^2 = b^2 + c^2$$.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/chung-minh-dinh-li-pythagoras-bang-nhieu-cach-fig1.svg" alt="Tam giác vuông ABC vuông tại A với cạnh huyền a và hai cạnh góc vuông b, c">
  <figcaption>Tam giác \(ABC\) vuông tại \(A\) với \(BC = a, AC = b, AB = c\).</figcaption>
</figure>

## Cách 1

Ta xếp bốn hình tam giác vuông bằng nhau vào trong hình vuông có cạnh dài là $$b + c$$ theo hai cách như sau:

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/chung-minh-dinh-li-pythagoras-bang-nhieu-cach-fig2.svg" alt="Hai cách xếp bốn tam giác vuông vào hình vuông cạnh b + c tạo thành hình vuông diện tích a bình phương và hai hình vuông diện tích b bình phương, c bình phương">
  <figcaption>Hai cách xếp bốn tam giác vuông bằng nhau vào hình vuông cạnh \(b + c\) (Hình 1 và Hình 2).</figcaption>
</figure>

Từ hình vẽ trên ta thấy ở Hình 1 thì hình vuông nhỏ có cạnh là $$a$$ và có diện tích là $$a^2$$, ở Hình 2 thì hai hình vuông nhỏ có cạnh là $$b$$ và $$c$$ nên có diện tích lần lượt là $$b^2$$ và $$c^2$$.

Suy ra $$a^2 = b^2 + c^2$$.

## Cách 2

Ta xếp bốn hình tam giác vuông bằng nhau để được hình vuông $$CBED$$ có độ dài cạnh là $$a$$ như hình vẽ. Khi đó tứ giác $$ANPM$$ là hình vuông có độ dài cạnh là $$\lvert c - b \rvert$$ (nếu $$b = c$$ thì bốn điểm $$A, N, P, M$$ trùng nhau).

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/chung-minh-dinh-li-pythagoras-bang-nhieu-cach-fig3.svg" alt="Hình vuông CBED cạnh a chứa bốn tam giác vuông và hình vuông nhỏ ANPM cạnh trị tuyệt đối c trừ b">
  <figcaption>Cách 2: Hình vuông \(CBED\) cạnh \(a\) và hình vuông bên trong \(ANPM\).</figcaption>
</figure>

Ta có $$S_{CBED} = S_{ANPM} + 4 S_{ABC}$$

$$
\Rightarrow a^2 = (c - b)^2 + 4 \cdot \frac{bc}{2}
$$

$$
\Rightarrow a^2 = c^2 - 2bc + b^2 + 2bc
$$

$$
\Rightarrow a^2 = b^2 + c^2.
$$

## Cách 3

Ta xếp bốn hình tam giác vuông bằng nhau để được hình vuông $$AFED$$ có độ dài cạnh là $$b + c$$ như hình vẽ. Khi đó dễ dàng chứng minh tứ giác $$BQPC$$ là hình vuông có độ dài cạnh là $$a$$.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/chung-minh-dinh-li-pythagoras-bang-nhieu-cach-fig4.svg" alt="Hình vuông AFED cạnh b + c chứa hình vuông BQPC cạnh a">
  <figcaption>Cách 3: Hình vuông \(AFED\) cạnh \(b + c\) và hình vuông \(BQPC\) cạnh \(a\).</figcaption>
</figure>

Ta có $$S_{AFED} = S_{BQPC} + 4 S_{ABC}$$

$$
\Rightarrow (b + c)^2 = a^2 + 4 \cdot \frac{bc}{2}
$$

$$
\Rightarrow b^2 + 2bc + c^2 = a^2 + 2bc
$$

$$
\Rightarrow b^2 + c^2 = a^2.
$$

## Cách 4

Ta xếp hai hình tam giác vuông bằng nhau như hình vẽ sao cho $$A, C, D$$ thẳng hàng. Dễ dàng chứng minh $$\triangle CBE$$ là tam giác vuông cân tại $$C$$ và tứ giác $$ABED$$ là hình thang vuông.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/chung-minh-dinh-li-pythagoras-bang-nhieu-cach-fig5.svg" alt="Hình thang vuông ABED gồm hai tam giác vuông ABC, CDE và tam giác vuông cân BCE">
  <figcaption>Cách 4: Hình thang vuông \(ABED\) ghép từ hai tam giác vuông bằng nhau.</figcaption>
</figure>

Ta có $$S_{ABED} = S_{ABC} + S_{CDE} + S_{BCE}$$

$$
\Rightarrow \frac{(b + c)(b + c)}{2} = \frac{bc}{2} + \frac{bc}{2} + \frac{a^2}{2}
$$

$$
\Rightarrow (b + c)^2 = 2bc + a^2
$$

$$
\Rightarrow b^2 + 2bc + c^2 = a^2 + 2bc
$$

$$
\Rightarrow b^2 + c^2 = a^2.
$$

## Cách 5

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/chung-minh-dinh-li-pythagoras-bang-nhieu-cach-fig6.svg" alt="Tam giác vuông ABC với đường cao AH vuông góc với cạnh huyền BC">
  <figcaption>Cách 5: Kẻ đường cao \(AH \perp BC\).</figcaption>
</figure>

Kẻ $$AH$$ vuông góc với $$BC$$. Ta có các tam giác vuông $$ABC, HAC, HBA$$ đồng dạng.

Suy ra $$AB^2 = BC \cdot BH$$ và $$AC^2 = BC \cdot HC$$

$$
\Rightarrow AB^2 + AC^2 = BC(BH + HC) = BC^2 \Rightarrow b^2 + c^2 = a^2.
$$

## Cách 6

Qua $$B$$ dựng đường thẳng vuông góc với $$BC$$ cắt $$AC$$ ở $$C'$$. Dựng các hình bình hành $$ABCB'$$ và $$BC'CA'$$.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/chung-minh-dinh-li-pythagoras-bang-nhieu-cach-fig7.svg" alt="Hai hình bình hành ABCB' và BC'CA' dựng trên tam giác vuông ABC">
  <figcaption>Cách 6: Hai hình bình hành \(ABCB'\) và \(BC'CA'\).</figcaption>
</figure>

Ta có $$\triangle ABC = \triangle CB'A$$. Do đó $$S_{CB'A} + S_{ABC'} = S_{ABC} + S_{ABC'} = S_{BCC'} = S_{BCA'}$$

$$
\Rightarrow AB \cdot AC + AB \cdot AC' = BC \cdot CA'. \quad (1)
$$

Ta có $$AC' \cdot AC = AB^2$$ nên

$$
AC' = \frac{AB^2}{AC}. \quad (2)
$$

Vì $$\triangle CA'B \sim \triangle ABC$$ nên $$CA' \cdot CA = BA \cdot BC$$

$$
\Rightarrow CA' = \frac{BA \cdot BC}{CA}. \quad (3)
$$

Thay (2) và (3) vào (1) ta được:

$$
AB \cdot AC + AB \cdot \frac{AB^2}{AC} = BC \cdot \frac{BA \cdot BC}{CA}
$$

$$
\Rightarrow AC + \frac{AB^2}{AC} = \frac{BC^2}{CA} \Rightarrow AC^2 + AB^2 = BC^2 \Rightarrow b^2 + c^2 = a^2.
$$

## Cách 7

Kẻ đường thẳng qua $$B$$ vuông góc với $$BC$$ cắt $$AC$$ ở $$D$$.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/chung-minh-dinh-li-pythagoras-bang-nhieu-cach-fig8.svg" alt="Tam giác vuông DBC với đường cao BA">
  <figcaption>Cách 7: Kẻ \(BD \perp BC\) cắt đường thẳng \(AC\) tại \(D\).</figcaption>
</figure>

Ta có $$2S_{ABD} + 2S_{ABC} = 2S_{BCD}$$

$$
\Rightarrow AB \cdot AD + AB \cdot AC = BD \cdot BC. \quad (1)
$$

Vì $$AB^2 = AD \cdot AC$$ nên $$AD = \frac{AB^2}{AC}$$.

Vì $$AB \cdot DC = 2S_{BCD} = BD \cdot BC$$ nên

$$
BD = \frac{AB \cdot DC}{BC}. \quad (2)
$$

Thay (2) vào (1) ta được:

$$
AB \cdot \frac{AB^2}{AC} + AB \cdot AC = BC \cdot \frac{AB \cdot DC}{BC}
$$

$$
\frac{AB^2}{AC} + AC = DC \Leftrightarrow AB^2 + AC^2 = DC \cdot AC = BC^2 \Rightarrow b^2 + c^2 = a^2.
$$

## Cách 8

Trên tia $$CB$$ lấy điểm $$D$$ và trên tia đối của tia $$CB$$ lấy điểm $$E$$ sao cho $$CD = CE = CA = b$$.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/chung-minh-dinh-li-pythagoras-bang-nhieu-cach-fig9.svg" alt="Tam giác ABC với hai điểm D, E trên đường thẳng BC sao cho CD = CE = CA = b">
  <figcaption>Cách 8: Lấy \(D, E\) trên đường thẳng \(BC\) sao cho \(CD = CE = CA = b\).</figcaption>
</figure>

Xét $$\triangle ADE$$ có đường trung tuyến $$AC$$ bằng nửa cạnh đối diện nên $$\triangle ADE$$ vuông tại $$A$$.

Do đó $$\triangle BAD \sim \triangle BEA$$ (g.g)

$$
\Rightarrow \frac{BA}{BE} = \frac{BD}{BA} \Rightarrow \frac{c}{a + b} = \frac{a - b}{c} \Rightarrow c^2 = (a + b)(a - b) = a^2 - b^2 \Rightarrow c^2 + b^2 = a^2.
$$

## Cách 9

Trên tia $$CA$$ lấy điểm $$F$$ sao cho $$CF = CB$$.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/chung-minh-dinh-li-pythagoras-bang-nhieu-cach-fig10.svg" alt="Tam giác cân CBF với CF = CB, A trên CF, D và E là trung điểm BF và AF">
  <figcaption>Cách 9: Lấy \(F\) trên tia \(CA\) sao cho \(CF = CB\), gọi \(D, E\) là trung điểm \(BF, AF\).</figcaption>
</figure>

Gọi $$D, E$$ thứ tự là trung điểm của $$BF, AF$$. Ta có $$CD \perp BF, DE \perp AF$$. Suy ra $$\triangle BFA \sim \triangle CDE$$ (g.g)

$$
\Rightarrow \frac{AB}{EC} = \frac{AF}{ED} \Rightarrow AB \cdot DE = CE \cdot AF. \quad (1)
$$

Ta có $$AF = CF - AC = CB - CA$$ (2),

$$
CE = CA + AE = AC + \frac{AF}{2} = AC + \frac{CB - CA}{2} = \frac{AC + BC}{2}, \quad (3)
$$

$$
DE = \frac{AB}{2} \quad \text{(đường trung bình của tam giác)}. \quad (4)
$$

Thay (2), (3), (4) vào (1) ta được:

$$
\frac{AB \cdot AB}{2} = \frac{AC + BC}{2} \cdot (BC - AC) \Leftrightarrow AB^2 = BC^2 - AC^2 \Leftrightarrow AB^2 + AC^2 = BC^2 \Leftrightarrow b^2 + c^2 = a^2.
$$

## Cách 10

Kẻ đường thẳng qua $$C$$ vuông góc với $$BC$$ cắt đường thẳng $$AB$$ tại $$F$$. Trên tia đối của tia $$CF$$ lấy điểm $$D$$ sao cho $$DF = a$$, vẽ $$DE \perp BF$$.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/chung-minh-dinh-li-pythagoras-bang-nhieu-cach-fig11.svg" alt="Hình vẽ cách 10 với CF vuông góc BC, DF = a và DE vuông góc BF">
  <figcaption>Cách 10: Dựng \(CF \perp BC\), lấy \(DF = a\) và kẻ \(DE \perp BF\).</figcaption>
</figure>

Ta có $$\triangle DEF = \triangle BAC$$ (cạnh huyền – góc nhọn) $$\Rightarrow DE = BA = c, EF = AC = b$$.

Ta lại có $$\triangle CAF \sim \triangle DEF$$ (g.g) nên:

$$
\frac{CA}{DE} = \frac{AF}{EF} \Rightarrow AF = \frac{CA \cdot EF}{DE} = \frac{b \cdot b}{c} = \frac{b^2}{c}
$$

$$
\Rightarrow BF = BA + AF = c + \frac{b^2}{c}.
$$

Ta lại có $$\frac{BC \cdot DF}{2} = S_{BDF} = \frac{DE \cdot BF}{2}$$. Suy ra:

$$
a \cdot a = c\left(c + \frac{b^2}{c}\right) \Rightarrow a^2 = b^2 + c^2.
$$

## Cách 11

Vẽ đường tròn $$(B; a)$$. Gọi $$DE$$ là đường kính của đường tròn đi qua $$A$$.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/chung-minh-dinh-li-pythagoras-bang-nhieu-cach-fig12.svg" alt="Đường tròn tâm B bán kính a với đường kính DE đi qua A và điểm C trên đường tròn">
  <figcaption>Cách 11: Đường tròn \((B; a)\) có đường kính \(DE\) đi qua \(A\).</figcaption>
</figure>

Ta có $$AE = a - c$$; $$BD = BC = a$$; $$AD = a + c$$. Vì $$\triangle CDE$$ vuông ở $$C$$ nên $$AC^2 = AD \cdot AE$$

$$
\Rightarrow b^2 = (a + c)(a - c) \Rightarrow b^2 = a^2 - c^2 \Rightarrow b^2 + c^2 = a^2.
$$

## Cách 12

Vẽ đường tròn $$(C; b)$$ cắt đường thẳng $$BC$$ ở $$D, E$$. Vẽ đường tròn $$(B; c)$$ cắt đường thẳng $$BC$$ ở $$G, F$$.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/chung-minh-dinh-li-pythagoras-bang-nhieu-cach-fig13.svg" alt="Hai đường tròn (B; c) và (C; b) cắt nhau tại A và cắt đường thẳng BC tại G, D, F, E">
  <figcaption>Cách 12: Hai đường tròn \((B; c)\) và \((C; b)\) cắt đường thẳng \(BC\) tại \(G, D, F, E\).</figcaption>
</figure>

Ta có $$BA$$ là tiếp tuyến của đường tròn $$(C; b)$$. Suy ra $$\triangle BAD \sim \triangle BEA$$ (g.g)

$$
\Rightarrow BA^2 = BD \cdot BE \Rightarrow c^2 = (a - b)(a + b) = a^2 - b^2 \Rightarrow c^2 + b^2 = a^2.
$$

## Cách 13

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/chung-minh-dinh-li-pythagoras-bang-nhieu-cach-fig14.svg" alt="Đường tròn nội tiếp (I; r) của tam giác vuông ABC tiếp xúc với các cạnh tại D, E, F">
  <figcaption>Cách 13: Đường tròn nội tiếp \((I; r)\) của tam giác vuông \(ABC\).</figcaption>
</figure>

Gọi $$(I; r)$$ là đường tròn nội tiếp tam giác $$ABC$$ tiếp xúc với các cạnh $$AB, BC, CA$$ lần lượt tại $$D, E, F$$.

Dễ dàng chứng minh tứ giác $$ADIF$$ là hình vuông. Suy ra $$AD = AF = r$$.

Theo tính chất tiếp tuyến cắt nhau ta có: $$BD = BE = c - r$$; $$CE = CF = b - r$$.

Suy ra $$BC = a = c - r + b - r = c + b - 2r \Rightarrow 2r = b + c - a \Rightarrow r = p - a$$ (với $$p$$ là nửa chu vi tam giác $$ABC$$).

Do đó $$S_{ABC} = p \cdot r = p(p - a)$$. Mặt khác $$S_{ABC} = \frac{bc}{2}$$. Suy ra:

$$
p(p - a) = \frac{bc}{2} \Rightarrow \frac{a + b + c}{2} \cdot \frac{b + c - a}{2} = \frac{bc}{2} \Rightarrow (b + c)^2 - a^2 = 2bc \Rightarrow b^2 + c^2 = a^2.
$$

## Cách 14

Không mất tổng quát, giả sử $$c \ge b$$. Vẽ đường tròn $$(A; b)$$ cắt đường thẳng $$AB$$ tại $$D$$ và $$H$$, cắt cạnh $$BC$$ tại $$E$$.

<figure class="ttt-figure">
  <img src="/public/ttt/188-189/figures/chung-minh-dinh-li-pythagoras-bang-nhieu-cach-fig15.svg" alt="Đường tròn (A; b) cắt đường thẳng AB tại D, H và cắt cạnh BC tại E với đường cao AL vuông góc EC">
  <figcaption>Cách 14: Đường tròn \((A; b)\) cắt \(AB\) tại \(D, H\), cắt \(BC\) tại \(E\), kẻ \(AL \perp EC\).</figcaption>
</figure>

Kẻ $$AL \perp EC$$ ($$L \in BC$$). Ta có $$\triangle BEH \sim \triangle BDC$$ (g.g) nên $$BD \cdot BH = BE \cdot BC$$

$$
\Rightarrow (c - b)(c + b) = a(a - 2CL). \quad (1)
$$

Mà $$AC^2 = CL \cdot CB$$ nên

$$
CL = \frac{AC^2}{BC} = \frac{b^2}{a}. \quad (2)
$$

Thay (2) vào (1) ta được:

$$
c^2 - b^2 = a\left(a - 2 \cdot \frac{b^2}{a}\right) = a^2 - 2b^2 \Rightarrow b^2 + c^2 = a^2.
$$

*Các bạn hãy tìm thêm các cách chứng minh định lí này nhé.*
