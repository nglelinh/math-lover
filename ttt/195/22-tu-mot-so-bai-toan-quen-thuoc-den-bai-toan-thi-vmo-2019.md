---
layout: ttt_article
title: "Từ một số bài toán quen thuộc đến bài toán thi VMO năm 2019 (Tiếp theo TTT2 số 194)"
slug: "22-tu-mot-so-bai-toan-quen-thuoc-den-bai-toan-thi-vmo-2019"
issue: "195"
order: 220
pages: "22–23"
section: "Dành cho các nhà toán học nhỏ"
author: "Nguyễn Đăng Khoa"
lang: vi
permalink: /ttt/195/22-tu-mot-so-bai-toan-quen-thuoc-den-bai-toan-thi-vmo-2019/
---

*Nguyễn Đăng Khoa — GV. THPT chuyên Hùng Vương, Phú Thọ*

*(Tiếp theo TTT2 số 194)*

**Bài toán 6.** Cho tam giác $$ABC$$, điểm $$P$$ nằm trong tam giác. Gọi giao điểm của $$AP, BP$$ và $$CP$$ với $$BC, CA$$ và $$AB$$ lần lượt là $$X, Y, Z$$. Chứng minh rằng

$$S_{XYZ} \le \frac{1}{4} S_{ABC}.$$

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/195/figures/tu-mot-so-bai-toan-quen-thuoc-den-bai-toan-thi-vmo-2019-fig1.svg" alt="Tam giác ABC với điểm P bên trong và tam giác X Y Z tạo bởi các đường AX, BY, CZ"><figcaption>Hình vẽ lời giải Bài toán 6.</figcaption></figure>

Đặt $$\frac{BX}{XC} = a$$, $$\frac{CY}{YA} = b$$, $$\frac{AZ}{ZB} = c$$.

Theo định lí Ceva cho tam giác $$ABC$$ ta có $$abc = 1$$.

Do đó điều cần chứng minh tương đương với

$$\begin{aligned}
\frac{S_{CXY} + S_{AYZ} + S_{BZX}}{S_{ABC}} &\ge \frac{3}{4} \\
\Leftrightarrow \frac{CX \cdot CY}{CB \cdot CA} + \frac{AY \cdot AZ}{AC \cdot AB} + \frac{BZ \cdot BX}{BA \cdot BC} &\ge \frac{3}{4} \\
\Leftrightarrow \frac{b}{(b + 1)(a + 1)} + \frac{c}{(c + 1)(b + 1)} + \frac{a}{(a + 1)(c + 1)} &\ge \frac{3}{4} \\
\Leftrightarrow \frac{b(c + 1) + c(a + 1) + a(b + 1)}{(a + 1)(b + 1)(c + 1)} &\ge \frac{3}{4} \\
\Leftrightarrow ab + bc + ca + a + b + c &\ge 6. \quad (1)
\end{aligned}$$

Áp dụng bất đẳng thức AM-GM ta có

$$ab + bc + ca + a + b + c \ge 3\sqrt[3]{a^2b^2c^2} + 3\sqrt[3]{abc} = 6 \quad (\text{vì } abc = 1).$$

Do đó $$(1)$$ đúng. Suy ra đpcm.

Đẳng thức xảy ra khi $$P$$ là trọng tâm tam giác $$ABC$$.

**Bài toán 7.** Cho tam giác $$ABC$$, lấy các điểm $$M, N, P$$ lần lượt thuộc các cạnh $$BC, CA, AB$$ của tam giác. Chứng minh rằng các đường tròn $$(ANP), (BPM), (CMN)$$ cùng đi qua một điểm.

**Lời giải.**

<figure class="ttt-figure"><img src="/public/ttt/195/figures/tu-mot-so-bai-toan-quen-thuoc-den-bai-toan-thi-vmo-2019-fig2.svg" alt="Tam giác ABC với ba đường tròn (ANP), (BPM), (CMN) đồng quy tại điểm K"><figcaption>Hình vẽ lời giải Bài toán 7 (điểm Miquel \(K\)).</figcaption></figure>

Gọi $$K$$ là giao điểm thứ hai khác $$N$$ của hai đường tròn $$(ANP)$$ và $$(CMN)$$.

Áp dụng tính chất của tứ giác nội tiếp ta có

$$\widehat{BPK} = \widehat{ANK} = \widehat{KMC}.$$

Suy ra $$\widehat{BPK} + \widehat{KMB} = 180^\circ$$.

Do đó $$K$$ thuộc đường tròn $$(BPM)$$.

*Sau đây là bài toán 4 trong kì thi VMO 2019.*

**Bài toán 8.** Cho tam giác $$ABC$$ có tâm đường tròn nội tiếp là $$I$$ và trực tâm $$H$$. Trên các tia $$AB, AC, BC, BA, CA, CB$$ lần lượt lấy các điểm $$A_1, A_2, B_1, B_2, C_1, C_2$$ sao cho $$AA_1 = AA_2 = BC$$, $$BB_1 = BB_2 = AC$$, $$CC_1 = CC_2 = AB$$. Gọi $$A', B', C'$$ lần lượt là giao điểm của các cặp đường thẳng $$(B_1B_2, C_1C_2)$$; $$(C_1C_2, A_1A_2)$$; $$(A_1A_2, B_1B_2)$$.

a) Chứng minh rằng diện tích tam giác $$A'B'C'$$ không vượt quá diện tích tam giác $$ABC$$.

b) Gọi $$J$$ là tâm đường tròn ngoại tiếp tam giác $$A'B'C'$$. Các đường thẳng $$AJ, BJ, CJ$$ lần lượt cắt $$BC, CA, AB$$ theo thứ tự tại $$R, S, T$$. Gọi $$K$$ là điểm chung của các đường tròn ngoại tiếp các tam giác $$AST, BTR, CRS$$. Giả sử tam giác $$ABC$$ không cân, chứng minh rằng tứ giác $$IHJK$$ là hình bình hành.

**Lời giải.**

a)

<figure class="ttt-figure"><img src="/public/ttt/195/figures/tu-mot-so-bai-toan-quen-thuoc-den-bai-toan-thi-vmo-2019-fig3.svg" alt="Hình vẽ lời giải Bài toán 8a với tam giác ABC, tam giác anti-median XYZ và đường tròn (A'B'C')"><figcaption>Hình vẽ lời giải Bài toán 8a (VMO 2019).</figcaption></figure>

Từ $$B$$ kẻ đường thẳng song song với $$AC$$ cắt $$A_1A_2$$ tại $$B''$$.

Theo định lí Thales ta có

$$\frac{BA_1}{BB''} = \frac{AA_1}{AA_2} = 1 \Rightarrow BA_1 = BB''.$$

Mà $$BA_1 = BC_1 = BC - AB$$ nên tam giác $$BB''C_1$$ cân tại $$B$$ và $$BB'' \parallel AC$$ nên ba điểm $$B'', C_1, C_2$$ thẳng hàng, từ đó ta có $$B' \equiv B'' \Rightarrow BB' \parallel AC$$.

Chứng minh tương tự ta có $$CC' \parallel AB$$; $$AA' \parallel BC$$.

Như vậy ta có $$\triangle XYZ$$ là tam giác *Anti-median* của $$\triangle ABC$$.

Ta có

$$\widehat{A'C_1B_1} = 90^\circ - \frac{\widehat{ACB}}{2}; \quad \widehat{A'B_1C_1} = 90^\circ - \frac{\widehat{ABC}}{2}$$

$$\Rightarrow \widehat{B'A'C'} = 90^\circ - \frac{\widehat{BAC}}{2} = \widehat{AA_2A_1} = \widehat{C'B'X}.$$

Suy ra $$XZ$$ là tiếp tuyến của đường tròn $$(A'B'C')$$. Chứng minh tương tự ta được $$XY, YZ$$ là các tiếp tuyến của đường tròn $$(A'B'C')$$.

Suy ra đường tròn $$(A'B'C')$$ là đường tròn nội tiếp tam giác $$XYZ$$.

Theo bài toán 2 thì $$XA', YB', ZC'$$ đồng quy.

Áp dụng bài toán 6 ta thu được

$$S_{ABC} = \frac{S_{XYZ}}{4} \ge S_{A'B'C'}.$$

Vậy diện tích tam giác $$A'B'C'$$ không vượt quá diện tích tam giác $$ABC$$.

b)

<figure class="ttt-figure"><img src="/public/ttt/195/figures/tu-mot-so-bai-toan-quen-thuoc-den-bai-toan-thi-vmo-2019-fig4.svg" alt="Hình vẽ lời giải Bài toán 8b với các tâm bàng tiếp Ia, Ib, Ic, điểm Nagel J, trực tâm H, tâm O, I và điểm K"><figcaption>Hình vẽ lời giải Bài toán 8b (VMO 2019).</figcaption></figure>

Gọi $$I_a, I_b, I_c$$ lần lượt là tâm đường tròn bàng tiếp đối diện góc $$A, B$$ và $$C$$ của tam giác $$ABC$$.

Ta thấy $$J$$ là tâm đường tròn nội tiếp của tam giác $$XYZ$$ nên theo bài toán 4 thì $$J$$ là điểm Nagel của tam giác $$ABC$$, từ đó $$R, S, T$$ lần lượt là hình chiếu của $$I_a, I_b, I_c$$ lên các cạnh $$BC, CA, AB$$.

Bây giờ ta gọi $$K'$$ là điểm đối xứng của $$I$$ qua $$O$$ và $$W$$ là điểm chính giữa của cung $$BC$$ không chứa điểm $$A$$ của đường tròn $$(O)$$, khi đó $$W$$ là trung điểm của $$II_a$$ nên $$K'I_a$$ vuông góc với $$BC$$ tại $$R$$ hay $$\widehat{K'RC} = 90^\circ$$.

Tương tự ta có $$\widehat{K'SC} = 90^\circ \Rightarrow K' \in (CRS)$$.

*(Xem tiếp trang 14)*

*(Tiếp theo trang 23 — đăng tại trang 14)*

Chứng minh tương tự ta có

$$
K' \in (AST); \quad K' \in (BTR) \Rightarrow K \equiv K'
$$

(bởi theo bài toán 7 thì cách xác định điểm $$K$$ là duy nhất).

Ta gọi $$G$$ là trọng tâm tam giác $$ABC$$.

Áp dụng bài toán 1 và bài toán 5 ta có $$I, G, J$$ thẳng hàng và $$H, G, O$$ thẳng hàng và ta có

$$
\frac{GJ}{GI} = \frac{GH}{GO} = 2 \Rightarrow HJ \parallel OI; \quad HJ = 2OI = IK.
$$

Từ đó suy ra tứ giác $$HIKJ$$ là hình bình hành.

**Bình luận.** *Bài toán này khá lạ và khó đối với các thí sinh dự thi, đặc biệt là khi trong phòng thi chỉ có công cụ vẽ hình bằng tay nhưng thực chất là xoay quanh các tính chất cơ bản của đường tròn nội tiếp, đường tròn bàng tiếp, điểm Nagel,... Dưới con mắt của các bạn học sinh THPT sau khi đọc lời giải bằng Vecto, phép vị tự,... thì thấy khá ngắn gọn nhưng với các bạn học sinh THCS đọc lời giải trên thì chắc hẳn các bạn thấy từ rất nhiều bài toán nhỏ để đi đến bài toán thi VMO 2019. Bài viết này không nhằm khuyến khích các bạn giải các bài toán khó dành cho bậc THPT mà mục đích của bài viết này là giúp các bạn biết thêm các tính chất, các bổ đề hay trong hình học qua đó giúp các bạn học sinh có thêm niềm đam mê khi giải toán, để trong tương lai không xa các bạn sẽ trở thành các học sinh giỏi môn Toán.*
