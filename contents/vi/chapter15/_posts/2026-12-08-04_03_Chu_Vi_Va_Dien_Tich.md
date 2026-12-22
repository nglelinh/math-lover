---
layout: post
title: "Chu vi và diện tích một số hình phẳng"
chapter: '15'
order: 3
lang: vi
categories:
- chapter15
lesson_type: required
excerpt: "Công thức tính chu vi và diện tích hình vuông, hình chữ nhật, hình thang, hình bình hành và hình thoi qua lưới ô vuông."
---

Khi muốn rào lại mảnh vườn hình chữ nhật, ta cần biết **chu vi** để mua lưới thép; còn khi muốn lát gạch kín mặt sân, ta cần biết **diện tích** để tính số viên gạch. Đừng bao giờ nhầm lẫn hai đại lượng này!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt rõ ý nghĩa và đơn vị của chu vi (độ dài đường bao) và diện tích (phần bề mặt bên trong);
- giải thích và vận dụng được công thức tính chu vi, diện tích của hình vuông, hình chữ nhật, hình bình hành, hình thoi và hình thang;
- chia nhỏ (cộng) hoặc bù khuyết (trừ) một hình phức tạp thành các hình cơ bản để tính diện tích trong thực tế.

</div>

## Bài toán mở đầu

Bác nông dân có một cuộn lưới rào dài đúng $$24\text{ m}$$ và muốn quây một mảnh đất hình chữ nhật (chiều dài và chiều rộng là số tự nhiên tính theo mét) để trồng rau. Một người bạn khuyên bác rào mảnh đất dài $$11\text{ m}$$, rộng $$1\text{ m}$$; người khác lại khuyên rào thành hình vuông cạnh $$6\text{ m}$$.

Cả hai cách rào đều dùng hết đúng $$24\text{ m}$$ lưới, tức là có **cùng chu vi**, nhưng liệu phần đất trồng rau bên trong có bằng nhau không?

**Câu hỏi:** Hai hình có cùng chu vi thì diện tích có nhất thiết bằng nhau không? Và vì sao diện tích của hình bình hành, hình thoi hay hình thang lại có những công thức tính nhanh gọn như vậy?

## Trực giác và Khám phá

Để hiểu *vì sao* có các công thức diện tích chứ không chỉ học thuộc lòng, hãy dùng phép **"cắt và ghép"** — khi ta cắt một hình phẳng thành nhiều mảnh rồi ghép khít lại thành hình khác (không chồng lên nhau), tổng diện tích vẫn giữ nguyên:

- **Hình bình hành:** Nếu cắt một phần tam giác vuông ở đầu bên trái của hình bình hành đáy $$a$$, chiều cao $$h$$, rồi trượt sang ghép vào đầu bên phải, ta thu được ngay một **hình chữ nhật** có chiều dài $$a$$ và chiều rộng $$h$$. Vì vậy diện tích hình bình hành bằng $$a \cdot h$$ (chứ không phải tích hai cạnh $$a \cdot b$$!).
- **Hình thoi:** Hai đường chéo $$m$$ và $$n$$ chia hình thoi thành $$4$$ tam giác vuông bằng nhau. Nếu ghép thêm $$4$$ tam giác vuông y hệt nữa ở bốn góc ngoài, ta tạo thành một **hình chữ nhật** có hai cạnh là $$m$$ và $$n$$. Vì hình thoi chỉ chiếm đúng một nửa hình chữ nhật đó, diện tích của nó bằng $$\dfrac{1}{2} m \cdot n$$.
- **Hình thang:** Lấy hai hình thang giống hệt nhau có hai đáy $$a, b$$ và chiều cao $$h$$, xoay ngược một hình rồi ghép sát cạnh bên lại với nhau. Ta thu được một **hình bình hành** lớn có đáy là $$(a + b)$$ và chiều cao là $$h$$. Chia đôi diện tích hình bình hành này, ta có công thức diện tích một hình thang: $$\dfrac{(a + b) \cdot h}{2}$$.

Còn **chu vi** và **diện tích** trên lưới ô vuông khác nhau ra sao? Hãy tự tay bấm bật/tắt các ô vuông trên lưới tương tác dưới đây để thấy: cùng một số ô vuông (cùng diện tích), nhưng nếu xếp dài ra hay khuyết góc thì đường viền xung quanh (chu vi) sẽ thay đổi ngay lập tức!

{% include interactive-frame.html path="interactives/chapter15/area-grid.html" title="Minh hoạ: Đếm ô vuông chu vi và diện tích" description="Bấm lên lưới ô vuông để vẽ hình và theo dõi chu vi cùng diện tích thay đổi." height="420px" %}

### Video ngắn: Cắt ghép trực quan để thấy công thức diện tích

Video minh họa trực quan (50 giây) bài toán $$24\text{ m}$$ lưới rào có cùng chu vi nhưng khác diện tích, cùng phép cắt-trượt hình bình hành thành hình chữ nhật, ghép $$4$$ tam giác của hình thoi và xoay đôi hình thang thành hình bình hành.

<div style="max-width: 360px; margin: 1.25rem auto;">
  <video controls playsinline preload="metadata" style="width: 100%; border-radius: 12px; box-shadow: 0 8px 24px rgba(0,0,0,0.25);">
    <source src="{{ '/public/videos/reels/mj-0403-perimeter-area-cutpaste.mp4' | relative_url }}" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ '/public/videos/reels/mj-0403-perimeter-area-cutpaste.vtt' | relative_url }}">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Chu vi và Diện tích).**
- **Chu vi** ($$C$$) của một hình phẳng khép kín là tổng độ dài tất cả các cạnh bao quanh hình đó (đơn vị độ dài: $$\text{mm}, \text{cm}, \text{m}, \dots$$).
- **Diện tích** ($$S$$) đo phần bề mặt nằm bên trong đường bao, tương ứng với số ô vuông đơn vị phủ kín hình đó (đơn vị diện tích: $$\text{mm}^2, \text{cm}^2, \text{m}^2, \dots$$).
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter15/04_03_dien_tich_hbh_thang.svg' | relative_url }}" alt="Công thức diện tích hình bình hành và hình thang" style="max-width:450px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Bảng công thức chu vi và diện tích).**

| Hình | Kí hiệu kích thước | Chu vi ($$C$$) | Diện tích ($$S$$) |
|---|---|---|---|
| **Hình vuông** | Cạnh $$a$$ | $$4a$$ | $$a^2$$ |
| **Hình chữ nhật** | Dài $$a$$, rộng $$b$$ | $$2(a + b)$$ | $$a \cdot b$$ |
| **Hình bình hành** | Cạnh $$a, b$$; đường cao $$h$$ ứng với $$a$$ | $$2(a + b)$$ | $$a \cdot h$$ |
| **Hình thoi** | Cạnh $$a$$; hai đường chéo $$m, n$$ | $$4a$$ | $$\dfrac{1}{2} m \cdot n$$ |
| **Hình thang** | Hai đáy $$a, b$$; chiều cao $$h$$ | Tổng $$4$$ cạnh | $$\dfrac{(a + b) \cdot h}{2}$$ |

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Nhầm đơn vị hoặc quên đổi đơn vị:** Chiều dài tính bằng $$\text{m}$$, chiều rộng tính bằng $$\text{cm}$$ mà nhân trực tiếp với nhau sẽ cho kết quả sai. Luôn đổi về cùng một đơn vị trước khi tính, và nhớ ghi đúng số mũ $$2$$ ($$\text{cm}^2, \text{m}^2$$) cho diện tích.
- **Lấy hai cạnh nhân nhau để tính diện tích hình bình hành:** Diện tích hình bình hành là **cạnh đáy nhân chiều cao tương ứng** ($$a \cdot h$$), không phải $$a \cdot b$$.
- **Quên chia $$2$$:** Công thức diện tích hình thoi và hình thang đều có phép chia $$2$$; rất nhiều bạn quên bước này khi tính nhẩm.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Một mảnh vườn hình thang có đáy lớn $$18\text{ m}$$, đáy nhỏ $$12\text{ m}$$, chiều cao $$8\text{ m}$$. Ở giữa vườn có một lối đi hình chữ nhật rộng $$1{,}5\text{ m}$$, dài $$8\text{ m}$$. Tính diện tích phần đất trồng cây.

**Lời giải.**
- Diện tích cả mảnh vườn hình thang:
  $$S_{\text{vườn}} = \dfrac{(18 + 12) \cdot 8}{2} = \dfrac{30 \cdot 8}{2} = 120\text{ m}^2.$$
- Diện tích lối đi hình chữ nhật:
  $$S_{\text{lối}} = 1{,}5 \cdot 8 = 12\text{ m}^2.$$
- Diện tích phần đất trồng cây còn lại:
  $$120 - 12 = 108\text{ m}^2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Một tấm bảng trang trí bằng gỗ có dạng hình bình hành với cạnh đáy $$25\text{ cm}$$, cạnh bên $$15\text{ cm}$$ và chiều cao ứng với cạnh đáy là $$12\text{ cm}$$. Ở chính giữa tấm bảng, người ta dán một họa tiết hình thoi có độ dài hai đường chéo là $$16\text{ cm}$$ và $$10\text{ cm}$$. Tính chu vi tấm bảng và diện tích phần gỗ không bị họa tiết che phủ.

**Lời giải.**
- Chu vi tấm bảng hình bình hành:
  $$C = 2 \cdot (25 + 15) = 80\text{ cm}.$$
- Diện tích cả tấm bảng hình bình hành:
  $$S_{\text{bảng}} = 25 \cdot 12 = 300\text{ cm}^2.$$
- Diện tích họa tiết hình thoi:
  $$S_{\text{thoi}} = \dfrac{1}{2} \cdot 16 \cdot 10 = 80\text{ cm}^2.$$
- Diện tích phần gỗ còn lại:
  $$300 - 80 = 220\text{ cm}^2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Một khoảng sân trường có dạng hình chữ L được ghép từ hai phần hình chữ nhật nối liền nhau: phần chính dài $$24\text{ m}$$, rộng $$12\text{ m}$$; phần mở rộng nối thêm vào một góc dài $$10\text{ m}$$, rộng $$8\text{ m}$$ (sao cho chiều dài tổng cộng một cạnh ngoài là $$12 + 8 = 20\text{ m}$$, phần thụt vào dài $$24 - 10 = 14\text{ m}$$). Tính diện tích và chu vi khoảng sân đó.

**Lời giải.**
- **Tính diện tích (cách chia nhỏ):**
  $$S = 24 \cdot 12 + 10 \cdot 8 = 288 + 80 = 368\text{ m}^2.$$
  *(Kiểm tra lại bằng cách bù khuyết: hình chữ nhật bao ngoài $$24\text{ m} \times 20\text{ m}$$ trừ đi góc khuyết $$14\text{ m} \times 8\text{ m}$$ cho $$480 - 112 = 368\text{ m}^2$$, khớp hoàn toàn).*
- **Tính chu vi:** Tổng độ dài $$6$$ cạnh bao quanh là:
  $$C = 24 + 20 + 10 + 8 + 14 + 12 = 88\text{ m}.$$
  *(Nhận xét: $$88\text{ m}$$ bằng đúng chu vi hình chữ nhật bao ngoài $$2 \cdot (24 + 20) = 88\text{ m}$$ vì hai cạnh lõm vào bù vừa khít cho góc bị khuyết!)*
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Giải bài toán mở đầu).** Bác nông dân có $$24\text{ m}$$ lưới rào thành hình chữ nhật có kích thước là số tự nhiên (mét). Hãy lập bảng kiểm tra xem cách rào nào cho diện tích trồng rau lớn nhất.

**Lời giải.**
Nửa chu vi mảnh đất là $$24 : 2 = 12\text{ m}$$, nên tổng chiều dài và chiều rộng luôn bằng $$12\text{ m}$$. Ta liệt kê tất cả các cặp cạnh tự nhiên:

| Chiều rộng ($$a$$) | Chiều dài ($$b$$) | Diện tích ($$S = a \cdot b$$) |
|---|---|---|
| $$1\text{ m}$$ | $$11\text{ m}$$ | $$11\text{ m}^2$$ |
| $$2\text{ m}$$ | $$10\text{ m}$$ | $$20\text{ m}^2$$ |
| $$3\text{ m}$$ | $$9\text{ m}$$ | $$27\text{ m}^2$$ |
| $$4\text{ m}$$ | $$8\text{ m}$$ | $$32\text{ m}^2$$ |
| $$5\text{ m}$$ | $$7\text{ m}$$ | $$35\text{ m}^2$$ |
| $$6\text{ m}$$ | $$6\text{ m}$$ | $$36\text{ m}^2$$ |

Như vậy, cùng $$24\text{ m}$$ lưới rào nhưng diện tích thay đổi rất mạnh từ $$11\text{ m}^2$$ lên tới $$36\text{ m}^2$$. Rào thành **hình vuông** cạnh $$6\text{ m}$$ cho diện tích lớn nhất!
</div>

## Ứng dụng

Khả năng tính chu vi và diện tích xuất hiện trong hầu hết các công việc hàng ngày:

- **Sửa chữa và trang trí nhà cửa:** Tính diện tích sàn để mua gạch men, gỗ lát nền, hoặc tính diện tích tường (trừ đi diện tích cửa sổ và cửa ra vào) để ước lượng lượng sơn cần mua.
- **Đo đạc đất đai và nông nghiệp:** Những thửa ruộng thực tế hiếm khi vuông vức; kỹ sư trắc địa thường chia thửa đất thành nhiều **hình thang** và **hình chữ nhật** nhỏ nối tiếp nhau để tính tổng diện tích chính xác, phục vụ việc tính lượng phân bón hoặc hạt giống.
- **Đóng gói và tiết kiệm vật liệu:** Như ở Ví dụ 4, khi cùng một lượng vật liệu làm viền (chu vi cố định), dạng hình vuông luôn bao được diện tích rộng nhất trong các hình chữ nhật — nguyên lý này giúp nhà sản xuất thiết kế hộp bánh, thùng hàng tiết kiệm bìa các-tông.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Tính chu vi và diện tích của một hình bình hành có độ dài hai cạnh là $$14\text{ cm}$$ và $$9\text{ cm}$$, chiều cao ứng với cạnh $$14\text{ cm}$$ là $$7\text{ cm}$$.
   <details markdown="1">
   <summary>Đáp án</summary>

   Chu vi: $$C = 2 \cdot (14 + 9) = 46\text{ cm}$$.
   Diện tích: $$S = 14 \cdot 7 = 98\text{ cm}^2$$.

   </details>

2. Một mảnh đất hình thang có đáy nhỏ $$15\text{ m}$$, đáy lớn $$25\text{ m}$$ và chiều cao $$12\text{ m}$$. Tính diện tích mảnh đất đó.
   <details markdown="1">
   <summary>Đáp án</summary>

   Diện tích mảnh đất là: $$S = \dfrac{(15 + 25) \cdot 12}{2} = \dfrac{40 \cdot 12}{2} = 240\text{ m}^2$$.

   </details>

![Minh họa Bậc 1: Tính chu vi, diện tích hình bình hành và mảnh đất hình thang]({{ site.baseurl }}/public/images/chapter15/ex_04_03_b1_para_trap_area.svg)

### Bậc 2: Hiểu khái niệm

1. Một hình vuông có chu vi là $$36\text{ cm}$$. Tính diện tích của hình vuông đó.
   <details markdown="1">
   <summary>Đáp án</summary>

   Độ dài cạnh hình vuông: $$36 : 4 = 9\text{ cm}$$.
   Diện tích hình vuông: $$9 \cdot 9 = 81\text{ cm}^2$$.

   </details>

2. Một hình thoi có diện tích là $$72\text{ cm}^2$$ và độ dài một đường chéo là $$12\text{ cm}$$. Tính độ dài đường chéo còn lại.
   <details markdown="1">
   <summary>Đáp án</summary>

   Ta có $$S = \dfrac{1}{2} m \cdot n \Rightarrow 72 = \dfrac{1}{2} \cdot 12 \cdot n = 6 \cdot n$$.
   Vậy độ dài đường chéo còn lại là: $$n = 72 : 6 = 12\text{ cm}$$.

   </details>

### Bậc 3: Phân tích và Chứng minh

1. Một hình chữ nhật có chiều dài $$10\text{ cm}$$, chiều rộng $$6\text{ cm}$$. Nếu ta tăng chiều dài thêm $$2\text{ cm}$$ và giảm chiều rộng đi $$2\text{ cm}$$, thì chu vi và diện tích của hình chữ nhật mới thay đổi như thế nào so với ban đầu?
   <details markdown="1">
   <summary>Đáp án</summary>

   - Ban đầu: $$C_1 = 2 \cdot (10 + 6) = 32\text{ cm}$$; $$S_1 = 10 \cdot 6 = 60\text{ cm}^2$$.
   - Lúc sau: chiều dài là $$12\text{ cm}$$, chiều rộng là $$4\text{ cm}$$.
     $$C_2 = 2 \cdot (12 + 4) = 32\text{ cm}$$ (chu vi **không đổi**);
     $$S_2 = 12 \cdot 4 = 48\text{ cm}^2$$ (diện tích **giảm đi** $$12\text{ cm}^2$$).

   </details>

2. Giải thích vì sao hình vuông có cạnh $$a$$ cũng có thể tính diện tích bằng công thức $$\dfrac{1}{2} d^2$$ (với $$d$$ là độ dài đường chéo của hình vuông).
   <details markdown="1">
   <summary>Đáp án</summary>

   Vì hình vuông là một **hình thoi** đặc biệt có hai đường chéo bằng nhau ($$m = n = d$$). Áp dụng công thức diện tích hình thoi $$S = \dfrac{1}{2} m \cdot n$$, ta được ngay $$S = \dfrac{1}{2} d \cdot d = \dfrac{1}{2} d^2$$.

   </details>

![Minh họa Bậc 3: Hai hình chữ nhật cùng chu vi 32 cm khác diện tích và công thức S = ½ d²]({{ site.baseurl }}/public/images/chapter15/ex_04_03_b3_rect_change_and_diag.svg)

### Bậc 4: So sánh và Tư duy phản biện

1. Bạn Nam nói: *"Nếu gấp đôi tất cả các cạnh của một hình vuông thì cả chu vi và diện tích của nó đều tăng gấp đôi"*. Bạn Nam nói đúng hay sai? Hãy dùng một ví dụ số cụ thể để kiểm chứng.
   <details markdown="1">
   <summary>Đáp án</summary>

   Bạn Nam chỉ đúng một nửa. Ví dụ với hình vuông cạnh $$3\text{ cm}$$: $$C_1 = 12\text{ cm}$$, $$S_1 = 9\text{ cm}^2$$.
   Khi gấp đôi cạnh thành $$6\text{ cm}$$: $$C_2 = 24\text{ cm}$$ (tăng gấp $$2$$ lần), nhưng $$S_2 = 36\text{ cm}^2$$ (tăng gấp **$$4$$ lần** chứ không phải $$2$$ lần).

   </details>

2. Có một tờ giấy hình chữ nhật kích thước $$8\text{ cm} \times 6\text{ cm}$$. Nếu cắt bỏ đi một hình vuông cạnh $$2\text{ cm}$$ ở một góc của tờ giấy, thì **diện tích** giảm đi bao nhiêu, và **chu vi** của phần giấy còn lại có giảm đi không?
   <details markdown="1">
   <summary>Đáp án</summary>

   - Diện tích giảm đi đúng bằng diện tích ô vuông bị cắt: $$2 \cdot 2 = 4\text{ cm}^2$$, còn lại $$48 - 4 = 44\text{ cm}^2$$.
   - Chu vi **không hề giảm** (vẫn bằng $$2 \cdot (8 + 6) = 28\text{ cm}$$), vì hai cạnh bị mất ở góc ngoài được thay thế bằng hai cạnh mới có cùng độ dài $$2\text{ cm}$$ ở phần lõm vào trong!

   </details>

![Minh họa Bậc 4: Gấp đôi cạnh diện tích gấp 4 và cắt góc 2×2 giữ nguyên chu vi]({{ site.baseurl }}/public/images/chapter15/ex_04_03_b4_scale_and_corner_cut.svg)

### Bậc 5: Khám phá mở rộng

1. Trên công cụ tương tác đếm ô vuông ở trên, hãy thử xếp đúng $$6$$ ô vuông liền cạnh nhau theo nhiều hình dạng khác nhau (ví dụ: một hàng thẳng $$1 \times 6$$, hình chữ nhật $$2 \times 3$$, hình chữ L, hình chữ T). Diện tích luôn bằng $$6$$, nhưng chu vi nhỏ nhất và lớn nhất mà em tìm được là bao nhiêu?
2. Nếu cắt bỏ một hình vuông cạnh $$2\text{ cm}$$ ở **chính giữa một cạnh dài** (không phải ở góc) của tờ giấy $$8\text{ cm} \times 6\text{ cm}$$ thì chu vi lúc này tăng, giảm hay giữ nguyên? Vì sao?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính chu vi và diện tích của một hình chữ nhật có chiều dài $$12\text{ cm}$$ và chiều rộng $$5\text{ cm}$$.

<details markdown="1">
<summary>Đáp án</summary>

Chu vi: $$C = 2 \cdot (12 + 5) = 34\text{ cm}$$.
Diện tích: $$S = 12 \cdot 5 = 60\text{ cm}^2$$.

</details>

![Minh họa Luyện tập thêm: Hình thoi đường chéo 10, 24 và lát gạch căn phòng 6 m × 4 m]({{ site.baseurl }}/public/images/chapter15/ex_04_03_lt_rhombus_and_tiles.svg)

**Bài tập 2 (Thông hiểu).** Một hình thoi có độ dài hai đường chéo là $$10\text{ cm}$$ và $$24\text{ cm}$$, cạnh dài $$13\text{ cm}$$. Tính chu vi và diện tích của hình thoi đó.

<details markdown="1">
<summary>Đáp án</summary>

Chu vi: $$C = 4 \cdot 13 = 52\text{ cm}$$.
Diện tích: $$S = \dfrac{1}{2} \cdot 10 \cdot 24 = 120\text{ cm}^2$$.

</details>

**Bài tập 3 (Vận dụng).** Một căn phòng hình chữ nhật dài $$6\text{ m}$$, rộng $$4\text{ m}$$ cần được lát kín bằng các viên gạch hình vuông cạnh $$40\text{ cm}$$. Hỏi cần ít nhất bao nhiêu viên gạch (giả sử mạch vữa không đáng kể)?

<details markdown="1">
<summary>Đáp án</summary>

Diện tích căn phòng: $$6 \cdot 4 = 24\text{ m}^2 = 240\,000\text{ cm}^2$$.
Diện tích một viên gạch: $$40 \cdot 40 = 1\,600\text{ cm}^2$$.
Số viên gạch cần dùng: $$240\,000 : 1\,600 = 150$$ viên.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Chu vi** đo độ dài đường viền ($$\text{cm}, \text{m}$$); **diện tích** đo phần bề mặt bên trong ($$\text{cm}^2, \text{m}^2$$). Hai hình có cùng chu vi chưa chắc có cùng diện tích (và ngược lại).
- **Công thức chính:** hình bình hành $$S = a \cdot h$$; hình thoi $$S = \dfrac{1}{2} m \cdot n$$; hình thang $$S = \dfrac{(a + b) \cdot h}{2}$$.
- Với hình ghép phức tạp, có thể **chia nhỏ** thành các hình quen thuộc rồi cộng lại, hoặc **bù khuyết** thành hình chữ nhật lớn rồi trừ đi phần trống.
</div>
