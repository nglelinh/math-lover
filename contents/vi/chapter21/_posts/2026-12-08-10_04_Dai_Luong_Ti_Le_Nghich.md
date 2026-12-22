---
layout: post
title: "Đại lượng tỷ lệ nghịch"
chapter: '21'
order: 4
lang: vi
categories:
- chapter21
lesson_type: required
excerpt: "Định nghĩa đại lượng tỷ lệ nghịch y = a/x, tính chất bảo toàn tích xy = a và bài toán năng suất, chuyển động."
---

Một đội thợ gồm $$4$$ người làm xong công việc trong $$6$$ ngày. Nếu tăng lên $$8$$ người (gấp đôi số người, năng suất như nhau) thì thời gian làm việc chỉ còn $$3$$ ngày (giảm một nửa). Đại lượng này tăng gấp bao nhiêu lần thì đại lượng kia giảm đi bấy nhiêu lần — đó là **tỷ lệ nghịch**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết hai đại lượng tỷ lệ nghịch qua công thức $$y = \dfrac{a}{x}$$ hay $$x \cdot y = a$$ ($$a \neq 0$$);
- phân biệt đại lượng tỷ lệ thuận (thương không đổi) với đại lượng tỷ lệ nghịch (tích không đổi);
- áp dụng tính chất $$x_1 y_1 = x_2 y_2$$ và $$\dfrac{x_1}{x_2} = \dfrac{y_2}{y_1}$$ để giải các bài toán về năng suất, chuyển động và bánh răng;
- biết cách chia một số thành các phần tỷ lệ nghịch với các số cho trước.

</div>

## Bài toán mở đầu

Nhà bác học Archimedes từng nói câu bất hủ về nguyên lí đòn bẩy: *"Hãy cho tôi một điểm tựa, tôi sẽ nhấc bổng Trái Đất lên."* Trong thực tế, khi ta dùng một thanh xà beng bẩy một tảng đá nặng, nếu khoảng cách từ điểm tựa đến tay ta (cánh tay đòn $$d$$) càng dài thì lực ấn cần thiết ($$F$$) càng nhỏ.

Cụ thể, để nâng một vật cần mô-men lực $$120\text{ N}\cdot\text{m}$$: nếu cánh tay đòn dài $$0{,}5\text{ m}$$ thì cần lực $$240\text{ N}$$; nếu tăng cánh tay đòn lên $$1{,}5\text{ m}$$ (gấp $$3$$ lần) thì lực cần dùng chỉ còn $$80\text{ N}$$ (giảm $$3$$ lần).

**Câu hỏi:** Nếu ta dùng một thanh đòn dài $$2{,}4\text{ m}$$ thì cần tác dụng lực bao nhiêu Newton, và đại lượng nào luôn giữ nguyên không đổi khi ta thay đổi chiều dài cánh tay đòn?

## Trực giác và Khám phá

Để cảm nhận trực giác của **tỷ lệ nghịch**, hãy nghĩ đến một hình chữ nhật có diện tích cố định bằng $$24\text{ cm}^2$$. Nếu chiều dài là $$x$$ (cm) và chiều rộng là $$y$$ (cm), ta luôn có:

$$x \cdot y = 24.$$

Thử thay đổi kích thước mà vẫn giữ nguyên diện tích $$24\text{ cm}^2$$:
- Nếu $$x = 4\text{ cm}$$ thì $$y = 6\text{ cm}$$.
- Nếu tăng chiều dài gấp đôi lên $$x = 8\text{ cm}$$ thì chiều rộng phải giảm một nửa xuống $$y = 3\text{ cm}$$.
- Nếu tăng chiều dài lên $$x = 12\text{ cm}$$ thì chiều rộng giảm xuống $$y = 2\text{ cm}$$.

Trong mọi trường hợp, **tích** $$x \cdot y$$ luôn không đổi. Điều này cũng giải thích vì sao tỉ số của đại lượng này lại bằng **nghịch đảo** tỉ số của đại lượng kia: $$\dfrac{4}{8} = \dfrac{1}{2}$$, còn $$\dfrac{6}{3} = \dfrac{2}{1}$$. Trên mặt phẳng tọa độ, đồ thị của $$y = \dfrac{a}{x}$$ không phải đường thẳng mà là hai nhánh đường cong (gọi là đường hypebol) không bao giờ cắt các trục tọa độ.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đại lượng tỷ lệ nghịch).** Nếu đại lượng $$y$$ liên hệ với đại lượng $$x$$ theo công thức:

$$y = \dfrac{a}{x} \qquad \text{hay} \qquad x \cdot y = a \quad (a \text{ là hằng số khác } 0)$$

thì ta nói **$$y$$ tỷ lệ nghịch với $$x$$ theo hệ số tỷ lệ $$a$$**.

Khi đó, $$x = \dfrac{a}{y}$$ nên $$x$$ cũng tỷ lệ nghịch với $$y$$ theo **cùng** hệ số tỷ lệ $$a$$.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1.** Nếu hai đại lượng $$x$$ và $$y$$ tỷ lệ nghịch với nhau thì:
1. **Tích hai giá trị tương ứng của chúng luôn không đổi** (bằng hệ số tỷ lệ):
   $$x_1 y_1 = x_2 y_2 = x_3 y_3 = \ldots = a.$$
2. **Tỉ số hai giá trị bất kì của đại lượng này bằng nghịch đảo tỉ số hai giá trị tương ứng của đại lượng kia:**
   $$\dfrac{x_1}{x_2} = \dfrac{y_2}{y_1}, \qquad \dfrac{x_1}{x_3} = \dfrac{y_3}{y_1}, \qquad \ldots$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Từ định nghĩa $$x \cdot y = a \neq 0$$, với hai cặp giá trị tương ứng $$(x_1; y_1)$$ và $$(x_2; y_2)$$ bất kì (khác $$0$$), ta có:

$$x_1 y_1 = a \qquad \text{và} \qquad x_2 y_2 = a \implies x_1 y_1 = x_2 y_2.$$

Áp dụng Tính chất 2 của tỷ lệ thức cho đẳng thức tích $$x_1 y_1 = x_2 y_2$$, ta thu được $$\dfrac{x_1}{x_2} = \dfrac{y_2}{y_1}$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Dùng nhầm công thức tỷ lệ thuận cho bài toán tỷ lệ nghịch:** Khi thấy số công nhân tăng từ $$4$$ lên $$8$$ mà lập tỷ lệ thức $$\dfrac{4}{8} = \dfrac{6}{t}$$ sẽ ra $$t = 12$$ ngày — vô lý vì nhiều người hơn lại làm lâu hơn! Luôn tự kiểm tra: *"Đại lượng này tăng thì đại lượng kia tăng hay giảm?"* trước khi lập phương trình.
2. **Nhầm lẫn khi chia một số theo tỷ lệ nghịch:** Chia $$130$$ thành ba phần $$x, y, z$$ tỷ lệ nghịch với $$2; 3; 4$$ nghĩa là $$2x = 3y = 4z$$ (tức tỷ lệ thuận với $$\dfrac{1}{2}; \dfrac{1}{3}; \dfrac{1}{4}$$), tuyệt đối **không** phải $$\dfrac{x}{2} = \dfrac{y}{3} = \dfrac{z}{4}$$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**So sánh nhanh Tỷ lệ thuận và Tỷ lệ nghịch.**

| Đặc điểm | Tỷ lệ thuận | Tỷ lệ nghịch |
| :--- | :--- | :--- |
| Công thức liên hệ | $$y = kx$$ ($$k \neq 0$$) | $$y = \dfrac{a}{x}$$ ($$a \neq 0$$) |
| Đại lượng không đổi | Thương số $$\dfrac{y}{x} = k$$ | Tích số $$x \cdot y = a$$ |
| Hệ số chiều ngược lại ($$x$$ theo $$y$$) | $$\dfrac{1}{k}$$ | Vẫn là $$a$$ |
| Quan hệ hai cặp giá trị | $$\dfrac{x_1}{x_2} = \dfrac{y_1}{y_2}$$ | $$\dfrac{x_1}{x_2} = \dfrac{y_2}{y_1}$$ |

</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tìm hệ số tỷ lệ và điền bảng).** Cho $$x$$ và $$y$$ là hai đại lượng tỷ lệ nghịch. Biết rằng khi $$x = -4$$ thì $$y = 6$$.

a) Tìm hệ số tỷ lệ $$a$$ và biểu diễn $$y$$ theo $$x$$.  
b) Điền giá trị thích hợp vào các ô trống:

| $$x$$ | $$-4$$ | $$-2$$ | $$3$$ | $$?$$ |
| :--- | :---: | :---: | :---: | :---: |
| $$y$$ | $$6$$ | $$?$$ | $$?$$ | $$-8$$ |

**Lời giải.**

a) Hệ số tỷ lệ $$a = x \cdot y = (-4) \cdot 6 = -24$$. Công thức: $$y = \dfrac{-24}{x}$$.

b) Tính lần lượt từng cột dựa vào $$x \cdot y = -24$$:
- Khi $$x = -2$$: $$y = \dfrac{-24}{-2} = 12$$.
- Khi $$x = 3$$: $$y = \dfrac{-24}{3} = -8$$.
- Khi $$y = -8$$: $$x = \dfrac{-24}{-8} = 3$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Bài toán chuyển động).** Một ô tô chạy từ A đến B với vận tốc $$50\text{ km/h}$$ hết $$4{,}2$$ giờ. Hỏi nếu chạy với vận tốc $$70\text{ km/h}$$ thì hết bao nhiêu giờ?

**Lời giải.**

Trên cùng quãng đường AB, vận tốc $$v$$ và thời gian $$t$$ tỷ lệ nghịch với nhau ($$v \cdot t = S_{\text{AB}}$$).

Gọi $$t$$ (giờ) là thời gian ô tô đi với vận tốc $$70\text{ km/h}$$. Ta có:
$$50 \cdot 4{,}2 = 70 \cdot t \implies 210 = 70t \implies t = \dfrac{210}{70} = 3\text{ giờ}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bài toán năng suất và nhân công).** Một đội công nhân gồm $$15$$ người dự định hoàn thành một công trình trong $$12$$ ngày. Do yêu cầu gấp, công trình phải hoàn thành sớm hơn $$3$$ ngày (tức là trong $$9$$ ngày). Hỏi cần điều động thêm bao nhiêu công nhân nữa (giả sử năng suất mỗi người như nhau)?

**Lời giải.**

Với cùng một khối lượng công việc, số công nhân và số ngày hoàn thành là hai đại lượng tỷ lệ nghịch.

Gọi $$x$$ (người) là tổng số công nhân cần thiết để làm xong trong $$9$$ ngày. Ta có:
$$15 \cdot 12 = x \cdot 9 \implies x = \dfrac{180}{9} = 20\text{ người}.$$

Số công nhân cần điều động thêm là: $$20 - 15 = 5$$ người.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Chia một số theo tỷ lệ nghịch).** Chia số $$130$$ thành ba phần tỷ lệ nghịch với $$2; 3; 4$$.

**Lời giải.**

Gọi ba phần lần lượt là $$x, y, z$$. Vì tỷ lệ nghịch với $$2; 3; 4$$ nên:
$$2x = 3y = 4z.$$

Chia cả dãy cho $$\operatorname{BCNN}(2, 3, 4) = 12$$:
$$\dfrac{2x}{12} = \dfrac{3y}{12} = \dfrac{4z}{12} \implies \dfrac{x}{6} = \dfrac{y}{4} = \dfrac{z}{3}.$$

Áp dụng tính chất dãy tỉ số bằng nhau:
$$\dfrac{x}{6} = \dfrac{y}{4} = \dfrac{z}{3} = \dfrac{x + y + z}{6 + 4 + 3} = \dfrac{130}{13} = 10.$$

Vậy $$x = 60$$, $$y = 40$$, $$z = 30$$. Kiểm tra: $$60 + 40 + 30 = 130$$ và $$2 \cdot 60 = 3 \cdot 40 = 4 \cdot 30 = 120$$ (đúng).
</div>

## Ứng dụng

- **Nguyên lí đòn bẩy (bài toán mở đầu):** Ta có $$F \cdot d = 120\text{ N}\cdot\text{m}$$. Khi dùng thanh đòn dài $$d = 2{,}4\text{ m}$$, lực cần thiết chỉ còn $$F = \dfrac{120}{2{,}4} = 50\text{ N}$$ — giảm đi gần $$5$$ lần so với cánh tay đòn $$0{,}5\text{ m}$$.
- **Truyền động bánh răng và líp xe đạp:** Khi hai bánh răng ăn khớp nhau (hoặc nối bằng dây xích), trong cùng một khoảng thời gian, số răng đi qua điểm tiếp xúc của hai bánh bằng nhau. Do đó, số vòng quay tỷ lệ nghịch với số răng: đĩa trước lớn (nhiều răng) kết hợp với líp sau nhỏ (ít răng) giúp bánh sau quay nhanh hơn trên đường bằng phẳng.
- **Định luật Boyle-Mariotte trong vật lý:** Ở nhiệt độ không đổi, áp suất $$P$$ và thể tích $$V$$ của một lượng khí xác định tỷ lệ nghịch với nhau ($$P \cdot V = \text{hằng số}$$): nén pít-tông làm thể tích giảm một nửa thì áp suất khí bên trong tăng gấp đôi.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa đồ thị hypebol đại lượng tỉ lệ nghịch xy = -40]({{ site.baseurl }}/public/images/chapter21/ex_10_04_inverse_prop.svg)

**Bài 1.** Cho biết $$x$$ và $$y$$ tỷ lệ nghịch với nhau. Khi $$x = 8$$ thì $$y = -5$$.
a) Tìm hệ số tỷ lệ $$a$$.  
b) Tính $$y$$ khi $$x = -4$$ và tính $$x$$ khi $$y = 20$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$a = x \cdot y = 8 \cdot (-5) = -40$$.  
b) Khi $$x = -4$$: $$y = \dfrac{-40}{-4} = 10$$. Khi $$y = 20$$: $$x = \dfrac{-40}{20} = -2$$.

</details>

**Bài 2.** Một người đi xe máy từ nhà đến nơi làm việc với vận tốc $$36\text{ km/h}$$ mất $$40$$ phút. Nếu người đó đi với vận tốc $$48\text{ km/h}$$ thì mất bao nhiêu phút?

<details markdown="1">
<summary>Đáp án</summary>

Trên cùng quãng đường, vận tốc và thời gian tỷ lệ nghịch:
$$36 \cdot 40 = 48 \cdot t \implies t = \dfrac{1440}{48} = 30\text{ phút}.$$

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Trong các cặp đại lượng sau, cặp nào **không** phải là hai đại lượng tỷ lệ nghịch? Giải thích.
a) Chiều dài và chiều rộng của các hình chữ nhật có cùng diện tích $$36\text{ cm}^2$$.  
b) Tuổi của anh và tuổi của em trong cùng một gia đình theo từng năm.  
c) Số vở loại $$10\,000$$ đồng mua được và số tiền của mỗi quyển vở khi có sẵn $$100\,000$$ đồng.

<details markdown="1">
<summary>Đáp án</summary>

Cặp **b) không tỷ lệ nghịch** (cũng không tỷ lệ thuận), vì hiệu số tuổi của anh và em luôn không đổi theo thời gian ($$x - y = \text{hằng số}$$), chứ không phải tích $$x \cdot y$$ không đổi. Các cặp a) và c) đều có tích không đổi nên là tỷ lệ nghịch.

</details>

**Bài 4.** Bảng sau có biểu diễn hai đại lượng $$x$$ và $$y$$ tỷ lệ nghịch không?

| $$x$$ | $$2$$ | $$4$$ | $$5$$ | $$10$$ |
| :--- | :---: | :---: | :---: | :---: |
| $$y$$ | $$15$$ | $$7{,}5$$ | $$6$$ | $$3$$ |

<details markdown="1">
<summary>Đáp án</summary>

**Có.** Ta kiểm tra tích ở cả $$4$$ cột: $$2 \cdot 15 = 30$$; $$4 \cdot 7{,}5 = 30$$; $$5 \cdot 6 = 30$$; $$10 \cdot 3 = 30$$. Tích luôn bằng $$30$$ nên $$x$$ và $$y$$ tỷ lệ nghịch với hệ số $$a = 30$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Chia số $$117$$ thành ba phần tỷ lệ nghịch với $$3; 4; 6$$.

<details markdown="1">
<summary>Đáp án</summary>

Gọi ba phần là $$x, y, z$$. Ta có $$3x = 4y = 6z$$.  
Chia cho $$\operatorname{BCNN}(3, 4, 6) = 12$$:
$$\dfrac{x}{4} = \dfrac{y}{3} = \dfrac{z}{2} = \dfrac{x + y + z}{4 + 3 + 2} = \dfrac{117}{9} = 13.$$
Vậy $$x = 52$$, $$y = 39$$, $$z = 26$$.

</details>

**Bài 6.** Ba vòi nước cùng chảy vào một bể cạn. Riêng vòi 1 chảy đầy bể trong $$4$$ giờ, vòi 2 trong $$6$$ giờ, vòi 3 trong $$8$$ giờ. Biết rằng trong cùng một thời gian, lượng nước mỗi vòi chảy được tỷ lệ nghịch với thời gian chảy đầy bể của vòi đó. Nếu mở cả ba vòi cùng lúc cho đến khi đầy bể thì tổng lượng nước chảy được là $$260\text{ m}^3$$. Tính lượng nước mỗi vòi đã chảy vào bể.

<details markdown="1">
<summary>Đáp án</summary>

Gọi lượng nước ba vòi chảy được lần lượt là $$x, y, z$$ ($$\text{m}^3$$). Vì $$x, y, z$$ tỷ lệ nghịch với $$4; 6; 8$$ nên:
$$4x = 6y = 8z.$$
Chia cho $$\operatorname{BCNN}(4, 6, 8) = 24$$:
$$\dfrac{x}{6} = \dfrac{y}{4} = \dfrac{z}{3} = \dfrac{x + y + z}{6 + 4 + 3} = \dfrac{260}{13} = 20.$$
Vậy vòi 1 chảy $$120\text{ m}^3$$, vòi 2 chảy $$80\text{ m}^3$$, vòi 3 chảy $$60\text{ m}^3$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Một bạn học sinh phát biểu: *"Nếu $$x$$ và $$y$$ tỷ lệ nghịch với nhau, khi $$x$$ tăng thêm $$25\%$$ thì $$y$$ cũng giảm đi đúng $$25\%$$."* Phát biểu này đúng hay sai? Nếu sai, $$y$$ thực sự giảm đi bao nhiêu phần trăm?

<details markdown="1">
<summary>Đáp án</summary>

**Sai.**  
Khi $$x$$ tăng $$25\%$$, giá trị mới là $$x_2 = 1{,}25 x_1 = \dfrac{5}{4} x_1$$.  
Vì $$x_1 y_1 = x_2 y_2$$ nên $$y_2 = \dfrac{x_1}{x_2} y_1 = \dfrac{4}{5} y_1 = 0{,}8 y_1$$.  
Vậy $$y$$ giảm đi $$1 - 0{,}8 = 0{,}2 = 20\%$$, **không phải** $$25\%$$.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8 (Tích hợp hai lần tỷ lệ nghịch).** Giả sử $$y$$ tỷ lệ nghịch với $$x$$ theo hệ số $$a$$ ($$a \neq 0$$), và $$z$$ tỷ lệ nghịch với $$y$$ theo hệ số $$b$$ ($$b \neq 0$$). Hãy viết công thức biểu diễn $$z$$ theo $$x$$. Theo em, $$z$$ và $$x$$ là hai đại lượng **tỷ lệ thuận** hay **tỷ lệ nghịch**?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $$x$$ và $$y$$ tỷ lệ nghịch, khi $$x = 6$$ thì $$y = -4$$. Tìm hệ số tỷ lệ $$a$$ và tính $$y$$ khi $$x = -3$$.

<details markdown="1">
<summary>Đáp án</summary>

$$a = x \cdot y = 6 \cdot (-4) = -24$$. Khi $$x = -3$$ thì $$y = \dfrac{-24}{-3} = 8$$.

</details>

**Bài tập 2 (Thông hiểu).** $$12$$ máy cày cày xong một cánh đồng hết $$5$$ ngày. Hỏi muốn cày xong cánh đồng đó trong $$3$$ ngày thì cần thêm bao nhiêu máy cày nữa (năng suất các máy như nhau)?

<details markdown="1">
<summary>Đáp án</summary>

Số máy cày và số ngày tỷ lệ nghịch với nhau. Tổng số máy cần thiết cho $$3$$ ngày là: $$n = \dfrac{12 \cdot 5}{3} = 20$$ máy.
Số máy cần thêm là: $$20 - 12 = 8$$ máy cày.

</details>

**Bài tập 3 (Vận dụng).** Hai bánh răng ăn khớp nhau: bánh lớn có $$60$$ răng, bánh nhỏ có $$24$$ răng. Khi bánh lớn quay được $$10$$ vòng thì bánh nhỏ quay được bao nhiêu vòng?

<details markdown="1">
<summary>Đáp án</summary>

Trong cùng thời gian, số răng ăn khớp là như nhau nên số vòng quay tỷ lệ nghịch với số răng:
$$60 \cdot 10 = 24 \cdot n \implies n = \dfrac{600}{24} = 25$$ vòng.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Tỷ lệ nghịch:** $$y = \dfrac{a}{x} \iff x \cdot y = a$$ ($$a \neq 0$$, tích không đổi). Cả hai chiều $$y$$ theo $$x$$ và $$x$$ theo $$y$$ đều có chung hệ số $$a$$.
- **Tính chất:** $$x_1 y_1 = x_2 y_2 = a$$ và $$\dfrac{x_1}{x_2} = \dfrac{y_2}{y_1}$$ (nghịch đảo tỉ số).
- **Chia tỷ lệ nghịch:** Chia một số tỷ lệ nghịch với $$m, n, p$$ nghĩa là đặt $$mx = ny = pz$$ (tương đương chia tỷ lệ thuận với $$\dfrac{1}{m}, \dfrac{1}{n}, \dfrac{1}{p}$$).

</div>
