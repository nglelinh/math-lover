---
layout: ttt_article
title: "Đẳng thức với tính bất biến"
issue: "178"
slug: "dang-thuc-voi-tinh-bat-bien"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "Nguyễn Đức Trường"
pages: "22–23"
magazine_pages: "22–23"
order: 220
month: 12
year: 2017
lang: vi
permalink: /ttt/178/dang-thuc-voi-tinh-bat-bien/
---

*NGUYỄN ĐỨC TRƯỜNG (GV. THCS Đa Tốn, Gia Lâm, Hà Nội)*

*Các bài toán tổ hợp có sử dụng tính chất bất biến xuất hiện nhiều trong các đề thi học sinh giỏi và thi vào THPT chuyên. Bài viết này sẽ xét một số bài toán có sử dụng tính chất bất biến của các đẳng thức.*

**Bài toán 1.** Trên bảng đã viết dãy gồm 2015 số $$\frac{1}{1}; \frac{1}{2}; \frac{1}{3}; \dots; \frac{1}{2015}$$. Người ta thực hiện trò chơi sau: Mỗi lần xóa đi hai số $$u, v$$ bất kì trong dãy số và viết thêm vào dãy số một số có giá trị bằng $$u + v + uv$$. Sau khi thực hiện trò chơi như trên 2014 lần thì trên bảng chỉ còn một số. Hỏi số đó là số nào?

**Lời giải.** Nếu lúc đầu có dãy số $$u, v, a, b, c, \dots$$ thì sau khi thực hiện trò chơi ta có dãy số $$m, a, b, c, \dots$$

Đặt $$m = u + v + uv$$ thì $$m + 1 = (u + 1)(v + 1)$$. Do đó nếu cộng mỗi số của dãy số ban đầu với 1 thì mỗi lần thực hiện trò chơi xóa đi hai số $$u, v$$ và viết $$m$$ sẽ tương ứng với một lần xóa đi hai số $$u + 1, v + 1$$ và ta viết lên bảng số $$(u + 1)(v + 1)$$.

Ta thấy ở mọi thời điểm thì khi lấy mỗi số hạng trên bảng cộng với 1 và nhân các kết quả nhận được với nhau ta được một số không đổi và bằng:

$$
\left(\frac{1}{1} + 1\right)\left(\frac{1}{2} + 1\right)\left(\frac{1}{3} + 1\right)\cdots\left(\frac{1}{2015} + 1\right) = 2016.
$$

Vậy số cuối cùng còn lại trên bảng là 2015.

**Bài toán 2.** Ta viết lên bảng 99 số tự nhiên liên tiếp $$1, 2, 3, \dots, 99$$. Ta thực hiện trò chơi sau: Mỗi lần xóa ba số $$a, b, c$$ bất kì trên bảng rồi lại viết lên bảng số có giá trị là $$abc + ab + bc + ca + a + b + c$$. Trò chơi như trên được thực hiện cho đến khi trên bảng chỉ còn lại 1 số. Hỏi số cuối cùng còn lại trên bảng là số nào? *(Đề thi tuyển sinh lớp 10 THPT chuyên TP. Hà Nội, năm học 2017 - 2018)*

**Lời giải.** Nếu lúc đầu ta có dãy số $$a, b, c, x, y, z, \dots$$ thì sau một lần thực hiện trò chơi ta có dãy số $$m, x, y, z, \dots$$

Đặt $$m = abc + ab + bc + ca + a + b + c$$ thì $$m + 1 = (a + 1)(b + 1)(c + 1)$$.

Do đó nếu cộng mỗi số của dãy ban đầu với 1 thì sau mỗi lần thực hiện trò chơi trên sẽ tương ứng với việc xóa đi ba số $$a + 1, b + 1, c + 1$$ và viết lên bảng số $$(a + 1)(b + 1)(c + 1)$$.

Suy ra ở mọi thời điểm thực hiện trò chơi như trên nếu ta lấy mỗi số trên bảng cộng thêm 1 rồi nhân các kết quả nhận được với nhau ta được một số không đổi và bằng:

$$
(1 + 1)(2 + 1)(3 + 1)\cdots(99 + 1) = 100!.
$$

Vậy số cuối cùng còn lại trên bảng là $$100! - 1$$.

**Nhận xét.** Trong bài toán 1 và bài toán 2 ta sử dụng các hằng đẳng thức

- $$uv + u + v + 1 = (u + 1)(v + 1)$$.
- $$abc + ab + bc + ca + a + b + c + 1 = (a + 1)(b + 1)(c + 1)$$.

**Bài toán 3.** Cho dãy gồm 2017 số $$\frac{1}{1}; \frac{1}{2}; \frac{1}{3}; \dots; \frac{1}{2017}$$. Ta thực hiện trò chơi: Mỗi lần xóa hai số $$a, b$$ bất kì của dãy số và thay vào đó số có giá trị là $$2ab + a + b$$. Ta tiếp tục thực hiện trò chơi cho đến khi trên bảng còn lại đúng một số. Tìm số còn lại đó.

**Phân tích.** Ta sử dụng hằng đẳng thức: $$4ab + 2a + 2b + 1 = (2a + 1)(2b + 1)$$.

**Lời giải.** Nếu lúc đầu có dãy số $$a, b, x, y, z, \dots$$ thì sau một lần thực hiện trò chơi trên bảng có dãy số $$m, x, y, z, \dots$$

Đặt $$m = 2ab + a + b$$ thì $$2m + 1 = (2a + 1)(2b + 1)$$.

Ta nhân mỗi số của dãy số ban đầu với 2 rồi cộng với 1. Mỗi lần thực hiện trò chơi trên sẽ tương ứng với việc xóa hai số $$2a + 1, 2b + 1$$ sau đó viết số có giá trị là $$(2a + 1)(2b + 1)$$.

Ta thấy ở mọi thời điểm khi nhân mỗi số hạng trên bảng với 2 rồi cộng với 1 và nhân các kết quả nhận được với nhau ta được một số không đổi và bằng:

$$
\left(2 \cdot \frac{1}{1} + 1\right)\left(2 \cdot \frac{1}{2} + 1\right)\left(2 \cdot \frac{1}{3} + 1\right)\cdots\left(2 \cdot \frac{1}{2017} + 1\right) = 20037171.
$$

Vậy số cuối cùng còn lại trên bảng là 10818585. *(Lưu ý: bản in ghi 20037171 và 10818585.)*

**Bài toán 4.** Ta viết lên bảng 2017 số tự nhiên liên tiếp $$1, 2, 3, \dots, 2017$$. Ta thực hiện trò chơi: Mỗi lần xóa ba số $$a, b, c$$ bất kì trên bảng sau đó viết số có giá trị là $$abc - ab - bc - ca + a + b + c$$. Ta tiếp tục thực hiện trò chơi đến khi trên bảng chỉ còn một số. Tìm số đó.

**Phân tích.** Ta có hằng đẳng thức

$$
abc - ab - bc - ca + a + b + c - 1 = (a - 1)(b - 1)(c - 1).
$$

**Lời giải.** Nếu lúc đầu ta có dãy số $$a, b, c, x, y, z, \dots$$ thì sau một lần thực hiện trò chơi ta có dãy số $$m, x, y, z, \dots$$

Đặt $$m = abc - ab - bc - ca + a + b + c$$ thì $$m - 1 = (a - 1)(b - 1)(c - 1)$$.

Do đó nếu trừ mỗi số của dãy ban đầu cho 1 thì sau mỗi lần thực hiện trò chơi trên sẽ tương ứng với việc xóa đi ba số $$a - 1, b - 1, c - 1$$ và viết lên bảng số $$(a - 1)(b - 1)(c - 1)$$.

Suy ra ở mọi thời điểm thực hiện trò chơi như trên khi lấy mỗi số trên bảng trừ đi 1 rồi nhân các kết quả nhận được với nhau ta được một số không đổi và bằng:

$$
(1 - 1)(2 - 1)(3 - 1)\cdots(2017 - 1) = 0.
$$

Vậy số cuối cùng còn lại trên bảng là $$0 + 1 = 1$$.

### Bài tập

**Bài 1.** Ta viết lên bảng 2017 số tự nhiên liên tiếp $$1, 2, 3, \dots, 2017$$. Ta thực hiện trò chơi sau: Mỗi lần xóa bốn số $$a, b, c, d$$ bất kì rồi viết số có giá trị là $$abcd + abc + abd + acd + bcd + ab + bc + ca + ad + bd + cd + a + b + c + d$$. Tiếp tục thực hiện trò chơi cho đến khi trên bảng chỉ còn lại một số. Tìm số còn lại đó.

**Phân tích.** Vận dụng đẳng thức:

$$
abcd + abc + abd + acd + bcd + ab + bc + ca + ad + bd + cd + a + b + c + d + 1 = (a + 1)(b + 1)(c + 1)(d + 1).
$$

**Bài 2.** Các số $$1, 2, 3, \dots, 2017$$ được viết lên bảng. Ta thực hiện trò chơi sau: Mỗi lần xóa hai số $$a, b$$ bất kì rồi viết số có giá trị là $$a + b - 1$$. Hỏi số cuối cùng còn lại trên bảng là số nào?

**Bài 3.** Trên bảng đã viết 2017 số dạng $$\frac{1009}{k}$$ với $$k = 1, 2, 3, \dots, 2017$$. Ta thực hiện trò chơi sau: Mỗi lần xóa hai số $$a, b$$ bất kì rồi viết số có giá trị là $$2ab - a - b + 1$$. Sau một số lần xóa thì trên bảng chỉ còn lại một số. Tìm số cuối cùng còn lại trên bảng.

**Bài 4.** Trên bảng cho bốn số. Mỗi lần ta thực hiện trò chơi thay hai số $$a, b$$ trong bốn số đó bởi hai số $$a + b + \sqrt{a^2 + b^2}$$ và $$a + b - \sqrt{a^2 + b^2}$$, giữ nguyên hai số còn lại. Giả sử ban đầu trên bảng có bốn số $$2; 3; 4; 5$$ thì sau một số lần thực hiện trò chơi như trên ta có thể thu được bốn số mới đều nhỏ hơn 1 hay không? Vì sao?

**Bài 5.** Trên bảng viết các số $$\frac{1}{2015}; \frac{2}{2015}; \dots; \frac{2014}{2015}; \frac{2015}{2015}$$. Ta thực hiện trò chơi sau: Mỗi lần xóa hai số $$a, b$$ bất kì rồi viết số có giá trị là $$a + b - 5ab$$. Sau một số lần thực hiện trò chơi thì trên bảng chỉ còn lại một số. Hỏi số cuối cùng còn lại trên bảng là số nào? *(Đề thi tuyển sinh lớp 10 THPT chuyên tỉnh Bình Thuận, năm học 2015 - 2016)*

**Bài 6.** Trên bảng viết các số $$\frac{1}{96}; \frac{2}{96}; \frac{3}{96}; \dots; \frac{96}{96}$$. Ta thực hiện trò chơi sau: Mỗi lần xóa hai số $$a, b$$ bất kì rồi viết số có giá trị là $$a + b - 2ab$$. Hỏi sau 95 lần thực hiện trò chơi thì số cuối cùng còn lại trên bảng là số nào?

**Bài 7.** Trên bảng viết 2013 số $$\frac{1}{1}, \frac{1}{2}, \frac{1}{3}, \dots, \frac{1}{2013}$$. Ta thực hiện trò chơi sau: Mỗi lần xóa hai số $$x, y$$ bất kì rồi viết số có giá trị là $$z = \frac{xy}{1 + x + y}$$. Sau một số lần thực hiện phép trò chơi thì trên bảng còn lại một số. Tìm số cuối cùng còn lại.

**Bài 8.** Trên bảng ta viết hai số 1 và 5. Ta viết tiếp các số tiếp theo theo quy tắc sau: Nếu có hai số $$x, y$$ phân biệt thì ghi thêm số $$z = x + y + xy$$ lên bảng. Hỏi với cách viết thêm các số như trên thì ở một thời điểm nào đó trên bảng xuất hiện các số 2015 và $$2015^{2014}$$ hay không? *(Đề thi tuyển sinh lớp 10 THPT chuyên Hà Tĩnh, năm học 2014 - 2015)*

**Bài 9.** Trên bảng người ta viết ba số $$\sqrt{2}; 1; 1 + \sqrt{2}$$. Ta thực hiện trò chơi như sau: Mỗi lần ta xóa hai số nào đó trong ba số trên bảng, giả sử xóa $$a$$ và $$b$$ rồi viết hai số mới là $$\frac{a + b}{\sqrt{2}}$$ và $$\frac{\lvert a - b \rvert}{\sqrt{2}}$$, đồng thời giữ nguyên số còn lại. Sau mỗi lần thực hiện trò chơi trên bảng luôn có ba số. Chứng minh rằng dù ta có chơi bao nhiêu lần thì trên bảng không thể đồng thời có ba số $$\frac{1}{\sqrt{2}}; 2; \sqrt{2}$$.

**Bài 10.** Trên bảng ta viết 2017 số tự nhiên liên tiếp $$1, 2, 3, \dots, 2017$$. Ta thực hiện trò chơi sau: Xóa ba số $$a, b, c$$ bất kì trên bảng rồi viết lên bảng số có giá trị là $$4abc + 2ab + 2bc + 2ca + a + b + c$$. Ta tiếp tục thực hiện trò chơi đến khi trên bảng còn lại đúng một số. Tìm số còn lại đó.

**Bài 11.** Trên bảng ta viết 2017 số $$\frac{1}{1}, \frac{1}{2}, \frac{1}{3}, \dots, \frac{1}{2017}$$. Ta thực hiện trò chơi sau: Mỗi lần xóa ba số $$a, b, c$$ bất kì trên bảng rồi viết số có giá trị là $$4abc - 2ab - 2bc - 2ca + a + b + c$$. Ta tiếp tục thực hiện trò chơi cho đến khi trên bảng còn lại đúng một số. Tìm số còn lại đó.
