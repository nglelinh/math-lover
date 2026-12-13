---
layout: ttt_article
title: "Một phương pháp tính diện tích hình phẳng"
issue: "176-177"
section: "Dành cho học sinh lớp 6 & 7"
author: "Nguyễn Văn Nho (GV. THPT Nguyễn Duy Trinh, Nghi Lộc, Nghệ An)"
pages: "3-4"
order: 30
---

*Bài toán tính diện tích hình phẳng thường xuất hiện trong các kì thi học sinh giỏi ở lớp 6 hoặc lớp 7. Học sinh thường gặp lúng túng khi giải các bài toán này. Bài viết sau giới thiệu cho các em phương pháp so sánh để tính diện tích hình phẳng.*

## A. Phương pháp

- Để tính diện tích hình phẳng $$(H)$$ bằng phương pháp so sánh ta thực hiện như sau: Xét thêm một hình phẳng liên quan $$(H')$$ *(dễ tính diện tích)*, sau đó tính tỉ số diện tích của hình $$(H)$$ và hình $$(H')$$. Từ đó ta suy ra được diện tích của hình $$(H)$$.
- Một số tính chất thường sử dụng để tính tỉ số diện tích của hai hình:
  - Hai tam giác cùng đường cao hoặc đường cao bằng nhau thì tỉ số diện tích bằng tỉ số độ dài hai cạnh đáy *(tương ứng)*;
  - Hai tam giác cùng cạnh đáy hoặc cạnh đáy bằng nhau thì tỉ số diện tích bằng tỉ số hai đường cao *(tương ứng)*;
  - Đường trung tuyến của tam giác chia tam giác thành hai phần có diện tích bằng nhau *(chứng minh dành cho bạn đọc)*.

## B. Một số ví dụ

**Ví dụ 1.** Cho hình chữ nhật $$ABCD$$, có cạnh $$AB = 2\text{ cm}$$, $$AD = 3\text{ cm}$$, $$M$$ thuộc cạnh $$BC$$ sao cho $$BM = 2\text{ cm}$$, gọi $$N$$ là trung điểm của cạnh $$DC$$, $$P$$ là trung điểm của cạnh $$AN$$. Tính diện tích tam giác $$MNP$$.

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/mot-phuong-phap-tinh-dien-tich-hinh-phang-fig1.svg" alt="Hình chữ nhật ABCD kích thước 2 cm x 3 cm với tam giác MNP">
  <figcaption>Hình vẽ Ví dụ 1</figcaption>
</figure>

*Lời giải.* Diện tích hình chữ nhật $$ABCD$$ là:

$$S_{ABCD} = AB \times AD = 2 \times 3 = 6\text{ (cm}^2\text{)}.$$

Diện tích của các tam giác $$ABM, ADN, CMN$$ lần lượt là:

$$S_{ABM} = \frac{AB \times BM}{2} = \frac{2 \times 2}{2} = 2\text{ (cm}^2\text{)},$$

$$S_{ADN} = \frac{AD \times DN}{2} = \frac{3 \times 1}{2} = 1,5\text{ (cm}^2\text{)},$$

$$S_{CMN} = \frac{CM \times CN}{2} = \frac{1 \times 1}{2} = 0,5\text{ (cm}^2\text{)}.$$

Từ đó diện tích tam giác $$AMN$$ là

$$S_{AMN} = S_{ABCD} - S_{ABM} - S_{ADN} - S_{CMN} = 6 - 2 - 1,5 - 0,5 = 2\text{ (cm}^2\text{)}.$$

Vì $$MP$$ là đường trung tuyến của tam giác $$MNA$$ nên diện tích tam giác $$MNP$$ bằng một nửa diện tích tam giác $$AMN$$.

Do đó $$S_{MNP} = \frac{S_{AMN}}{2} = \frac{2}{2} = 1\text{ (cm}^2\text{)}$$.

**Ví dụ 2.** Cho tam giác $$ABC$$ và hai điểm $$M, N$$ thuộc cạnh $$BC$$ sao cho $$BM = MN = NC$$. Tính diện tích tam giác $$ABC$$ biết diện tích tam giác $$AMN$$ là $$4\text{ cm}^2$$.

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/mot-phuong-phap-tinh-dien-tich-hinh-phang-fig2.svg" alt="Tam giác ABC với hai điểm M, N chia ba cạnh BC">
  <figcaption>Hình vẽ Ví dụ 2</figcaption>
</figure>

*Lời giải.* Vì $$AM$$ và $$AN$$ lần lượt là trung tuyến của các tam giác $$ABN$$ và $$AMC$$ nên ta có: $$S_{ABM} = S_{AMN}$$; $$S_{AMN} = S_{ANC}$$.

Do đó diện tích tam giác $$ABC$$ là

$$S_{ABC} = 3 S_{AMN} = 3 \times 4 = 12\text{ (cm}^2\text{)}.$$

**Ví dụ 3.** Cho hình vẽ sau, hãy tính diện tích của hình được tô đậm, biết hình vuông $$ABCD$$ có cạnh là $$4\text{ cm}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/mot-phuong-phap-tinh-dien-tich-hinh-phang-fig3.svg" alt="Hình vuông ABCD cạnh 4 cm với đường tròn nội tiếp và phần góc trên phải tô đậm">
  <figcaption>Hình vẽ Ví dụ 3</figcaption>
</figure>

*Lời giải.* Diện tích hình vuông $$ABCD$$ là $$S_{ABCD} = 4 \times 4 = 16\text{ (cm}^2\text{)}$$.

Hình tròn có đường kính bằng $$4\text{ cm}$$ nên bán kính của hình tròn đó là $$2\text{ cm}$$.

Do vậy diện tích hình tròn là $$3,14 \times 2 \times 2 = 12,56\text{ (cm}^2\text{)}$$.

Ta thấy diện tích phần tô đậm bằng $$\frac{1}{4}$$ phần diện tích phần hình vuông bên ngoài hình tròn.

Vậy diện tích phần tô đậm cần tìm là $$(16 - 12,56) : 4 = 0,86\text{ (cm}^2\text{)}$$.

**Ví dụ 4.** Cho hình vẽ, trong đó $$M, N$$ lần lượt là trung điểm của các cạnh $$AD$$ và $$BC$$. Tính diện tích hình tô đậm biết diện tích tứ giác $$ABCD$$ là $$10\text{ cm}^2$$.

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/mot-phuong-phap-tinh-dien-tich-hinh-phang-fig4.svg" alt="Tứ giác ABCD với trung điểm M của AD, N của BC và tứ giác AMCN tô đậm">
  <figcaption>Hình vẽ Ví dụ 4</figcaption>
</figure>

*Lời giải.* Nối $$A$$ với $$C$$, khi đó $$AN, CM$$ lần lượt là trung tuyến của các tam giác $$ABC$$ và $$ACD$$ nên ta có $$S_{ABC} = 2 \times S_{ANC}$$; $$S_{ACD} = 2 \times S_{ACM}$$.

Từ đó

$$S_{ABCD} = S_{ABC} + S_{ACD} = 2 \times S_{ANC} + 2 \times S_{ACM} = 2 \times (S_{ANC} + S_{ACM}) = 2 \times S_{AMCN}.$$

Vậy diện tích hình tô đậm là

$$S_{AMCN} = \frac{S_{ABCD}}{2} = \frac{10}{2} = 5\text{ (cm}^2\text{)}.$$

**Nhận xét.** Qua 4 ví dụ trên chúng ta rút ra kinh nghiệm trong việc học toán, đó là: *Tìm ra phương pháp giải các bài toán, từ đó rút ra phương pháp chung để giải được nhiều bài toán cùng loại.*

## Bài tập

**Bài 1.** Cho tam giác $$ABC$$ *(như hình vẽ)*. Gọi $$M, N, P$$ lần lượt là trung điểm của các cạnh $$BC, AB$$ và $$AC$$. Tính tỉ số diện tích của tam giác $$MNP$$ và tam giác $$ABC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/mot-phuong-phap-tinh-dien-tich-hinh-phang-fig5.svg" alt="Tam giác ABC với tam giác trung bình MNP">
  <figcaption>Hình vẽ Bài 1</figcaption>
</figure>

**Bài 2.** Cho hai hình vuông $$ABCD$$ và $$CEFR$$ có cạnh lần lượt là $$4\text{ cm}$$ và $$2\text{ cm}$$ tựa vào nhau *(như hình vẽ)*. Hãy tính tổng diện tích của hai hình được tô đậm.

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/mot-phuong-phap-tinh-dien-tich-hinh-phang-fig6.svg" alt="Hai hình vuông ABCD cạnh 4 cm và CEFR cạnh 2 cm tựa vào nhau">
  <figcaption>Hình vẽ Bài 2</figcaption>
</figure>

**Bài 3.** Cho tam giác $$ABC$$ đều có cạnh bằng $$3\text{ cm}$$ *(như hình vẽ)*. Gọi $$M$$ và $$N$$ lần lượt là trung điểm của các cạnh $$AC$$ và $$AB$$. Hãy tính diện tích hình được tô đậm.

<figure class="ttt-figure">
  <img src="/public/ttt/176-177/figures/mot-phuong-phap-tinh-dien-tich-hinh-phang-fig7.svg" alt="Tam giác đều ABC với hai trung tuyến BM, CN cắt nhau tại I và phần AMIN tô đậm">
  <figcaption>Hình vẽ Bài 3</figcaption>
</figure>
