---
layout: ttt_article
title: "Một số bài toán trong kì thi Tìm kiếm Tài năng Toán học trẻ Việt Nam (MYTS)"
slug: "mot-so-bai-toan-trong-ki-thi-myts-2017"
section: "Đề thi"
author: "Phạm Văn Thuận (Trung tâm Toán và Khoa học Hexagon)"
issue: "179"
month: 1
year: 2018
pages: "10-11"
magazine_pages: "10-11"
order: 100
lang: vi
permalink: /ttt/179/mot-so-bai-toan-trong-ki-thi-myts-2017/
---

*Kì thi Tìm kiếm Tài năng Toán học trẻ (MYTS) do Hội Toán học Việt Nam tổ chức hàng năm. Năm 2017 đã có hơn 5000 thí sinh dự thi. Kì thi có hai vòng thi chính, chia thành bảy khối lớp từ lớp 4 đến lớp 10.*

*Vòng thi thứ nhất thực hiện theo hình thức viết đáp số, không cần giải thích. Đề thi có 24 câu hỏi, ở mỗi khối lớp. Mức độ câu hỏi từ dễ đến khó, với dụng ý cho thí sinh tiếp xúc với những câu hỏi mới mẻ và các bài toán đa dạng. Khoảng 25% tổng số thí sinh dự thi có kết quả tốt nhất được mời tham gia Vòng thi thứ hai, tập trung tại Hà Nội và TP. Hồ Chí Minh.*

*Vòng thi thứ hai thực hiện theo hình thức làm bài tự luận, yêu cầu thí sinh giải thích, trình bày lời giải. Đề thi gồm 06 câu hỏi, thời gian làm bài 120 phút.*

*Kì thi MYTS 2018 sẽ được tổ chức vào đầu tháng 3/2018.*

***Dưới đây, chúng tôi xin giới thiệu đề thi và lời giải kì thi MYTS cho khối lớp 9, năm 2017.***

### Bài toán 1

Cho bốn số thực (không nhất thiết phân biệt) có tổng bằng 172, đồng thời tổng hai số tùy ý trong bốn số luôn không âm. Gọi $$a$$ là số nhỏ nhất trong bốn số, tìm giá trị nhỏ nhất của $$a$$.

**Lời giải.** Gọi bốn số đã cho là $$a, b, c, d$$ với $$a$$ là số nhỏ nhất. Từ giả thiết ta có $$a + b \ge 0$$, $$a + c \ge 0$$, $$a + d \ge 0$$. Do đó

$$(a + b) + (a + c) + (a + d) - 2a = a + b + c + d = 172.$$

Từ đó $$2a + 172 \ge 0$$.

Suy ra

$$a \ge -\frac{172}{2} = -86.$$

Đẳng thức đạt được với bộ số $$(-86, 86, 86, 86)$$.

### Bài toán 2

Cho $$f(x) = x^5 - x^4 - 5x^3 - x^2 - x - 1$$ và $$g(x) = x^3 - x^2 - 5x - 1$$. Biết rằng phương trình $$g(x) = 0$$ có ba nghiệm phân biệt $$a, b, c$$. Tìm giá trị của $$f(a) + f(b) + f(c)$$.

**Lời giải.** Chú ý rằng

$$f(x) = x^5 - x^4 - 5x^3 - x^2 - x - 1 = x^2(x^3 - x^2 - 5x - 1) - x - 1.$$

Suy ra $$f(a) = -a - 1$$; $$f(b) = -b - 1$$; $$f(c) = -c - 1$$.

Cộng theo vế các đẳng thức trên ta được

$$f(a) + f(b) + f(c) = -a - b - c - 3.$$

Vì $$a, b, c$$ là các nghiệm của $$g(x)$$ nên ta có $$(x - a)(x - b)(x - c) = g(x)$$.

Do đó

$$x^3 - (a + b + c)x^2 + (ab + bc + ca)x - abc = x^3 - x^2 - 5x - 1.$$

Từ đồng nhất thức trên ta có $$a + b + c = 1$$.

Suy ra $$f(a) + f(b) + f(c) = -1 - 3 = -4$$.

### Bài toán 3

Tìm tất cả các cặp số $$(p, n)$$ trong đó $$p$$ là số nguyên tố, $$n$$ là số nguyên dương sao cho $$p^n + 144$$ là một số chính phương.

**Lời giải.** Ta có $$p^n + 144 = m^2$$ hay $$p^n = (m + 12)(m - 12)$$.

Suy ra $$m + 12 = p^a$$, $$m - 12 = p^b$$, với các số nguyên không âm $$a, b$$ nào đó, $$a > b$$, $$a + b = n$$.

Từ đó ta có $$p^b(p^{a-b} - 1) = 24$$. $$(1)$$

Như vậy, hoặc $$b = 0$$, hoặc số nguyên tố $$p$$ là ước của 24, nên $$p$$ chỉ có thể nhận giá trị 2 hoặc 3.

- Nếu $$b = 0$$, ta có $$m = 13$$, $$p = 5$$, $$n = 2$$.
- Nếu $$p = 2$$, thì $$24 = 2^b(2^{a-b} - 1)$$ nên $$b = 3$$, $$a = 5$$ và $$n = 8$$.
- Nếu $$p = 3$$, từ $$(1)$$ suy ra $$b = 1$$. Ta có $$8 = 3^{a-1} - 1$$, suy ra $$a = 3$$, $$n = 4$$.

Vậy, tất cả các bộ số $$(p, n)$$ thỏa mãn bài ra là: $$(5; 2)$$, $$(2; 8)$$, $$(3; 4)$$.

### Bài toán 4

Hình vẽ bên là một hình tháp gồm 21 ô vuông. Bạn Hồng Hà điền vào mỗi ô một số tự nhiên sao cho không kể các ô trong hàng dưới cùng thì số ghi trong mỗi ô bằng tổng hai số ghi trong hai ô liền dưới nó.

<figure class="ttt-figure">
  <img src="/public/ttt/179/figures/mot-so-bai-toan-trong-ki-thi-myts-2017-fig1.svg" alt="Hình tháp 21 ô vuông trống">
  <figcaption>Hình tháp 21 ô vuông</figcaption>
</figure>

Ví dụ, có thể điền số tự nhiên vào hình tháp như sau.

<figure class="ttt-figure">
  <img src="/public/ttt/179/figures/mot-so-bai-toan-trong-ki-thi-myts-2017-fig2.svg" alt="Ví dụ điền số tự nhiên vào hình tháp 21 ô vuông">
  <figcaption>Ví dụ điền số tự nhiên vào hình tháp</figcaption>
</figure>

Hỏi bạn Hồng Hà có thể viết được ít nhất là bao nhiêu số CHẴN ở trong hình tháp? Tại sao?

**Lời giải.** Ta xét sáu hình tháp nhỏ rời nhau, mỗi hình gồm 3 ô vuông $$(A, B, G)$$, $$(C, D, I)$$, $$(E, F, K)$$, $$(L, M, Q)$$, $$(O, P, S)$$ và $$(T, U, V)$$.

<figure class="ttt-figure">
  <img src="/public/ttt/179/figures/mot-so-bai-toan-trong-ki-thi-myts-2017-fig3.svg" alt="Hình tháp 21 ô đánh nhãn từ A đến V với ba ô R, H, J tô màu">
  <figcaption>Đánh nhãn các ô của hình tháp (ba ô tô màu là \(R, H, J\))</figcaption>
</figure>

Giả sử $$x, y, z$$ là ba số ghi trong hình tháp nhỏ với $$x$$ ở ô trên thì ta có $$x = y + z$$.

Suy ra $$x + y + z = 2(y + z)$$, tức là trong ba số đó phải có ít nhất một số chẵn.

Hình tháp lớn được cấu thành từ sáu hình tháp nhỏ này và ba ô $$R, H, J$$. Vì mỗi hình tháp nhỏ chứa ít nhất một số chẵn nên hình tháp lớn chứa ít nhất 6 số chẵn.

Hơn nữa,

$$R + H + J = M + O + H + J = H + 2I + J + H + J = 2(B + C + D + E + C + D).$$

Suy ra $$R + H + J$$ là số chẵn, tức là trong ba ô $$R, H, J$$ phải có ít nhất một số chẵn nữa. Chứng tỏ hình tháp lớn chứa ít nhất 7 số chẵn. Bây giờ ta chỉ ra một cách điền.

<figure class="ttt-figure">
  <img src="/public/ttt/179/figures/mot-so-bai-toan-trong-ki-thi-myts-2017-fig4.svg" alt="Cách điền số vào hình tháp với đúng 7 số chẵn">
  <figcaption>Cách điền số tự nhiên vào hình tháp với đúng 7 số chẵn</figcaption>
</figure>

### Bài toán 5

Có 100 vận động viên tham gia một giải thi đấu bóng bàn theo thể thức loại trực tiếp, nghĩa là vận động viên thua sẽ bị loại ngay (không có trận đấu hòa). Theo thể lệ cuộc thi, hai vận động viên chỉ có thể được thi đấu với nhau nếu chênh lệch giữa số trận đã thi đấu của họ không quá 1. Biết rằng cuối cùng, chỉ còn lại đúng một người vô địch, tất cả vận động viên khác đều đã bị loại. Hỏi nhà vô địch có thể thắng nhiều hơn 9 trận được không? Tại sao?

**Lời giải.** Gọi $$a_k$$ là số người ít nhất tham gia thi đấu theo thể thức trên để người còn lại cuối cùng thắng đúng $$k$$ trận.

- Nhận xét 1: $$a_k$$ là dãy tăng theo $$k$$.
- Nhận xét 2: $$a_1 = 2$$, $$a_2 = 3$$.
- Nhận xét 3: Khi $$k = 3$$, trước trận thứ 3, người cuối cùng đã thắng 2 trận và phải đấu với người có ít nhất 1 trận thắng.

Kết hợp với nhận xét 1 suy ra $$a_3 \ge a_2 + a_1 = 5$$.

Lập luận tương tự ta có $$a_4 \ge a_3 + a_2 \ge 5 + 3 = 8$$; $$a_5 \ge a_4 + a_3 \ge 8 + 5 = 13$$; ...; $$a_9 \ge 89$$; $$a_{10} \ge 144$$.

Do đó để có người thắng 10 trận thì phải có ít nhất 144 người tham gia thi đấu. Vì vậy thí sinh cuối cùng không thể thắng nhiều hơn 9 trận được.

### Bài toán 6

Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$ như hình vẽ. Điểm $$D$$ nằm trên cung $$BC$$ không chứa $$A$$ của đường tròn $$(O)$$. Gọi $$E, F$$ lần lượt là hai điểm trên cạnh $$AB, AC$$ sao cho $$BD = BE$$ và $$CD = CF$$. Gọi $$G$$ là trung điểm của $$EF$$. Chứng minh rằng $$BG$$ vuông góc với $$GC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/179/figures/mot-so-bai-toan-trong-ki-thi-myts-2017-fig5.svg" alt="Hình vẽ đề bài toán 6 MYTS 2017">
  <figcaption>Hình vẽ Bài toán 6</figcaption>
</figure>

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/179/figures/mot-so-bai-toan-trong-ki-thi-myts-2017-fig6.svg" alt="Hình vẽ lời giải bài toán 6 với điểm J đối xứng của D qua BC">
  <figcaption>Hình vẽ lời giải Bài toán 6 với điểm \(J\) đối xứng của \(D\) qua \(BC\)</figcaption>
</figure>

Gọi $$J$$ là điểm đối xứng của $$D$$ qua $$BC$$.

Khi đó $$BE = BD = BJ$$ và $$CF = CD = CJ$$.

Vậy $$\widehat{EJF} = 360^\circ - \widehat{BJC} - \widehat{BJE} - \widehat{CJF}$$.

Chú ý rằng $$\widehat{BJC} = \widehat{BDC}$$; $$\widehat{BEJ} = \widehat{BJE}$$; $$\widehat{JFC} = \widehat{CJF}$$.

Suy ra

$$\widehat{EJF} = 360^\circ - \widehat{BDC} - (\widehat{BEJ} + \widehat{CFJ}) = 180^\circ + \widehat{A} - (\widehat{A} + \widehat{EJF}).$$

Do đó $$\widehat{EJF} = 90^\circ$$.

Trong tam giác vuông $$EJF$$ có $$G$$ là trung điểm của cạnh huyền $$EF$$ nên $$GF = GE = GJ$$. Kết hợp với $$BE = BJ$$ và $$CF = CJ$$ suy ra $$GB, GC$$ lần lượt là đường trung trực của $$EJ$$ và $$FJ$$.

Mà $$JE$$ vuông góc với $$JF$$ nên $$GB$$ vuông góc với $$GC$$.
