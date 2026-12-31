---
layout: post
title: "Phương trình bậc nhất một ẩn"
chapter: '29'
order: 1
lang: vi
categories:
- chapter29
lesson_type: required
excerpt: "Khái niệm phương trình một ẩn, giải phương trình bậc nhất ax + b = 0 bằng quy tắc chuyển vế và quy tắc nhân, mô hình cái cân."
---

Một đẳng thức chứa chữ số chưa biết như $$2x + 3 = x + 7$$ giống hệt một chiếc cân thăng bằng: mỗi khi ta lấy bớt cùng một khối lượng ở cả hai đĩa cân, cân vẫn giữ thăng bằng cho tới khi trên đĩa trái chỉ còn đúng một hộp $$x$$. Hiểu được quy luật giữ thăng bằng ấy, bạn sẽ giải được mọi phương trình bậc nhất một ẩn một cách chắc chắn và không còn sợ nhầm dấu.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết **phương trình một ẩn**, vế trái, vế phải và kiểm tra một số có phải là **nghiệm** của phương trình hay không;
- nhận dạng **phương trình bậc nhất một ẩn** $$ax + b = 0$$ ($$a \neq 0$$) và chỉ ra các hệ số $$a, b$$;
- hiểu ý nghĩa hai quy tắc biến đổi phương trình (**quy tắc chuyển vế** và **quy tắc nhân với một số**) qua mô hình cái cân thăng bằng;
- giải thành thạo phương trình bậc nhất một ẩn và các phương trình đưa được về dạng $$ax + b = 0$$, đồng thời nhận biết trường hợp vô nghiệm hoặc nghiệm đúng với mọi $$x$$.

</div>

## Bài toán mở đầu

Trong một cửa hàng trà thảo mộc, người bán hàng đặt lên đĩa cân bên trái $$2$$ gói trà cùng khối lượng $$x$$ (gam) và một quả cân $$150\text{ g}$$; trên đĩa bên phải đặt $$1$$ gói trà cùng loại và một quả cân $$400\text{ g}$$. Kim cân chỉ đúng vạch giữa, tức là hai đĩa cân đang thăng bằng:

$$2x + 150 = x + 400.$$

Ta có thể dễ dàng nhẩm ra $$x = 250\text{ g}$$ bằng cách bớt đi $$1$$ gói trà và $$150\text{ g}$$ ở cả hai bên. Thế nhưng trong đại số, phương trình không chỉ chứa khối lượng dương mà còn có thể xuất hiện số âm, dấu ngoặc phức tạp hay phân số như $$\dfrac{2x + 1}{4} - \dfrac{x - 3}{6} = \dfrac{x + 5}{2} - 2$$. Khi không còn nhìn thấy các "gói trà" cụ thể nữa, ta cần một bộ quy tắc chặt chẽ để biến đổi phương trình mà vẫn bảo đảm không làm mất hay thêm nghiệm.

**Câu hỏi:** Những phép biến đổi nào luôn giữ cho hai vế của một phương trình "thăng bằng" để cuối cùng cô lập được ẩn $$x$$, và phương trình dạng $$ax + b = 0$$ có phải lúc nào cũng có đúng một nghiệm duy nhất không?

## Trực giác và Khám phá

Hãy hình dung một phương trình một ẩn $$A(x) = B(x)$$ giống như một câu khẳng định có chứa một "ô trống" tên là $$x$$. Ví dụ, câu $$2x + 3 = x + 7$$ chưa phải là đúng hay sai ngay lập tức: nếu thay $$x = 1$$, hai vế cho $$5$$ và $$8$$ (sai); nhưng nếu thay $$x = 4$$, cả hai vế đều bằng $$11$$ (đúng). Giá trị $$x = 4$$ làm cho hai vế bằng nhau chính là **nghiệm** của phương trình.

Nhưng làm sao tìm ra $$x = 4$$ mà không phải thử mò từng số? Bí quyết nằm ở **mô hình cái cân thăng bằng**:

1. **Vì sao "chuyển vế thì đổi dấu"?** Khi ta chuyển $$+3$$ từ vế trái sang vế phải thành $$-3$$, thực chất không có phép "nhảy vọt" kỳ bí nào cả. Ta chỉ đang **trừ $$3$$ ở cả hai đĩa cân**: đĩa trái từ $$2x + 3$$ mất đi $$3$$ còn $$2x$$, đĩa phải từ $$x + 7$$ bớt đi $$3$$ thành $$x + 7 - 3$$. Nhìn vào kết quả đầu và cuối, ta thấy $$+3$$ như vừa "chuyển sang vế phải và đổi dấu thành $$-3$$".
2. **Vì sao "nhân hoặc chia hai vế cho cùng một số khác $$0$$"?** Nếu bạn có $$2$$ hộp $$x$$ nặng bằng $$8\text{ kg}$$ ($$2x = 8$$), thì lấy một nửa số đồ ở mỗi đĩa cân sẽ cho $$1$$ hộp $$x$$ nặng bằng $$4\text{ kg}$$ ($$x = 4$$). Tuy nhiên, nếu nhân hai vế với $$0$$, cả hai đĩa cân đều trống rỗng ($$0 = 0$$) và mọi thông tin về $$x$$ bị xóa sạch! Còn phép chia cho $$0$$ thì hoàn toàn vô nghĩa. Đó là lý do quy tắc nhân/chia bắt buộc hệ số phải **khác $$0$$**.
3. **Vì sao phương trình bậc nhất $$ax + b = 0$$ yêu cầu $$a \neq 0$$?** Hệ số $$a$$ đóng vai trò giữ lại ẩn $$x$$. Nếu $$a = 0$$, phương trình trở thành $$0 \cdot x + b = 0$$: lúc này $$x$$ bị triệt tiêu hoàn toàn, dẫn tới $$0 = 0$$ (đúng với mọi $$x$$) hoặc $$b = 0$$ với $$b \neq 0$$ (vô lý, không có $$x$$ nào thỏa mãn).

Hãy bấm từng bước trong mô hình tương tác dưới đây để quan sát trực quan cách chiếc cân thăng bằng cô lập ẩn $$x$$:

{% include interactive-frame.html path="interactives/chapter29/balance-scale.html" title="Minh hoạ: Mô hình cái cân giải phương trình" description="Quan sát từng bước bỏ bớt 3 và x ở hai đĩa cân để tìm nghiệm x = 4." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phương trình một ẩn và nghiệm).**
Một **phương trình với ẩn $$x$$** có dạng $$A(x) = B(x)$$, trong đó vế trái là $$A(x)$$ và vế phải là $$B(x)$$ đều là các biểu thức của cùng một biến $$x$$.

Số $$x_0$$ được gọi là một **nghiệm** của phương trình $$A(x) = B(x)$$ nếu giá trị của $$A(x_0)$$ và $$B(x_0)$$ bằng nhau (tức là $$x = x_0$$ thỏa mãn phương trình). **Giải phương trình** là tìm tất cả các nghiệm của phương trình đó.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Phương trình bậc nhất một ẩn).**
Phương trình dạng $$ax + b = 0$$, với $$a, b$$ là hai số đã cho và **$$a \neq 0$$**, được gọi là **phương trình bậc nhất một ẩn** (ẩn $$x$$).
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc biến đổi phương trình.** Để giải phương trình, ta sử dụng hai quy tắc cơ bản sau:

1. **Quy tắc chuyển vế:** Trong một phương trình, ta có thể chuyển một hạng tử từ vế này sang vế kia và **đổi dấu** hạng tử đó (dấu "$$+$$" thành dấu "$$-$$", dấu "$$-$$" thành dấu "$$+$$").
2. **Quy tắc nhân với một số:** Trong một phương trình, ta có thể nhân (hoặc chia) cả hai vế với cùng một số **khác $$0$$**.
</div>

Từ hai quy tắc trên, ta chứng minh được kết quả quan trọng nhất về nghiệm của phương trình bậc nhất một ẩn:

<div class="textbook-theorem" markdown="1">
**Định lí (Nghiệm của phương trình bậc nhất một ẩn).**
Mọi phương trình bậc nhất một ẩn $$ax + b = 0$$ ($$a \neq 0$$) luôn có **một nghiệm duy nhất** là

$$x = -\dfrac{b}{a}.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xuất phát từ $$ax + b = 0$$, áp dụng quy tắc chuyển vế cho hạng tử $$+b$$ sang vế phải, ta được:

$$ax = -b.$$

Vì $$a \neq 0$$, ta áp dụng quy tắc nhân (chia cả hai vế cho $$a$$):

$$x = -\dfrac{b}{a}.$$

Thử lại vào vế trái: $$a \cdot \left(-\dfrac{b}{a}\right) + b = -b + b = 0$$, đúng bằng vế phải. Vậy $$x = -\dfrac{b}{a}$$ là nghiệm duy nhất của phương trình. $$\blacksquare$$
</div>

Với các phương trình phức tạp hơn có chứa dấu ngoặc hoặc mẫu số là hằng số, ta có thể dùng phép khai triển, thu gọn, quy đồng khử mẫu và hai quy tắc trên để **đưa phương trình về dạng $$ax + b = 0$$**. Nếu trong quá trình rút gọn, hệ số của $$x$$ bị triệt tiêu thành $$0 \cdot x = c$$, phương trình sẽ:
- **vô nghiệm** nếu $$c \neq 0$$ (vì $$0 \cdot x = c$$ vô lý với mọi $$x$$);
- **nghiệm đúng với mọi $$x$$** (vô số nghiệm) nếu $$c = 0$$ (vì $$0 \cdot x = 0$$ luôn đúng với mọi $$x$$).

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Chuyển vế quên đổi dấu hoặc đổi dấu nhầm:** Khi chuyển $$-5$$ từ vế trái sang vế phải phải đổi thành $$+5$$; ngược lại, các hạng tử giữ nguyên ở vế cũ tuyệt đối không đổi dấu.
- **Nhân mẫu chung bị sót hạng tử nguyên:** Khi nhân cả hai vế với mẫu chung $$M$$, mọi số hạng (kể cả số nguyên như $$-1$$ hay $$3$$) đều phải nhân với $$M$$, không được bỏ quên.
- **Chia cho biểu thức chứa ẩn hoặc tham số chưa khác $$0$$:** Tuyệt đối không chia cả hai vế cho $$(x - 1)$$ hoặc cho tham số $$m$$ khi chưa chắc chắn biểu thức đó khác $$0$$, vì làm vậy có thể đánh mất nghiệm hoặc gây chia cho $$0$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Phương trình có dấu ngoặc).** Giải phương trình: $$3(x - 2) + 5 = 5x - 9$$.

**Lời giải.**
- Khai triển dấu ngoặc ở vế trái và thu gọn:
  $$3x - 6 + 5 = 5x - 9 \iff 3x - 1 = 5x - 9.$$
- Áp dụng quy tắc chuyển vế (đưa các hạng tử chứa $$x$$ về vế trái, hằng số về vế phải):
  $$3x - 5x = -9 + 1 \iff -2x = -8.$$
- Chia cả hai vế cho $$-2$$:
  $$x = \dfrac{-8}{-2} = 4.$$

*Kiểm tra lại:* Thay $$x = 4$$ vào vế trái được $$3(4 - 2) + 5 = 11$$; thay vào vế phải được $$5 \cdot 4 - 9 = 11$$. Vậy phương trình có nghiệm duy nhất $$x = 4$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phương trình chứa mẫu số là hằng số).** Giải phương trình:

$$\dfrac{2x + 1}{4} - \dfrac{x - 3}{6} = \dfrac{x + 5}{2} - 2.$$

**Lời giải.**
Các mẫu số là $$4, 6, 2$$ có bội chung nhỏ nhất là $$12$$. Ta nhân cả hai vế của phương trình với $$12$$ để khử mẫu:

$$12 \cdot \dfrac{2x + 1}{4} - 12 \cdot \dfrac{x - 3}{6} = 12 \cdot \dfrac{x + 5}{2} - 12 \cdot 2$$

$$\iff 3(2x + 1) - 2(x - 3) = 6(x + 5) - 24.$$

Khai triển cẩn thận (chú ý dấu trừ trước $$2(x - 3)$$):

$$6x + 3 - 2x + 6 = 6x + 30 - 24 \iff 4x + 9 = 6x + 6.$$

Chuyển vế và thu gọn:

$$4x - 6x = 6 - 9 \iff -2x = -3 \iff x = \dfrac{3}{2}.$$

Vậy phương trình có nghiệm duy nhất $$x = \dfrac{3}{2}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Phương trình có hệ số thập phân).** Giải phương trình:

$$0{,}25(4x - 8) + 1{,}5 = 2{,}5x - 3{,}5.$$

**Lời giải.**
- Khai triển $$0{,}25(4x - 8) = x - 2$$, phương trình trở thành:
  $$x - 2 + 1{,}5 = 2{,}5x - 3{,}5 \iff x - 0{,}5 = 2{,}5x - 3{,}5.$$
- Chuyển vế:
  $$x - 2{,}5x = -3{,}5 + 0{,}5 \iff -1{,}5x = -3.$$
- Chia cả hai vế cho $$-1{,}5$$:
  $$x = \dfrac{-3}{-1{,}5} = 2.$$

Vậy phương trình có nghiệm duy nhất $$x = 2$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Trường hợp đặc biệt và bài toán chứa tham số).**
a) Giải phương trình $$2(3x - 1) - 6x = 5$$.
b) Giải phương trình $$4(x + 1) - 4 = 2(2x + 1) - 2$$.
c) Tìm giá trị của tham số $$m$$ để phương trình $$(m + 1)x - m = 5$$ nhận $$x = 2$$ làm nghiệm.

**Lời giải.**
a) Khai triển vế trái: $$6x - 2 - 6x = 5 \iff 0x = 7$$. Vì không có số $$x$$ nào nhân với $$0$$ mà bằng $$7$$, phương trình **vô nghiệm**.

b) Khai triển hai vế: $$4x + 4 - 4 = 4x + 2 - 2 \iff 4x = 4x \iff 0x = 0$$. Đẳng thức này luôn đúng với mọi giá trị của $$x$$, nên phương trình **nghiệm đúng với mọi $$x$$**.

c) Để phương trình nhận $$x = 2$$ làm nghiệm, thay $$x = 2$$ vào phương trình ta phải có:

$$(m + 1) \cdot 2 - m = 5 \iff 2m + 2 - m = 5 \iff m + 2 = 5 \iff m = 3.$$

*Kiểm tra:* Với $$m = 3$$, phương trình trở thành $$4x - 3 = 5 \iff 4x = 8 \iff x = 2$$ (đúng). Vậy $$m = 3$$.
</div>

## Ứng dụng

Phương trình bậc nhất một ẩn là công cụ tính toán trực tiếp cho rất nhiều mô hình tuyến tính trong đời sống hằng ngày:

1. **Tính quãng đường từ hóa đơn cước taxi:** Một hãng taxi công nghệ tính giá mở cửa cho $$1\text{ km}$$ đầu hoặc phí cố định ban đầu là $$15\,000$$ đồng, cộng thêm $$11\,000$$ đồng cho mỗi ki-lô-mét di chuyển tiếp theo (giả sử áp dụng công thức $$T = 15\,000 + 11\,000x$$ với $$x$$ là số ki-lô-mét). Nếu bạn thanh toán hết $$147\,000$$ đồng, quãng đường đã đi là nghiệm của phương trình:
   $$15\,000 + 11\,000x = 147\,000 \iff 11\,000x = 132\,000 \iff x = 12\text{ (km)}.$$
2. **Quy đổi thang đo nhiệt độ ($$^\circ\text{C}$$ và $$^\circ\text{F}$$):** Trong khoa học và dự báo thời tiết quốc tế, nhiệt độ theo độ Fahrenheit ($$F$$) liên hệ với độ Celsius ($$C$$) bởi công thức $$F = 1{,}8C + 32$$. Muốn biết tại nhiệt độ nào thì số đo trên hai nhiệt kế trùng khớp nhau ($$F = C$$), ta giải phương trình:
   $$C = 1{,}8C + 32 \iff -0{,}8C = 32 \iff C = -40.$$
   Như vậy, $$-40^\circ\text{C}$$ đúng bằng $$-40^\circ\text{F}$$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa các bước giải phương trình bậc nhất một ẩn]({{ site.baseurl }}/public/images/chapter29/ex_18_01_linear_eq.svg)

1. Giải các phương trình sau:
   a) $$7x - 21 = 0$$
   b) $$4(2x - 3) + 5 = 3x - 2$$
   c) $$\dfrac{3x - 2}{5} - \dfrac{x + 1}{2} = \dfrac{1}{10}$$

<details markdown="1">
<summary>Đáp án</summary>

a) $$7x = 21 \iff x = 3$$.

b) $$8x - 12 + 5 = 3x - 2 \iff 8x - 7 = 3x - 2 \iff 5x = 5 \iff x = 1$$.

c) Nhân cả hai vế với $$10$$: $$2(3x - 2) - 5(x + 1) = 1 \iff 6x - 4 - 5x - 5 = 1 \iff x - 9 = 1 \iff x = 10$$.

</details>

### Bậc 2: Hiểu khái niệm

2. Trong các phương trình sau, phương trình nào là phương trình bậc nhất một ẩn? Nếu phải, hãy chỉ ra các hệ số $$a$$ và $$b$$:
   a) $$-3x + 7 = 0$$
   b) $$0x + 5 = 0$$
   c) $$x^2 - 4 = 0$$
   d) $$\dfrac{1}{2}x - 4 = 0$$

<details markdown="1">
<summary>Đáp án</summary>

- a) Là phương trình bậc nhất một ẩn với $$a = -3$$, $$b = 7$$.
- b) Không phải, vì hệ số của $$x$$ bằng $$0$$ (vi phạm điều kiện $$a \neq 0$$).
- c) Không phải, vì ẩn $$x$$ có số mũ là $$2$$ (bậc hai).
- d) Là phương trình bậc nhất một ẩn với $$a = \dfrac{1}{2}$$, $$b = -4$$.

</details>

3. Không giải phương trình, hãy kiểm tra xem $$x = -2$$ có phải là nghiệm của phương trình $$x^3 + 3x + 14 = 0$$ hay không.

<details markdown="1">
<summary>Đáp án</summary>

Thay $$x = -2$$ vào vế trái của phương trình:
$$(-2)^3 + 3(-2) + 14 = -8 - 6 + 14 = 0,$$
đúng bằng vế phải. Vậy $$x = -2$$ là một nghiệm của phương trình.

</details>

### Bậc 3: Phân tích và Chứng minh

4. Cho phương trình $$(m^2 - 4)x + m - 2 = 0$$, với $$m$$ là tham số.
   a) Tìm điều kiện của $$m$$ để phương trình đã cho là phương trình bậc nhất một ẩn.
   b) Xét riêng hai trường hợp $$m = 2$$ và $$m = -2$$, phương trình có bao nhiêu nghiệm?

<details markdown="1">
<summary>Đáp án</summary>

a) Phương trình là phương trình bậc nhất một ẩn khi hệ số của $$x$$ khác $$0$$: $$m^2 - 4 \neq 0 \iff m \neq 2$$ và $$m \neq -2$$.

b)
- Khi $$m = 2$$: phương trình trở thành $$0x + 0 = 0$$, nghiệm đúng với mọi $$x$$ (vô số nghiệm).
- Khi $$m = -2$$: phương trình trở thành $$0x - 4 = 0$$, vô nghiệm.

</details>

5. Chứng tỏ rằng hai phương trình $$2x - 6 = 0$$ và $$\dfrac{x + 1}{2} = 2$$ có cùng một nghiệm duy nhất.

<details markdown="1">
<summary>Đáp án</summary>

- Phương trình $$2x - 6 = 0 \iff 2x = 6 \iff x = 3$$ (nghiệm duy nhất $$x = 3$$).
- Phương trình $$\dfrac{x + 1}{2} = 2 \iff x + 1 = 4 \iff x = 3$$ (nghiệm duy nhất $$x = 3$$).
Vậy cả hai phương trình đều có cùng nghiệm duy nhất là $$x = 3$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

6. Bạn An giải phương trình $$x(x - 3) = 2(x - 3)$$ như sau: *"Chia cả hai vế của phương trình cho $$x - 3$$, ta được $$x = 2$$. Vậy phương trình có nghiệm duy nhất $$x = 2$$."* Lời giải của bạn An đúng hay sai? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Lời giải của bạn An **sai**. Quy tắc nhân (chia) chỉ cho phép chia cả hai vế cho một số **khác $$0$$**. Khi chia cho biểu thức $$x - 3$$, bạn An đã ngầm giả sử $$x - 3 \neq 0$$ (tức $$x \neq 3$$) nên làm **sót nghiệm $$x = 3$$** (thử lại $$x = 3$$ vào phương trình thấy $$3(3 - 3) = 2(3 - 3) \iff 0 = 0$$, hoàn toàn đúng).

</details>

7. Để giải phương trình $$\dfrac{x + 2}{3} + \dfrac{x - 1}{2} = 3$$, bạn Bình chọn nhân cả hai vế với $$6$$ ngay từ bước đầu, trong khi bạn Chi chọn tách từng phân thức thành $$\dfrac{1}{3}x + \dfrac{2}{3} + \dfrac{1}{2}x - \dfrac{1}{2} = 3$$. Hãy nhận xét ưu, nhược điểm của hai cách làm này.

<details markdown="1">
<summary>Đáp án</summary>

- **Cách của bạn Bình (khử mẫu bằng cách nhân với $$6$$):** Chuyển toàn bộ phương trình về các hệ số nguyên $$2(x + 2) + 3(x - 1) = 18 \iff 5x + 1 = 18 \iff x = \dfrac{17}{5}$$. Tính toán nhanh, gọn và rất ít nhầm dấu phân số.
- **Cách của bạn Chi (tách phân số):** Phải cộng trừ nhiều phân số ($$\dfrac{1}{3} + \dfrac{1}{2}$$ và $$\dfrac{2}{3} - \dfrac{1}{2}$$), tốn nhiều bước quy đồng hơn và dễ sai sót khi có dấu trừ trước phân thức.
Do đó, với phương trình có mẫu số hằng, nên ưu tiên **khử mẫu ngay từ đầu** như bạn Bình.

</details>

### Bậc 5: Khám phá mở rộng

8. Trên mặt phẳng tọa độ $$Oxy$$, đồ thị của hàm số bậc nhất $$y = ax + b$$ ($$a \neq 0$$) là một đường thẳng. Hãy suy nghĩ xem nghiệm $$x = -\dfrac{b}{a}$$ của phương trình $$ax + b = 0$$ tương ứng với điểm đặc biệt nào của đường thẳng đó trên hệ trục tọa độ?

9. Nếu thay dấu "$$=$$" trong mô hình cái cân thăng bằng bằng dấu "$$>$$" (tức là đĩa cân bên trái nặng hơn đĩa bên phải, tạo thành bất đẳng thức $$A > B$$), theo bạn quy tắc chuyển vế có còn đúng không? Và điều gì xảy ra với chiều nặng – nhẹ của cái cân nếu ta nhân cả hai vế với một số âm (chẳng hạn $$-1$$)?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Giải phương trình: $$5x - 20 = 0$$.

<details markdown="1">
<summary>Đáp án</summary>

$$5x = 20 \implies x = 4$$.

</details>

**Bài tập 2 (Thông hiểu).** Giải phương trình chứa mẫu số: $$\dfrac{2x - 1}{3} = \dfrac{x + 2}{2}$$.

<details markdown="1">
<summary>Đáp án</summary>

Nhân cả hai vế với mẫu chung $$6$$:
$$2(2x - 1) = 3(x + 2) \iff 4x - 2 = 3x + 6 \iff x = 8$$.

</details>

**Bài tập 3 (Vận dụng).** Tìm giá trị của $$m$$ để phương trình $$(m - 2)x + 6 = 0$$ nhận $$x = 3$$ làm nghiệm.

<details markdown="1">
<summary>Đáp án</summary>

Thay $$x = 3$$ vào phương trình: $$(m - 2) \cdot 3 + 6 = 0 \iff 3m - 6 + 6 = 0 \iff 3m = 0 \iff m = 0$$.
(Kiểm tra: khi $$m = 0$$, hệ số $$m - 2 = -2 \neq 0$$, phương trình $$-2x + 6 = 0$$ đúng là nhận $$x = 3$$.)

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Phương trình bậc nhất một ẩn có dạng $$ax + b = 0$$ với **$$a \neq 0$$**, luôn có **một nghiệm duy nhất** $$x = -\dfrac{b}{a}$$.
- Hai công cụ biến đổi chính là **quy tắc chuyển vế** (chuyển vế phải đổi dấu) và **quy tắc nhân** (nhân hoặc chia cả hai vế cho cùng một số khác $$0$$).
- Khi giải phương trình có mẫu số hằng, nên nhân cả hai vế với BCNN của các mẫu để khử mẫu ngay từ bước đầu; khi khử dấu ngoặc cần chú ý dấu "$$-$$" đứng trước ngoặc.
- Nếu sau khi rút gọn xuất hiện $$0x = c$$, phương trình vô nghiệm khi $$c \neq 0$$ và nghiệm đúng với mọi $$x$$ khi $$c = 0$$.

</div>
