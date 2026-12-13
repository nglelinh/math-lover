---
layout: ttt_article
title: "Điểm bất động"
slug: diem-bat-dong
section: "Toán quanh ta"
author: "Moris Vũ"
issue: "168-169"
month: 2
year: 2017
magazine_pages: "18–19"
lang: vi
permalink: /ttt/168-169/diem-bat-dong/
---

## 1. Đặt vấn đề

Trong cơn bão thì mắt bão lại lặng im, không hề có gió. Nó nằm giữa vòng xoắn khí.

Người ta từng lái máy bay đi vào trung tâm mắt bão để từ đó có thể nghiên cứu kĩ hơn về các cơn bão.

Vậy tại nơi gió thành bão, gào thét và tàn phá thiên nhiên dữ dội vẫn có điểm bất động của gió.

## 2. Hiện tượng thứ hai

*Sóng âm thanh:* Một học sinh muốn gõ chuông dọa thầy giáo nhưng chính mình lại bị ù tai.

*Một hiện tượng tương tự:* Đổ nước đầy bát, lấy đũa gõ vào thành bát nước. Sóng nước lan truyền vào trong lòng bát. Phần sóng ở tâm bát sẽ mất do chúng tác động vào nhau.

Vấn đề sẽ thực sự là một bài toán khi xét ví dụ: Lấy hai tấm ảnh của cùng một người ở $$2$$ cỡ phóng khác nhau. Thả tấm ảnh nhỏ lên tấm ảnh lớn sao cho ảnh nhỏ nằm gọn trong ảnh lớn. Nhất định hai tấm ảnh có một điểm chung (tức là cùng một điểm trên hai ảnh và lại trùng nhau).

Gọi khung của ảnh lớn là $$A'B'C'D'$$ và khung của ảnh nhỏ là $$ABCD$$ (đều ngược chiều kim đồng hồ). Do hai khung ảnh là các hình chữ nhật đồng dạng nên có

$$\frac{AB}{A'B'} = \frac{BC}{B'C'} = \frac{CD}{C'D'} = \frac{DA}{D'A'} = k \quad \text{với } 0 < k < 1.$$

Xét hai trường hợp khi thả ảnh nhỏ lên phần trong của ảnh lớn.

- **TH1.** Giả sử $$AB \parallel A'B'$$ và hai đường thẳng $$AA', BB'$$ cắt nhau ở điểm $$E$$ (do $$AB < A'B'$$) mà điểm $$A$$ nằm trong đoạn thẳng $$A'E$$.

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/diem-bat-dong-fig1.svg" alt="Hai hình chữ nhật đồng dạng vị tự tâm E">
  <figcaption>Trường hợp 1: \(AB \parallel A'B'\) và tâm vị tự \(E\).</figcaption>
</figure>

Dễ thấy $$\triangle EAB \sim \triangle EA'B'$$. Dựng $$\triangle EBC \sim \triangle EB'C'$$ và dựng $$\triangle EAD \sim \triangle EA'D'$$ theo tỉ số đồng dạng $$k = \frac{AB}{A'B'}$$ thì được hình chữ nhật $$ABCD$$ là khung ảnh nhỏ (theo định lí Thales). Lúc đó điểm $$E$$ là điểm chung của hai ảnh.

Xét tương tự khi điểm $$E$$ nằm trong đoạn $$AA'$$.

- **TH2.** Giả sử hai đường thẳng $$AB$$ và $$A'B'$$ cắt nhau tại điểm $$P$$ nằm trên đoạn thẳng $$A'B'$$ mà điểm $$B$$ nằm giữa $$A$$ và $$P$$. Hai đường tròn đi qua $$A, P, A'$$ và qua $$B, P, B'$$ cắt nhau lần nữa tại điểm $$E$$ (Nếu $$P$$ trùng $$A'$$ hoặc $$P$$ trùng $$B'$$ thì đường tròn này tiếp xúc với $$A'B'$$ tại điểm $$P$$).

Ta có $$\widehat{EAB} = \widehat{EA'B'}$$ (góc nội tiếp cùng chắn một cung); $$\widehat{EBA} = \widehat{EB'A'}$$ (cùng bù với $$\widehat{EBP}$$).

Suy ra $$\triangle EAB \sim \triangle EA'B'$$.

Tiếp tục dựng $$\triangle EBC$$ và $$\triangle EAD$$ như ở TH 1, ta được $$ABCD$$ là khung ảnh nhỏ và điểm $$E$$ là điểm chung của hai ảnh. Xét tương tự khi điểm $$P$$ nằm ngoài đoạn $$A'B'$$, hoặc khi điểm $$A$$ nằm giữa $$B$$ và $$P$$.

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/diem-bat-dong-fig2.svg" alt="Trường hợp 2 xác định điểm bất động E bằng giao hai đường tròn">
  <figcaption>Trường hợp 2: Xác định điểm chung \(E\) bằng hai đường tròn \((A, P, A')\) và \((B, P, B')\).</figcaption>
</figure>

## 3. Giải thích khái niệm

Đầu thế kỉ XX việc nghiên cứu điểm bất động đã bắt đầu.

Năm 1912 nhà toán học Luitzen Egbertus Jan Brouwer (27.2.1881–2.12.1966) người Hà Lan đã chứng minh: Mọi ánh xạ liên tục từ một vật thể cầu trong không gian $$n$$ chiều vào chính nó thì có ít nhất một điểm bất động.

Hai khái niệm cần giải thích:

- *Ánh xạ liên tục:* Nói một cách dễ hiểu là hai điểm rất gần nhau thì khoảng cách của hai điểm ảnh qua ánh xạ cũng vẫn rất nhỏ.
- *Không gian $$n$$ chiều:* Đường thẳng là không gian một chiều, mặt phẳng là không gian hai chiều, không gian thông thường là không gian ba chiều.

*Tính thực tiễn của định lí Brouwer:* Lấy một cái lọ có đáy bằng phẳng và một mảnh giấy vừa khít đáy lọ. Lấy mảnh giấy ra, vò mảnh giấy thành một cục rồi vứt vào lọ. Theo định lí Brouwer thì dù cục giấy được vò như thế nào, không cần biết cục giấy rơi vào chỗ nào của đáy lọ, ta vẫn có thể khẳng định là vẫn có một điểm trên mảnh giấy mà điểm đó chiếu xuống đáy lọ thì trùng với điểm tương ứng với nó trên đáy lọ lúc trước. Tuy nhiên có thể ta không chỉ ra được điểm đó là điểm nào.

*Định nghĩa điểm bất động:* Là điểm tương ứng với chính nó (biến thành chính nó) trong một phép biến đổi (ánh xạ).

- *Ví dụ phép đối xứng trục:* Các điểm trên trục đối xứng là điểm bất động. Sau đó mở rộng khái niệm ra ta được đường thẳng bất động, mặt phẳng bất động.
- *Nguyên lí điểm bất động của Banach:* Mọi ánh xạ co trong không gian mêtric đủ đều có một điểm bất động duy nhất.
- *Nguyên lí điểm bất động của Brouwer:* Mọi ánh xạ liên tục từ một tập lồi, compắc $$C$$ trong không gian $$\mathbb{R}^n$$ vào chính $$C$$ đều có điểm bất động.

Điểm bất động có nhiều ứng dụng trong lí thuyết phương trình vi phân, tích phân, lí thuyết cực trị.

## 4. Lí thuyết chậu hoa và mầm cây

*Các thầy cô giáo dạy toán có thể giải thích các hình vẽ sau với các em học sinh.*

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/diem-bat-dong-fig3.svg" alt="Bốn mặt phẳng lưới tam giác chồng nhau C_-1, C_0, C_1, C_2">
  <figcaption>Các lưới chia mịn dần \(C_{-1}, C_0, C_1, C_2\).</figcaption>
</figure>

*(Xem tiếp trang 40)*

*(Tiếp theo trang 19 — Điểm bất động)*

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/cont-diem-bat-dong-p40-fig1.svg" alt="Lưới tam giác phân hoạch C_{-1} và C_0" />
  <figcaption>Lưới tam giác phân hoạch \(C_{-1}\) và \(C_0\) trên mặt phẳng tọa độ \(Oxy\).</figcaption>
</figure>

<figure class="ttt-figure">
  <img src="/public/ttt/168-169/figures/cont-diem-bat-dong-p40-fig2.svg" alt="Ánh xạ phức omega = f(z) và đánh nhãn Sperner" />
  <figcaption>Ánh xạ \(\omega = f(z)\) từ lưới đánh nhãn \(z = x + yi\) sang mặt phẳng \(\omega = u + vi\) với ba miền I, II, III.</figcaption>
</figure>
