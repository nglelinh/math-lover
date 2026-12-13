---
layout: ttt_article
title: "Sử dụng yếu tố bất biến để giải một số bài toán số học"
issue: "197-198"
section: "Khám phá"
author: "Ngô Thượng Thủy (GV. THCS Độc Lập, TP. Thái Nguyên, Thái Nguyên)"
pages: "42-43"
order: 420
---

*Trong một số bài toán số học nếu sử dụng yếu tố bất biến thì ta sẽ tìm được lời giải của bài toán một cách dễ dàng. Sau đây ta sẽ xét một số bài toán minh họa.*

**Bài toán 1.** Hai bạn An và Bình chơi cờ vua với nhau. Sau mỗi ván cờ, người thắng được $$2$$ điểm, người thua được $$0$$ điểm và nếu hòa thì mỗi người được $$1$$ điểm. Hỏi sau một số ván thi đấu nào đó, có thể xảy ra trường hợp bạn An được $$10$$ điểm và bạn Bình được $$15$$ điểm hay không? Vì sao?

**Lời giải.** Ta thấy sau mỗi ván cờ, tổng số điểm của hai bạn An và Bình sẽ tăng thêm $$2$$ điểm; mà ban đầu tổng số điểm của hai bạn là $$0$$ điểm. Suy ra, ở mọi thời điểm tổng số điểm của hai bạn luôn là số chẵn.

Vì $$10 + 15 = 25$$ là số lẻ nên không thể xảy ra trường hợp bạn An được $$10$$ điểm và bạn Bình được $$15$$ điểm sau một số ván thi đấu nào đó.

**Nhận xét.** *Điều mấu chốt của bài toán này là tổng số điểm của hai bạn luôn là số chẵn sau mỗi ván cờ. Đây cũng chính là yếu tố bất biến của bài toán mà chúng ta cần tìm ra.*

**Bài toán 2.** Bạn Nam viết lên bảng các số tự nhiên liên tiếp từ $$1$$ đến $$2019$$. Sau đó, bạn thực hiện một trò chơi như sau: Mỗi lần xóa đi hai số tự nhiên bất kì trong các số đó và viết lên bảng một số mới bằng tổng các lập phương của hai số đã xóa. Việc làm này thực hiện liên tiếp đến khi trên bảng còn lại đúng một số. Hỏi số đó có chia hết cho $$6$$ không? Vì sao?

**Lời giải.** Tổng của $$2019$$ số trên bảng lúc đầu là

$$
S = 1 + 2 + 3 + \ldots + 2019 = 1010 \cdot 2019.
$$

Ta thấy $$S$$ chia hết cho $$6$$.

Sau mỗi lần xóa đi hai số bất kì và thay vào đó là tổng các lập phương của hai số đó, chẳng hạn xóa hai số $$a$$ và $$b$$ thì tổng các số còn lại trên bảng tăng một lượng là

$$
T = a^3 + b^3 - a - b = a(a - 1)(a + 1) + b(b + 1)(b - 1) \vdots 6.
$$

Suy ra ở mọi thời điểm tổng các số còn lại trên bảng luôn chia hết cho $$6$$ (yếu tố bất biến).

Vậy đến khi trên bảng còn lại đúng một số thì số đó chia hết cho $$6$$.

**Bài toán 3.** Cho $$n$$ là một số nguyên dương lẻ. Ta viết các số $$1,\; 2,\; 3,\; \ldots,\; 2n$$ lên bảng. Ta thực hiện việc xóa hai số bất kì trên bảng, chẳng hạn là $$a$$ và $$b$$ và thay vào đó số $$\lvert a - b \rvert$$. Việc đó được thực hiện đến khi trên bảng còn lại đúng một số. Hỏi đó là số lẻ hay số chẵn? Vì sao?

**Lời giải.** Gọi $$S$$ là tổng của $$2n$$ số trên bảng ban đầu.

Ta có $$S = 1 + 2 + 3 + \ldots + 2n = n(2n + 1)$$ là số lẻ.

Sau mỗi lần xóa đi hai số, chẳng hạn là $$a, b$$ và thay vào đó số $$\lvert a - b \rvert$$ thì tổng các số trên bảng giảm đi một lượng là $$T = a + b - \lvert a - b \rvert$$ là số chẵn.

Do đó tổng các số còn lại trên bảng ở mọi thời điểm luôn là số lẻ.

Vậy đến khi trên bảng còn lại đúng một số thì đó phải là số lẻ.

**Nhận xét.** *Yếu tố bất biến của bài toán là: “Tổng các số còn lại trên bảng luôn là số lẻ sau mỗi lần xóa”.*

**Bài toán 4.** Trên bảng, người ta viết $$2019$$ dấu $$(-)$$ và $$2020$$ dấu $$(+)$$. Ta thực hiện việc xóa hai dấu bất kì trên bảng theo nguyên tắc sau:

Nếu hai dấu bị xóa đi giống nhau, ta thay bằng một dấu $$(+)$$;

Nếu hai dấu bị xóa đi khác nhau, ta thay bằng một dấu $$(-)$$.

Thực hiện việc đó đến khi trên bảng còn lại đúng một dấu. Hỏi đó là dấu gì? Vì sao?

**Lời giải.** Ta phát biểu lại bài toán như sau:

“Ta thay $$2020$$ dấu $$(+)$$ trên bảng bởi $$2020$$ số $$1$$ và $$2019$$ dấu $$(-)$$ là $$2019$$ số $$-1$$. Mỗi lần ta xóa hai số và thay vào đó là một số bằng tích hai số vừa xóa. Hỏi số cuối cùng còn lại trên bảng là số nào?”.

Sau mỗi lần thực hiện trò chơi thì tích các số trên bảng không thay đổi.

Do đó số cuối cùng còn lại trên bảng là

$$
1^{2020} \cdot (-1)^{2019} = -1.
$$

Vậy cuối cùng trên bảng còn lại dấu $$(-)$$.

**Nhận xét.** *Yếu tố bất biến của bài toán là số dấu trừ trên bảng ở mọi thời điểm luôn là số lẻ (số các số $$-1$$ trên bảng ở mọi thời điểm luôn là số lẻ).*

**Bài toán 5.** Trên một bảng đen, ta viết ba số $$\sqrt{2}$$, $$2$$, $$\dfrac{1}{\sqrt{2}}$$. Ta bắt đầu thực hiện một trò chơi như sau: Mỗi lần chơi ta xóa hai số nào đó trong ba số trên bảng, giả sử là $$a$$ và $$b$$, rồi viết vào hai vị trí vừa xóa hai số mới là $$\dfrac{a + b}{\sqrt{2}}$$ và $$\dfrac{\lvert a - b \rvert}{\sqrt{2}}$$ đồng thời giữ nguyên số còn lại.

Như vậy sau mỗi lần chơi trên bảng luôn có ba số. Chứng minh rằng, dù ta có chơi bao nhiêu lần đi nữa thì trên bảng không thể có đồng thời ba số $$\sqrt{2}$$, $$1 + \sqrt{2}$$, $$\dfrac{1}{2\sqrt{2}}$$.

*(Đề thi tuyển sinh lớp 10 trường THPT chuyên ĐHSP Hà Nội, năm học 2010 - 2011)*

**Lời giải.**

Ta thấy

$$
a^2 + b^2 = \left(\frac{a + b}{\sqrt{2}}\right)^2 + \left(\frac{\lvert a - b \rvert}{\sqrt{2}}\right)^2.
$$

Vậy tổng các bình phương của hai số bị xóa và tổng các bình phương của hai số viết vào luôn không đổi. Mặt khác, do số còn lại giữ nguyên nên tổng các bình phương của ba số trên bảng luôn không đổi sau mỗi lần xóa.

Mặt khác

$$
(\sqrt{2})^2 + 2^2 + \left(\frac{1}{\sqrt{2}}\right)^2 \ne (\sqrt{2})^2 + (1 + \sqrt{2})^2 + \left(\frac{1}{2\sqrt{2}}\right)^2.
$$

Do đó nếu ta thực hiện trò chơi bao nhiêu lần đi nữa thì trên bảng không thể có đồng thời ba số $$\sqrt{2}$$, $$1 + \sqrt{2}$$, $$\dfrac{1}{2\sqrt{2}}$$.

**Nhận xét.** *Yếu tố bất biến của bài toán là: “tổng các bình phương của ba số còn lại trên bảng luôn không đổi”.*

## Bài tập vận dụng

**Bài 1.** Có một tờ giấy đủ lớn. Ta thực hiện việc xé tờ giấy đó theo nguyên tắc sau: Lấy tờ giấy đó xé làm $$4$$ mảnh nhỏ, lại lấy một trong $$4$$ mảnh đó xé làm $$4$$ mảnh nhỏ hơn. Tiếp tục lấy một trong $$4$$ mảnh đó lại xé làm $$4$$ mảnh nhỏ hơn nữa. Cứ tiếp tục như vậy. Hỏi có khi nào ta thu được $$2019$$ mảnh giấy sau một lần xé nào đó hay không? Vì sao?

**Bài 2.** Cho một dãy gồm $$100$$ số nguyên dương chẵn liên tiếp $$2,\; 4,\; 6,\; 8,\; \ldots,\; 200$$. Sau khi thêm $$99$$ dấu (dấu cộng hoặc dấu trừ) vào giữa các số trên một cách tùy ý và làm phép tính thì An được kết quả là $$34$$, Bình được kết quả là $$-10$$. Chứng minh rằng cả hai bạn đều tính sai.

**Bài 3.** Một người có $$51$$ viên bi rất đặc biệt, trong đó có $$15$$ viên bi vàng, $$17$$ viên bi đỏ và $$19$$ viên bi xanh. Khi hai viên bi khác màu chạm vào nhau thì nó chuyển sang màu của viên bi thứ ba còn nếu hai viên bi cùng màu chạm vào nhau thì nó sẽ giữ nguyên màu. Hỏi có khi nào mà tất cả các viên bi có cùng màu hay không? Vì sao?

**Bài 4.** Trên bảng cho ba số $$1$$, $$1 + \sqrt{2}$$, $$1 - \sqrt{2}$$. Ta bắt đầu thực hiện một trò chơi như sau: Mỗi lần chơi ta xóa cả ba số trên bảng và thay vào đó ba số, mỗi số bằng trung bình cộng của hai số trong ba số đó. Hỏi có thể sau một lần chơi nào đó, ta nhận được ba số $$1$$, $$2 + \sqrt{2}$$, $$2 - \sqrt{2}$$ hay không? Vì sao?
