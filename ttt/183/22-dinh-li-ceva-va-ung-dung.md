---
layout: ttt_article
title: "Định lí Ceva và ứng dụng"
slug: "dinh-li-ceva-va-ung-dung"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Đậu Công Nho (GV. THCS Cao Xuân Huy, Diễn Châu, Nghệ An)"
issue: "183"
month: 4
year: 2018
pages: "22-23"
magazine_pages: "22-23"
order: 220
lang: vi
permalink: /ttt/183/dinh-li-ceva-va-ung-dung/
---

*Có nhiều bài toán hình học nếu sử dụng định lí Ceva thì ta sẽ tìm được rất nhanh lời giải. Bài viết này tôi xin giới thiệu một số bài toán mà trong lời giải có sử dụng định lí Ceva.*

**Định lí Ceva.** Xét ba điểm $$A', B', C'$$ lần lượt thuộc ba cạnh $$BC, CA, AB$$ của tam giác $$ABC$$. Khi đó $$AA', BB', CC'$$ đồng quy khi và chỉ khi

$$\frac{A'B}{A'C} \cdot \frac{B'C}{B'A} \cdot \frac{C'A}{C'B} = 1.$$

*Bạn đọc tự chứng minh (Hướng dẫn: Qua $$A$$ kẻ đường thẳng song song với $$BC$$, cắt các tia $$BB'$$ và $$CC'$$ thứ tự tại $$M$$ và $$N$$. Xét các tam giác đồng dạng).*

<figure class="ttt-figure">
  <img src="/public/ttt/183/figures/dinh-li-ceva-va-ung-dung-fig1.svg" alt="Hình vẽ hướng dẫn chứng minh định lí Ceva">
  <figcaption>Hình vẽ hướng dẫn chứng minh định lí Ceva</figcaption>
</figure>

*Ta áp dụng định lí Ceva để giải một số bài toán sau đây.*

### Bài toán 1

Giả sử tam giác $$ABC$$ có đường cao $$AH$$, đường phân giác $$CD$$, đường trung tuyến $$BM$$ đồng quy tại $$I$$. Chứng minh rằng $$\dfrac{HB}{HC} = \dfrac{BC}{AC}$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/183/figures/dinh-li-ceva-va-ung-dung-fig2.svg" alt="Tam giác ABC có đường cao AH, phân giác CD, trung tuyến BM đồng quy">
  <figcaption>Hình vẽ Bài toán 1</figcaption>
</figure>

Tam giác $$ABC$$ có $$AH, BM, CD$$ đồng quy.

Theo định lí Ceva ta có

$$\frac{HB}{HC} \cdot \frac{MC}{MA} \cdot \frac{DA}{DB} = 1.$$

Ta lại có $$\dfrac{MC}{MA} = 1$$ (vì $$BM$$ là đường trung tuyến).

Mà $$\dfrac{DA}{DB} = \dfrac{AC}{BC}$$ (Tính chất đường phân giác của tam giác).

Suy ra

$$\frac{HB}{HC} \cdot \frac{AC}{BC} = 1 \Rightarrow \frac{HB}{HC} = \frac{BC}{AC}.$$

### Bài toán 2

Cho tam giác $$ABC$$ ($$AB > BC$$). Kẻ đường phân giác $$BE$$, đường trung tuyến $$BD$$. Qua $$C$$ kẻ đường thẳng vuông góc với $$BE$$ tại $$F$$, cắt $$AB$$ và $$BD$$ lần lượt tại $$K$$ và $$G$$. Chứng minh rằng $$GE \parallel BC$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/183/figures/dinh-li-ceva-va-ung-dung-fig3.svg" alt="Hình vẽ Bài toán 2 chứng minh GE song song BC">
  <figcaption>Hình vẽ Bài toán 2</figcaption>
</figure>

Vì $$BF$$ vừa là đường phân giác vừa là đường cao của $$\triangle KBC$$ nên $$BF$$ cũng là đường trung tuyến của $$\triangle KBC$$, suy ra $$FC = FK$$.

Ta lại có $$D$$ là trung điểm của $$AC$$ nên $$DF$$ là đường trung bình của $$\triangle AKC$$, suy ra $$DF \parallel AK$$. Gọi $$M$$ là giao điểm của $$DF$$ và $$BC$$.

Vì $$DM \parallel AB$$ và $$AD = DC$$ nên $$MB = MC$$. $$(1)$$

Xét $$\triangle BCD$$ có $$BE, CG, DM$$ đồng quy tại $$F$$, theo định lí Ceva ta có

$$\frac{GB}{GD} \cdot \frac{ED}{EC} \cdot \frac{MC}{MB} = 1. \quad (2)$$

Từ $$(1)$$ và $$(2)$$ suy ra

$$\frac{GB}{GD} \cdot \frac{ED}{EC} = 1 \Rightarrow \frac{GB}{GD} = \frac{EC}{ED}$$

$$\Rightarrow GE \parallel BC$$ (theo định lí Thales đảo).

### Bài toán 3

Cho tam giác $$ABC$$ vuông tại $$A$$, đường cao $$AH$$. Vẽ về phía ngoài tam giác $$ABC$$ các tam giác vuông cân $$ABD$$ và $$ACE$$ sao cho $$BA = BD$$ và $$CA = CE$$. Chứng minh rằng $$AH, BE, CD$$ đồng quy.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/183/figures/dinh-li-ceva-va-ung-dung-fig4.svg" alt="Tam giác vuông ABC và hai tam giác vuông cân ABD, ACE dựng ra ngoài">
  <figcaption>Hình vẽ Bài toán 3</figcaption>
</figure>

Gọi $$M$$ là giao điểm của $$AB$$ và $$CD$$, $$N$$ là giao điểm của $$AC$$ và $$BE$$.

Theo định lí Thales ta có

$$\frac{AM}{MB} = \frac{AC}{BD} = \frac{AC}{AB} \quad (\text{vì } AC \parallel BD).$$

$$\frac{NC}{AN} = \frac{CE}{AB} = \frac{AC}{AB} \quad (\text{vì } AB \parallel CE).$$

Vì $$\triangle ABH \sim \triangle CBA$$ nên $$AB^2 = BH \cdot BC$$.

Vì $$\triangle ACH \sim \triangle BCA$$ nên $$AC^2 = CH \cdot BC$$.

Suy ra

$$\frac{AB^2}{AC^2} = \frac{BH \cdot BC}{CH \cdot BC} = \frac{BH}{CH}.$$

Do đó

$$\frac{MA}{MB} \cdot \frac{HB}{HC} \cdot \frac{NC}{NA} = \frac{AC}{AB} \cdot \frac{AB^2}{AC^2} \cdot \frac{AC}{AB} = 1.$$

Theo định lí Ceva thì $$AH, BE, CD$$ đồng quy.

### Bài toán 4

Cho tam giác $$ABC$$, trên đường trung tuyến $$AD$$ lấy một điểm $$O$$. Tia $$CO$$ cắt $$AB$$ tại $$M$$, tia $$BO$$ cắt $$AC$$ tại $$N$$. Chứng minh rằng $$MN \parallel BC$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/183/figures/dinh-li-ceva-va-ung-dung-fig5.svg" alt="Tam giác ABC có trung tuyến AD, điểm O trên AD và các điểm M, N">
  <figcaption>Hình vẽ Bài toán 4 và Bài toán 5</figcaption>
</figure>

Xét $$\triangle ABC$$ có $$AD, BN, CM$$ đồng quy tại $$O$$.

Theo định lí Ceva ta có $$\dfrac{MA}{MB} \cdot \dfrac{DB}{DC} \cdot \dfrac{NC}{NA} = 1$$.

Mà $$BD = DC$$ nên $$\dfrac{AM}{MB} \cdot \dfrac{CN}{NA} = 1$$.

Suy ra $$\dfrac{AM}{MB} = \dfrac{AN}{NC} \Rightarrow MN \parallel BC$$ (theo định lí Thales đảo).

### Bài toán 5

Cho tam giác $$ABC$$, lấy các điểm $$M, N$$ và $$D$$ lần lượt trên các cạnh $$AB, AC, BC$$ sao cho $$MN \parallel BC$$, $$BD = DC$$. Chứng minh ba đường thẳng $$AD, BN, CM$$ đồng quy.

**Lời giải.** Xem hình ở bài toán 4.

Vì $$MN \parallel BC$$, theo định lí Thales ta có

$$\frac{MA}{MB} = \frac{NA}{NC} \Rightarrow \frac{MA}{MB} \cdot \frac{DB}{DC} \cdot \frac{NC}{NA} = \frac{DB}{DC} = 1.$$

Theo định lí Ceva thì $$AD, BN, CM$$ đồng quy.

### Các bạn hãy giải các bài toán sau nhé

**Bài 1.** Từ một điểm $$O$$ nằm trong tam giác $$ABC$$, kẻ các đường thẳng $$MN \parallel AB$$, $$EF \parallel BC$$, $$KG \parallel AC$$ ($$G, E$$ thuộc $$AB$$; $$N, K$$ thuộc $$BC$$; $$M, F$$ thuộc $$AC$$). Chứng minh rằng $$OE \cdot OM \cdot OK = OF \cdot ON \cdot OG$$.

**Bài 2.** Trên ba cạnh $$AB, BC, CA$$ của tam giác $$ABC$$ thứ tự lấy các điểm $$D, E, F$$ sao cho $$AE, BF, CD$$ đồng quy tại điểm $$O$$. Đường thẳng kẻ qua $$O$$ song song với $$AC$$ cắt các đường thẳng $$EF$$ và $$DF$$ lần lượt tại $$M$$ và $$N$$. Chứng minh rằng $$OM = ON$$.

**Bài 3.** Cho tam giác nhọn $$ABC$$, đường cao $$AH$$. Trên cạnh $$AB$$ và $$AC$$ thứ tự lấy các điểm $$M$$ và $$N$$ sao cho $$HA$$ là tia phân giác của góc $$MHN$$. Chứng minh rằng $$AH, BN, CM$$ đồng quy.
