---
layout: ttt_article
title: "Một số bất đẳng thức trong tam giác và tứ giác"
slug: "23-mot-so-bat-dang-thuc-trong-tam-giac-va-tu-giac"
section: "Chuyên đề"
author: "TS. Nguyễn Văn Ngọc (GV. Đại học Thăng Long)"
issue: "164-165"
month: 11
year: 2016
magazine_pages: "23–25"
lang: vi
permalink: /ttt/164-165/23-mot-so-bat-dang-thuc-trong-tam-giac-va-tu-giac/
---

*Có nhiều bài toán bất đẳng thức hình học mà khi giải chỉ cần sử dụng kiến thức về bất đẳng thức các cạnh trong tam giác. Sau đây chúng ta sẽ xét một số bài toán hình học ở lớp 7 và lớp 8 như thế.*

- **Bất đẳng thức về các cạnh trong tam giác:** Trong một tam giác có độ dài ba cạnh là $$a, b, c$$ thì $$\lvert b - c\rvert < a < b + c$$.

**Bài toán 1.** Gọi $$M$$ là điểm nằm bên trong tam giác $$ABC$$. Chứng minh rằng $$MB + MC < AB + AC$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/164-165/figures/23-mot-so-bat-dang-thuc-trong-tam-giac-va-tu-giac-fig1.svg" alt="Tam giác ABC với điểm M bên trong và N là giao điểm của BM và AC"><figcaption>Minh họa Bài toán 1: điểm \(N\) là giao điểm của \(BM\) và \(AC\).</figcaption></figure>

Gọi $$N$$ là giao điểm của $$BM$$ và $$AC$$.

Áp dụng bất đẳng thức tam giác ta có

$$BM + MC < BM + MN + NC = BN + NC < AB + AN + NC = AB + AC.$$

**Bài toán 2.** Gọi $$O$$ là điểm nằm trong tam giác $$ABC$$ có nửa chu vi là $$p$$. Chứng minh rằng $$p < OA + OB + OC < 2p$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/164-165/figures/23-mot-so-bat-dang-thuc-trong-tam-giac-va-tu-giac-fig2.svg" alt="Tam giác ABC với điểm O nằm bên trong và các đoạn OA, OB, OC"><figcaption>Minh họa Bài toán 2: điểm \(O\) nằm trong tam giác \(ABC\).</figcaption></figure>

Theo bất đẳng thức tam giác ta có

$$AB < OA + OB; \quad BC < OB + OC; \quad CA < OC + OA.$$

Cộng theo vế các bất đẳng thức trên ta có

$$AB + BC + CA < 2(OA + OB + OC). \quad (1)$$

Áp dụng bài toán 1 ta có

$$OB + OC < AB + AC; \quad OC + OA < BC + BA; \quad OA + OB < CA + CB.$$

Cộng theo vế của các bất đẳng thức trên và rút gọn ta có

$$OA + OB + OC < AB + BC + CA. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra đpcm.

**Bài toán 3.** Cho hai tam giác $$ABC$$ và $$A'B'C'$$ có $$AB = A'B'$$ và $$AC = A'C'$$. Khi đó $$\widehat{BAC} < \widehat{B'A'C'} \Leftrightarrow BC < B'C'$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/164-165/figures/23-mot-so-bat-dang-thuc-trong-tam-giac-va-tu-giac-fig3.svg" alt="Hai tam giác ABC và A'B'C' với điểm D thỏa mãn AD = AB và phân giác AH cắt CD tại H"><figcaption>Minh họa Bài toán 3: dựng \(D\) sao cho \(\widehat{DAC} = \widehat{B'A'C'}\) và \(AD = AB\).</figcaption></figure>

- Nếu $$\widehat{BAC} < \widehat{B'A'C'}$$ ta phải chứng minh $$BC < B'C'$$.

Trên nửa mặt phẳng bờ $$AC$$ chứa điểm $$B$$ lấy điểm $$D$$ sao cho $$\widehat{DAC} = \widehat{B'A'C'}$$ và $$AD = AB = A'B'$$.

Dễ dàng chứng minh $$\triangle ADC = \triangle A'B'C'$$ (c.g.c). Suy ra $$CD = B'C'$$.

Đường phân giác của $$\widehat{DAB}$$ cắt cạnh $$CD$$ tại $$H$$. Ta chứng minh được $$\triangle DAH = \triangle BAH$$ (c.g.c). Suy ra $$DH = BH$$.

Từ đó $$BC < BH + HC = DH + HC = CD = B'C'$$.

- Nếu $$BC < B'C'$$ ta phải chứng minh $$\widehat{BAC} < \widehat{B'A'C'}$$.
  - Nếu $$\widehat{BAC} = \widehat{B'A'C'}$$ thì $$\triangle ABC = \triangle A'B'C'$$ nên $$BC = B'C'$$ (mâu thuẫn với $$BC < B'C'$$).
  - Nếu $$\widehat{BAC} > \widehat{B'A'C'}$$ thì theo chứng minh trên ta có $$BC > B'C'$$ (mâu thuẫn với $$BC < B'C'$$).

Vậy $$\widehat{BAC} < \widehat{B'A'C'}$$. Bài toán được chứng minh.

**Bài toán 4.** Cho tứ giác lồi $$ABCD$$. Chứng minh rằng $$AB + BC + CD + DA < 2(AC + BD)$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/164-165/figures/23-mot-so-bat-dang-thuc-trong-tam-giac-va-tu-giac-fig4.svg" alt="Tứ giác lồi ABCD có hai đường chéo AC và BD cắt nhau tại O"><figcaption>Minh họa Bài toán 4: giao điểm \(O\) của hai đường chéo \(AC\) và \(BD\).</figcaption></figure>

Gọi $$O$$ là giao điểm của $$AC$$ và $$BD$$. Theo bất đẳng thức tam giác ta có

$$AB < OA + OB; \quad BC < OB + OC; \quad CD < OC + OD; \quad DA < OD + OA.$$

Cộng theo vế các bất đẳng thức trên ta được

$$AB + BC + CD + DA < 2(OA + OB + OC + OD) = 2(AC + BD).$$

**Bài toán 5.** Cho tứ giác lồi $$ABCD$$. Gọi $$M, N$$ là các điểm nằm trong tứ giác đó sao cho $$DMNC$$ là tứ giác lồi. Chứng minh rằng

$$DM + MN + NC < DA + AB + BC.$$

**Lời giải.**

- **TH1.** Đường thẳng $$MN$$ cắt cạnh $$AD$$ tại $$P$$ và cắt cạnh $$BC$$ tại $$Q$$.

Theo bất đẳng thức tam giác ta có

$$\begin{aligned}
DM + MN + NC &< (DP + PM) + MN + (NQ + QC) \\
&= DP + (PM + MN + NQ) + QC = DP + PQ + QC \\
&< DP + (PB + BQ) + QC = DP + PB + BQ + QC \\
&< DP + PA + AB + BC = DA + AB + BC.
\end{aligned}$$

<figure class="ttt-figure"><img src="/public/ttt/164-165/figures/23-mot-so-bat-dang-thuc-trong-tam-giac-va-tu-giac-fig5.svg" alt="Tứ giác ABCD với đường thẳng MN cắt cạnh AD tại P và cạnh BC tại Q"><figcaption>Trường hợp 1 (Bài toán 5): đường thẳng \(MN\) cắt \(AD\) tại \(P\) và \(BC\) tại \(Q\).</figcaption></figure>

- **TH2.** Đường thẳng $$MN$$ cắt cạnh $$AD$$ tại $$P$$ và cắt cạnh $$AB$$ tại $$Q$$.

<figure class="ttt-figure"><img src="/public/ttt/164-165/figures/23-mot-so-bat-dang-thuc-trong-tam-giac-va-tu-giac-fig6.svg" alt="Tứ giác ABCD với đường thẳng MN cắt cạnh AD tại P và cạnh AB tại Q"><figcaption>Trường hợp 2 (Bài toán 5): đường thẳng \(MN\) cắt \(AD\) tại \(P\) và \(AB\) tại \(Q\).</figcaption></figure>

Theo bất đẳng thức tam giác ta có

$$\begin{aligned}
DM + MN + NC &< (DP + PM) + MN + (NQ + QC) \\
&= DP + (PM + MN + NQ) + QC = DP + PQ + QC \\
&< DP + (PA + AQ) + QB + BC \\
&= (DP + PA) + (AQ + QB) + BC = DA + AB + BC.
\end{aligned}$$

- **TH3.** Đường thẳng $$MN$$ cắt cạnh $$AB$$ tại $$P$$ và cắt cạnh $$BC$$ tại $$Q$$ chứng minh tương tự TH2.

**Bài toán 6.** Cho điểm $$M$$ nằm trong tứ giác $$ABCD$$ có nửa chu vi là $$p$$.
a) Chứng minh rằng $$MD + MC < DA + AB + BC$$.
b) Chứng minh rằng $$p < MA + MB + MC + MD < \dfrac{3}{2}p$$;
c) Tìm vị trí của $$M$$ để $$MA + MB + MC + MD$$ nhỏ nhất.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/164-165/figures/23-mot-so-bat-dang-thuc-trong-tam-giac-va-tu-giac-fig7.svg" alt="Tứ giác ABCD với giao điểm hai đường chéo O và điểm M nằm bên trong"><figcaption>Minh họa Bài toán 6: điểm \(M\) nằm trong tứ giác \(ABCD\).</figcaption></figure>

a) Bạn đọc tự chứng minh tương tự các bài trên.

b) Theo bất đẳng thức tam giác ta có

$$AB < MA + MB; \quad BC < MB + MC; \quad CD < MC + MD; \quad DA < MD + MA.$$

Cộng theo vế các bất đẳng thức trên và rút gọn ta được

$$p < MA + MB + MC + MD. \quad (1)$$

Áp dụng phần a ta có

$$\begin{aligned}
MD + MC &< DA + AB + BC; \\
MC + MB &< CD + DA + AB; \\
MB + MA &< BC + CD + DA; \\
MA + MD &< AB + BC + CD.
\end{aligned}$$

Cộng theo vế các bất đẳng thức trên và rút gọn ta được

$$2(MA + MB + MC + MD) < 3p. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra đpcm.

c) Gọi $$O$$ là giao điểm của $$AC$$ và $$BD$$. Ta có

$$MA + MC \ge AC; \quad MB + MD \ge BD.$$

Cộng theo vế các bất đẳng thức trên ta được

$$MA + MC + MB + MD \ge AC + BD.$$

Dấu đẳng thức xảy ra khi $$M \equiv O$$.

Vậy $$MA + MC + MB + MD$$ nhỏ nhất khi $$M \equiv O$$.

**Bài toán 7.** Cho đường tròn $$(O)$$ bán kính $$1$$ và $$2016$$ điểm $$A_1, A_2, A_3, \dots, A_{2016}$$. Chứng minh rằng tồn tại một điểm $$M$$ thuộc đường tròn $$(O)$$ sao cho $$MA_1 + MA_2 + MA_3 + \dots + MA_{2016} \ge 2016$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/164-165/figures/23-mot-so-bat-dang-thuc-trong-tam-giac-va-tu-giac-fig8.svg" alt="Đường tròn (O) đường kính M1M2 và các điểm A1, A2, A2016 nối tới M1 và M2"><figcaption>Minh họa Bài toán 7: hai điểm \(M_1, M_2\) đối xứng nhau qua tâm \(O\).</figcaption></figure>

Gọi $$M_1$$ và $$M_2$$ là hai điểm trên đường tròn đối xứng với nhau qua tâm $$O$$.

Ta có

$$\begin{aligned}
A_1M_1 + A_1M_2 &\ge M_1M_2 = 2. \\
A_2M_1 + A_2M_2 &\ge M_1M_2 = 2. \\
A_3M_1 + A_3M_2 &\ge M_1M_2 = 2. \\
&\dots \\
A_{2016}M_1 + A_{2016}M_2 &\ge M_1M_2 = 2.
\end{aligned}$$

Cộng theo vế của $$2016$$ bất đẳng thức trên ta có

$$(M_1A_1 + M_1A_2 + M_1A_3 + \dots + M_1A_{2016}) + (M_2A_1 + M_2A_2 + M_2A_3 + \dots + M_2A_{2016}) \ge 2 \cdot 2016.$$

Do đó tồn tại điểm $$M$$ trùng với $$M_1$$ hoặc $$M_2$$ thỏa mãn

$$MA_1 + MA_2 + MA_3 + \dots + MA_{2016} \ge 2016.$$

**Nhận xét.** *Bài toán trên có thể thay số $$2016$$ bằng một số nguyên dương lớn hơn $$1$$ bất kì.*

## Bài tập vận dụng

**Bài 1.** Cho tam giác $$ABC$$. Gọi $$M, N$$ là hai điểm nằm trong tam giác $$ABC$$ sao cho $$BMNC$$ là tứ giác lồi. Chứng minh rằng $$BM + MN + NC < AB + AC$$.

**Bài 2.** Cho tam giác $$ABC$$. Gọi $$N, P, Q$$ thứ tự là trung điểm của $$AB, BC, CA$$. $$M$$ là điểm nằm trong tam giác $$NPQ$$. Chứng minh rằng

$$MA + MB + MC < \frac{3}{4}(AB + BC + CA).$$

**Bài 3.** Cho hình thang $$ABCD$$ có $$AB \parallel CD$$ và $$AB < CD$$. Gọi $$P, H, Q$$ thứ tự là trung điểm của $$DA, AB, BC$$. Gọi $$M, N$$ là các điểm nằm trên $$PQ$$ sao cho $$PM = MN = NQ$$. Chứng minh rằng $$DM + MN + NC < DH + HC$$.

**Bài 4.** Cho hình bình hành $$ABCD$$ có $$\widehat{A} < 90^\circ$$. Chứng minh rằng $$BD < AC$$.

**Bài 5.** Cho tam giác $$ABC$$ có $$AB = c$$, $$BC = a$$, $$CA = b$$. Độ dài các đường trung tuyến ứng với các cạnh $$a, b, c$$ lần lượt là $$m_a, m_b, m_c$$. Chứng minh rằng

$$2(m_a + m_b + m_c) < 3(a + b + c) < 4(m_a + m_b + m_c).$$

**Bài 6.** Cho tam giác $$ABC$$ có $$AB = c$$, $$BC = a$$, $$CA = b$$. Gọi $$r$$ là bán kính đường tròn nội tiếp tam giác. Chứng minh rằng

$$\frac{a + b + c}{2r} < \frac{1}{\sin\dfrac{A}{2}} + \frac{1}{\sin\dfrac{B}{2}} + \frac{1}{\sin\dfrac{C}{2}} < \frac{a + b + c}{r}.$$

**Bài 7.** Cho tam giác $$ABC$$ có diện tích $$S$$. Gọi $$M$$ là điểm nằm trong tam giác. Chứng minh rằng $$4S \le AM \cdot BC + BM \cdot CA + CM \cdot AB$$.
