---
layout: post
title: "Tính chất của dãy tỉ số bằng nhau"
chapter: '21'
order: 2
lang: vi
categories:
- chapter21
lesson_type: required
excerpt: "Mở rộng tỷ lệ thức sang dãy tỉ số bằng nhau và cách giải bài toán chia một đại lượng theo tỷ lệ cho trước."
---

Một xưởng in chia $$360$$ quyển sách cho ba lớp theo tỷ lệ $$3 : 4 : 5$$. Làm sao tính nhanh số sách mỗi lớp? Bí quyết nằm ở một tính chất cực kì gọn của **dãy tỉ số bằng nhau**: cộng tử với tử, cộng mẫu với mẫu vẫn giữ nguyên giá trị tỉ số!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phát biểu, chứng minh và áp dụng tính chất dãy tỉ số bằng nhau cho hai hoặc ba tỉ số;
- sử dụng linh hoạt phương pháp đặt ẩn phụ $$k$$ hoặc biến đổi hệ số trước khi cộng/trừ các tỉ số;
- nối hai tỷ lệ thức rời nhau thành một dãy tỉ số bằng nhau thống nhất;
- giải các bài toán thực tế về chia một đại lượng thành các phần theo tỷ lệ cho trước.

</div>

## Bài toán mở đầu

Ba người bạn An, Bình, Chi cùng góp vốn mở một tiệm sách nhỏ với số tiền lần lượt là $$120$$ triệu, $$150$$ triệu và $$180$$ triệu đồng. Sau một năm hoạt động, tiệm sách thu được khoản lợi nhuận ròng là $$90$$ triệu đồng và cả ba thống nhất chia lãi đúng theo tỷ lệ vốn góp ban đầu.

Nếu gọi số tiền lãi mỗi người nhận được là $$x, y, z$$ (triệu đồng), ta có $$x + y + z = 90$$ và tỷ lệ giữa tiền lãi và vốn góp của cả ba người phải bằng nhau:

$$\dfrac{x}{120} = \dfrac{y}{150} = \dfrac{z}{180}.$$

**Câu hỏi:** Không cần giải hệ phương trình phức tạp, làm thế nào chỉ từ một phép cộng các tử và các mẫu ta có thể biết ngay mỗi triệu đồng vốn góp sinh ra bao nhiêu tiền lãi?

## Trực giác và Khám phá

Hãy tưởng tượng bạn đi mua cùng một loại vở ở ba cửa hàng bán đồng giá:
- Cửa hàng thứ nhất: $$2$$ quyển giá $$a$$ đồng.
- Cửa hàng thứ hai: $$3$$ quyển giá $$c$$ đồng.
- Cửa hàng thứ ba: $$5$$ quyển giá $$e$$ đồng.

Vì đơn giá mỗi quyển vở là như nhau (giả sử là $$k$$ đồng/quyển), ta có dãy tỉ số bằng nhau:

$$\dfrac{a}{2} = \dfrac{c}{3} = \dfrac{e}{5} = k.$$

Bây giờ, nếu bạn gộp cả ba hóa đơn lại, tổng số vở đã mua là $$2 + 3 + 5 = 10$$ quyển và tổng số tiền phải trả là $$a + c + e$$ đồng. Khi đó, giá trung bình cho mỗi quyển vở có thay đổi không? Chắc chắn là **không**, nó vẫn bằng đúng $$k$$ đồng/quyển!

$$\dfrac{a + c + e}{2 + 3 + 5} = k.$$

Tương tự, hiệu số tiền giữa lần mua $$5$$ quyển và lần mua $$2$$ quyển chính là giá của $$5 - 2 = 3$$ quyển, nên $$\dfrac{e - a}{5 - 2} = k$$. Đây chính là bản chất trực quan của **tính chất dãy tỉ số bằng nhau**.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Dãy tỉ số bằng nhau).** Khi có hai hay nhiều tỉ số bằng nhau, ta viết nối tiếp chúng thành một **dãy tỉ số bằng nhau**:

$$\dfrac{a}{b} = \dfrac{c}{d} = \dfrac{e}{f} \qquad (\text{với } b, d, f \neq 0).$$

Ta cũng có thể viết gọn dưới dạng tỷ lệ liên tiếp: $$a : c : e = b : d : f$$.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Tính chất dãy tỉ số bằng nhau).** Từ tỷ lệ thức $$\dfrac{a}{b} = \dfrac{c}{d}$$ ($$b, d \neq 0$$), ta suy ra:

$$\dfrac{a}{b} = \dfrac{c}{d} = \dfrac{a + c}{b + d} = \dfrac{a - c}{b - d}$$

(với giả thiết các mẫu số mới $$b + d \neq 0$$ và $$b - d \neq 0$$).

Mở rộng cho ba tỉ số bằng nhau $$\dfrac{a}{b} = \dfrac{c}{d} = \dfrac{e}{f}$$:

$$\dfrac{a}{b} = \dfrac{c}{d} = \dfrac{e}{f} = \dfrac{a + c + e}{b + d + f} = \dfrac{a - c + e}{b - d + f} = \dfrac{a + c - e}{b + d - f}$$

(với điều kiện mọi mẫu số xuất hiện đều khác $$0$$).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Đặt giá trị chung của các tỉ số là $$k$$:

$$\dfrac{a}{b} = \dfrac{c}{d} = \dfrac{e}{f} = k \implies a = bk, \quad c = dk, \quad e = fk.$$

Khi đó:
- $$\dfrac{a + c + e}{b + d + f} = \dfrac{bk + dk + fk}{b + d + f} = \dfrac{k(b + d + f)}{b + d + f} = k$$ (vì $$b + d + f \neq 0$$).
- $$\dfrac{a - c + e}{b - d + f} = \dfrac{bk - dk + fk}{b - d + f} = \dfrac{k(b - d + f)}{b - d + f} = k$$ (vì $$b - d + f \neq 0$$).

Vậy tất cả các tỉ số trên đều bằng $$k$$.
</div>

<div class="textbook-statement" markdown="1">
**Phương pháp đặt ẩn phụ $$k$$.** Nếu bài toán cho dãy tỉ số $$\dfrac{x}{a} = \dfrac{y}{b} = \dfrac{z}{c}$$ kèm theo điều kiện **phi tuyến** (như tích $$x \cdot y$$, hoặc bình phương $$x^2 + y^2$$), ta đặt:

$$\dfrac{x}{a} = \dfrac{y}{b} = \dfrac{z}{c} = k \implies x = ak, \quad y = bk, \quad z = ck.$$

Thay biểu thức theo $$k$$ vào điều kiện đã cho để tìm $$k$$, rồi suy ra $$x, y, z$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Nhân tử với tử, mẫu với mẫu (sai nghiêm trọng!):** Nhiều bạn thấy $$\dfrac{x}{3} = \dfrac{y}{5}$$ và $$x \cdot y = 135$$ liền viết $$\dfrac{x}{3} = \dfrac{y}{5} = \dfrac{x \cdot y}{3 \cdot 5}$$. Đây là **sai**! Nếu $$\dfrac{x}{3} = \dfrac{y}{5} = k$$ thì $$\dfrac{x \cdot y}{3 \cdot 5} = k^2 \neq k$$. Với điều kiện tích hoặc lũy thừa, bắt buộc phải đặt ẩn phụ $$k$$.
2. **Quên kiểm tra mẫu số khác $$0$$:** Không được áp dụng phép trừ mẫu nếu $$b - d = 0$$ (ví dụ từ $$\dfrac{a}{3} = \dfrac{c}{3}$$ không thể viết $$\dfrac{a - c}{3 - 3}$$).
3. **Cộng sai dấu giữa tử và mẫu:** Tử số dùng dấu gì (ví dụ $$a - c + e$$) thì mẫu số phải dùng đúng dấu tương ứng ở vị trí đó ($$b - d + f$$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Dạng cơ bản với tổng ba số).** Tìm $$x, y, z$$ biết $$\dfrac{x}{3} = \dfrac{y}{4} = \dfrac{z}{5}$$ và $$x + y + z = 360$$.

**Lời giải.**

Áp dụng tính chất dãy tỉ số bằng nhau:

$$\dfrac{x}{3} = \dfrac{y}{4} = \dfrac{z}{5} = \dfrac{x + y + z}{3 + 4 + 5} = \dfrac{360}{12} = 30.$$

Suy ra:
- $$x = 3 \cdot 30 = 90$$;
- $$y = 4 \cdot 30 = 120$$;
- $$z = 5 \cdot 30 = 150$$.

Kiểm tra lại: $$90 + 120 + 150 = 360$$ và $$\dfrac{90}{3} = \dfrac{120}{4} = \dfrac{150}{5} = 30$$ (đúng).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Biến đổi hệ số trước khi cộng trừ).** Tìm $$x, y$$ biết $$\dfrac{x}{5} = \dfrac{y}{3}$$ và $$2x - 3y = 14$$.

**Lời giải.**

Để xuất hiện biểu thức $$2x - 3y$$ ở tử số, ta nhân cả tử và mẫu của tỉ số thứ nhất với $$2$$, và nhân cả tử và mẫu của tỉ số thứ hai với $$3$$:

$$\dfrac{x}{5} = \dfrac{2x}{10} \qquad \text{và} \qquad \dfrac{y}{3} = \dfrac{3y}{9}.$$

Áp dụng tính chất dãy tỉ số bằng nhau:

$$\dfrac{x}{5} = \dfrac{y}{3} = \dfrac{2x}{10} = \dfrac{3y}{9} = \dfrac{2x - 3y}{10 - 9} = \dfrac{14}{1} = 14.$$

Suy ra $$x = 5 \cdot 14 = 70$$ và $$y = 3 \cdot 14 = 42$$.
Kiểm tra: $$2 \cdot 70 - 3 \cdot 42 = 140 - 126 = 14$$ (đúng).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Nối hai tỷ lệ thức rời nhau).** Tìm $$x, y, z$$ biết $$3x = 4y$$, $$5y = 6z$$ và $$x - y + z = 35$$.

**Lời giải.**

Trước hết, chuyển mỗi đẳng thức tích về dạng tỷ lệ thức:
- $$3x = 4y \implies \dfrac{x}{4} = \dfrac{y}{3}$$;
- $$5y = 6z \implies \dfrac{y}{6} = \dfrac{z}{5}$$.

Để nối hai tỷ lệ thức qua ẩn trung gian $$y$$, ta chọn mẫu chung cho $$y$$ là $$\operatorname{BCNN}(3, 6) = 6$$. Chia hai vế của $$\dfrac{x}{4} = \dfrac{y}{3}$$ cho $$2$$ (tức nhân mẫu với $$2$$):

$$\dfrac{x}{8} = \dfrac{y}{6} \qquad \text{và} \qquad \dfrac{y}{6} = \dfrac{z}{5} \implies \dfrac{x}{8} = \dfrac{y}{6} = \dfrac{z}{5}.$$

Áp dụng tính chất dãy tỉ số bằng nhau:

$$\dfrac{x}{8} = \dfrac{y}{6} = \dfrac{z}{5} = \dfrac{x - y + z}{8 - 6 + 5} = \dfrac{35}{7} = 5.$$

Vậy $$x = 8 \cdot 5 = 40$$, $$y = 6 \cdot 5 = 30$$, $$z = 5 \cdot 5 = 25$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Dạng tích — dùng ẩn phụ $$k$$).** Tìm $$x, y$$ biết $$\dfrac{x}{3} = \dfrac{y}{5}$$ và $$x \cdot y = 135$$.

**Lời giải.**

Đặt $$\dfrac{x}{3} = \dfrac{y}{5} = k$$. Suy ra $$x = 3k$$ và $$y = 5k$$.

Thay vào điều kiện $$x \cdot y = 135$$:
$$(3k) \cdot (5k) = 135 \implies 15k^2 = 135 \implies k^2 = 9 \implies k = 3 \text{ hoặc } k = -3.$$

- Với $$k = 3$$: $$x = 9$$, $$y = 15$$.
- Với $$k = -3$$: $$x = -9$$, $$y = -15$$.

Vậy $$(x; y) \in \{(9; 15),\, (-9; -15)\}$$.
</div>

## Ứng dụng

- **Chia lợi nhuận góp vốn kinh doanh:** Quay lại bài toán mở đầu, An, Bình, Chi góp $$120, 150, 180$$ triệu đồng và chia lãi $$90$$ triệu đồng:
  $$\dfrac{x}{120} = \dfrac{y}{150} = \dfrac{z}{180} = \dfrac{x + y + z}{120 + 150 + 180} = \dfrac{90}{450} = \dfrac{1}{5} = 0{,}2.$$
  Mỗi triệu đồng vốn sinh ra $$0{,}2$$ triệu đồng lãi ($$20\%$$). Vậy An nhận $$24$$ triệu, Bình nhận $$30$$ triệu và Chi nhận $$36$$ triệu đồng.
- **Luyện kim và pha chế hợp kim:** Đồng thau là hợp kim của đồng và kẽm theo tỷ lệ khối lượng $$7 : 3$$. Để đúc một chi tiết máy bằng đồng thau nặng $$250\text{ g}$$, lượng đồng $$x$$ (g) và kẽm $$y$$ (g) cần dùng thỏa mãn:
  $$\dfrac{x}{7} = \dfrac{y}{3} = \dfrac{x + y}{7 + 3} = \dfrac{250}{10} = 25 \implies x = 175\text{ g},\; y = 75\text{ g}.$$
- **Hình học (tính số đo góc tam giác):** Nếu ba góc $$\widehat{A}, \widehat{B}, \widehat{C}$$ của một tam giác tỷ lệ với $$2 : 3 : 4$$, vì tổng ba góc trong tam giác bằng $$180^\circ$$ nên:
  $$\dfrac{\widehat{A}}{2} = \dfrac{\widehat{B}}{3} = \dfrac{\widehat{C}}{4} = \dfrac{180^\circ}{9} = 20^\circ \implies \widehat{A} = 40^\circ,\; \widehat{B} = 60^\circ,\; \widehat{C} = 80^\circ.$$

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa tính chất dãy tỉ số bằng nhau bằng sơ đồ đoạn thẳng]({{ site.baseurl }}/public/images/chapter21/ex_10_02_equal_ratios.svg)

**Bài 1.** Tìm $$x, y$$ biết $$\dfrac{x}{7} = \dfrac{y}{4}$$ và $$x - y = 18$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{x}{7} = \dfrac{y}{4} = \dfrac{x - y}{7 - 4} = \dfrac{18}{3} = 6 \implies x = 42,\; y = 24.$$

</details>

**Bài 2.** Ba bạn Lan, Hoa, Mai cùng gấp được $$120$$ ngôi sao giấy với số lượng tỷ lệ với $$3; 4; 5$$. Tính số ngôi sao mỗi bạn gấp được.

<details markdown="1">
<summary>Đáp án</summary>

Gọi số ngôi sao của Lan, Hoa, Mai lần lượt là $$a, b, c$$. Ta có:
$$\dfrac{a}{3} = \dfrac{b}{4} = \dfrac{c}{5} = \dfrac{a + b + c}{3 + 4 + 5} = \dfrac{120}{12} = 10.$$
Vậy Lan gấp $$30$$ ngôi sao, Hoa gấp $$40$$ ngôi sao, Mai gấp $$50$$ ngôi sao.

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Tìm lỗi sai trong lời giải sau và sửa lại cho đúng:
> *"Cho $$\dfrac{x}{2} = \dfrac{y}{3}$$ và $$x \cdot y = 24$$. Áp dụng tính chất dãy tỉ số bằng nhau, ta có $$\dfrac{x}{2} = \dfrac{y}{3} = \dfrac{x \cdot y}{2 \cdot 3} = \dfrac{24}{6} = 4$$, suy ra $$x = 8,\; y = 12$$."*

<details markdown="1">
<summary>Đáp án</summary>

**Lỗi sai:** Tính chất dãy tỉ số bằng nhau chỉ áp dụng cho phép **cộng** và **trừ**, không áp dụng cho phép **nhân**. (Thử lại: $$8 \cdot 12 = 96 \neq 24$$).  
**Sửa lại:** Đặt $$\dfrac{x}{2} = \dfrac{y}{3} = k \implies x = 2k,\; y = 3k$$.  
Ta có $$2k \cdot 3k = 24 \implies 6k^2 = 24 \implies k^2 = 4 \implies k = \pm 2$$.  
Vậy $$(x; y) \in \{(4; 6),\, (-4; -6)\}$$.

</details>

**Bài 4.** Tìm $$x, y$$ biết $$\dfrac{x}{4} = \dfrac{y}{7}$$ và $$3x + 2y = 52$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{x}{4} = \dfrac{y}{7} = \dfrac{3x}{12} = \dfrac{2y}{14} = \dfrac{3x + 2y}{12 + 14} = \dfrac{52}{26} = 2.$$
Vậy $$x = 8,\; y = 14$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Tìm $$x, y, z$$ biết $$\dfrac{x}{2} = \dfrac{y}{3}$$, $$\dfrac{y}{4} = \dfrac{z}{5}$$ và $$x + y - z = 10$$.

<details markdown="1">
<summary>Đáp án</summary>

Quy đồng mẫu của $$y$$ ($$\operatorname{BCNN}(3, 4) = 12$$):  
$$\dfrac{x}{2} = \dfrac{y}{3} \implies \dfrac{x}{8} = \dfrac{y}{12}$$; $$\quad\dfrac{y}{4} = \dfrac{z}{5} \implies \dfrac{y}{12} = \dfrac{z}{15}$$.  
Suy ra $$\dfrac{x}{8} = \dfrac{y}{12} = \dfrac{z}{15} = \dfrac{x + y - z}{8 + 12 - 15} = \dfrac{10}{5} = 2$$.  
Vậy $$x = 16,\; y = 24,\; z = 30$$.

</details>

**Bài 6.** Tìm $$x, y$$ biết $$\dfrac{x}{3} = \dfrac{y}{4}$$ và $$x^2 - y^2 = -63$$.

<details markdown="1">
<summary>Đáp án</summary>

Đặt $$\dfrac{x}{3} = \dfrac{y}{4} = k \implies x = 3k,\; y = 4k$$.  
Thay vào $$x^2 - y^2 = -63$$:
$$(3k)^2 - (4k)^2 = -63 \implies 9k^2 - 16k^2 = -63 \implies -7k^2 = -63 \implies k^2 = 9 \implies k = \pm 3.$$
Vậy $$(x; y) \in \{(9; 12),\, (-9; -12)\}$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Khi giải bài toán *"Tìm $$x, y$$ biết $$\dfrac{x}{5} = \dfrac{y}{3}$$ và $$2x - 3y = 14$$"*, bạn có thể dùng hai cách: (1) biến đổi hệ số rồi áp dụng tính chất dãy tỉ số bằng nhau; (2) đặt $$\dfrac{x}{5} = \dfrac{y}{3} = k$$ rồi thay vào $$2x - 3y = 14$$. Hãy thực hiện cả hai cách và nhận xét khi nào nên ưu tiên mỗi cách.

<details markdown="1">
<summary>Đáp án</summary>

- **Cách 1 (Biến đổi hệ số):** $$\dfrac{x}{5} = \dfrac{y}{3} = \dfrac{2x - 3y}{10 - 9} = 14 \implies x = 70,\; y = 42$$.
- **Cách 2 (Đặt $$k$$):** $$x = 5k,\; y = 3k \implies 2(5k) - 3(3k) = 14 \implies k = 14 \implies x = 70,\; y = 42$$.
- **Nhận xét:** Khi điều kiện là biểu thức bậc nhất (cộng, trừ), Cách 1 rất gọn; khi điều kiện có phép nhân, lũy thừa hoặc chứa phân thức phức tạp, Cách 2 (đặt $$k$$) an toàn và tổng quát hơn.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8 (Tổ hợp tuyến tính tổng quát).** Cho tỷ lệ thức $$\dfrac{a}{b} = \dfrac{c}{d}$$ ($$b, d \neq 0$$). Với hai số $$m, n$$ tùy ý sao cho $$mb + nd \neq 0$$, liệu đẳng thức $$\dfrac{a}{b} = \dfrac{ma + nc}{mb + nd}$$ có luôn đúng không? Hãy chứng minh bằng cách đặt $$k$$ và thử chọn một vài giá trị $$m, n$$ âm hoặc phân số để kiểm chứng.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tìm hai số $$x, y$$ biết $$\dfrac{x}{2} = \dfrac{y}{5}$$ và $$x + y = 28$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{x}{2} = \dfrac{y}{5} = \dfrac{x + y}{2 + 5} = \dfrac{28}{7} = 4 \implies x = 8,\; y = 20$$.

</details>

**Bài tập 2 (Thông hiểu).** Chu vi của một tam giác là $$45\text{ cm}$$ và độ dài ba cạnh tỷ lệ với $$2; 3; 4$$. Tính độ dài mỗi cạnh.

<details markdown="1">
<summary>Đáp án</summary>

Gọi ba cạnh là $$a, b, c$$ ($$a, b, c > 0$$). Ta có $$\dfrac{a}{2} = \dfrac{b}{3} = \dfrac{c}{4} = \dfrac{a + b + c}{2 + 3 + 4} = \dfrac{45}{9} = 5$$.
Vậy $$a = 10\text{ cm}$$, $$b = 15\text{ cm}$$, $$c = 20\text{ cm}$$.

</details>

**Bài tập 3 (Vận dụng).** Tìm $$x, y, z$$ biết $$2x = 3y$$, $$4y = 5z$$ và $$x - z = 28$$.

<details markdown="1">
<summary>Đáp án</summary>

- Từ $$2x = 3y \implies \dfrac{x}{3} = \dfrac{y}{2} \implies \dfrac{x}{15} = \dfrac{y}{10}$$.
- Từ $$4y = 5z \implies \dfrac{y}{5} = \dfrac{z}{4} \implies \dfrac{y}{10} = \dfrac{z}{8}$$.
Suy ra $$\dfrac{x}{15} = \dfrac{y}{10} = \dfrac{z}{8} = \dfrac{x - z}{15 - 8} = \dfrac{28}{7} = 4$$.
Vậy $$x = 60$$, $$y = 40$$, $$z = 32$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Tính chất dãy tỉ số bằng nhau:** Từ $$\dfrac{a}{b} = \dfrac{c}{d} = \dfrac{e}{f}$$, ta có thể cộng hoặc trừ tương ứng các tử số và các mẫu số mà giá trị tỉ số không đổi (khi mọi mẫu số khác $$0$$).
- **Biến đổi hệ số:** Nếu điều kiện cho $$mx \pm ny$$, nhân cả tử và mẫu để tạo ra $$mx$$ và $$ny$$ trước khi cộng/trừ.
- **Đặt ẩn phụ $$k$$:** Khi gặp điều kiện dạng tích $$x \cdot y$$ hoặc bậc hai $$x^2 \pm y^2$$, đặt $$\dfrac{x}{a} = \dfrac{y}{b} = k$$ để quy về một ẩn $$k$$.

</div>
