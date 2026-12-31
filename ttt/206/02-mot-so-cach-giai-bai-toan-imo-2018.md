---
layout: ttt_article
title: "Một số cách giải cho bài toán trong kì thi IMO 2018"
slug: "mot-so-cach-giai-bai-toan-imo-2018"
issue: "206"
order: 20
pages: "2-3, 6"
section: "Dành cho các nhà toán học nhỏ"
author: "Nguyễn Văn Bản"
lang: vi
permalink: /ttt/206/mot-so-cach-giai-bai-toan-imo-2018/
---

*Nguyễn Văn Bản — Trường THCS Thanh Yên, Điện Biên*

Việc sử dụng kiến thức THCS để giải một số bài toán trong các kì thi Olympic toán quốc tế không phải là xa lạ với bạn đọc. Xin chia sẻ với các bạn lời giải bài toán 1 trong kì thi IMO 2018 tổ chức tại Romania.

**Bài toán.** Cho $$(O)$$ là đường tròn ngoại tiếp tam giác $$ABC$$. Các điểm $$D$$ và $$E$$ lần lượt nằm trong các đoạn thẳng $$AB$$ và $$AC$$ sao cho $$AD = AE$$. Các đường trung trực của $$BD$$ và $$CE$$ cắt các cung nhỏ $$AB$$ và $$AC$$ của $$(O)$$ tại các điểm $$F$$ và $$G$$ tương ứng. Chứng minh rằng các đường thẳng $$DE$$ và $$FG$$ song song.

### Cách 1

Trước tiên ta xét hai bổ đề sau:

**Bổ đề 1.** Cho tam giác $$ABC$$ nội tiếp đường tròn $$(O)$$. Đường trung trực của $$AB, AC$$ cắt cung nhỏ $$AB, AC$$ lần lượt tại $$P, Q$$. $$PQ$$ cắt $$AB, AC$$ lần lượt tại $$I, J$$. Khi đó tam giác $$AIJ$$ cân tại $$A$$.

<figure class="ttt-figure">
  <img src="/public/ttt/206/figures/mot-so-cach-giai-bai-toan-imo-2018-fig1.svg" alt="Hình vẽ minh họa Bổ đề 1">
  <figcaption>Hình vẽ minh họa Bổ đề 1: tam giác \(AIJ\) cân tại \(A\).</figcaption>
</figure>

*Chứng minh.* Gọi $$M, N$$ lần lượt là trung điểm của $$AB, AC$$. Tam giác $$OQP$$ cân tại $$O$$ nên:

$$\widehat{OPQ} = \widehat{OQP} \Rightarrow \widehat{PIM} = \widehat{QJN} \Rightarrow \widehat{AIJ} = \widehat{AJI}.$$

**Bổ đề 2.** Cho các điểm như hình vẽ. Biết $$OA \parallel O'D$$; $$OB \parallel O'C$$. Khoảng cách từ $$OA, OB$$ tương ứng tới $$O'D, O'C$$ bằng nhau. Khi đó $$AB \parallel CD$$.

<figure class="ttt-figure">
  <img src="/public/ttt/206/figures/mot-so-cach-giai-bai-toan-imo-2018-fig2.svg" alt="Hình vẽ minh họa Bổ đề 2">
  <figcaption>Hình vẽ minh họa Bổ đề 2: \(OA \parallel O'D\), \(OB \parallel O'C\) suy ra \(AB \parallel CD\).</figcaption>
</figure>

*Chứng minh.* Dễ thấy hai tam giác $$OAB$$ và $$O'CD$$ cân tại $$O$$ và $$O'$$. Tứ giác $$EOKO'$$ là hình thoi nên $$OO'$$ là phân giác của hai góc $$\widehat{AOB}, \widehat{DO'C}$$ hay $$OO'$$ là trung trực của $$AB$$ và $$CD$$. Suy ra $$AB \parallel CD$$.

**Trở lại bài toán.** Gọi $$I, L, M, J, K, P, N$$ lần lượt là trung điểm của $$AD, AB, BD, AE, AC, CE, DE$$. Gọi $$O'$$ là giao điểm của $$FM$$ và $$GP$$; $$OL, OK$$ cắt cung nhỏ $$AB, AC$$ lần lượt tại $$F', G'$$.

<figure class="ttt-figure">
  <img src="/public/ttt/206/figures/mot-so-cach-giai-bai-toan-imo-2018-fig3.svg" alt="Hình vẽ minh họa Cách 1">
  <figcaption>Hình vẽ minh họa Cách 1 với các trung điểm \(I, L, M, J, K, P, N\).</figcaption>
</figure>

Ta có $$MN, LJ$$ lần lượt là đường trung bình của các tam giác $$DBE$$ và $$ABE$$. Do đó $$MN \parallel LJ \parallel BE$$ và $$MN = LJ = \frac{1}{2}BE$$. Suy ra tứ giác $$MNJL$$ là hình bình hành. Từ đó ta có:

$$ML = NJ = \frac{AD}{2}.$$

Tương tự tứ giác $$PNIK$$ là hình bình hành, ta cũng có:

$$PK = NI = \frac{AE}{2}.$$

Mà $$AD = AE$$ nên $$ML = PK$$. Suy ra $$F'G' \parallel FG$$ (theo bổ đề 2). Lại có $$OF'$$ và $$OG'$$ là trung trực của $$AB$$ và $$AC$$ nên theo bổ đề 1 thì $$F'G' \parallel DE$$. Từ đó suy ra $$DE$$ song song hoặc trùng với $$FG$$.

### Cách 2

<figure class="ttt-figure">
  <img src="/public/ttt/206/figures/mot-so-cach-giai-bai-toan-imo-2018-fig4.svg" alt="Hình vẽ minh họa Cách 2">
  <figcaption>Hình vẽ minh họa Cách 2: \(M, N\) là giao điểm thứ hai của \(GE, FD\) với \((O)\).</figcaption>
</figure>

Gọi $$M, N$$ lần lượt là giao điểm thứ hai của $$GE, FD$$ với đường tròn $$(O)$$.

Do $$F$$ thuộc trung trực của $$BD$$ nên ta có:

$$\widehat{ADN} = \widehat{FDB} = \widehat{FBD} = \widehat{AND} \Rightarrow AD = AN.$$

Tương tự do $$G$$ thuộc trung trực của $$CE$$ nên:

$$\widehat{AEM} = \widehat{GEC} = \widehat{GCE} = \widehat{AME} \Rightarrow AE = AM.$$

Mà $$AD = AE$$ nên $$AM = AN = AD = AE$$. Do đó tứ giác $$MDEN$$ nội tiếp đường tròn tâm $$A$$ bán kính $$AD$$.

Suy ra $$\widehat{MED} = \widehat{MND}$$ (cùng chắn cung $$MD$$). Mặt khác $$\widehat{MND} = \widehat{MGF}$$ (cùng chắn cung $$MF$$ của đường tròn tâm $$O$$). Từ đó ta có $$\widehat{MED} = \widehat{MGF}$$, mà hai góc này ở vị trí đồng vị nên ta suy ra $$DE$$ song song với $$FG$$.

### Cách 3

<figure class="ttt-figure">
  <img src="/public/ttt/206/figures/mot-so-cach-giai-bai-toan-imo-2018-fig5.svg" alt="Hình vẽ minh họa Cách 3">
  <figcaption>Hình vẽ minh họa Cách 3: \(M, N\) là điểm đối xứng của \(D, E\) qua \(AF, AG\).</figcaption>
</figure>

Gọi $$M, N$$ lần lượt là các điểm đối xứng của $$D, E$$ qua $$AF$$ và $$AG$$. Ta có $$FM = FD = FB$$ và $$\widehat{MAF} = \widehat{DAF}$$; $$\widehat{AMF} = \widehat{ADF}$$.

Từ đó $$\widehat{AMF} + \widehat{ABF} = \widehat{ADF} + \widehat{BDF} = 180^\circ$$. Suy ra tứ giác $$ABFM$$ nội tiếp, khi đó $$M$$ thuộc đường tròn $$(O)$$. Chứng minh tương tự ta cũng có $$N$$ thuộc đường tròn $$(O)$$.

Vì $$AM = AD = AE = AN$$ nên tứ giác $$MDEN$$ nội tiếp đường tròn tâm $$A$$. Suy ra $$\widehat{MND} = \widehat{MED}$$ (cùng chắn cung $$MD$$); $$\widehat{AGM} = \widehat{AGN} = \widehat{AGE} \Rightarrow G, E, M$$ thẳng hàng.

Từ đó ta có $$\widehat{MED} = \widehat{MNF} = \widehat{MGF}$$. Suy ra $$DE$$ song song với $$FG$$.

### Cách 4

Gọi $$I, J$$ lần lượt là hai điểm thuộc cung nhỏ $$AG, AF$$ sao cho $$IG = CG, JF = BF$$. Gọi $$H, K$$ lần lượt là giao điểm của $$FG$$ với $$AB, AC$$. Do $$JF = BF$$ nên $$\widehat{JAF} = \widehat{BAF}$$.

Tứ giác $$ABFJ$$ nội tiếp nên:

$$\widehat{AJF} = 180^\circ - \widehat{ABF} = 180^\circ - \widehat{BDF} = \widehat{ADF}.$$

Do đó $$\widehat{JFA} = \widehat{DFA}$$, mà $$JF = BF = DF$$ nên $$\triangle AJF = \triangle ADF$$ (c.g.c) $$\Rightarrow AJ = AD$$.

Tương tự ta cũng có $$AI = AE$$ hay $$AJ = AD = AE = AI$$.

Suy ra:

$$\widehat{AHK} = \frac{1}{2}(\text{sđ}\ \wideparen{BF} + \text{sđ}\ \wideparen{AG}) = \frac{1}{2}(\text{sđ}\ \wideparen{BF} + \text{sđ}\ \wideparen{AI} + \text{sđ}\ \wideparen{IG})$$

$$= \frac{1}{2}(\text{sđ}\ \wideparen{JF} + \text{sđ}\ \wideparen{AJ} + \text{sđ}\ \wideparen{CG}) = \frac{1}{2}(\text{sđ}\ \wideparen{AF} + \text{sđ}\ \wideparen{CG}) = \widehat{AKH}.$$

Từ đó các tam giác $$ADE$$ và $$AHK$$ cân tại $$A$$ nên $$DE$$ song song với $$FG$$.

<figure class="ttt-figure">
  <img src="/public/ttt/206/figures/mot-so-cach-giai-bai-toan-imo-2018-fig6.svg" alt="Hình vẽ minh họa Cách 4">
  <figcaption>Hình vẽ minh họa Cách 4: các điểm \(I, J\) thuộc cung nhỏ \(AG, AF\) và giao điểm \(H, K\).</figcaption>
</figure>

**Nhận xét.** Bài toán có phát biểu đẹp, nhẹ nhàng và thú vị. Các điểm tương đối rời rạc trong đề bài rõ ràng đòi hỏi phải dựng thêm các điểm phụ để kết nối giả thiết lại, vì thế nên cách tiếp cận rất phong phú và đa dạng.

- Nếu giả thiết đổi lại vị trí các điểm $$F, G$$ trên cung lớn $$AB, AC$$ thì kết quả vẫn đúng.
- Hai đường thẳng $$DE, FG$$ trùng nhau khi $$D \equiv B$$ với $$AB \le AC$$ hoặc $$E \equiv C$$ với $$AB \ge AC$$.
