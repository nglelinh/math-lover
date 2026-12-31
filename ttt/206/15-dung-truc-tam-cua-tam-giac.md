---
layout: ttt_article
title: "Dựng trực tâm của tam giác"
issue: "206"
order: 150
pages: "15"
section: "Compa vui... tính"
author: "Đoàn Văn Trúc, Vũ Đình Hòa"
---

## Kì này: Dựng trực tâm của tam giác

**Bài toán.** Cho tam giác $$ABC$$ có ba góc nhọn nội tiếp đường tròn tâm $$O$$ bán kính $$R$$. Chỉ dùng compa, hãy dựng trực tâm của tam giác $$ABC$$.

*Đoàn Văn Trúc (Trường THCS Nguyễn Trãi, Mộ Đức, Quảng Ngãi)*

## Kết quả (TTT2 số 203): Trung điểm và trung trực

**Lời giải.** Cả hai bạn đều nói đúng.

Ta sẽ chứng minh trung trực của $$DE$$ luôn đi qua tâm $$O$$ của đường tròn ngoại tiếp tam giác $$ABC$$ và trung điểm $$I$$ của $$DE$$ luôn nằm trên đường trung bình $$MN$$ của tam giác $$ABC$$ (xem hình vẽ).

<figure class="ttt-figure">
  <img src="/public/ttt/206/figures/dung-truc-tam-cua-tam-giac-fig1.svg" alt="Đường tròn ngoại tiếp tam giác ABC với đường trung bình MN và đoạn DE có trung điểm I">
  <figcaption>Hình vẽ minh họa lời giải bài toán <em>Trung điểm và trung trực</em>.</figcaption>
</figure>

Thật vậy, gọi $$M, N$$ lần lượt là trung điểm của $$AB, AC$$.

Do $$AD + AE = AB$$ nên ta có

$$NE = MD = \frac{AB}{2} - AE.$$

Xét $$\triangle ONE$$ và $$\triangle OMD$$ có $$ON = OM$$, $$\widehat{ONE} = \widehat{OMD} = 90^\circ$$, $$NE = MD$$.

Suy ra $$\triangle ONE = \triangle OMD$$ (c.g.c).

Do đó $$OE = OD$$ và $$\widehat{EON} = \widehat{DOM}$$.

Mặt khác, gọi $$I$$ là trung điểm của $$DE$$. Ta có $$\widehat{OIE} = \widehat{ONE} = 90^\circ$$.

Suy ra tứ giác $$OIEN$$ nội tiếp đường tròn đường kính $$OE$$ nên $$\widehat{EIN} = \widehat{EON}$$ (cùng chắn cung $$NE$$).

Tương tự, tứ giác $$OIMD$$ nội tiếp đường tròn đường kính $$OD$$ nên $$\widehat{DIM} = \widehat{DOM}$$ (cùng chắn cung $$MD$$).

Mà $$\widehat{EON} = \widehat{DOM} \Rightarrow \widehat{EIN} = \widehat{DIM}$$.

Suy ra $$I, M, N$$ thẳng hàng.

Vậy trung điểm $$I$$ của $$DE$$ luôn di chuyển trên $$MN$$ cố định.

Lại có, tứ giác $$OIEN$$ và tứ giác $$OIMD$$ nội tiếp nên $$\widehat{IOE} = \widehat{INE} = \widehat{ACB}$$, $$\widehat{IOD} = \widehat{IMA} = \widehat{ABC}$$.

Suy ra

$$\widehat{EAD} + \widehat{EOD} = \widehat{EAD} + \widehat{IOE} + \widehat{IOD} = \widehat{BAC} + \widehat{ACB} + \widehat{ABC} = 180^\circ.$$

Do đó tứ giác $$AEOD$$ nội tiếp.

Vậy đường trung trực của $$DE$$ đi qua điểm $$O$$ cố định và $$O$$ thuộc đường tròn đi qua ba điểm $$A, D, E$$.

**Nhận xét.** Các bạn sau đây có lời giải đúng được thưởng kì này: *Trần Minh Hoàng*, 7E, THCS Nguyễn Trãi, Nghi Xuân, **Hà Tĩnh**; *Nguyễn Phạm Thanh Nga*, 9A3, THCS Lâm Thao, Lâm Thao, **Phú Thọ**; *Ngô Thị An Bình*, 8E, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Nguyễn Trung Kiên*, 8A1, *Lê Đăng Quang*, 9A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**.

*Vũ Đình Hòa*
