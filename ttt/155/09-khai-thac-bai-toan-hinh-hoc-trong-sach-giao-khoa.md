---
layout: ttt_article
title: "Khai thác bài toán hình học trong sách giáo khoa"
issue: "155"
order: 90
pages: "9"
section: "Học ra sao? Giải toán thế nào?"
author: "Đậu Công Nho (GV. THCS Cao Xuân Huy, Diễn Châu, Nghệ An)"
---

*Từ những bài toán trong sách giáo khoa nếu nghiên cứu sâu và khai thác thì sẽ giúp các em học sinh củng cố, khắc sâu kiến thức và khơi dậy tư duy sáng tạo khi học môn toán. Chúng ta cùng khai thác một bài toán hình học trong sách giáo khoa Toán 9 (Bài 9, trang 70, Toán 9, tập 1, NXBGD Việt Nam năm 2005).*

**Bài toán 1.** Cho hình vuông $$ABCD$$. Gọi $$I$$ là một điểm nằm giữa $$A$$ và $$B$$. Tia $$DI$$ và tia $$CB$$ cắt nhau ở $$K$$. Kẻ đường thẳng qua $$D$$, vuông góc với $$DI$$ và cắt đường thẳng $$BC$$ tại $$L$$. Chứng minh rằng

a) Tam giác $$DIL$$ là tam giác cân.

b) Tổng $$\frac{1}{DI^2} + \frac{1}{DK^2}$$ không đổi khi $$I$$ thay đổi trên cạnh $$AB$$.

**Lời giải.**

<figure class="ttt-figure"><img src="{{ '/public/ttt/155/figures/09-khai-thac-bai-toan-hinh-hoc-trong-sach-giao-khoa-fig1.svg' | relative_url }}" alt="Hình vuông ABCD, điểm I trên AB, tia DI cắt CB tại K, DL vuông góc DI cắt BC tại L" loading="lazy"><figcaption>Hình vẽ minh họa Bài toán 1: Tam giác \(DIL\) cân tại \(D\) và tam giác vuông \(DLK\).</figcaption></figure>

a) Ta có $$\triangle DAI = \triangle DCL$$ (g.c.g)

Suy ra $$DI = DL$$, do đó $$\triangle DIL$$ cân tại $$D$$.

b) Áp dụng hệ thức về cạnh và đường cao trong tam giác vuông $$DLK$$, ta có

$$
\frac{1}{DI^2} + \frac{1}{DK^2} = \frac{1}{DL^2} + \frac{1}{DK^2} = \frac{1}{DC^2}. \quad (\text{không đổi})
$$

**Nhận xét.** Từ bài toán 1 nếu thay hình vuông $$ABCD$$ bằng hình chữ nhật với $$AB = tBC$$ ta có bài toán sau:

**Bài toán 2.** Cho hình chữ nhật $$ABCD$$ có $$AB = tBC$$. Trên cạnh $$BC$$ lấy điểm $$E$$. Tia $$AE$$ cắt đường thẳng $$CD$$ tại $$F$$. Chứng minh rằng

$$
\frac{1}{AB^2} = \frac{1}{AE^2} + \frac{1}{t^2 AF^2}.
$$

**Lời giải.** Qua $$A$$ kẻ đường thẳng vuông góc với $$AE$$ cắt đường thẳng $$CD$$ tại $$G$$.

Ta có $$\triangle ABE \sim \triangle ADG$$ (g.g)

$$
\Rightarrow \frac{AE}{AG} = \frac{AB}{AD} = t \Rightarrow AG = \frac{AE}{t}.
$$

<figure class="ttt-figure"><img src="{{ '/public/ttt/155/figures/09-khai-thac-bai-toan-hinh-hoc-trong-sach-giao-khoa-fig2.svg' | relative_url }}" alt="Hình chữ nhật ABCD, điểm E trên BC, tia AE cắt CD tại F, AG vuông góc AE cắt CD tại G" loading="lazy"><figcaption>Hình vẽ minh họa Bài toán 2: Hình chữ nhật \(ABCD\) với \(AB = tBC\).</figcaption></figure>

Áp dụng hệ thức về cạnh và đường cao trong tam giác vuông ta có

$$
\frac{1}{AG^2} + \frac{1}{AF^2} = \frac{1}{AD^2} \Rightarrow \frac{1}{\left(\frac{AE}{t}\right)^2} + \frac{1}{AF^2} = \frac{1}{\left(\frac{AB}{t}\right)^2} \Rightarrow \frac{1}{AB^2} = \frac{1}{AE^2} + \frac{1}{t^2 AF^2}.
$$

## Các bạn hãy giải các bài tập sau nhé

**Bài 1.** Cho hình vuông $$ABCD$$. Gọi $$I$$ là một điểm nằm giữa $$A$$ và $$B$$. Tia $$DI$$ và tia $$CB$$ cắt nhau ở $$K$$. Qua $$D$$ kẻ đường thẳng vuông góc với $$DI$$, cắt đường thẳng $$BC$$ tại $$L$$. Trên tia đối của tia $$DL$$ lấy điểm $$E$$ sao cho $$DE = DK$$. Gọi $$M, N$$ lần lượt là trung điểm của $$EK, LI$$. Chứng minh rằng $$M, N$$ nằm trên đường thẳng cố định khi $$I$$ thay đổi trên cạnh $$AB$$.

**Bài 2.** Cho hình vuông $$ABCD$$. Gọi $$I$$ là một điểm nằm giữa $$A$$ và $$B$$. Gọi $$M$$ và $$N$$ là các điểm đối xứng với $$I$$ lần lượt qua $$AC$$ và $$BD$$. Qua $$I$$ kẻ đường thẳng vuông góc với $$MN$$ tại $$H$$. Chứng minh rằng khi $$I$$ di động trên $$AB$$ thì đường thẳng $$IH$$ luôn đi qua một điểm cố định.
