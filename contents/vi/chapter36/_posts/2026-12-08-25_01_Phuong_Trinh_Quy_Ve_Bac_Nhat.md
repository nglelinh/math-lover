---
layout: post
title: "Phương trình quy về phương trình bậc nhất một ẩn"
chapter: '36'
order: 1
lang: vi
categories:
- chapter36
lesson_type: required
excerpt: "Cách giải phương trình tích A(x)B(x) = 0 và phương trình chứa ẩn ở mẫu với bước tìm điều kiện xác định và đối chiếu nghiệm."
---

Một phương trình bậc cao như $$(2x - 4)(x + 3) = 0$$ hay phương trình có phân thức $$\dfrac{2}{x - 1} = 1 + \dfrac{1}{x + 2}$$ thoạt nhìn không phải bậc nhất, nhưng chỉ bằng cách phân tích thành tích hoặc khử mẫu thức, ta đều đưa được chúng về những phương trình bậc nhất quen thuộc.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- giải thành thạo **phương trình tích** $$A(x) \cdot B(x) = 0$$ và các phương trình đưa được về phương trình tích;
- tìm **điều kiện xác định (ĐKXĐ)** của phương trình chứa ẩn ở mẫu;
- quy đồng, khử mẫu và **đối chiếu điều kiện xác định** để loại bỏ nghiệm ngoại lai.

</div>

## Bài toán mở đầu

Một khu vườn hình chữ nhật có chiều dài hơn chiều rộng $$3\text{ m}$$ và diện tích bằng $$40\text{ m}^2$$. Nếu gọi chiều rộng là $$x$$ ($$\text{m}$$, $$x > 0$$), ta thu được phương trình $$x(x + 3) = 40$$, hay $$x^2 + 3x - 40 = 0$$. Ở một tình huống khác, một ca nô đi xuôi dòng $$30\text{ km}$$ và ngược dòng $$30\text{ km}$$ mất tổng cộng $$4$$ giờ, biết vận tốc dòng nước là $$2\text{ km/h}$$; gọi vận tốc riêng của ca nô là $$x$$ ($$\text{km/h}$$, $$x > 2$$), ta có phương trình $$\dfrac{30}{x + 2} + \dfrac{30}{x - 2} = 4$$. Cả hai phương trình này đều không có dạng bậc nhất $$ax + b = 0$$, nhưng chúng lại có thể được giải quyết hoàn toàn bằng các phương trình bậc nhất quen thuộc.

**Câu hỏi:** Vì sao một phương trình bậc cao hoặc chứa phân thức lại có thể quy về phương trình bậc nhất, và khi thực hiện bước "khử mẫu" ta có thể gặp rủi ro gì?

## Trực giác và Khám phá

Để hiểu vì sao các phương trình phức tạp này lại quy được về bậc nhất, hãy quan sát cơ chế hoạt động của hai dạng toán:

- **Sức mạnh của số $$0$$ trong phép nhân (Phương trình tích):** Nếu biết tổng $$a + b = 0$$, ta không thể kết luận ngay $$a = 0$$ hay $$b = 0$$ (ví dụ $$5 + (-5) = 0$$). Nhưng nếu biết tích $$a \cdot b = 0$$, thì trong tập số thực $$\mathbb{R}$$, chắc chắn **ít nhất một trong hai thừa số phải bằng $$0$$**. Nhờ tính chất đặc biệt này, một phương trình bậc hai, bậc ba sau khi phân tích vế trái thành tích các nhị thức bậc nhất sẽ tách gọn thành nhiều phương trình bậc nhất độc lập để giải riêng lẻ.
- **Cạm bẫy khi nhân khử mẫu (Phương trình chứa ẩn ở mẫu):** Một phân thức $$\dfrac{A(x)}{B(x)}$$ chỉ có nghĩa khi mẫu thức $$B(x) \neq 0$$. Khi giải phương trình chứa ẩn ở mẫu, ta thường nhân cả hai vế với mẫu thức chung $$M(x)$$ để "xóa sổ" mẫu số. Tuy nhiên, nếu tại một giá trị $$x = x_0$$ nào đó mà $$M(x_0) = 0$$, thì phép nhân hai vế với $$0$$ sẽ biến hai vế vốn khác nhau (hoặc không xác định) thành $$0 = 0$$, vô tình **tạo thêm nghiệm giả** (gọi là *nghiệm ngoại lai*). Do đó, ta bắt buộc phải tìm điều kiện xác định ngay từ đầu và kiểm tra lại ở bước cuối để loại bỏ những giá trị làm mẫu bằng $$0$$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Phương trình tích).** Phương trình tích (theo ẩn $$x$$) là phương trình có dạng:

$$A(x) \cdot B(x) = 0,$$

trong đó $$A(x)$$ và $$B(x)$$ là hai biểu thức của ẩn $$x$$. (Tổng quát hơn, vế trái có thể là tích của nhiều biểu thức: $$A_1(x) \cdot A_2(x) \cdots A_n(x) = 0$$.)
</div>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Giải phương trình tích).** Một tích bằng $$0$$ khi và chỉ khi có ít nhất một thừa số bằng $$0$$:

$$A(x) \cdot B(x) = 0 \iff A(x) = 0 \quad \text{hoặc} \quad B(x) = 0.$$

Để giải phương trình tích $$A(x) \cdot B(x) = 0$$, ta giải hai phương trình $$A(x) = 0$$ và $$B(x) = 0$$, rồi lấy tất cả các nghiệm tìm được.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Điều kiện xác định của phương trình chứa ẩn ở mẫu).** Điều kiện xác định (viết tắt là **ĐKXĐ**) của một phương trình chứa ẩn ở mẫu là tập hợp các điều kiện của ẩn để **tất cả các mẫu thức** có mặt trong phương trình đều **khác $$0$$**.
</div>

<div class="textbook-statement" markdown="1">
**Quy trình giải phương trình chứa ẩn ở mẫu.** Để giải phương trình chứa ẩn ở mẫu, ta thực hiện theo $$4$$ bước:

1. **Bước 1:** Tìm **điều kiện xác định (ĐKXĐ)** của phương trình.
2. **Bước 2:** Quy đồng mẫu thức hai vế của phương trình rồi **khử mẫu**.
3. **Bước 3:** Giải phương trình vừa nhận được.
4. **Bước 4:** **Đối chiếu** các giá trị tìm được ở Bước 3 với ĐKXĐ và kết luận nghiệm (giá trị nào thỏa mãn ĐKXĐ là nghiệm, giá trị nào vi phạm ĐKXĐ phải loại).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lưu ý về lỗi sai thường gặp.**

- **Dùng sai từ nối "và" / "hoặc" trong ĐKXĐ:** Nếu phương trình có hai mẫu thức là $$x - 1$$ và $$x + 2$$, ĐKXĐ phải là $$x \neq 1$$ **và** $$x \neq -2$$ (tức là cả hai mẫu phải đồng thời khác $$0$$). Viết "hoặc" là sai về mặt logic.
- **Chia cả hai vế cho biểu thức chứa ẩn:** Khi gặp phương trình dạng $$x(x - 2) = 3(x - 2)$$, nếu chia vội hai vế cho $$x - 2$$ để rút gọn thành $$x = 3$$, ta sẽ làm **mất nghiệm** $$x = 2$$. Cách làm đúng là chuyển vế và đặt nhân tử chung: $$(x - 2)(x - 3) = 0$$.
- **Quên đối chiếu ĐKXĐ ở bước cuối:** Phép khử mẫu không phải lúc nào cũng là phép biến đổi tương đương, nên nếu không kiểm tra lại ĐKXĐ, bạn có thể nhận nhầm nghiệm ngoại lai.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đưa về phương trình tích bằng cách phân tích đa thức).** Giải phương trình: $$x^2 - 5x + 6 = 0$$.

- Tách hạng tử $$-5x = -2x - 3x$$ rồi nhóm các hạng tử:
  $$x^2 - 2x - 3x + 6 = 0 \iff x(x - 2) - 3(x - 2) = 0 \iff (x - 2)(x - 3) = 0.$$
- Giải phương trình tích:
  $$x - 2 = 0 \quad \text{hoặc} \quad x - 3 = 0 \iff x = 2 \quad \text{hoặc} \quad x = 3.$$
- Vậy tập nghiệm của phương trình là $$S = \{2; 3\}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Chuyển vế và dùng hằng đẳng thức).** Giải phương trình: $$(2x - 1)^2 = (x + 3)^2$$.

- Chuyển vế phải sang vế trái (không chia hai vế hay khai căn tùy tiện):
  $$(2x - 1)^2 - (x + 3)^2 = 0.$$
- Áp dụng hằng đẳng thức hiệu hai bình phương $$A^2 - B^2 = (A - B)(A + B)$$:
  $$\bigl[(2x - 1) - (x + 3)\bigr]\bigl[(2x - 1) + (x + 3)\bigr] = 0 \iff (x - 4)(3x + 2) = 0.$$
- Suy ra $$x - 4 = 0$$ hoặc $$3x + 2 = 0$$, tức là $$x = 4$$ hoặc $$x = -\dfrac{2}{3}$$.
- Vậy tập nghiệm của phương trình là $$S = \left\{-\dfrac{2}{3}; 4\right\}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Phương trình chứa ẩn ở mẫu có vô số nghiệm thỏa ĐKXĐ).** Giải phương trình:

$$\dfrac{x + 1}{x - 1} - \dfrac{2}{x + 1} = \dfrac{x^2 + 3}{x^2 - 1}.$$

- **Bước 1 (ĐKXĐ):** Vì $$x^2 - 1 = (x - 1)(x + 1)$$, điều kiện để mọi mẫu khác $$0$$ là $$x \neq 1$$ và $$x \neq -1$$.
- **Bước 2 (Quy đồng và khử mẫu):** Mẫu thức chung là $$(x - 1)(x + 1)$$. Quy đồng hai vế:
  $$\dfrac{(x + 1)^2 - 2(x - 1)}{(x - 1)(x + 1)} = \dfrac{x^2 + 3}{(x - 1)(x + 1)}.$$
  Khử mẫu, ta được:
  $$(x + 1)^2 - 2(x - 1) = x^2 + 3.$$
- **Bước 3 (Giải phương trình):** Khai triển và rút gọn:
  $$x^2 + 2x + 1 - 2x + 2 = x^2 + 3 \iff x^2 + 3 = x^2 + 3 \iff 0x = 0\text{ (luôn đúng)}.$$
- **Bước 4 (Đối chiếu ĐKXĐ):** Vì phương trình $$0x = 0$$ nghiệm đúng với mọi $$x \in \mathbb{R}$$, đối chiếu với ĐKXĐ ta kết luận: phương trình đã cho nghiệm đúng với **mọi $$x \neq \pm 1$$**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Phương trình chứa ẩn ở mẫu xuất hiện nghiệm ngoại lai).** Giải phương trình:

$$\dfrac{x}{x - 1} + \dfrac{2}{x + 1} = \dfrac{2}{x^2 - 1}.$$

- **Bước 1 (ĐKXĐ):** $$x \neq 1$$ và $$x \neq -1$$.
- **Bước 2 (Quy đồng và khử mẫu):** Với mẫu thức chung $$(x - 1)(x + 1)$$, khử mẫu ta được:
  $$x(x + 1) + 2(x - 1) = 2.$$
- **Bước 3 (Giải phương trình):**
  $$x^2 + x + 2x - 2 = 2 \iff x^2 + 3x - 4 = 0.$$
  Tách $$3x = 4x - x$$ để đưa về phương trình tích:
  $$x^2 + 4x - x - 4 = 0 \iff x(x + 4) - (x + 4) = 0 \iff (x - 1)(x + 4) = 0.$$
  Suy ra $$x = 1$$ hoặc $$x = -4$$.
- **Bước 4 (Đối chiếu ĐKXĐ):**
  - Giá trị $$x = 1$$ **không thỏa mãn** ĐKXĐ ($$x \neq 1$$) nên **loại**.
  - Giá trị $$x = -4$$ **thỏa mãn** ĐKXĐ nên **nhận**.
- Vậy phương trình có tập nghiệm là $$S = \{-4\}$$.
</div>

## Ứng dụng

Trong thực tế quản lí tài chính nhóm hoặc chia sẻ chi phí, sự thay đổi số lượng người tham gia thường dẫn đến các phương trình chứa ẩn ở mẫu:

**Bài toán chia chi phí thuê xe:** Một nhóm bạn dự định thuê một chiếc xe du lịch với tổng chi phí là $$600\,000$$ đồng, chia đều cho mỗi người. Đến ngày khởi hành, có $$2$$ bạn bận việc đột xuất không đi được nên mỗi bạn còn lại phải đóng thêm $$15\,000$$ đồng so với dự kiến. Hỏi ban đầu nhóm có bao nhiêu bạn?

- Gọi số bạn ban đầu của nhóm là $$x$$ (người, $$x \in \mathbb{N}^*$$, $$x > 2$$). (Đơn vị tiền tính theo nghìn đồng).
- Theo dự kiến, mỗi bạn đóng $$\dfrac{600}{x}$$ nghìn đồng. Thực tế chỉ còn $$x - 2$$ bạn, nên mỗi bạn đóng $$\dfrac{600}{x - 2}$$ nghìn đồng.
- Vì thực tế đóng nhiều hơn dự kiến $$15$$ nghìn đồng, ta có phương trình:
  $$\dfrac{600}{x - 2} - \dfrac{600}{x} = 15.$$
- Quy đồng với mẫu chung $$x(x - 2)$$ (do $$x > 2$$ nên mẫu luôn khác $$0$$):
  $$600x - 600(x - 2) = 15x(x - 2) \iff 1\,200 = 15x^2 - 30x \iff x^2 - 2x - 80 = 0.$$
- Phân tích thành nhân tử: $$(x - 10)(x + 8) = 0 \implies x = 10$$ (nhận) hoặc $$x = -8$$ (loại).
- Vậy ban đầu nhóm có $$10$$ bạn (dự kiến mỗi bạn đóng $$60\,000$$ đồng, thực tế $$8$$ bạn mỗi bạn đóng $$75\,000$$ đồng, chênh lệch đúng $$15\,000$$ đồng).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa giải phương trình tích và phương trình chứa ẩn ở mẫu]({{ site.baseurl }}/public/images/chapter36/ex_25_01_product_eq.svg)

**Câu 1.** Giải các phương trình tích sau:
a) $$(2x + 5)(4 - x) = 0$$;
b) $$x^2 - 7x = 0$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$2x + 5 = 0 \implies x = -\dfrac{5}{2}$$, hoặc $$4 - x = 0 \implies x = 4$$. Tập nghiệm $$S = \left\{-\dfrac{5}{2}; 4\right\}$$.

b) Đặt nhân tử chung $$x(x - 7) = 0 \implies x = 0$$ hoặc $$x = 7$$. Tập nghiệm $$S = \{0; 7\}$$.

</details>

**Câu 2.** Giải phương trình chứa ẩn ở mẫu: $$\dfrac{2x + 1}{x - 3} = 3$$.

<details markdown="1">
<summary>Đáp án</summary>

ĐKXĐ: $$x \neq 3$$.

Quy đồng và khử mẫu: $$2x + 1 = 3(x - 3) \iff 2x + 1 = 3x - 9 \iff x = 10$$.

Giá trị $$x = 10$$ thỏa mãn ĐKXĐ. Vậy tập nghiệm $$S = \{10\}$$.

</details>

### Bậc 2: Hiểu khái niệm

**Câu 3.** Tìm ĐKXĐ của phương trình: $$\dfrac{1}{x} + \dfrac{2}{x^2 - 4} = \dfrac{3}{x(x + 2)}$$. Giá trị $$x = 0$$ hay $$x = -2$$ có thể là nghiệm của phương trình không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Ta có $$x^2 - 4 = (x - 2)(x + 2)$$. Để tất cả các mẫu thức khác $$0$$, cần $$x \neq 0$$, $$x - 2 \neq 0$$ và $$x + 2 \neq 0$$. Vậy ĐKXĐ là $$x \neq 0$$, $$x \neq 2$$ và $$x \neq -2$$.

Cả $$x = 0$$ và $$x = -2$$ đều không thể là nghiệm vì chúng làm cho ít nhất một mẫu thức trong phương trình bằng $$0$$, khiến biểu thức không xác định.

</details>

**Câu 4.** Không cần giải phương trình, hãy giải thích vì sao phương trình $$(x^2 + 1)(3x - 9) = 0$$ chỉ có một nghiệm duy nhất.

<details markdown="1">
<summary>Đáp án</summary>

Với mọi số thực $$x$$, ta luôn có $$x^2 \geq 0 \implies x^2 + 1 \geq 1 > 0$$, nên nhân tử $$x^2 + 1$$ không bao giờ bằng $$0$$. Do đó phương trình tương đương với $$3x - 9 = 0 \iff x = 3$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Câu 5.** Giải phương trình bậc ba: $$x^3 - 2x^2 - 4x + 8 = 0$$.

<details markdown="1">
<summary>Đáp án</summary>

Nhóm các hạng tử:
$$x^2(x - 2) - 4(x - 2) = 0 \iff (x - 2)(x^2 - 4) = 0 \iff (x - 2)^2(x + 2) = 0.$$
Suy ra $$x - 2 = 0$$ hoặc $$x + 2 = 0$$, tức là $$x = 2$$ hoặc $$x = -2$$. Tập nghiệm $$S = \{-2; 2\}$$.

</details>

**Câu 6.** Chứng minh rằng phương trình $$\dfrac{x + 1}{x - 2} - \dfrac{x - 2}{x + 1} = \dfrac{9}{x^2 - x - 2}$$ vô nghiệm (biết $$x^2 - x - 2 = (x - 2)(x + 1)$$).

<details markdown="1">
<summary>Đáp án</summary>

ĐKXĐ: $$x \neq 2$$ và $$x \neq -1$$.

Quy đồng với mẫu chung $$(x - 2)(x + 1)$$ và khử mẫu:
$$(x + 1)^2 - (x - 2)^2 = 9 \iff (x^2 + 2x + 1) - (x^2 - 4x + 4) = 9 \iff 6x - 3 = 9 \iff 6x = 12 \iff x = 2.$$
Giá trị $$x = 2$$ không thỏa mãn ĐKXĐ ($$x \neq 2$$) nên bị loại. Vậy phương trình đã cho vô nghiệm.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Câu 7.** Bạn An giải phương trình $$(x - 5)(2x + 1) = 3(x - 5)$$ như sau: *"Chia cả hai vế cho $$x - 5$$, ta được $$2x + 1 = 3 \iff x = 1$$. Vậy phương trình có nghiệm duy nhất $$x = 1$$."* Hãy chỉ ra lỗ hổng trong lập luận của bạn An và trình bày lời giải đúng.

<details markdown="1">
<summary>Đáp án</summary>

Bạn An đã mắc lỗi **chia cả hai vế cho biểu thức chứa ẩn $$(x - 5)$$** mà chưa xét trường hợp $$x - 5 = 0$$, dẫn đến mất nghiệm $$x = 5$$.

Lời giải đúng: Chuyển vế và đặt nhân tử chung:
$$(x - 5)(2x + 1) - 3(x - 5) = 0 \iff (x - 5)(2x - 2) = 0 \iff x = 5 \text{ hoặc } x = 1.$$
Tập nghiệm đúng là $$S = \{1; 5\}$$.

</details>

**Câu 8.** Nếu thay đổi vế phải của phương trình $$\dfrac{x}{x - 2} - \dfrac{2}{x - 2} = 3$$ thành $$\dfrac{x}{x - 2} - \dfrac{2}{x - 2} = 1$$, tập nghiệm thay đổi như thế nào? Vì sao lại có sự khác biệt lớn như vậy?

<details markdown="1">
<summary>Đáp án</summary>

Với ĐKXĐ $$x \neq 2$$, biểu thức vế trái thực chất là $$\dfrac{x - 2}{x - 2} = 1$$.
- Nếu vế phải bằng $$3$$, ta có $$1 = 3$$ (vô lí) $$\implies$$ phương trình **vô nghiệm**.
- Nếu vế phải bằng $$1$$, ta có $$1 = 1$$ (luôn đúng với mọi $$x \neq 2$$) $$\implies$$ phương trình nghiệm đúng với **mọi $$x \neq 2$$**.

</details>

### Bậc 5: Khám phá mở rộng

**Câu 9.** Hãy tự thiết kế một phương trình chứa ẩn ở mẫu có dạng $$\dfrac{A(x)}{x - 3} + \dfrac{B(x)}{x + 1} = \dfrac{C(x)}{(x - 3)(x + 1)}$$ sao cho sau khi khử mẫu, phương trình bậc nhất hoặc bậc hai thu được có một nghiệm $$x = 3$$ (bị loại) và một nghiệm khác thỏa mãn ĐKXĐ.

**Câu 10.** Trong tập số phức $$\mathbb{C}$$ (mà các em sẽ gặp ở chương trình nâng cao), tích hai số bằng $$0$$ vẫn suy ra ít nhất một thừa số bằng $$0$$. Tuy nhiên, trong toán học còn có các cấu trúc gọi là "vành có ước của $$0$$" (ví dụ phép nhân đồng dư theo modulo $$6$$: $$2 \times 3 \equiv 0 \pmod 6$$ dù $$2 \not\equiv 0$$ và $$3 \not\equiv 0$$). Khi đó quy tắc giải phương trình tích $$A(x)B(x) = 0$$ còn giữ nguyên toàn bộ nghiệm không? Vì sao?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Giải phương trình: $$(3x - 6)(x + 4) = 0$$.

<details markdown="1">
<summary>Đáp án</summary>

$$3x - 6 = 0 \implies x = 2$$, hoặc $$x + 4 = 0 \implies x = -4$$. Tập nghiệm $$S = \{-4; 2\}$$.

</details>

**Bài tập 2 (Thông hiểu).** Giải phương trình: $$x(x - 3) + 2(x - 3) = 0$$.

<details markdown="1">
<summary>Đáp án</summary>

Đặt $$(x - 3)$$ làm nhân tử chung: $$(x - 3)(x + 2) = 0 \implies x = 3$$ hoặc $$x = -2$$.

</details>

**Bài tập 3 (Vận dụng).** Giải phương trình chứa ẩn ở mẫu: $$\dfrac{x}{x - 2} - \dfrac{2}{x - 2} = 3$$.

<details markdown="1">
<summary>Đáp án</summary>

ĐKXĐ: $$x \neq 2$$.
Quy đồng và khử mẫu: $$x - 2 = 3(x - 2) \iff x - 2 = 3x - 6 \iff 2x = 4 \iff x = 2$$.
Giá trị $$x = 2$$ **không thoả mãn** ĐKXĐ ($$x \neq 2$$) nên bị loại. Vậy phương trình **vô nghiệm**.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Phương trình tích:** $$A(x)B(x) = 0 \iff A(x) = 0$$ hoặc $$B(x) = 0$$; tuyệt đối không chia hai vế cho biểu thức chứa ẩn để tránh mất nghiệm.
- **Phương trình chứa ẩn ở mẫu:** Luôn tuân thủ $$4$$ bước: tìm **ĐKXĐ** (tất cả mẫu khác $$0$$) $$\to$$ quy đồng và khử mẫu $$\to$$ giải phương trình nhận được $$\to$$ **đối chiếu ĐKXĐ** để loại nghiệm ngoại lai.
</div>
