---
layout: post
title: "Tam giác đều, hình vuông và lục giác đều"
chapter: '15'
order: 1
lang: vi
categories:
- chapter15
lesson_type: required
excerpt: "Đặc điểm cạnh, góc, đường chéo của tam giác đều, hình vuông, lục giác đều và cách dựng bằng thước, compa."
---

Từ tổ ong mật đến viên gạch lát vỉa hè hay biển báo giao thông, những hình có các cạnh bằng nhau và các góc bằng nhau luôn xuất hiện nhiều nhất vì chúng cân đối và xếp khít vào nhau rất gọn gàng.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận dạng và nêu được đặc điểm về cạnh, góc (và đường chéo) của tam giác đều, hình vuông, lục giác đều;
- vẽ chính xác tam giác đều, hình vuông và lục giác đều bằng thước thẳng, ê ke và compa;
- giải thích được cách ghép $$6$$ tam giác đều bằng nhau tạo thành một lục giác đều và vận dụng vào tính toán, đo đạc thực tế.

</div>

## Bài toán mở đầu

Hàng triệu năm qua, những chú ong mật luôn xây tổ từ hàng nghìn ô nhỏ hình **lục giác đều** xếp sát nhau, thay vì hình tròn, hình tam giác đều hay hình ngũ giác đều. Nếu dùng các ô hình tròn, giữa các ô sẽ luôn còn lại những khe hở lãng phí không gian. Trong khi đó, với cùng một diện tích chứa mật, hình lục giác đều có tổng chiều dài các vách ngăn nhỏ nhất, giúp đàn ong tiết kiệm được tối đa lượng sáp ong quý giá.

Không chỉ trong tự nhiên, con người cũng dùng tam giác đều làm biển báo giao thông, dùng hình vuông làm gạch lát nền và bàn cờ, và dùng lục giác đều để chế tạo đầu ốc vít vừa khít cờ-lê.

**Câu hỏi:** Điều gì làm cho tam giác đều, hình vuông và lục giác đều trở nên đặc biệt cân đối như vậy, làm sao vẽ chúng thật chính xác bằng thước, ê ke, compa, và mối liên hệ ẩn giấu giữa $$6$$ tam giác đều với một lục giác đều là gì?

## Trực giác và Khám phá

Để hiểu vì sao ba hình này đặc biệt, hãy tưởng tượng em đặt một điểm $$O$$ ở giữa trang giấy rồi xoay một vòng trọn vẹn quanh $$O$$ — một vòng tròn đầy là $$360^\circ$$.

- Nếu em xếp $$6$$ chiếc bánh hình **tam giác đều** chung đỉnh tại $$O$$, vì mỗi góc của tam giác đều bằng $$60^\circ$$, ta có:
  $$6 \cdot 60^\circ = 360^\circ.$$
  Sáu tam giác đều ghép sát nhau không hề hở một khe nhỏ nào, và đường viền bên ngoài của chúng tự động tạo thành một **lục giác đều**! Hai góc kề nhau của hai tam giác ghép lại cho ta mỗi góc ở đỉnh của lục giác đều bằng $$60^\circ + 60^\circ = 120^\circ$$.
- Nếu em xếp $$4$$ viên gạch **hình vuông** chung một góc, vì mỗi góc vuông bằng $$90^\circ$$, ta có:
  $$4 \cdot 90^\circ = 360^\circ.$$
  Bốn viên gạch khép kín hoàn toàn mặt phẳng quanh điểm chung — đó là lý do sàn nhà và vở ô li luôn dùng lưới hình vuông.
- Tương tự, tại mỗi đỉnh chung của tổ ong, $$3$$ ô **lục giác đều** gặp nhau với tổng góc:
  $$3 \cdot 120^\circ = 360^\circ.$$

Cũng nhờ cấu trúc $$6$$ tam giác đều quanh tâm $$O$$, em có thể chia một đường tròn thành $$6$$ phần bằng nhau chỉ bằng một độ mở compa duy nhất bằng đúng bán kính $$R$$: khi khoảng cách từ điểm $$A$$ đến $$B$$ trên đường tròn cũng bằng $$R$$, tam giác $$OAB$$ có $$OA = OB = AB = R$$ nên tự động là tam giác đều có góc ở tâm $$\widehat{AOB} = 60^\circ$$.

### Video ngắn: Ba hình đều và vòng tròn 360°

Video minh họa trực quan (54 giây) cách dựng tam giác đều bằng thước và compa, ghép $$6$$ tam giác đều quanh tâm $$O$$ tạo lục giác đều có $$3$$ đường chéo chính bằng $$2a$$, dựng hai đường chéo vuông góc của hình vuông và lát kín mặt phẳng $$360^\circ$$.

<div style="max-width: 360px; margin: 1.25rem auto;">
  <video controls playsinline preload="metadata" style="width: 100%; border-radius: 12px; box-shadow: 0 8px 24px rgba(0,0,0,0.25);">
    <source src="{{ '/public/videos/reels/mj-0401-regular-polygons.mp4' | relative_url }}" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ '/public/videos/reels/mj-0401-regular-polygons.vtt' | relative_url }}">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tam giác đều).** **Tam giác đều** $$ABC$$ là tam giác có:
- ba cạnh bằng nhau: $$AB = BC = CA$$;
- ba góc bằng nhau và cùng bằng $$60^\circ$$: $$\widehat{A} = \widehat{B} = \widehat{C} = 60^\circ$$.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter15/04_01_da_giac_deu.svg' | relative_url }}" alt="Tam giác đều, hình vuông và lục giác đều" style="max-width:510px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

**Cách vẽ tam giác đều cạnh $$a$$ bằng thước thẳng và compa:**
1. Dùng thước thẳng vẽ đoạn thẳng $$AB = a$$.
2. Mở compa có độ mở bằng $$a$$, vẽ một phần đường tròn tâm $$A$$ và một phần đường tròn tâm $$B$$ sao cho chúng cắt nhau tại điểm $$C$$.
3. Dùng thước thẳng nối $$C$$ với $$A$$ và $$C$$ với $$B$$, ta được tam giác đều $$ABC$$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Hình vuông).** **Hình vuông** $$ABCD$$ là hình có:
- bốn cạnh bằng nhau: $$AB = BC = CD = DA$$;
- bốn góc bằng nhau và đều là góc vuông ($$90^\circ$$);
- hai đường chéo $$AC$$ và $$BD$$ bằng nhau, vuông góc với nhau và cắt nhau tại trung điểm của mỗi đường.
</div>

**Cách vẽ hình vuông cạnh $$a$$ bằng thước thẳng và ê ke:**
1. Vẽ đoạn thẳng $$AB = a$$.
2. Dùng ê ke vẽ hai đường thẳng vuông góc với $$AB$$ tại $$A$$ và tại $$B$$ (về cùng một phía của $$AB$$).
3. Trên đường thẳng qua $$A$$ lấy điểm $$D$$ sao cho $$AD = a$$; trên đường thẳng qua $$B$$ lấy điểm $$C$$ sao cho $$BC = a$$.
4. Nối $$C$$ với $$D$$, ta được hình vuông $$ABCD$$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Lục giác đều).** **Lục giác đều** $$ABCDEF$$ được ghép từ $$6$$ tam giác đều bằng nhau chung một đỉnh $$O$$, nên có:
- sáu cạnh bằng nhau: $$AB = BC = CD = DE = EF = FA$$;
- sáu góc ở đỉnh bằng nhau và cùng bằng $$120^\circ$$: $$\widehat{A} = \widehat{B} = \widehat{C} = \widehat{D} = \widehat{E} = \widehat{F} = 120^\circ$$;
- ba đường chéo chính $$AD, BE, CF$$ bằng nhau, cắt nhau tại tâm $$O$$ và có độ dài gấp đôi độ dài cạnh ($$AD = BE = CF = 2AB$$).
</div>

**Cách vẽ lục giác đều cạnh $$a$$ bằng thước thẳng và compa:**
1. Mở compa có độ mở bằng $$a$$, vẽ đường tròn tâm $$O$$ bán kính $$a$$.
2. Lấy một điểm $$A$$ bất kì trên đường tròn. Giữ nguyên độ mở compa bằng $$a$$, đặt mũi nhọn tại $$A$$ vạch cung cắt đường tròn tại $$B$$; tiếp tục từ $$B$$ vạch được $$C$$, rồi lần lượt $$D, E, F$$.
3. Nối các điểm liên tiếp $$A, B, C, D, E, F$$, ta thu được lục giác đều $$ABCDEF$$.

<div class="textbook-statement" markdown="1">
**Bảng tổng hợp đặc điểm ba hình cơ bản.**

| Hình | Số cạnh | Số góc | Số đo mỗi góc | Đường chéo |
|---|---|---|---|---|
| **Tam giác đều** | $$3$$ | $$3$$ | $$60^\circ$$ | Không có đường chéo |
| **Hình vuông** | $$4$$ | $$4$$ | $$90^\circ$$ | $$2$$ đường chéo bằng nhau, vuông góc, cắt nhau tại trung điểm |
| **Lục giác đều** | $$6$$ | $$6$$ | $$120^\circ$$ | $$3$$ đường chéo chính bằng nhau, cắt nhau tại tâm, dài gấp đôi cạnh |

</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Nhầm đường chéo chính và đường chéo phụ của lục giác đều:** Lục giác đều $$ABCDEF$$ có các đoạn nối hai đỉnh không kề nhau như $$AC, BD$$, nhưng chỉ ba đoạn đi qua tâm $$O$$ là $$AD, BE, CF$$ mới là **đường chéo chính** có độ dài $$2a$$. Độ dài $$AC$$ nhỏ hơn $$2a$$.
- **Vẽ thiếu điều kiện cho hình vuông:** Khi vẽ hình có $$4$$ cạnh bằng nhau mà quên kiểm tra góc vuông bằng ê ke, hình dễ bị nghiêng thành hình thoi. Ngược lại, có $$4$$ góc vuông mà không đo $$4$$ cạnh bằng nhau thì chỉ thu được hình chữ nhật.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Một lục giác đều $$ABCDEF$$ có cạnh $$AB = 5\text{ cm}$$. Tính độ dài đường chéo chính $$AD$$ và tổng độ dài $$6$$ cạnh.

**Lời giải.**
- Vì độ dài đường chéo chính gấp đôi độ dài cạnh nên:
  $$AD = 2 \cdot AB = 2 \cdot 5 = 10\text{ cm}.$$
- Tổng độ dài $$6$$ cạnh (chu vi lục giác đều) là:
  $$6 \cdot 5 = 30\text{ cm}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Một loại biển báo giao thông cảnh báo nguy hiểm có dạng hình tam giác đều với độ dài mỗi cạnh là $$70\text{ cm}$$. Người ta gắn dây đèn phản quang dọc theo viền ngoài của $$3$$ chiếc biển báo như vậy. Hỏi cần tối thiểu bao nhiêu mét dây đèn phản quang?

**Lời giải.**
- Chu vi của một biển báo tam giác đều là:
  $$3 \cdot 70 = 210\text{ cm}.$$
- Tổng độ dài dây đèn cho $$3$$ biển báo là:
  $$3 \cdot 210 = 630\text{ cm} = 6{,}3\text{ m}.$$
Vậy cần tối thiểu $$6{,}3\text{ m}$$ dây đèn phản quang.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Cho hình vuông $$ABCD$$ có hai đường chéo $$AC$$ và $$BD$$ cắt nhau tại $$O$$. Biết đoạn thẳng $$OA = 4{,}5\text{ cm}$$. Hãy tính độ dài hai đường chéo $$AC, BD$$ và cho biết số đo góc $$\widehat{AOB}$$.

**Lời giải.**
- Trong hình vuông, hai đường chéo cắt nhau tại trung điểm mỗi đường, nên $$O$$ là trung điểm của $$AC$$:
  $$AC = 2 \cdot OA = 2 \cdot 4{,}5 = 9\text{ cm}.$$
- Vì hai đường chéo hình vuông bằng nhau nên:
  $$BD = AC = 9\text{ cm}.$$
- Vì hai đường chéo hình vuông vuông góc với nhau nên $$\widehat{AOB} = 90^\circ$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4.** Bạn An cắt $$6$$ tấm bìa hình tam giác đều giống hệt nhau, biết chu vi của mỗi tam giác đều là $$24\text{ cm}$$. Sau đó bạn ghép $$6$$ tam giác này chung một đỉnh $$O$$ để tạo thành một lục giác đều lớn. Tính:
1. Độ dài cạnh của mỗi tam giác đều;
2. Chu vi của lục giác đều vừa ghép được;
3. Tổng độ dài của $$3$$ đường chéo chính trong lục giác đều đó.

**Lời giải.**
1. Độ dài cạnh của mỗi tam giác đều là: $$24 : 3 = 8\text{ cm}$$.
2. Lục giác đều lớn có $$6$$ cạnh ngoài, mỗi cạnh chính là cạnh của tam giác đều ($$8\text{ cm}$$), nên chu vi lục giác đều là:
   $$6 \cdot 8 = 48\text{ cm}.$$
3. Mỗi đường chéo chính gồm hai cạnh tam giác đều nối thẳng hàng qua tâm $$O$$, nên dài $$2 \cdot 8 = 16\text{ cm}$$. Tổng độ dài $$3$$ đường chéo chính là:
   $$3 \cdot 16 = 48\text{ cm}.$$
</div>

## Ứng dụng

Ba hình đều cơ bản đóng vai trò trung tâm trong tự nhiên, xây dựng và thiết kế kỹ thuật:

- **Kiến trúc và lát gạch:** Gạch lát vỉa hè dạng lục giác đều (gạch con sâu, gạch lục giác) và gạch vuông lát sàn tận dụng tính chất tổng các góc quanh một điểm bằng $$360^\circ$$ để lát kín bề mặt mà không để lại khoảng trống.
- **Cơ khí và kết cấu:** Giàn khung thép của cầu hoặc mái vòm thường chia thành các ô **tam giác đều** vì tam giác là hình duy nhất không bị biến dạng khi chịu lực ép ở các đỉnh. Trong khi đó, đầu bu-lông và đai ốc thường làm dạng **lục giác đều** để cờ-lê kẹp chặt được ở nhiều góc xoay ($$60^\circ$$ mỗi nấc).
- **Nghệ thuật và thủ công:** Các hoa văn trang trí, khối cầu bóng đá (kết hợp ngũ giác đều và lục giác đều), hay nghệ thuật gấp giấy Origami đều bắt nguồn từ việc dựng chính xác các góc $$60^\circ, 90^\circ, 120^\circ$$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Một khung tranh hình vuông có tổng độ dài bốn cạnh là $$144\text{ cm}$$. Tính độ dài một cạnh của khung tranh.
   <details markdown="1">
   <summary>Đáp án</summary>

   Độ dài một cạnh của khung tranh hình vuông là: $$144 : 4 = 36\text{ cm}$$.

   </details>

2. Một mặt bàn hình lục giác đều có độ dài đường chéo chính là $$120\text{ cm}$$. Tính độ dài mỗi cạnh và chu vi của mặt bàn đó.
   <details markdown="1">
   <summary>Đáp án</summary>

   Độ dài mỗi cạnh: $$120 : 2 = 60\text{ cm}$$.
   Chu vi mặt bàn: $$6 \cdot 60 = 360\text{ cm}$$ (hay $$3{,}6\text{ m}$$).

   </details>

![Minh họa Bậc 1: Khung tranh hình vuông và mặt bàn lục giác đều]({{ site.baseurl }}/public/images/chapter15/ex_04_01_b1_square_hex.svg)

### Bậc 2: Hiểu khái niệm

1. Bạn Minh vẽ một hình có bốn cạnh đều dài $$5\text{ cm}$$, nhưng khi đo bằng thước đo góc thì thấy có một góc bằng $$70^\circ$$. Hình Minh vẽ có phải là hình vuông không? Vì sao?
   <details markdown="1">
   <summary>Đáp án</summary>

   Không phải hình vuông. Hình vuông bắt buộc phải có cả bốn góc đều bằng $$90^\circ$$ (góc vuông). Hình có $$4$$ cạnh bằng nhau nhưng góc khác $$90^\circ$$ là hình thoi.

   </details>

2. Trong một lục giác đều $$ABCDEF$$ tâm $$O$$, hãy chỉ ra ít nhất $$3$$ tam giác đều khác nhau tạo thành hình và nêu số đo góc $$\widehat{AOB}$$ và góc $$\widehat{ABC}$$.
   <details markdown="1">
   <summary>Đáp án</summary>

   Ba trong số sáu tam giác đều là $$\triangle OAB$$, $$\triangle OBC$$, $$\triangle OCD$$ (ngoài ra còn $$\triangle ODE, \triangle OEF, \triangle OFA$$).
   Ta có $$\widehat{AOB} = 60^\circ$$ (góc của tam giác đều) và $$\widehat{ABC} = 120^\circ$$ (góc ở đỉnh của lục giác đều).

   </details>

![Minh họa Bậc 2: Phân biệt hình thoi góc 70° với hình vuông và cấu trúc lục giác đều]({{ site.baseurl }}/public/images/chapter15/ex_04_01_b2_rhombus_vs_hex.svg)

### Bậc 3: Phân tích và Chứng minh

1. Cho lục giác đều $$ABCDEF$$ tâm $$O$$. Giải thích vì sao ba điểm $$A, O, D$$ thẳng hàng và tính tỉ số giữa chu vi của lục giác đều $$ABCDEF$$ với độ dài đường chéo chính $$AD$$.
   <details markdown="1">
   <summary>Đáp án</summary>

   Quanh tâm $$O$$ có $$6$$ tam giác đều bằng nhau nên mỗi góc ở tâm bằng $$60^\circ$$.
   Tổng ba góc kề nhau $$\widehat{AOB} + \widehat{BOC} + \widehat{COD} = 60^\circ + 60^\circ + 60^\circ = 180^\circ$$ (góc bẹt), nên ba điểm $$A, O, D$$ thẳng hàng.
   Chu vi lục giác đều là $$6a$$, còn $$AD = 2a$$, nên tỉ số giữa chu vi và đường chéo chính là $$\dfrac{6a}{2a} = 3$$.

   </details>

2. Chỉ dùng một chiếc thước thẳng có vạch chia và một chiếc compa (không dùng ê ke), em có thể tạo ra một góc đúng bằng $$60^\circ$$ và một góc đúng bằng $$120^\circ$$ như thế nào?
   <details markdown="1">
   <summary>Đáp án</summary>

   Vẽ một tam giác đều $$ABC$$ cạnh bất kì bằng thước thẳng và compa. Khi đó góc $$\widehat{ABC} = 60^\circ$$. Kéo dài tia $$CB$$ về phía ngược lại thành tia $$Bx$$ sao cho $$C, B, x$$ thẳng hàng, khi đó góc kề bù $$\widehat{ABx} = 180^\circ - 60^\circ = 120^\circ$$.

   </details>

![Minh họa Bậc 3: Ba góc 60° tạo đường thẳng A, O, D và dựng góc 60°–120° bằng compa]({{ site.baseurl }}/public/images/chapter15/ex_04_01_b3_compass_60_120.svg)

### Bậc 4: So sánh và Tư duy phản biện

1. Nếu dùng một sợi dây thép dài đúng $$120\text{ cm}$$ để uốn kín thành một trong ba hình: tam giác đều, hình vuông, hoặc lục giác đều. Hãy tính độ dài một cạnh trong mỗi trường hợp và nhận xét mối quan hệ giữa số cạnh và độ dài mỗi cạnh.
   <details markdown="1">
   <summary>Đáp án</summary>

   - Tam giác đều: $$120 : 3 = 40\text{ cm}$$.
   - Hình vuông: $$120 : 4 = 30\text{ cm}$$.
   - Lục giác đều: $$120 : 6 = 20\text{ cm}$$.
   Khi chu vi giữ nguyên, hình có càng nhiều cạnh thì độ dài mỗi cạnh càng ngắn lại.

   </details>

2. Một bạn khẳng định: *"Mọi hình chữ nhật đều có bốn góc vuông, nên hình chữ nhật cũng là hình vuông"*. Nhận xét đó đúng hay sai? Ngược lại, *"Mọi hình vuông đều là hình chữ nhật"* có đúng không?
   <details markdown="1">
   <summary>Đáp án</summary>

   - Khẳng định đầu **sai**, vì hình chữ nhật chỉ yêu cầu các cạnh đối bằng nhau, không bắt buộc $$4$$ cạnh bằng nhau.
   - Khẳng định sau **đúng**, vì hình vuông có $$4$$ góc vuông và hai cặp cạnh đối bằng nhau nên thỏa mãn mọi tính chất của hình chữ nhật.

   </details>

![Minh họa Bậc 4: Sợi dây 120 cm uốn thành tam giác đều, hình vuông và lục giác đều]({{ site.baseurl }}/public/images/chapter15/ex_04_01_b4_wire_120cm.svg)

### Bậc 5: Khám phá mở rộng

1. Vì sao ta có thể lát kín sàn nhà bằng các viên gạch tam giác đều, hình vuông hoặc lục giác đều cùng cỡ, nhưng lại không thể lát kín mặt phẳng chỉ bằng các viên gạch hình **ngũ giác đều** ($$5$$ cạnh bằng nhau, mỗi góc bằng $$108^\circ$$)?
2. Nếu ghép hai lục giác đều cạnh $$a$$ dính sát vào nhau theo một cạnh chung, hình mới tạo thành có bao nhiêu cạnh bên ngoài và chu vi bằng bao nhiêu? Nếu ghép thành một hàng gồm $$n$$ lục giác đều nối tiếp nhau thì chu vi bằng bao nhiêu?

![Minh họa Bậc 5: Ngũ giác đều không lát kín mặt phẳng (hở 36°) và chuỗi n lục giác đều]({{ site.baseurl }}/public/images/chapter15/ex_04_01_b5_tiling_and_chain.svg)

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Điền số thích hợp: Tam giác đều có góc bằng $$\ldots^\circ$$; hình vuông có góc bằng $$\ldots^\circ$$; lục giác đều có góc bằng $$\ldots^\circ$$.

<details markdown="1">
<summary>Đáp án</summary>

Tam giác đều: $$60^\circ$$; hình vuông: $$90^\circ$$; lục giác đều: $$120^\circ$$.

</details>

**Bài tập 2 (Thông hiểu).** Một khung thép hình lục giác đều được ghép từ $$6$$ tam giác đều cạnh $$4\text{ cm}$$. Tính tổng độ dài tất cả các thanh thép dùng để làm $$6$$ cạnh ngoài và $$3$$ đường chéo chính.

<details markdown="1">
<summary>Đáp án</summary>

Có $$6$$ cạnh ngoài, mỗi cạnh $$4\text{ cm}$$, và $$3$$ đường chéo chính, mỗi đường dài $$2 \cdot 4 = 8\text{ cm}$$ (tức $$6$$ bán kính $$4\text{ cm}$$).
Tổng độ dài: $$6 \cdot 4 + 3 \cdot 8 = 24 + 24 = 48\text{ cm}$$.

</details>

**Bài tập 3 (Vận dụng).** Dùng compa và thước thẳng vẽ một lục giác đều nội tiếp đường tròn bán kính $$R = 3\text{ cm}$$. Giải thích vì sao độ mở compa đặt bằng $$3\text{ cm}$$ lại chia đường tròn thành đúng $$6$$ cung bằng nhau.

<details markdown="1">
<summary>Đáp án</summary>

Vẽ đường tròn tâm $$O$$ bán kính $$3\text{ cm}$$. Chọn điểm $$A$$ bất kì trên đường tròn, giữ nguyên độ mở compa $$3\text{ cm}$$ đánh dấu liên tiếp các điểm $$B, C, D, E, F$$ trên đường tròn.
Vì $$OA = OB = AB = 3\text{ cm}$$ nên $$\triangle OAB$$ là tam giác đều, suy ra $$\widehat{AOB} = 60^\circ$$. Sáu góc $$60^\circ$$ quanh tâm $$O$$ vừa khít $$360^\circ$$, tạo nên lục giác đều $$ABCDEF$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tam giác đều:** $$3$$ cạnh bằng nhau, $$3$$ góc bằng $$60^\circ$$; dựng dễ dàng bằng thước thẳng và compa.
- **Hình vuông:** $$4$$ cạnh bằng nhau, $$4$$ góc vuông $$90^\circ$$, hai đường chéo bằng nhau, vuông góc với nhau và cắt nhau tại trung điểm mỗi đường.
- **Lục giác đều:** ghép từ $$6$$ tam giác đều chung đỉnh $$O$$; $$6$$ cạnh bằng nhau, $$6$$ góc bằng $$120^\circ$$, $$3$$ đường chéo chính bằng nhau và dài gấp đôi cạnh ($$AD = 2AB$$).
</div>
