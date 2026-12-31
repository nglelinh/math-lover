---
layout: post
title: "Làm quen với biến cố"
chapter: '26'
order: 4
lang: vi
categories:
- chapter26
lesson_type: required
excerpt: "Phân biệt biến cố chắc chắn, biến cố không thể và biến cố ngẫu nhiên trong các phép thử đơn giản."
---

Mỗi sáng thức dậy, chuyện mặt trời mọc ở hướng Đông là điều chắc chắn; chuyện tung một đồng xu mà ra cả hai mặt Sấp và Ngửa cùng lúc trong một lần tung là điều không thể; còn chuyện chiều nay trời có mưa hay không lại là điều ngẫu nhiên. Toán học gọi những sự kiện như vậy là các **biến cố**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết phép thử ngẫu nhiên và liệt kê được tập hợp các kết quả có thể của phép thử đơn giản;
- phân biệt rõ ba loại biến cố: **biến cố chắc chắn**, **biến cố không thể** và **biến cố ngẫu nhiên**;
- xác định được tập hợp các **kết quả thuận lợi** cho một biến cố trong phép thử tung đồng xu, gieo xúc xắc, rút thẻ hoặc lấy bóng.

</div>

## Bài toán mở đầu

Trong một buổi sinh hoạt câu lạc bộ Toán học, thầy giáo đặt lên bàn một chiếc túi vải kín chứa $$5$$ tấm thẻ giống hệt nhau, đánh số lần lượt là $$2, 4, 6, 8, 10$$. Thầy mời ba bạn cùng dự đoán kết quả trước khi rút ngẫu nhiên $$1$$ tấm thẻ từ trong túi:
- **An đoán:** *"Chắc chắn rút được thẻ ghi số chẵn!"*
- **Bình đoán:** *"Nhỡ đâu rút trúng thẻ ghi số $$7$$ thì sao?"*
- **Chi đoán:** *"Mình nghĩ sẽ rút được thẻ ghi số chia hết cho $$3$$!"*

**Câu hỏi:** Trong ba dự đoán của An, Bình và Chi, dự đoán nào luôn đúng, dự đoán nào sai hoàn toàn ngay cả trước khi rút thẻ, và dự đoán nào phải chờ mở thẻ ra mới biết?

## Trực giác và Khám phá

Để trả lời câu hỏi trên, ta hãy nhìn vào **tất cả các khả năng có thể xảy ra** khi rút $$1$$ thẻ từ chiếc túi đó. Dù chưa biết tay sẽ chạm vào thẻ nào, ta biết chắc kết quả chỉ có thể rơi vào một trong $$5$$ con số:
$$\{2;\ 4;\ 6;\ 8;\ 10\}.$$
Hoạt động rút thẻ như vậy gọi là một **phép thử ngẫu nhiên** — ta không đoán trước được kết quả cụ thể từng lần, nhưng biết rõ toàn bộ "sân chơi" các kết quả có thể.

Bây giờ hãy đối chiếu lời của từng bạn với tập kết quả $$\{2; 4; 6; 8; 10\}$$:
- Lời của **An** (*"số chẵn"*): cả $$5$$ kết quả đều là số chẵn! Dù rút trúng thẻ nào thì lời An cũng đúng $$\to$$ đó là **biến cố chắc chắn**.
- Lời của **Bình** (*"số $$7$$"*): trong túi không có thẻ nào ghi số $$7$$! Dù rút thế nào cũng không bao giờ xảy ra $$\to$$ đó là **biến cố không thể**.
- Lời của **Chi** (*"số chia hết cho $$3$$"*): trong $$5$$ số có số $$6$$ chia hết cho $$3$$ (làm lời Chi đúng), còn $$2, 4, 8, 10$$ không chia hết cho $$3$$ (làm lời Chi sai). Vì có thể xảy ra mà cũng có thể không, đây là **biến cố ngẫu nhiên**.

Những kết quả cụ thể khiến biến cố đó xảy ra (như thẻ số $$6$$ đối với biến cố của Chi) được gọi là **kết quả thuận lợi** cho biến cố.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phép thử ngẫu nhiên và biến cố).**
- **Phép thử ngẫu nhiên** (gọi tắt là *phép thử*) là một hành động hay thí nghiệm mà ta không thể đoán trước kết quả cụ thể của nó, nhưng biết tập hợp tất cả các kết quả có thể xảy ra.
- **Biến cố** là một sự kiện (thường phát biểu dưới dạng một câu khẳng định) liên quan đến kết quả của phép thử đó.
- Mỗi kết quả của phép thử làm cho biến cố $$A$$ xảy ra được gọi là một **kết quả thuận lợi** cho biến cố $$A$$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Ba loại biến cố).** Xét một phép thử có tập hợp các kết quả có thể là $$\Omega$$:
- **Biến cố chắc chắn:** là biến cố biết trước **luôn xảy ra** (tất cả mọi kết quả trong $$\Omega$$ đều thuận lợi cho nó).
- **Biến cố không thể:** là biến cố biết trước **không bao giờ xảy ra** (không có kết quả nào trong $$\Omega$$ thuận lợi cho nó).
- **Biến cố ngẫu nhiên:** là biến cố không thể biết trước có xảy ra hay không (có ít nhất một kết quả làm nó xảy ra, và cũng có ít nhất một kết quả làm nó không xảy ra).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.** Rất nhiều bạn nhầm lẫn giữa **"biến cố rất khó xảy ra"** với **"biến cố không thể"**!
Ví dụ: Gieo một con xúc xắc cân đối $$5$$ lần liên tiếp và cả $$5$$ lần đều ra mặt $$6$$ chấm. Việc này cực kỳ hiếm gặp, nhưng vẫn **có thể xảy ra**, nên đó là **biến cố ngẫu nhiên**, tuyệt đối không phải biến cố không thể. Tương tự, một biến cố rất dễ xảy ra (như tung $$10$$ lần có ít nhất $$1$$ lần mặt Ngửa) vẫn là **biến cố ngẫu nhiên** chừng nào vẫn tồn tại khả năng nó không xảy ra (cả $$10$$ lần đều Sấp).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Gieo một con xúc xắc).** Gieo một con xúc xắc $$6$$ mặt thông thường (ghi số chấm từ $$1$$ đến $$6$$). Tập hợp các kết quả có thể là $$\Omega = \{1; 2; 3; 4; 5; 6\}$$. Xét các biến cố sau:
- $$A$$: *"Số chấm xuất hiện nhỏ hơn $$7$$"*.
- $$B$$: *"Số chấm xuất hiện bằng $$8$$"*.
- $$C$$: *"Số chấm xuất hiện là số nguyên tố"*.
- $$D$$: *"Số chấm xuất hiện là ước của $$6$$"*.

Hãy phân loại từng biến cố và chỉ ra các kết quả thuận lợi (nếu có).

**Lời giải.**
- $$A$$ là **biến cố chắc chắn**, vì cả $$6$$ mặt $$\{1; 2; 3; 4; 5; 6\}$$ đều nhỏ hơn $$7$$.
- $$B$$ là **biến cố không thể**, vì không có mặt nào có $$8$$ chấm (tập kết quả thuận lợi rỗng).
- $$C$$ là **biến cố ngẫu nhiên**. Các kết quả thuận lợi cho $$C$$ là $$\{2; 3; 5\}$$ (xảy ra khi ra $$2, 3$$ hoặc $$5$$; không xảy ra khi ra $$1, 4$$ hoặc $$6$$).
- $$D$$ là **biến cố ngẫu nhiên**. Các kết quả thuận lợi cho $$D$$ là $$\{1; 2; 3; 6\}$$ (vì $$4$$ và $$5$$ không phải ước của $$6$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tung hai đồng xu).** Tung đồng thời $$2$$ đồng xu phân biệt (một đồng xu $$1\,000$$ đồng và một đồng xu $$2\,000$$ đồng), mỗi đồng xu có hai mặt Sấp ($$S$$) và Ngửa ($$N$$).
a) Liệt kê tất cả các kết quả có thể của phép thử.
b) Phân loại các biến cố sau và liệt kê kết quả thuận lợi:
   - $$E$$: *"Có ít nhất một đồng xu xuất hiện mặt Ngửa"*;
   - $$F$$: *"Số mặt Sấp nhiều hơn $$2$$"*;
   - $$G$$: *"Cả hai đồng xu có tổng số mặt (Sấp cộng Ngửa) bằng $$2$$"*.

**Lời giải.**
a) Viết kết quả dưới dạng cặp (mặt đồng $$1\,000$$, mặt đồng $$2\,000$$), ta có $$4$$ kết quả có thể:
$$\Omega = \{SS;\ SN;\ NS;\ NN\}.$$

b) Đối chiếu với $$\Omega$$:
- $$E$$ là **biến cố ngẫu nhiên**, có $$3$$ kết quả thuận lợi là $$\{SN;\ NS;\ NN\}$$ (còn kết quả $$SS$$ làm $$E$$ không xảy ra).
- $$F$$ là **biến cố không thể**, vì chỉ có $$2$$ đồng xu nên tối đa chỉ có $$2$$ mặt Sấp.
- $$G$$ là **biến cố chắc chắn**, vì mỗi đồng xu luôn ra đúng $$1$$ mặt nên tổng số mặt luôn bằng $$2$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Rút thẻ số).** Trong hộp có $$12$$ tấm thẻ giống nhau ghi các số tự nhiên từ $$1$$ đến $$12$$. Rút ngẫu nhiên $$1$$ thẻ. Xét biến cố $$H$$: *"Số ghi trên thẻ là số chính phương"*. Hỏi $$H$$ là biến cố gì và có bao nhiêu kết quả thuận lợi cho $$H$$?

**Lời giải.**
Các số chính phương từ $$1$$ đến $$12$$ là $$1 = 1^2$$, $$4 = 2^2$$, $$9 = 3^2$$.
Vì có các số làm $$H$$ xảy ra ($$\{1; 4; 9\}$$) và các số làm $$H$$ không xảy ra (như $$2, 3, 5, \dots$$), nên $$H$$ là **biến cố ngẫu nhiên**, có **$$3$$ kết quả thuận lợi** là $$\{1; 4; 9\}$$.
</div>

## Ứng dụng

Khái niệm biến cố giúp con người phân loại mức độ bất định trong khoa học và đời sống:
- **Dự báo thời tiết và phòng chống thiên tai:** Các nhà khí tượng học mô hình hóa các biến cố ngẫu nhiên như *"Ngày mai có mưa rào"*, *"Tâm bão đổ bộ vào đất liền"* để đưa ra cảnh báo sớm, giúp ngư dân và người dân chủ động ứng phó.
- **An toàn giao thông và kỹ thuật:** Kỹ sư kiểm tra hệ thống phanh xe hay túi khí để đảm bảo biến cố *"Túi khí bung khi xảy ra va chạm mạnh"* tiệm cận mức chắc chắn, còn biến cố *"Hệ thống bị mất kiểm soát"* được giảm thiểu tối đa.
- **Trò chơi và lập trình:** Khi viết game tung xúc xắc, mở rương báu hay xáo trộn bộ bài, lập trình viên cần định nghĩa rõ tập hợp tất cả các kết quả có thể và điều kiện của từng biến cố để trò chơi vận hành công bằng, không bị lỗi "biến cố không thể".

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa rút thẻ chữ cái TOANHOC và phân loại biến cố]({{ site.baseurl }}/public/images/chapter26/ex_15_04_cards_toanhoc.svg)

**Bài 1.** Viết các chữ cái của từ `TOANHOC` lên $$7$$ tấm thẻ giống nhau (`T`, `O`, `A`, `N`, `H`, `O`, `C`) rồi rút ngẫu nhiên $$1$$ thẻ.
a) Biến cố *"Rút được thẻ ghi chữ cái `M`"* thuộc loại nào?
b) Liệt kê các kết quả thuận lợi cho biến cố *"Rút được thẻ ghi nguyên âm"* (biết các nguyên âm tiếng Việt xuất hiện ở đây là `O` và `A`).

<details markdown="1">
<summary>Đáp án</summary>

a) Trong $$7$$ thẻ không có chữ cái `M`, nên đây là **biến cố không thể**.

b) Các tấm thẻ nguyên âm gồm thẻ chữ `A` ($$1$$ thẻ) và thẻ chữ `O` ($$2$$ thẻ). Vậy có $$3$$ kết quả thuận lợi (gồm $$1$$ thẻ `A` và $$2$$ thẻ `O`).

</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Xếp ngẫu nhiên $$3$$ bạn An, Bình, Chi thành một hàng dọc. Hãy cho biết các biến cố sau thuộc loại nào:
a) *"Bạn An đứng ngay trước bạn Bình"*;
b) *"Có $$4$$ bạn đứng trong hàng"*;
c) *"Bạn Chi đứng ở một trong ba vị trí thứ nhất, thứ hai hoặc thứ ba"*.

<details markdown="1">
<summary>Đáp án</summary>

a) **Biến cố ngẫu nhiên** (có cách xếp An đứng ngay trước Bình, ví dụ An – Bình – Chi, nhưng cũng có cách khác như Bình – An – Chi).
b) **Biến cố không thể** (chỉ có $$3$$ bạn xếp hàng).
c) **Biến cố chắc chắn** (hàng chỉ có $$3$$ vị trí nên Chi luôn đứng ở một trong ba vị trí đó).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Một hộp có $$3$$ viên bi đỏ và $$2$$ viên bi xanh. Bạn Lan lấy ngẫu nhiên **cùng lúc $$3$$ viên bi** từ trong hộp. Xét hai biến cố:
- $$P$$: *"Trong $$3$$ viên bi lấy ra có ít nhất $$1$$ viên bi đỏ"*;
- $$Q$$: *"Trong $$3$$ viên bi lấy ra có ít nhất $$1$$ viên bi xanh"*.

Hãy phân loại $$P$$ và $$Q$$, giải thích chặt chẽ câu trả lời của em.

<details markdown="1">
<summary>Đáp án</summary>

- **$$P$$ là biến cố chắc chắn.** Vì trong hộp chỉ có tất cả $$2$$ viên bi xanh. Nếu lấy ra $$3$$ viên bi mà không có viên bi đỏ nào thì cả $$3$$ viên phải là bi xanh — điều này vô lý vì không đủ $$3$$ viên bi xanh. Do đó luôn có ít nhất $$1$$ viên bi đỏ.
- **$$Q$$ là biến cố ngẫu nhiên.** Vì có trường hợp lấy trúng cả $$3$$ viên đều màu đỏ (khi đó $$Q$$ không xảy ra), và cũng có trường hợp lấy được $$2$$ đỏ $$1$$ xanh hoặc $$1$$ đỏ $$2$$ xanh (khi đó $$Q$$ xảy ra).

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** Bạn Nam nói: *"Khi tung một đồng xu cân đối $$100$$ lần liên tiếp, biến cố 'cả $$100$$ lần đều ra mặt Sấp' là biến cố không thể, vì ngoài đời chẳng bao giờ gặp chuyện đó!"*. Em có đồng ý với bạn Nam không? Giải thích sự khác nhau giữa "không bao giờ xảy ra về mặt toán học" và "rất hiếm xảy ra trong thực tế".

<details markdown="1">
<summary>Đáp án</summary>

**Không đồng ý.** Về mặt toán học, kết quả gồm $$100$$ lần đều ra Sấp hoàn toàn nằm trong tập hợp các kết quả có thể của phép thử tung đồng xu $$100$$ lần, nên biến cố đó vẫn có $$1$$ kết quả thuận lợi. Vì vậy nó là **biến cố ngẫu nhiên** (dù xác suất cực kỳ nhỏ), không phải biến cố không thể. Một biến cố chỉ là *không thể* khi không tồn tại bất kỳ kết quả hợp lệ nào làm nó xảy ra (ví dụ: tung $$100$$ lần nhưng có tới $$101$$ mặt Sấp).

</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Trong một trò chơi, người chơi quay một vòng quay chia làm $$8$$ ô bằng nhau đánh số từ $$1$$ đến $$8$$. Hãy tự nghĩ ra và viết:
- $$1$$ biến cố chắc chắn;
- $$1$$ biến cố không thể;
- $$2$$ biến cố ngẫu nhiên khác nhau sao cho một biến cố có đúng $$2$$ kết quả thuận lợi và một biến cố có đúng $$4$$ kết quả thuận lợi.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Trong hộp kín có $$4$$ quả bóng màu xanh giống hệt nhau. Lấy ngẫu nhiên $$1$$ quả bóng. Xác định loại biến cố:
a) *"Lấy được quả bóng màu đỏ"*;
b) *"Lấy được quả bóng màu xanh"*.

<details markdown="1">
<summary>Đáp án</summary>

a) Biến cố **không thể** (trong hộp không có bóng đỏ).
b) Biến cố **chắc chắn** (mọi quả bóng đều màu xanh).

</details>

**Bài tập 2 (Thông hiểu).** Viết các số tự nhiên từ $$1$$ đến $$10$$ lên $$10$$ tấm thẻ giống nhau rồi rút ngẫu nhiên $$1$$ thẻ. Xét biến cố $$E$$: *"Số ghi trên thẻ là bội của $$3$$"*. Biến cố $$E$$ thuộc loại nào và có những kết quả nào thuận lợi cho $$E$$?

<details markdown="1">
<summary>Đáp án</summary>

$$E$$ là **biến cố ngẫu nhiên**. Các kết quả thuận lợi cho $$E$$ là rút được thẻ ghi số $$3, 6$$ hoặc $$9$$.

</details>

**Bài tập 3 (Vận dụng).** Gieo đồng thời $$2$$ con xúc xắc cân đối và tính tổng số chấm trên hai mặt xuất hiện. Cho ví dụ về một biến cố chắc chắn, một biến cố không thể và một biến cố ngẫu nhiên liên quan đến tổng số chấm đó.

<details markdown="1">
<summary>Đáp án</summary>

Tổng số chấm của $$2$$ con xúc xắc luôn nằm từ $$2$$ ($$1+1$$) đến $$12$$ ($$6+6$$).
- Biến cố chắc chắn: *"Tổng số chấm lớn hơn hoặc bằng $$2$$"* (hoặc $$\le 12$$).
- Biến cố không thể: *"Tổng số chấm bằng $$1$$"* (hoặc bằng $$13$$).
- Biến cố ngẫu nhiên: *"Tổng số chấm bằng $$7$$"*.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Biến cố chắc chắn:** luôn xảy ra với mọi kết quả có thể của phép thử.
- **Biến cố không thể:** không bao giờ xảy ra (không có kết quả thuận lợi nào).
- **Biến cố ngẫu nhiên:** tùy thuộc vào kết quả phép thử (có kết quả thuận lợi làm nó xảy ra, và cũng có kết quả làm nó không xảy ra).
- Đừng nhầm lẫn một sự kiện "rất hiếm xảy ra" thành biến cố không thể.
</div>
