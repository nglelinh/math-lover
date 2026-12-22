---
layout: post
title: "Tỉ số lượng giác của góc nhọn"
chapter: '39'
order: 1
lang: vi
categories:
- chapter39
lesson_type: required
excerpt: "Định nghĩa sin, cos, tan, cot của góc nhọn trong tam giác vuông, bảng giá trị góc đặc biệt và tính chất hai góc phụ nhau."
---

Một tam giác vuông có một góc nhọn $$30^\circ$$ dù vẽ to bằng cả sân trường hay nhỏ bằng đầu ngón tay thì tỉ số giữa cạnh đối và cạnh huyền luôn bằng đúng $$\dfrac{1}{2}$$ (vì mọi tam giác vuông có góc $$30^\circ$$ đều đồng dạng với nhau!). Bốn tỉ số bất biến gắn với mỗi góc nhọn đó được gọi là **tỉ số lượng giác của góc nhọn** — nền tảng để đo đạc chiều cao, khoảng cách và góc nghiêng trong thực tế.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- định nghĩa đúng $$\sin\alpha$$, $$\cos\alpha$$, $$\tan\alpha$$, $$\cot\alpha$$ của một góc nhọn $$\alpha$$ theo ba cạnh **đối, kề, huyền** trong tam giác vuông;
- giải thích được vì sao tỉ số lượng giác chỉ phụ thuộc vào độ lớn góc $$\alpha$$ mà không phụ thuộc kích thước tam giác;
- ghi nhớ và vận dụng bảng giá trị lượng giác của các góc đặc biệt $$30^\circ, 45^\circ, 60^\circ$$;
- chứng minh và áp dụng tính chất **hai góc phụ nhau** cùng các hệ thức cơ bản như $$\sin^2\alpha + \cos^2\alpha = 1$$, $$\tan\alpha \cdot \cot\alpha = 1$$.

</div>

## Bài toán mở đầu

Từ thời Hy Lạp cổ đại, các nhà thiên văn học và trắc địa đã muốn đo khoảng cách đến những nơi con người không thể đặt chân tới như đỉnh núi cao hay Mặt Trăng. Khi dựng một chiếc cọc thẳng đứng trên mặt đất lúc ánh nắng chiếu xuống tạo góc $$30^\circ$$ so với mặt đất, người ta nhận thấy một điều kỳ lạ: dù chiếc cọc cao $$1\text{ m}$$, $$2\text{ m}$$ hay $$10\text{ m}$$, chiều dài của tia nắng từ đỉnh cọc xuống đầu bóng luôn dài gấp đúng $$2$$ lần chiều cao cọc!

Điều này có nghĩa là chỉ cần biết **góc nhọn** $$\alpha$$ của một tam giác vuông, ta đã biết trước tỉ lệ giữa các cặp cạnh của nó mà không cần biết tam giác đó to hay nhỏ đến đâu.

**Câu hỏi:** Tại sao mọi tam giác vuông có cùng góc nhọn $$\alpha$$ đều cho ra cùng một giá trị cho các tỉ số giữa cạnh đối, cạnh kề và cạnh huyền, và bốn tỉ số đó có mối liên hệ nào với nhau?

## Trực giác và Khám phá

Hãy xét hai tam giác vuông bất kì $$\triangle ABC$$ và $$\triangle A'B'C'$$ cùng có $$\widehat{A} = \widehat{A'} = 90^\circ$$ và $$\widehat{B} = \widehat{B'} = \alpha$$. Theo trường hợp đồng dạng góc – góc ($$\text{g.g}$$), hai tam giác vuông này luôn đồng dạng với nhau. Do đó, tỉ số giữa hai cạnh tương ứng luôn bằng nhau:

$$\dfrac{AC}{BC} = \dfrac{A'C'}{B'C'}, \qquad \dfrac{AB}{BC} = \dfrac{A'B'}{B'C'}, \qquad \dfrac{AC}{AB} = \dfrac{A'C'}{A'B'}.$$

Nói cách khác, khi ta phóng to hay thu nhỏ tam giác vuông mà giữ nguyên góc nhọn $$\alpha$$, các tỉ số cạnh **không hề thay đổi** — chúng là "dấu vân tay" riêng của góc $$\alpha$$.

Để gọi tên bốn tỉ số này cho gọn, ta quy ước đứng tại góc nhọn $$\alpha$$ để nhìn ba cạnh của tam giác vuông:
- **Cạnh huyền:** cạnh đối diện với góc vuông (dài nhất).
- **Cạnh đối:** cạnh nằm đối diện với góc $$\alpha$$.
- **Cạnh kề:** cạnh góc vuông còn lại, nằm ngay sát góc $$\alpha$$.

Từ đó ta nhận ra ngay ba trực giác quan trọng:
1. Vì cạnh huyền luôn lớn hơn mỗi cạnh góc vuông nên $$\sin\alpha$$ và $$\cos\alpha$$ của góc nhọn **luôn nằm giữa $$0$$ và $$1$$**.
2. Khi góc $$\alpha$$ tăng dần từ $$0^\circ$$ lên gần $$90^\circ$$, cạnh đối dài ra còn cạnh kề ngắn lại, nên $$\sin\alpha$$ và $$\tan\alpha$$ **tăng dần**, trong khi $$\cos\alpha$$ và $$\cot\alpha$$ **giảm dần**.
3. Trong cùng một tam giác vuông $$ABC$$ vuông tại $$A$$, hai góc nhọn $$B$$ và $$C$$ phụ nhau ($$B + C = 90^\circ$$). Điều thú vị là **cạnh đối của góc $$B$$ chính là cạnh kề của góc $$C$$**, và ngược lại! Vì vậy $$\sin B$$ tự động bằng $$\cos C$$, và $$\tan B$$ tự động bằng $$\cot C$$.

Hãy bấm **Chạy tự động** hoặc kéo thanh trượt góc $$\alpha$$ trong mô hình tương tác dưới đây để quan sát trực quan sự biến thiên của bốn tỉ số lượng giác:

{% include interactive-frame.html path="interactives/chapter39/right-triangle-trig.html" title="Minh hoạ: Tỉ số lượng giác của góc nhọn" description="Quan sát tam giác vuông biến đổi theo góc α và các thanh tỉ số sin, cos, tan." height="450px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tỉ số lượng giác của góc nhọn $$\alpha$$).**
Cho góc nhọn $$\alpha$$ ($$0^\circ < \alpha < 90^\circ$$). Dựng một tam giác vuông có một góc nhọn bằng $$\alpha$$. Khi đó:

- Tỉ số giữa cạnh đối và cạnh huyền gọi là **$$\sin$$** của góc $$\alpha$$, kí hiệu $$\sin\alpha$$:
  $$\sin\alpha = \dfrac{\text{Cạnh đối}}{\text{Cạnh huyền}}.$$
- Tỉ số giữa cạnh kề và cạnh huyền gọi là **$$\cos$$** (côsin) của góc $$\alpha$$, kí hiệu $$\cos\alpha$$:
  $$\cos\alpha = \dfrac{\text{Cạnh kề}}{\text{Cạnh huyền}}.$$
- Tỉ số giữa cạnh đối và cạnh kề gọi là **$$\tan$$** (tang) của góc $$\alpha$$, kí hiệu $$\tan\alpha$$:
  $$\tan\alpha = \dfrac{\text{Cạnh đối}}{\text{Cạnh kề}}.$$
- Tỉ số giữa cạnh kề và cạnh đối gọi là **$$\cot$$** (côtang) của góc $$\alpha$$, kí hiệu $$\cot\alpha$$:
  $$\cot\alpha = \dfrac{\text{Cạnh kề}}{\text{Cạnh đối}}.$$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter39/28_01_ti_so_luong_giac.svg' | relative_url }}" alt="Tỉ số lượng giác của góc nhọn alpha" style="max-width:410px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Tỉ số lượng giác của hai góc phụ nhau).**
Nếu hai góc nhọn $$\alpha$$ và $$\beta$$ phụ nhau ($$\alpha + \beta = 90^\circ$$) thì:

$$\sin\alpha = \cos\beta, \qquad \cos\alpha = \sin\beta, \qquad \tan\alpha = \cot\beta, \qquad \cot\alpha = \tan\beta.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xét $$\triangle ABC$$ vuông tại $$A$$ có $$\widehat{B} = \alpha$$ và $$\widehat{C} = \beta$$ (suy ra $$\alpha + \beta = 90^\circ$$). Với góc $$B$$, cạnh đối là $$AC$$ và cạnh kề là $$AB$$; còn với góc $$C$$, cạnh đối lại là $$AB$$ và cạnh kề là $$AC$$. Do đó:

$$\sin\alpha = \dfrac{AC}{BC} = \cos\beta, \qquad \cos\alpha = \dfrac{AB}{BC} = \sin\beta,$$

$$\tan\alpha = \dfrac{AC}{AB} = \cot\beta, \qquad \cot\alpha = \dfrac{AB}{AC} = \tan\beta. \quad \blacksquare$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Các hệ thức lượng giác cơ bản).**
Với mọi góc nhọn $$\alpha$$ ($$0^\circ < \alpha < 90^\circ$$), ta luôn có:

1. $$0 < \sin\alpha < 1$$ và $$0 < \cos\alpha < 1$$.
2. $$\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha}$$, $$\;\cot\alpha = \dfrac{\cos\alpha}{\sin\alpha}$$, suy ra $$\tan\alpha \cdot \cot\alpha = 1$$.
3. $$\sin^2\alpha + \cos^2\alpha = 1$$.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xét tam giác vuông có hai cạnh góc vuông $$a$$ (đối), $$b$$ (kề) và cạnh huyền $$c$$.
- Theo định lí Pythagore, $$a^2 + b^2 = c^2$$. Chia cả hai vế cho $$c^2 > 0$$, ta được:
  $$\sin^2\alpha + \cos^2\alpha = \left(\dfrac{a}{c}\right)^2 + \left(\dfrac{b}{c}\right)^2 = \dfrac{a^2 + b^2}{c^2} = \dfrac{c^2}{c^2} = 1.$$
- Ngoài ra, $$\dfrac{\sin\alpha}{\cos\alpha} = \dfrac{a/c}{b/c} = \dfrac{a}{b} = \tan\alpha$$ và $$\tan\alpha \cdot \cot\alpha = \dfrac{a}{b} \cdot \dfrac{b}{a} = 1$$. $$\blacksquare$$
</div>

Bảng giá trị lượng giác của các góc đặc biệt $$30^\circ, 45^\circ, 60^\circ$$:

| $$\alpha$$ | $$30^\circ$$ | $$45^\circ$$ | $$60^\circ$$ |
| :--- | :---: | :---: | :---: |
| $$\sin\alpha$$ | $$\dfrac{1}{2}$$ | $$\dfrac{\sqrt{2}}{2}$$ | $$\dfrac{\sqrt{3}}{2}$$ |
| $$\cos\alpha$$ | $$\dfrac{\sqrt{3}}{2}$$ | $$\dfrac{\sqrt{2}}{2}$$ | $$\dfrac{1}{2}$$ |
| $$\tan\alpha$$ | $$\dfrac{\sqrt{3}}{3}$$ | $$1$$ | $$\sqrt{3}$$ |
| $$\cot\alpha$$ | $$\sqrt{3}$$ | $$1$$ | $$\dfrac{\sqrt{3}}{3}$$ |

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Nhầm cạnh đối và cạnh kề khi đổi góc:** Cạnh đối của góc $$B$$ là $$AC$$, nhưng cạnh đối của góc $$C$$ lại là $$AB$$. Luôn xác định rõ đang xét góc nhọn nào trước khi lập tỉ số.
- **Hiểu nhầm kí hiệu bình phương:** $$\sin^2\alpha$$ có nghĩa là $$(\sin\alpha)^2$$ (lấy giá trị $$\sin\alpha$$ rồi bình phương), hoàn toàn khác với $$\sin(\alpha^2)$$.
- **Sai chế độ đơn vị góc trên máy tính cầm tay:** Khi tính $$\sin 30^\circ$$ bằng máy tính, màn hình phải đang ở chế độ độ (`D` hoặc `DEG`), không phải radian (`R`) hay grad (`G`).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính bốn tỉ số lượng giác của góc nhọn).** Cho $$\triangle ABC$$ vuông tại $$A$$ biết $$AB = 6\text{ cm}$$ và $$AC = 8\text{ cm}$$. Tính độ dài cạnh huyền $$BC$$, các tỉ số lượng giác của góc $$B$$, từ đó suy ra các tỉ số lượng giác của góc $$C$$.

**Lời giải.**
- Áp dụng định lí Pythagore trong $$\triangle ABC$$ vuông tại $$A$$:
  $$BC = \sqrt{AB^2 + AC^2} = \sqrt{6^2 + 8^2} = \sqrt{36 + 64} = 10\text{ (cm)}.$$
- Với góc nhọn $$B$$: cạnh đối là $$AC = 8\text{ cm}$$, cạnh kề là $$AB = 6\text{ cm}$$, cạnh huyền là $$BC = 10\text{ cm}$$:
  $$\sin B = \dfrac{AC}{BC} = \dfrac{8}{10} = \dfrac{4}{5}, \qquad \cos B = \dfrac{AB}{BC} = \dfrac{6}{10} = \dfrac{3}{5},$$
  $$\tan B = \dfrac{AC}{AB} = \dfrac{8}{6} = \dfrac{4}{3}, \qquad \cot B = \dfrac{AB}{AC} = \dfrac{6}{8} = \dfrac{3}{4}.$$
- Vì $$\widehat{B} + \widehat{C} = 90^\circ$$ (hai góc phụ nhau), ta suy ra ngay:
  $$\sin C = \cos B = \dfrac{3}{5}, \qquad \cos C = \sin B = \dfrac{4}{5}, \qquad \tan C = \cot B = \dfrac{3}{4}, \qquad \cot C = \tan B = \dfrac{4}{3}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính giá trị biểu thức với các góc đặc biệt).** Tính giá trị của biểu thức:

$$P = 2\sin 30^\circ + \sqrt{3}\tan 60^\circ - 4\cos^2 45^\circ.$$

**Lời giải.**
Thay các giá trị lượng giác từ bảng góc đặc biệt: $$\sin 30^\circ = \dfrac{1}{2}$$, $$\;\tan 60^\circ = \sqrt{3}$$, $$\;\cos 45^\circ = \dfrac{\sqrt{2}}{2}$$.

$$P = 2 \cdot \dfrac{1}{2} + \sqrt{3} \cdot \sqrt{3} - 4 \cdot \left(\dfrac{\sqrt{2}}{2}\right)^2 = 1 + 3 - 4 \cdot \dfrac{2}{4} = 4 - 2 = 2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Vận dụng tính chất hai góc phụ nhau).** Không dùng máy tính cầm tay, hãy tính giá trị biểu thức:

$$M = \sin^2 18^\circ + \sin^2 72^\circ - \tan 35^\circ \cdot \tan 55^\circ.$$

**Lời giải.**
- Vì $$18^\circ + 72^\circ = 90^\circ$$ nên $$\sin 72^\circ = \cos 18^\circ$$, suy ra $$\sin^2 72^\circ = \cos^2 18^\circ$$.
- Vì $$35^\circ + 55^\circ = 90^\circ$$ nên $$\tan 55^\circ = \cot 35^\circ$$.

Thay vào $$M$$:

$$M = (\sin^2 18^\circ + \cos^2 18^\circ) - \tan 35^\circ \cdot \cot 35^\circ = 1 - 1 = 0.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Biết một tỉ số lượng giác, tính các tỉ số còn lại).** Cho góc nhọn $$\alpha$$ biết $$\cos\alpha = \dfrac{3}{5}$$. Hãy tính $$\sin\alpha$$, $$\tan\alpha$$ và $$\cot\alpha$$.

**Lời giải.**
- Áp dụng hệ thức $$\sin^2\alpha + \cos^2\alpha = 1$$:
  $$\sin^2\alpha = 1 - \cos^2\alpha = 1 - \left(\dfrac{3}{5}\right)^2 = 1 - \dfrac{9}{25} = \dfrac{16}{25}.$$
- Vì $$\alpha$$ là góc nhọn nên $$\sin\alpha > 0$$, suy ra $$\sin\alpha = \dfrac{4}{5}$$.
- Khi đó:
  $$\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha} = \dfrac{4/5}{3/5} = \dfrac{4}{3}, \qquad \cot\alpha = \dfrac{1}{\tan\alpha} = \dfrac{3}{4}.$$
</div>

## Ứng dụng

Tỉ số lượng giác giúp quy chuẩn hóa độ dốc và góc chiếu sáng trong thiết kế kiến trúc:

1. **Kiểm tra độ dốc an toàn của ram dốc xe lăn:** Theo tiêu chuẩn xây dựng tiếp cận, độ dốc của ram dốc cho người đi xe lăn thường không được vượt quá tỉ lệ $$1 : 12$$ (tức là $$\tan\alpha = \dfrac{\text{Chiều cao}}{\text{Chiều dài ngang}} \le \dfrac{1}{12} \approx 0{,}0833$$). Với $$\tan\alpha \approx 0{,}0833$$, góc nghiêng $$\alpha$$ chỉ khoảng $$4{,}76^\circ$$ — đủ nhẹ để người dùng tự đẩy xe an toàn mà không bị trôi ngược.
2. **Tỉ lệ bóng nắng của cột điện:** Khi tia nắng mặt trời tạo với mặt đất nằm ngang một góc $$\alpha = 60^\circ$$, tỉ số giữa chiều dài bóng trên mặt đất và chiều cao cột thẳng đứng đúng bằng $$\cot 60^\circ = \dfrac{\sqrt{3}}{3} \approx 0{,}577$$. Nếu cột cao $$6\text{ m}$$ thì bóng đổ dài $$6 \cdot \dfrac{\sqrt{3}}{3} = 2\sqrt{3} \approx 3{,}46\text{ m}$$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa tỉ số lượng giác sin, cos, tan, cot trong tam giác vuông]({{ site.baseurl }}/public/images/chapter39/ex_28_01_trig_ratios.svg)

1. Cho $$\triangle ABC$$ vuông tại $$A$$ có $$AB = 5\text{ cm}, AC = 12\text{ cm}$$. Tính độ dài $$BC$$ và bốn tỉ số lượng giác của góc $$B$$.

<details markdown="1">
<summary>Đáp án</summary>

Theo định lí Pythagore: $$BC = \sqrt{5^2 + 12^2} = 13\text{ cm}$$.
Với góc $$B$$ (cạnh đối $$AC = 12$$, cạnh kề $$AB = 5$$, cạnh huyền $$BC = 13$$):
$$\sin B = \dfrac{12}{13}$$, $$\;\cos B = \dfrac{5}{13}$$, $$\;\tan B = \dfrac{12}{5}$$, $$\;\cot B = \dfrac{5}{12}$$.

</details>

2. Tính giá trị biểu thức: $$Q = 2\cos 60^\circ + \sqrt{2}\sin 45^\circ - \tan 45^\circ$$.

<details markdown="1">
<summary>Đáp án</summary>

$$Q = 2 \cdot \dfrac{1}{2} + \sqrt{2} \cdot \dfrac{\sqrt{2}}{2} - 1 = 1 + 1 - 1 = 1.$$

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa giới hạn giá trị sin và cos luôn nhỏ hơn 1]({{ site.baseurl }}/public/images/chapter39/ex_28_01_sin_bound_trap.svg)

3. Bạn Nam nói rằng: *"Trong một tam giác vuông có thể xảy ra trường hợp $$\sin\alpha = 1{,}2$$ và $$\tan\alpha = 0{,}5$$."* Nhận xét của bạn Nam đúng hay sai? Giải thích ngắn gọn.

<details markdown="1">
<summary>Đáp án</summary>

Nhận xét của bạn Nam **sai**. Trong tam giác vuông, cạnh huyền luôn lớn hơn cạnh góc vuông nên với mọi góc nhọn $$\alpha$$, ta luôn có $$0 < \sin\alpha < 1$$, không thể đạt $$1{,}2$$. Còn $$\tan\alpha = 0{,}5$$ hoàn toàn có thể xảy ra (chỉ cần cạnh đối bằng một nửa cạnh kề).

</details>

4. Sắp xếp các tỉ số lượng giác sau theo thứ tự tăng dần (không dùng máy tính): $$\sin 20^\circ$$, $$\cos 50^\circ$$, $$\sin 65^\circ$$, $$\cos 80^\circ$$.

<details markdown="1">
<summary>Đáp án</summary>

Đổi tất cả về $$\sin$$ bằng tính chất hai góc phụ nhau:
$$\cos 50^\circ = \sin 40^\circ$$; $$\;\cos 80^\circ = \sin 10^\circ$$.
Vì khi góc nhọn tăng từ $$0^\circ$$ đến $$90^\circ$$ thì $$\sin\alpha$$ tăng dần, nên:
$$\sin 10^\circ < \sin 20^\circ < \sin 40^\circ < \sin 65^\circ$$, tức là:
$$\cos 80^\circ < \sin 20^\circ < \cos 50^\circ < \sin 65^\circ.$$

</details>

### Bậc 3: Phân tích và Chứng minh

5. Cho góc nhọn $$\alpha$$ thỏa mãn $$\tan\alpha = \dfrac{3}{4}$$. Hãy tính $$\sin\alpha$$ và $$\cos\alpha$$ (gợi ý: sử dụng hệ thức $$1 + \tan^2\alpha = \dfrac{1}{\cos^2\alpha}$$ hoặc biểu diễn cạnh đối $$= 3k$$, cạnh kề $$= 4k$$).

<details markdown="1">
<summary>Đáp án</summary>

**Cách 1 (Hệ thức lượng giác):**
Từ $$\sin^2\alpha + \cos^2\alpha = 1$$, chia cả hai vế cho $$\cos^2\alpha > 0$$ ta được $$\tan^2\alpha + 1 = \dfrac{1}{\cos^2\alpha}$$.
Thay $$\tan\alpha = \dfrac{3}{4}$$: $$\dfrac{9}{16} + 1 = \dfrac{25}{16} = \dfrac{1}{\cos^2\alpha} \implies \cos^2\alpha = \dfrac{16}{25}$$.
Vì $$\cos\alpha > 0$$ nên $$\cos\alpha = \dfrac{4}{5}$$, và $$\sin\alpha = \tan\alpha \cdot \cos\alpha = \dfrac{3}{4} \cdot \dfrac{4}{5} = \dfrac{3}{5}$$.

</details>

6. Chứng minh đẳng thức sau không phụ thuộc vào góc nhọn $$\alpha$$:
   $$E = (\sin\alpha + \cos\alpha)^2 + (\sin\alpha - \cos\alpha)^2.$$

<details markdown="1">
<summary>Đáp án</summary>

Khai triển hằng đẳng thức:
$$E = (\sin^2\alpha + 2\sin\alpha\cos\alpha + \cos^2\alpha) + (\sin^2\alpha - 2\sin\alpha\cos\alpha + \cos^2\alpha)$$
$$= 2(\sin^2\alpha + \cos^2\alpha) = 2 \cdot 1 = 2.$$
Vậy $$E = 2$$ luôn không đổi với mọi góc nhọn $$\alpha$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

7. Tính nhanh tổng: $$S = \sin^2 10^\circ + \sin^2 20^\circ + \sin^2 30^\circ + \dots + \sin^2 80^\circ$$ (gồm $$8$$ số hạng cách đều $$10^\circ$$). Nêu cách ghép cặp tối ưu.

<details markdown="1">
<summary>Đáp án</summary>

Ghép các cặp góc phụ nhau: $$(10^\circ, 80^\circ)$$, $$(20^\circ, 70^\circ)$$, $$(30^\circ, 60^\circ)$$, $$(40^\circ, 50^\circ)$$.
Vì $$\sin 80^\circ = \cos 10^\circ$$ nên $$\sin^2 10^\circ + \sin^2 80^\circ = \sin^2 10^\circ + \cos^2 10^\circ = 1$$.
Tương tự cho $$3$$ cặp còn lại, ta có $$4$$ cặp mỗi cặp bằng $$1$$, suy ra $$S = 4$$.

</details>

8. Khi đề bài cho $$\sin\alpha = \dfrac{5}{13}$$, một học sinh rút ra $$\cos\alpha = \pm\dfrac{12}{13}$$. Theo bạn, có cần giữ dấu "$$\pm$$" trong bài toán hình học lớp 9 không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

**Không**, phải loại dấu âm và chỉ lấy $$\cos\alpha = \dfrac{12}{13}$$. Vì ở lớp 9 ta chỉ xét **góc nhọn** ($$0^\circ < \alpha < 90^\circ$$), các tỉ số lượng giác là tỉ số độ dài các cạnh tam giác vuông nên luôn dương ($$\cos\alpha > 0$$). (Lên lớp 10 khi mở rộng sang góc tù trên đường tròn lượng giác mới có $$\cos\alpha < 0$$.)

</details>

### Bậc 5: Khám phá mở rộng

9. Ở lớp 9, góc $$\alpha$$ luôn nằm trong khoảng $$(0^\circ; 90^\circ)$$. Nếu ta tăng dần $$\alpha$$ tiến tới $$90^\circ$$ hoặc giảm dần về $$0^\circ$$, giá trị của $$\sin\alpha, \cos\alpha, \tan\alpha$$ sẽ tiến tới đâu? Tại sao $$\tan 90^\circ$$ lại không xác định?

10. Trong tam giác đều cạnh $$a$$, nếu kẻ đường cao ta chia được thành hai tam giác vuông có góc $$30^\circ$$ và $$60^\circ$$. Tương tự, hãy thử dùng một tam giác vuông cân hoặc một đa giác đều để tự suy nghĩ xem có thể tính giá trị đúng (dạng căn thức) của $$\sin 15^\circ$$ hay $$\tan 22{,}5^\circ$$ mà không cần máy tính hay không!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $$\triangle ABC$$ vuông tại $$A$$ có $$AB = 3\text{ cm}, AC = 4\text{ cm}, BC = 5\text{ cm}$$. Tính $$\sin B, \cos B, \tan B, \cot B$$.

<details markdown="1">
<summary>Đáp án</summary>

Với góc $$B$$: cạnh đối là $$AC = 4$$, cạnh kề là $$AB = 3$$, cạnh huyền là $$BC = 5$$.
$$\sin B = \dfrac{4}{5}$$, $$\;\cos B = \dfrac{3}{5}$$, $$\;\tan B = \dfrac{4}{3}$$, $$\;\cot B = \dfrac{3}{4}$$.

</details>

**Bài tập 2 (Thông hiểu).** Không dùng máy tính, hãy tính giá trị biểu thức: $$A = \sin^2 25^\circ + \sin^2 65^\circ + \tan 45^\circ$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$25^\circ + 65^\circ = 90^\circ$$ nên $$\sin 65^\circ = \cos 25^\circ$$.
Do đó $$A = (\sin^2 25^\circ + \cos^2 25^\circ) + 1 = 1 + 1 = 2$$.

</details>

**Bài tập 3 (Vận dụng).** Cho góc nhọn $$\alpha$$ biết $$\sin\alpha = \dfrac{5}{13}$$. Tính $$\cos\alpha$$ và $$\tan\alpha$$.

<details markdown="1">
<summary>Đáp án</summary>

Từ $$\sin^2\alpha + \cos^2\alpha = 1 \implies \cos^2\alpha = 1 - \dfrac{25}{169} = \dfrac{144}{169}$$.
Vì $$\cos\alpha > 0$$ nên $$\cos\alpha = \dfrac{12}{13}$$, và $$\tan\alpha = \dfrac{\sin\alpha}{\cos\alpha} = \dfrac{5}{12}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- Nhớ nhanh bốn tỉ số theo góc nhọn $$\alpha$$: $$\sin\alpha = \dfrac{\text{Đối}}{\text{Huyền}}$$, $$\cos\alpha = \dfrac{\text{Kề}}{\text{Huyền}}$$, $$\tan\alpha = \dfrac{\text{Đối}}{\text{Kề}}$$, $$\cot\alpha = \dfrac{\text{Kề}}{\text{Đối}}$$.
- Với mọi góc nhọn $$\alpha$$: $$0 < \sin\alpha < 1$$, $$0 < \cos\alpha < 1$$, $$\sin^2\alpha + \cos^2\alpha = 1$$, $$\tan\alpha \cdot \cot\alpha = 1$$.
- Hai góc phụ nhau ($$\alpha + \beta = 90^\circ$$): $$\sin\alpha = \cos\beta$$, $$\cos\alpha = \sin\beta$$, $$\tan\alpha = \cot\beta$$, $$\cot\alpha = \tan\beta$$.
- Nắm chắc bảng giá trị đặc biệt của $$30^\circ, 45^\circ, 60^\circ$$ để tính nhanh không cần máy tính.

</div>
