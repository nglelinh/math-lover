---
layout: post
title: "Tỉ số và tỉ số phần trăm"
chapter: '14'
order: 6
lang: vi
categories:
- chapter14
lesson_type: required
excerpt: "Cách tính tỉ số của hai đại lượng cùng loại, tỉ số phần trăm và bài toán giảm giá, lãi suất."
---

Khi một cửa hàng treo biển "Giảm giá $$20\%$$" cho chiếc áo giá $$250\,000$$ đồng, hoặc pin điện thoại báo còn $$15\%$$, con số phần trăm giúp ta đánh giá và so sánh mức độ nhiều ít ngay lập tức mà không cần biết tổng ban đầu là bao nhiêu.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- tính tỉ số của hai số và tỉ số của hai đại lượng cùng loại (sau khi đổi về cùng đơn vị đo);
- tính được tỉ số phần trăm của hai số;
- giải hai bài toán phần trăm cơ bản và vận dụng vào bài toán giảm giá, thuế VAT, lãi suất ngân hàng trong thực tế.

</div>

## Bài toán mở đầu

Cuối học kì I, lớp 6A có $$18$$ học sinh đạt loại Tốt trên tổng số $$40$$ học sinh; lớp 6B có $$21$$ học sinh đạt loại Tốt trên tổng số $$45$$ học sinh. Nếu chỉ nhìn số lượng $$21 > 18$$, ta dễ nghĩ lớp 6B làm tốt hơn, nhưng sĩ số của lớp 6B lại đông hơn lớp 6A.

**Câu hỏi:** Làm thế nào để so sánh công bằng tỉ lệ học sinh đạt loại Tốt giữa hai lớp có sĩ số khác nhau, và vì sao kí hiệu phần trăm ($$\%$$) lại xuất hiện khắp nơi trong cuộc sống?

## Trực giác và Khám phá

Để so sánh $$18$$ trên $$40$$ và $$21$$ trên $$45$$, ta lập hai **tỉ số** $$\dfrac{18}{40} = 0{,}45$$ và $$\dfrac{21}{45} \approx 0{,}467$$. Tuy nhiên, đọc các số thập phân lẻ như $$0{,}45$$ hay $$0{,}467$$ vẫn chưa thật trực quan. Con người bèn chọn một mẫu số chung quen thuộc là $$100$$: thay vì nói "$$0{,}45$$", ta nói "$$45$$ phần trên $$100$$ phần", kí hiệu là $$45\%$$. Lúc này $$45\%$$ và $$46{,}7\%$$ hiện ra rõ ràng trên cùng một thước đo $$100$$ đơn vị.

Khi tính tỉ số của hai đại lượng có đơn vị (như chiều dài, thời gian, khối lượng), hãy luôn nhớ nguyên tắc: **cùng đơn vị mới so sánh được**. Nếu lấy $$45\text{ phút}$$ chia cho $$1{,}5\text{ giờ}$$ mà quên đổi giờ ra phút, ta sẽ ra $$\dfrac{45}{1{,}5} = 30$$, một con số vô nghĩa vì $$45\text{ phút}$$ không thể gấp $$30$$ lần $$1{,}5\text{ giờ}$$.

Một điều thú vị nữa của phần trăm là mốc $$100\%$$ luôn gắn với **giá trị gốc đang xét**. Nếu một món hàng giá $$100\,000$$ đồng được giảm $$20\%$$ xuống còn $$80\,000$$ đồng, rồi hôm sau tăng lại $$20\%$$ dựa trên mức $$80\,000$$ đồng mới, giá sẽ chỉ lên $$96\,000$$ đồng chứ không quay về $$100\,000$$ đồng — vì $$20\%$$ của $$80\,000$$ nhỏ hơn $$20\%$$ của $$100\,000$$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tỉ số và tỉ số phần trăm).**

- Thương của phép chia số $$a$$ cho số $$b$$ ($$b \neq 0$$) gọi là **tỉ số** của $$a$$ và $$b$$, kí hiệu là $$a : b$$ hoặc $$\dfrac{a}{b}$$.
- **Tỉ số phần trăm** của $$a$$ và $$b$$ là $$\dfrac{a}{b} \cdot 100\%$$ (trong đó kí hiệu $$\%$$ thay cho $$\dfrac{1}{100}$$).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý đơn vị và lỗi sai thường gặp.**
- **Đổi cùng đơn vị đo:** Khi tính tỉ số của hai đại lượng (như chiều dài, khối lượng, thời gian), bắt buộc phải **đổi chúng về cùng một đơn vị đo** trước khi chia.
- **Nhầm bài toán xuôi và bài toán ngược:** Giảm giá $$20\%$$ nghĩa là giá mới bằng $$80\%$$ giá gốc. Nếu biết giá sau giảm là $$320\,000$$ đồng, tuyệt đối *không* lấy $$320\,000 \cdot 20\%$$ cộng thêm vào, mà phải chia cho $$80\%$$ để tìm giá gốc ban đầu.
</div>

Vì $$p\% = \dfrac{p}{100}$$, hai bài toán về tỉ số phần trăm thực chất là hai bài toán cơ bản về phân số:

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Hai bài toán về tỉ số phần trăm).**

1. **Tìm $$p\%$$ của số $$A$$:** ta tính $$A \cdot \dfrac{p}{100}$$.
2. **Tìm một số biết $$p\%$$ của nó là $$B$$:** số cần tìm là $$B : \dfrac{p}{100} = \dfrac{B \cdot 100}{p}$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tính tỉ số và tỉ số phần trăm).**

1. Tính tỉ số của $$45\text{ phút}$$ và $$1{,}5\text{ giờ}$$:
   Đổi $$1{,}5\text{ giờ} = 90\text{ phút}$$, suy ra tỉ số là $$\dfrac{45}{90} = \dfrac{1}{2}$$ (hay $$50\%$$).
2. Lớp có $$18$$ học sinh đạt loại Tốt trên tổng số $$40$$ học sinh. Tỉ số phần trăm của số học sinh đạt loại Tốt so với cả lớp là:
   $$\dfrac{18}{40} \cdot 100\% = 0{,}45 \cdot 100\% = 45\%.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Bài toán giảm giá và thuế VAT).** Một đôi giày niêm yết giá $$600\,000$$ đồng, đang được giảm giá $$25\%$$. Khi thanh toán tại quầy, khách hàng phải trả thêm $$8\%$$ thuế giá trị gia tăng (VAT) tính trên giá sau giảm. Hỏi khách hàng phải trả tổng cộng bao nhiêu tiền?

- Số tiền được giảm: $$600\,000 \cdot \dfrac{25}{100} = 150\,000$$ đồng.
- Giá sau khi giảm: $$600\,000 - 150\,000 = 450\,000$$ đồng (hoặc $$600\,000 \cdot 75\% = 450\,000$$ đồng).
- Tiền thuế VAT ($$8\%$$ của $$450\,000$$): $$450\,000 \cdot \dfrac{8}{100} = 36\,000$$ đồng.
- Tổng số tiền phải trả: $$450\,000 + 36\,000 = 486\,000$$ đồng.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tìm giá gốc ban đầu).** Sau khi giảm giá $$20\%$$, giá bán một chiếc ba lô là $$320\,000$$ đồng. Tính giá niêm yết ban đầu của chiếc ba lô đó.

Giá sau khi giảm $$20\%$$ ứng với $$100\% - 20\% = 80\%$$ giá niêm yết ban đầu.

Do đó giá niêm yết ban đầu là:

$$320\,000 : \dfrac{80}{100} = 320\,000 \cdot \dfrac{100}{80} = 400\,000\text{ (đồng)}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Bài toán lãi suất ngân hàng).** Cô Hoa gửi tiết kiệm $$120\,000\,000$$ đồng kì hạn $$1$$ năm với lãi suất $$5{,}5\%$$/năm. Hỏi sau $$1$$ năm, cô Hoa rút ra được tổng cộng bao nhiêu tiền cả gốc lẫn lãi?

- Tiền lãi sau $$1$$ năm: $$120\,000\,000 \cdot \dfrac{5{,}5}{100} = 6\,600\,000$$ đồng.
- Tổng số tiền nhận được: $$120\,000\,000 + 6\,600\,000 = 126\,600\,000$$ đồng.
</div>

## Ứng dụng

- **Mua sắm và đọc khuyến mãi:** Hiểu rõ phần trăm giúp bạn tính nhanh số tiền thực trả khi cửa hàng giảm giá $$15\%$$ hay $$30\%$$, hoặc so sánh xem "giảm $$20\%$$" và "giảm trực tiếp $$50\,000$$ đồng" ưu đãi nào lợi hơn cho từng món hàng.
- **Tài chính cá nhân và tiết kiệm:** Lãi suất gửi tiết kiệm, lãi vay ngân hàng hay thuế thu nhập đều được tính theo tỉ số phần trăm trên số tiền gốc theo từng năm hoặc từng tháng.
- **Pha chế và khoa học:** Nồng độ muối trong nước muối sinh lí là $$0{,}9\%$$ (tức $$0{,}9\text{ g}$$ muối trong $$100\text{ g}$$ dung dịch), hay hàm lượng ca-cao $$70\%$$ trên thanh sô-cô-la đen đều dùng tỉ số phần trăm để biểu diễn thành phần.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa đổi cùng đơn vị khi tính tỉ số và tỉ số phần trăm]({{ site.baseurl }}/public/images/chapter14/ex_03_06_ratios_pct.svg)

1. Tính tỉ số của hai đại lượng: $$25\text{ cm}$$ và $$1{,}5\text{ m}$$.
2. Tính tỉ số phần trăm của: a) $$15$$ và $$60$$; $$\;$$ b) $$0{,}4\text{ kg}$$ và $$800\text{ g}$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Đổi $$1{,}5\text{ m} = 150\text{ cm}$$. Tỉ số là $$\dfrac{25}{150} = \dfrac{1}{6}$$.
2. a) $$\dfrac{15}{60} \cdot 100\% = 25\%$$.
   b) Đổi $$0{,}4\text{ kg} = 400\text{ g}$$. Tỉ số phần trăm là $$\dfrac{400}{800} \cdot 100\% = 50\%$$.

</details>

### Bậc 2: Hiểu khái niệm

1. Một chiếc điện thoại có giá gốc $$8\,000\,000$$ đồng. Tháng thứ nhất giảm giá $$10\%$$, tháng thứ hai giảm tiếp $$10\%$$ trên giá đã giảm ở tháng thứ nhất. Hỏi giá điện thoại sau hai tháng có phải giảm tổng cộng $$20\%$$ không? Tính giá cuối cùng.
2. Trong câu nói *"Nước ép này chứa $$100\%$$ trái cây tươi"*, con số $$100\%$$ có ý nghĩa gì? Liệu một tỉ số phần trăm có thể lớn hơn $$100\%$$ không? Cho ví dụ.

<details markdown="1">
<summary>Đáp án</summary>

1. **Không** phải giảm $$20\%$$. Giá sau tháng thứ nhất: $$8\,000\,000 \cdot 90\% = 7\,200\,000$$ đồng. Giá sau tháng thứ hai: $$7\,200\,000 \cdot 90\% = 6\,480\,000$$ đồng (chỉ giảm tổng cộng $$19\%$$, tức $$1\,520\,000$$ đồng, không phải $$1\,600\,000$$ đồng).
2. $$100\%$$ nghĩa là toàn bộ thành phần đều là trái cây tươi, không pha thêm nước hay đường. Tỉ số phần trăm hoàn toàn có thể lớn hơn $$100\%$$ khi phần được so sánh lớn hơn mốc gốc, ví dụ doanh thu tháng này đạt $$120\%$$ so với tháng trước.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Một quyển sách có giá bìa $$80\,000$$ đồng, được bán với giá $$68\,000$$ đồng. Hỏi quyển sách đã được giảm giá bao nhiêu phần trăm?
2. Năm ngoái, sản lượng lúa của một hợp tác xã là $$450$$ tấn. Năm nay sản lượng tăng thêm $$12\%$$ so với năm ngoái. Tính sản lượng lúa năm nay của hợp tác xã đó.

<details markdown="1">
<summary>Đáp án</summary>

1. Số tiền được giảm: $$80\,000 - 68\,000 = 12\,000$$ đồng.
   Tỉ số phần trăm giảm giá: $$\dfrac{12\,000}{80\,000} \cdot 100\% = 15\%$$.
2. Sản lượng tăng thêm: $$450 \cdot \dfrac{12}{100} = 54$$ tấn.
   Sản lượng năm nay: $$450 + 54 = 504$$ tấn.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Hai cửa hàng A và B cùng bán một chiếc tai nghe với giá niêm yết $$500\,000$$ đồng. Cửa hàng A giảm giá $$30\%$$. Cửa hàng B quảng cáo *"Giảm $$20\%$$, và giảm thêm $$10\%$$ trên giá đã giảm!"*. Theo em, mua ở cửa hàng nào rẻ hơn, và rẻ hơn bao nhiêu tiền?

<details markdown="1">
<summary>Đáp án</summary>

Mua ở **cửa hàng A** rẻ hơn.

- Tại cửa hàng A: giá bán là $$500\,000 \cdot (100\% - 30\%) = 500\,000 \cdot 70\% = 350\,000$$ đồng.
- Tại cửa hàng B: sau khi giảm $$20\%$$ còn $$500\,000 \cdot 80\% = 400\,000$$ đồng; giảm thêm $$10\%$$ trên $$400\,000$$ đồng còn $$400\,000 \cdot 90\% = 360\,000$$ đồng.
- Vậy mua ở cửa hàng A rẻ hơn $$10\,000$$ đồng.

</details>

### Bậc 5: Khám phá mở rộng

1. Nước biển chứa $$4\%$$ muối theo khối lượng. Nếu có $$500\text{ g}$$ nước biển ban đầu, cần làm bay hơi bao nhiêu gam nước tinh khiết để phần nước biển còn lại có nồng độ muối là $$5\%$$?
2. Nếu lương của một nhân viên tăng $$25\%$$ nhưng sau đó lại bị cắt giảm $$20\%$$, thì mức lương cuối cùng cao hơn, thấp hơn hay bằng mức lương ban đầu? Em hãy thử kiểm chứng với một mức lương giả định và rút ra nhận xét chung.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính tỉ số phần trăm của $$12$$ và $$30$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{12}{30} \cdot 100\% = 0{,}4 \cdot 100\% = 40\%$$.

</details>

**Bài tập 2 (Thông hiểu).** Một người gửi tiết kiệm $$50\,000\,000$$ đồng với lãi suất $$6\%$$/năm. Sau $$1$$ năm, người đó nhận được bao nhiêu tiền cả gốc lẫn lãi?

<details markdown="1">
<summary>Đáp án</summary>

Tiền lãi sau $$1$$ năm: $$50\,000\,000 \cdot \dfrac{6}{100} = 3\,000\,000$$ đồng.
Tổng tiền nhận được: $$50\,000\,000 + 3\,000\,000 = 53\,000\,000$$ đồng.

</details>

**Bài tập 3 (Vận dụng).** Nước biển chứa $$4\%$$ muối (theo khối lượng). Cần làm bay hơi bao nhiêu gam nước tinh khiết từ $$500\text{ g}$$ nước biển ban đầu, hay đúng hơn, nếu muốn có $$30\text{ g}$$ muối thì cần bao nhiêu gam nước biển?

<details markdown="1">
<summary>Đáp án</summary>

Khối lượng nước biển cần thiết là $$30 : \dfrac{4}{100} = 30 \cdot \dfrac{100}{4} = 750\text{ g}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Tỉ số của $$a$$ và $$b$$ ($$b \neq 0$$) là $$\dfrac{a}{b}$$; tỉ số phần trăm là $$\dfrac{a}{b} \cdot 100\%$$ (nhớ đổi hai đại lượng về cùng đơn vị đo).
- Tìm $$p\%$$ của $$A$$: tính $$A \cdot \dfrac{p}{100}$$. Tìm số gốc biết $$p\%$$ của nó bằng $$B$$: tính $$B : \dfrac{p}{100}$$.
- Giá sau khi giảm $$p\%$$ bằng $$(100 - p)\%$$ giá gốc; giá sau khi tăng $$p\%$$ bằng $$(100 + p)\%$$ giá gốc.
</div>
