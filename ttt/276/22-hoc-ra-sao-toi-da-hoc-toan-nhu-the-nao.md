---
layout: ttt_article
title: "Tôi đã học toán như thế nào?"
issue: "276"
section: "Học ra sao?"
author: "Nguyễn Viết Chương"
pages: "22-23"
order: 220
permalink: /ttt/276/22-hoc-ra-sao-toi-da-hoc-toan-nhu-the-nao/
---

*NGUYỄN VIẾT CHƯƠNG (Hà Tĩnh)*

Khi còn là học sinh THCS, sau khi học về bài toán quỹ tích, tôi được biết rằng trong một số trường hợp tam giác có thể suy biến thành một đoạn thẳng. Khi đó tôi tự hỏi: trọng tâm của tam giác sẽ nằm ở đâu. Để trả lời câu hỏi này, tôi vẽ các tam giác cân có chiều cao giảm dần và nhận thấy trọng tâm của tam giác tiến dần về trung điểm của cạnh đáy. Từ đó tôi cho rằng, khi tam giác suy biến thành đoạn thẳng thì trọng tâm của tam giác cũng suy biến thành trung điểm của đoạn thẳng ấy.

Điều khiến tôi chú ý hơn là chiều ngược lại: khi một đoạn thẳng “mở rộng” thành tam giác thì trung điểm của đoạn thẳng đó trở thành trọng tâm của tam giác. Từ ý tưởng này, tôi liên hệ tới định lí ba đường trung tuyến trong tam giác.

Xét tam giác $$ABC$$, các đường trung tuyến $$AA', BB', CC'$$ đồng quy tại điểm $$G$$. Lấy điểm $$D$$ nằm trong tam giác $$ABC$$ và coi các cạnh $$AB, BC, CA$$ lần lượt “mở rộng” thành các tam giác $$ABD, BCD, CAD$$. Khi đó, các trung điểm $$A', B', C'$$ của các cạnh tam giác $$ABC$$ lần lượt “hóa” thành các trọng tâm $$A_1, B_1, C_1$$ của các tam giác $$BCD, CAD, ABD$$.

Nối các đoạn thẳng $$AA_1, BB_1, CC_1$$, qua quan sát hình vẽ ta thấy chúng đồng quy.

Để chứng minh, gọi $$A_2, B_2, C_2$$ lần lượt là trung điểm của các đoạn $$AD, BD, CD$$. Khi đó, các điểm $$A_1, B_1, C_1$$ lần lượt là giao điểm của các cặp đoạn thẳng $$BC_2$$ và $$CB_2$$; $$AC_2$$ và $$CA_2$$; $$AB_2$$ và $$BA_2$$.

Gọi $$E$$ là trung điểm của đoạn $$A_1 C$$. Khi đó $$B'E$$ là đường trung bình của tam giác $$CAA_1$$ nên $$B'E$$ song song với $$AA_1$$. Mặt khác, $$A_1$$ là trung điểm của đoạn $$B_2 E$$ nên $$AA_1$$ đi qua trung điểm của đoạn $$B_2 B'$$.

<figure class="ttt-figure">
  <img src="/public/ttt/276/figures/toi-da-hoc-toan-nhu-the-nao-fig1.svg" alt="Tam giác ABC với các trọng tâm A1, B1, C1 và điểm đồng quy G'">
  <figcaption>Ba đường thẳng \(AA_1, BB_1, CC_1\) đồng quy tại \(G'\).</figcaption>
</figure>

Chứng minh tương tự, các đường thẳng $$BB_1$$ và $$CC_1$$ lần lượt đi qua trung điểm của các đoạn $$C_2 C'$$ và $$A_2 A'$$.

Mặt khác, ta có $$B_2 C_2 = B'C'$$ và $$B_2 C_2$$ song song với $$B'C'$$, suy ra tứ giác $$B_2 C_2 B' C'$$ là hình bình hành.

Tương tự, tứ giác $$A_2 B_2 A' B'$$ cũng là hình bình hành. Do đó, các đoạn thẳng $$A_2 A'$$, $$B_2 B'$$, $$C_2 C'$$ cắt nhau tại trung điểm $$G'$$ của mỗi đoạn. Suy ra các đường thẳng $$AA_1, BB_1, CC_1$$ cùng đi qua điểm $$G'$$.

Tiếp theo, gọi $$G_1$$ là trung điểm của đoạn $$AG$$. Khi đó $$G_1 A_2$$ là đường trung bình của tam giác $$AGD$$ nên $$G_1 A_2$$ song song với $$GD$$. Lại có $$G$$ là trung điểm của đoạn $$G_1 A'$$ nên $$GG'$$ là đường trung bình của tam giác $$G_1 A_2 A'$$ do đó $$GG'$$ song song với $$G_1 A_2$$. Suy ra ba điểm $$D, G, G'$$ thẳng hàng.

<figure class="ttt-figure">
  <img src="/public/ttt/276/figures/toi-da-hoc-toan-nhu-the-nao-fig2.svg" alt="Chứng minh ba điểm D, G, G' thẳng hàng">
  <figcaption>Chứng minh ba điểm \(D, G, G'\) thẳng hàng.</figcaption>
</figure>

Sau đó, nếu không coi $$A_1, B_1, C_1$$ là các trọng tâm mà chỉ coi chúng là giao điểm của các cặp đoạn thẳng $$BC_2$$ và $$CB_2$$; $$AC_2$$ và $$CA_2$$; $$AB_2$$ và $$BA_2$$ đồng thời giả sử $$A_2, B_2, C_2$$ không còn là các trung điểm, thì qua nhiều hình vẽ khác nhau vẫn nhận thấy các đường thẳng $$AA_1, BB_1, CC_1$$ đồng quy, tuy nhiên không thể chứng minh được bằng những kiến thức khi đó.

Vấn đề trên được làm sáng tỏ khi tôi gặp định lí Desargues trong cuốn *Bài tập nâng cao và một số chuyên đề hình học 10* của TS. Nguyễn Minh Hà.

Trên các tia $$Ox, Oy, Oz$$ lần lượt lấy các cặp điểm $$(A, A')$$; $$(B, B')$$; $$(C, C')$$. Gọi $$M$$ là giao điểm của $$BC$$ và $$B'C'$$; $$N$$ là giao điểm của $$CA$$ và $$C'A'$$; $$P$$ là giao điểm của $$AB$$ và $$A'B'$$. Chứng minh rằng ba điểm $$M, N, P$$ thẳng hàng.

**Chứng minh.**

<figure class="ttt-figure">
  <img src="/public/ttt/276/figures/toi-da-hoc-toan-nhu-the-nao-fig3.svg" alt="Định lí Desargues với ba điểm M, N, P thẳng hàng">
  <figcaption>Minh họa định lí Desargues.</figcaption>
</figure>

Áp dụng định lí Menelaus cho các tam giác $$OBC, OCA, OAB$$ với sự thẳng hàng của các bộ ba điểm tương ứng $$(M, C', B')$$; $$(N, C', A')$$; $$(P, A', B')$$, ta có

$$\frac{MB}{MC} \cdot \frac{C'C}{C'O} \cdot \frac{B'O}{B'B} = 1, \quad \frac{NC}{NA} \cdot \frac{A'A}{A'O} \cdot \frac{C'O}{C'C} = 1, \quad \frac{PA}{PB} \cdot \frac{B'B}{B'O} \cdot \frac{A'O}{A'A} = 1.$$

Nhân theo vế các đẳng thức trên ta được

$$\frac{MB}{MC} \cdot \frac{NC}{NA} \cdot \frac{PA}{PB} = 1.$$

Cũng theo định lí Menelaus đối với tam giác $$ABC$$, ta có $$M, N, P$$ thẳng hàng.

Quay trở lại bài toán.

<figure class="ttt-figure">
  <img src="/public/ttt/276/figures/toi-da-hoc-toan-nhu-the-nao-fig4.svg" alt="Ứng dụng định lí Desargues cho bài toán tổng quát">
  <figcaption>Áp dụng định lí Desargues để chứng minh \(AA_1, BB_1, CC_1\) đồng quy.</figcaption>
</figure>

Áp dụng định lí Desargues cho các tia $$AB_2, AD, AC_2$$ lần lượt chứa các cặp điểm $$(B_2, C_1)$$; $$(D, A_2)$$; $$(C_2, B_1)$$ có $$B_2 C_2$$ cắt $$B_1 C_1$$ tại điểm $$P$$ nằm trên đường thẳng $$BC$$.

Lại áp dụng định lí Desargues cho các tia $$PC, PC_2, PB_1$$ lần lượt chứa các cặp điểm $$(B, C)$$; $$(C_2, B_2)$$; $$(B_1, C_1)$$ và gọi $$G'$$ là giao điểm của $$BB_1$$ và $$CC_1$$ ta có $$A_1, A, G'$$ thẳng hàng, suy ra $$AA_1, BB_1, CC_1$$ đồng quy tại $$G'$$.

Từ lập luận trên, bằng cách áp dụng định lí Desargues tương tự, ta vẫn chứng minh được kết quả trong trường hợp điểm $$D$$ nằm ngoài tam giác $$ABC$$.
