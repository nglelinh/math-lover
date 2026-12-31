---
layout: post
title: "Định lí và chứng minh định lí"
chapter: '23'
order: 4
lang: vi
categories:
- chapter23
lesson_type: required
excerpt: "Cấu trúc giả thiết - kết luận của một định lí và cách viết bài chứng minh hình học chặt chẽ đầu tiên."
---

Đo hàng trăm cái bàn hay hàng nghìn góc bằng thước đo độ rồi thấy chúng bằng nhau chỉ là **quan sát thực nghiệm** — không thể đo hết vô hạn trường hợp, và dụng cụ đo luôn có sai số. Để khẳng định một tính chất luôn đúng mãi mãi với mọi hình vẽ, toán học dùng **định lí** và **chứng minh**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt rõ **tiên đề** (thừa nhận không chứng minh), **định nghĩa** và **định lí** (khẳng định được suy ra bằng lập luận logic);
- xác định và viết được **giả thiết (GT)** và **kết luận (KL)** của một định lí dưới dạng *"Nếu ... thì ..."*;
- trình bày một bài chứng minh hình học ngắn gọn, chặt chẽ theo từng bước nhân – quả có căn cứ rõ ràng.

</div>

## Bài toán mở đầu

Trong giờ thực hành, một học sinh vẽ $$5$$ tam giác khác nhau trên giấy, dùng thước đo độ đo ba góc của mỗi tam giác rồi cộng lại. Kết quả thu được lần lượt là $$179^\circ$$, $$180^\circ$$, $$181^\circ$$, $$180^\circ$$ và $$179{,}5^\circ$$. Bạn ấy thắc mắc: *"Liệu tổng ba góc của mọi tam giác có thực sự luôn bằng đúng $$180^\circ$$ không, hay có một tam giác khổng lồ nào đó mà tổng ba góc lại bằng $$182^\circ$$?"*

**Câu hỏi:** Tại sao dù đo thêm $$1\,000$$ tam giác nữa ta vẫn chưa thể kết luận chắc chắn, và làm thế nào toán học chứng minh được một khẳng định đúng cho *vô hạn* hình vẽ chỉ trong vài dòng lập luận?

## Trực giác và Khám phá

Hãy hình dung toàn bộ kiến thức hình học giống như một tòa nhà vững chắc:

- **Tiên đề** là phần *cơ sở*: những sự thật cơ bản nhất (như Tiên đề Euclid) mà ta thừa nhận là đúng không cần chứng minh, vì chúng quá hiển nhiên trong thế giới phẳng.
- **Định nghĩa** là *tên gọi và quy ước*: giúp mọi người hiểu thống nhất thế nào là "góc kề bù", "tia phân giác" hay "hai đường thẳng song song".
- **Định lí** là các *tầng lầu* được xây dựng từ cơ sở đó thông qua một dây chuyền suy luận giống như hiệu ứng domino: khi viên gạch **Giả thiết (GT)** được đặt xuống (những gì đề bài cho), từng bước suy luận hợp lý sẽ đẩy viên gạch tiếp theo, cho đến khi viên gạch cuối cùng là **Kết luận (KL)** chắc chắn ngã xuống!

Mỗi bước suy luận trong bài chứng minh đều phải trả lời được câu hỏi: *"Tại sao lại suy ra được điều này?"* — câu trả lời chỉ có thể là: **theo giả thiết**, **theo định nghĩa**, **theo tiên đề** hoặc **theo định lí đã biết trước đó**.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Định lí, giả thiết và kết luận).** **Định lí** là một khẳng định được suy ra từ những khẳng định được coi là đúng (tiên đề, định nghĩa hoặc các định lí đã chứng minh trước đó).

Mỗi định lí thường được phát biểu dưới dạng *"Nếu $$A$$ thì $$B$$"*:
- Phần nằm giữa chữ *"Nếu"* và chữ *"thì"* (điều đã cho) gọi là **giả thiết (GT)**.
- Phần nằm sau chữ *"thì"* (điều phải suy ra) gọi là **kết luận (KL)**.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Chứng minh định lí).** **Chứng minh một định lí** là dùng lập luận suy diễn xuất phát từ giả thiết, kết hợp với các định nghĩa, tiên đề và định lí đã biết để dẫn từng bước tới kết luận.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Hai góc cùng bù với một góc thứ ba).** Nếu hai góc cùng bù với một góc thứ ba thì hai góc đó bằng nhau.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.**

| GT | $$\widehat{A} + \widehat{C} = 180^\circ$$ và $$\widehat{B} + \widehat{C} = 180^\circ$$ |
| KL | $$\widehat{A} = \widehat{B}$$ |

- Theo giả thiết, $$\widehat{A} + \widehat{C} = 180^\circ$$, suy ra $$\widehat{A} = 180^\circ - \widehat{C}$$.
- Tương tự, theo giả thiết, $$\widehat{B} + \widehat{C} = 180^\circ$$, suy ra $$\widehat{B} = 180^\circ - \widehat{C}$$.
- Do đó $$\widehat{A} = \widehat{B}$$ (vì cùng bằng $$180^\circ - \widehat{C}$$).
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Một đường thẳng vuông góc với một trong hai đường thẳng song song).** Nếu một đường thẳng vuông góc với một trong hai đường thẳng song song thì nó cũng vuông góc với đường thẳng kia.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.**

| GT | $$a \parallel b$$ và $$c \perp a$$ (tại $$A$$, $$c$$ cắt $$b$$ tại $$B$$) |
| KL | $$c \perp b$$ |

- Vì $$c \perp a$$ tại $$A$$ (theo GT) nên tồn tại một góc tại $$A$$ bằng $$90^\circ$$, chẳng hạn $$\widehat{A_1} = 90^\circ$$.
- Vì $$a \parallel b$$ (theo GT) và đường thẳng $$c$$ cắt $$a, b$$, nên cặp góc đồng vị $$\widehat{B_1}$$ và $$\widehat{A_1}$$ bằng nhau (theo tính chất hai đường thẳng song song).
- Suy ra $$\widehat{B_1} = \widehat{A_1} = 90^\circ$$.
- Vậy $$c \perp b$$ (theo định nghĩa hai đường thẳng vuông góc).
</div>

<figure style="text-align:center;margin:1.25rem 0;">
  <img src="{{ '/public/images/chapter23/12_04_dinh_li_vuong_goc.svg' | relative_url }}" alt="Định lí 2: nếu a song song b và c vuông góc a thì c vuông góc b" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp khi viết chứng minh.**

1. **Ngộ nhận hình vẽ:** Thấy trên hình vẽ hai đoạn thẳng có vẻ bằng nhau hoặc vuông góc liền viết ngay vào bài làm mà không qua suy luận. Hình vẽ chỉ dùng để minh họa và gợi ý, tuyệt đối không dùng mắt thường hay thước đo để thay cho chứng minh.
2. **Suy luận vòng tròn:** Dùng chính kết luận (hoặc một hệ quả chưa chứng minh) làm căn cứ để chứng minh ngược lại chính nó.
3. **Bỏ qua căn cứ:** Viết *"Suy ra $$\widehat{A_1} = \widehat{B_1}$$"* mà không giải thích *"vì so le trong và $$a \parallel b$$"* khiến bài chứng minh bị hổng logic.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tách giả thiết – kết luận từ các dạng phát biểu).** Hãy phát biểu lại dưới dạng *"Nếu ... thì ..."*, rồi ghi GT và KL cho hai định lí sau:
1. *"Một đường thẳng cắt hai đường thẳng song song thì hai góc đồng vị bằng nhau."*
2. *"Hai góc đối đỉnh thì bằng nhau."*

**Lời giải.**
1. Phát biểu chuẩn: *"Nếu một đường thẳng cắt hai đường thẳng song song thì hai góc đồng vị bằng nhau."*
   - **GT:** Đường thẳng $$c$$ cắt hai đường thẳng $$a, b$$ và $$a \parallel b$$.
   - **KL:** Hai góc đồng vị bằng nhau (chẳng hạn $$\widehat{A_1} = \widehat{B_1}$$).
2. Phát biểu chuẩn: *"Nếu hai góc đối đỉnh thì hai góc đó bằng nhau."*
   - **GT:** $$\widehat{O_1}$$ và $$\widehat{O_2}$$ là hai góc đối đỉnh.
   - **KL:** $$\widehat{O_1} = \widehat{O_2}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Chứng minh hai góc cùng phụ).** Phát biểu và chứng minh định lí: *"Hai góc cùng phụ với một góc thứ ba thì bằng nhau."* (Biết hai góc *phụ nhau* là hai góc có tổng số đo bằng $$90^\circ$$.)

**Lời giải.**
- **GT:** $$\widehat{x} + \widehat{z} = 90^\circ$$ và $$\widehat{y} + \widehat{z} = 90^\circ$$.
- **KL:** $$\widehat{x} = \widehat{y}$$.
- **Chứng minh:**
  - Từ $$\widehat{x} + \widehat{z} = 90^\circ$$ (theo GT), ta có $$\widehat{x} = 90^\circ - \widehat{z}$$.
  - Từ $$\widehat{y} + \widehat{z} = 90^\circ$$ (theo GT), ta có $$\widehat{y} = 90^\circ - \widehat{z}$$.
  - Suy ra $$\widehat{x} = \widehat{y}$$ (cùng bằng $$90^\circ - \widehat{z}$$).
  - *Kiểm tra nhanh bằng số:* Nếu $$\widehat{z} = 32^\circ$$ thì cả $$\widehat{x}$$ và $$\widehat{y}$$ đều bằng $$90^\circ - 32^\circ = 58^\circ$$.
</div>

<figure style="text-align:center;margin:1.0rem 0;">
  <img src="{{ '/public/images/chapter23/12_04_vd2_cung_phu.svg' | relative_url }}" alt="Ví dụ 2: hai góc x và y cùng phụ với góc z bằng 32 độ nên đều bằng 58 độ" style="max-width:460px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chứng minh dấu hiệu trong cùng phía bù nhau).** Chứng minh định lí: *"Nếu một đường thẳng cắt hai đường thẳng và trong các góc tạo thành có một cặp góc trong cùng phía bù nhau thì hai đường thẳng đó song song."*

**Lời giải.**
- **GT:** Đường thẳng $$c$$ cắt $$a, b$$ lần lượt tại $$A, B$$; $$\widehat{A_1}$$ và $$\widehat{B_1}$$ là hai góc trong cùng phía và $$\widehat{A_1} + \widehat{B_1} = 180^\circ$$.
- **KL:** $$a \parallel b$$.
- **Chứng minh:**
  - Gọi $$\widehat{A_2}$$ là góc kề bù với $$\widehat{A_1}$$ sao cho $$\widehat{A_2}$$ và $$\widehat{B_1}$$ ở vị trí đồng vị.
  - Vì $$\widehat{A_1}$$ và $$\widehat{A_2}$$ kề bù nên $$\widehat{A_1} + \widehat{A_2} = 180^\circ$$.
  - Mà theo GT, $$\widehat{A_1} + \widehat{B_1} = 180^\circ$$.
  - Hai góc $$\widehat{A_2}$$ và $$\widehat{B_1}$$ cùng bù với $$\widehat{A_1}$$ nên $$\widehat{A_2} = \widehat{B_1}$$ (theo Định lí 1).
  - Vì $$\widehat{A_2}$$ và $$\widehat{B_1}$$ là hai góc đồng vị bằng nhau nên $$a \parallel b$$ (theo dấu hiệu nhận biết hai đường thẳng song song).
</div>

<figure style="text-align:center;margin:1.25rem 0;">
  <img src="{{ '/public/images/chapter23/12_04_dinh_li_dong_vi.svg' | relative_url }}" alt="Chứng minh dấu hiệu trong cùng phía bù nhau thông qua góc đồng vị A2 và B1" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Phát hiện lỗ hổng trong một bài chứng minh).** Một bạn chứng minh khẳng định *"Hai góc bằng nhau thì đối đỉnh"* như sau: *"Xét $$\widehat{xOz} = \widehat{zOy} = 45^\circ$$ (do $$Oz$$ là tia phân giác của $$\widehat{xOy} = 90^\circ$$). Vì chúng chung đỉnh $$O$$ và bằng nhau nên đối đỉnh."* Hãy chỉ ra lỗi sai của lập luận này.

**Lời giải.**
- Thứ nhất, bạn đã dùng một *ví dụ riêng* ($$45^\circ$$) để kết luận cho trường hợp tổng quát — một ví dụ đúng không bao giờ chứng minh được định lí.
- Thứ hai, ngay cả ở ví dụ này kết luận cũng **sai**: $$\widehat{xOz}$$ và $$\widehat{zOy}$$ có chung đỉnh $$O$$ và bằng $$45^\circ$$, nhưng cạnh $$Oz$$ là cạnh chung chứ không phải tia đối của cạnh nào cả, nên chúng là hai góc **kề nhau**, không phải đối đỉnh.
</div>

## Ứng dụng

- **Khoa học máy tính và lập trình:** Mỗi câu lệnh điều kiện `if (A) then { B }` trong lập trình chính là cấu trúc `Nếu (GT) thì (KL)`. Trong kiểm chứng phần mềm quan trọng (như phần mềm điều khiển máy bay hay tàu vũ trụ), thử nghiệm $$1\,000$$ lần không đảm bảo phần mềm không có lỗi ở lần thứ $$1\,001$$; kỹ sư phải dùng *chứng minh toán học* để đảm bảo hệ thống an toàn với mọi đầu vào.
- **Tranh luận khoa học và pháp lý:** Việc tách bạch rạch ròi giữa *giả thiết* (bằng chứng, dữ kiện ban đầu) và *kết luận*, đồng thời yêu cầu mọi bước suy luận phải có căn cứ xác thực giúp tránh ngụy biện và kết luận vội vàng trong đời sống.
- **Toán học cao cấp:** Toàn bộ hình học phẳng Euclid được xây dựng từ chỉ $$5$$ tiên đề gốc, từ đó chứng minh ra hàng trăm định lí về tam giác, đường tròn, diện tích mà em sẽ học ở các lớp trên.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài 1.** Cho $$\widehat{A} + \widehat{C} = 180^\circ$$ và $$\widehat{B} + \widehat{C} = 180^\circ$$. Biết $$\widehat{C} = 63^\circ$$, hãy tính $$\widehat{A}$$ và $$\widehat{B}$$ để kiểm chứng Định lí 1.

<details markdown="1">
<summary>Đáp án</summary>

$$\widehat{A} = 180^\circ - 63^\circ = 117^\circ$$ và $$\widehat{B} = 180^\circ - 63^\circ = 117^\circ$$. Ta thấy $$\widehat{A} = \widehat{B} = 117^\circ$$.

</details>

**Bài 2.** Viết giả thiết và kết luận của định lí: *"Nếu một đường thẳng cắt hai đường thẳng song song thì hai góc trong cùng phía bù nhau."*

<details markdown="1">
<summary>Đáp án</summary>

- **GT:** Đường thẳng $$c$$ cắt hai đường thẳng $$a, b$$ tại $$A, B$$ và $$a \parallel b$$; $$\widehat{A_1}, \widehat{B_1}$$ là hai góc trong cùng phía.
- **KL:** $$\widehat{A_1} + \widehat{B_1} = 180^\circ$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Trong các câu sau, câu nào là **định nghĩa**, câu nào là **tiên đề**, câu nào là **định lí**?
1. *"Qua một điểm ở ngoài một đường thẳng, chỉ có một đường thẳng song song với đường thẳng đó."*
2. *"Tia phân giác của một góc là tia nằm giữa hai cạnh của góc và tạo với hai cạnh ấy hai góc bằng nhau."*
3. *"Hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thứ ba thì song song với nhau."*

<details markdown="1">
<summary>Đáp án</summary>

1. **Tiên đề** (Tiên đề Euclid — thừa nhận không chứng minh).
2. **Định nghĩa** (quy ước thế nào là tia phân giác).
3. **Định lí** (khẳng định được suy ra bằng lập luận từ dấu hiệu nhận biết hai đường thẳng song song).

</details>

**Bài 4.** Hãy phát biểu **định lí đảo** (đổi chỗ giả thiết và kết luận) của định lí: *"Nếu hai góc đối đỉnh thì chúng bằng nhau."* Định lí đảo đó có đúng không?

<details markdown="1">
<summary>Đáp án</summary>

Định lí đảo: *"Nếu hai góc bằng nhau thì chúng đối đỉnh."*
Khẳng định đảo này **sai** (ví dụ hai góc $$40^\circ$$ đặt ở hai tam giác khác nhau hoặc hai góc kề nhau do tia phân giác tạo ra bằng nhau nhưng không đối đỉnh).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Hãy viết phần GT, KL và chứng minh định lí: *"Hai đường thẳng phân biệt cùng vuông góc với một đường thẳng thứ ba thì song song với nhau."*

<details markdown="1">
<summary>Đáp án</summary>

- **GT:** $$a \perp c$$, $$b \perp c$$ ($$a, b$$ phân biệt; $$c$$ cắt $$a$$ tại $$A$$, cắt $$b$$ tại $$B$$).
- **KL:** $$a \parallel b$$.
- **Chứng minh:** Vì $$a \perp c$$ tại $$A$$ (GT) nên tồn tại góc $$\widehat{A_1} = 90^\circ$$. Vì $$b \perp c$$ tại $$B$$ (GT) nên góc $$\widehat{B_1}$$ đồng vị với $$\widehat{A_1}$$ cũng bằng $$90^\circ$$. Suy ra $$\widehat{A_1} = \widehat{B_1} = 90^\circ$$. Vì đây là cặp góc đồng vị bằng nhau nên $$a \parallel b$$ (theo dấu hiệu nhận biết hai đường thẳng song song).

</details>

**Bài 6.** Cho hai góc $$\widehat{xOy}$$ và $$\widehat{yOz}$$ kề nhau và phụ nhau ($$\widehat{xOy} + \widehat{yOz} = 90^\circ$$). Vẽ tia $$Om$$ là tia phân giác của $$\widehat{xOy}$$, tia $$On$$ là tia phân giác của $$\widehat{yOz}$$. Chứng minh rằng $$\widehat{mOn} = 45^\circ$$.

<details markdown="1">
<summary>Đáp án</summary>

- **GT:** $$\widehat{xOy}$$ và $$\widehat{yOz}$$ kề nhau, $$\widehat{xOy} + \widehat{yOz} = 90^\circ$$; $$Om, On$$ lần lượt là tia phân giác của $$\widehat{xOy}$$ và $$\widehat{yOz}$$.
- **KL:** $$\widehat{mOn} = 45^\circ$$.
- **Chứng minh:** Vì $$Om, On$$ là tia phân giác nên $$\widehat{mOy} = \dfrac{1}{2}\widehat{xOy}$$ và $$\widehat{yOn} = \dfrac{1}{2}\widehat{yOz}$$.
  Vì tia $$Oy$$ nằm giữa $$Om$$ và $$On$$ nên:
  $$\widehat{mOn} = \widehat{mOy} + \widehat{yOn} = \frac{1}{2}\left(\widehat{xOy} + \widehat{yOz}\right) = \frac{1}{2} \cdot 90^\circ = 45^\circ.$$

</details>

![Minh họa Bậc 3: Chứng minh a // b từ cùng vuông góc c và phân giác hai góc phụ nhau tạo 45°]({{ site.baseurl }}/public/images/chapter23/ex_12_04_b1_b3_perp_parallel.svg)

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Một học sinh viết chứng minh ngắn gọn: *"Cho $$a \parallel b$$ và $$c$$ cắt $$a, b$$. Suy ra hai góc so le trong bằng nhau. Vậy $$a \parallel b$$."* Bài làm này mắc lỗi logic gì? Em hãy sửa lại cho hợp lý nếu đề bài cho biết $$a \parallel b$$ và yêu cầu chứng minh hai góc đồng vị bằng nhau từ tính chất góc so le trong.

<details markdown="1">
<summary>Đáp án</summary>

Bài làm mắc lỗi **suy luận vòng tròn** (giả thiết đã cho $$a \parallel b$$ nhưng kết luận lại chứng minh $$a \parallel b$$).
**Sửa lại (nếu chứng minh đồng vị bằng nhau khi $$a \parallel b$$):**
- **GT:** $$a \parallel b$$, $$c$$ cắt $$a$$ tại $$A$$ và cắt $$b$$ tại $$B$$; $$\widehat{A_1}, \widehat{B_1}$$ đồng vị.
- **KL:** $$\widehat{A_1} = \widehat{B_1}$$.
- **Chứng minh:** Gọi $$\widehat{A_3}$$ là góc đối đỉnh với $$\widehat{A_1}$$ (và so le trong với $$\widehat{B_1}$$). Ta có $$\widehat{A_1} = \widehat{A_3}$$ (đối đỉnh) và $$\widehat{A_3} = \widehat{B_1}$$ (so le trong, vì $$a \parallel b$$). Suy ra $$\widehat{A_1} = \widehat{B_1}$$.

</details>

![Minh họa Bậc 4: Sơ đồ chứng minh hai góc đồng vị bằng nhau từ GT đến KL]({{ site.baseurl }}/public/images/chapter23/ex_12_04_b4_logic_proof.svg)

### Bậc 5: Khám phá mở rộng

**Bài 8.** Quay lại câu chuyện ở Bài toán mở đầu về tổng ba góc của một tam giác luôn bằng $$180^\circ$$. Dựa vào gợi ý ở Bài 8 mục trước (kẻ một đường thẳng qua đỉnh $$A$$ song song với cạnh $$BC$$), em hãy tự mình viết một bản **GT – KL – Chứng minh** hoàn chỉnh cho định lí nổi tiếng này!

**Bài 9.** Trong đời sống có nhiều câu nói như *"Nếu trời mưa thì đường ướt"*. Hãy thử đảo ngược lại thành *"Nếu đường ướt thì trời mưa"*. Nhận xét xem khi một định lí đúng thì định lí đảo của nó có nhất thiết luôn đúng không? Tìm một định lí toán học mà cả chiều thuận lẫn chiều đảo đều đúng.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Ghi giả thiết và kết luận của định lí: *"Hai góc đối đỉnh thì bằng nhau."*

<details markdown="1">
<summary>Đáp án</summary>

- **GT:** Hai góc $$\widehat{O_1}$$ và $$\widehat{O_2}$$ đối đỉnh.
- **KL:** $$\widehat{O_1} = \widehat{O_2}$$.

</details>

**Bài tập 2 (Thông hiểu).** Hãy chứng minh định lí: *"Hai tia phân giác của hai góc kề bù tạo thành một góc vuông."*

<details markdown="1">
<summary>Đáp án</summary>

- **GT:** $$\widehat{xOy}$$ và $$\widehat{yOx'}$$ kề bù; $$Om, On$$ lần lượt là tia phân giác của $$\widehat{xOy}$$ và $$\widehat{yOx'}$$.
- **KL:** $$\widehat{mOn} = 90^\circ$$.
- **Chứng minh:** Vì $$Om, On$$ là tia phân giác nên $$\widehat{mOy} = \dfrac{1}{2}\widehat{xOy}$$ và $$\widehat{yOn} = \dfrac{1}{2}\widehat{yOx'}$$.
  Vì $$Oy$$ nằm giữa $$Om$$ và $$On$$ nên $$\widehat{mOn} = \widehat{mOy} + \widehat{yOn} = \dfrac{1}{2}(\widehat{xOy} + \widehat{yOx'}) = \dfrac{1}{2} \cdot 180^\circ = 90^\circ$$.

</details>

**Bài tập 3 (Vận dụng).** Chứng minh rằng: *"Nếu hai đường thẳng phân biệt cùng song song với một đường thẳng thứ ba thì chúng song song với nhau."* (Gợi ý: kẻ một đường thẳng $$d$$ cắt cả ba đường thẳng.)

<details markdown="1">
<summary>Đáp án</summary>

- **GT:** $$a \parallel c$$, $$b \parallel c$$ ($$a, b$$ phân biệt).
- **KL:** $$a \parallel b$$.
- **Chứng minh:** Kẻ đường thẳng $$d$$ cắt $$c$$ (nên cũng cắt $$a$$ và $$b$$, vì nếu $$d \parallel a$$ thì trái với Tiên đề Euclid). Gọi các góc đồng vị tạo bởi $$d$$ với $$a, b, c$$ lần lượt là $$\widehat{A_1}, \widehat{B_1}, \widehat{C_1}$$.
  Vì $$a \parallel c \implies \widehat{A_1} = \widehat{C_1}$$; vì $$b \parallel c \implies \widehat{B_1} = \widehat{C_1}$$.
  Suy ra $$\widehat{A_1} = \widehat{B_1}$$. Vì đây là cặp góc đồng vị bằng nhau nên $$a \parallel b$$.

</details>

![Minh họa Luyện tập thêm: Hai đường thẳng cùng song song đường thứ ba qua cát tuyến d]({{ site.baseurl }}/public/images/chapter23/ex_12_04_lt_two_theorems.svg)

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Định lí** là khẳng định được suy ra bằng lập luận logic từ tiên đề, định nghĩa hoặc các định lí đã biết.
- Mọi định lí đều có thể đưa về cấu trúc chuẩn *"Nếu GT thì KL"*, trong đó **GT** là điều đã cho và **KL** là điều phải suy ra.
- Khi trình bày **chứng minh**, tuyệt đối không dựa vào đo đạc hay cảm giác nhìn hình vẽ; mỗi bước suy ra phải nêu rõ căn cứ (theo GT, định nghĩa, tiên đề, tính chất,...).

</div>
