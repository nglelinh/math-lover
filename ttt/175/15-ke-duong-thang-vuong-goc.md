---
layout: ttt_article
title: "Kẻ đường thẳng vuông góc & Kết quả Chia đôi chu vi tam giác"
issue: "175"
section: "Compa vui... tính"
author: "Nguyễn Việt Hải, Anh Compa"
pages: "15"
order: 150
---

## Kì này: Kẻ đường thẳng vuông góc

**Bài toán.** Cho một điểm $$A$$ nằm ngoài một đường thẳng $$d$$. Bạn hãy trình bày cách kẻ đường vuông góc từ điểm $$A$$ đến đường thẳng $$d$$ bằng cách chỉ dùng thước thẳng và êke với điều kiện sau:

- Dùng thước thẳng kẻ được đường thẳng đi qua hai điểm đã cho hoặc kéo dài một đoạn thẳng.
- Dùng êke vẽ được góc vuông tại một điểm, nhưng êke có hai cạnh góc vuông ngắn hơn khoảng cách từ điểm $$A$$ đến đường thẳng $$d$$ đã cho.

*Nguyễn Việt Hải (Hà Nội)*

## Kết quả (TTT2 số 172): Chia đôi chu vi tam giác

<figure class="ttt-figure">
  <img src="/public/ttt/175/figures/ke-duong-thang-vuong-goc-fig1.svg" alt="Hình vẽ câu a — Dựng điểm M chia đôi chu vi tam giác ABC">
  <figcaption>Hình vẽ câu a: Dựng điểm \(M\) trên cạnh \(BC\) chia đôi chu vi \(\triangle ABC\).</figcaption>
</figure>

a) Cho tam giác $$ABC$$ với $$AC \ge AB$$. *Cách dựng* điểm $$M$$ thuộc $$BC$$ để $$M$$ và $$A$$ chia chu vi tam giác $$ABC$$ thành hai phần bằng nhau như sau:

Trên tia đối của tia $$BC$$ dựng đoạn $$BD = BA$$ (vẽ đường tròn tâm $$B$$ bán kính $$BA$$); Trên tia đối của tia $$CB$$ dựng đoạn $$CE = CA$$ (vẽ đường tròn tâm $$C$$ bán kính $$CA$$).

*Cách 1.* Dựng trung điểm $$M$$ của đoạn thẳng $$DE$$.

*Cách 2.* Dựng trung điểm $$M$$ của đoạn thẳng $$BN$$ với điểm $$N$$ thuộc đoạn thẳng $$CE$$ sao cho $$NE = DB$$ (xem hình vẽ).

*Chứng minh.* Ta có $$AB + BC + CA = DB + BC + CE = DE$$ nên trung điểm $$M$$ của $$DE$$ và điểm $$A$$ chia chu vi $$\triangle ABC$$ thành hai phần bằng nhau. Lúc đó $$2DM = DE = AB + BC + CA > AB + AB = 2DB$$ suy ra $$DM > DB$$. Tương tự $$EM > EC$$. Do đó điểm $$M$$ thuộc cạnh $$BC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/175/figures/ke-duong-thang-vuong-goc-fig2.svg" alt="Hình vẽ câu b — Tính góc MAB khi góc BAC = 90 độ, góc ABC = 60 độ">
  <figcaption>Hình vẽ câu b: Tam giác \(ABC\) vuông tại \(A\) với \(\widehat{ABC} = 60^\circ\).</figcaption>
</figure>

b) Giả sử tam giác $$ABC$$ có $$\widehat{BAC} = 90^\circ$$ và $$\widehat{ABC} = 60^\circ$$. Dựng tam giác đều $$ABF$$ với $$F$$ thuộc $$BC$$ thì dễ thấy $$BC = 2BF = 2AB$$. Kẻ đường cao $$AH$$ thì tam giác vuông $$ABH$$ có góc $$\widehat{ABH} = 60^\circ$$ nên $$AB = 2BH$$ và tam giác vuông $$ACH$$ có góc $$\widehat{ACB} = 30^\circ$$ nên $$AC = 2AH$$. Từ đó:

$$AB + 2AB + 2AH = AB + BC + AC = 2DM = 2AB + 2BM = 2AB + 2BH + 2HM = 2AB + AB + 2HM,$$

suy ra $$AH = HM$$. Tam giác $$AHM$$ vuông cân tại $$A$$ nên $$\widehat{HAM} = 45^\circ$$. Do đó $$\widehat{MAB} = \widehat{BAH} + \widehat{HAM} = 30^\circ + 45^\circ = 75^\circ$$.

**Nhận xét.** *Cách dựng khác:* Giả sử đường tròn bàng tiếp tam giác $$ABC$$ tiếp xúc với cạnh $$BC$$ tại $$M$$ và tiếp xúc với tia $$AB$$, tia $$AC$$ tương ứng tại $$P$$ và $$Q$$ thì $$AB + BM = AB + BP = AP = AQ = AC + CQ = AC + CM$$ và $$2AP = 2AQ = AB + BC + CA$$ nên tiếp điểm $$M$$ chính là điểm cần dựng. Một số bạn chưa đọc kĩ đề bài nên đã xét tam giác $$ABC$$ vuông ngay khi tìm cách dựng điểm $$M$$.

Các bạn sau có lời giải đúng, được thưởng kì này: *Nguyễn Thị Thu Phương*, 9A1, THCS Đông Thọ, Yên Phong, **Bắc Ninh**; *Phan Thị Như Quỳnh*, 8/3, THCS Nguyễn Thị Minh Khai, Cam Phúc Bắc, Cam Ranh, **Khánh Hòa**.

*Anh Compa*
