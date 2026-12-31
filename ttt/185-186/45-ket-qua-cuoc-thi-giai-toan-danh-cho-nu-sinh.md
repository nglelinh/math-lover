---
layout: ttt_article
title: "Kết quả Cuộc thi giải toán dành cho nữ sinh (TTT2 số 183)"
issue: "185-186"
section: "Cuộc thi giải toán dành cho nữ sinh"
author: "Nguyễn Hiệp"
pages: "45–46"
order: 450
---

**Bài 31NS.** Đặt $$n^2 - 2016n + 1016067 = m^2$$ ($$n \in \mathbb{N}$$)

$$\Rightarrow (n - 1008)^2 - m^2 = -3 \Rightarrow (n - 1008 + m)(n - 1008 - m) = -3.$$

Vì $$m \in \mathbb{N}$$ nên $$n - 1008 + m \ge n - 1008 - m$$

$$\Rightarrow \begin{cases} n - 1008 + m = 1 \\ n - 1008 - m = -3 \end{cases} \Rightarrow n = 1007$$

hoặc

$$\begin{cases} n - 1008 + m = 3 \\ n - 1008 - m = -1 \end{cases} \Rightarrow n = 1009.$$

Thử lại đúng. Vậy $$n = 1007$$ hoặc $$n = 1009$$.

**Nhận xét.** Các bạn có lời giải đúng: *Hà Như Nguyệt*, 7E, *Nguyễn Thị Diệu Linh*, 8I, *Vũ Huyền Trang*, 8H, THCS Văn Lang, TP. Việt Trì, **Phú Thọ**; *Phạm Khánh Huyền*, 8B, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Bùi Hà Linh*, 7D, THCS Đặng Thai Mai, TP. Vinh; *Trần Thiên Ngân*, 7A, THCS Cao Xuân Huy, Diễn Châu, **Nghệ An**; *Nguyễn Thu Hiền*, 8A3, THCS Thị trấn Kỳ Sơn, Kỳ Sơn, **Hòa Bình**.

**Bài 32NS.** ĐKXĐ: $$x \ge \frac{1}{4\sqrt{3}}$$.

Phương trình đã cho tương đương với

$$1 + x^4 = 4\sqrt{3} \cdot \sqrt[4]{4\sqrt{3}x - 1}.$$

Đặt $$y = \sqrt[4]{4\sqrt{3}x - 1}$$ ($$y \ge 0$$) ta được

$$\begin{cases} x^4 = 4\sqrt{3}y - 1 \\ y^4 = 4\sqrt{3}x - 1 \end{cases} \quad (1), \quad \text{với } x;\; y \ge \frac{1}{4\sqrt{3}}.$$

Với $$x > y \ge \frac{1}{4\sqrt{3}}$$ thì $$x^4 > y^4$$, nên từ hệ (1) suy ra $$y > x$$ (mâu thuẫn với $$x > y$$).

Tương tự với $$y > x \ge \frac{1}{4\sqrt{3}}$$ cũng dẫn đến mâu thuẫn. Suy ra $$x = y \ge \frac{1}{4\sqrt{3}}$$.

Do đó từ hệ (1) suy ra

$$x^4 = 4\sqrt{3}x - 1 \Leftrightarrow x^4 + 4x^2 + 4 = 4x^2 + 4\sqrt{3}x + 3$$

$$\Leftrightarrow (x^2 + 2)^2 = (2x + \sqrt{3})^2 \Leftrightarrow x^2 + 2 = 2x + \sqrt{3} \quad \left(\text{vì } x \ge \frac{1}{4\sqrt{3}}\right)$$

$$\Leftrightarrow x = 1 \pm \sqrt{\sqrt{3} - 1} \quad \text{(thỏa mãn điều kiện)}.$$

Vậy tập nghiệm của phương trình đã cho là $$S = \{1 \pm \sqrt{\sqrt{3} - 1}\}$$.

**Nhận xét.** Không có bạn nào có lời giải đúng.

**Bài 33 NS.** Vì có 21 điểm được tô bởi 4 màu nên theo nguyên lí Dirichlet có ít nhất 6 điểm cùng màu. Giả sử các điểm đó là $$A, B, C, D, E, F$$.

Xét 5 đoạn thẳng $$AB, AC, AD, AE, AF$$ được tô bởi 2 màu nên theo nguyên lí Dirichlet có ít nhất 3 đoạn thẳng cùng màu, giả sử $$AB, AC, AD$$ cùng màu tím.

Để giải tiếp ta cần 2 Nhận xét dưới đây để tìm tam giác có ba cạnh cùng màu.

- **Nhận xét 1.** Nếu hai đoạn thẳng $$MN$$ và $$NP$$ cùng màu thì chỉ cần xét đoạn thẳng $$MP$$ với màu khác (vì nếu $$MP$$ cùng màu thì $$\triangle MNP$$ có 3 cạnh cùng màu).
- **Nhận xét 2.** Nếu các đoạn thẳng $$MN, MP$$ cùng màu và $$QN, QP$$ cùng màu (nhưng khác màu với $$MN, MP$$) và đoạn $$NP$$ có một trong hai màu trên thì luôn tồn tại tam giác có ba cạnh cùng màu.

**Trường hợp I.** Nếu trong 3 đoạn thẳng $$BC, CD, DB$$ có một đoạn thẳng màu tím, chẳng hạn $$BC$$ thì khi đó tam giác $$ABC$$ có ba cạnh cùng màu tím.

Từ Nhận xét 1 chỉ xét $$DB$$ và $$DC$$ màu đen. Xét hai trường hợp sau với $$DE$$.

- *I.a.* Nếu $$DE$$ màu đen, theo Nhận xét 1 chỉ xét $$CE$$ màu tím, lúc đó $$CB, CE$$ và $$DB, DE$$ thỏa mãn Nhận xét 2 (*Hình 1*).
- *I.b.* Nếu $$DE$$ màu tím, theo Nhận xét 1 xét $$EA$$ màu đen. Xét hai trường hợp sau đối với $$AF$$ (*Hình 2*).
  - *I.b.1.* Nếu $$AF$$ màu đen, theo Nhận xét 1 xét $$EF$$ màu tím, lại xét $$DF$$ màu đen, rồi xét $$CF$$ màu tím. Lúc đó $$CB, CF$$ và $$DB, DF$$ thỏa mãn Nhận xét 2.
  - *I.b.2.* Nếu $$AF$$ màu tím, theo Bổ đề 1 xét $$DF$$ màu đen. Lúc đó $$AB, AF$$ và $$DB, DF$$ thỏa mãn Nhận xét 2.

<figure class="ttt-figure">
  <img src="/public/ttt/185-186/figures/45-ket-qua-cuoc-thi-giai-toan-danh-cho-nu-sinh-fig1.svg" alt="Hình 1 và Hình 2 minh họa Trường hợp I của Bài 33 NS" />
  <figcaption>Hình 1 và Hình 2 (Trường hợp I)</figcaption>
</figure>

**Trường hợp II.** Nếu cả 3 đoạn thẳng $$BC, CD, DB$$ cùng màu đen, khi đó tam giác $$BCD$$ có ba cạnh cùng màu đen.

Xét hai trường hợp sau với $$AF$$.

- *II.a.* Nếu $$AF$$ màu đen. Xét hai trường hợp sau đối với $$AE$$.
  - *II.a.1.* Nếu $$AE$$ màu đen, theo Nhận xét 1 xét $$EF$$ màu tím (*Hình 3*). Xét hai trường hợp sau đối với $$BE$$:
    - Nếu $$BE$$ màu đen, theo Nhận xét 1 xét $$EC, ED$$ màu tím, rồi xét $$CF$$ màu đen. Lúc đó $$CD, CF$$ và $$ED, EF$$ thỏa mãn Nhận xét 2.
    - Nếu $$BE$$ màu tím, theo Nhận xét 1 xét $$BF$$ màu đen, lại xét $$CF$$ màu tím, rồi xét $$CE$$ màu đen, suy ra $$ED$$ phải màu tím. Lúc đó $$BD, BF$$ và $$ED, EF$$ thỏa mãn Nhận xét 2.
  - *II.a.2.* Nếu $$AE$$ màu tím, theo Nhận xét 1 xét $$EB, EC$$ màu đen. Lúc đó $$\triangle BCE$$ có 3 cạnh màu đen.
- *II.b.* Nếu $$AF$$ màu tím, theo Nhận xét 1 xét $$CF$$ màu đen. Lúc đó $$AB, AF$$ và $$CB, CF$$ thỏa mãn Nhận xét 2 (*Hình 4*).

<figure class="ttt-figure">
  <img src="/public/ttt/185-186/figures/45-ket-qua-cuoc-thi-giai-toan-danh-cho-nu-sinh-fig2.svg" alt="Hình 3 (II.a.1) và Hình 4 (II.b) minh họa Trường hợp II của Bài 33 NS" />
  <figcaption>Hình 3 (II.a.1) và Hình 4 (II.b)</figcaption>
</figure>

Vậy với cách tô màu tùy ý luôn có hai tam giác có ba đỉnh cùng màu và ba cạnh cùng màu.

**Nhận xét.** Bạn *Hà Như Nguyệt*, 7E, THCS Văn Lang, Việt Trì, **Phú Thọ** lập luận đúng luôn chọn được một tam giác có ba đỉnh cùng màu và ba cạnh cùng màu.

Chỉ có duy nhất một bạn được thưởng, đó là: *Hà Như Nguyệt*, 7E, THCS Văn Lang, Việt Trì, **Phú Thọ**.

*Nguyễn Hiệp*
