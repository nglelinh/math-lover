---
layout: post
title: "Hai tam giác đồng dạng"
chapter: '33'
order: 1
lang: vi
categories:
- chapter33
lesson_type: required
excerpt: "Định nghĩa hai tam giác đồng dạng, tỉ số đồng dạng k và định lí tạo tam giác đồng dạng từ đường thẳng song song."
---

Khi phóng to hay thu nhỏ một bức ảnh tam giác trên điện thoại, kích thước các cạnh thay đổi theo cùng một tỉ lệ, nhưng hình dáng và số đo các góc vẫn giữ nguyên vẹn. Hai tam giác có hình dáng giống hệt nhau nhưng kích thước có thể khác nhau như vậy gọi là **hai tam giác đồng dạng**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nắm vững định nghĩa hai tam giác đồng dạng và đọc **đúng thứ tự các đỉnh tương ứng**;
- tính **tỉ số đồng dạng $$k$$**, độ dài các cạnh tương ứng và chu vi của tam giác đồng dạng;
- vận dụng định lí đường thẳng song song tạo thành tam giác mới đồng dạng với tam giác đã cho để giải quyết các bài toán hình học và đo đạc thực tế.

</div>

## Bài toán mở đầu

Vào khoảng thế kỉ VI trước Công nguyên, nhà toán học Hy Lạp cổ đại Thalès khi đến Ai Cập đã khiến nhiều người kinh ngạc khi đo được chiều cao của Đại Kim Tự Tháp Khufu mà không cần trèo lên đỉnh. Ông chỉ cắm một chiếc gậy thẳng đứng xuống bãi cát phẳng, đợi đến thời điểm độ dài bóng của chiếc gậy đúng bằng chiều cao của chính chiếc gậy, rồi lập tức đo độ dài bóng của kim tự tháp.

Thực ra, ngay cả vào bất kì thời điểm nào trong ngày có nắng, tia sáng mặt trời chiếu xuống mặt đất đều song song với nhau, tạo với mặt đất phẳng những góc bằng nhau. Tam giác vuông tạo bởi chiếc gậy và bóng của nó cùng tam giác vuông tạo bởi chiều cao kim tự tháp và bóng kim tự tháp có hình dáng giống hệt nhau, chỉ khác nhau về kích thước.

**Câu hỏi:** Nếu chiếc gậy cao $$1{,}5\text{ m}$$ đổ bóng dài $$2\text{ m}$$, còn bóng của kim tự tháp dài $$196\text{ m}$$ (tính từ tâm đáy đến đỉnh bóng), làm thế nào để tính ngay được chiều cao của kim tự tháp mà không cần biết số đo góc của tia nắng?

## Trực giác và Khám phá

Hãy tưởng tượng bạn có một hình tam giác cắt từ bìa cứng và đặt nó trước một máy phóng ảnh. Khi phóng to ảnh lên gấp $$2$$ lần hoặc thu nhỏ lại còn $$\dfrac{1}{2}$$ lần, mọi góc của tam giác không hề thay đổi: góc $$60^\circ$$ vẫn là $$60^\circ$$, góc vuông vẫn là góc vuông. Điều duy nhất thay đổi là độ dài mỗi cạnh đều được nhân với cùng một số dương $$k$$:

$$\text{Độ dài cạnh mới} = k \times \text{Độ dài cạnh cũ}.$$

Nếu bạn kéo dãn tam giác chỉ theo chiều ngang mà giữ nguyên chiều dọc, các góc sẽ bị méo đi và hai tam giác không còn giống nhau về hình dáng nữa. Vì vậy, **giữ nguyên hình dáng** đòi hỏi đồng thời hai điều kiện: các góc tương ứng bằng nhau và các cạnh tương ứng tỉ lệ theo cùng một hệ số $$k$$.

Một điểm cực kì quan trọng khi làm việc với tam giác đồng dạng là **thứ tự các đỉnh**. Khi viết $$\triangle A'B'C' \backsim \triangle ABC$$, ta ngầm quy ước đỉnh $$A'$$ ứng với $$A$$, đỉnh $$B'$$ ứng với $$B$$, và đỉnh $$C'$$ ứng với $$C$$. Chỉ cần đổi chỗ hai chữ cái ở một vế, toàn bộ cặp cạnh tương ứng sẽ thay đổi theo.

Vậy làm sao tạo ra một tam giác mới đồng dạng với $$\triangle ABC$$ cho trước? Hãy kẻ một đường thẳng $$d$$ song song với cạnh $$BC$$, cắt hai cạnh $$AB, AC$$ lần lượt tại $$M, N$$. Nhờ $$MN \parallel BC$$, các cặp góc đồng vị bằng nhau ($$\widehat{AMN} = \widehat{B}$$, $$\widehat{ANM} = \widehat{C}$$), còn góc $$\widehat{A}$$ là góc chung nên hình dáng được bảo toàn. Đồng thời, theo hệ quả định lí Thalès, ba cạnh của $$\triangle AMN$$ tỉ lệ với ba cạnh của $$\triangle ABC$$. Điều đó dẫn đến định lí quan trọng liên kết định lí Thalès với tam giác đồng dạng.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hai tam giác đồng dạng).** Tam giác $$A'B'C'$$ gọi là **đồng dạng** với tam giác $$ABC$$ (kí hiệu $$\triangle A'B'C' \backsim \triangle ABC$$) nếu:

$$\widehat{A'} = \widehat{A}, \quad \widehat{B'} = \widehat{B}, \quad \widehat{C'} = \widehat{C} \qquad \text{và} \qquad \dfrac{A'B'}{AB} = \dfrac{B'C'}{BC} = \dfrac{C'A'}{CA} = k.$$

Số $$k > 0$$ gọi là **tỉ số đồng dạng** của $$\triangle A'B'C'$$ đối với $$\triangle ABC$$.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter33/22_01_dong_dang.svg' | relative_url }}" alt="Hai tam giác đồng dạng" style="max-width:410px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-statement" markdown="1">
**Tính chất cơ bản.** Từ định nghĩa hai tam giác đồng dạng, ta suy ra:
1. **Tính phản xạ:** Mỗi tam giác đồng dạng với chính nó theo tỉ số đồng dạng $$k = 1$$ (hai tam giác bằng nhau là hai tam giác đồng dạng với $$k = 1$$).
2. **Tính đối xứng:** Nếu $$\triangle A'B'C' \backsim \triangle ABC$$ theo tỉ số $$k$$ thì $$\triangle ABC \backsim \triangle A'B'C'$$ theo tỉ số $$\dfrac{1}{k}$$.
3. **Tính bắc cầu:** Nếu $$\triangle A''B''C'' \backsim \triangle A'B'C'$$ theo tỉ số $$k_1$$ và $$\triangle A'B'C' \backsim \triangle ABC$$ theo tỉ số $$k_2$$ thì $$\triangle A''B''C'' \backsim \triangle ABC$$ theo tỉ số $$k_1 \cdot k_2$$.
4. **Tỉ số chu vi:** Nếu $$\triangle A'B'C' \backsim \triangle ABC$$ theo tỉ số $$k$$ thì tỉ số hai chu vi cũng bằng $$k$$:

$$\dfrac{P_{\triangle A'B'C'}}{P_{\triangle ABC}} = \dfrac{A'B' + B'C' + C'A'}{AB + BC + CA} = k.$$
</div>

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Đường thẳng song song tạo tam giác đồng dạng).** Nếu một đường thẳng cắt hai cạnh của một tam giác và song song với cạnh còn lại thì nó tạo thành một tam giác mới **đồng dạng** với tam giác đã cho.

*Chú ý:* Định lí vẫn đúng trong trường hợp đường thẳng đó song song với một cạnh và cắt **phần kéo dài** của hai cạnh còn lại.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh (trường hợp cắt hai cạnh).** Xét $$\triangle ABC$$ và đường thẳng song song với $$BC$$ cắt $$AB$$ tại $$M$$, cắt $$AC$$ tại $$N$$.
- Về góc: $$\widehat{A}$$ chung; $$\widehat{AMN} = \widehat{B}$$ và $$\widehat{ANM} = \widehat{C}$$ (các cặp góc đồng vị vì $$MN \parallel BC$$).
- Về cạnh: theo hệ quả định lí Thalès, vì $$MN \parallel BC$$ nên

$$\dfrac{AM}{AB} = \dfrac{AN}{AC} = \dfrac{MN}{BC}.$$

Thoả mãn đủ cả ba góc tương ứng bằng nhau và ba cặp cạnh tương ứng tỉ lệ, suy ra $$\triangle AMN \backsim \triangle ABC$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Viết sai thứ tự đỉnh:** Nếu $$\triangle MNP \backsim \triangle ABC$$ thì cặp cạnh tương ứng là $$MN$$ với $$AB$$, $$NP$$ với $$BC$$, $$MP$$ với $$AC$$. Nhiều bạn viết nhầm tỉ số $$\dfrac{MN}{AC}$$ thay vì $$\dfrac{MN}{AB}$$ do không kiểm tra thứ tự chữ cái.
- **Nhầm chiều của tỉ số đồng dạng:** Tỉ số đồng dạng của $$\triangle A'B'C'$$ đối với $$\triangle ABC$$ là $$k = \dfrac{A'B'}{AB}$$ (lấy cạnh của tam giác đứng **trước** chia cho cạnh của tam giác đứng **sau** trong kí hiệu $$\backsim$$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Đọc đỉnh tương ứng và tính cạnh, góc).** Cho $$\triangle MNP \backsim \triangle ABC$$. Biết $$MN = 6\text{ cm}$$, $$MP = 9\text{ cm}$$, $$AB = 4\text{ cm}$$, $$BC = 5\text{ cm}$$, $$\widehat{A} = 50^\circ$$ và $$\widehat{B} = 70^\circ$$. Tính $$NP$$, $$AC$$ và số đo $$\widehat{P}$$.

**Lời giải.**
Vì $$\triangle MNP \backsim \triangle ABC$$ nên các đỉnh tương ứng là $$M \leftrightarrow A$$, $$N \leftrightarrow B$$, $$P \leftrightarrow C$$.
1. Tính góc: $$\widehat{C} = 180^\circ - (\widehat{A} + \widehat{B}) = 180^\circ - (50^\circ + 70^\circ) = 60^\circ$$. Do đó $$\widehat{P} = \widehat{C} = 60^\circ$$.
2. Tính tỉ số đồng dạng của $$\triangle MNP$$ đối với $$\triangle ABC$$:

$$k = \dfrac{MN}{AB} = \dfrac{6}{4} = \dfrac{3}{2}.$$

3. Từ dãy tỉ số bằng nhau $$\dfrac{MN}{AB} = \dfrac{NP}{BC} = \dfrac{MP}{AC} = \dfrac{3}{2}$$, ta có:

$$NP = \dfrac{3}{2} \cdot BC = \dfrac{3}{2} \cdot 5 = 7{,}5\text{ cm}, \qquad AC = \dfrac{MP}{\frac{3}{2}} = 9 \cdot \dfrac{2}{3} = 6\text{ cm}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Vận dụng Định lí 1 và tỉ số chu vi).** Cho $$\triangle ABC$$ có $$MN \parallel BC$$ ($$M \in AB, N \in AC$$), biết $$AM = 3\text{ cm}$$, $$MB = 6\text{ cm}$$ và chu vi $$\triangle ABC$$ bằng $$24\text{ cm}$$. Tính chu vi $$\triangle AMN$$.

**Lời giải.**
Ta có $$AB = AM + MB = 3 + 6 = 9\text{ cm}$$.
Vì $$MN \parallel BC$$ nên theo Định lí 1, $$\triangle AMN \backsim \triangle ABC$$ với tỉ số đồng dạng:

$$k = \dfrac{AM}{AB} = \dfrac{3}{9} = \dfrac{1}{3}.$$

Vì tỉ số chu vi bằng tỉ số đồng dạng nên chu vi $$\triangle AMN$$ là:

$$P_{\triangle AMN} = \dfrac{1}{3} \cdot P_{\triangle ABC} = \dfrac{1}{3} \cdot 24 = 8\text{ cm}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Đường thẳng cắt phần kéo dài của hai cạnh).** Cho $$\triangle ABC$$ có $$AB = 4\text{ cm}$$, $$AC = 5\text{ cm}$$, $$BC = 6\text{ cm}$$. Trên tia đối của tia $$AB$$ lấy điểm $$D$$ sao cho $$AD = 2\text{ cm}$$. Đường thẳng qua $$D$$ song song với $$BC$$ cắt tia đối của tia $$AC$$ tại $$E$$. Chứng minh $$\triangle ADE \backsim \triangle ABC$$ và tính $$DE, AE$$.

**Lời giải.**
Đường thẳng $$DE$$ song song với $$BC$$ cắt phần kéo dài của hai cạnh $$AB$$ và $$AC$$ (về phía đỉnh $$A$$), nên theo Định lí 1 (trường hợp cắt phần kéo dài), $$\triangle ADE \backsim \triangle ABC$$.

Tỉ số đồng dạng của $$\triangle ADE$$ đối với $$\triangle ABC$$ là:

$$k = \dfrac{AD}{AB} = \dfrac{2}{4} = \dfrac{1}{2}.$$

Suy ra:

$$DE = k \cdot BC = \dfrac{1}{2} \cdot 6 = 3\text{ cm}, \qquad AE = k \cdot AC = \dfrac{1}{2} \cdot 5 = 2{,}5\text{ cm}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tính chất bắc cầu).** Cho ba tam giác thỏa mãn $$\triangle A_1B_1C_1 \backsim \triangle A_2B_2C_2$$ theo tỉ số $$k_1 = \dfrac{2}{3}$$ và $$\triangle A_2B_2C_2 \backsim \triangle A_3B_3C_3$$ theo tỉ số $$k_2 = \dfrac{9}{4}$$. Biết chu vi $$\triangle A_3B_3C_3$$ bằng $$20\text{ cm}$$, tính tỉ số đồng dạng của $$\triangle A_1B_1C_1$$ đối với $$\triangle A_3B_3C_3$$ và chu vi $$\triangle A_1B_1C_1$$.

**Lời giải.**
Theo tính chất bắc cầu, $$\triangle A_1B_1C_1 \backsim \triangle A_3B_3C_3$$ với tỉ số đồng dạng:

$$k = k_1 \cdot k_2 = \dfrac{2}{3} \cdot \dfrac{9}{4} = \dfrac{3}{2}.$$

Do đó chu vi $$\triangle A_1B_1C_1$$ là:

$$P_{\triangle A_1B_1C_1} = \dfrac{3}{2} \cdot P_{\triangle A_3B_3C_3} = \dfrac{3}{2} \cdot 20 = 30\text{ cm}.$$
</div>

## Ứng dụng

Khái niệm hai tam giác đồng dạng và đường thẳng song song xuất hiện rộng rãi trong nhiều lĩnh vực:

- **Đo chiều cao gián tiếp bằng bóng nắng:** Trở lại bài toán của Thalès ở phần mở đầu, hai tam giác vuông tạo bởi gậy – bóng gậy và kim tự tháp – bóng kim tự tháp đồng dạng với nhau. Tỉ số $$\dfrac{H}{1{,}5} = \dfrac{196}{2}$$ cho ngay chiều cao kim tự tháp $$H = 1{,}5 \cdot 98 = 147\text{ m}$$ (rất sát với chiều cao ban đầu khoảng $$146{,}6\text{ m}$$ của Kim Tự Tháp Khufu).
- **Thiết kế giàn kèo mái nhà:** Trong xây dựng, các thanh giằng ngang song song với đáy mái tạo thành các tam giác đồng dạng lồng vào nhau, giúp kĩ sư tính nhanh chiều dài từng thanh thép cần cắt chỉ từ kích thước khung ngoài.
- **Đồ họa máy tính và bản vẽ kĩ thuật:** Khi thu phóng một đối tượng dạng lưới tam giác (triangle mesh) trên màn hình, phần mềm nhân tọa độ các đỉnh với cùng một tỉ số $$k$$ để hình ảnh phóng to không bị biến dạng.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa hai tam giác đồng dạng và tỉ số đồng dạng k]({{ site.baseurl }}/public/images/chapter33/ex_22_01_similar_ratio.svg)

Cho $$\triangle ABC \backsim \triangle DEF$$ với $$AB = 6\text{ cm}$$, $$BC = 9\text{ cm}$$, $$CA = 12\text{ cm}$$ và $$DE = 4\text{ cm}$$.
1. Tìm tỉ số đồng dạng của $$\triangle ABC$$ đối với $$\triangle DEF$$ và tỉ số đồng dạng của $$\triangle DEF$$ đối với $$\triangle ABC$$.
2. Tính độ dài các cạnh $$EF, DF$$ và chu vi $$\triangle DEF$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Tỉ số đồng dạng của $$\triangle ABC$$ đối với $$\triangle DEF$$ là $$k_1 = \dfrac{AB}{DE} = \dfrac{6}{4} = \dfrac{3}{2}$$.
   Tỉ số đồng dạng của $$\triangle DEF$$ đối với $$\triangle ABC$$ là $$k_2 = \dfrac{1}{k_1} = \dfrac{2}{3}$$.
2. Ta có $$EF = \dfrac{2}{3} \cdot BC = \dfrac{2}{3} \cdot 9 = 6\text{ cm}$$ và $$DF = \dfrac{2}{3} \cdot CA = \dfrac{2}{3} \cdot 12 = 8\text{ cm}$$.
   Chu vi $$\triangle DEF$$ là $$4 + 6 + 8 = 18\text{ cm}$$ (đúng bằng $$\dfrac{2}{3} \cdot (6 + 9 + 12) = 18\text{ cm}$$).

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa quy tắc thứ tự đỉnh tương ứng khi viết đồng dạng]({{ site.baseurl }}/public/images/chapter33/ex_22_01_order_trap.svg)

Cho $$\triangle ABC$$ có các cạnh $$AB = 5\text{ cm}$$, $$BC = 7\text{ cm}$$, $$AC = 8\text{ cm}$$. Tam giác $$PQR$$ đồng dạng với $$\triangle ABC$$ và có chu vi bằng $$60\text{ cm}$$. Một bạn học sinh viết rằng $$PQ = 15\text{ cm}$$, $$QR = 24\text{ cm}$$, $$PR = 21\text{ cm}$$. Bạn đó viết đúng hay sai? Nếu sai, hãy sửa lại cho đúng.

<details markdown="1">
<summary>Đáp án</summary>

Bạn học sinh viết **sai thứ tự cạnh tương ứng**.
Chu vi $$\triangle ABC$$ là $$5 + 7 + 8 = 20\text{ cm}$$. Tỉ số đồng dạng của $$\triangle PQR$$ đối với $$\triangle ABC$$ là $$k = \dfrac{60}{20} = 3$$.
Vì $$\triangle PQR \backsim \triangle ABC$$ nên $$PQ$$ ứng với $$AB$$, $$QR$$ ứng với $$BC$$, $$PR$$ ứng với $$AC$$.
Do đó độ dài đúng phải là: $$PQ = 3 \cdot 5 = 15\text{ cm}$$, $$QR = 3 \cdot 7 = 21\text{ cm}$$, $$PR = 3 \cdot 8 = 24\text{ cm}$$.

</details>

### Bậc 3: Phân tích và Chứng minh

Cho tam giác $$ABC$$, gọi $$M, N, P$$ lần lượt là trung điểm của các cạnh $$BC, CA, AB$$. Chứng minh $$\triangle MNP \backsim \triangle ABC$$ và tìm tỉ số đồng dạng của $$\triangle MNP$$ đối với $$\triangle ABC$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$P, N$$ là trung điểm của $$AB, AC$$ nên $$PN$$ là đường trung bình của $$\triangle ABC \implies PN \parallel BC$$ và $$PN = \dfrac{1}{2}BC$$.
Tương tự, $$MN \parallel AB$$ và $$MN = \dfrac{1}{2}AB$$; $$MP \parallel AC$$ và $$MP = \dfrac{1}{2}AC$$.
Vì $$PN \parallel BC$$ và $$MN \parallel AB$$ nên tứ giác $$BMNP$$ là hình bình hành, suy ra $$\widehat{MNP} = \widehat{B}$$ (hai góc đối của hình bình hành).
Tương tự, tứ giác $$ANMP$$ là hình bình hành nên $$\widehat{NMP} = \widehat{A}$$; tứ giác $$CPNM$$ là hình bình hành nên $$\widehat{MPN} = \widehat{C}$$.
Mặt khác $$\dfrac{MN}{AB} = \dfrac{NP}{BC} = \dfrac{MP}{AC} = \dfrac{1}{2}$$.
Theo định nghĩa, $$\triangle MNP \backsim \triangle ABC$$ với tỉ số đồng dạng $$k = \dfrac{1}{2}$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh khái niệm "hai tam giác bằng nhau" và "hai tam giác đồng dạng" theo các tiêu chí: điều kiện về góc, điều kiện về cạnh, tỉ số đồng dạng và chu vi. Cho biết phát biểu sau đúng hay sai và giải thích: *"Nếu hai tam giác có chu vi bằng nhau và đồng dạng với nhau thì hai tam giác đó bằng nhau."*

<details markdown="1">
<summary>Đáp án</summary>

| Tiêu chí | Hai tam giác bằng nhau | Hai tam giác đồng dạng |
| :--- | :--- | :--- |
| Các góc tương ứng | Bằng nhau | Bằng nhau |
| Các cạnh tương ứng | Bằng nhau | Tỉ lệ theo tỉ số $$k > 0$$ |
| Tỉ số đồng dạng | Luôn bằng $$1$$ | Có thể là bất kì số dương $$k$$ nào |
| Chu vi | Bằng nhau | Tỉ lệ theo $$k$$ |

Phát biểu *"Nếu hai tam giác có chu vi bằng nhau và đồng dạng với nhau thì hai tam giác đó bằng nhau"* là **đúng**. Vì tỉ số chu vi bằng tỉ số đồng dạng $$k$$. Khi hai chu vi bằng nhau thì $$k = 1$$, suy ra mọi cặp cạnh tương ứng đều bằng nhau và các góc tương ứng bằng nhau, nên hai tam giác đó bằng nhau.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu ta lấy một điểm $$O$$ bất kì nằm trong $$\triangle ABC$$ và nối $$OA, OB, OC$$, sau đó lấy trung điểm $$A', B', C'$$ lần lượt của $$OA, OB, OC$$. Theo em, $$\triangle A'B'C'$$ có đồng dạng với $$\triangle ABC$$ không? Hãy thử giải thích dựa trên Định lí 1 (gợi ý: xét đường trung bình trong các tam giác $$OAB, OBC, OCA$$).
2. Hai tam giác có diện tích bằng nhau và đồng dạng với nhau thì có nhất thiết bằng nhau không?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho $$\triangle MNP \backsim \triangle ABC$$ theo tỉ số $$k = \dfrac{2}{3}$$. Biết $$AB = 9\text{ cm}$$, tính $$MN$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\dfrac{MN}{AB} = \dfrac{2}{3} \implies MN = \dfrac{2}{3} \cdot 9 = 6\text{ cm}$$.

</details>

**Bài tập 2 (Thông hiểu).** Cho $$\triangle ABC$$ có $$AB = 4\text{ cm}, BC = 6\text{ cm}, AC = 5\text{ cm}$$, biết $$\triangle DEF \backsim \triangle ABC$$ với chu vi $$\triangle DEF$$ bằng $$30\text{ cm}$$. Tính các cạnh của $$\triangle DEF$$.

<details markdown="1">
<summary>Đáp án</summary>

Chu vi $$\triangle ABC = 4 + 6 + 5 = 15\text{ cm}$$.
Tỉ số đồng dạng $$k = \dfrac{30}{15} = 2$$.
Vậy $$DE = 8\text{ cm}$$, $$EF = 12\text{ cm}$$, $$DF = 10\text{ cm}$$.

</details>

**Bài tập 3 (Vận dụng).** Cho hình thang $$ABCD$$ ($$AB \parallel CD$$), hai đường chéo $$AC$$ và $$BD$$ cắt nhau tại $$O$$. Chứng minh $$\triangle OAB \backsim \triangle OCD$$.

<details markdown="1">
<summary>Đáp án</summary>

Trong $$\triangle OCD$$, đường thẳng $$AB \parallel CD$$ cắt hai đường thẳng chứa hai cạnh $$OC$$ và $$OD$$ (kéo dài qua $$O$$). Theo Định lí 1 (trường hợp cắt phần kéo dài), $$\triangle OAB \backsim \triangle OCD$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- $$\triangle A'B'C' \backsim \triangle ABC$$ khi và chỉ khi $$\widehat{A'} = \widehat{A}, \widehat{B'} = \widehat{B}, \widehat{C'} = \widehat{C}$$ và $$\dfrac{A'B'}{AB} = \dfrac{B'C'}{BC} = \dfrac{C'A'}{CA} = k$$.
- Luôn viết **đúng thứ tự đỉnh tương ứng** khi kí hiệu $$\backsim$$. Tỉ số hai chu vi bằng tỉ số đồng dạng $$k$$.
- Một đường thẳng song song với một cạnh của tam giác và cắt hai cạnh còn lại (hoặc phần kéo dài của chúng) tạo thành một tam giác mới đồng dạng với tam giác đã cho.
</div>
