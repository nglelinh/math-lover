---
layout: post
title: "Biến đổi đơn giản căn thức bậc hai"
chapter: '38'
order: 2
lang: vi
categories:
- chapter38
lesson_type: required
excerpt: "Khai phương một tích và một thương, đưa thừa số ra ngoài hoặc vào trong dấu căn và trục căn thức ở mẫu."
---

Làm thế nào tính nhanh $$\sqrt{18} + \sqrt{50} - \sqrt{8}$$? Thoạt nhìn ba căn thức chẳng liên quan gì nhau, nhưng khi rút gọn chúng về cùng một "họ" $$\sqrt{2}$$, biểu thức bỗng thu gọn lại thành $$3\sqrt{2} + 5\sqrt{2} - 2\sqrt{2} = 6\sqrt{2}$$.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- áp dụng phép **khai phương một tích** ($$\sqrt{AB} = \sqrt{A}\sqrt{B}$$) và **khai phương một thương** ($$\sqrt{\dfrac{A}{B}} = \dfrac{\sqrt{A}}{\sqrt{B}}$$);
- **đưa thừa số ra ngoài dấu căn** ($$\sqrt{A^2 B} = \lvert A \rvert \sqrt{B}$$) và **đưa thừa số vào trong dấu căn**;
- **trục căn thức ở mẫu** bằng cách nhân với căn thức hoặc **biểu thức liên hợp** $$(A - B)(A + B) = A^2 - B^2$$.

</div>

## Bài toán mở đầu

Một thợ mộc có hai tấm gỗ hình vuông nhỏ với diện tích lần lượt là $$18\text{ dm}^2$$ và $$8\text{ dm}^2$$, cùng một tấm gỗ hình vuông lớn có diện tích $$50\text{ dm}^2$$. Ông muốn kiểm tra xem nếu đặt hai tấm gỗ nhỏ cạnh nhau thì tổng chiều dài cạnh của chúng ($$\sqrt{18} + \sqrt{8}$$) lớn hơn, nhỏ hơn hay bằng đúng cạnh tấm gỗ lớn ($$\sqrt{50}$$).

Nếu không có máy tính cầm tay để bấm xấp xỉ thập phân, làm sao khẳng định chắc chắn mối quan hệ giữa $$\sqrt{18} + \sqrt{8}$$ và $$\sqrt{50}$$? Hơn nữa, nếu một phép đo cho kết quả là $$\dfrac{4}{\sqrt{5} - 1}\text{ dm}$$, làm sao viết lại số đó sao cho mẫu số không còn chứa dấu căn vô tỉ?

**Câu hỏi:** Phép khai phương tuân theo quy tắc nào đối với tích, thương và tổng? Làm thế nào để đưa các căn thức khác nhau về cùng một "căn đồng dạng" và khử dấu căn ở mẫu số?

## Trực giác và Khám phá

Trước hết, hãy kiểm tra xem dấu căn có "tách" được qua phép cộng hay không. Với $$A = 9$$ và $$B = 16$$:
- $$\sqrt{9 + 16} = \sqrt{25} = 5$$.
- $$\sqrt{9} + \sqrt{16} = 3 + 4 = 7$$.

Rõ ràng $$5 \neq 7$$, nên **không bao giờ** tách căn qua phép cộng hoặc trừ! Ngược lại, với phép nhân thì $$\sqrt{9 \cdot 16} = \sqrt{144} = 12$$ và $$\sqrt{9} \cdot \sqrt{16} = 3 \cdot 4 = 12$$ — hoàn toàn bằng nhau, vì $$(\sqrt{A}\sqrt{B})^2 = (\sqrt{A})^2(\sqrt{B})^2 = A \cdot B$$.

Nhờ tính chất khai phương một tích này, ta có thể "lôi" những phần chính phương ra khỏi dấu căn để lộ ra phần căn đồng dạng bên trong. Hãy bấm chạy thử minh họa tương tác dưới đây để quan sát từng bước đưa thừa số ra ngoài dấu căn:

{% include interactive-frame.html path="interactives/chapter38/sqrt-simplify.html" title="Minh hoạ: Đưa thừa số ra ngoài dấu căn" description="Quan sát từng bước tách số chính phương và đưa thừa số ra ngoài dấu căn." height="240px" %}

Còn việc **trục căn thức ở mẫu** thì sao? Chia $$4$$ cho số vô tỉ $$\sqrt{5} - 1 \approx 1{,}2360679\dots$$ bằng tay cực kỳ vất vả. Nhưng nếu nhớ đến hằng đẳng thức hiệu hai bình phương $$(a - b)(a + b) = a^2 - b^2$$, ta chỉ việc nhân cả tử và mẫu với **biểu thức liên hợp** $$(\sqrt{5} + 1)$$: các dấu căn ở mẫu bị bình phương và biến mất ngay lập tức ($$5 - 1 = 4$$), biến phép chia vô tỉ thành phép tính nguyên gọn nhẹ!

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Khai phương một tích và một thương).** Với các biểu thức $$A \ge 0, B \ge 0$$:

$$\sqrt{A \cdot B} = \sqrt{A} \cdot \sqrt{B}, \qquad \sqrt{\dfrac{A}{B}} = \dfrac{\sqrt{A}}{\sqrt{B}} \quad (B > 0).$$
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc 1 (Đưa thừa số ra ngoài hoặc vào trong dấu căn).**
- **Đưa ra ngoài dấu căn:** Với $$B \ge 0$$, ta có:

  $$\sqrt{A^2 B} = \lvert A \rvert \sqrt{B} = \begin{cases} A\sqrt{B} & \text{nếu } A \ge 0, \\ -A\sqrt{B} & \text{nếu } A < 0. \end{cases}$$

- **Đưa vào trong dấu căn:** Với $$B \ge 0$$, ta giữ nguyên dấu ở ngoài nếu $$A < 0$$:

  $$A\sqrt{B} = \begin{cases} \sqrt{A^2 B} & \text{nếu } A \ge 0, \\ -\sqrt{A^2 B} & \text{nếu } A < 0. \end{cases}$$
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc 2 (Trục căn thức ở mẫu).**
- Với biểu thức $$B > 0$$: $$\dfrac{A}{\sqrt{B}} = \dfrac{A\sqrt{B}}{B}$$.
- Với các biểu thức $$A \ge 0, B \ge 0, A \neq B$$:

  $$\dfrac{C}{\sqrt{A} \pm \sqrt{B}} = \dfrac{C(\sqrt{A} \mp \sqrt{B})}{A - B}.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp cần tránh.**
1. **Tách căn của tổng/hiệu:** Tuyệt đối không viết $$\sqrt{A + B} = \sqrt{A} + \sqrt{B}$$ hoặc $$\sqrt{a^2 + b^2} = a + b$$. Phép khai phương chỉ tách được cho **tích** và **thương**.
2. **Đưa số âm vào trong dấu căn bị mất dấu trừ:** Viết $$-2\sqrt{3} = \sqrt{(-2)^2 \cdot 3} = \sqrt{12}$$ là **sai** (vế trái âm, vế phải dương!). Đúng phải là $$-2\sqrt{3} = -\sqrt{2^2 \cdot 3} = -\sqrt{12}$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đưa thừa số ra ngoài dấu căn để rút gọn).** Rút gọn biểu thức: $$P = \sqrt{48} - 2\sqrt{27} + \sqrt{75}$$.

*Lời giải.*
Tách mỗi số dưới căn thành tích của một số chính phương lớn nhất với $$3$$:

$$P = \sqrt{16 \cdot 3} - 2\sqrt{9 \cdot 3} + \sqrt{25 \cdot 3} = 4\sqrt{3} - 2 \cdot 3\sqrt{3} + 5\sqrt{3} = (4 - 6 + 5)\sqrt{3} = 3\sqrt{3}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Đưa thừa số vào trong dấu căn để so sánh và rút gọn).**
1. So sánh $$3\sqrt{5}$$ và $$2\sqrt{11}$$.
2. Rút gọn biểu thức $$x\sqrt{\dfrac{3}{x^2}}$$ với $$x < 0$$.

*Lời giải.*
1. Đưa thừa số dương vào trong dấu căn: $$3\sqrt{5} = \sqrt{3^2 \cdot 5} = \sqrt{45}$$ và $$2\sqrt{11} = \sqrt{2^2 \cdot 11} = \sqrt{44}$$.
   Vì $$45 > 44$$ nên $$\sqrt{45} > \sqrt{44}$$, tức $$3\sqrt{5} > 2\sqrt{11}$$.
2. Vì $$x < 0$$, khi đưa $$x$$ vào trong dấu căn ta phải để lại dấu trừ ở phía trước:

   $$x\sqrt{\dfrac{3}{x^2}} = -\sqrt{x^2 \cdot \dfrac{3}{x^2}} = -\sqrt{3}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Trục căn thức ở mẫu bằng biểu thức liên hợp).** Trục căn thức ở mẫu: $$\dfrac{4}{\sqrt{5} - 1}$$.

*Lời giải.*
Nhân cả tử và mẫu với biểu thức liên hợp $$(\sqrt{5} + 1)$$:

$$\dfrac{4}{\sqrt{5} - 1} = \dfrac{4(\sqrt{5} + 1)}{(\sqrt{5} - 1)(\sqrt{5} + 1)} = \dfrac{4(\sqrt{5} + 1)}{5 - 1} = \dfrac{4(\sqrt{5} + 1)}{4} = \sqrt{5} + 1.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Rút gọn biểu thức chứa căn có biến).** Rút gọn biểu thức:

$$R = \left(\dfrac{1}{\sqrt{x} - 1} + \dfrac{1}{\sqrt{x} + 1}\right) \cdot \dfrac{x - 1}{2} \qquad (x \ge 0,\; x \neq 1).$$

*Lời giải.*
Quy đồng trong ngoặc với $$\text{MTC} = (\sqrt{x} - 1)(\sqrt{x} + 1) = x - 1$$:

$$\dfrac{1}{\sqrt{x} - 1} + \dfrac{1}{\sqrt{x} + 1} = \dfrac{(\sqrt{x} + 1) + (\sqrt{x} - 1)}{(\sqrt{x} - 1)(\sqrt{x} + 1)} = \dfrac{2\sqrt{x}}{x - 1}.$$

Nhân với $$\dfrac{x - 1}{2}$$:

$$R = \dfrac{2\sqrt{x}}{x - 1} \cdot \dfrac{x - 1}{2} = \sqrt{x}.$$
</div>

## Ứng dụng

1. **Giải bài toán ba tấm gỗ ở phần mở đầu.** Đưa thừa số ra ngoài dấu căn:
   - $$\sqrt{18} = \sqrt{9 \cdot 2} = 3\sqrt{2}\text{ dm}$$;
   - $$\sqrt{8} = \sqrt{4 \cdot 2} = 2\sqrt{2}\text{ dm}$$;
   - $$\sqrt{50} = \sqrt{25 \cdot 2} = 5\sqrt{2}\text{ dm}$$.

   Tổng cạnh hai tấm gỗ nhỏ là $$3\sqrt{2} + 2\sqrt{2} = 5\sqrt{2} = \sqrt{50}\text{ dm}$$ — bằng **chính xác** cạnh của tấm gỗ lớn!

2. **Bí mật tỉ lệ khổ giấy A4.** Các khổ giấy chuẩn quốc tế (A3, A4, A5) được thiết kế sao cho tỉ lệ chiều dài trên chiều rộng luôn bằng $$\sqrt{2} : 1$$. Khi ta gập đôi tờ A4 theo chiều dài để được tờ A5, chiều dài mới chính là chiều rộng cũ ($$1$$), còn chiều rộng mới là một nửa chiều dài cũ ($$\dfrac{\sqrt{2}}{2}$$). Nhờ phép trục căn thức ở mẫu, tỉ lệ mới của tờ A5 là:

   $$\dfrac{1}{\dfrac{\sqrt{2}}{2}} = \dfrac{2}{\sqrt{2}} = \dfrac{2\sqrt{2}}{2} = \sqrt{2}.$$

   Tỉ lệ hình dáng không hề thay đổi sau mỗi lần gập đôi!

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa rút gọn căn thức và trục căn thức ở mẫu]({{ site.baseurl }}/public/images/chapter38/ex_27_02_sqrt_simplify.svg)

1. Rút gọn các biểu thức sau:
   a) $$\sqrt{12} + \sqrt{27} - \sqrt{48}$$; $$\qquad$$ b) $$\sqrt{\dfrac{25}{16}} \cdot \sqrt{\dfrac{64}{9}}$$.
2. Trục căn thức ở mẫu:
   a) $$\dfrac{10}{\sqrt{5}}$$; $$\qquad$$ b) $$\dfrac{2}{\sqrt{3} - 1}$$.

<details markdown="1">
<summary>Đáp án</summary>

1. a) $$2\sqrt{3} + 3\sqrt{3} - 4\sqrt{3} = \sqrt{3}$$.
   b) $$\dfrac{5}{4} \cdot \dfrac{8}{3} = \dfrac{10}{3}$$.
2. a) $$\dfrac{10\sqrt{5}}{5} = 2\sqrt{5}$$.
   b) $$\dfrac{2(\sqrt{3} + 1)}{3 - 1} = \sqrt{3} + 1$$.

</details>

### Bậc 2: Hiểu khái niệm

1. Đưa thừa số ra ngoài dấu căn: $$\sqrt{4x^2 y}$$ với $$x < 0$$ và $$y \ge 0$$.
2. Tìm biểu thức liên hợp của $$\sqrt{x} + 3$$ (với $$x \ge 0$$) và tính tích của chúng.

<details markdown="1">
<summary>Đáp án</summary>

1. $$\sqrt{4x^2 y} = \sqrt{(2x)^2 y} = \lvert 2x \rvert \sqrt{y} = -2x\sqrt{y}$$ (vì $$x < 0$$).
2. Biểu thức liên hợp là $$\sqrt{x} - 3$$. Tích: $$(\sqrt{x} + 3)(\sqrt{x} - 3) = x - 9$$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Rút gọn tổng sau bằng cách trục căn thức ở mẫu từng số hạng:

   $$S = \dfrac{1}{\sqrt{1} + \sqrt{2}} + \dfrac{1}{\sqrt{2} + \sqrt{3}} + \dfrac{1}{\sqrt{3} + \sqrt{4}} + \dots + \dfrac{1}{\sqrt{99} + \sqrt{100}}.$$

2. Chứng minh rằng $$\dfrac{a + b}{2} \ge \sqrt{ab}$$ với mọi $$a \ge 0, b \ge 0$$ (bất đẳng thức Cô-si).

<details markdown="1">
<summary>Đáp án</summary>

1. Với mỗi số hạng tổng quát ($$k \ge 1$$):

   $$\dfrac{1}{\sqrt{k} + \sqrt{k + 1}} = \dfrac{\sqrt{k + 1} - \sqrt{k}}{(k + 1) - k} = \sqrt{k + 1} - \sqrt{k}.$$

   Cộng dồn từ $$k = 1$$ đến $$k = 99$$, các số hạng giữa triệt tiêu nhau:

   $$S = (\sqrt{2} - \sqrt{1}) + (\sqrt{3} - \sqrt{2}) + \dots + (\sqrt{100} - \sqrt{99}) = \sqrt{100} - \sqrt{1} = 10 - 1 = 9.$$

2. Xét hiệu $$\dfrac{a + b}{2} - \sqrt{ab} = \dfrac{a - 2\sqrt{ab} + b}{2} = \dfrac{(\sqrt{a} - \sqrt{b})^2}{2} \ge 0$$ với mọi $$a, b \ge 0$$. Đẳng thức xảy ra khi $$a = b$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Bạn Tâm rút gọn $$\dfrac{x - 9}{\sqrt{x} - 3}$$ ($$x \ge 0, x \neq 9$$) bằng cách nhân liên hợp cả tử và mẫu với $$(\sqrt{x} + 3)$$. Bạn Phúc lại phân tích tử thức thành $$(\sqrt{x} - 3)(\sqrt{x} + 3)$$ rồi rút gọn ngay. Cách nào nhanh hơn? Cả hai cách có cho cùng kết quả không?
2. Có bạn khẳng định: "Khi $$a < 0$$, $$\sqrt{a^2 b}$$ không xác định vì $$a$$ âm". Nhận xét câu nói này đúng hay sai?

<details markdown="1">
<summary>Đáp án</summary>

1. Cách của bạn Phúc nhanh hơn nhiều vì tránh được phép nhân phân phối phức tạp trên tử: $$\dfrac{(\sqrt{x} - 3)(\sqrt{x} + 3)}{\sqrt{x} - 3} = \sqrt{x} + 3$$. Cả hai cách đều cho cùng kết quả là $$\sqrt{x} + 3$$.
2. **Sai!** Vì $$a^2 > 0$$ ngay cả khi $$a < 0$$. Biểu thức $$\sqrt{a^2 b}$$ chỉ phụ thuộc vào dấu của $$b$$: nó hoàn toàn xác định khi $$b \ge 0$$, và khi đó $$\sqrt{a^2 b} = \lvert a \rvert \sqrt{b} = -a\sqrt{b}$$.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu mẫu thức có tới ba căn thức dạng $$\dfrac{1}{\sqrt{2} + \sqrt{3} + \sqrt{5}}$$, làm thế nào áp dụng ý tưởng "nhân liên hợp" hai lần liên tiếp để trục hoàn toàn căn thức ở mẫu?
2. Hãy kiểm tra xem nếu $$\sqrt{a + b} = \sqrt{a} + \sqrt{b}$$ với $$a, b \ge 0$$ thì bắt buộc một trong hai số $$a$$ hoặc $$b$$ phải bằng giá trị nào? (Gợi ý: bình phương hai vế).

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Tính: $$\sqrt{16 \cdot 25}$$ và $$\sqrt{\dfrac{49}{81}}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\sqrt{16 \cdot 25} = 4 \cdot 5 = 20$$; $$\quad \sqrt{\dfrac{49}{81}} = \dfrac{7}{9}$$.

</details>

**Bài tập 2 (Thông hiểu).** Rút gọn biểu thức: $$Q = 2\sqrt{18} + \sqrt{32} - \sqrt{50}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$Q = 2 \cdot 3\sqrt{2} + 4\sqrt{2} - 5\sqrt{2} = 6\sqrt{2} + 4\sqrt{2} - 5\sqrt{2} = 5\sqrt{2}$$.

</details>

**Bài tập 3 (Vận dụng).** Trục căn thức ở mẫu và rút gọn: $$M = \dfrac{6}{\sqrt{7} + 2} - \sqrt{28}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{6}{\sqrt{7} + 2} = \dfrac{6(\sqrt{7} - 2)}{7 - 4} = 2(\sqrt{7} - 2) = 2\sqrt{7} - 4$$.
Mà $$\sqrt{28} = 2\sqrt{7}$$, nên $$M = (2\sqrt{7} - 4) - 2\sqrt{7} = -4$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Phép khai phương chỉ tách được cho **tích và thương**, **tuyệt đối không** tách cho tổng ($$\sqrt{A + B} \neq \sqrt{A} + \sqrt{B}$$).
- **Đưa thừa số ra ngoài dấu căn:** $$\sqrt{A^2 B} = \lvert A \rvert \sqrt{B}$$ ($$B \ge 0$$); khi đưa số âm $$A < 0$$ vào trong dấu căn phải giữ dấu trừ phía trước: $$A\sqrt{B} = -\sqrt{A^2 B}$$.
- **Trục căn thức ở mẫu:** Gặp $$\sqrt{B}$$ thì nhân với $$\sqrt{B}$$; gặp $$\sqrt{A} \pm \sqrt{B}$$ thì nhân tử và mẫu với **liên hợp** $$\sqrt{A} \mp \sqrt{B}$$.
</div>
