---
layout: ttt_article
title: "Đường thẳng Simson trong tam giác"
slug: "04-duong-thang-simson-trong-tam-giac"
section: "Giải toán thế nào?"
author: "ThS. Nguyễn Bá Đang (Tư vấn chương trình phát triển giáo dục Trung học của Bộ GD&ĐT)"
issue: 119
month: 1
year: 2013
magazine_pages: "6–7, 3"
lang: vi
permalink: /ttt/119/04-duong-thang-simson-trong-tam-giac/
---

Robert Simson là một nhà toán học người Scotland, giáo sư toán học của Đại học Glasgow (1687–1768). Bài viết giới thiệu định lí mang tên ông và các ví dụ minh họa.

## 1. Đường thẳng Simson

**Bài toán 1.** Cho $$\triangle ABC$$ nội tiếp đường tròn $$(O)$$. $$M$$ là điểm tùy ý trên đường tròn $$(O)$$. Gọi $$D, E, H$$ thứ tự là hình chiếu vuông góc của $$M$$ trên các đường thẳng $$BC, CA, AB$$. Chứng minh rằng $$D, E, H$$ thẳng hàng.

![Bài toán 1 Đường thẳng Simson](/public/ttt/119/figures/fig-04-simson-bt1.svg)

**Lời giải.** Không mất tính tổng quát giả sử $$M$$ thuộc cung $$BC$$ không chứa điểm $$A$$.

Ta có $$MD \perp BC, \; ME \perp AC$$ nên $$M, D, E, C$$ cùng nằm trên một đường tròn, suy ra:

$$\widehat{EMC} = \widehat{EDC}. \qquad (1)$$

Tương tự, từ $$MH \perp AB, \; MD \perp BC$$ suy ra:

$$\widehat{HMB} = \widehat{HDB}. \qquad (2)$$

Tứ giác $$ABMC$$ nội tiếp nên $$\widehat{MBH} = \widehat{MCA}$$. Mà $$\widehat{MBH} + \widehat{HMB} = 90^\circ = \widehat{MCA} + \widehat{EMC}$$, suy ra:

$$\widehat{HMB} = \widehat{EMC}. \qquad (3)$$

Từ $$(1), (2), (3)$$ suy ra $$\widehat{HDB} = \widehat{EDC}$$ nên các điểm $$H, D, E$$ thẳng hàng.

Đường thẳng đi qua ba điểm $$D, H, E$$ gọi là *đường thẳng Simson* của $$\triangle ABC$$ ứng với điểm $$M$$ (hay đường thẳng Wallace).

**Bài toán 2.** Cho $$\triangle ABC$$ và một điểm $$M$$. Gọi $$D, E, H$$ tương ứng là hình chiếu vuông góc của $$M$$ trên các đường thẳng $$BC, CA, AB$$. Biết rằng ba điểm $$D, E, H$$ thẳng hàng. Chứng minh $$M$$ nằm trên đường tròn ngoại tiếp $$\triangle ABC$$.

![Bài toán 2 Đường thẳng Simson](/public/ttt/119/figures/fig-04-simson-bt2.svg)

**Lời giải.** Không mất tổng quát xét trường hợp điểm $$M$$ nằm trong $$\widehat{BAC}$$. Tương tự như trên ta có $$\widehat{HMB} = \widehat{HDB}$$ và $$\widehat{EDC} = \widehat{EMC}$$.

Ta lại có $$\widehat{HDB} = \widehat{EDC}$$ (đối đỉnh) nên $$\widehat{HMB} = \widehat{EMC}$$.

Tứ giác $$AHME$$ nội tiếp nên $$\widehat{A} + \widehat{EMH} = 180^\circ$$. Do đó:

$$\widehat{A} + \widehat{BMC} = \widehat{A} + \widehat{EMB} + \widehat{EMC} = \widehat{A} + \widehat{EMB} + \widehat{BMH} = \widehat{A} + \widehat{EMH} = 180^\circ.$$

Suy ra tứ giác $$ABMC$$ nội tiếp, tức là $$M$$ nằm trên đường tròn ngoại tiếp $$\triangle ABC$$.

**Kết luận:** Điều kiện cần và đủ để điểm $$M$$ nằm trên đường tròn ngoại tiếp $$\triangle ABC$$ là ba hình chiếu vuông góc $$D, E, H$$ của $$M$$ trên $$BC, CA, AB$$ thẳng hàng.

## 2. Các ví dụ minh họa

**Ví dụ 1.** Cho $$\triangle ABC$$, gọi $$O$$ là tâm đường tròn ngoại tiếp tam giác. Gọi $$D$$ là điểm đối xứng với $$A$$ qua $$O$$. Chứng minh rằng: Đường thẳng Simson của $$\triangle ABC$$ ứng với điểm $$A$$ là đường cao hạ từ đỉnh đó, ứng với điểm $$D$$ là cạnh $$BC$$. *(Bạn đọc tự giải bài toán này).*

![Ví dụ 1](/public/ttt/119/figures/fig-04-simson-vd1.svg)

**Ví dụ 2.** Nếu $$M$$ và $$N$$ là các điểm thuộc đường tròn $$(O)$$ ngoại tiếp $$\triangle ABC$$ thì góc giữa hai đường thẳng Simson ứng với điểm $$M$$ và $$N$$ bằng nửa số đo cung nhỏ $$MN$$. Đặc biệt nếu $$M$$ và $$N$$ đối xứng với nhau qua $$O$$ thì các đường thẳng Simson của chúng vuông góc với nhau tại một điểm trên đường tròn Euler của $$\triangle ABC$$.

![Ví dụ 2](/public/ttt/119/figures/fig-04-simson-vd2.svg)

**Lời giải.** Tứ giác $$AEMH$$ nội tiếp nên:

$$\widehat{AEH} = \widehat{AMH} = 90^\circ - \widehat{MAC}. \qquad (1)$$

Tứ giác $$BFNK$$ nội tiếp nên:

$$\widehat{BFK} = \widehat{BNK} = 90^\circ - \widehat{CBN}. \qquad (2)$$

Cộng theo vế $$(1)$$ và $$(2)$$ ta được:

$$\widehat{AEH} + \widehat{BFK} = 180^\circ - \widehat{MAC} - \widehat{CBN} \implies \widehat{EPF} = \widehat{MAC} + \widehat{CBN} = \frac{1}{2}\text{sđ}\widehat{MN}.$$

Vậy đường thẳng $$ED$$ và đường thẳng $$FI$$ tạo với nhau một góc bằng nửa $$\text{sđ}\widehat{MN}$$.

**Ví dụ 3.** Cho đường tròn $$(O)$$ đường kính $$AB$$, $$C$$ là điểm trên đường tròn. Tia phân giác của $$\widehat{ACB}$$ cắt đường tròn $$(O)$$ tại $$M$$. Gọi $$H, K$$ theo thứ tự là hình chiếu vuông góc của $$M$$ trên đường thẳng $$BC, CA$$. Chứng minh rằng ba điểm $$O, K, H$$ thẳng hàng.

![Ví dụ 3](/public/ttt/119/figures/fig-04-simson-vd3.svg)

**Lời giải.** Vì $$CM$$ là phân giác của $$\widehat{ACB}$$ nên $$\widehat{MA} = \widehat{MB} \implies MO \perp AB$$. Theo giả thiết $$MH \perp BC, \; MK \perp CA$$. Theo bài toán 1 thì ba điểm $$H, O, K$$ thẳng hàng.

**Ví dụ 4.** *(Olympic Toán Nhật Bản 1996)* Cho $$\triangle ABC$$, $$M$$ là điểm trên đường tròn ngoại tiếp tam giác. Gọi $$K, P, Q$$ lần lượt là các điểm đối xứng của $$M$$ qua $$BC, CA, AB$$. Chứng minh rằng các điểm $$P, K, Q$$ nằm trên một đường thẳng và đường thẳng đó luôn đi qua một điểm cố định không phụ thuộc vào vị trí của điểm $$M$$ thay đổi trên đường tròn ngoại tiếp $$\triangle ABC$$.

![Ví dụ 4](/public/ttt/119/figures/fig-04-simson-vd4.svg)

**Lời giải.** Gọi $$D, E, F$$ lần lượt là giao điểm tương ứng của $$MK, MP, MQ$$ với $$BC, CA, AB$$. Ta có $$MD \perp BC, \; ME \perp AC, \; MF \perp AB \implies D, E, F$$ thẳng hàng. Mặt khác $$MD = DK, \; ME = EP, \; MF = FQ$$ nên $$EF$$ và $$FD$$ thứ tự là đường trung bình của $$\triangle MPQ$$ và $$\triangle MQK$$, suy ra $$EF \parallel PQ$$ và $$FD \parallel QK$$. Vậy ba điểm $$P, K, Q$$ thẳng hàng.

Gọi $$H$$ là trực tâm $$\triangle ABC$$ và $$I, J$$ thứ tự là điểm đối xứng của $$H$$ qua $$AC$$ và $$AB$$. Khi đó $$I, J$$ thuộc đường tròn ngoại tiếp $$\triangle ABC$$. Ta thấy các tứ giác $$MHIP, MHJQ$$ là các hình thang cân. Suy ra $$\widehat{QHJ} = \widehat{MJH} = \widehat{MAC}$$ và $$\widehat{PHI} = \widehat{MIH} = \widehat{MAB}$$. Do đó:

$$\widehat{QHJ} + \widehat{PHI} + \widehat{IHJ} = \widehat{MAC} + \widehat{MAB} + \widehat{IHJ} = \widehat{BAC} + \widehat{IHJ} = 180^\circ.$$

Vậy ba điểm $$P, Q, H$$ thẳng hàng, tức đường thẳng $$PQ$$ luôn đi qua trực tâm $$H$$ của $$\triangle ABC$$ (*đường thẳng Steiner*).

**Ví dụ 5.** *(Vô địch Mỹ năm 1979)* Cho $$\triangle ABC$$ nội tiếp đường tròn $$(O)$$. $$M$$ là điểm thuộc cung $$BC$$ không chứa điểm $$A$$. Gọi $$D, E, H$$ thứ tự là hình chiếu vuông góc của $$M$$ trên các cạnh $$BC, CA, AB$$. Chứng minh rằng:

$$\frac{BC}{MD} = \frac{CA}{ME} + \frac{AB}{MH}.$$

![Ví dụ 5](/public/ttt/119/figures/fig-04-simson-vd5.svg)

**Lời giải.** Theo bài toán 1 thì ba điểm $$H, D, E$$ thẳng hàng và $$\widehat{MEH} = \widehat{MCB}, \; \widehat{MHE} = \widehat{MBC} \implies \triangle MEH \sim \triangle MCB\text{ (g.g)}$$. Kẻ $$MI \perp HE$$ suy ra:

$$\frac{BC}{MD} = \frac{HE}{MI}. \qquad (1)$$

Ta lại có $$\widehat{MHD} = \widehat{MBC} = \widehat{MAC}$$, $$\widehat{MDH} = \widehat{MBH} = \widehat{MCA} \implies \triangle MHD \sim \triangle MAC\text{ (g.g)}$$:

$$\frac{AC}{ME} = \frac{HD}{MI}. \qquad (2)$$

Mặt khác $$\widehat{MDE} + \widehat{MCA} = 180^\circ = \widehat{MBA} + \widehat{MCA} \implies \widehat{MDE} = \widehat{MBA} \implies \triangle MED \sim \triangle MAB\text{ (g.g)}$$:

$$\frac{AB}{MH} = \frac{ED}{MI}. \qquad (3)$$

Cộng theo vế của $$(2)$$ và $$(3)$$ ta được:

$$\frac{AC}{ME} + \frac{AB}{MH} = \frac{HD + DE}{MI} = \frac{HE}{MI}. \qquad (4)$$

Từ $$(1)$$ và $$(4)$$ suy ra $$\dfrac{BC}{MD} = \dfrac{CA}{ME} + \dfrac{AB}{MH}$$. Đặc biệt nếu $$\triangle ABC$$ đều thì $$\dfrac{1}{ME} + \dfrac{1}{MH} = \dfrac{1}{MD}$$. *(Kì sau đăng tiếp).*
