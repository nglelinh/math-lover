---
layout: ttt_article
title: "Ứng dụng chia hết trong bài toán thực tế"
issue: "274"
month: 12
year: 2025
lang: vi
section: "Giải toán thế nào?"
author: "Cao Văn Dũng (Trường THPT chuyên Hà Nội-Amsterdam), Nguyễn Đức Hải (Trường Liên cấp TH&THCS Ngôi sao, Hà Nội)"
pages: "2-5"
order: 2
permalink: /ttt/274/02-ung-dung-chia-het-trong-bai-toan-thuc-te/
---

**CAO VĂN DŨNG** *(Trường THPT chuyên Hà Nội-Amsterdam)*  
**NGUYỄN ĐỨC HẢI** *(Trường Liên cấp TH&THCS Ngôi sao, Hà Nội)*

### I. Lý thuyết

**1. Định lí Bézout về ước chung lớn nhất**

Cho hai số nguyên $$a, b$$ không đồng thời bằng $$0$$ và $$d = (a, b)$$. Khi đó luôn tồn tại hai số nguyên $$x, y$$ thỏa mãn $$ax + by = d$$.

**Hệ quả.** Điều kiện để phương trình $$ax + by = c$$ có nghiệm nguyên $$(x, y)$$ là $$c \vdots d$$.

**2. Phương pháp giải phương trình nghiệm nguyên $$ax + by = c$$**

- Chia cả hai vế cho $$d = (a, b)$$ để rút gọn phương trình.
- Xét tính chất chia hết, chặn giá trị của biến hoặc phối hợp cả hai phương pháp.

**3. Bài toán tìm giá trị nhỏ nhất của biểu thức $$ax + by$$ biết $$ax + by \ge m$$**

- Chứng minh $$ax + by \vdots d$$, đặt $$ax + by = dk$$ ($$k \in \mathbb{N}$$).
- Chặn giá trị của $$k$$.
- Suy ra $$ax + by \ge c$$ rồi tìm ít nhất một giá trị của $$x, y$$ để dấu bằng xảy ra.

### II. Một số bài toán áp dụng

**Bài toán 1.** Một cửa hàng bán hai loại sản phẩm: Loại I giá $$350\,000$$ đồng/sản phẩm, loại II giá $$60\,000$$ đồng/sản phẩm. Có một ngày, cửa hàng bán được cả hai loại sản phẩm với tổng doanh thu là $$2\,640\,000$$ đồng. Hỏi ngày đó cửa hàng đã bán bao nhiêu sản phẩm mỗi loại?

**Lời giải.** Gọi số sản phẩm loại I và loại II bán được trong ngày tương ứng là $$x$$ (sản phẩm) và $$y$$ (sản phẩm) với $$x, y \in \mathbb{N}^*$$.

Theo bài ra ta có

$$
350000x + 60000y = 2640000
$$

hay $$35x + 6y = 264$$.

Suy ra $$35x = 264 - 6y \vdots 6$$ mà $$(35, 6) = 1$$ nên $$x \vdots 6$$.

Mặt khác $$0 < 35x < 264$$ nên $$0 < x < 8$$, suy ra $$x = 6$$, $$y = 9$$ (thỏa mãn).

Vậy ngày hôm đó cửa hàng bán được $$6$$ sản phẩm loại I và $$9$$ sản phẩm loại II.

**Nhận xét.** Bài toán đưa về việc giải phương trình nghiệm nguyên dương $$ax + by = c$$. Ở đây ta dùng cả phương pháp chia hết và phương pháp chặn giá trị của biến để giải quyết.

**Bài toán 2.** Đội tuyển học sinh giỏi của một trường có từ $$30$$ đến $$80$$ bạn. Số học sinh nam gấp $$3,5$$ lần số học sinh nữ. Biết rằng các học sinh nam có thể xếp thành hàng $$3$$ bạn mà không lẻ bạn nào. Hỏi đội tuyển đó có bao nhiêu bạn nữ?

**Lời giải.** Gọi số bạn nữ trong đội tuyển là $$x$$ (bạn) với $$x \in \mathbb{N}^*$$.

Số bạn nam trong đội tuyển là $$\dfrac{7x}{2}$$ (bạn), suy ra $$7x \vdots 2$$, dẫn đến $$x \vdots 2$$.

Đặt $$x = 2k$$ ($$k \in \mathbb{N}^*$$) thì số bạn nam trong đội tuyển là $$\dfrac{7 \cdot 2k}{2} = 7k$$ (bạn).

Vì các học sinh nam có thể xếp thành hàng $$3$$ bạn mà không lẻ bạn nào nên $$7k \vdots 3$$, dẫn đến $$k \vdots 3$$.

Đặt $$k = 3m$$ ($$m \in \mathbb{N}^*$$) thì đội tuyển có $$21m$$ bạn nam và $$6m$$ bạn nữ nên có tất cả $$27m$$ học sinh.

Lại có $$30 \le 27m \le 80$$ nên $$1 < m < 3$$, suy ra $$m = 2$$ (thỏa mãn).

Vậy số bạn nữ trong đội tuyển là $$12$$ bạn.

**Nhận xét.** Điểm mấu chốt là phải khai thác được "triệt để" tính chất chia hết của đại lượng $$x$$, từ đó bóc tách ra biến nguyên dương cuối cùng là $$m$$.

**Bài toán 3.** Trong một trang trại có một số con lợn, gà và vịt. Biết rằng số con gà gấp rưỡi số con lợn, số vịt chia hết cho $$5$$ và tổng số chân của chúng là $$130$$ chân. Hỏi có bao nhiêu con vật mỗi loại?

**Lời giải.** Gọi số lợn là $$x$$ (con), số vịt là $$y$$ (con) với $$x, y \in \mathbb{N}^*$$.

Số con gà là $$1,5x = \dfrac{3x}{2}$$ (con), suy ra $$x \vdots 2$$ nên $$x = 2a$$ ($$a \in \mathbb{N}^*$$).

Số con vịt chia hết cho $$5$$ nên $$y = 5b$$ ($$b \in \mathbb{N}^*$$).

Tổng số chân của các con vật là

$$
2a \cdot 4 + 3a \cdot 2 + 5b \cdot 2 = 14a + 10b \text{ (chân)}.
$$

Theo bài ra ta có $$14a + 10b = 130$$ hay $$7a + 5b = 65$$, suy ra $$a \vdots 5$$.

Lại có $$0 < 7a < 65$$, suy ra $$0 < a < 10$$.

Từ đó ta được $$a = 5$$, $$b = 6$$ (thỏa mãn).

Vậy có $$10$$ con lợn, $$15$$ con gà và $$30$$ con vịt.

**Nhận xét.** Tưởng chừng là bài toán cổ "Vừa gà vừa chó..." nhưng cách xử lí hoàn toàn khác, khi đề bài có thêm yếu tố về chia hết.

**Bài toán 4.** Một trường học phát quà cho học sinh dịp tổng kết năm học. Nhà trường mua các tập vở, các hộp bút chì và các vỉ thước kẻ để tặng học sinh. Biết rằng vở đóng theo tập, mỗi tập có $$10$$ quyển, mỗi hộp bút chì có $$12$$ chiếc, mỗi vỉ thước kẻ có $$8$$ chiếc. Biết rằng số bút chì gấp đôi số quyển vở; tổng số vở, bút và thước là $$236$$. Hỏi nhà trường đã mua bao nhiêu quyển vở, bút chì và thước kẻ?

**Lời giải.** Gọi số tập vở là $$x$$ (tập), số vỉ thước kẻ $$y$$ (vỉ) với $$x, y \in \mathbb{N}^*$$.

Số quyển vở là $$10x$$ (quyển), số bút chì là $$20x$$ (chiếc) tương ứng với $$\dfrac{20x}{12} = \dfrac{5x}{3}$$ hộp bút chì, suy ra $$x \vdots 3$$ nên $$x = 3a$$ ($$a \in \mathbb{N}^*$$).

Theo bài ra ta có $$30a + 60a + 8y = 236$$ hay $$45a + 4y = 118$$, dẫn đến $$a < 3$$.

Thử với $$a = 1$$, $$a = 2$$ ta được $$a = 2$$, $$y = 7$$ (thỏa mãn).

Vậy nhà trường đã mua $$60$$ quyển vở, $$120$$ bút chì và $$56$$ thước kẻ.

**Nhận xét.** Chi tiết đáng chú ý nhất của bài toán này là các phần thưởng được đóng theo một "block" nhất định (tập, hộp, vỉ), từ đó dẫn đến tính chất về chia hết.

**Bài toán 5.** Một tấn hoa quả được chở tới siêu thị, trong đó táo được đóng theo các thùng gỗ $$48\text{ kg/thùng}$$, lê được đóng gói trong các thùng gỗ $$20\text{ kg/thùng}$$, mận đựng trong hộp giấy theo $$14\text{ kg/hộp}$$ còn nho đựng trong các hộp giấy theo $$10\text{ kg/hộp}$$. Biết rằng số kg táo được chở tới nhiều gấp đôi số kg lê, còn số kg mận và nho là bằng nhau. Hỏi khối lượng mỗi loại hoa quả đã được vận chuyển tới cửa hàng là bao nhiêu ki-lô-gam?

*(Đề thi học sinh giỏi lớp 9, THCS Nam Từ Liêm, Hà Nội năm 2024)*

**Lời giải.** Gọi số thùng lê là $$x$$ (thùng), số hộp mận là $$y$$ (hộp) với $$x, y \in \mathbb{N}^*$$.

Số kg lê là $$20x$$ (kg), số kg táo là $$40x$$ (kg), số thùng táo là $$\dfrac{40x}{48} = \dfrac{5x}{6}$$ (thùng), suy ra $$x \vdots 6$$ nên $$x = 6a$$ ($$a \in \mathbb{N}^*$$).

Số kg nho bằng số kg mận và bằng $$14y$$ nên số hộp nho là $$\dfrac{14y}{10} = \dfrac{7y}{5}$$, suy ra $$y \vdots 5$$ nên $$y = 5b$$ ($$b \in \mathbb{N}^*$$).

Tổng khối lượng của bốn loại quả là

$$
40x + 20x + 14y + 14y = 360a + 140b \text{ (kg)}.
$$

Theo bài ra, ta có $$360a + 140b = 1000$$ hay $$18a + 7b = 50$$, dẫn đến $$a < 3$$.

Thử với $$a = 1$$, $$a = 2$$ ta được $$a = 2$$, $$b = 2$$ (thỏa mãn).

Vậy số kg táo, lê, mận, nho lần lượt là $$480\text{ kg}$$, $$240\text{ kg}$$, $$140\text{ kg}$$, $$140\text{ kg}$$.

**Bài toán 6.** Một công ty mở tiệc liên hoan cuối năm. Trong buổi tiệc, có hai loại nước giải khát. Loại I được bán theo thùng $$18$$ lon, loại II được bán theo thùng $$12$$ lon. Biết rằng sau buổi tiệc, có tất cả $$224$$ lon nước giải khát được mở ra. Hỏi số lon nước còn thừa chưa dùng đến ít nhất có thể là bao nhiêu?

**Lời giải.** Gọi số thùng nước loại I và loại II tương ứng là $$x$$ (thùng) và $$y$$ (thùng) với $$x, y \in \mathbb{N}^*$$.

Số lon nước đã mua là $$18x + 12y$$ (lon).

Theo bài ra ta có $$18x + 12y \ge 224$$.

Mặt khác $$18x + 12y \vdots 6$$ nên $$18x + 12y = 6k$$ với $$k \in \mathbb{N}^*$$. Khi đó $$6k \ge 224$$, suy ra $$k \ge 38$$, kéo theo $$18x + 12y - 224 \ge 4$$.

Đẳng thức xảy ra chẳng hạn khi $$x = 2$$, $$y = 16$$ (thỏa mãn).

Vậy số lon nước còn thừa ít nhất là $$4$$.

**Bài toán 7.** Một công ty cần thuê xe để vận chuyển $$100$$ tấn hàng. Đơn vị cho thuê xe chỉ có hai loại xe. Loại xe thứ nhất mỗi xe chở được $$18$$ tấn hàng, có giá cho thuê là $$18$$ triệu đồng một xe. Loại xe thứ hai mỗi xe chở được $$12$$ tấn hàng, có giá cho thuê là $$12$$ triệu đồng một xe. Hỏi chi phí thuê xe nhỏ nhất mà công ty phải trả để vận chuyển $$100$$ tấn hàng là bao nhiêu?

*(Đề thi học sinh giỏi lớp 9, Hà Nội năm 2025)*

**Lời giải.** Gọi số xe loại thứ nhất và loại thứ hai tương ứng là $$x$$ (xe) và $$y$$ (xe) với $$x, y \in \mathbb{N}^*$$.

Số hàng mà các xe đó chở được là $$18x + 12y$$ (tấn).

Theo bài ra ta có $$18x + 12y \ge 100$$.

Mặt khác $$18x + 12y \vdots 6$$ nên $$18x + 12y = 6k$$ với $$k \in \mathbb{N}^*$$. Khi đó $$6k \ge 100$$, suy ra $$k \ge 17$$, kéo theo $$18x + 12y \ge 102$$.

Đẳng thức xảy ra chẳng hạn khi $$x = 1$$, $$y = 7$$ (thỏa mãn).

Vậy chi phí thuê xe ít nhất là $$102$$ triệu đồng.

**Bài toán 8.** Hai trường trung học cơ sở $$A$$ và $$B$$ tổ chức chung một buổi liên hoan. Biết rằng trong buổi liên hoan này:

i) Mỗi học sinh của trường $$A$$ quen đúng $$5$$ học sinh khác cũng của trường $$A$$;  
ii) Mỗi học sinh của trường $$A$$ quen đúng $$4$$ học sinh của trường $$B$$;  
iii) Mỗi học sinh của trường $$B$$ quen với đúng $$3$$ học sinh của trường $$A$$;  
iv) Tổng số học sinh của hai trường tham dự không vượt quá $$80$$.

1) Số học sinh trường $$A$$ tham dự buổi liên hoan có thể là $$25$$ được không? Vì sao?

2) Tổng số học sinh của hai trường tham dự buổi liên hoan có thể nhiều nhất là bao nhiêu? Vì sao?

*(Đề thi vào lớp 10 chuyên Toán, Hà Nội năm 2025)*

**Lời giải.**

1) Gọi số học sinh trường $$A$$ và trường $$B$$ tham dự buổi liên hoan tương ứng là $$x$$ (bạn) và $$y$$ (bạn) với $$x, y \in \mathbb{N}^*$$.

Vì mỗi học sinh trường $$A$$ quen đúng $$5$$ học sinh khác cũng của trường $$A$$ nên số cặp học sinh trường $$A$$ quen nhau là $$\dfrac{5x}{2}$$ (cặp), suy ra $$x \vdots 2$$.

Vậy số học sinh trường $$A$$ không thể là $$25$$.

2) Vì mỗi học sinh trường $$A$$ quen đúng $$4$$ học sinh trường $$B$$ nên số cặp học sinh khác trường mà quen nhau là $$4x$$ (cặp).

Mặt khác, mỗi học sinh trường $$B$$ quen với đúng $$3$$ học sinh trường $$A$$ nên số cặp học sinh khác trường mà quen nhau cũng là $$3y$$ (cặp).

Từ đó ta có $$4x = 3y$$, suy ra $$x \vdots 3$$.

Do đó $$x \vdots 6$$ nên $$x = 6k$$, $$y = 8k$$ ($$k \in \mathbb{N}^*$$).

Tổng số học sinh của hai trường không vượt quá $$80$$ nên ta có $$6k + 8k = 14k \le 80$$, suy ra $$k \le 5$$.

Vậy số học sinh của cả hai trường không vượt quá $$14 \cdot 5 = 70$$ (bạn).

Đẳng thức xảy ra khi trường $$A$$ có $$30$$ học sinh, trường $$B$$ có $$40$$ học sinh.

Vậy số học sinh của hai trường nhiều nhất có thể là $$70$$.

**Nhận xét.** Ý tưởng của bài toán này là đếm một đại lượng bằng hai cách khác nhau, từ đó dẫn đến yếu tố về chia hết.

**Bài toán 9.** Một nông dân thu hoạch $$100$$ trái dưa lưới có khối lượng trung bình là $$1,5\text{ kg}$$. Trong $$100$$ trái này có các trái nặng hơn $$1,5\text{ kg}$$ có khối lượng trung bình là $$1,73\text{ kg}$$, các trái nhẹ hơn $$1,5\text{ kg}$$ có khối lượng trung bình là $$1,33\text{ kg}$$ và các trái nặng đúng $$1,5\text{ kg}$$.

1) Tìm biểu thức liên hệ giữa số trái dưa lưới theo khối lượng của chúng.

2) Có ít nhất bao nhiêu trái dưa lưới nặng đúng $$1,5\text{ kg}$$?

**Lời giải.** Gọi $$x, y, z$$ lần lượt là số quả dưa nặng hơn $$1,5\text{ kg}$$, bằng $$1,5\text{ kg}$$, nhẹ hơn $$1,5\text{ kg}$$ với $$x, y, z \in \mathbb{N}^*$$. Khi đó ta có

$$
1,73x + 1,5y + 1,33z = 1,5 \cdot 100 = 150. \quad (1)
$$

2) Theo bài ra ta có $$x + y + z = 100$$ hay

$$
1,5x + 1,5y + 1,5z = 150. \quad (2)
$$

Từ $$(1)$$ và $$(2)$$ ta có $$0,23x - 0,17z = 0$$, suy ra $$x = \dfrac{17}{23}z$$. Do đó $$z = 23k$$, $$x = 17k$$ ($$k \in \mathbb{N}^*$$), suy ra $$y = 100 - x - z = 100 - 40k$$.

Do $$y \ge 0$$ nên $$100 - 40k \ge 0$$, kéo theo $$k \le 2,5$$.

Với $$k = 1; 2$$ ta được các giá trị tương ứng của $$y$$ là $$60; 20$$.

Vậy có ít nhất $$20$$ trái dưa lưới nặng đúng $$1,5\text{ kg}$$.

### Bài tập tự luyện

**Bài 1.** Một cửa hàng bán hai loại sản phẩm: Loại I giá $$270\,000$$ đồng/sản phẩm, loại II giá $$40\,000$$ đồng/sản phẩm. Có một ngày, tổng doanh thu bán hai loại sản phẩm này là $$1\,640\,000$$ đồng. Hỏi cửa hàng đã bán bao nhiêu sản phẩm mỗi loại?

**Bài 2.** Một lớp học mua phần ăn cho $$53$$ học sinh. Có hai loại combo, lần lượt chứa $$8$$ và $$12$$ phần ăn. Nếu mua theo combo như thế thì lớp sẽ mua thừa ít nhất bao nhiêu phần ăn?

**Bài 3.** Một trường học dự định cho $$1954$$ học sinh tham gia dã ngoại bằng hai loại xe khách, lần lượt chở được tối đa $$30$$ và $$45$$ khách. Hỏi sau khi học sinh đã lên xe hết, tổng số ghế trống ít nhất có thể là bao nhiêu?

**Bài 4.** Một lô hàng $$294$$ lít dầu ăn có bốn loại can, lần lượt có dung tích $$5$$ lít, $$2$$ lít, $$1$$ lít và $$0,5$$ lít. Biết rằng số lít dầu ăn đựng trong can $$2$$ lít gấp ba lần số lít dầu ăn đựng trong can $$5$$ lít, đồng thời số can dầu $$1$$ lít cũng gấp ba lần số can dầu $$0,5$$ lít. Hỏi mỗi loại dung tích có bao nhiêu can dầu?

**Bài 5.** Trong một kì thi có $$n$$ thí sinh tham dự, gồm các bạn nam và các bạn nữ. Ban đầu tất cả các bạn nam đến trước và mỗi bạn bắt tay với đúng $$5$$ bạn khác.

a) Chứng tỏ rằng số bạn nam tham dự kì thi là số chẵn.

b) Một lúc sau, tất cả các bạn nữ cũng có mặt và mỗi bạn nam bắt tay với đúng $$4$$ bạn nữ, đồng thời mỗi bạn nữ cũng bắt tay với đúng $$5$$ bạn nam. Biết rằng số học sinh tham dự kì thi không vượt quá $$100$$. Hỏi số thí sinh tham dự kì thi đó có thể nhiều nhất là bao nhiêu?
