---
layout: ttt_article
title: "Một số bài toán về số và chữ số"
slug: "mot-so-bai-toan-ve-so-va-chu-so"
issue: "192-193"
order: 90
pages: "9-10"
section: "Học ra sao?"
author: "Mai Văn Năm"
lang: vi
permalink: /ttt/192-193/mot-so-bai-toan-ve-so-va-chu-so/
---

*MAI VĂN NĂM (GV. THCS Khánh Hồng, Yên Khánh, Ninh Bình)*

*Bài viết này trình bày một số bài toán về số và chữ số quen thuộc. Để làm tốt dạng toán này, chúng ta cần nắm vững một số kiến thức cơ bản sau:*

- Các dấu hiệu chia hết cho $$2; 3; 5; 9; \dots$$
- Phân tích cấu tạo số: $$\overline{ab} = 10a + b$$, $$\overline{abc} = 100a + 10b + c = 10\overline{ab} + c$$.
- Tính chất chia hết của một tổng: Nếu $$a, b, c \in \mathbb{Z}, c \ne 0$$ và $$a \vdots c, b \vdots c$$ thì $$a + b \vdots c$$.

*Sau đây là một số bài toán minh họa:*

**Bài toán 1.** Tìm một số tự nhiên có 4 chữ số biết rằng chữ số hàng đơn vị gấp 6 lần chữ số hàng chục và tổng các chữ số của số đó bằng 9.

*Lời giải.* Gọi số cần tìm có dạng $$\overline{abcd}$$ với $$a, b, c$$ và $$d$$ là các chữ số và $$a$$ khác 0. Do chữ số hàng đơn vị gấp 6 lần chữ số hàng chục nên $$d = 6; c = 1$$.

Mặt khác tổng các chữ số bằng 9 suy ra $$a + b = 2$$. Ta chọn các cặp số sau:

- Nếu $$a = 1$$ thì $$b = 1$$. Ta tìm được số 1116.
- Nếu $$a = 2$$ thì $$b = 0$$. Ta tìm được số 2016.

Vậy có hai số thỏa mãn bài toán là 1116 và 2016.

**Bài toán 2.** Tổng của hai số tự nhiên bằng 183. Nếu xóa chữ số hàng đơn vị của số lớn thì được số bé. Tìm hai số đó.

*Lời giải.* Nếu số lớn là số có hai chữ số thì khi xóa đi một chữ số sẽ được số bé là số có một chữ số. Khi đó tổng hai số nhỏ hơn 183.

Do đó số lớn là số có ba chữ số, số bé là số có hai chữ số.

Gọi hai số đó là $$\overline{abc}$$ và $$\overline{ab}$$ với $$a, b, c$$ là các chữ số và $$a$$ khác 0.

Từ $$\overline{abc} + \overline{ab} = 183$$ suy ra $$a = 1$$.

Ta có $$\overline{1bc} + \overline{1b} = 183 \Rightarrow 11b + c = 73$$.

Ta lại có 73 chia 11 dư 7 và $$11b$$ chia hết cho 11 suy ra $$c$$ chia 11 dư 7.

Suy ra $$c = 7 \Rightarrow b = 6$$.

Vậy hai số cần tìm là 167 và 16.

**Bài toán 3.** Tổng của hai số tự nhiên bằng 440. Nếu xóa đi chữ số bên phải của số lớn thì ta được số bé. Tìm hai số đó.

*Lời giải.* Tổng hai số bằng 440 nên số lớn phải là số có 3 chữ số.

Gọi số lớn là $$\overline{abc}$$ với $$a, b, c$$ là các chữ số và $$a$$ khác 0. Theo giả thiết ta có số bé là $$\overline{ab}$$.

Suy ra $$\overline{abc} + \overline{ab} = 440 \Rightarrow 11\overline{ab} + c = 440 \Rightarrow c \vdots 11 \Rightarrow c = 0 \Rightarrow \overline{ab} = 440 : 11 = 40$$.

Vậy hai số cần tìm là 400 và 40.

**Bài toán 4.** Tìm các số tự nhiên có ba chữ số chia hết cho 9 mà chữ số hàng đơn vị của nó là 4.

*Lời giải.* Gọi số cần tìm là $$\overline{abc}$$ với $$a, b$$ và $$c$$ là các chữ số và $$a$$ khác 0.

Do chữ số hàng đơn vị là 4 nên số đó có dạng là $$\overline{ab4}$$. Số này chia hết cho 9 nên $$a + b + 4$$ chia hết cho 9.

Suy ra $$a + b = 5$$ hoặc $$a + b = 14$$.

- **TH1.** $$a + b = 5$$
  - Nếu $$a = 1$$ thì $$b = 4$$ và ngược lại. Ta tìm được hai số: 144 và 414.
  - Nếu $$a = 2$$ thì $$b = 3$$ và ngược lại. Ta tìm được hai số: 234 và 324.
  - Nếu $$a = 5$$ thì $$b = 0$$. Ta tìm được số 504.
- **TH2.** $$a + b = 14$$
  - Nếu $$a = 5$$ thì $$b = 9$$ và ngược lại. Ta tìm được hai số: 594 và 954.
  - Nếu $$a = 6$$ thì $$b = 8$$ và ngược lại. Ta tìm được hai số: 684 và 864.
  - Nếu $$a = 7$$ thì $$b = 7$$. Ta tìm được số 774.

**Bài toán 5.** Từ các chữ số $$1, 3, a, b$$ ($$a, b$$ khác nhau và khác $$1; 3; 0$$) viết được 24 số có 4 chữ số khác nhau có tổng bằng 113322. Tìm $$a$$ và $$b$$.

*Lời giải.* Ta chia 24 số lập được làm 4 nhóm, mỗi nhóm 6 số.

- Nhóm 1 gồm các số mà chữ số 1 đứng ở hàng nghìn.
- Nhóm 2 gồm các số mà chữ số 3 đứng ở hàng nghìn.
- Nhóm 3 gồm các số mà chữ số $$a$$ đứng ở hàng nghìn.
- Nhóm 4 gồm các số mà chữ số $$b$$ đứng ở hàng nghìn.

Như vậy ta thấy rằng các chữ số $$1, 3, a, b$$ đều xuất hiện ở các vị trí hàng nghìn, hàng trăm, hàng chục, hàng đơn vị mỗi vị trí 6 lần.

Suy ra tổng 24 số lập được bằng:

$$6 \cdot (1000 + 100 + 10 + 1)(1 + 3 + a + b) = 113322 \Rightarrow a + b = 13.$$

Không mất tổng quát giả sử $$a > b$$.

- Nếu $$a = 9$$ thì $$b = 4$$.
- Nếu $$a = 8$$ thì $$b = 5$$.
- Nếu $$a = 7$$ thì $$b = 6$$.

Vậy các cặp số $$(a, b)$$ thỏa mãn bài toán là $$(9; 4), (8; 5), (7; 6)$$.

**Bài toán 6.** Có bao nhiêu số tự nhiên có ba chữ số khác nhau mà tổng các chữ số của nó bằng 20?

*Lời giải.* Ta phân tích 20 thành tổng của các bộ ba số có một chữ số, trong đó các số đều khác nhau như sau:

$$20 = 9 + 8 + 3 = 9 + 7 + 4 = 9 + 6 + 5 = 8 + 7 + 5 = 8 + 6 + 4.$$

Ta thấy có 5 bộ số khác nhau thỏa mãn điều kiện bài toán.

Ứng với mỗi bộ số này, ta lập được 6 số có ba chữ số khác nhau.

Vậy số các số lập được là $$5 \cdot 6 = 30$$ (số).

## Bài tập vận dụng

**Bài 1.** Một người nói năm sinh của người đó là tổng của các số có ba chữ số giống nhau và đều chia hết cho 9. Hỏi người đó sinh năm nào?

**Bài 2.** Tìm tất cả các số có ba chữ số khác nhau chia hết cho 9 mà chữ số hàng chục là 5.

**Bài 3.** Cho 4 chữ số khác nhau và khác 0 là $$a, b, c, d$$. Biết tổng các số có 4 chữ số khác nhau tạo thành từ 4 chữ số trên là 133320. Tìm các chữ số $$a, b, c, d$$.

**Bài 4.** Tìm một số biết rằng bình phương của nó là số chính phương nhỏ nhất có 4 chữ số.
