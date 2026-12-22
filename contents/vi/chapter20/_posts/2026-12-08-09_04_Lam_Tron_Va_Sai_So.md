---
layout: post
title: "Làm tròn và ước lượng theo độ chính xác"
chapter: '20'
order: 4
lang: vi
categories:
- chapter20
lesson_type: required
excerpt: "Cách làm tròn số thực đến một độ chính xác d cho trước (như d = 0,05 hay d = 500) và đánh giá sai số."
---

Khi tính $$\sqrt{2} = 1{,}4142135\ldots$$ hay $$\pi = 3{,}1415926\ldots$$, ta không thể viết vô hạn chữ số mà buộc phải làm tròn. Ở lớp 6, ta quen làm tròn theo **tên hàng** (hàng phần mười, hàng trăm). Lên lớp 7, kĩ thuật **làm tròn với độ chính xác $$d$$** giúp ta kiểm soát trực tiếp sai số không vượt quá một ngưỡng $$d$$ định trước, đồng thời hỗ trợ ước lượng nhanh kết quả phép tính.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- hiểu ý nghĩa của **sai số tuyệt đối** và phát biểu được quy tắc làm tròn theo **độ chính xác $$d$$**;
- xác định đúng **hàng quy tròn** tương ứng với một độ chính xác $$d$$ cho trước (cả số thập phân nhỏ và số nguyên lớn);
- làm tròn số thập phân hữu hạn, vô hạn tuần hoàn và số vô tỉ theo độ chính xác $$d$$;
- biết cách ước lượng kết quả phép tính bằng cách làm tròn các số hạng, thừa số để kiểm tra nhanh tính hợp lí.

</div>

## Bài toán mở đầu

Trong phòng thí nghiệm Vật lí, cô giáo yêu cầu học sinh đo chu vi một chiếc nắp hộp hình tròn có đường kính $$10\text{ cm}$$ ($$C = 10\pi \approx 31{,}415926\ldots\text{ cm}$$) nhưng dặn thêm: *"Thước đo của nhóm chỉ có sai số cho phép tối đa là $$0{,}05\text{ cm}$$. Hãy ghi kết quả làm tròn sao cho độ lệch so với giá trị đúng không vượt quá $$0{,}05\text{ cm}$$."*

Một bạn phân vân: nên làm tròn đến $$31\text{ cm}$$, $$31{,}4\text{ cm}$$ hay $$31{,}42\text{ cm}$$? Nếu làm tròn thành $$31\text{ cm}$$ thì gọn quá, còn $$31{,}42\text{ cm}$$ lại có vẻ thừa độ chính xác mà thước đo không phân biệt nổi.

**Câu hỏi:** Từ ngưỡng sai số cho phép $$d = 0{,}05$$, làm sao xác định ngay hàng quy tròn vừa đủ chính xác mà không dư thừa chữ số?

## Trực giác và Khám phá

Hãy đặt các vạch chia cách đều nhau một khoảng $$h$$ lên trục số. Chẳng hạn, khi làm tròn đến **hàng đơn vị** ($$h = 1$$), trên trục số có các vạch $$0, 1, 2, 3, \ldots$$

Mỗi số thực $$a$$ bất kì rơi vào giữa hai vạch liên tiếp sẽ được kéo về vạch **gần nhất**. Ranh giới chia đôi nằm đúng tại điểm chính giữa (ví dụ $$2{,}5$$ là ranh giới giữa $$2$$ và $$3$$). Vì vậy, khoảng cách từ một số thực bất kì đến vạch gần nhất **không bao giờ vượt quá nửa khoảng cách giữa hai vạch**, tức là $$\dfrac{h}{2} = \dfrac{1}{2} = 0{,}5$$.

Tương tự:
- Làm tròn đến **hàng phần mười** ($$h = 0{,}1$$) $$\implies$$ sai số tối đa là $$\dfrac{0{,}1}{2} = 0{,}05$$.
- Làm tròn đến **hàng phần trăm** ($$h = 0{,}01$$) $$\implies$$ sai số tối đa là $$\dfrac{0{,}01}{2} = 0{,}005$$.
- Làm tròn đến **hàng nghìn** ($$h = 1000$$) $$\implies$$ sai số tối đa là $$\dfrac{1000}{2} = 500$$.

Từ đó nảy ra một mẹo ngược cực kì trực giác: muốn sai số không vượt quá $$d$$ (khi $$d$$ có dạng $$5 \cdot 10^k$$ như $$0{,}05$$ hay $$500$$), ta chỉ việc nhân đôi $$d$$ lên ($$h = 2d$$) là ra ngay đơn vị của hàng cần làm tròn!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Sai số tuyệt đối và độ chính xác).** Khi làm tròn số đúng $$a$$ thành số gần đúng $$\tilde{a}$$, đại lượng $$\lvert a - \tilde{a} \rvert$$ gọi là **sai số tuyệt đối** của số gần đúng $$\tilde{a}$$.

Ta nói $$\tilde{a}$$ là kết quả làm tròn của $$a$$ với **độ chính xác $$d$$** (hay chính xác đến $$d$$) nếu sai số tuyệt đối không vượt quá $$d$$:
$$\lvert a - \tilde{a} \rvert \le d.$$
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Làm tròn số thực với độ chính xác $$d$$).** Để làm tròn một số thực với độ chính xác $$d$$ cho trước:
- **Bước 1:** Tìm hàng của chữ số khác $$0$$ đầu tiên bên trái của $$d$$ (hoặc tính $$2d$$).
- **Bước 2:** Làm tròn số đã cho **đến hàng nằm ngay bên trái** hàng vừa tìm được (chính là hàng ứng với $$2d$$).
</div>

Bảng quy đổi nhanh giữa độ chính xác $$d$$ và hàng quy tròn:

| Độ chính xác $$d$$ | $$2d$$ | Hàng quy tròn |
| :--- | :--- | :--- |
| $$d = 500$$ | $$1000$$ | Hàng nghìn |
| $$d = 50$$ | $$100$$ | Hàng trăm |
| $$d = 5$$ | $$10$$ | Hàng chục |
| $$d = 0{,}5$$ | $$1$$ | Hàng đơn vị |
| $$d = 0{,}05$$ | $$0{,}1$$ | Hàng phần mười |
| $$d = 0{,}005$$ | $$0{,}01$$ | Hàng phần trăm |

<div class="textbook-statement" markdown="1">
**Tính chất 1 (Ước lượng kết quả phép tính).** Trước khi thực hiện phép tính phức tạp hoặc để kiểm tra nhanh kết quả máy tính, ta có thể **làm tròn từng số hạng hoặc thừa số** đến hàng cao nhất (hoặc hàng thuận tiện) rồi tính nhẩm kết quả gần đúng.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Cảnh báo lỗi sai thường gặp.**
1. **Nhầm $$d = 0{,}05$$ với hàng phần trăm:** Nhiều bạn thấy $$0{,}05$$ có $$2$$ chữ số thập phân nên vội làm tròn đến hàng phần trăm! Thực ra chữ số $$5$$ ở hàng phần trăm, nên hàng bên trái nó là **hàng phần mười** ($$2 \cdot 0{,}05 = 0{,}1$$).
2. **Xoá mất chữ số $$0$$ ở cuối phần thập phân khi làm tròn:** Khi làm tròn $$3{,}996$$ với độ chính xác $$d = 0{,}005$$ (hàng phần trăm), ta được $$4{,}00$$. Việc giữ lại `.00` cho người đọc biết kết quả đã được kiểm soát đến hàng phần trăm.
3. **Làm tròn số âm:** Khi làm tròn số âm, ta làm tròn phần giá trị dương rồi đặt dấu $$-$$ phía trước (ví dụ $$-12{,}486$$ làm tròn đến hàng phần mười là $$-12{,}5$$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Làm tròn số vô tỉ và số thập phân âm).**
a) Làm tròn $$\sqrt{3} = 1{,}73205\ldots$$ với độ chính xác $$d = 0{,}05$$ và $$d = 0{,}005$$.
b) Làm tròn $$-12{,}486$$ với độ chính xác $$d = 0{,}05$$.

**Lời giải.**
a)
- Với $$d = 0{,}05$$ ($$2d = 0{,}1$$): làm tròn đến **hàng phần mười**. Chữ số hàng phần trăm là $$3 < 5 \implies \sqrt{3} \approx 1{,}7$$.
- Với $$d = 0{,}005$$ ($$2d = 0{,}01$$): làm tròn đến **hàng phần trăm**. Chữ số hàng phần nghìn là $$2 < 5 \implies \sqrt{3} \approx 1{,}73$$.

b) Với $$d = 0{,}05$$, làm tròn $$-12{,}486$$ đến **hàng phần mười**. Chữ số hàng phần trăm là $$8 \ge 5$$ nên tăng chữ số hàng phần mười từ $$4$$ lên $$5$$:
$$-12{,}486 \approx -12{,}5.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Làm tròn số nguyên lớn).** Doanh thu một cửa hàng trong tháng đạt $$48\,762\,500$$ đồng. Hãy làm tròn số tiền này:
a) với độ chính xác $$d = 5000$$; $$\qquad$$ b) với độ chính xác $$d = 50\,000$$.

**Lời giải.**
a) $$d = 5000 \implies 2d = 10\,000$$: làm tròn đến **hàng chục nghìn**.
   Chữ số hàng chục nghìn là $$6$$, chữ số ngay bên phải (hàng nghìn) là $$2 < 5$$, nên giữ nguyên hàng chục nghìn và thay các chữ số sau bằng $$0$$:
   $$48\,762\,500 \approx 48\,760\,000\text{ đồng}.$$
b) $$d = 50\,000 \implies 2d = 100\,000$$: làm tròn đến **hàng trăm nghìn**.
   Chữ số hàng trăm nghìn là $$7$$, chữ số hàng chục nghìn là $$6 \ge 5$$, nên tăng $$7$$ lên $$8$$:
   $$48\,762\,500 \approx 48\,800\,000\text{ đồng}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Ước lượng kết quả phép tính).** Hãy ước lượng kết quả các phép tính sau rồi so sánh với giá trị chính xác:
a) $$49{,}2 \cdot 19{,}8$$; $$\qquad$$ b) $$\dfrac{151{,}4}{29{,}6}$$.

**Lời giải.**
a) Làm tròn các thừa số đến hàng chục: $$49{,}2 \approx 50$$ và $$19{,}8 \approx 20$$.
   Ước lượng: $$50 \cdot 20 = 1000$$. (Giá trị chính xác là $$974{,}16$$, rất gần $$1000$$ — giúp phát hiện ngay nếu lỡ bấm máy tính nhầm dấu phẩy thành $$97{,}416$$ hay $$9741{,}6$$).
b) Làm tròn tử và mẫu đến hàng chục: $$151{,}4 \approx 150$$ và $$29{,}6 \approx 30$$.
   Ước lượng: $$\dfrac{150}{30} = 5$$. (Giá trị chính xác khoảng $$5{,}115$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tính chu vi, diện tích và kiểm tra sai số thực tế).** Một đĩa tròn có bán kính $$R = 3{,}5\text{ cm}$$. Lấy $$\pi \approx 3{,}1415926\ldots$$, hãy tính chu vi $$C = 2\pi R$$ và diện tích $$S = \pi R^2$$, rồi làm tròn cả hai kết quả với độ chính xác $$d = 0{,}05$$.

**Lời giải.**
- Chu vi: $$C = 2 \cdot 3{,}5 \cdot \pi = 7\pi \approx 21{,}9911\ldots\text{ cm}$$.
  Độ chính xác $$d = 0{,}05$$ ứng với làm tròn đến **hàng phần mười**. Chữ số hàng phần trăm là $$9 \ge 5$$ nên tăng hàng phần mười từ $$9$$ lên $$10$$ (nhớ $$1$$ sang hàng đơn vị):
  $$C \approx 22{,}0\text{ cm}.$$
  Sai số thực tế: $$\lvert 21{,}9911\ldots - 22{,}0 \rvert \approx 0{,}0089 < 0{,}05$$.
- Diện tích: $$S = 3{,}5^2 \cdot \pi = 12{,}25\pi \approx 38{,}4845\ldots\text{ cm}^2$$.
  Làm tròn đến **hàng phần mười**: chữ số hàng phần trăm là $$8 \ge 5$$, nên:
  $$S \approx 38{,}5\text{ cm}^2.$$
  Sai số thực tế: $$\lvert 38{,}4845\ldots - 38{,}5 \rvert \approx 0{,}0155 < 0{,}05$$.
</div>

## Ứng dụng

- **Dân số và kinh tế vĩ mô:** Dân số một quốc gia hay ngân sách nhà nước thay đổi từng giờ nên không thể (và không cần thiết) ghi chính xác đến từng đơn vị; báo cáo thường làm tròn với độ chính xác $$d = 500$$ (đến hàng nghìn) hoặc $$d = 500\,000$$ (đến hàng triệu).
- **Thiết bị đo lường khoa học:** Nhiệt kế điện tử ghi sai số cho phép $$\pm 0{,}05^\circ\text{C}$$ sẽ hiển thị nhiệt độ làm tròn đến hàng phần mười (ví dụ $$36{,}8^\circ\text{C}$$), vì chữ số ở hàng phần trăm không còn đáng tin cậy.
- **Thương mại điện tử và thanh toán:** Khi tính tiền sau giảm giá phần trăm hoặc quy đổi ngoại tệ, giá trị thường được làm tròn với độ chính xác $$d = 0{,}005$$ (đến $$2$$ chữ số thập phân với USD) hoặc $$d = 500$$ (đến hàng nghìn đồng với VND).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa làm tròn số thực theo độ chính xác d]({{ site.baseurl }}/public/images/chapter20/ex_09_04_rounding_d.svg)

**Bài 1.** Làm tròn các số sau với độ chính xác cho trước:
a) $$3{,}4628$$ với $$d = 0{,}005$$;
b) $$\sqrt{5} \approx 2{,}23606\ldots$$ với $$d = 0{,}05$$;
c) $$7\,849\,200$$ với $$d = 5000$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$d = 0{,}005 \to$$ hàng phần trăm: $$3{,}46$$.
b) $$d = 0{,}05 \to$$ hàng phần mười: $$2{,}2$$.
c) $$d = 5000 \to$$ hàng chục nghìn: $$7\,850\,000$$.

</details>

**Bài 2.** Ước lượng kết quả của phép tính $$A = \dfrac{41{,}3 \cdot 9{,}85}{19{,}6}$$ bằng cách làm tròn các số đến hàng đơn vị (hoặc hàng chục) trước khi tính.

<details markdown="1">
<summary>Đáp án</summary>

Làm tròn: $$41{,}3 \approx 40$$; $$9{,}85 \approx 10$$; $$19{,}6 \approx 20$$.
Ước lượng: $$A \approx \dfrac{40 \cdot 10}{20} = 20$$. (Giá trị chính xác xấp xỉ $$20{,}76$$).

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Một cây cầu có chiều dài được báo cáo là $$1250\text{ m}$$ sau khi làm tròn với độ chính xác $$d = 5\text{ m}$$. Chiều dài thực tế $$L$$ của cây cầu có thể nằm trong khoảng nào?

<details markdown="1">
<summary>Đáp án</summary>

Vì sai số không vượt quá $$d = 5\text{ m}$$ nên $$\lvert L - 1250 \rvert \le 5$$, tức là $$1245\text{ m} \le L \le 1255\text{ m}$$ (chính xác hơn theo quy tắc làm tròn thông thường là $$1245\text{ m} \le L < 1255\text{ m}$$).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 4.** Hãy giải thích vì sao khi làm tròn một số thực dương bất kì đến hàng phần trăm ($$h = 0{,}01$$), sai số tuyệt đối không bao giờ vượt quá $$0{,}005$$.

<details markdown="1">
<summary>Đáp án</summary>

Trên trục số, hai số thập phân liên tiếp có hai chữ số phần thập phân (như $$3{,}14$$ và $$3{,}15$$) cách nhau đúng $$0{,}01$$. Điểm chính giữa của chúng là $$3{,}145$$, cách mỗi đầu mút đúng $$0{,}005$$. Mọi số nằm trong khoảng $$[3{,}14;\; 3{,}145)$$ được làm tròn xuống $$3{,}14$$ (sai số $$< 0{,}005$$), còn mọi số trong $$[3{,}145;\; 3{,}15]$$ được làm tròn lên $$3{,}15$$ (sai số $$\le 0{,}005$$). Vậy sai số luôn $$\le 0{,}005$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 5.** Một học sinh cần tính diện tích hình chữ nhật có chiều dài $$a = 12{,}46\text{ m}$$ và chiều rộng $$b = 4{,}48\text{ m}$$. Bạn ấy làm tròn trước mỗi cạnh đến hàng đơn vị ($$a \approx 12$$, $$b \approx 4$$) rồi mới nhân: $$12 \cdot 4 = 48\text{ m}^2$$. Hãy so sánh cách làm này với việc nhân trước rồi mới làm tròn đến hàng đơn vị. Vì sao có sự chênh lệch lớn như vậy?

<details markdown="1">
<summary>Đáp án</summary>

- Nhân chính xác trước: $$S = 12{,}46 \cdot 4{,}48 = 55{,}8208\text{ m}^2 \approx 56\text{ m}^2$$.
- Làm tròn sớm trước khi nhân ra $$48\text{ m}^2$$, lệch tới gần $$8\text{ m}^2$$!
Lí do: cả $$a$$ và $$b$$ đều bị làm tròn **giảm** xuống cùng một chiều ($$0{,}46$$ và $$0{,}48$$ gần bằng $$0{,}5$$), rồi khi nhân hai số đã bị giảm lại với nhau, sai số bị khuếch đại lên rất mạnh. Nguyên tắc quan trọng trong tính toán là: **chỉ làm tròn ở bước kết quả cuối cùng**, không làm tròn quá sớm ở các bước trung gian!

</details>

### Bậc 5: Khám phá mở rộng

**Bài 6.** Quy tắc "làm tròn đến hàng ứng với $$2d$$" hoạt động đẹp khi $$d$$ có dạng $$5 \cdot 10^k$$ (như $$0{,}05$$ hay $$500$$). Vậy nếu đề bài yêu cầu làm tròn một số thực với độ chính xác $$d = 0{,}03$$ (tức sai số không vượt quá $$0{,}03$$), ta phải làm tròn đến hàng phần mười ($$h = 0{,}1$$) hay hàng phần trăm ($$h = 0{,}01$$) để **chắc chắn** sai số không vượt quá $$0{,}03$$?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Làm tròn số $$\sqrt{2} = 1{,}414213\ldots$$ với độ chính xác $$d = 0{,}05$$.

<details markdown="1">
<summary>Đáp án</summary>

$$d = 0{,}05$$ ứng với làm tròn đến hàng phần mười $$\implies 1{,}4$$.

</details>

**Bài tập 2 (Thông hiểu).** Một chiếc cân điện tử báo khối lượng quả dưa hấu là $$2{,}746\text{ kg}$$. Hãy làm tròn kết quả này với độ chính xác $$d = 0{,}005\text{ kg}$$.

<details markdown="1">
<summary>Đáp án</summary>

Độ chính xác $$d = 0{,}005$$ ứng với hàng phần trăm. Chữ số phần nghìn là $$6 \ge 5 \implies 2{,}75\text{ kg}$$.

</details>

**Bài tập 3 (Vận dụng).** Chu vi đường tròn bán kính $$R = 5\text{ cm}$$ là $$C = 2\pi R = 10\pi$$. Lấy $$\pi = 3{,}1415926\ldots$$, hãy tính $$C$$ rồi làm tròn kết quả với độ chính xác $$d = 0{,}05\text{ cm}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$C = 10 \cdot 3{,}1415926\ldots = 31{,}415926\ldots\text{ cm}$$.
Làm tròn với độ chính xác $$d = 0{,}05$$ (hàng phần mười): $$C \approx 31{,}4\text{ cm}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Làm tròn với độ chính xác $$d$$** nghĩa là kết quả $$\tilde{a}$$ có sai số tuyệt đối $$\lvert a - \tilde{a} \rvert \le d$$.
- Quy đổi nhanh: $$d = 0{,}5 \to$$ hàng đơn vị; $$d = 0{,}05 \to$$ hàng phần mười; $$d = 0{,}005 \to$$ hàng phần trăm; $$d = 50 \to$$ hàng trăm; $$d = 500 \to$$ hàng nghìn.
- Trong chuỗi phép tính nhiều bước, luôn giữ độ chính xác cao ở các bước trung gian và **chỉ làm tròn ở bước cuối cùng**.
</div>
