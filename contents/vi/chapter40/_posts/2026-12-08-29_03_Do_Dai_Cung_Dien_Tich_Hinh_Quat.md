---
layout: post
title: "Độ dài cung tròn và diện tích hình quạt tròn"
chapter: '40'
order: 3
lang: vi
categories:
- chapter40
lesson_type: required
excerpt: "Công thức tính chu vi, diện tích hình tròn, độ dài cung tròn n độ, diện tích hình quạt tròn và hình vành khuyên."
---

Cả một vòng tròn $$360^\circ$$ có chu vi $$C = 2\pi R$$ và diện tích $$S = \pi R^2$$. Nếu ta chỉ cắt một miếng bánh pizza mở góc $$n^\circ$$, thì chiều dài phần vỏ cong và diện tích miếng bánh đó cũng chỉ bằng đúng tỉ lệ $$\dfrac{n}{360}$$ của cả chiếc bánh! Tương tự, khi khoét bỏ một hình tròn nhỏ đồng tâm ở giữa, phần còn lại tạo nên **hình vành khuyên** — hình dáng quen thuộc của chiếc đĩa CD hay vòng đệm cơ khí.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính **độ dài cung tròn $$n^\circ$$** trên đường tròn bán kính $$R$$ bằng công thức $$l = \dfrac{\pi R n}{180}$$;
- tính **diện tích hình quạt tròn** bán kính $$R$$, cung $$n^\circ$$ bằng công thức $$S_q = \dfrac{\pi R^2 n}{360} = \dfrac{l R}{2}$$;
- tính diện tích **hình vành khuyên** tạo bởi hai đường tròn đồng tâm và vận dụng vào các bài toán thực tế.

</div>

## Bài toán mở đầu

Cần gạt nước kính chắn gió phía trước của một chiếc ô tô quay quanh một trục cố định, quét một góc $$120^\circ$$. Lưỡi gạt cao su nằm ở phần đầu của cần gạt: điểm đầu cách trục quay $$R_1 = 50\text{ cm}$$, còn điểm cuối cách trục quay $$R_2 = 15\text{ cm}$$.

**Câu hỏi:**
1. Đầu mút ngoài cùng của cần gạt (cách trục $$50\text{ cm}$$) vạch ra một cung tròn dài bao nhiêu centimét sau một lần gạt?
2. Diện tích phần kính chắn gió được lưỡi gạt làm sạch là bao nhiêu?

## Trực giác và Khám phá

Mọi công thức trong bài học hôm nay đều xuất phát từ một ý tưởng duy nhất: **quy tắc tam suất (tỉ lệ thuận theo góc ở tâm)**.

1. **Từ chu vi đến độ dài cung tròn:**
   Cả đường tròn ứng với góc $$360^\circ$$ có độ dài (chu vi) là $$C = 2\pi R$$.
   Do đó cung $$1^\circ$$ dài $$\dfrac{2\pi R}{360} = \dfrac{\pi R}{180}$$.
   Vậy cung $$n^\circ$$ có độ dài gấp $$n$$ lần lên:

   $$l = \dfrac{\pi R n}{180}.$$

2. **Từ diện tích hình tròn đến diện tích hình quạt tròn:**
   Cả hình tròn ứng với góc $$360^\circ$$ có diện tích $$S = \pi R^2$$.
   Do đó hình quạt góc $$n^\circ$$ chiếm đúng phần $$\dfrac{n}{360}$$ diện tích hình tròn:

   $$S_q = \dfrac{\pi R^2 n}{360}.$$

   Thú vị hơn, nếu tách biểu thức này thành $$\left(\dfrac{\pi R n}{180}\right) \cdot \dfrac{R}{2}$$, ta nhận ra ngay $$\dfrac{\pi R n}{180}$$ chính là $$l$$, nên:

   $$S_q = \dfrac{l \cdot R}{2}.$$

   Công thức $$\dfrac{l \cdot R}{2}$$ trông giống hệt công thức diện tích tam giác $$\dfrac{\text{đáy} \times \text{cao}}{2}$$! Nếu cắt hình quạt thành hàng nghìn lát cực mảnh rồi xếp xen kẽ, nó thực sự biến thành một hình gần giống tam giác có đáy bằng $$l$$ và chiều cao bằng $$R$$.

<div class="content-box insight-box textbook-block" markdown="1">
**Khi nào dùng $$S_q = \dfrac{\pi R^2 n}{360}$$ và khi nào dùng $$S_q = \dfrac{l R}{2}$$?**
- Biết **bán kính $$R$$ và số đo góc $$n^\circ$$** $$\implies$$ dùng $$S_q = \dfrac{\pi R^2 n}{360}$$.
- Biết **bán kính $$R$$ và độ dài cung $$l$$** (không cần tìm $$n^\circ$$) $$\implies$$ dùng ngay $$S_q = \dfrac{l R}{2}$$ để tính nhanh hơn hẳn!
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Độ dài cung tròn và diện tích hình quạt tròn).** Trên đường tròn bán kính $$R$$, xét cung tròn có số đo $$n^\circ$$ ($$0 < n \le 360$$):
- **Độ dài cung tròn:**

  $$l = \dfrac{\pi R n}{180}.$$

- **Diện tích hình quạt tròn** (phần hình tròn giới hạn bởi một cung $$n^\circ$$ và hai bán kính đi qua hai mút của cung đó):

  $$S_q = \dfrac{\pi R^2 n}{360} = \dfrac{l \cdot R}{2}.$$

</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hình vành khuyên).** **Hình vành khuyên** là phần mặt phẳng nằm giữa hai đường tròn đồng tâm có bán kính $$R$$ và $$r$$ (với $$R > r$$).

Diện tích hình vành khuyên bằng hiệu diện tích hình tròn lớn và hình tròn nhỏ:

$$S_{\text{vành khuyên}} = \pi R^2 - \pi r^2 = \pi (R^2 - r^2).$$

</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter40/29_03_quat_va_vanh_khuyen.svg' | relative_url }}" alt="Hình quạt tròn và hình vành khuyên" style="max-width:430px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi thường gặp cần tránh:**
1. **Nhầm mẫu số $$180$$ và $$360$$:** Công thức độ dài cung $$l = \dfrac{\pi R n}{180}$$ có mẫu là **$$180$$** (vì đã rút gọn $$2$$ với $$360$$); còn công thức diện tích hình quạt $$S_q = \dfrac{\pi R^2 n}{360}$$ có mẫu là **$$360$$** (và $$R$$ bình phương!).
2. **Dùng nhầm đường kính thay cho bán kính:** Đề bài thường cho *đường kính* $$d$$ (ví dụ $$d = 1{,}2\text{ m}$$), cần chia đôi lấy $$R = \dfrac{d}{2}$$ trước khi thay vào công thức.
3. **Tính sai $$(R - r)^2$$ thay vì $$(R^2 - r^2)$$:** Diện tích hình vành khuyên là $$\pi(R^2 - r^2) = \pi(R - r)(R + r)$$, tuyệt đối **không phải** $$\pi(R - r)^2$$!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính trực tiếp theo bán kính và góc).** Một chiếc quạt giấy xòe ra thành hình quạt tròn bán kính $$R = 20\text{ cm}$$, góc ở tâm $$n = 120^\circ$$. Tính độ dài viền cong và diện tích mặt quạt (lấy $$\pi \approx 3{,}14$$, làm tròn đến chữ số thập phân thứ hai).

**Lời giải.**
- Độ dài viền cong của quạt:

$$l = \dfrac{\pi \cdot 20 \cdot 120}{180} = \dfrac{40\pi}{3} \approx \dfrac{40 \cdot 3{,}14}{3} \approx 41{,}87\text{ cm}.$$

- Diện tích mặt quạt:

$$S_q = \dfrac{\pi \cdot 20^2 \cdot 120}{360} = \dfrac{400\pi}{3} \approx \dfrac{400 \cdot 3{,}14}{3} \approx 418{,}67\text{ cm}^2.$$

*(Kiểm tra lại bằng công thức $$S_q = \dfrac{l R}{2}$$: $$\dfrac{40\pi}{3} \cdot \dfrac{20}{2} = \dfrac{400\pi}{3}$$, khớp hoàn toàn!)*
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính ngược bán kính khi biết độ dài cung và góc).** Một cung tròn có độ dài $$l = 6\pi\text{ cm}$$ và số đo cung là $$n = 72^\circ$$. Tính bán kính $$R$$ của đường tròn và diện tích hình quạt tròn tương ứng (theo $$\pi$$).

**Lời giải.**
- Từ công thức $$l = \dfrac{\pi R n}{180}$$, suy ra:

$$R = \dfrac{180 \cdot l}{\pi \cdot n} = \dfrac{180 \cdot 6\pi}{\pi \cdot 72} = \dfrac{1080}{72} = 15\text{ cm}.$$

- Áp dụng công thức $$S_q = \dfrac{l \cdot R}{2}$$:

$$S_q = \dfrac{6\pi \cdot 15}{2} = 45\pi\text{ cm}^2.$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Diện tích hình vành khuyên).** Một sân khấu ngoài trời có phần sàn tròn bán kính $$r = 6\text{ m}$$ ở trung tâm, bao quanh bởi một lối đi hình vành khuyên có bán kính ngoài $$R = 10\text{ m}$$. Tính diện tích lối đi đó (lấy $$\pi \approx 3{,}14$$).

**Lời giải.** Diện tích phần lối đi hình vành khuyên là:

$$S_{\text{vành khuyên}} = \pi (R^2 - r^2) = \pi (10^2 - 6^2) = \pi (100 - 36) = 64\pi \approx 64 \cdot 3{,}14 = 200{,}96\text{ m}^2.$$

</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Giải quyết Bài toán mở đầu — Cần gạt nước ô tô).** Cần gạt nước quay một góc $$120^\circ$$, phần lưỡi cao su quét từ bán kính trong $$R_2 = 15\text{ cm}$$ đến bán kính ngoài $$R_1 = 50\text{ cm}$$. Tính độ dài cung do đầu mút ngoài cùng vạch ra và diện tích phần kính được làm sạch (lấy $$\pi \approx 3{,}14$$).

**Lời giải.**
- Độ dài cung của đầu mút ngoài cùng ($$R_1 = 50\text{ cm}$$, $$n = 120^\circ$$):

$$l = \dfrac{\pi \cdot 50 \cdot 120}{180} = \dfrac{100\pi}{3} \approx 104{,}67\text{ cm}.$$

- Phần kính được làm sạch là một phần của hình vành khuyên ứng với góc $$120^\circ$$ (tức $$\dfrac{120}{360} = \dfrac{1}{3}$$ hình vành khuyên):

$$S = \dfrac{120}{360} \cdot \pi (R_1^2 - R_2^2) = \dfrac{1}{3} \cdot \pi (50^2 - 15^2) = \dfrac{2275\pi}{3} \approx \dfrac{2275 \cdot 3{,}14}{3} \approx 2381{,}17\text{ cm}^2.$$

</div>

## Ứng dụng

Công thức độ dài cung, diện tích hình quạt và hình vành khuyên xuất hiện trong nhiều bài toán thực tiễn:

- **Nông nghiệp (Hệ thống tưới xoay):** Vòi phun nước tự động quay góc $$90^\circ$$ hay $$180^\circ$$ với tầm phun $$R$$ tạo thành vùng tưới hình quạt tròn $$S_q$$, giúp tính chính xác lượng nước tưới trên mỗi mét vuông đất.
- **Thể thao và Kĩ thuật:** Đường chạy điền kinh gồm hai đoạn thẳng song song và hai bán nguyệt ($$180^\circ$$); các vận động viên ở làn ngoài chạy trên bán kính lớn hơn $$R + k \cdot d$$ nên điểm xuất phát phải được xếp so le về phía trước một đoạn đúng bằng độ dài cung chênh lệch để quãng đường chạy công bằng.
- **Vật lí và Đo đạc thiên văn:** Nhà bác học Eratosthenes từ hơn $$2\,200$$ năm trước đã ước lượng rất chính xác chu vi Trái Đất bằng cách đo góc chênh lệch tia nắng mặt trời ($$n^\circ \approx 7{,}2^\circ$$) giữa hai thành phố và biết độ dài cung $$l$$ trên mặt đất giữa chúng!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa hình quạt tròn và hình vành khuyên]({{ site.baseurl }}/public/images/chapter40/ex_29_03_sector_annulus.svg)

**Bài 1.** Tính độ dài cung tròn và diện tích hình quạt tròn có bán kính $$R = 9\text{ cm}$$, số đo cung $$n = 80^\circ$$ (viết kết quả theo $$\pi$$).

<details markdown="1">
<summary>Đáp án</summary>

- $$l = \dfrac{\pi \cdot 9 \cdot 80}{180} = 4\pi\text{ cm}$$.
- $$S_q = \dfrac{\pi \cdot 9^2 \cdot 80}{360} = 18\pi\text{ cm}^2$$ (hoặc $$\dfrac{4\pi \cdot 9}{2} = 18\pi\text{ cm}^2$$).

</details>

**Bài 2.** Một hình vành khuyên tạo bởi hai đường tròn đồng tâm có bán kính $$R = 7\text{ cm}$$ và $$r = 3\text{ cm}$$. Tính diện tích hình vành khuyên đó (theo $$\pi$$).

<details markdown="1">
<summary>Đáp án</summary>

$$S = \pi(7^2 - 3^2) = \pi(49 - 9) = 40\pi\text{ cm}^2$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa bài toán ngược tìm độ dài cung và góc ở tâm từ diện tích hình quạt]({{ site.baseurl }}/public/images/chapter40/ex_29_03_sector_reverse.svg)

**Bài 3.** Một hình quạt tròn có diện tích $$S_q = 24\pi\text{ cm}^2$$ và bán kính $$R = 8\text{ cm}$$.
a) Tính độ dài cung tròn $$l$$ của hình quạt đó (theo $$\pi$$).
b) Tính số đo góc ở tâm $$n^\circ$$ của hình quạt đó.

<details markdown="1">
<summary>Đáp án</summary>

a) Từ $$S_q = \dfrac{l R}{2} \implies l = \dfrac{2 S_q}{R} = \dfrac{2 \cdot 24\pi}{8} = 6\pi\text{ cm}$$.
b) Từ $$l = \dfrac{\pi R n}{180} \implies n = \dfrac{180 \cdot 6\pi}{\pi \cdot 8} = 135^\circ$$.

</details>

**Bài 4.** Nếu bán kính $$R$$ của một hình quạt tròn tăng gấp đôi và số đo góc $$n^\circ$$ giữ nguyên, thì độ dài cung $$l$$ và diện tích hình quạt $$S_q$$ thay đổi như thế nào?

<details markdown="1">
<summary>Đáp án</summary>

- Khi $$R$$ tăng gấp $$2$$ ($$R' = 2R$$): $$l' = \dfrac{\pi (2R) n}{180} = 2l \implies$$ độ dài cung tăng gấp **$$2$$ lần**.
- $$S_q' = \dfrac{\pi (2R)^2 n}{360} = 4 S_q \implies$$ diện tích hình quạt tăng gấp **$$4$$ lần**.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Một hình vành khuyên nằm giữa hai đường tròn đồng tâm $$(O; R)$$ và $$(O; r)$$ ($$R > r$$). Trên đường tròn lớn $$(O; R)$$ vẽ dây $$AB$$ tiếp xúc với đường tròn nhỏ $$(O; r)$$ (tức khoảng cách từ $$O$$ đến $$AB$$ bằng $$r$$). Biết $$AB = 12\text{ cm}$$, chứng minh rằng diện tích hình vành khuyên có thể tính được chỉ dựa vào $$AB$$ mà không cần biết riêng $$R$$ và $$r$$, rồi tính diện tích đó theo $$\pi$$.

<details markdown="1">
<summary>Đáp án</summary>

Gọi $$H$$ là tiếp điểm của $$AB$$ với $$(O; r)$$, khi đó $$OH \perp AB$$ tại $$H$$, $$OH = r$$ và $$HA = \dfrac{AB}{2} = 6\text{ cm}$$.
Trong $$\triangle OHA$$ vuông tại $$H$$, theo định lí Pythagore:

$$R^2 - r^2 = OA^2 - OH^2 = HA^2 = \left(\dfrac{AB}{2}\right)^2 = 6^2 = 36.$$

Do đó diện tích hình vành khuyên là:

$$S_{\text{vành khuyên}} = \pi (R^2 - r^2) = \pi \cdot \left(\dfrac{AB}{2}\right)^2 = 36\pi\text{ cm}^2.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 6.** Hai bạn An và Bình cùng thiết kế một mảnh vườn hình quạt tròn có chu vi hàng rào cố định (tổng $$2$$ bán kính cộng cung tròn: $$2R + l = 20\text{ m}$$). An chọn $$R = 5\text{ m}, l = 10\text{ m}$$; Bình chọn $$R = 4\text{ m}, l = 12\text{ m}$$.
a) Tính diện tích mảnh vườn của mỗi bạn.
b) Tại sao cùng một chiều dài hàng rào $$20\text{ m}$$ mà hai bạn lại thu được diện tích khác nhau?

<details markdown="1">
<summary>Đáp án</summary>

a)
- Mảnh vườn của An: $$S_A = \dfrac{l R}{2} = \dfrac{10 \cdot 5}{2} = 25\text{ m}^2$$.
- Mảnh vườn của Bình: $$S_B = \dfrac{12 \cdot 4}{2} = 24\text{ m}^2$$.

b) Vì $$S_q = \dfrac{l R}{2} = \dfrac{(20 - 2R)R}{2} = R(10 - R) = 25 - (R - 5)^2 \le 25$$. Diện tích phụ thuộc vào tích $$l \cdot R$$ và đạt giá trị lớn nhất $$25\text{ m}^2$$ đúng lúc $$R = 5\text{ m}, l = 10\text{ m}$$ (khi góc ở tâm bằng $$2$$ radian $$\approx 114{,}6^\circ$$).

</details>

### Bậc 5: Khám phá mở rộng

**Bài 7 (Câu hỏi mở).** Eratosthenes đã đo chu vi Trái Đất bằng cách nhận thấy vào ngày Hạ chí, tại Syene (Ai Cập) ánh nắng chiếu thẳng đứng xuống đáy giếng ($$0^\circ$$), còn tại Alexandria cách đó khoảng $$800\text{ km}$$ về phía bắc, bóng cọc nghiêng một góc $$7{,}2^\circ$$ so với phương thẳng đứng. Dựa vào công thức độ dài cung tròn, em hãy thử tính xem chu vi Trái Đất theo số liệu của Eratosthenes là bao nhiêu kilômét!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính độ dài cung $$60^\circ$$ của đường tròn bán kính $$R = 6\text{ cm}$$ (theo $$\pi$$).

<details markdown="1">
<summary>Đáp án</summary>

$$l = \dfrac{\pi \cdot 6 \cdot 60}{180} = 2\pi\text{ cm}$$.

</details>

**Bài tập 2 (Thông hiểu).** Một miếng bánh pizza bán kính $$15\text{ cm}$$ được chia làm $$8$$ phần bằng nhau. Tính diện tích của một miếng bánh đó (theo $$\pi$$).

<details markdown="1">
<summary>Đáp án</summary>

Mỗi miếng ứng với góc $$n = \dfrac{360^\circ}{8} = 45^\circ$$ (hoặc lấy $$\dfrac{1}{8}$$ diện tích hình tròn):
$$S_q = \dfrac{1}{8} \pi \cdot 15^2 = \dfrac{225\pi}{8} = 28{,}125\pi\text{ cm}^2$$.

</details>

**Bài tập 3 (Vận dụng).** Một cái giếng hình tròn có đường kính miệng giếng $$1{,}2\text{ m}$$, xung quanh xây thành giếng rộng $$0{,}2\text{ m}$$. Tính diện tích mặt trên của thành giếng (hình vành khuyên, làm tròn đến hàng phần trăm với $$\pi \approx 3{,}14$$).

<details markdown="1">
<summary>Đáp án</summary>

Bán kính trong: $$r = \dfrac{1{,}2}{2} = 0{,}6\text{ m}$$.
Bán kính ngoài: $$R = 0{,}6 + 0{,}2 = 0{,}8\text{ m}$$.
Diện tích thành giếng: $$S = \pi(0{,}8^2 - 0{,}6^2) = \pi(0{,}64 - 0{,}36) = 0{,}28\pi \approx 0{,}88\text{ m}^2$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Độ dài cung $$n^\circ$$:** $$l = \dfrac{\pi R n}{180}$$.
- **Diện tích hình quạt tròn $$n^\circ$$:** $$S_q = \dfrac{\pi R^2 n}{360} = \dfrac{l \cdot R}{2}$$.
- **Diện tích hình vành khuyên:** $$S_{\text{vành khuyên}} = \pi (R^2 - r^2)$$ (với $$R > r$$).
</div>
