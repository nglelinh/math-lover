---
layout: ttt_article
title: "Còn phân vân gì hay không?"
issue: "267"
order: 70
pages: "7"
section: "Sai ở đâu? Sửa cho đúng"
author: "Nguyễn Văn Tuấn (Trường THCS Văn Khê, Mê Linh, Hà Nội)"
permalink: /ttt/267/07-con-phan-van-gi-hay-khong/
---

**Bài toán.** Cho tứ giác $$ABCD$$ nội tiếp đường tròn $$(O)$$. Biết rằng $$\widehat{AOB} = 110^\circ$$, $$\widehat{BOC} = 40^\circ$$, $$\widehat{COD} = 60^\circ$$. Tính số đo các góc của tứ giác $$ABCD$$.

**Lời giải.**

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/07-con-phan-van-gi-hay-khong-fig1.svg" alt="Hình vẽ tứ giác ABCD nội tiếp đường tròn (O)" />
  <figcaption>Hình vẽ bài toán Còn phân vân gì hay không?</figcaption>
</figure>

Xét đường tròn $$(O)$$, ta có:

$$\widehat{BAD} = \widehat{BAC} + \widehat{CAD} = \frac{1}{2}(\widehat{BOC} + \widehat{COD}) = 50^\circ,$$

$$\widehat{ADC} = \widehat{ADB} + \widehat{BDC} = \frac{1}{2}(\widehat{AOB} + \widehat{BOC}) = 75^\circ.$$

Từ đó suy ra $$\widehat{ABC} = 180^\circ - \widehat{ADC} = 105^\circ$$, $$\widehat{BCD} = 180^\circ - \widehat{BAD} = 130^\circ$$.

Vậy số đo các góc của tứ giác $$ABCD$$ lần lượt là $$50^\circ, 105^\circ, 130^\circ, 75^\circ$$.

*Bạn còn phân vân gì về lời giải trên hay không?*

## Kết quả (TTT2 số 264+265): Bạn muốn nói thêm điều gì không?

**Phân tích.** Lời giải chỉ đúng khi tam giác $$ABC$$ có $$AB < AC$$. Đối với đề bài như vậy ta phải xét hết các trường hợp.

**Lời giải hoàn chỉnh.**

**TH 1.** Nếu $$AB < AC$$. Gọi $$I$$ là giao điểm của $$BF$$ và $$DE$$, $$K$$ là giao điểm của $$CE$$ và $$DF$$. Vì tứ giác $$AEDF$$ là hình vuông, theo định lí Thales ta có

$$\frac{FK}{FA} = \frac{FK}{AE} = \frac{CK}{CE} = \frac{CD}{CB} = \frac{AE}{AB} = \frac{AF}{AB},$$

suy ra các tam giác $$FAK$$ và $$ABF$$ đồng dạng nên $$\widehat{FAK} = \widehat{FBA}$$, dẫn đến $$AK \perp BF$$.

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/07-con-phan-van-gi-hay-khong-fig2.svg" alt="Hình vẽ Trường hợp 1: AB < AC" />
  <figcaption>Hình vẽ TH 1 (\(AB < AC\))</figcaption>
</figure>

Tương tự ta cũng có $$AI \perp CE$$.

Từ đó suy ra $$H$$ là trực tâm của tam giác $$AIK$$ nên $$AH \perp IK$$. (1)

Vì $$BE \parallel DF$$ nên theo định lí Thales ta có

$$\frac{IE}{ID} = \frac{EB}{EA} = \frac{DB}{DC} = \frac{KE}{KC},$$

suy ra $$IK \parallel DC$$. (2)

Từ (1) và (2) suy ra $$AH \perp BC$$.

Từ đó, $$M$$ là trực tâm của tam giác $$ABD$$, suy ra $$BM \perp AD$$, dẫn đến $$\widehat{ABM} = \widehat{ADE}$$ (cùng phụ với góc $$BAD$$).

Do đó các tam giác $$BEM$$ và $$DEA$$ đồng dạng, suy ra $$\widehat{EMB} = \widehat{EAD} = 45^\circ \Rightarrow \widehat{BMD} = 135^\circ$$.

**TH 2.** Nếu $$AB > AC$$, lúc này $$D$$ nằm giữa $$B$$ và $$M$$. Thực hiện lời giải như trường hợp 1 ta có $$\widehat{BMD} = 45^\circ$$.

<figure class="ttt-figure">
  <img src="/public/ttt/267/figures/07-con-phan-van-gi-hay-khong-fig3.svg" alt="Hình vẽ Trường hợp 2: AB > AC" />
  <figcaption>Hình vẽ TH 2 (\(AB > AC\))</figcaption>
</figure>

**TH 3.** $$AB = AC$$, lúc này điểm $$M$$ trùng với $$D$$, góc $$BMD$$ không xác định được.

**Nhận xét.** Kì này không có bạn nào chỉ ra lỗi sai và đưa ra lời giải đúng, phần thưởng đành gác lại cho kì sau.

**VI MẠNH TƯỜNG**
