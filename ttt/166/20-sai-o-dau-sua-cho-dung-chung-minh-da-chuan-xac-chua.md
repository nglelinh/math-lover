---
layout: ttt_article
title: "Chứng minh đã chuẩn xác chưa? (và Kết quả \"Lời giải có đẹp không?\")"
slug: "20-sai-o-dau-sua-cho-dung-chung-minh-da-chuan-xac-chua"
section: "Sai ở đâu? Sửa cho đúng"
author: "Phan Trần Hướng, Anh Kính Lúp"
issue: 166
order: 200
pages: "20"
magazine_pages: "20"
month: 12
year: 2016
lang: vi
permalink: /ttt/166/20-sai-o-dau-sua-cho-dung-chung-minh-da-chuan-xac-chua/
---

### Kì này: Chứng minh đã chuẩn xác chưa?

Trong một cuốn sách có lời giải một bài toán Số học như sau:

**Đề bài.** Chứng minh rằng nếu $$T = 2 + 2\sqrt{12n^2 + 1}$$ là số tự nhiên thì $$T$$ là số chính phương.

**Lời giải.** Nếu $$T$$ là số tự nhiên thì $$12n^2 + 1$$ là số chính phương lẻ.

Giả sử $$12n^2 + 1 = (2k - 1)^2$$ thì $$3n^2 = k(k - 1) \vdots 3$$.

Suy ra $$k \vdots 3$$ hoặc $$k - 1 \vdots 3$$.

i) Nếu $$k \vdots 3$$, từ $$3n^2 = k(k - 1)$$ suy ra $$n^2 = \dfrac{k}{3}(k - 1)$$.

Vì $$\left(\dfrac{k}{3}; k - 1\right) = 1$$ nên $$\dfrac{k}{3} = c^2$$ và $$k - 1 = d^2$$ ($$c, d \in \mathbb{N}$$).

Từ đó $$3c^2 = d^2 + 1$$, suy ra $$d^2 = 3c^2 - 1 \equiv 2 \pmod{3}$$ (vô lí).

ii) Nếu $$k - 1 \vdots 3$$, từ $$3n^2 = k(k - 1)$$, suy ra $$n^2 = k\dfrac{k - 1}{3}$$.

Vì $$\left(k, \dfrac{k - 1}{3}\right) = 1$$ nên $$k = m^2$$, $$\dfrac{k - 1}{3} = p^2$$ ($$m, p \in \mathbb{N}$$).

Khi đó $$T = 2 + 2(2k - 1) = 4k = 4m^2 = (2m)^2$$ là số chính phương.

Theo bạn chứng minh trên đã đúng chưa? Vì sao?

*PHAN TRẦN HƯỚNG (HS lớp 11 toán, THPT Quốc học Huế, Thừa Thiên – Huế)*

### Kết quả: Lời giải có đẹp không? *(TTT2 số 163)*

Lời giải chưa đẹp ở hai chỗ:

- Biến đổi đến phân thức có mẫu là $$3BC - 5AB$$, nhưng phân thức chỉ có nghĩa khi mẫu khác $$0$$.
- Từ bất đẳng thức $$\dfrac{3AC - 5AH}{3BC - 5AB} < 1$$ suy ra $$3AC - 5AH < 3BC - 5AB$$, nhưng điều đó chỉ xảy ra khi $$3BC - 5AB > 0$$.

*Một lời giải đúng:*

Từ $$5AB \cdot AC = 5AH \cdot BC$$ có $$3BC \cdot AC - 5AB \cdot AC = 3BC \cdot AC - 5AH \cdot BC$$, hay là

$$
(3BC - 5AB)AC = (3AC - 5AH)BC. \quad (*)
$$

Xét 3 trường hợp sau:

- **TH1.** Nếu $$3BC - 5AB = 0$$ hay là $$3BC = 5AB$$ thì $$3AC = 5AH$$.
  Suy ra $$5AB + 3AC = 5AH + 3BC$$.
- **TH2.** Nếu $$3BC - 5AB > 0$$, mà $$BC > AC$$ thì từ $$(*)$$ có $$(3BC - 5AB)BC > (3BC - 5AB)AC = (3AC - 5AH)BC$$.
  Suy ra $$3BC - 5AB > 3AC - 5AH$$.
  Do đó $$5AB + 3AC < 5AH + 3BC$$.
- **TH3.** Nếu $$3BC - 5AB < 0$$, mà $$BC > AC$$ thì từ $$(*)$$ ta có $$5AH - 3AC > 0$$ và $$(5AB - 3BC)AC = (5AH - 3AC)BC > (5AH - 3AC)AC$$.
  Từ đó $$5AB - 3BC > 5AH - 3AC$$.
  Suy ra $$5AB + 3AC > 5AH + 3BC$$.

**Kết luận**

- Nếu $$3BC = 5AB$$ thì $$5AB + 3AC = 5AH + 3BC$$.
- Nếu $$3BC > 5AB$$ thì $$5AB + 3AC < 5AH + 3BC$$.
- Nếu $$3BC < 5AB$$ thì $$5AB + 3AC > 5AH + 3BC$$.

**Nhận xét.** Các bạn có thể lập luận bằng cách xét dãy các tỉ số bằng nhau nhưng vẫn phải xét 3 trường hợp như trên. Các bạn sau đã chỉ ra đúng những chỗ sai trong bài giải của học sinh ở đề ra và giải lại đúng, được nhận phần thưởng là: *Phan Quang Huy, Nguyễn Trung Thế*, 9A1, THCS Chất Lượng Cao Mai Sơn, thị trấn Hát Lót, Mai Sơn, **Sơn La**; *Nguyễn Đức Phú*, 9A1, THCS Nghi Hương, TX. Cửa Lò, **Nghệ An**.

*ANH KÍNH LÚP*
