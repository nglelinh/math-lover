---
layout: ttt_article
title: "Tìm nhanh lời giải nhờ phát hiện trên hình vẽ có hai tam giác đồng dạng và trung điểm của cạnh"
slug: "34-tim-nhanh-loi-giai-tam-giac-dong-dang"
section: "Bạn đọc phát hiện"
author: "Nguyễn Đức Tấn (TP. Hồ Chí Minh)"
issue: "159-160"
month: "05+06"
year: 2016
magazine_pages: "34–35"
lang: vi
permalink: /ttt/159-160/34-tim-nhanh-loi-giai-tam-giac-dong-dang/
---

Chúng ta bắt đầu từ bài toán cơ bản sau:

**Bài toán.** Cho $$AM, A'M'$$ lần lượt là các đường trung tuyến của các tam giác $$ABC, A'B'C'$$. Chứng minh rằng $$\triangle ABC \sim \triangle A'B'C'$$ khi và chỉ khi $$\triangle ABM \sim \triangle A'B'M'$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/159-160/figures/p34-fig1.svg" alt="Hai tam giác đồng dạng ABC và A'B'C' cùng hai đường trung tuyến AM và A'M'"><figcaption>Hai tam giác đồng dạng \(ABC\), \(A'B'C'\) và các đường trung tuyến \(AM\), \(A'M'\).</figcaption></figure>

Ta có

$$
\triangle ABC \sim \triangle A'B'C' \Leftrightarrow \begin{cases} \dfrac{AB}{A'B'} = \dfrac{BC}{B'C'} \\ \widehat{B} = \widehat{B'} \end{cases} \Leftrightarrow \begin{cases} \dfrac{AB}{A'B'} = \dfrac{2BM}{2B'M'} \\ \widehat{B} = \widehat{B'} \end{cases} \Leftrightarrow \begin{cases} \dfrac{AB}{A'B'} = \dfrac{BM}{B'M'} \\ \widehat{B} = \widehat{B'} \end{cases} \Leftrightarrow \triangle ABM \sim \triangle A'B'M'.
$$

Bài toán cơ bản trên giúp ta có được lời giải nhiều bài toán khó.

Sau đây là các bài toán minh họa.

## Bài toán 1

Cho tứ giác $$ABCD$$ nội tiếp đường tròn $$(O)$$. $$H, K$$ thứ tự là hình chiếu của $$B$$ lên $$AC, CD$$. Gọi $$M, N$$ lần lượt là trung điểm của $$AD, HK$$. Chứng minh rằng $$MN$$ vuông góc với $$NB$$.

*(Đề thi tuyển sinh vào lớp 10 chuyên toán, trường Đại học Sư phạm TP. Hồ Chí Minh, năm học 2014 – 2015)*

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/159-160/figures/p34-fig2.svg" alt="Hình vẽ Bài toán 1: Tứ giác ABCD nội tiếp (O), H và K là hình chiếu của B lên AC và CD, M và N là trung điểm của AD và HK"><figcaption>Hình vẽ minh họa Bài toán 1: tứ giác \(ABCD\) nội tiếp \((O)\) với \(M, N\) là trung điểm của \(AD, HK\).</figcaption></figure>

Dễ chứng minh được tứ giác $$BHKC$$ nội tiếp, do vậy ta có $$\widehat{BKH} = \widehat{BCH}$$, $$\widehat{BHK} + \widehat{BCD} = 180^\circ$$.

Do đó $$\widehat{BAD} = \widehat{BHK}$$, $$\widehat{BDA} = \widehat{BKH}$$

$$
\Rightarrow \triangle BAD \sim \triangle BHK \text{ (g.g)} \text{ nên } \triangle BDM \sim \triangle BKN
$$

$$
\Rightarrow \widehat{DBM} = \widehat{KBN}, \quad \frac{BD}{BK} = \frac{BM}{BN} \Rightarrow \widehat{MBN} = \widehat{DBK}, \quad \frac{BN}{BM} = \frac{BK}{BD}.
$$

Như vậy $$\triangle BMN \sim \triangle BDK$$ (c.g.c) $$\Rightarrow \widehat{BNM} = \widehat{BKD}$$. Mà $$\widehat{BKD} = 90^\circ$$.

Do đó $$\widehat{BNM} = 90^\circ$$. Vậy $$MN \perp NB$$.

## Bài toán 2

Cho tam giác nhọn $$ABC$$, các đường cao $$AD, BE, CF$$ cắt nhau tại $$H$$. Các đường thẳng qua $$A$$ song song với $$BE, CF$$ lần lượt cắt $$CF, BE$$ tại $$P, Q$$. Chứng minh rằng $$PQ$$ vuông góc với đường trung tuyến $$AM$$ của tam giác $$ABC$$.

*(Thi giải toán qua thư – Tạp chí Toán Tuổi thơ 2 số 4 tháng 6 năm 2003)*

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/159-160/figures/p34-fig3.svg" alt="Hình vẽ Bài toán 2: Tam giác nhọn ABC có các đường cao AD, BE, CF cắt nhau tại H, AP song song BE, AQ song song CF, trung tuyến AM, PQ cắt AD và AM tại O và K"><figcaption>Hình vẽ minh họa Bài toán 2: \(PQ\) cắt đường cao \(AD\) tại \(O\) và trung tuyến \(AM\) tại \(K\).</figcaption></figure>

Gọi $$O, K$$ lần lượt là giao điểm của $$PQ$$ với $$AD, AM$$.

Vì tứ giác $$APHQ$$ là hình bình hành nên $$O$$ là trung điểm của $$AH$$.

Do $$AP \parallel BE$$, $$BE \perp AC \Rightarrow AP \perp AC$$.

Ta có $$\widehat{PAD} = \widehat{BCA}$$ (cùng phụ với $$\widehat{DAC}$$) và $$\widehat{APH} = \widehat{BAC}$$ (cùng phụ với $$\widehat{PAB}$$) nên $$\triangle ABC \sim \triangle PHA$$ (g.g) $$\Rightarrow \triangle AMC \sim \triangle POA \Rightarrow \widehat{MAC} = \widehat{OPA}$$.

Ta có $$\widehat{OPA} + \widehat{PAK} = \widehat{MAC} + \widehat{PAK} = 90^\circ$$.

Do đó $$\widehat{AKP} = 90^\circ$$. Vậy $$PQ \perp AM$$.

**Bài toán 3.** Từ một điểm $$A$$ bên ngoài đường tròn $$(O)$$, vẽ các tiếp tuyến $$AB, AC$$ và cát tuyến $$AEF$$ đến đường tròn ($$EF$$ không qua $$O$$ và $$B, C$$ là tiếp điểm). Gọi $$D$$ là điểm đối xứng của $$B$$ qua $$O$$. Các tia $$DE, DF$$ cắt $$AO$$ theo thứ tự tại $$M, N$$. Chứng minh $$OM = ON$$.

*(Đề thi vào lớp 10 chuyên Toán, THPT chuyên TP. Hồ Chí Minh, năm học 2013 - 2014)*

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/159-160/figures/p35-fig1.svg" alt="Hình vẽ lời giải Bài toán 3 về tiếp tuyến AB, AC, cát tuyến AEF và các giao điểm M, N"><figcaption>Hình vẽ lời giải Bài toán 3 (\(OM = ON\)).</figcaption></figure>

Vẽ $$OH \perp EF$$ tại $$H \Rightarrow HE = HF$$.

Ta có $$OA \perp BC$$, $$DC \perp BC$$ nên $$OA \parallel CD$$

$$\Rightarrow \widehat{CDN} + \widehat{DNM} = 180^\circ.$$

Mà $$\widehat{CDN} + \widehat{CEF} = 180^\circ$$. Do đó $$\widehat{DNM} = \widehat{CEF}$$. $$(1)$$

Ta có $$\triangle DNM \sim \triangle CEF$$ (g.g). Gọi $$Q$$ là trung điểm của $$NM$$ thì $$\triangle DNQ \sim \triangle CEH$$

$$\Rightarrow \frac{DN}{CE} = \frac{QN}{HE}. \quad (2)$$

Vì năm điểm $$O, H, B, A, C$$ cùng thuộc một đường tròn đường kính $$OA$$ nên $$\widehat{CHA} = \widehat{CBA}$$

$$\Rightarrow \widehat{CHA} = \widehat{BOA}.$$

Mà $$\widehat{BOA} = \widehat{DON}$$ nên $$\widehat{DON} = \widehat{CHE}$$.

Từ đó và $$(1)$$ có $$\triangle DON \sim \triangle CHE$$ (g.g)

$$\Rightarrow \frac{DN}{CE} = \frac{ON}{HE}. \quad (3)$$

Từ $$(2)$$ và $$(3)$$ có $$QN = ON \Rightarrow Q \equiv O \Rightarrow OM = ON$$.

**Bài toán 4.** Từ một điểm $$M$$ ở ngoài đường tròn $$(O)$$ vẽ các tiếp tuyến $$MA, MB$$ với $$(O)$$. Gọi $$H$$ là giao điểm của $$AB$$ và $$OM$$, $$I$$ là trung điểm của $$MH$$. Đường thẳng $$AI$$ cắt $$(O)$$ tại $$K$$ ($$K$$ khác $$A$$). Chứng minh $$HK \perp AI$$.

*(Đề thi tuyển sinh vào lớp 10 chuyên Toán, THPT chuyên TP. Hồ Chí Minh, năm học 2014 - 2015)*

**Lời giải.** Vẽ đường kính $$AC$$ của đường tròn $$(O)$$.

<figure class="ttt-figure"><img src="/public/ttt/159-160/figures/p35-fig2.svg" alt="Hình vẽ lời giải Bài toán 4 với tiếp tuyến MA, MB, đường kính AC và trung điểm I của MH"><figcaption>Hình vẽ lời giải Bài toán 4 (\(HK \perp AI\)).</figcaption></figure>

Ta có $$\widehat{CBA} = \widehat{AHM} \;(= 90^\circ)$$ và $$\widehat{CAB} = \widehat{AMH}$$.

Suy ra $$\triangle CBA \sim \triangle AHM$$ (g.g).

Lại có $$IM = IH$$, $$HA = HB$$ nên $$\triangle CHA \sim \triangle AIM$$

$$\Rightarrow \widehat{HCA} = \widehat{IAM}$$

mà $$\widehat{KCA} = \widehat{IAM}$$ (cùng phụ với $$\widehat{CAI}$$)

$$\Rightarrow \widehat{HCA} = \widehat{KCA}.$$

$$\Rightarrow$$ Hai tia $$CH, CK$$ trùng nhau do đó $$C, H, K$$ thẳng hàng.

Mà $$\widehat{AKC} = 90^\circ$$. Vậy $$HK \perp AI$$.

## Bài tập vận dụng

**Bài 1.** *(Lớp 8)* Cho tam giác nhọn $$ABC$$ ($$AB > AC$$), các đường cao $$BD, CE$$. Gọi $$F$$ là giao điểm của $$BC$$ và $$DE$$. Gọi $$M, N$$ lần lượt là trung điểm của các đoạn thẳng $$BD, CE$$. Chứng minh rằng hai góc $$CFD$$ và $$MFN$$ có chung tia phân giác.

**Bài 2.** *(Lớp 9)* Cho tứ giác $$ABCD$$ nội tiếp đường tròn $$(O)$$ ($$I$$ khác $$O$$) và $$AC$$ cắt $$BD$$ tại $$I$$. Đường thẳng vuông góc với $$OI$$ tại $$I$$ cắt $$AD$$ tại $$E$$. Gọi $$M, N$$ lần lượt là trung điểm của $$AD, BC$$. Chứng minh rằng $$\widehat{EOI} = \widehat{BNI}$$.

**Bài 3.** *(Lớp 9)* Cho tam giác nhọn $$ABC$$ ($$AB < AC$$) nội tiếp đường tròn $$(O)$$, $$AD$$ là đường phân giác của tam giác $$ABC$$. $$E$$ chính là điểm chính giữa cung lớn $$BC$$. Gọi $$M$$ là giao điểm của $$ED$$ và đường tròn $$(O)$$. $$K, I$$ lần lượt là hình chiếu của $$M$$ trên $$AB, BC$$. Đường thẳng qua $$B$$ song song với $$KI$$ cắt $$AI, AC$$ lần lượt tại $$N, F$$. Chứng minh rằng $$N$$ là trung điểm của đoạn thẳng $$BF$$.
