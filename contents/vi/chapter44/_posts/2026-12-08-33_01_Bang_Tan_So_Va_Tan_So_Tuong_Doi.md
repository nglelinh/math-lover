---
layout: post
title: "Bảng tần số và bảng tần số tương đối"
chapter: '44'
order: 1
lang: vi
categories:
- chapter44
lesson_type: required
excerpt: "Khái niệm tần số, tần số tương đối (tỷ lệ phần trăm), cách lập bảng và vẽ biểu đồ tần số, tần số tương đối."
---

Một cửa hàng bán $$40$$ đôi giày trong tuần, trong đó có $$16$$ đôi cỡ $$39$$. Con số $$16$$ cho biết **tần số** (số lần xuất hiện), còn $$\dfrac{16}{40} = 40\%$$ cho biết **tần số tương đối** — tỉ trọng của cỡ giày đó so với toàn bộ doanh số bán ra.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- lập được **bảng tần số** và **bảng tần số tương đối** từ một mẫu dữ liệu rời rạc (số liệu hoặc dữ liệu không là số);
- chuyển đổi linh hoạt giữa tần số $$m_i$$, cỡ mẫu $$N$$ và tần số tương đối $$f_i = \dfrac{m_i}{N} \cdot 100\%$$;
- đọc, giải thích và vẽ được **biểu đồ tần số** (biểu đồ cột, đoạn thẳng) và **biểu đồ tần số tương đối** (biểu đồ cột hoặc biểu đồ hình quạt tròn).

</div>

## Bài toán mở đầu

Hai cửa hàng giày thể thao ở hai khu phố khác nhau cùng thống kê số lượng giày cỡ $$39$$ bán được trong tuần lễ khai trương:
- **Cửa hàng A** (quy mô nhỏ) bán được $$16$$ đôi cỡ $$39$$ trên tổng số $$40$$ đôi bán ra.
- **Cửa hàng B** (siêu thị lớn) bán được $$30$$ đôi cỡ $$39$$ trên tổng số $$150$$ đôi bán ra.

Quản lí chuỗi cửa hàng muốn biết cỡ giày $$39$$ đang "hút khách" hơn ở cửa hàng nào để phân bổ lại kho hàng cho tuần tới.

**Câu hỏi:** Nếu chỉ nhìn vào số lượng tuyệt đối ($$30 > 16$$) mà kết luận cỡ $$39$$ bán chạy hơn ở cửa hàng B thì có hợp lí không? Ta cần dùng đại lượng nào để so sánh công bằng hai mẫu số liệu có tổng số lượng khác nhau?

## Trực giác và Khám phá

Để thấy vì sao số lượng tuyệt đối dễ gây hiểu nhầm khi so sánh, hãy đặt hai con số lên cùng một thước đo phần trăm:
- Ở **cửa hàng A**, cỡ $$39$$ chiếm $$\dfrac{16}{40} = 40\%$$ tổng lượng giày bán ra (cứ $$10$$ khách mua giày thì có $$4$$ người chọn cỡ $$39$$).
- Ở **cửa hàng B**, cỡ $$39$$ chỉ chiếm $$\dfrac{30}{150} = 20\%$$ tổng lượng giày bán ra (cứ $$10$$ khách mới có $$2$$ người chọn cỡ $$39$$).

Như vậy, mỗi phép đếm luôn có **hai cách nhìn bổ trợ nhau**:
1. **Tần số ($$m_i$$):** Trả lời câu hỏi *"Có bao nhiêu?"* — cho biết quy mô tuyệt đối để chuẩn bị số lượng hàng nhập kho.
2. **Tần số tương đối ($$f_i$$):** Trả lời câu hỏi *"Chiếm tỉ trọng bao nhiêu phần trăm?"* — đưa mọi mẫu số liệu về cùng thang $$100\%$$ để so sánh cơ cấu giữa các tập dữ liệu có kích thước $$N$$ khác nhau.

Khi chuyển sang biểu đồ trực quan:
- Nếu muốn làm nổi bật **số lượng thực tế** của từng nhóm, ta vẽ **biểu đồ cột tần số** (hoặc biểu đồ đoạn thẳng).
- Nếu muốn làm nổi bật **tỉ trọng từng phần trong tổng thể**, ta vẽ **biểu đồ hình quạt tròn** (tổng các góc ở tâm đúng bằng $$360^\circ$$) hoặc **biểu đồ cột tần số tương đối**.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Tần số và tần số tương đối).** Cho một mẫu dữ liệu gồm $$N$$ giá trị (kích thước mẫu là $$N$$), trong đó có $$k$$ giá trị khác nhau $$x_1, x_2, \ldots, x_k$$:
- Số lần xuất hiện của giá trị $$x_i$$ trong mẫu dữ liệu được gọi là **tần số** của $$x_i$$, kí hiệu là $$m_i$$ (hoặc $$n_i$$). Ta luôn có:
  $$m_1 + m_2 + \cdots + m_k = N.$$
- Tỉ số $$f_i = \dfrac{m_i}{N}$$ được gọi là **tần số tương đối** của giá trị $$x_i$$. Tần số tương đối thường được viết dưới dạng phần trăm:
  $$f_i = \dfrac{m_i}{N} \cdot 100\%.$$
  Tổng các tần số tương đối luôn bằng $$1$$ (hay $$100\%$$):
  $$f_1 + f_2 + \cdots + f_k = 100\%.$$
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Chuyển đổi và biểu diễn trên biểu đồ hình quạt tròn).**
- **Tìm tần số khi biết tần số tương đối:** $$m_i = N \cdot f_i$$ (với $$f_i$$ viết dưới dạng số thập phân hoặc phân số, chẳng hạn $$25\% = 0{,}25$$).
- **Tìm cỡ mẫu khi biết một cặp $$(m_i, f_i)$$:** $$N = \dfrac{m_i}{f_i}$$.
- **Góc ở tâm trên biểu đồ hình quạt tròn:** Hình quạt tròn biểu diễn giá trị $$x_i$$ có số đo góc ở tâm là:
  $$\alpha_i = 360^\circ \cdot f_i = \dfrac{m_i}{N} \cdot 360^\circ.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Quên kiểm tra tổng cột hoặc tổng hàng:** Sau khi lập bảng tần số, luôn cộng lại tất cả các $$m_i$$ xem có khớp đúng cỡ mẫu $$N$$ hay không; với bảng tần số tương đối, tổng các phần trăm phải bằng $$100\%$$ (nếu làm tròn có thể chênh $$\pm 0{,}1\%$$).
2. **Đọc nhầm trục tung của biểu đồ cột:** Biểu đồ tần số có trục tung ghi số đếm (đơn vị: học sinh, cái, chiếc...), còn biểu đồ tần số tương đối có trục tung ghi tỉ lệ phần trăm ($$\%$$).
3. **Nhầm công thức tính góc hình quạt:** Nhiều bạn lấy $$f_i \cdot 100^\circ$$ thay vì $$f_i \cdot 360^\circ$$. Nhớ rằng cả đường tròn là $$360^\circ$$, nên $$25\%$$ tương ứng với $$0{,}25 \cdot 360^\circ = 90^\circ$$ (một góc vuông).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Lập bảng từ số liệu rời rạc).** Điểm kiểm tra Toán của $$20$$ học sinh tổ 1 gồm: điểm $$7$$ ($$4$$ bạn), điểm $$8$$ ($$10$$ bạn), điểm $$9$$ ($$4$$ bạn), điểm $$10$$ ($$2$$ bạn). Lập bảng tần số và bảng tần số tương đối của mẫu số liệu trên.

- Tổng số học sinh: $$N = 4 + 10 + 4 + 2 = 20$$.
- Tính tần số tương đối từng giá trị:
  - Điểm $$7$$: $$f_1 = \dfrac{4}{20} \cdot 100\% = 20\%$$.
  - Điểm $$8$$: $$f_2 = \dfrac{10}{20} \cdot 100\% = 50\%$$.
  - Điểm $$9$$: $$f_3 = \dfrac{4}{20} \cdot 100\% = 20\%$$.
  - Điểm $$10$$: $$f_4 = \dfrac{2}{20} \cdot 100\% = 10\%$$.

| Điểm ($$x_i$$) | $$7$$ | $$8$$ | $$9$$ | $$10$$ | Cộng |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Tần số ($$m_i$$)** | $$4$$ | $$10$$ | $$4$$ | $$2$$ | $$N = 20$$ |
| **Tần số tương đối ($$f_i$$)** | $$20\%$$ | $$50\%$$ | $$20\%$$ | $$10\%$$ | $$100\%$$ |
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính góc ở tâm để vẽ biểu đồ hình quạt tròn).** Thống kê cỡ giày bán được của $$50$$ khách hàng trong ngày gồm: cỡ $$38$$ ($$10$$ đôi), cỡ $$39$$ ($$20$$ đôi), cỡ $$40$$ ($$15$$ đôi), cỡ $$41$$ ($$5$$ đôi). Tính tần số tương đối và số đo góc ở tâm tương ứng của mỗi cỡ giày trên biểu đồ hình quạt tròn.

- Cỡ $$38$$: $$f_1 = \dfrac{10}{50} \cdot 100\% = 20\% \implies \alpha_1 = 20\% \cdot 360^\circ = 72^\circ$$.
- Cỡ $$39$$: $$f_2 = \dfrac{20}{50} \cdot 100\% = 40\% \implies \alpha_2 = 40\% \cdot 360^\circ = 144^\circ$$.
- Cỡ $$40$$: $$f_3 = \dfrac{15}{50} \cdot 100\% = 30\% \implies \alpha_3 = 30\% \cdot 360^\circ = 108^\circ$$.
- Cỡ $$41$$: $$f_4 = \dfrac{5}{50} \cdot 100\% = 10\% \implies \alpha_4 = 10\% \cdot 360^\circ = 36^\circ$$.

Kiểm tra tổng góc: $$72^\circ + 144^\circ + 108^\circ + 36^\circ = 360^\circ$$ (chính xác).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Điền khuyết bảng tần số – tần số tương đối).** Khảo sát phương tiện đi học của $$40$$ học sinh lớp 9A (gồm 4 loại: Xe đạp, Xe buýt, Đi bộ, Phụ huynh đưa đón), thu được bảng còn thiếu một số ô:
- Xe đạp: tần số tương đối $$25\%$$.
- Xe buýt: tần số $$14$$ bạn.
- Đi bộ: tần số tương đối $$30\%$$.
- Phụ huynh đưa đón: tần số $$4$$ bạn.

Hãy hoàn thiện bảng tần số và tần số tương đối.

- **Xe đạp:** $$m_1 = 40 \cdot 25\% = 10$$ (bạn).
- **Xe buýt:** $$f_2 = \dfrac{14}{40} \cdot 100\% = 35\%$$.
- **Đi bộ:** $$m_3 = 40 \cdot 30\% = 12$$ (bạn).
- **Phụ huynh đưa đón:** $$f_4 = \dfrac{4}{40} \cdot 100\% = 10\%$$.
- Kiểm tra: $$10 + 14 + 12 + 4 = 40$$ và $$25\% + 35\% + 30\% + 10\% = 100\%$$.
</div>

## Ứng dụng

Bảng tần số và tần số tương đối là ngôn ngữ cơ bản của thống kê mô tả trong mọi lĩnh vực:
- **Bán lẻ và quản lí kho:** Theo dõi tần số bán ra để biết số lượng cần nhập, đồng thời theo dõi tần số tương đối giữa các chi nhánh lớn và nhỏ để nhận diện xu hướng tiêu dùng theo khu vực.
- **Giáo dục và khảo sát xã hội:** Báo cáo phổ điểm thi vào lớp 10, tỉ lệ xếp loại học lực (Giỏi, Khá, Đạt, Chưa đạt) hay khảo sát thói quen sử dụng mạng xã hội của học sinh.
- **Y tế và dịch tễ học:** Tần số cho biết số ca bệnh cụ thể tại một địa phương để chuẩn bị giường bệnh, còn tần số tương đối (tỉ lệ phần trăm) giúp so sánh mức độ an toàn giữa các vùng có dân số chênh lệch.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa tần số, tần số tương đối và biểu đồ hình quạt tròn]({{ site.baseurl }}/public/images/chapter44/ex_33_01_coin_freq.svg)

**Bài 1.** Tung một đồng xu $$40$$ lần, thấy mặt Ngửa xuất hiện $$22$$ lần. Tính tần số và tần số tương đối của mặt Sấp.

<details markdown="1">
<summary>Đáp án</summary>

Tần số xuất hiện mặt Sấp là $$40 - 22 = 18$$ lần.
Tần số tương đối của mặt Sấp là $$\dfrac{18}{40} \cdot 100\% = 45\%$$.

</details>

**Bài 2.** Một biểu đồ hình quạt tròn biểu diễn kết quả bình chọn món ăn yêu thích của $$60$$ học sinh, trong đó hình quạt của món Phở có góc ở tâm bằng $$108^\circ$$. Có bao nhiêu học sinh chọn món Phở?

<details markdown="1">
<summary>Đáp án</summary>

Tần số tương đối của món Phở là $$\dfrac{108^\circ}{360^\circ} \cdot 100\% = 30\%$$.
Số học sinh chọn món Phở là $$60 \cdot 30\% = 18$$ học sinh.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Một mẫu dữ liệu có bảng tần số tương đối gồm $$3$$ giá trị $$A, B, C$$ với tỉ lệ lần lượt là $$35\%$$, $$45\%$$, $$20\%$$. Chỉ dựa vào bảng tần số tương đối này, ta có thể biết chính xác giá trị $$A$$ xuất hiện bao nhiêu lần hay không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

**Không thể biết chính xác.** Tần số tương đối chỉ cho biết tỉ trọng ($$\dfrac{m_A}{N} = 35\%$$), muốn tìm được tần số tuyệt đối $$m_A$$ ta bắt buộc phải biết thêm **cỡ mẫu $$N$$** (chẳng hạn nếu $$N = 20$$ thì $$m_A = 7$$, còn nếu $$N = 100$$ thì $$m_A = 35$$).

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 4.** Khảo sát số giờ tự học mỗi ngày của một nhóm học sinh, người ta thấy có $$12$$ bạn học $$2\text{ giờ/ngày}$$, chiếm tần số tương đối $$30\%$$. Số bạn học $$3\text{ giờ/ngày}$$ chiếm $$45\%$$, số còn lại học $$1\text{ giờ/ngày}$$.
a) Tìm tổng số học sinh được khảo sát ($$N$$).
b) Tính số học sinh học $$1\text{ giờ/ngày}$$ và $$3\text{ giờ/ngày}$$.

<details markdown="1">
<summary>Đáp án</summary>

a) Tổng số học sinh được khảo sát là $$N = \dfrac{12}{30\%} = \dfrac{12}{0{,}3} = 40$$ học sinh.

b) Số học sinh học $$3\text{ giờ/ngày}$$ là $$40 \cdot 45\% = 18$$ học sinh.
Số học sinh học $$1\text{ giờ/ngày}$$ chiếm $$100\% - 30\% - 45\% = 25\%$$, tức là $$40 \cdot 25\% = 10$$ học sinh.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 5.** Trong một bản tin, trường X công bố *"Tỉ lệ học sinh đạt điểm Giỏi tăng từ $$40\%$$ lên $$50\%$$ so với năm ngoái"*. Một bạn nhận xét: *"Chắc chắn số lượng học sinh đạt điểm Giỏi năm nay nhiều hơn năm ngoái."* Nhận xét đó có luôn đúng không? Hãy nêu một ví dụ phản chứng bằng số liệu cụ thể.

<details markdown="1">
<summary>Đáp án</summary>

Nhận xét đó **không luôn đúng**, vì tổng số học sinh dự thi ($$N$$) của hai năm có thể khác nhau.
Ví dụ phản chứng: Năm ngoái có $$N_1 = 200$$ thí sinh, $$40\%$$ đạt điểm Giỏi tương ứng với $$200 \cdot 40\% = 80$$ học sinh. Năm nay chỉ có $$N_2 = 140$$ thí sinh, $$50\%$$ đạt điểm Giỏi chỉ tương ứng với $$140 \cdot 50\% = 70$$ học sinh ($$70 < 80$$).

</details>

### Bậc 5: Khám phá mở rộng

**Bài 6.** Khi lập bảng tần số tương đối cho một mẫu dữ liệu gồm $$N = 37$$ học sinh, các tỉ lệ phần trăm khi làm tròn đến hàng phần mười thường là những số thập phân lẻ (như $$13{,}51\% \approx 13{,}5\%$$). Nếu cộng các số đã làm tròn lại được $$99{,}9\%$$ hoặc $$100{,}1\%$$, theo em người làm báo cáo thống kê nên xử lí thế nào để bảng số liệu vừa trung thực vừa rõ ràng cho người đọc?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Một mẫu dữ liệu có $$N = 50$$ giá trị, trong đó giá trị $$A$$ xuất hiện $$15$$ lần. Tính tần số tương đối của $$A$$.

<details markdown="1">
<summary>Đáp án</summary>

$$f_A = \dfrac{15}{50} \cdot 100\% = 30\%$$.

</details>

**Bài tập 2 (Thông hiểu).** Trên biểu đồ tần số tương đối của $$40$$ học sinh chọn môn tự chọn: Tin học chiếm $$35\%$$, Nhạc chiếm $$25\%$$, còn lại là Mỹ thuật. Tính tần số (số học sinh) của mỗi môn.

<details markdown="1">
<summary>Đáp án</summary>

- Tin học: $$40 \cdot 35\% = 14$$ học sinh.
- Nhạc: $$40 \cdot 25\% = 10$$ học sinh.
- Mỹ thuật ($$40\%$$): $$40 - 14 - 10 = 16$$ học sinh.

</details>

**Bài tập 3 (Vận dụng).** Khảo sát số lỗi chính tả trong một bài văn của $$25$$ học sinh, thu được bảng tần số: $$0$$ lỗi ($$10$$ bạn), $$1$$ lỗi ($$8$$ bạn), $$2$$ lỗi ($$x$$ bạn), $$3$$ lỗi ($$2$$ bạn). Tìm $$x$$ và tần số tương đối của nhóm học sinh mắc từ $$2$$ lỗi trở lên.

<details markdown="1">
<summary>Đáp án</summary>

$$10 + 8 + x + 2 = 25 \implies x = 5$$ bạn.
Số bạn mắc từ $$2$$ lỗi trở lên là $$5 + 2 = 7$$ bạn $$\implies$$ tần số tương đối là $$\dfrac{7}{25} \cdot 100\% = 28\%$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Tần số** $$m_i$$ là số lần xuất hiện của giá trị $$x_i$$ ($$\sum m_i = N$$).
- **Tần số tương đối** $$f_i = \dfrac{m_i}{N} \cdot 100\%$$ phản ánh tỉ trọng trong tổng thể ($$\sum f_i = 100\%$$).
- **Biểu đồ hình quạt tròn:** Góc ở tâm tương ứng là $$\alpha_i = f_i \cdot 360^\circ$$.
</div>
