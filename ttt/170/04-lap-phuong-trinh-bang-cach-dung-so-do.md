---
layout: ttt_article
title: "Lập phương trình bằng cách dùng sơ đồ"
issue: "170"
section: "Học ra sao? Giải toán thế nào?"
author: "Trần Tươi (GV. THCS Huỳnh Thúc Kháng, Krông Pắc, Đắk Lắk)"
pages: "4"
order: 40
---

*Giải bài toán bằng cách lập phương trình là một trong những trọng tâm của Đại số 8, đòi hỏi học sinh có khả năng phân tích và trừu tượng hóa các sự kiện đã cho trong bài toán thành các biểu thức, phương trình. Để làm điều này có thể lập phương trình để diễn giải bài toán bằng cách dùng **sơ đồ**. Bài viết này tập trung chủ yếu vào việc diễn giải bài toán thành sơ đồ để dẫn đến lập được phương trình nên phần lời giải chỉ mang tính chất gợi ý.*

## A. Cách lập phương trình

- Dùng từ ngữ (chưa đặt ẩn) để biểu thị mối liên hệ giữa các đại lượng.
- Chọn ẩn số và đặt điều kiện thích hợp cho ẩn. Nếu ẩn $$x$$ biểu thị con người, con vật, đồ vật,... thì điều kiện $$x$$ là số nguyên dương. Tuy nhiên, tùy từng bài toán, ta sẽ chọn điều kiện phù hợp cho ẩn.
- Bước lập phương trình là phần quan trọng và khó khăn nhất. Chúng ta có thể căn cứ vào các từ khóa trong bài, ví dụ: hơn, kém, tăng, giảm, gấp, trước, sau, tổng, hiệu, tất cả, không đổi,... để chuyển chúng thành các kí hiệu toán học.

## B. Các ví dụ

**Ví dụ 1.** Một người đi xe đạp từ $$A$$ đến $$B$$ với vận tốc trung bình $$15\text{ km/h}$$. Lúc về, người đó đi với vận tốc trung bình $$12\text{ km/h}$$ nên thời gian về nhiều hơn thời gian đi là $$45$$ phút. Tính quãng đường $$AB$$.

*Phân tích bài toán như sau:*

<figure class="ttt-figure">
  <img src="/public/ttt/170/figures/04-lap-phuong-trinh-bang-cach-dung-so-do-fig1.svg" alt="Sơ đồ phân tích Ví dụ 1" />
  <figcaption>Sơ đồ phân tích Ví dụ 1</figcaption>
</figure>

*Dựa vào sơ đồ trên, ta giải bài toán như sau:*

**Lời giải.** Gọi quãng đường $$AB$$ là $$x$$ (km), ($$x > 0$$).

Thời gian lúc đi, lúc về của người đó lần lượt là $$\frac{x}{12}$$ (h); $$\frac{x}{15}$$ (h).

Vì thời gian về nhiều hơn thời gian đi $$\frac{3}{4}$$ (h) nên ta có phương trình

$$\frac{x}{12} - \frac{x}{15} = \frac{3}{4} \Rightarrow x = 45 \text{ (thỏa mãn)}.$$

Vậy quãng đường $$AB$$ dài $$45\text{ km}$$.

**Ví dụ 2.** Hai đội dân công cùng sửa một con mương hết $$24$$ ngày. Mỗi ngày phần việc đội I làm được bằng $$\frac{3}{2}$$ phần việc của đội II. Hỏi nếu làm riêng thì mỗi đội sẽ sửa xong con mương trong bao lâu?

*Phân tích bài toán như sau:*

<figure class="ttt-figure">
  <img src="/public/ttt/170/figures/04-lap-phuong-trinh-bang-cach-dung-so-do-fig2.svg" alt="Sơ đồ phân tích Ví dụ 2" />
  <figcaption>Sơ đồ phân tích Ví dụ 2</figcaption>
</figure>

**Lời giải.** Gọi số ngày đội II làm riêng để làm xong công việc là $$x$$ ($$x > 0$$).

Phần việc đội II và đội I làm riêng trong 1 ngày là $$\frac{1}{x}$$ (công việc) và $$\frac{3}{2x}$$ (công việc).

Theo bài ra ta có

$$\frac{1}{x} + \frac{3}{2x} = \frac{1}{24} \Rightarrow x = 60.$$

Vậy số ngày đội II và đội I sửa xong con mương là $$60$$ ngày và $$40$$ ngày.

**Ví dụ 3.** Một ca nô xuôi dòng từ $$A$$ đến $$B$$ mất $$4$$ giờ và ngược dòng từ $$B$$ về $$A$$ mất $$5$$ giờ. Tính khoảng cách $$AB$$, biết vận tốc dòng nước $$2\text{ km/h}$$.

*Phân tích bài toán như sau:*

<figure class="ttt-figure">
  <img src="/public/ttt/170/figures/04-lap-phuong-trinh-bang-cach-dung-so-do-fig3.svg" alt="Sơ đồ phân tích Ví dụ 3" />
  <figcaption>Sơ đồ phân tích Ví dụ 3</figcaption>
</figure>

**Lời giải.** Gọi khoảng cách $$AB$$ là $$x$$ (km), ($$x > 0$$). Theo bài ra ta có phương trình

$$\frac{x}{4} - \frac{x}{5} = 4 \Rightarrow x = 80.$$

Vậy khoảng cách $$AB$$ là $$80\text{ km}$$.
