---
layout: ttt_article
title: "Cách vẽ hình và lời giải bài hình học trong kì thi IMO 2019"
slug: cach-ve-hinh-va-loi-giai-bai-hinh-hoc-trong-ki-thi-imo-2019
section: "Chuyên đề"
author: "ThS. Nguyễn Bá Đang (Hà Nội)"
issue: "197-198"
month: 9
year: 2019
order: 440
pages: "44"
magazine_pages: "44"
lang: vi
permalink: /ttt/197-198/cach-ve-hinh-va-loi-giai-bai-hinh-hoc-trong-ki-thi-imo-2019/
---

Kì thi Olympic toán quốc tế (IMO) năm 2019 lần thứ 60 được tổ chức tại Vương quốc Anh từ ngày 11 tháng 7 đến 22 tháng 7, có 621 thí sinh đến từ 112 quốc gia và vùng lãnh thổ tham dự.

Trong bài viết này, tôi muốn giới thiệu bài 2 là bài hình học phẳng, bài này điểm trung bình của các thí sinh là 2,4.

Để giải quyết bài toán này, không phải kẻ thêm nhiều đường, tuy nhiên bước vẽ hình nhiều em thấy lúng túng, mất thời gian. Sau đây tôi muốn chia sẻ cùng các bạn từ cách vẽ hình dẫn tới lời giải của bài toán.

**Bài toán.** Cho tam giác $$ABC$$, các điểm $$A_1, B_1$$ tương ứng thuộc cạnh $$BC$$ và $$AC$$, các điểm $$P$$ và $$Q$$ tương ứng thuộc $$AA_1, BB_1$$ sao cho $$PQ$$ song song $$AB$$. Điểm $$P_1$$ thuộc $$PB_1$$ sao cho $$B_1$$ nằm giữa $$P$$ và $$P_1$$ thỏa mãn $$\widehat{PP_1C} = \widehat{BAC}$$. Tương tự $$Q_1$$ thuộc $$QA_1$$ sao cho $$A_1$$ nằm giữa $$Q$$ và $$Q_1$$ thỏa mãn $$\widehat{CQ_1Q} = \widehat{ABC}$$. Chứng minh rằng bốn điểm $$P, Q, P_1, Q_1$$ cùng nằm trên một đường tròn.

<figure class="ttt-figure">
  <img src="/public/ttt/197-198/figures/cach-ve-hinh-va-loi-giai-bai-hinh-hoc-trong-ki-thi-imo-2019-fig1.svg" alt="Hình vẽ bài hình học IMO 2019 với tam giác ABC nội tiếp đường tròn và các điểm A1, B1, P, Q, D, E, P1, Q1">
  <figcaption>Hình vẽ bài hình học IMO 2019 với sáu điểm \(P, Q, D, Q_1, P_1, E\) cùng nằm trên một đường tròn.</figcaption>
</figure>

**Cách vẽ hình.** Theo giả thiết điểm $$P_1$$ thuộc $$PB_1$$ sao cho $$B_1$$ nằm giữa $$P$$ và $$P_1$$ thỏa mãn $$\widehat{PP_1C} = \widehat{BAC}$$, kéo dài $$B_1P$$ cắt $$AB$$ tại $$M$$, từ $$\widehat{PP_1C} = \widehat{BAC}$$, suy ra $$\widehat{MP_1C} = \widehat{MAC}$$.

Từ đó suy ra cách dựng điểm $$P_1$$ là giao điểm của $$PB_1$$ với cung tròn chứa góc $$\alpha$$ dựng trên đoạn $$MC$$ (với $$\widehat{BAC} = \alpha$$).

Ta chỉ cần dựng cung tròn qua ba điểm $$M, A, C$$, từ đó xác định được điểm $$P_1$$. Tương tự ta dựng được điểm $$Q_1$$. *(Các bạn tự thực hiện).*

**Lời giải.** Gọi giao điểm của $$AA_1, BB_1$$ với đường tròn ngoại tiếp tam giác $$ABC$$ lần lượt là $$D$$ và $$E$$.

Vì tứ giác $$AEDB$$ nội tiếp nên $$\widehat{ABE} = \widehat{ADE}$$. Kết hợp với giả thiết $$PQ \parallel AB$$ ta có:

$$
\widehat{PQE} = \widehat{ABE} = \widehat{ADE} = \widehat{PDE}.
$$

Suy ra tứ giác $$PQDE$$ nội tiếp. (1)

Theo giả thiết ta có $$\widehat{PP_1C} = \widehat{BAC}$$. Mặt khác $$\widehat{B_1EC} = \widehat{BEC} = \widehat{BAC}$$. Do đó $$\widehat{B_1EC} = \widehat{B_1P_1C}$$.

Suy ra tứ giác $$B_1EP_1C$$ nội tiếp, từ đó:

$$
\widehat{EP_1P} = \widehat{EP_1B_1} = \widehat{ECB_1} = \widehat{ECA} = \widehat{EBA} = \widehat{EQP}.
$$

Do đó tứ giác $$EP_1QP$$ nội tiếp. (2)

Tương tự tứ giác $$DQ_1PQ$$ nội tiếp. (3)

Từ (1), (2), (3) suy ra sáu điểm $$P, Q, D, Q_1, P_1, E$$ cùng nằm trên một đường tròn.

Vậy bốn điểm $$P, Q, P_1, Q_1$$ cùng nằm trên một đường tròn.
