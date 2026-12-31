---
layout: ttt_article
title: "Tìm hiểu thêm về tính chất ba đường trung tuyến của một tam giác"
issue: "268"
section: "Học ra sao?"
author: "Nguyễn Viết Chương"
pages: "22-23"
order: 220
permalink: /ttt/268/22-hoc-ra-sao-tim-hieu-them-ve-tinh-chat-ba-duong-trung-tuyen/
---

*NGUYỄN VIẾT CHƯƠNG (TP. Hà Tĩnh, Hà Tĩnh)*

Tính chất ba đường trung tuyến của một tam giác phát biểu như sau: *"Ba đường trung tuyến của một tam giác cùng đi qua một điểm. Điểm đó cách mỗi đỉnh một khoảng bằng $$\dfrac{2}{3}$$ độ dài đường trung tuyến đi qua đỉnh ấy".*

**Chứng minh.** Gọi $$G$$ là giao điểm các đường trung tuyến $$BE, CF$$ của tam giác $$ABC$$. Đường thẳng $$AG$$ cắt $$BC$$ ở điểm $$D_1$$. Kí hiệu $$S_{ABC}$$ là diện tích của tam giác $$ABC$$.

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/tim-hieu-them-ba-duong-trung-tuyen-fig1.svg" alt="Tam giác ABC với ba đường trung tuyến AD, BE, CF đồng quy tại G và tam giác DEF">
  <figcaption>Ba đường trung tuyến \(AD, BE, CF\) đồng quy tại trọng tâm \(G\).</figcaption>
</figure>

Vì $$E$$ là trung điểm của $$AC$$ nên $$S_{ABE} = S_{CBE}$$ và $$S_{AGE} = S_{CGE}$$, suy ra $$S_{AGB} = S_{CGB}$$.

Tương tự, $$S_{AGC} = S_{CGB}$$.

Suy ra $$S_{AGB} = S_{AGC}$$ nên hai đường cao kẻ từ $$B$$ và $$C$$ xuống đường thẳng $$AG$$ bằng nhau, dẫn đến $$S_{BGD_1} = S_{CGD_1}$$, mà hai tam giác này có chung đường cao hạ từ $$G$$ xuống $$BC$$ nên $$D_1$$ là trung điểm của $$BC$$, suy ra $$D_1$$ trùng với $$D$$. Chứng tỏ $$AD, BE, CF$$ đồng quy.

Lại do $$S_{ABD} = S_{CBF}$$ nên $$S_{AGF} = S_{CGD}$$, mà $$S_{AGF} = S_{BGF}$$ nên $$S_{BGF} = S_{CGD} = \dfrac{1}{2} S_{BGC}$$, dẫn đến $$FG = \dfrac{1}{2} CG$$, suy ra $$\dfrac{CG}{CF} = \dfrac{2}{3}$$.

Tương tự, cũng có $$\dfrac{AG}{AD} = \dfrac{BG}{BE} = \dfrac{2}{3}$$.

Giờ ta nối các điểm $$D, E, F$$ lại với nhau tạo thành tam giác $$DEF$$. Dễ dàng chứng minh được $$S_{DGE} = S_{EGF} = S_{FGD} = \dfrac{1}{12} S_{ABC}$$. Chứng tỏ $$G$$ cũng là trọng tâm của tam giác $$DEF$$.

Ta tiếp tục lấy các điểm $$M, N, P$$ theo thứ tự nằm trên các cạnh $$BC, CA, AB$$ sao cho $$\dfrac{MB}{BC} = \dfrac{NC}{CA} = \dfrac{PA}{AB} = k$$ (với $$k$$ là số thực dương bất kì nhỏ hơn $$1$$) thì liệu $$AM, BN, CP$$ có còn đồng quy nữa hay không?

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/tim-hieu-them-ba-duong-trung-tuyen-fig2.svg" alt="Các đoạn AM, BN, CP cắt nhau tạo thành tam giác XYZ">
  <figcaption>Các đoạn thẳng \(AM, BN, CP\) cắt nhau tại \(X, Y, Z\) khi \(0 &lt; k &lt; \frac{1}{2}\).</figcaption>
</figure>

Xét $$0 < k < \dfrac{1}{2}$$ và gọi $$X, Y, Z$$ theo thứ tự là giao điểm của các cặp đoạn thẳng $$(CP, AM)$$, $$(AM, BN)$$, $$(BN, CP)$$. Khi đó các điểm $$X, Y, Z$$ lần lượt nằm trong các tam giác $$AGF, BGD, CGE$$ nên không thể trùng nhau. Điều đó có nghĩa là $$AM, BN, CP$$ không đồng quy. Tương tự với $$\dfrac{1}{2} < k < 1$$ thì $$AM, BN, CP$$ không đồng quy. Còn khi $$k = \dfrac{1}{2}$$ thì rõ ràng $$X, Y, Z$$ trùng nhau tại điểm $$G$$.

Với cách chọn điểm $$M, N, P$$ ở trên, liệu $$G$$ có là trọng tâm của tam giác $$MNP$$ hay không? Điều này sẽ đúng nếu ta chứng minh được $$S_{PGN} = S_{NGM} = S_{MGP}$$.

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/tim-hieu-them-ba-duong-trung-tuyen-fig3.svg" alt="Tam giác MNP có chung trọng tâm G với tam giác ABC">
  <figcaption>Trọng tâm \(G\) của tam giác \(ABC\) cũng là trọng tâm của tam giác \(MNP\).</figcaption>
</figure>

Ta có

$$S_{AGP} = \frac{AP}{AB} S_{AGB} = \frac{k}{3} S_{ABC}.$$

$$S_{AGN} = \frac{AN}{AC} S_{AGC} = \frac{1 - k}{3} S_{ABC}.$$

$$S_{APN} = \frac{AN}{AC} S_{APC} = \frac{AN}{AC} \cdot \frac{AP}{AB} S_{ABC} = (1 - k)k S_{ABC}.$$

Do đó

$$S_{PGN} = S_{AGP} + S_{AGN} - S_{APN} = \left(k^2 - k + \frac{1}{3}\right) S_{ABC}.$$

Chứng minh tương tự ta cũng có

$$S_{NGM} = S_{MGP} = \left(k^2 - k + \frac{1}{3}\right) S_{ABC}.$$

Điều đó có nghĩa rằng điểm $$G$$ là trọng tâm của tam giác $$MNP$$.

Ta tiếp tục suy đoán xem điểm $$G$$ có là trọng tâm của tam giác $$XYZ$$ không? Điều này sẽ đúng nếu như ta chứng minh được $$S_{XGY} = S_{YGZ} = S_{ZGX}$$.

Xét trường hợp $$0 < k < \dfrac{1}{2}$$ (trường hợp $$\dfrac{1}{2} < k < 1$$ làm tương tự).

<figure class="ttt-figure">
  <img src="/public/ttt/268/figures/tim-hieu-them-ba-duong-trung-tuyen-fig4.svg" alt="Tam giác XYZ có trọng tâm G">
  <figcaption>Chứng minh \(G\) là trọng tâm của tam giác \(XYZ\).</figcaption>
</figure>

Ta có

$$S_{XGY} = \frac{XY}{AY} S_{AGY} = \left(1 - \frac{AX}{AY}\right) \frac{AY}{AM} S_{AGM} = \left(1 - \frac{AX}{AY}\right) \frac{AY}{AM} \cdot \frac{AG}{AD} S_{AMD}.$$

Áp dụng định lí Menelaus cho tam giác $$AMB$$ với cát tuyến $$PXC$$, ta có

$$\frac{XA}{XM} \cdot \frac{CM}{CB} \cdot \frac{PB}{PA} = 1,$$

suy ra $$\dfrac{XA}{XM} = \dfrac{CB}{CM} \cdot \dfrac{PA}{PB} = \dfrac{1}{1 - k} \cdot \dfrac{k}{1 - k} = \dfrac{k}{(1 - k)^2}$$, suy ra

$$\frac{AX}{AM} = \frac{k}{k^2 - k + 1}. \quad (1)$$

Áp dụng định lí Menelaus cho tam giác $$AMC$$ với cát tuyến $$NYB$$, ta có

$$\frac{YA}{YM} \cdot \frac{BM}{BC} \cdot \frac{NC}{NA} = 1,$$

suy ra $$\dfrac{YA}{YM} = \dfrac{BC}{BM} \cdot \dfrac{NA}{NC} = \dfrac{1}{k} \cdot \dfrac{1 - k}{k} = \dfrac{1 - k}{k^2}$$, suy ra

$$\frac{AY}{AM} = \frac{1 - k}{k^2 - k + 1}. \quad (2)$$

Từ $$(1)$$, $$(2)$$ ta có $$\dfrac{AX}{AY} = \dfrac{k}{1 - k}$$.

Lại có

$$S_{AMD} = \frac{MD}{BC} S_{ABC} = \frac{BD - BM}{BC} S_{ABC} = \left(\frac{1}{2} - k\right) S_{ABC} = \frac{1 - 2k}{2} S_{ABC}.$$

Do đó

$$S_{XGY} = \left(1 - \frac{k}{1 - k}\right) \frac{1 - k}{k^2 - k + 1} \cdot \frac{2}{3} \cdot \frac{1 - 2k}{2} S_{ABC} = \frac{(1 - 2k)^2}{3(k^2 - k + 1)} S_{ABC}.$$

Tương tự ta cũng có

$$S_{YGZ} = S_{ZGX} = \frac{(1 - 2k)^2}{3(k^2 - k + 1)} S_{ABC}.$$

Điều đó chứng tỏ điểm $$G$$ là trọng tâm của tam giác $$XYZ$$.

Tới đây, đã dừng lại được chưa, còn vấn đề gì cần bàn nữa không? Rõ ràng ta mới chỉ xét $$M, N, P$$ nằm trên các cạnh, nếu như chúng nằm trên các đường thẳng chứa cạnh mà vẫn thỏa mãn $$\dfrac{MB}{BC} = \dfrac{NC}{CA} = \dfrac{PA}{AB}$$ thì sao, các bạn hãy đặt bút tiếp sức cho tôi nhé, biết đâu các bạn lại tìm ra nhiều điều thú vị hơn.
