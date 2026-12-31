---
layout: ttt_article
title: "Sai phân pháp trong Ý Trai toán pháp nhất đắc lục"
slug: "sai-phan-phap-trong-y-trai-toan-phap-nhat-dac-luc"
section: "Lịch sử Toán học"
author: "Tạ Duy Phượng (Viện Toán học, Hà Nội), Đoàn Thị Lệ (Đại học Thanh Hoa, Đài Loan), Cung Thị Kim Thành, Phan Thị Ánh Tuyết"
issue: "183"
month: 4
year: 2018
pages: "25-26"
magazine_pages: "25-26"
order: 250
lang: vi
permalink: /ttt/183/sai-phan-phap-trong-y-trai-toan-phap-nhat-dac-luc/
---

## Giới thiệu

Nhà toán học Nguyễn Hữu Thận (1757-1831), tên hiệu là Ý Trai, tự Chân Nguyên. Ông quê làng Đại Hòa, tổng An Dã, huyện Hải Lăng, phủ Triệu Phong (nay là xã Triệu Đại, huyện Triệu Phong, tỉnh Quảng Trị). Năm 1786, Nguyễn Hữu Thận ra làm quan cho nhà Tây Sơn, dần thăng lên chức Hữu thị lang bộ Hộ. Năm 1802, Ông ra làm quan cho triều Gia Long, từng giữ các chức Hộ tào Bắc thành, Thượng thư bộ Hộ, Thượng thư bộ Lại, Quản lí Khâm thiên giám. Tháng 3 năm Kỷ Tỵ (1809), ông được cử làm Chánh sứ sang nhà Thanh. Thời gian ở Yên Kinh (Bắc Kinh), ông chịu khó học hỏi và tìm mua được nhiều sách quý về lịch số và toán học. Tháng Giêng năm Nhâm Thân (1812), khi được cử làm Phó quản lý Khâm Thiên giám sự vụ, Ông đã tâu xin làm lịch Hiệp Kỉ thay cho lịch Vạn Toàn. Lịch Hiệp Kỉ đã được dùng cho tới năm 1945. Năm 1828, Ông về trí sĩ, dốc tâm hoàn thiện quyển sách *Ý Trai toán pháp nhất đắc lục*.

Theo chúng tôi, *Ý Trai toán pháp nhất đắc lục* ([1], 意齋算法一得錄 – *Một điều tâm đắc về toán của Ý Trai*) của Nguyễn Hữu Thận (阮有慎) là cuốn sách toán Hán Nôm dày nhất và có nội dung phong phú nhất trong số 22 cuốn sách toán Hán Nôm còn tìm được đến nay.

*Phép bình phân* (Bình phân pháp) là dạng toán chia đều: Biết tổng số $$S$$ (tiền), chia cho $$N$$ (người), hỏi mỗi người được nhận bao nhiêu? *Phép sai phân là dạng toán chia theo tỉ lệ*: Biết tổng số $$S$$ (tiền), chia cho $$N$$ (người), người thứ $$i$$ được $$n_i$$ phần, hỏi mỗi người được bao nhiêu? Hai dạng toán này thường gặp trong thực tế (chia lương, tiền công, phát lương thực cho quân lính, phân bổ thuế,...). Do đó phép bình phân và phép sai phân là dạng toán bắt buộc trong các kì thi toán ngày xưa. Phép bình phân trong các sách toán Hán Nôm đã được giới thiệu trong [2].

Bài viết này giới thiệu một số bài toán về *Phép sai phân* trong *Ý Trai toán pháp nhất đắc lục*. Chúng tôi kết hợp lời giải của Nguyễn Hữu Thận với ngôn ngữ hiện đại để trình bày cho dễ hiểu. Các dạng toán trong bài viết được sắp xếp theo thứ tự của các tác giả.

**Đơn vị tiền cổ:** *(theo thứ tự từ trên xuống)* 1 quán (quan) = 10 mạch = 600 văn (tiền); 1 mạch (bách) = 60 văn (tiền).

**Đơn vị đo khối lượng:** *(vàng, bạc)* 1 hốt (cân) = 10 lượng (lạng); 1 lạng = 10 tiền; 1 tiền = 10 phân; 1 phân = 10 li; 1 li = 10 hào.

## Dạng 1. Chia theo tỉ lệ

**Bài 1.1.** Nay có số tiền 18 quán 1 mạch 32 văn, chia cho 36 người và một người nhận một nửa. Hỏi mỗi người được nhận bao nhiêu?

**Giải.** Đổi đơn vị: $$18\text{ quán } 1\text{ mạch } 32\text{ văn} = 18 \times 600 + 1 \times 60 + 32 = 10892\text{ văn}$$.

Gọi $$x$$ là số tiền (văn) người thứ 37 được nhận. Mỗi người trong số 36 người nhận $$2x$$ văn.

Theo bài ra ta có: $$36 \times 2x + x = 10892 \Rightarrow 73x = 10892 \Rightarrow x = 149$$ thừa 15 văn.

Vậy mỗi người trong số 36 người nhận 298 văn, người thứ 37 nhận 149 văn, thừa 15 văn.

**Ghi chú.** Phần lớn các bài toán sai phân trong *Ý Trai toán pháp nhất đắc lục* chỉ thực hiện phép chia nguyên (để lại phần dư không chia nhỏ nữa).

**Bài 1.2.** Có số tiền là 3 quán 1 mạch 15 văn, chia cho 30 người, trong đó có một người nhận được 4 phần 7. Hỏi mỗi người được nhận bao nhiêu?

**Giải.** Đổi 3 quán 1 mạch 15 văn = 1875 văn.

Một người nhận $$4x$$ văn, thì 29 người nhận $$7x$$ văn.

Ta có: $$29 \times 7x + 4x = 1875 \Leftrightarrow 207x = 1875 \Leftrightarrow x = 9$$ văn dư 12 văn.

Vậy mỗi người nhận 63 văn, người cuối cùng nhận 36 văn.

**Bài 1.3.** Có số tiền 7 quán 2 mạch, chia cho 50 người, trong đó 10 người nhận bằng nửa những người khác. Hỏi mỗi người nhận được bao nhiêu?

**Giải.** 7 quán 2 mạch = 4320 văn. Gọi số tiền của mỗi người nhận một nửa là $$x$$. Theo bài ra ta có

$$40 \times 2x + 10x = 4320 \Leftrightarrow 90x = 4320 \Leftrightarrow x = 48.$$

*Đáp số:* 40 người, mỗi người nhận 96 văn; 10 người, mỗi người nhận 48 văn.

**Bài 1.4.** Số tiền 25 quán 1 mạch 30 văn, chia cho 249 người, trong đó có 17 người nhận bằng $$\dfrac{3}{7}$$ người khác. Hỏi mỗi người nhận bao nhiêu?

**Giải.** Đổi 25 quán 1 mạch 30 văn = 15090 văn.

Gọi số tiền của mỗi người nhận đủ là $$7x$$. Số tiền những người còn lại nhận là $$3x$$.

Ta có $$232 \times 7x + 17 \times 3x = 15090 \Rightarrow x = 9$$ dư 15 văn.

Vậy mỗi người nhận $$7 \times 9 = 63$$ văn. 17 người, mỗi người được nhận 27 văn, dư 15 văn.

## Dạng 2. Chia theo tỉ lệ cấp số cộng

Tuy chưa sử dụng khái niệm và thuật ngữ *cấp số cộng* (dãy số có số hạng sau bằng số hạng trước cộng với một số không đổi, được gọi là *công sai*, kí hiệu là $$d$$), nhưng dưới đây thực chất là các bài toán về chia theo tỉ lệ cấp số cộng.

**Bài 2.1.** Có số bạc 176 lượng, chia cho 8 người, từ trên xuống dưới, muốn mỗi người chênh nhau 4 lượng. Hỏi mỗi người được nhận bao nhiêu?

**Giải.** Gọi số bạc người được nhận ít nhất là $$x$$. Những người tiếp theo sẽ nhận được là $$x + 4n$$, $$n = 1, 2, \dots, 7$$.

Tổng số bạc là:

$$x + (x + 4) + \dots + (x + 28) = 8x + 112 = 176.$$

Suy ra $$x = 8$$ lượng. Những người tiếp theo nhận tương ứng 12, 16, 20, 24, 28, 32, 36 lượng.

**Bài 2.2.** Có một thiên sách, cộng lại được 3900 chữ, một người chép 12 ngày thì xong. Số chữ người đó viết được trong mỗi ngày chênh nhau 30 chữ. Hỏi mỗi ngày, người đó viết được bao nhiêu chữ?

**Giải.** Gọi số chữ ngày đầu tiên chép là $$x$$. Những ngày tiếp theo sẽ chép được $$x + 30n$$ chữ ($$n = 1, 2, \dots, 11$$). Sau 12 ngày chép được:

$$x + (x + 30) + \dots + (x + 11 \times 30) = 12x + 1980 = 3900.$$

Suy ra $$x = 160$$ chữ. Số chữ mỗi ngày chép được là: 160, 190, 220, 250, 280, 310, 340, 370, 400, 430, 460, 490 chữ.

**Bài 2.3.** Nay có 768 đĩnh bạc, chia đều cho hai nhóm gồm 12 người, nhóm Thượng 4 người, nhóm Hạ 8 người. Hỏi mỗi người được bao nhiêu, biết mỗi người chênh nhau cùng số bạc.

**Giải.** Vì chia đều số bạc cho hai nhóm nên mỗi nhóm được nhận 384 đĩnh.

Gọi số bạc người được nhận ít nhất là $$x$$ và số bạc chênh lệch là $$t$$.

Những người tiếp theo sẽ được nhận là $$x + nt$$, $$n = 1, 2, \dots, 11$$.

Tổng số bạc nhóm Hạ là:

$$x + (x + t) + \dots + (x + 7t) = 8x + 28t.$$

Tổng số bạc nhóm Thượng được nhận là:

$$(x + 8t) + (x + 9t) + (x + 10t) + (x + 11t) = 4x + 38t.$$

Theo bài ra ta có hệ phương trình

$$\begin{cases} 8x + 28t = 384 \\ 4x + 38t = 384 \end{cases} \Leftrightarrow \begin{cases} 2x + 7t = 96 \\ 2x + 19t = 192 \end{cases} \Leftrightarrow t = 8, x = 20.$$

Vậy số bạc mỗi người được nhận lần lượt là: 20, 28, 36, 44, 52, 60, 68, 76, 84, 92, 100 (đĩnh bạc).

## Tài liệu trích dẫn

[1] 阮有慎 Nguyễn Hữu Thận, 意齋算法一得錄 *Ý trai toán pháp nhất đắc lục* (1829), Thư viện Hán Nôm: A.1336; VHv.1184; A. 982; A.1336/a.

[2] A. Volkov, Didactical Dimensions of Mathematical Problems: Weighted Distribution in a Vietnamese Mathematical Treatise, in: Alain Bernard, Christine Proust (Editors), Scientific Sources and Teaching Contexts Throughout History: Problems and Perspectives, Springer, 2014, Chapter 10, pp. 247-271.

*(Kì sau đăng tiếp)*
