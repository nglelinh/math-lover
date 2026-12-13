---
layout: ttt_article
title: "Vài kinh nghiệm dạy toán phát triển tư duy cho đối tượng lớp 6"
issue: "173-174"
section: "Chuyện dạy & học Toán"
author: "Nguyễn Thị Bính (Hà Nội)"
pages: "37-38"
order: 370
---

*Phát triển tư duy toán học là nhiệm vụ của giáo viên (GV) Toán đối với mọi đối tượng học sinh (HS) nói chung. Trong cấp học Trung học cơ sở, các em HS lớp 6 là đối tượng cần được chú ý nhất. Từ chỗ học một cô, cô đọc gì ghi nấy, học nấy đến việc tiếp xúc với hơn mười thầy cô ở các bộ môn khác nhau. Mỗi thầy cô một phương pháp dạy, giáo dục khác nhau, đã làm các em bỡ ngỡ rất nhiều. Khối lượng kiến thức lại nhiều gấp bội. Riêng bộ môn Toán các em đã phải làm quen với những khái niệm trừu tượng hơn, nhiều loại số hơn, lại còn biểu diễn các số bằng các chữ nữa...!*

*Với suy nghĩ như trên, tôi nghĩ rằng việc tập trung dạy tinh giản, ngắn gọn, dễ hiểu để HS lớp 6 hiểu được chính xác và vững chắc kiến thức của sách giáo khoa là quan trọng nhất. Tuy nhiên trong quá trình dạy học, việc giúp HS xâu chuỗi các kiến thức cơ bản để phát triển tư duy, rèn luyện óc sáng tạo, có thói quen đào sâu suy nghĩ là một việc mà người thầy phải làm được thường xuyên, trong mọi bài giảng. Sau đây tôi xin nêu một vài vấn đề mà tôi đã áp dụng.*

## I. Phát triển một bài toán

Dạy bài **RÚT GỌN PHÂN SỐ** ở lớp 6. Sau khi giúp HS vận dụng tính chất cơ bản của phân số để hiểu thế nào là rút gọn phân số, thế nào là phân số tối giản, HS đều giải được bài tập: rút gọn phân số

$$
\frac{198}{126} = \frac{99}{63} = \frac{33}{21} = \frac{11}{7}, \quad \text{hoặc}
$$

$$
\frac{198}{126} = \frac{66}{42} = \frac{11}{7}, \quad \text{hoặc}
$$

$$
\frac{198}{126} = \frac{22}{14} = \frac{11}{7}, \quad \text{hoặc}
$$

$$\operatorname{ƯCLN}(198; 126) = 18$$ nên $$\dfrac{198}{126} = \dfrac{11}{7}$$.

GV có thể đặt câu hỏi: Vậy tử số và mẫu số trên có thể cùng chia hết cho những số tự nhiên nào? Tất nhiên sau các cách giải nêu trên, HS sẽ trả lời được: cùng chia hết cho $$2; 3; 6; 9; 18$$.

Nhưng liệu đã hết chưa? Hoặc nếu câu hỏi ấy đặt ra với một phân số có tử và mẫu lớn hơn nhiều thì làm thế nào để biết hết được các ước số chung?

Với câu hỏi này, HS phải tìm tất cả những số tự nhiên là ước chung của tử và mẫu. Từ đó các em tìm ra phương pháp giải loại bài tập này là:

- Tìm ƯCLN của tử và mẫu.
- Tìm tập hợp tất cả các ước của ƯCLN, đây chính là đáp số của bài toán.

Trở lại câu hỏi trên, ta có lời giải:

$$\operatorname{ƯCLN}(198; 126) = 18$$.

$$\operatorname{Ư}(18) = \{1; 2; 3; 6; 9; 18\}$$.

Như vậy phân số $$\dfrac{198}{126}$$ có thể rút gọn khi cùng chia tử và mẫu cho $$2; 3; 6; 9; 18$$. Yên tâm rằng không "sót" một đáp số nào nhưng để được phân số tối giản thì phải cùng chia tử và mẫu cho ƯCLN của chúng.

**Hãy phát triển tiếp thành bài toán sau:**

**Bài toán.** *Có thể rút gọn phân số $$\dfrac{12k + 21}{12k + 12}$$ ($$k \in \mathbb{N}$$) bằng cách chia tử và mẫu cho những số tự nhiên nào?*

**Gợi ý.** Để giải bài toán này, vấn đề là đi tìm $$\operatorname{ƯCLN}(12k + 21; 12k + 12)$$.

Đối với HS lớp 6 điều này quả là khó vì các em chưa được làm quen với vấn đề có tính chất tổng quát, trừu tượng. Ta hãy dẫn dắt các em dựa vào kiến thức đã học để tìm được lời giải.

Gọi $$d = \operatorname{ƯCLN}(12k + 21; 12k + 12)$$.

Tức là

$$
\begin{cases}
12k + 21 \mathrel{\vdots} d \\
12k + 12 \mathrel{\vdots} d
\end{cases} \Rightarrow 9 \mathrel{\vdots} d.
$$

Nhưng với $$k$$ bất kì thì $$12 \mathrel{\vdots} d$$, suy ra $$d = 3$$.

Lúc đó $$\dfrac{12k + 21}{12k + 12} = \dfrac{4k + 7}{4k + 4}$$.

Bây giờ, các em có thể vận dụng một cách dễ dàng bài toán sau:

**Bài toán.** *Chứng tỏ phân số $$\dfrac{12n + 1}{30n + 2}$$ là phân số tối giản với mọi $$n \in \mathbb{N}$$.*

Rõ ràng chỉ cần áp dụng phương pháp như trên, nếu tìm ra $$d = 1$$ là xong.

Đặt $$\operatorname{ƯCLN}(12n + 1; 30n + 2) = d$$. Khi đó ta có

$$
\begin{cases}
12n + 1 \mathrel{\vdots} d \\
30n + 2 \mathrel{\vdots} d
\end{cases} \Rightarrow \begin{cases}
60n + 5 \mathrel{\vdots} d \\
60n + 4 \mathrel{\vdots} d
\end{cases} \Rightarrow 1 \mathrel{\vdots} d \Rightarrow d = 1.
$$

Tử và mẫu của phân số trên chỉ có thể cùng chia hết được cho 1 nên phân số là tối giản, với mọi $$n \in \mathbb{N}$$.

Đến đây, nếu người thầy khéo tổ chức, gây được hứng thú tìm tòi cho HS thì các em có thể tự ra cho mình vô vàn các phân số để chứng minh sự tối giản và nắm được quy luật để tìm ra các phân số đó. Đây chính là lúc người thầy cho trò "xem", "bí quyết", "tự ra" đề toán của mình.

Nào, hãy "đẩy" tiếp tư duy của học trò. HS cũng cần được hiểu thêm rằng: Tùy theo các giá trị của $$k \in \mathbb{N}$$ mà phân số tối giản. Hãy ra 1 phân số để có câu hỏi khác đi một chút: "Tìm $$n \in \mathbb{N}$$ để phân số là tối giản?"

Trò thông minh sẽ ra đề rất nhanh, như dạng bài toán sau đây:

**Bài toán.** *Tìm $$n \in \mathbb{N}$$ để phân số $$\dfrac{n + 9}{n - 6}$$ là phân số tối giản.*

**Lời giải.** Phân số $$\dfrac{n + 9}{n - 6}$$ là tối giản khi và chỉ khi $$\operatorname{ƯCLN}(n + 9; n - 6) = 1$$.

$$
\Leftrightarrow \operatorname{ƯCLN}(n - 6; 15) = 1
$$

$$
\Leftrightarrow n - 6 \not\mathrel{\vdots} 3 \text{ và } n - 6 \not\mathrel{\vdots} 5
$$

$$
\Leftrightarrow n \not\mathrel{\vdots} 3 \text{ và } n - 1 \not\mathrel{\vdots} 5
$$

$$\Leftrightarrow n \ne 3k$$ và $$n \ne 5k + 1$$ thì phân số đã cho luôn là phân số tối giản.

Kết quả của bài toán cũng làm HS mở mang thêm tầm hiểu biết: không thể chỉ ra hết $$n$$ là những số cụ thể nào thỏa mãn đề bài, những số đó không có dạng $$3k$$ và $$5k + 1$$. GV cũng cần yêu cầu HS tìm 1 số đáp số cụ thể để minh họa, có như vậy các em mới hiểu thấu đáo vấn đề.

## II. Khai thác vấn đề

*Khai thác một bài học, một bài toán là một công việc đòi hỏi trí thông minh, sáng tạo và nó cũng đem lại cho ta nhiều điều thú vị. Liệu vấn đề rút gọn phân số còn có thể khai thác thêm khía cạnh nào nữa?*

Hãy cho HS làm bài toán đơn giản: rút gọn phân số $$\dfrac{18}{3}$$.

**Nhận xét.** Ồ, dễ quá, đáp số là 6. Một phân số lại có thể là một số tự nhiên.

**GV:** Vậy khi nào phân số $$\dfrac{a}{b}$$ là một số tự nhiên?

**HS:** khi $$a \mathrel{\vdots} b$$.

Từ đó ta dẫn HS đến bài toán sau:

**Bài toán.** *Tìm số tự nhiên $$n$$ để phân số $$\dfrac{18}{n + 2}$$ có giá trị là số tự nhiên.*

Chắc chắn HS giải được: $$n + 2 \in \operatorname{Ư}(18) \Rightarrow n + 2 \in \{1; 2; 3; 6; 9; 18\} \Rightarrow n \in \{0; 1; 4; 7; 16\}$$.

*(Kì sau đăng tiếp)*
