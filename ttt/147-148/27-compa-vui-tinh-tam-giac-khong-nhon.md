---
layout: ttt_article
title: "Compa vui tính: Tam giác không nhọn & Kết quả Lớn hơn, nhỏ hơn"
issue: "147-148"
order: 270
pages: "27"
section: "Compa vui tính"
author: "Trần Anh Tuấn; Anh Com Pa"
---

## Kì này: TAM GIÁC KHÔNG NHỌN

**Bài toán.** Cho bốn điểm $$A, B, C$$ và $$D$$ sao cho không có ba điểm nào thẳng hàng. Chứng minh rằng luôn tìm được một tam giác vuông hoặc tù có đỉnh là ba trong bốn điểm trên.

*TRẦN ANH TUẤN (GV. THCS Phú Phúc, Lý Nhân, Hà Nam)*

## Kết quả: LỚN HƠN, NHỎ HƠN (TTT2 số 145)

<figure class="ttt-figure">
  <img src="/public/ttt/147-148/figures/compa-vui-tinh-tam-giac-khong-nhon-fig1.svg" alt="Hình vẽ minh họa Kết quả Lớn hơn, nhỏ hơn: tam giác ABC vuông tại A, đường cao AH và tâm nội tiếp I"/>
  <figcaption>Hình vẽ minh họa Kết quả Lớn hơn, nhỏ hơn</figcaption>
</figure>

Ta có $$2S_{ABC} = 2(S_{IBC} + S_{IAB} + S_{IAC})$$

$$\Rightarrow AH \cdot BC = IK \cdot BC + IK \cdot AB + IK \cdot AC$$

$$\Rightarrow \frac{AH}{IK} = \frac{BC + AB + AC}{BC} = 1 + \frac{AB + AC}{BC}.$$

Theo bất đẳng thức tam giác, ta có

$$AB + AC > BC \Rightarrow \frac{AH}{IK} = 1 + \frac{AB + AC}{BC} > 2. \quad (1)$$

Mặt khác, vì $$\triangle ABC$$ vuông tại $$A$$ nên $$AB < BC$$ và $$AC < BC \Rightarrow AB + AC < 2BC$$

$$\Rightarrow \frac{AH}{IK} = 1 + \frac{AB + AC}{BC} < 3. \quad (2)$$

Từ (1) và (2) suy ra $$2IK < AH < 3IK$$.

Vậy bạn Vui đã nói đúng.

**Nhận xét.** Ta có thể làm mạnh hơn bất đẳng thức (2) như sau:

Vì $$(AB - AC)^2 \ge 0$$ nên $$AB^2 + AC^2 \ge 2AB \cdot AC$$. Suy ra $$2(AB^2 + AC^2) \ge AB^2 + AC^2 + 2AB \cdot AC$$ hay $$2BC^2 \ge (AB + AC)^2$$.

Từ đó

$$\frac{AH}{IK} = 1 + \frac{AB + AC}{BC} \le 1 + \sqrt{2}.$$

Các bạn sau giải tốt có lập luận chặt chẽ, ngắn gọn: *Vương Tiến Đạt*, 9B, THCS Nguyễn Thượng Hiền, Ứng Hòa; *Tạ Lê Ngọc Sáng*, 8A, THPT chuyên Hà Nội – Amsterdam, Cầu Giấy, **Hà Nội**; *Nguyễn Thế Hà*, 8A1, THCS Yên Phong, Yên Phong, **Bắc Ninh**; *Phan Xuân Đạt*, 9C, THCS Hoàng Xuân Hãn, Đức Thọ, **Hà Tĩnh**; *Từ Quang Bình*, 8B8, THCS Đà Nẵng, Ngô Quyền, **Hải Phòng**.

Các bạn sau cũng được khen kì này: *Nguyễn Quang Hà*, 8A, THCS Đặng Thai Mai, TP. Vinh, **Nghệ An**; *Kim Thị Hồng Lĩnh*, 8E1; *Tạ Nam Khánh*, 7E1, THCS Vĩnh Tường, Vĩnh Tường, **Vĩnh Phúc**; *Phùng Quang Minh*, 8A1, THCS Hồng Bàng, Hồng Bàng, **Hải Phòng**; *Nguyễn Văn Thanh Sơn*, 7/1, THCS Nguyễn Khuyến, Hải Châu, **Đà Nẵng**.

*ANH COM PA*
