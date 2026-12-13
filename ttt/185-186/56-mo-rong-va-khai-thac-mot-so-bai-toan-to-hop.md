---
layout: ttt_article
title: "Mở rộng và khai thác một số bài toán tổ hợp (Tiếp theo kì trước)"
issue: "185-186"
section: "Dành cho các nhà toán học nhỏ"
author: "ThS. Trịnh Hoài Dương (GV. THCS Giảng Võ, Ba Đình, Hà Nội), ThS. Lê Đình Trường (Học viện Aladdin)"
pages: "56–60"
order: 560
---

*(Tiếp theo kì trước)*

**Bài toán 2.** Cho $$X$$ là một tập hợp gồm $$700$$ số nguyên dương đôi một khác nhau, mỗi số không lớn hơn $$2006$$. Chứng minh trong tập hợp $$X$$ luôn tìm được hai phần tử $$x, y$$ sao cho $$x - y$$ thuộc tập hợp $$E = \{3;\; 6;\; 9\}$$.

*(Đề thi vào lớp 10 THPT chuyên Đại học Sư phạm Hà Nội năm học 2006 - 2007)*

**Lời giải. Cách 1.** Theo nguyên lí Dirichlet thì trong $$700 = 3 \cdot 233 + 1$$ số có ít nhất $$234$$ số có cùng số dư khi chia cho $$3$$. Gọi $$234$$ số đó là $$a_1, a_2, \ldots, a_{234}$$ với $$1 \le a_1 < a_2 < \ldots < a_{234} \le 2006$$.

Giả sử không tồn tại hai số $$a_i, a_j$$ nào thỏa mãn $$a_i - a_j \in \{3;\; 6;\; 9\}$$. Do đó $$a_i - a_j \ge 12$$ (vì $$a_i - a_j \,\vdots\, 3$$ và $$a_i \ne a_j$$). Trong $$234$$ số trên, hai số kề nhau hơn kém nhau ít nhất $$12$$ đơn vị nên $$a_{234} - a_1 \ge 234 \cdot 12 = 2808 > 2006$$ (vô lí).

Vậy điều giả sử là sai, suy ra đpcm.

**Chúng ta đi khai thác bài toán trên**

**Hướng khai thác 1.** Tìm thêm các cách giải cho bài toán trên.

**Cách 2.** Xét $$700$$ số nguyên dương đã cho đôi một khác nhau và sắp thứ tự như sau:

$$1 \le a_1 < a_2 < \ldots < a_{700} \le 2006.$$

Xét $$700 \cdot 3 = 2100$$ số nguyên dương trong bảng sau:

| | | | | |
| --- | --- | --- | --- | --- |
| $$a_1$$ | $$a_2$$ | $$\ldots$$ | $$a_{699}$$ | $$a_{700}$$ |
| $$a_1 + 3$$ | $$a_2 + 3$$ | $$\ldots$$ | $$a_{699} + 3$$ | $$a_{700} + 3$$ |
| $$a_1 + 9$$ | $$a_2 + 9$$ | $$\ldots$$ | $$a_{699} + 9$$ | $$a_{700} + 9$$ |

Vì $$2100$$ số trong bảng trên nhận các giá trị nguyên từ $$1$$ đến $$2006 + 9 = 2015$$ nên theo nguyên lí Dirichlet có ít nhất $$2$$ số nhận cùng một giá trị, hay là có hai số bằng nhau, hai số đó không cùng thuộc một hàng ngang, không cùng thuộc một hàng dọc.

Suy ra đpcm.

**Cách 3.** Ta chia dãy số nguyên dương từ $$1$$ đến $$2006$$ thành $$201$$ đoạn: $$[1;\; 10]$$, $$[11;\; 20]$$, $$\ldots$$, $$[1991;\; 2000]$$ và $$[2001;\; 2006]$$.

Vì có $$700 = 3 \cdot 201 + 7$$ số nguyên dương khác nhau nên theo nguyên lí Dirichlet có ít nhất $$4$$ số thuộc cùng một đoạn. Hiệu của hai số bất kì trong $$4$$ số này luôn lớn hơn $$0$$ và nhỏ hơn $$10$$. Trong $$4$$ số bất kì ta luôn chọn được hai số có cùng số dư khi chia cho $$3$$, hiệu hai số này chia hết cho $$3$$.

Suy ra đpcm.

**Hướng khai thác 2.**

- Ta có thể làm chặt bài toán bằng cách giảm số các số cho ban đầu hoặc tăng giá trị các số có thể nhận.

**Bài toán 2.1.** Cho $$X$$ là một tập hợp gồm $$a$$ số nguyên dương đôi một khác nhau, mỗi số không lớn hơn $$b$$. Chứng minh trong tập hợp $$X$$ luôn tìm được hai phần tử $$x, y$$ sao cho $$x - y$$ thuộc tập hợp $$E = \{3;\; 6;\; 9\}$$ trong mỗi trường hợp sau:

a) $$a = 607$$ và $$b = 2016$$;

b) $$a = 505$$ và $$b = 2016$$;

c) $$a = 504$$ và $$b = 2006$$.

**Lời giải.**

a) Với cách làm này ta có thể làm chặt bài toán bằng cách thay $$700$$ số bằng $$607$$ số và có thể tăng giá trị $$2006$$ lên $$2016$$.

Ta chia dãy số nguyên dương từ $$1$$ đến $$2016$$ thành $$202$$ đoạn: $$[1;\; 10]$$, $$[11;\; 20]$$, $$\ldots$$, $$[1991;\; 2000]$$, $$[2001;\; 2010]$$ và $$[2011;\; 2016]$$.

Vì có $$607 = 3 \cdot 202 + 1$$ số nguyên dương khác nhau nên theo nguyên lí Dirichlet có ít nhất $$4$$ số thuộc cùng một đoạn. Hiệu của hai số bất kì trong $$4$$ số này luôn lớn hơn $$0$$ và nhỏ hơn $$10$$. Trong $$4$$ số bất kì ta luôn chọn được hai số có cùng số dư khi chia cho $$3$$, hiệu hai số này chia hết cho $$3$$. Suy ra đpcm.

b) Ta cũng có thể mở rộng các khoảng chia thêm $$2$$ đơn vị nên từ $$1$$ đến $$2016$$ ta chia thành $$168$$ đoạn như sau: $$[1;\; 12]$$, $$[13;\; 24]$$, $$\ldots$$, $$[1993;\; 2004]$$ và $$[2005;\; 2016]$$. Khi đó ta chỉ cần $$505$$ số nếu mở rộng giá trị $$2006$$ thành $$2016$$.

c) Ta có thể làm chặt bài toán bằng cách thay $$700$$ số thành $$504$$ số như sau:

Gọi $$504$$ số nguyên dương đôi một khác nhau đã cho và sắp thứ tự như sau:

$$1 \le a_1 < a_2 < \ldots < a_{504} \le 2006.$$

Xét $$504 \cdot 4 = 2016$$ số nguyên dương trong bảng sau:

| | | | | |
| --- | --- | --- | --- | --- |
| $$a_1$$ | $$a_2$$ | $$\ldots$$ | $$a_{503}$$ | $$a_{504}$$ |
| $$a_1 + 3$$ | $$a_2 + 3$$ | $$\ldots$$ | $$a_{503} + 3$$ | $$a_{504} + 3$$ |
| $$a_1 + 6$$ | $$a_2 + 6$$ | $$\ldots$$ | $$a_{503} + 6$$ | $$a_{504} + 6$$ |
| $$a_1 + 9$$ | $$a_2 + 9$$ | $$\ldots$$ | $$a_{503} + 9$$ | $$a_{504} + 9$$ |

Vì $$2006$$ số trong bảng trên nhận các giá trị nguyên từ $$1$$ đến $$2006 + 9 = 2015$$ nên theo nguyên lí Dirichlet có ít nhất $$2$$ số nhận cùng một giá trị hay là có hai số bằng nhau. Lập luận tiếp như ở cách giải 2. Suy ra đpcm.

**Hướng khai thác 3.** Sáng tác bài toán mới.

Ta có thể thay điều kiện tập $$E = \{3;\; 6;\; 9\}$$ thành $$E = \{4;\; 8;\; 12\}$$ hoặc $$E = \{5;\; 10;\; 15\}$$ ta được hai bài toán sau:

**Bài toán 2.2.** Cho $$X$$ là một tập hợp gồm $$505$$ số nguyên dương đôi một khác nhau, mỗi số không lớn hơn $$2016$$. Chứng minh trong tập hợp $$X$$ luôn tìm được hai phần tử $$x, y$$ sao cho $$x - y$$ thuộc tập hợp $$E = \{4;\; 8;\; 12\}$$.

**Bài toán 2.3.** Cho $$A$$ là một tập hợp gồm $$506$$ số nguyên dương đôi một khác nhau, mỗi số không lớn hơn $$2016$$. Chứng minh trong tập hợp $$X$$ luôn tìm được hai phần tử $$x, y$$ sao cho $$x - y$$ thuộc tập hợp $$E = \{5;\; 10;\; 15\}$$.

**Bài toán 3.** Cho tập hợp $$A$$ gồm $$36$$ số tự nhiên liên tiếp từ $$1$$ đến $$36$$. Chứng minh trong $$25$$ phần tử bất kì của tập hợp $$A$$ luôn tìm được $$3$$ phần tử là $$3$$ số đôi một nguyên tố cùng nhau.

*(Đề thi vào lớp 10 trường THPT chuyên Hà Nội - Amsterdam, năm học 2014 - 2015)*

**Lời giải.** Xét các tập hợp $$B = \{2;\; 3;\; 5;\; 7;\; 11;\; 13;\; 17;\; 19;\; 23;\; 29;\; 31\}$$; $$C = \{4;\; 9;\; 25\}$$ và $$D = \{1;\; 8;\; 33;\; 35\}$$. Tập hợp $$B$$ gồm các số nguyên tố nhỏ hơn $$36$$.

Cả ba tập hợp này có $$18$$ số, còn lại $$18$$ số thuộc tập hợp $$A$$ và không thuộc các tập hợp $$B, C, D$$.

Trong $$25$$ số đã chọn thì có tối đa $$18$$ số không thuộc $$B, C, D$$. Suy ra có ít nhất $$7$$ số thuộc $$3$$ tập hợp $$B, C, D$$.

Theo nguyên lí Dirichlet tồn tại ít nhất $$3$$ số thuộc cùng $$1$$ tập hợp trong ba tập hợp $$B, C, D$$ nên $$3$$ số này nguyên tố cùng nhau.

Suy ra đpcm.

**Khai thác bài toán.**

**Hướng khai thác 1.** Tìm thêm cách giải cho bài toán trên.

**Cách 2.** Trong tập hợp $$A$$ ta có $$11$$ số nguyên tố là $$2, 3, 5, 7, 11, 13, 17, 19, 23, 29$$ và $$31$$.

Đặt $$A_1 = \{4;\; 9;\; 25\}$$, $$A_2 = \{1;\; 8;\; 27\}$$ và $$A_3 = \{16;\; 33;\; 35\}$$.

Dễ thấy các phần tử trong các tập hợp $$A_i$$ ($$i = 1, 2, 3$$) đôi một nguyên tố cùng nhau dù không có số nào là số nguyên tố.

Gọi $$T$$ là tập hợp con bất kì của $$A$$ chứa $$25$$ phần tử.

- **TH1.** Trong $$T$$ không có số nguyên tố nào thì $$A_i \subset T$$ ($$i = 1, 2, 3$$). Như vậy các phần tử của $$A_i$$ thỏa mãn yêu cầu bài toán.
- **TH2.** Trong $$T$$ có đúng một số nguyên tố thì tồn tại ít nhất $$2$$ trong $$3$$ tập hợp $$A_i \subset T$$ ($$i = 1, 2, 3$$). Khi đó các phần tử trong các tập hợp đó thỏa mãn yêu cầu bài toán.
- **TH3.** Trong $$T$$ có đúng hai số nguyên tố thì tồn tại ít nhất $$1$$ trong $$3$$ tập hợp $$A_i \subset T$$ ($$i = 1, 2, 3$$). Khi đó các phần tử trong tập hợp đó thỏa mãn yêu cầu bài toán.
- **TH4.** Trong $$T$$ có ít nhất $$3$$ số nguyên tố thì bộ ba số đó thỏa mãn yêu cầu bài toán.

Suy ra đpcm.

**Cách 3.**

- *Bổ đề: Cho tập hợp $$M$$ gồm $$6$$ số tự nhiên liên tiếp, $$Q$$ là tập hợp con gồm $$5$$ phần tử bất kì của $$M$$. Khi đó luôn tồn tại $$3$$ phần tử của $$Q$$ đôi một nguyên tố cùng nhau.*

**Chứng minh.**

- Nếu trong $$5$$ số đó có $$3$$ số lẻ thì chúng là ba số lẻ liên tiếp nên ba số đó đôi một nguyên tố cùng nhau.
- Nếu trong $$5$$ số đó có $$2$$ số lẻ và $$3$$ số chẵn, dễ thấy đó là $$3$$ số chẵn liên tiếp và trong đó có đúng $$1$$ số chia hết cho $$3$$ và nhiều nhất $$1$$ số chia hết cho $$5$$. Như vậy có ít nhất một số chẵn không chia hết cho cả $$3$$ và $$5$$. Ta chứng minh số chẵn đó cùng với $$2$$ số lẻ là $$3$$ số đôi một nguyên tố cùng nhau.

Gọi $$3$$ số đó là $$a_1, a_2, a_3$$. Vì $$a_1, a_2, a_3$$ cùng thuộc tập hợp $$M$$ nên $$1 \le \lvert a_i - a_j \rvert \le 5$$. (1)

Giả sử có $$(a_i, a_j) = p$$ với $$p \ge 7$$ (vì nếu $$p = 3$$ hoặc $$p = 5$$ thì vô lí), khi đó $$a_i = mp;\; a_j = np$$ ($$m \ne n$$).

Như vậy $$\lvert a_i - a_j \rvert = p\lvert m - n \rvert \ge p \cdot 1 \ge 7$$ (mâu thuẫn với $$(1)$$).

Vậy $$a_1, a_2, a_3$$ là ba số đôi một nguyên tố cùng nhau. Bổ đề được chứng minh.

- Quay trở lại bài toán: Ta chia tập hợp $$A$$ thành $$6$$ tập hợp, mỗi tập hợp gồm $$6$$ số tự nhiên liên tiếp $$A_k = \{6k + 1;\; 6k + 2;\; \ldots;\; 6k + 6\}$$ với $$k = 0, 1, 2, 3, 4, 5$$. Theo nguyên lí Dirichlet thì trong $$25$$ phần tử của tập hợp $$A$$ thì có ít nhất $$5$$ phần tử thuộc cùng một tập hợp $$A_k$$. Theo bổ đề trên ta có đpcm.

**Hướng khai thác 2.** Tổng quát bài toán:

Bản chất bài toán là chỉ ra $$5$$ số cùng thuộc tập hợp $$A_k = \{6k + 1;\; 6k + 2;\; \ldots;\; 6k + 6\}$$ với $$k = 0, 1, 2, 3, 4, 5$$. Tức là cho $$36$$ số nguyên dương từ $$1$$ đến $$36$$ thì ta cần lấy $$25 = 6 \cdot 4 + 1$$ số khác nhau trong $$36$$ số đã cho.

Ta cho $$k$$ nhận các giá trị khác, chẳng hạn từ $$0$$ đến $$499$$ tức là cho $$3000$$ số nguyên dương từ $$1$$ đến $$3000$$ thì ta cần lấy $$2001 = 500 \cdot 4 + 1$$ số khác nhau trong $$3000$$ số đã cho thì luôn tìm được $$3$$ số đôi một nguyên tố cùng nhau.

*Từ đó ta có bài toán tổng quát:*

**Bài toán 3.1.** Cho tập hợp $$A$$ gồm $$6k$$ số tự nhiên liên tiếp từ $$1$$ đến $$6k$$ ($$k \in \mathbb{N},\; k \ge 1$$).

Chứng minh rằng trong $$4k + 1$$ phần tử bất kì của tập hợp $$A$$ luôn tìm được $$3$$ phần tử là $$3$$ số đôi một nguyên tố cùng nhau.

*Lời giải bài toán này hoàn toàn tương tự như lời giải thứ hai.*

**Hướng khai thác 3.** Các bài toán tương tự.

**Bài toán 3.2.** Cho tập hợp $$A$$ gồm $$36$$ số tự nhiên liên tiếp từ $$1$$ đến $$36$$. Tìm số tự nhiên $$n$$ nhỏ nhất sao cho mọi tập hợp con $$n$$ phần tử của $$A$$ đều chứa $$3$$ phần tử là các số đôi một nguyên tố cùng nhau.

**Lời giải.** Trước hết ta chứng minh $$n > 24$$.

Đặt $$M_2 = \{2;\; 4;\; 6;\; \ldots;\; 36\}$$; $$M_3 = \{3;\; 6;\; 9;\; \ldots;\; 36\}$$; $$M_1 = M_2 \cup M_3$$; $$M_4 = M_2 \cap M_3$$.

Ta thấy tập hợp $$M_2$$ có $$18$$ phần tử, tập hợp $$M_3$$ có $$12$$ phần tử, tập hợp $$M_4$$ có $$6$$ phần tử.

Do đó tập hợp $$M_1$$ có $$18 + 12 - 6 = 24$$ phần tử.

Theo nguyên lí Dirichlet, mọi tập hợp con của $$M_1$$ chứa ít nhất $$3$$ phần tử đều có $$2$$ phần tử nằm trong $$M_2$$ hoặc $$M_3$$, hai phần tử này không nguyên tố cùng nhau.

Do đó $$n > 24$$. Ta chứng minh tiếp $$n = 25$$ thỏa mãn yêu cầu của đề bài như Bài toán 3.

Vậy $$n$$ nhỏ nhất là $$25$$.

*Một cách tự nhiên ta có bài toán tổng quát:*

**Bài toán 3.3.** Cho tập hợp $$A$$ gồm $$6k$$ số tự nhiên liên tiếp từ $$1$$ đến $$6k$$ ($$k \in \mathbb{N},\; k \ge 1$$). Tìm số tự nhiên $$n$$ nhỏ nhất sao cho mọi tập hợp con $$n$$ phần tử của $$A$$ đều chứa $$3$$ phần tử là các số đôi một nguyên tố cùng nhau.

**Hướng dẫn.** Với lập luận tương tự bài toán 1 ta chứng minh được $$4k + 1$$ là số tự nhiên nhỏ nhất thỏa mãn yêu cầu của bài toán.

Như vậy trong trường hợp tập hợp $$A$$ gồm $$6k$$ phần tử và số các phần tử nguyên tố cùng nhau là $$3$$ thì bài toán được giải quyết. Bây giờ nếu ta thay đổi các dữ kiện của bài toán thì sao? Các bạn hãy giải bài toán IMO 1991 sau đây:

**Bài toán 3.4.** Cho tập hợp $$A$$ gồm $$280$$ số tự nhiên liên tiếp từ $$1$$ đến $$280$$. Tìm số tự nhiên $$n$$ nhỏ nhất sao cho mọi tập hợp con $$n$$ phần tử của $$A$$ đều chứa $$5$$ phần tử là các số đôi một nguyên tố cùng nhau.

**Bài toán 4.** Có bao nhiêu số nguyên dương có ba chữ số $$\overline{abc}$$ thỏa mãn $$a \le b \le c$$?

*(IMSO 2015 tại Thái Lan)*

**Lời giải.**

- Nếu $$a = b = c$$ thì có $$9$$ số.
- Nếu $$a = b$$ hoặc $$b = c$$ thì có

$$2 \cdot C_9^2 \cdot 1 = 2 \times \frac{9 \times 8}{2 \times 1} = 72 \text{ số.}$$

- Nếu $$a < b < c$$ thì có

$$C_9^3 = \frac{9!}{3!(9 - 3)!} = 84 \text{ số.}$$

Vậy tất cả có $$9 + 72 + 84 = 165$$ số.

**Khai thác bài toán.**

**Hướng khai thác 1.** Tìm thêm cách giải khác:

Ta có $$a \le b \le c \Leftrightarrow 1 \le a < b + 1 < c + 2 \le 11$$.

Chọn $$3$$ số nguyên dương bất kì trong $$11$$ số từ $$1$$ đến $$11$$ thì có $$C_{11}^3$$ cách chọn.

Từ $$3$$ chữ số đó chỉ có $$1$$ cách sắp xếp các số theo thứ tự tăng dần.

Theo quy tắc nhân ta có kết quả là

$$1 \times C_{11}^3 = C_{11}^3 = \frac{11!}{3!(11 - 3)!} = \frac{9 \cdot 10 \cdot 11}{6} = 165 \text{ số.}$$

**Hướng khai thác 2.** Các bài toán tương tự:

*Ta thay đổi số chữ số của số cần đếm, chẳng hạn từ đếm số có 3 chữ số thành đếm số có 5 chữ số như sau:*

**Bài toán 4.1.** Có bao nhiêu số nguyên dương có 5 chữ số $$\overline{abcde}$$ sao cho $$a < b < c < d < e$$?

**Lời giải.** Chọn $$5$$ chữ số bất kì trong $$9$$ chữ số từ $$1$$ đến $$9$$ có $$C_9^5$$ cách chọn.

Từ $$5$$ chữ số đó chỉ có $$1$$ cách sắp xếp các số theo thứ tự tăng dần.

Số các số cần đếm là:

$$1 \times C_9^5 = C_9^5 = \frac{9!}{5!(9 - 5)!} = 126 \text{ số.}$$

*Ta bổ sung thêm điều kiện có thể có hai hay nhiều chữ số bằng nhau, chẳng hạn như bài tập sau:*

**Bài toán 4.2.** Có bao nhiêu số nguyên dương có 5 chữ số $$\overline{abcde}$$ sao cho $$a \le b < c < d \le e$$?

**Lời giải.** Ta có $$a \le b < c < d \le e$$.

Suy ra $$1 \le a < b + 1 < c + 1 < d + 1 < e + 2 \le 11$$.

Có $$C_{11}^5$$ cách chọn $$5$$ số nguyên dương trong $$11$$ số từ $$1$$ đến $$11$$.

Từ $$5$$ chữ số đó chỉ có $$1$$ cách sắp xếp các chữ số theo thứ tự tăng dần.

Số các số cần đếm là

$$1 \times C_{11}^5 = C_{11}^5 = \frac{11!}{5!(11 - 5)!} = 462 \text{ số.}$$

**Hướng khai thác 3.** Phát biểu bài toán dưới dạng khác.

Bài toán ban đầu có thể phát biểu dưới dạng:

**Bài toán 4.3.** Tìm số nghiệm nguyên dương của phương trình $$x_1 + x_2 + x_3 + x_4 = 12$$.

**Bài toán 4.4.** Chia $$12$$ cái kẹo cho $$4$$ bạn sao cho mỗi bạn có ít nhất một cái kẹo. Hỏi có tất cả bao nhiêu cách chia kẹo?

**Lời giải.** Đặt $$a_1 = x_1;\; a_2 = x_1 + x_2;\; a_3 = x_1 + x_2 + x_3;\; a_4 = x_1 + x_2 + x_3 + x_4$$.

Dễ thấy $$1 \le a_1 < a_2 < a_3 < a_4 = 12$$.

Suy ra $$1 \le a_1 < a_2 < a_3 \le 11$$.

Số nghiệm nguyên dương của phương trình bằng số bộ ba số $$(a_1, a_2, a_3)$$ thỏa mãn điều kiện trên. Với mỗi nhóm $$3$$ số tự nhiên phân biệt lấy từ $$11$$ số tự nhiên từ $$1$$ đến $$11$$, ta chỉ có một cách sắp xếp theo thứ tự tăng dần.

Vậy số nghiệm nguyên dương của phương trình đã cho là $$C_{11}^3 = \frac{11!}{3!8!} = 165$$.

Với cách phát biểu mới, ta xét một số các bài toán tương tự như sau:

**Bài toán 4.5.** Tìm số nghiệm nguyên dương của phương trình $$x_1 + x_2 + x_3 = 20$$.

**Bài toán 4.6.** Có bao nhiêu cách để chia $$20$$ chiếc bút chì đôi một khác nhau cho $$3$$ bạn nữ sao cho mỗi bạn có ít nhất $$1$$ chiếc bút chì?

*(IMC 2012 tại Đài Loan)*

**Bài toán 4.7.** Tìm số nghiệm nguyên dương của phương trình $$x_1 + x_2 + x_3 + x_4 = 2018$$.

**Lời giải.** Đặt $$a_1 = x_1;\; a_2 = x_1 + x_2;\; a_3 = x_1 + x_2 + x_3;\; a_4 = x_1 + x_2 + x_3 + x_4$$.

Dễ thấy $$1 \le a_1 < a_2 < a_3 < a_4 = 2018$$.

Suy ra $$1 \le a_1 < a_2 < a_3 \le 2017$$.

Số nghiệm nguyên dương của phương trình bằng số bộ ba số $$(a_1, a_2, a_3)$$ thỏa mãn điều kiện trên. Với mỗi nhóm $$3$$ số tự nhiên phân biệt lấy từ $$2017$$ số tự nhiên từ $$1$$ đến $$2017$$, ta chỉ có một cách sắp xếp theo thứ tự tăng dần.

Vậy số nghiệm nguyên dương của phương trình đã cho là $$C_{2017}^3$$.

**Bài toán 5.** Cho tập hợp

$$S = \{x \in \mathbb{Z} \mid 1 \le x \le 50\}.$$

Xét $$A$$ là một tập hợp con bất kì của tập hợp $$S$$ và có tính chất: Không có ba phần tử nào của tập hợp $$A$$ là số đo độ dài ba cạnh của một tam giác vuông.

a) Tìm một tập hợp $$A$$ có đúng $$40$$ phần tử và thỏa mãn điều kiện đề bài.

b) Có hay không có một tập hợp $$A$$ có đúng $$41$$ phần tử và thỏa mãn điều kiện đề bài? Hãy giải thích câu trả lời.

*(Đề thi vào lớp 10 trường THPT chuyên Hà Nội - Amsterdam, năm học 2018 - 2019)*

**Lời giải.**

a) Có thể có nhiều tập $$A$$ thỏa mãn điều kiện đề bài. Xét tập $$A$$ gồm $$40$$ phần tử còn lại của $$S$$ sau khi loại đi $$10$$ phần tử $$5, 10, 15, 20, 25, 30, 35, 40, 45, 50$$ của $$S$$. Ta sẽ chứng minh tập $$A$$ ở trên thỏa mãn đề bài.

Giả sử có bộ số nguyên $$(x; y; z)$$ với $$x; y; z \in A$$ thỏa mãn $$x^2 + y^2 = z^2$$.

Vì $$x; y; z \in A$$ nên $$x; y; z$$ đều không chia hết cho $$5$$ và $$x^2;\; y^2;\; z^2 \equiv 1;\; 4 \pmod{5}$$. (*)

Mặt khác $$x^2 + y^2 = z^2$$ nên $$z^2 \equiv 2;\; 5;\; 3;\; 0 \pmod{5}$$ mâu thuẫn với (*) nên điều giả sử là sai.

Do đó tập $$A$$ với $$40$$ phần tử vừa tìm thỏa mãn đề bài.

b) Có ít nhất một tập hợp $$A$$ có $$41$$ phần tử thỏa mãn. Thật vậy, khi bổ sung $$5$$ phần tử $$10, 15, 25, 40$$ và $$45$$ vào tập hợp $$A$$, ta thấy có tất cả $$9$$ bộ số tạo thành độ dài $$3$$ cạnh của một tam giác vuông là:

$$(6; 8; 10);\; (10; 24; 26);\; (9; 12; 15);\; (8; 15; 17);\; (15; 36; 39);\; (7; 24; 25);\; (24; 32; 40);\; (9; 40; 41) \text{ và } (27; 36; 45).$$

Như vậy ta chỉ cần loại đi $$4$$ phần tử $$8, 9, 24, 36$$ thì tập hợp $$A$$ có $$41$$ phần tử còn lại thỏa mãn đề bài.

**Hướng khai thác 1.** Phát biểu bài toán dưới dạng khác, dạng cực trị tổ hợp:

**Bài toán 5.1.** Cho tập hợp

$$S = \{x \in \mathbb{Z} \mid 1 \le x \le 50\}.$$

Xét $$A$$ là một tập hợp con bất kì của tập hợp $$S$$ và $$A$$ có $$n$$ phần tử. Tìm giá trị lớn nhất của $$n$$ để tập hợp $$A$$ có tính chất: Không có ba phần tử nào của tập hợp $$A$$ là số đo độ dài ba cạnh của một tam giác vuông.

**Bài toán 5.2.** Cho bảng ô vuông kích thước $$3 \times n$$ ($$3$$ hàng; $$n$$ cột, $$n$$ là số tự nhiên lớn hơn $$1$$) được tạo bởi các ô vuông nhỏ kích thước $$1 \times 1$$. Mỗi ô vuông nhỏ được tô bởi một trong hai màu xanh hoặc đỏ. Tìm số $$n$$ bé nhất để với mọi cách tô màu như thế luôn tìm được hình chữ nhật tạo bởi các ô vuông nhỏ $$1 \times 1$$ sao cho $$4$$ ô vuông nhỏ $$1 \times 1$$ ở $$4$$ góc của hình chữ nhật đó cùng màu.

*(Đề thi vào lớp 10 trường THPT chuyên Hà Nội - Amsterdam, năm học 2014 - 2015)*

**Bài toán 6.** Xét tập hợp $$S$$ gồm các số nguyên dương có tính chất: Với hai phần tử phân biệt bất kì $$x, y$$ thuộc $$S$$, ta luôn có $$30\lvert x - y \rvert \ge xy$$. Hỏi tập hợp $$S$$ có thể có nhiều nhất bao nhiêu phần tử?

*(Đề thi vào lớp 10 trường THPT chuyên Hà Nội - Amsterdam, năm học 2017 - 2018)*

**Lời giải.** Xét $$a_1, a_2, \ldots, a_n$$ là $$n$$ số nguyên dương của tập $$S$$ thỏa mãn đề bài.

Giả sử $$a_1 < a_2 < \ldots < a_n$$.

Ta có

$$30(a_{i+1} - a_i) \ge a_i a_{i+1} \quad (\forall i = \overline{1, n - 1})$$

$$\Rightarrow \frac{1}{a_i} - \frac{1}{a_{i+1}} \ge \frac{1}{30} \quad (\forall i = \overline{1, n - 1}). \quad (*)$$

Ta sẽ chứng minh $$n \le 10$$.

Thật vậy giả sử ngược lại $$n \ge 11$$. (1)

Từ (*) ta có $$\frac{1}{a_i} - \frac{1}{a_{i+1}} \ge \frac{1}{30}$$ ($$\forall i = \overline{6, n - 1}$$).

Suy ra

$$\sum_{i=6}^{n-1} \left(\frac{1}{a_i} - \frac{1}{a_{i+1}}\right) \ge \frac{n - 6}{30}$$

$$\Rightarrow \frac{1}{a_6} - \frac{1}{a_n} \ge \frac{n - 6}{30}$$

$$\Rightarrow \frac{1}{6} \ge \frac{1}{a_6} \ge \frac{n - 6}{30} + \frac{1}{a_n} > \frac{n - 6}{30} \quad (\text{vì } a_6 \ge 6)$$

$$\Rightarrow n < 11 \quad \text{(mâu thuẫn với } (1)\text{)}.$$

Suy ra điều giả sử là sai.

Do đó $$n \le 10$$.

Mặt khác, ta chỉ ra được một tập hợp $$S$$ có $$10$$ phần tử là $$S = \{1;\; 2;\; 3;\; 4;\; 5;\; 6;\; 8;\; 11;\; 18;\; 45\}$$.

Từ đó, tập hợp $$S$$ có thể có nhiều nhất là $$10$$ phần tử.
