---
layout: ttt_article
title: "Có khẳng định được không? & Kết quả: Số điểm được tô màu (TTT2 số 161+162)"
slug: "41-compa-vui-tinh-co-khang-dinh-duoc-khong"
section: "Compa vui... tính"
author: "Tạ Thập (TP. Hồ Chí Minh) & Anh Compa"
issue: "164-165"
month: 11
year: 2016
magazine_pages: "41"
lang: vi
permalink: /ttt/164-165/41-compa-vui-tinh-co-khang-dinh-duoc-khong/
---

## Kì này: Có khẳng định được không?

**Bài toán.** Một số cung của một đường tròn được tô bởi hai màu xanh và đỏ, tổng số đo độ dài của các cung được tô đỏ bằng $$\frac{1}{4}$$ độ dài đường tròn và tổng số đo độ dài của các cung được tô xanh bằng $$\frac{1}{5}$$ độ dài đường tròn. Bạn Toán nói với bạn Thơ: “Trên đường tròn luôn tìm được $$4$$ điểm $$A, B, C, D$$ sao cho tứ giác $$ABCD$$ là hình chữ nhật và các điểm $$A, B, C, D$$ không bị tô màu”.

Bạn có biết tại sao bạn Toán lại khẳng định được như vậy không?

*TẠ THẬP (TP. Hồ Chí Minh)*

## Kết quả: Số điểm được tô màu *(TTT2 số 161+162)*

Gọi $$T$$ là số các trung điểm được tô đỏ của các đoạn thẳng tạo bởi $$2016$$ điểm phân biệt $$A_1, A_2, A_3, \dots, A_{2016}$$.

a) Xét giá trị lớn nhất của $$T$$. Nối mỗi điểm với $$2015$$ điểm còn lại ta được $$2015$$ đoạn thẳng. Vì có $$2016$$ điểm nên sau khi nối như thế có $$2016 \cdot 2015$$ lần nối và mỗi đoạn thẳng được nối $$2$$ lần, do đó số đoạn thẳng được nối là $$1008 \cdot 2015 = 2031120$$. Nếu các trung điểm đều khác nhau thì có tất cả $$2031120$$ trung điểm và giá trị lớn nhất của $$T$$ bằng $$2031120$$. Điều này có được khi thực hiện thuật toán vẽ hình như sau. Đầu tiên lấy $$3$$ điểm không thẳng hàng $$A_1, A_2, A_3$$ và tô màu các trung điểm của chúng, do $$A_1, A_2, A_3$$ là $$3$$ đỉnh một tam giác nên $$3$$ trung điểm của chúng phân biệt nhau. Vẽ một đường thẳng $$d_1$$ qua $$A_1$$ mà không đi qua $$A_2, A_3$$ và không đi qua các trung điểm đã có. Vẽ đường thẳng $$d_2$$ qua $$A_2$$ mà không đi qua $$A_1, A_3$$ và không đi qua các trung điểm đã có, gọi giao điểm của $$d_1$$ và $$d_2$$ là $$A_4$$. Nối giao điểm mới $$A_4$$ với các điểm đã có và tô màu các trung điểm của chúng, nếu có $$2$$ trung điểm nào (cũ và mới) trùng nhau thì vẽ lại $$d_2$$ sao cho đạt điều kiện là có điểm $$A_4$$ mà tất cả các trung điểm đều khác nhau. Cứ tiếp tục làm như thế để có các điểm $$A_5, A_6, \dots, A_{2016}$$, do số các điểm và trung điểm là hữu hạn nên luôn vẽ được các điểm với điều kiện trên. Vậy giá trị lớn nhất của $$T$$ bằng $$2031120$$.

b) Xét giá trị nhỏ nhất của $$T$$. So sánh độ dài của tất cả $$2031120$$ đoạn thẳng của $$2016$$ điểm khác nhau tùy ý thì tồn tại độ dài lớn nhất là $$r$$ với hai đầu mút là $$A_1, A_2$$ (nếu khác thì đổi lại). Hai đường tròn tâm $$A_1$$ và $$A_2$$ với cùng bán kính $$r$$ cắt nhau tại hai điểm $$B, C$$. Do $$A_1A_j \le A_1A_2$$ với $$j$$ bằng $$2, 3, 4, \dots, 2016$$ nên tất cả các điểm đã vẽ đều nằm trong hình tròn tâm $$A_1$$ (kể cả đường biên). Tương tự, do $$A_2A_k \le A_2A_1$$ với $$k$$ bằng $$3, 4, \dots, 2016$$ nên tất cả các điểm đã vẽ đều nằm trong hình tròn tâm $$A_2$$ (kể cả đường biên), suy ra tất cả các điểm đã vẽ đều nằm trong $$S$$ là phần giao của $$2$$ hình tròn với đường biên của $$S$$ là hai cung tròn $$\widehat{BA_1C}$$ và $$\widehat{BA_2C}$$.

Dễ thấy với $$2016$$ điểm khác nhau, khi xét $$2015$$ đoạn thẳng $$A_1A_j$$ với $$j$$ bằng $$2, 3, \dots, 2016$$ thì có $$2015$$ trung điểm khác nhau và khi xét $$2014$$ đoạn thẳng $$A_2A_k$$ với $$k$$ bằng $$3, 4, \dots, 2016$$ thì có $$2014$$ trung điểm khác nhau. Giả sử $$2$$ đoạn thẳng $$A_1A_j$$ và $$A_2A_k$$ có trung điểm $$M$$ trùng nhau với $$A_j$$ là một điểm nằm trong $$S$$. Nếu $$A_j$$ nằm trên $$A_1A_2$$ thì

$$
A_2A_k = 2A_2M = 2(A_2A_j + A_jM) = 2A_2A_j + 2A_jM = 2A_2A_j + A_1A_j = A_1A_2 + A_jA_2 > A_1A_2.
$$

Nếu $$A_j$$ không nằm trên $$A_1A_2$$ lúc đó có hình bình hành $$A_1A_2A_jA_k$$ với góc $$\widehat{A_1A_2A_j}$$ là góc nhọn, suy ra góc $$\widehat{A_2A_1A_k}$$ là góc tù, do đó điểm $$A_k$$ nằm ngoài $$S$$, điều này không xảy ra. Như thế $$2$$ đoạn thẳng bất kì $$A_1A_j$$ và $$A_2A_k$$ có trung điểm khác nhau.

*(Xem tiếp trang 54)*
