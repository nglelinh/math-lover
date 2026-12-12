---
layout: ttt_article
title: "Phân chia hình chữ nhật để ghép lại thành hình vuông"
slug: "22-phan-chia-hinh-chu-nhat-de-ghep-lai-thanh-hinh-vuong"
section: "Dành cho các nhà toán học nhỏ tuổi"
author: "TS. Nguyễn Việt Hải (Hà Nội)"
issue: 154
month: 12
year: 2015
magazine_pages: "22–23"
lang: vi
permalink: /ttt/154/22-phan-chia-hinh-chu-nhat-de-ghep-lai-thanh-hinh-vuong/
---

Trong thực tế nhiều khi ta phải cắt các tờ bìa hoặc tấm gỗ, tấm tôn,... hình chữ nhật ra nhiều mảnh để ghép lại thành một hình vuông. Xét bài toán đơn giản sau đây.

**Bài toán 1.** Hãy phân chia một hình chữ nhật với chiều dài $$b$$ gấp đôi chiều rộng $$a$$ ($$b = 2a$$) ra nhiều đa giác để ghép lại thành một hình vuông.

**Lời giải.** Kí hiệu hình bị chia ra là hình a, hình được ghép lại là hình b.

**Cách 1.** Xem hình 1a và hình 1b.

<figure class="ttt-figure"><img src="/public/ttt/154/figures/p22-fig1.svg" alt="Hình 1a và Hình 1b: phân chia hình chữ nhật 2a nhân a thành 4 tam giác vuông cân 1, 2, 3, 4 rồi ghép thành hình vuông"><figcaption>Hình 1a và Hình 1b: Cách 1 phân chia hình chữ nhật \(b = 2a\) thành 4 đa giác.</figcaption></figure>

**Cách 2.** Xem hình 2a và hình 2b.

<figure class="ttt-figure"><img src="/public/ttt/154/figures/p22-fig2.svg" alt="Hình 2a và Hình 2b: phân chia hình chữ nhật 2a nhân a thành 3 tam giác 1, 2, 3 rồi ghép thành hình vuông"><figcaption>Hình 2a và Hình 2b: Cách 2 phân chia hình chữ nhật \(b = 2a\) thành 3 đa giác.</figcaption></figure>

Cách 2 có số đa giác được phân chia ra là ít nhất (3 đa giác).

Ta xét bài toán tổng quát về phân chia đa giác thành các mảnh rồi ghép chúng thành hình mới.

**Bài toán phân chia và ghép hình đa giác** cần tuân theo một số điều kiện sau đây:

- Dựng được hình chính xác bằng thước thẳng và compa (không được đo bằng cm).
- Các hình được phân chia ra là các đa giác.
- Khi ghép tất cả các đa giác đã chia ra thì chỉ dịch chuyển hình áp với mặt phẳng mà không được lật mặt phải của hình (mặt nhìn thấy từ phía trên) thành mặt trái (mặt không nhìn thấy) sao cho các đa giác không chờm lên nhau.
- Cần chứng minh rằng hình tạo thành thỏa mãn dạng đề bài yêu cầu và diện tích của hình tạo thành bằng diện tích đa giác ban đầu.

**Khi giải bài toán phân chia và ghép hình** thường biện luận thêm một số điều sau:

- Có bao nhiêu cách giải khác nhau nếu không kể việc đổi chỗ các hình bằng nhau, không kể việc quay hình quanh tâm đến trùng với hình đó.
- Tìm cách giải với số đa giác được chia ra là ít nhất.

Bài toán phân chia và ghép hình tổng quát khá phức tạp, cách giải phụ thuộc hình dạng của các hình ban đầu. Hai định lí dưới đây chỉ ra cách phân chia một hình chữ nhật để ghép lại thành một hình vuông.

## Định lí 1

Cho hình chữ nhật chiều rộng $$a$$ và chiều dài $$b$$ với $$a < b < 4a$$ thì tồn tại cách phân chia hình chữ nhật đó ra thành 3 đa giác để ghép chúng lại thành một hình vuông.

**Chứng minh.** a) Cho hình chữ nhật $$ABCD$$ với chiều rộng $$AD = a$$ và chiều dài $$AB = b$$ với $$b < 4a$$ (hình 3).

<figure class="ttt-figure"><img src="/public/ttt/154/figures/p22-fig3.svg" alt="Hình 3: Nửa đường tròn đường kính FB, hình chữ nhật ABCD, hình vuông AEKH và hình vuông PBGQ với các giao điểm N, J, M, T"><figcaption>Hình 3: Cách dựng hình vuông \(AEKH\) và \(PBGQ\) từ hình chữ nhật \(ABCD\) với \(a &lt; b &lt; 4a\).</figcaption></figure>

Trên tia đối của tia $$AB$$ lấy điểm $$F$$ sao cho $$AF = a$$. Vẽ nửa đường tròn đường kính $$FB$$ trên nửa mặt phẳng chứa điểm $$D$$. Tia $$AD$$ cắt nửa đường tròn tại điểm $$E$$. Hai tam giác vuông $$ABE$$ và $$AEF$$ đồng dạng vì $$\widehat{ABE} = \widehat{AEF}$$ (hai góc nhọn có cặp cạnh tương ứng vuông góc), suy ra $$\dfrac{AB}{AE} = \dfrac{AE}{AF}$$, hay là $$AE^2 = AB \cdot AF = ab$$. Dựng hình vuông $$AEKH$$ với cạnh $$AE = c$$, diện tích là $$c^2 = ab$$. Do $$a < b$$ nên $$a^2 < ab = c^2 < b^2$$. Suy ra $$a < c < b$$, vì vậy $$AD < AE$$ và $$AH < AB$$. Gọi $$J$$ là giao điểm của hai đoạn thẳng $$DC$$ và $$HK$$ thì $$DJ = c$$ và $$HJ = a$$. Đoạn thẳng $$EB$$ cắt tia $$DC$$ và tia $$HK$$ theo thứ tự tại $$N$$ và $$M$$. Hai tam giác vuông $$ABE$$ và $$AHD$$ đồng dạng vì $$\dfrac{AB}{AE} = \dfrac{b}{c} = \dfrac{c}{a} = \dfrac{AH}{AD}$$, từ đó $$EB \parallel DH$$, suy ra $$HM = DE = c - a$$ và $$DN = HB = b - c$$.

Theo giả thiết $$b < 4a$$ nên $$c^2 = ab < 4a^2 \Rightarrow c < 2a \Rightarrow c - a < a$$, tức là $$HM < HJ$$, hay điểm $$M$$ nằm trong đoạn thẳng $$HJ$$. Tương tự $$b < 4a$$ nên $$b^2 < 4ab \Rightarrow b^2 < 4c^2 \Rightarrow b < 2c \Rightarrow b - c < c$$, tức là $$DN < DJ$$, hay điểm $$N$$ nằm trong đoạn thẳng $$DJ$$. Dễ thấy $$\triangle HBM = \triangle DNE$$. Ta có $$KM = KH - HM = c - (c - a) = a = CB$$ và $$NC = DC - DN = b - (b - c) = c = EK$$ nên $$\triangle BCN = \triangle MKE$$.

Ta phân chia hình chữ nhật $$ABCD$$ theo các đường thẳng $$BN$$ và $$HM$$ thành ba đa giác $$AHMND$$, $$BCN$$ và $$HBM$$, dịch chuyển $$\triangle BCN$$ và $$\triangle HBM$$ theo thứ tự đến vị trí $$\triangle MKE$$ và $$\triangle DNE$$ để ghép thành hình vuông $$AEKH$$.

**Cách khác:** Đường thẳng $$EK$$ cắt tia $$BC$$ tại điểm $$G$$, trên tia $$BA$$ lấy điểm $$P$$ sao cho $$BP = c$$. Dựng hình vuông $$PBGQ$$. Đoạn thẳng $$AG$$ cắt $$DC$$ và $$PQ$$ theo thứ tự tại $$J$$ và $$T$$. Ta phân chia hình chữ nhật $$ABCD$$ thành ba đa giác $$PBCJT$$, $$ADJ$$ và $$APT$$, dịch chuyển $$\triangle ADJ$$ và $$\triangle APT$$ theo thứ tự đến vị trí $$\triangle TQG$$ và $$\triangle JCG$$ để ghép thành hình vuông $$PBGQ$$. Chứng minh tương tự trên.

Với các hình chữ nhật có chiều rộng là $$a$$ và chiều dài là $$b = n^2 a$$ thì chỉ việc chia đôi hình theo chiều dài rồi ghép lại được hình vuông với cạnh là $$na$$. Chẳng hạn, $$b = 4a, b = 9a, b = 16a$$.

## Định lí 2

Cho hình chữ nhật chiều rộng $$a$$ và chiều dài $$b$$ với $$n^2 a < b < (n + 1)^2 a$$, trong đó $$n$$ là số nguyên dương, thì tồn tại cách phân chia hình chữ nhật đó thành $$n + 2$$ đa giác để ghép chúng lại thành một hình vuông.

**Chứng minh.** Cho hình chữ nhật $$ABCD$$ chiều rộng $$AD = a$$ và chiều dài $$AB = b$$. Gọi $$c$$ là cạnh hình vuông tạo thành thì $$c^2 = ab$$. Từ giả thiết $$n^2 a < b < (n + 1)^2 a$$ có $$n^2 a^2 < c^2 < (n + 1)^2 a^2$$ nên $$na < c < (n + 1)a$$. Từ $$n^2 ab < b^2 < (n + 1)^2 ab$$ ta có $$n^2 c^2 < b^2 < (n + 1)^2 c^2$$ nên $$nc < b < (n + 1)c$$. Chia hình chữ nhật ban đầu ra thành $$n$$ hình chữ nhật, trong đó có $$n - 1$$ hình chữ nhật chiều rộng $$a$$, chiều dài $$c$$ và một hình chữ nhật $$FBCE$$ chiều rộng $$BC = a$$ còn chiều dài $$FB = d = b - nc + c > c$$ và $$d = b - (n - 1)c < (n + 1)c - (n - 1)c = 2c$$. Theo định lí 1 ta chia hình chữ nhật $$FBCE$$ thành 3 đa giác $$EFM$$, $$ENQ$$ và $$MBCNQ$$ với $$AF = FM = CN = c$$, $$NQ \parallel CB$$, rồi ghép 3 đa giác đó với $$n - 1$$ hình chữ nhật chiều rộng $$a$$, chiều dài $$c$$ (tất cả là $$n + 2$$ đa giác) thành hình vuông $$AFKH$$ cạnh $$c$$ (hình 4a ứng với $$b = 5a$$).

Trong định lí 2 cho $$n = 1$$ ta có định lí 1.

**Bài toán 2.** Hãy phân chia một hình chữ nhật với chiều rộng bằng $$a$$ và chiều dài bằng $$b$$ ra làm nhiều đa giác để ghép lại thành một hình vuông khi $$b = 5a$$.

**Lời giải.**

**Cách 1.** Áp dụng định lí 2 ta có $$2^2 a < 5a < 3^2 a$$ nên phân chia ra 4 hình đa giác rồi ghép lại (hình 4a).

<figure class="ttt-figure"><img src="/public/ttt/154/figures/p23-fig1.svg" alt="Hình 4a: phân chia hình chữ nhật ABCD với b = 5a thành 4 đa giác 1, 2, 3, 4 để ghép thành hình vuông AFKH"><figcaption>Hình 4a: Cách 1 phân chia hình chữ nhật \(b = 5a\) thành 4 đa giác ghép thành hình vuông \(AFKH\).</figcaption></figure>

**Cách 2.** Phân chia ra 4 đa giác rồi ghép lại (hình 4b).

<figure class="ttt-figure"><img src="/public/ttt/154/figures/p23-fig2.svg" alt="Hình 4b: cách phân chia thứ hai cho hình chữ nhật ABCD với b = 5a thành 4 đa giác 1, 2, 3, 4 ghép thành hình vuông nghiêng"><figcaption>Hình 4b: Cách 2 phân chia hình chữ nhật \(b = 5a\) thành 4 đa giác.</figcaption></figure>

## Bài tập

**Bài 1.** Hãy phân chia một hình chữ nhật với chiều rộng bằng $$a$$ và chiều dài bằng $$b$$ ra làm nhiều đa giác để ghép lại thành một hình vuông trong mỗi trường hợp sau:

1) $$b = 7a$$;
2) $$b = 8a$$;
3) $$b = 11a$$;
4) $$b = 12a$$.

**Bài 2.** Cho hình chữ nhật $$ABCD$$ với $$AB = 9\text{ cm}$$, $$AD = 7\text{ cm}$$. Trên cạnh $$AB$$ lấy điểm $$E$$ sao cho $$AE = 1\text{ cm}$$. Cắt theo đoạn thẳng $$EC$$ rồi dịch chuyển các tam giác $$EBC$$ và $$KHC$$ theo thứ tự đến vị trí $$\triangle MNK$$ và $$\triangle MAE$$ để thành hình vuông $$MNHD$$ (hình 5). Cách ghép hình này có đúng không? Vì sao?

<figure class="ttt-figure"><img src="/public/ttt/154/figures/p23-fig3.svg" alt="Hình 5: hình chữ nhật ABCD cạnh 9 cm và 7 cm cắt theo đoạn EC và ghép thành hình vuông MNHD"><figcaption>Hình 5: Hình chữ nhật \(ABCD\) (\(AB = 9\text{ cm}, AD = 7\text{ cm}\)) và cách ghép thành hình vuông \(MNHD\).</figcaption></figure>
