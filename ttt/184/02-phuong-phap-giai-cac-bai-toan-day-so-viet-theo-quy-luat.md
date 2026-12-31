---
layout: ttt_article
title: "Phương pháp giải các bài toán dãy số viết theo quy luật"
issue: "184"
section: "Dành cho học sinh lớp 6 & 7"
author: "ThS. Bùi Thị Hồng Dung, ThS. Phạm Minh Tú (Khoa CNTT Trường Đại học Lao động - Xã hội, Hà Nội)"
pages: "2-3"
order: 20
---

## 1. Phương pháp dự đoán và quy nạp

Khi gặp các bài toán tính tổng dãy số viết theo quy luật, nếu chúng ta dự đoán được kết quả của bài toán thì có thể sử dụng phương pháp quy nạp toán học để giải.

Trong bài viết có sử dụng một số hằng đẳng thức mà có thể chứng minh bằng cách sử dụng tính chất phân phối của phép nhân với phép cộng.

$$A^2 - B^2 = (A - B)(A + B);$$

$$A^3 + B^3 = (A + B)(A^2 + AB + B^2);$$

$$(A + B)^2 = A^2 + 2AB + B^2.$$

**Bài toán 1.** Tính tổng $$S_n = 2 + 4 + 6 + \dots + 2n$$.

**Lời giải.** Ta nhận thấy $$S_1 = 2 = 1 \cdot 2$$

$$S_2 = 2 + 4 = 6 = 2 \cdot 3$$

$$S_3 = 2 + 4 + 6 = 12 = 3 \cdot 4$$

$$\dots$$

Ta dự đoán $$S_n = n(n + 1)$$. (1)

Chứng minh (sử dụng phương pháp quy nạp).

Với $$n = 1, 2, 3$$ ta thấy kết quả đúng.

Giả sử với $$n = k$$ ($$k \ge 1$$), ta có $$S_k = k(k + 1)$$. (2)

Ta cần phải chứng minh: $$S_{k+1} = (k + 1)(k + 2)$$. (3)

Thật vậy, cộng hai vế của (2) với $$2(k + 1)$$ ta có:

$$S_k + 2(k + 1) = k(k + 1) + 2(k + 1)$$

$$\Leftrightarrow S_{k+1} = (k + 1)(k + 2).$$

Suy ra (3) đúng.

Theo nguyên lí quy nạp toán học thì (1) được chứng minh. Vậy $$S_n = n(n + 1)$$.

## 2. Phương pháp nhân với một số hoặc lấy tổng hai dãy số

**Bài toán 2.** Tính tổng $$A = 1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + (n - 1)n$$. (1)

**Lời giải.** Nhân hai vế của $$A$$ với 3 ta được

$$3A = 3[1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + (n - 1)n]$$

$$3A = 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 3 + 3 \cdot 4 \cdot 3 + \dots + 3n(n - 1).$$

$$= 1 \cdot 2 \cdot 3 + 2 \cdot 3(4 - 1) + 3 \cdot 4(5 - 2) + \dots + (n - 1)n[(n + 1) - (n - 2)].$$

$$= 1 \cdot 2 \cdot 3 + 2 \cdot 3 \cdot 4 - 1 \cdot 2 \cdot 3 + \dots + (n - 1)n(n + 1) - (n - 2)(n - 1)n$$

$$= (n - 1)n(n + 1).$$

Suy ra $$A = \frac{(n - 1)n(n + 1)}{3}$$.

**Bài toán 3.** Hôm nay là Chủ nhật. Hỏi sau $$1^3 + 2^3 + 3^3 + \dots + 2008^3$$ ngày nữa sẽ là ngày thứ mấy trong tuần?

**Lời giải.** Đặt $$A = 1^3 + 2^3 + 3^3 + \dots + 2008^3$$

$$= 1^3 + 2008^3 + 2^3 + 2007^3 + \dots + 1004^3 + 1005^3.$$

Ta có

$$1^3 + 2008^3 = (1 + 2008)[1 - 2008 + 2008^2]$$

$$2^3 + 2007^3 = (2 + 2007)[2^2 - 2 \cdot 2007 + 2007^2]$$

$$\dots$$

$$1004^3 + 1005^3 = (1004 + 1005)[1004^2 - 1004 \cdot 1005 + 1005^2].$$

Mặt khác $$1 + 2008 = 2 + 2007 = \dots = 1004 + 1005 = 2009$$.

Vì 2009 chia hết cho 7 nên ngày đó là Chủ nhật.

## 3. Phương pháp sử dụng hằng đẳng thức

**Bài toán 4.** Tính giá trị của biểu thức sau:

$$A = \left(1 - \frac{1}{2^2}\right)\left(1 - \frac{1}{3^2}\right)\left(1 - \frac{1}{4^2}\right)\dots\left(1 - \frac{1}{2018^2}\right).$$

**Lời giải.** Sử dụng hằng đẳng thức $$a^2 - b^2 = (a - b)(a + b)$$, ta có

$$1 - \frac{1}{2^2} = \left(1 - \frac{1}{2}\right)\left(1 + \frac{1}{2}\right) = \frac{1}{2} \cdot \frac{3}{2}.$$

$$1 - \frac{1}{3^2} = \left(1 - \frac{1}{3}\right)\left(1 + \frac{1}{3}\right) = \frac{2}{3} \cdot \frac{4}{3}.$$

$$1 - \frac{1}{4^2} = \left(1 - \frac{1}{4}\right)\left(1 + \frac{1}{4}\right) = \frac{3}{4} \cdot \frac{5}{4}.$$

$$\dots$$

$$1 - \frac{1}{2017^2} = \left(1 - \frac{1}{2017}\right)\left(1 + \frac{1}{2017}\right) = \frac{2016}{2017} \cdot \frac{2018}{2017}.$$

$$1 - \frac{1}{2018^2} = \left(1 - \frac{1}{2018}\right)\left(1 + \frac{1}{2018}\right) = \frac{2017}{2018} \cdot \frac{2019}{2018}.$$

Suy ra

$$A = \frac{1}{2} \cdot \frac{3}{2} \cdot \frac{2}{3} \cdot \frac{4}{3} \cdot \frac{3}{4} \cdot \frac{5}{4} \dots \frac{2016}{2017} \cdot \frac{2018}{2017} \cdot \frac{2017}{2018} \cdot \frac{2019}{2018} = \frac{1}{2} \cdot \frac{2019}{2018} = \frac{2019}{4036}.$$

Tổng quát:

$$B = \left(1 - \frac{1}{2^2}\right)\left(1 - \frac{1}{3^2}\right)\left(1 - \frac{1}{4^2}\right)\dots\left(1 - \frac{1}{(n - 1)^2}\right)\left(1 - \frac{1}{n^2}\right) = \frac{n + 1}{2n}.$$

**Bài toán 5.** Tính tổng

$$S_n = \frac{1}{1 \cdot 2 \cdot 3} + \frac{1}{2 \cdot 3 \cdot 4} + \frac{1}{3 \cdot 4 \cdot 5} + \dots + \frac{1}{n(n + 1)(n + 2)}.$$

**Lời giải.** Sử dụng hằng đẳng thức

$$\frac{2}{n(n + 1)(n + 2)} = \frac{1}{n(n + 1)} - \frac{1}{(n + 1)(n + 2)}$$

ta có

$$S_n = \frac{1}{2}\left[\frac{1}{1 \cdot 2} - \frac{1}{2 \cdot 3}\right] + \frac{1}{2}\left[\frac{1}{2 \cdot 3} - \frac{1}{3 \cdot 4}\right] + \dots + \frac{1}{2}\left[\frac{1}{n(n + 1)} - \frac{1}{(n + 1)(n + 2)}\right]$$

$$= \frac{1}{2}\left[\frac{1}{1 \cdot 2} - \frac{1}{(n + 1)(n + 2)}\right] = \frac{n(n + 3)}{4(n + 1)(n + 2)}.$$

**Bài toán 6.** Tính tổng

$$S_n = \frac{3}{(1 \cdot 2)^2} + \frac{5}{(2 \cdot 3)^2} + \dots + \frac{2n + 1}{[n(n + 1)]^2}.$$

**Lời giải.** Sử dụng hằng đẳng thức

$$\frac{2k + 1}{[k(k + 1)]^2} = \frac{1}{k^2} - \frac{1}{(k - 1)^2},\quad k = 1;\ 2;\ 3;\ \dots;\ n.$$

Ta có

$$S_n = \left(1 - \frac{1}{2^2}\right) + \left(\frac{1}{2^2} - \frac{1}{3^2}\right) + \dots + \left(\frac{1}{n^2} - \frac{1}{(n + 1)^2}\right) = 1 - \frac{1}{(n + 1)^2} = \frac{n(n + 2)}{(n + 1)^2}.$$

## 4. Phương pháp thêm, bớt một số

**Bài toán 7.** So sánh giá trị biểu thức $$A = \frac{3}{4} + \frac{8}{9} + \frac{15}{16} + \dots + \frac{9999}{10000}$$ với các số 98 và 99.

**Lời giải.** Ta có

$$A = \left(1 - \frac{1}{4}\right) + \left(1 - \frac{1}{9}\right) + \left(1 - \frac{1}{16}\right) + \dots + \left(1 - \frac{1}{10000}\right)$$

$$= \left(1 - \frac{1}{2^2}\right) + \left(1 - \frac{1}{3^2}\right) + \left(1 - \frac{1}{4^2}\right) + \dots + \left(1 - \frac{1}{100^2}\right)$$

$$= 99 - \left(\frac{1}{2^2} + \frac{1}{3^2} + \frac{1}{4^2} + \dots + \frac{1}{100^2}\right)$$

$$= 99 - B < 99.$$

Ta có

$$B = \frac{1}{2^2} + \frac{1}{3^2} + \frac{1}{4^2} + \dots + \frac{1}{100^2} < \frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \frac{1}{3 \cdot 4} + \dots + \frac{1}{99 \cdot 100}.$$

Mặt khác $$\frac{1}{k(k + 1)} = \frac{1}{k} - \frac{1}{k + 1},\ \forall k \ge 1$$.

Suy ra

$$B < 1 - \frac{1}{2} + \frac{1}{2} - \frac{1}{3} + \frac{1}{3} - \frac{1}{4} + \dots + \frac{1}{99} - \frac{1}{100} < 1 - \frac{1}{100} < 1.$$

Do đó $$A = 99 - B > 99 - 1 = 98$$.

Vậy $$98 < A < 99$$.

Tổng quát:

$$(n - 2) < \frac{3}{4} + \frac{8}{9} + \frac{15}{16} + \dots + \frac{n^2 - 1}{n^2} < (n - 1).$$

## Bài tập vận dụng

**Bài 1.** Tính tổng

$$S_n = 1 + 3 + 5 + \dots + (2n + 1).$$

**Bài 2.** Chứng minh rằng:

$$1^3 + 2^3 + 3^3 + \dots + n^3 = \left[\frac{n(n + 1)}{2}\right]^2.$$

**Bài 3.** Tính tổng

$$C = 1 \cdot 2 \cdot 4 + 2 \cdot 3 \cdot 5 + \dots + n(n + 1)(n + 3).$$
