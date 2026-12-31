---
layout: ttt_article
title: "Kết quả: Trận đấu thứ một trăm sáu mươi chín (TTT2 số 204+205)"
issue: "207"
slug: "ket-qua-tran-dau-169"
section: "Kết quả Thách đấu"
author: "Nguyễn Minh Hà"
pages: "21"
magazine_pages: "21"
order: 215
month: 4
year: 2020
lang: vi
permalink: /ttt/207/ket-qua-tran-dau-169/
---

**Đề bài.** Cho nửa đường tròn tâm $$O$$, đường kính $$AB$$. Hai điểm $$C$$, $$D$$ chạy trên nửa đường tròn sao cho $$\widehat{COD} = 90^\circ$$ và $$\widehat{AOC} < \widehat{AOD}$$. Tìm vị trí của $$C$$, $$D$$ sao cho tích $$AD \cdot BC$$ đạt giá trị lớn nhất.

**Lời giải.** Ta sẽ đi giải bài toán dạng tổng quát, thay giả thiết $$\widehat{COD} = 90^\circ$$ bởi giả thiết $$\widehat{COD} = \alpha$$ không đổi.

Trước hết ta có bổ đề sau:

**Bổ đề.** Cho tứ giác $$ABCD$$ có $$K$$ là giao điểm của $$AC$$ và $$BD$$ và $$\widehat{AKB} = \alpha < 90^\circ$$.

Khi đó $$S_{ABCD} = \frac{1}{2} AC \cdot BD \cdot \sin\alpha$$.

*(Bạn đọc tự chứng minh)*

Trở lại giải bài toán trên.

Gọi $$K$$ là giao điểm của $$AD$$ và $$BC$$, $$E$$ là điểm trên nửa đường tròn sao cho $$\widehat{EOD} = \widehat{AOC}$$.

Gọi $$H$$ là hình chiếu của $$D$$ trên $$BE$$.

<figure class="ttt-figure">
  <img src="/public/ttt/207/figures/21b-ket-qua-tran-dau-169-fig1.svg" alt="Nửa đường tròn đường kính AB với các điểm C, D, E, giao điểm K của AD và BC, hình chiếu H của D trên BE" loading="lazy">
  <figcaption>Hình vẽ lời giải: \(K = AD \cap BC\), \(\widehat{EOD} = \widehat{AOC}\), \(DH \perp BE\).</figcaption>
</figure>

Dễ thấy

$$\widehat{AKC} = 90^\circ - \widehat{KAC} = 90^\circ - \frac{\widehat{COD}}{2} = 90^\circ - \frac{\alpha}{2}$$

và $$\triangle OAC = \triangle OED$$.

Lại có

$$\widehat{BOE} = 180^\circ - \widehat{AOE} = 180^\circ - \widehat{COD} = 180^\circ - \alpha.$$

Do đó $$\triangle OBE$$ cố định.

Vậy các điều kiện sau tương đương:

1. $$AD \cdot BC$$ max.
2. $$\frac{1}{2} AD \cdot BC \cdot \sin\left(90^\circ - \frac{\alpha}{2}\right)$$ max.
3. $$S_{ACDB}$$ max.
4. $$S_{OAC} + S_{OBD}$$ max.
5. $$S_{OED} + S_{OBD}$$ max.
6. $$S_{OBE} + S_{BDE}$$ max.
7. $$S_{BDE}$$ max.
8. $$DH$$ max.
9. $$D$$ là điểm chính giữa của cung $$BE$$.
10. $$\widehat{BOD} = \frac{\widehat{BOE}}{2} = 90^\circ - \frac{\alpha}{2}$$.
11. $$\widehat{AOC} = \widehat{BOD} = 90^\circ - \frac{\alpha}{2}$$.

Khi $$\alpha = 90^\circ$$, vị trí $$C$$, $$D$$ thuộc nửa đường tròn sao cho $$\widehat{AOC} = \widehat{BOD} = 45^\circ$$ thì tích $$AD \cdot BC$$ đạt giá trị lớn nhất.

**Nhận xét.** Có bốn võ sĩ nhận lời thách đấu, một võ sĩ giải sai, ba võ sĩ giải đúng nhưng lời giải chưa đầy đủ và quá dài. Không võ sĩ nào đăng quang trong trận đấu này.
