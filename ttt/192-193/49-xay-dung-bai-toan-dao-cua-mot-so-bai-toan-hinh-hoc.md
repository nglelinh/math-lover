---
layout: ttt_article
title: "Xây dựng bài toán đảo của một số bài toán hình học"
issue: "192-193"
section: "Khám phá"
author: "Trương Quang An (GV. Trường THCS Nghĩa Thắng, Tư Nghĩa, Quảng Ngãi)"
pages: "49-51"
order: 490
---

Sau khi giải xong một bài toán hình học, việc lật ngược vấn đề của bài toán đôi khi chưa được chú ý nhiều. Bài viết này giới thiệu tới bạn đọc bài toán đảo của hai bài toán hình học trong sách giáo khoa và sách bài tập toán lớp 9.

**Bài toán 1.** *(Bài 30 trang 116 SGK lớp 9 tập một).* Cho nửa đường tròn tâm $$O$$ có đường kính $$AB$$. Gọi $$Ax, By$$ là các tia vuông góc với $$AB$$ ($$Ax, By$$ và nửa đường tròn thuộc cùng một nửa mặt phẳng có bờ chứa $$AB$$). Qua điểm $$M$$ thuộc nửa đường tròn ($$M$$ khác $$A$$ và $$B$$), kẻ tiếp tuyến với đường tròn, cắt $$Ax, By$$ theo thứ tự tại $$C$$ và $$D$$. Chứng minh rằng

a) $$\widehat{COD} = 90^\circ$$;

b) $$AC + BD = CD$$.

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/xay-dung-bai-toan-dao-cua-mot-so-bai-toan-hinh-hoc-fig1.svg" alt="Nửa đường tròn đường kính AB, tiếp tuyến CD tại M cắt Ax, By tại C, D" />
  <figcaption>Hình vẽ minh họa Bài toán 1</figcaption>
</figure>

**Lời giải.**

a) Ta có $$CA$$ và $$CM$$ là hai tiếp tuyến của $$(O)$$ nên $$CO$$ là tia phân giác của $$\widehat{ACM}$$

$$
\Rightarrow \widehat{OCD} = \frac{\widehat{ACD}}{2}. \quad (1)
$$

Ta có $$DB$$ và $$DM$$ là hai tiếp tuyến của $$(O)$$ nên $$DO$$ là tia phân giác của $$\widehat{BDM}$$

$$
\Rightarrow \widehat{ODC} = \frac{\widehat{BDC}}{2}. \quad (2)
$$

Mà $$AC \perp AB; BD \perp AB \Rightarrow AC \parallel BD \Rightarrow \widehat{ACD} + \widehat{BDC} = 180^\circ$$. (3)

Từ (1), (2), (3) suy ra $$\widehat{OCD} + \widehat{ODC} = 90^\circ$$. Suy ra $$\widehat{COD} = 90^\circ$$.

b) Ta thấy $$AC$$ và $$BD$$ là hai tiếp tuyến của $$(O)$$.

Ta có $$CA$$ và $$CM$$ là hai tiếp tuyến của $$(O) \Rightarrow AC = CM$$.

Ta có $$DB$$ và $$DM$$ là hai tiếp tuyến của $$(O) \Rightarrow BD = DM$$.

Suy ra $$CD = CM + DM = AC + BD$$.

**Nhận xét.** *Nếu $$CD$$ là tiếp tuyến của nửa đường tròn đường kính $$AB$$ thì $$\widehat{COD} = 90^\circ$$ và $$CD = AC + BD$$. Ta đặt câu hỏi ngược lại nếu $$\widehat{COD} = 90^\circ$$ hoặc $$CD = AC + BD$$ thì $$CD$$ có phải là tiếp tuyến của nửa đường tròn tâm $$O$$ đường kính $$AB$$ không? Ta có hai bài toán đảo sau:*

**Bài toán 1.1.** Cho nửa đường tròn tâm $$O$$ có đường kính $$AB$$. Gọi $$Ax, By$$ là các tia vuông góc với $$AB$$ ($$Ax, By$$ và nửa đường tròn $$(O)$$ thuộc nửa mặt phẳng có bờ chứa $$AB$$). Trên tia $$Ax$$ lấy điểm $$C$$, trên tia $$By$$ lấy điểm $$D$$ sao cho $$\widehat{COD} = 90^\circ$$. Chứng minh rằng $$CD$$ là tiếp tuyến của $$(O)$$.

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/xay-dung-bai-toan-dao-cua-mot-so-bai-toan-hinh-hoc-fig2.svg" alt="Hình vẽ Bài toán 1.1 với OH vuông góc CD và trung điểm M của CD" />
  <figcaption>Hình vẽ minh họa Bài toán 1.1</figcaption>
</figure>

**Lời giải.** Kẻ $$OH \perp CD$$ ($$H \in CD$$).

Gọi $$M$$ là trung điểm của $$CD$$. Vì $$\triangle COD$$ vuông tại $$O$$ và có $$OM$$ là đường trung tuyến ứng với cạnh huyền nên $$MO = MD$$.

Suy ra $$\triangle DMO$$ cân tại $$M \Rightarrow \widehat{MDO} = \widehat{MOD}$$. (1)

Mặt khác $$AC \parallel BD$$ (cùng vuông góc với $$AB$$).

Ta lại có $$M$$ là trung điểm của $$CD$$, $$O$$ là trung điểm của $$AB$$ nên $$OM$$ là đường trung bình của hình thang $$ACDB$$.

Suy ra $$OM \parallel DB \Rightarrow \widehat{MOD} = \widehat{BDO}$$. (2)

Từ (1), (2) suy ra $$\widehat{ODH} = \widehat{ODB}$$.

Suy ra $$\triangle OHD = \triangle OBD$$ (cạnh huyền – góc nhọn).

$$\Rightarrow OH = OB = R \Rightarrow H \in (O)$$.

Ta có $$OH \perp CD$$ ($$H \in CD$$), $$H \in (O)$$ nên $$CD$$ là tiếp tuyến của đường tròn $$(O)$$.

**Bài toán 1.2.** Cho nửa đường tròn tâm $$O$$ có đường kính $$AB$$. Gọi $$Ax, By$$ là các tia vuông góc với $$AB$$ ($$Ax, By$$ và nửa đường tròn $$(O)$$ thuộc cùng nửa mặt phẳng có bờ chứa $$AB$$). Trên tia $$Ax$$ lấy điểm $$C$$, trên tia $$By$$ lấy điểm $$D$$, biết rằng $$AC + BD = CD$$. Chứng minh rằng $$CD$$ là tiếp tuyến của $$(O)$$.

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/xay-dung-bai-toan-dao-cua-mot-so-bai-toan-hinh-hoc-fig3.svg" alt="Hình vẽ Bài toán 1.2 với giao điểm M của CO và DB" />
  <figcaption>Hình vẽ minh họa Bài toán 1.2</figcaption>
</figure>

**Lời giải.** Kẻ $$OH \perp CD$$ ($$H \in CD$$).

Gọi $$M$$ là giao điểm của $$CO$$ và $$DB$$.

Ta thấy $$\triangle AOC = \triangle BOM$$ (g.c.g)

$$\Rightarrow OM = OC, AC = BM$$

$$\Rightarrow AC + BD = BM + BD = DM$$.

$$\Rightarrow \triangle DCM$$ cân tại $$D$$ có $$OM = OC$$

$$\Rightarrow DO$$ là tia phân giác của $$\widehat{CDM}$$.

Suy ra $$\triangle HDO = \triangle BDO$$ (cạnh huyền – góc nhọn) $$\Rightarrow HO = BO \Rightarrow H \in (O)$$.

Vậy $$CD$$ là tiếp tuyến của đường tròn $$(O)$$.

**Bài toán 2.** *(Bài 55 trang 135 sách bài tập lớp 9 tập 1).* Cho đường tròn $$(O, R)$$ và điểm $$A$$ nằm bên ngoài đường tròn. Kẻ các tiếp tuyến $$AB$$ và $$AC$$ đến đường tròn ($$B, C$$ là các tiếp điểm), biết rằng $$AB$$ vuông góc với $$AC$$. Gọi $$M$$ là điểm bất kì thuộc cung nhỏ $$BC$$. Qua $$M$$ kẻ tiếp tuyến với đường tròn, cắt $$AB$$ và $$AC$$ theo thứ tự tại $$D$$ và $$E$$.

a) Tứ giác $$ABOC$$ là hình gì?

b) Chứng minh rằng chu vi $$\triangle ADE = 2R$$.

c) Tính số đo góc $$DOE$$.

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/xay-dung-bai-toan-dao-cua-mot-so-bai-toan-hinh-hoc-fig4.svg" alt="Đường tròn (O, R), hình vuông ABOC, tiếp tuyến DE tại M cắt AB, AC tại D, E" />
  <figcaption>Hình vẽ minh họa Bài toán 2</figcaption>
</figure>

**Lời giải.**

a) Ta có $$\widehat{ABO} = \widehat{BOC} = \widehat{OCA} = 90^\circ$$ và $$OB = OC$$ nên tứ giác $$ABOC$$ là hình vuông.

b) Ta có $$DE = MD + ME = DB + EC$$.

Do đó chu vi tam giác $$ADE$$ bằng $$AD + AE + DE = AD + AE + DB + EC = AB + AC = 2R$$.

c) Ta có $$\widehat{DOM} = \frac{\widehat{BOM}}{2}, \widehat{EOM} = \frac{\widehat{COM}}{2}$$

$$
\Rightarrow \widehat{DOE} = \frac{\widehat{BOC}}{2} = \frac{90^\circ}{2} = 45^\circ.
$$

**Nhận xét.** *Từ bài toán trên, ta có bài toán đảo sau:*

**Bài toán 2.1.** Cho hình vuông $$OBAC$$, lấy điểm $$D$$ trên cạnh $$AB$$, điểm $$E$$ trên cạnh $$AC$$ sao cho chu vi tam giác $$ADE$$ bằng $$2AB$$. Chứng minh rằng $$DE$$ là tiếp tuyến của đường tròn tâm $$O$$ bán kính $$OB$$.

<figure class="ttt-figure">
  <img src="/public/ttt/192-193/figures/xay-dung-bai-toan-dao-cua-mot-so-bai-toan-hinh-hoc-fig5.svg" alt="Hình vuông OBAC, điểm F trên tia đối tia BA sao cho BF = CE, OM vuông góc DE" />
  <figcaption>Hình vẽ minh họa Bài toán 2.1</figcaption>
</figure>

**Lời giải.** Kẻ $$OM \perp DE$$ ($$M \in DE$$).

Chu vi tam giác $$ADE$$ bằng $$2AB$$ nên

$$
AD + AE + DE = 2(AD + DB) \Rightarrow DE = BD + EC.
$$

Trên tia đối của tia $$BA$$ lấy điểm $$F$$ sao cho $$BF = CE$$

$$\Rightarrow DE = BD + BF = DF$$.

Ta có $$\triangle OBF = \triangle OCE$$ (c.g.c) $$\Rightarrow OE = OF$$.

Xét $$\triangle ODF$$ và $$\triangle ODE$$ có: $$OF = OE$$, $$DF = DE$$, $$OD$$ chung

$$\Rightarrow \triangle ODF = \triangle ODE$$ (c.c.c) $$\Rightarrow \widehat{FDO} = \widehat{EDO}$$.

Suy ra $$\triangle OBD = \triangle OMD$$ (cạnh huyền – góc nhọn) $$\Rightarrow OB = OM$$.

Mà $$OM \perp DE \Rightarrow DE$$ là tiếp tuyến của đường tròn tâm $$O$$ bán kính $$OB$$.

### Các bài toán đảo từ bài toán 2 sau đây coi như bài tập vận dụng dành cho bạn đọc

**Bài 1.** Cho hình vuông $$OBAC$$, lấy điểm $$D$$ trên cạnh $$AB$$, điểm $$E$$ trên cạnh $$AC$$ sao cho $$\widehat{DOE} = 45^\circ$$. Chứng minh rằng $$DE$$ là tiếp tuyến của đường tròn tâm $$O$$ bán kính $$OB$$.

**Bài 2.** Cho hình vuông $$ABCD$$ có độ dài cạnh bằng $$a$$. Trên cạnh $$AB, BC$$ lần lượt lấy các điểm $$I$$ và $$M$$ sao cho chu vi tam giác $$IMB$$ bằng $$2a$$. Chứng minh rằng $$\widehat{IDM} = 45^\circ$$.

**Bài 3.** Cho hình vuông $$ABCD$$ có độ dài cạnh bằng $$a$$. Trên cạnh $$AB, BC$$ lần lượt lấy các điểm $$I$$ và $$M$$ sao cho $$\widehat{IDM} = 45^\circ$$. Chứng minh rằng chu vi tam giác $$IMB$$ bằng $$2a$$.
