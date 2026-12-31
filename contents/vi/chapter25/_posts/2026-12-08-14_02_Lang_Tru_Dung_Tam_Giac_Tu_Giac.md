---
layout: post
title: "Hình lăng trụ đứng tam giác và tứ giác"
chapter: '25'
order: 2
lang: vi
categories:
- chapter25
lesson_type: required
excerpt: "Nhận biết hình lăng trụ đứng tam giác và tứ giác, công thức chung cho diện tích xung quanh và thể tích."
---

Thanh sô-cô-la hình lăng kính, chiếc lều chữ A hay cái nêm chặn cửa không có đáy là hình chữ nhật mà là hình tam giác hoặc hình thang. Tuy vậy, các mặt bên của chúng vẫn là những **hình chữ nhật đứng thẳng**, và công thức tính diện tích xung quanh lẫn thể tích vẫn giữ nguyên một quy luật duy nhất! Trong bài học này, chúng ta sẽ khám phá quy luật tổng quát đó và thấy rằng hình hộp chữ nhật ở bài trước thực ra chỉ là một trường hợp riêng của hình lăng trụ đứng.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết hai mặt đáy song song bằng nhau và các mặt bên hình chữ nhật của hình lăng trụ đứng tam giác và hình lăng trụ đứng tứ giác;
- đếm đúng số mặt, số cạnh, số đỉnh và xác định đúng chiều cao $$h$$ của hình lăng trụ đứng (kể cả khi đặt nằm ngang);
- áp dụng công thức tổng quát $$S_{\text{xq}} = C_{\text{đáy}} \cdot h$$, $$S_{\text{tp}} = S_{\text{xq}} + 2S_{\text{đáy}}$$ và $$V = S_{\text{đáy}} \cdot h$$ vào bài toán thực tế về đóng hộp, lều trại, mương thủy lợi hoặc khối bê tông.

</div>

## Bài toán mở đầu

Một xưởng thiết kế bao bì muốn sản xuất hai mẫu hộp quà mới: một mẫu có đáy là tam giác đều để đựng thanh sô-cô-la, mẫu kia có đáy là hình thang cân để đựng bánh quy. Cả hai mẫu đều có các mặt bên dựng vuông góc với đáy và cao $$20\text{ cm}$$. Người thợ mới vào nghề băn khoăn: *"Với hình hộp chữ nhật ta đã có công thức riêng; vậy sang đáy tam giác rồi đáy hình thang, liệu có phải học thêm hai bộ công thức hoàn toàn khác nhau không?"*

**Câu hỏi:** Vì sao chỉ cần biết **chu vi đáy**, **diện tích đáy** và **chiều cao** là ta có thể tính được diện tích xung quanh và thể tích của *mọi* hình lăng trụ đứng, bất kể đáy là tam giác, hình thang hay tứ giác bất kỳ?

## Trực giác và Khám phá

Để trả lời câu hỏi trên, ta không cần học thuộc máy móc — chỉ cần dùng lại đúng hai ý tưởng trực quan từ bài trước.

### Trải phẳng các mặt bên thành một hình chữ nhật lớn

Hãy tưởng tượng một hình lăng trụ đứng tam giác (có $$3$$ mặt bên hình chữ nhật) hoặc hình lăng trụ đứng tứ giác (có $$4$$ mặt bên hình chữ nhật). Nếu ta cắt dọc theo một cạnh bên rồi **trải phẳng** tất cả các mặt bên ra mặt bàn, chúng sẽ nối tiếp nhau khít khao thành **một hình chữ nhật duy nhất**:
- Chiều dài của hình chữ nhật lớn này bằng tổng độ dài các cạnh của mặt đáy — tức là **chu vi đáy** $$C_{\text{đáy}}$$.
- Chiều rộng của nó bằng độ dài cạnh bên — tức là **chiều cao** $$h$$ của hình lăng trụ.

Bởi vậy, dù đáy là tam giác, hình thang, hình thoi hay tứ giác bất kỳ, diện tích xung quanh luôn tuân theo một quy luật duy nhất:

$$S_{\text{xq}} = C_{\text{đáy}} \cdot h.$$

### Hình dung thể tích như một xấp giấy đồng dạng

Còn thể tích $$V$$ thì sao? Hãy tưởng tượng hình lăng trụ đứng được tạo thành bằng cách xếp chồng thật nhiều tờ bìa mỏng có cùng hình dạng và kích thước với mặt đáy. Mỗi lớp mỏng có diện tích $$S_{\text{đáy}}$$. Khi xếp chồng lên đến độ cao $$h$$, toàn bộ khối không gian chiếm chỗ chính bằng diện tích một mặt đáy nhân với chiều cao:

$$V = S_{\text{đáy}} \cdot h.$$

### Cẩn thận với tư thế "nằm ngang"

Trong thực tế, chiếc lều chữ A hay con đê chắn lũ thường đặt **nằm ngang** trên mặt đất. Khi đó, mặt tiếp xúc với mặt đất là một *mặt bên* hình chữ nhật, chứ không phải mặt đáy! Hai **mặt đáy** luôn là hai đa giác song song và bằng nhau ở hai đầu (ví dụ hai cửa tam giác ở đầu và cuối lều), còn **chiều cao $$h$$** của lăng trụ chính là khoảng cách nối hai mặt đáy đó (tức là chiều dài của chiếc lều hay con đê).

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">

**Định nghĩa 1 (Hình lăng trụ đứng tam giác và hình lăng trụ đứng tứ giác).**
- **Hình lăng trụ đứng tam giác** có:
  - $$2$$ mặt đáy là hai tam giác bằng nhau và nằm trên hai mặt phẳng song song;
  - $$3$$ mặt bên là các hình chữ nhật;
  - các cạnh bên song song, bằng nhau và vuông góc với hai mặt đáy (độ dài cạnh bên chính là **chiều cao $$h$$**).
  - Tổng cộng có **$$5$$ mặt, $$9$$ cạnh và $$6$$ đỉnh**.
- **Hình lăng trụ đứng tứ giác** có:
  - $$2$$ mặt đáy là hai tứ giác bằng nhau và song song;
  - $$4$$ mặt bên là các hình chữ nhật; các cạnh bên song song, bằng nhau và vuông góc với đáy.
  - Tổng cộng có **$$6$$ mặt, $$12$$ cạnh và $$8$$ đỉnh**. (Hình hộp chữ nhật và hình lập phương chính là những trường hợp đặc biệt của hình lăng trụ đứng tứ giác!)

</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter25/14_02_lang_tru_dung_tam_giac.svg' | relative_url }}" alt="Hình lăng trụ đứng tam giác ABC.A'B'C'" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">

**Quy tắc 1 (Công thức chung cho mọi hình lăng trụ đứng).** Gọi $$C_{\text{đáy}}$$ là chu vi đáy, $$S_{\text{đáy}}$$ là diện tích một mặt đáy và $$h$$ là chiều cao của hình lăng trụ đứng (cùng đơn vị đo):
- **Diện tích xung quanh:** $$S_{\text{xq}} = C_{\text{đáy}} \cdot h$$.
- **Diện tích toàn phần:** $$S_{\text{tp}} = S_{\text{xq}} + 2S_{\text{đáy}}$$.
- **Thể tích:** $$V = S_{\text{đáy}} \cdot h$$.

</div>

<div class="content-box insight-box textbook-block" markdown="1">

**Nhắc lại công thức tính diện tích đáy hay gặp.**
- **Tam giác** cạnh $$a$$, đường cao tương ứng $$h_a$$: $$\quad S = \dfrac{1}{2} \cdot a \cdot h_a$$.
- **Tam giác vuông** hai cạnh góc vuông $$a, b$$: $$\quad S = \dfrac{1}{2} \cdot a \cdot b$$.
- **Hình thang** hai đáy $$a, b$$, chiều cao $$h_{\text{thang}}$$: $$\quad S = \dfrac{(a + b) \cdot h_{\text{thang}}}{2}$$.
- **Hình thoi** hai đường chéo $$d_1, d_2$$: $$\quad S = \dfrac{1}{2} \cdot d_1 \cdot d_2$$.

</div>

<div class="content-box warning-box textbook-block" markdown="1">

**Lưu ý các lỗi sai thường gặp.**
1. **Nhầm lẫn giữa "hai loại chiều cao":** Trong bài toán lăng trụ đứng đáy tam giác hoặc hình thang, luôn có *chiều cao của mặt đáy* (dùng để tính $$S_{\text{đáy}}$$) và *chiều cao của hình lăng trụ* (độ dài cạnh bên $$h$$, dùng để nhân ra $$S_{\text{xq}}$$ và $$V$$). Hãy đặt tên rõ ràng (ví dụ $$h_{\text{đáy}}$$ và $$h$$) để không thay nhầm số.
2. **Xác định sai mặt đáy khi lăng trụ nằm ngang:** Hai mặt đáy phải là **hai mặt song song và bằng nhau** (tam giác hoặc hình thang ở hai đầu), tuyệt đối không lấy mặt chữ nhật nằm dưới đất làm đáy.
3. **Quên nhân $$2$$ khi tính diện tích toàn phần:** Lăng trụ đứng có $$2$$ mặt đáy bằng nhau nên $$S_{\text{tp}} = S_{\text{xq}} + 2S_{\text{đáy}}$$ (trừ trường hợp đề bài nói rõ hình không nắp hoặc không lợp nền).

</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">

**Ví dụ 1 (Hộp kẹo lăng trụ đứng tam giác).** Một hộp kẹo hình lăng trụ đứng tam giác có đáy là tam giác vuông với hai cạnh góc vuông $$3\text{ cm}, 4\text{ cm}$$, cạnh huyền $$5\text{ cm}$$, và chiều cao hộp là $$10\text{ cm}$$. Tính diện tích xung quanh, diện tích toàn phần và thể tích hộp kẹo.

**Lời giải.**
- Chu vi đáy tam giác:

$$C_{\text{đáy}} = 3 + 4 + 5 = 12\text{ cm}.$$

- Diện tích xung quanh hộp kẹo:

$$S_{\text{xq}} = C_{\text{đáy}} \cdot h = 12 \cdot 10 = 120\text{ cm}^2.$$

- Diện tích một mặt đáy (tam giác vuông):

$$S_{\text{đáy}} = \frac{1}{2} \cdot 3 \cdot 4 = 6\text{ cm}^2.$$

- Diện tích toàn phần hộp kẹo:

$$S_{\text{tp}} = S_{\text{xq}} + 2S_{\text{đáy}} = 120 + 2 \cdot 6 = 132\text{ cm}^2.$$

- Thể tích hộp kẹo:

$$V = S_{\text{đáy}} \cdot h = 6 \cdot 10 = 60\text{ cm}^3.$$

</div>

<div class="textbook-example" markdown="1">

**Ví dụ 2 (Mương dẫn nước đáy hình thang cân).** Một đoạn mương dẫn nước có mặt cắt ngang (mặt đáy lăng trụ) là hình thang cân với đáy lớn ở trên $$3\text{ m}$$, đáy nhỏ ở dưới $$1{,}8\text{ m}$$, chiều cao hình thang $$0{,}8\text{ m}$$ và mỗi cạnh bên của hình thang dài $$1\text{ m}$$. Chiều dài đoạn mương là $$20\text{ m}$$.
a) Tính thể tích nước tối đa mà đoạn mương chứa được.
b) Người ta cần tráng xi măng toàn bộ lòng mương (gồm đáy dưới và hai thành nghiêng hai bên, không tráng mặt thoáng ở trên và hai đầu mương). Tính diện tích cần tráng xi măng.

**Lời giải.**
Đây là hình lăng trụ đứng tứ giác đặt nằm ngang với chiều cao lăng trụ $$h = 20\text{ m}$$.
a) Diện tích mặt cắt hình thang:

$$S_{\text{đáy}} = \frac{(3 + 1{,}8) \cdot 0{,}8}{2} = \frac{4{,}8 \cdot 0{,}8}{2} = 1{,}92\text{ m}^2.$$

Thể tích nước tối đa của đoạn mương là:

$$V = S_{\text{đáy}} \cdot h = 1{,}92 \cdot 20 = 38{,}4\text{ m}^3 = 38\,400\text{ lít}.$$

b) Phần lòng mương cần tráng xi măng gồm $$3$$ mặt chữ nhật nối tiếp nhau ứng với đáy nhỏ ($$1{,}8\text{ m}$$) và hai cạnh bên ($$1\text{ m}$$ và $$1\text{ m}$$) của hình thang. Độ dài đường viền lòng mương là:

$$1{,}8 + 1 + 1 = 3{,}8\text{ m}.$$

Vậy diện tích cần tráng xi măng là:

$$S = 3{,}8 \cdot 20 = 76\text{ m}^2.$$

</div>

<div class="textbook-example" markdown="1">

**Ví dụ 3 (Lều cắm trại chữ A).** Một chiếc lều cắm trại có dạng hình lăng trụ đứng tam giác nằm ngang dài $$2{,}5\text{ m}$$. Hai đầu lều là hai tam giác cân có cạnh đáy $$1{,}8\text{ m}$$, chiều cao tam giác $$1{,}2\text{ m}$$ và hai cạnh bên của tam giác mỗi cạnh dài $$1{,}5\text{ m}$$.
a) Tính thể tích không gian bên trong lều.
b) Tính diện tích vải bạt cần dùng để may hai mái lều và hai cửa tam giác ở hai đầu (không tính phần nền lều).

**Lời giải.**
a) Diện tích mặt đáy tam giác cân:

$$S_{\text{đáy}} = \frac{1}{2} \cdot 1{,}8 \cdot 1{,}2 = 1{,}08\text{ m}^2.$$

Chiều dài lều chính là chiều cao lăng trụ $$h = 2{,}5\text{ m}$$, nên thể tích không gian trong lều là:

$$V = 1{,}08 \cdot 2{,}5 = 2{,}7\text{ m}^3.$$

b) Hai mái lều là $$2$$ hình chữ nhật có kích thước $$1{,}5\text{ m} \times 2{,}5\text{ m}$$, nên tổng diện tích hai mái là:

$$S_{\text{mái}} = (1{,}5 + 1{,}5) \cdot 2{,}5 = 3 \cdot 2{,}5 = 7{,}5\text{ m}^2.$$

Cộng thêm $$2$$ cửa tam giác ở hai đầu:

$$S_{\text{vải}} = 7{,}5 + 2 \cdot 1{,}08 = 7{,}5 + 2{,}16 = 9{,}66\text{ m}^2.$$

</div>

<div class="textbook-example" markdown="1">

**Ví dụ 4 (Thanh sắt đáy hình thoi).** Một thanh sắt đặc hình lăng trụ đứng có đáy là hình thoi với hai đường chéo dài $$6\text{ cm}$$ và $$8\text{ cm}$$, độ dài cạnh hình thoi là $$5\text{ cm}$$, chiều dài thanh sắt là $$40\text{ cm}$$.
a) Tính diện tích xung quanh, diện tích toàn phần và thể tích của thanh sắt.
b) Biết khối lượng riêng của sắt là $$7{,}8\text{ g/cm}^3$$, tính khối lượng thanh sắt theo ki-lô-gam.

**Lời giải.**
a) Chu vi đáy hình thoi: $$C_{\text{đáy}} = 4 \cdot 5 = 20\text{ cm}$$.
- Diện tích xung quanh: $$S_{\text{xq}} = 20 \cdot 40 = 800\text{ cm}^2$$.
- Diện tích một mặt đáy hình thoi: $$S_{\text{đáy}} = \dfrac{1}{2} \cdot 6 \cdot 8 = 24\text{ cm}^2$$.
- Diện tích toàn phần: $$S_{\text{tp}} = 800 + 2 \cdot 24 = 848\text{ cm}^2$$.
- Thể tích thanh sắt: $$V = 24 \cdot 40 = 960\text{ cm}^3$$.

b) Khối lượng thanh sắt là:

$$m = 960 \cdot 7{,}8 = 7\,488\text{ g} = 7{,}488\text{ kg}.$$

</div>

## Ứng dụng

Hình lăng trụ đứng tam giác và tứ giác hiện diện khắp nơi trong kiến trúc, sản xuất và kỹ thuật:

- **Kiến trúc và xây dựng:** Phần mái nhà hình chữ A thực chất là một hình lăng trụ đứng tam giác đặt nằm ngang; kỹ sư dựa vào $$S_{\text{mái}}$$ để đặt đúng số lượng ngói hoặc tôn lợp. Trong thủy lợi, các con đê chắn lũ và mương dẫn nước có mặt cắt hình thang cân đều là hình lăng trụ đứng tứ giác, giúp tính chính xác khối lượng đất đá đắp đê hay lưu lượng nước chảy qua.
- **Thiết kế bao bì và du lịch:** Hộp sô-cô-la dạng lăng trụ tam giác nổi tiếng không chỉ dễ nhận diện mà còn chịu lực ép theo cạnh tốt hơn hộp chữ nhật thông thường. Tương tự, lều chữ A sử dụng cấu trúc lăng trụ tam giác giúp nước mưa thoát nhanh hai bên mái và tối ưu khoảng không gian đứng ở giữa.
- **Cơ khí và quang học:** Các thanh thép dầm cầu, nêm chặn cửa hay lăng kính thủy tinh tách ánh sáng thành bảy sắc cầu vồng trong phòng thí nghiệm Vật lí đều mang hình dáng lăng trụ đứng tam giác hoặc tứ giác.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa lăng trụ đứng tam giác vuông 5-12-13 cao 8 cm]({{ site.baseurl }}/public/images/chapter25/ex_14_02_tri_prism.svg)

**Bài 1.** Một hình lăng trụ đứng tam giác có đáy là tam giác vuông với hai cạnh góc vuông dài $$5\text{ cm}$$ và $$12\text{ cm}$$, cạnh huyền dài $$13\text{ cm}$$. Chiều cao lăng trụ là $$8\text{ cm}$$. Tính diện tích xung quanh, diện tích toàn phần và thể tích của hình lăng trụ đó.

<details markdown="1">
<summary>Đáp án</summary>

- Chu vi đáy: $$C_{\text{đáy}} = 5 + 12 + 13 = 30\text{ cm}$$.
- Diện tích xung quanh: $$S_{\text{xq}} = 30 \cdot 8 = 240\text{ cm}^2$$.
- Diện tích đáy: $$S_{\text{đáy}} = \dfrac{1}{2} \cdot 5 \cdot 12 = 30\text{ cm}^2$$.
- Diện tích toàn phần: $$S_{\text{tp}} = 240 + 2 \cdot 30 = 300\text{ cm}^2$$.
- Thể tích: $$V = 30 \cdot 8 = 240\text{ cm}^3$$.

</details>

**Bài 2.** Một hình lăng trụ đứng tứ giác có chu vi đáy là $$24\text{ cm}$$, diện tích đáy là $$32\text{ cm}^2$$ và chiều cao $$15\text{ cm}$$. Tính diện tích xung quanh, diện tích toàn phần và thể tích của hình lăng trụ.

<details markdown="1">
<summary>Đáp án</summary>

- $$S_{\text{xq}} = 24 \cdot 15 = 360\text{ cm}^2$$.
- $$S_{\text{tp}} = 360 + 2 \cdot 32 = 424\text{ cm}^2$$.
- $$V = 32 \cdot 15 = 480\text{ cm}^3$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa cái nêm chặn cửa dạng lăng trụ đứng tam giác nằm ngang]({{ site.baseurl }}/public/images/chapter25/ex_14_02_door_wedge.svg)

**Bài 3.** Một cái nêm chặn cửa bằng gỗ có dạng hình lăng trụ đứng tam giác đặt nằm trên sàn nhà. Hãy cho biết:
a) Cái nêm có bao nhiêu mặt hình chữ nhật và bao nhiêu mặt hình tam giác?
b) Mặt nào của cái nêm là mặt đáy của hình lăng trụ?

<details markdown="1">
<summary>Đáp án</summary>

a) Cái nêm có $$3$$ mặt hình chữ nhật (là $$3$$ mặt bên) và $$2$$ mặt hình tam giác.
b) Hai mặt **tam giác** song song và bằng nhau ở hai bên hông của cái nêm chính là hai mặt đáy của hình lăng trụ, không phải mặt chữ nhật áp sát sàn nhà.

</details>

**Bài 4.** Có thể tồn tại một hình lăng trụ đứng có đúng $$7$$ cạnh hay không? Giải thích vì sao.

<details markdown="1">
<summary>Đáp án</summary>

Không thể. Nếu đáy là đa giác có $$n$$ cạnh ($$n \ge 3$$) thì hình lăng trụ đứng có $$n$$ cạnh ở đáy trên, $$n$$ cạnh ở đáy dưới và $$n$$ cạnh bên — tổng số cạnh luôn là $$3n$$ (phải chia hết cho $$3$$). Vì $$7$$ không chia hết cho $$3$$ nên không có hình lăng trụ đứng nào có $$7$$ cạnh.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Cắt một hình hộp chữ nhật kích thước $$a \times b \times h$$ theo một mặt phẳng đi qua hai đường chéo tương ứng của hai mặt đáy, ta được hai hình lăng trụ đứng tam giác bằng nhau. Hãy chứng minh rằng tổng thể tích của hai lăng trụ tam giác đúng bằng thể tích hình hộp chữ nhật ban đầu, nhưng tổng diện tích toàn phần của chúng lại **lớn hơn** diện tích toàn phần của hình hộp chữ nhật ban đầu.

<details markdown="1">
<summary>Đáp án</summary>

- Mỗi hình lăng trụ tam giác có đáy là tam giác vuông cạnh góc vuông $$a, b$$, nên diện tích đáy là $$S_{\text{đáy}} = \dfrac{1}{2}ab$$ và chiều cao vẫn là $$h$$. Do đó mỗi lăng trụ có thể tích $$V_1 = \dfrac{1}{2}abh$$, suy ra tổng thể tích hai lăng trụ là $$\dfrac{1}{2}abh + \dfrac{1}{2}abh = abh = V_{\text{hộp}}$$.
- Khi cắt đôi, toàn bộ vỏ ngoài của hình hộp chữ nhật ban đầu vẫn giữ nguyên, nhưng xuất hiện thêm **hai mặt cắt mới** hình chữ nhật (chính là mặt phẳng chéo vừa cắt). Vì vậy tổng diện tích toàn phần tăng thêm đúng bằng $$2$$ lần diện tích mặt cắt đó.

</details>

**Bài 6.** Một bể chứa nước có dạng hình lăng trụ đứng với đáy là hình thang vuông có hai đáy $$10\text{ dm}$$ và $$6\text{ dm}$$, chiều cao hình thang là $$4\text{ dm}$$. Chiều cao của bể (cạnh bên lăng trụ) là $$12\text{ dm}$$. Người ta đổ vào bể $$256\text{ lít}$$ nước. Hỏi mực nước trong bể cao bao nhiêu đề-xi-mét?

<details markdown="1">
<summary>Đáp án</summary>

- Diện tích đáy hình thang: $$S_{\text{đáy}} = \dfrac{(10 + 6) \cdot 4}{2} = 32\text{ dm}^2$$.
- Đổi $$256\text{ lít} = 256\text{ dm}^3$$.
- Chiều cao mực nước: $$h_{\text{nước}} = \dfrac{V_{\text{nước}}}{S_{\text{đáy}}} = \dfrac{256}{32} = 8\text{ dm}$$ (thấp hơn chiều cao bể $$12\text{ dm}$$).

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Quan sát bảng so sánh ba hình khối sau đây và điền các giá trị còn thiếu:

| Đặc điểm | Lăng trụ đứng tam giác | Lăng trụ đứng tứ giác | Hình hộp chữ nhật |
| :--- | :---: | :---: | :---: |
| Số mặt đáy | $$2$$ (tam giác) | $$2$$ (tứ giác) | $$2$$ (hình chữ nhật) |
| Số mặt bên | ? | ? | $$4$$ (hình chữ nhật) |
| Tổng số mặt / cạnh / đỉnh | $$5$$ / $$9$$ / $$6$$ | ? / ? / ? | $$6$$ / $$12$$ / $$8$$ |
| Công thức chung $$S_{\text{xq}}$$ | $$C_{\text{đáy}} \cdot h$$ | $$C_{\text{đáy}} \cdot h$$ | $$2(a + b) \cdot h$$ |

Từ bảng trên, hãy giải thích vì sao ta có thể nói *"Mọi hình hộp chữ nhật đều là hình lăng trụ đứng tứ giác, nhưng không phải mọi hình lăng trụ đứng tứ giác đều là hình hộp chữ nhật"*?

<details markdown="1">
<summary>Đáp án</summary>

- Số mặt bên của lăng trụ đứng tam giác là **$$3$$**; của lăng trụ đứng tứ giác là **$$4$$**.
- Tổng số mặt / cạnh / đỉnh của lăng trụ đứng tứ giác là **$$6$$ / $$12$$ / $$8$$**.
- **Giải thích:** Hình hộp chữ nhật có hai đáy là hình chữ nhật (một loại tứ giác) và $$4$$ mặt bên hình chữ nhật nên chắc chắn là hình lăng trụ đứng tứ giác. Ngược lại, một hình lăng trụ đứng tứ giác có thể có đáy là hình thang hoặc tứ giác bất kỳ (không có góc vuông), nên nó không phải hình hộp chữ nhật.

</details>

**Bài 8.** Một đoạn đê chắn lũ dài $$100\text{ m}$$ có mặt cắt hình thang cân với đáy lớn $$8\text{ m}$$, đáy nhỏ $$4\text{ m}$$, chiều cao mặt cắt $$3\text{ m}$$. Để tính thể tích đất đắp đoạn đê, bạn Minh làm như sau:
*"Đặt đáy là hình chữ nhật mặt trên rộng $$4\text{ m}$$, dài $$100\text{ m}$$, nên $$S_{\text{đáy}} = 4 \cdot 100 = 400\text{ m}^2$$. Nhân với chiều cao $$3\text{ m}$$ được $$V = 400 \cdot 3 = 1\,200\text{ m}^3$$."*
Hãy chỉ ra chỗ sai của bạn Minh và tính lại thể tích đúng.

<details markdown="1">
<summary>Đáp án</summary>

Bạn Minh đã chọn sai mặt đáy của hình lăng trụ đứng: mặt chữ nhật trên đỉnh đê không song song và không bằng mặt đất bên dưới (đáy dưới rộng $$8\text{ m}$$ còn mặt trên rộng $$4\text{ m}$$). Hai mặt đáy đúng phải là hai mặt cắt **hình thang cân** ở hai đầu đoạn đê, còn chiều cao lăng trụ là chiều dài $$100\text{ m}$$.
- Thể tích đúng: $$S_{\text{đáy}} = \dfrac{(8 + 4) \cdot 3}{2} = 18\text{ m}^2 \implies V = 18 \cdot 100 = 1\,800\text{ m}^3$$.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 9.** Cho một hình lăng trụ đứng có đáy là đa giác đều $$n$$ cạnh (ví dụ ngũ giác đều $$n = 5$$, lục giác đều $$n = 6$$). Hãy dự đoán công thức tổng quát tính số mặt $$M$$, số cạnh $$C$$ và số đỉnh $$Đ$$ của lăng trụ theo $$n$$. Khi đó, biểu thức $$M - C + Đ$$ (công thức Euler cho khối đa diện) luôn bằng bao nhiêu?

**Bài 10.** Hãy tìm quanh nhà hoặc trường học $$3$$ đồ vật có dạng hình lăng trụ đứng (không phải hình hộp chữ nhật), đo kích thước gần đúng của mặt đáy và chiều cao rồi ước lượng thể tích của chúng. Theo em, vì sao người ta lại chọn dáng lăng trụ đứng thay vì hình hộp chữ nhật cho những đồ vật đó?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Một hình lăng trụ đứng tam giác có bao nhiêu mặt, bao nhiêu cạnh và bao nhiêu đỉnh?

<details markdown="1">
<summary>Đáp án</summary>

Có $$5$$ mặt ($$2$$ đáy tam giác + $$3$$ mặt bên chữ nhật), $$9$$ cạnh và $$6$$ đỉnh.

</details>

**Bài tập 2 (Thông hiểu).** Một lều cắm trại có dạng hình lăng trụ đứng tam giác nằm ngang: chiều dài lều $$2{,}4\text{ m}$$, cửa lều hình tam giác có đáy rộng $$1{,}8\text{ m}$$ và chiều cao tam giác $$1{,}5\text{ m}$$. Tính thể tích không gian bên trong lều.

<details markdown="1">
<summary>Đáp án</summary>

Diện tích đáy tam giác: $$S_{\text{đáy}} = \dfrac{1}{2} \cdot 1{,}8 \cdot 1{,}5 = 1{,}35\text{ m}^2$$.
Thể tích lều (với chiều cao lăng trụ là chiều dài $$2{,}4\text{ m}$$): $$V = 1{,}35 \cdot 2{,}4 = 3{,}24\text{ m}^3$$.

</details>

**Bài tập 3 (Vận dụng).** Một khối bê tông hình lăng trụ đứng có đáy là hình thang cân với hai đáy $$4\text{ m}$$ và $$2\text{ m}$$, chiều cao hình thang $$1{,}5\text{ m}$$. Chiều cao lăng trụ là $$10\text{ m}$$. Tính thể tích khối bê tông.

<details markdown="1">
<summary>Đáp án</summary>

Diện tích đáy hình thang: $$S_{\text{đáy}} = \dfrac{(4 + 2) \cdot 1{,}5}{2} = 4{,}5\text{ m}^2$$.
Thể tích khối bê tông: $$V = 4{,}5 \cdot 10 = 45\text{ m}^3$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Hình lăng trụ đứng tam giác** có $$5$$ mặt ($$2$$ đáy tam giác song song bằng nhau, $$3$$ mặt bên chữ nhật), $$9$$ cạnh, $$6$$ đỉnh.
- **Hình lăng trụ đứng tứ giác** có $$6$$ mặt ($$2$$ đáy tứ giác song song bằng nhau, $$4$$ mặt bên chữ nhật), $$12$$ cạnh, $$8$$ đỉnh.
- **Công thức chung cho mọi hình lăng trụ đứng:**
  - $$S_{\text{xq}} = C_{\text{đáy}} \cdot h$$, $$\quad S_{\text{tp}} = S_{\text{xq}} + 2S_{\text{đáy}}$$, $$\quad V = S_{\text{đáy}} \cdot h$$.
- Khi lăng trụ đặt **nằm ngang** (lều trại, mương nước, con đê), hai mặt song song bằng nhau ở hai đầu mới là mặt đáy, và khoảng cách nối hai mặt đáy đó là chiều cao $$h$$.

</div>
