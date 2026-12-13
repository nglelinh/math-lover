---
layout: ttt_article
title: "Một số bài toán về phân tích cấu tạo số"
slug: "02-mot-so-bai-toan-ve-phan-tich-cau-tao-so"
section: "Dành cho học sinh lớp 6 & 7"
author: "Trần Văn Vinh (GV. TH Thụy An, Thái Thụy, Thái Bình)"
issue: 166
month: 12
year: 2016
magazine_pages: "2"
lang: vi
permalink: /ttt/166/02-mot-so-bai-toan-ve-phan-tich-cau-tao-so/
---

*Ta đã biết cấu tạo số tự nhiên là một phần kiến thức quan trọng trong chuyên đề số tự nhiên. Sau đây là bài viết về cách tìm số tự nhiên có 2 chữ số trở lên thỏa mãn yêu cầu nào đó.*

**Bài toán 1.** Tìm số có bốn chữ số biết rằng khi xóa chữ số hàng trăm và đổi chữ số hàng đơn vị với chữ số hàng nghìn của số đó cho nhau thì ta được số nhỏ hơn số phải tìm là 1404 đơn vị.

**Bài giải.** Gọi số phải tìm là $$\overline{abcd}$$ ($$a, b, c, d < 10,\ a > 0$$).

Khi xóa chữ số hàng trăm và đổi chữ số hàng đơn vị với chữ số hàng nghìn cho nhau ta được số $$\overline{dca}$$ ($$d > 0$$).

Theo bài ra ta có $$\overline{abcd} = 1404 + \overline{dca}$$.

$$
\begin{aligned}
&\Rightarrow 1000a + 100b + 10c + d = 1404 + 100d + 10c + a \\
&\Rightarrow 9(111a - 11d) = 1404 - 100b.
\end{aligned}
$$

Vì $$9(111a - 11d)$$ chia hết cho 9 nên để $$100b$$ chia hết cho 9 thì $$b = 0$$ hoặc $$b = 9$$.

- Nếu $$b = 0$$ thì khi đó $$9(111a - 11d) = 1404 \Rightarrow 111a = 156 + 11d$$.

Vì $$167 \le 156 + 11d \le 255$$ (do $$0 < d < 9$$) nên $$a = 2$$.

Ta có $$156 + 11d = 222 \Rightarrow d = 6$$.

Lần lượt thay $$c = 0, 1, 2, 3, 4, 5, 6, 7, 8, 9$$ và thử lại ta được các số thỏa mãn là 2006; 2016; 2026; 2036; 2046; 2056; 2066; 2076; 2086; 2096.

- Nếu $$b = 9$$ thì khi đó ta có $$9(111a - 11d) = 1404 - 900$$.

Suy ra $$111a = 56 + 11d$$.

Vì $$67 \le 56 + 11d \le 155$$ nên $$a = 1$$.

Vì $$a = 1$$ nên ta có $$56 + 11d = 111$$. Suy ra $$d = 5$$.

Lần lượt thay $$c = 0, 1, 2, 3, 4, 5, 6, 7, 8, 9$$ và thử lại ta được các số thỏa mãn là 1905; 1915; 1925; 1935; 1945; 1955; 1965; 1975; 1985; 1995.

Vậy các số cần tìm là 2006; 2016; 2026; 2036; 2046; 2056; 2066; 2076; 2086; 2096; 1905; 1915; 1925; 1935; 1945; 1955; 1965; 1975; 1985; 1995.

**Bài toán 2.** Tìm số có bốn chữ số biết rằng nếu đổi chỗ chữ số hàng đơn vị với chữ số hàng chục ta được một số bằng tổng của số ban đầu với 5 lần tổng các chữ số của nó.

**Bài giải.** Gọi số phải tìm là $$\overline{abcd}$$ ($$a, b, c, d < 10,\ a > 0$$).

Theo bài ra ta có

$$
\begin{aligned}
\overline{abcd} + 5(a + b + c + d) &= \overline{abdc} \\
\Rightarrow 100\overline{ab} + 10c + d + 5(a + b + c + d) &= 100\overline{ab} + 10d + c \\
\Rightarrow 5a + 5b &= 4d - 14c \\
\Rightarrow 5(a + b) &= 2(2d - 7c).
\end{aligned}
$$

Thấy $$2(2d - 7c)$$ chia hết cho 2 nên $$(a + b)$$ phải chia hết cho 2.

Mà $$a > 0$$ nên $$a + b = 2;\ 4;\ 6;\ 8;\ 10;\ 12;\ 14;\ 16;\ 18$$.

- Nếu $$a + b = 2$$ thì ta có $$2(2d - 7c) = 10$$. Suy ra $$d = 6$$ và $$c = 1$$. Xét các trường hợp sau:
  - $$a = 1;\ b = 1$$ ta có số 1116.
  - $$a = 2;\ b = 0$$ ta có số 2016.
- Nếu $$a + b = 4$$ thì $$2(2d - 7c) = 20$$. Suy ra $$d = 5;\ c = 0$$. Xét các trường hợp sau:
  - $$a = 1;\ b = 3$$ ta có số 1305.
  - $$a = 2;\ b = 2$$ ta có số 2205.
  - $$a = 3;\ b = 1$$ ta có số 3105.
  - $$a = 4;\ b = 0$$ ta có số 4005.
- Nếu $$a + b = 6$$ thì $$2(2d - 7c) = 30$$. Suy ra $$(2d - 7c) = 15$$. Không có giá trị nào của $$d$$ và $$c$$ thỏa mãn trường hợp này.

Tương tự đối với $$a + b = 8;\ 10;\ 12;\ 14;\ 16;\ 18$$ cũng không có giá trị $$c;\ d$$ nào thỏa mãn.

Vậy các số thỏa mãn yêu cầu đề bài là 1116; 2016; 1305; 2205; 3105; 4005.

## Bài tập

**Bài 1.** Tìm số có bốn chữ số biết rằng khi xóa chữ số hàng chục và đổi chỗ chữ số hàng đơn vị với chữ số hàng nghìn của số đó cho nhau ta được số nhỏ hơn số phải tìm là 1414 đơn vị.

**Bài 2.** Tìm số có bốn chữ số biết rằng nếu đổi chỗ chữ số hàng chục với chữ số hàng trăm ta được một số bằng tổng của số ban đầu với 10 lần tổng các chữ số của nó.
