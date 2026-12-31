---
layout: ttt_article
title: "Trận đấu thứ một trăm năm mươi tư và Kết quả Trận đấu thứ 153"
slug: tran-dau-thu-154
issue: "184"
month: 5
year: 2018
section: "Thách đấu"
author: "Nguyễn Thanh Hồng; Nguyễn Minh Hà"
pages: "20–21"
order: 200
lang: vi
permalink: /ttt/184/tran-dau-thu-154/
---

### Trận đấu thứ một trăm năm mươi tư

- **Người thách đấu:** *Nguyễn Thanh Hồng*, GV trường THPT chuyên ĐHSP Hà Nội.
- **Bài toán thách đấu:** Cho tứ giác $$ABCD$$ nội tiếp đường tròn $$(O)$$. $$P$$ là giao điểm của $$AC$$ và $$BD$$. Đường tròn qua ba điểm $$A, D, P$$ theo thứ tự cắt $$AB, DC$$ tại $$E, G$$. Đường tròn qua ba điểm $$B, C, P$$ theo thứ tự cắt $$AB, CD$$ tại $$F, H$$. Các điểm $$I, J, K, L$$ theo thứ tự là tâm đường tròn nội tiếp các tam giác $$ADE, BCF, CBH, DAG$$. Chứng minh rằng tứ giác $$IJKL$$ là hình chữ nhật.
- **Thời hạn:** Trước ngày 08.06.2018 theo dấu bưu điện.

### Kết quả: Trận đấu thứ một trăm năm mươi ba (TTT2 số 182)

Ta cần có hai bổ đề.

- **Bổ đề 1.** Cho tam giác $$ABC$$ với các đường cao $$AD, BE, CF$$. $$M, N, P, X, Y, Z$$ theo thứ tự là trung điểm của $$BC, CA, AB, HA, HB, HC$$. Khi đó $$D, E, F, M, N, P, X, Y, Z$$ cùng thuộc một đường tròn.

  Phép chứng minh bổ đề trên (đường tròn Euler) rất quen thuộc, bạn đọc tự chứng minh.

- **Bổ đề 2.** Cho tam giác $$ABC$$ nhọn, trực tâm $$H$$ với các đường cao $$AD$$ và $$BE$$. Điểm $$K$$ thuộc đoạn $$DE$$ sao cho $$DK = DH$$. Đường thẳng qua $$K$$ vuông góc với $$DE$$ cắt $$DA$$ tại $$I$$. Khi đó đường tròn đường kính $$BC$$ tiếp xúc với đường tròn tâm $$I$$ bán kính $$IK$$.

**Chứng minh.**

<figure class="ttt-figure">
  <img src="/public/ttt/184/figures/tran-dau-thu-154-fig1.svg" alt="Tam giác nhọn ABC với đường cao AD, BE, trực tâm H, nửa đường tròn đường kính BC tiếp xúc đường tròn (I, IK)">
</figure>

Gọi $$M$$ là trung điểm của $$BC$$; $$N$$ là hình chiếu của $$M$$ trên $$BE$$.

Ta có $$\triangle DKI \sim \triangle CEH$$; $$\triangle BHD \sim \triangle BCE$$. $$(1)$$

Từ đó, chú ý rằng $$DK = DH$$; $$BE < BC$$, theo bất đẳng thức AM-GM ta có

$$IK = \dfrac{IK}{HE} \cdot HE = \dfrac{DK}{CE} \cdot HE = \dfrac{DH}{EC} \cdot HE = \dfrac{BH}{BC} \cdot HE \le \dfrac{(BH + HE)^2}{4BC} = \dfrac{BE^2}{4BC} < \dfrac{BC^2}{4BC} = \dfrac{BC}{4} < \dfrac{BC}{2} = BM. \quad (2)$$

Vậy các điều kiện sau tương đương:

1. $$DH = DK$$ (đúng).
2. $$\dfrac{DH}{EC} = \dfrac{DK}{CE}$$ (vì $$(1)$$).
3. $$\dfrac{BH}{BC} = \dfrac{IK}{HE}$$.
4. $$EH \cdot BH = BC \cdot IK$$.
5. $$(EN - HN)(BN + HN) = BC \cdot IK$$.
6. $$(BN - HN)(BN + HN) = BC \cdot IK$$.
7. $$BN^2 - HN^2 = BC \cdot IK$$ (vì $$MN \perp HB$$).
8. $$BM^2 - HM^2 = BC \cdot IK$$ (vì $$\widehat{HDM} = 90^\circ$$).
9. $$BM^2 - HD^2 - MD^2 = BC \cdot IK$$ (vì $$KD = HD$$).
10. $$BM^2 - KD^2 - MD^2 = BC \cdot IK$$ (vì $$M$$ là trung điểm của $$BC$$).
11. $$BM^2 + (ID^2 - KD^2) - (MD^2 + ID^2) = 2BM \cdot IK$$ (vì $$\widehat{IKD} = \widehat{MDI} = 90^\circ$$).
12. $$BM^2 + IK^2 - MI^2 = 2BM \cdot IK$$.
13. $$BM^2 + IK^2 - 2BM \cdot IK = MI^2$$.
14. $$(BM - IK)^2 = MI^2$$ (vì $$(2)$$).
15. $$BM - IK = MI$$.
16. $$BM = MI + IK$$.
17. Đường tròn đường kính $$BC$$ tiếp xúc với đường tròn tâm $$I$$ bán kính $$IK$$.

**Trở lại giải bài toán thách đấu.**

Gọi $$Q$$ là giao điểm thứ hai của $$OP$$ và $$(O)$$; $$S$$ là giao điểm của $$PD$$ và $$QB$$; $$H$$ là giao điểm của $$PB$$ và $$QD$$; $$K$$ là tiếp điểm của $$(I)$$ và $$NB$$.

<figure class="ttt-figure">
  <img src="/public/ttt/184/figures/tran-dau-thu-154-fig2.svg" alt="Đường tròn (O) đường kính PQ, dây AB, các điểm D, S, H, N, M và đường tròn (I) tiếp xúc NB tại K">
</figure>

Dễ thấy $$H$$ là trực tâm của tam giác $$SPQ$$.

Do đó $$SH \perp PQ$$. $$(4)$$

Dễ thấy $$NI, PQ$$ theo thứ tự là phân giác trong và phân giác ngoài của $$\triangle BND$$.

Do đó $$NI \perp PQ$$. $$(5)$$

Dễ thấy $$\widehat{BOD} = 2\widehat{BAD} = \widehat{BND}$$.

Do đó tứ giác $$BDNO$$ nội tiếp.

Từ đó, chú ý rằng $$PB \perp SQ$$; $$QD \perp SP$$; $$OP = OQ$$. Theo bổ đề 1, suy ra $$SN \perp PQ$$. $$(6)$$

Từ $$(4)$$, $$(5)$$ và $$(6)$$ suy ra $$N, H, I$$ cùng thuộc một đường thẳng và đường thẳng đó vuông góc với $$PQ$$.

Do đó, theo bổ đề 2, $$NK = NH$$.

Từ đó, chú ý rằng $$NH \parallel MB$$ và $$\widehat{INK} = \widehat{IND} = \widehat{NAB} = \widehat{NBM}$$, suy ra $$\triangle IKN \sim \triangle NMA$$ nên có

$$\dfrac{PN}{PM} = \dfrac{HN}{BM} = \dfrac{NK}{AM} = \dfrac{IK}{NM} = \dfrac{r}{NM}.$$

Do đó

$$\dfrac{1}{r} = \dfrac{PM}{NM \cdot PN} = \dfrac{NM + NP}{NM \cdot NP} = \dfrac{1}{NM} + \dfrac{1}{NP}.$$

**Nhận xét.** Không có võ sĩ nào đăng quang trong trận đấu này, phần thưởng xin gác lại kì sau.

*NGUYỄN MINH HÀ*
