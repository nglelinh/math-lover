---
layout: ttt_article
title: "Suy nghĩ để mở rộng mỗi bài toán"
slug: "suy-nghi-de-mo-rong-moi-bai-toan"
issue: "161-162"
month: 9
year: 2016
order: 480
pages: "48"
magazine_pages: "48"
section: "Bạn đọc phát hiện"
author: "Phan Duy Nghĩa (Phòng Giáo dục tiểu học, Sở Giáo dục và Đào tạo Hà Tĩnh)"
lang: vi
permalink: /ttt/161-162/suy-nghi-de-mo-rong-moi-bai-toan/
---

*Khi học toán nếu chúng ta giải toán mà chỉ cần tìm ra đáp số, tìm ra cách giải và dừng lại ở đó thì chưa thật hiệu quả. Còn sau khi tìm được đáp số, tìm ra cách giải bài toán rồi chúng ta lại tiếp tục suy nghĩ trên mỗi bài toán đó, tìm thêm cách giải, khai thác thêm những ý mới của bài toán thì đó là con đường tốt để khám phá môn toán. Sau đây chúng ta đưa ra một ví dụ.*

**Bài toán 1.** Cho tam giác $$ABC$$. Gọi $$I$$ là một điểm nằm trong tam giác. Từ $$I$$ lần lượt kẻ các đường song song với các cạnh $$BC, AB, AC$$. Các đường thẳng đó thứ tự cắt các cạnh $$BA, AC, BC$$ tại $$E, F, K$$. Nối $$CE, BF, AK$$, chúng cắt nhau tại các điểm $$M, N, P$$ (như hình vẽ).

Chứng minh rằng

$$S_{MNP} = S_{NEB} + S_{MAF} + S_{PCK}.$$

<figure class="ttt-figure">
  <img src="/public/ttt/161-162/figures/suy-nghi-de-mo-rong-moi-bai-toan-fig1.svg" alt="Hình vẽ Bài toán 1: Tam giác ABC với điểm I bên trong và tam giác MNP">
  <figcaption>Hình vẽ Bài toán 1</figcaption>
</figure>

**Lời giải.** Nối $$AI, BI, CI$$.

Ta có $$S_{IBC} = S_{EBC}$$ (vì chung đáy $$BC$$ và $$IE \parallel BC$$ nên chiều cao hạ từ $$I$$ và $$E$$ xuống đáy $$BC$$ bằng nhau). $$(1)$$

Tương tự $$S_{IAB} = S_{FAB}$$ $$(2)$$; $$S_{IAC} = S_{KAC}$$. $$(3)$$

Cộng theo vế của $$(1), (2), (3)$$ ta có

$$S_{IBC} + S_{IAB} + S_{IAC} = S_{EBC} + S_{FAB} + S_{KAC}.$$

Suy ra $$S_{ABC} = S_{EBC} + S_{FAB} + S_{KAC}$$.

Vậy $$S_{MNP} = S_{NEB} + S_{MAF} + S_{PCK}$$.

**Nhận xét.** *Nếu thay tam giác $$ABC$$ bởi hình chữ nhật $$ABCD$$ thì ta có bài toán mới.*

**Bài toán 2.** Cho hình chữ nhật $$ABCD$$. Gọi $$I$$ là điểm nằm trong hình chữ nhật. Qua $$I$$ kẻ các đường song song với các cạnh $$AB, BC$$ lần lượt cắt các cạnh $$CB, BA, AD, DC$$ tại các điểm $$M, N, P, Q$$. Nối $$DM, CN, BP$$ và $$AQ$$ chúng cắt nhau tại các điểm $$E, G, H, K$$ (như hình vẽ). Chứng minh rằng

$$S_{EGHK} = S_{ECM} + S_{GNB} + S_{HAP} + S_{KQD}.$$

<figure class="ttt-figure">
  <img src="/public/ttt/161-162/figures/suy-nghi-de-mo-rong-moi-bai-toan-fig2.svg" alt="Hình vẽ Bài toán 2: Hình chữ nhật ABCD với điểm I bên trong và tứ giác EGHK">
  <figcaption>Hình vẽ Bài toán 2</figcaption>
</figure>

**Lời giải.** Nối $$IA, IB, IC$$ và $$ID$$.

Ta có $$S_{IAB} = S_{PAB}$$ (vì chung đáy $$AB$$ và $$IP \parallel AB$$ nên chiều cao hạ từ $$I$$ và $$P$$ xuống $$AB$$ bằng nhau). $$(1)$$

Tương tự $$S_{IAD} = S_{QAD}$$ $$(2)$$; $$S_{IDC} = S_{MDC}$$ $$(3)$$; $$S_{IBC} = S_{NBC}$$. $$(4)$$

Cộng theo vế của $$(1), (2), (3)$$ và $$(4)$$ ta có

$$S_{IAB} + S_{IAD} + S_{IDC} + S_{IBC} = S_{PAB} + S_{QAD} + S_{MDC} + S_{NBC}.$$

Suy ra $$S_{ABCD} = S_{PAB} + S_{QAD} + S_{MDC} + S_{NBC}$$.

Do đó $$S_{EGHK} = S_{ECM} + S_{GNB} + S_{HAP} + S_{KQD}$$.

*Các bạn hãy thay hình chữ nhật $$ABCD$$ bởi hình thang $$ABCD$$ hoặc tứ giác $$ABCD$$ và chứng minh kết quả tương tự nhé.*
