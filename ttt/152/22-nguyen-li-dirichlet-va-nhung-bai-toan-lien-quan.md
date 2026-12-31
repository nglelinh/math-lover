---
layout: ttt_article
title: "Nguyên lí Dirichlet và những bài toán liên quan"
slug: "22-nguyen-li-dirichlet-va-nhung-bai-toan-lien-quan"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "PGS. TS. Nguyễn Minh Tuấn"
issue: 152
month: 10
year: 2015
magazine_pages: "22–23"
lang: vi
permalink: /ttt/152/22-nguyen-li-dirichlet-va-nhung-bai-toan-lien-quan/
---

*(GV. Đại học Giáo dục, Đại học Quốc gia Hà Nội)*

## 1. Giới thiệu

- Nguyên lí chuồng bồ câu, nguyên lí hộp hay nguyên lí ngăn kéo Dirichlet được phát biểu như sau: Nếu $$m$$ con chim bồ câu được nhốt vào $$n$$ chuồng, với $$m > n$$ thì ít nhất một chuồng có nhiều hơn một con chim.
- Với $$m = 3$$, $$n = 2$$ nguyên lí này có dạng: Trong 3 găng tay có ít nhất hai găng tay phải, hoặc hai găng tay trái. Mặc dù điều này về mặt trực giác rất đơn giản nhưng nó lại được dùng để chứng minh các vấn đề khó trong toán học.
- Người đầu tiên đề xuất nguyên lí này là nhà toán học người Đức Johann G.L. Dirichlet (1805–1859) và ông gọi là nguyên lí ngăn kéo.
- Nguyên lí ngăn kéo Dirichlet cũng đúng cho tập hợp vô hạn các phần tử. Cụ thể ta có khẳng định sau: Giả sử số lượng vô hạn các phần tử chứa trong $$n$$ (hữu hạn) tập hợp. Khi đó tồn tại ít nhất một tập hợp chứa vô hạn phần tử.

Để phát biểu dưới dạng tổng quát hơn, ta kí hiệu $$\left\lceil \frac{m}{n} \right\rceil$$ là phần nguyên trên của phân số $$\frac{m}{n}$$, tức là số nguyên nhỏ nhất không nhỏ hơn $$\frac{m}{n}$$, ví dụ $$\left\lceil \frac{19}{10} \right\rceil = 2$$.

Ta kí hiệu $$\left\lfloor \frac{m}{n} \right\rfloor$$ là phần nguyên dưới của phân số $$\frac{m}{n}$$, tức là số nguyên lớn nhất không vượt quá $$\frac{m}{n}$$, ví dụ $$\left\lfloor \frac{14}{3} \right\rfloor = 4$$.

**Định lí 1.** Nếu $$m$$ con chim bồ câu được đặt vào $$n$$ chuồng và $$m > n$$ ($$n \ge 1$$) thì tồn tại ít nhất một chuồng chứa ít nhất $$\left\lfloor \frac{m}{n} \right\rfloor$$ con nếu $$m$$ chia hết cho $$n$$ và tồn tại ít nhất một chuồng chứa ít nhất $$\left\lfloor \frac{m}{n} \right\rfloor + 1$$ con nếu $$m$$ không chia hết cho $$n$$.

**Chứng minh.** Giả sử $$m = na + r$$ với $$0 \le r \le n - 1$$ thì

$$a \le \frac{m}{n} = a + \frac{r}{n} < a + 1 \text{ nên } a = \left\lfloor \frac{m}{n} \right\rfloor.$$

- Xét $$m = na$$. Nếu mọi chuồng đều có không quá $$a - 1$$ con chim thì tổng số chim là $$n(a - 1) = na - n = m - n < m$$. Vì vậy tồn tại ít nhất một chuồng chứa $$b$$ con chim với $$b \ge a$$.
- Xét $$m = na + r$$ với $$r \ge 1$$. Nếu mọi chuồng đều có không quá $$a$$ con chim thì tổng số chim là $$na = m - r < m$$. Vì vậy tồn tại ít nhất một chuồng chứa $$b$$ con chim với $$b \ge a + 1$$.

*Mở rộng hơn, chứng minh tương tự ta có định lí sau:*

- **Định lí 2.** Nếu $$m$$ đồ vật để trong $$n$$ chiếc hộp thì ít nhất một hộp có không ít hơn $$\left\lceil \frac{m}{n} \right\rceil$$ đồ vật và ít nhất một hộp chứa không quá $$\left\lfloor \frac{m}{n} \right\rfloor$$ đồ vật.
- Bài toán về ngày sinh đề cập đến khả năng một số người có cùng ngày sinh trong số $$m$$ người cho trước. Theo nguyên lí ngăn kéo Dirichlet, nếu $$m = 367$$ thì tồn tại ít nhất hai người có cùng ngày sinh.

## 2. Một số bài toán

**Bài toán 1.** Chứng minh rằng không tồn tại đường thẳng mà nó cắt ba cạnh của tam giác nhưng không đi qua đỉnh nào.

**Lời giải.** Ta chứng minh bằng phản chứng. Giả sử ngược lại, tồn tại đường thẳng $$d$$ cắt ba cạnh của tam giác $$ABC$$ và không đi qua đỉnh nào. Gọi $$P_1$$ và $$P_2$$ là hai nửa mặt phẳng được chia tách bởi đường thẳng $$d$$. Ba điểm $$A, B$$ và $$C$$ thuộc hai nửa mặt phẳng $$P_1, P_2$$. Theo nguyên lí Dirichlet, tồn tại hai đỉnh thuộc cùng một nửa mặt phẳng. Gọi hai đỉnh đó là $$A$$ và $$B$$ cùng thuộc nửa mặt phẳng $$P_2$$. Suy ra đường thẳng $$d$$ không cắt $$AB$$ (mâu thuẫn với điều giả sử). Do đó điều giả sử là sai. Suy ra đpcm.

**Bài toán 2.** Chứng minh rằng không tồn tại đường thẳng mà nó cắt tất cả các cạnh của đa giác $$2n + 1$$ đỉnh ($$n \in \mathbb{N}^*$$).

**Lời giải.** Ta kí hiệu các đỉnh liên tiếp của đa giác là $$A_1, A_2, A_3, \dots, A_{2n+1}$$. Khi đó các cạnh của đa giác là $$A_1A_2, A_2A_3, A_3A_4, \dots, A_{2n}A_{2n+1}, A_{2n+1}A_1$$. Ta chứng minh bằng phản chứng. Giả sử ngược lại, tồn tại đường thẳng $$d$$ cắt tất cả các cạnh của đa giác đó và không đi qua đỉnh nào. Gọi $$P_1$$ và $$P_2$$ là hai nửa mặt phẳng được chia tách bởi đường thẳng $$d$$. Xét đỉnh $$A_1$$ không mất tổng quát giả sử $$A_1$$ thuộc $$P_1$$. Vì $$d$$ cắt $$A_1A_2$$ nên $$A_2$$ thuộc $$P_2$$. Do $$d$$ cắt $$A_2A_3$$ nên $$A_3$$ thuộc $$P_1$$. Cứ tiếp tục như vậy thì $$A_{2n+1}$$ thuộc $$P_1$$. Như vậy cả $$A_1$$ và $$A_{2n+1}$$ đều thuộc $$P_1$$ nên $$d$$ không cắt $$A_{2n+1}A_1$$ (mâu thuẫn với điều giả sử). Do đó điều giả sử là sai. Suy ra đpcm.

**Bài toán 3.** Chứng minh rằng trong sáu người bất kì tồn tại ba người đôi một quen nhau hoặc không quen nhau.

**Lời giải.** Gọi sáu người đó là $$A, B, C, D, E$$ và $$F$$. Ta kí hiệu hai người $$A$$ và $$B$$ quen nhau là $$\overline{AB}$$ và không quen nhau là $$\underline{AB}$$. Xét 5 cặp $$AB, AC, AD, AE$$ và $$AF$$, theo nguyên lí Dirichlet thì tồn tại ba cặp cùng loại, chẳng hạn $$\overline{AB}, \overline{AC}, \overline{AD}$$ (Nếu là $$\underline{AB}, \underline{AC}, \underline{AD}$$ thì lập luận tương tự). Xét tiếp ba cặp $$BC, BD, CD$$. Nếu $$\underline{BC}, \underline{BD}, \underline{CD}$$ thì ba người $$B, C, D$$ đôi một không quen nhau. Nếu trái lại thì tồn tại hai người quen nhau, chẳng hạn $$\overline{BC}$$, khi đó ta có $$\overline{AB}, \overline{AC}, \overline{BC}$$, tức là ba người $$A, B, C$$ đôi một quen nhau.

**Bài toán 4.** Trong hội nghị có $$n$$ đại biểu. Khi gặp nhau họ đều bắt tay nhau. Chứng minh rằng tồn tại hai người có số lần bắt tay bằng nhau.

**Lời giải.** Các đại biểu được chia vào $$n$$ nhóm $$A_0, A_1, A_2, \dots, A_{n-1}$$ (trong đó nhóm $$A_k$$ gồm có những người bắt tay $$k$$ lần với $$k = \overline{0, n - 1}$$). Nếu $$A_0$$ có ít nhất 1 người, nghĩa là có ít nhất một đại biểu không bắt tay người khác thì nhóm $$A_{n-1}$$ gồm những người bắt tay $$n - 1$$ người khác không có người nào. Tương tự nếu nhóm $$A_{n-1}$$ có ít nhất một người thì nhóm $$A_0$$ gồm những người không bắt tay ai không có người nào. Do đó ta có $$n$$ người được chia vào $$n - 1$$ nhóm nên theo nguyên lí Dirichlet thì tồn tại ít nhất hai người thuộc cùng một nhóm. Suy ra đpcm.

**Bài toán 5.** Cho 51 điểm nằm trong hình vuông cạnh bằng 5. Chứng minh rằng tồn tại ít nhất ba điểm nằm trong hoặc nằm trên một đường tròn có bán kính $$\frac{1}{\sqrt{2}}$$.

**Lời giải.** Chia hình vuông $$5 \times 5$$ thành 25 hình vuông nhỏ cạnh bằng 1. Ta có 25 ô vuông chứa 51 điểm. Theo nguyên lí Dirichlet thì tồn tại ít nhất 3 điểm nằm trong hoặc trên cạnh của một hình vuông cạnh 1. Ba điểm đó nằm trong hoặc nằm trên đường tròn ngoại tiếp hình vuông và đường tròn đó có bán kính $$\frac{1}{\sqrt{2}}$$.

**Nhận xét.** *Trong bài toán trên thì số đồ vật là 51, số chiếc hộp là 25 và $$\left\lceil \frac{51}{25} \right\rceil = 3$$.*

**Bài toán 6.** Thầy giáo cho học sinh xếp thành 7 hàng dọc và 7 hàng ngang chơi trò chơi sau: Sau một hồi trống thì mỗi em học sinh phải đổi chỗ sang vị trí kề với vị trí của mình nhưng vẫn thuộc cùng hàng ngang và thuộc cùng hàng dọc với vị trí lúc đầu. Sau một hồi trống thầy giáo thấy học sinh vẫn xếp 7 hàng ngang và bảy hàng dọc.

Thầy hỏi:

- Các em đã đổi chỗ chưa?
- Rồi ạ! Cả lớp đồng thanh đáp.
- Có em nào chưa đổi chỗ như thầy yêu cầu không?
- Cả lớp im nặng.
- Có ít nhất một em chưa đổi chỗ, những em nào chưa đổi chỗ thì tự giác đứng ra ngoài nhé! Thầy nói.

Thế là một số học sinh đã phải ngoan ngoãn bước ra khỏi hàng.

Bạn hãy giải thích tại sao thầy giáo lại khẳng định như vậy?

**Lời giải.** Ta coi mỗi em học sinh đứng trong một ô vuông nhỏ của một hình vuông $$7 \times 7 = 49$$ ô vuông. Bằng cách tô màu các ô vuông đen trắng xen kẽ giống như bàn cờ vua. Có tất cả 49 ô vuông nên số ô trắng và số ô đen không bằng nhau. Giả sử có 25 ô đen và 24 ô trắng. Theo quy tắc đổi chỗ, mỗi em phải chuyển sang ô khác màu kề bên. Như vậy có 25 học sinh đang đứng ở ô đen chuyển sang 24 ô trắng (vô lí). Do đó khẳng định của thầy giáo là đúng.

**Nhận xét.** *Trong bài toán trên ta có thể thay số 7 bằng một số lẻ bất kì.*

**Bài toán 7.** Trên bàn cờ vua $$8 \times 8$$ ô vuông người ta bỏ đi hai ô ở hai đỉnh đối diện trong 4 ô chứa đỉnh bàn cờ. Một trong hai ô chứa đỉnh còn lại chứa một con mã. Hỏi con mã có thể đi lần lượt đến tất cả các ô còn lại được không? Với điều kiện con mã chỉ được đến mỗi ô một lần.

**Lời giải.** Bàn cờ có 32 ô đen và 32 ô trắng. Hai ô ở hai đỉnh đối diện luôn cùng màu nên sau khi bỏ đi hai ô đen chẳng hạn thì còn lại 32 ô trắng. Con mã đi lần lượt từ ô trắng sang ô đen rồi lại từ ô đen sang ô trắng. Nhưng từ 32 ô trắng không thể đến lần lượt 30 ô đen. Vậy câu trả lời là không thể.

*(Kì sau đăng tiếp)*
