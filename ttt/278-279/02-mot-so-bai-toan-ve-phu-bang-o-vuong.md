---
layout: ttt_article
title: "Một số bài toán về phủ bảng ô vuông"
issue: "278-279"
section: "Dành cho các nhà Toán học nhỏ"
author: "Nguyễn Tiến Lâm (Câu lạc bộ Toán A1, Hà Nội)"
pages: "2–7"
permalink: /ttt/278-279/02-mot-so-bai-toan-ve-phu-bang-o-vuong/
---

### 1. Giới thiệu

Bài toán phủ bảng ô vuông là một chủ đề kinh điển trong toán học tổ hợp và tin học, xoay quanh việc lát kín một bảng ô vuông hoặc hình chữ nhật bằng các hình dạng cho trước (như domino $$2 \times 1$$, tromino hình chữ L, hoặc các đa giác nhỏ) sao cho không chồng lấn và không bỏ sót ô nào. Đây không chỉ là một bài toán lý thú về mặt lý thuyết, mà còn có nhiều ứng dụng thực tế trong thiết kế mạch in, lát gạch nền, lập lịch và tối ưu hóa. Các phương pháp giải thường sử dụng tô màu, quy hoạch động, hoặc chia để trị, đồng thời gắn liền với những bài toán nổi tiếng như lát domino cho bàn cờ khuyết hay đếm số cách lát gạch. Trong phạm vi bài viết này, tôi giới thiệu một số bài toán phủ bảng ô vuông với các hình quen thuộc như domino, tromino, tetromino,... Công cụ chính là sử dụng ý tưởng tô màu (phân hoạch tập hợp).

### 2. Kiến thức chuẩn bị

Bảng ô vuông cỡ $$m \times n$$ ($$m, n \in \mathbb{N}^*$$) là bảng gồm $$m$$ hàng và $$n$$ cột, có $$mn$$ ô vuông. Mỗi ô vuông của bảng được gọi là ô vuông đơn vị. Ô vuông nằm ở giao của hàng $$i$$ và cột $$j$$ ($$1 \le i \le m$$, $$1 \le j \le n$$) được kí hiệu là ô $$(i, j)$$.

Xét bảng ô vuông cỡ $$m \times n$$. Ta gọi một bảng ô vuông $$k \times h$$ với $$1 \le k \le m$$, $$1 \le h \le n$$ là bảng con của bảng $$m \times n$$, là bảng ô vuông được tạo ra từ $$k$$ hàng liên tiếp và $$h$$ cột liên tiếp của bảng $$m \times n$$.

Dưới đây ta giới thiệu một số hình polyomino thường xuất hiện trong các bài toán phủ bảng ô vuông:

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/02-mot-so-bai-toan-ve-phu-bang-o-vuong-fig1.svg" alt="Các hình polyomino: Domino, Tromino I, Tromino L, Tetromino I, Tetromino L, Tetromino Z, Tetromino T">
  <figcaption>Một số hình polyomino quen thuộc</figcaption>
</figure>

Các hình trên có thể xoay một góc $$90^\circ$$ hoặc lật trái, lật phải.

### 3. Một số bài toán về phủ bảng ô vuông

Sau đây, ta sẽ xét một vài bài toán phủ bảng ô vuông bằng các polyomino. Công cụ chính mà chúng ta sử dụng ở các ví dụ dưới đây là bài toán tô màu các ô vuông của bảng, thực chất là phân hoạch tập các ô vuông của bảng thành các tập con. Tô màu như thế nào thì dựa vào hình thù của các polyomino, nhưng cũng nên chú ý một số cách tô màu thông dụng như tô màu đen trắng xen kẽ theo màu bàn cờ vua; tô màu nguyên một hàng hoặc một cột; tô các khối màu theo các bảng con,...

**Bài 1.** Xét bảng ô vuông cỡ $$m \times n$$, $$m, n \in \mathbb{N}^*$$. Tìm điều kiện cần và đủ để có thể phủ kín bảng ô vuông bằng các hình Tromino I.

**Lời giải.** Ta chứng minh điều kiện cần và đủ để có thể phủ kín bảng ô vuông $$m \times n$$ bởi các hình Tromino I (các hình này có thể xoay một góc $$90^\circ$$) là $$3 \mid mn$$. Thật vậy, ta chia làm hai phần: cần và đủ.

*Điều kiện cần:* Mỗi hình Tromino I có 3 hình vuông đơn vị nên nếu phủ kín bảng ô vuông bằng các hình Tromino I thì số ô vuông của bảng phải chia hết cho 3, tức là $$3 \mid mn$$.

*Điều kiện đủ:* Giả sử $$3 \mid mn$$ thì $$3 \mid m$$ hoặc $$3 \mid n$$. Không mất tính tổng quát, giả sử $$3 \mid n$$. Khi đó dễ thấy bảng có thể được phủ kín bằng các hình Tromino I nằm ngang, cụ thể phủ kín mỗi hàng bằng các hình này do số ô vuông của mỗi hàng chia hết cho 3 (hình minh họa là bảng $$4 \times 6$$ được phủ kín bởi các hình Tromino I).

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/02-mot-so-bai-toan-ve-phu-bang-o-vuong-fig2.svg" alt="Hình Tromino I và bảng 4x6 phủ bởi tromino I ngang">
  <figcaption>Hình Tromino I và bảng \(4 \times 6\) phủ bởi tromino I ngang</figcaption>
</figure>

Tóm lại, điều kiện cần và đủ là $$3 \mid mn$$.

**Bài 2.** Xét bảng ô vuông cỡ $$m \times n$$ với $$m, n$$ là các số nguyên dương lớn hơn 2. Tìm điều kiện cần và đủ để có phủ kín bảng ô vuông này bằng các hình Tetromino L.

**Lời giải.** Trước hết, ta nhận thấy muốn phủ kín bảng ô vuông bởi các hình Tetromino L thì $$mn$$ phải chia hết cho 4, kéo theo $$m$$ hoặc $$n$$ chẵn. Không mất tính tổng quát, giả sử $$m$$ chẵn. Tô màu bảng ô vuông như hình vẽ sau:

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/02-mot-so-bai-toan-ve-phu-bang-o-vuong-fig3.svg" alt="Tô màu xen kẽ các hàng và cách phủ bảng 2x4, 3x8 bằng các hình Tetromino L">
  <figcaption>Tô màu xen kẽ các hàng và cách phủ bảng \(2 \times 4\), \(3 \times 8\) bằng Tetromino L</figcaption>
</figure>

Mỗi hình Tetromino L phủ 3 ô đen, 1 ô trắng hoặc 3 ô trắng, 1 ô đen. Giả sử có $$x$$ hình Tetromino L phủ 3 ô đen, 1 ô trắng và $$y$$ hình Tetromino L phủ 3 ô trắng, 1 ô đen. Thế thì số hình Tetromino L là $$x + y = \frac{mn}{4}$$ và vì $$2 \mid mn$$ nên số ô đen bằng số ô trắng, kéo theo $$3x + y = x + 3y$$. Từ đó ta có $$x = y$$ dẫn tới $$mn = 8x$$, tức là $$8 \mid mn$$.

Tiếp theo, ta chứng minh $$8 \mid mn$$ cũng là điều kiện đủ để có thể phủ kín bảng ô vuông bởi các hình Tetromino L. Trước hết, ta chứng minh có thể phủ kín các bảng cỡ $$2 \times 4$$ và $$3 \times 8$$ bởi các hình Tetromino L (minh họa ở hình trên).

Giờ ta sẽ xây dựng cách tô cho bảng cỡ $$m \times n$$ trong đó $$8 \mid mn$$. Xét hai khả năng:

- Nếu $$m, n$$ cùng chẵn thì trong hai số $$m, n$$ tồn tại một số chia hết cho 4. Không mất tính tổng quát, giả sử $$n$$ chia hết cho 4 còn $$m$$ chẵn nên bảng $$m \times n$$ sẽ được chia thành $$\frac{mn}{8}$$ hình chữ nhật cỡ $$2 \times 4$$. Các hình này, theo trên, phủ được bằng các hình Tetromino L.
- Nếu trong hai số $$m, n$$ có ít nhất một số lẻ, giả sử $$m$$ lẻ, viết $$m = 2k + 3$$ với $$k \in \mathbb{N}^*$$ và ta phải có $$8 \mid n$$. Khi ấy bảng $$m \times n$$ được chia thành $$\frac{n}{8}$$ hình chữ nhật cỡ $$3 \times 8$$ và $$\frac{kn}{4}$$ hình chữ nhật cỡ $$2 \times 4$$. Theo trên, có thể phủ kín bảng bằng các hình Tetromino L.

Tóm lại, điều kiện cần và đủ là $$8 \mid mn$$.

**Bài 3.** Xét bảng ô vuông cỡ $$m \times n$$ với $$m, n \in \mathbb{N}^*$$. Tìm điều kiện cần và đủ để phủ kín bảng ô vuông bằng các hình Tromino L.

**Lời giải.** Rõ ràng là nếu bảng chỉ có đúng một hàng hoặc đúng một cột thì không thể phủ bằng các quân Tromino L. Như vậy $$m, n \ge 2$$. Rõ ràng để phủ kín bảng bằng các quân Tromino L thì số ô vuông của bảng phải chia hết cho 3, tức là điều kiện cần ta phải có $$3 \mid mn$$.

Xét một số trường hợp:

- $$m = 2$$ hoặc $$n = 2$$: Không mất tính tổng quát, giả sử $$m = 2$$. Theo trên, ta phải có $$3 \mid n$$. Hơn nữa, khi $$3 \mid n$$ thì bảng ô vuông cỡ $$2 \times n$$ có thể chia thành các bảng con cỡ $$2 \times 3$$ và mỗi bảng con này được phủ kín bằng hai hình Tromino L, do đó có thể phủ kín bảng $$2 \times n$$ bằng các hình Tromino L.
- $$m = 3, n \ge 3$$ hoặc $$n = 3, m \ge 3$$: Không mất tính tổng quát, giả sử $$m = 3, n \ge 3$$. Ta chứng minh điều kiện cần và đủ để phủ kín được bảng là $$n$$ chẵn. Thật vậy, tô màu hàng 1 và hàng 3 của bảng bởi màu đen, hàng 2 bởi màu trắng. Mỗi hình Tromino L phủ 2 ô đen, 1 ô trắng hoặc 2 ô trắng, 1 ô đen. Giả sử có $$x$$ hình phủ 2 ô đen, 1 ô trắng và $$y$$ hình phủ 2 ô trắng, 1 ô đen. Khi đó tổng số hình Tromino là $$x + y = n$$ và số ô đen là $$2x + y = 2n$$. Từ đây tìm được $$x = n, y = 0$$. Như vậy các quân Tromino phải chiếm hai ô vuông ở hàng 1, một ô vuông ở hàng 2 hoặc hai ô vuông ở hàng 3, một ô vuông ở hàng 2. Điều này có nghĩa là số ô vuông của hàng 1 phải là số chẵn, kéo theo $$n$$ chẵn. Ngược lại khi $$n$$ chẵn thì bảng ô vuông có thể chia thành các bảng con cỡ $$3 \times 2$$ và tương tự như trường hợp đầu tiên, có thể phủ kín các bảng con này bằng hai hình Tromino L, dẫn tới có thể phủ kín bảng ô vuông $$3 \times n$$ với $$n$$ chẵn bằng các hình Tromino L.
- $$m, n \ge 4$$: Ta chứng minh điều kiện đủ để phủ kín bằng các Tromino L là $$3 \mid mn$$. Thật vậy, không mất tính tổng quát có thể giả sử $$3 \mid n$$. Thế thì do $$n \ge 4$$ nên $$n \ge 6$$. Nếu $$m$$ chẵn thì có thể chia bảng $$m \times n$$ thành các bảng con cỡ $$2 \times 3$$ và theo trên có thể phủ kín bảng bằng các hình Tromino L. Nếu $$m$$ lẻ thì $$m \ge 5$$. Tới đây chia thành các trường hợp nhỏ hơn:
  - Nếu $$n$$ chẵn thì do $$n$$ chia hết cho 3 nên $$n$$ chia hết cho 6. Khi đó bảng ô vuông có thể chia thành các bảng con cỡ $$5 \times 6$$ và $$2 \times n$$ như hình vẽ minh họa dưới đây. Bảng $$5 \times 6$$ được chia thành các bảng $$2 \times 3$$ và $$3 \times 2$$ nên có thể phủ được bởi các hình Tromino L; bảng $$2 \times n$$ với $$n$$ chia hết cho 3 có thể chia thành các bảng $$2 \times 3$$ nên cũng phủ kín được bằng các hình Tromino L.
  - Nếu $$n$$ lẻ và do $$n$$ chia hết cho 3 nên viết $$n = 6k + 3$$. Lưu ý là $$n \ge 9$$ và viết $$n = 9 + 6(k - 1)$$ thì bảng đã cho có thể chia thành các bảng con $$5 \times 6$$, $$5 \times 9$$ và $$2 \times n$$. Bảng $$5 \times 9$$ có thể được phủ kín bằng các hình Tromino L như hình vẽ dưới đây. Các bảng con còn lại đều phủ được bằng các hình Tromino L theo như các phần trên.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/02-mot-so-bai-toan-ve-phu-bang-o-vuong-fig4.svg" alt="Cách phủ bảng 2x3, 3x2, 7x12 và 5x9 bằng Tromino L">
  <figcaption>Phủ các bảng \(2 \times 3\), \(3 \times 2\), phân chia bảng \(7 \times 12\) và phủ bảng \(5 \times 9\) bằng Tromino L</figcaption>
</figure>

Tóm lại, điều kiện cần và đủ để bảng ô vuông $$m \times n$$ có thể được phủ kín bởi các hình Tromino L là:

- $$m, n$$ có một số bằng 3, số còn lại chẵn;
- $$m, n > 3$$ và $$3 \mid mn$$ (hoặc một số bằng 2 và số còn lại chia hết cho 3).

**Bài 4.** Cho bảng ô vuông cỡ $$14 \times 14$$. Chứng minh rằng không thể phủ kín bảng ô vuông này bằng các hình Tetromino T. Hỏi phải bỏ đi ít nhất bao nhiêu ô vuông để có thể phủ kín bảng ô vuông này bằng các hình Tetromino T.

**Lời giải.** Giả sử phản chứng có thể phủ kín bảng ô vuông bằng các Tetromino T. Tô màu đen trắng xen kẽ như màu bàn cờ vua, thì mỗi Tetromino T phủ 3 đen, 1 trắng hoặc 3 trắng, 1 đen. Giả sử có $$a$$ quân phủ 3 đen, 1 trắng và $$b$$ quân phủ 3 trắng, 1 đen. Thế thì tổng số hình Tetromino T là $$a + b = 49$$ và số ô đen là $$3a + b = 98$$, số ô trắng là $$3b + a = 98$$. Giải tìm được $$a = b = \frac{49}{2}$$, vô lí.

Mỗi Tetromino T chứa đúng 4 ô vuông nên để có thể phủ kín một bảng ô vuông bằng các quân này thì số ô vuông của bảng phải chia hết cho 4. Dựa theo ví dụ trên, ta thấy không thể phủ kín bảng $$14 \times 14$$ bằng các quân Tetromino T. Từ đây, ta bắt buộc phải loại bỏ một số ô, và số ô bỏ đi phải là bội số dương của 4, nghĩa là tối thiểu 4. Giờ ta chứng minh nếu bỏ đi đúng 4 ô, ta có thể phủ kín bảng ô vuông bằng các quân Tetromino T. Thật vậy, bỏ đi một ô ở góc bên phải dưới cùng và ba ô vuông ở góc bên trái trên cùng, sau đó ta có thể phủ bảng cờ $$12 \times 12$$ bằng các hình $$4 \times 4$$ dưới đây (có 9 hình như thế), còn phần còn lại sẽ được phủ như sau:

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/02-mot-so-bai-toan-ve-phu-bang-o-vuong-fig5.svg" alt="Phủ bảng 4x4 và phần viền hình chữ L bỏ 4 ô góc bằng Tetromino T">
  <figcaption>Cách phủ bảng \(4 \times 4\) và phần viền còn lại của bảng \(14 \times 14\) (bỏ 4 ô tô xám) bằng Tetromino T</figcaption>
</figure>

*(Ta có thể thấy trong cách phủ trên 3 ô góc trên cùng bên trái và 1 ô góc dưới cùng bên phải không được phủ bởi hình Tetromino T nào, ta sẽ bỏ 4 ô đó đi).*

**Bài 5.** Cho bảng ô vuông cỡ $$6 \times 6$$. Chứng minh rằng không thể phủ kín bảng ô vuông bởi:

a) 9 hình Tetromino I.

b) 9 hình Tetromino Z.

**Lời giải.**

a) Ta trình bày một số cách tô, thực chất là một cách, nhưng cho bạn đọc thấy đa dạng hình thức.

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/02-mot-so-bai-toan-ve-phu-bang-o-vuong-fig6.svg" alt="Ba cách đánh số và tô màu bảng 6x6 trong Bài 5">
  <figcaption>Ba cách đánh số và tô màu bảng \(6 \times 6\) trong Bài 5</figcaption>
</figure>

*Cách 1.* Ta đánh số các ô vuông của bảng như hình vẽ (Cách 1). Mỗi hình Tetromino I chứa đúng một số 1, một số 2, một số 3, một số 4. Do đó, số lượng mỗi loại số trong bảng phải bằng nhau (bằng 9). Tuy nhiên số lượng số 2 là 10 nên không thể phủ kín bảng bằng các hình Tetromino I.

*Cách 2* (thực chất là cách 1 với chú ý ô đen nằm ở số 4). Tô đen các ô vuông như hình vẽ (Cách 2). Mỗi Tetromino I phủ đúng một ô đen nên muốn phủ kín được bảng phải có đúng 9 ô đen. Tuy nhiên theo cách tô màu trên thì chỉ có đúng 8 ô đen, do đó không thể phủ kín được.

*Cách 3.* Tô đen các ô vuông của bảng như hình vẽ (Cách 3). Mỗi hình Tetromino I phủ đúng hai ô đen, hai ô trắng. Do đó, để phủ kín được thì số lượng ô đen phải bằng số lượng ô trắng. Tuy nhiên, theo cách tô màu này thì có 20 ô đen, 16 ô trắng nên không thể phủ kín được bằng các Tetromino I.

b) Tô như Cách 3 phần a) thì mỗi hình Tetromino Z phủ 3 ô đen, 1 ô trắng hoặc 3 ô trắng, 1 ô đen. Thế thì gọi $$x$$ là số hình phủ 3 ô đen, 1 ô trắng và $$y$$ là số hình phủ 3 ô trắng, 1 ô đen.

Ta có tổng số hình là $$x + y = 9$$. Đếm số ô trắng ta có $$x + 3y = 16$$.

Từ hai đẳng thức trên suy ra $$2y = 7$$ hay $$y = \frac{7}{2}$$, vô lí.

**Bài 6.** Cho bảng ô vuông cỡ $$8 \times 8$$. Phủ kín bảng ô vuông bởi 32 quân domino $$1 \times 2$$ và $$2 \times 1$$. Chứng minh rằng số quân domino $$1 \times 2$$ luôn là số chẵn.

**Lời giải.** Đánh số bảng ô vuông như hình vẽ (bên trái). Ta thấy mỗi quân domino $$1 \times 2$$ phủ đúng hai số 1 và 2, tức là tổng hai số trên quân domino $$1 \times 2$$ là số lẻ. Tổng hai số trên quân domino $$2 \times 1$$ là số chẵn. Tổng các số trong bảng chẵn nên suy ra số quân domino $$1 \times 2$$ phải là số chẵn.

**Bài 7.** Xét bảng ô vuông cỡ $$45 \times 45$$ bị mất ô vuông ở tâm. Tìm các số nguyên dương $$n$$ để có thể cắt phần còn lại của bảng thành các hình chữ nhật cỡ $$1 \times n$$ và $$n \times 1$$.

**Lời giải.** Số ô vuông của bảng là $$45^2 - 1 = 2024$$. Do đó điều kiện cần để phủ kín bảng bằng các hình chữ nhật cỡ $$1 \times n$$ và $$n \times 1$$ là $$n \mid 2024$$, tức là $$n \in \{1, 2, 4, 8, 11, 22, 23, 44\}$$. Tiếp theo ta chứng minh $$n = 4, 8, 44$$ không thỏa mãn.

Thật vậy, tô đen tất cả các hàng $$4k + 1, 4k + 2$$ của bảng. Khi đó mỗi hình $$1 \times n$$ và $$n \times 1$$ với $$n \in \{4, 8, 44\}$$ sẽ phủ một số chẵn các ô đen. Tuy nhiên số ô đen của cả bảng lại là số lẻ (mâu thuẫn). Cuối cùng ta chứng minh có thể phủ kín bảng bằng các hình $$1 \times n$$ và $$n \times 1$$ với $$n \in \{1, 2, 11, 22, 23\}$$. Thật vậy, bảng đã cho có thể chia thành 4 bảng con cỡ $$22 \times 23$$ và $$23 \times 22$$ như hình vẽ sau (bên phải).

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/02-mot-so-bai-toan-ve-phu-bang-o-vuong-fig7.svg" alt="Đánh số bảng 8x8 trong Bài 6 và cách chia bảng 45x45 bỏ ô tâm trong Bài 7">
  <figcaption>Đánh số bảng \(8 \times 8\) (Bài 6) và cách chia bảng \(45 \times 45\) bỏ ô tâm (Bài 7)</figcaption>
</figure>

Với $$n \in \{1, 2, 11, 22, 23\}$$ nên $$n \mid 22$$ hoặc $$n \mid 23$$, do đó có thể phủ kín 4 bảng bằng các hình $$1 \times n$$ và $$n \times 1$$.

### 4. Một số bài tập tự luyện

**Bài 8.** Xét bảng ô vuông cỡ $$12 \times 12$$ bị mất 3 ô vuông ở ba góc. Chứng minh rằng không thể phủ kín bảng ô vuông này bởi các hình Tromino I.

**Bài 9.** Phủ kín bảng ô vuông cỡ $$m \times n$$ bởi các quân Tetromino L và Tetromino Z. Chứng minh rằng số quân Tetromino L là số chẵn.

**Bài 10.** Chứng minh rằng bảng ô vuông cỡ $$10 \times 10$$ không thể phủ kín bởi 25 quân tetromino trong mỗi trường hợp dưới đây:

<figure class="ttt-figure">
  <img src="/public/ttt/278-279/figures/02-mot-so-bai-toan-ve-phu-bang-o-vuong-fig8.svg" alt="Bốn quân tetromino I, T, L, Z trong Bài 10">
  <figcaption>Bốn loại quân tetromino trong Bài 10</figcaption>
</figure>

**Bài 11.** Cho bảng ô vuông cỡ $$a \times b$$ được phủ kín bởi các hình $$1 \times n$$. Chứng minh rằng $$n \mid a$$ hoặc $$n \mid b$$.

**Bài 12.** Cho bảng ô vuông cỡ $$2026 \times 2026$$. Chứng minh rằng bảng ô vuông được phủ kín bởi $$m$$ hình giống nhau gồm $$n$$ ô vuông đơn vị thì bảng ô vuông đó cũng có thể được phủ kín bởi $$n$$ hình giống nhau gồm $$m$$ ô vuông đơn vị.

**Bài 13.** Có vô hạn hai loại hình vuông cỡ $$a \times a$$ và $$b \times b$$ với $$a, b \in \mathbb{N}^*$$, $$a \ne b$$. Bạn An sử dụng cả hai loại hình vuông này để phủ kín một hình vuông cỡ $$n \times n$$. Chứng minh rằng bạn An có thể phủ kín hình vuông này chỉ bằng đúng một loại.
