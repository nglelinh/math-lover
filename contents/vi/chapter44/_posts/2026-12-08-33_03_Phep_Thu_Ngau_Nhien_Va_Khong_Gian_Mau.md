---
layout: post
title: "Phép thử ngẫu nhiên và không gian mẫu"
chapter: '44'
order: 3
lang: vi
categories:
- chapter44
lesson_type: required
excerpt: "Mô tả phép thử ngẫu nhiên, không gian mẫu Omega (bằng liệt kê, bảng hoặc sơ đồ cây) và biến cố là tập con của không gian mẫu."
---

Khi tung **hai** đồng xu cùng lúc, có người nghĩ chỉ có $$3$$ kết quả ("cả hai Sấp", "cả hai Ngửa", "một Sấp một Ngửa") rồi kết luận mỗi trường hợp có khả năng như nhau — đó là một cái bẫy kinh điển! Vì "một Sấp một Ngửa" xảy ra theo $$2$$ cách khác nhau (`SN` và `NS`). Viết đúng **không gian mẫu $$\Omega$$** sẽ giúp ta không bao giờ đếm thiếu hay đánh giá sai khả năng như vậy.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết **phép thử ngẫu nhiên** và viết đúng **không gian mẫu $$\Omega$$** bằng cách liệt kê, lập bảng $$2$$ chiều hoặc vẽ sơ đồ hình cây;
- đếm chính xác số phần tử $$n(\Omega)$$ của không gian mẫu trong phép thử $$1$$ bước hoặc $$2$$ bước;
- mô tả mỗi biến cố $$A$$ dưới dạng một tập con của $$\Omega$$ và xác định tập các kết quả thuận lợi cho $$A$$.

</div>

## Bài toán mở đầu

Vào thế kỉ XVII, các tay chơi ở Pháp thường tranh cãi về trò chơi tung đồng thời hai đồng xu giống hệt nhau: người đặt cửa *"Hai mặt giống nhau"*, người đặt cửa *"Một Sấp, một Ngửa"*. Thoạt nhìn, có $$3$$ tình huống: hai Sấp, hai Ngửa, hoặc một Sấp – một Ngửa. Người đặt cửa *"Hai mặt giống nhau"* cho rằng cửa của mình chiếm $$2$$ trong $$3$$ tình huống nên có lợi thế hơn hẳn!

**Câu hỏi:** Nếu đánh dấu hai đồng xu là đồng xu thứ nhất và đồng xu thứ hai (hoặc tung lần lượt từng đồng xu), thực chất có tất cả bao nhiêu kết quả? Cửa *"Hai mặt giống nhau"* có thực sự chiếm ưu thế hơn cửa *"Một Sấp, một Ngửa"* không?

## Trực giác và Khám phá

Để không bị đánh lừa bởi vẻ ngoài giống hệt nhau của hai đồng xu, hãy hình dung ta sơn đồng xu thứ nhất màu **đỏ** và đồng xu thứ hai màu **xanh**, rồi ghi lại kết quả theo cặp `(Đỏ, Xanh)`:
- Đồng xu Đỏ ra Sấp, đồng xu Xanh ra Sấp $$\to$$ `(S, S)`.
- Đồng xu Đỏ ra Sấp, đồng xu Xanh ra Ngửa $$\to$$ `(S, N)`.
- Đồng xu Đỏ ra Ngửa, đồng xu Xanh ra Sấp $$\to$$ `(N, S)`.
- Đồng xu Đỏ ra Ngửa, đồng xu Xanh ra Ngửa $$\to$$ `(N, N)`.

Rõ ràng `(S, N)` và `(N, S)` là **hai kết quả hoàn toàn phân biệt**! Như vậy có tới $$4$$ kết quả có khả năng xảy ra như nhau:
- Cửa *"Hai mặt giống nhau"* gồm $$2$$ kết quả: `(S, S)` và `(N, N)`.
- Cửa *"Một Sấp, một Ngửa"* cũng gồm $$2$$ kết quả: `(S, N)` và `(N, S)`.

Hai cửa thực chất **công bằng tuyệt đối** ($$2$$ kết quả so với $$2$$ kết quả)! Nguyên tắc vàng ở đây là: khi viết không gian mẫu cho phép thử nhiều bước hoặc nhiều vật, ta phải **liệt kê sao cho các kết quả có cùng khả năng xảy ra**, bằng cách gắn nhãn phân biệt hoặc dùng **bảng $$2$$ chiều / sơ đồ hình cây**.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phép thử ngẫu nhiên và không gian mẫu).**
- **Phép thử ngẫu nhiên** (gọi tắt là phép thử) là một hoạt động mà ta không thể biết trước được kết quả của nó, nhưng biết được tất cả các kết quả có thể xảy ra.
- Tập hợp tất cả các kết quả có thể xảy ra của một phép thử ngẫu nhiên được gọi là **không gian mẫu** của phép thử đó, kí hiệu là $$\Omega$$ (đọc là *Ô-mê-ga*). Số phần tử của $$\Omega$$ kí hiệu là $$n(\Omega)$$.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Biến cố và kết quả thuận lợi).**
- Mỗi **biến cố** $$A$$ gắn với phép thử được mô tả bởi một **tập con** của không gian mẫu $$\Omega$$ ($$A \subset \Omega$$).
- Các phần tử thuộc tập $$A$$ gọi là các **kết quả thuận lợi** cho biến cố $$A$$, số phần tử của tập $$A$$ kí hiệu là $$n(A)$$.
- Nếu biến cố $$A$$ là tập rỗng ($$\varnothing$$), đó là **biến cố không thể**; nếu $$A = \Omega$$, đó là **biến cố chắc chắn**.
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Ba công cụ viết không gian mẫu không bỏ sót).**
1. **Liệt kê trực tiếp:** Dùng cho phép thử đơn giản, ít kết quả (tung $$1$$ xúc xắc, rút $$1$$ tấm thẻ).
2. **Lập bảng $$2$$ chiều:** Dùng cho phép thử gồm $$2$$ giai đoạn hoặc $$2$$ vật độc lập (gieo $$2$$ con xúc xắc, quay $$1$$ vòng quay và tung $$1$$ đồng xu). Nếu bước 1 có $$m$$ kết quả và bước 2 có $$n$$ kết quả thì $$n(\Omega) = m \cdot n$$.
3. **Vẽ sơ đồ hình cây:** Dùng khi các nhánh ở bước sau phụ thuộc vào bước trước (ví dụ rút $$2$$ thẻ *không hoàn lại* — thẻ rút lần 1 không còn để rút lần 2).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Gộp `(S, N)` và `(N, S)` thành một phần tử:** Khi tung $$2$$ đồng xu hay gieo $$2$$ xúc xắc, luôn phân biệt kết quả của vật 1 và vật 2 theo cặp có thứ tự $$(a; b)$$, nếu không các phần tử sẽ không còn đồng khả năng.
2. **Nhầm rút "có hoàn lại" và "không hoàn lại":** Khi rút liên tiếp $$2$$ thẻ từ $$4$$ thẻ $$\{1; 2; 3; 4\}$$:
   - Nếu **có hoàn lại** (trả thẻ lại trước khi rút lần 2), có thể gặp $$(2; 2)$$ nên $$n(\Omega) = 4 \cdot 4 = 16$$.
   - Nếu **không hoàn lại** (giữ thẻ ngoài hộp), không thể có hai số giống nhau nên $$n(\Omega) = 4 \cdot 3 = 12$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Tung hai đồng xu cân đối).** Tung hai đồng xu cân đối (đồng xu 1 và đồng xu 2). Viết không gian mẫu $$\Omega$$ và tập hợp các kết quả thuận lợi cho biến cố $$A$$: *"Có ít nhất một mặt Ngửa"*.

- Không gian mẫu gồm $$4$$ cặp kết quả đồng khả năng:
  $$\Omega = \{\text{SS}, \text{SN}, \text{NS}, \text{NN}\} \implies n(\Omega) = 4.$$
- Biến cố $$A$$ gồm các kết quả có $$1$$ mặt Ngửa hoặc $$2$$ mặt Ngửa:
  $$A = \{\text{SN}, \text{NS}, \text{NN}\} \implies n(A) = 3.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Lập bảng $$2$$ chiều cho hai phép thử độc lập).** Quay một vòng quay may mắn chia $$4$$ phần đều nhau ghi các số $$1, 2, 3, 4$$, đồng thời tung một đồng xu cân đối (mặt `S`, mặt `N`). Viết không gian mẫu $$\Omega$$ và tập kết quả của biến cố $$B$$: *"Vòng quay dừng ở số chẵn và đồng xu ra mặt Ngửa"*.

Lập bảng $$2$$ chiều với hàng là mặt đồng xu, cột là số trên vòng quay:

| Đồng xu \ Vòng quay | $$1$$ | $$2$$ | $$3$$ | $$4$$ |
| :--- | :---: | :---: | :---: | :---: |
| **`S`** | `(S; 1)` | `(S; 2)` | `(S; 3)` | `(S; 4)` |
| **`N`** | `(N; 1)` | `(N; 2)` | `(N; 3)` | `(N; 4)` |

- Không gian mẫu $$\Omega$$ có $$n(\Omega) = 2 \cdot 4 = 8$$ phần tử.
- Biến cố $$B = \{\text{(N; 2)}, \text{(N; 4)}\}$$ nên $$n(B) = 2$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Rút thẻ không hoàn lại theo thứ tự).** Một hộp có $$3$$ tấm thẻ ghi số $$1, 2, 3$$. Rút ngẫu nhiên lần lượt từng thẻ (không trả lại hộp) để ghép thành một số tự nhiên có $$2$$ chữ số (chữ số đầu là thẻ rút lần 1, chữ số sau là thẻ rút lần 2). Viết không gian mẫu $$\Omega$$ và tìm tập kết quả của biến cố $$C$$: *"Số tạo thành lớn hơn $$20$$"*.

- Vẽ nhánh cho thẻ rút lần 1 ($$3$$ nhánh: $$1, 2, 3$$); mỗi nhánh đó nối tiếp với $$2$$ thẻ còn lại cho lần 2:
  $$\Omega = \{12; 13; 21; 23; 31; 32\} \implies n(\Omega) = 3 \cdot 2 = 6.$$
- Các số lớn hơn $$20$$ là $$C = \{21; 23; 31; 32\}$$, suy ra $$n(C) = 4$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Rút đồng thời hai thẻ không phân biệt thứ tự).** Vẫn hộp gồm $$3$$ tấm thẻ ghi số $$1, 2, 3$$ như Ví dụ 3, nhưng lần này ta **lấy ngẫu nhiên đồng thời $$2$$ thẻ** (chỉ quan tâm xem đó là cặp số nào, không xét thứ tự trước sau). Viết không gian mẫu $$\Omega$$ và tập kết quả thuận lợi cho biến cố $$D$$: *"Tổng hai số trên hai thẻ là số lẻ"*.

- Vì lấy đồng thời và không phân biệt thứ tự nên cặp $$\{1; 2\}$$ và $$\{2; 1\}$$ là một. Không gian mẫu gồm $$3$$ cặp:
  $$\Omega = \{\{1; 2\}; \{1; 3\}; \{2; 3\}\} \implies n(\Omega) = 3.$$
- Tổng của từng cặp: $$1 + 2 = 3$$ (lẻ), $$1 + 3 = 4$$ (chẵn), $$2 + 3 = 5$$ (lẻ).
- Vậy $$D = \{\{1; 2\}; \{2; 3\}\}$$ và $$n(D) = 2$$.
</div>

## Ứng dụng

Việc mô tả chính xác không gian mẫu $$\Omega$$ là bước nền tảng của mọi mô hình dự báo rủi ro và ra quyết định:
- **Kiểm thử phần mềm và bảo mật:** Khi sinh mã PIN gồm $$2$$ chữ số hoặc kiểm tra các tổ hợp đầu vào (ví dụ kết hợp trình duyệt và hệ điều hành), kĩ sư lập bảng $$2$$ chiều để bảo đảm không bỏ sót trường hợp kiểm thử nào.
- **Trò chơi và thiết kế cơ chế thưởng:** Tính toán cân bằng giữa các cửa đặt trong trò chơi dân gian (như bầu cua, tung đồng xu, gieo xúc xắc) dựa hoàn toàn vào việc đếm đúng $$n(\Omega)$$ và $$n(A)$$.
- **Di truyền học (bảng Punnett):** Khi lai hai cá thể có kiểu gen `Aa`, sinh học dùng bảng $$2$$ chiều hệt như bảng tung $$2$$ đồng xu để liệt kê không gian mẫu $$4$$ tổ hợp `{AA, Aa, aA, aa}` và dự đoán tỉ lệ kiểu hình đời con.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa không gian mẫu 7 ngày trong tuần và biến cố cuối tuần]({{ site.baseurl }}/public/images/chapter44/ex_33_03_week_sample.svg)

**Bài 1.** Chọn ngẫu nhiên một ngày trong tuần (từ Thứ Hai đến Chủ Nhật). Viết không gian mẫu $$\Omega$$ và tập hợp các kết quả thuận lợi cho biến cố $$A$$: *"Ngày được chọn là ngày cuối tuần (Thứ Bảy hoặc Chủ Nhật)"*.

<details markdown="1">
<summary>Đáp án</summary>

$$\Omega = \{\text{Thứ Hai; Thứ Ba; Thứ Tư; Thứ Năm; Thứ Sáu; Thứ Bảy; Chủ Nhật}\}$$ ($$n(\Omega) = 7$$).
$$A = \{\text{Thứ Bảy; Chủ Nhật}\}$$ ($$n(A) = 2$$).

</details>

### Bậc 2: Hiểu khái niệm

**Bài 2.** Bạn An tung $$1$$ đồng xu cân đối $$3$$ lần liên tiếp và ghi lại dãy chữ cái (ví dụ `SNS`). Không gian mẫu $$\Omega$$ có bao nhiêu phần tử? Hãy liệt kê đầy đủ tập hợp $$\Omega$$.

<details markdown="1">
<summary>Đáp án</summary>

Mỗi lần tung có $$2$$ khả năng (`S` hoặc `N`), nên $$n(\Omega) = 2 \cdot 2 \cdot 2 = 8$$ phần tử:
$$\Omega = \{\text{SSS; SSN; SNS; SNN; NSS; NSN; NNS; NNN}\}.$$

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 3.** Một túi đựng $$4$$ viên bi giống hệt nhau về kích thước, gồm $$2$$ bi đỏ ($$\text{Đ}_1, \text{Đ}_2$$) và $$2$$ bi xanh ($$\text{X}_1, \text{X}_2$$). Lấy ngẫu nhiên đồng thời $$2$$ viên bi từ túi.
a) Viết không gian mẫu $$\Omega$$ của phép thử trên.
b) Xác định tập hợp các kết quả thuận lợi cho biến cố $$M$$: *"Hai viên bi lấy ra khác màu"*.

<details markdown="1">
<summary>Đáp án</summary>

a) Vì lấy đồng thời $$2$$ viên bi từ $$4$$ viên phân biệt $$\text{Đ}_1, \text{Đ}_2, \text{X}_1, \text{X}_2$$, không gian mẫu có $$6$$ cặp:
$$\Omega = \{\{\text{Đ}_1; \text{Đ}_2\}, \{\text{Đ}_1; \text{X}_1\}, \{\text{Đ}_1; \text{X}_2\}, \{\text{Đ}_2; \text{X}_1\}, \{\text{Đ}_2; \text{X}_2\}, \{\text{X}_1; \text{X}_2\}\} \implies n(\Omega) = 6.$$

b) Các cặp gồm $$1$$ đỏ và $$1$$ xanh là:
$$M = \{\{\text{Đ}_1; \text{X}_1\}, \{\text{Đ}_1; \text{X}_2\}, \{\text{Đ}_2; \text{X}_1\}, \{\text{Đ}_2; \text{X}_2\}\} \implies n(M) = 4.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 4.** Trong Ví dụ 4 (lấy đồng thời $$2$$ thẻ từ $$\{1; 2; 3\}$$), nếu một bạn viết không gian mẫu của *"Tổng hai số ghi trên hai thẻ"* là $$\Omega' = \{3; 4; 5\}$$ thì $$\Omega'$$ có hợp lệ để sau này tính xác suất bằng công thức $$\dfrac{n(A)}{n(\Omega)}$$ hay không? Tại sao?

<details markdown="1">
<summary>Đáp án</summary>

Dù $$\{3; 4; 5\}$$ liệt kê đủ các giá trị tổng có thể, nhưng $$\Omega'$$ **vẫn hợp lệ** trong bài này vì tình cờ cả $$3$$ tổng ($$1+2=3$$, $$1+3=4$$, $$2+3=5$$) đều chỉ xuất hiện đúng $$1$$ lần nên vẫn đồng khả năng!
Tuy nhiên, nếu hộp có $$4$$ thẻ $$\{1; 2; 3; 4\}$$ thì cách viết tổng lại **sai** ngay lập tức, vì tổng $$5$$ xuất hiện tới $$2$$ lần ($$1+4$$ và $$2+3$$) trong khi tổng $$3$$ chỉ xuất hiện $$1$$ lần ($$1+2$$). Do đó, thói quen chuẩn xác nhất luôn là liệt kê từng **cặp thẻ** trong $$\Omega$$.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 5.** Nếu gieo đồng thời $$3$$ con xúc xắc cân đối, không gian mẫu $$\Omega$$ có bao nhiêu phần tử? Hãy tìm cách lập luận để đếm số bộ ba $$(a; b; c)$$ có tổng $$a + b + c = 5$$ mà không cần viết ra toàn bộ hàng trăm phần tử của $$\Omega$$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Gieo một con xúc xắc cân đối một lần. Viết không gian mẫu $$\Omega$$ và tập kết quả của biến cố *"Số chấm chia hết cho $$2$$"*.

<details markdown="1">
<summary>Đáp án</summary>

$$\Omega = \{1; 2; 3; 4; 5; 6\}$$ ($$n(\Omega) = 6$$). Biến cố $$E = \{2; 4; 6\}$$.

</details>

**Bài tập 2 (Thông hiểu).** Hộp thứ nhất đựng $$2$$ thẻ ghi số $$1, 2$$; hộp thứ hai đựng $$3$$ thẻ ghi số $$3, 4, 5$$. Rút ngẫu nhiên mỗi hộp $$1$$ thẻ. Viết không gian mẫu $$\Omega$$ và tính số phần tử $$n(\Omega)$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\Omega = \{(1;3), (1;4), (1;5), (2;3), (2;4), (2;5)\}$$. Tổng cộng $$n(\Omega) = 2 \cdot 3 = 6$$ phần tử.

</details>

**Bài tập 3 (Vận dụng).** Gieo đồng thời $$2$$ con xúc xắc cân đối. Không gian mẫu $$\Omega$$ có bao nhiêu phần tử? Có bao nhiêu kết quả mà tổng số chấm trên hai mặt bằng $$7$$?

<details markdown="1">
<summary>Đáp án</summary>

Mỗi con xúc xắc có $$6$$ mặt, nên bảng kết quả $$(i; j)$$ có $$n(\Omega) = 6 \cdot 6 = 36$$ phần tử.
Các cặp có tổng bằng $$7$$: $$(1;6), (2;5), (3;4), (4;3), (5;2), (6;1)$$ $$\to$$ có **$$6$$ kết quả**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Không gian mẫu $$\Omega$$:** Tập hợp tất cả các kết quả có thể xảy ra của một phép thử ngẫu nhiên.
- **Biến cố $$A$$:** Một tập con của $$\Omega$$; mỗi phần tử của $$A$$ là một kết quả thuận lợi cho $$A$$.
- **Kĩ thuật đếm:** Dùng liệt kê trực tiếp, **bảng $$2$$ chiều** ($$n(\Omega) = m \cdot n$$) hoặc **sơ đồ cây**; luôn phân biệt thứ tự khi tung/rút hai vật khác nhau để bảo đảm các kết quả đồng khả năng.
</div>
