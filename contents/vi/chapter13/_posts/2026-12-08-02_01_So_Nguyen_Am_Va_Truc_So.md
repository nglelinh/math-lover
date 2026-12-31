---
layout: post
title: "Số nguyên âm và trục số"
chapter: '13'
order: 1
lang: vi
categories:
- chapter13
lesson_type: required
excerpt: "Số nguyên âm trong thực tế (nhiệt độ, độ cao, công nợ), tập hợp số nguyên Z và cách so sánh trên trục số."
---

Trên bản tin thời tiết mùa đông, Hà Nội $$14^\circ\text{C}$$, Sa Pa $$2^\circ\text{C}$$, còn đỉnh Fansipan xuống tới $$-3^\circ\text{C}$$. Dấu "$$-$$" trước số $$3$$ cho biết nhiệt độ đang nằm **dưới $$0^\circ\text{C}$$** đúng $$3$$ độ. Để đo những đại lượng có hai chiều ngược nhau như nhiệt độ trên/dưới $$0^\circ\text{C}$$, độ cao trên/dưới mực nước biển hay tiền lãi/lỗ, tập hợp số tự nhiên $$\mathbb{N}$$ không còn đủ nữa — ta cần mở rộng sang **số nguyên âm**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- đọc, viết và nêu được ý nghĩa thực tế của số nguyên âm;
- nhận biết tập hợp số nguyên $$\mathbb{Z}$$ và biểu diễn được các số nguyên trên trục số;
- nhận biết được số đối của một số nguyên;
- so sánh được hai số nguyên dựa vào trục số hoặc phần số tự nhiên.

</div>

## Bài toán mở đầu

Vào thế kỉ II trước Công nguyên, các nhà toán học Trung Hoa cổ đại khi ghi chép sổ sách thu chi đã dùng **que tính màu đỏ** để biểu thị số tiền thu vào (lãi) và **que tính màu đen** để biểu thị số tiền chi ra hoặc còn nợ (lỗ). Ngày nay, thay vì dùng hai màu mực khác nhau, ta chỉ cần gắn thêm dấu "$$-$$" trước các con số mang ý nghĩa ngược chiều với chiều dương quy ước.

Hãy tưởng tượng một tàu khảo sát đại dương đang thả thiết bị đo đạc tại khu vực Thái Bình Dương: trực thăng bay ở độ cao $$1\,200\text{ m}$$ trên mực nước biển, mặt boong tàu ở độ cao $$15\text{ m}$$ trên mực nước biển, còn robot lặn đang thám hiểm ở độ sâu $$3\,500\text{ m}$$ dưới mực nước biển.

**Câu hỏi:** Nếu chọn mực nước biển làm mốc $$0\text{ m}$$, làm thế nào để ghi ngắn gọn độ cao của trực thăng, mặt boong tàu và robot lặn bằng một loại số thống nhất, đồng thời sắp xếp được vị trí của chúng từ thấp nhất đến cao nhất?

## Trực giác và Khám phá

Trong đời sống, rất nhiều đại lượng tự nhiên xuất hiện theo **hai chiều đối lập** xoay quanh một mốc $$0$$:

- **Nhiệt độ:** trên $$0^\circ\text{C}$$ (nóng, ấm) và dưới $$0^\circ\text{C}$$ (lạnh giá).
- **Độ cao địa lí:** trên mực nước biển (núi cao) và dưới mực nước biển (đáy đại dương).
- **Tài chính:** tiền có / tiền lãi và tiền nợ / tiền lỗ.
- **Thời gian lịch sử:** năm sau Công nguyên (SCN) và năm trước Công nguyên (TCN).

Nếu ta đặt mốc $$0$$ ở giữa một đường thẳng nằm ngang (gọi là **trục số**), chiều từ trái sang phải là chiều tăng dần (chiều dương), thì các số tự nhiên $$1, 2, 3, \ldots$$ nằm lần lượt về bên phải điểm $$0$$. Khi soi gương sang phía bên trái điểm $$0$$ với cùng khoảng cách, ta thu được các số mới là $$-1, -2, -3, \ldots$$

Điều thú vị nhất khi chuyển sang phía âm là **thứ tự độ lớn bị đảo ngược về mặt trực quan**: $$-10^\circ\text{C}$$ lạnh hơn nhiều so với $$-3^\circ\text{C}$$, và độ sâu $$-3\,500\text{ m}$$ nằm thấp hơn nhiều so với độ sâu $$-100\text{ m}$$. Trên trục số nằm ngang, số $$-10$$ nằm xa về bên trái hơn số $$-3$$, nên $$-10 < -3$$. Quy tắc vàng rất đơn giản: **trên trục số nằm ngang, điểm nào nằm bên trái thì biểu diễn số nhỏ hơn**.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Số nguyên âm và tập hợp $$\mathbb{Z}$$).**
- Các số $$-1, -2, -3, \ldots$$ (đọc là *âm một*, *âm hai*, *âm ba*,... hoặc *trừ một*, *trừ hai*, *trừ ba*,...) được gọi là các **số nguyên âm**.
- Tập hợp gồm các số nguyên âm, số $$0$$ và các số nguyên dương ($$1, 2, 3, \ldots$$) được gọi là tập hợp các **số nguyên**, kí hiệu là $$\mathbb{Z}$$:
  $$\mathbb{Z} = \{\ldots; -3; -2; -1; 0; 1; 2; 3; \ldots\}.$$
- Lưu ý: Số $$0$$ **không** là số nguyên âm và cũng **không** là số nguyên dương.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Trục số và số đối).**
- Trên **trục số nằm ngang**, điểm biểu diễn số $$0$$ gọi là **điểm gốc**, chiều dương hướng từ trái sang phải, chiều âm hướng từ phải sang trái. Khoảng cách giữa hai vạch nguyên liên tiếp gọi là một đơn vị.
- Trên trục số, hai số nằm về hai phía của điểm $$0$$ và cách đều điểm $$0$$ (như $$-4$$ và $$4$$) gọi là hai **số đối nhau**. Số đối của số nguyên $$a$$ kí hiệu là $$-a$$. Số đối của $$0$$ là chính $$0$$.
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc (So sánh hai số nguyên).**
- Trên trục số nằm ngang, nếu điểm $$a$$ nằm bên trái điểm $$b$$ thì $$a < b$$.
- Mọi số nguyên âm đều nhỏ hơn $$0$$; mọi số nguyên dương đều lớn hơn $$0$$; do đó mọi số nguyên âm đều nhỏ hơn mọi số nguyên dương.
- Để so sánh hai số nguyên âm, ta bỏ dấu "$$-$$" để được phần số tự nhiên của mỗi số: số nào có phần số tự nhiên **lớn hơn** thì số nguyên âm đó **nhỏ hơn**.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Nhầm thứ tự hai số nguyên âm:** Nhiều bạn thấy $$15 > 8$$ nên viết nhầm $$-15 > -8$$. Thực tế, trên trục số $$-15$$ nằm bên trái $$-8$$ nên $$-15 < -8$$.
2. **Hiểu nhầm kí hiệu $$-a$$:** Không phải lúc nào $$-a$$ cũng là số âm! Kí hiệu $$-a$$ chỉ có nghĩa là **số đối của $$a$$**. Chẳng hạn nếu $$a = -5$$ thì $$-a = -(-5) = 5$$ là số nguyên dương.
3. **Quên số $$0$$:** Tập $$\mathbb{Z}$$ không chỉ có số nguyên âm và số nguyên dương mà còn có số $$0$$ làm ranh giới ở giữa.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Biểu diễn các đại lượng thực tế).** Hãy dùng số nguyên thích hợp để mô tả các thông tin sau:
1. Nhiệt độ ở đỉnh Mẫu Sơn là $$4^\circ\text{C}$$ dưới $$0^\circ\text{C}$$.
2. Ông Nguyễn Văn A nợ ngân hàng $$12\,000\,000$$ đồng.
3. Rãnh Mariana ở Thái Bình Dương sâu $$10\,994\text{ m}$$ dưới mực nước biển.
4. Nhà toán học Archimedes sinh vào năm $$287$$ trước Công nguyên.

**Lời giải.**
1. Dưới $$0^\circ\text{C}$$ viết là $$-4^\circ\text{C}$$.
2. Số tiền nợ viết là $$-12\,000\,000$$ đồng.
3. Độ sâu dưới mực nước biển viết là $$-10\,994\text{ m}$$.
4. Năm trước Công nguyên viết là năm $$-287$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tìm số đối và vị trí trên trục số).**
1. Tìm số đối của các số: $$7$$; $$-12$$; $$0$$; $$-(-9)$$.
2. Trên trục số nằm ngang, điểm $$A$$ biểu diễn số $$-3$$. Nếu di chuyển từ $$A$$ sang phải $$5$$ đơn vị thì đến điểm $$B$$, còn di chuyển từ $$A$$ sang trái $$2$$ đơn vị thì đến điểm $$C$$. Hỏi $$B$$ và $$C$$ biểu diễn các số nguyên nào?

**Lời giải.**
1. Số đối của $$7$$ là $$-7$$; số đối của $$-12$$ là $$12$$; số đối của $$0$$ là $$0$$. Vì $$-(-9) = 9$$ nên số đối của $$-(-9)$$ là $$-9$$.
2. Từ điểm $$-3$$, sang phải $$5$$ đơn vị (tăng $$5$$): đi qua $$-2, -1, 0, 1, 2$$, vậy điểm $$B$$ biểu diễn số $$2$$. Từ điểm $$-3$$, sang trái $$2$$ đơn vị (giảm $$2$$): đi qua $$-4, -5$$, vậy điểm $$C$$ biểu diễn số $$-5$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (So sánh và sắp xếp).**
1. So sánh các cặp số: $$-15$$ và $$-9$$; $$-100$$ và $$1$$; $$0$$ và $$-2026$$.
2. Sắp xếp nhiệt độ trung bình mùa đông của bốn thành phố sau theo thứ tự từ lạnh nhất đến ấm nhất:
   - Seoul: $$-5^\circ\text{C}$$
   - Harbin: $$-18^\circ\text{C}$$
   - Tokyo: $$6^\circ\text{C}$$
   - Moscow: $$-9^\circ\text{C}$$

**Lời giải.**
1. Vì $$15 > 9$$ nên $$-15 < -9$$. Số âm luôn nhỏ hơn số dương nên $$-100 < 1$$. Mọi số âm nhỏ hơn $$0$$ nên $$0 > -2026$$.
2. So sánh các số nguyên: $$-18 < -9 < -5 < 6$$. Vậy thứ tự từ lạnh nhất đến ấm nhất là: Harbin ($$-18^\circ\text{C}$$), Moscow ($$-9^\circ\text{C}$$), Seoul ($$-5^\circ\text{C}$$), Tokyo ($$6^\circ\text{C}$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm các số nguyên thỏa mãn điều kiện kẹp).** Liệt kê tất cả các số nguyên $$x$$ thỏa mãn $$-4 < x \le 2$$.

**Lời giải.**
Trên trục số nằm ngang, các số nguyên nằm bên phải $$-4$$ (không lấy $$-4$$) và nằm bên trái hoặc trùng với $$2$$ (có lấy $$2$$) là:
$$-3;\; -2;\; -1;\; 0;\; 1;\; 2.$$
Vậy $$x \in \{-3; -2; -1; 0; 1; 2\}$$.
</div>

## Ứng dụng

Khái niệm số nguyên âm và trục số xuất hiện dày đặc quanh ta:

- **Khí tượng và Địa lí:** Bản đồ địa hình kết hợp độ cao đỉnh núi (ví dụ Fansipan $$+3\,143\text{ m}$$) và độ sâu thềm lục địa (ví dụ Biển Đông có nơi sâu hơn $$-4\,000\text{ m}$$) trên cùng một trục số thẳng đứng.
- **Kế toán và Tài chính cá nhân:** Khi theo dõi số dư tài khoản ngân hàng hoặc ví điện tử, biến động $$+500\,000$$ đồng là tiền vào và $$-200\,000$$ đồng là tiền chi ra; phép tính số dư thực chất là dịch chuyển trên trục số.
- **Tin học và Lập trình:** Trong nhiều ngôn ngữ lập trình như Python, chỉ số âm được dùng để đếm ngược từ cuối danh sách (`a[-1]` là phần tử cuối cùng), còn trong bảng màu hoặc tọa độ đồ họa, hệ trục số âm dương giúp định vị đối xứng qua tâm màn hình.

| Lĩnh vực | Mốc $$0$$ quy ước | Chiều dương ($$+$$) | Chiều âm ($$-$$) |
| :--- | :--- | :--- | :--- |
| Nhiệt độ (độ C) | Điểm nước đóng băng ($$0^\circ\text{C}$$) | Trên $$0^\circ\text{C}$$ | Dưới $$0^\circ\text{C}$$ |
| Địa lí | Mực nước biển ($$0\text{ m}$$) | Độ cao đất liền, đỉnh núi | Độ sâu dưới mặt biển |
| Tài chính | Không có tiền và không nợ | Tiền lãi, tiền gửi vào | Tiền lỗ, tiền nợ |
| Lịch sử | Năm Công nguyên bắt đầu | Năm sau Công nguyên (SCN) | Năm trước Công nguyên (TCN) |

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa tập số nguyên Z và vị trí trên trục số]({{ site.baseurl }}/public/images/chapter13/ex_02_01_integers_line.svg)

**Bài 1.** Điền kí hiệu $$\in$$ hoặc $$\notin$$ thích hợp vào chỗ trống:
a) $$-7 \;\ldots\; \mathbb{N}$$
b) $$-7 \;\ldots\; \mathbb{Z}$$
c) $$0 \;\ldots\; \mathbb{Z}$$
d) $$15 \;\ldots\; \mathbb{Z}$$

<details markdown="1">
<summary>Đáp án</summary>

a) $$-7 \notin \mathbb{N}$$ (vì $$\mathbb{N}$$ chỉ gồm các số tự nhiên từ $$0$$ trở lên).
b) $$-7 \in \mathbb{Z}$$.
c) $$0 \in \mathbb{Z}$$.
d) $$15 \in \mathbb{Z}$$.

</details>

**Bài 2.** Điền dấu $$<$$, $$>$$, $$=$$ thích hợp:
a) $$-24 \;\ldots\; -19$$
b) $$0 \;\ldots\; -5$$
c) $$-(-12) \;\ldots\; 12$$
d) $$-999 \;\ldots\; 1$$

<details markdown="1">
<summary>Đáp án</summary>

a) $$-24 < -19$$
b) $$0 > -5$$
c) $$-(-12) = 12$$
d) $$-999 < 1$$

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Liệt kê tất cả các số nguyên $$x$$ thỏa mãn:
a) $$-5 \le x < 0$$
b) $$-2 < x < 3$$

<details markdown="1">
<summary>Đáp án</summary>

a) $$x \in \{-5; -4; -3; -2; -1\}$$.
b) $$x \in \{-1; 0; 1; 2\}$$.

</details>

**Bài 4.** Một tòa nhà có $$15$$ tầng nổi (từ tầng $$1$$ đến tầng $$15$$), tầng trệt đánh số $$0$$, và $$3$$ tầng hầm đánh số $$-1, -2, -3$$. Bạn Minh đang ở tầng hầm $$-2$$, đi thang máy lên $$6$$ tầng. Hỏi bạn Minh dừng ở tầng nào?

<details markdown="1">
<summary>Đáp án</summary>

Từ tầng $$-2$$ đi lên $$6$$ tầng lần lượt qua $$-1, 0, 1, 2, 3, 4$$. Vậy bạn Minh dừng ở tầng $$4$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Tìm quy luật và viết $$3$$ số tiếp theo của dãy số: $$5;\; 2;\; -1;\; -4;\; \ldots$$

<details markdown="1">
<summary>Đáp án</summary>

Mỗi số đứng sau kém số đứng trước đúng $$3$$ đơn vị (lùi $$3$$ bước về bên trái trên trục số):
$$-4$$ lùi $$3$$ bước là $$-7$$; $$-7$$ lùi $$3$$ bước là $$-10$$; $$-10$$ lùi $$3$$ bước là $$-13$$.
Vậy $$3$$ số tiếp theo là $$-7;\; -10;\; -13$$.

</details>

**Bài 6.** Cho hai số nguyên $$a$$ và $$b$$ thỏa mãn $$a < b$$. Hãy giải thích trên trục số vì sao số đối của $$a$$ luôn lớn hơn số đối của $$b$$ (tức là $$-a > -b$$).

<details markdown="1">
<summary>Đáp án</summary>

Trên trục số nằm ngang, phép lấy số đối giống như soi gương toàn bộ trục số qua điểm gốc $$0$$: mọi điểm bên trái sẽ lật sang bên phải và ngược lại. Vì $$a < b$$ nên $$a$$ nằm bên trái $$b$$; sau khi lật qua điểm $$0$$, điểm $$-a$$ sẽ nằm bên phải điểm $$-b$$, suy ra $$-a > -b$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Khi so sánh $$-15$$ và $$-8$$, bạn An lập luận: *"Vì $$15 > 8$$ nên $$-15 > -8$$"*. Theo em, bạn An đúng hay sai? Hãy dùng nhiệt độ hoặc tiền nợ để giải thích giúp bạn An hiểu rõ chỗ nhầm.

<details markdown="1">
<summary>Đáp án</summary>

Bạn An lập luận sai. Với hai số nguyên âm, số nào có phần số tự nhiên lớn hơn thì nhỏ hơn, nên $$-15 < -8$$.
Giải thích bằng thực tế: Nhiệt độ $$-15^\circ\text{C}$$ lạnh hơn (thấp hơn) $$-8^\circ\text{C}$$; hoặc người nợ $$15$$ triệu đồng có tài sản ròng ít hơn người chỉ nợ $$8$$ triệu đồng.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8.** Trong lịch sử nhân loại, lịch Gregory hiện đại chuyển thẳng từ năm $$1$$ TCN sang năm $$1$$ SCN mà **không có năm $$0$$**. Theo em, điều gì xảy ra nếu ta tính tuổi của một người sinh năm $$10$$ TCN và mất năm $$10$$ SCN bằng cách lấy $$10 - (-10)$$? Hãy thử tìm hiểu vì sao các nhà thiên văn học lại quy ước có thêm "năm $$0$$" khi tính toán quỹ đạo sao!

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Viết số đối của các số: $$15$$, $$-8$$, $$0$$, $$-2026$$.

<details markdown="1">
<summary>Đáp án</summary>

Lần lượt là: $$-15$$, $$8$$, $$0$$, $$2026$$.

</details>

**Bài tập 2 (Thông hiểu).** Sắp xếp các số sau theo thứ tự tăng dần: $$3, -5, 0, -1, 7, -12$$.

<details markdown="1">
<summary>Đáp án</summary>

$$-12 < -5 < -1 < 0 < 3 < 7$$.

</details>

**Bài tập 3 (Vận dụng).** Nhà toán học Euclid sinh khoảng năm $$-325$$ (tức $$325$$ TCN) và mất khoảng năm $$-265$$. Hỏi ông hưởng thọ khoảng bao nhiêu tuổi?

<details markdown="1">
<summary>Đáp án</summary>

Từ $$-325$$ đến $$-265$$ cách nhau $$325 - 265 = 60$$ năm. Ông hưởng thọ khoảng $$60$$ tuổi.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $$\mathbb{Z} = \{\ldots; -2; -1; 0; 1; 2; \ldots\}$$ mở rộng $$\mathbb{N}$$ về phía âm; số $$0$$ không âm cũng không dương.
- Hai số nằm về hai phía của điểm $$0$$ và cách đều $$0$$ trên trục số gọi là hai số đối nhau; số đối của $$a$$ là $$-a$$.
- Trên trục số nằm ngang, số bên trái luôn nhỏ hơn số bên phải; với hai số nguyên âm, phần số tự nhiên càng lớn thì số đó càng nhỏ.
</div>
