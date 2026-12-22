---
layout: post
title: "Biểu thức đại số"
chapter: '22'
order: 1
lang: vi
categories:
- chapter22
lesson_type: required
excerpt: "Biểu thức số, biểu thức đại số chứa biến số và cách tính giá trị của biểu thức đại số tại giá trị cho trước."
---

Công thức tính diện tích hình chữ nhật là $$a \cdot b$$, quãng đường là $$v \cdot t$$, hay chu vi đường tròn là $$2\pi R$$. Khi ta dùng chữ cái để đại diện cho những con số chưa biết hoặc có thể thay đổi, ta bước từ số học sang **đại số**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt được biểu thức số và biểu thức đại số;
- viết được biểu thức đại số biểu diễn các mối quan hệ trong bài toán thực tế (chu vi, diện tích, mua bán, chuyển động);
- nắm vững quy ước viết gọn và tính chính xác giá trị của biểu thức đại số tại các giá trị cho trước của biến;
- nhận biết các lỗi sai thường gặp khi thay số âm hoặc khi biểu thức có mẫu chứa biến.

</div>

## Bài toán mở đầu

Đầu năm học mới, bạn An được lớp phân công đi mua vở và bút cho các bạn trong tổ. Tại nhà sách, mỗi quyển vở có giá $$8\,000$$ đồng và mỗi cây bút có giá $$5\,000$$ đồng. Nếu tổ của An có $$10$$ bạn và mỗi bạn cần $$2$$ quyển vở, $$1$$ cây bút thì tổng số tiền cần trả là $$8\,000 \cdot 20 + 5\,000 \cdot 10 = 210\,000$$ đồng.

Tuy nhiên, sang tuần sau, nhiều bạn ở tổ khác cũng nhờ An mua giúp với số lượng vở và bút thay đổi liên tục. Thay vì mỗi lần phải ngồi viết lại phép tính dài dòng từ đầu, An muốn lập một "công thức tổng quát" chỉ cần điền số lượng vở và số lượng bút vào là ra ngay số tiền phải trả.

**Câu hỏi:** Làm thế nào để viết một biểu thức toán học ngắn gọn biểu diễn tổng số tiền phải trả khi số quyển vở và số cây bút chưa cố định?

## Trực giác và Khám phá

Ở tiểu học và lớp $$6$$, ta đã quen với **biểu thức số** như $$15 + 3 \cdot 4$$ hay $$2^3 - 5$$. Giá trị của một biểu thức số luôn cố định vì mọi con số trong đó đều đã biết rõ.

Trong bài toán của An, số quyển vở và số cây bút có thể thay đổi từ lần mua này sang lần mua khác. Để giải quyết vấn đề này, các nhà toán học — tiêu biểu là François Viète vào thế kỉ XVI — đã nảy ra một ý tưởng mang tính cách mạng: **dùng chữ cái để thay cho các con số có thể thay đổi**. Bạn hãy hình dung mỗi chữ cái như một "chiếc hộp trống có dán nhãn":

- Chiếc hộp mang nhãn $$x$$ chứa "số quyển vở cần mua".
- Chiếc hộp mang nhãn $$y$$ chứa "số cây bút cần mua".

Khi đó, tổng số tiền được viết gọn thành $$8\,000x + 5\,000y$$. Nếu hôm nay mua $$x = 12$$ quyển vở và $$y = 7$$ cây bút, ta chỉ việc mở hai chiếc hộp ra, đặt số $$12$$ và số $$7$$ vào đúng vị trí tương ứng để tính kết quả. Chính nhờ sự linh hoạt này mà đại số trở thành ngôn ngữ chung của khoa học, kĩ thuật và lập trình máy tính.

Để viết biểu thức đại số thật gọn và tránh nhầm dấu nhân với chữ $$x$$, người ta thống nhất một số quy ước rất tự nhiên: bỏ dấu nhân giữa số và chữ (viết $$8\,000x$$ thay cho $$8\,000 \cdot x$$), bỏ dấu nhân giữa các chữ (viết $$xy$$ thay cho $$x \cdot y$$), và viết $$-x$$ thay cho $$(-1) \cdot x$$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Biểu thức số và biểu thức đại số).**
- **Biểu thức số** là biểu thức chỉ gồm các số được nối với nhau bởi dấu các phép tính ($$+, -, \cdot, :$$, nâng lên luỹ thừa) và dấu ngoặc.
- **Biểu thức đại số** là biểu thức mà ngoài các số, dấu các phép tính, dấu ngoặc còn có thêm **các chữ đại diện cho số** (gọi là **biến số**, viết gọn là **biến**).
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc 1 (Tính giá trị của biểu thức đại số).** Để tính giá trị của một biểu thức đại số tại những giá trị cho trước của các biến, ta thực hiện theo hai bước:
1. **Thay** các giá trị cho trước của biến vào biểu thức (đặc biệt lưu ý bọc số âm hoặc phân số trong dấu ngoặc đơn trước khi nhân hoặc nâng lên luỹ thừa).
2. **Thực hiện** các phép tính theo đúng thứ tự (luỹ thừa $$\to$$ nhân, chia $$\to$$ cộng, trừ) để tìm kết quả cuối cùng.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Quên dấu ngoặc với số âm:** Khi thay $$x = -2$$ vào $$x^2$$, nhiều bạn viết nhầm thành $$-2^2 = -4$$. Cách viết đúng phải là $$(-2)^2 = 4$$, vì dấu bình phương tác động lên toàn bộ giá trị của $$x$$.
- **Nhầm lẫn thứ tự lời văn:** "Tổng bình phương của $$a$$ và $$b$$" là $$a^2 + b^2$$, khác hoàn toàn với "Bình phương của tổng $$a$$ và $$b$$" là $$(a + b)^2$$.
- **Quên điều kiện của biến ở mẫu:** Nếu biểu thức có dạng phân thức như $$\dfrac{10}{x - 2}$$, ta chỉ tính được giá trị khi mẫu số khác $$0$$, tức là $$x \neq 2$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Hãy phân loại các biểu thức sau và viết biểu thức đại số cho các tình huống:

1. Cho các biểu thức: $$A = 3^2 - 5 \cdot 2$$, $$B = 4x - 7$$, $$C = \dfrac{a + b}{2}$$, $$D = 12 : (3 + 1)$$.
   - **Biểu thức số:** $$A$$ và $$D$$ (chỉ chứa số và phép toán).
   - **Biểu thức đại số:** $$B$$ (biến $$x$$) và $$C$$ (biến $$a, b$$).

2. Viết biểu thức đại số biểu thị:
   - Tổng bình phương của $$a$$ và $$b$$: $$a^2 + b^2$$.
   - Bình phương của tổng $$a$$ và $$b$$: $$(a + b)^2$$.
   - Diện tích hình chữ nhật có chiều rộng là $$x\text{ (cm)}$$ và chiều dài hơn chiều rộng $$4\text{ cm}$$: chiều dài là $$x + 4\text{ (cm)}$$, nên diện tích là $$x(x + 4)\text{ (cm}^2\text{)}$$.
   - Tổng số tiền mua $$x$$ quyển vở giá $$8\,000$$ đồng/quyển và $$y$$ cây bút giá $$5\,000$$ đồng/cây: $$8\,000x + 5\,000y$$ (đồng).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Cho biểu thức $$P = 2x^2 - 3xy + 1$$. Tính giá trị của $$P$$ trong hai trường hợp:

1. Tại $$x = -2$$ và $$y = 3$$:
   Thay $$x = -2$$, $$y = 3$$ vào $$P$$ (đặt $$-2$$ trong ngoặc):

   $$P = 2 \cdot (-2)^2 - 3 \cdot (-2) \cdot 3 + 1 = 2 \cdot 4 - (-18) + 1 = 8 + 18 + 1 = 27.$$

2. Tại $$x = \dfrac{1}{2}$$ và $$y = -4$$:
   Thay $$x = \dfrac{1}{2}$$, $$y = -4$$ vào $$P$$:

   $$P = 2 \cdot \left(\dfrac{1}{2}\right)^2 - 3 \cdot \dfrac{1}{2} \cdot (-4) + 1 = 2 \cdot \dfrac{1}{4} - (-6) + 1 = \dfrac{1}{2} + 6 + 1 = \dfrac{15}{2} = 7{,}5.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Cho biểu thức $$M = \dfrac{x^2 - 4}{x + 1}$$.

1. Tính giá trị của $$M$$ tại $$x = -3$$:

   $$M = \dfrac{(-3)^2 - 4}{-3 + 1} = \dfrac{9 - 4}{-2} = \dfrac{5}{-2} = -2{,}5.$$

2. Vì sao không thể tính giá trị của $$M$$ tại $$x = -1$$?
   Khi thay $$x = -1$$ vào mẫu số, ta được $$-1 + 1 = 0$$. Vì phép chia cho $$0$$ không xác định nên biểu thức $$M$$ không có giá trị tại $$x = -1$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4.** Một vườn hoa hình chữ nhật có chiều dài $$a\text{ (m)}$$ và chiều rộng $$b\text{ (m)}$$. Người ta làm một lối đi rộng $$c\text{ (m)}$$ bao quanh phía ngoài vườn hoa đó.

1. Viết biểu thức đại số tính diện tích $$S$$ của phần lối đi.
   - Hình chữ nhật lớn (gồm cả vườn hoa và lối đi) có chiều dài $$a + 2c$$ và chiều rộng $$b + 2c$$.
   - Diện tích lối đi bằng diện tích hình chữ nhật lớn trừ đi diện tích vườn hoa:

   $$S = (a + 2c)(b + 2c) - ab.$$

2. Tính diện tích lối đi khi $$a = 10\text{ m}$$, $$b = 6\text{ m}$$, $$c = 1\text{ m}$$:

   $$S = (10 + 2 \cdot 1)(6 + 2 \cdot 1) - 10 \cdot 6 = 12 \cdot 8 - 60 = 96 - 60 = 36\text{ (m}^2\text{)}.$$
</div>

## Ứng dụng

Biểu thức đại số là công cụ nền tảng giúp mô tả các quy luật trong tự nhiên và đời sống:

- **Vật lí và Chuyển động:** Công thức tính quãng đường $$s = v \cdot t$$ giúp tính quãng đường đi được với mọi vận tốc $$v$$ và thời gian $$t$$; công thức đổi nhiệt độ từ độ Celsius sang độ Fahrenheit là $$F = 1{,}8C + 32$$.
- **Kinh tế và Mua sắm:** Một cửa hàng trực tuyến tính tổng tiền thanh toán theo công thức $$T = 0{,}85x + 15\,000$$ (đồng), trong đó $$x$$ là giá niêm yết của món hàng được giảm giá $$15\%$$ và $$15\,000$$ đồng là phí vận chuyển.
- **Lập trình máy tính:** Trong các ngôn ngữ lập trình như Scratch hay Python, khái niệm **biến** (`variable`) bắt nguồn trực tiếp từ biến số trong đại số — dùng tên chữ cái để lưu giữ điểm số trò chơi, thời gian đếm ngược hoặc tiền trong ví điện tử.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa sơ đồ thay giá trị vào biểu thức đại số]({{ site.baseurl }}/public/images/chapter22/ex_11_01_alg_expr.svg)

**Bài 1.** Tính giá trị của biểu thức $$K = 4x^2 - 5x + 3$$ tại $$x = -1$$ và tại $$x = \dfrac{1}{2}$$.

<details markdown="1">
<summary>Đáp án</summary>

- Tại $$x = -1$$: $$K = 4 \cdot (-1)^2 - 5 \cdot (-1) + 3 = 4 + 5 + 3 = 12$$.
- Tại $$x = \dfrac{1}{2}$$: $$K = 4 \cdot \left(\dfrac{1}{2}\right)^2 - 5 \cdot \dfrac{1}{2} + 3 = 4 \cdot \dfrac{1}{4} - \dfrac{5}{2} + 3 = 1 - 2{,}5 + 3 = 1{,}5$$.

</details>

**Bài 2.** Viết biểu thức đại số biểu thị:
a) Chu vi của một hình chữ nhật có chiều dài $$x\text{ (m)}$$ và chiều rộng $$y\text{ (m)}$$.
b) Quãng đường đi được của một ô tô chạy trong $$t$$ giờ với vận tốc $$55\text{ km/h}$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$C = 2(x + y)\text{ (m)}$$.
b) $$s = 55t\text{ (km)}$$.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Không cần tính cụ thể trước, hãy giải thích sự khác nhau giữa hai biểu thức $$2x^2$$ và $$(2x)^2$$, rồi kiểm tra lại bằng cách thay $$x = 3$$.

<details markdown="1">
<summary>Đáp án</summary>

- Trong $$2x^2$$, chỉ có $$x$$ được bình phương rồi mới nhân với $$2$$.
- Trong $$(2x)^2$$, cả cụm $$2x$$ được bình phương: $$(2x)^2 = 2x \cdot 2x = 4x^2$$.
- Khi $$x = 3$$: $$2x^2 = 2 \cdot 3^2 = 18$$, còn $$(2x)^2 = (2 \cdot 3)^2 = 6^2 = 36$$.

</details>

**Bài 4.** Cho biểu thức $$H = \dfrac{x + 5}{2x - 6}$$. Với giá trị nào của $$x$$ thì biểu thức $$H$$ không tính được giá trị?

<details markdown="1">
<summary>Đáp án</summary>

Biểu thức $$H$$ không tính được giá trị khi mẫu số bằng $$0$$, tức là $$2x - 6 = 0 \implies 2x = 6 \implies x = 3$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Chứng minh rằng giá trị của biểu thức $$A = 2(x + 3) - 2x + 5$$ không phụ thuộc vào giá trị của biến $$x$$.

<details markdown="1">
<summary>Đáp án</summary>

Áp dụng tính chất phân phối của phép nhân đối với phép cộng:

$$A = 2x + 6 - 2x + 5 = (2x - 2x) + (6 + 5) = 11.$$

Vì kết quả luôn bằng $$11$$ với mọi $$x$$ nên giá trị của $$A$$ không phụ thuộc vào biến $$x$$.

</details>

**Bài 6.** Tìm giá trị nhỏ nhất của biểu thức $$B = (x - 1)^2 + 4$$ và cho biết giá trị đó đạt được khi $$x$$ bằng bao nhiêu.

<details markdown="1">
<summary>Đáp án</summary>

Vì bình phương của một số bất kì luôn lớn hơn hoặc bằng $$0$$, ta có $$(x - 1)^2 \ge 0$$ với mọi $$x$$.
Suy ra $$B = (x - 1)^2 + 4 \ge 0 + 4 = 4$$.
Dấu bằng xảy ra khi $$x - 1 = 0 \implies x = 1$$.
Vậy giá trị nhỏ nhất của $$B$$ là $$4$$, đạt được tại $$x = 1$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Khi tính giá trị biểu thức $$E = x^2 - 2x$$ tại $$x = -3$$, bạn Minh viết:
"$$E = -3^2 - 2 \cdot (-3) = -9 + 6 = -3$$."
Hãy chỉ ra chỗ sai của bạn Minh và sửa lại cho đúng.

<details markdown="1">
<summary>Đáp án</summary>

Bạn Minh sai ở bước thay $$x = -3$$ vào $$x^2$$: bạn không đặt $$-3$$ trong ngoặc nên tính $$-3^2 = -9$$ thay vì $$(-3)^2 = 9$$.
Cách tính đúng: $$E = (-3)^2 - 2 \cdot (-3) = 9 + 6 = 15$$.

</details>

**Bài 8.** So sánh giá trị của $$(a + b)^2$$ và $$a^2 + b^2$$ khi $$a$$ và $$b$$ đều là các số dương. Chúng có bao giờ bằng nhau khi $$a, b > 0$$ không?

<details markdown="1">
<summary>Đáp án</summary>

Ta có $$(a + b)^2 = (a + b)(a + b) = a^2 + 2ab + b^2$$.
Vì $$a > 0$$ và $$b > 0$$ nên $$2ab > 0$$, suy ra $$(a + b)^2 > a^2 + b^2$$.
Do đó, khi $$a, b > 0$$, hai biểu thức này không bao giờ bằng nhau.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 9.** Trong toán học, đẳng thức $$x = x + 1$$ không có số $$x$$ nào thoả mãn. Nhưng trong ngôn ngữ lập trình Python hay Scratch, câu lệnh `x = x + 1` lại xuất hiện rất thường xuyên! Hãy tìm hiểu sự khác nhau về ý nghĩa của dấu `=` giữa đại số và lập trình.

**Bài 10.** Dùng các que diêm để xếp thành một dãy $$n$$ hình vuông nối liền nhau trên một hàng ngang (hình vuông đầu tiên cần $$4$$ que diêm, mỗi hình vuông tiếp theo dùng chung $$1$$ cạnh nên chỉ cần thêm $$3$$ que diêm). Hãy thử lập bảng đếm số que diêm khi $$n = 1, 2, 3, 4$$, từ đó tìm ra biểu thức đại số tính số que diêm theo $$n$$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Viết biểu thức đại số biểu thị diện tích của một hình thang có hai đáy là $$a, b$$ và chiều cao $$h$$.

<details markdown="1">
<summary>Đáp án</summary>

$$S = \dfrac{(a + b)h}{2}$$.

</details>

**Bài tập 2 (Thông hiểu).** Tính giá trị của biểu thức $$A = 3x - 5y + 2$$ tại $$x = \dfrac{1}{3}$$ và $$y = -1$$.

<details markdown="1">
<summary>Đáp án</summary>

$$A = 3 \cdot \dfrac{1}{3} - 5 \cdot (-1) + 2 = 1 + 5 + 2 = 8$$.

</details>

**Bài tập 3 (Vận dụng).** Nhiệt độ theo độ Fahrenheit ($$F$$) và độ Celsius ($$C$$) liên hệ qua công thức $$F = 1{,}8C + 32$$. Hỏi khi nhiệt kế báo $$35^\circ\text{C}$$ thì tương ứng với bao nhiêu độ $$F$$?

<details markdown="1">
<summary>Đáp án</summary>

Thay $$C = 35$$: $$F = 1{,}8 \cdot 35 + 32 = 63 + 32 = 95^\circ\text{F}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Biểu thức đại số** dùng các chữ cái (biến) để đại diện cho những con số có thể thay đổi, giúp khái quát hoá các quy luật toán học và thực tế.
- **Quy tắc thay số:** Khi thay giá trị âm hoặc phân số vào biến có số mũ hoặc phép nhân, luôn bọc giá trị đó trong dấu ngoặc đơn (ví dụ `(-2)^2`).
- Luôn kiểm tra điều kiện xác định của biến nếu biểu thức có phép chia (mẫu số phải khác $$0$$).
</div>
