---
layout: post
title: "Hình chóp tứ giác đều"
chapter: '34'
order: 2
lang: vi
categories:
- chapter34
lesson_type: required
excerpt: "Đặc điểm hình chóp tứ giác đều, diện tích xung quanh, diện tích toàn phần, thể tích và ứng dụng kim tự tháp."
---

Kim tự tháp Giza ở Ai Cập hay mái kính bảo tàng Louvre ở Paris là những **hình chóp tứ giác đều** khổng lồ: mặt đáy là hình vuông vững chãi, còn bốn mặt bên là bốn tam giác cân giống hệt nhau chụm lại tại đỉnh.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- mô tả đỉnh, mặt đáy (hình vuông), $$4$$ mặt bên (tam giác cân bằng nhau), đường cao và trung đoạn của hình chóp tứ giác đều;
- tính **diện tích xung quanh** ($$S_{\text{xq}} = 2ad$$), **diện tích toàn phần** ($$S_{\text{tp}} = 2ad + a^2$$) và **thể tích** ($$V = \dfrac{1}{3} a^2 h$$) của hình chóp tứ giác đều;
- vận dụng **định lí Pythagore** liên hệ giữa chiều cao $$h$$, trung đoạn $$d$$ và nửa cạnh đáy $$\dfrac{a}{2}$$ để giải các bài toán thực tế.

</div>

## Bài toán mở đầu

Trong buổi triển lãm mô hình kiến trúc, nhóm học sinh muốn dựng một chiếc đèn lồng hình chóp tứ giác đều có đáy là hình vuông cạnh $$a = 12\text{ cm}$$ và chiều cao thẳng đứng $$h = 8\text{ cm}$$. Để phần đèn bên trong đủ rộng mà vẫn tiết kiệm giấy bồi dán $$4$$ mặt xung quanh (phần đáy để hở), nhóm cần biết chính xác lượng giấy tối thiểu phải cắt.

Nhìn bản vẽ, một bạn lấy ngay cạnh đáy $$12\text{ cm}$$ nhân với chiều cao $$8\text{ cm}$$ rồi nhân cho $$4$$ mặt tam giác (chia $$2$$). Bạn khác lại nhắc rằng $$8\text{ cm}$$ là chiều cao *bên trong* hình chóp, không phải chiều cao của mặt giấy nghiêng bên ngoài!

**Câu hỏi:** Tại sao không thể dùng trực tiếp chiều cao $$h = 8\text{ cm}$$ làm chiều cao của mặt bên để tính diện tích giấy, và làm thế nào tìm được chiều cao thực của mặt bên chỉ từ $$a = 12\text{ cm}$$ và $$h = 8\text{ cm}$$?

## Trực giác và Khám phá

Để nhìn thấy ngay mối liên hệ giữa chiều cao $$h$$, trung đoạn $$d$$ và cạnh đáy $$a$$, hãy cắt dọc theo $$4$$ cạnh bên của hình chóp tứ giác đều và trải phẳng nó ra trên mặt bàn:

- Ở chính giữa là **mặt đáy hình vuông** cạnh $$a$$, có diện tích $$S_{\text{đáy}} = a^2$$ và chu vi $$C_{\text{đáy}} = 4a$$ (nửa chu vi là $$p = 2a$$).
- Gắn vào $$4$$ cạnh của hình vuông là **$$4$$ tam giác cân bằng nhau**, mỗi tam giác có đáy $$a$$ và chiều cao chính là **trung đoạn $$d$$**. Tổng diện tích $$4$$ mặt bên là:
  $$S_{\text{xq}} = 4 \cdot \left(\dfrac{1}{2} a \cdot d\right) = 2a \cdot d = p \cdot d.$$

Hãy thay đổi cạnh đáy $$a$$, trung đoạn $$d$$ và chiều cao $$h$$ trong mô hình tương tác dưới đây để quan sát $$4$$ mặt bên tam giác cân ghép quanh đáy hình vuông và theo dõi sự thay đổi của $$S_{\text{xq}}$$, $$S_{\text{tp}}$$ và $$V$$:

{% include interactive-frame.html path="interactives/chapter34/pyramid-net.html" title="Minh hoạ: Trải phẳng hình chóp tứ giác đều" description="Thay đổi a, d, h để xem hình trải phẳng, Sxq, Stp và thể tích V." height="450px" %}

Bây giờ, hãy "nhấc" $$4$$ mặt bên lên để dựng lại thành hình chóp $$S.ABCD$$. Gọi $$O$$ là tâm hình vuông đáy (giao điểm hai đường chéo) và $$M$$ là trung điểm một cạnh đáy $$BC$$. Khi đó:
- $$SO$$ thẳng đứng vuông góc với đáy nên $$SO \perp OM$$, độ dài $$SO = h$$.
- $$OM$$ nối tâm hình vuông với trung điểm cạnh đáy nên song song và bằng một nửa cạnh hình vuông: $$OM = \dfrac{a}{2}$$.
- $$SM$$ chính là trung đoạn $$d$$.

Như vậy, $$\triangle SOM$$ là một **tam giác vuông tại $$O$$** với cạnh huyền là trung đoạn $$d$$ và hai cạnh góc vuông là $$h$$ và $$\dfrac{a}{2}$$. Chính chiếc "tam giác vuông ẩn bên trong" này là liên kết giúp ta tính được đại lượng còn thiếu nhờ định lí Pythagore!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hình chóp tứ giác đều).** **Hình chóp tứ giác đều** $$S.ABCD$$ là hình có:
- **Mặt đáy** $$ABCD$$ là một **hình vuông** cạnh $$a$$.
- **Bốn mặt bên** $$SAB$$, $$SBC$$, $$SCD$$, $$SDA$$ là các **tam giác cân bằng nhau** có chung đỉnh $$S$$.
- **Đường cao** là đoạn thẳng $$SO$$ hạ từ đỉnh $$S$$ vuông góc xuống tâm $$O$$ (giao điểm hai đường chéo của hình vuông đáy). Độ dài $$h = SO$$ gọi là **chiều cao** của hình chóp.
- **Trung đoạn** là đường cao $$SM$$ của mỗi mặt bên kẻ từ đỉnh $$S$$ xuống trung điểm $$M$$ của cạnh đáy tương ứng. Độ dài $$d = SM$$ gọi là **độ dài trung đoạn**.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter34/23_02_chop_tu_giac_deu.svg' | relative_url }}" alt="Hình chóp tứ giác đều S.ABCD" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Đặc điểm đếm và công thức hình chóp tứ giác đều cạnh đáy $$a$$).**
- **Số mặt, cạnh, đỉnh:** Hình chóp tứ giác đều có **$$5$$ mặt** ($$1$$ mặt đáy hình vuông và $$4$$ mặt bên tam giác cân), **$$8$$ cạnh** ($$4$$ cạnh đáy và $$4$$ cạnh bên bằng nhau) và **$$5$$ đỉnh**.
- **Diện tích xung quanh:**
  $$S_{\text{xq}} = p \cdot d = 2a \cdot d.$$
- **Diện tích toàn phần:**
  $$S_{\text{tp}} = S_{\text{xq}} + S_{\text{đáy}} = 2a \cdot d + a^2.$$
- **Thể tích:**
  $$V = \dfrac{1}{3} S_{\text{đáy}} \cdot h = \dfrac{1}{3} a^2 \cdot h.$$
- **Liên hệ Pythagore (giữa chiều cao $$h$$, trung đoạn $$d$$ và nửa cạnh đáy $$\dfrac{a}{2}$$):**
  $$d^2 = h^2 + \left(\dfrac{a}{2}\right)^2.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Lấy nguyên cạnh đáy $$a$$ thay cho $$\dfrac{a}{2}$$ trong định lí Pythagore:** Đoạn nối từ tâm đáy $$O$$ đến trung điểm cạnh đáy $$M$$ chỉ bằng **một nửa** cạnh đáy ($$OM = \dfrac{a}{2}$$), không phải $$a$$.
2. **Nhầm trung đoạn $$d$$ với cạnh bên $$l$$:** Trong mặt bên $$\triangle SBC$$, **trung đoạn $$d = SM$$** là đường cao kẻ từ $$S$$ đến trung điểm $$M$$ của $$BC$$, còn **cạnh bên $$l = SB$$** là cạnh nghiêng nối $$S$$ với đỉnh đáy $$B$$. Vì $$\triangle SMB$$ vuông tại $$M$$ nên $$l^2 = d^2 + \left(\dfrac{a}{2}\right)^2$$, tức là luôn có $$l > d > h$$.
3. **Nhầm nửa chu vi $$p$$ với cạnh đáy $$a$$:** Hình vuông đáy có chu vi $$4a$$, nên nửa chu vi là $$p = 2a$$ (không phải $$a$$), dẫn đến $$S_{\text{xq}} = 2ad$$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Ba tam giác vuông "chìa khóa" trong hình chóp tứ giác đều.** Hầu hết mọi bài toán tính toán đều xoay quanh $$3$$ tam giác vuông quen thuộc (với $$O$$ là tâm đáy, $$M$$ là trung điểm cạnh đáy $$BC$$):
- $$\triangle SOM$$ vuông tại $$O$$: liên hệ chiều cao $$h$$, trung đoạn $$d$$ và nửa cạnh đáy $$\dfrac{a}{2}$$ qua $$d^2 = h^2 + \left(\dfrac{a}{2}\right)^2$$.
- $$\triangle SMB$$ vuông tại $$M$$: liên hệ cạnh bên $$l$$, trung đoạn $$d$$ và nửa cạnh đáy $$\dfrac{a}{2}$$ qua $$l^2 = d^2 + \left(\dfrac{a}{2}\right)^2$$.
- $$\triangle SOB$$ vuông tại $$O$$: liên hệ cạnh bên $$l$$, chiều cao $$h$$ và nửa đường chéo đáy $$OB = \dfrac{a\sqrt{2}}{2}$$ qua $$l^2 = h^2 + OB^2$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải quyết Bài toán mở đầu).** Một đèn lồng hình chóp tứ giác đều có cạnh đáy $$a = 12\text{ cm}$$, chiều cao $$h = 8\text{ cm}$$. Tính thể tích và diện tích xung quanh của đèn lồng.

- **Bước 1 — Tính thể tích:**
  $$V = \dfrac{1}{3} \cdot 12^2 \cdot 8 = \dfrac{1}{3} \cdot 144 \cdot 8 = 48 \cdot 8 = 384\text{ cm}^3.$$
- **Bước 2 — Tính trung đoạn $$d$$ bằng định lí Pythagore:**
  Gọi $$O$$ là tâm đáy và $$M$$ là trung điểm một cạnh đáy: $$OM = \dfrac{a}{2} = \dfrac{12}{2} = 6\text{ cm}$$.
  Áp dụng định lí Pythagore trong tam giác vuông $$\triangle SOM$$:
  $$d = \sqrt{h^2 + OM^2} = \sqrt{8^2 + 6^2} = \sqrt{64 + 36} = \sqrt{100} = 10\text{ cm}.$$
- **Bước 3 — Tính diện tích xung quanh:**
  $$S_{\text{xq}} = 2 \cdot 12 \cdot 10 = 240\text{ cm}^2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Biết cạnh đáy và trung đoạn, tìm chiều cao, diện tích toàn phần và thể tích).** Một hộp bánh hình chóp tứ giác đều có cạnh đáy $$a = 16\text{ cm}$$ và trung đoạn $$d = 17\text{ cm}$$. Tính chiều cao $$h$$, diện tích toàn phần $$S_{\text{tp}}$$ và thể tích $$V$$ của hộp bánh.

- **Bước 1 — Tìm chiều cao $$h$$:**
  Ta có $$OM = \dfrac{a}{2} = \dfrac{16}{2} = 8\text{ cm}$$.
  Từ hệ thức $$d^2 = h^2 + OM^2$$, suy ra:
  $$h = \sqrt{d^2 - OM^2} = \sqrt{17^2 - 8^2} = \sqrt{289 - 64} = \sqrt{225} = 15\text{ cm}.$$
- **Bước 2 — Tính diện tích toàn phần:**
  $$S_{\text{xq}} = 2ad = 2 \cdot 16 \cdot 17 = 544\text{ cm}^2, \qquad S_{\text{đáy}} = 16^2 = 256\text{ cm}^2.$$
  $$S_{\text{tp}} = S_{\text{xq}} + S_{\text{đáy}} = 544 + 256 = 800\text{ cm}^2.$$
- **Bước 3 — Tính thể tích:**
  $$V = \dfrac{1}{3} a^2 \cdot h = \dfrac{1}{3} \cdot 256 \cdot 15 = 256 \cdot 5 = 1\,280\text{ cm}^3.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính diện tích kính từ cạnh đáy và cạnh bên).** Một mái che giếng trời hình chóp tứ giác đều có cạnh đáy $$a = 6\text{ m}$$ và cạnh bên $$l = 5\text{ m}$$. Tính trung đoạn $$d$$ và diện tích kính cần dùng cho $$4$$ mặt bên (bỏ qua phần khung và mép nối).

- **Bước 1 — Tính trung đoạn $$d$$ trên mặt bên:**
  Trên mặt bên $$\triangle SBC$$ cân tại $$S$$, kẻ trung đoạn $$SM$$ với $$M$$ là trung điểm $$BC$$. Khi đó $$MB = \dfrac{6}{2} = 3\text{ m}$$.
  Áp dụng định lí Pythagore trong tam giác vuông $$\triangle SMB$$ (vuông tại $$M$$):
  $$d = SM = \sqrt{SB^2 - MB^2} = \sqrt{5^2 - 3^2} = \sqrt{25 - 9} = \sqrt{16} = 4\text{ m}.$$
- **Bước 2 — Tính diện tích kính (diện tích xung quanh):**
  $$S_{\text{xq}} = 2ad = 2 \cdot 6 \cdot 4 = 48\text{ m}^2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Bài toán cắm trại với số đo thập phân).** Một chiếc lều cắm trại hình chóp tứ giác đều có đáy hình vuông cạnh $$a = 3\text{ m}$$ và chiều cao $$h = 2\text{ m}$$.
a) Tính thể tích không gian bên trong lều.
b) Tính trung đoạn $$d$$ và diện tích vải bạt tối thiểu để may $$4$$ mặt bên của lều.

- **a) Thể tích không gian bên trong lều:**
  $$V = \dfrac{1}{3} \cdot 3^2 \cdot 2 = \dfrac{1}{3} \cdot 9 \cdot 2 = 6\text{ m}^3.$$
- **b) Trung đoạn và diện tích vải bạt:**
  Nửa cạnh đáy là $$OM = \dfrac{3}{2} = 1{,}5\text{ m}$$.
  Theo định lí Pythagore:
  $$d = \sqrt{h^2 + OM^2} = \sqrt{2^2 + 1{,}5^2} = \sqrt{4 + 2{,}25} = \sqrt{6{,}25} = 2{,}5\text{ m}.$$
  Diện tích vải bạt may $$4$$ mặt bên là:
  $$S_{\text{xq}} = 2ad = 2 \cdot 3 \cdot 2{,}5 = 15\text{ m}^2.$$
</div>

## Ứng dụng

Hình chóp tứ giác đều là một trong những hình khối bền vững nhất trong kiến trúc và thiết kế công nghiệp nhờ mặt đáy hình vuông ổn định cùng $$4$$ mặt nghiêng phân tán tải trọng đều xuống nền:

- **Kì quan kiến trúc cổ đại và hiện đại:** Đại kim tự tháp Giza (Ai Cập) ban đầu có cạnh đáy khoảng $$230\text{ m}$$ và chiều cao $$146\text{ m}$$ — một khối hình chóp tứ giác đều khổng lồ với thể tích xấp xỉ $$2{,}57\text{ triệu m}^3$$. Tại Pháp, **Kim tự tháp kính Louvre** cũng dùng đúng dáng hình chóp tứ giác đều để lấy ánh sáng tự nhiên cho sảnh ngầm bảo tàng mà không che khuất các tòa cung điện cổ xung quanh.
- **Mái nhà, lều trại và giếng trời:** Thiết kế mái chóp tứ giác (mái Nhật, mái chòi nghỉ) giúp thoát nước mưa nhanh theo $$4$$ hướng và giảm lực cản gió bão.
- **So sánh nhanh hai loại hình chóp đều Lớp 8:**

| Đặc điểm | Hình chóp tam giác đều | Hình chóp tứ giác đều |
| :--- | :--- | :--- |
| Mặt đáy | Tam giác đều cạnh $$a$$ | Hình vuông cạnh $$a$$ |
| Số mặt bên (tam giác cân) | $$3$$ mặt | $$4$$ mặt |
| Tổng số mặt, cạnh, đỉnh | $$4$$ mặt, $$6$$ cạnh, $$4$$ đỉnh | $$5$$ mặt, $$8$$ cạnh, $$5$$ đỉnh |
| Chân đường cao tại đáy | Trọng tâm tam giác đều | Giao điểm hai đường chéo hình vuông |
| Diện tích xung quanh | $$S_{\text{xq}} = \dfrac{3}{2} a \cdot d = p \cdot d$$ | $$S_{\text{xq}} = 2a \cdot d = p \cdot d$$ |
| Thể tích | $$V = \dfrac{1}{3} S_{\text{đáy}} \cdot h$$ | $$V = \dfrac{1}{3} a^2 \cdot h$$ |

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa hình chóp tứ giác đều và hiệu ứng tăng cạnh đáy]({{ site.baseurl }}/public/images/chapter34/ex_23_02_sq_pyramid_reg.svg)

**Bài 1.** Một hình chóp tứ giác đều có cạnh đáy $$a = 14\text{ cm}$$ và trung đoạn $$d = 15\text{ cm}$$. Tính diện tích xung quanh và diện tích toàn phần của hình chóp đó.

<details markdown="1">
<summary>Đáp án</summary>

Diện tích xung quanh: $$S_{\text{xq}} = 2ad = 2 \cdot 14 \cdot 15 = 420\text{ cm}^2$$.
Diện tích đáy: $$S_{\text{đáy}} = 14^2 = 196\text{ cm}^2$$.
Diện tích toàn phần: $$S_{\text{tp}} = 420 + 196 = 616\text{ cm}^2$$.

</details>

**Bài 2.** Một khối gỗ hình chóp tứ giác đều có cạnh đáy $$a = 9\text{ cm}$$ và chiều cao $$h = 10\text{ cm}$$. Tính thể tích của khối gỗ.

<details markdown="1">
<summary>Đáp án</summary>

$$V = \dfrac{1}{3} a^2 \cdot h = \dfrac{1}{3} \cdot 9^2 \cdot 10 = \dfrac{1}{3} \cdot 81 \cdot 10 = 270\text{ cm}^3.$$

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Nếu giữ nguyên chiều cao $$h$$ của một hình chóp tứ giác đều nhưng tăng độ dài cạnh đáy $$a$$ lên $$2$$ lần, thì diện tích đáy và thể tích của hình chóp tăng lên bao nhiêu lần?

<details markdown="1">
<summary>Đáp án</summary>

Khi $$a_{\text{mới}} = 2a$$:
- Diện tích đáy mới là $$(2a)^2 = 4a^2$$, nên **diện tích đáy tăng lên $$4$$ lần**.
- Vì $$V = \dfrac{1}{3} a^2 h$$ và $$h$$ không đổi, thể tích mới là $$\dfrac{1}{3} (4a^2) h = 4V$$, nên **thể tích cũng tăng lên $$4$$ lần**.

</details>

**Bài 4.** Có tồn tại một hình chóp tứ giác đều có cạnh đáy $$a = 10\text{ cm}$$, chiều cao $$h = 12\text{ cm}$$ và trung đoạn $$d = 11\text{ cm}$$ hay không? Giải thích vì sao.

<details markdown="1">
<summary>Đáp án</summary>

**Không tồn tại.** Trong hình chóp tứ giác đều, trung đoạn $$d$$ là cạnh huyền của tam giác vuông có hai cạnh góc vuông là chiều cao $$h$$ và nửa cạnh đáy $$\dfrac{a}{2}$$, nên luôn phải có $$d > h$$. Ở đây $$d = 11\text{ cm} < h = 12\text{ cm}$$ (và $$11^2 = 121 \neq 12^2 + 5^2 = 169$$), điều này vô lí.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Một chiếc lều hình chóp tứ giác đều có cạnh đáy $$a = 4\text{ m}$$ và cạnh bên $$l = 6\text{ m}$$ (nhằm mục đích dựng khung chắc chắn).
a) Tính trung đoạn $$d$$ (viết dưới dạng căn thức hoặc làm tròn đến hàng phần trăm).
b) Tính chiều cao $$h$$ của đỉnh lều so với mặt đất.

<details markdown="1">
<summary>Đáp án</summary>

a) Nửa cạnh đáy là $$\dfrac{a}{2} = 2\text{ m}$$. Trên mặt bên, áp dụng định lí Pythagore:
$$d = \sqrt{l^2 - \left(\dfrac{a}{2}\right)^2} = \sqrt{6^2 - 2^2} = \sqrt{36 - 4} = \sqrt{32} \approx 5{,}66\text{ m}.$$

b) Trong tam giác vuông $$\triangle SOM$$ vuông tại tâm đáy $$O$$, ta có $$d^2 = 32$$ và $$OM = 2\text{ m}$$, nên:
$$h = \sqrt{d^2 - OM^2} = \sqrt{32 - 2^2} = \sqrt{28} \approx 5{,}29\text{ m}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 6.** Một nhà máy muốn sản xuất hộp đựng socola có **cùng chiều cao $$h = 12\text{ cm}$$** và **cùng thể tích $$V = 400\text{ cm}^3$$** theo một trong hai kiểu:
- Kiểu A: Hình hộp chữ nhật đáy vuông.
- Kiểu B: Hình chóp tứ giác đều đáy vuông.

Hỏi cạnh đáy của hộp kiểu B phải lớn hơn hay nhỏ hơn cạnh đáy của hộp kiểu A, và cạnh đáy của hai kiểu hộp lần lượt bằng bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

- Với **Kiểu A** (hình hộp chữ nhật đáy vuông cạnh $$a_A$$):
  $$V = a_A^2 \cdot h \implies a_A^2 = \dfrac{400}{12} = \dfrac{100}{3} \implies a_A = \dfrac{10}{\sqrt{3}} \approx 5{,}77\text{ cm}.$$
- Với **Kiểu B** (hình chóp tứ giác đều đáy vuông cạnh $$a_B$$):
  $$V = \dfrac{1}{3} a_B^2 \cdot h \implies a_B^2 = \dfrac{3 \cdot 400}{12} = 100 \implies a_B = 10\text{ cm}.$$

Vậy cạnh đáy của hộp kiểu B ($$10\text{ cm}$$) **lớn hơn** cạnh đáy của hộp kiểu A (khoảng $$5{,}77\text{ cm}$$), vì cùng chiều cao thì diện tích đáy hình chóp phải gấp $$3$$ lần diện tích đáy hình hộp mới đạt cùng thể tích.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 7.** Một kiến trúc sư muốn làm một chóp kính hình chóp tứ giác đều có diện tích đáy cố định $$a^2 = 100\text{ m}^2$$ (tức $$a = 10\text{ m}$$), nhưng đang cân nhắc hai phương án chiều cao: phương án thấp $$h_1 = 5\text{ m}$$ và phương án cao $$h_2 = 12\text{ m}$$. Khi chiều cao tăng từ $$5\text{ m}$$ lên $$12\text{ m}$$ (tăng $$2{,}4$$ lần), liệu diện tích kính $$S_{\text{xq}}$$ có tăng đúng $$2{,}4$$ lần giống như thể tích $$V$$ không? Hãy thử tính và giải thích nguyên nhân hình học đằng sau sự khác biệt này.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính thể tích của một kim tự tháp mô hình hình chóp tứ giác đều có cạnh đáy $$10\text{ cm}$$ và chiều cao $$9\text{ cm}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$V = \dfrac{1}{3} \cdot 10^2 \cdot 9 = 300\text{ cm}^3$$.

</details>

**Bài tập 2 (Thông hiểu).** Một hộp quà hình chóp tứ giác đều có cạnh đáy $$8\text{ cm}$$ và trung đoạn $$10\text{ cm}$$. Tính diện tích giấy màu tối thiểu cần dùng để bọc kín toàn bộ các mặt ngoài của hộp quà.

<details markdown="1">
<summary>Đáp án</summary>

$$S_{\text{xq}} = 2 \cdot 8 \cdot 10 = 160\text{ cm}^2$$.
$$S_{\text{đáy}} = 8^2 = 64\text{ cm}^2$$.
$$S_{\text{tp}} = 160 + 64 = 224\text{ cm}^2$$.

</details>

**Bài tập 3 (Vận dụng).** Một hình chóp tứ giác đều có diện tích xung quanh là $$180\text{ cm}^2$$ và trung đoạn bằng $$9\text{ cm}$$. Tính độ dài cạnh đáy.

<details markdown="1">
<summary>Đáp án</summary>

Từ $$S_{\text{xq}} = 2a \cdot d \implies 180 = 2a \cdot 9 = 18a \implies a = 10\text{ cm}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Cấu tạo:** Đáy là hình vuông cạnh $$a$$; $$4$$ mặt bên là $$4$$ tam giác cân bằng nhau chung đỉnh; tổng cộng $$5$$ mặt, $$8$$ cạnh, $$5$$ đỉnh.
- **Diện tích xung quanh và toàn phần:** $$S_{\text{xq}} = p \cdot d = 2ad$$ và $$S_{\text{tp}} = 2ad + a^2$$.
- **Thể tích:** $$V = \dfrac{1}{3} a^2 h$$.
- **Liên hệ Pythagore:** $$d^2 = h^2 + \left(\dfrac{a}{2}\right)^2$$ và $$l^2 = d^2 + \left(\dfrac{a}{2}\right)^2$$.
</div>
