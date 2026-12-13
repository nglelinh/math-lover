---
layout: ttt_article
title: Số học và những chú thỏ
issue: 118
section: Dành cho các nhà toán học nhỏ
pages: 22–23, 26
author: PGS.TS. Lê Quốc Hán & ThS. Lê Thị Ngọc Thúy
permalink: /ttt/118/18-so-hoc-va-nhung-chu-tho/
---

### 1. Những chú thỏ và dãy số Fibonacci
Trong tác phẩm *Liber Abaci* (1202), Leonardo Fibonacci nêu bài toán về sự sinh sản của thỏ dẫn tới dãy số xác định bởi $$F_0 = F_1 = 1$$, $$F_2 = 2$$ và $$F_{n+1} = F_n + F_{n-1}$$ với $$n \in \mathbb{N}^*$$.

- **Công thức Binet:** Đặt $$a = \frac{1 + \sqrt{5}}{2}$$, $$b = \frac{1 - \sqrt{5}}{2}$$ là nghiệm của phương trình đặc trưng $$x^2 - x - 1 = 0$$. Khi đó:
$$F_{n-1} = \frac{1}{\sqrt{5}}\left(a^n - b^n\right), \quad \forall n \ge 1.$$
- **Bài toán 2:** $$F_n$$ là số nguyên gần nhất với $$x_n = \frac{1}{\sqrt{5}}\left(\frac{1 + \sqrt{5}}{2}\right)^n$$, vì $$\lvert F_n - x_n \rvert = \frac{\lvert b \rvert^n}{\sqrt{5}} < \frac{1}{\sqrt{5}} < \frac{1}{2}$$.
- **Bài toán 3:** Chứng minh $$F_0^2 + F_1^2 + \dots + F_n^2 = F_n F_{n+1}$$ bằng cách viết $$F_k^2 = F_k(F_{k+1} - F_{k-1}) = F_k F_{k+1} - F_{k-1} F_k$$ rồi cộng theo vế.
- **Tỉ số vàng:** $$\varphi = \frac{\sqrt{5} - 1}{2} \approx 0,618$$ xuất hiện trong định luật Lut Weige về sự sinh trưởng cành cây, cạnh thập giác đều nội tiếp đường tròn đơn vị và kiến trúc cổ đại (đền Parthenon, kim tự tháp Giza).

### 2. Nguyên lí Điríchlê — Những chú thỏ và những chiếc lồng
Nếu nhốt $$n + 1$$ chú thỏ vào $$n$$ chiếc lồng thì tồn tại ít nhất một lồng chứa từ 2 chú thỏ trở lên.

- **Bài toán 4:** Trong 101 số nguyên bất kì, tồn tại hai số có hai chữ số tận cùng giống nhau (chia cho 100 có tối đa 100 số dư).
- **Bài toán 5:** Xét 2014 số $$2012, 20122012, \dots$$ chia cho 2013: tồn tại hai số có cùng số dư, hiệu của chúng có dạng $$\overline{20122012\dots2012} \cdot 10^{4n}$$ chia hết cho 2013. Vì $$(10^{4n}, 2013) = 1$$ nên số gồm toàn bộ các khối 2012 đó chia hết cho 2013.
- **Bài toán 6:** Cho $$a, a+n, a+2n$$ đều là số nguyên tố lớn hơn 3. Chứng minh $$n \vdots 6$$ (do cả ba số đều lẻ nên $$n$$ chẵn; chia ba số cho 3 theo nguyên lí Điríchlê luôn có hai số đồng dư mod 3, hiệu của chúng là $$n$$ hoặc $$2n$$ chia hết cho 3, suy ra $$n \vdots 3$$).

### Bài tập tự luyện
1. Cho dãy Fibonacci $$\{F_n\}$$. Chứng minh:
   1) $$F_1 + F_2 + \dots + F_n = F_{n+2} - 1$$.
   2) $$F_2 + F_4 + \dots + F_{2n} = F_{2n+1} - 1$$.
   3) $$F_{2n}^2 = F_1 F_2 + F_2 F_3 + \dots + F_{2n-1} F_{2n}$$.
   4) $$F_n^2 - F_{n-1} F_{n+1} = (-1)^{n+1}$$.
2. Cho 5 số tự nhiên $$a, b, c, d, e$$. Chứng minh rằng hoặc tồn tại một số chia hết cho 5, hoặc một vài số có tổng chia hết cho 5.
3. Điền vào mỗi ô của bảng vuông $$5 \times 5$$ một trong các số $$-1, 0, 1$$. Chứng minh rằng trong các tổng theo hàng, cột và hai đường chéo luôn tồn tại hai tổng bằng nhau.
4. Cho 5 số nguyên dương đôi một khác nhau và đều nhỏ hơn 8. Chứng minh rằng luôn tồn tại một số bằng tổng hai số còn lại (hai số còn lại có thể bằng nhau hoặc khác nhau).
5. Chứng minh rằng trong 39 số tự nhiên liên tiếp luôn tìm được một số mà tổng các chữ số của nó chia hết cho 11.
6. Chứng minh rằng trong 12 số nguyên tố phân biệt luôn chọn được 6 số $$a_1, a_2, a_3, a_4, a_5, a_6$$ sao cho $$(a_1 - a_2)(a_3 - a_4)(a_5 - a_6) \vdots 1800$$.
7. Một tổ học tập có 5 học sinh. Khi viết chính tả, chỉ có bạn An mắc nhiều lỗi nhất là 5 lỗi. Chứng minh rằng trong 5 bạn đó có ít nhất 3 bạn mắc cùng một số lỗi hoặc không mắc lỗi nào.
8. Trong vòng chung kết cờ vua có 8 đấu thủ đấu vòng tròn một lượt. Chứng minh rằng tại bất kì thời điểm nào giữa các trận đấu cũng có hai đấu thủ đã đấu số trận như nhau hoặc chưa đấu trận nào.
9. Trong một cuộc thi có học sinh của 6 trường, gồm 1978 thí sinh đánh số báo danh từ 1 đến 1978. Chứng minh rằng tồn tại ít nhất một thí sinh có số báo danh gấp đôi số báo danh của một thí sinh khác cùng trường hoặc bằng tổng hai số báo danh của hai thí sinh khác cùng trường với mình.
10. Có 6 nhà khoa học viết thư trao đổi đôi một với nhau về một trong hai đề tài: Bảo vệ môi trường và Chương trình dân số. Chứng minh rằng có ít nhất 3 nhà khoa học trao đổi cùng một đề tài.
