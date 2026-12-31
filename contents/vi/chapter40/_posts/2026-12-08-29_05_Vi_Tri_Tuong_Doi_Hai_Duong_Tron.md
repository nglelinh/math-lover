---
layout: post
title: "Vị trí tương đối của hai đường tròn"
chapter: '40'
order: 5
lang: vi
categories:
- chapter40
lesson_type: required
excerpt: "Ba vị trí tương đối của hai đường tròn (cắt nhau, tiếp xúc nhau, không giao nhau) dựa vào đoạn nối tâm OO' và hai bán kính R, r."
---

Hai bánh răng cưa ăn khớp ngoài, hai vòng tròn đồng tâm trên bia bắn cung, hay hai vòng tròn giao nhau trên biểu đồ Venn — vị trí tương đối của hai đường tròn $$(O; R)$$ và $$(O'; r)$$ ($$R \ge r$$) được quyết định hoàn toàn bởi phép so sánh độ dài **đoạn nối tâm $$OO'$$** với hai mốc quan trọng là **tổng $$R + r$$** và **hiệu $$R - r$$**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân loại các vị trí tương đối của hai đường tròn dựa vào số điểm chung và hệ thức giữa $$d = OO'$$, $$R + r$$ và $$R - r$$;
- nhận biết và phân biệt hai trường hợp **tiếp xúc ngoài** ($$OO' = R + r$$) và **tiếp xúc trong** ($$OO' = R - r > 0$$);
- vận dụng tính chất **đường nối tâm $$OO'$$** (đi qua tiếp điểm khi tiếp xúc; là đường trung trực của dây chung khi cắt nhau) để tính độ dài đoạn thẳng và chứng minh hình học.

</div>

## Bài toán mở đầu

Trong một chiếc đồng hồ cơ học, hai bánh răng tròn có bán kính lần lượt là $$R = 5\text{ cm}$$ và $$r = 3\text{ cm}$$ được gắn trên hai trục quay $$O$$ và $$O'$$. Để hai bánh răng ăn khớp hoàn hảo (chạm nhau tại đúng một điểm bên ngoài mà không bị cấn hay trượt hụt), kĩ sư phải đặt hai trục quay cách nhau bao xa? Và nếu người ta muốn lồng hai vòng tròn trang trí sao cho vòng nhỏ nằm trọn bên trong và chạm nhẹ vào mép trong của vòng lớn, khoảng cách hai tâm lúc này phải là bao nhiêu?

**Câu hỏi:** Khoảng cách $$OO'$$ bằng bao nhiêu để hai đường tròn chạm nhau bên ngoài? Bằng bao nhiêu để chạm nhau bên trong? Và khi $$OO'$$ nằm giữa hai giá trị đó thì điều gì xảy ra?

## Trực giác và Khám phá

Hãy cố định đường tròn lớn $$(O; R)$$ và cho đường tròn nhỏ $$(O'; r)$$ (giả sử $$R > r$$) trượt từ xa tiến lại gần theo đường thẳng nối tâm $$OO'$$. Đặt $$d = OO'$$:

1. **Từ rất xa ($$d > R + r$$):** Hai đường tròn hoàn toàn tách rời **ở ngoài nhau** ($$0$$ điểm chung).
2. **Chạm nhau lần đầu ($$d = R + r$$):** Khoảng cách hai tâm vừa bằng tổng hai bán kính. Hai đường tròn **tiếp xúc ngoài** tại đúng $$1$$ điểm nằm trên đoạn $$OO'$$.
3. **Đi sâu vào nhau ($$R - r < d < R + r$$):** Hai đường tròn **cắt nhau** tại $$2$$ điểm chung $$A$$ và $$B$$ đối xứng nhau qua đường nối tâm $$OO'$$. Thật vậy, nếu chọn một giao điểm $$A$$, ta có tam giác $$\triangle OAO'$$ với $$OA = R$$, $$O'A = r$$ và cạnh thứ ba $$OO' = d$$; bất đẳng thức tam giác lập tức cho ta $$R - r < d < R + r$$!
4. **Chạm mép trong ($$d = R - r$$):** Khi $$(O')$$ lọt hẳn vào trong $$(O)$$ và lưng của nó chạm đúng vào viền trong của $$(O)$$, hai đường tròn **tiếp xúc trong** tại $$1$$ điểm nằm trên tia $$OO'$$.
5. **Lọt thỏm bên trong ($$0 \le d < R - r$$):** Hai đường tròn **đựng nhau** ($$0$$ điểm chung); trường hợp đặc biệt $$d = 0$$ gọi là **hai đường tròn đồng tâm**.

<div class="content-box insight-box textbook-block" markdown="1">
**Tính đối xứng của đường nối tâm $$OO'$$:**
Đường thẳng $$OO'$$ đi qua tâm của cả hai đường tròn, nên nó là **trục đối xứng chung** của cả hai đường tròn!
- Khi cắt nhau tại $$A, B$$: $$A$$ và $$B$$ đối xứng nhau qua $$OO' \implies OO'$$ là **đường trung trực** của dây chung $$AB$$.
- Khi tiếp xúc nhau tại $$A$$: điểm đối xứng của $$A$$ qua $$OO'$$ cũng là giao điểm chung, mà tiếp xúc chỉ có $$1$$ điểm chung $$\implies A$$ phải nằm ngay trên đường thẳng $$OO'$$.
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-statement" markdown="1">
**Bảng 1 (Phân loại vị trí tương đối của hai đường tròn).** Xét hai đường tròn $$(O; R)$$ và $$(O'; r)$$ phân biệt với $$R \ge r$$, đặt $$d = OO'$$:

| Vị trí tương đối | Số điểm chung | Hệ thức giữa $$d, R, r$$ |
|---|---|---|
| **Cắt nhau** | $$2$$ | $$R - r < d < R + r$$ |
| **Tiếp xúc ngoài** | $$1$$ | $$d = R + r$$ |
| **Tiếp xúc trong** | $$1$$ | $$d = R - r$$ ($$R > r$$) |
| **Ở ngoài nhau** | $$0$$ | $$d > R + r$$ |
| **Đựng nhau** | $$0$$ | $$d < R - r$$ |

</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Tính chất đường nối tâm).**
1. Nếu hai đường tròn **tiếp xúc nhau** thì **tiếp điểm nằm trên đường nối tâm** $$OO'$$ (nằm *giữa* $$O$$ và $$O'$$ nếu tiếp xúc ngoài; nằm *ngoài* đoạn $$OO'$$ về phía tâm đường tròn nhỏ nếu tiếp xúc trong).
2. Nếu hai đường tròn **cắt nhau** tại $$A$$ và $$B$$ thì đường nối tâm $$OO'$$ là **đường trung trực** của dây chung $$AB$$ (tức $$OO' \perp AB$$ tại trung điểm của $$AB$$).
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter40/29_05_hai_duong_tron.svg' | relative_url }}" alt="Hai đường tròn cắt nhau và tiếp xúc ngoài" style="max-width:450px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi thường gặp cần tránh:**
1. **Nhầm lẫn điều kiện tiếp xúc trong khi $$R = r$$:** Nếu hai đường tròn bằng nhau ($$R = r$$), thì $$R - r = 0$$. Khi $$d = 0$$, hai đường tròn **trùng nhau** (có vô số điểm chung), không phải tiếp xúc trong! Vì vậy tiếp xúc trong luôn đòi hỏi $$R > r$$ (tức $$d = R - r > 0$$).
2. **Quên điều kiện $$R - r < d$$ khi xét hai đường tròn cắt nhau:** Nhiều bạn chỉ kiểm tra $$d < R + r$$ mà quên mất $$d > R - r$$. Nếu $$d < R - r$$ thì đường tròn nhỏ nằm lọt trong đường tròn lớn và không hề cắt nhau!
3. **Vẽ sai vị trí tiếp điểm khi tiếp xúc trong:** Khi $$(O; R)$$ và $$(O'; r)$$ ($$R > r$$) tiếp xúc trong tại $$A$$, điểm $$O'$$ nằm **giữa** $$O$$ và $$A$$ (nên $$OA = OO' + O'A \implies R = d + r \implies d = R - r$$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Phân loại nhanh qua $$OO'$$).** Cho hai đường tròn $$(O; 5\text{ cm})$$ và $$(O'; 3\text{ cm})$$. Xác định vị trí tương đối của hai đường tròn nếu độ dài đoạn nối tâm $$OO'$$ bằng:
a) $$8\text{ cm}$$; $$\quad$$ b) $$2\text{ cm}$$; $$\quad$$ c) $$6\text{ cm}$$; $$\quad$$ d) $$10\text{ cm}$$; $$\quad$$ e) $$1\text{ cm}$$.

**Lời giải.** Ta tính trước hai mốc: hiệu $$R - r = 5 - 3 = 2\text{ cm}$$ và tổng $$R + r = 5 + 3 = 8\text{ cm}$$.
- a) $$OO' = 8 = R + r \implies$$ **tiếp xúc ngoài**.
- b) $$OO' = 2 = R - r \implies$$ **tiếp xúc trong**.
- c) $$2 < 6 < 8$$ (tức $$R - r < OO' < R + r$$) $$\implies$$ **cắt nhau**.
- d) $$10 > 8 = R + r \implies$$ **ở ngoài nhau**.
- e) $$1 < 2 = R - r \implies$$ **đựng nhau** ($$(O)$$ đựng $$(O')$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính độ dài dây chung của hai đường tròn cắt nhau).** Cho hai đường tròn $$(O; 13\text{ cm})$$ và $$(O'; 15\text{ cm})$$ cắt nhau tại $$A$$ và $$B$$. Biết khoảng cách hai tâm $$OO' = 14\text{ cm}$$. Tính độ dài dây chung $$AB$$.

**Lời giải.** Gọi $$H$$ là giao điểm của $$OO'$$ và $$AB$$. Theo tính chất đường nối tâm, $$OO' \perp AB$$ tại trung điểm $$H$$ của $$AB$$ (nên $$AB = 2AH$$).
Đặt $$OH = x$$ (với $$0 < x < 14$$), suy ra $$O'H = 14 - x$$.
Áp dụng định lí Pythagore cho hai tam giác vuông $$\triangle OHA$$ và $$\triangle O'HA$$:

$$AH^2 = OA^2 - OH^2 = 13^2 - x^2,$$

$$AH^2 = O'A^2 - O'H^2 = 15^2 - (14 - x)^2.$$

Suy ra:

$$13^2 - x^2 = 15^2 - (14 - x)^2 \iff 169 - x^2 = 225 - (196 - 28x + x^2)$$

$$\iff 169 = 29 + 28x \iff 28x = 140 \iff x = 5\text{ cm}.$$

Khi đó $$AH = \sqrt{13^2 - 5^2} = \sqrt{169 - 25} = \sqrt{144} = 12\text{ cm}$$.
Vậy độ dài dây chung $$AB = 2 \cdot 12 = 24\text{ cm}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tiếp tuyến chung ngoài của hai đường tròn tiếp xúc ngoài).** Cho hai đường tròn $$(O; 8\text{ cm})$$ và $$(O'; 2\text{ cm})$$ tiếp xúc ngoài tại $$A$$. Kẻ tiếp tuyến chung ngoài $$BC$$ với $$B \in (O)$$ và $$C \in (O')$$ ($$OB \perp BC, O'C \perp BC$$). Tính độ dài đoạn $$BC$$.

**Lời giải.**
- Vì hai đường tròn tiếp xúc ngoài tại $$A$$ nên $$OO' = R + r = 8 + 2 = 10\text{ cm}$$.
- Kẻ $$O'H \perp OB$$ tại $$H$$. Tứ giác $$O'HBC$$ có ba góc vuông ($$\widehat{B} = \widehat{C} = \widehat{H} = 90^\circ$$) nên là hình chữ nhật, suy ra $$O'H = BC$$ và $$HB = O'C = 2\text{ cm}$$.
- Do đó $$OH = OB - HB = 8 - 2 = 6\text{ cm}$$.
- Trong $$\triangle OHO'$$ vuông tại $$H$$, áp dụng định lí Pythagore:

$$BC = O'H = \sqrt{OO'^2 - OH^2} = \sqrt{10^2 - 6^2} = \sqrt{64} = 8\text{ cm}.$$

</div>

## Ứng dụng

Vị trí tương đối của hai đường tròn là mô hình nền tảng trong cơ khí, thiên văn và khoa học dữ liệu:

- **Cơ khí truyền động:** Hệ thống bánh răng ăn khớp ngoài ($$d = R + r$$) hoặc bánh răng hành tinh ăn khớp trong ($$d = R - r$$) trong hộp số ô tô, đồng hồ cơ đòi hỏi khoảng cách trục $$OO'$$ phải chính xác đến từng phần nghìn milimét.
- **Định vị bằng khoảng cách (Trilateration) trong GPS:** Mỗi vệ tinh xác định một mặt cầu (trên mặt phẳng là một đường tròn) các vị trí có thể của thiết bị. Hai đường tròn cắt nhau thu hẹp còn $$2$$ điểm, và đường tròn thứ ba sẽ chốt chính xác $$1$$ vị trí duy nhất!
- **Thiên văn học (Nhật thực):** Hiện tượng nhật thực toàn phần hay nhật thực hình khuyên xảy ra phụ thuộc vào vị trí tương đối giữa đĩa Mặt Trăng và đĩa Mặt Trời nhìn từ Trái Đất (cắt nhau, tiếp xúc trong, hay đựng nhau đồng tâm).

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa thang đo 5 vị trí tương đối của hai đường tròn]({{ site.baseurl }}/public/images/chapter40/ex_29_05_two_circles_5cases.svg)

**Bài 1.** Cho hai đường tròn $$(O; 9\text{ cm})$$ và $$(O'; 4\text{ cm})$$. Xác định vị trí tương đối của hai đường tròn trong mỗi trường hợp sau:
a) $$OO' = 13\text{ cm}$$; $$\quad$$ b) $$OO' = 5\text{ cm}$$; $$\quad$$ c) $$OO' = 3\text{ cm}$$; $$\quad$$ d) $$OO' = 10\text{ cm}$$; $$\quad$$ e) $$OO' = 15\text{ cm}$$.

<details markdown="1">
<summary>Đáp án</summary>

Ta có $$R - r = 5\text{ cm}$$ và $$R + r = 13\text{ cm}$$:
a) $$OO' = 13 = R + r \implies$$ **tiếp xúc ngoài**.
b) $$OO' = 5 = R - r \implies$$ **tiếp xúc trong**.
c) $$OO' = 3 < 5 \implies$$ **đựng nhau**.
d) $$5 < 10 < 13 \implies$$ **cắt nhau**.
e) $$OO' = 15 > 13 \implies$$ **ở ngoài nhau**.

</details>

**Bài 2.** Hai đường tròn $$(O; 10\text{ cm})$$ và $$(O'; 6\text{ cm})$$ cắt nhau tại hai điểm $$A, B$$. Nếu độ dài đoạn nối tâm $$OO'$$ là một số nguyên (tính theo cm), thì $$OO'$$ có thể nhận bao nhiêu giá trị?

<details markdown="1">
<summary>Đáp án</summary>

Điều kiện cắt nhau: $$10 - 6 < OO' < 10 + 6 \iff 4 < OO' < 16$$.
Các số nguyên thoả mãn là $$5, 6, 7, \dots, 15$$: có $$15 - 5 + 1 = 11$$ giá trị nguyên.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa điều kiện hai đường tròn cắt nhau theo bất đẳng thức tam giác]({{ site.baseurl }}/public/images/chapter40/ex_29_05_intersect_range.svg)

**Bài 3.** Cho đường tròn $$(O; 6\text{ cm})$$ và đường tròn $$(O'; r)$$ với $$OO' = 10\text{ cm}$$. Tìm bán kính $$r$$ để hai đường tròn:
a) tiếp xúc ngoài; $$\qquad$$ b) tiếp xúc trong.

<details markdown="1">
<summary>Đáp án</summary>

a) Để tiếp xúc ngoài: $$R + r = OO' \implies 6 + r = 10 \implies r = 4\text{ cm}$$.
b) Để tiếp xúc trong: $$\lvert R - r \rvert = OO'$$. Vì $$6 - r = 10 \implies r = -4$$ (loại), nên đường tròn $$(O')$$ phải lớn hơn $$(O)$$, tức $$r - 6 = 10 \implies r = 16\text{ cm}$$.

</details>

**Bài 4.** Cho hai đường tròn $$(O)$$ và $$(O')$$ tiếp xúc ngoài tại $$A$$. Kẻ tiếp tuyến chung ngoài $$BC$$ ($$B \in (O), C \in (O')$$). Gọi $$M$$ là giao điểm của tiếp tuyến chung tại $$A$$ với $$BC$$. Chứng minh rằng $$MB = MC = MA$$ và $$\widehat{BAC} = 90^\circ$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$MA$$ và $$MB$$ là hai tiếp tuyến của $$(O)$$ cắt nhau tại $$M$$ nên $$MA = MB$$.
Vì $$MA$$ và $$MC$$ là hai tiếp tuyến của $$(O')$$ cắt nhau tại $$M$$ nên $$MA = MC$$.
Suy ra $$MB = MC = MA = \dfrac{1}{2}BC$$.
Trong $$\triangle ABC$$, đường trung tuyến $$AM$$ bằng một nửa cạnh $$BC$$ nên $$\triangle ABC$$ **vuông tại $$A$$**, tức $$\widehat{BAC} = 90^\circ$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Cho hai đường tròn $$(O; R)$$ và $$(O'; r)$$ cắt nhau tại $$A$$ và $$B$$. Vẽ các đường kính $$AC$$ của $$(O)$$ và $$AD$$ của $$(O')$$. Chứng minh rằng ba điểm $$C, B, D$$ thẳng hàng và $$CD = 2 OO'$$.

<details markdown="1">
<summary>Đáp án</summary>

- Trong $$(O)$$, $$AC$$ là đường kính và $$B \in (O)$$ nên đường trung tuyến $$BO = \dfrac{1}{2}AC \implies \triangle ABC$$ vuông tại $$B$$, tức $$\widehat{ABC} = 90^\circ$$.
- Tương tự, trong $$(O')$$, $$AD$$ là đường kính và $$B \in (O')$$ nên $$\widehat{ABD} = 90^\circ$$.
- Suy ra $$\widehat{ABC} + \widehat{ABD} = 90^\circ + 90^\circ = 180^\circ$$, vậy ba điểm $$C, B, D$$ **thẳng hàng**.
- Trong $$\triangle ACD$$, $$O$$ là trung điểm $$AC$$ và $$O'$$ là trung điểm $$AD$$, nên $$OO'$$ là **đường trung bình** của $$\triangle ACD \implies CD = 2 OO'$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 6.** Hai bạn bàn về số tiếp tuyến chung của hai đường tròn (tiếp tuyến chung là đường thẳng vừa tiếp xúc với $$(O)$$, vừa tiếp xúc với $$(O')$$). Hãy xác định có bao nhiêu tiếp tuyến chung trong mỗi vị trí tương đối sau:
a) Ở ngoài nhau; $$\quad$$ b) Tiếp xúc ngoài; $$\quad$$ c) Cắt nhau; $$\quad$$ d) Tiếp xúc trong; $$\quad$$ e) Đựng nhau.

<details markdown="1">
<summary>Đáp án</summary>

- a) **Ở ngoài nhau:** $$4$$ tiếp tuyến chung ($$2$$ tiếp tuyến chung ngoài và $$2$$ tiếp tuyến chung trong).
- b) **Tiếp xúc ngoài:** $$3$$ tiếp tuyến chung ($$2$$ chung ngoài và $$1$$ chung trong đi qua tiếp điểm).
- c) **Cắt nhau:** $$2$$ tiếp tuyến chung (đều là tiếp tuyến chung ngoài).
- d) **Tiếp xúc trong:** $$1$$ tiếp tuyến chung duy nhất đi qua tiếp điểm.
- e) **Đựng nhau:** $$0$$ tiếp tuyến chung.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 7 (Câu hỏi mở).** Cho đường tròn $$(O; 5\text{ cm})$$ cố định và một đường tròn $$(I; 2\text{ cm})$$ di chuyển sao cho $$(I)$$ luôn **tiếp xúc ngoài** với $$(O)$$.
1. Tâm $$I$$ di chuyển trên đường hình học nào?
2. Nếu thay điều kiện thành $$(I; 2\text{ cm})$$ luôn **tiếp xúc trong** với $$(O; 5\text{ cm})$$, thì tâm $$I$$ di chuyển trên đường nào?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho hai đường tròn $$(O; 7\text{ cm})$$ và $$(O'; 4\text{ cm})$$ với $$OO' = 12\text{ cm}$$. Hai đường tròn này có vị trí tương đối thế nào?

<details markdown="1">
<summary>Đáp án</summary>

Ta có $$R + r = 7 + 4 = 11\text{ cm} < 12\text{ cm} = OO'$$. Vậy hai đường tròn **ở ngoài nhau** (không giao nhau).

</details>

**Bài tập 2 (Thông hiểu).** Hai đường tròn $$(O; 6\text{ cm})$$ và $$(O'; 4\text{ cm})$$ cắt nhau tại $$A$$ và $$B$$. Biết $$OO'$$ có thể nhận giá trị nguyên lớn nhất bằng bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

Để hai đường tròn cắt nhau: $$6 - 4 < OO' < 6 + 4 \implies 2 < OO' < 10$$.
Giá trị nguyên lớn nhất của $$OO'$$ là $$9\text{ cm}$$.

</details>

**Bài tập 3 (Vận dụng).** Hai đường tròn $$(O; 5\text{ cm})$$ và $$(O'; 3\text{ cm})$$ tiếp xúc ngoài tại $$A$$. Kẻ tiếp tuyến chung ngoài $$BC$$ với $$B \in (O), C \in (O')$$ (tức $$OB \perp BC$$ và $$O'C \perp BC$$). Tính độ dài đoạn $$BC$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì hai đường tròn tiếp xúc ngoài tại $$A$$ nên $$OO' = R + r = 5 + 3 = 8\text{ cm}$$.
Kẻ $$O'H \perp OB$$ ($$H \in OB$$). Tứ giác $$O'HBC$$ là hình chữ nhật nên $$O'H = BC$$ và $$HB = O'C = 3\text{ cm}$$.
Suy ra $$OH = OB - HB = 5 - 3 = 2\text{ cm}$$.
Trong $$\triangle OHO'$$ vuông tại $$H$$: $$BC = O'H = \sqrt{OO'^2 - OH^2} = \sqrt{8^2 - 2^2} = \sqrt{60} = 2\sqrt{15}\text{ cm}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Vị trí tương đối của $$(O; R)$$ và $$(O'; r)$$ ($$R \ge r$$, $$d = OO'$$): **cắt nhau** ($$R - r < d < R + r$$); **tiếp xúc ngoài** ($$d = R + r$$); **tiếp xúc trong** ($$d = R - r > 0$$); **ở ngoài nhau** ($$d > R + r$$); **đựng nhau** ($$d < R - r$$).
- **Đường nối tâm $$OO'$$** đi qua tiếp điểm (khi tiếp xúc) và là **đường trung trực** của dây chung $$AB$$ (khi cắt nhau).
</div>
