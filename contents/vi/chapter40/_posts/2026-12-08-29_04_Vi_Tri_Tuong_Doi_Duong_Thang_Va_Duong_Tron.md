---
layout: post
title: "Vị trí tương đối của đường thẳng và đường tròn"
chapter: '40'
order: 4
lang: vi
categories:
- chapter40
lesson_type: required
excerpt: "Ba vị trí tương đối giữa đường thẳng và đường tròn, dấu hiệu nhận biết tiếp tuyến và tính chất hai tiếp tuyến cắt nhau."
---

Một bánh xe hình tròn chạm mặt đường tại **đúng một điểm** — mặt đường chính là **tiếp tuyến** của bánh xe, và bán kính nối tâm bánh xe tới điểm chạm luôn vuông góc với mặt đường. Khi đường thẳng dịch gần vào tâm hơn thì trở thành **cát tuyến** cắt tại hai điểm, còn dịch ra xa hơn thì không chạm vào đường tròn nữa.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết $$3$$ vị trí tương đối của đường thẳng và đường tròn dựa vào khoảng cách $$d$$ từ tâm đến đường thẳng so với bán kính $$R$$;
- vận dụng **tính chất** và **dấu hiệu nhận biết tiếp tuyến** để chứng minh một đường thẳng là tiếp tuyến của đường tròn;
- chứng minh và áp dụng **tính chất của hai tiếp tuyến cắt nhau**.

</div>

## Bài toán mở đầu

Khi mài dao hoặc tiện kim loại trên đá mài quay tròn, tia lửa luôn bắn ra theo một đường thẳng tiếp xúc sát với mép đá mài chứ không bay hướng thẳng về tâm. Tương tự, khi quay một viên đá buộc vào dây theo vòng tròn rồi bất ngờ buông tay, viên đá lập tức bay vút đi theo phương vuông góc với sợi dây tại đúng thời điểm buông.

**Câu hỏi:** Tại sao phương của tia lửa hay phương bay của viên đá tại điểm rời vòng tròn luôn **vuông góc** với bán kính đi qua điểm đó? Và nếu từ một điểm $$M$$ nằm ngoài đường tròn, ta căng hai sợi dây chạm sát hai bên mép đường tròn, độ dài hai đoạn dây từ $$M$$ tới hai điểm chạm có bằng nhau không?

## Trực giác và Khám phá

Hãy tưởng tượng đường tròn $$(O; R)$$ đứng yên, còn một đường thẳng $$a$$ dịch chuyển từ rất xa tiến dần về phía tâm $$O$$. Gọi $$H$$ là hình chiếu vuông góc của $$O$$ trên $$a$$, thì $$d = OH$$ chính là khoảng cách từ tâm $$O$$ đến đường thẳng $$a$$:

1. **Khi $$d > R$$:** Mọi điểm trên đường thẳng $$a$$ đều cách $$O$$ ít nhất một khoảng $$OH = d > R$$, nên **không có điểm nào** nằm trên đường tròn. Đường thẳng và đường tròn **không giao nhau**.
2. **Khi $$d = R$$:** Đúng một điểm duy nhất là chân đường vuông góc $$H$$ cách $$O$$ bằng $$R$$, còn mọi điểm khác $$M \neq H$$ trên $$a$$ đều là cạnh huyền của tam giác vuông $$OHM$$ nên $$OM > OH = R$$ (nằm ngoài đường tròn). Vì vậy đường thẳng và đường tròn **tiếp xúc nhau** tại $$H$$, và $$a \perp OH$$ ngay lập tức!
3. **Khi $$d < R$$:** Đường thẳng $$a$$ cắt sâu vào bên trong đường tròn, tạo thành **hai giao điểm** đối xứng nhau qua $$H$$. Lúc này $$a$$ gọi là **cát tuyến**.

Hãy bấm **Tạm dừng / Chạy tự động** hoặc kéo thanh trượt khoảng cách $$d$$ dưới đây để thấy đường thẳng chuyển mượt từ **cát tuyến** ($$2$$ giao điểm) qua trạng thái **tiếp tuyến** ($$d = R$$, màu đỏ) rồi rời ra ngoài:

{% include interactive-frame.html path="interactives/chapter40/circle-chords-tangents.html" title="Minh hoạ: Vị trí tương đối đường thẳng và đường tròn" description="Quan sát chuyển động của đường thẳng khi khoảng cách d thay đổi so với bán kính R." height="450px" %}

Còn khi đứng tại một điểm $$M$$ bên ngoài đường tròn $$(O)$$ và kẻ hai tiếp tuyến $$MA, MB$$ ($$A, B$$ là tiếp điểm), hai tam giác vuông $$\triangle OAM$$ và $$\triangle OBM$$ chung cạnh huyền $$OM$$ và có cạnh góc vuông $$OA = OB = R$$, nên chúng **bằng nhau** hoàn toàn ($$\triangle OAM = \triangle OBM$$)! Chính sự đối xứng qua trục $$OM$$ đó tạo nên bộ ba kết quả cực kì hữu ích của **hai tiếp tuyến cắt nhau**.

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**Bảng 1 (Ba vị trí tương đối của đường thẳng và đường tròn).** Xét đường tròn $$(O; R)$$ và đường thẳng $$a$$, gọi $$d$$ là khoảng cách từ tâm $$O$$ đến $$a$$:

| Vị trí tương đối | Số điểm chung | Hệ thức giữa $$d$$ và $$R$$ | Tên gọi đường thẳng $$a$$ |
|---|---|---|---|
| **Cắt nhau** | $$2$$ | $$d < R$$ | Cát tuyến |
| **Tiếp xúc nhau** | $$1$$ | $$d = R$$ | **Tiếp tuyến** (điểm chung là tiếp điểm) |
| **Không giao nhau** | $$0$$ | $$d > R$$ | — |

</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Tính chất và dấu hiệu nhận biết tiếp tuyến).**
- **Tính chất:** Nếu một đường thẳng là tiếp tuyến của đường tròn $$(O)$$ tại tiếp điểm $$C$$ thì nó **vuông góc** với bán kính đi qua tiếp điểm ($$a \perp OC$$).
- **Dấu hiệu nhận biết:** Nếu một đường thẳng đi qua một điểm $$C$$ nằm trên đường tròn $$(O)$$ và vuông góc với bán kính $$OC$$ thì đường thẳng đó là **tiếp tuyến** của $$(O)$$. *(Ngoài ra, nếu khoảng cách từ $$O$$ đến đường thẳng $$a$$ bằng đúng $$R$$ thì $$a$$ cũng là tiếp tuyến của $$(O; R)$$.)*
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 2 (Tính chất hai tiếp tuyến cắt nhau).** Nếu hai tiếp tuyến của đường tròn $$(O)$$ cắt nhau tại điểm $$M$$ (với $$A, B$$ là hai tiếp điểm) thì:
1. $$MA = MB$$ (điểm $$M$$ cách đều hai tiếp điểm);
2. $$MO$$ là **tia phân giác** của góc $$\widehat{AMB}$$;
3. $$OM$$ là **tia phân giác** của góc $$\widehat{AOB}$$ (đồng thời $$OM$$ là đường trung trực của dây $$AB$$).
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter40/29_04_hai_tiep_tuyen.svg' | relative_url }}" alt="Hai tiếp tuyến MA và MB cắt nhau tại M" style="max-width:380px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi thường gặp cần tránh:**
1. **Chứng minh tiếp tuyến bị thiếu một trong hai điều kiện:** Để chứng minh đường thẳng $$d$$ là tiếp tuyến của $$(O)$$ tại điểm $$C$$ bằng dấu hiệu hình học, phải chỉ rõ **cả hai** ý: **(i) $$C \in (O)$$** (tức $$OC = R$$) **và (ii) $$d \perp OC$$ tại $$C$$**. Thiếu ý nào cũng bị trừ điểm!
2. **Nhầm vị trí góc vuông tại tiếp điểm:** Khi $$MA$$ là tiếp tuyến tại $$A$$, góc vuông nằm tại **tiếp điểm $$A$$** ($$\widehat{OAM} = 90^\circ$$), nên cạnh huyền là $$OM$$, **không** phải góc vuông tại $$M$$ hay $$O$$.
3. **Ngộ nhận $$OM$$ đi qua trung điểm $$AB$$ mà không chứng minh:** Dù thực tế đúng, khi làm bài tự luận cần nêu rõ $$MA = MB$$ và $$OA = OB$$ suy ra $$OM$$ là đường trung trực của $$AB$$, nên $$OM \perp AB$$ tại trung điểm $$H$$ của $$AB$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Xác định vị trí tương đối qua khoảng cách).** Cho đường tròn $$(O; 5\text{ cm})$$ và điểm $$O$$ nằm trên đường thẳng $$\Delta$$. Xác định vị trí tương đối của đường thẳng $$a$$ với $$(O; 5\text{ cm})$$ nếu khoảng cách $$d$$ từ $$O$$ đến $$a$$ lần lượt là:
a) $$d = 3{,}5\text{ cm}$$; $$\qquad$$ b) $$d = 5\text{ cm}$$; $$\qquad$$ c) $$d = 7\text{ cm}$$.

**Lời giải.**
- a) Vì $$d = 3{,}5\text{ cm} < 5\text{ cm} = R$$ nên đường thẳng $$a$$ **cắt** $$(O)$$ tại $$2$$ điểm phân biệt.
- b) Vì $$d = 5\text{ cm} = R$$ nên đường thẳng $$a$$ **tiếp xúc** với $$(O)$$ ($$a$$ là tiếp tuyến của $$(O)$$).
- c) Vì $$d = 7\text{ cm} > 5\text{ cm} = R$$ nên đường thẳng $$a$$ và $$(O)$$ **không giao nhau**.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính độ dài tiếp tuyến và dây nối hai tiếp điểm).** Từ điểm $$M$$ nằm ngoài đường tròn $$(O; 6\text{ cm})$$ với $$OM = 10\text{ cm}$$, kẻ hai tiếp tuyến $$MA, MB$$ đến đường tròn ($$A, B$$ là hai tiếp điểm).
a) Tính độ dài đoạn tiếp tuyến $$MA$$ và $$MB$$.
b) Tính độ dài dây $$AB$$.

**Lời giải.**
a) Vì $$MA$$ là tiếp tuyến của $$(O)$$ tại $$A$$ nên $$MA \perp OA$$, tức $$\triangle OAM$$ vuông tại $$A$$.
Áp dụng định lí Pythagore:

$$MA = \sqrt{OM^2 - OA^2} = \sqrt{10^2 - 6^2} = \sqrt{100 - 36} = 8\text{ cm}.$$

Theo tính chất hai tiếp tuyến cắt nhau, $$MB = MA = 8\text{ cm}$$.

b) Vì $$MA = MB$$ và $$OA = OB$$ nên $$OM$$ là đường trung trực của $$AB$$. Gọi $$H$$ là giao điểm của $$OM$$ và $$AB$$, ta có $$AH \perp OM$$ và $$H$$ là trung điểm $$AB$$.
Trong $$\triangle OAM$$ vuông tại $$A$$ có đường cao $$AH$$, hệ thức lượng (hoặc tính diện tích $$\triangle OAM$$ theo hai cách: $$AH \cdot OM = OA \cdot MA$$) cho:

$$AH = \dfrac{OA \cdot MA}{OM} = \dfrac{6 \cdot 8}{10} = 4{,}8\text{ cm}.$$

Vậy $$AB = 2 \cdot AH = 2 \cdot 4{,}8 = 9{,}6\text{ cm}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Chứng minh đường thẳng là tiếp tuyến và tính bán kính đường tròn nội tiếp).** Cho $$\triangle ABC$$ có $$AB = 6\text{ cm}$$, $$AC = 8\text{ cm}$$, $$BC = 10\text{ cm}$$.
a) Chứng minh $$\triangle ABC$$ vuông tại $$A$$ và đường thẳng $$AC$$ là tiếp tuyến của đường tròn $$(B; 6\text{ cm})$$.
b) Tính bán kính $$r$$ của đường tròn nội tiếp $$\triangle ABC$$ (đường tròn tiếp xúc với cả ba cạnh của tam giác).

**Lời giải.**
a) Ta có $$AB^2 + AC^2 = 6^2 + 8^2 = 36 + 64 = 100 = 10^2 = BC^2$$. Theo định lí Pythagore đảo, $$\triangle ABC$$ **vuông tại $$A$$**.
Xét đường tròn $$(B; 6\text{ cm})$$:
- Điểm $$A$$ có $$BA = 6\text{ cm} = R$$, nên $$A \in (B; 6\text{ cm})$$.
- Đường thẳng $$AC$$ vuông góc với bán kính $$BA$$ tại $$A$$ ($$\widehat{BAC} = 90^\circ$$).
Vậy $$AC$$ là **tiếp tuyến** của đường tròn $$(B; 6\text{ cm})$$.

b) Gọi $$(I; r)$$ là đường tròn nội tiếp $$\triangle ABC$$, tiếp xúc với $$AB, BC, CA$$ lần lượt tại $$D, E, F$$.
Tứ giác $$ADIF$$ có $$\widehat{A} = \widehat{D} = \widehat{F} = 90^\circ$$ và $$ID = IF = r$$ nên $$ADIF$$ là hình vuông $$\implies AD = AF = r$$.
Theo tính chất hai tiếp tuyến cắt nhau: $$BD = BE = 6 - r$$ và $$CF = CE = 8 - r$$.
Mà $$BE + CE = BC = 10$$, nên:

$$(6 - r) + (8 - r) = 10 \iff 14 - 2r = 10 \iff 2r = 4 \iff r = 2\text{ cm}.$$

</div>

## Ứng dụng

Tiếp tuyến và tính chất tiếp xúc xuất hiện rộng rãi trong cơ khí, vật lí và thiết kế:

- **Truyền động dây đai (ròng rọc):** Dây curoa căng giữa hai bánh xe máy phát điện hay máy khâu chính là các **tiếp tuyến chung** của hai đường tròn bánh xe, giúp truyền lực êm mà không bị trượt.
- **Vật lí chuyển động tròn:** Trong trò chơi ném tạ xích hay chuyển động của vệ tinh, vectơ vận tốc tức thời tại mỗi điểm luôn nằm dọc theo **tiếp tuyến** của quỹ đạo tròn tại điểm đó.
- **Kĩ thuật cắt gọt và Kiến trúc đường cong:** Khi thiết kế đường sắt cao tốc nối đoạn đường thẳng với đoạn đường cong tròn, các kĩ sư phải căn chỉnh để đoạn thẳng **tiếp xúc** (làm tiếp tuyến) với cung tròn nhằm tránh khúc gấp đột ngột gây trật bánh.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa ba vị trí tương đối của đường thẳng và đường tròn]({{ site.baseurl }}/public/images/chapter40/ex_29_04_line_circle_3cases.svg)

**Bài 1.** Cho đường tròn $$(O; 8\text{ cm})$$ và đường thẳng $$d$$. Gọi $$OH$$ là khoảng cách từ $$O$$ đến $$d$$. Điền vị trí tương đối thích hợp vào mỗi trường hợp:
a) $$OH = 5\text{ cm}$$; $$\qquad$$ b) $$OH = 8\text{ cm}$$; $$\qquad$$ c) $$OH = 11\text{ cm}$$.

<details markdown="1">
<summary>Đáp án</summary>

a) $$5 < 8 \implies d$$ và $$(O)$$ **cắt nhau** ($$2$$ điểm chung).
b) $$8 = 8 \implies d$$ và $$(O)$$ **tiếp xúc nhau** ($$1$$ điểm chung, $$d$$ là tiếp tuyến).
c) $$11 > 8 \implies d$$ và $$(O)$$ **không giao nhau** ($$0$$ điểm chung).

</details>

**Bài 2.** Từ điểm $$P$$ nằm ngoài $$(O; 9\text{ cm})$$, kẻ tiếp tuyến $$PT$$ ($$T$$ là tiếp điểm) biết $$PT = 12\text{ cm}$$. Tính độ dài đoạn $$OP$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$PT$$ là tiếp tuyến nên $$\triangle OTP$$ vuông tại $$T$$.
Theo định lí Pythagore: $$OP = \sqrt{OT^2 + PT^2} = \sqrt{9^2 + 12^2} = \sqrt{81 + 144} = \sqrt{225} = 15\text{ cm}$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa tiếp tuyến vuông góc với bán kính tại tiếp điểm]({{ site.baseurl }}/public/images/chapter40/ex_29_04_tangent_pythagore.svg)

**Bài 3.** Cho đường tròn $$(O; R)$$ và dây $$AB$$ không qua tâm. Qua $$O$$ kẻ đường thẳng vuông góc với $$AB$$ tại $$H$$, cắt tiếp tuyến tại $$A$$ của $$(O)$$ ở điểm $$M$$. Chứng minh rằng $$MB$$ cũng là tiếp tuyến của $$(O)$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$OH \perp AB$$ nên $$H$$ là trung điểm $$AB$$, suy ra $$OM$$ là đường trung trực của $$AB \implies MA = MB$$.
Xét $$\triangle OAM$$ và $$\triangle OBM$$ có: $$OA = OB = R$$, $$OM$$ chung, $$MA = MB \implies \triangle OAM = \triangle OBM$$ (c.c.c).
Suy ra $$\widehat{OBM} = \widehat{OAM} = 90^\circ$$. Vì $$B \in (O)$$ và $$MB \perp OB$$ tại $$B$$, nên $$MB$$ là tiếp tuyến của $$(O)$$.

</details>

**Bài 4.** Cho hai tiếp tuyến $$MA, MB$$ của đường tròn $$(O; R)$$ cắt nhau tại $$M$$ ($$A, B$$ là tiếp điểm). Biết $$\widehat{AOB} = 120^\circ$$ và $$R = 3\text{ cm}$$. Tính $$\widehat{AMB}$$ và độ dài $$MA$$.

<details markdown="1">
<summary>Đáp án</summary>

- Trong tứ giác $$OAMB$$, $$\widehat{OAM} = \widehat{OBM} = 90^\circ$$, nên $$\widehat{AMB} = 360^\circ - 90^\circ - 90^\circ - 120^\circ = 60^\circ$$.
- Vì $$OM$$ là phân giác $$\widehat{AOB}$$ nên $$\widehat{AOM} = 60^\circ$$. Trong $$\triangle OAM$$ vuông tại $$A$$:
  $$MA = OA \cdot \tan 60^\circ = 3\sqrt{3}\text{ cm}$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Cho nửa đường tròn $$(O)$$ đường kính $$AB$$. Vẽ hai tiếp tuyến $$Ax, By$$ cùng phía với nửa đường tròn ($$Ax \perp AB, By \perp AB$$). Lấy một điểm $$M$$ bất kì trên nửa đường tròn ($$M \neq A, B$$). Tiếp tuyến tại $$M$$ của $$(O)$$ cắt $$Ax$$ tại $$C$$ và cắt $$By$$ tại $$D$$. Chứng minh rằng:
a) $$CD = AC + BD$$;
b) $$\widehat{COD} = 90^\circ$$.

<details markdown="1">
<summary>Đáp án</summary>

a) Vì $$CA$$ và $$CM$$ là hai tiếp tuyến của $$(O)$$ cắt nhau tại $$C$$ nên $$CA = CM$$.
Tương tự, $$DB$$ và $$DM$$ là hai tiếp tuyến cắt nhau tại $$D$$ nên $$DB = DM$$.
Do $$M$$ nằm giữa $$C$$ và $$D$$, ta có $$CD = CM + MD = AC + BD$$.

b) Theo tính chất hai tiếp tuyến cắt nhau, $$OC$$ là tia phân giác $$\widehat{AOM}$$ và $$OD$$ là tia phân giác $$\widehat{BOM}$$.
Vì $$\widehat{AOM}$$ và $$\widehat{BOM}$$ là hai góc kề bù ($$\widehat{AOM} + \widehat{BOM} = 180^\circ$$), nên hai tia phân giác của chúng vuông góc với nhau:

$$\widehat{COD} = \dfrac{1}{2}(\widehat{AOM} + \widehat{BOM}) = \dfrac{180^\circ}{2} = 90^\circ.$$

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 6.** Trong mặt phẳng, cho đường tròn $$(O; R)$$ và một điểm $$M$$. Hãy so sánh số lượng tiếp tuyến có thể kẻ được từ $$M$$ đến $$(O)$$ trong cả $$3$$ trường hợp: $$M$$ nằm ngoài $$(O)$$, $$M$$ nằm trên $$(O)$$ và $$M$$ nằm trong $$(O)$$. Giải thích ngắn gọn cho từng trường hợp.

<details markdown="1">
<summary>Đáp án</summary>

- **$$M$$ nằm ngoài $$(O)$$ ($$OM > R$$):** Kẻ được đúng **$$2$$ tiếp tuyến** phân biệt tới $$(O)$$.
- **$$M$$ nằm trên $$(O)$$ ($$OM = R$$):** Kẻ được đúng **$$1$$ tiếp tuyến** duy nhất (là đường thẳng đi qua $$M$$ và vuông góc với $$OM$$).
- **$$M$$ nằm trong $$(O)$$ ($$OM < R$$):** **Không kẻ được tiếp tuyến nào** ($$0$$ tiếp tuyến), vì mọi đường thẳng đi qua $$M$$ đều có khoảng cách tới $$O$$ không vượt quá $$OM < R$$, nên luôn cắt $$(O)$$ tại $$2$$ điểm.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 7 (Câu hỏi mở).** Tiếp tục hình vẽ của **Bài 5** (nửa đường tròn đường kính $$AB$$, tiếp tuyến tại $$M$$ cắt $$Ax, By$$ lần lượt tại $$C, D$$). Em hãy khám phá thêm:
1. Tích $$AC \cdot BD$$ có phụ thuộc vào vị trí của điểm $$M$$ trên nửa đường tròn không? Hãy tính $$AC \cdot BD$$ theo bán kính $$R$$ của nửa đường tròn!
2. Đường tròn đường kính $$CD$$ có tiếp xúc với đường thẳng $$AB$$ không? Tại sao?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho đường tròn $$(O; 6\text{ cm})$$ và đường thẳng $$a$$ cách $$O$$ một khoảng $$d = 6\text{ cm}$$. Vị trí tương đối của $$a$$ và $$(O)$$ là gì?

<details markdown="1">
<summary>Đáp án</summary>

Vì $$d = R = 6\text{ cm}$$ nên đường thẳng $$a$$ **tiếp xúc** với $$(O)$$ ($$a$$ là tiếp tuyến của $$(O)$$).

</details>

**Bài tập 2 (Thông hiểu).** Từ điểm $$M$$ nằm ngoài $$(O; 5\text{ cm})$$, kẻ tiếp tuyến $$MA$$ với $$(O)$$ ($$A$$ là tiếp điểm). Biết $$OM = 13\text{ cm}$$, tính độ dài đoạn $$MA$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$MA$$ là tiếp tuyến nên $$MA \perp OA$$ ($$\triangle OAM$$ vuông tại $$A$$).
Theo định lí Pythagore: $$MA = \sqrt{OM^2 - OA^2} = \sqrt{13^2 - 5^2} = 12\text{ cm}$$.

</details>

**Bài tập 3 (Vận dụng).** Từ điểm $$M$$ ngoài $$(O)$$, kẻ hai tiếp tuyến $$MA, MB$$ ($$A, B$$ là tiếp điểm). Biết $$\widehat{AMB} = 60^\circ$$ và $$OA = 4\text{ cm}$$. Tính độ dài đoạn $$OM$$.

<details markdown="1">
<summary>Đáp án</summary>

Theo tính chất hai tiếp tuyến cắt nhau, $$MO$$ là tia phân giác $$\widehat{AMB}$$ nên $$\widehat{AMO} = 30^\circ$$.
Trong $$\triangle OAM$$ vuông tại $$A$$: $$OM = \dfrac{OA}{\sin 30^\circ} = \dfrac{4}{0{,}5} = 8\text{ cm}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- So sánh khoảng cách $$d$$ từ tâm $$O$$ đến đường thẳng $$a$$ với bán kính $$R$$: $$d < R \implies$$ cắt nhau ($$2$$ điểm); $$d = R \implies$$ tiếp xúc ($$1$$ điểm, $$a$$ là tiếp tuyến); $$d > R \implies$$ không giao nhau.
- Đường thẳng là **tiếp tuyến** tại $$C \iff C \in (O)$$ và đường thẳng vuông góc với bán kính $$OC$$.
- Hai tiếp tuyến $$MA, MB$$ cắt nhau tại $$M$$: $$MA = MB$$, $$MO$$ là phân giác $$\widehat{AMB}$$, $$OM$$ là phân giác $$\widehat{AOB}$$ và là đường trung trực của $$AB$$.
</div>
