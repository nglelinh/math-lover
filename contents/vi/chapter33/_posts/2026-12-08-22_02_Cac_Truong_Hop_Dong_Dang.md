---
layout: post
title: "Các trường hợp đồng dạng của hai tam giác"
chapter: '33'
order: 2
lang: vi
categories:
- chapter33
lesson_type: required
excerpt: "Ba trường hợp đồng dạng của hai tam giác (c.c.c, c.g.c, g.g) và tính chất tỉ số đường cao, tỉ số diện tích."
---

Để chứng minh hai tam giác đồng dạng theo đúng định nghĩa, ta phải kiểm tra đủ cả $$3$$ cặp góc bằng nhau và $$3$$ tỉ số cạnh bằng nhau — việc này khá dài dòng và nhiều khi không đo đạc hết được. Cũng giống như ba trường hợp bằng nhau của tam giác ở lớp 7, ta chỉ cần một trong ba dấu hiệu gọn hơn nhiều: **c.c.c**, **c.g.c** hoặc chỉ cần **2 cặp góc bằng nhau (g.g)**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết và vận dụng thành thạo $$3$$ trường hợp đồng dạng của hai tam giác: **c.c.c**, **c.g.c** và **g.g**;
- chứng minh các đẳng thức tích độ dài (như $$AE \cdot AB = AD \cdot AC$$) bằng cách lập tỉ lệ từ hai tam giác đồng dạng;
- tính tỉ số đường cao tương ứng ($$k$$) và **tỉ số diện tích** ($$k^2$$) của hai tam giác đồng dạng.

</div>

## Bài toán mở đầu

Hai kĩ sư trắc địa cần kiểm tra xem một khu đất hình tam giác $$ABC$$ trên bản đồ có đồng dạng với thửa đất $$A'B'C'$$ ngoài thực địa hay không. Ở khu đất thứ nhất, họ đo được độ dài cả ba cạnh là $$40\text{ m}$$, $$60\text{ m}$$ và $$80\text{ m}$$. Ở khu đất thứ hai, một cạnh nằm sát hồ nước nên không thể kéo thước đo trực tiếp, họ chỉ đo được hai cạnh dài $$60\text{ m}$$, $$90\text{ m}$$ và góc xen giữa hai cạnh đó bằng đúng góc tương ứng trên bản đồ.

**Câu hỏi:** Chỉ với hai cạnh tỉ lệ và góc xen giữa bằng nhau (chưa biết cạnh thứ ba và hai góc còn lại), hai kĩ sư có thể khẳng định hai tam giác đó đồng dạng với nhau hay không?

## Trực giác và Khám phá

Vì sao ta không cần kiểm tra đủ cả $$6$$ điều kiện của định nghĩa? Hãy nhớ lại ý tưởng xây dựng các trường hợp bằng nhau ở lớp 7: một tam giác hoàn toàn được xác định hình dáng khi biết tỉ lệ ba cạnh (vì khung tam giác cứng, không bị bẻ méo), hoặc biết tỉ lệ hai cạnh cùng góc kẹp giữa, hoặc biết hai góc.

Cụ thể, cách chứng minh cả ba trường hợp đồng dạng đều đi theo một chiến lược thống nhất gồm hai nhịp:
1. Từ tam giác lớn hơn $$\triangle ABC$$, đặt lên cạnh $$AB$$ đoạn $$AM = A'B'$$ (hoặc tỉ lệ thích hợp) rồi kẻ đường thẳng song song với $$BC$$ cắt $$AC$$ tại $$N$$. Theo Định lí 1 bài trước, ta thu được $$\triangle AMN \backsim \triangle ABC$$.
2. Dùng các trường hợp **bằng nhau** của tam giác (c.c.c, c.g.c, g.c.g) để chứng minh $$\triangle AMN = \triangle A'B'C'$$. Khi đó $$\triangle A'B'C'$$ nghiễm nhiên đồng dạng với $$\triangle ABC$$!

Đặc biệt ở trường hợp thứ ba, vì tổng ba góc trong mọi tam giác luôn bằng $$180^\circ$$, nên chỉ cần **hai cặp góc bằng nhau** thì cặp góc thứ ba tự động bằng nhau ($$\widehat{C'} = 180^\circ - \widehat{A'} - \widehat{B'} = \widehat{C}$$). Do đó trường hợp g.c.g rút gọn thành **g.g (góc – góc)** — dấu hiệu ngắn gọn và hay gặp nhất trong chứng minh hình học!

Ngoài ra, khi phóng to một tam giác theo tỉ số $$k$$, mọi đoạn thẳng gắn liền với tam giác (như đường cao, trung tuyến, phân giác) đều dài gấp $$k$$ lần. Nhưng **diện tích** thì tăng gấp $$k^2$$ lần, bởi vì diện tích bằng một nửa tích của đáy và chiều cao: cả đáy và chiều cao đều nhân với $$k$$, nên diện tích nhân với $$k \cdot k = k^2$$.

## Định nghĩa và Kết quả chính

<div class="textbook-theorem" markdown="1">
**Định lí 1 (Ba trường hợp đồng dạng của hai tam giác).** Hai tam giác $$\triangle A'B'C'$$ và $$\triangle ABC$$ đồng dạng nếu thỏa mãn một trong ba điều kiện sau:
1. **Cạnh – cạnh – cạnh (c.c.c):** Nếu ba cạnh của tam giác này tỉ lệ với ba cạnh của tam giác kia:

$$\dfrac{A'B'}{AB} = \dfrac{B'C'}{BC} = \dfrac{C'A'}{CA} \implies \triangle A'B'C' \backsim \triangle ABC.$$

2. **Cạnh – góc – cạnh (c.g.c):** Nếu hai cạnh của tam giác này tỉ lệ với hai cạnh của tam giác kia và hai góc tạo bởi các cặp cạnh đó bằng nhau:

$$\dfrac{A'B'}{AB} = \dfrac{A'C'}{AC} \quad \text{và} \quad \widehat{A'} = \widehat{A} \implies \triangle A'B'C' \backsim \triangle ABC.$$

3. **Góc – góc (g.g):** Nếu hai góc của tam giác này lần lượt bằng hai góc của tam giác kia:

$$\widehat{A'} = \widehat{A} \quad \text{và} \quad \widehat{B'} = \widehat{B} \implies \triangle A'B'C' \backsim \triangle ABC.$$
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Tỉ số đường cao và tỉ số diện tích).** Nếu $$\triangle A'B'C' \backsim \triangle ABC$$ theo tỉ số đồng dạng $$k$$ thì:
- Tỉ số hai đường cao tương ứng bằng **$$k$$** (tương tự với tỉ số hai đường trung tuyến, tỉ số hai đường phân giác tương ứng).
- Tỉ số hai diện tích bằng **$$k^2$$**:

$$\dfrac{S_{\triangle A'B'C'}}{S_{\triangle ABC}} = k^2.$$
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh tính chất tỉ số đường cao và diện tích.** Kẻ hai đường cao tương ứng $$A'H' \perp B'C'$$ và $$AH \perp BC$$.
Hai tam giác vuông $$\triangle A'B'H'$$ và $$\triangle ABH$$ có $$\widehat{B'} = \widehat{B}$$ (vì $$\triangle A'B'C' \backsim \triangle ABC$$) và $$\widehat{A'H'B'} = \widehat{AHB} = 90^\circ$$, nên $$\triangle A'B'H' \backsim \triangle ABH$$ (g.g).
Suy ra $$\dfrac{A'H'}{AH} = \dfrac{A'B'}{AB} = k$$. Khi đó, tỉ số diện tích là:

$$\dfrac{S_{\triangle A'B'C'}}{S_{\triangle ABC}} = \dfrac{\frac{1}{2} A'H' \cdot B'C'}{\frac{1}{2} AH \cdot BC} = \dfrac{A'H'}{AH} \cdot \dfrac{B'C'}{BC} = k \cdot k = k^2.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Góc không xen giữa trong trường hợp c.g.c:** Điều kiện c.g.c yêu cầu góc bằng nhau phải là góc **xen giữa** hai cặp cạnh tỉ lệ. Nếu góc đó nằm đối diện một trong hai cạnh thì hai tam giác chưa chắc đồng dạng.
- **Quên bình phương khi tính diện tích:** Nhiều bạn nhầm rằng tỉ số diện tích bằng $$k$$ giống như tỉ số chu vi và đường cao. Hãy nhớ: độ dài (1 chiều) nhân với $$k$$, còn diện tích (2 chiều) phải nhân với $$k^2$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Trường hợp c.c.c và tỉ số chu vi, diện tích).** Cho $$\triangle ABC$$ có $$AB = 4\text{ cm}, BC = 6\text{ cm}, AC = 8\text{ cm}$$ và $$\triangle DEF$$ có $$DE = 6\text{ cm}, EF = 9\text{ cm}, DF = 12\text{ cm}$$. Chứng minh $$\triangle ABC \backsim \triangle DEF$$, tính tỉ số chu vi và tỉ số diện tích của $$\triangle ABC$$ đối với $$\triangle DEF$$.

**Lời giải.**
Ta so sánh tỉ số các cặp cạnh tương ứng (xếp theo thứ tự từ nhỏ đến lớn):

$$\dfrac{AB}{DE} = \dfrac{4}{6} = \dfrac{2}{3}, \qquad \dfrac{BC}{EF} = \dfrac{6}{9} = \dfrac{2}{3}, \qquad \dfrac{AC}{DF} = \dfrac{8}{12} = \dfrac{2}{3}.$$

Vì $$\dfrac{AB}{DE} = \dfrac{BC}{EF} = \dfrac{AC}{DF} = \dfrac{2}{3}$$ nên $$\triangle ABC \backsim \triangle DEF$$ (c.c.c) với tỉ số đồng dạng $$k = \dfrac{2}{3}$$.
- Tỉ số chu vi: $$\dfrac{P_{\triangle ABC}}{P_{\triangle DEF}} = k = \dfrac{2}{3}$$.
- Tỉ số diện tích: $$\dfrac{S_{\triangle ABC}}{S_{\triangle DEF}} = k^2 = \left(\dfrac{2}{3}\right)^2 = \dfrac{4}{9}$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Trường hợp c.g.c khi đổi thứ tự đỉnh).** Cho $$\triangle ABC$$ có $$AB = 6\text{ cm}, AC = 9\text{ cm}, BC = 12\text{ cm}$$. Trên cạnh $$AB$$ lấy điểm $$M$$ sao cho $$AM = 3\text{ cm}$$, trên cạnh $$AC$$ lấy điểm $$N$$ sao cho $$AN = 2\text{ cm}$$. Chứng minh $$\triangle AMN \backsim \triangle ACB$$ và tính độ dài $$MN$$.

**Lời giải.**
Xét $$\triangle AMN$$ và $$\triangle ACB$$, ta có:
- $$\widehat{A}$$ là góc chung;
- $$\dfrac{AM}{AC} = \dfrac{3}{9} = \dfrac{1}{3}$$ và $$\dfrac{AN}{AB} = \dfrac{2}{6} = \dfrac{1}{3}$$, suy ra $$\dfrac{AM}{AC} = \dfrac{AN}{AB}$$.

Vì góc $$\widehat{A}$$ xen giữa hai cặp cạnh tỉ lệ trên nên $$\triangle AMN \backsim \triangle ACB$$ (c.g.c).
Từ đó suy ra:

$$\dfrac{MN}{CB} = \dfrac{1}{3} \implies MN = \dfrac{1}{3} \cdot 12 = 4\text{ cm}.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Trường hợp g.g và chứng minh đẳng thức tích).** Cho $$\triangle ABC$$ nhọn có hai đường cao $$BD$$ và $$CE$$ cắt nhau tại $$H$$.
a) Chứng minh $$AE \cdot AB = AD \cdot AC$$.
b) Chứng minh $$\triangle ADE \backsim \triangle ABC$$.

**Lời giải.**
a) Xét $$\triangle ABD$$ và $$\triangle ACE$$ có:
- $$\widehat{ADB} = \widehat{AEC} = 90^\circ$$ (vì $$BD \perp AC$$ và $$CE \perp AB$$);
- $$\widehat{A}$$ là góc chung.

Suy ra $$\triangle ABD \backsim \triangle ACE$$ (g.g). Do đó $$\dfrac{AB}{AC} = \dfrac{AD}{AE}$$, nhân chéo ta được $$AE \cdot AB = AD \cdot AC$$.

b) Từ $$AE \cdot AB = AD \cdot AC$$ suy ra $$\dfrac{AD}{AB} = \dfrac{AE}{AC}$$. Xét $$\triangle ADE$$ và $$\triangle ABC$$ có $$\dfrac{AD}{AB} = \dfrac{AE}{AC}$$ và $$\widehat{A}$$ chung, nên $$\triangle ADE \backsim \triangle ABC$$ (c.g.c).
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter33/22_02_vd3_hai_duong_cao.svg' | relative_url }}" alt="Hai đường cao BD và CE tạo cặp tam giác đồng dạng" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tính diện tích qua tỉ số $$k^2$$).** Cho $$\triangle ABC$$ có $$MN \parallel BC$$ ($$M \in AB, N \in AC$$), biết $$AM = 2\text{ cm}$$, $$MB = 3\text{ cm}$$ và diện tích $$\triangle AMN$$ bằng $$12\text{ cm}^2$$. Tính diện tích $$\triangle ABC$$ và diện tích hình thang $$BMNC$$.

**Lời giải.**
Ta có $$AB = AM + MB = 2 + 3 = 5\text{ cm}$$.
Vì $$MN \parallel BC$$ nên $$\triangle AMN \backsim \triangle ABC$$ với tỉ số đồng dạng $$k = \dfrac{AM}{AB} = \dfrac{2}{5}$$.
Tỉ số diện tích của hai tam giác là:

$$\dfrac{S_{\triangle AMN}}{S_{\triangle ABC}} = k^2 = \left(\dfrac{2}{5}\right)^2 = \dfrac{4}{25}.$$

Suy ra diện tích $$\triangle ABC$$ là:

$$S_{\triangle ABC} = \dfrac{25}{4} \cdot S_{\triangle AMN} = \dfrac{25}{4} \cdot 12 = 75\text{ cm}^2.$$

Diện tích hình thang $$BMNC$$ là $$S_{BMNC} = S_{\triangle ABC} - S_{\triangle AMN} = 75 - 12 = 63\text{ cm}^2$$.
</div>

## Ứng dụng

Ba trường hợp đồng dạng và tính chất tỉ số diện tích là công cụ chính trong đo đạc và thiết kế:

- **Đo khoảng cách qua sông không cần bắc cầu:** Để đo bề rộng khúc sông $$AB$$, người ta chọn điểm $$C$$ trên bờ bên này sao cho nhìn thẳng tới $$A$$, rồi dựng hai đoạn thẳng song song hoặc hai góc bằng nhau trên mặt đất để tạo ra một tam giác nhỏ đồng dạng với $$\triangle ABC$$ theo trường hợp g.g. Chỉ cần đo các đoạn trên bờ là tính được $$AB$$.
- **Quy đổi diện tích trên bản đồ địa chính:** Trên bản đồ tỉ lệ $$1 : 1\,000$$ ($$k = \dfrac{1}{1\,000}$$), một thửa đất tam giác có diện tích $$5\text{ cm}^2$$ sẽ có diện tích thực tế là $$5 \cdot 1\,000^2 = 5\,000\,000\text{ cm}^2 = 500\text{ m}^2$$.
- **Quang học và nhiếp ảnh:** Tia sáng đi qua tâm ống kính máy ảnh tạo ra hai tam giác đồng dạng theo trường hợp g.g (hai góc đối đỉnh và hai góc vuông), giúp kĩ sư tính chính xác kích thước ảnh thu được trên cảm biến từ khoảng cách tới vật thể.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa tỉ số diện tích bằng bình phương tỉ số đồng dạng]({{ site.baseurl }}/public/images/chapter33/ex_22_02_area_k2.svg)

Cho $$\triangle ABC \backsim \triangle DEF$$ theo tỉ số đồng dạng $$k = \dfrac{3}{5}$$. Biết đường cao $$AH$$ của $$\triangle ABC$$ dài $$6\text{ cm}$$ và diện tích $$\triangle DEF$$ bằng $$50\text{ cm}^2$$.
1. Tính độ dài đường cao tương ứng $$DK$$ của $$\triangle DEF$$.
2. Tính diện tích $$\triangle ABC$$.

<details markdown="1">
<summary>Đáp án</summary>

1. Tỉ số đường cao tương ứng bằng $$k$$: $$\dfrac{AH}{DK} = \dfrac{3}{5} \implies DK = 6 \cdot \dfrac{5}{3} = 10\text{ cm}$$.
2. Tỉ số diện tích bằng $$k^2 = \left(\dfrac{3}{5}\right)^2 = \dfrac{9}{25}$$, suy ra $$S_{\triangle ABC} = 50 \cdot \dfrac{9}{25} = 18\text{ cm}^2$$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa bẫy góc xen giữa trong trường hợp đồng dạng c-g-c]({{ site.baseurl }}/public/images/chapter33/ex_22_02_sas_sim_trap.svg)

Xét hai tam giác $$\triangle ABC$$ và $$\triangle DEF$$ có $$\dfrac{AB}{DE} = \dfrac{BC}{EF} = \dfrac{1}{2}$$ và $$\widehat{A} = \widehat{D} = 50^\circ$$. Có thể kết luận $$\triangle ABC \backsim \triangle DEF$$ theo trường hợp c.g.c không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

**Không thể kết luận.** Trong điều kiện đã cho, hai cặp cạnh tỉ lệ là $$AB, BC$$ và $$DE, EF$$ tạo thành góc $$\widehat{B}$$ và $$\widehat{E}$$, nhưng giả thiết lại cho $$\widehat{A} = \widehat{D}$$ (không phải góc xen giữa). Nếu không có thêm dữ kiện (như biết góc đó tù hoặc vuông), có thể dựng được hai tam giác không đồng dạng thỏa mãn các dữ kiện trên.

</details>

### Bậc 3: Phân tích và Chứng minh

Cho $$\triangle ABC$$ có hai đường trung tuyến $$BM$$ và $$CN$$ cắt nhau tại $$G$$. Gọi $$P, Q$$ lần lượt là trung điểm của $$GB$$ và $$GC$$.
1. Chứng minh $$\triangle GMN \backsim \triangle GPQ$$ và tìm tỉ số đồng dạng.
2. So sánh diện tích $$\triangle GMN$$ và diện tích $$\triangle ABC$$ (biết $$MN \parallel BC$$ và $$MN = \dfrac{1}{2}BC$$).

<details markdown="1">
<summary>Đáp án</summary>

1. Vì $$M, N$$ là trung điểm của $$AC, AB$$ nên $$MN$$ là đường trung bình của $$\triangle ABC \implies MN \parallel BC$$ và $$MN = \dfrac{1}{2}BC$$.
   Tương tự, $$PQ$$ là đường trung bình của $$\triangle GBC \implies PQ \parallel BC$$ và $$PQ = \dfrac{1}{2}BC$$.
   Suy ra $$MN \parallel PQ$$ và $$MN = PQ$$. Xét $$\triangle GMN$$ và $$\triangle GPQ$$ có $$\widehat{GMN} = \widehat{GPQ}$$ và $$\widehat{GNM} = \widehat{GQP}$$ (so le trong), nên $$\triangle GMN \backsim \triangle GPQ$$ (g.g) với tỉ số $$k = \dfrac{MN}{PQ} = 1$$ (hai tam giác bằng nhau).
2. Vì trọng tâm $$G$$ chia trung tuyến $$BM$$ theo tỉ số $$\dfrac{GM}{BM} = \dfrac{1}{3}$$ nên hai tam giác $$GBC$$ và $$ABC$$ có chung đáy $$BC$$ và tỉ số đường cao hạ xuống $$BC$$ bằng $$\dfrac{1}{3}$$, suy ra $$S_{\triangle GBC} = \dfrac{1}{3} S_{\triangle ABC}$$.
   Mặt khác, $$MN \parallel BC$$ và $$MN = \dfrac{1}{2} BC$$ nên $$\triangle GMN \backsim \triangle GBC$$ (g.g) theo tỉ số $$k = \dfrac{1}{2}$$. Do đó $$S_{\triangle GMN} = \left(\dfrac{1}{2}\right)^2 S_{\triangle GBC} = \dfrac{1}{4} \cdot \dfrac{1}{3} S_{\triangle ABC} = \dfrac{1}{12} S_{\triangle ABC}$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

So sánh ba trường hợp đồng dạng của tam giác (c.c.c, c.g.c, g.g) với ba trường hợp bằng nhau của tam giác (c.c.c, c.g.c, g.c.g). Tại sao ở lớp 7 ta cần biết độ dài ít nhất một cạnh (g.c.g) mới kết luận được hai tam giác bằng nhau, còn lên lớp 8 chỉ cần 2 góc (g.g) đã kết luận được hai tam giác đồng dạng?

<details markdown="1">
<summary>Đáp án</summary>

- **Hai tam giác bằng nhau** đòi hỏi giống nhau cả về **hình dáng** lẫn **kích thước**. Hai góc chỉ cố định hình dáng (vì góc thứ ba xác định theo $$180^\circ$$), nhưng không cố định kích thước nên cần ít nhất một cạnh bằng nhau để khóa kích thước.
- **Hai tam giác đồng dạng** chỉ đòi hỏi giống nhau về **hình dáng** (kích thước có thể phóng to/thu nhỏ tùy ý theo $$k$$), nên chỉ cần hai góc bằng nhau là đủ hoàn toàn.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu một đường thẳng cắt hai cạnh của tam giác và chia tam giác đó thành một tam giác nhỏ và một hình thang có diện tích **bằng nhau**, thì tỉ số đồng dạng của tam giác nhỏ và tam giác ban đầu là bao nhiêu?
2. Trên mặt phẳng, cho đoạn thẳng $$AB$$ cố định. Nếu ta giữ nguyên độ dài $$AB$$ và dựng nhiều tam giác $$ABC$$ có cùng góc $$\widehat{C} = 60^\circ$$, các tam giác này có nhất thiết đồng dạng với nhau không?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho hai tam giác có độ dài các cạnh lần lượt là $$(3\text{ cm}; 4\text{ cm}; 5\text{ cm})$$ và $$(6\text{ cm}; 8\text{ cm}; 10\text{ cm})$$. Hai tam giác này có đồng dạng không? Tỉ số đồng dạng là bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

Có, vì $$\dfrac{6}{3} = \dfrac{8}{4} = \dfrac{10}{5} = 2$$. Hai tam giác đồng dạng theo trường hợp c.c.c với tỉ số đồng dạng $$k = 2$$ (hoặc $$\dfrac{1}{2}$$).

</details>

**Bài tập 2 (Thông hiểu).** Hai tam giác đồng dạng có tỉ số đồng dạng là $$k = \dfrac{2}{3}$$. Nếu diện tích tam giác lớn là $$45\text{ cm}^2$$, tính diện tích tam giác nhỏ.

<details markdown="1">
<summary>Đáp án</summary>

Tỉ số diện tích là $$k^2 = \left(\dfrac{2}{3}\right)^2 = \dfrac{4}{9}$$.
Diện tích tam giác nhỏ: $$45 \cdot \dfrac{4}{9} = 20\text{ cm}^2$$.

</details>

**Bài tập 3 (Vận dụng).** Cho hình thang $$ABCD$$ ($$AB \parallel CD$$), $$AB = 4\text{ cm}, CD = 9\text{ cm}$$, biết $$\widehat{DAB} = \widehat{DBC}$$. Chứng minh $$\triangle ABD \backsim \triangle BDC$$ và tính $$BD$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$AB \parallel CD$$ nên $$\widehat{ABD} = \widehat{BDC}$$ (so le trong).
Xét $$\triangle ABD$$ và $$\triangle BDC$$ có $$\widehat{DAB} = \widehat{DBC}$$ (GT) và $$\widehat{ABD} = \widehat{BDC}$$, suy ra $$\triangle ABD \backsim \triangle BDC$$ (g.g).
Suy ra $$\dfrac{AB}{BD} = \dfrac{BD}{DC} \implies BD^2 = AB \cdot DC = 4 \cdot 9 = 36 \implies BD = 6\text{ cm}$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Ba trường hợp đồng dạng của hai tam giác: **c.c.c** (ba cặp cạnh tỉ lệ), **c.g.c** (hai cặp cạnh tỉ lệ và **góc xen giữa** bằng nhau), **g.g** (hai cặp góc bằng nhau).
- Khi chứng minh đẳng thức tích dạng $$AB \cdot CD = EF \cdot GH$$, ta thường đưa về tỉ lệ thức và chọn hai tam giác đồng dạng theo trường hợp **g.g**.
- Nếu $$\triangle A'B'C' \backsim \triangle ABC$$ theo tỉ số $$k$$ thì tỉ số hai đường cao (trung tuyến, phân giác) tương ứng bằng $$k$$, còn tỉ số hai diện tích bằng **$$k^2$$**.
</div>
