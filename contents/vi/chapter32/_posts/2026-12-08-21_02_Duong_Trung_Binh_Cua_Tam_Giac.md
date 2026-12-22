---
layout: post
title: "Đường trung bình của tam giác"
chapter: '32'
order: 2
lang: vi
categories:
- chapter32
lesson_type: required
excerpt: "Định nghĩa đường trung bình của tam giác, tính chất song song bằng nửa cạnh thứ ba và cách đo khoảng cách gián tiếp."
---

Khi áp dụng định lí Thalès vào trường hợp đặc biệt nhất — nối đúng **hai trung điểm** của hai cạnh tam giác — ta nhận được một công cụ hình học vừa ngắn gọn vừa mạnh mẽ: **đường trung bình của tam giác**. Đường nối này mang hai tính chất song hành rất đẹp: luôn song song với cạnh thứ ba và có độ dài đúng bằng một nửa cạnh đó.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết **đường trung bình của tam giác** và phân biệt với đường trung tuyến;
- phát biểu và chứng minh tính chất đường trung bình bằng định lí Thalès đảo và hệ quả;
- vận dụng tính chất đường trung bình (và tính chất đường thẳng đi qua trung điểm một cạnh, song song cạnh thứ hai) để chứng minh song song, trung điểm và tính độ dài.

</div>

## Bài toán mở đầu

Một đội khảo sát địa hình cần đo khoảng cách thẳng giữa hai gốc cây cổ thụ $$B$$ và $$C$$ nằm ở hai bên bờ một hồ nước nhỏ. Vì mặt hồ rộng và không có cầu bắc qua, họ không thể kéo thước dây trực tiếp từ $$B$$ sang $$C$$.

Để giải quyết, đội khảo sát chọn một bãi đất trống phẳng ở điểm $$A$$ sao cho từ $$A$$ có thể đi bộ và kéo thước dây thẳng tới cả $$B$$ lẫn $$C$$. Sau khi đánh dấu trung điểm $$M$$ của đoạn $$AB$$ và trung điểm $$N$$ của đoạn $$AC$$ ngay trên bãi cỏ, họ đo được khoảng cách $$MN = 24\text{ m}$$.

**Câu hỏi:** Làm thế nào chỉ từ đoạn $$MN = 24\text{ m}$$ trên cạn mà đội khảo sát tính ngay được khoảng cách $$BC$$ băng qua mặt hồ, và kết quả ấy có phụ thuộc vào việc họ chọn điểm $$A$$ ở gần hay xa hồ nước hay không?

## Trực giác và Khám phá

Hãy hình dung một tam giác $$ABC$$ được cắt từ tờ giấy cứng. Nếu bạn đánh dấu trung điểm $$M$$ của cạnh $$AB$$ và trung điểm $$N$$ của cạnh $$AC$$, rồi gấp phần đỉnh $$A$$ xuống dọc theo nếp gấp $$MN$$, một điều thú vị xảy ra: đỉnh $$A$$ sẽ chạm vừa khít lên cạnh đáy $$BC$$!

Vì sao lại như vậy? Khi $$M$$ ở chính giữa $$AB$$ và $$N$$ ở chính giữa $$AC$$, nếp gấp $$MN$$ cách đều đỉnh $$A$$ và cạnh đáy $$BC$$, nên $$MN$$ bắt buộc phải **song song** với $$BC$$. Đồng thời, hai mép tam giác nhỏ $$AMN$$ khi gấp xuống nằm lọt vào phần hình thang bên dưới, và phần cạnh đáy $$BC$$ dài gấp đúng hai lần nếp gấp $$MN$$.

Theo cách nhìn tỉ lệ của bài học trước, chọn hai trung điểm tức là đặt tỉ số trên hai cạnh bên đúng bằng $$\dfrac{1}{2}$$. Khi đó, tam giác $$AMN$$ chính là phiên bản "thu nhỏ một nửa" của tam giác $$ABC$$ — mọi kích thước đều chia $$2$$, còn hướng của cạnh đáy thì giữ nguyên không đổi.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Đường trung bình của tam giác).** **Đường trung bình của tam giác** là đoạn thẳng nối **trung điểm hai cạnh** của tam giác.

Mỗi tam giác có $$3$$ cạnh nên có đúng $$3$$ đường trung bình.
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Tính chất đường trung bình của tam giác).** Đường trung bình của tam giác thì **song song với cạnh thứ ba** và **bằng nửa cạnh ấy**.

Trong $$\triangle ABC$$, nếu $$M$$ là trung điểm của $$AB$$ và $$N$$ là trung điểm của $$AC$$ thì:

$$MN \parallel BC \qquad \text{và} \qquad MN = \dfrac{1}{2}BC.$$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter32/21_02_duong_trung_binh.svg' | relative_url }}" alt="Đường trung bình MN của tam giác ABC" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-proof" markdown="1">
**Chứng minh định lí.**

Vì $$M$$ là trung điểm của $$AB$$ và $$N$$ là trung điểm của $$AC$$ nên:

$$\dfrac{AM}{AB} = \dfrac{1}{2} \qquad \text{và} \qquad \dfrac{AN}{AC} = \dfrac{1}{2}.$$

Suy ra $$\dfrac{AM}{AB} = \dfrac{AN}{AC}$$. Theo **định lí Thalès đảo**, ta có $$MN \parallel BC$$.

Áp dụng **hệ quả định lí Thalès** cho $$\triangle ABC$$ với $$MN \parallel BC$$, ta được:

$$\dfrac{MN}{BC} = \dfrac{AM}{AB} = \dfrac{1}{2} \implies MN = \dfrac{1}{2}BC.$$
</div>

<div class="textbook-statement" markdown="1">
**Chú ý (Nhận biết trung điểm qua đường song song).** Đường thẳng đi qua trung điểm một cạnh của tam giác và song song với cạnh thứ hai thì **đi qua trung điểm cạnh thứ ba**.

*(Thật vậy, trong $$\triangle ABC$$, nếu $$M$$ là trung điểm $$AB$$ và đường thẳng qua $$M$$ song song với $$BC$$ cắt $$AC$$ tại $$N$$ thì theo định lí Thalès thuận, $$\dfrac{AN}{NC} = \dfrac{AM}{MB} = 1 \implies AN = NC$$, tức $$N$$ là trung điểm $$AC$$.)*
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Nhầm đường trung tuyến với đường trung bình:** Đường trung tuyến nối **một đỉnh** với trung điểm cạnh đối diện; còn đường trung bình nối **hai trung điểm** của hai cạnh.
- **Xác định nhầm "cạnh thứ ba":** Đường trung bình nối trung điểm hai cạnh $$AB$$ và $$AC$$ thì song song và bằng nửa cạnh **$$BC$$** (cạnh không chứa trung điểm nào trong hai trung điểm đó).
- **Thiếu điều kiện song song khi chứng minh trung điểm:** Nếu chỉ biết $$M$$ là trung điểm $$AB$$, $$N \in AC$$ và $$MN = \dfrac{1}{2}BC$$ thì **chưa đủ** để suy ra $$N$$ là trung điểm $$AC$$! Ta cần có $$MN \parallel BC$$ (hoặc $$N$$ đã là trung điểm $$AC$$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tam giác tạo bởi ba đường trung bình).** Cho $$\triangle ABC$$ có $$AB = 6\text{ cm}$$, $$BC = 8\text{ cm}$$, $$CA = 10\text{ cm}$$. Gọi $$M, N, P$$ lần lượt là trung điểm của $$AB, BC, CA$$. Tính chu vi $$\triangle MNP$$ và kiểm tra xem $$\triangle MNP$$ có phải tam giác vuông không.

*Lời giải.*

Ba cạnh của $$\triangle MNP$$ chính là ba đường trung bình của $$\triangle ABC$$, do đó:

$$MN = \dfrac{AC}{2} = \dfrac{10}{2} = 5\text{ cm}, \qquad NP = \dfrac{AB}{2} = \dfrac{6}{2} = 3\text{ cm}, \qquad PM = \dfrac{BC}{2} = \dfrac{8}{2} = 4\text{ cm}.$$

Chu vi của $$\triangle MNP$$ là: $$5 + 3 + 4 = 12\text{ cm}$$ (đúng bằng nửa chu vi $$\triangle ABC$$).

Kiểm tra: $$NP^2 + PM^2 = 3^2 + 4^2 = 9 + 16 = 25 = 5^2 = MN^2$$. Theo định lí Pythagore đảo, $$\triangle MNP$$ vuông tại $$P$$.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter32/21_02_vd1_ba_trung_binh.svg' | relative_url }}" alt="Ba đường trung bình chia tam giác thành 4 tam giác bằng nhau" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Vận dụng đường thẳng đi qua trung điểm và song song).** Cho $$\triangle ABC$$ có đường trung tuyến $$AM$$. Gọi $$I$$ là trung điểm của $$AM$$. Tia $$BI$$ cắt cạnh $$AC$$ tại $$D$$. Chứng minh rằng $$AD = \dfrac{1}{2}DC$$.

*Lời giải.*

Kẻ đường thẳng qua $$M$$ song song với $$BD$$, cắt cạnh $$AC$$ tại $$K$$.

- Xét $$\triangle BDC$$ có $$M$$ là trung điểm của $$BC$$ và $$MK \parallel BD$$, nên theo chú ý trên, $$K$$ là trung điểm của $$DC$$, suy ra $$DK = KC$$.
- Xét $$\triangle AMK$$ có $$I$$ là trung điểm của $$AM$$ và $$ID \parallel MK$$ (vì $$D \in BI$$ và $$MK \parallel BD$$), nên $$D$$ là trung điểm của $$AK$$, suy ra $$AD = DK$$.

Từ đó $$AD = DK = KC$$, suy ra $$DC = DK + KC = 2AD$$, hay $$AD = \dfrac{1}{2}DC$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Kẻ đường chéo phụ để tính độ dài trong hình thang).** Cho hình thang $$ABCD$$ ($$AB \parallel CD$$) có đáy nhỏ $$AB = 5\text{ cm}$$, đáy lớn $$CD = 11\text{ cm}$$. Gọi $$E, F$$ lần lượt là trung điểm của hai cạnh bên $$AD$$ và $$BC$$. Tính độ dài đoạn thẳng $$EF$$.

*Lời giải.*

Kẻ đường chéo $$BD$$ và gọi $$I$$ là trung điểm của $$BD$$.

- Trong $$\triangle DAB$$, $$E$$ là trung điểm $$AD$$ và $$I$$ là trung điểm $$BD$$, nên $$EI$$ là đường trung bình của $$\triangle DAB$$. Suy ra $$EI \parallel AB$$ và $$EI = \dfrac{AB}{2} = \dfrac{5}{2} = 2{,}5\text{ cm}$$.
- Trong $$\triangle BCD$$, $$I$$ là trung điểm $$BD$$ và $$F$$ là trung điểm $$BC$$, nên $$IF$$ là đường trung bình của $$\triangle BCD$$. Suy ra $$IF \parallel CD$$ và $$IF = \dfrac{CD}{2} = \dfrac{11}{2} = 5{,}5\text{ cm}$$.

Vì $$AB \parallel CD$$ nên qua điểm $$I$$ chỉ có duy nhất một đường thẳng song song với $$AB$$ và $$CD$$ (tiên đề Euclid), suy ra ba điểm $$E, I, F$$ thẳng hàng. Do đó:

$$EF = EI + IF = 2{,}5 + 5{,}5 = 8\text{ cm}.$$

*(Nhận xét: Đoạn nối trung điểm hai cạnh bên của hình thang luôn song song với hai đáy và bằng nửa tổng hai đáy.)*
</div>

## Ứng dụng

- **Đo khoảng cách gián tiếp qua chướng ngại vật:** Ở bài toán mở đầu, vì $$M, N$$ là trung điểm của $$AB, AC$$ nên $$MN$$ là đường trung bình của $$\triangle ABC$$. Ta có ngay $$BC = 2 \cdot MN = 2 \cdot 24 = 48\text{ m}$$, hoàn toàn không phụ thuộc vào vị trí điểm $$A$$ miễn sao $$A, B, C$$ lập thành một tam giác đo được trên cạn.
- **Kết cấu giàn kèo mái nhà và cầu giàn thép:** Trong xây dựng, các thanh giằng nối trung điểm hai thanh kèo mái nhà giúp chia nhịp chịu lực làm đôi, giữ phương song song với xà ngang chính và phân tán tải trọng đều lên hai bên tường.
- **Chia lưới bề mặt trong đồ họa máy tính:** Khi tạo mô hình 3D mịn hơn từ các đa giác thô (kĩ thuật chia nhỏ tam giác), phần mềm thường nối ba trung điểm của mỗi tam giác để chia một tam giác lớn thành $$4$$ tam giác con bằng nhau với tỉ lệ cạnh $$1:2$$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa đường trung bình DE = BC/2 và 4 tam giác nhỏ bằng nhau]({{ site.baseurl }}/public/images/chapter32/ex_21_02_midsegment_basic.svg)

1. Cho $$\triangle ABC$$ có $$BC = 14\text{ cm}$$. Gọi $$D$$ và $$E$$ lần lượt là trung điểm của $$AB$$ và $$AC$$. Tính độ dài đoạn thẳng $$DE$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$DE$$ là đường trung bình của $$\triangle ABC$$ nên $$DE = \dfrac{1}{2}BC = \dfrac{14}{2} = 7\text{ cm}$$.

</details>

2. Đường trung bình của một tam giác đều có độ dài $$4{,}5\text{ cm}$$. Tính chu vi của tam giác đều đó.

<details markdown="1">
<summary>Đáp án</summary>

Độ dài mỗi cạnh của tam giác đều bằng $$2 \cdot 4{,}5 = 9\text{ cm}$$. Chu vi tam giác đều là $$3 \cdot 9 = 27\text{ cm}$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa bẫy nhận biết đường trung bình khi cung tròn cắt AC tại 2 điểm]({{ site.baseurl }}/public/images/chapter32/ex_21_02_midsegment_trap.svg)

1. Trong $$\triangle ABC$$, gọi $$M$$ là trung điểm của $$AB$$. Lấy điểm $$N$$ trên cạnh $$AC$$ sao cho $$MN = \dfrac{1}{2}BC$$. Liệu $$N$$ có **chắc chắn** là trung điểm của $$AC$$ không? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

**Không chắc chắn.** Nếu vẽ đường tròn tâm $$M$$ bán kính $$\dfrac{1}{2}BC$$, đường tròn này thường cắt cạnh $$AC$$ tại hai điểm phân biệt (khi tam giác không cân đặc biệt theo một hướng): một điểm làm cho $$MN \parallel BC$$ (đó là trung điểm của $$AC$$), còn điểm thứ hai tạo thành một đoạn $$MN'$$ có cùng độ dài $$\dfrac{1}{2}BC$$ nhưng không song song với $$BC$$, nên $$N'$$ không phải trung điểm của $$AC$$.

</details>

2. Ba đường trung bình của $$\triangle ABC$$ chia tam giác đó thành mấy tam giác nhỏ? Chu vi của mỗi tam giác nhỏ bằng bao nhiêu phần chu vi $$\triangle ABC$$?

<details markdown="1">
<summary>Đáp án</summary>

Ba đường trung bình chia $$\triangle ABC$$ thành **$$4$$ tam giác nhỏ**. Mỗi tam giác nhỏ có ba cạnh bằng đúng một nửa ba cạnh của $$\triangle ABC$$, nên chu vi của mỗi tam giác nhỏ bằng **$$\dfrac{1}{2}$$** chu vi $$\triangle ABC$$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Chứng minh rằng ba đường trung bình của một tam giác chia tam giác đó thành $$4$$ tam giác bằng nhau.

<details markdown="1">
<summary>Đáp án</summary>

Gọi $$M, N, P$$ lần lượt là trung điểm của $$AB, BC, CA$$ trong $$\triangle ABC$$.
Theo tính chất đường trung bình:
- $$MN = \dfrac{1}{2}AC = AP = PC$$;
- $$NP = \dfrac{1}{2}AB = AM = MB$$;
- $$PM = \dfrac{1}{2}BC = BN = NC$$.

Do đó bốn tam giác $$\triangle AMP$$, $$\triangle MBN$$, $$\triangle PNC$$ và $$\triangle NMP$$ đều có ba cặp cạnh tương ứng bằng nhau (cùng bằng $$\dfrac{AB}{2}, \dfrac{BC}{2}, \dfrac{CA}{2}$$), nên chúng bằng nhau theo trường hợp cạnh – cạnh – cạnh (c.c.c).

</details>

2. Cho $$\triangle ABC$$ có hai đường trung tuyến $$BD$$ và $$CE$$ cắt nhau tại $$G$$. Gọi $$M, N$$ lần lượt là trung điểm của $$GB$$ và $$GC$$. Chứng minh tứ giác $$MNDE$$ là hình bình hành.

<details markdown="1">
<summary>Đáp án</summary>

- Trong $$\triangle ABC$$, $$E$$ là trung điểm $$AB$$ và $$D$$ là trung điểm $$AC$$, nên $$ED$$ là đường trung bình của $$\triangle ABC \implies ED \parallel BC$$ và $$ED = \dfrac{1}{2}BC$$.
- Trong $$\triangle GBC$$, $$M$$ là trung điểm $$GB$$ và $$N$$ là trung điểm $$GC$$, nên $$MN$$ là đường trung bình của $$\triangle GBC \implies MN \parallel BC$$ và $$MN = \dfrac{1}{2}BC$$.

Suy ra $$ED \parallel MN$$ và $$ED = MN$$. Vậy tứ giác $$MNDE$$ là hình bình hành (vì có một cặp cạnh đối song song và bằng nhau).

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh **đường trung bình** và **đường trung tuyến** của một tam giác qua bảng sau rồi trả lời câu hỏi: Vì sao trong nhiều bài toán chứng minh tỉ số $$1:2$$ hoặc song song ở tứ giác, người ta thường kẻ đường chéo để dùng đường trung bình thay vì dùng đường trung tuyến?

| Tiêu chí | Đường trung bình | Đường trung tuyến |
| :--- | :--- | :--- |
| Điểm đầu và điểm cuối | Nối trung điểm hai cạnh | Nối một đỉnh với trung điểm cạnh đối diện |
| Số lượng trong tam giác | $$3$$ đường | $$3$$ đường |
| Tính chất tỉ lệ chính | Song song và bằng $$\dfrac{1}{2}$$ cạnh thứ ba | Ba đường đồng quy tại trọng tâm (tỉ lệ $$2:1$$) |

<details markdown="1">
<summary>Đáp án</summary>

Trong một tứ giác, khi biết trung điểm của các cạnh, việc kẻ thêm đường chéo lập tức tách tứ giác thành hai tam giác có **chung cạnh đáy là đường chéo đó**. Hai đường trung bình tương ứng ở hai tam giác sẽ cùng song song với đường chéo (từ đó suy ra chúng song song với nhau) và cùng bằng một nửa đường chéo (suy ra chúng bằng nhau), giải quyết gọn cả yếu tố song song lẫn tỉ số $$1:2$$ mà đường trung tuyến không trực tiếp cho được.

</details>

### Bậc 5: Khám phá mở rộng

Trong Bài tập 2 phần Luyện tập thêm dưới đây, bạn sẽ chứng minh rằng tứ giác $$MNPQ$$ tạo bởi trung điểm bốn cạnh của một tứ giác $$ABCD$$ bất kì luôn là hình bình hành (gọi là **hình bình hành Varignon**). Hãy thử đặt câu hỏi ngược lại: Hai đường chéo $$AC$$ và $$BD$$ của tứ giác $$ABCD$$ ban đầu cần có thêm điều kiện gì để $$MNPQ$$ trở thành **hình chữ nhật**, **hình thoi**, hoặc **hình vuông**?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Đoạn thẳng nối hai trung điểm hai cạnh bên của một tam giác dài $$7{,}5\text{ cm}$$. Độ dài cạnh đáy của tam giác đó là bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

Độ dài cạnh đáy bằng $$2 \cdot 7{,}5 = 15\text{ cm}$$.

</details>

**Bài tập 2 (Thông hiểu).** Cho tứ giác $$ABCD$$ bất kì. Gọi $$M, N, P, Q$$ lần lượt là trung điểm của $$AB, BC, CD, DA$$. Chứng minh tứ giác $$MNPQ$$ là hình bình hành.

<details markdown="1">
<summary>Đáp án</summary>

- Trong $$\triangle ABC$$, $$MN$$ là đường trung bình $$\implies MN \parallel AC$$ và $$MN = \dfrac{1}{2}AC$$.
- Trong $$\triangle ADC$$, $$QP$$ là đường trung bình $$\implies QP \parallel AC$$ và $$QP = \dfrac{1}{2}AC$$.
Suy ra $$MN \parallel QP$$ và $$MN = QP$$. Vậy $$MNPQ$$ là hình bình hành!

</details>

**Bài tập 3 (Vận dụng).** Để đo khoảng cách giữa hai điểm $$B$$ và $$C$$ bị ngăn bởi một ao nước, người ta chọn điểm $$A$$ ở ngoài ao, đo $$AB = 40\text{ m}, AC = 50\text{ m}$$, xác định trung điểm $$M$$ của $$AB$$ và $$N$$ của $$AC$$, rồi đo được $$MN = 24\text{ m}$$. Tính khoảng cách $$BC$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$MN$$ là đường trung bình của $$\triangle ABC$$ nên $$BC = 2 \cdot MN = 2 \cdot 24 = 48\text{ m}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Định nghĩa:** Đường trung bình của tam giác là đoạn thẳng nối trung điểm hai cạnh của tam giác.
- **Tính chất:** Đường trung bình thì **song song với cạnh thứ ba** và **bằng nửa cạnh ấy**.
- **Nhận biết trung điểm:** Đường thẳng đi qua trung điểm một cạnh và song song với cạnh thứ hai thì đi qua trung điểm cạnh thứ ba.
- **Kinh nghiệm giải toán tứ giác:** Khi gặp các trung điểm của cạnh tứ giác, hãy kẻ thêm một đường chéo để làm xuất hiện hai đường trung bình cùng song song và bằng nửa đường chéo đó.
</div>
