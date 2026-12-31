---
layout: post
title: "Thứ tự thực hiện phép tính"
chapter: '12'
order: 3
lang: vi
categories:
- chapter12
lesson_type: required
excerpt: "Quy ước thứ tự tính luỹ thừa, nhân chia, cộng trừ và xử lí ba tầng dấu ngoặc."
---

Trên bảng ghi biểu thức $$2 + 3 \cdot 4$$. Nếu cộng trước rồi nhân ta được $$5 \cdot 4 = 20$$; nếu nhân trước rồi cộng ta được $$2 + 12 = 14$$. Để mọi người cùng một biểu thức chỉ ra **duy nhất một đáp số**, toán học đặt ra quy ước thứ tự ưu tiên rõ ràng.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững thứ tự thực hiện phép tính đối với biểu thức không có ngoặc và có ngoặc;
- tính đúng giá trị biểu thức chứa cả luỹ thừa và ba loại dấu ngoặc $$(~), [~], \{~\}$$;
- giải bài toán tìm $$x$$ bằng cách làm ngược thứ tự thực hiện phép tính.

</div>

## Bài toán mở đầu

Có một bài toán ngắn từng khiến hàng triệu người tranh cãi trên mạng xã hội: tính giá trị của $$8 : 2 \cdot (2 + 2)$$. Một nửa người dùng ra kết quả $$1$$, nửa còn lại ra $$16$$, thậm chí hai chiếc máy tính bỏ túi đời cũ và đời mới cũng từng cho hai kết quả khác nhau nếu cách hiểu thứ tự không đồng nhất! Điều này cho thấy nếu không có một "luật giao thông" chung cho các phép tính, việc đọc và viết công thức toán học sẽ trở nên hỗn loạn.

**Câu hỏi:** Khi một biểu thức có cả luỹ thừa, nhân, chia, cộng, trừ và nhiều tầng dấu ngoặc, phép tính nào được quyền đi trước, phép tính nào phải chờ sau?

## Trực giác và Khám phá

Hãy xem các phép tính như những bậc thang năng lượng: **luỹ thừa** là phép tính mạnh nhất (vì nó gom nhiều phép nhân), tiếp theo là **nhân và chia** (gom nhiều phép cộng, trừ), và cuối cùng mới đến **cộng và trừ**. Trong một biểu thức không có ngoặc, phép nào ở bậc cao hơn sẽ được thực hiện trước.

Còn khi hai phép tính đứng ở **cùng một bậc** — như cộng với trừ, hoặc nhân với chia đứng cạnh nhau — không ai mạnh hơn ai, nên ta đọc và tính tuần tự từ **trái sang phải** như khi đọc một dòng chữ tiếng Việt.

Vậy dấu ngoặc sinh ra để làm gì? Dấu ngoặc chính là chiếc "vé ưu tiên" dùng để phá vỡ thứ tự mặc định khi ta muốn một phép cộng hoặc trừ được tính trước phép nhân. Khi có nhiều lớp vỏ bọc lồng vào nhau, ta luôn bóc từ lớp trong cùng ra lớp ngoài cùng: ngoặc tròn $$(~)$$ trước, rồi đến ngoặc vuông $$[~]$$, cuối cùng mới tới ngoặc nhọn $$\{~\}$$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Quy tắc 1 (Thứ tự thực hiện phép tính).**

1. **Đối với biểu thức không có dấu ngoặc:**
   - Nếu chỉ có phép cộng, trừ hoặc chỉ có phép nhân, chia: thực hiện theo thứ tự từ **trái sang phải**.
   - Nếu có các phép tính cộng, trừ, nhân, chia, nâng lên luỹ thừa: thực hiện theo thứ tự:
     $$\text{Luỹ thừa} \longrightarrow \text{Nhân và chia} \longrightarrow \text{Cộng và trừ}.$$
2. **Đối với biểu thức có dấu ngoặc:** Thực hiện các phép tính trong ngoặc trước, theo thứ tự từ trong ra ngoài:
   $$(~) \longrightarrow [~] \longrightarrow \{~\}.$$
</div>

<div class="textbook-statement" markdown="1">
**Phương pháp (Tìm $$x$$ bằng cách làm ngược thứ tự phép tính).** Khi giải bài toán tìm số tự nhiên $$x$$ trong một biểu thức nhiều bước, ta coi cụm chứa $$x$$ như một "gói hàng" lớn, thực hiện phá bỏ từng phép tính ở lớp ngoài cùng trước (ngược với chiều tính giá trị biểu thức) cho đến khi cô lập được $$x$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi hay gặp.**
- **Tính từ phải sang trái khi gặp chia và nhân:** Với $$18 : 3 \cdot 2$$, nhiều bạn vội lấy $$3 \cdot 2 = 6$$ rồi $$18 : 6 = 3$$. Cách đúng phải tính từ **trái sang phải**: $$(18 : 3) \cdot 2 = 6 \cdot 2 = 12$$.
- **Quên quy tắc trái sang phải với cộng và trừ:** Với $$20 - 5 + 3$$, không được cộng $$5 + 3 = 8$$ trước rồi lấy $$20 - 8 = 12$$; đúng phải là $$(20 - 5) + 3 = 18$$.
- **Tính nhân trước luỹ thừa:** Với $$2 \cdot 3^2$$, phải tính $$3^2 = 9$$ trước rồi mới nhân $$2 \cdot 9 = 18$$, tuyệt đối không lấy $$(2 \cdot 3)^2 = 36$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Biểu thức không ngoặc có luỹ thừa).** Tính giá trị biểu thức:

$$A = 2 \cdot 3^2 - 24 : 4 + 5.$$

**Lời giải.**

Thực hiện luỹ thừa trước, rồi đến nhân chia, cuối cùng cộng trừ từ trái sang phải:

$$A = 2 \cdot 9 - 24 : 4 + 5 = 18 - 6 + 5 = 12 + 5 = 17.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Biểu thức có ba tầng dấu ngoặc).** Tính giá trị biểu thức:

$$B = 100 : \{2 \cdot [52 - (35 - 8)]\}.$$

**Lời giải.**

Tính lần lượt từ ngoặc tròn $$\to$$ ngoặc vuông $$\to$$ ngoặc nhọn:

$$B = 100 : \{2 \cdot [52 - 27]\} = 100 : \{2 \cdot 25\} = 100 : 50 = 2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Phép chia và nhân đứng cạnh nhau).** Tính giá trị biểu thức:

$$C = 36 : 4 \cdot 3 - 2^3.$$

**Lời giải.**

Tính luỹ thừa $$2^3 = 8$$, sau đó tính $$36 : 4 \cdot 3$$ từ trái sang phải:

$$C = 36 : 4 \cdot 3 - 8 = 9 \cdot 3 - 8 = 27 - 8 = 19.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tìm $$x$$ làm ngược thứ tự).** Tìm số tự nhiên $$x$$ biết:

$$2 \cdot (x - 3) + 5^2 = 39.$$

**Lời giải.**

Tính luỹ thừa trước: $$5^2 = 25$$. Phương trình trở thành:

$$2 \cdot (x - 3) + 25 = 39.$$

Coi $$2 \cdot (x - 3)$$ là một số hạng chưa biết, ta làm ngược phép cộng trước:

$$2 \cdot (x - 3) = 39 - 25 = 14.$$

Tiếp tục chia cho $$2$$:

$$x - 3 = 14 : 2 = 7 \implies x = 7 + 3 = 10.$$
</div>

## Ứng dụng

- **Lập trình và bảng tính Excel:** Mọi ngôn ngữ lập trình (Python, C++, JavaScript) và phần mềm Excel đều tuân thủ nghiêm ngặt thứ tự ưu tiên: luỹ thừa (`**` hoặc `^`) $$\to$$ nhân/chia (`*`, `/`) $$\to$$ cộng/trừ (`+`, `-`). Khi viết công thức tính điểm trung bình hay tính tiền điện trên Excel, thiếu cặp ngoặc tròn `( )` quanh phép cộng sẽ làm sai lệch hoàn toàn kết quả.
- **Tài chính cá nhân và mua sắm:** Khi viết một biểu thức gộp để tính tiền thừa hoặc tổng hoá đơn gồm nhiều mặt hàng có giảm giá, việc đặt ngoặc đúng giúp kiểm tra hoá đơn nhanh và chính xác.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa thứ tự thực hiện phép tính số tự nhiên]({{ site.baseurl }}/public/images/chapter12/ex_01_03_order_nat.svg)

Tính giá trị biểu thức: $$4 \cdot 5^2 - 32 : 2^3 + 7$$.

<details markdown="1">
<summary>Đáp án</summary>

$$4 \cdot 5^2 - 32 : 2^3 + 7 = 4 \cdot 25 - 32 : 8 + 7 = 100 - 4 + 7 = 103$$.

</details>

### Bậc 2: Hiểu khái niệm

Điền kết quả đúng và giải thích ngắn gọn phép tính đầu tiên được thực hiện trong mỗi dòng bảng sau:

| Biểu thức | Phép tính làm trước nhất | Giá trị |
|---|---|---|
| $$30 - 12 + 8$$ | $$30 - 12$$ | $$\dots$$ |
| $$24 : 3 \cdot 2$$ | $$\dots$$ | $$\dots$$ |
| $$3 \cdot (4 + 2)^2$$ | $$\dots$$ | $$\dots$$ |

<details markdown="1">
<summary>Đáp án</summary>

- Dòng 1: Giá trị $$18 + 8 = 26$$.
- Dòng 2: Làm $$24 : 3$$ trước (trái sang phải), giá trị $$8 \cdot 2 = 16$$.
- Dòng 3: Làm $$4 + 2$$ trong ngoặc trước, rồi $$6^2 = 36$$, giá trị $$3 \cdot 36 = 108$$.

</details>

### Bậc 3: Phân tích và Chứng minh

Hãy đặt thêm các cặp dấu ngoặc tròn vào biểu thức $$12 + 18 : 3 \cdot 2$$ để nhận được hai giá trị khác nhau là $$20$$ và $$15$$.

<details markdown="1">
<summary>Đáp án</summary>

- Để được $$20$$: $$(12 + 18) : 3 \cdot 2 = 30 : 3 \cdot 2 = 10 \cdot 2 = 20$$.
- Để được $$15$$: $$12 + 18 : (3 \cdot 2) = 12 + 18 : 6 = 12 + 3 = 15$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Hai bạn Nam và Hùng cùng giải bài toán tìm $$x$$: $$15 - 2 \cdot x = 5$$. Nam viết: $$15 - 2 = 13$$, suy ra $$13 \cdot x = 5$$ (không tìm được $$x \in \mathbb{N}$$). Hùng viết: $$2 \cdot x = 15 - 5 = 10$$, suy ra $$x = 5$$. Ai đúng, ai sai? Chỉ ra lỗi sai cụ thể.

<details markdown="1">
<summary>Đáp án</summary>

Bạn **Hùng đúng**, bạn **Nam sai**. Trong biểu thức $$15 - 2 \cdot x$$, phép nhân $$2 \cdot x$$ có độ ưu tiên cao hơn phép trừ, nên không thể tách số $$2$$ ra để lấy $$15 - 2$$ trước. Phải giữ nguyên cả cụm $$2 \cdot x$$ làm số trừ: $$2 \cdot x = 15 - 5 = 10 \implies x = 5$$.

</details>

### Bậc 5: Khám phá mở rộng

Chỉ dùng đúng bốn chữ số $$4$$ và các phép tính $$+, -, \cdot, :$$ cùng dấu ngoặc (nếu cần), bạn hãy thử viết các biểu thức có giá trị lần lượt bằng $$0, 1, 2, 3, 4, 5$$.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính: $$5^2 - 3 \cdot 4 + 8 : 2$$.

<details markdown="1">
<summary>Đáp án</summary>

$$5^2 - 3 \cdot 4 + 8 : 2 = 25 - 12 + 4 = 13 + 4 = 17$$.

</details>

**Bài tập 2 (Thông hiểu).** Tìm số tự nhiên $$x$$ biết: $$3 \cdot (x + 5) - 2^3 = 19$$.

<details markdown="1">
<summary>Đáp án</summary>

$$3 \cdot (x + 5) - 8 = 19 \implies 3 \cdot (x + 5) = 27 \implies x + 5 = 9 \implies x = 4.$$

</details>

**Bài tập 3 (Vận dụng).** Bạn An mua $$3$$ quyển vở giá $$8\,000$$ đồng/quyển và $$2$$ chiếc bút giá $$5\,000$$ đồng/chiếc. An đưa tờ $$50\,000$$ đồng. Viết một biểu thức tính số tiền thừa và tính kết quả.

<details markdown="1">
<summary>Đáp án</summary>

Số tiền thừa là: $$50\,000 - (3 \cdot 8\,000 + 2 \cdot 5\,000) = 50\,000 - (24\,000 + 10\,000) = 16\,000$$ (đồng).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Biểu thức không có ngoặc: Luỹ thừa $$\longrightarrow$$ Nhân, chia (trái sang phải) $$\longrightarrow$$ Cộng, trừ (trái sang phải).
- Biểu thức có ngoặc: $$(~) \longrightarrow [~] \longrightarrow \{~\}$$.
- Khi tìm $$x$$, ta làm ngược thứ tự thực hiện phép tính, phá dần từ phép tính ngoài cùng vào trong.
</div>
