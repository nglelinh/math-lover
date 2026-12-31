---
layout: ttt_article
title: "Phân chia nhiều hình chữ nhật để ghép lại thành hình vuông (Tiếp theo kì trước)"
slug: "22-phan-chia-nhieu-hinh-chu-nhat-de-ghep-lai-thanh-hinh-vuong"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "TS. Nguyễn Việt Hải"
issue: "155"
order: 220
pages: "22–23"
magazine_pages: "22–23"
month: 1
year: 2016
lang: vi
permalink: /ttt/155/22-phan-chia-nhieu-hinh-chu-nhat-de-ghep-lai-thanh-hinh-vuong/
---

*TS. NGUYỄN VIỆT HẢI (Hà Nội)*

*Bài này tiếp tục xét việc Phân chia nhiều hình chữ nhật để ghép lại thành hình vuông.*

**Định lí 3 (Bài toán Py-ta-go).** Tồn tại cách phân chia 2 hình vuông ra thành 5 đa giác để ghép chúng lại thành một hình vuông.

**Chứng minh.** Đặt hai hình vuông $$ABCD$$ và $$EFGH$$ cần chia sao cho điểm $$B$$ trùng điểm $$E$$, điểm $$B$$ nằm giữa hai điểm $$A$$ và $$F$$, tia $$BC$$ và tia $$EH$$ trùng nhau. Trên tia $$AB$$ lấy điểm $$P$$ sao cho $$AP = EF$$ thì $$AB = PF$$. Trên tia $$BC$$ lấy điểm $$Q$$ sao cho $$BQ = BC + CQ = BC + BH$$ thì $$HQ = BC$$. Dễ thấy $$\triangle DAP = \triangle PFG = \triangle QHG = \triangle DCQ$$ nên $$DP = PG = QG = DQ$$, $$\widehat{ADP} = \widehat{FPG} \Rightarrow \widehat{DPG} = 90^\circ$$ do đó $$DPGQ$$ là hình vuông (hình 6). Từ đó hai hình vuông $$ABCD$$ và $$EFGH$$ (giả sử $$AB > EF$$) được phân chia ra 5 đa giác $$DAP, DPMC, PBM, GHM, EFGM$$, rồi dịch chuyển các đa giác $$DAP, PBM, EFGM$$ theo thứ tự đến vị trí $$\triangle QHG, \triangle DNV, NCQV$$ để ghép thành hình vuông $$DPGQ$$.

<figure class="ttt-figure">
<img src="/public/ttt/155/figures/22-phan-chia-nhieu-hinh-chu-nhat-de-ghep-lai-thanh-hinh-vuong-fig1.svg" alt="Hình 6: Phân chia hai hình vuông ABCD và EFGH thành 5 đa giác để ghép thành hình vuông DPGQ">
<figcaption>Hình 6.</figcaption>
</figure>

**Cách khác:** Đặt hai hình vuông $$ABCD$$ và $$EFGH$$ cần chia sao cho điểm $$A$$ trùng với điểm $$F$$, điểm $$A$$ nằm giữa hai điểm $$E$$ và $$B$$, tia $$AD$$ và tia $$FG$$ trùng nhau. Trên tia $$EF$$ lấy điểm $$P$$ sao cho $$EP = AB$$ thì $$EA = PB$$. Dựng hình vuông $$HPCQ$$ thì $$S_{ABCD} + S_{EFGH} = S_{HPCQ}$$. Chứng minh tương tự. Chú ý rằng nếu hai hình vuông $$ABCD$$ và $$EFGH$$ bằng nhau thì cách này trùng với cách trong chứng minh định lí 3.

Trên hình 6 kẻ $$PJ$$ vuông góc với $$CD$$ tại $$J$$, kẻ $$GK$$ vuông góc với $$PJ$$ tại $$K$$ thì $$CJ = PB = CH$$ nên $$CHKJ$$ là hình vuông cạnh $$HC = d$$. Dễ thấy $$KG = HQ = CD = JP = d + b$$. Ta thấy bốn tam giác vuông bằng nhau: $$\triangle KPG = \triangle HGQ = \triangle CQD = \triangle JDP$$. Vậy $$DPGQ$$ là hình vuông được ghép từ hình vuông $$HCJK$$ cạnh $$d$$ và bốn tam giác vuông bằng nhau. Ghép từng cặp hình tam giác đó được hai hình chữ nhật $$PFGK$$ cạnh là $$b = FG$$ và $$d + b = PF = AB$$. Như vậy ta đã chứng minh được định lí 4 sau đây.

**Định lí 4.** Tồn tại cách phân chia một hình vuông cạnh $$d$$ và hai hình chữ nhật chiều rộng $$b$$, chiều dài $$a = b + d$$ ra thành 5 đa giác để ghép chúng lại thành một hình vuông với diện tích bằng $$c^2 = d^2 + 2b(d + b)$$.

Gọi $$c$$ là cạnh hình vuông lớn $$DPGQ$$ thì ta có $$c^2 = d^2 + 2b(d + b) = d^2 + 2db + b^2 + b^2 = (d + b)^2 + b^2 = a^2 + b^2$$, như vậy $$S_{DPGQ} = S_{ABCD} + S_{BFGH}$$ (hình 6), nhưng cách giải trong định lí 3 (chia thành 3 tam giác và 2 tứ giác) khác với cách giải trong định lí 4 (chia thành 1 hình vuông và 4 tam giác). Người ta đã thấy hình gồm một hình vuông cùng 4 tam giác vuông tạo thành một hình vuông lớn trên tấm đá vào khoảng năm 1000 trước Công nguyên do nhà toán học Ấn Độ Bhaskara tìm ra. Việc phân chia nhiều hình vuông quy về phân chia lần lượt hai hình vuông.

**Bài toán 3.** Hãy phân chia một hình chữ nhật với chiều rộng $$a$$ và chiều dài $$b$$ ra làm nhiều đa giác để ghép lại thành một hình vuông trong mỗi trường hợp sau đây:

1. $$b = 10a$$.
2. $$b = 13a$$.
3. $$b = 17a$$.
4. $$b = 20a$$.

**Lời giải.**

1. **Cách 1.** Áp dụng định lí 2 cho cách phân chia ra 5 đa giác.

   **Cách 2.** Nếu dùng định lí 4, từ $$10 = 2^2 + 2 \cdot 1 \cdot (1 + 2)$$ xét hình vuông cạnh $$2$$ và 2 hình chữ nhật kích thước $$1 \cdot 3 = 3$$ (hình 6) cho cách phân chia ra 5 đa giác.
2. Từ $$13 = 1^2 + 2 \cdot 2 \cdot (2 + 1)$$ xét hình vuông cạnh $$1$$ và 2 hình chữ nhật kích thước $$2 \cdot 3 = 6$$.
3. Từ $$17 = 3^2 + 2 \cdot 1 \cdot (1 + 3)$$ xét hình vuông cạnh $$3$$ và 2 hình chữ nhật kích thước $$1 \cdot 4 = 4$$.
4. Từ $$20 = 2^2 + 2 \cdot 2 \cdot (2 + 2)$$ xét hình vuông cạnh $$2$$ và 2 hình chữ nhật kích thước $$2 \cdot 4 = 8$$.

Việc vẽ các hình này dành cho bạn đọc.

Dựa vào 4 định lí trên, kết hợp với việc xét các hình bằng nhau, ta có nhiều cách khác nhau *phân chia hai hình vuông ra các đa giác để ghép lại thành một hình vuông*, xin giới thiệu một số cách mà số đa giác được phân chia ra không quá 5, việc chứng minh xin dành cho bạn đọc.

**Cách 1.** Hình 6 trong chứng minh định lí 3.

**Cách 2.** Dựng hình vuông như đã nói trong chứng minh định lí 4.

**Cách 3.** Hình 7. Đặt hai hình vuông $$ABCD$$ và $$EFGH$$ ($$AB > EF$$) sao cho điểm $$F$$ là tâm của hình vuông $$ABCD$$, đồng thời $$EF \parallel AB$$. Giả sử hình vuông $$EFGH$$ nằm trên nửa mặt phẳng chứa điểm $$D$$ bờ $$AF$$. Trên cạnh $$BC$$ lấy điểm $$M$$ sao cho $$BM = FG$$, trên tia $$CD$$ lấy các điểm $$P, Q$$ sao cho $$CQ = FE$$ và $$CP = CQ + QP = FE + AB$$. Dựng hình vuông $$PAMN$$. Dựng đường thẳng đi qua $$F$$, cắt $$AD, BC$$ tương ứng tại $$J, K$$ sao cho $$JK \parallel AM$$. Dựng đường thẳng đi qua $$F$$, cắt $$AB, CD$$ tương ứng tại $$T, S$$ sao cho $$TS \parallel AP$$. Các đường thẳng $$GF, HG, EH, FE$$ cắt $$AM, MN, NP, PA$$ tương ứng tại $$X, Y, U, V$$ thì các điểm này theo thứ tự là trung điểm của $$AM, MN, NP, PA$$. Dễ thấy các tam giác $$ABM, PQN, ADP$$ bằng nhau, các đa giác $$FJAT, FTBK, FKCS, FSDJ$$ theo thứ tự bằng các đa giác $$NUHY, PVEU, AXFV, MYGX$$. Chuyển các đa giác $$FJAT, FTBK, FKCS, FSDJ$$ theo thứ tự đến chỗ $$NUHY, PVEU, AXFV, MYGX$$, lúc đó $$S_{AMNP} = S_{ABCD} + S_{EFGH}$$.

<figure class="ttt-figure">
<img src="/public/ttt/155/figures/22-phan-chia-nhieu-hinh-chu-nhat-de-ghep-lai-thanh-hinh-vuong-fig2.svg" alt="Hình 7: Cách 3 phân chia hai hình vuông ABCD và EFGH ghép thành hình vuông PAMN">
<figcaption>Hình 7.</figcaption>
</figure>

**Cách 4.** Hình 8. Đặt hai hình vuông $$ABCD$$ và $$EFGH$$ ($$AB > EF$$) sao cho điểm $$B$$ trùng với điểm $$E$$, điểm $$B$$ nằm giữa hai điểm $$A$$ và $$F$$, tia $$BC$$ và tia $$EH$$ trùng nhau. Trên tia $$AB$$ lấy điểm $$P$$ sao cho $$AP = EF$$ thì $$AB = PF$$, trên tia $$BC$$ lấy điểm $$Q$$ sao cho $$BQ = BC + CQ = BC + BH$$ thì $$HQ = BC$$. Trong nửa mặt phẳng bờ $$AB$$ không chứa điểm $$C$$ lấy điểm $$V$$ sao cho $$\triangle PVF = \triangle APD$$. Đường thẳng $$FV$$ cắt $$DP$$ tại $$M$$ và cắt $$QG$$ tại $$N$$. Đường thẳng qua $$C$$ và song song với $$FV$$ cắt $$AD, DP, QG$$ tương ứng tại $$S, K, J$$. Dễ thấy các tam giác $$APD, PVF, HGQ, DSC$$ bằng nhau, các tam giác $$KDS, JQC, MPV, NGF$$ bằng nhau, suy ra $$MNJK$$ là hình vuông. Ta chuyển các đa giác $$KDS, CDK, APKS$$ theo thứ tự đến chỗ $$\triangle NGF, \triangle FPM$$ và $$HGJC$$, lúc đó $$S_{MNJK} = S_{ABCD} + S_{EFGH}$$.

<figure class="ttt-figure">
<img src="/public/ttt/155/figures/22-phan-chia-nhieu-hinh-chu-nhat-de-ghep-lai-thanh-hinh-vuong-fig3.svg" alt="Hình 8: Cách 4 phân chia hai hình vuông ABCD và EFGH ghép thành hình vuông MNJK">
<figcaption>Hình 8.</figcaption>
</figure>

### Bài tập

**Bài 3.** Cho một hình chữ nhật với chiều rộng bằng $$2a$$, chiều dài bằng $$b = 3a$$ và một hình vuông diện tích bằng $$2a^2$$. Hãy phân chia hai hình đó ra làm nhiều đa giác để ghép lại thành một hình vuông.

**Bài 4.** Cho một hình chữ nhật với chiều rộng bằng $$2a$$, chiều dài bằng $$b = 3a$$ và một hình vuông diện tích bằng $$a^2$$. Hãy phân chia hai hình đó ra làm nhiều đa giác để ghép lại thành một hình vuông.
