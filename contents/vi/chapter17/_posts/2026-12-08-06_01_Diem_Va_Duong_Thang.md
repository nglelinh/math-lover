---
layout: post
title: "Điểm và đường thẳng"
chapter: '17'
order: 1
lang: vi
categories:
- chapter17
lesson_type: required
excerpt: "Khái niệm điểm, đường thẳng, quan hệ thuộc, ba điểm thẳng hàng và vị trí tương đối của hai đường thẳng."
---

Mọi hình vẽ trong hình học — từ bản đồ giao thông, khung cầu dây văng đến màn hình đồ hoạ — đều bắt đầu từ hai thành phần cơ bản đơn giản nhất: **điểm** (chỉ vị trí) và **đường thẳng** (chỉ phương hướng kéo dài vô tận).

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- dùng đúng kí hiệu điểm thuộc đường thẳng ($$A \in d$$) và không thuộc đường thẳng ($$B \notin d$$);
- nhận biết ba điểm thẳng hàng, xác định điểm nằm giữa, hai điểm nằm cùng phía hoặc khác phía;
- phân biệt ba vị trí tương đối của hai đường thẳng: cắt nhau, song song và trùng nhau;
- đếm số đường thẳng tạo bởi nhiều điểm và số giao điểm của các đường thẳng cắt nhau.

</div>

## Bài toán mở đầu

Khi thiết kế một tuyến đường sắt cao tốc mới trên bản đồ, các kĩ sư đánh dấu hai nhà ga chính là $$A$$ và $$B$$. Để tàu chạy êm và tiết kiệm thời gian nhất, đoạn đường nối giữa hai ga cần đi theo một hướng thẳng tắp. Lúc này, một kĩ sư trẻ đặt câu hỏi: nếu giữ cố định vị trí hai ga $$A$$ và $$B$$, có thể vạch ra được bao nhiêu tuyến đường thẳng khác nhau đi qua đồng thời cả hai ga đó? Và nếu có thêm một trạm dừng $$C$$, liệu tuyến đường thẳng nối $$A$$ và $$B$$ có chắc chắn đi qua $$C$$ hay không?

Hơn $$2\,300$$ năm trước, nhà toán học Hy Lạp cổ đại Euclid cũng bắt đầu bộ sách *Cơ sở* (*Elements*) nổi tiếng bằng chính những câu hỏi tưởng chừng hiển nhiên như vậy về điểm và đường thẳng.

**Câu hỏi:** Qua hai điểm phân biệt $$A$$ và $$B$$ vẽ được bao nhiêu đường thẳng, và khi nào ba điểm $$A, B, C$$ cùng nằm trên một đường thẳng?

## Trực giác và Khám phá

Trong thực tế, ta không thể "nhìn thấy" một điểm toán học thật sự (vì điểm không có kích thước, không có chiều dài hay bề rộng) hay một đường thẳng toán học thật sự (vì đường thẳng kéo dài mãi về cả hai phía và không có bề dày). Thay vào đó, ta dùng các hình ảnh quen thuộc để hình dung:

- Một **điểm** giống như đầu mũi kim chạm nhẹ lên trang giấy hoặc một ngôi sao nhỏ xíu trên bầu trời đêm. Ta đặt tên điểm bằng chữ cái in hoa: $$A, B, C, M, N, \ldots$$
- Một **đường thẳng** giống như một sợi chỉ căng thật thẳng hoặc mép thước kẻ kéo dài mãi về hai phía không bao giờ dừng lại. Ta đặt tên đường thẳng bằng chữ cái in thường: $$a, b, d, m, \ldots$$

**Vì sao qua hai điểm chỉ có đúng một đường thẳng?** Hãy thử đóng hai chiếc đinh $$A$$ và $$B$$ lên một tấm bảng gỗ rồi căng một sợi dây đi qua cả hai chiếc đinh. Nếu giữ sợi dây thật thẳng, sợi dây bị "khoá chặt" vào một vị trí duy nhất — bạn không thể xoay hay uốn sợi dây sang một đường thẳng khác mà vẫn đi qua cả $$A$$ và $$B$$ được. Ngược lại, nếu chỉ có **một** chiếc đinh $$A$$, bạn có thể xoay sợi dây theo vô số hướng khác nhau: qua một điểm vẽ được **vô số** đường thẳng!

Từ trực giác này, ta cũng hiểu ngay thế nào là **ba điểm thẳng hàng**: ba cột mốc nằm dọc theo một sợi dây căng thẳng thì thẳng hàng; nếu một cột mốc bị lệch sang bên, sợi dây thẳng nối hai cột kia sẽ không chạm tới nó, khi đó ba điểm **không thẳng hàng**.

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**Tiên đề (Đường thẳng đi qua hai điểm).** Có **một và chỉ một** đường thẳng đi qua hai điểm phân biệt $$A$$ và $$B$$ cho trước. Ta gọi đường thẳng đó là đường thẳng $$AB$$ (hoặc đường thẳng $$BA$$).
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter17/06_01_diem_duong_thang.svg' | relative_url }}" alt="Ba điểm thẳng hàng trên đường thẳng d" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

Khi xét mối quan hệ giữa một điểm và một đường thẳng $$d$$:
- Nếu điểm $$A$$ nằm trên đường thẳng $$d$$, ta nói điểm $$A$$ **thuộc** đường thẳng $$d$$ (hoặc đường thẳng $$d$$ đi qua $$A$$), kí hiệu là $$A \in d$$.
- Nếu điểm $$B$$ không nằm trên đường thẳng $$d$$, ta nói điểm $$B$$ **không thuộc** đường thẳng $$d$$ (hoặc đường thẳng $$d$$ không đi qua $$B$$), kí hiệu là $$B \notin d$$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Ba điểm thẳng hàng).** Ba điểm được gọi là **thẳng hàng** khi chúng cùng nằm trên một đường thẳng. Nếu không có đường thẳng nào chứa cả ba điểm đó, ta nói ba điểm **không thẳng hàng**.
</div>

<div class="textbook-statement" markdown="1">
**Tính chất 1 (Điểm nằm giữa).** Trong ba điểm thẳng hàng, có **một và chỉ một điểm nằm giữa** hai điểm còn lại.
</div>

Cụ thể, nếu ba điểm $$A, B, C$$ thẳng hàng theo thứ tự đó (điểm $$B$$ nằm giữa $$A$$ và $$C$$), ta còn nói:
- hai điểm $$A$$ và $$B$$ nằm **cùng phía** đối với điểm $$C$$ (tương tự, $$B$$ và $$C$$ nằm cùng phía đối với $$A$$);
- hai điểm $$A$$ và $$C$$ nằm **khác phía** đối với điểm $$B$$.

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Vị trí tương đối của hai đường thẳng).** Xét hai đường thẳng trên cùng một mặt phẳng:

- Nếu hai đường thẳng chỉ có **một điểm chung** $$O$$, ta nói chúng **cắt nhau** và $$O$$ gọi là **giao điểm** của hai đường thẳng đó.
- Nếu hai đường thẳng **không có điểm chung** nào (dù kéo dài mãi về hai phía), ta nói chúng **song song** với nhau, kí hiệu $$a \parallel b$$.
- Nếu hai đường thẳng có từ **hai điểm chung phân biệt** trở lên, theo tiên đề đường thẳng đi qua hai điểm, chúng **trùng nhau** (mọi điểm của đường thẳng này đều thuộc đường thẳng kia).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý lỗi sai thường gặp!**
1. Khi vẽ hình, nhiều bạn tưởng hai đường thẳng chưa chạm nhau trên giấy thì chúng song song. Thực tế, đường thẳng kéo dài **vô tận** về hai phía; nếu hai đường thẳng hơi nghiêng vào nhau, khi kéo dài ra chúng vẫn sẽ **cắt nhau**!
2. Nếu đề bài chỉ nói "cho hai đường thẳng $$a$$ và $$b$$" mà không nói "phân biệt", chúng có thể rơi vào trường hợp **trùng nhau** ($$a \equiv b$$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đếm đường thẳng khi có ba điểm thẳng hàng).** Trên đường thẳng $$d$$ lấy ba điểm $$M, N, P$$ theo thứ tự từ trái sang phải, và lấy thêm một điểm $$Q \notin d$$.
a) Nêu quan hệ vị trí của $$M, N, P$$.
b) Kể tên tất cả các đường thẳng phân biệt đi qua ít nhất hai trong bốn điểm $$M, N, P, Q$$.

**Lời giải.**
a) Ba điểm $$M, N, P$$ cùng thuộc đường thẳng $$d$$ nên chúng thẳng hàng. Điểm $$N$$ nằm giữa $$M$$ và $$P$$; hai điểm $$M, N$$ nằm cùng phía đối với $$P$$; hai điểm $$M, P$$ nằm khác phía đối với $$N$$.
b) Vì $$M, N, P$$ cùng nằm trên $$d$$ nên các đường thẳng $$MN$$, $$MP$$, $$NP$$ đều trùng với chính đường thẳng $$d$$ (tính là $$1$$ đường thẳng). Nối điểm $$Q \notin d$$ với từng điểm trên $$d$$, ta được thêm $$3$$ đường thẳng phân biệt là $$QM$$, $$QN$$, $$QP$$.
Vậy có tất cả $$1 + 3 = 4$$ đường thẳng phân biệt là: $$d$$ (tức $$MN$$), $$QM$$, $$QN$$, $$QP$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Đếm số đường thẳng qua $$5$$ điểm).** Cho $$5$$ điểm $$A, B, C, D, E$$ trong đó không có ba điểm nào thẳng hàng. Cứ qua hai điểm vẽ một đường thẳng. Hỏi vẽ được tất cả bao nhiêu đường thẳng phân biệt?

**Lời giải.**
Ta liệt kê một cách có hệ thống để không bị sót hay lặp:
- Từ điểm $$A$$ nối với $$4$$ điểm còn lại được $$4$$ đường thẳng: $$AB, AC, AD, AE$$.
- Từ điểm $$B$$ nối với các điểm chưa xét ($$C, D, E$$) được $$3$$ đường thẳng: $$BC, BD, BE$$.
- Từ điểm $$C$$ nối với $$D, E$$ được $$2$$ đường thẳng: $$CD, CE$$.
- Từ điểm $$D$$ nối với $$E$$ được $$1$$ đường thẳng: $$DE$$.

Tổng số đường thẳng phân biệt vẽ được là:
$$4 + 3 + 2 + 1 = 10\text{ (đường thẳng).}$$
*(Nhận xét nhanh: mỗi trong $$5$$ điểm nối được với $$4$$ điểm còn lại, tạo thành $$5 \cdot 4 = 20$$ cặp có thứ tự; vì đường thẳng $$AB$$ và $$BA$$ là một nên ta chia đôi: $$\dfrac{5 \cdot 4}{2} = 10$$.)*
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Số giao điểm của $$4$$ đường thẳng).** Cho $$4$$ đường thẳng phân biệt đôi một cắt nhau (tức là hai đường thẳng bất kì nào trong $$4$$ đường thẳng đó cũng cắt nhau). Hỏi có nhiều nhất bao nhiêu giao điểm và ít nhất bao nhiêu giao điểm?

**Lời giải.**
- **Trường hợp ít nhất:** Cả $$4$$ đường thẳng cùng đi qua một điểm $$O$$ duy nhất (gọi là đồng quy tại $$O$$). Khi đó chỉ có đúng **$$1$$ giao điểm**.
- **Trường hợp nhiều nhất:** Không có ba đường thẳng nào cùng đi qua một điểm. Cứ $$2$$ đường thẳng cắt nhau cho $$1$$ giao điểm riêng biệt. Từ $$4$$ đường thẳng, số cặp đường thẳng là:
  $$3 + 2 + 1 = \dfrac{4 \cdot 3}{2} = 6\text{ (giao điểm).}$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Vị trí tương đối trên lưới ô vuông).** Quan sát một tấm bảng ô vuông hình chữ nhật $$ABCD$$: hai đường thẳng $$AB$$ và $$CD$$ chứa hai cạnh đối diện nên $$AB \parallel CD$$. Đường thẳng $$AD$$ chứa cạnh bên cắt $$AB$$ tại $$A$$ và cắt $$CD$$ tại $$D$$. Nếu ta lấy điểm $$M$$ nằm trên cạnh $$AB$$, thì đường thẳng $$AM$$ và đường thẳng $$AB$$ **trùng nhau**.
</div>

## Ứng dụng

Khái niệm điểm, đường thẳng và tính chất thẳng hàng xuất hiện khắp nơi trong đời sống:

- **Trồng cây thẳng hàng và ngắm cọc tiêu:** Khi trồng một hàng cây thẳng tắp, người nông dân chỉ cần cắm hai chiếc cọc ở hai đầu hàng làm chuẩn, rồi ngắm sao cho các cây ở giữa che khuất nhau theo đường thẳng nối hai cọc — đó chính là ứng dụng trực tiếp của tiên đề *một đường thẳng đi qua hai điểm* và *ba điểm thẳng hàng*.
- **Bản đồ giao thông và kiến trúc:** Trên bản đồ thành phố, các tuyến phố cắt nhau tại các ngã tư (giao điểm), còn hai làn đường đối diện của một đại lộ được thiết kế song song ($$a \parallel b$$) để đảm bảo an toàn giao thông.
- **Đồ hoạ máy tính:** Mọi hình ảnh 3D trong trò chơi điện tử đều được máy tính dựng từ hàng triệu điểm (đỉnh) nối với nhau bằng các đường thẳng.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Cho $$5$$ điểm $$M, N, P, Q, R$$ không có ba điểm nào thẳng hàng. Vẽ được tất cả bao nhiêu đường thẳng đi qua từng cặp điểm trong $$5$$ điểm đó?
2. Trên đường thẳng $$a$$ lấy ba điểm $$X, Y, Z$$ sao cho $$Y$$ nằm giữa $$X$$ và $$Z$$. Hãy chỉ ra hai điểm nằm cùng phía đối với $$X$$ và hai điểm nằm khác phía đối với $$Y$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Vì không có ba điểm nào thẳng hàng nên cứ $$2$$ điểm cho một đường thẳng phân biệt. Số đường thẳng là $$\dfrac{5 \cdot 4}{2} = 10$$ đường thẳng.
2. Hai điểm nằm cùng phía đối với $$X$$ là $$Y$$ và $$Z$$. Hai điểm nằm khác phía đối với $$Y$$ là $$X$$ và $$Z$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa 5 điểm không 3 điểm thẳng hàng tạo 10 đường thẳng]({{ site.baseurl }}/public/images/chapter17/ex_06_01_five_points.svg)

Cho hình vẽ gồm đường thẳng $$d$$ đi qua hai điểm $$A, B$$ và điểm $$C \notin d$$.
a) Đường thẳng $$AC$$ và đường thẳng $$d$$ có vị trí tương đối như thế nào?
b) Điểm $$B$$ có thuộc đường thẳng $$AC$$ không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

a) Đường thẳng $$AC$$ và đường thẳng $$d$$ có điểm chung là $$A$$. Vì $$C \in AC$$ nhưng $$C \notin d$$ nên hai đường thẳng này không trùng nhau; chúng **cắt nhau tại giao điểm $$A$$**.
b) Điểm $$B$$ **không thuộc** đường thẳng $$AC$$, vì nếu $$B \in AC$$ thì cả ba điểm $$A, B, C$$ cùng nằm trên đường thẳng $$AC$$, suy ra $$AC$$ trùng với $$AB$$ (tức $$d$$), mâu thuẫn với giả thiết $$C \notin d$$.

</details>

### Bậc 3: Phân tích và Chứng minh

![Minh họa 3 đường thẳng đôi một cắt nhau: 1 vs 3 giao điểm]({{ site.baseurl }}/public/images/chapter17/ex_06_01_three_lines.svg)

Cho $$6$$ điểm phân biệt trên mặt phẳng, trong đó có đúng $$3$$ điểm thẳng hàng, còn lại không có $$3$$ điểm nào khác thẳng hàng. Hỏi qua các cặp điểm trong $$6$$ điểm đó vẽ được tất cả bao nhiêu đường thẳng phân biệt?

<details markdown="1">
<summary>Đáp án</summary>

- Nếu không có $$3$$ điểm nào thẳng hàng thì $$6$$ điểm sẽ tạo ra $$\dfrac{6 \cdot 5}{2} = 15$$ đường thẳng phân biệt.
- Tuy nhiên, có $$3$$ điểm thẳng hàng. Lẽ ra $$3$$ điểm này tạo thành $$\dfrac{3 \cdot 2}{2} = 3$$ đường thẳng, nhưng vì chúng thẳng hàng nên $$3$$ đường thẳng đó trùng nhau thành **chỉ $$1$$ đường thẳng** (giảm đi $$3 - 1 = 2$$ đường thẳng).
- Vậy tổng số đường thẳng phân biệt vẽ được là $$15 - 2 = 13$$ đường thẳng.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Bạn An phát biểu: *"Hai đường thẳng trên mặt phẳng không cắt nhau thì chắc chắn song song với nhau."* Theo em, phát biểu của An đúng hay chưa đầy đủ? Hãy giải thích và sửa lại cho chính xác.

<details markdown="1">
<summary>Đáp án</summary>

Phát biểu của An **chưa đầy đủ** vì thiếu điều kiện hai đường thẳng phải **phân biệt**. Nếu hai đường thẳng **trùng nhau**, chúng có vô số điểm chung chứ không "cắt nhau tại một điểm", nhưng chúng cũng không song song.
Phát biểu chính xác phải là: *"Hai đường thẳng **phân biệt** trên cùng một mặt phẳng không cắt nhau (không có điểm chung) thì song song với nhau."*

</details>

### Bậc 5: Khám phá mở rộng

![Minh họa thử thách trồng 9 cây thành 8 hàng mỗi hàng 3 cây]({{ site.baseurl }}/public/images/chapter17/ex_06_01_nine_trees.svg)

1. Hãy tìm công thức tổng quát tính số giao điểm **nhiều nhất** của $$n$$ đường thẳng phân biệt trên mặt phẳng ($$n \ge 2$$). Thử kiểm tra công thức của em với $$n = 2, 3, 4, 5$$.
2. **Thử thách trồng cây:** Làm thế nào để trồng $$9$$ cây thành $$8$$ hàng thẳng, sao cho mỗi hàng có đúng $$3$$ cây? *(Gợi ý: một cây có thể nằm tại giao điểm của nhiều hàng khác nhau.)*

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho đường thẳng $$d$$ và hai điểm $$A \in d$$, $$B \notin d$$. Vẽ hình minh hoạ và cho biết đường thẳng $$AB$$ có trùng với đường thẳng $$d$$ không?

<details markdown="1">
<summary>Đáp án</summary>

Vẽ đường thẳng $$d$$, chấm điểm $$A$$ trên $$d$$ và điểm $$B$$ nằm ngoài $$d$$, rồi nối $$A$$ với $$B$$. Vì $$B \notin d$$ nên đường thẳng $$AB$$ **không trùng** với $$d$$; hai đường thẳng $$AB$$ và $$d$$ cắt nhau tại $$A$$.

</details>

**Bài tập 2 (Thông hiểu).** Cho $$4$$ điểm $$A, B, C, D$$ trong đó không có ba điểm nào thẳng hàng. Cứ qua $$2$$ điểm vẽ một đường thẳng, hỏi vẽ được tất cả bao nhiêu đường thẳng phân biệt?

<details markdown="1">
<summary>Đáp án</summary>

Các đường thẳng phân biệt gồm: $$AB, AC, AD, BC, BD, CD$$. Tổng cộng có **$$6$$ đường thẳng**.

</details>

**Bài tập 3 (Vận dụng).** Có $$3$$ đường thẳng phân biệt đôi một cắt nhau. Hỏi số giao điểm tạo thành nhiều nhất là bao nhiêu và ít nhất là bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

- **Ít nhất $$1$$ giao điểm:** khi cả $$3$$ đường thẳng cùng đi qua một điểm (đồng quy).
- **Nhiều nhất $$3$$ giao điểm:** khi mỗi cặp cắt nhau tại một điểm riêng biệt (tạo thành hình tam giác).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Có **một và chỉ một** đường thẳng đi qua hai điểm phân biệt $$A$$ và $$B$$.
- Điểm nằm trên đường thẳng $$d$$ kí hiệu $$A \in d$$; không nằm trên $$d$$ kí hiệu $$B \notin d$$.
- Trong ba điểm thẳng hàng, có **duy nhất một điểm nằm giữa** hai điểm còn lại.
- Hai đường thẳng phân biệt trên mặt phẳng hoặc **cắt nhau** (có $$1$$ điểm chung), hoặc **song song** (có $$0$$ điểm chung, kí hiệu $$a \parallel b$$); nếu có từ $$2$$ điểm chung phân biệt trở lên thì chúng **trùng nhau**.
</div>
