---
layout: ttt_article
title: "Làm quen với Hình học tổ hợp"
slug: "03-lam-quen-voi-hinh-hoc-to-hop"
section: "Học ra sao? Giải toán thế nào?"
author: "Nguyễn Bá Đang (Hà Nội)"
issue: 153
month: 11
year: 2015
magazine_pages: "3–4"
lang: vi
permalink: /ttt/153/03-lam-quen-voi-hinh-hoc-to-hop/
---

Hình học tổ hợp được phát triển trên cơ sở của hình học sơ cấp, chính vì thế nhiều bài toán hình học tổ hợp trong đề thi học sinh giỏi lớp 12 mà chỉ cần dùng kiến thức lớp 6 để giải. Các bài toán hình học tổ hợp có nội dung phong phú, khó với đa số giáo viên và học sinh. Những bài toán hình học tổ hợp có nhiều ứng dụng trong thực tiễn cuộc sống hàng ngày. Khi giải dạng toán này học sinh phải nắm chắc kiến thức cơ bản, có tư duy tốt, suy luận lôgic chặt chẽ.

Trong bài viết này chúng ta sẽ xét một số ví dụ minh họa để các bạn làm quen.

**Bài toán 1.** Cho $$13$$ điểm phân biệt nằm trong hoặc nằm trên cạnh của tam giác đều có cạnh bằng $$6\text{ cm}$$. Chứng minh rằng luôn tồn tại hai điểm trong số $$13$$ điểm đã cho mà khoảng cách giữa chúng không vượt quá $$\sqrt{3}\text{ cm}$$.

*Lời giải.*

<figure class="ttt-figure"><img src="/public/ttt/153/figures/p03-fig1.svg" alt="Tam giác đều ABC chia thành bốn tam giác đều nhỏ, tam giác AKE chia thành ba tứ giác ODEI, OIAJ, OJKD"><figcaption>Chia tam giác đều \(ABC\) thành bốn tam giác đều và chia tam giác \(AKE\) thành ba tứ giác.</figcaption></figure>

Xét tam giác đều $$ABC$$, gọi $$K, E, F$$ theo thứ tự là trung điểm của $$AB, AC, BC$$. Nối $$KE, KF, EF$$ để chia tam giác đều $$ABC$$ thành bốn tam giác đều. Vì có $$13$$ điểm trong tam giác nên theo nguyên lí Dirichlet thì tồn tại ít nhất bốn điểm nằm trong hoặc nằm trên cạnh một tam giác.

Giả sử tam giác đó là $$AKE$$, gọi $$O$$ là tâm của $$\triangle AKE$$ và $$D, I, J$$ lần lượt là trung điểm của $$KE, EA, AK$$. Tồn tại ít nhất hai điểm nằm trong hoặc trên cạnh của một trong ba tứ giác $$ODEI, OIAJ, OJKD$$. Vì mỗi tứ giác đó nội tiếp đường tròn có đường kính $$\sqrt{3}\text{ cm}$$ nên ta có đpcm.

**Bài toán 2.** Cho $$19$$ điểm trong đó không có ba điểm nào thẳng hàng nằm trong một lục giác đều có cạnh bằng $$1$$. Chứng minh rằng luôn tồn tại một tam giác có đỉnh là $$3$$ điểm trong $$19$$ điểm đó mà tam giác ấy nằm trong đường tròn có bán kính nhỏ hơn $$\frac{3}{5}$$ và có ít nhất một góc không lớn hơn $$45^\circ$$.

*Lời giải.*

Chia lục giác đều thành $$6$$ tam giác đều có cạnh bằng $$1$$. Có $$19$$ điểm nên theo nguyên lí Dirichlet thì tồn tại ít nhất $$4$$ điểm nằm trong một tam giác đều có cạnh bằng $$1$$ với bán kính đường tròn ngoại tiếp là $$\frac{\sqrt{3}}{3} < \frac{3}{5}$$.

<figure class="ttt-figure"><img src="/public/ttt/153/figures/p04-fig1.svg" alt="Lục giác đều chia thành 6 tam giác đều"><figcaption>Chia lục giác đều thành \(6\) tam giác đều cạnh bằng \(1\).</figcaption></figure>

Giả sử bốn điểm đó là $$A, B, C, D$$.

- Nếu $$ABCD$$ là tứ giác lồi thì $$\widehat{A} + \widehat{B} + \widehat{C} + \widehat{D} = 360^\circ$$.

<figure class="ttt-figure"><img src="/public/ttt/153/figures/p04-fig2.svg" alt="Tứ giác lồi ABCD với đường chéo AC"><figcaption>Trường hợp \(ABCD\) là tứ giác lồi.</figcaption></figure>

Do đó tứ giác có ít nhất một góc không lớn hơn $$90^\circ$$, giả sử $$\widehat{A} \le 90^\circ$$.

Suy ra $$\widehat{DAC} + \widehat{CAB} \le 90^\circ$$, do đó trong hai góc $$\widehat{DAC}, \widehat{CAB}$$ luôn có một góc không lớn hơn $$45^\circ$$.

- Nếu có một điểm nằm trong tam giác có đỉnh là ba điểm còn lại.

<figure class="ttt-figure"><img src="/public/ttt/153/figures/p04-fig3.svg" alt="Tam giác ABC có điểm D nằm trong"><figcaption>Trường hợp điểm \(D\) nằm trong tam giác \(ABC\).</figcaption></figure>

Giả sử điểm $$D$$ nằm trong tam giác $$ABC$$.

- Nếu $$\widehat{CDB} \ge 90^\circ \Rightarrow \widehat{DBC} + \widehat{DCB} \le 90^\circ$$. Do đó một trong hai góc $$\widehat{DBC}, \widehat{DCB}$$ không lớn hơn $$45^\circ$$.
- Nếu $$\widehat{CDB} < 90^\circ \Rightarrow \widehat{CAB} < 90^\circ$$. Suy ra $$\widehat{CAD}$$ hoặc $$\widehat{DAB}$$ không lớn hơn $$45^\circ$$.

Suy ra đpcm.

**Bài toán 3.** Cho năm điểm $$A, B, C, D, E$$ trong đó không có ba điểm nào thẳng hàng. Chứng minh rằng luôn tồn tại ba điểm trong $$5$$ điểm đó là ba đỉnh của một tam giác thỏa mãn mỗi điều kiện sau:

a) Có một góc không lớn hơn $$36^\circ$$.

b) Có một góc không nhỏ hơn $$108^\circ$$.

*Lời giải.*

a) Trong năm điểm đã cho luôn tồn tại ba điểm chẳng hạn ba điểm $$B, C, D$$ sao cho các điểm $$A$$ và $$E$$ nằm trong $$\widehat{DBC}$$. Giả sử $$A$$ nằm trong hoặc trên cạnh của $$\widehat{DBE}$$.

<figure class="ttt-figure"><img src="/public/ttt/153/figures/p04-fig4.svg" alt="Góc DBC chứa các điểm A và E"><figcaption>Các điểm \(A\) và \(E\) nằm trong \(\widehat{DBC}\).</figcaption></figure>

- Nếu $$\widehat{DBC} \le 108^\circ$$ thì $$\widehat{DBA} + \widehat{ABE} + \widehat{EBC} \le 108^\circ$$ nên một trong ba góc $$\widehat{DBA}, \widehat{ABE}, \widehat{EBC}$$ có một góc nhỏ hơn hoặc bằng $$\frac{108^\circ}{3} = 36^\circ$$.
- Nếu $$\widehat{DBC} > 108^\circ$$ thì $$\widehat{BDC} + \widehat{BCD} < 72^\circ$$, do đó một trong hai góc $$\widehat{BDC}, \widehat{BCD}$$ nhỏ hơn hoặc bằng $$36^\circ$$.

b)

- Nếu trong năm điểm đã cho tồn tại một điểm chẳng hạn điểm $$D$$ nằm trong tam giác $$ABC$$.

<figure class="ttt-figure"><img src="/public/ttt/153/figures/p04-fig5.svg" alt="Điểm D nằm trong tam giác ABC"><figcaption>Điểm \(D\) nằm trong tam giác \(ABC\).</figcaption></figure>

Ta có $$\widehat{ADC} + \widehat{CDB} + \widehat{BDA} = 360^\circ$$ do đó luôn tồn tại ít nhất một trong ba góc $$\widehat{ADC}; \, \widehat{CDB}; \, \widehat{BDA}$$ lớn hơn hoặc bằng $$120^\circ > 108^\circ$$.

- Nếu trong năm điểm đã cho không có điểm nào nằm trong tam giác có ba đỉnh là ba điểm khác thì năm điểm đó tạo thành ngũ giác lồi $$ABEDC$$.

<figure class="ttt-figure"><img src="/public/ttt/153/figures/p04-fig6.svg" alt="Ngũ giác lồi ABEDC"><figcaption>Ngũ giác lồi \(ABEDC\).</figcaption></figure>

Tổng các góc của ngũ giác là $$(5 - 2)180^\circ = 540^\circ$$. Do đó tồn tại một góc của ngũ giác lớn hơn hoặc bằng $$\frac{540^\circ}{5} = 108^\circ$$.
