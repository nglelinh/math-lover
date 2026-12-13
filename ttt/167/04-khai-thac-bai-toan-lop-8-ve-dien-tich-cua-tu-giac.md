---
layout: ttt_article
title: "Khai thác bài toán lớp 8 về diện tích của tứ giác"
slug: khai-thac-bai-toan-lop-8-ve-dien-tich-cua-tu-giac
section: "Học ra sao? Giải toán thế nào?"
author: "Hoàng Anh (9A5, THCS Cầu Giấy, Q. Cầu Giấy, Hà Nội)"
issue: 167
month: 1
year: 2017
order: 40
pages: "4"
magazine_pages: "4"
lang: vi
permalink: /ttt/167/khai-thac-bai-toan-lop-8-ve-dien-tich-cua-tu-giac/
---

**Bài toán 1.** Cho tứ giác lồi $$ABCD$$. Chia mỗi cạnh của tứ giác thành $$3$$ phần bằng nhau. Nối các điểm có vị trí tương ứng trên hai cạnh đối như hình vẽ để tạo thành tứ giác ở giữa là $$EFGH$$. Chứng minh rằng $$S_{EFGH} = \frac{1}{9} S_{ABCD}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/167/figures/khai-thac-bai-toan-lop-8-ve-dien-tich-cua-tu-giac-fig1.svg" alt="Tứ giác ABCD chia mỗi cạnh thành 3 phần bằng nhau tạo tứ giác ở giữa EFGH">
  <figcaption>Hình minh họa Bài toán 1: chia mỗi cạnh của tứ giác \(ABCD\) thành \(3\) phần bằng nhau.</figcaption>
</figure>

**Lời giải.** Theo giả thiết ta có:

$$\frac{CR}{CD} = \frac{CQ}{CB} = \frac{1}{3} \Rightarrow QR \parallel BD; \qquad \frac{AN}{AB} = \frac{AK}{AD} = \frac{2}{3} \Rightarrow NK \parallel BD.$$

Suy ra $$NK \parallel QR \parallel BD$$.

Do đó:

$$\frac{GR}{GN} = \frac{QR}{NK} = \frac{QR}{BD} \cdot \frac{BD}{NK} = \frac{1}{3} \cdot \frac{3}{2} = \frac{1}{2}$$

$$\Rightarrow \frac{GR}{RN} = \frac{1}{3}; \qquad \frac{NF}{RN} = \frac{1}{3}$$

$$\Rightarrow FG = NF = RG.$$

Tương tự như trên ta có $$ME = EH = HS$$.

Ta có:

$$S_{EFGH} = S_{EFH} + S_{FHG} = \frac{1}{2} S_{MHF} + \frac{1}{2} S_{FHR}$$

$$= \frac{1}{2} S_{MFRH} = \frac{1}{2} S_{MHR} + \frac{1}{2} S_{MFR}$$

$$= \frac{1}{2} \cdot \frac{2}{3} S_{MRS} + \frac{1}{2} \cdot \frac{2}{3} S_{MNR} = \frac{1}{3} S_{MNRS}. \qquad (1)$$

Chứng minh tương tự:

$$S_{MNRS} = \frac{1}{3} S_{ABCD}. \qquad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$S_{EFGH} = \frac{1}{9} S_{ABCD}$$.

Bây giờ ta xét bài toán tổng quát, chia mỗi cạnh của tứ giác $$ABCD$$ thành $$2n + 1$$ phần bằng nhau, khi đó diện tích tứ giác được tạo thành ở chính giữa có mối liên hệ gì với diện tích tứ giác $$ABCD$$?

**Bài toán 2.** Cho tứ giác $$ABCD$$, chia mỗi cạnh của tứ giác đó thành $$2n + 1$$ phần bằng nhau. Nối các điểm có vị trí tương ứng trên $$2$$ cạnh đối diện như hình vẽ tạo thành tứ giác ở chính giữa là $$EFGH$$. Chứng minh rằng

$$S_{EFGH} = \frac{1}{(2n + 1)^2} S_{ABCD}.$$

<figure class="ttt-figure">
  <img src="/public/ttt/167/figures/khai-thac-bai-toan-lop-8-ve-dien-tich-cua-tu-giac-fig2.svg" alt="Tứ giác ABCD chia mỗi cạnh thành 2n+1 phần bằng nhau tạo tứ giác ở giữa EFGH">
  <figcaption>Hình minh họa Bài toán 2: chia mỗi cạnh của tứ giác \(ABCD\) thành \(2n + 1\) phần bằng nhau.</figcaption>
</figure>

**Lời giải.** Ta lấy các điểm chia theo thứ tự ở vị trí thứ $$n$$; $$n + 1$$ trên các cạnh $$AB$$, $$BC$$, $$CD$$, $$DA$$ tương ứng là $$M, N, R, S, P, Q, K, T$$. Ta có:

$$\frac{BN}{AB} = \frac{KD}{AD} = \frac{SC}{BC} = \frac{PC}{DC} = \frac{n}{2n + 1} \Rightarrow NK \parallel BD \parallel SP.$$

$$\frac{MN}{AB} = \frac{RS}{BC} = \frac{PQ}{DC} = \frac{TK}{AD} = \frac{1}{2n + 1}.$$

$$\frac{GP}{NG} = \frac{SP}{NK} = \frac{SP}{BD} \cdot \frac{BD}{NK} = \frac{SC}{BC} \cdot \frac{AD}{AK} = \frac{n}{2n + 1} \cdot \frac{2n + 1}{n + 1} = \frac{n}{n + 1}.$$

$$\Rightarrow \frac{GP}{NG} = \frac{n}{n + 1} \Rightarrow \frac{GP}{NP} = \frac{n}{2n + 1}.$$

Chứng minh tương tự ta có:

$$\frac{NF}{NP} = \frac{n}{2n + 1} = \frac{HQ}{MQ} = \frac{ME}{MQ}.$$

Từ đó suy ra $$\frac{EH}{MQ} = \frac{FG}{NP} = \frac{1}{2n + 1}$$. Ta có:

$$S_{EFGH} = S_{EFH} + S_{FHG} = \frac{1}{n + 1} S_{MHF} + \frac{1}{n + 1} S_{FHP}$$

$$= \frac{1}{n + 1} S_{MFPH} = \frac{1}{n + 1} S_{MHP} + \frac{1}{n + 1} S_{MFP}$$

$$= \frac{1}{n + 1} \cdot \frac{n + 1}{2n + 1} S_{MPQ} + \frac{1}{n + 1} \cdot \frac{n + 1}{2n + 1} S_{MPN} = \frac{1}{2n + 1} S_{MNPQ}. \qquad (3)$$

Tương tự ta có:

$$S_{MNPQ} = \frac{1}{2n + 1} S_{ABCD}. \qquad (4)$$

Từ $$(3)$$ và $$(4)$$ ta có:

$$S_{EFGH} = \frac{1}{2n + 1} \cdot \frac{1}{2n + 1} S_{ABCD} = \frac{1}{(2n + 1)^2} S_{ABCD}.$$
