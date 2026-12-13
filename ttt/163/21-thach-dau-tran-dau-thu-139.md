---
layout: ttt_article
title: "Thách đấu: Trận đấu thứ 139 & Kết quả Trận đấu thứ 137"
slug: thach-dau-tran-dau-thu-139
section: "Thách đấu"
author: "Trần Quang Hùng; Nguyễn Minh Hà"
issue: 163
month: 10
year: 2016
magazine_pages: "21"
lang: vi
permalink: /ttt/163/thach-dau-tran-dau-thu-139/
---

## TRẬN ĐẤU THỨ MỘT TRĂM BA MƯƠI CHÍN

**Người thách đấu:** *Trần Quang Hùng*, GV. trường THPT chuyên Khoa học Tự nhiên Hà Nội.

**Bài toán thách đấu:** Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$, đường cao $$AH$$, trung tuyến $$AM$$. Gọi $$P, Q$$ là hai điểm thuộc cung $$\widehat{BC}$$ không chứa $$A$$ sao cho $$PQ \parallel BC$$ và tia $$AP$$ nằm giữa hai tia $$AQ$$ và $$AB$$. Gọi $$K, L$$ thứ tự là hình chiếu vuông góc của $$B, C$$ lên $$AP, AQ$$.

a) Chứng minh rằng $$H, M, K, L$$ cùng thuộc một đường tròn, gọi đường tròn đó là $$(I)$$.

b) Gọi giao điểm khác $$K$$ của $$AP$$ và đường tròn $$(I)$$ là $$N$$. Chứng minh rằng $$NL$$ luôn đi qua một điểm cố định khi $$P, Q$$ di chuyển.

**Xuất xứ:** Sáng tác.

**Thời hạn:** Trước ngày 08.11.2016 theo dấu bưu điện.

## Kết quả TRẬN ĐẤU THỨ MỘT TRĂM BA MƯƠI BẢY (TTT2 số 159+160)

Có hai võ sĩ nhận lời thách đấu nhưng chỉ có một võ sĩ có lời giải đúng là *Lê Ngọc Hoa*, 8E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**. Sau đây là lời giải của võ sĩ Hoa.

Trên nửa mặt phẳng bờ $$AB$$ không chứa $$I$$ dựng điểm $$P$$ sao cho $$\triangle APB \sim \triangle DIC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/163/figures/thach-dau-tran-dau-thu-139-fig1.svg" alt="Tứ giác ngoại tiếp ABCD với tâm nội tiếp I và điểm P sao cho tam giác APB đồng dạng tam giác DIC"/>
  <figcaption>Hình vẽ minh họa Kết quả Trận đấu thứ 137</figcaption>
</figure>

Ta có

$$\begin{aligned}
\widehat{IAP} + \widehat{IBP} &= \widehat{IAB} + \widehat{BAP} + \widehat{IBA} + \widehat{ABP} \\
&= \widehat{IAB} + \widehat{IDC} + \widehat{IBA} + \widehat{ICD} \\
&= \frac{1}{2}\widehat{DAB} + \frac{1}{2}\widehat{CDA} + \frac{1}{2}\widehat{ABC} + \frac{1}{2}\widehat{BCD} \\
&= \frac{1}{2}(\widehat{DAB} + \widehat{CDA} + \widehat{ABC} + \widehat{BCD}) = \frac{1}{2} \cdot 360^\circ = 180^\circ.
\end{aligned}$$

Do đó tứ giác $$AIBP$$ nội tiếp. (1)

Từ (1) và chú ý rằng $$\triangle APB \sim \triangle DIC$$.

Suy ra $$\widehat{API} = \widehat{ABI} = \widehat{IBC}$$; $$\widehat{AIP} = \widehat{ABP} = \widehat{ICD} = \widehat{ICB}$$; $$\widehat{BPI} = \widehat{BAI} = \widehat{IAD}$$; $$\widehat{BIP} = \widehat{BAP} = \widehat{IDC} = \widehat{IDA}$$.

Do đó $$\triangle PIA \sim \triangle BCI$$ và $$\triangle PIB \sim \triangle ADI$$

suy ra $$\frac{AP}{BI} = \frac{IP}{BC} = \frac{AI}{CI}$$ và $$\frac{BP}{BI} = \frac{IA}{ID}$$. (2)

Theo định lí Ptolemy ta có $$AB \cdot IP = BI \cdot AP + AI \cdot BP$$.

Từ đó và (2) có

$$\begin{aligned}
AB \cdot BC &= AB \cdot IP \cdot \frac{BC}{IP} = \left(BI^2 \cdot \frac{AP}{BI} + AI \cdot BI \cdot \frac{BP}{BI}\right)\frac{BC}{IP} \\
&= \left(BI^2 \cdot \frac{IP}{BC} + AI \cdot BI \cdot \frac{AI}{DI}\right)\frac{BC}{IP} = BI^2 + \frac{AI}{DI} \cdot BI \cdot \frac{AI \cdot BC}{IP} = BI^2 + \frac{AI}{DI} \cdot BI \cdot CI.
\end{aligned}$$

Do đó

$$AB \cdot BC = BI^2 + \frac{AI}{DI} \cdot BI \cdot CI.$$

Tương tự

$$CD \cdot BC = CI^2 + \frac{DI}{AI} \cdot CI \cdot BI.$$

Cộng vế với vế hai đẳng thức trên và áp dụng bất đẳng thức AM-GM, ta có

$$BC(AB + CD) = BI^2 + CI^2 + \left(\frac{AI}{DI} + \frac{DI}{AI}\right)BI \cdot CI \ge BI^2 + CI^2 + 2BI \cdot CI = (BI + CI)^2. \quad (3)$$

Tương tự $$AD(AB + CD) \ge (AI + DI)^2$$. (4)

Từ (3), (4) và $$AD + BC = AB + CD$$ suy ra

$$(AB + CD)^2 \ge (AI + DI)^2 + (BI + CI)^2. \quad (5)$$

Kết hợp với giả thiết $$(AB + CD)^2 = (AI + DI)^2 + (BI + CI)^2$$ suy ra đẳng thức ở (5) xảy ra.

Do đó đẳng thức xảy ra ở (3) và (4).

Suy ra $$IA = ID$$; $$IB = IC$$.

Do đó $$\widehat{BAD} = 2\widehat{IAD} = 2\widehat{IDA} = \widehat{CDA}$$; $$\widehat{ABC} = 2\widehat{IBC} = 2\widehat{ICB} = \widehat{DCB}$$.

Suy ra

$$\widehat{DAB} + \widehat{ABC} = \frac{1}{2}(\widehat{BAD} + \widehat{CDA} + \widehat{ABC} + \widehat{DCB}) = \frac{1}{2} \cdot 360^\circ = 180^\circ.$$

Suy ra $$AD \parallel BC$$. Từ đó và $$\widehat{ABC} = \widehat{DCB}$$ thì $$ABCD$$ là hình thang cân.

**Nhận xét.** Đương nhiên võ sĩ *Lê Ngọc Hoa* là người đăng quang trong trận đấu này.

*NGUYỄN MINH HÀ*
