---
layout: ttt_article
title: "Một số bài toán về tờ tiền Việt Nam đồng"
slug: "mot-so-bai-toan-ve-to-tien-viet-nam-dong"
issue: "209-210"
month: 9
year: 2020
section: "Toán quanh ta"
author: "Thái Nhật Phượng (Trường THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa)"
pages: "9-10"
order: 9
lang: vi
permalink: /ttt/209-210/mot-so-bai-toan-ve-to-tien-viet-nam-dong/
---

*THÁI NHẬT PHƯỢNG*
*Trường THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa*

Hiện nay tờ tiền Việt Nam đồng (đ) đang lưu hành gồm các loại tờ tiền mệnh giá: 500đ, 1000đ, 2000đ, 5000đ, 10000đ, 20000đ, 50000đ, 100000đ, 200000đ, 500000đ. Sau đây là một số bài toán về các loại tờ tiền trên.

**Bài toán 1.** Có 16 tờ giấy bạc loại 2000đ, 5000đ và 10000đ. Trị giá mỗi loại tiền trên đều bằng nhau. Hỏi mỗi loại có mấy tờ?

**Lời giải.** Gọi số tờ tiền loại 2000đ, 5000đ, 10000đ lần lượt là $$x, y, z$$ ($$x, y, z \in \mathbb{N}^*$$).

Theo đề bài ta có $$2000x = 5000y = 10000z$$ và $$x + y + z = 16$$.

Suy ra

$$\frac{x}{5} = \frac{y}{2} = \frac{z}{1} = \frac{x + y + z}{5 + 2 + 1} = \frac{16}{8} = 2.$$

Do đó $$x = 10$$, $$y = 4$$, $$z = 2$$.

Vậy có 10 tờ 2000đ, 4 tờ 5000đ, 2 tờ 10000đ.

**Bài toán 2.** An đến cửa hàng văn phòng phẩm mua 3 bút chì, 6 bút bi và 9 quyển vở. An đưa 3 tờ tiền loại 20000đ và chị bán hàng đã trả lại một tờ tiền nào đó. An nói với chị bán hàng là chị đã tính nhầm. Chị bán hàng kiểm tra lại thì đúng là mình đã tính nhầm. Hỏi tại sao An biết chị bán hàng tính nhầm? (giá tiền mỗi loại là số nguyên đồng hoặc số thập phân hữu hạn đồng).

**Lời giải.** Gọi giá tiền mỗi bút chì, bút bi, quyển vở lần lượt là $$x, y, z$$ ($$x, y, z$$ là số nguyên hoặc số thập phân hữu hạn).

Gọi $$a$$ là một tờ tiền trong số các loại 500đ, 1000đ, 2000đ, 5000đ, 10000đ, 20000đ hoặc 50000đ ($$a \in \mathbb{N}^*$$).

Ta có $$3x + 6y + 9z = 20000 \cdot 3 - a$$

$$\Leftrightarrow x + 2y + 3z = 20000 - \frac{a}{3},$$

điều này vô lí vì vế trái là số nguyên hoặc số thập phân hữu hạn, còn vế phải là số thập phân vô hạn tuần hoàn vì $$a$$ không chia hết cho 3.

Do đó mà An biết chị bán hàng tính nhầm.

**Bài toán 3.** Một số tiền là 50000đ gồm hai loại tờ tiền 2000đ và 5000đ. Hỏi tổng số tờ hai loại đó ít nhất, nhiều nhất là bao nhiêu?

**Lời giải.** Gọi số tờ tiền loại 2000đ, 5000đ lần lượt là $$x, y$$ ($$x, y \in \mathbb{N}^*$$).

Ta có $$2000x + 5000y = 50000$$

$$\Leftrightarrow 2x + 5y = 50 \Leftrightarrow x + y = 10 + \frac{3x}{5} \Rightarrow x \vdots 5.$$

Vì $$1 \le x < 25$$ nên $$x + y$$ nhỏ nhất là $$10 + \frac{3 \cdot 5}{5} = 13$$, $$x + y$$ lớn nhất là $$10 + \frac{3 \cdot 20}{5} = 22$$.

Vậy tổng số tờ ít nhất là 13 tờ (5 tờ 2000đ, 8 tờ 5000đ), tổng số tờ nhiều nhất là 22 tờ (20 tờ 2000đ và 2 tờ 5000đ).

**Bài toán 4.** Có 8 tờ tiền gồm 3 loại 5000đ, 10000đ và 20000đ. Hỏi với số tiền đó có thể trả khi mua một món hàng giá 100000đ mà người bán không phải trả lại tiền thừa hay không? Nếu có thể thì gồm những loại tờ tiền nào?

**Lời giải.** Gọi số tờ tiền loại 5000đ, 10000đ, 20000đ lần lượt là $$x, y, z$$ ($$x, y, z \in \mathbb{N}^*$$).

Ta có $$5000x + 10000y + 20000z = 100000 \Leftrightarrow x + 2y + 4z = 20 \Rightarrow z < 5$$ và $$x$$ chẵn. Vì $$x + y + z \le 8$$ nên $$x < 8$$.

- Nếu $$z = 1$$ thì $$x + 2y = 16 \Rightarrow x = 2, y = 7$$ (loại) hoặc $$x = 4, y = 6$$ (loại) hoặc $$x = 6, y = 5$$ (loại).
- Nếu $$z = 2$$ thì $$x + 2y = 12 \Rightarrow x = 2, y = 5$$ (loại) hoặc $$x = 4, y = 4$$ (loại) hoặc $$x = 6, y = 3$$ (loại).
- Nếu $$z = 3$$ thì $$x + 2y = 8$$ suy ra $$x = 2, y = 3$$ (thỏa mãn) hoặc $$x = 4, y = 2$$ (loại) hoặc $$x = 6, y = 1$$ (loại).
- Nếu $$z = 4$$ thì $$x + 2y = 4$$ suy ra $$x = 2, y = 1$$ (thỏa mãn).

Vậy có thể có 100000đ để trả khi mua hàng mà người bán không phải trả lại tiền thừa nếu có 2 tờ 5000đ, 3 tờ 10000đ và 3 tờ 20000đ hoặc 2 tờ 5000đ, 1 tờ 10000đ và 4 tờ 20000đ (thừa một tờ nào đó).

**Bài toán 5.** Một rạp chiếu phim bán hai loại vé 40000đ và 45000đ. Một bạn trai lấy ra tờ 50000đ đưa cho cô bán vé, cô bán vé hỏi mua loại vé nào? Một bạn gái đứng ngay đằng sau cũng lấy ra 50000đ nhưng cô bán vé ngay lập tức đưa cho bạn gái đó loại vé 45000đ và trả lại 5000đ. Đố các bạn biết tại sao người bán vé lại biết bạn gái mua loại vé 45000đ?

**Lời giải.** Vì bạn trai đưa cô bán vé 1 tờ 50000đ nên nếu mua loại vé 40000đ thì cô bán vé phải trả lại 10000đ, nếu mua loại vé 45000đ thì cô bán vé phải trả lại 5000đ.

Bạn gái cũng đưa cô bán vé 50000đ nhưng không phải 1 tờ 50000đ mà có thể gồm 5 tờ 10000đ hoặc 3 tờ 10000đ và 1 tờ 20000đ hoặc 1 tờ 10000đ và 2 tờ 20000đ.

Như vậy bạn gái đó có đủ 40000đ nhưng lại đưa cho cô bán vé vượt quá 40000đ, điều đó có nghĩa là bạn gái này muốn mua loại vé 45000đ nên cô bán vé đã hiểu ý và lập tức đưa cho bạn gái loại vé 45000đ và trả lại 5000đ.

**Bài toán 6.** Bạn Thắng nói với bạn Long: “Tớ có 40 tờ tiền trong túi, tớ lấy ngẫu nhiên 35 tờ tiền từ túi tiền thì có ít nhất 5 tờ 1000đ, 10 tờ 2000đ, 3 tờ 5000đ, 2 tờ 10000đ. Đố Long tổng số tiền trong túi là bao nhiêu?”.

Gần 1 giây suy nghĩ, Long nói chính xác số tiền trong túi. Thắng khen Long giỏi quá.

Các bạn có biết trong túi có bao nhiêu tiền không?

**Lời giải.** Gọi số tờ tiền loại 1000đ, 2000đ, 5000đ, 10000đ lần lượt là $$a, b, c, d$$ ($$a, b, c, d \in \mathbb{N}^*$$) và $$a + b + c + d = 40$$.

Theo giả thiết ta có:

$$b + c + d \le 35 - 5 = 30,$$

$$a + c + d \le 35 - 10 = 25,$$

$$a + b + d \le 35 - 3 = 32,$$

$$a + b + c \le 35 - 2 = 33.$$

Cộng vế với vế bốn bất đẳng thức trên ta có

$$a + b + c + d \le 40.$$

Do đẳng thức xảy ra nên $$b + c + d = 30$$, $$a + c + d = 25$$, $$a + b + d = 32$$, $$a + b + c = 33$$.

Suy ra $$a = (a + b + c + d) - (b + c + d) = 40 - 30 = 10$$.

Tương tự ta tính được $$b = 15$$, $$c = 8$$, $$d = 7$$.

Vậy số tiền trong túi là:

$$1000 \cdot 10 + 2000 \cdot 15 + 5000 \cdot 8 + 10000 \cdot 7 = 150000.$$
