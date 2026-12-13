---
layout: ttt_article
title: "Khai thác từ một bài toán về hình vuông"
issue: "192-193"
section: "Khám phá"
author: "Vũ Công Minh (GV. THCS Hồng Bàng, Hải Phòng)"
pages: "52-53"
order: 520
---

Việc tìm tòi, phát triển một bài toán hình học là điều rất cần thiết với mỗi người học toán. Bài viết này giới thiệu một số bài toán khai thác từ một bài toán gốc.

**Bài toán 1.** Cho hình vuông $$ABCD$$. Gọi $$O$$ là giao điểm của $$AC$$ và $$BD$$. Trên các đoạn thẳng $$BC$$ và $$CD$$ lần lượt lấy các điểm $$G$$ và $$H$$ sao cho $$\widehat{GOH} = 45^\circ$$. Gọi $$M$$ là trung điểm của $$AB$$. Chứng minh rằng $$AH \parallel GM$$.

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/khai-thac-tu-mot-bai-toan-ve-hinh-vuong-fig1.svg" alt="Hình vuông ABCD tâm O, trung điểm M của AB, G trên BC, H trên CD với góc GOH = 45 độ" />
  <figcaption>Hình vẽ minh họa Bài toán 1</figcaption>
</figure>

**Lời giải.** Ta có

$$
\widehat{DOH} + \widehat{BOG} = 180^\circ - \widehat{GOH} = 135^\circ. \quad (1)
$$

$$
\widehat{BGO} + \widehat{BOG} = 180^\circ - \widehat{OBG} = 135^\circ. \quad (2)
$$

Từ (1), (2) suy ra $$\widehat{DOH} = \widehat{BGO}$$.

Suy ra $$\triangle DOH \sim \triangle BGO$$ (g.g)

$$
\Rightarrow \frac{DO}{BG} = \frac{DH}{BO} \Rightarrow DO \cdot BO = DH \cdot BG. \quad (3)
$$

Ta lại có $$AD \cdot MB = 2MB^2 = BO \cdot DO$$. (4)

Từ (3), (4) suy ra $$DH \cdot BG = AD \cdot MB$$

$$
\Rightarrow \frac{AD}{BG} = \frac{DH}{BM} \Rightarrow \triangle ADH \sim \triangle GBM \text{ (c.g.c)}
$$

$$\Rightarrow \widehat{DHA} = \widehat{BMG}$$. (5)

Ta có $$\widehat{DHA} = \widehat{BAH}$$ (hai góc so le trong). (6)

Từ (5) và (6) suy ra $$\widehat{DHA} = \widehat{BMG} \Rightarrow AH \parallel GM$$.

**Nhận xét.** *Từ bài toán 1, thay hình vuông $$ABCD$$ bằng hình thoi, ta được bài toán sau:*

**Bài toán 2.** Cho hình thoi $$ABCD$$ có $$\widehat{BAD} = 120^\circ$$. $$AC$$ cắt $$BD$$ tại $$O$$. Trên cạnh $$BC$$ lấy điểm $$G$$ ($$G$$ khác $$B$$). Trên cạnh $$AB$$ lấy điểm $$M$$ sao cho $$MB = 3MA$$. Đường thẳng qua $$A$$ song song với $$MG$$ cắt $$DC$$ tại $$H$$. Tính $$\widehat{GOH}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/khai-thac-tu-mot-bai-toan-ve-hinh-vuong-fig2.svg" alt="Hình thoi ABCD có góc BAD = 120 độ, tâm O, điểm M trên AB, G trên BC, H trên DC" />
  <figcaption>Hình vẽ minh họa Bài toán 2</figcaption>
</figure>

**Lời giải.** Hình thoi $$ABCD$$ có $$\widehat{BAD} = 120^\circ \Rightarrow \widehat{ABD} = 30^\circ$$

$$
\Rightarrow AO = \frac{AB}{2}, \quad BO = DO = \frac{\sqrt{3}AB}{2}
$$

$$
\Rightarrow AD \cdot MB = AB \cdot \frac{3}{4}AB = \frac{3AB^2}{4} = DO \cdot BO. \quad (1)
$$

Vì $$AH \parallel MG$$ nên $$\widehat{BMG} = \widehat{BAH} = \widehat{DHA}$$.

Suy ra $$\triangle ADH \sim \triangle GBM$$ (g.g)

$$
\Rightarrow \frac{AD}{GB} = \frac{DH}{MB} \Rightarrow AD \cdot MB = GB \cdot DH. \quad (2)
$$

Từ (1), (2) suy ra $$BO \cdot DO = GB \cdot DH$$

$$
\Rightarrow \frac{DO}{DH} = \frac{GB}{BO} \Rightarrow \triangle DOH \sim \triangle BGO \text{ (c.g.c)}
$$

$$
\Rightarrow \widehat{DOH} = \widehat{BGO} \Rightarrow \widehat{GOH} = 180^\circ - \widehat{DOH} - \widehat{BOG} = 180^\circ - \widehat{BGO} - \widehat{BOG} = \widehat{OBG} = 30^\circ.
$$

Vậy $$\widehat{GOH} = 30^\circ$$.

**Nhận xét.** *Bằng cách lật ngược vấn đề từ bài toán 1 ta có bài toán mới sau:*

**Bài toán 3.** Cho hình vuông $$ABCD$$. Gọi $$O$$ là giao điểm của $$AC$$ và $$BD$$. Gọi $$M$$ là trung điểm của $$AB$$. Trên đoạn thẳng $$BC$$ lấy điểm $$G$$ ($$G$$ khác $$B$$). Đường thẳng qua $$A$$ song song với $$MG$$ cắt $$DC$$ tại $$H$$. Tính $$\widehat{GOH}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/khai-thac-tu-mot-bai-toan-ve-hinh-vuong-fig3.svg" alt="Hình vuông ABCD tâm O, trung điểm M của AB, G trên BC với GB < GC, H nằm ngoài đoạn DC" />
  <figcaption>Hình vẽ minh họa Bài toán 3</figcaption>
</figure>

**Lời giải.** Vì $$M$$ là trung điểm của $$AB$$ nên ta có $$AD \cdot MB = BO \cdot DO$$. (1)

Vì $$AH \parallel GM$$ nên $$\widehat{DHA} = \widehat{MAH} = \widehat{BMG}$$.

Suy ra $$\triangle ADH \sim \triangle GBM$$ (g.g)

$$
\Rightarrow \frac{AD}{GB} = \frac{DH}{BM} \Rightarrow AD \cdot MB = GB \cdot DH. \quad (2)
$$

Từ (1), (2) suy ra $$BO \cdot DO = GB \cdot DH$$

$$
\Rightarrow \frac{DO}{GB} = \frac{DH}{BO} \Rightarrow \triangle DOH \sim \triangle BGO \text{ (c.g.c)}
$$

$$
\Rightarrow \widehat{DOH} = \widehat{BGO} \Rightarrow \widehat{GOH} = 180^\circ - \widehat{DOH} - \widehat{BOG} = 180^\circ - \widehat{BGO} - \widehat{BOG} = \widehat{OBG} = 45^\circ.
$$

Vậy $$\widehat{GOH} = 45^\circ$$.

**Nhận xét.** *Bài toán 3 ta lấy điểm $$G$$ sao cho $$GB < GC$$, $$G$$ ở vị trí khác so với bài toán 1 dẫn tới điểm $$H$$ nằm ngoài đoạn thẳng $$DC$$. Tuy nhiên các kết quả từ bài toán 1 vẫn không thay đổi. Từ bài toán 3, ta có bài toán sau:*

**Bài toán 4.** Cho tam giác $$ABC$$ nhọn có $$\widehat{ABC} = 45^\circ$$. Kẻ đường cao $$AH$$ ($$H \in BC$$). Gọi $$M, N$$ lần lượt là trung điểm của $$AB$$ và $$AC$$. Trên tia đối của tia $$MH$$ lấy điểm $$D$$ sao cho $$MD = MH$$. Đường thẳng qua $$N$$ và song song với $$CD$$ cắt $$AH$$ tại $$G$$. Tính $$\widehat{GMC}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/khai-thac-tu-mot-bai-toan-ve-hinh-vuong-fig4.svg" alt="Tam giác ABC có góc ABC = 45 độ, đường cao AH, hình vuông BDAH, đường thẳng PN song song CD cắt AH tại G" />
  <figcaption>Hình vẽ minh họa Bài toán 4</figcaption>
</figure>

**Lời giải.** Nối $$DA, DB$$.

Tứ giác $$BDAH$$ có $$AB$$ và $$DH$$ cắt nhau tại trung điểm mỗi đường nên $$BDAH$$ là hình bình hành.

Vì $$AH \perp BH$$ nên tứ giác $$BDAH$$ là hình chữ nhật.

Ta lại có $$\widehat{ABH} = 45^\circ$$ nên tứ giác $$BDAH$$ là hình vuông.

Đường thẳng $$GN$$ cắt đoạn $$AD$$ tại $$P$$.

$$GN \parallel DC$$ và $$N$$ là trung điểm của $$AC$$ nên $$P$$ là trung điểm của $$AD$$.

Chứng minh tương tự bài toán 2 ta được $$\widehat{GMC} = 45^\circ$$.

*Các bài toán sau được xây dựng từ một trong bốn bài toán nêu trên, xin dành cho bạn đọc tìm ra lời giải.*

**Bài toán 5.** Cho hình vuông $$ABCD$$. $$AC$$ cắt $$BD$$ tại $$O$$. Trên các đoạn thẳng $$BC$$ và $$CD$$ lần lượt lấy các điểm $$G$$ và $$H$$ sao cho $$\widehat{GOH} = 45^\circ$$. Qua $$G$$ kẻ đường thẳng song song với $$AH$$ cắt $$AB$$ tại $$M$$. Chứng minh rằng $$MA = MB$$.

**Bài toán 6.** Cho tam giác $$ABC$$ đều. Trên đường thẳng kẻ qua $$B$$ song song với $$AC$$ lấy điểm $$P$$ ($$P$$ và $$A$$ khác phía so với $$BC$$). Gọi $$M$$ là trung điểm của $$AB$$. Trên cạnh $$AC$$ lấy điểm $$N$$ sao cho $$CN = 3AN$$. Đường thẳng qua $$N$$ song song với $$AP$$ cắt $$BC$$ ở $$Q$$. Tính $$\widehat{PMQ}$$.

**Bài toán 7.** Cho hình thang $$ABCD$$ có $$AB = BD, \widehat{ABD} = 90^\circ$$. Gọi $$M$$ và $$N$$ lần lượt là trung điểm của $$AB$$ và $$AD$$. Đường thẳng qua $$M$$ song song với $$AC$$ cắt $$BD$$ tại $$G$$. Tính $$\widehat{GNC}$$.
