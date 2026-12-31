---
layout: ttt_article
title: "Sử dụng phần bù của hình để giải một số bài toán hình học"
issue: "194"
order: 70
pages: "7–8"
section: "Eureka"
author: "Đoàn Quang Vũ (Trưởng phòng Giáo dục và Đào tạo Nam Trực, Nam Định)"
---

*Nếu ghép hình $$A$$ với hình $$B$$ để được hình $$C$$ thì ta nói hình $$A$$ và hình $$B$$ gọi là phần bù của nhau trong $$C$$.*

*Một số bài toán hình học, cụ thể là bài toán so sánh diện tích của 2 hình được giải quyết nhanh hơn nhờ phát hiện ra phần bù chung của 2 hình ban đầu để dẫn tới so sánh diện tích của 2 hình lớn hơn nhưng thuận lợi hơn.*

**Bài toán 1.** Cho tam giác $$ABC$$ vuông tại $$A$$. Trên cạnh $$BC$$ lấy điểm $$M$$ ($$M$$ khác $$B$$ và $$C$$). Kẻ $$MD \perp AB$$ ($$D \in AB$$), $$ME \perp AC$$ ($$E \in AC$$), $$BE$$ cắt $$CD$$ tại $$I$$. Chứng minh rằng $$S_{ADIE} = S_{BIC}$$.

**Nhận xét.** Ta nhận thấy $$S_{ADIE} + S_{BID} = S_{ABE}$$, $$S_{BIC} + S_{BID} = S_{BCD}$$. Do đó, để chứng minh $$S_{ADIE} = S_{BIC}$$ ta sẽ chứng minh $$S_{ABE} = S_{BCD}$$.

Phần bù chung là tam giác $$BID$$.

**Lời giải.**

<figure class="ttt-figure"><img src="{{ '/public/ttt/194/figures/07-su-dung-phan-bu-cua-hinh-de-giai-toan-hinh-hoc-fig1.svg' | relative_url }}" alt="Tam giác ABC vuông tại A với M thuộc BC, MD vuông góc AB, ME vuông góc AC, BE cắt CD tại I" loading="lazy"><figcaption>Hình vẽ Bài toán 1: tam giác \(ABC\) vuông tại \(A\) và giao điểm \(I = BE \cap CD\).</figcaption></figure>

Ta có $$MD \parallel AC$$ (vì cùng vuông góc với $$AB$$), $$ME \parallel AB$$ (vì cùng vuông góc với $$AC$$).

Theo định lí Thales ta có

$$\dfrac{BA}{BD} = \dfrac{BC}{BM}; \qquad \dfrac{AC}{AE} = \dfrac{BC}{BM}.$$

Suy ra

$$\dfrac{BA}{BD} = \dfrac{AC}{AE} \Rightarrow AB \cdot AE = BD \cdot AC$$

$$\Rightarrow S_{ABE} = S_{BDC}$$

$$\Rightarrow S_{ADIE} + S_{BDI} = S_{BDI} + S_{BIC} \Rightarrow S_{ADIE} = S_{BIC}.$$

**Bài toán 2.** Cho hình chữ nhật $$ABCD$$. Trên tia đối của tia $$BA$$ lấy điểm $$M$$, trên tia đối của tia $$DA$$ lấy điểm $$N$$. Gọi $$I$$ là giao điểm của $$BN$$ và $$DM$$. Hãy so sánh $$S_{ABID}$$ và $$S_{MIN}$$.

**Lời giải.**

<figure class="ttt-figure"><img src="{{ '/public/ttt/194/figures/07-su-dung-phan-bu-cua-hinh-de-giai-toan-hinh-hoc-fig2.svg' | relative_url }}" alt="Hình chữ nhật ABCD với M trên tia đối BA, N trên tia đối DA, MN cắt BC tại E và CD tại H, BN cắt DM tại I" loading="lazy"><figcaption>Hình vẽ Bài toán 2: hình chữ nhật \(ABCD\) và các điểm \(M, N, E, H, I\).</figcaption></figure>

Ta xét $$3$$ trường hợp về vị trí của điểm $$C$$ đối với đường thẳng $$MN$$.

- **TH1.** Điểm $$C$$ thuộc đoạn thẳng $$MN$$ ta có bài toán 1 nên $$S_{ABID} = S_{MIN}$$.
- **TH2.** Điểm $$C$$ và điểm $$A$$ nằm ở hai nửa mặt phẳng đối nhau có bờ chứa $$MN$$.

Gọi giao điểm của $$MN$$ với $$BC$$, $$CD$$ lần lượt là $$E, H$$.

Ta có $$DH \parallel AM$$, $$BE \parallel AN$$.

Theo định lí Thales ta có

$$\dfrac{AD}{AN} = \dfrac{MH}{MN}. \qquad (1)$$

$$\dfrac{MB}{MA} = \dfrac{ME}{MN}. \qquad (2)$$

Vì $$E$$ nằm giữa $$M, H$$ nên $$MH > ME$$. $$(3)$$

Từ $$(1)$$, $$(2)$$ và $$(3)$$ ta có

$$\dfrac{AD}{AN} > \dfrac{MB}{MA} \Leftrightarrow AD \cdot MA > AN \cdot MB.$$

Suy ra $$S_{AMD} > S_{BMN}$$

$$\Rightarrow S_{ABID} + S_{BMI} > S_{MIN} + S_{BMI}.$$

Vậy $$S_{ABID} > S_{MIN}$$.

Ở bài này phần bù chung là $$\triangle BMI$$.

- **TH3.** Điểm $$A$$ và điểm $$C$$ cùng thuộc nửa mặt phẳng có bờ chứa $$MN$$.

Chứng minh tương tự TH2 ta được $$S_{ABID} < S_{MIN}$$.

**Nhận xét.** *Trong bài toán 1 nếu thay tam giác vuông $$ABC$$ bằng tam giác thường thì ta được các bài toán sau:*

**Bài toán 3.** Cho tam giác $$ABC$$. Trên cạnh $$AB$$ lấy điểm $$M$$, trên cạnh $$AC$$ lấy điểm $$N$$. Gọi $$I$$ là giao điểm của $$BN$$ và $$CM$$. Biết $$\dfrac{AB}{AC} = \dfrac{BM}{AN}$$. Chứng minh rằng $$S_{AMIN} = S_{BIC}$$.

**Lời giải.**

<figure class="ttt-figure"><img src="{{ '/public/ttt/194/figures/07-su-dung-phan-bu-cua-hinh-de-giai-toan-hinh-hoc-fig3.svg' | relative_url }}" alt="Tam giác ABC với M thuộc AB, N thuộc AC, BN cắt CM tại I, đường cao CH và NK vuông góc AB" loading="lazy"><figcaption>Hình vẽ Bài toán 3: hạ \(CH, NK \perp AB\).</figcaption></figure>

Hạ $$CH, NK$$ vuông góc với $$AB$$ ($$H, K \in AB$$).

Ta có $$NK \parallel CH$$ (Vì cùng vuông góc với $$AB$$).

Theo hệ quả của định lí Thales ta có

$$\dfrac{NK}{CH} = \dfrac{AN}{AC}. \qquad (1)$$

Theo giả thiết ta có $$\dfrac{BM}{AN} = \dfrac{AB}{AC}$$.

Suy ra $$\dfrac{BM}{AB} = \dfrac{AN}{AC}$$. $$(2)$$

Từ $$(1)$$ và $$(2)$$ suy ra $$\dfrac{NK}{CH} = \dfrac{BM}{AB}$$.

Suy ra $$BM \cdot CH = AB \cdot NK$$. Do đó $$S_{ANB} = S_{BMC}$$

$$\Rightarrow S_{AMIN} + S_{BMI} = S_{BIC} + S_{BMI} \Rightarrow S_{AMIN} = S_{BIC}.$$

**Nhận xét.** *Trong bài toán 3 nếu các điểm $$M, N$$ chia các cạnh $$AB, AC$$ của tam giác $$ABC$$ theo một tỉ số nào đó thì ta có bài toán sau:*

**Bài toán 4.** Cho tam giác $$ABC$$. Các điểm $$M, N$$ lần lượt thuộc các cạnh $$AB, AC$$ sao cho $$\dfrac{BM}{AB} = \dfrac{1}{3}; \; \dfrac{AN}{AC} = \dfrac{2}{5}$$. Chứng minh rằng $$5S_{AMIN} = 6S_{BIC} + S_{BIM}$$.

**Lời giải.**

<figure class="ttt-figure"><img src="{{ '/public/ttt/194/figures/07-su-dung-phan-bu-cua-hinh-de-giai-toan-hinh-hoc-fig4.svg' | relative_url }}" alt="Tam giác ABC với BM/AB = 1/3, AN/AC = 2/5, BN cắt CM tại I, CH và NK vuông góc AB" loading="lazy"><figcaption>Hình vẽ Bài toán 4: \(\dfrac{BM}{AB} = \dfrac{1}{3}\) và \(\dfrac{AN}{AC} = \dfrac{2}{5}\).</figcaption></figure>

Hạ $$CH, NK$$ vuông góc với $$AB$$ ($$H, K \in AB$$).

Ta có $$NK \parallel CH$$.

Theo hệ quả của định lí Thales ta có

$$\dfrac{NK}{CH} = \dfrac{AN}{AC} = \dfrac{2}{5}.$$

$$S_{ABN} = \dfrac{1}{2} \cdot NK \cdot AB = \dfrac{1}{2} \cdot \dfrac{2}{5} \cdot CH \cdot AB = \dfrac{1}{5} \cdot AB \cdot CH.$$

$$S_{BMC} = \dfrac{1}{2} \cdot CH \cdot BM = \dfrac{1}{2} \cdot \dfrac{1}{3} \cdot CH \cdot AB = \dfrac{1}{6} \cdot AB \cdot CH.$$

Suy ra $$\dfrac{S_{ABN}}{S_{BMC}} = \dfrac{6}{5} \Rightarrow S_{ABN} = \dfrac{6}{5} \cdot S_{BMC}$$.

Do đó $$S_{AMIN} + S_{BIM} = \dfrac{6}{5}(S_{BIC} + S_{BIM})$$

$$\Rightarrow S_{AMIN} = \dfrac{6}{5} \cdot S_{BIC} + \dfrac{1}{5} \cdot S_{BMI}$$

$$\Leftrightarrow 5 \cdot S_{AMIN} = 6 \cdot S_{BIC} + S_{BIM}.$$

## Bài tập vận dụng

**Bài 1.** Cho tam giác $$MNP$$, trên cạnh $$MN$$ lấy $$A$$, trên cạnh $$MP$$ lấy $$B$$, $$PA$$ cắt $$NB$$ tại $$I$$ sao cho $$S_{MAIB} = S_{NIP}$$. Gọi $$O$$ là trung điểm của $$AB$$, $$MO$$ cắt $$NP$$ tại $$C$$. Chứng minh rằng $$O$$ là trung điểm của $$MC$$.

**Bài 2.** Cho $$3$$ điểm $$A, B, C$$ thẳng hàng theo thứ tự đó. Vẽ trên cùng nửa mặt phẳng bờ chứa $$AC$$ các nửa đường tròn $$(O)$$ đường kính $$AB$$, nửa đường tròn $$(I)$$ đường kính $$BC$$, vẽ tiếp tuyến chung $$MN$$ của hai nửa đường tròn ($$M$$ thuộc $$(O)$$, $$N$$ thuộc $$(I)$$), $$AM$$ cắt $$CN$$ tại $$D$$, $$AN$$ cắt $$CM$$ tại $$K$$. Chứng minh rằng $$2S_{OKI} = S_{DMKN}$$.
