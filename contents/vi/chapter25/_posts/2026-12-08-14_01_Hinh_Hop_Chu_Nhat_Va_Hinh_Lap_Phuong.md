---
layout: post
title: "Hình hộp chữ nhật và hình lập phương"
chapter: '25'
order: 1
lang: vi
categories:
- chapter25
lesson_type: required
excerpt: "Đặc điểm mặt, cạnh, đỉnh; công thức tính diện tích xung quanh, diện tích toàn phần và thể tích hình hộp chữ nhật, hình lập phương."
---

Bước từ hình học phẳng sang không gian $$3$$ chiều, những vật dụng quen thuộc nhất quanh ta — hộp bút, thùng các-tông, viên xúc xắc, bể cá — đều có dạng **hình hộp chữ nhật** hoặc **hình lập phương**. Trong bài học này, chúng ta sẽ tìm hiểu cấu trúc của hai hình khối nền tảng ấy và khám phá vì sao công thức tính diện tích bề mặt lẫn thể tích của chúng lại tự nhiên và dễ nhớ đến vậy.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- đếm đúng số mặt ($$6$$), số cạnh ($$12$$), số đỉnh ($$8$$) và nhận biết các đường chéo của hình hộp chữ nhật và hình lập phương;
- giải thích được ý nghĩa hình học của **diện tích xung quanh**, **diện tích toàn phần** và **thể tích** thông qua hình khai triển (trải phẳng) và cách xếp các khối lập phương đơn vị;
- vận dụng thành thạo công thức tính diện tích, thể tích và quy đổi đơn vị ($$1\text{ dm}^3 = 1\text{ lít}$$, $$1\text{ m}^3 = 1\,000\text{ lít}$$) vào các bài toán thực tế như sơn tường, làm bể cá không nắp, đóng gói bao bì.

</div>

## Bài toán mở đầu

Một xưởng sản xuất bao bì nhận đơn hàng làm thùng các-tông có nắp, thể tích đúng $$24\text{ lít}$$ ($$24\,000\text{ cm}^3$$). Đội thiết kế đưa ra hai phương án kích thước khác nhau:
- **Mẫu A:** dài $$40\text{ cm}$$, rộng $$30\text{ cm}$$, cao $$20\text{ cm}$$.
- **Mẫu B:** dài $$60\text{ cm}$$, rộng $$20\text{ cm}$$, cao $$20\text{ cm}$$.

Nhìn lướt qua, cả hai chiếc thùng đều có sức chứa như nhau: $$40 \cdot 30 \cdot 20 = 24\,000\text{ cm}^3$$ và $$60 \cdot 20 \cdot 20 = 24\,000\text{ cm}^3$$. Nhưng khi tính tiền vật liệu, xưởng nhận ra **Mẫu A tốn ít bìa các-tông hơn Mẫu B tận $$400\text{ cm}^2$$ cho mỗi chiếc thùng**! Nếu sản xuất $$10\,000$$ thùng, sự chênh lệch này lên tới $$400\text{ m}^2$$ bìa — đủ để làm thêm hàng trăm chiếc hộp nữa.

**Câu hỏi:** Tại sao hai chiếc hộp chứa được cùng một lượng đồ như nhau lại cần lượng bìa các-tông khác nhau, và làm thế nào để ta tính chính xác diện tích bề mặt cũng như sức chứa của một hình hộp chữ nhật bất kỳ?

## Trực giác và Khám phá

Trước khi nhớ công thức, hãy tự hỏi: *vì sao diện tích xung quanh lại bằng chu vi đáy nhân chiều cao, còn thể tích lại bằng dài nhân rộng nhân cao?*

### Cắt và trải phẳng để thấy diện tích xung quanh

Hãy tưởng tượng bạn cầm một chiếc hộp các-tông hình hộp chữ nhật không nắp và không đáy (chỉ còn $$4$$ bức tường xung quanh) có chiều dài $$a$$, chiều rộng $$b$$ và chiều cao $$h$$. Bây giờ, lấy kéo cắt dọc theo một cạnh đứng rồi **trải phẳng** $$4$$ mặt bên đó lên mặt bàn.

Điều gì xuất hiện? Bốn hình chữ nhật nhỏ nối đuôi nhau tạo thành **một hình chữ nhật duy nhất rất dài**:
- Chiều dài của hình chữ nhật lớn này là tổng độ dài $$4$$ cạnh đáy: $$a + b + a + b = 2(a + b)$$, chính là **chu vi đáy** $$C_{\text{đáy}}$$.
- Chiều rộng của nó chính là **chiều cao** $$h$$ của chiếc hộp.

Vì thế, diện tích $$4$$ mặt bên (gọi là **diện tích xung quanh**) không cần phải tính rời từng mặt rồi cộng lại — ta chỉ việc lấy chu vi đáy nhân với chiều cao:

$$S_{\text{xq}} = 2(a + b) \cdot h = C_{\text{đáy}} \cdot h.$$

Nếu đóng thêm $$2$$ nắp trên và dưới (hai mặt đáy hình chữ nhật kích thước $$a \times b$$), ta thu được **diện tích toàn phần**: chỉ cần cộng thêm $$2ab$$.

Hãy thay đổi dài $$a$$, rộng $$b$$, cao $$h$$ trong mô hình tương tác dưới đây để quan sát $$4$$ mặt bên (màu xanh) và $$2$$ mặt đáy (màu vàng) trải phẳng ra như thế nào:

{% include interactive-frame.html path="interactives/chapter25/prism-net.html" title="Minh hoạ: Trải phẳng hình hộp chữ nhật" description="Thay đổi kích thước a, b, h để quan sát hình trải phẳng, Sxq, Stp và thể tích V." height="450px" %}

### Xếp các khối lập phương đơn vị để thấy thể tích

Để hiểu thể tích, hãy tưởng tượng bạn có rất nhiều viên xúc xắc nhỏ chuẩn $$1\text{ cm} \times 1\text{ cm} \times 1\text{ cm}$$ (mỗi viên có thể tích $$1\text{ cm}^3$$). Ta xếp chúng vào đáy một chiếc hộp kích thước $$a \times b \times h$$:
- Ở lớp đáy đầu tiên, mỗi hàng xếp được $$a$$ viên, có tất cả $$b$$ hàng, vậy lớp đáy gồm $$a \cdot b$$ viên.
- Ta xếp chồng tiếp lên như vậy cho đến khi đủ $$h$$ lớp. Tổng số viên xúc xắc lấp đầy chiếc hộp là $$(a \cdot b) \cdot h$$.

Khi $$a = b = h$$, hình hộp chữ nhật trở nên hoàn toàn cân đối theo cả ba chiều: đó chính là **hình lập phương** cạnh $$a$$. Mọi mặt đều là hình vuông diện tích $$a^2$$, nên $$S_{\text{xq}} = 4a^2$$, $$S_{\text{tp}} = 6a^2$$ và $$V = a \cdot a \cdot a = a^3$$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Hình hộp chữ nhật và hình lập phương).**
- **Hình hộp chữ nhật** là hình không gian có:
  - $$6$$ mặt đều là hình chữ nhật (trong đó các mặt đối diện song song và bằng nhau);
  - $$12$$ cạnh (chia thành $$3$$ nhóm gồm $$4$$ cạnh bằng nhau tương ứng với chiều dài $$a$$, chiều rộng $$b$$, chiều cao $$h$$);
  - $$8$$ đỉnh và $$4$$ đường chéo bằng nhau cắt nhau tại trung điểm của mỗi đường.
- **Hình lập phương** là trường hợp đặc biệt của hình hộp chữ nhật khi $$a = b = h$$: cả $$6$$ mặt đều là hình vuông bằng nhau cạnh $$a$$, $$12$$ cạnh đều bằng $$a$$ và có $$8$$ đỉnh.

</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter25/14_01_hinh_hop_chu_nhat.svg' | relative_url }}" alt="Hình hộp chữ nhật ABCD.A'B'C'D'" style="max-width:420px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">

**Quy tắc 1 (Diện tích và thể tích).** Với hình hộp chữ nhật có chiều dài $$a$$, chiều rộng $$b$$, chiều cao $$h$$ (cùng đơn vị đo):
- **Diện tích xung quanh:** $$S_{\text{xq}} = 2(a + b) \cdot h = C_{\text{đáy}} \cdot h$$.
- **Diện tích toàn phần:** $$S_{\text{tp}} = S_{\text{xq}} + 2ab = 2(ab + bc + ca)$$ (với $$c = h$$).
- **Thể tích:** $$V = a \cdot b \cdot h = S_{\text{đáy}} \cdot h$$.

Với **hình lập phương** cạnh $$a$$:
- **Diện tích xung quanh:** $$S_{\text{xq}} = 4a^2$$.
- **Diện tích toàn phần:** $$S_{\text{tp}} = 6a^2$$.
- **Thể tích:** $$V = a^3$$.

</div>

<div class="textbook-statement" markdown="1">

**Quy đổi đơn vị thể tích và dung tích.** Trong thực tế đo chất lỏng, ta thường dùng đơn vị **lít** và **mi-li-lít ($$\text{ml}$$)**:
- $$1\text{ m}^3 = 1\,000\text{ dm}^3 = 1\,000\,000\text{ cm}^3$$.
- $$1\text{ dm}^3 = 1\text{ lít}$$; $$\quad 1\text{ m}^3 = 1\,000\text{ lít}$$; $$\quad 1\text{ cm}^3 = 1\text{ ml}$$.

</div>

<div class="content-box warning-box textbook-block" markdown="1">

**Lưu ý các lỗi sai thường gặp.**
1. **Lệch đơn vị đo trước khi tính:** Nếu chiều dài cho bằng mét ($$1{,}2\text{ m}$$) mà chiều rộng cho bằng xăng-ti-mét ($$80\text{ cm}$$), bắt buộc phải đổi tất cả về **cùng một đơn vị** trước khi thay vào công thức.
2. **Tính nhầm số mặt trong bài toán thực tế:** Nhiều vật dụng chỉ có $$5$$ mặt (bể cá không nắp, thùng tôn không nắp, sơn $$4$$ tường và $$1$$ trần nhà) hoặc thậm chí chỉ có $$4$$ mặt (ống thông gió, bao bì bọc quanh thân hộp). Luôn đọc kỹ xem đề bài yêu cầu $$S_{\text{xq}}$$, $$S_{\text{tp}}$$ hay $$S_{\text{xq}} + S_{\text{đáy}}$$.
3. **Nhầm $$a^3$$ với $$3a$$:** Với hình lập phương cạnh $$a = 5\text{ cm}$$, thể tích là $$5^3 = 5 \cdot 5 \cdot 5 = 125\text{ cm}^3$$, tuyệt đối không phải $$3 \cdot 5 = 15\text{ cm}^3$$.

</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Bể cá không nắp).** Một bể cá hình hộp chữ nhật không nắp có chiều dài $$80\text{ cm}$$, chiều rộng $$50\text{ cm}$$, chiều cao $$40\text{ cm}$$.
a) Tính diện tích kính cần dùng để làm bể.
b) Bể chứa được tối đa bao nhiêu lít nước?

**Lời giải.**
a) Diện tích xung quanh ($$4$$ mặt kính bên) là:

$$S_{\text{xq}} = 2(80 + 50) \cdot 40 = 2 \cdot 130 \cdot 40 = 10\,400\text{ cm}^2.$$

Vì bể **không nắp**, ta chỉ cộng thêm diện tích $$1$$ mặt đáy:

$$S_{\text{đáy}} = 80 \cdot 50 = 4\,000\text{ cm}^2.$$

Vậy diện tích kính cần dùng là:

$$S = 10\,400 + 4\,000 = 14\,400\text{ cm}^2 = 1{,}44\text{ m}^2.$$

b) Thể tích tối đa của bể là:

$$V = 80 \cdot 50 \cdot 40 = 160\,000\text{ cm}^3 = 160\text{ dm}^3 = 160\text{ lít}.$$

</div>

<div class="textbook-example" markdown="1">

**Ví dụ 2 (Bài toán ngược với hình lập phương).** Một khối gỗ hình lập phương có diện tích toàn phần bằng $$294\text{ cm}^2$$. Tính độ dài cạnh, diện tích xung quanh và thể tích của khối gỗ đó.

**Lời giải.**
Hình lập phương có $$6$$ mặt hình vuông bằng nhau nên diện tích một mặt là:

$$a^2 = \frac{S_{\text{tp}}}{6} = \frac{294}{6} = 49\text{ cm}^2.$$

Vì $$7 \cdot 7 = 49$$ và $$a > 0$$, độ dài cạnh của khối gỗ là $$a = 7\text{ cm}$$.
Từ đó:
- Diện tích xung quanh: $$S_{\text{xq}} = 4a^2 = 4 \cdot 49 = 196\text{ cm}^2$$.
- Thể tích khối gỗ: $$V = a^3 = 7^3 = 7 \cdot 7 \cdot 7 = 343\text{ cm}^3$$.

</div>

<div class="textbook-example" markdown="1">

**Ví dụ 3 (Đổi đơn vị và mực nước trong bể).** Một bể nước hình hộp chữ nhật có chiều dài $$1{,}2\text{ m}$$, chiều rộng $$80\text{ cm}$$ và chiều cao $$60\text{ cm}$$. Hiện trong bể đang chứa $$384\text{ lít}$$ nước.
a) Hỏi mực nước trong bể cao bao nhiêu xăng-ti-mét?
b) Cần đổ thêm bao nhiêu lít nước nữa thì đầy bể?

**Lời giải.**
Trước hết, đổi các kích thước về cùng đơn vị $$\text{cm}$$: $$1{,}2\text{ m} = 120\text{ cm}$$.
Diện tích đáy bể là:

$$S_{\text{đáy}} = 120 \cdot 80 = 9\,600\text{ cm}^2.$$

a) Đổi $$384\text{ lít} = 384\text{ dm}^3 = 384\,000\text{ cm}^3$$.
Vì $$V_{\text{nước}} = S_{\text{đáy}} \cdot h_{\text{nước}}$$, chiều cao mực nước trong bể là:

$$h_{\text{nước}} = \frac{384\,000}{9\,600} = 40\text{ cm}.$$

b) Thể tích tối đa của bể là:

$$V_{\text{bể}} = 120 \cdot 80 \cdot 60 = 576\,000\text{ cm}^3 = 576\text{ dm}^3 = 576\text{ lít}.$$

Lượng nước cần đổ thêm để đầy bể là:

$$576 - 384 = 192\text{ lít}.$$

</div>

<div class="textbook-example" markdown="1">

**Ví dụ 4 (Sơn phòng học).** Một phòng học dạng hình hộp chữ nhật có chiều dài $$8\text{ m}$$, chiều rộng $$6\text{ m}$$ và chiều cao $$3{,}5\text{ m}$$. Người ta quét vôi $$4$$ bức tường xung quanh bên trong và trần nhà. Biết tổng diện tích các cửa ra vào và cửa sổ là $$12{,}5\text{ m}^2$$, và giá tiền công quét vôi là $$25\,000\text{ đồng/m}^2$$. Tính số tiền công cần trả.

**Lời giải.**
- Diện tích $$4$$ bức tường xung quanh:

$$S_{\text{xq}} = 2(8 + 6) \cdot 3{,}5 = 2 \cdot 14 \cdot 3{,}5 = 98\text{ m}^2.$$

- Diện tích trần nhà:

$$S_{\text{trần}} = 8 \cdot 6 = 48\text{ m}^2.$$

- Diện tích cần quét vôi (trừ phần cửa):

$$S_{\text{sơn}} = 98 + 48 - 12{,}5 = 133{,}5\text{ m}^2.$$

- Tổng tiền công quét vôi:

$$133{,}5 \cdot 25\,000 = 3\,337\,500\text{ đồng}.$$

</div>

## Ứng dụng

Công thức của hình hộp chữ nhật và hình lập phương xuất hiện liên tục trong đời sống và kỹ thuật:

- **Đóng gói và logistics:** Các nhà máy luôn tính $$S_{\text{tp}}$$ để tối ưu lượng giấy các-tông cho mỗi sản phẩm (như bài toán mở đầu, cùng thể tích $$24\text{ lít}$$ nhưng hộp càng gần hình lập phương thì diện tích bề mặt càng nhỏ, tiết kiệm vật liệu nhất). Khi xếp thùng hàng vào container dài $$12\text{ m}$$, người ta tính thể tích và chia kích thước từng chiều để xếp được nhiều thùng nhất.
- **Xây dựng và nội thất:** Thợ sơn dùng $$S_{\text{xq}} + S_{\text{trần}} - S_{\text{cửa}}$$ để dự toán số thùng sơn cần mua. Kỹ sư điện lạnh tính thể tích phòng $$V = abh$$ để chọn công suất máy điều hòa phù hợp (phòng càng cao và rộng thì cần máy công suất càng lớn).
- **Cấp thoát nước và thủy sinh:** Gia đình tính dung tích bồn nước dự trữ hoặc bể bơi theo quy đổi $$1\text{ m}^3 = 1\,000\text{ lít}$$ để ước lượng thời gian bơm đầy bể và lượng hóa chất xử lý nước an toàn.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa hình hộp chữ nhật 12x8x5 cm và bể lập phương 0,4 m]({{ site.baseurl }}/public/images/chapter25/ex_14_01_box_cube.svg)

**Bài 1.** Tính diện tích xung quanh, diện tích toàn phần và thể tích của hình hộp chữ nhật có chiều dài $$12\text{ cm}$$, chiều rộng $$8\text{ cm}$$ và chiều cao $$5\text{ cm}$$.

<details markdown="1">
<summary>Đáp án</summary>

- Diện tích xung quanh: $$S_{\text{xq}} = 2(12 + 8) \cdot 5 = 200\text{ cm}^2$$.
- Diện tích toàn phần: $$S_{\text{tp}} = 200 + 2 \cdot (12 \cdot 8) = 200 + 192 = 392\text{ cm}^2$$.
- Thể tích: $$V = 12 \cdot 8 \cdot 5 = 480\text{ cm}^3$$.

</details>

**Bài 2.** Một bể chứa nước hình lập phương có cạnh $$0{,}4\text{ m}$$. Tính diện tích toàn phần (theo $$\text{m}^2$$) và dung tích tối đa của bể (theo lít).

<details markdown="1">
<summary>Đáp án</summary>

- Diện tích toàn phần: $$S_{\text{tp}} = 6 \cdot 0{,}4^2 = 6 \cdot 0{,}16 = 0{,}96\text{ m}^2$$.
- Thể tích: $$V = 0{,}4^3 = 0{,}064\text{ m}^3 = 64\text{ dm}^3 = 64\text{ lít}$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa lưới trải phẳng 6 ô thẳng hàng vs lưới chữ thập hình lập phương]({{ site.baseurl }}/public/images/chapter25/ex_14_01_cube_net_trap.svg)

**Bài 3.** Khi trải phẳng một hình lập phương, bạn An vẽ $$6$$ hình vuông cạnh $$3\text{ cm}$$ nối thành một hàng thẳng dài $$18\text{ cm}$$. Hình vẽ của An có gấp lại được thành một hình lập phương hoàn chỉnh không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Không gấp được. Khi gập $$4$$ hình vuông liên tiếp quanh một vòng tròn thì đã khép kín $$4$$ mặt xung quanh; $$2$$ hình vuông còn lại nếu nằm cùng một hàng thẳng sẽ chồng đè lên mặt đầu tiên thay vì gập sang hai bên để làm nắp trên và đáy dưới.

</details>

**Bài 4.** Một chiếc hộp đựng giày hình hộp chữ nhật có kích thước $$30\text{ cm} \times 20\text{ cm} \times 15\text{ cm}$$. Nếu đặt hộp nằm ngang hay dựng đứng thì thể tích và diện tích toàn phần của hộp có thay đổi không? Diện tích xung quanh có thay đổi không?

<details markdown="1">
<summary>Đáp án</summary>

- **Thể tích** và **diện tích toàn phần** không đổi (vì vẫn là chiếc hộp đó, tích $$abc$$ và tổng diện tích $$6$$ mặt không đổi).
- **Diện tích xung quanh** có thể thay đổi vì khi đổi tư thế đặt hộp, mặt được chọn làm "mặt đáy" thay đổi, kéo theo chu vi đáy và chiều cao đổi vai trò cho nhau.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Nếu tăng độ dài cạnh của một hình lập phương lên gấp $$2$$ lần thì diện tích toàn phần và thể tích của nó tăng lên bao nhiêu lần? Hãy giải thích bằng biểu thức đại số.

<details markdown="1">
<summary>Đáp án</summary>

Gọi cạnh ban đầu là $$a$$. Khi tăng gấp đôi, cạnh mới là $$a' = 2a$$.
- Diện tích toàn phần mới: $$S'_{\text{tp}} = 6(2a)^2 = 6 \cdot 4a^2 = 4 \cdot (6a^2) = 4 S_{\text{tp}}$$. Vậy diện tích toàn phần tăng **$$4$$ lần**.
- Thể tích mới: $$V' = (2a)^3 = 8a^3 = 8 V$$. Vậy thể tích tăng **$$8$$ lần**.

</details>

**Bài 6.** Một bể kính hình hộp chữ nhật có đáy dài $$50\text{ cm}$$, rộng $$40\text{ cm}$$, cao $$30\text{ cm}$$, đang chứa nước ở độ cao $$20\text{ cm}$$. Người ta thả chìm hoàn toàn một khối lập phương bằng đá có cạnh $$10\text{ cm}$$ vào bể. Hỏi mực nước trong bể dâng lên bao nhiêu xăng-ti-mét và có tràn ra ngoài không?

<details markdown="1">
<summary>Đáp án</summary>

- Thể tích khối đá: $$V_{\text{đá}} = 10^3 = 1\,000\text{ cm}^3$$.
- Diện tích đáy bể: $$S_{\text{đáy}} = 50 \cdot 40 = 2\,000\text{ cm}^2$$.
- Độ dâng của mực nước: $$\Delta h = \dfrac{1\,000}{2\,000} = 0{,}5\text{ cm}$$.
- Mực nước mới cao $$20 + 0{,}5 = 20{,}5\text{ cm} < 30\text{ cm}$$, nên nước **không** tràn ra ngoài.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Hai mẫu hộp quà đều có thể tích $$3\,000\text{ cm}^3$$: Mẫu X có kích thước $$20\text{ cm} \times 15\text{ cm} \times 10\text{ cm}$$, còn Mẫu Y có kích thước $$30\text{ cm} \times 10\text{ cm} \times 10\text{ cm}$$. Nếu dùng giấy màu bọc kín toàn bộ mặt ngoài, mẫu nào tốn ít giấy hơn và tiết kiệm được bao nhiêu xăng-ti-mét vuông?

<details markdown="1">
<summary>Đáp án</summary>

- Mẫu X: $$S_{\text{tp}, X} = 2(20 \cdot 15 + 15 \cdot 10 + 20 \cdot 10) = 2(300 + 150 + 200) = 1\,300\text{ cm}^2$$.
- Mẫu Y: $$S_{\text{tp}, Y} = 2(30 \cdot 10 + 10 \cdot 10 + 30 \cdot 10) = 2(300 + 100 + 300) = 1\,400\text{ cm}^2$$.
- Vậy **Mẫu X** tốn ít giấy hơn và tiết kiệm được $$1\,400 - 1\,300 = 100\text{ cm}^2$$.

</details>

**Bài 8.** Để tính diện tích tôn làm một chiếc thùng hình hộp chữ nhật **không nắp** dài $$1{,}5\text{ m}$$, rộng $$80\text{ cm}$$, cao $$1\text{ m}$$, bạn Bình viết:
$$S = 2(1{,}5 + 80) \cdot 1 + 2 \cdot 1{,}5 \cdot 80.$$
Hãy chỉ ra **hai lỗi sai** trong lời giải của bạn Bình và viết lại phép tính đúng.

<details markdown="1">
<summary>Đáp án</summary>

Bạn Bình mắc hai lỗi:
1. **Không đồng nhất đơn vị:** giữ nguyên $$80\text{ cm}$$ cộng với $$1{,}5\text{ m}$$ (đúng ra phải đổi $$80\text{ cm} = 0{,}8\text{ m}$$).
2. **Thừa mặt nắp:** thùng không nắp chỉ có $$1$$ mặt đáy, nhưng bạn lại nhân $$2$$ ở phần diện tích đáy ($$2 \cdot a \cdot b$$).

Phép tính đúng (theo $$\text{m}^2$$): $$S = 2(1{,}5 + 0{,}8) \cdot 1 + 1{,}5 \cdot 0{,}8 = 4{,}6 + 1{,}2 = 5{,}8\text{ m}^2$$.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 9.** Trong các bài toán đóng gói, nếu được tự chọn kích thước $$(a, b, h)$$ cho một hộp sữa hình hộp chữ nhật có nắp chứa đúng $$1\text{ lít}$$ ($$1\,000\text{ cm}^3$$), theo em kích thước nào sẽ tốn ít vỏ hộp nhất? Hãy thử vài bộ ba số $$(a, b, h)$$ có tích bằng $$1\,000$$ (như $$10 \times 10 \times 10$$, $$20 \times 10 \times 5$$, $$25 \times 8 \times 5$$) để kiểm chứng dự đoán của mình.

**Bài 10.** Giả sử em có một khối lập phương lớn cạnh $$1\text{ m}$$ và cắt nó thành các khối lập phương nhỏ cạnh $$1\text{ cm}$$. Nếu xếp tất cả các khối lập phương nhỏ đó nối đuôi nhau thành một hàng thẳng tắp, hàng thẳng ấy dài bao nhiêu ki-lô-mét? (Con số nhận được sẽ khiến em bất ngờ đấy!)

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính diện tích toàn phần và thể tích của một hình lập phương có cạnh $$a = 5\text{ cm}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$S_{\text{tp}} = 6 \cdot 5^2 = 150\text{ cm}^2$$; $$\quad V = 5^3 = 125\text{ cm}^3$$.

</details>

**Bài tập 2 (Thông hiểu).** Một căn phòng hình hộp chữ nhật dài $$5\text{ m}$$, rộng $$4\text{ m}$$, cao $$3{,}2\text{ m}$$. Người ta muốn sơn $$4$$ bức tường xung quanh và trần nhà (bỏ qua diện tích cửa là $$6\text{ m}^2$$). Tính diện tích cần sơn.

<details markdown="1">
<summary>Đáp án</summary>

Diện tích xung quanh ($$4$$ bức tường): $$S_{\text{xq}} = 2(5 + 4) \cdot 3{,}2 = 57{,}6\text{ m}^2$$.
Diện tích trần nhà: $$5 \cdot 4 = 20\text{ m}^2$$.
Diện tích cần sơn: $$57{,}6 + 20 - 6 = 71{,}6\text{ m}^2$$.

</details>

**Bài tập 3 (Vận dụng).** Một thùng nước hình hộp chữ nhật có đáy dài $$6\text{ dm}$$, rộng $$4\text{ dm}$$. Người ta đổ vào thùng $$72$$ lít nước. Hỏi mực nước trong thùng cao bao nhiêu xăng-ti-mét?

<details markdown="1">
<summary>Đáp án</summary>

$$72$$ lít $$= 72\text{ dm}^3$$. Diện tích đáy là $$6 \cdot 4 = 24\text{ dm}^2$$.
Chiều cao mực nước: $$h = \dfrac{72}{24} = 3\text{ dm} = 30\text{ cm}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Hình hộp chữ nhật** có $$6$$ mặt hình chữ nhật, $$12$$ cạnh, $$8$$ đỉnh:
  - $$S_{\text{xq}} = 2(a + b) \cdot h = C_{\text{đáy}} \cdot h$$, $$\quad S_{\text{tp}} = S_{\text{xq}} + 2ab$$, $$\quad V = a \cdot b \cdot h$$.
- **Hình lập phương** cạnh $$a$$ là trường hợp đặc biệt ($$a = b = h$$):
  - $$S_{\text{xq}} = 4a^2$$, $$\quad S_{\text{tp}} = 6a^2$$, $$\quad V = a^3$$.
- **Quy đổi cần nhớ:** $$1\text{ dm}^3 = 1\text{ lít}$$, $$\quad 1\text{ m}^3 = 1\,000\text{ lít}$$, $$\quad 1\text{ cm}^3 = 1\text{ ml}$$. Luôn đưa các kích thước về cùng một đơn vị trước khi tính và kiểm tra kỹ xem bài toán có bỏ nắp/đáy hay không.

</div>
