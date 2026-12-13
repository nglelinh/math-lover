---
layout: ttt_article
title: "Sử dụng nguyên lí cực hạn trong giải toán"
issue: "207"
order: 20
pages: "2–3"
section: "Dành cho các nhà toán học nhỏ"
author: "Cao Văn Dũng (Trường THPT chuyên Hà Nội Amsterdam)"
---

*Sử dụng nguyên lí cực hạn là một phương pháp được vận dụng cho nhiều dạng bài toán khác nhau, đặc biệt nó có ích khi giải các bài toán tổ hợp nói chung và hình học nói riêng. Nguyên lí cực hạn được phát biểu đơn giản như sau:*

**Nguyên lí 1:** *Trong một tập hữu hạn và khác rỗng các số thực luôn có thể chọn được số bé nhất và số lớn nhất.*

**Nguyên lí 2:** *Trong một tập khác rỗng các số tự nhiên luôn có thể chọn được số bé nhất.*

**Hệ quả:** *Nếu một tập hợp gồm các số hữu hạn và có vai trò như nhau thì ta có thể sắp xếp chúng theo thứ tự tăng dần hoặc giảm dần.*

*Khi vận dụng nguyên lí này, ta phải tiến hành các bước sau:*

**Bước 1.** *Chỉ ra rằng trong tất cả các giá trị cần khảo sát luôn tồn tại giá trị lớn nhất hoặc giá trị nhỏ nhất.*

**Bước 2.** *Xét bài toán trong trường hợp riêng khi nó nhận giá trị này (nhỏ nhất hoặc lớn nhất).*

**Bước 3.** *Chỉ ra một mâu thuẫn, tức là chỉ ra một giá trị còn nhỏ hơn (hay lớn hơn) giá trị ta đang khảo sát.*

*Sau đây chúng tôi xin đưa ra một số dạng toán điển hình có vận dụng nguyên lí cực hạn.*

### 1. Sử dụng nguyên lí cực hạn để giải các bài toán tổ hợp

**Bài toán 1.** Bảy người câu được 100 con cá. Biết rằng không có hai người nào câu được số cá như nhau. Chứng minh rằng có ba người câu được tổng cộng không ít hơn 50 con cá.

**Lời giải.** Ta sắp xếp những người câu cá theo thứ tự để số cá câu được của họ giảm dần. Như vậy người thứ nhất câu được nhiều cá nhất và người thứ bảy câu được ít cá nhất.

- Nếu người thứ tư câu được không ít hơn 15 con cá, thì ba người đầu câu được không ít hơn $$16 + 17 + 18 = 51$$ con cá.
- Nếu người thứ tư câu được không quá 14 con cá thì cả bốn người sau câu được không quá $$14 + 13 + 12 + 11 = 50$$ con cá. Như vậy ba người đầu câu được không ít hơn 50 con cá. Vậy ba người đầu luôn câu được tổng cộng không dưới 50 con cá.

**Bài toán 2.** Có 100 bạn, mỗi người cầm 1 quả bóng và chơi trò chuyền bóng theo quy tắc họ sẽ chuyền bóng của mình đến người đứng gần mình nhất. Chứng minh rằng không có bạn nào nhận được nhiều hơn 6 quả bóng.

**Lời giải.** Giả sử tồn tại bạn $$A$$ nhận được $$n$$ quả bóng từ các bạn $$A_1, A_2, \dots, A_n$$ với $$n > 6$$.

Ta có $$\widehat{A_1AA_2} + \widehat{A_2AA_3} + \dots + \widehat{A_nAA_1} = 360^\circ$$.

Gọi $$\widehat{A_iAA_j}$$ là góc nhỏ nhất trong $$n$$ góc này.

Khi đó

$$\widehat{A_iAA_j} \le \frac{360^\circ}{n} < \frac{360^\circ}{6} = 60^\circ.$$

Theo đề bài, vì $$A_i, A_j$$ truyền bóng đến $$A$$ nên $$AA_i < A_iA_j$$ và $$AA_j < A_iA_j$$.

Mặt khác trong tam giác $$A_iAA_j$$ có $$\widehat{A_iAA_j} < 60^\circ$$ nên $$A_iA_j$$ nhỏ hơn ít nhất một trong hai cạnh $$AA_i$$ hoặc $$AA_j$$, điều này vô lí.

Vậy không tồn tại bạn nào nhận được nhiều hơn 6 quả bóng.

**Bài toán 3.** Có 3 trường học, mỗi trường có $$n$$ học sinh. Mỗi học sinh quen với ít nhất $$n + 1$$ học sinh từ hai trường khác. Chứng minh rằng người ta có thể chọn ra từ mỗi trường một bạn sao cho ba học sinh được chọn đôi một quen nhau.

**Lời giải.** Gọi $$A$$ là học sinh có nhiều bạn nhất ở một trường khác. Gọi số bạn nhiều nhất này là $$k$$.

Giả sử $$A$$ ở trường thứ nhất và tập các bạn quen $$A$$ là $$M = \{B_1;\ B_2;\ \dots;\ B_k\}$$ ở trường thứ hai.

Cũng theo giả thiết, có ít nhất một học sinh $$C$$ ở trường thứ ba quen với $$A$$. Vì $$C$$ quen không quá $$k$$ học sinh ở trường thứ nhất nên theo giả thiết $$C$$ quen với ít nhất $$n + 1 - k$$ học sinh của trường thứ hai. Đặt $$N = \{D_1;\ D_2;\ \dots;\ D_m\}$$ là những người quen $$C$$ ở trường thứ hai thì $$m \ge n + 1 - k$$. Vì đều là tập con của tập hợp gồm $$n$$ học sinh và $$\lvert M \rvert + \lvert N \rvert \ge k + n + 1 - k = n + 1$$ nên $$M \cap N \ne \varnothing$$. Chọn $$B \in M \cap N$$ thì ta có $$A, B, C$$ đôi một quen nhau.

### 2. Sử dụng nguyên lí cực hạn để chứng minh bất đẳng thức

**Bài toán 4.** Cho $$a, b, c$$ là các số thực không âm thỏa mãn $$a + b + c = 1$$. Chứng minh rằng

$$-\frac{\sqrt{3}}{18} \le (a - b)(b - c)(c - a) \le \frac{\sqrt{3}}{18}.$$

**Lời giải.** Bất đẳng thức đã cho tương đương với

$$(a - b)^2(b - c)^2(c - a)^2 \le \frac{1}{108}.$$

Giả sử $$c$$ là số nhỏ nhất trong ba số, khi đó ta có $$(b - c)^2 = b^2 - bc - c(b - c) \le b^2$$, $$(c - a)^2 = a^2 - ac - c(a - c) \le a^2$$.

Suy ra $$(a - b)^2(b - c)^2(c - a)^2 \le (a - b)^2 a^2 b^2$$.

Ta sẽ chứng minh $$108(a - b)^2 a^2 b^2 \le 1$$.

Áp dụng bất đẳng thức AM-GM cho 3 số dương ta có

$$108(a - b)^2 a^2 b^2 = 6ab \cdot 6ab \cdot 3(a - b)^2 \le \left(\frac{6ab + 6ab + 3(a - b)^2}{3}\right)^3 = (a + b)^6 \le 1.$$

Vậy bài toán được chứng minh.

Đẳng thức xảy ra khi

$$\begin{cases} c = 0 \\ (a - b)^2 = 2ab \end{cases} \Leftrightarrow \begin{cases} c = 0 \\ a = (2 \pm \sqrt{3})b \end{cases}$$

và các hoán vị.

**Bài toán 5.** Cho $$a, b, c$$ là các số thực không âm. Chứng minh rằng

$$\frac{1}{a^2 - ab + b^2} + \frac{1}{b^2 - bc + c^2} + \frac{1}{c^2 - ca + a^2} \ge \frac{12}{(a + b + c)^2}.$$

**Lời giải.** Gọi $$c$$ là số nhỏ nhất trong ba số, ta có

$$\begin{aligned}
\frac{1}{a^2 - ab + b^2} + \frac{1}{b^2 - bc + c^2} + \frac{1}{c^2 - ca + a^2} &\ge \frac{1}{a^2 - ab + b^2} + \frac{1}{b^2} + \frac{1}{a^2} \\
&= \frac{1}{a^2 - ab + b^2} + \frac{a^2 - ab + b^2}{a^2 b^2} + \frac{1}{ab} \\
&\ge \frac{3}{ab} \ge \frac{12}{(a + b)^2} \ge \frac{12}{(a + b + c)^2}.
\end{aligned}$$

Đẳng thức xảy ra khi $$a = b$$, $$c = 0$$ và các hoán vị.

**Bài toán 6.** Cho $$x, y, z$$ là các số thực không âm thỏa mãn $$x^2 + y^2 + z^2 = 3$$. Tìm giá trị lớn nhất của biểu thức $$P = x^2y + y^2z + z^2x - xyz$$.

**Lời giải.** Không mất tính tổng quát, giả sử $$x \ge y \ge z \ge 0$$. Ta có $$z(y - x)(y - z) \le 0$$

$$\Leftrightarrow y^2z - xyz - yz^2 + z^2x \le 0$$

$$\Leftrightarrow x^2y + y^2z + z^2x - xyz \le x^2y + yz^2$$

$$\Leftrightarrow P^2 \le y^2(x^2 + z^2)^2.$$

Áp dụng bất đẳng thức AM-GM cho 3 số dương ta có

$$2y^2 \cdot (x^2 + z^2) \cdot (x^2 + z^2) \le \left(\frac{2(x^2 + y^2 + z^2)}{3}\right)^3 = 8.$$

Suy ra $$P^2 \le 4$$. Đẳng thức xảy ra khi

$$x = y = z = 1 \quad \text{hoặc} \quad \begin{cases} z = 0 \\ x^2 = 2y^2 \end{cases} \Leftrightarrow \begin{cases} x = \sqrt{2} \\ y = 1 \\ z = 0. \end{cases}$$

Vậy $$P_{\max} = 2$$ khi $$(x;\ y;\ z) = (1;\ 1;\ 1)$$ hoặc $$(x;\ y;\ z) = (\sqrt{2};\ 1;\ 0)$$ và các hoán vị.

*(Kì sau đăng tiếp)*
