---
layout: ttt_article
title: "Về đề thi giải toán trên máy tính khoa học"
slug: "03-ve-de-thi-giai-toan-tren-may-tinh-khoa-hoc"
section: "Học ra sao? Giải toán thế nào?"
author: "PGS. TS. Tạ Duy Phượng (Viện Toán học), Nguyễn Văn Hoàn (Sở Giáo dục và Đào tạo Hà Nội), ThS. Phùng Kim Dung (Tổ trưởng tổ Toán - tin trường THPT chuyên Hà Nội-Amsterdam)"
issue: 154
month: 12
year: 2015
magazine_pages: "3–4"
lang: vi
permalink: /ttt/154/03-ve-de-thi-giai-toan-tren-may-tinh-khoa-hoc/
---

*Bài viết giới thiệu và phân tích lời giải một số câu trong **Đề thi Giải toán trên máy tính cầm tay môn Toán THCS** của Sở Giáo dục và Đào tạo Hà Nội năm học 2014-2015.*

Khác với các năm trước, đề thi năm nay gồm 3 bài, mỗi bài gồm 5 câu, trong đó Bài 1 (10 điểm) là bài thi dạng trắc nghiệm nhiều lựa chọn, mỗi câu 2 điểm; Bài 2 (5 điểm) là bài thi trắc nghiệm dạng Đúng - Sai, mỗi câu 1 điểm; Bài 3 (15 điểm) là bài thi trắc nghiệm dạng điền đáp số (kèm theo trình bày vắn tắt lời giải). Thời gian làm bài là 60 phút. Tổng điểm là 30 điểm. Nhiều bạn làm bài tốt: Điểm cao nhất là 29,5. Điểm vào đội tuyển thi Quốc gia là 28,5. Dưới đây chúng tôi giới thiệu và phân tích một số câu trong đề thi.

## 1. Làm toán hay làm tính?

Một số học sinh ngại sử dụng máy tính. Ngược lại, một số học sinh lại tuyệt đối hóa máy tính. Theo chúng tôi, cần cố gắng *kết hợp hài hòa giữa tư duy toán học và sử dụng máy tính*. Máy tính nên được coi như là *một công cụ, một dụng cụ thử nghiệm, trợ giúp đắc lực cho giải toán*. Các bài toán dưới đây có thể được coi là những ví dụ minh họa tốt cho quan điểm này.

**Câu I.5.** Số nghiệm nguyên của phương trình $$x^4 - 17x^3 + 77x^2 - 85x + 360 = 0$$ là (chọn đáp số đúng):

A. $$0$$; &emsp; B. $$1$$; &emsp; C. $$2$$; &emsp; D. $$3$$; &emsp; E. $$4$$.

**Lời giải.** Nghiệm nguyên (nếu có) phải là ước của $$360$$, tức là một trong các số $$\pm 1; \pm 2; \pm 3; \pm 4; \pm 5; \pm 6; \dots; \pm 360$$.

Vì số ước của $$360$$ khá nhiều, nên nếu tính tay (lần lượt thay $$x = 1, 2, 3, \dots$$ vào phương trình để mò ra được nghiệm nguyên $$x_1 = 8, x_2 = 9$$) là khá vất vả.

Cũng có thể giải bằng *phương pháp hệ số bất định*: Phân tích đa thức vế trái ra thừa số

$$x^4 - 17x^3 + 77x^2 - 85x + 360 = (x^2 + ax + b)(x^2 + cx + d).$$

So sánh hệ số hai đa thức ta được hệ

$$a + c = -17; \quad b + d + ac = 77; \quad bc + ad = -85.$$

Có lẽ cũng không dễ dàng mò ra được nghiệm của hệ này là $$a = -17; b = 72; c = 0; d = 5$$.

*Máy tính có thể trợ giúp tìm ra các nghiệm nguyên nhanh hơn như sau.* Khai báo đa thức $$P(x) = x^4 - 17x^3 + 77x^2 - 85x + 360 = 0$$:

<kbd>ALPHA</kbd> <kbd>X</kbd> <kbd>^</kbd> 4 <kbd>−</kbd> 17 <kbd>ALPHA</kbd> <kbd>X</kbd> <kbd>^</kbd> 3 <kbd>+</kbd> 77 <kbd>ALPHA</kbd> <kbd>X</kbd> <kbd>x²</kbd> <kbd>−</kbd> 85 <kbd>ALPHA</kbd> <kbd>X</kbd> <kbd>+</kbd> 360

Bấm phím <kbd>CALC</kbd> (Calculate) để tính giá trị của biểu thức. Máy hỏi `X?` Khai báo $$x = 1$$: 1 <kbd>=</kbd>, máy cho đáp số: $$336$$ ($$P(1) = 336$$). Lần lượt bấm phím <kbd>=</kbd> và khai báo $$x = 2; 3; 4; 5; 6; 8; 9; 10$$, ta tìm được các nghiệm nguyên $$x = 8$$ và $$x = 9$$.

Phân tích đa thức ra thừa số (bằng tay) ta được:

$$x^4 - 17x^3 + 77x^2 - 85x + 360 = (x - 8)(x - 9)(x^2 + 5).$$

Vậy phương trình chỉ có hai nghiệm nguyên là $$x = 8$$ và $$x = 9$$.

**Nhận xét.** Khá nhiều bạn giải đúng đáp số là **C** (hai nghiệm nguyên). Tuy nhiên, cũng khá nhiều bạn ghi đáp số một cách *hú họa*.

**Câu II.2.** Cho dãy số: $$3; 17; 45; 87; 143; \dots$$. Dựa vào quy luật của dãy số, một học sinh đã tìm được số hạng thứ 100 của dãy số là $$69303$$.

Kết quả trên là đúng hay sai?

A. Đúng &emsp;&emsp; B. Sai.

**Lời giải.** Ta có

$$u_1 = 3; \quad u_2 = 3 + 14 \times 1$$

$$u_3 = 3 + 14 \times 1 + 14 \times 2$$

$$u_4 = 3 + 14 \times 1 + 14 \times 2 + 14 \times 3.$$

Suy ra $$u_n = 3 + 14 \times [1 + 2 + 3 + \dots + (n - 1)]$$.

Vậy $$u_{100} = 3 + 14 \times (1 + 2 + 3 + \dots + 99) = 69303$$.

Vậy đáp án đúng là A.

**Lời bình.** Bài này thực chất không cần dùng máy tính (dễ dàng tính tay được tổng $$1 + 2 + 3 + \dots + 99 = \dfrac{99 \cdot 100}{2} = 4950$$). Nhiều bạn đã không phát hiện ra *quy luật toán học* (công thức tổng quát) của dãy số.

**Câu III.1.** Tìm nghiệm chính xác (dưới dạng căn thức) của phương trình $$x^3 + x^2 + x = -\dfrac{1}{3}$$.

**Lời giải.** Ta có

$$x^3 + x^2 + x = -\frac{1}{3} \Leftrightarrow 3x^3 + 3x^2 + 3x + 1 = 0$$

$$\Leftrightarrow (x + 1)^3 + 2x^3 = 0 \Leftrightarrow (x + 1)^3 = -2x^3$$

$$\Leftrightarrow (x + 1) = -x\sqrt[3]{2} \Leftrightarrow x = -\frac{1}{1 + \sqrt[3]{2}} = -\frac{\sqrt[3]{4} - \sqrt[3]{2} + 1}{3}.$$

**Nhận xét.** Nhiều bạn chỉ biết dùng chương trình giải phương trình bậc ba cài đặt trong máy để tìm ra đáp số gần đúng, không đạt yêu cầu của đề bài. Tuy nhiên, nhiều bạn cũng biết *giải toán* như trên. Bài này nhắc nhở: *làm tính nhưng đừng quên các phương pháp toán học* (biến đổi đại số).

**Câu III.4.** Biết $$S$$ là tổng các hệ số của đa thức $$P(x) = (x^3 - 3x^2 + 4x + 5)^{2015}$$. Tìm ba chữ số tận cùng của $$S$$.

**Lời giải.** Tổng các hệ số $$S$$ của đa thức $$P(x)$$ bằng:

$$S = a_0 + a_1 + a_2 + \dots = P(1) = 7^{2015}.$$

Ta có $$7^5 = 16807 \equiv 807 \pmod{1000}$$.

Vì $$7^{10} = 282475249 \equiv 249 \pmod{1000}$$ và $$249^2 = 62001 \equiv 1 \pmod{1000}$$

$$\Rightarrow 7^{2000} = ((7^{10})^2)^{100} \equiv 1 \pmod{1000}$$

$$\Rightarrow 7^{15} = 7^{10} \times 7^5 \equiv 249 \times 807 \equiv 943 \pmod{1000}.$$

Do đó $$7^{2015} = 7^{2000} \times 7^{15} \equiv 943 \pmod{1000}$$.

Vậy ba chữ số tận cùng của $$S$$ là $$943$$.

**Nhận xét.** Nhiều bạn đã dùng các cách khác để tìm số dư của $$7^{2015}$$ khi chia cho $$1000$$. Chứng tỏ kiến thức số học của các bạn khá vững.

**Câu III.5.** Cho dãy số $$\{u_n\}$$ xác định như sau:

$$u_1 = \frac{1}{4}; \quad u_n = \frac{n^2 + n - 2}{n^2 + 3n} u_{n-1}, \text{ với } n = 1, 2, 3, \dots$$

Tính giá trị gần đúng của tổng $$S = u_1 + u_2 + u_3 + \dots + u_{2015}$$.

**Lời giải.** Ta có

$$u_n = \frac{n^2 + n - 2}{n^2 + 3n} u_{n-1} = \frac{(n - 1)(n + 2)}{n(n + 3)} u_{n-1}$$

$$= \frac{(n - 1)(n + 2)}{n(n + 3)} \cdot \frac{(n - 2)(n + 1)}{(n - 1)(n + 2)} u_{n-2}$$

$$= \dots = \frac{1 \cdot 4}{n(n + 3)} u_2 = \frac{1}{n(n + 3)}.$$

**Nhận xét.** Ta cũng có thể dễ dàng chứng minh bằng quy nạp toán học công thức $$u_n = \dfrac{1}{n(n + 3)}$$.

Từ $$\dfrac{1}{n} - \dfrac{1}{n + 3} = \dfrac{3}{n(n + 3)}$$ ta có

$$S = \frac{1}{1 \cdot 4} + \frac{1}{2 \cdot 5} + \dots + \frac{1}{2014 \cdot 2017} + \frac{1}{2015 \cdot 2018}$$

$$= \frac{1}{3}\left(1 - \frac{1}{4} + \frac{1}{2} - \frac{1}{5} + \dots + \frac{1}{2015} - \frac{1}{2018}\right)$$

$$= \frac{1}{3}\left(1 + \frac{1}{2} + \frac{1}{3} - \frac{1}{2016} - \frac{1}{2017} - \frac{1}{2018}\right) \approx 0,61061532.$$

*(Chú thích biên tập: Bản in gốc trên báo in nhầm thừa số $$\frac{1}{3}$$ thành $$3$$ trước dấu ngoặc, và ở Cách 2 in nhầm `ALPHA X + 3` thành `ALPHA X + 1`; kết quả gần đúng $$0,61061532$$ vẫn đúng theo công thức chuẩn.)*

**Cách 2.** Sử dụng máy tính có phím tính tổng <kbd>Σ</kbd> để tính $$S$$:

<kbd>SHIFT</kbd> <kbd>Σ</kbd> 1 <kbd>□/□</kbd> <kbd>ALPHA</kbd> <kbd>X</kbd> <kbd>(</kbd> <kbd>ALPHA</kbd> <kbd>X</kbd> <kbd>+</kbd> 3 <kbd>)</kbd> <kbd>&gt;</kbd> <kbd>&gt;</kbd> 1 <kbd>▲</kbd> <kbd>2015</kbd> <kbd>=</kbd> ($$0,6106153252$$)

Đáp số $$S = 0,6106$$.

## 2. Nhận xét chung

Qua bài làm của các thí sinh, các thầy cô giáo thấy rõ một điều cần nhắc các bạn: Không nên, thậm chí không được *tuyệt đối hóa máy tính* (có bạn bài nào cũng dùng máy tính), làm mất kĩ năng toán học và đôi khi phức tạp. Một lần nữa xin được nhắc lại: Cần kết hợp hài hòa giữa *tư duy toán học* và *công cụ máy tính*. Đó cũng là xu thế phát triển của toán học ứng dụng trong thời đại công nghệ thông tin. Sử dụng máy tính khoa học (scientific calculator) giúp các bạn bước đầu làm quen với lập trình và sử dụng máy tính để giải các bài toán ứng dụng thực tế phức tạp sau này.
