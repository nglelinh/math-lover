---
layout: ttt_article
title: "Lời giải đã đúng chưa?"
slug: loi-giai-da-dung-chua
section: "Sai ở đâu? Sửa cho đúng"
author: "Trần Anh Tuấn (Trường THCS Phú Phúc, Lý Nhân, Hà Nam)"
issue: "208"
month: 5
year: 2020
order: 70
pages: "7"
magazine_pages: "7"
lang: vi
permalink: /ttt/208/loi-giai-da-dung-chua/
---

## Kì này: Lời giải đã đúng chưa?

**Bài toán.** Cho phương trình bậc hai $$x^2 - (2m - 1)x + m^2 - 2m = 0$$ ($$m$$ là tham số). Gọi $$x_1, x_2$$ là hai nghiệm của phương trình. Hãy xác định $$m$$ để biểu thức

$$
A = x_1^2 + x_2^2 - x_1 x_2
$$

đạt giá trị nhỏ nhất.

*Một bạn đã có lời giải như sau:*

Theo định lí Vi-ét ta có:

$$
\begin{cases} x_1 + x_2 = 2m - 1 \\ x_1 x_2 = m^2 - 2m. \end{cases}
$$

Do đó:

$$
A = x_1^2 + x_2^2 - x_1 x_2 = (x_1 + x_2)^2 - 3x_1 x_2
$$

$$
= (2m - 1)^2 - 3(m^2 - 2m) = m^2 + 2m + 1 = (m + 1)^2 \ge 0.
$$

Vậy $$A$$ đạt giá trị nhỏ nhất bằng $$0$$ khi và chỉ khi $$m = -1$$.

*Bạn có ý kiến gì về lời giải trên?*

*Trần Anh Tuấn (Trường THCS Phú Phúc, Lý Nhân, Hà Nam)*

## Kết quả (TTT2 số 206): Lời giải đã hoàn hảo chưa?

Lời giải mới xét trường hợp hai cạnh của hình chữ nhật nằm trên hai cạnh góc vuông. Còn phải xét trường hợp hình chữ nhật có hai đỉnh nằm trên cạnh huyền, hai đỉnh còn lại nằm trên hai cạnh góc vuông.

<figure class="ttt-figure">
  <img src="/public/ttt/208/figures/loi-giai-da-dung-chua-fig1.svg" alt="Tam giác vuông ABC với đường cao AH vuông góc BC và hình chữ nhật MNPQ có M, N trên cạnh huyền BC">
  <figcaption>Trường hợp hình chữ nhật \(MNPQ\) có hai đỉnh \(M, N\) nằm trên cạnh huyền \(BC\).</figcaption>
</figure>

Hạ $$AH$$ vuông góc với $$BC$$. Đặt $$PQ = x$$, $$PN = y$$. Cần xác định vị trí của $$P, Q$$ để $$x \cdot y$$ lớn nhất.

Ta có:

$$
\frac{x}{BC} = \frac{AP}{AC} = \frac{HN}{HC}, \qquad \frac{y}{AH} = \frac{NC}{HC}.
$$

Suy ra:

$$
\frac{x}{BC} + \frac{y}{AH} = \frac{HN}{HC} + \frac{NC}{HC} = 1.
$$

Do đó $$\frac{x}{BC} \cdot \frac{y}{AH}$$ lớn nhất khi:

$$
\frac{x}{BC} = \frac{y}{AH} \Leftrightarrow \frac{HN}{HC} = \frac{NC}{HC} \Leftrightarrow HN = NC.
$$

Khi đó $$P$$ là trung điểm của $$AC$$, $$Q$$ là trung điểm của $$AB$$. Vậy hình chữ nhật $$MNPQ$$ có diện tích lớn nhất khi $$P, Q$$ lần lượt là trung điểm các cạnh $$AC, AB$$.

Lưu ý rằng trong cả hai trường hợp, giá trị lớn nhất của hình chữ nhật được cắt ra đều bằng $$\frac{1}{2} S_{ABC}$$.

**Nhận xét.** Chỉ có hai bạn sau phát hiện ra lời giải chưa đủ trường hợp và bổ sung thêm cho đúng: *Nguyễn Kim Mạnh*, 7D, THCS Lý Nhật Quang, Đô Lương, **Nghệ An**; *Trần Trung Phúc*, 8A4, THCS Ngô Gia Tự, Hồng Bàng, **Hải Phòng**.

*Vi Mạnh Tường*
