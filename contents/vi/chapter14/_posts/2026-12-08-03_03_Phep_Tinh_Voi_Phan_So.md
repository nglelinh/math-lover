---
layout: post
title: "Phép tính với phân số"
chapter: '14'
order: 3
lang: vi
categories:
- chapter14
lesson_type: required
excerpt: "Cộng, trừ, nhân, chia phân số qua hình ảnh thanh chia đều và hai bài toán cơ bản về phân số."
---

Mẹ mua một chiếc bánh pizza cắt thành $$2$$ phần bằng nhau và một chiếc bánh khác giống hệt nhưng cắt thành $$3$$ phần bằng nhau. Bạn ăn $$1$$ miếng ở bánh thứ nhất ($$\tfrac{1}{2}$$ chiếc) và em ăn $$1$$ miếng ở bánh thứ hai ($$\tfrac{1}{3}$$ chiếc). Rõ ràng ta **không thể** cộng thẳng $$1 + 1 = 2$$ rồi chia $$2 + 3 = 5$$, vì hai miếng bánh có kích thước khác nhau.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- thực hiện thành thạo phép cộng, trừ, nhân, chia phân số (cả phân số âm và phân số dương);
- vận dụng tính chất giao hoán, kết hợp, phân phối để tính nhanh, tính hợp lí;
- giải hai bài toán cơ bản về phân số trong đời sống (tìm giá trị phân số của một số và tìm một số biết giá trị phân số của nó).

</div>

## Bài toán mở đầu

Trong buổi dã ngoại, cả nhóm mang theo một bình nước lớn. Buổi sáng cả nhóm uống hết $$\dfrac{1}{2}$$ bình, buổi trưa uống thêm $$\dfrac{1}{3}$$ bình nữa. Một bạn tính nhẩm tổng lượng nước đã uống bằng cách cộng tử với tử, mẫu với mẫu: $$\dfrac{1 + 1}{2 + 3} = \dfrac{2}{5}$$ bình! Chỉ cần nhìn qua cũng thấy vô lí, vì riêng buổi sáng đã uống $$\dfrac{1}{2} = 0{,}5$$ bình mà tổng cả hai buổi lại nhỏ hơn $$\dfrac{1}{2}$$ (do $$\dfrac{2}{5} = 0{,}4$$).

**Câu hỏi:** Tại sao phép cộng phân số đòi hỏi phải quy đồng mẫu trước, trong khi phép nhân và phép chia lại có quy tắc hoàn toàn khác?

## Trực giác và Khám phá

Phép cộng và phép trừ phân số thực chất là **ghép hoặc bớt các phần có cùng kích thước**. Nếu một miếng có kích thước $$\dfrac{1}{2}$$ và miếng kia có kích thước $$\dfrac{1}{3}$$, ta phải cắt lại cả hai về cùng đơn vị $$\dfrac{1}{6}$$: nửa cái bánh thành $$\dfrac{3}{6}$$ và một phần ba thành $$\dfrac{2}{6}$$, ghép lại được $$\dfrac{5}{6}$$.

Hãy chọn hai phân số ở minh họa dưới đây, rồi bấm **Quy đồng mẫu chung** để quan sát hai thanh được chia lại thành các ô bằng nhau trước khi ghép vào thanh tổng:

{% include interactive-frame.html path="interactives/chapter14/fraction-bar.html" title="Minh hoạ: Cộng hai phân số bằng thanh chia" description="Chọn tử và mẫu của hai phân số rồi bấm Quy đồng mẫu chung để quan sát." height="390px" %}

Trái lại, phép nhân $$\dfrac{a}{b} \cdot \dfrac{c}{d}$$ không ghép hai miếng bánh rời nhau mà trả lời câu hỏi: *"Lấy $$\dfrac{a}{b}$$ của một phần $$\dfrac{c}{d}$$ thì được bao nhiêu?"* Chẳng hạn, lấy $$\dfrac{1}{2}$$ của $$\dfrac{1}{3}$$ chiếc bánh nghĩa là chia đôi miếng $$\dfrac{1}{3}$$ đó, ta nhận được một miếng nhỏ bằng $$\dfrac{1}{6}$$ cả chiếc bánh — đúng bằng $$\dfrac{1 \cdot 1}{2 \cdot 3}$$. Còn phép chia $$\dfrac{3}{4} : \dfrac{1}{8}$$ hỏi xem một phần $$\dfrac{3}{4}$$ chứa được bao nhiêu mảnh cỡ $$\dfrac{1}{8}$$: vì mỗi đơn vị chứa $$8$$ mảnh $$\dfrac{1}{8}$$, nên $$\dfrac{3}{4}$$ chứa $$\dfrac{3}{4} \cdot 8 = 6$$ mảnh. Đó chính là lí do chia cho một phân số lại biến thành nhân với phân số nghịch đảo.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Quy tắc 1 (Cộng, trừ hai phân số).**

1. **Cùng mẫu:** $$\dfrac{a}{m} + \dfrac{b}{m} = \dfrac{a + b}{m}$$ và $$\dfrac{a}{m} - \dfrac{b}{m} = \dfrac{a - b}{m}$$ (với $$m \neq 0$$).
2. **Khác mẫu:** Quy đồng về cùng một mẫu dương chung $$m$$, rồi cộng hoặc trừ các tử số và giữ nguyên mẫu chung.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Tính chất phép cộng và phép nhân phân số.** Tương tự số nguyên, phép cộng và phép nhân phân số đều có tính chất **giao hoán**, **kết hợp**, cộng với $$0$$, nhân với $$1$$, và **tính chất phân phối** của phép nhân đối với phép cộng:

$$\dfrac{a}{b} \cdot \left(\dfrac{c}{d} + \dfrac{e}{f}\right) = \dfrac{a}{b} \cdot \dfrac{c}{d} + \dfrac{a}{b} \cdot \dfrac{e}{f}.$$

Nhờ các tính chất này, ta có thể nhóm các phân số cùng mẫu hoặc đặt thừa số chung để tính hợp lí.
</div>

<div class="textbook-definition" markdown="1">
**Quy tắc 2 (Nhân và chia hai phân số).**

- **Phép nhân:** $$\dfrac{a}{b} \cdot \dfrac{c}{d} = \dfrac{a \cdot c}{b \cdot d}$$ (với $$b, d \neq 0$$).
- **Phân số nghịch đảo:** Hai số gọi là *nghịch đảo* của nhau nếu tích của chúng bằng $$1$$. Phân số nghịch đảo của $$\dfrac{c}{d}$$ ($$c, d \neq 0$$) là $$\dfrac{d}{c}$$.
- **Phép chia:** $$\dfrac{a}{b} : \dfrac{c}{d} = \dfrac{a}{b} \cdot \dfrac{d}{c} = \dfrac{a \cdot d}{b \cdot c}$$ (với $$b, c, d \neq 0$$).
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc 3 (Hai bài toán cơ bản về phân số).**

1. **Tìm giá trị phân số của một số cho trước:** Muốn tìm $$\dfrac{m}{n}$$ của số $$a$$, ta tính $$a \cdot \dfrac{m}{n}$$.
2. **Tìm một số biết giá trị phân số của nó:** Muốn tìm một số biết $$\dfrac{m}{n}$$ của nó bằng $$b$$ ($$m, n \neq 0$$), ta tính $$b : \dfrac{m}{n}$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Cộng tử với tử, mẫu với mẫu:** $$\dfrac{1}{2} + \dfrac{1}{3} \neq \dfrac{2}{5}$$. Luôn phải quy đồng mẫu trước khi cộng hoặc trừ.
- **Nhầm thứ tự nghịch đảo khi chia:** Trong phép chia $$\dfrac{a}{b} : \dfrac{c}{d}$$, chỉ nghịch đảo *số chia* $$\dfrac{c}{d}$$, giữ nguyên số bị chia $$\dfrac{a}{b}$$.
- **Nhầm lẫn giữa hai bài toán cơ bản:** Khi đề bài cho *tổng thể* và hỏi *một phần*, ta dùng phép **nhân**. Khi đề bài cho *một phần* và hỏi *tổng thể ban đầu*, ta dùng phép **chia**.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Cộng và trừ phân số âm dương).** Tính $$\dfrac{1}{2} + \dfrac{1}{3}$$ và $$\dfrac{-5}{6} - \dfrac{1}{4}$$.

- Với $$\dfrac{1}{2} + \dfrac{1}{3}$$: chọn mẫu chung $$\operatorname{BCNN}(2, 3) = 6$$. Ta có:
  $$\dfrac{1}{2} + \dfrac{1}{3} = \dfrac{3}{6} + \dfrac{2}{6} = \dfrac{5}{6}.$$
- Với $$\dfrac{-5}{6} - \dfrac{1}{4}$$: chọn mẫu chung $$\operatorname{BCNN}(6, 4) = 12$$. Ta có:
  $$\dfrac{-5}{6} - \dfrac{1}{4} = \dfrac{-10}{12} - \dfrac{3}{12} = \dfrac{-13}{12}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính hợp lí bằng tính chất phân phối).** Tính giá trị biểu thức:

$$A = \dfrac{3}{7} \cdot \dfrac{5}{11} + \dfrac{3}{7} \cdot \dfrac{6}{11} - \dfrac{3}{7}.$$

Viết $$\dfrac{3}{7} = \dfrac{3}{7} \cdot 1$$ rồi đặt $$\dfrac{3}{7}$$ làm thừa số chung:

$$A = \dfrac{3}{7} \cdot \left(\dfrac{5}{11} + \dfrac{6}{11} - 1\right) = \dfrac{3}{7} \cdot (1 - 1) = \dfrac{3}{7} \cdot 0 = 0.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Nhân, chia kết hợp thứ tự thực hiện phép tính).** Tính:

$$M = \left(\dfrac{5}{4} - \dfrac{1}{2}\right) : \dfrac{-3}{8}.$$

Thực hiện phép trừ trong ngoặc trước, sau đó đổi phép chia thành nhân nghịch đảo:

$$M = \left(\dfrac{5}{4} - \dfrac{2}{4}\right) \cdot \dfrac{8}{-3} = \dfrac{3}{4} \cdot \dfrac{-8}{3} = \dfrac{3 \cdot (-8)}{4 \cdot 3} = -2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Hai bài toán cơ bản về phân số).**

1. Một cuốn sách giá $$60\,000$$ đồng đang được giảm $$\dfrac{1}{4}$$ giá bìa. Số tiền được giảm là $$60\,000 \cdot \dfrac{1}{4} = 15\,000$$ đồng, nên giá bán còn $$60\,000 - 15\,000 = 45\,000$$ đồng.
2. Bạn Minh đi bộ được $$600\text{ m}$$, chiếm $$\dfrac{3}{5}$$ quãng đường từ nhà tới trường. Độ dài cả quãng đường là:
   $$600 : \dfrac{3}{5} = 600 \cdot \dfrac{5}{3} = 1000\text{ m} = 1\text{ km}.$$
</div>

## Ứng dụng

- **Quản lí quỹ thời gian trong ngày:** Một học sinh dành $$\dfrac{1}{3}$$ ngày để ngủ, $$\dfrac{1}{4}$$ ngày để học ở trường và $$\dfrac{1}{8}$$ ngày để tự học ở nhà. Tổng thời gian cho ba hoạt động này chiếm $$\dfrac{1}{3} + \dfrac{1}{4} + \dfrac{1}{8} = \dfrac{8 + 6 + 3}{24} = \dfrac{17}{24}$$ ngày (tức $$17$$ giờ), còn lại $$7$$ giờ cho ăn uống, di chuyển và giải trí.
- **Điều chỉnh công thức nấu ăn:** Nếu công thức gốc cho $$4$$ người cần $$\dfrac{3}{4}$$ lít nước dùng, để nấu cho $$6$$ người (gấp $$\dfrac{6}{4} = \dfrac{3}{2}$$ lần), ta cần $$\dfrac{3}{4} \cdot \dfrac{3}{2} = \dfrac{9}{8} = 1\dfrac{1}{8}$$ lít nước dùng.
- **Đọc tiến độ dự án hoặc tải tệp:** Khi thanh tải xuống báo đã hoàn thành $$\dfrac{2}{5}$$ dung lượng và tương ứng với $$240\text{ MB}$$, ta biết ngay tổng dung lượng tệp là $$240 : \dfrac{2}{5} = 600\text{ MB}$$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa cộng, nhân, chia phân số]({{ site.baseurl }}/public/images/chapter14/ex_03_03_frac_ops.svg)

Tính giá trị các biểu thức sau (rút gọn kết quả về phân số tối giản):

1. $$\dfrac{-3}{8} + \dfrac{5}{12}$$
2. $$\dfrac{-9}{14} \cdot \dfrac{7}{-15}$$
3. $$\dfrac{5}{6} : \dfrac{-10}{9}$$

<details markdown="1">
<summary>Đáp án</summary>

1. $$\dfrac{-3}{8} + \dfrac{5}{12} = \dfrac{-9}{24} + \dfrac{10}{24} = \dfrac{1}{24}$$.
2. $$\dfrac{-9}{14} \cdot \dfrac{7}{-15} = \dfrac{(-9) \cdot 7}{14 \cdot (-15)} = \dfrac{3 \cdot 1}{2 \cdot 5} = \dfrac{3}{10}$$.
3. $$\dfrac{5}{6} : \dfrac{-10}{9} = \dfrac{5}{6} \cdot \dfrac{-9}{10} = \dfrac{5 \cdot (-9)}{6 \cdot 10} = \dfrac{-3}{4}$$.

</details>

### Bậc 2: Hiểu khái niệm

1. Tìm số nghịch đảo của các số sau: $$\dfrac{-5}{7}$$; $$\; -4$$; $$\; 1\dfrac{2}{3}$$. Số $$0$$ có số nghịch đảo không? Vì sao?
2. Khi nhân một số dương với một phân số dương nhỏ hơn $$1$$, kết quả thu được lớn hơn hay nhỏ hơn số ban đầu? Còn khi chia cho một phân số dương nhỏ hơn $$1$$ thì sao?

<details markdown="1">
<summary>Đáp án</summary>

1. Số nghịch đảo của $$\dfrac{-5}{7}$$ là $$\dfrac{-7}{5}$$; của $$-4 = \dfrac{-4}{1}$$ là $$\dfrac{-1}{4}$$; của $$1\dfrac{2}{3} = \dfrac{5}{3}$$ là $$\dfrac{3}{5}$$. Số $$0$$ không có số nghịch đảo vì không có số nào nhân với $$0$$ để bằng $$1$$.
2. Khi nhân một số dương với phân số nhỏ hơn $$1$$, kết quả **nhỏ hơn** số ban đầu (chỉ lấy một phần). Khi chia cho phân số dương nhỏ hơn $$1$$, ta đang nhân với nghịch đảo lớn hơn $$1$$, nên kết quả **lớn hơn** số ban đầu.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Tính hợp lí tổng $$S = \dfrac{1}{1 \cdot 2} + \dfrac{1}{2 \cdot 3} + \dfrac{1}{3 \cdot 4} + \dots + \dfrac{1}{9 \cdot 10}$$.
2. Một cửa hàng bán một chiếc áo với giá $$240\,000$$ đồng sau khi đã giảm $$\dfrac{1}{5}$$ giá niêm yết. Hỏi giá niêm yết ban đầu của chiếc áo là bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

1. Nhận xét $$\dfrac{1}{n(n+1)} = \dfrac{1}{n} - \dfrac{1}{n+1}$$. Do đó:
   $$S = \left(1 - \dfrac{1}{2}\right) + \left(\dfrac{1}{2} - \dfrac{1}{3}\right) + \left(\dfrac{1}{3} - \dfrac{1}{4}\right) + \dots + \left(\dfrac{1}{9} - \dfrac{1}{10}\right) = 1 - \dfrac{1}{10} = \dfrac{9}{10}.$$
2. Giá sau khi giảm chiếm $$1 - \dfrac{1}{5} = \dfrac{4}{5}$$ giá niêm yết. Giá niêm yết ban đầu là:
   $$240\,000 : \dfrac{4}{5} = 240\,000 \cdot \dfrac{5}{4} = 300\,000\text{ (đồng)}.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

Để tính $$P = \dfrac{3}{4} : \left(\dfrac{1}{2} + \dfrac{1}{4}\right)$$, bạn Lan viết:

$$P = \dfrac{3}{4} : \dfrac{1}{2} + \dfrac{3}{4} : \dfrac{1}{4} = \dfrac{3}{2} + 3 = \dfrac{9}{2}.$$

Bạn Lan đã áp dụng nhầm tính chất gì? Hãy tính lại giá trị đúng của $$P$$.

<details markdown="1">
<summary>Đáp án</summary>

Bạn Lan đã áp dụng nhầm tính chất phân phối của phép nhân cho **phép chia từ bên trái** — phép chia *không* có tính chất phân phối dạng $$a : (b + c) = a : b + a : c$$.

Cách tính đúng: $$P = \dfrac{3}{4} : \left(\dfrac{2}{4} + \dfrac{1}{4}\right) = \dfrac{3}{4} : \dfrac{3}{4} = 1$$.

</details>

### Bậc 5: Khám phá mở rộng

1. Ba người cùng góp vốn mở một quán trà sữa nhỏ. Người thứ nhất góp $$\dfrac{1}{3}$$ tổng số vốn, người thứ hai góp $$\dfrac{2}{5}$$ tổng số vốn, người thứ ba góp phần còn lại là $$40$$ triệu đồng. Hỏi tổng số vốn của cả ba người là bao nhiêu và mỗi người thứ nhất, thứ hai góp bao nhiêu tiền?
2. Có hay không hai phân số dương có tổng bằng tích của chúng? Hãy thử lấy ví dụ với hai phân số cùng tử hoặc cùng mẫu.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính: $$\dfrac{2}{5} + \dfrac{3}{10}$$ và $$\dfrac{4}{9} : \dfrac{2}{3}$$.

<details markdown="1">
<summary>Đáp án</summary>

- $$\dfrac{2}{5} + \dfrac{3}{10} = \dfrac{4}{10} + \dfrac{3}{10} = \dfrac{7}{10}$$.
- $$\dfrac{4}{9} : \dfrac{2}{3} = \dfrac{4}{9} \cdot \dfrac{3}{2} = \dfrac{12}{18} = \dfrac{2}{3}$$.

</details>

**Bài tập 2 (Thông hiểu).** Tính hợp lí giá trị biểu thức:

$$B = \dfrac{-5}{9} \cdot \dfrac{4}{13} + \dfrac{-5}{9} \cdot \dfrac{9}{13} + \dfrac{5}{9}.$$

<details markdown="1">
<summary>Đáp án</summary>

$$B = \dfrac{-5}{9} \cdot \left(\dfrac{4}{13} + \dfrac{9}{13}\right) + \dfrac{5}{9} = \dfrac{-5}{9} \cdot 1 + \dfrac{5}{9} = 0.$$

</details>

**Bài tập 3 (Vận dụng).** Một bể nước đang chứa $$1200$$ lít nước, chiếm $$\dfrac{3}{4}$$ dung tích của bể. Cần bơm thêm bao nhiêu lít nước nữa thì đầy bể?

<details markdown="1">
<summary>Đáp án</summary>

Dung tích toàn phần của bể là: $$1200 : \dfrac{3}{4} = 1600$$ (lít).
Lượng nước cần bơm thêm để đầy bể là: $$1600 - 1200 = 400$$ (lít).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Cộng, trừ phân số khác mẫu phải quy đồng mẫu dương chung trước rồi mới cộng, trừ tử số.
- Nhân phân số lấy tử nhân tử, mẫu nhân mẫu; chia phân số là nhân với phân số nghịch đảo của số chia.
- Vận dụng linh hoạt tính chất giao hoán, kết hợp và phân phối để nhóm các phân số thuận lợi khi tính toán.
- Muốn tìm $$\dfrac{m}{n}$$ của $$a$$ ta tính $$a \cdot \dfrac{m}{n}$$; muốn tìm một số khi biết $$\dfrac{m}{n}$$ của nó bằng $$b$$ ta tính $$b : \dfrac{m}{n}$$.
</div>
