---
layout: ttt_article
title: "Khai thác một bài toán hình học"
issue: "200-201"
section: "Khám phá"
author: "Võ Xuân Minh"
pages: "41–42"
order: 410
---

**VÕ XUÂN MINH**  
*GV. THCS Nguyễn Văn Trỗi, Cam Nghĩa, Cam Ranh, Khánh Hòa*

*Trong một số sách tham khảo toán hình học có bài toán nâng cao sau đây:*

**Bài toán 1.** Cho tam giác $$ABC$$ ($$AB < AC$$). Trên cạnh $$AB$$ và $$AC$$ lần lượt lấy các điểm $$D$$ và $$E$$ sao cho $$BD = CE$$ ($$D$$ và $$E$$ không trùng với $$A$$). Gọi $$M$$ và $$N$$ thứ tự là trung điểm của $$DE$$ và $$BC$$. Chứng minh rằng $$MN$$ song song với tia phân giác của góc $$BAC$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/200-201/figures/khai-thac-mot-bai-toan-hinh-hoc-fig1.svg" alt="Tam giác ABC với D trên AB, E trên AC sao cho BD = CE, M là trung điểm DE, N là trung điểm BC, I là trung điểm CD và tia Ax song song MN">
  <figcaption>Hình vẽ minh họa Bài toán 1.</figcaption>
</figure>

Gọi $$I$$ là trung điểm của $$CD$$.

Ta có $$IN$$ và $$IM$$ thứ tự là đường trung bình của các tam giác $$BCD$$ và $$CDE$$ nên

$$
IN \parallel BD,\ IN = \frac{BD}{2} \quad \text{và} \quad IM \parallel CE,\ IM = \frac{CE}{2}.
$$

Mà $$BD = CE$$ nên suy ra $$IN = IM$$.

Do đó tam giác $$IMN$$ cân tại $$I$$.

Suy ra $$\widehat{IMN} = \widehat{INM}$$.

Vẽ $$Ax \parallel MN$$.

Ta có $$\widehat{xAB} = \widehat{INM} = \widehat{IMN} = \widehat{xAC}$$ (hai góc có cạnh tương ứng song song đều nhọn).

Suy ra $$Ax$$ là tia phân giác của góc $$BAC$$.

Suy ra đpcm.

*Sau đây là một số bài toán có sử dụng kết quả của bài toán 1.*

**Bài toán 2.** Cho tứ giác $$ABCD$$ có $$AD < BC$$ và $$\widehat{C} = \widehat{D}$$. Trên cạnh $$BC$$ lấy điểm $$E$$ sao cho $$BE = AD$$. Gọi $$M$$ và $$N$$ thứ tự là trung điểm của $$AB$$ và $$DE$$. Chứng minh rằng $$MN \perp DC$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/200-201/figures/khai-thac-mot-bai-toan-hinh-hoc-fig2.svg" alt="Tam giác cân FDC có A trên FD, B trên FC, E trên BC sao cho BE = AD, M là trung điểm AB, N là trung điểm DE và tia phân giác Fx vuông góc DC">
  <figcaption>Hình vẽ minh họa Bài toán 2.</figcaption>
</figure>

- Nếu $$\widehat{C} = \widehat{D} = 90^\circ$$ thì $$MN \parallel AD \parallel BC$$. Suy ra $$MN \perp DC$$.
- Nếu $$\widehat{C} = \widehat{D} \neq 90^\circ$$ thì $$AD$$ không song song với $$BC$$. Gọi $$F$$ là giao điểm của $$AD$$ và $$BC$$.
  Theo bài toán 1 thì $$MN$$ song song với tia phân giác $$Fx$$ của góc $$DFC$$.
  Theo giả thiết $$\widehat{C} = \widehat{D}$$ nên $$\triangle CDF$$ cân tại $$F$$.
  Suy ra $$Fx \perp DC$$, từ đó suy ra $$MN \perp DC$$.

**Bài toán 3.** Cho tam giác $$ABC$$ ($$AB \neq AC$$) có đường phân giác $$AD$$ và đường trung tuyến $$AM$$. Đường tròn ngoại tiếp $$\triangle ADM$$ cắt $$AB$$ và $$AC$$ thứ tự tại $$E$$ và $$F$$ khác $$A$$. Gọi $$N$$ là trung điểm của $$EF$$. Chứng minh rằng $$MN \parallel AD$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/200-201/figures/khai-thac-mot-bai-toan-hinh-hoc-fig3.svg" alt="Tam giác ABC có phân giác AD, trung tuyến AM, đường tròn ngoại tiếp tam giác ADM cắt AB tại E, AC tại F và N là trung điểm EF">
  <figcaption>Hình vẽ minh họa Bài toán 3.</figcaption>
</figure>

Ta có $$\widehat{BAD} = \widehat{BME}$$ nên $$\triangle BEM \sim \triangle BDA$$ (g.g).

Suy ra $$\dfrac{BE}{BM} = \dfrac{BD}{BA}$$. (1)

Ta lại có $$\widehat{BAM} = \widehat{CMF}$$, suy ra $$\triangle CFD \sim \triangle CMA$$ (g.g), từ đó $$\dfrac{CF}{CM} = \dfrac{CD}{CA}$$. (2)

Theo tính chất đường phân giác trong tam giác ta có $$\dfrac{BD}{BA} = \dfrac{CD}{CA}$$. (3)

Theo đề bài ta có $$BM = CM$$. (4)

Từ (1), (2), (3) và (4) suy ra $$BE = CF$$.

Theo bài toán 1 thì $$MN \parallel AD$$.

**Bài toán 4.** Cho tam giác $$ABC$$ có $$AB < AC$$, hai điểm $$M, N$$ lần lượt di động trên hai cạnh $$AB, AC$$ sao cho $$BM = CN$$. Gọi $$E$$ và $$F$$ thứ tự là trung điểm của $$BC$$ và $$MN$$. Đường thẳng $$EF$$ cắt $$AC$$ tại $$K$$. Chứng minh rằng điểm $$K$$ cố định.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/200-201/figures/khai-thac-mot-bai-toan-hinh-hoc-fig4.svg" alt="Tam giác ABC với M trên AB, N trên AC sao cho BM = CN, E là trung điểm BC, F là trung điểm MN, đường thẳng EF cắt AC tại K và tia phân giác Ax">
  <figcaption>Hình vẽ minh họa Bài toán 4.</figcaption>
</figure>

Gọi tia $$Ax$$ là tia phân giác của góc $$BAC$$.

Theo bài toán 1 thì $$EF \parallel Ax$$.

Mà tia $$Ax$$ cố định và điểm $$E$$ cố định nên đường thẳng $$EK$$ cố định.

Mà $$K$$ thuộc $$AC$$, suy ra điểm $$K$$ cố định.

**Bài toán 5.** Dựng tam giác $$ABC$$ biết $$AC - AB = n$$, $$\widehat{A} = \alpha$$ và độ dài đường trung tuyến $$AM$$ bằng $$m$$.

**Lời giải.**

- **Phân tích.** Giả sử đã dựng được tam giác $$ABC$$ thỏa mãn yêu cầu đề bài.
  Gọi $$F$$ là điểm đối xứng với $$A$$ qua $$M$$. Khi đó tứ giác $$ACFB$$ là hình bình hành.
  Trên cạnh $$AC$$ lấy điểm $$I$$ sao cho $$AI = n$$. Gọi $$E$$ là trung điểm của $$AI$$, gọi $$D$$ là điểm thuộc tia đối của tia $$AB$$ sao cho $$AD = AE$$.
  Ta có $$\widehat{DAE} = 180^\circ - \alpha$$ và $$AD = AE = \dfrac{n}{2}$$.
  Ta chứng minh được $$FI \parallel DM$$ và $$FI \parallel Ax$$, từ đó ta có ba điểm $$D, E, M$$ thẳng hàng.
  Trước hết ta dựng được tam giác $$ADE$$, sau đó dựng điểm $$M$$, điểm $$B$$, điểm $$C$$.

<figure class="ttt-figure">
  <img src="/public/ttt/200-201/figures/khai-thac-mot-bai-toan-hinh-hoc-fig5.svg" alt="Hình dựng tam giác ABC với đường tròn tâm A bán kính AM, hình bình hành ABFC, các điểm D, E, I và tia phân giác Ax">
  <figcaption>Hình vẽ minh họa Bài toán 5.</figcaption>
</figure>

- **Cách dựng.**
  - Dựng tam giác $$ADE$$ sao cho $$\widehat{DAE} = 180^\circ - \alpha$$, $$AD = AE = \dfrac{n}{2}$$.
  - Dựng đường tròn $$(A, m)$$ cắt đường thẳng $$DE$$ tại $$M$$.
  - Dựng điểm $$F$$ đối xứng với $$A$$ qua $$M$$.
  - Dựng điểm $$B$$ là giao điểm của đường thẳng qua $$F$$ song song với $$AE$$ và tia đối của tia $$AD$$.
  - Dựng điểm $$C$$ là giao điểm của đường thẳng qua $$F$$ song song với $$AB$$ và đường thẳng $$AE$$.

- **Chứng minh.** Theo cách dựng ta có $$\widehat{BAC} = \alpha$$, $$AM = m$$, tứ giác $$ABFC$$ là hình bình hành. Mà $$MA = MF$$ nên $$MB = MC$$.
  Trên cạnh $$AC$$ lấy điểm $$I$$ sao cho $$CI = AB$$.
  Gọi $$E'$$ là trung điểm của $$AI$$ thì ta chứng minh được $$ME'$$ song song với tia $$Ax$$ là tia phân giác của $$\widehat{BAC}$$.
  Mặt khác $$\widehat{ADE} = \widehat{AED} = \dfrac{\widehat{BAC}}{2} = \widehat{BAx}$$.
  Suy ra $$ME \parallel Ax \Rightarrow E' \equiv E$$.
  Từ đó $$AC - AB = AI = 2AE = n$$.
  Do đó tam giác $$ABC$$ là tam giác cần dựng.

*Phần biện luận xin dành cho bạn đọc.*

*Các bạn hãy tìm các hướng khai thác khác của bài toán 1 nhé.*
