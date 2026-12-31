---
layout: ttt_article
title: "Trận đấu thứ một trăm sáu mươi bảy & Kết quả Trận đấu thứ 165"
slug: "tran-dau-thu-167"
issue: "202"
order: 210
pages: "21"
section: "Thách đấu"
author: "Nguyễn Duy Liên, Nguyễn Minh Đức"
lang: vi
permalink: /ttt/202/tran-dau-thu-167/
---

## Trận đấu thứ một trăm sáu mươi bảy

**Người thách đấu:** *Nguyễn Duy Liên*, GV. THPT chuyên Vĩnh Phúc.

**Bài toán thách đấu.** Có $$n$$ đội bóng tham gia một giải thi đấu bóng đá ($$n \in \mathbb{N}, n \ge 2$$). Giải đấu tổ chức theo thể thức thi đấu vòng tròn một lượt. Cách tính điểm mỗi trận đấu như sau: Đội thắng được $$3$$ điểm, đội thua được $$0$$ điểm, trận đấu có kết quả hòa thì mỗi đội được $$1$$ điểm. Khi kết thúc giải không có hai đội nào có điểm bằng nhau. Hỏi đội đứng đầu ít nhất hơn đội xếp cuối bao nhiêu điểm?

*Thời hạn gửi lời giải:* Trước ngày 08.01.2020 theo dấu bưu điện.

## Kết quả Trận đấu thứ một trăm sáu mươi lăm (TTT2 số 199)

**Đề bài.** Cho các số thực dương $$a, b, c$$ thỏa mãn $$a^2 + b^2 + c^2 = 3abc$$. Tìm giá trị nhỏ nhất của biểu thức:

$$P = \frac{ab}{c + 2} + \frac{bc}{a + 2} + \frac{ca}{b + 2} + \frac{2(a + b + c)}{ab + bc + ca}.$$

**Lời giải.** Trước hết ta nêu hai nhận xét sau:

1. Với mọi số thực dương $$a$$, ta có:

$$a^2 + \frac{2}{a} - 3 = \frac{(a - 1)^2(a + 2)}{a} \ge 0 \Rightarrow a^2 + \frac{2}{a} \ge 3.$$

Dấu đẳng thức xảy ra khi và chỉ khi $$a = 1$$.

2. Với mọi số thực dương $$a, b, x, y$$, ta có:

$$\left(\frac{a^2}{x} + \frac{b^2}{y}\right)(x + y) = a^2 + b^2 + \frac{(ay - bx)^2 + 2abxy}{xy} \ge (a + b)^2 \Rightarrow \frac{a^2}{x} + \frac{b^2}{y} \ge \frac{(a + b)^2}{x + y}.$$

Dấu đẳng thức xảy ra khi và chỉ khi $$ay = bx \Leftrightarrow \frac{a}{x} = \frac{b}{y}$$.

Áp dụng hai nhận xét trên và giả thiết $$a^2 + b^2 + c^2 = 3abc$$, ta có:

$$P = \frac{(ab)^2}{ab(c + 2)} + \frac{(bc)^2}{bc(a + 2)} + \frac{(ca)^2}{ca(b + 2)} + \frac{2(a + b + c)}{ab + bc + ca}$$

$$\ge \frac{(ab + bc)^2}{ab(c + 2) + bc(a + 2)} + \frac{(ca)^2}{ca(b + 2)} + \frac{2(a + b + c)}{ab + bc + ca}$$

$$\ge \frac{(ab + bc + ca)^2}{3abc + 2(ab + bc + ca)} + \frac{2(a + b + c)}{ab + bc + ca}$$

$$= \frac{(ab + bc + ca)^2}{(a + b + c)^2} + 2 \cdot \frac{a + b + c}{ab + bc + ca} \ge 3.$$

Đẳng thức $$P = 3$$ xảy ra khi và chỉ khi:

$$\frac{ab}{ab(c + 2)} = \frac{bc}{bc(a + 2)} = \frac{ca}{ca(b + 2)} \quad \text{và} \quad \frac{a + b + c}{ab + bc + ca} = 1 \Leftrightarrow a = b = c = 1.$$

Vậy giá trị nhỏ nhất của $$P$$ bằng $$3$$, đạt được khi $$a = b = c = 1$$.

**Nhận xét.** Học sinh Trung học cơ sở chỉ được dùng trực tiếp bất đẳng thức AM-GM cho hai số thực không âm, các bất đẳng thức cổ điển khác khi dùng phải kèm theo chứng minh lại bất đẳng thức đó. Trên tinh thần đó, trong các võ sĩ gửi lời giải tới tòa soạn, võ sĩ *Lê Thành Trung*, 9D, THCS Điện Biên, TP. Thanh Hóa, **Thanh Hóa** là võ sĩ được đăng quang trong trận đấu này.

*Nguyễn Minh Đức*
