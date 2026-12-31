---
layout: ttt_article
title: "Phương pháp vị trí sai kép giải một lớp hệ hai phương trình bậc nhất hai ẩn trong sách toán Hán Nôm"
issue: "209-210"
section: "Lịch sử Toán học"
author: "Tạ Duy Phượng (Viện Toán học), Phạm Vũ Lộc (Trung tâm Vũ trụ Việt Nam), Đoàn Thị Lệ (Đại học Thanh Hoa, Đài Loan), Cung Thị Kim Thành, Phan Thị Ánh Tuyết"
pages: "54"
order: 54
---

### 1. Phương pháp vị trí sai kép

Chương 7 cuốn sách *Cửu chương toán thuật* được Lưu Huy biên soạn vào năm 263 có tên là *Doanh bất túc* (thừa không đủ), trình bày lời giải 20 bài toán lập và giải hệ hai phương trình bậc nhất. Bài toán đầu tiên được phát biểu như sau: Có một số người cùng mua hàng. Nếu mỗi người trả 8 tiền, thì thừa 3 tiền. Nếu mỗi người trả 7 tiền, thì thiếu 4 tiền. Hỏi có bao nhiêu người, giá hàng bao nhiêu?

**Lời giải.** Gọi $$x$$ là số người, $$y$$ (tiền) là số tiền phải trả. Ta có hệ

$$\begin{cases} 8x = y + 3 \quad (1) \\ 7x = y - 4. \quad (2) \end{cases}$$

Giải hệ ta được $$x = 7$$, $$y = 53$$.

Đáp số: 7 người mua, giá hàng 53 tiền.

**Nhận xét:** Có thể coi hai phương trình trên là phương trình của hai đường thẳng, nghiệm của hệ là tọa độ giao điểm của hai đường thẳng.

**Ghi chú:** Phương trình $$(1)$$ là thừa (doanh), phương trình $$(2)$$ là nục (thiếu). Đây chính là dạng toán Doanh bất túc trong [1]. Dạng toán này xuất phát từ các bài toán thực tế: mua hàng, chia tiền, xếp chỗ,... phương tây gọi phương pháp giải hệ phương trình bậc nhất là *Quy tắc vị trí sai kép* (*the rule of double false position*): từ hai vị trí sai (thừa và thiếu), tìm được đáp số đúng. Dạng toán Doanh bất túc đã được trình bày trong các sách toán Việt Nam viết bằng chữ Hán và chữ Nôm (sách toán Hán Nôm).

Bài viết này trình bày phương pháp giải một lớp hệ phương trình bậc nhất hai ẩn có dạng

$$\begin{cases} ax = y + b \\ a'x = y + b' \end{cases}$$

trong các sách toán Hán Nôm Việt Nam.

**Lưu ý:** Ngày xưa chưa có khái niệm số âm và số dương (chỉ có thừa và thiếu, cộng và trừ), cũng không có kí hiệu và phương trình toán học, mọi bài toán được giải bằng lời khá dài dòng. Dạng toán lập và giải hệ hai phương trình bậc nhất là dạng toán quen thuộc với học sinh Trung học cơ sở, vì vậy để bài viết được ngắn gọn, chúng tôi chỉ lập phương trình và cung cấp đáp số. Bạn đọc có thể tự giải hoặc tìm hiểu qua các tài liệu.

### 2. Dạng toán Doanh bất túc trong các sách toán Hán Nôm

Trong các sách toán Hán Nôm có khá nhiều bài toán dạng Doanh bất túc với phân loại và áp dụng sáng tạo. Các bài toán này đã có trong sách của Lương Thế Vinh cách đây 500 năm, hoặc trong các sách đầu thế kỉ XVIII, nhưng nó vẫn còn tính thời sự và có thể được các giáo viên tham khảo và dùng làm các đề luyện thi vào 10.

#### Dạng 2.1. Doanh bất túc (thừa không đủ)

Nguyễn Hữu Thận giải thích ([3], Quyển 6, trang 72) *Doanh nục chư pháp* (Các phép thừa thiếu) như sau: *Doanh nghĩa là thừa, nục là không đủ vậy. Khi có thừa hoặc không đủ thì bù cho nhau để tìm số ở giữa (tìm nghiệm đúng).*

Trong [4], Phạm Gia Kỷ cũng giảng: *Doanh khuyết (thừa thiếu) tức là thừa và không đủ vậy. Hoặc 3 người, 5 người, hoặc bao nhiêu người góp vốn mua một vật, mỗi người xuất...* *(Còn tiếp ở trang sau)*

vốn bằng nhau. Nhưng mỗi người xuất nhiều thì so với giá vật còn dư, mỗi người xuất ít thì so với giá vật không đủ. Nay căn cứ số thừa thiếu mà tính, có thể biết bao nhiêu người góp vốn, giá vật.

**Bài 2.1.1** ([2], trang 30b) Nay có một số học trò đến trường, ngồi trên các chiếu, nếu mỗi chiếu ngồi $$5$$ người thì thiếu $$4$$ người, nếu $$4$$ người ngồi $$1$$ chiếu thì thừa $$3$$ người. Hỏi có bao nhiêu trò, bao nhiêu chiếu?

**Lời giải.** Gọi $$x$$ là số chiếu, $$y$$ là số trò.

Ta có hệ

$$\begin{cases} 5x = y + 4 \\ 4x = y - 3. \end{cases}$$

**Đáp:** $$7$$ chiếu, $$31$$ học trò.

**Ghi chú:** Học trò ngày xưa ngồi học trên chiếu.

**Bài 2.1.2** ([4], trang 46a) Nay mua vật. Nếu mỗi người xuất $$3$$ lạng $$8$$ tiền thì thừa $$7$$ lạng $$2$$ tiền, mỗi người xuất $$3$$ lạng $$3$$ tiền thì thiếu $$4$$ lạng $$8$$ tiền. Hỏi số người, giá vật bao nhiêu?

**Lời giải.** Gọi $$x$$ là số người, $$y$$ (lạng) là số tiền.

Ta có hệ

$$\begin{cases} 3{,}8x = y + 7{,}2 \\ 3{,}3x = y - 4{,}8. \end{cases}$$

**Đáp:** $$24$$ người mua hàng, giá vật là $$84$$ lạng.

**Ghi chú:** $$1$$ lạng $$= 10$$ tiền (đơn vị tiền cổ).

**Bài 2.1.3** ([4], trang 49b) Nay mua vật. Nếu cứ $$4$$ người xuất $$5$$ lạng bạc thì thừa $$1$$ lạng $$5$$ tiền, nếu $$6$$ người xuất $$7$$ lạng bạc thì thiếu $$2$$ lạng. Số người, giá vật là bao nhiêu?

**Lời giải.** Cứ $$4$$ người xuất $$5$$ lạng thì một người xuất $$\frac{5}{4}$$ lạng. Nếu $$6$$ người xuất $$7$$ lạng thì một người xuất $$\frac{7}{6}$$ lạng.

Gọi $$x$$ là số người, $$y$$ (lạng) là giá vật.

Ta có hệ

$$\begin{cases} \dfrac{5}{4}x = y + 1{,}5 \\ \dfrac{7}{6}x = y - 2. \end{cases}$$

**Đáp:** $$42$$ người, giá vật $$51$$ lạng.

### Dạng 2.2 Lưỡng doanh (Cả hai cùng thừa)

Nguyễn Hữu Thận ([3], Quyển 6, trang 73) đã giảng: Nếu cả hai cùng thừa hoặc cả hai cùng thiếu thì tìm người và tìm số tiền đều phải giảm xuống giống nhau (cùng trừ).

**Bài 2.2.1** ([3], Quyển 6, trang 77) Giả sử có người chia quả, mỗi người được chia $$12$$ quả thì thừa $$12$$ quả, mỗi người $$13$$ quả thì vẫn thừa $$6$$ quả. Hỏi số người và số quả mỗi thứ bao nhiêu?

**Lời giải.** Gọi $$x$$ là số người, $$y$$ là số quả.

Ta có hệ

$$\begin{cases} 12x = y - 12 \\ 13x = y - 6. \end{cases}$$

**Đáp:** $$6$$ người, $$84$$ quả.

**Bài 2.2.2** ([3], Quyển 6, trang 79) Giả sử có một tấm gấm, không biết dài bao nhiêu thước. Cần làm thành trướng, cắt thành $$6$$ bức thì mỗi bức thừa $$1$$ thước $$2$$ thốn. Cắt thành $$7$$ bức thì so với trướng cũ, mỗi bức vẫn thừa $$2$$ thốn. Hỏi tấm gấm và tấm trướng mỗi thứ dài bao nhiêu?

**Lời giải.** Gọi $$x$$ là chiều dài một bức trướng, $$y$$ là chiều dài tấm gấm. Vì mỗi bức thừa $$1{,}2$$ thước nên $$6$$ bức thừa $$7{,}2$$ thước, mỗi bức thừa $$0{,}2$$ thước nên $$7$$ bức thừa $$1{,}4$$ thước.

Ta có hệ

$$\begin{cases} 6x = y - 7{,}2 \\ 7x = y - 1{,}4. \end{cases}$$

**Đáp:** Mỗi tấm trướng dài $$5{,}8$$ thước, tấm gấm ban đầu dài $$42$$ thước.

**Ghi chú:** $$1$$ thước ngày xưa (thước ta) $$= 0{,}4\text{ m}$$, $$1$$ thước $$= 10$$ thốn.

**Bài 2.2.3** ([5], trang 47a) Nay có người mua vật. Mỗi người xuất $$2$$ lạng bạc thì thừa $$2$$ lạng, mỗi người xuất $$1$$ lạng $$8$$ tiền $$5$$ phân bạc thì thừa $$6$$ tiền $$5$$ phân. Hỏi số người, giá vật là bao nhiêu?

**Lời giải.** Gọi $$x$$ là số người, $$y$$ (lạng) là giá vật.

Ta có

$$\begin{cases} 2x = y + 2 \\ 1{,}85x = y + 0{,}65. \end{cases}$$

**Đáp:** $$9$$ người, giá vật $$16$$ lạng.

**Ghi chú:** $$1$$ lạng $$= 10$$ tiền, $$1$$ tiền $$= 10$$ phân.

### Dạng 2.3 Lưỡng nục (Cả hai đều thiếu)

**Bài 2.3.1** ([3], Quyển 6, trang 80) Giả sử mua trâu, nếu mỗi con $$15$$ quan thì không đủ $$80$$ quan, nếu mỗi con $$13$$ quan thì vẫn không đủ $$16$$ quan. Hỏi số con trâu và số tiền mỗi thứ là bao nhiêu?

**Lời giải.** Gọi $$x$$ là số trâu, $$y$$ (quan) là số tiền.

Ta có hệ

$$\begin{cases} 15x = y + 80 \\ 13x = y + 16. \end{cases}$$

**Đáp:** $$32$$ trâu, $$400$$ quan.

**Bài 2.3.2** ([3], Quyển 6, trang 82) Giả sử có gạo đổi lụa, không biết có bao nhiêu gạo, biết rằng đổi $$20$$ tấm lụa thì gạo không đủ $$10$$ vuông, đổi $$16$$ tấm lụa thì gạo vẫn không đủ $$2$$ vuông. Hỏi giá mỗi tấm lụa, số lụa và số gạo mỗi thứ là bao nhiêu?

**Lời giải.** Gọi $$x$$ là giá mỗi tấm lụa, $$y$$ là số vuông gạo. Ta có

$$\begin{cases} 20x = y + 10 \\ 16x = y + 2. \end{cases}$$

**Đáp:** $$1$$ tấm lụa giá $$2$$ vuông gạo, $$20$$ tấm lụa giá $$40$$ vuông gạo, số gạo là $$30$$ vuông.

**Ghi chú:** Vuông - đơn vị đong gạo ngày xưa. $$1$$ vuông gạo $$= 604\text{ gr } 50$$.

### Dạng 2.4 Nhất doanh nhất thích túc (Một thừa một đủ)

**Bài 2.4.1** ([4], trang 48b) Nay mua vật. Nếu mỗi người xuất $$5$$ lạng vàng thì thừa $$7$$ lạng, nếu mỗi người xuất $$4$$ lạng thì đủ. Hỏi số người mua hàng và giá vật là bao nhiêu?

**Lời giải.** Gọi $$x$$ là số người, $$y$$ (lạng) là giá vật.

Ta có hệ

$$\begin{cases} 5x = y + 7 \\ 4x = y. \end{cases}$$

**Đáp:** $$7$$ người, giá vật là $$28$$ lạng.

**Bài 2.4.2** ([3], Quyển 6, trang 85) Giả sử phải tính số ngày trong hành trình, nếu mỗi ngày đi được $$55$$ dặm thì cách nơi muốn đến $$60$$ dặm, nếu mỗi ngày đi $$60$$ dặm thì đến đúng nơi. Hỏi số ngày và số dặm đường mỗi thứ là bao nhiêu?

**Lời giải.** Gọi $$x$$ là số ngày, $$y$$ (dặm) là quãng đường đi. Ta có hệ

$$\begin{cases} 55x = y - 60 \\ 60x = y. \end{cases}$$

**Đáp:** $$12$$ ngày, quãng đường dài $$720$$ dặm.

**Bài 2.4.3** ([3], Quyển 6, trang 82) Giả sử có các nhà góp lương thực, không biết có bao nhiêu nhà, chỉ biết mỗi nhà góp $$3$$ bát gạo thì thừa $$20$$ vuông, mỗi vuông là $$30$$ bát, mỗi nhà góp $$2$$ bát $$5$$ hợp gạo thì đủ. Hỏi số nhà và số gạo mỗi thứ là bao nhiêu?

**Lời giải.** $$20$$ vuông $$= 20 \times 30$$ bát $$= 600$$ bát.

Gọi $$x$$ là số nhà, $$y$$ là số bát gạo.

Ta có

$$\begin{cases} 3x = y + 600 \\ 2{,}5x = y. \end{cases}$$

**Đáp:** $$1200$$ nhà góp $$3000$$ bát $$= 100$$ vuông.

### Dạng 2.5 Nhất nục nhất thích túc (Một thiếu một đủ)

**Bài 2.5.1** ([4], trang 49a) Nay mua vật. Nếu mỗi người xuất $$6$$ lạng bạc thì thiếu $$12$$ lạng, nếu mỗi người xuất $$8$$ lạng thì đủ. Hỏi người và giá vật.

**Lời giải.** Gọi $$x$$ là số người, $$y$$ (lạng) là giá vật.

Ta có hệ

$$\begin{cases} 6x = y - 12 \\ 8x = y. \end{cases}$$

**Đáp:** $$6$$ người, giá vật $$48$$ lạng.

**Bài 2.5.2** ([3], Quyển 6, trang 92) Giả sử có thuyền chở gỗ, cứ $$4$$ thuyền chở $$60$$ cây thì thiếu $$60$$ cây, cứ $$3$$ thuyền chở $$40$$ cây thì vừa đủ. Hỏi số thuyền và số cây mỗi thứ là bao nhiêu?

**Lời giải.** $$4$$ thuyền chở $$60$$ cây thì mỗi thuyền chở $$15$$ cây, $$3$$ thuyền chở $$40$$ cây thì trung bình mỗi thuyền chở $$\frac{40}{3}$$ cây.

Gọi $$x$$ là số thuyền, $$y$$ là số cây gỗ.

Ta có hệ

$$\begin{cases} 15x = y + 60 \\ \dfrac{40}{3}x = y. \end{cases}$$

**Đáp:** $$36$$ thuyền chở $$480$$ cây gỗ.

### Dạng 2.6 Các bài toán khó

Sách toán Hán Nôm cũng thường có mục Các bài toán khó, tương tự như toán nâng cao trong các sách toán hiện đại. Mục này liệt kê một số bài toán đưa về dạng doanh bất túc, tuy không khó với học sinh hiện nay, nhưng có thể được coi là khó với các sĩ tử ngày xưa.

**Bài 2.6.1** ([3], Quyển 6, trang 76) Giả sử có đám người đi thuyền qua sông. Nếu mỗi thuyền chở $$13$$ người thì thừa $$12$$ người. Nếu mỗi thuyền chở $$18$$ người thì thừa $$1$$ thuyền. Hỏi tất cả số người và số thuyền là bao nhiêu?

**Lời giải.** Gọi $$x$$ là số thuyền, $$y$$ là số người.

Ta có hệ

$$\begin{cases} 13x = y - 12 \\ 18(x - 1) = y. \end{cases}$$

**Đáp:** $$6$$ thuyền, $$90$$ người.

**Bài 2.6.2** ([5], Đề 15, trang 53-54) Trong nhà, khách và ghế không biết bao nhiêu, nhưng nếu $$2$$ người cùng ngồi một ghế thì $$9$$ người không có ghế ngồi, nếu $$3$$ người một ghế thì $$9$$ ghế lại không có người ngồi. Nay hỏi trong nhà có bao nhiêu khách, bao nhiêu ghế?

**Lời giải.** Gọi $$x$$ là số ghế, $$y$$ là số người.

Ta có hệ

$$\begin{cases} 2x = y - 9 \\ 3(x - 9) = y. \end{cases}$$

**Đáp:** $$36$$ ghế, $$81$$ người.

**Kết luận.** Lập và giải phương trình, hệ phương trình (bậc nhất và bậc hai) là dạng toán thường xuyên có mặt trong các đề thi vào 10 hiện nay. Dạng toán giải hệ phương trình bậc nhất xuất phát từ những bài toán thực tế, đã có mặt trong các sách toán Trung Hoa cách đây 2000 năm với tên gọi Doanh bất túc (thừa không đủ), và vẫn còn được quan tâm và phát triển trong thế kỉ XXI với tên gọi Phương pháp vị trí sai kép (xem [6]). Bài viết giới thiệu các bài toán dạng Doanh bất túc trong một số sách toán Hán Nôm, qua đó có thể tìm hiểu và phân tích phương pháp giải toán cũng như tư duy toán học của người Việt xưa. Hi vọng nó vẫn có ích trong dạy và học ngày nay, nhất là trong các buổi ngoại khóa toán.

### Tài liệu dẫn

1. 刘徽 Lưu Huy (năm 263), *Cửu chương toán thuật* 九章算术, https://ctext.org/nine-chapters/zh, Bản dịch tiếng Nga (1958), tiếng Anh (1999), tiếng Pháp (2004).
2. 梁世榮 Lương Thế Vinh, 算法大成 *Toán pháp đại thành*, Thư viện Hán Nôm, A.2931, Vhv. 1152.
3. 阮有慎 Nguyễn Hữu Thận (năm 1829), 意齋算法一得錄, *Ý trai toán pháp nhất đắc lục*, Thư viện Hán Nôm, A.1336.
4. 范嘉紀 Phạm Gia Kỷ, 大成算學指明 *Đại thành toán học chỉ minh*, Thư viện Hán Nôm, A.1555.
5. 阮瑾 Nguyễn Cẩn (1909), 筆算指南 *Bút toán chỉ nam*, Thư viện Hán Nôm, A.1031, Vhv.282.
6. *Joanna Maria Papakonstantinou, Historical Development of the BFGS Secant Method and Its Characterization Properties, Luận án Tiến sĩ, Rice University, Houston, USA, 2009.*
