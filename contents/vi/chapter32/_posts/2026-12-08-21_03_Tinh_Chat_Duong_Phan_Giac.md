---
layout: post
title: "Tính chất đường phân giác của tam giác"
chapter: '32'
order: 3
lang: vi
categories:
- chapter32
lesson_type: required
excerpt: "Định lí đường phân giác trong tam giác: đường phân giác chia cạnh đối diện thành hai đoạn thẳng tỷ lệ với hai cạnh kề."
---

Khác với đường trung tuyến luôn chia đôi cạnh đối diện, đường phân giác chia đôi **góc** ở đỉnh nhưng lại **không** chia đôi cạnh đối diện (trừ khi tam giác cân tại đỉnh đó). Thay vào đó, nó chia cạnh đối diện thành hai đoạn theo đúng tỉ lệ độ dài của hai cạnh kề bên — một mối liên hệ bất ngờ được chứng minh trực tiếp từ định lí Thalès.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phát biểu và chứng minh **tính chất đường phân giác** của tam giác bằng định lí Thalès;
- lập đúng tỉ lệ thức $$\dfrac{DB}{DC} = \dfrac{AB}{AC}$$ (đúng thứ tự cạnh kề tương ứng) cho cả phân giác trong và phân giác ngoài;
- tính độ dài các đoạn thẳng bị chia trên cạnh đối diện hoặc tỉ số diện tích hai tam giác tạo thành.

</div>

## Bài toán mở đầu

Hai bạn An và Bình đứng ở hai vị trí $$B$$ và $$C$$ trên một con đường thẳng, cùng ngắm về ngọn hải đăng tại điểm $$A$$. Khoảng cách từ hải đăng đến An là $$AB = 600\text{ m}$$, đến Bình là $$AC = 900\text{ m}$$, còn khoảng cách giữa hai bạn dọc theo con đường là $$BC = 1\,000\text{ m}$$. Một người bạn thứ ba đứng tại điểm $$D$$ trên đoạn đường $$BC$$ sao cho hướng nhìn từ hải đăng tới $$D$$ chia đôi cách nhìn $$\widehat{BAC}$$.

**Câu hỏi:** Bạn thứ ba ở $$D$$ có đứng ở chính giữa đoạn đường $$BC$$ không? Nếu không, bạn ấy đứng gần An hơn hay gần Bình hơn, và cách An chính xác bao nhiêu mét?

## Trực giác và Khám phá

Hãy hình dung bạn đứng tại đỉnh $$A$$, hai cánh tay giang ra theo hướng $$AB$$ và $$AC$$. Nếu hai cánh tay $$AB$$ và $$AC$$ dài bằng nhau (tam giác cân tại $$A$$), toàn bộ hình vẽ đối xứng qua tia phân giác $$AD$$, nên tia phân giác chạm đúng trung điểm của $$BC$$.

Nhưng khi cạnh $$AC$$ dài hơn cạnh $$AB$$, cùng một góc quay bằng $$\dfrac{\widehat{A}}{2}$$ ở đỉnh $$A$$, tia nhìn vươn ra phía $$C$$ xa hơn sẽ quét được một đoạn $$DC$$ **dài hơn** đoạn $$DB$$ ở phía cạnh ngắn $$AB$$. Độ dài hai đoạn $$DB$$ và $$DC$$ co giãn theo đúng tỉ lệ hai cạnh $$AB$$ và $$AC$$.

Làm sao biến trực giác này thành chứng minh chặt chẽ bằng định lí Thalès? Ý tưởng quan trọng là **tạo ra một đường song song để dựng tam giác cân phụ**: khi kẻ đường thẳng qua $$B$$ song song với $$AC$$ cắt đường thẳng $$AD$$ tại $$E$$, góc phân giác giúp tạo nên cặp góc so le trong bằng nhau ($$\widehat{BEA} = \widehat{EAC} = \widehat{BAE}$$). Nhờ vậy, cạnh $$AB$$ được "sao chép" sang đoạn $$BE$$, biến bài toán đường phân giác về ngay hệ quả định lí Thalès!

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Tính chất đường phân giác của tam giác).** Trong một tam giác, đường phân giác của một góc chia cạnh đối diện thành hai đoạn thẳng **tỉ lệ với hai cạnh kề** hai đoạn ấy.

Cụ thể, trong $$\triangle ABC$$, nếu $$AD$$ ($$D \in BC$$) là đường phân giác của góc $$\widehat{A}$$ thì:

$$\dfrac{DB}{DC} = \dfrac{AB}{AC}.$$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter32/21_03_duong_phan_giac.svg' | relative_url }}" alt="Tính chất đường phân giác AD" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-proof" markdown="1">
**Chứng minh định lí.**

Qua điểm $$B$$ kẻ đường thẳng song song với $$AC$$, cắt đường thẳng $$AD$$ tại $$E$$.

- Vì $$BE \parallel AC$$ nên $$\widehat{BEA} = \widehat{EAC}$$ (hai góc so le trong).
- Mặt khác, $$AD$$ là tia phân giác của $$\widehat{BAC}$$ nên $$\widehat{BAE} = \widehat{EAC}$$.
- Suy ra $$\widehat{BEA} = \widehat{BAE}$$, do đó $$\triangle ABE$$ cân tại $$B$$, suy ra $$BE = AB$$.

Áp dụng **hệ quả định lí Thalès** cho $$\triangle ADC$$ với $$BE \parallel AC$$ (cắt phần kéo dài của hai cạnh $$AD$$ và $$CD$$ tại $$E$$ và $$B$$), ta có:

$$\dfrac{DB}{DC} = \dfrac{BE}{AC}.$$

Thay $$BE = AB$$ vào đẳng thức trên, ta được $$\dfrac{DB}{DC} = \dfrac{AB}{AC}$$.
</div>

<div class="textbook-statement" markdown="1">
**Chú ý (Đường phân giác góc ngoài).** Định lí trên vẫn đúng đối với **tia phân giác của góc ngoài** của tam giác.

Nếu tia phân giác của góc ngoài tại đỉnh $$A$$ của $$\triangle ABC$$ (với $$AB \ne AC$$) cắt đường thẳng $$BC$$ tại $$E$$ thì:

$$\dfrac{EB}{EC} = \dfrac{AB}{AC}.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

- **Viết ngược thứ tự cạnh kề:** Viết $$\dfrac{DB}{DC} = \dfrac{AC}{AB}$$ là **sai**! Mẹo nhớ nhanh là quy tắc *"cùng đỉnh ở tử, cùng đỉnh ở mẫu"*: $$DB$$ và $$AB$$ cùng có chữ $$B$$ nên cùng nằm trên tử; $$DC$$ và $$AC$$ cùng có chữ $$C$$ nên cùng nằm dưới mẫu.
- **Ngộ nhận phân giác chia đôi cạnh đối diện:** Chỉ khi $$AB = AC$$ (tam giác cân tại $$A$$) thì $$D$$ mới là trung điểm $$BC$$.
- **Quên điều kiện $$AB \ne AC$$ với phân giác góc ngoài:** Khi $$AB = AC$$, tia phân giác góc ngoài tại đỉnh $$A$$ song song với $$BC$$, nên không cắt đường thẳng $$BC$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải bài toán mở đầu — tìm vị trí điểm $$D$$).** Cho $$\triangle ABC$$ có $$AB = 600\text{ m}$$, $$AC = 900\text{ m}$$, $$BC = 1\,000\text{ m}$$. Đường phân giác trong $$AD$$ cắt $$BC$$ tại $$D$$. Tính độ dài $$DB$$ và $$DC$$.

*Lời giải.*

Theo tính chất đường phân giác của tam giác:

$$\dfrac{DB}{DC} = \dfrac{AB}{AC} = \dfrac{600}{900} = \dfrac{2}{3}.$$

Áp dụng tính chất dãy tỉ số bằng nhau:

$$\dfrac{DB}{2} = \dfrac{DC}{3} = \dfrac{DB + DC}{2 + 3} = \dfrac{1\,000}{5} = 200\text{ m}.$$

Suy ra $$DB = 2 \cdot 200 = 400\text{ m}$$ và $$DC = 3 \cdot 200 = 600\text{ m}$$. Vậy bạn thứ ba đứng cách An ($$B$$) $$400\text{ m}$$ — gần An hơn Bình.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính độ dài khi biết hiệu hai đoạn thẳng).** Cho $$\triangle ABC$$ có $$AB = 8\text{ cm}$$, $$AC = 12\text{ cm}$$, đường phân giác $$AD$$ ($$D \in BC$$). Biết $$DC - DB = 3\text{ cm}$$. Tính $$DB$$, $$DC$$ và $$BC$$.

*Lời giải.*

Theo tính chất đường phân giác:

$$\dfrac{DB}{DC} = \dfrac{AB}{AC} = \dfrac{8}{12} = \dfrac{2}{3} \implies \dfrac{DB}{2} = \dfrac{DC}{3}.$$

Áp dụng tính chất dãy tỉ số bằng nhau:

$$\dfrac{DB}{2} = \dfrac{DC}{3} = \dfrac{DC - DB}{3 - 2} = \dfrac{3}{1} = 3\text{ cm}.$$

Do đó $$DB = 2 \cdot 3 = 6\text{ cm}$$, $$DC = 3 \cdot 3 = 9\text{ cm}$$, và $$BC = DB + DC = 6 + 9 = 15\text{ cm}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Phân giác góc trong kết hợp phân giác góc ngoài).** Cho $$\triangle ABC$$ có $$AB = 6\text{ cm}$$, $$AC = 10\text{ cm}$$, $$BC = 8\text{ cm}$$. Tia phân giác góc trong tại $$A$$ cắt $$BC$$ tại $$D$$, tia phân giác góc ngoài tại $$A$$ cắt đường thẳng $$BC$$ tại $$E$$. Tính $$DB$$ và $$EB$$.

*Lời giải.*

- Với đường phân giác trong $$AD$$:

$$\dfrac{DB}{DC} = \dfrac{AB}{AC} = \dfrac{6}{10} = \dfrac{3}{5} \implies \dfrac{DB}{3} = \dfrac{DC}{5} = \dfrac{DB + DC}{3 + 5} = \dfrac{8}{8} = 1\text{ cm}.$$

Suy ra $$DB = 3\text{ cm}$$ (và $$DC = 5\text{ cm}$$).

- Với đường phân giác ngoài $$AE$$: vì $$AB < AC$$ nên $$EB < EC$$, suy ra $$E$$ nằm trên tia đối của tia $$BC$$, tức là $$EC = EB + BC = EB + 8$$. Theo tính chất đường phân giác góc ngoài:

$$\dfrac{EB}{EC} = \dfrac{AB}{AC} = \dfrac{3}{5} \implies \dfrac{EB}{EB + 8} = \dfrac{3}{5} \implies 5EB = 3EB + 24 \implies 2EB = 24 \implies EB = 12\text{ cm}.$$
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter32/21_03_vd3_phan_giac_trong_ngoai.svg' | relative_url }}" alt="Phân giác trong AD và phân giác ngoài AE vuông góc" style="max-width:440px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Kết hợp tính chất đường phân giác và định lí Thalès).** Cho $$\triangle ABC$$ có $$AB = 9\text{ cm}$$, $$AC = 15\text{ cm}$$, đường phân giác $$AD$$ ($$D \in BC$$). Qua $$D$$ kẻ đường thẳng song song với $$AB$$ cắt $$AC$$ tại $$E$$. Tính độ dài $$AE$$ và $$DE$$.

*Lời giải.*

Vì $$DE \parallel AB$$ nên theo định lí Thalès và tính chất đường phân giác:

$$\dfrac{AE}{EC} = \dfrac{BD}{DC} = \dfrac{AB}{AC} = \dfrac{9}{15} = \dfrac{3}{5}.$$

Suy ra $$\dfrac{AE}{3} = \dfrac{EC}{5} = \dfrac{AE + EC}{3 + 5} = \dfrac{15}{8} \implies AE = \dfrac{3 \cdot 15}{8} = \dfrac{45}{8} = 5{,}625\text{ cm}$$.

Mặt khác, vì $$DE \parallel AB$$ nên $$\widehat{EDA} = \widehat{DAB}$$ (so le trong), mà $$\widehat{DAB} = \widehat{EAD}$$ ($$AD$$ là phân giác). Do đó $$\widehat{EDA} = \widehat{EAD}$$, suy ra $$\triangle AED$$ cân tại $$E$$, vậy $$DE = AE = 5{,}625\text{ cm}$$.
</div>

## Ứng dụng

- **Bố trí trạm trung chuyển theo tỉ lệ khoảng cách:** Khi cần đặt một điểm tiếp tế $$D$$ trên tuyến đường thẳng nối hai khu dân cư $$B$$ và $$C$$ sao cho hướng nhìn từ trung tâm điều phối $$A$$ chia đôi góc $$\widehat{BAC}$$, tính chất đường phân giác cho biết ngay vị trí $$D$$ lệch về phía khu dân cư gần $$A$$ hơn theo đúng tỉ lệ $$AB : AC$$.
- **Xác định tâm đường tròn nội tiếp tam giác:** Ba đường phân giác trong của $$\triangle ABC$$ đồng quy tại tâm đường tròn nội tiếp $$I$$. Nhờ tính chất đường phân giác, ta tính được ngay tỉ số $$\dfrac{AI}{ID} = \dfrac{AB + AC}{BC}$$ để định vị điểm $$I$$ trong thiết kế kĩ thuật.
- **Định luật phản xạ ánh sáng:** Tia sáng phản xạ trên gương phẳng tuân theo quy luật góc tới bằng góc phản xạ — tức là đường pháp tuyến tại điểm phản xạ chính là đường phân giác của góc tạo bởi tia tới và tia phản xạ.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa tính chất đường phân giác AD trong tam giác ABC]({{ site.baseurl }}/public/images/chapter32/ex_21_03_bisector_ratio.svg)

1. Cho $$\triangle ABC$$ có $$AB = 9\text{ cm}$$, $$AC = 12\text{ cm}$$, $$BC = 14\text{ cm}$$, đường phân giác $$AD$$ ($$D \in BC$$). Tính độ dài $$DB$$ và $$DC$$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $$\dfrac{DB}{DC} = \dfrac{AB}{AC} = \dfrac{9}{12} = \dfrac{3}{4} \implies \dfrac{DB}{3} = \dfrac{DC}{4} = \dfrac{DB + DC}{3 + 4} = \dfrac{14}{7} = 2\text{ cm}$$.
Vậy $$DB = 6\text{ cm}$$ và $$DC = 8\text{ cm}$$.

</details>

2. Cho $$\triangle MNP$$ có $$MN = 5\text{ cm}$$, $$MP = 7{,}5\text{ cm}$$. Đường phân giác $$MK$$ ($$K \in NP$$) chia $$NP$$ thành hai đoạn, biết $$KN = 3\text{ cm}$$. Tính $$KP$$ và $$NP$$.

<details markdown="1">
<summary>Đáp án</summary>

Theo tính chất đường phân giác: $$\dfrac{KN}{KP} = \dfrac{MN}{MP} \implies \dfrac{3}{KP} = \dfrac{5}{7{,}5} = \dfrac{2}{3} \implies KP = \dfrac{3 \cdot 3}{2} = 4{,}5\text{ cm}$$.
Suy ra $$NP = KN + KP = 3 + 4{,}5 = 7{,}5\text{ cm}$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa tránh nhầm cặp cạnh kề tỉ số đường phân giác]({{ site.baseurl }}/public/images/chapter32/ex_21_03_bisector_trap.svg)

1. Bạn Minh viết: *"Trong $$\triangle ABC$$ có đường phân giác $$AD$$ ($$D \in BC$$) thì $$\dfrac{DB}{DC} = \dfrac{AC}{AB}$$."* Bạn Minh đã nhầm lẫn ở điểm nào? Nếu $$\triangle ABC$$ có $$AB = 5\text{ cm}, AC = 10\text{ cm}, BC = 9\text{ cm}$$ thì độ dài đúng của $$DB$$ là bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

Bạn Minh viết ngược cặp cạnh kề tương ứng ở vế phải: $$DB$$ kề với $$AB$$, còn $$DC$$ kề với $$AC$$, nên tỉ lệ thức đúng phải là $$\dfrac{DB}{DC} = \dfrac{AB}{AC}$$.
Với $$AB = 5\text{ cm}, AC = 10\text{ cm}, BC = 9\text{ cm}$$, ta có $$\dfrac{DB}{DC} = \dfrac{5}{10} = \dfrac{1}{2} \implies DB = \dfrac{1}{3} \cdot 9 = 3\text{ cm}$$.

</details>

2. Cho $$\triangle ABC$$ có $$AB = AC = 10\text{ cm}$$, $$BC = 12\text{ cm}$$. Đường phân giác góc trong $$AD$$ chia $$BC$$ thành hai đoạn dài bao nhiêu? Tia phân giác góc ngoài tại đỉnh $$A$$ có cắt đường thẳng $$BC$$ không?

<details markdown="1">
<summary>Đáp án</summary>

Vì $$\dfrac{DB}{DC} = \dfrac{AB}{AC} = \dfrac{10}{10} = 1$$ nên $$DB = DC = \dfrac{12}{2} = 6\text{ cm}$$.
Vì $$\triangle ABC$$ cân tại $$A$$ nên tia phân giác góc ngoài tại đỉnh $$A$$ song song với $$BC$$, do đó **không cắt** đường thẳng $$BC$$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Cho $$\triangle ABC$$ có ba đường phân giác trong là $$AD, BE, CF$$ ($$D \in BC, E \in CA, F \in AB$$). Chứng minh rằng:

$$\dfrac{DB}{DC} \cdot \dfrac{EC}{EA} \cdot \dfrac{FA}{FB} = 1.$$

<details markdown="1">
<summary>Đáp án</summary>

Áp dụng tính chất đường phân giác cho từng góc của $$\triangle ABC$$:

$$\dfrac{DB}{DC} = \dfrac{AB}{AC}, \qquad \dfrac{EC}{EA} = \dfrac{BC}{BA}, \qquad \dfrac{FA}{FB} = \dfrac{CA}{CB}.$$

Nhân vế theo vế ba đẳng thức trên:

$$\dfrac{DB}{DC} \cdot \dfrac{EC}{EA} \cdot \dfrac{FA}{FB} = \dfrac{AB}{AC} \cdot \dfrac{BC}{BA} \cdot \dfrac{CA}{CB} = 1.$$

</details>

2. Cho $$\triangle ABC$$ có đường trung tuyến $$AM$$. Tia phân giác của $$\widehat{AMB}$$ cắt cạnh $$AB$$ tại $$D$$, tia phân giác của $$\widehat{AMC}$$ cắt cạnh $$AC$$ tại $$E$$. Chứng minh rằng $$DE \parallel BC$$.

<details markdown="1">
<summary>Đáp án</summary>

- Trong $$\triangle ABM$$, $$MD$$ là phân giác của $$\widehat{AMB}$$ nên $$\dfrac{AD}{DB} = \dfrac{MA}{MB}$$.
- Trong $$\triangle ACM$$, $$ME$$ là phân giác của $$\widehat{AMC}$$ nên $$\dfrac{AE}{EC} = \dfrac{MA}{MC}$$.

Vì $$AM$$ là đường trung tuyến nên $$MB = MC$$, suy ra $$\dfrac{AD}{DB} = \dfrac{AE}{EC}$$. Theo **định lí Thalès đảo**, ta có $$DE \parallel BC$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Cho $$\triangle ABC$$ có $$AB < AC$$. Xét ba đường xuất phát từ đỉnh $$A$$ xuống cạnh $$BC$$: **đường trung tuyến $$AM$$**, **đường phân giác $$AD$$** và **đường cao $$AH$$**.

| Đường đặc biệt | Tính chất xác định vị trí chân đường trên $$BC$$ | Trường hợp $$AB = AC$$ |
| :--- | :--- | :--- |
| Đường trung tuyến $$AM$$ | $$MB = MC = \dfrac{1}{2}BC$$ | Trùng với $$AD$$ và $$AH$$ |
| Đường phân giác $$AD$$ | $$\dfrac{DB}{DC} = \dfrac{AB}{AC}$$ | Trùng với $$AM$$ và $$AH$$ |
| Đường cao $$AH$$ | $$AH \perp BC$$ | Trùng với $$AM$$ và $$AD$$ |

Nhận định: *"Khi $$AB < AC$$, chân đường phân giác $$D$$ luôn nằm giữa $$B$$ và trung điểm $$M$$ của $$BC$$."* Nhận định này đúng hay sai? Hãy chứng minh.

<details markdown="1">
<summary>Đáp án</summary>

Nhận định đó **đúng**. Vì $$AB < AC$$ nên theo tính chất đường phân giác:

$$\dfrac{DB}{DC} = \dfrac{AB}{AC} < 1 \implies DB < DC.$$

Cộng $$DB$$ vào hai vế, ta có $$2DB < DB + DC = BC \implies DB < \dfrac{1}{2}BC = MB$$. Vì $$D$$ và $$M$$ cùng nằm trên đoạn $$BC$$ và $$DB < MB$$ nên $$D$$ luôn nằm giữa $$B$$ và $$M$$.

</details>

### Bậc 5: Khám phá mở rộng

Trong Ví dụ 3 ($$\triangle ABC$$ có $$AB = 6\text{ cm}, AC = 10\text{ cm}, BC = 8\text{ cm}$$), ta đã tìm được chân đường phân giác trong $$D$$ ($$DB = 3\text{ cm}$$) và chân đường phân giác ngoài $$E$$ ($$EB = 12\text{ cm}$$). Hãy tính số đo góc $$\widehat{DAE}$$, sau đó tính độ dài $$DE$$ và vị trí trung điểm $$O$$ của $$DE$$. Nếu vẽ đường tròn đường kính $$DE$$, bạn nhận thấy điều gì đặc biệt về tỉ số khoảng cách từ mỗi điểm trên đường tròn đó tới $$B$$ và $$C$$?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $$\triangle ABC$$ có $$AB = 4\text{ cm}, AC = 8\text{ cm}$$, đường phân giác $$AD$$ ($$D \in BC$$). Tính tỉ số $$\dfrac{DB}{DC}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{DB}{DC} = \dfrac{AB}{AC} = \dfrac{4}{8} = \dfrac{1}{2}$$.

</details>

**Bài tập 2 (Thông hiểu).** Cho $$\triangle ABC$$ có $$AB = 12\text{ cm}, AC = 15\text{ cm}$$, đường phân giác $$AD$$ chia $$BC$$ thành hai đoạn, biết $$BD = 4\text{ cm}$$. Tính $$DC$$ và $$BC$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{BD}{DC} = \dfrac{AB}{AC} \implies \dfrac{4}{DC} = \dfrac{12}{15} = \dfrac{4}{5} \implies DC = 5\text{ cm}$$.
Vậy $$BC = BD + DC = 4 + 5 = 9\text{ cm}$$.

</details>

**Bài tập 3 (Vận dụng).** Cho $$\triangle ABC$$ có $$AB = 6\text{ cm}, AC = 10\text{ cm}$$, đường phân giác $$AD$$ ($$D \in BC$$). Tính tỉ số diện tích của $$\triangle ABD$$ và $$\triangle ACD$$.

<details markdown="1">
<summary>Đáp án</summary>

Hai tam giác $$\triangle ABD$$ và $$\triangle ACD$$ có chung chiều cao hạ từ $$A$$ xuống $$BC$$, nên tỉ số diện tích bằng tỉ số hai đáy:
$$\dfrac{S_{\triangle ABD}}{S_{\triangle ACD}} = \dfrac{BD}{CD} = \dfrac{AB}{AC} = \dfrac{6}{10} = \dfrac{3}{5}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Phân giác góc trong:** Đường phân giác $$AD$$ ($$D \in BC$$) của $$\widehat{A}$$ thỏa mãn $$\dfrac{DB}{DC} = \dfrac{AB}{AC}$$.
- **Phân giác góc ngoài:** Tia phân giác góc ngoài tại $$A$$ cắt đường thẳng $$BC$$ tại $$E$$ (khi $$AB \ne AC$$) cũng thỏa mãn $$\dfrac{EB}{EC} = \dfrac{AB}{AC}$$.
- **Mẹo ghi nhớ thứ tự:** Đoạn nào kề cạnh nào thì đặt tương ứng trên cùng tử hoặc cùng mẫu ($$DB$$ đi với $$AB$$, $$DC$$ đi với $$AC$$).
</div>
