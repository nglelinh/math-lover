---
layout: ttt_article
title: "Một bài toán về tỉ số hai đoạn thẳng có nhiều cách giải"
issue: "197-198"
slug: "mot-bai-toan-ve-ti-so-hai-doan-thang-co-nhieu-cach-giai"
section: "Giải toán thế nào?"
author: "Phan Duy Nghĩa"
pages: "25–27"
magazine_pages: "25–27"
order: 250
month: 9
year: 2019
lang: vi
permalink: /ttt/197-198/mot-bai-toan-ve-ti-so-hai-doan-thang-co-nhieu-cach-giai/
---

*Phòng GDTH, Sở Giáo dục và Đào tạo Hà Tĩnh*

Bài viết này xin giới thiệu một bài toán hình học về tính tỉ số hai đoạn thẳng có nhiều cách giải.

**Bài toán 1.** Cho tam giác $$ABC$$. Trên cạnh $$AB$$, $$BC$$ lần lượt lấy các điểm $$D$$, $$E$$ sao cho $$AB = 3AD$$; $$BC = 4BE$$. Gọi $$M$$ là giao điểm của $$AE$$ và $$CD$$. Tính tỉ số $$\frac{MA}{ME}$$.

## Hướng khai thác thứ nhất

Ta sẽ xét các cách giải của bài toán này.

### Cách 1

<figure class="ttt-figure">
  <img src="/public/ttt/197-198/figures/25-mot-bai-toan-ve-ti-so-hai-doan-thang-co-nhieu-cach-giai-fig1.svg" alt="Hình vẽ Cách 1: Tam giác ABC với D trên AB, E trên BC, M là giao điểm AE và CD, H, K, I là hình chiếu của A, E, B trên CD" loading="lazy">
  <figcaption>Hình vẽ Cách 1: \(H\), \(K\), \(I\) lần lượt là hình chiếu vuông góc của \(A\), \(E\), \(B\) trên đường thẳng \(CD\).</figcaption>
</figure>

Nối $$B$$ với $$M$$. Gọi $$H$$, $$K$$, $$I$$ lần lượt là hình chiếu vuông góc của $$A$$, $$E$$, $$B$$ trên đường thẳng $$CD$$.

Ta có $$S_{ACD} = \frac{1}{2} S_{DCB}$$ (Hai tam giác có chung chiều cao hạ từ $$C$$ đến $$BD$$ và $$BD = 2DA$$).

Suy ra

$$AH = \frac{1}{2} BI. \quad (1)$$

Mặt khác $$S_{BMC} = \frac{4}{3} S_{EMC}$$ (Hai tam giác có chung chiều cao hạ từ $$M$$ đến $$BE$$ và $$BC = \frac{4}{3} EC$$).

Suy ra

$$BI = \frac{4}{3} EK. \quad (2)$$

Từ $$(1)$$ và $$(2)$$, ta có

$$AH = \frac{1}{2} BI = \frac{1}{2} \cdot \frac{4}{3} EK = \frac{2}{3} EK.$$

Suy ra $$S_{MAC} = \frac{2}{3} S_{MEC}$$.

Mà hai tam giác $$MAC$$ và $$MEC$$ có chung chiều cao hạ từ $$C$$ tới $$AE$$ nên $$MA = \frac{2}{3} ME$$.

Vậy $$\frac{MA}{ME} = \frac{2}{3}$$.

### Cách 2

Nối $$B$$ với $$M$$.

Vì $$S_{ACD} = \frac{1}{2} S_{BCD}$$ (Hai tam giác có chung chiều cao hạ từ $$C$$ đến $$BD$$ và $$BD = 2DA$$) nên

$$S_{AMC} = \frac{1}{2} S_{BMC}.$$

Ta lại có $$S_{MBC} = \frac{4}{3} S_{MEC}$$.

Mặt khác hai tam giác $$ACM$$ và $$MCE$$ có chung chiều cao hạ từ $$C$$ xuống $$AE$$, suy ra

$$\frac{MA}{ME} = \frac{S_{AMC}}{S_{MEC}} = \frac{S_{AMC}}{S_{MBC}} \cdot \frac{S_{MBC}}{S_{MEC}} = \frac{1}{2} \cdot \frac{4}{3} = \frac{2}{3}.$$

### Cách 3

Nối $$B$$ với $$M$$.

Ta có $$S_{ACE} = 3 S_{ABE}$$ (Hai tam giác có chung chiều cao hạ từ $$A$$ đến $$BC$$ và $$CE = 3BE$$).

$$S_{ABM} = 3 S_{ADM}$$ (Hai tam giác có chung chiều cao hạ từ $$M$$ đến $$AD$$ và $$AB = 3AD$$). $$(1)$$

$$S_{ACM} = 3 S_{ABM}$$ (Hai tam giác có chung đáy $$AM$$ và chiều cao hạ từ $$C$$ đến $$AM$$ bằng $$3$$ lần chiều cao hạ từ $$B$$ đến $$AM$$). $$(2)$$

Từ $$(1)$$ và $$(2)$$, suy ra $$S_{ACM} = 9 S_{ADM}$$.

Do đó $$S_{ACD} = 10 S_{ADM}$$.

Vì $$S_{ACD} = \frac{1}{3} S_{ABC}$$ nên suy ra

$$S_{ABC} = 10 \cdot 3 \cdot S_{ADM} = 30 S_{ADM}.$$

Do đó $$S_{ABE} = \frac{1}{4} S_{ABC} = \frac{15}{2} S_{ADM}$$.

Suy ra $$S_{BME} = \frac{15}{2} S_{ADM} - 3 S_{ADM} = \frac{9}{2} S_{ADM}$$.

Vì hai tam giác $$ABM$$ và $$BME$$ có chung chiều cao hạ từ $$B$$ xuống $$AE$$ nên suy ra tỉ số hai cạnh đáy là

$$\frac{MA}{ME} = 3 : \frac{9}{2} = \frac{2}{3}.$$

### Cách 4

Nối $$E$$ với $$D$$. Gọi $$P$$, $$Q$$ lần lượt là hình chiếu vuông góc của $$D$$, $$C$$ trên $$AE$$.

<figure class="ttt-figure">
  <img src="/public/ttt/197-198/figures/25-mot-bai-toan-ve-ti-so-hai-doan-thang-co-nhieu-cach-giai-fig2.svg" alt="Hình vẽ Cách 4: Hình chiếu P, Q của D, C trên AE" loading="lazy">
  <figcaption>Hình vẽ Cách 4: \(P\), \(Q\) lần lượt là hình chiếu vuông góc của \(D\), \(C\) trên \(AE\).</figcaption>
</figure>

Ta có

$$S_{ACD} = \frac{1}{3} S_{ABC}. \quad (1)$$

$$S_{AED} = \frac{1}{3} S_{AEB}. \quad (2)$$

$$S_{ABE} = \frac{1}{4} S_{ABC}. \quad (3)$$

$$S_{ABE} = \frac{1}{3} S_{AEC}. \quad (4)$$

Từ $$(2)$$ và $$(3)$$ ta có $$S_{AED} = \frac{1}{12} S_{ABC}$$. $$(5)$$

Từ $$(2)$$ và $$(4)$$ ta có $$S_{AED} = \frac{1}{9} S_{AEC}$$.

Suy ra $$DP = \frac{1}{9} CQ$$.

Do đó $$S_{AMD} = \frac{1}{9} S_{ACM}$$. $$(6)$$

Từ $$(1)$$ và $$(6)$$ suy ra $$S_{AMD} = \frac{1}{30} S_{ABC}$$. $$(7)$$

Từ $$(5)$$ và $$(7)$$ ta có $$S_{AMD} = \frac{12}{30} S_{AED} = \frac{2}{5} S_{AED}$$.

Mặt khác tam giác $$AMD$$ và tam giác $$AED$$ có chung chiều cao $$DP$$.

Suy ra $$MA = \frac{2}{5} AE$$.

Do đó $$\frac{MA}{ME} = \frac{2}{3}$$.

### Cách 5

Nối $$E$$ với $$D$$.

<figure class="ttt-figure">
  <img src="/public/ttt/197-198/figures/25-mot-bai-toan-ve-ti-so-hai-doan-thang-co-nhieu-cach-giai-fig3.svg" alt="Hình vẽ Cách 5: Đường cao AI và EH hạ xuống CD" loading="lazy">
  <figcaption>Hình vẽ Cách 5: Hạ các đường cao \(AI\) và \(EH\) xuống \(CD\).</figcaption>
</figure>

Ta có

$$S_{CBD} = \frac{2}{3} S_{CAB}. \quad (1)$$

$$S_{DEC} = \frac{3}{4} S_{DBC}. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra

$$S_{DEC} = \frac{3}{4} S_{DBC} = \frac{3}{4} \cdot \frac{2}{3} S_{CAB} = \frac{1}{2} S_{CAB}. \quad (3)$$

Ta lại có $$S_{CAD} = \frac{1}{3} S_{CAB}$$. $$(4)$$

Từ $$(3)$$ và $$(4)$$ suy ra $$S_{DEC} = \frac{3}{2} S_{CAD}$$.

Do đó $$EH = \frac{3}{2} AI$$.

Suy ra $$S_{EMC} = \frac{3}{2} S_{AMC}$$.

Vì tam giác $$EMC$$ và tam giác $$AMC$$ có chung chiều cao hạ từ $$C$$ xuống $$AE$$ nên tỉ số hai cạnh đáy là $$\frac{ME}{MA} = \frac{3}{2}$$.

Suy ra $$\frac{MA}{ME} = \frac{2}{3}$$.

### Cách 6

Kẻ $$ER$$ song song với $$DC$$, $$R$$ thuộc $$AB$$. Nối $$R$$ với $$C$$, nối $$E$$ với $$D$$, nối $$R$$ với $$M$$.

<figure class="ttt-figure">
  <img src="/public/ttt/197-198/figures/25-mot-bai-toan-ve-ti-so-hai-doan-thang-co-nhieu-cach-giai-fig4.svg" alt="Hình vẽ Cách 6: Kẻ ER song song DC với R thuộc AB" loading="lazy">
  <figcaption>Hình vẽ Cách 6: Kẻ \(ER \parallel DC\) (\(R \in AB\)), nối \(RC\), \(ED\), \(RM\).</figcaption>
</figure>

Ta có $$S_{RCE} = S_{RDE}$$. $$(1)$$

Suy ra $$S_{BRC} = S_{BED}$$.

Do đó

$$S_{BRE} = \frac{1}{4} S_{BRC} = \frac{1}{4} S_{BED}.$$

Suy ra $$BR = \frac{1}{4} BD$$, $$DR = 3BR$$.

Mặt khác $$AB = 3AD$$.

Do đó $$AD = 2BR$$, $$AR = AD + DR = 5BR$$.

Suy ra $$S_{MDA} = \frac{2}{5} S_{MAR}$$.

Vì $$DM \parallel RE$$ nên $$S_{MDR} = S_{DME}$$.

Suy ra $$S_{MAR} = S_{ADE}$$.

Do đó $$S_{MDA} = \frac{2}{5} S_{ADE}$$.

Suy ra $$\frac{MA}{ME} = \frac{2}{3}$$.

## Hướng khai thác thứ hai

Xét bài toán tổng quát:

**Bài toán 2.** Cho tam giác $$ABC$$. Trên cạnh $$AB$$, $$AC$$ lần lượt lấy các điểm $$N$$, $$M$$ sao cho $$BN = m \cdot AN$$; $$CM = n \cdot AM$$. Gọi $$O$$ là giao điểm của $$BM$$ và $$CN$$. Tính tỉ số $$\frac{OB}{OM}$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/197-198/figures/25-mot-bai-toan-ve-ti-so-hai-doan-thang-co-nhieu-cach-giai-fig5.svg" alt="Hình vẽ Bài toán 2: Tam giác ABC với N trên AB, M trên AC, O là giao điểm BM và CN" loading="lazy">
  <figcaption>Hình vẽ Bài toán 2: Nối \(A\) với giao điểm \(O\) của \(BM\) và \(CN\).</figcaption>
</figure>

Nối $$A$$ với $$O$$. Ta có

$$\frac{S_{AOC}}{S_{MOC}} = \frac{AC}{MC} = \frac{AM + MC}{MC} = 1 + \frac{AM}{MC} = 1 + \frac{1}{n}.$$

Ta có $$BN = m \cdot AN$$ nên $$S_{BNC} = m \cdot S_{ANC}$$.

Suy ra $$S_{BOC} = m \cdot S_{AOC}$$.

Hai tam giác $$BOC$$ và $$MOC$$ có chung chiều cao hạ từ $$C$$ xuống $$BM$$ nên suy ra

$$\frac{OB}{OM} = \frac{S_{BOC}}{S_{MOC}} = \frac{S_{BOC}}{S_{AOC}} \cdot \frac{S_{AOC}}{S_{MOC}} = \frac{m(1 + n)}{n}.$$

- Như vậy Bài toán 1 là trường hợp của Bài toán 2 khi $$m = \frac{1}{2}$$ và $$n = 3$$.
- Đặc biệt nếu $$m = n = 1$$ thì $$\frac{OB}{OM} = 2$$. Đây là một trong những tính chất của ba đường trung tuyến trong tam giác.

## Hướng khai thác thứ ba

- Qua bài toán tổng quát trên ta thấy được mối quan hệ giữa các tỉ số $$\frac{BN}{AN}$$, $$\frac{CM}{AM}$$ với tỉ số $$\frac{OB}{OM}$$. Sâu sắc hơn nữa là nếu biết 2 trong 3 tỉ số này, ta sẽ tính được tỉ số còn lại.
- Chẳng hạn xét bài toán sau:

**Bài toán 3.** Cho tam giác $$ABC$$. Gọi $$E$$ là trung điểm của $$BC$$. Gọi $$I$$ là trung điểm của $$AE$$. Kẻ $$CI$$ kéo dài cắt $$AB$$ tại $$M$$, kẻ $$BI$$ kéo dài cắt $$AC$$ tại $$N$$. Tính các tỉ số $$\frac{AM}{MB}$$; $$\frac{IM}{IC}$$; $$\frac{AN}{NC}$$; $$\frac{IN}{IB}$$.

## Hướng khai thác thứ tư

Nếu thay đổi cách phát biểu bài toán đã cho ta có bài toán mới như sau:

**Bài toán 4.** Cho tam giác $$ABE$$. Trên cạnh $$AB$$ lấy điểm $$D$$ sao cho $$AB = 3AD$$, trên cạnh $$AE$$ lấy điểm $$M$$ sao cho $$MA = \frac{2}{3} ME$$. Đường thẳng $$DM$$ cắt cạnh $$BE$$ kéo dài tại điểm $$C$$. Tính tỉ số $$\frac{BE}{EC}$$.

*Các bạn hãy tìm thêm các hướng khai thác bài toán trên nhé.*
