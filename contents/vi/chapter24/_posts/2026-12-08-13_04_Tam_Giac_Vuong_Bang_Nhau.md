---
layout: post
title: "Các trường hợp bằng nhau của tam giác vuông"
chapter: '24'
order: 4
lang: vi
categories:
- chapter24
lesson_type: required
excerpt: "Bốn trường hợp bằng nhau của hai tam giác vuông: hai cạnh góc vuông, cạnh góc vuông - góc nhọn kề, cạnh huyền - góc nhọn và cạnh huyền - cạnh góc vuông."
---

Tam giác vuông vốn đã có sẵn một góc bằng $$90^\circ$$. Nhờ lợi thế đó, khi so sánh hai tam giác vuông, ta chỉ cần thêm **hai điều kiện** (thay vì ba) là đủ kết luận chúng bằng nhau — đặc biệt là trường hợp rất hay dùng: **cạnh huyền – cạnh góc vuông**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết và áp dụng $$4$$ trường hợp bằng nhau của hai tam giác vuông;
- phân biệt khi nào dùng **cạnh huyền – góc nhọn** và **cạnh huyền – cạnh góc vuông**;
- vận dụng tam giác vuông bằng nhau để chứng minh hai đoạn thẳng hoặc hai góc bằng nhau.

</div>

## Bài toán mở đầu

Khi dựng một cột cờ thẳng đứng vuông góc với mặt sân phẳng, người thợ buộc hai sợi dây cáp có chiều dài bằng nhau từ đỉnh cột kéo xuống đóng cọc ở hai phía sân. Khi đo lại khoảng cách từ chân cột cờ đến hai chiếc cọc, bác thợ nhận thấy hai khoảng cách này luôn bằng nhau dù không hề đo góc nghiêng của dây.

**Câu hỏi:** Tại sao hai tam giác vuông tạo bởi cột cờ và hai sợi dây cáp chắc chắn bằng nhau khi chỉ biết chung cạnh góc vuông và bằng nhau ở cạnh huyền — dù thoạt nhìn điều kiện này giống với "c.c.g"?

## Trực giác và Khám phá

Vì mọi tam giác vuông đều mang sẵn một góc $$90^\circ$$, ta tự động có một cặp góc bằng nhau ngay từ đầu. Nhờ vậy, các trường hợp tổng quát của bài trước lập tức được rút gọn chỉ còn $$2$$ điều kiện:
- Biết **hai cạnh góc vuông** chính là trường hợp **c.g.c** (vì góc $$90^\circ$$ nằm xen giữa hai cạnh góc vuông).
- Biết **một cạnh góc vuông và một góc nhọn kề** chính là trường hợp **g.c.g** (cạnh góc vuông kẹp giữa góc $$90^\circ$$ và góc nhọn kề).
- Biết **cạnh huyền và một góc nhọn**: vì hai góc nhọn của tam giác vuông có tổng bằng $$90^\circ$$, nên biết một góc nhọn là biết luôn góc nhọn còn lại — quay về ngay trường hợp **g.c.g** trên cạnh huyền!

Thế còn **cạnh huyền – cạnh góc vuông**? Ở bài trước ta biết bộ "cạnh – cạnh – góc" (c.c.g) nói chung bị sai vì cung tròn có thể cắt tia tại $$2$$ điểm. Nhưng khi góc cho trước bằng $$90^\circ$$, cung tròn tâm ở đỉnh góc nhọn với bán kính bằng cạnh huyền (luôn dài hơn cạnh góc vuông!) chỉ cắt tia vuông góc ở **đúng một điểm** về phía đang xét. Vì thế tam giác vuông được khoá chặt duy nhất!

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**Tổng hợp (Bốn trường hợp bằng nhau của hai tam giác vuông).** Xét hai tam giác vuông $$\triangle ABC$$ ($$\widehat{A} = 90^\circ$$) và $$\triangle A'B'C'$$ ($$\widehat{A'} = 90^\circ$$):

1. **Hai cạnh góc vuông** (suy ra từ c.g.c): $$AB = A'B'$$ và $$AC = A'C'$$.
2. **Cạnh góc vuông và góc nhọn kề** (suy ra từ g.c.g): $$AB = A'B'$$ và $$\widehat{B} = \widehat{B'}$$ (hoặc $$AC = A'C'$$ và $$\widehat{C} = \widehat{C'}$$).
3. **Cạnh huyền và góc nhọn** (suy ra từ g.c.g): $$BC = B'C'$$ và $$\widehat{B} = \widehat{B'}$$ (hoặc $$\widehat{C} = \widehat{C'}$$).
4. **Cạnh huyền và cạnh góc vuông** (đặc trưng riêng của tam giác vuông).
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Cạnh huyền – cạnh góc vuông).** Nếu **cạnh huyền** và **một cạnh góc vuông** của tam giác vuông này bằng cạnh huyền và một cạnh góc vuông của tam giác vuông kia thì hai tam giác vuông đó bằng nhau.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter24/13_04_tam_giac_vuong.svg' | relative_url }}" alt="Hai trường hợp bằng nhau của tam giác vuông" style="max-width:430px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Quên nêu rõ góc vuông:** Khi trình bày, luôn phải viết rõ $$\widehat{A} = \widehat{A'} = 90^\circ$$ trước khi áp dụng một trong bốn trường hợp của tam giác vuông.
2. **Ghép nhầm cạnh huyền với cạnh góc vuông:** Cạnh huyền luôn nằm đối diện góc $$90^\circ$$. Nếu cạnh huyền của tam giác này bằng cạnh góc vuông của tam giác kia thì hai tam giác **không** bằng nhau.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Cạnh huyền – cạnh góc vuông).** Cho $$\triangle ABC$$ có $$AB = AC$$, kẻ $$AH \perp BC$$ ($$H \in BC$$). Chứng minh $$\triangle AHB = \triangle AHC$$, từ đó suy ra $$H$$ là trung điểm $$BC$$ và $$AH$$ là tia phân giác của $$\widehat{BAC}$$.

**Lời giải.**
Xét hai tam giác vuông $$\triangle AHB$$ và $$\triangle AHC$$ ($$\widehat{AHB} = \widehat{AHC} = 90^\circ$$) có:
- $$AB = AC$$ (hai cạnh huyền bằng nhau, theo GT),
- $$AH$$ là cạnh góc vuông chung.

Suy ra $$\triangle AHB = \triangle AHC$$ (cạnh huyền – cạnh góc vuông).
Do đó:
- $$HB = HC$$ (hai cạnh tương ứng), tức $$H$$ là trung điểm của $$BC$$.
- $$\widehat{BAH} = \widehat{CAH}$$ (hai góc tương ứng), mà tia $$AH$$ nằm giữa $$AB, AC$$ nên $$AH$$ là tia phân giác của $$\widehat{BAC}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Cạnh huyền – góc nhọn).** Cho $$\triangle ABC$$ vuông tại $$A$$ có $$BC = 10\text{ cm}$$, $$\widehat{B} = 35^\circ$$ và $$\triangle DEF$$ vuông tại $$D$$ có $$EF = 10\text{ cm}$$, $$\widehat{F} = 55^\circ$$. Chứng minh $$\triangle ABC = \triangle DEF$$.

**Lời giải.**
Trong tam giác vuông $$\triangle ABC$$ ($$\widehat{A} = 90^\circ$$), hai góc nhọn phụ nhau nên:

$$\widehat{C} = 90^\circ - \widehat{B} = 90^\circ - 35^\circ = 55^\circ.$$

Xét hai tam giác vuông $$\triangle ABC$$ ($$\widehat{A} = 90^\circ$$) và $$\triangle DEF$$ ($$\widehat{D} = 90^\circ$$) có:
- $$BC = EF = 10\text{ cm}$$ (cạnh huyền),
- $$\widehat{C} = \widehat{F} = 55^\circ$$ (góc nhọn).

Suy ra $$\triangle ABC = \triangle DEF$$ (cạnh huyền – góc nhọn).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính chất đảo của tia phân giác).** Cho góc nhọn $$\widehat{xOy}$$ và điểm $$M$$ nằm bên trong góc đó. Kẻ $$MA \perp Ox$$ ($$A \in Ox$$) và $$MB \perp Oy$$ ($$B \in Oy$$). Biết $$MA = MB$$, chứng minh $$OM$$ là tia phân giác của $$\widehat{xOy}$$.

**Lời giải.**
Xét hai tam giác vuông $$\triangle OAM$$ ($$\widehat{OAM} = 90^\circ$$) và $$\triangle OBM$$ ($$\widehat{OBM} = 90^\circ$$) có:
- $$OM$$ là cạnh huyền chung,
- $$MA = MB$$ (cạnh góc vuông, theo GT).

Suy ra $$\triangle OAM = \triangle OBM$$ (cạnh huyền – cạnh góc vuông).
Do đó $$\widehat{AOM} = \widehat{BOM}$$ (hai góc tương ứng). Vì $$M$$ nằm trong $$\widehat{xOy}$$ nên $$OM$$ là tia phân giác của $$\widehat{xOy}$$.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter24/13_04_vd3_phan_giac_khoang_cach.svg' | relative_url }}" alt="Điểm M cách đều hai cạnh góc xOy nằm trên tia phân giác" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Kết hợp hai tam giác vuông).** Cho $$\triangle ABC$$ có $$AB = AC$$, kẻ $$BH \perp AC$$ ($$H \in AC$$) và $$CK \perp AB$$ ($$K \in AB$$). Chứng minh $$BH = CK$$ và $$AH = AK$$.

**Lời giải.**
Xét hai tam giác vuông $$\triangle ABH$$ ($$\widehat{AHB} = 90^\circ$$) và $$\triangle ACK$$ ($$\widehat{AKC} = 90^\circ$$) có:
- $$AB = AC$$ (cạnh huyền bằng nhau, theo GT),
- $$\widehat{A}$$ là góc nhọn chung.

Suy ra $$\triangle ABH = \triangle ACK$$ (cạnh huyền – góc nhọn).
Từ đó suy ra $$BH = CK$$ và $$AH = AK$$ (các cặp cạnh tương ứng).
</div>

## Ứng dụng

- **Dựng trụ đèn, tháp phát sóng và lều cắm trại:** Các dây neo bằng nhau kéo từ đỉnh cột xuống mặt đất tạo thành các tam giác vuông bằng nhau theo trường hợp **cạnh huyền – cạnh góc vuông**, giúp chân cọc đối xứng đều quanh chân cột và giữ cột thẳng đứng vững chắc.
- **Kiểm tra độ vuông góc trong xây dựng và cơ khí:** Các thước ê-ke đối xứng sử dụng hai tam giác vuông bằng nhau để căn chỉnh góc tường $$90^\circ$$ và sao chép kích thước chi tiết máy.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

1. Cho $$\triangle ABC$$ vuông tại $$A$$ và $$\triangle MNP$$ vuông tại $$M$$ có $$AB = MN = 6\text{ cm}$$, $$AC = MP = 8\text{ cm}$$, $$BC = 10\text{ cm}$$. Hai tam giác này bằng nhau theo trường hợp nào? Tính $$NP$$.
2. Cho $$\triangle DEF$$ vuông tại $$D$$ có $$\widehat{E} = 42^\circ$$ và $$\triangle HIK$$ vuông tại $$H$$ có $$EF = IK$$, $$\widehat{K} = 48^\circ$$. Chứng minh $$\triangle DEF = \triangle HIK$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Bằng nhau theo trường hợp **hai cạnh góc vuông** (c.g.c). Suy ra $$NP = BC = 10\text{ cm}$$.
2. Trong $$\triangle DEF$$, $$\widehat{F} = 90^\circ - 42^\circ = 48^\circ = \widehat{K}$$. Hai tam giác vuông $$\triangle DEF$$ và $$\triangle HIK$$ có $$EF = IK$$ và $$\widehat{F} = \widehat{K}$$, suy ra bằng nhau theo trường hợp **cạnh huyền – góc nhọn**.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa tam giác vuông bằng nhau cạnh huyền - cạnh góc vuông]({{ site.baseurl }}/public/images/chapter24/ex_13_04_right_congruent.svg)

1. Cho $$\triangle ABC$$ vuông tại $$A$$ có $$AB = 5\text{ cm}, BC = 13\text{ cm}$$ và $$\triangle DEF$$ vuông tại $$D$$ có $$DE = 5\text{ cm}, DF = 13\text{ cm}$$. Hai tam giác vuông này có bằng nhau không? Giải thích.
2. Tại sao nói trường hợp "hai cạnh góc vuông" thực chất là trường hợp "c.g.c", còn "cạnh huyền – góc nhọn" thực chất là trường hợp "g.c.g"?

<details markdown="1">
<summary>Đáp án</summary>

1. Không. Trong $$\triangle ABC$$, $$BC = 13\text{ cm}$$ là cạnh huyền; còn trong $$\triangle DEF$$, $$DF = 13\text{ cm}$$ là cạnh góc vuông (nên cạnh huyền $$EF > 13\text{ cm}$$). Hai cạnh huyền không bằng nhau.
2. Vì hai cạnh góc vuông kẹp giữa góc $$90^\circ$$ nên khớp ngay **c.g.c**. Còn khi biết cạnh huyền và một góc nhọn, ta tính được ngay góc nhọn thứ hai ($$90^\circ -$$ góc nhọn đã biết), do đó biết cạnh huyền và cả hai góc kề nó — chính là **g.c.g**.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Cho $$\triangle ABC$$ nhọn, các đường cao $$BD$$ ($$D \in AC$$) và $$CE$$ ($$E \in AB$$) cắt nhau tại $$H$$. Biết $$BD = CE$$. Chứng minh $$\triangle BCD = \triangle CBE$$, từ đó suy ra $$\widehat{ABC} = \widehat{ACB}$$.
2. Cho góc vuông $$\widehat{xOy}$$, điểm $$M$$ nằm trên tia phân giác của $$\widehat{xOy}$$. Kẻ $$MA \perp Ox$$ ($$A \in Ox$$) và $$MB \perp Oy$$ ($$B \in Oy$$). Chứng minh $$OA = OB = MA = MB$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Xét hai tam giác vuông $$\triangle BCD$$ ($$\widehat{BDC} = 90^\circ$$) và $$\triangle CBE$$ ($$\widehat{CEB} = 90^\circ$$) có: $$BC$$ là cạnh huyền chung, $$BD = CE$$ (GT). Suy ra $$\triangle BCD = \triangle CBE$$ (cạnh huyền – cạnh góc vuông). Do đó $$\widehat{DCB} = \widehat{EBC}$$ (hai góc tương ứng), hay $$\widehat{ACB} = \widehat{ABC}$$.
2. Xét hai tam giác vuông $$\triangle OAM$$ và $$\triangle OBM$$ có $$OM$$ là cạnh huyền chung và $$\widehat{AOM} = \widehat{BOM} = 45^\circ$$. Suy ra $$\triangle OAM = \triangle OBM$$ (cạnh huyền – góc nhọn), nên $$OA = OB$$ và $$MA = MB$$. Mặt khác $$\triangle OAM$$ vuông tại $$A$$ có $$\widehat{AOM} = 45^\circ$$ nên $$\widehat{AMO} = 45^\circ$$, suy ra $$OA = MA$$ (tam giác vuông cân). Vậy $$OA = OB = MA = MB$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Bảng dưới đây đối chiếu điều kiện **cạnh – cạnh – góc** ở tam giác thường và tam giác vuông. Hãy giải thích sự khác biệt ở hàng thứ hai và cho biết trường hợp nào của tam giác vuông chỉ cần kiểm tra đúng $$1$$ cạnh và $$1$$ góc nhọn.

| Loại tam giác | Tên điều kiện | Có bằng nhau không? |
| :--- | :--- | :--- |
| Tam giác nhọn bất kì | Hai cạnh và góc **không** xen giữa (c.c.g) | Không chắc chắn |
| Tam giác vuông | Cạnh huyền và cạnh góc vuông (góc vuông $$90^\circ$$ không xen giữa) | Luôn bằng nhau |
| Tam giác vuông | Cạnh góc vuông và góc nhọn kề | Luôn bằng nhau |

<details markdown="1">
<summary>Đáp án</summary>

Ở tam giác nhọn, cung tròn bán kính bằng cạnh đối diện góc nhọn có thể cắt tia tại hai điểm tạo ra một tam giác nhọn và một tam giác tù. Ở tam giác vuông, góc là $$90^\circ$$ nên điểm thứ hai nếu có sẽ nằm về tia đối của tia góc vuông (không tạo thành tam giác mới có góc $$90^\circ$$ tại đỉnh đó trên cùng một nửa cạnh).
Trường hợp chỉ cần kiểm tra $$1$$ cạnh và $$1$$ góc nhọn là **cạnh góc vuông – góc nhọn kề** hoặc **cạnh huyền – góc nhọn**.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu hai tam giác **tù** có cùng một góc tù $$\widehat{A} = \widehat{A'} = 120^\circ$$, cặp cạnh đối diện góc tù bằng nhau ($$BC = B'C'$$) và một cặp cạnh kề góc tù bằng nhau ($$AB = A'B'$$), liệu hai tam giác tù đó có bằng nhau không? Hãy thử vẽ bằng thước và compa để kiểm chứng.
2. Từ Ví dụ 1, em có nhận xét gì về mối liên hệ giữa tam giác vuông bằng nhau và tính đối xứng của một tam giác có hai cạnh bằng nhau?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho hai tam giác vuông $$\triangle MNP$$ ($$\widehat{M} = 90^\circ$$) và $$\triangle DEF$$ ($$\widehat{D} = 90^\circ$$) có $$NP = EF$$ và $$\widehat{N} = \widehat{E}$$. Hai tam giác vuông này bằng nhau theo trường hợp nào?

<details markdown="1">
<summary>Đáp án</summary>

Bằng nhau theo trường hợp **cạnh huyền – góc nhọn**.

</details>

**Bài tập 2 (Thông hiểu).** Cho góc nhọn $$\widehat{xOy}$$ và điểm $$M$$ nằm trên tia phân giác $$Oz$$. Kẻ $$MA \perp Ox$$ ($$A \in Ox$$) và $$MB \perp Oy$$ ($$B \in Oy$$). Chứng minh $$MA = MB$$.

<details markdown="1">
<summary>Đáp án</summary>

Xét hai tam giác vuông $$\triangle OAM$$ và $$\triangle OBM$$ ($$\widehat{A} = \widehat{B} = 90^\circ$$) có:
- $$OM$$ là cạnh huyền chung,
- $$\widehat{AOM} = \widehat{BOM}$$ ($$Oz$$ là tia phân giác).
Suy ra $$\triangle OAM = \triangle OBM$$ (cạnh huyền – góc nhọn), dẫn đến $$MA = MB$$.
*(Đây chính là tính chất điểm nằm trên tia phân giác cách đều hai cạnh của góc!)*

</details>

**Bài tập 3 (Vận dụng).** Cho $$\triangle ABC$$, kẻ $$BD \perp AC$$ và $$CE \perp AB$$ ($$D \in AC, E \in AB$$). Biết $$BD = CE$$. Chứng minh $$\triangle BDC = \triangle CEB$$.

<details markdown="1">
<summary>Đáp án</summary>

Xét hai tam giác vuông $$\triangle BDC$$ ($$\widehat{BDC} = 90^\circ$$) và $$\triangle CEB$$ ($$\widehat{CEB} = 90^\circ$$) có:
- $$BC$$ là cạnh huyền chung,
- $$BD = CE$$ (cạnh góc vuông, theo GT).
Suy ra $$\triangle BDC = \triangle CEB$$ (cạnh huyền – cạnh góc vuông).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhớ $$4$$ trường hợp bằng nhau của tam giác vuông: **hai cạnh góc vuông**, **cạnh góc vuông – góc nhọn kề**, **cạnh huyền – góc nhọn**, và **cạnh huyền – cạnh góc vuông**.
- Luôn chỉ rõ cặp góc $$90^\circ$$ khi xét hai tam giác vuông và đối chiếu đúng vị trí cạnh huyền.
</div>
