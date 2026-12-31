---
layout: post
title: "Xác suất thực nghiệm"
chapter: '18'
order: 4
lang: vi
categories:
- chapter18
lesson_type: required
excerpt: "Phép thử ngẫu nhiên, kết quả có thể, sự kiện và cách tính xác suất thực nghiệm qua thí nghiệm lặp đi lặp lại."
---

Khi tung một đồng xu cân đối, ta không thể đoán chắc lần tiếp theo sẽ ra mặt Sấp hay mặt Ngửa. Nhưng nếu kiên nhẫn tung $$1\,000$$ lần, một quy luật bất ngờ hiện ra: tỷ lệ lần xuất hiện mặt Ngửa luôn tiến sát về mức $$0{,}5$$ ($$50\%$$).

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- liệt kê tất cả các kết quả có thể của một phép thử nghiệm đơn giản (tung đồng xu, gieo xúc xắc, rút thẻ, lấy bóng);
- phân biệt sự kiện chắc chắn, sự kiện không thể và sự kiện có thể xảy ra;
- tính **xác suất thực nghiệm** của một sự kiện sau $$n$$ lần thử nghiệm lặp lại;
- giải thích được vì sao khi số lần thử $$n$$ càng lớn thì xác suất thực nghiệm càng ổn định.

</div>

## Bài toán mở đầu

Trong giờ ra chơi, Minh và Lan chơi cờ cá ngựa. Sau $$10$$ lượt gieo đầu tiên mà vẫn chưa thấy mặt $$6$$ chấm xuất hiện, Minh liền than: "Con xúc xắc này chắc chắn bị hỏng rồi!" Lan lắc đầu: "Mới gieo có $$10$$ lần thì chưa kết luận được đâu; nếu kiên nhẫn gieo $$100$$ hay $$1\,000$$ lần, mọi chuyện sẽ khác hẳn đấy!"

Lời nhận xét của Lan gợi ra một ý tưởng thú vị: dù từng lần gieo riêng lẻ mang tính ngẫu nhiên không thể đoán trước, liệu ta có thể đo lường được "khả năng xảy ra" của một sự kiện bằng cách thực hiện thí nghiệm lặp đi lặp lại thật nhiều lần không?

**Câu hỏi:** Xác suất thực nghiệm của một sự kiện được tính như thế nào, và điều gì xảy ra với con số đó khi số lần thử nghiệm tăng lên rất lớn?

## Trực giác và Khám phá

Trong một phép thử ngẫu nhiên — như tung đồng xu hay gieo xúc xắc — mỗi lần thực hiện chỉ cho ra **một kết quả**, nhưng trước khi làm ta biết trước toàn bộ danh sách các **kết quả có thể xảy ra**. Có những sự kiện ta biết chắc chắn sẽ xảy ra (như gieo xúc xắc được số chấm nhỏ hơn $$7$$), có những sự kiện không bao giờ xảy ra (như gieo được mặt $$8$$ chấm), và phần thú vị nhất là những sự kiện **có thể** xảy ra.

Để đo mức độ thường xuyên của một sự kiện $$E$$, ta làm thí nghiệm lặp lại $$n$$ lần giống nhau và đếm số lần $$k$$ mà $$E$$ xuất hiện, rồi lập tỉ số $$\dfrac{k}{n}$$. Khi $$n$$ còn nhỏ (như $$n = 10$$), tỉ số này có thể nhảy vọt lên $$0{,}7$$ hoặc tụt xuống $$0{,}2$$ rất thất thường. Nhưng khi $$n$$ tăng lên $$100$$, rồi $$1\,000$$ lần, những dao động ngẫu nhiên tự triệt tiêu lẫn nhau và tỉ số $$\dfrac{k}{n}$$ dần ổn định quanh một giá trị xác định.

Hãy bấm tung $$10$$, $$100$$ hay $$1\,000$$ lần trong mô phỏng tương tác dưới đây để tận mắt quan sát đường biểu diễn xác suất thực nghiệm hội tụ về mức ổn định:

{% include interactive-frame.html path="interactives/chapter18/coin-dice-sim.html" title="Minh hoạ: Mô phỏng tung đồng xu và gieo xúc xắc" description="Chạy thử nghiệm nhiều lần để quan sát tần số tương đối và xác suất thực nghiệm." height="430px" %}

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phép thử nghiệm và kết quả có thể).**
Hoạt động lặp đi lặp lại nhiều lần trong điều kiện giống nhau mà kết quả của mỗi lần không đoán trước được gọi là **phép thử nghiệm** (ngẫu nhiên). Tất cả các kết quả có thể thu được tạo thành tập hợp các **kết quả có thể** của phép thử.

- Khi tung $$1$$ đồng xu, tập hợp các kết quả có thể là $$\{\text{Sấp (S)}, \text{Ngửa (N)}\}$$.
- Khi gieo $$1$$ con xúc xắc $$6$$ mặt, tập hợp các kết quả có thể là $$\{1, 2, 3, 4, 5, 6\}$$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Sự kiện chắc chắn, không thể và có thể).**
Khi thực hiện một phép thử nghiệm:

- **Sự kiện chắc chắn** là sự kiện luôn luôn xảy ra trong mọi lần thử.
- **Sự kiện không thể** là sự kiện không bao giờ xảy ra trong bất kì lần thử nào.
- **Sự kiện có thể** là sự kiện có khả năng xảy ra hoặc không xảy ra tùy theo từng lần thử.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Xác suất thực nghiệm).**
Thực hiện lặp đi lặp lại một hoạt động (như tung đồng xu, gieo xúc xắc, lấy bóng) $$n$$ lần. Nếu sự kiện $$E$$ xảy ra $$k$$ lần ($$0 \le k \le n$$) thì **xác suất thực nghiệm** của sự kiện $$E$$ là tỉ số:

$$P_{\text{thực nghiệm}}(E) = \dfrac{k}{n}.$$
</div>

<div class="textbook-statement" markdown="1">
**Tính chất (Miền giá trị và tính ổn định).**
1. Vì $$0 \le k \le n$$ với $$n > 0$$, nên xác suất thực nghiệm luôn thỏa mãn $$0 \le P_{\text{thực nghiệm}}(E) \le 1$$ (hay từ $$0\%$$ đến $$100\%$$).
2. Nếu $$E$$ là sự kiện không thể thì $$k = 0 \implies P_{\text{thực nghiệm}}(E) = 0$$. Nếu $$E$$ là sự kiện chắc chắn thì $$k = n \implies P_{\text{thực nghiệm}}(E) = 1$$.
3. Khi số lần thử $$n$$ càng lớn, xác suất thực nghiệm $$P_{\text{thực nghiệm}}(E)$$ càng ổn định (ít dao động) quanh một giá trị xác định gọi là xác suất lí thuyết.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp.**
1. **Nhầm lẫn "sự kiện độc lập":** nếu tung đồng xu $$4$$ lần liên tiếp đều ra mặt Sấp, nhiều bạn nghĩ lần thứ $$5$$ "chắc chắn phải ra Ngửa để bù lại". Thực tế, đồng xu không có trí nhớ — ở lần thứ $$5$$, khả năng ra Sấp hay Ngửa vẫn như nhau!
2. **Đánh đồng kết quả của mẫu nhỏ:** nếu gieo xúc xắc $$10$$ lần mà mặt $$6$$ chấm không xuất hiện ($$P_{\text{thực nghiệm}} = 0$$), ta **không được** kết luận mặt $$6$$ chấm là sự kiện không thể; số lần thử $$n = 10$$ còn quá nhỏ.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính xác suất thực nghiệm khi gieo xúc xắc).**
Gieo một con xúc xắc $$50$$ lần, thấy mặt $$6$$ chấm xuất hiện $$9$$ lần, mặt có số chấm chẵn xuất hiện $$26$$ lần. Tính xác suất thực nghiệm của:
a) Sự kiện $$A$$: "Xuất hiện mặt $$6$$ chấm".
b) Sự kiện $$B$$: "Xuất hiện mặt có số chấm chẵn".
c) Sự kiện $$C$$: "Xuất hiện mặt có số chấm lẻ".

*Giải.*
a) $$P_{\text{thực nghiệm}}(A) = \dfrac{9}{50} = 0{,}18 = 18\%$$.
b) $$P_{\text{thực nghiệm}}(B) = \dfrac{26}{50} = 0{,}52 = 52\%$$.
c) Số lần xuất hiện mặt có số chấm lẻ là $$50 - 26 = 24$$ (lần). Do đó:

$$P_{\text{thực nghiệm}}(C) = \dfrac{24}{50} = 0{,}48 = 48\%.$$

Nhận xét: $$P_{\text{thực nghiệm}}(B) + P_{\text{thực nghiệm}}(C) = 0{,}52 + 0{,}48 = 1$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính xác suất thực nghiệm từ bảng thống kê thí nghiệm).**
Trong một hộp kín có một số viên bi xanh, đỏ và vàng giống nhau về kích thước. Thực hiện phép thử: lấy ngẫu nhiên $$1$$ viên bi, ghi lại màu rồi bỏ lại vào hộp, lặp lại $$60$$ lần thu được bảng sau:

| Màu bi | Xanh | Đỏ | Vàng |
|---|---|---|---|
| **Số lần xuất hiện** | $$27$$ | $$21$$ | $$12$$ |

Tính xác suất thực nghiệm của sự kiện lấy được bi xanh, bi vàng, và sự kiện "không lấy được bi vàng".

*Giải.*
Kiểm tra tổng số lần thử: $$n = 27 + 21 + 12 = 60$$.
- Xác suất thực nghiệm lấy được bi xanh: $$\dfrac{27}{60} = 0{,}45 = 45\%$$.
- Xác suất thực nghiệm lấy được bi vàng: $$\dfrac{12}{60} = 0{,}20 = 20\%$$.
- Số lần không lấy được bi vàng (tức là lấy được bi xanh hoặc đỏ) là $$27 + 21 = 48$$ lần. Do đó:

$$P_{\text{thực nghiệm}}(\text{không lấy được bi vàng}) = \dfrac{48}{60} = 0{,}80 = 80\%.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Gộp hai đợt thí nghiệm để quan sát sự ổn định).**
An tung một đồng xu trong hai đợt:
- Đợt 1: tung $$20$$ lần, được $$13$$ lần mặt Ngửa.
- Đợt 2: tung tiếp $$80$$ lần, được $$39$$ lần mặt Ngửa.
Tính xác suất thực nghiệm xuất hiện mặt Ngửa ở từng đợt và khi gộp chung cả $$100$$ lần tung.

*Giải.*
- Đợt 1 ($$n_1 = 20$$): $$P_1 = \dfrac{13}{20} = 0{,}65$$ ($$65\%$$).
- Đợt 2 ($$n_2 = 80$$): $$P_2 = \dfrac{39}{80} = 0{,}4875$$ ($$48{,}75\%$$).
- Gộp cả hai đợt ($$n = 20 + 80 = 100$$, tổng số lần Ngửa $$k = 13 + 39 = 52$$):

$$P_{\text{gộp}} = \dfrac{52}{100} = 0{,}52\text{ (tức } 52\%\text{)}.$$

Ta thấy khi $$n$$ tăng từ $$20$$ lên $$100$$, xác suất thực nghiệm giảm dao động và tiến gần về mức $$0{,}5$$ ($$50\%$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Ước lượng số lượng trong thực tế từ xác suất thực nghiệm).**
Một xưởng sản xuất kiểm tra ngẫu nhiên $$250$$ bóng đèn vừa xuất xưởng thì phát hiện $$10$$ bóng bị lỗi.
a) Tính xác suất thực nghiệm lấy phải bóng đèn lỗi.
b) Nếu lô hàng có $$5\,000$$ bóng đèn sản xuất trong cùng điều kiện, dự đoán có khoảng bao nhiêu bóng đạt chuẩn?

*Giải.*
a) Xác suất thực nghiệm lấy phải bóng đèn lỗi là:

$$P(\text{lỗi}) = \dfrac{10}{250} = 0{,}04 = 4\%.$$

b) Xác suất thực nghiệm lấy được bóng đạt chuẩn là $$1 - 0{,}04 = 0{,}96$$ ($$96\%$$).
Số bóng đèn đạt chuẩn dự kiến trong lô $$5\,000$$ bóng là:

$$5\,000 \cdot 0{,}96 = 4\,800\text{ (bóng)}.$$
</div>

## Ứng dụng

Xác suất thực nghiệm nối giữa toán học và thế giới thực bất định:

- **Kiểm định chất lượng sản phẩm (QC):** Trong nhà máy sản xuất hàng triệu linh kiện hay bóng đèn, không thể đập vỡ hay thử hết $$100\%$$ sản phẩm. Kĩ sư lấy mẫu ngẫu nhiên vài trăm sản phẩm để tính xác suất thực nghiệm hàng lỗi, từ đó quyết định lô hàng có đạt chuẩn hay không.
- **Y tế và thử nghiệm vắc-xin:** Trước khi cấp phép một loại thuốc hay vắc-xin mới, các nhà khoa học thử nghiệm trên hàng chục nghìn tình nguyện viên để tính xác suất thực nghiệm hiệu quả phòng bệnh và tỉ lệ tác dụng phụ.
- **Dự báo thời tiết và bảo hiểm:** Khi bản tin nói "xác suất có mưa hôm nay là $$70\%$$", con số đó được ước lượng từ lịch sử hàng nghìn ngày có điều kiện khí quyển tương tự trong quá khứ.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa xác suất thực nghiệm quay vòng tròn]({{ site.baseurl }}/public/images/chapter18/ex_07_04_exp_prob.svg)

**Bài 1.** Quay một tấm bìa hình tròn có gắn mũi tên và chia thành các ô màu $$40$$ lần, thấy mũi tên dừng ở ô màu xanh $$14$$ lần. Tính xác suất thực nghiệm của sự kiện mũi tên dừng ở ô màu xanh.

<details markdown="1">
<summary>Đáp án</summary>

$$P_{\text{thực nghiệm}}(\text{ô xanh}) = \dfrac{14}{40} = \dfrac{7}{20} = 0{,}35 = 35\%.$$

</details>

**Bài 2.** Một hộp chứa các thẻ được đánh số từ $$1$$ đến $$5$$. Rút ngẫu nhiên $$1$$ thẻ từ hộp. Xác định xem mỗi sự kiện sau là *chắc chắn*, *không thể* hay *có thể*:
a) Rút được thẻ ghi số lẻ.
b) Rút được thẻ ghi số nhỏ hơn $$10$$.
c) Rút được thẻ ghi số $$0$$.

<details markdown="1">
<summary>Đáp án</summary>

a) Có thể xảy ra (vì có các thẻ $$1, 3, 5$$ và $$2, 4$$).
b) Chắc chắn xảy ra (vì mọi số từ $$1$$ đến $$5$$ đều nhỏ hơn $$10$$).
c) Không thể xảy ra (vì không có thẻ nào ghi số $$0$$).

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Bình nói: "Vì xác suất thực nghiệm là tỉ số $$\dfrac{k}{n}$$ nên kết quả tính ra có thể bằng $$1{,}2$$ nếu sự kiện đó xảy ra rất nhiều lần." Theo em, phát biểu của Bình đúng hay sai? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Sai. Trong $$n$$ lần thực hiện phép thử, số lần xảy ra $$k$$ của một sự kiện không bao giờ vượt quá tổng số lần thử $$n$$ ($$0 \le k \le n$$). Do đó $$\dfrac{k}{n} \le 1$$ luôn đúng; xác suất thực nghiệm không thể bằng $$1{,}2$$.

</details>

**Bài 4.** Khi tung một đồng xu $$10$$ lần, An thu được $$8$$ lần mặt Sấp nên kết luận: "Đồng xu này bị lệch nặng, vì xác suất ra Sấp tới $$80\%$$!" Em sẽ giải thích cho An thế nào?

<details markdown="1">
<summary>Đáp án</summary>

Với $$n = 10$$ lần tung, cỡ mẫu còn quá nhỏ nên xác suất thực nghiệm dao động rất mạnh — việc ra $$8$$ lần Sấp hoàn toàn có thể xảy ra ngẫu nhiên với một đồng xu bình thường. Muốn kiểm tra đồng xu có bị lệch hay không, cần tung ít nhất vài trăm đến hàng nghìn lần để xem tỉ số $$\dfrac{k}{n}$$ có tiến về gần $$0{,}5$$ hay không.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Thực hiện gieo hai đồng xu cùng lúc $$100$$ lần và ghi lại kết quả theo bảng:

| Kết quả | Hai mặt Sấp (SS) | Một Sấp, một Ngửa (SN hoặc NS) | Hai mặt Ngửa (NN) |
|---|---|---|---|
| **Số lần** | $$24$$ | $$51$$ | $$25$$ |

a) Tính xác suất thực nghiệm của sự kiện "Có ít nhất $$1$$ mặt Ngửa".
b) Tính xác suất thực nghiệm của sự kiện "Hai đồng xu ra mặt giống nhau".

<details markdown="1">
<summary>Đáp án</summary>

a) "Có ít nhất $$1$$ mặt Ngửa" gồm trường hợp $$1$$ Sấp $$1$$ Ngửa ($$51$$ lần) và $$2$$ Ngửa ($$25$$ lần):
Số lần xảy ra: $$51 + 25 = 76$$ (hoặc $$100 - 24 = 76$$).
Xác suất thực nghiệm: $$\dfrac{76}{100} = 0{,}76 = 76\%$$.

b) "Hai đồng xu ra mặt giống nhau" gồm hai mặt Sấp ($$24$$ lần) và hai mặt Ngửa ($$25$$ lần):
Số lần xảy ra: $$24 + 25 = 49$$.
Xác suất thực nghiệm: $$\dfrac{49}{100} = 0{,}49 = 49\%$$.

</details>

**Bài 6.** Trong $$n$$ lần thử nghiệm, giả sử sự kiện $$E$$ xảy ra $$k$$ lần. Hãy chứng tỏ rằng xác suất thực nghiệm của sự kiện "không xảy ra $$E$$" cộng với xác suất thực nghiệm của sự kiện $$E$$ luôn bằng $$1$$.

<details markdown="1">
<summary>Đáp án</summary>

Trong $$n$$ lần thử, nếu sự kiện $$E$$ xảy ra $$k$$ lần thì sự kiện "không xảy ra $$E$$" xảy ra đúng $$n - k$$ lần.
Tổng hai xác suất thực nghiệm là:

$$P_{\text{thực nghiệm}}(E) + P_{\text{thực nghiệm}}(\text{không } E) = \dfrac{k}{n} + \dfrac{n - k}{n} = \dfrac{k + n - k}{n} = \dfrac{n}{n} = 1.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Một trò chơi quay số có giải thưởng gồm $$3$$ ô màu: Đỏ, Vàng, Xanh (các ô có kích thước chưa biết). Một người chơi quay thử $$200$$ lần thấy ra Đỏ $$102$$ lần, Vàng $$58$$ lần, Xanh $$40$$ lần. Dựa vào xác suất thực nghiệm, hãy suy đoán ô màu nào chiếm diện tích lớn nhất trên vòng quay và ước lượng tỉ lệ diện tích của mỗi ô màu.

<details markdown="1">
<summary>Đáp án</summary>

Xác suất thực nghiệm tương ứng: Đỏ $$\dfrac{102}{200} = 51\%$$, Vàng $$\dfrac{58}{200} = 29\%$$, Xanh $$\dfrac{40}{200} = 20\%$$.
Vì số lần thử $$n = 200$$ khá lớn, ta có thể suy đoán ô **Đỏ** chiếm diện tích lớn nhất (khoảng một nửa vòng quay, $$\approx 50\%$$), ô Vàng khoảng $$30\%$$ và ô Xanh nhỏ nhất khoảng $$20\%$$.

</details>

**Bài 8.** Trong một lớp học, cô giáo tung đồng xu $$5$$ lần liên tiếp đều ra mặt Ngửa. Nhiều bạn reo lên: "Lần thứ $$6$$ chắc chắn ra mặt Sấp!" Ý kiến đó đúng hay sai? Nếu thực hiện thí nghiệm $$1\,000$$ lần nữa tính từ lần thứ $$6$$, liệu số lần Sấp có nhất thiết phải "đuổi kịp" để bù lại $$5$$ lần Ngửa ban đầu không?

<details markdown="1">
<summary>Đáp án</summary>

Ý kiến đó **sai**. Mỗi lần tung đồng xu là độc lập, xác suất ra Sấp ở lần thứ $$6$$ không hề thay đổi. Nếu tung thêm $$1\,000$$ lần, $$5$$ lần lệch ban đầu chia cho $$1\,005$$ trở nên rất nhỏ ($$\approx 0{,}005$$), nên tỉ số chung $$\dfrac{k}{n}$$ vẫn tự động tiến gần $$0{,}5$$ mà đồng xu không cần phải "cố tình bù lại" những lần Sấp bị thiếu.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 9.** Em hãy tự thực hiện một thí nghiệm nhỏ tại nhà: gieo một nắp chai nhựa (hoặc một cục tẩy hình hộp chữ nhật) $$50$$ lần lên mặt bàn phẳng, ghi lại số lần nắp chai nằm ngửa và số lần nằm úp, rồi tính xác suất thực nghiệm cho mỗi trạng thái. Theo em, vì sao kết quả của nắp chai lại không gần $$50\% - 50\%$$ như đồng xu?

**Bài 10.** Hãy mở công cụ mô phỏng tương tác ở mục **Trực giác và Khám phá**, chạy $$3$$ lượt thử nghiệm độc lập với $$n = 10$$, rồi $$3$$ lượt với $$n = 1\,000$$. Ghi lại mức chênh lệch lớn nhất giữa các lượt trong mỗi trường hợp và rút ra nhận xét về vai trò của kích thước mẫu $$n$$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Một hộp có $$5$$ quả bóng màu xanh và $$3$$ quả bóng màu đỏ giống nhau về kích thước. Lấy ngẫu nhiên $$1$$ quả bóng. Sự kiện nào dưới đây là chắc chắn, không thể, có thể?
a) Lấy được quả bóng màu vàng.
b) Lấy được quả bóng màu xanh.
c) Lấy được quả bóng màu xanh hoặc màu đỏ.

<details markdown="1">
<summary>Đáp án</summary>

a) Không thể (trong hộp không có bóng vàng).
b) Có thể xảy ra.
c) Chắc chắn xảy ra (vì hộp chỉ có bóng xanh và bóng đỏ).

</details>

**Bài tập 2 (Thông hiểu).** Minh tung đồng xu $$40$$ lần thì có $$17$$ lần ra mặt Sấp. Tính xác suất thực nghiệm của sự kiện "xuất hiện mặt Ngửa".

<details markdown="1">
<summary>Đáp án</summary>

Số lần xuất hiện mặt Ngửa là $$40 - 17 = 23$$ lần.
Xác suất thực nghiệm ra mặt Ngửa là $$\dfrac{23}{40} = 0{,}575$$ (tức $$57{,}5\%$$).

</details>

**Bài tập 3 (Vận dụng).** Một cầu thủ bóng rổ thực hiện $$80$$ cú ném phạt và ghi điểm $$64$$ lần. Nếu giữ nguyên phong độ đó, dự đoán trong $$25$$ cú ném phạt tiếp theo cầu thủ đó sẽ ghi điểm khoảng bao nhiêu lần?

<details markdown="1">
<summary>Đáp án</summary>

Xác suất thực nghiệm ném trúng rổ là $$\dfrac{64}{80} = 0{,}8 = 80\%$$.
Số lần ghi điểm dự kiến trong $$25$$ cú ném tiếp theo: $$25 \cdot 0{,}8 = 20$$ lần.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Một phép thử ngẫu nhiên có tập hợp các **kết quả có thể** xác định; sự kiện có thể phân thành *chắc chắn*, *không thể* và *có thể* xảy ra.
- **Xác suất thực nghiệm** của sự kiện $$E$$ sau $$n$$ lần thử là $$P_{\text{thực nghiệm}}(E) = \dfrac{k}{n}$$, luôn nằm trong đoạn từ $$0$$ đến $$1$$.
- Số lần thử $$n$$ càng lớn thì xác suất thực nghiệm càng ổn định quanh một giá trị xác định.
</div>
