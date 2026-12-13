---
layout: ttt_article
title: "Bóng đá"
issue: "200-201"
section: "Toán quanh ta"
author: "Nguyễn Đức Tấn"
pages: "6-7"
order: 60
---

*NGUYỄN ĐỨC TẤN (TP. Hồ Chí Minh)*

### 1. Các kiến thức cần nhớ

- Thi đấu theo thể thức vòng tròn một lượt nghĩa là hai đội bất kì thi đấu với nhau đúng một trận.
- Theo cách tính điểm hiện nay, sau mỗi trận đấu, đội thắng được $$3$$ điểm, đội thua không được điểm và nếu hai đội hòa nhau thì mỗi đội cùng được $$1$$ điểm.
- Kết thúc giải mà không có trận nào hòa thì số điểm của mỗi đội là số chia hết cho $$3$$.
- Có $$n$$ đội bóng đá ($$n \in \mathbb{N}$$, $$n \ge 2$$), thi đấu vòng tròn một lượt thì số trận đấu là $$\dfrac{n(n-1)}{2}$$ trận. Tổng số điểm của các đội khi kết thúc giải đạt giá trị lớn nhất là $$\dfrac{3n(n-1)}{2}$$ và đạt giá trị nhỏ nhất là $$n(n-1)$$.
- Có $$n$$ đội bóng đá ($$n \in \mathbb{N}$$, $$n \ge 2$$) thi đấu vòng tròn một lượt. Khi giải đấu đang diễn ra nếu có một đội đã thi đấu $$n - 1$$ trận thì các đội còn lại có số trận đã thi đấu ít nhất là $$1$$ trận và nếu có một đội chưa thi đấu thì các đội còn lại có số trận đã thi đấu nhiều nhất là $$n - 2$$ trận.
- Kết thúc giải khi liệt kê số trận thua, thắng, hòa của các đội thì tổng số trận thắng bằng tổng số trận thua, số trận hòa là một số chẵn.

### 2. Các bài toán minh họa

**Bài toán 1.** Trong một giải bóng đá có $$n$$ đội tham gia, thi đấu vòng tròn một lượt. Đội thắng được $$3$$ điểm, đội thua không được điểm, đội hòa được $$1$$ điểm. Kết thúc giải, người ta nhận ra rằng số trận thắng - thua gấp đôi số trận hòa và tổng số điểm của các đội là $$96$$. Tìm $$n$$.

**Hướng dẫn.** Gọi số trận hòa là $$x$$ ($$x \in \mathbb{N}^*$$), số trận thắng - thua là $$2x$$.

Tổng số điểm của các trận hòa là $$2x$$.

Tổng số điểm của các trận thắng, thua là $$3 \cdot 2x = 6x$$.

Theo đầu bài ta có phương trình

$$2x + 6x = 96 \Leftrightarrow 8x = 96 \Leftrightarrow x = 12.$$

Số trận hòa là $$12$$. Số trận thắng thua là $$2 \cdot 12 = 24$$.

Tổng số trận đấu là $$12 + 24 = 36$$.

Do đó ta có phương trình

$$\frac{n(n-1)}{2} = 36 \Leftrightarrow n(n-1) = 36 \cdot 2 \Leftrightarrow n(n-1) = 9 \cdot 8 \Leftrightarrow n = 9.$$

**Bài toán 2.** Trong một bảng thi đấu bóng đá có bốn đội tham gia, thi đấu vòng tròn một lượt. Đội thắng được $$3$$ điểm, đội hòa được $$1$$ điểm, đội thua không được điểm. Kết thúc cuộc thi, kết quả của bảng như sau:

- Tổng số điểm của cả $$4$$ đội là $$16$$.
- Đội nhất bảng là đội duy nhất được $$6$$ điểm.

Hỏi kết quả trận đấu giữa đội nhì bảng và đội cuối bảng? Biết rằng nếu hai đội có số điểm bằng nhau thì xét theo hiệu số bàn thắng thua và trường hợp này nếu vẫn chưa quyết định được thì bốc thăm để xếp thứ hạng.

**Hướng dẫn.** Tổng số trận đấu là: $$\dfrac{4 \cdot 3}{2} = 6$$.

Gọi số trận hòa là $$x$$ ($$x \in \mathbb{N}^*$$). Số trận thắng, thua là $$6 - x$$.

Ta có phương trình

$$2x + 3(6 - x) = 16 \Leftrightarrow 2x + 18 - 3x = 16 \Leftrightarrow x = 2.$$

Số trận hòa là $$2$$, số trận thắng thua là $$6 - 2 = 4$$.

Gọi bốn đội bóng của bảng đó là $$A, B, C, D$$ và $$A$$ là đội đầu bảng được $$6$$ điểm.

Vậy $$A$$ thắng $$2$$ trận và thua $$1$$ trận.

Không mất tính tổng quát, giả sử $$A$$ thắng $$C, D$$ và thua $$B$$. Kết quả của ba trận còn lại phải là $$2$$ trận hòa và $$1$$ trận thắng - thua.

Xảy ra $$2$$ trường hợp:

a) $$B$$ hòa $$C$$ và $$D$$, $$C$$ thắng $$D$$ (hoặc $$D$$ thắng $$C$$). Khi đó $$B$$ được $$3 + 1 + 1 = 5$$ (điểm), $$C$$ được $$3 + 1 = 4$$ (điểm), $$D$$ được $$1$$ điểm (hoặc $$D$$ được $$4$$ điểm, $$C$$ được $$1$$ điểm).

b) $$B$$ thua $$C$$ (hoặc $$D$$) và hòa $$D$$ (hoặc $$C$$), $$C$$ hòa $$D$$. Khi đó $$B$$ được $$3 + 1 = 4$$ (điểm), $$C$$ được $$3 + 1 = 4$$ (điểm) (hoặc $$D$$ được $$3 + 1 = 4$$ (điểm)), còn $$D$$ được $$2$$ điểm (hoặc $$C$$ được $$2$$ điểm).

Cả hai trường hợp đều cho kết quả trận đấu giữa đội nhì bảng và đội cuối bảng là hòa.

**Bài toán 3.** Trong một giải bóng đá có $$N$$ đội tham gia thi đấu theo thể thức vòng tròn một lượt (hai đội bất kì gặp nhau đúng một trận). Sau mỗi trận đấu đội thắng được $$3$$ điểm, đội thua không được điểm nào, còn nếu trận đấu có kết quả hòa thì mỗi đội cùng được $$1$$ điểm. Các đội xếp hạng được dựa theo tổng điểm. Trong trường hợp một số đội có tổng điểm bằng nhau thì các đội này được xếp hạng theo chỉ số phụ. Kết thúc giải người ta nhận thấy rằng không có trận nào kết thúc với tỉ số hòa, các đội xếp nhất, nhì, ba có tổng số điểm lần lượt là $$15$$, $$12$$, $$12$$ và tất cả các đội xếp tiếp theo có tổng số điểm đôi một khác nhau.

a) Chứng minh rằng $$N \ge 7$$.

b) Tìm $$N$$ và tổng số điểm của mỗi đội tham gia.

*(Đề thi tuyển sinh vào lớp 10 chuyên Toán, trường PTNK-ĐHQG TP. Hồ Chí Minh, năm học 2002-2003)*

**Hướng dẫn.** a) Đội xếp nhất có $$15$$ điểm nên đội đó phải thi đấu ít nhất với $$5$$ đội khác. Do đó $$N \ge 5 + 1 = 6$$.

Nếu $$N = 6$$ thì đội xếp nhất thắng $$5$$ đội còn lại, đội xếp nhì $$12$$ điểm nên thắng $$4$$ đội (trừ đội xếp nhất). Đội xếp thứ ba thua đội xếp thứ nhất và thứ nhì nên số điểm tối đa là $$3 \cdot 3 = 9$$ (điểm). Theo đề bài đội xếp ba $$12$$ điểm (vô lí). Vậy $$N \ge 7$$.

b) Các đội còn lại có số điểm không lớn hơn $$12$$. Vì không có trận đấu nào hòa nên số điểm các đội phải chia hết cho $$3$$.

Suy ra số điểm các đội còn lại có thể là: $$0$$; $$3$$; $$6$$; $$9$$; $$12$$. Nên $$N \le 5 + 3 = 8$$.

Ta có $$7 \le N \le 8$$. Do đó $$N = 7$$ hoặc $$N = 8$$.

- Xét $$N = 8$$. Số trận đấu là $$\dfrac{8 \cdot 7}{2} = 28$$ (trận). Tổng số điểm $$8$$ đội đạt phải là $$3 \cdot 28$$ là số chẵn. Thực tế là $$0 + 3 + 6 + 9 + 12 + 12 + 12 + 15$$ là số lẻ (mâu thuẫn). Vậy $$N \ne 8$$.
- Xét $$N = 7$$. Số trận đấu là $$\dfrac{7 \cdot 6}{2} = 21$$ (trận). Tổng số điểm $$7$$ đội đạt phải là $$3 \cdot 21 = 63$$ (điểm).

Tổng số điểm của các đội còn lại là:

$$63 - (12 + 12 + 15) = 24 \text{ (điểm)}.$$

Mà $$24 = 0 + 3 + 9 + 12$$.

Số $$24$$ biểu diễn thành tổng bốn số chia hết cho $$3$$ và khác nhau chỉ duy nhất là cách biểu diễn trên.

Vậy tổng số điểm các đội còn lại lần lượt là: $$0$$; $$3$$; $$9$$; $$12$$ điểm.

**Bài toán 4.** Trong một giải bóng đá có $$12$$ đội tham dự, thi đấu vòng tròn một lượt (hai đội bất kì thì đấu với nhau đúng một trận).

a) Chứng minh rằng sau $$4$$ vòng đấu (mỗi đội thi đấu đúng $$4$$ trận) luôn tìm được ba đội bóng đôi một chưa thi đấu với nhau.

b) Khẳng định trên còn đúng không nếu các đội đã thi đấu $$5$$ trận?

*(Đề thi tuyển sinh vào lớp 10 chuyên Toán tỉnh Hưng Yên năm học 2012-2013)*

**Hướng dẫn.** a) Có $$12$$ đội thi đấu, mỗi đội thi đấu đúng $$4$$ trận nên tìm được hai đội chưa thi đấu với nhau, gọi hai đội đó là $$A$$ và $$B$$.

Xét các đội $$A$$, $$B$$ mỗi đội thi đấu đúng bốn trận, với $$10$$ đội còn lại có ít nhất $$2$$ đội chưa đấu với $$A$$ và $$B$$. Gọi một trong hai đội đó là $$C$$. Ta có $$A$$, $$B$$, $$C$$ đôi một chưa thi đấu với nhau.

b) Khẳng định trên không còn đúng nếu mỗi đội thi đấu đúng $$5$$ trận. Chẳng hạn chúng ta chia $$12$$ đội thành hai nhóm, mỗi nhóm $$6$$ đội, các đội trong mỗi nhóm đôi một đã thi đấu với nhau. Như vậy $$12$$ đội này mỗi đội đã thi đấu đúng $$5$$ trận. Xét ba đội tùy ý luôn có hai đội bóng ở cùng một nhóm. Như vậy với ba đội bóng bất kì có ít nhất hai đội đã thi đấu với nhau.

### Bài tập tự luyện

**Bài 1.** Trong một giải bóng đá, có bốn đội thi đấu vòng tròn $$1$$ lượt. Kết thúc giải, người ta thấy có ba đội đạt được tổng số điểm lần lượt là $$6$$ điểm, $$5$$ điểm, $$1$$ điểm. Hãy cho biết đội còn lại có tổng số điểm là bao nhiêu và giải thích tại sao?

**Bài 2.** Trong một giải bóng đá, có $$10$$ đội thi đấu, các đội cùng số điểm sẽ được xếp hạng theo các chỉ số phụ nào đó.

a) Gọi $$A$$ là một đội bóng tham dự giải, hỏi đội bóng $$A$$ có thể đạt được những điểm số nào?

b) Giả sử đội bóng $$A$$ được xếp thứ nhì khi kết thúc giải. Tìm số điểm tối đa, số điểm tối thiểu mà đội bóng $$A$$ có thể đạt được.

**Bài 3.** Có $$10$$ đội bóng đá thi đấu vòng tròn một lượt. Theo cách tính điểm hiện nay thì tổng điểm các đội là $$91$$ điểm. Hỏi đội vô địch được bao nhiêu điểm?
