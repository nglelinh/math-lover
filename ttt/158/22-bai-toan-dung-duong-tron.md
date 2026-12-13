---
layout: ttt_article
title: "Bài toán dựng đường tròn"
issue: "158"
order: 22
pages: "22–23"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Nguyễn Bá Đang (Hà Nội)"
---

*Bài toán dựng hình kết hợp với các bài toán chứng minh, tính toán, quỹ tích giúp chúng ta hình thành và phát triển tư duy khoa học, tính chính xác. Việc vẽ hình đúng (có thể dùng phần mềm hỗ trợ vẽ hình) rất quan trọng để tìm ra hướng giải toán dựng hình. Bài viết này giới thiệu một số bài toán dựng hình như thế.*

**Ví dụ 1.** Cho đường thẳng $$d$$, và độ dài hai đoạn thẳng $$r_1, r_2$$ ($$r_1 > r_2$$). Dựng hai đường tròn có bán kính $$r_1$$ và $$r_2$$ tiếp xúc ngoài với nhau và tiếp xúc với đường thẳng $$d$$.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/158/figures/22-bai-toan-dung-duong-tron-fig1.svg" alt="Hình minh họa Ví dụ 1: hai đường tròn (O1; r1) và (O2; r2) tiếp xúc ngoài tại A và tiếp xúc với đường thẳng d tại B, C"><figcaption>Hình minh họa Ví dụ 1: hai đường tròn \((O_1; r_1)\) và \((O_2; r_2)\) tiếp xúc ngoài tại \(A\) và tiếp xúc với \(d\) tại \(B, C\).</figcaption></figure>

- *Phân tích:* Giả sử hai đường tròn $$(O_1; r_1)$$ và $$(O_2; r_2)$$ tiếp xúc ngoài tại $$A$$ và tiếp xúc với đường thẳng $$d$$ thứ tự tại $$B$$ và $$C$$.
  Ta có $$O_1O_2 = r_1 + r_2$$, $$O_1B \perp d$$, $$O_2C \perp d$$.
  Hạ $$O_2D \perp O_1B$$ tại $$D$$ thì $$O_2D = BC \Leftrightarrow O_1D = r_1 - r_2$$.
  Theo định lí Pythagore ta có

$$DO_2^2 = O_1O_2^2 - O_1D^2 \Leftrightarrow DO_2^2 = 4r_1r_2 \Leftrightarrow DO_2 = 2\sqrt{r_1r_2}.$$

- *Cách dựng:*
  - Dựng trên một đường thẳng hai đoạn thẳng liên tiếp $$EF = r_1$$, $$FG = r_2$$, dựng nửa đường tròn đường kính $$EG$$;
  - Dựng đường thẳng vuông góc với $$EG$$ cắt nửa đường tròn tại $$H$$ khi đó $$FH = x = \sqrt{r_1r_2}$$;
  - Trên đường thẳng $$d$$ dựng đoạn thẳng $$BC$$ sao cho $$BC = 2x = 2\sqrt{r_1r_2}$$;
  - Từ đó ta dựng được các điểm $$D, O_2, O_1$$.
- *Chứng minh:* Áp dụng Định lí Pythagore có

$$O_1O_2^2 = O_1D^2 + DO_2^2 = (r_1 - r_2)^2 + 4r_1r_2 = (r_1 + r_2)^2.$$

**Ví dụ 2.** Cho tam giác $$ABC$$. Xác định điểm $$D$$ trên $$BC$$ sao cho đường tròn nội tiếp các tam giác $$ABD$$ và $$ADC$$ bằng nhau.

**Lời giải.** Gọi $$I$$ là tâm đường tròn nội tiếp $$\triangle ABC$$. Đặt $$BC = a$$, $$CA = b$$, $$AB = c$$, $$a + b + c = 2p$$, $$2p_1 = c + BD + AD$$, $$2p_2 = b + CD + AD$$ thì $$p_1 + p_2 = p + AD$$.

- *Phân tích:* Giả sử $$I_1$$ và $$I_2$$ thứ tự là tâm đường tròn nội tiếp $$\triangle ABD$$ và $$\triangle ADC$$ có cùng bán kính $$k$$ và $$AD$$ ($$D \in BC$$) tiếp xúc với $$(I_1), (I_2)$$ thì $$I_1I_2 \parallel BC$$.

<figure class="ttt-figure"><img src="/public/ttt/158/figures/22-bai-toan-dung-duong-tron-fig2.svg" alt="Hình minh họa Ví dụ 2: tam giác ABC và hai đường tròn nội tiếp bằng nhau (I1), (I2) của tam giác ABD, ADC"><figcaption>Hình minh họa Ví dụ 2: hai đường tròn nội tiếp bằng nhau \((I_1)\) và \((I_2)\) của \(\triangle ABD\) và \(\triangle ADC\).</figcaption></figure>

Theo định lí Thales ta có

$$\frac{I_1I_2}{BC} = \frac{IE}{IJ} = \frac{r - k}{r} = 1 - \frac{k}{r}. \quad (1)$$

Hạ $$I_1H \perp BC$$, $$I_2K \perp BC$$ thì

$$I_1I_2 = HK = HD + DK = p_1 - c + p_2 - b = p + AD - b - c. \quad (2)$$

Mặt khác

$$pr = S_{ABC} = S_{ABD} + S_{ADC} = (p_1 + p_2)k = (p + AD)k. \quad (3)$$

Từ $$(1)$$, $$(2)$$ và $$(3)$$ ta có

$$\frac{p - b - c + AD}{a} = 1 - \frac{p}{p + AD}$$

$$\Leftrightarrow \frac{AD - p}{a} = -\frac{p}{p + AD} \Leftrightarrow AD^2 = p(p - a). \quad (4)$$

- *Cách dựng:*
  - Dựng như ví dụ 1 được $$FH^2 = p(p - a)$$;
  - Dựng đường tròn tâm $$A$$ bán kính $$FH$$, cắt cạnh $$BC$$ tại $$D$$.
- *Chứng minh:* Dựng $$(I_1)$$ và $$(I_2)$$. Từ $$(4), (2), (3)$$ có $$(1)$$, suy ra $$I_1I_2 \parallel BC$$.

**Ví dụ 3.** Cho hai đường tròn $$(O_1; r_1)$$ và $$(O_2; r_2)$$ tiếp xúc ngoài tại $$A$$ và tiếp xúc với đường thẳng $$d$$ tại $$B$$ và $$C$$ tương ứng. Tính bán kính đường tròn tiếp xúc với $$BC$$ và tiếp xúc ngoài với $$(O_1), (O_2)$$. Nêu cách dựng đường tròn đó.

**Lời giải.**

- *Phân tích:* Gọi $$(O, r)$$ là đường tròn tiếp xúc với $$(O_1; r_1)$$ và $$(O_2; r_2)$$ và tiếp xúc với đường thẳng $$d$$ tại $$E$$ (giả sử $$r_1 \ge r_2$$).
  Ta có $$O_1O_2 = r_1 + r_2$$, $$O_1D = r_1 - r_2$$.
  Qua $$O$$ kẻ đường thẳng song song với $$BC$$ cắt $$O_1B$$ tại $$M$$, cắt $$O_2C$$ tại $$N$$.
  Ta có $$OO_1 = r_1 + r$$, $$OO_2 = r_2 + r$$, $$MN = O_2D = BC = OM + ON$$.

<figure class="ttt-figure"><img src="/public/ttt/158/figures/22-bai-toan-dung-duong-tron-fig3.svg" alt="Hình minh họa Ví dụ 3: đường tròn (O; r) tiếp xúc ngoài với (O1; r1), (O2; r2) và tiếp xúc đường thẳng d tại E"><figcaption>Hình minh họa Ví dụ 3: đường tròn \((O; r)\) tiếp xúc với \(d\) tại \(E\) và tiếp xúc ngoài với \((O_1)\), \((O_2)\).</figcaption></figure>

Theo định lí Pythagore (tương tự ví dụ 1) thì $$OM = 2\sqrt{r_1r}$$, $$ON = 2\sqrt{r_2r}$$ và $$O_2D = 2\sqrt{r_1r_2}$$

$$\Rightarrow \sqrt{r_1r} + \sqrt{r_2r} = \sqrt{r_1r_2} \Rightarrow \sqrt{r} = \frac{\sqrt{r_1r_2}}{\sqrt{r_1} + \sqrt{r_2}}.$$

*Bạn đọc tự nêu cách dựng hình và chứng minh.*

Đến đây nhiều người cho là dễ, nhưng thực ra để dựng $$r$$ phải qua nhiều bài toán dựng cơ bản, chẳng hạn:

1. $$r = \frac{r_1r_2}{r_1 + r_2 + 2\sqrt{r_1r_2}} \Rightarrow \frac{r}{r_2} = \frac{r_1}{r_1 + r_2 + 2\sqrt{r_1r_2}}$$, (áp dụng định lí Thales).
2. $$\frac{1}{\sqrt{r}} = \frac{1}{\sqrt{r_1}} + \frac{1}{\sqrt{r_2}} \Rightarrow \frac{1}{r} = \frac{1}{r_1} + \frac{1}{r_2} + \frac{2}{\sqrt{r_1r_2}}$$ (dựng nghịch đảo hai đoạn thẳng).
3. $$(r_1 + r_2 + 2\sqrt{r_1r_2})r = r_1r_2$$ (dựng đường tròn đi qua ba điểm).

**Ví dụ 4.** Dựng đường tròn tiếp xúc với hai cạnh của tam giác $$ABC$$ và tiếp xúc với đường tròn ngoại tiếp tam giác $$ABC$$. *(đề thi Nữ sinh tài năng Châu Âu 2012 và định lí Lyness)*

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/158/figures/22-bai-toan-dung-duong-tron-fig4.svg" alt="Hình minh họa Ví dụ 4 (định lí Lyness): đường tròn (J) tiếp xúc với AB, AC tại M, N và tiếp xúc trong với đường tròn ngoại tiếp (O) tại P"><figcaption>Hình minh họa Ví dụ 4 (định lí Lyness): đường tròn \((J)\) tiếp xúc \(AB, AC\) tại \(M, N\) và tiếp xúc với \((O)\) tại \(P\).</figcaption></figure>

- *Phân tích:* Giả sử đường tròn $$(J)$$ tiếp xúc với cạnh $$AB, AC$$ thứ tự tại $$M, N$$ và tiếp xúc với đường tròn $$(O)$$ tại $$P$$, suy ra $$O, J, P$$ thẳng hàng. Đường thẳng $$PN$$ cắt đường tròn $$O$$ tại $$E$$.
  Ta có $$\triangle OPE$$ và $$\triangle JPN$$ là các tam giác cân

$$\Rightarrow \widehat{OPE} = \widehat{OEP} = \widehat{JNP} \Rightarrow OE \parallel JN.$$

Ta lại có $$JN \perp AC \Rightarrow OE \perp AC \Rightarrow \overset{\frown}{EA} = \overset{\frown}{EC}$$

$$\Rightarrow BE \text{ là phân giác của góc } ABC$$

$$\Rightarrow \widehat{CPE} = \widehat{CBE} = \widehat{ACE}$$

$$\Rightarrow \triangle CEN \text{ và } \triangle PEC \text{ đồng dạng (g.g)}$$

$$\Rightarrow \frac{EC}{EP} = \frac{EN}{EC} \Rightarrow EC^2 = EN \cdot EP. \quad (1)$$

Giả sử đường thẳng $$BE$$ cắt $$MN$$ tại $$I$$.

Ta có $$\widehat{IMP} = \widehat{NMP} = \widehat{NPy} = \widehat{EPy} = \widehat{EBP}$$.

$$\Rightarrow \widehat{IMP} = \widehat{IBP} \Rightarrow \text{tứ giác } BMIP \text{ nội tiếp}$$

$$\Rightarrow \widehat{BMP} = \widehat{BIP} \quad (\text{cùng chắn } \overset{\frown}{BP}).$$

Mặt khác $$\widehat{MPx} = \widehat{PMB} = \widehat{MNP}$$ (cùng chắn $$\overset{\frown}{MP}$$)

$$\Rightarrow \widehat{BIP} = \widehat{MNP} \Rightarrow \widehat{EIP} = \widehat{ENI}$$

$$\Rightarrow \triangle ENI \backsim \triangle EIP \text{ (g.g)}$$

$$\Rightarrow \frac{EI}{EP} = \frac{EN}{EI} \Rightarrow EI^2 = EN \cdot EP. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ $$\Rightarrow EI = EC = EA$$.

Ta có

$$\widehat{ICB} = \widehat{EIC} - \widehat{IBC} = 90^\circ - \frac{1}{2}\widehat{A} - \frac{1}{2}\widehat{B} = \frac{1}{2}\widehat{C}$$

$$\Rightarrow CI \text{ là phân giác của } \widehat{C}$$

$$\Rightarrow I \text{ là tâm đường tròn nội tiếp } \triangle ABC \Rightarrow AI \perp MN.$$

- *Cách dựng:*
  - Dựng điểm $$I$$ là giao hai đường phân giác $$AI$$ và $$BE$$ của $$\triangle ABC$$, với $$E$$ thuộc $$(O)$$;
  - Qua $$I$$ dựng đường thẳng vuông góc với $$AI$$ cắt $$AB, AC$$ tại $$M$$ và $$N$$ theo thứ tự;
  - Từ $$N$$ dựng đường vuông góc với $$AC$$ cắt $$AI$$ tại $$J$$, kẻ $$JM \perp AB$$;
  - Dựng đường tròn tâm $$J$$ *(bản in gốc ghi nhầm tâm I)* bán kính $$JN$$ cắt $$(O)$$ tại $$P$$.
- *Chứng minh:*
  - Dễ dàng thấy $$JM \perp AB$$, $$JN \perp AC$$ và $$JM = JN$$ nên $$(J)$$ tiếp xúc với $$AB, AC$$ *(bản in gốc ghi nhầm (O))* tại $$M, N$$.
  - Do $$\overset{\frown}{AE} = \overset{\frown}{EC}$$ *(bản in gốc ghi nhầm $$\overset{\frown}{AC}$$)* nên $$OE \perp AC$$.
  Suy ra $$\triangle POE \backsim \triangle PJN$$, do đó $$JP = JN$$.

Bạn đọc hãy khai thác thêm các tính chất của đường tròn $$(J)$$.

## Bài tập vận dụng

**Bài 1.** Cho đoạn thẳng $$a$$. Dựng đoạn thẳng $$a\sqrt[4]{2}$$.

**Bài 2.** Cho tam giác đều cạnh $$a$$. Dựng ba đường tròn có bán kính bằng nhau nội tiếp trong tam giác và tiếp xúc với nhau từng đôi một.

**Bài 3.** Cho ba đoạn thẳng $$a, b, c$$. Dựng ba đường tròn tiếp xúc nhau từng đôi một có các bán kính là $$a, b, c$$.
