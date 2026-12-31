---
layout: ttt_article
title: "Sử dụng nguyên lí Dirichlet để giải một số bài toán hình học tổ hợp"
issue: "209-210"
section: "Vượt vũ môn"
author: "Bùi Minh Trung (Trường THCS Mỹ Long Nam, Cầu Ngang, Trà Vinh)"
pages: "50-53"
order: 50
---

*Những năm gần đây trong đề thi tuyển sinh khối 10 chuyên, thi học sinh giỏi các cấp, thi toán quốc tế thường xuyên xuất hiện bài toán hình học tổ hợp với nhiều dạng và nhiều cách giải phong phú. Nguyên lí Dirichlet là một phương pháp giải hay và được sử dụng phổ biến nhất trong các bài toán hình học tổ hợp này.*

**Nguyên lí Dirichlet.** Ta phát biểu nguyên lí dạng tổng quát: Nếu nhốt $$n$$ con thỏ vào $$k$$ cái lồng ($$n, k$$ nguyên dương) thì tồn tại một lồng chứa ít nhất $$\left[\frac{n}{k}\right] + 1$$ con thỏ (khi $$n$$ không chia hết cho $$k$$). Kí hiệu $$[x]$$ là số nguyên lớn nhất không vượt quá $$x$$.

Dưới đây là một số bài toán để các bạn làm quen với dạng toán hình học tổ hợp.

### Bài toán 1

Cho 2009 điểm nằm trong hình chữ nhật có kích thước $$4 \times 251$$. Vẽ 2009 đường tròn bán kính $$\sqrt{2}$$ nhận 2009 điểm đã cho làm tâm. Chứng minh rằng tồn tại ít nhất một đường tròn chứa ít nhất 3 điểm trong 2009 điểm đã cho.

**Lời giải.** Chia hình chữ nhật có kích thước $$4 \times 251$$ thành 1004 hình vuông có độ dài cạnh là 1.

Vì có 2009 điểm phân biệt nằm bên trong hình chữ nhật chứa 1004 hình vuông, theo nguyên lí Dirichlet thì tồn tại ít nhất 1 hình vuông có độ dài cạnh là 1 chứa ít nhất $$\left[\frac{2009}{1004}\right] + 1 = 3$$ điểm trong 2009 điểm đã cho.

Không mất tính tổng quát, giả sử 3 điểm đó là $$A, B, C$$. Do mỗi hình vuông có độ dài cạnh là 1 nên khoảng cách lớn nhất giữa hai điểm thuộc miền của hình vuông là $$\sqrt{2}$$. Khi đó $$AB \le \sqrt{2}$$, $$AC \le \sqrt{2}$$. Suy ra $$A, B, C$$ thuộc hình tròn tâm $$A$$ bán kính $$\sqrt{2}$$.

Chứng tỏ tồn tại ít nhất 1 đường tròn có tâm là một trong 2009 điểm đã cho, có bán kính $$\sqrt{2}$$ chứa ít nhất 3 điểm trong 2009 điểm đã cho.

### Bài toán 2

Cho 121 điểm phân biệt nằm trong hoặc trên cạnh của một tam giác đều có cạnh bằng 6. Chứng minh rằng có thể vẽ được một hình tròn đường kính bằng $$\sqrt{3}$$ chứa ít nhất 11 điểm trong số các điểm đã cho.

<figure class="ttt-figure">
<img src="/public/ttt/209-210/figures/50-su-dung-nguyen-li-dirichlet-de-giai-bai-toan-hinh-hoc-to-hop-fig1.svg" alt="Hình vẽ Bài toán 2: tam giác đều ABC chia thành 4 tam giác đều nhỏ và 12 tứ giác nội tiếp nhờ các tâm O, O1, O2, O3">
<figcaption>Minh họa Bài toán 2: chia tam giác đều \(ABC\) thành 12 tứ giác nội tiếp có đường kính \(O_1A = \sqrt{3}\).</figcaption>
</figure>

**Lời giải.** Giả sử $$ABC$$ là tam giác đều có cạnh bằng 6. Gọi $$M, N, P$$ lần lượt là trung điểm $$AB, AC, BC$$. Các đoạn thẳng $$MN, MP, NP$$ chia tam giác $$ABC$$ thành 4 tam giác đều bằng nhau.

Gọi $$O, O_1, O_2, O_3$$ lần lượt là tâm các tam giác đều $$MNP, AMN, BMP, CPN$$. Từ $$O, O_1, O_2, O_3$$ vẽ các đoạn thẳng vuông góc đến các cạnh của các tam giác đều $$MNP, AMN, BMP, CPN$$.

Khi đó tam giác $$ABC$$ được chia thành 12 tứ giác và mỗi tứ giác đều nội tiếp đường tròn có đường kính bằng nhau và bằng $$O_1A$$.

Mà $$O_1A = \frac{1}{3}AP = \frac{1}{3} \cdot \frac{6\sqrt{3}}{2} = \sqrt{3}$$.

Mặt khác có 121 điểm thuộc 12 tứ giác nên theo nguyên lí Dirichlet có một tứ giác chứa ít nhất $$\left[\frac{121}{12}\right] + 1 = 11$$ điểm.

Vậy có thể vẽ được một hình tròn đường kính bằng $$\sqrt{3}$$ chứa ít nhất 11 điểm trong số các điểm đã cho.

### Bài toán 3

Trong một hình vuông có cạnh $$4\text{ cm}$$, người ta đặt 2011 đường tròn có đường kính $$\frac{1}{30}\text{ cm}$$. Chứng minh rằng tồn tại một đường thẳng giao với 17 đường tròn.

**Lời giải.** Kẻ 124 đường thẳng song song với 1 cạnh của hình vuông, cách nhau $$\frac{4}{125}\text{ cm}$$, chúng chia hình vuông ra thành 125 hình chữ nhật có chiều rộng $$\frac{4}{125}\text{ cm}$$.

Do $$\frac{1}{30} > \frac{4}{125}$$ nên mỗi đường tròn đều bị cắt bởi ít nhất một đường thẳng nói trên.

Có 124 đường thẳng, 2011 đường tròn và $$2011 = 124 \cdot 16 + 27$$ nên theo nguyên lí Dirichlet tồn tại một đường thẳng cắt $$16 + 1 = 17$$ đường tròn trong số 2011 đường tròn đã cho.

### Bài toán 4

Cho đa giác đều $$(H)$$ có 14 đỉnh. Chứng minh rằng trong 6 đỉnh bất kì của hình $$(H)$$ luôn có 4 đỉnh là các đỉnh của một hình thang.

**Lời giải.** Các đỉnh của $$(H)$$ chia đường tròn ngoại tiếp thành 14 cung bằng nhau, mỗi cung có số đo là $$\alpha = \frac{360^\circ}{14}$$. Các dây nối hai đỉnh của $$(H)$$ chắn các cung nhỏ có số đo là $$\alpha, 2\alpha, 3\alpha, \ldots, 7\alpha$$. Vậy độ dài các dây đó chỉ nhận 7 giá trị khác nhau.

Lấy 6 đỉnh của $$(H)$$ thì số dây nối hai trong 6 đỉnh đó là $$(6 \times 5) : 2 = 15$$.

Vì 15 dây này có độ dài nhận không quá 7 giá trị khác nhau nên theo nguyên lí Dirichlet phải có $$\left[\frac{15}{7}\right] + 1 = 3$$ dây cùng độ dài, trong ba dây đó luôn có hai dây không cùng đầu mút (vì hai dây bất kì trong ba dây có chung đầu mút thì ba dây bằng nhau đó tạo thành một tam giác đều, do đó số đỉnh của $$(H)$$ chia hết cho 3, trái với giả thiết).

Dễ thấy nếu hai dây bằng nhau của một đường tròn không chung đầu mút thì 4 đầu mút của chúng là 4 đỉnh của một hình thang cân. Từ đó suy ra trong 6 đỉnh bất kì của hình $$(H)$$ luôn có 4 đỉnh là các đỉnh của một hình thang.

### Bài toán 5

Tất cả các điểm trên mặt phẳng đều được tô màu, mỗi điểm được tô bởi một trong ba màu xanh, đỏ, hoặc tím. Chứng minh rằng khi đó luôn tồn tại ít nhất một tam giác cân có 3 đỉnh thuộc các điểm của mặt phẳng trên mà 3 đỉnh của tam giác đó cùng màu hoặc đôi một khác màu.

<figure class="ttt-figure">
<img src="/public/ttt/209-210/figures/50-su-dung-nguyen-li-dirichlet-de-giai-bai-toan-hinh-hoc-to-hop-fig2.svg" alt="Hình vẽ Bài toán 5: ngũ giác đều ABCDE">
<figcaption>Minh họa Bài toán 5: ngũ giác đều \(ABCDE\) có 3 đỉnh bất kì tạo thành tam giác cân.</figcaption>
</figure>

**Lời giải.** Xét ngũ giác đều $$ABCDE$$, ta nhận thấy 3 đỉnh bất kì của ngũ giác luôn tạo thành một tam giác cân. Do đó khi tô 5 đỉnh bằng 3 màu xanh, đỏ, tím sẽ xảy ra hai khả năng sau:

- Nếu tô 5 đỉnh $$A, B, C, D, E$$ bởi đủ 3 loại màu đã cho thì tồn tại 3 đỉnh có màu khác nhau và tạo thành một tam giác cân.
- Nếu tô 5 đỉnh $$A, B, C, D, E$$ bởi nhiều nhất 2 màu thì sẽ có ít nhất 3 đỉnh cùng màu và tạo thành một tam giác cân.

Vậy trong mọi trường hợp luôn tồn tại ít nhất một tam giác cân, có 3 đỉnh được tô bởi cùng một màu hoặc đôi một khác màu.

### Bài toán 6

Cho 6 điểm phân biệt thuộc một hình chữ nhật có kích thước $$3 \times 4$$ (các điểm này có thể nằm bên trong hay trên cạnh của hình chữ nhật). Chứng minh rằng luôn tồn tại hai điểm trong 6 điểm này mà khoảng cách giữa chúng nhỏ hơn hoặc bằng $$\sqrt{5}$$.

<figure class="ttt-figure">
<img src="/public/ttt/209-210/figures/50-su-dung-nguyen-li-dirichlet-de-giai-bai-toan-hinh-hoc-to-hop-fig3.svg" alt="Hình vẽ Bài toán 6: hình chữ nhật 3×4 chia thành 5 đa giác đánh số 1, 2, 3, 4, 5">
<figcaption>Minh họa Bài toán 6: chia hình chữ nhật \(3 \times 4\) thành 5 hình đa giác có đường kính \(\sqrt{5}\).</figcaption>
</figure>

**Lời giải.** Ta chia hình chữ nhật thành 5 hình đa giác như hình vẽ. Có 6 điểm nằm trong 5 hình nên theo nguyên lí Dirichlet tồn tại ít nhất hai điểm cùng thuộc một hình.

Xét trên mỗi đa giác thì khoảng cách giữa hai điểm luôn luôn nhỏ hơn hoặc bằng độ dài đường chéo lớn nhất trong đa giác đó hay nhỏ hơn hoặc bằng $$\sqrt{1^2 + 2^2} = \sqrt{5}$$.

### Bài toán 7

Trong mặt phẳng cho 17 điểm trong đó không có 3 điểm nào thẳng hàng. Mỗi đoạn thẳng nối 2 điểm bất kì (trong 17 điểm) được tô bởi một trong ba màu xanh, đỏ, vàng. Chứng minh rằng luôn tồn tại tam giác có 3 cạnh cùng màu.

**Lời giải.** Lấy 1 điểm $$A$$ bất kì trong 17 điểm, gọi $$A_1, A_2, A_3, \ldots, A_{16}$$ là các điểm còn lại. Nối điểm $$A$$ với các điểm $$A_1, A_2, A_3, \ldots, A_{16}$$ ta được 16 đoạn thẳng.

Theo nguyên lí Dirichlet, trong 16 đoạn được tô bởi một trong ba màu thì tồn tại ít nhất 6 đoạn cùng màu. Không mất tính tổng quát giả sử $$AA_1, AA_2, \ldots, AA_6$$ cùng màu, chẳng hạn màu xanh.

- Nếu trong các đoạn $$A_iA_j$$ ($$1 \le i \ne j \le 6$$) có ít nhất một đoạn màu xanh thì tam giác $$AA_iA_j$$ có ba cạnh cùng màu xanh.
- Nếu tất cả các đoạn nối các điểm $$A_1, A_2, \ldots, A_6$$ chỉ có hai màu đỏ hoặc vàng: xét một điểm $$A_1$$ nối với 5 điểm còn lại, theo nguyên lí Dirichlet có ít nhất 3 đoạn cùng màu (giả sử màu đỏ), suy ra trong 3 đỉnh còn lại hoặc có 1 cạnh đỏ tạo tam giác đỏ với $$A_1$$, hoặc cả 3 cạnh đều vàng tạo tam giác vàng. Vậy luôn có tam giác 3 cạnh cùng màu (đỏ hoặc vàng).

### Bài toán 8

Trong một hình vuông cạnh bằng 1 có 2019 điểm phân biệt. Chứng minh rằng tồn tại một hình tròn bán kính bằng $$\frac{1}{91}$$ nằm trong hình vuông đó mà không có điểm nào trong 2019 điểm đã cho.

*(Đề thi HSG Toán 9, tỉnh Nghệ An năm học 2018 – 2019)*

**Lời giải.** Chia hình vuông đã cho thành 2025 hình vuông nhỏ có cạnh bằng nhau và bằng $$\frac{1}{45}$$.

Gọi $$(O_1), (O_2), \ldots, (O_{2025})$$ là các hình tròn nội tiếp các hình vuông nhỏ này có bán kính bằng nhau và bằng $$\frac{1}{90}$$. Gọi $$(C_1), (C_2), \ldots, (C_{2025})$$ lần lượt là các hình tròn đồng tâm với các hình tròn trên, có bán kính bằng nhau và bằng $$\frac{1}{91}$$.

Các hình tròn này nằm trong hình vuông nhỏ và đôi một không có điểm chung. Có 2019 điểm nên tồn tại một hình tròn trong 2025 hình tròn $$(C_1), (C_2), \ldots, (C_{2025})$$ không chứa điểm nào trong 2019 điểm đã cho.

### Bài toán 9

Trong hình tròn $$(O)$$ có bán kính bằng 21 đơn vị, cho 399 điểm bất kì $$A_1, A_2, \ldots, A_{399}$$. Chứng minh rằng tồn tại vô số hình tròn có bán kính bằng 1 đơn vị nằm trong hình tròn $$(O)$$ và không chứa điểm nào trong 399 điểm đã cho.

**Lời giải.** Vẽ hình tròn $$(C)$$ tâm $$O$$ bán kính bằng 20 đơn vị, hình tròn $$(C)$$ có diện tích là $$S = 400\pi$$.

Vẽ 399 hình tròn có tâm lần lượt là $$A_1, A_2, \ldots, A_{399}$$ bán kính bằng 1 đơn vị, khi đó tổng diện tích 399 hình tròn này là $$S' = 399\pi < S$$. Do đó 399 hình tròn này không thể phủ hết hình tròn $$(C)$$.

Suy ra có vô số các điểm $$B_1, B_2, \ldots, B_n, \ldots$$ nằm trong hình tròn $$(C)$$ nhưng không thuộc bất kì hình tròn nào trong 399 hình tròn tâm lần lượt là $$A_1, A_2, \ldots, A_{399}$$ đã vẽ.

Vậy tồn tại vô số hình tròn có bán kính bằng 1 đơn vị nằm trong hình tròn $$(O)$$ và không chứa điểm nào trong 399 điểm đã cho.

### Bài toán 10

Lấy 2013 điểm thuộc miền trong của một tứ giác để cùng với 4 đỉnh của tứ giác ta được 2017 điểm, trong đó không có ba điểm nào thẳng hàng. Biết diện tích của tứ giác ban đầu là $$1\text{ cm}^2$$. Chứng minh rằng tồn tại một tam giác có 3 đỉnh lấy từ 2017 điểm đã cho có diện tích không vượt quá $$\frac{1}{4028}\text{ cm}^2$$.

**Lời giải.** Gọi 2013 điểm thêm vào tứ giác là $$A_1, A_2, \ldots, A_{2013}$$.

Đầu tiên lấy $$A_1$$, nối $$A_1$$ với bốn đỉnh của tứ giác ta được 4 tam giác không có điểm trong chung.

Sau đó lấy $$A_2$$ trên mặt phẳng lúc này có 6 điểm ($$A_1, A_2$$ và 4 đỉnh của tứ giác). Vì 6 điểm này không có 3 điểm nào thẳng hàng nên $$A_2$$ nằm trong một trong 4 tam giác vừa kẻ ban đầu. Nối $$A_2$$ với ba đỉnh của tam giác đó, trên hình lúc này có tổng cộng 6 tam giác đôi một không có điểm trong chung.

Tương tự với $$A_3, A_4, \ldots, A_{2013}$$, mỗi khi thêm một điểm thì hình vẽ tăng thêm 2 tam giác. Cuối cùng có $$4 + 2 \cdot 2012 = 4028$$ tam giác đôi một không có điểm trong chung, mỗi tam giác có ba đỉnh là ba trong 2017 điểm đã cho.

Tổng diện tích của 4028 tam giác là $$1\text{ cm}^2$$ (diện tích tứ giác ban đầu), nên tam giác có diện tích nhỏ nhất không vượt quá $$\frac{1}{4028}\text{ cm}^2$$.

### Bài toán 11

Cho 1000 điểm $$M_1, M_2, \ldots, M_{1000}$$ trên mặt phẳng. Vẽ một đường tròn bán kính bằng 1 tùy ý. Chứng minh rằng tồn tại điểm $$S$$ trên đường tròn sao cho $$SM_1 + SM_2 + \ldots + SM_{1000} \ge 1000$$.

<figure class="ttt-figure">
<img src="/public/ttt/209-210/figures/50-su-dung-nguyen-li-dirichlet-de-giai-bai-toan-hinh-hoc-to-hop-fig4.svg" alt="Hình vẽ Bài toán 11: đường tròn tâm O bán kính 1, đường kính S1S2 và các điểm M1, M2, M1000">
<figcaption>Minh họa Bài toán 11: chọn đường kính \(S_1S_2\) của đường tròn \((O)\) bán kính \(1\).</figcaption>
</figure>

**Lời giải.** Gọi $$S_1S_2$$ là đường kính của đường tròn $$(O)$$ có bán kính bằng 1. Vì $$S_1S_2 = 2$$ nên ta có:

$$\begin{cases} S_1M_1 + S_2M_1 \ge S_1S_2 = 2 \\ S_1M_2 + S_2M_2 \ge S_1S_2 = 2 \\ \ldots \\ S_1M_{1000} + S_2M_{1000} \ge S_1S_2 = 2. \end{cases}$$

Cộng vế với vế các bất đẳng thức trên ta được:

$$(S_1M_1 + S_1M_2 + \ldots + S_1M_{1000}) + (S_2M_1 + S_2M_2 + \ldots + S_2M_{1000}) \ge 2000.$$

Theo nguyên lí Dirichlet, trong hai ngoặc của vế trái có ít nhất một tổng lớn hơn hoặc bằng 1000.

Giả sử $$S_1M_1 + S_1M_2 + \ldots + S_1M_{1000} \ge 1000$$, khi đó lấy $$S \equiv S_1$$ ta có điều phải chứng minh.
