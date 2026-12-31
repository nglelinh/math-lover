---
layout: ttt_article
title: "Mở rộng và khai thác một số bài toán tổ hợp"
slug: mo-rong-va-khai-thac-mot-so-bai-toan-to-hop
issue: "184"
month: 5
year: 2018
section: "Dành cho các nhà toán học nhỏ"
author: "Trịnh Hoài Dương; Lê Đình Trường"
pages: "22"
order: 220
lang: vi
permalink: /ttt/184/mo-rong-va-khai-thac-mot-so-bai-toan-to-hop/
---

**ThS. TRỊNH HOÀI DƯƠNG** *(GV. THCS Giảng Võ, Ba Đình, Hà Nội)*  
**ThS. LÊ ĐÌNH TRƯỜNG** *(Học viện Aladdin)*

**Bài toán 1.** Trên đường tròn cho 16 điểm được tô một trong ba màu xanh, đỏ hoặc vàng (mỗi điểm một màu). Mỗi đoạn thẳng nối giữa hai điểm trong 16 điểm trên được tô màu tím hoặc nâu (mỗi đoạn thẳng một màu). Chứng minh rằng: với mỗi cách tô màu, ta luôn chọn được một tam giác có ba đỉnh cùng màu và ba cạnh cùng màu. *(Đề thi vào lớp 10 THPT chuyên Khoa học tự nhiên Hà Nội năm học 1997-1998)*

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/184/figures/mo-rong-va-khai-thac-mot-so-bai-toan-to-hop-fig1.svg" alt="Đường tròn với 6 điểm cùng màu A, B, C, D, E, F và các đoạn thẳng xuất phát từ A">
</figure>

Trên đường tròn có 16 điểm được tô bởi 3 màu nên theo nguyên lí Dirichlet có ít nhất

$$\left[\dfrac{16}{3}\right] + 1 = 6 \text{ điểm cùng màu.}$$

Giả sử 6 điểm đó là $$A, B, C, D, E, F$$ cùng màu đỏ.

Nối $$AB, AC, AD, AE, AF$$ được 5 đoạn thẳng tô bởi hai màu nên theo nguyên lí Dirichlet thì có ít nhất

$$\left[\dfrac{5}{2}\right] + 1 = 3 \text{ đoạn thẳng cùng màu.}$$

Giả sử $$AB, AC, AD$$ có cùng màu nâu.

- Nếu một trong ba đoạn $$BC, BD$$ hoặc $$CD$$ có màu nâu, chẳng hạn $$BD$$ thì chọn được $$\triangle ABD$$.
- Nếu cả ba đoạn $$BC, BD$$ và $$CD$$ được tô màu tím, thì chọn được $$\triangle BCD$$.

*Trong chứng minh trên ta đã chuyển bài toán 1 về bài toán 1.1 đơn giản hơn như sau:*

**Bài toán 1.1.** Xét 6 đỉnh $$A, B, C, D, E$$ và $$F$$ của một lục giác lồi. Ta tô màu các đoạn thẳng nối hai điểm trong 6 điểm đó bằng các màu xanh và đỏ thì luôn tồn tại một tam giác có ba cạnh cùng màu.

**Nhận xét.** Ta có thể tìm hiểu bài toán, khai thác bài toán theo các hướng sau:

- Phát biểu bài toán tương tự.
- Tìm hiểu bản chất của bài toán.
- Xây dựng, sưu tầm các bài toán tương tự.
- Ta có thể chứng minh bài toán mạnh hơn là "có ít nhất hai tam giác có các đỉnh cùng màu và các cạnh cùng màu".

**Bài toán 1.2.** Chứng minh rằng từ sáu số vô tỉ tùy ý có thể chọn ra được ba số sao cho tổng của hai số bất kì trong ba số đó là một số vô tỉ.

**Lời giải.** Ta coi 6 số vô tỉ đó là 6 đỉnh của một lục giác lồi. Nếu 2 đỉnh có tổng là một số vô tỉ thì ta tô cạnh nối 2 đỉnh đó màu xanh, nếu 2 đỉnh có tổng là một số hữu tỉ thì ta tô cạnh nối 2 đỉnh đó màu đỏ.

- **TH1.** Tồn tại một tam giác có ba cạnh được tô màu xanh thì ba đỉnh của tam giác đó là ba số vô tỉ cần tìm.
- **TH2.** Tồn tại một tam giác có ba cạnh được tô màu đỏ, giả sử ba đỉnh của tam giác đó là $$a, b, c$$. Ta đặt $$p = a + b$$; $$q = b + c$$; $$r = c + a$$ khi đó $$p, q, r$$ là các số hữu tỉ. Suy ra $$a = \dfrac{p + r - q}{2}$$ là số hữu tỉ (mâu thuẫn với giả thiết $$a$$ là số vô tỉ).

Vậy luôn tồn tại ba số $$a, b, c$$ sao cho ba số $$a + b$$, $$b + c$$, $$c + a$$ đều là số vô tỉ.

**Bài toán 1.3.** Cho sáu số nguyên thỏa mãn cứ ba số bất kì trong sáu số đó luôn có hai số mà số này chia hết cho số kia hoặc ngược lại. Chứng minh rằng trong sáu số đó luôn tồn tại ba số $$a, b, c$$ mà $$a$$ chia hết cho $$b$$ và $$b$$ chia hết cho $$c$$.

**Lời giải.** Ta coi 6 số nguyên là 6 đỉnh của một lục giác lồi. Nếu 2 đỉnh $$a, b$$ mà $$a$$ chia hết cho $$b$$ hoặc $$b$$ chia hết cho $$a$$ thì ta tô cạnh

nối 2 đỉnh đó màu xanh, nếu 2 đỉnh $$a, b$$ mà $$a$$ không chia hết cho $$b$$ và $$b$$ không chia hết cho $$a$$ thì ta tô cạnh nối 2 đỉnh đó màu đỏ. Vì 3 số bất kì trong 6 số luôn tồn tại 2 số mà số này chia hết cho số kia hoặc ngược lại suy ra trong một tam giác bất kì tạo bởi 6 đỉnh trên luôn tồn tại ít nhất một cạnh màu xanh.

Theo Bài toán 1.1 thì luôn tồn tại một tam giác có ba cạnh cùng màu, mà tam giác này có ít nhất một cạnh màu xanh nên cả ba cạnh của tam giác đó màu xanh, thỏa mãn đề bài.

**Bài toán 1.4.** Trong mặt phẳng cho sáu điểm $$A_1, A_2, \dots, A_6$$ trong đó không có ba điểm nào thẳng hàng. Với ba điểm bất kì trong số sáu điểm này luôn tìm được hai điểm mà khoảng cách giữa chúng nhỏ hơn $$671$$. Chứng minh rằng trong số sáu điểm $$A_1, A_2, \dots, A_6$$ đã cho, luôn tìm được ba điểm là ba đỉnh của một tam giác có chu vi nhỏ hơn $$2013$$. *(Đề thi vào lớp 10 THPT chuyên Hà Nội - Amsterdam năm học 2013-2014).*

**Lời giải.** Ta coi 6 điểm là 6 đỉnh của một lục giác lồi. Nếu 2 đỉnh $$A_i, A_j$$ mà $$A_i A_j < 671$$ thì ta tô cạnh nối 2 đỉnh đó màu xanh, nếu 2 đỉnh $$A_i, A_j$$ mà $$A_i A_j \ge 671$$ thì ta tô cạnh nối 2 đỉnh đó màu đỏ. Vì 3 điểm bất kì trong số 6 điểm này luôn tìm được hai điểm mà khoảng cách giữa chúng nhỏ hơn $$671$$ suy ra trong một tam giác bất kì tạo bởi 6 điểm trên luôn tồn tại ít nhất một cạnh màu xanh.

Lập luận tương tự Bài toán 1.3 suy ra tồn tại một tam giác có ba cạnh được tô màu xanh nên tam giác đó có 3 cạnh đều nhỏ hơn $$671$$, tức là chu vi của tam giác đó nhỏ hơn $$2013$$.

**Bài toán 1.5.** Có 17 nhà bác học viết thư cho nhau, mỗi người viết thư cho những người còn lại bàn về 3 chủ đề (mỗi cặp nhà bác học chỉ thảo luận với nhau một chủ đề). Chứng minh rằng có ít nhất 3 nhà bác học thảo luận cùng một chủ đề. *(IMO 1964)*

**Lời giải.** Ta coi 17 nhà bác học là 17 điểm trên một đường tròn. Các cạnh nối hai điểm trong 17 điểm đó được tô bởi một trong 3 màu xanh, đỏ, vàng tương ứng với ba chủ đề. Ta cần chứng minh rằng tồn tại 3 điểm mà các cạnh được nối với nhau bởi cùng một màu *(Từ đây lập luận tương tự Bài toán 1 khi thay thế điểm bằng đoạn thẳng).*

Kí hiệu một điểm là $$A$$. Vì $$A$$ nối với 16 điểm còn lại bởi một trong ba màu nên theo nguyên lí Dirichlet tồn tại 6 điểm nối với $$A$$ bởi cùng một màu. Giả sử 6 điểm đó là $$B, C, D, E, F, G$$ nối với $$A$$ bởi màu xanh.

Nếu trong 6 điểm có 2 điểm nối với nhau bởi màu xanh, giả sử là $$B, C$$ thì 3 điểm $$A, B, C$$ được nối với nhau cùng một màu.

Nếu trong 6 điểm không có 2 điểm nào nối với nhau bởi màu xanh. Suy ra trong 6 điểm $$B, C, D, E, F, G$$ các cạnh được nối với nhau bởi 2 màu đỏ và vàng, khi đó tồn tại 3 điểm mà các cạnh được nối với nhau bởi một màu.

Vậy trong 17 điểm luôn tồn tại 3 điểm mà các cạnh được nối với nhau bởi cùng một màu hay là luôn tồn tại ba nhà bác học trao đổi với nhau về cùng một chủ đề.

*Các bạn hãy giải các bài toán tương tự sau nhé.*

**Bài toán 1.6.** Chứng minh rằng trong sáu người bất kì luôn tồn tại ba người đôi một quen nhau hoặc đôi một không quen nhau.

**Bài toán 1.7.** Cho $$n$$ thành phố, biết rằng cứ ba thành phố bất kì luôn tồn tại hai thành phố không có đường đi trực tiếp và hai thành phố có đường đi trực tiếp. Tìm số đường đi lớn nhất nối hai thành phố trong các thành phố trên.

**Bài toán 1.8.** Cho 6 điểm trên mặt phẳng trong đó không có ba điểm nào thẳng hàng và khoảng cách giữa các cặp điểm là các số khác nhau. Ta nối hai điểm bởi một đoạn thẳng. Chứng minh rằng trong các đoạn thẳng thu được, có một đoạn thẳng là cạnh dài nhất của một tam giác có 3 đỉnh là 3 trong 6 điểm đã cho và cũng là cạnh ngắn nhất của một tam giác khác có 3 đỉnh là 3 trong 6 điểm đã cho. *(Đề thi vào lớp 10 THPT chuyên KHTN Hà Nội năm học 2000-2001)*

**Bài toán 1.9.** Trong một nhóm có $$n$$ thành viên mà cứ ba người bất kì đều có hai người quen nhau và hai người không quen nhau. Chứng minh có thể xếp cả nhóm vào một bàn tròn để mỗi người ngồi cạnh nhau đều quen nhau.

*(Kì sau đăng tiếp)*
