---
layout: ttt_article
title: "Nguyên lí Dirichlet và những bài toán liên quan (Tiếp theo kì trước)"
slug: "22-nguyen-li-dirichlet-va-nhung-bai-toan-lien-quan"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "PGS. TS. Nguyễn Minh Tuấn"
issue: 153
month: 11
year: 2015
magazine_pages: "22"
lang: vi
permalink: /ttt/153/22-nguyen-li-dirichlet-va-nhung-bai-toan-lien-quan/
---

*PGS. TS. Nguyễn Minh Tuấn (GV. Đại học Giáo dục, Đại học Quốc gia Hà Nội)*

*(Tiếp theo kì trước)*

**Bài toán 8.** Cho $$100$$ số tự nhiên trong khoảng từ $$1$$ đến $$199$$. Chứng minh rằng tồn tại hai số trong các số đó mà số này chia hết cho số kia.

**Lời giải.** Kí hiệu $$100$$ số tự nhiên đó là $$a_1, a_2, a_3, \dots, a_{100}$$. Giả sử $$a_1 \le a_2 \le a_3 \le \dots \le a_{100}$$.

- Nếu trong các số đó có một số bằng $$1$$ thì bài toán được chứng minh.
- Nếu không có số nào bằng $$1$$ thì ta viết số $$a_i$$ ($$i = 1, 2, 3, \dots, 100$$) về dạng $$a_i = 2^{k_i} \cdot b_i$$ với $$b_i$$ là các số lẻ từ $$3$$ đến $$199$$. Vì các số $$b_i$$ chỉ có $$99$$ khả năng nên theo nguyên lí Dirichlet thì tồn tại hai số $$m < n$$ sao cho $$b_m = b_n$$. Khi đó $$a_n$$ chia hết cho $$a_m$$.

**Nhận xét.** Ta có thể tổng quát bài toán trên: Cho $$n$$ số tự nhiên lẻ từ $$1$$ đến $$2n - 1$$. Chứng minh rằng tồn tại hai số để số này chia hết cho số kia.

**Bài toán 9.** Cho $$19$$ số tự nhiên liên tiếp. Chứng minh rằng tồn tại ít nhất một số có tổng các chữ số chia hết cho $$10$$.

**Lời giải.** Gọi các số tự nhiên liên tiếp đã cho là $$a_1, a_2, a_3, \dots, a_{19}$$. Trong $$10$$ số đầu tiên tồn tại một số có tận cùng là $$0$$. Giả sử số đó là $$a_k$$. Gọi $$s$$ là tổng các chữ số của $$a_k$$ thì tổng các chữ số của $$a_k, a_{k+1}, a_{k+2}, a_{k+3}, \dots, a_{k+9}$$ lần lượt là $$s, s + 1, s + 2, s + 3, \dots, s + 9$$. Đó là $$10$$ số tự nhiên liên tiếp nên trong các số đó có một số chia hết cho $$10$$ là $$s + t$$. Lúc đó số $$a_{s+t}$$ có tổng các chữ số chia hết cho $$10$$.

**Bài toán 10.** Cho $$52$$ số tự nhiên bất kì. Chứng minh rằng luôn tồn tại hai số có tổng hoặc hiệu chia hết cho $$100$$.

**Lời giải.** Một số tự nhiên bất kì khi chia cho $$100$$ thì có $$100$$ khả năng dư là $$0, 1, 2, \dots, 99$$. Ta chia các số dư đó vào $$51$$ nhóm $$(0)$$, $$(1, 99)$$, $$(2, 98)$$, $$\dots$$, $$(49, 51)$$, $$(50)$$. Vì có $$52$$ số và có $$51$$ nhóm nên theo nguyên lí Dirichlet thì tồn tại hai số có số dư thuộc cùng một nhóm. Hai số đó có tổng chia hết cho $$100$$ nếu hai số dư khác nhau hoặc hiệu chia hết cho $$100$$ nếu hai số dư bằng nhau.

**Bài toán 11.** Trên mặt phẳng cho $$49$$ điểm. Biết rằng ba điểm bất kì trong số đó luôn tồn tại hai điểm có khoảng cách nhỏ hơn $$1$$. Chứng minh rằng tồn tại ít nhất $$25$$ điểm cùng thuộc một hình tròn bán kính bằng $$1$$.

**Lời giải.** Gọi $$A$$ là một trong số $$49$$ điểm đã cho. Vẽ hình tròn $$(A, 1)$$. Xét hai khả năng:

- Nếu tất cả các điểm nằm trong hình tròn $$(A, 1)$$, ta có điều phải chứng minh.
- Nếu có một điểm $$B$$ nào đó nằm ngoài hình tròn $$(A, 1)$$. Vẽ hình tròn $$(B, 1)$$. Gọi $$C$$ là một điểm bất kì khác $$A, B$$. Vì cứ ba điểm bất kì trong số đó luôn tồn tại hai điểm có khoảng cách nhỏ hơn $$1$$ nên điểm $$C$$ thuộc một trong hai hình tròn trên. Do $$49$$ điểm đều thuộc hai hình tròn trên nên theo nguyên lí Dirichlet thì tồn tại ít nhất $$25$$ điểm cùng thuộc một trong hai hình tròn.

## Bài tập

**Bài 1.** Giải vô địch bóng đá Anh có $$20$$ đội. Chứng minh rằng tại mọi thời điểm của vòng $$1$$ luôn tồn tại ít nhất hai đội có số trận đã đá bằng nhau.

**Bài 2.** Cho $$6$$ điểm trong mặt phẳng, trong đó không có ba điểm nào thẳng hàng. Cứ hai điểm được nối với nhau bởi một đoạn thẳng được tô màu đỏ hoặc màu xanh. Chứng minh rằng luôn tồn tại một tam giác có ba cạnh cùng màu.

**Bài 3.** Cho mười sáu điểm trong mặt phẳng, trong đó không có ba điểm nào thẳng hàng. Mỗi điểm được tô một trong ba màu đỏ, da cam hoặc vàng. Cứ hai điểm thì được nối với nhau bởi một đoạn thẳng được tô bởi màu lục hoặc màu lam. Chứng minh rằng tồn tại một tam giác có ba đỉnh cùng màu và ba cạnh cùng màu.

**Bài 4.** Một lớp học có $$37$$ học sinh. Chứng minh rằng có ít nhất $$4$$ học sinh có cùng tháng sinh.

**Bài 5.** Cho $$n$$ số nguyên dương. Chứng minh rằng trong các số đó tồn tại một số chia hết cho $$n$$, hoặc một số các số có tổng chia hết cho $$n$$.

**Bài 6.** Cho $$39$$ số tự nhiên liên tiếp. Chứng minh rằng tồn tại ít nhất một số có tổng các chữ số chia hết cho $$11$$.
