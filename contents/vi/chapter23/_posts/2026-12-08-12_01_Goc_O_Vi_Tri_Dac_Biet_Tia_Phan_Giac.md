---
layout: post
title: "Góc ở vị trí đặc biệt và tia phân giác"
chapter: '23'
order: 1
lang: vi
categories:
- chapter23
lesson_type: required
excerpt: "Góc kề bù, hai góc đối đỉnh và tính chất của tia phân giác chia đôi một góc."
---

Khi hai thanh kéo mở ra, bốn góc tạo thành quanh trục đinh vít luôn tuân theo một quy luật chặt chẽ: hai góc đứng đối diện nhau mở rộng bằng nhau từng độ một, còn hai góc nằm kề bên cạnh nhau luôn ghép lại thành một đường thẳng $$180^\circ$$. Những mối liên hệ hình học tưởng chừng đơn giản ấy chính là nền tảng để suy luận và tính toán số đo góc trong suốt hình học phẳng.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết và phân biệt chính xác các cặp **góc kề nhau**, **góc bù nhau**, **góc kề bù** và **góc đối đỉnh**;
- chứng minh và vận dụng tính chất: hai góc đối đỉnh thì bằng nhau, hai góc kề bù có tổng bằng $$180^\circ$$;
- nhận biết **tia phân giác** của một góc, tính số đo các góc liên quan và chứng minh tính chất góc tạo bởi hai tia phân giác của hai góc kề bù.

</div>

## Bài toán mở đầu

Trong xưởng cơ khí, một kỹ sư thiết kế khung nâng chữ X gồm hai thanh thép thẳng $$xx'$$ và $$yy'$$ bắt chéo nhau qua một chốt xoay tại điểm $$O$$. Khi khung nâng mở ra, cảm biến gắn ở một phía đo được góc $$\widehat{xOy} = 52^\circ$$. Để đảm bảo an toàn, kỹ sư cần biết ngay số đo của ba góc còn lại quanh chốt $$O$$, đồng thời lắp thêm một thanh giằng phụ $$Oz$$ chia đều góc $$\widehat{xOy}$$ làm hai phần bằng nhau để phân bố lực đều lên cả hai thanh.

**Câu hỏi:** Không cần mang thước đo độ ra đo lại cả ba góc kia, làm thế nào kỹ sư tính được chính xác số đo các góc còn lại quanh chốt $$O$$ và góc giữa thanh giằng $$Oz$$ với thanh $$Ox'$$?

## Trực giác và Khám phá

Để hiểu *vì sao* các góc quanh một điểm lại ràng buộc nhau chặt chẽ như vậy, ta hãy hình dung một chiếc quạt giấy hoặc hai tia quay quanh đỉnh $$O$$:

- **Ghép góc thành đường thẳng (kề bù):** Khi hai góc nằm sát cạnh nhau (chung một cạnh, hai cạnh còn lại nằm về hai phía của cạnh chung) và hai cạnh ngoài cùng nối thẳng hàng tạo thành một **góc bẹt** ($$180^\circ$$), tổng số đo của chúng luôn cố định bằng $$180^\circ$$. Dù bạn xoay cạnh chung ở giữa đi đâu, phần góc này tăng lên bao nhiêu độ thì phần góc kia phải giảm đi bấy nhiêu độ.
- **Đối xứng qua đỉnh (đối đỉnh):** Khi hai đường thẳng $$xx'$$ và $$yy'$$ cắt nhau tại $$O$$, góc $$\widehat{xOy}$$ và góc $$\widehat{x'Oy'}$$ cùng "chung hàng xóm" là góc $$\widehat{xOy'}$$. Vì cả hai góc đều cộng với $$\widehat{xOy'}$$ ra đúng $$180^\circ$$, nên hai góc đối diện nhau bắt buộc phải bằng nhau! Đó là lý do khi bạn mở một chiếc kéo, góc phía tay cầm và góc phía lưỡi kéo luôn mở rộng hệt như nhau.
- **Tia chia đôi cân bằng (tia phân giác):** Nếu đặt một tia $$Oz$$ nằm giữa hai cạnh $$Ox, Oy$$ của góc $$\widehat{xOy}$$ sao cho nó đứng ở vị trí "chính giữa", góc bị tách thành hai nửa bằng nhau. Đặc biệt, nếu ta vẽ tia phân giác cho *cả hai* góc kề bù, hai nửa cộng lại sẽ đúng bằng một nửa của $$180^\circ$$, tức là luôn tạo thành một góc vuông $$90^\circ$$ bất kể góc ban đầu lớn hay nhỏ!

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Góc kề nhau, góc bù nhau, góc kề bù).**

- **Hai góc kề nhau** là hai góc có một cạnh chung và hai cạnh còn lại nằm về hai phía khác nhau của đường thẳng chứa cạnh chung đó.
- **Hai góc bù nhau** là hai góc có tổng số đo bằng $$180^\circ$$.
- **Hai góc kề bù** là hai góc vừa kề nhau, vừa bù nhau. Nếu $$\widehat{xOy}$$ và $$\widehat{yOx'}$$ kề bù thì:
  $$\widehat{xOy} + \widehat{yOx'} = 180^\circ.$$
</div>

<figure style="text-align:center;margin:1.25rem 0;">
  <img src="{{ '/public/images/chapter23/12_01_goc_ke_bu.svg' | relative_url }}" alt="Hai góc kề bù xOy và yOx' có tổng bằng 180 độ" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Góc đối đỉnh).** **Hai góc đối đỉnh** là hai góc mà mỗi cạnh của góc này là **tia đối** của một cạnh của góc kia.
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Tính chất hai góc đối đỉnh).** Hai góc đối đỉnh thì **bằng nhau**.
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Xét hai đường thẳng $$xx'$$ và $$yy'$$ cắt nhau tại $$O$$, tạo thành hai góc đối đỉnh $$\widehat{xOy}$$ và $$\widehat{x'Oy'}$$.

- Vì $$Ox$$ và $$Ox'$$ là hai tia đối nhau nên $$\widehat{xOy}$$ và $$\widehat{x'Oy}$$ là hai góc kề bù:
  $$\widehat{xOy} + \widehat{x'Oy} = 180^\circ \implies \widehat{xOy} = 180^\circ - \widehat{x'Oy}.$$
- Tương tự, vì $$Oy$$ và $$Oy'$$ là hai tia đối nhau nên $$\widehat{x'Oy'}$$ và $$\widehat{x'Oy}$$ cũng là hai góc kề bù:
  $$\widehat{x'Oy'} + \widehat{x'Oy} = 180^\circ \implies \widehat{x'Oy'} = 180^\circ - \widehat{x'Oy}.$$

Từ hai đẳng thức trên, suy ra $$\widehat{xOy} = \widehat{x'Oy'}$$.
</div>

<figure style="text-align:center;margin:1.25rem 0;">
  <img src="{{ '/public/images/chapter23/12_01_goc_doi_dinh.svg' | relative_url }}" alt="Hai đường thẳng xx' và yy' cắt nhau tại O tạo hai cặp góc đối đỉnh 52 độ và 128 độ" style="max-width:420px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-definition" markdown="1">
**Định nghĩa 3 (Tia phân giác của một góc).** **Tia phân giác** của một góc là tia nằm giữa hai cạnh của góc và tạo với hai cạnh ấy hai góc bằng nhau.

Nếu $$Oz$$ là tia phân giác của $$\widehat{xOy}$$ thì:
$$\widehat{xOz} = \widehat{zOy} = \frac{1}{2}\widehat{xOy}.$$
</div>

<figure style="text-align:center;margin:1.25rem 0;">
  <img src="{{ '/public/images/chapter23/12_01_tia_phan_giac.svg' | relative_url }}" alt="Tia phân giác Oz chia góc xOy thành hai góc bằng nhau" style="max-width:380px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Tính chất 2 (Tia phân giác của hai góc kề bù).** Hai tia phân giác của hai góc kề bù tạo thành một góc vuông ($$90^\circ$$).
</div>

<div class="textbook-proof" markdown="1">
**Chứng minh.** Cho hai góc kề bù $$\widehat{xOy}$$ và $$\widehat{yOx'}$$. Gọi $$Om$$ là tia phân giác của $$\widehat{xOy}$$, $$On$$ là tia phân giác của $$\widehat{yOx'}$$.

- Ta có $$\widehat{mOy} = \dfrac{1}{2}\widehat{xOy}$$ và $$\widehat{yOn} = \dfrac{1}{2}\widehat{yOx'}$$.
- Vì tia $$Oy$$ nằm giữa hai tia $$Om$$ và $$On$$ nên:
  $$\widehat{mOn} = \widehat{mOy} + \widehat{yOn} = \frac{1}{2}\left(\widehat{xOy} + \widehat{yOx'}\right) = \frac{1}{2} \cdot 180^\circ = 90^\circ.$$
</div>

<figure style="text-align:center;margin:1.25rem 0;">
  <img src="{{ '/public/images/chapter23/12_01_phan_giac_ke_bu.svg' | relative_url }}" alt="Hai tia phân giác Om và On của hai góc kề bù tạo góc vuông 90 độ" style="max-width:420px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

Bảng dưới đây giúp phân biệt nhanh bốn loại quan hệ góc thường gặp:

| Cặp góc | Điều kiện hình học | Hệ thức số đo |
| :--- | :--- | :--- |
| Kề nhau | Chung một cạnh, hai cạnh kia ở hai phía cạnh chung | Cộng góc theo tia nằm giữa |
| Bù nhau | Không cần chung đỉnh hay chung cạnh | Tổng bằng $$180^\circ$$ |
| Kề bù | Vừa kề nhau, vừa có hai cạnh ngoài là tia đối | Tổng bằng $$180^\circ$$ |
| Đối đỉnh | Mỗi cạnh góc này là tia đối một cạnh góc kia | Bằng nhau |

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**

1. **Nhầm góc bù nhau với góc kề bù:** Hai góc $$60^\circ$$ và $$120^\circ$$ đặt rời nhau ở hai nơi khác nhau vẫn *bù nhau*, nhưng không phải *kề bù* vì không có cạnh chung.
2. **Thấy hai góc chung đỉnh bằng nhau liền kết luận đối đỉnh:** Ví dụ tia phân giác $$Oz$$ tạo ra hai góc $$\widehat{xOz} = \widehat{zOy}$$, chúng chung đỉnh $$O$$ và bằng nhau nhưng là hai góc *kề nhau*, không phải đối đỉnh. Hai góc đối đỉnh bắt buộc phải tạo bởi hai đường thẳng cắt nhau.
3. **Quên điều kiện "tia nằm giữa":** Tia $$Oz'$$ là tia đối của tia phân giác $$Oz$$ cũng tạo ra các góc bằng nhau với đường thẳng kéo dài, nhưng $$Oz'$$ không nằm trong góc $$\widehat{xOy}$$ nên không phải tia phân giác của $$\widehat{xOy}$$.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1.** Hai đường thẳng $$xx'$$ và $$yy'$$ cắt nhau tại $$O$$, biết $$\widehat{xOy} = 55^\circ$$. Tính số đo các góc còn lại quanh điểm $$O$$.

**Lời giải.**
- Vì $$\widehat{x'Oy'}$$ và $$\widehat{xOy}$$ là hai góc đối đỉnh nên:
  $$\widehat{x'Oy'} = \widehat{xOy} = 55^\circ.$$
- Vì $$\widehat{xOy'}$$ và $$\widehat{xOy}$$ là hai góc kề bù nên:
  $$\widehat{xOy'} = 180^\circ - \widehat{xOy} = 180^\circ - 55^\circ = 125^\circ.$$
- Vì $$\widehat{x'Oy}$$ và $$\widehat{xOy'}$$ là hai góc đối đỉnh nên:
  $$\widehat{x'Oy} = \widehat{xOy'} = 125^\circ.$$
</div>

<figure style="text-align:center;margin:1.0rem 0;">
  <img src="{{ '/public/images/chapter23/12_01_vd1_doi_dinh_55.svg' | relative_url }}" alt="Ví dụ 1: hai đường thẳng xx' và yy' cắt nhau tạo góc 55 độ và 125 độ" style="max-width:420px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-example" markdown="1">
**Ví dụ 2.** Cho hai góc kề bù $$\widehat{AOB}$$ và $$\widehat{BOC}$$, biết $$\widehat{AOB} - \widehat{BOC} = 40^\circ$$. Tính số đo mỗi góc.

**Lời giải.**
- Vì $$\widehat{AOB}$$ và $$\widehat{BOC}$$ là hai góc kề bù nên:
  $$\widehat{AOB} + \widehat{BOC} = 180^\circ.$$
- Kết hợp với $$\widehat{AOB} - \widehat{BOC} = 40^\circ$$, ta giải bài toán tìm hai số khi biết tổng và hiệu:
  $$\widehat{AOB} = \frac{180^\circ + 40^\circ}{2} = 110^\circ, \qquad \widehat{BOC} = 180^\circ - 110^\circ = 70^\circ.$$
- Kiểm tra lại: $$110^\circ + 70^\circ = 180^\circ$$ và $$110^\circ - 70^\circ = 40^\circ$$ (đúng).
</div>

<figure style="text-align:center;margin:1.0rem 0;">
  <img src="{{ '/public/images/chapter23/12_01_vd2_ke_bu_110_70.svg' | relative_url }}" alt="Ví dụ 2: hai góc kề bù AOB bằng 110 độ và BOC bằng 70 độ" style="max-width:420px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-example" markdown="1">
**Ví dụ 3.** Cho hai góc kề bù $$\widehat{xOy}$$ và $$\widehat{yOx'}$$, biết $$\widehat{xOy} = 70^\circ$$. Gọi $$Om$$ là tia phân giác của $$\widehat{xOy}$$ và $$On$$ là tia phân giác của $$\widehat{yOx'}$$. Tính $$\widehat{mOn}$$ và $$\widehat{mOx'}$$.

**Lời giải.**
- Vì $$Om$$ là tia phân giác của $$\widehat{xOy}$$ nên:
  $$\widehat{xOm} = \widehat{mOy} = \frac{1}{2}\widehat{xOy} = \frac{70^\circ}{2} = 35^\circ.$$
- Vì $$\widehat{xOy}$$ và $$\widehat{yOx'}$$ kề bù nên $$\widehat{yOx'} = 180^\circ - 70^\circ = 110^\circ$$.
- Vì $$On$$ là tia phân giác của $$\widehat{yOx'}$$ nên:
  $$\widehat{yOn} = \widehat{nOx'} = \frac{1}{2}\widehat{yOx'} = \frac{110^\circ}{2} = 55^\circ.$$
- Do tia $$Oy$$ nằm giữa $$Om$$ và $$On$$ nên:
  $$\widehat{mOn} = \widehat{mOy} + \widehat{yOn} = 35^\circ + 55^\circ = 90^\circ.$$
- Vì $$\widehat{xOm}$$ và $$\widehat{mOx'}$$ là hai góc kề bù nên:
  $$\widehat{mOx'} = 180^\circ - \widehat{xOm} = 180^\circ - 35^\circ = 145^\circ.$$
</div>

<figure style="text-align:center;margin:1.0rem 0;">
  <img src="{{ '/public/images/chapter23/12_01_vd3_phan_giac_70_110.svg' | relative_url }}" alt="Ví dụ 3: tia phân giác Om và On chia hai góc kề bù 70 độ và 110 độ" style="max-width:440px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-example" markdown="1">
**Ví dụ 4.** Trên cùng một nửa mặt phẳng bờ chứa tia $$OA$$, vẽ các tia $$OB$$ và $$OC$$ sao cho $$\widehat{AOB} = 130^\circ$$ và $$\widehat{AOC} = 40^\circ$$. Gọi $$OM$$ và $$ON$$ lần lượt là tia phân giác của $$\widehat{AOC}$$ và $$\widehat{COB}$$. Tính số đo $$\widehat{MON}$$.

**Lời giải.**
- Vì tia $$OC$$ nằm giữa hai tia $$OA$$ và $$OB$$ nên:
  $$\widehat{COB} = \widehat{AOB} - \widehat{AOC} = 130^\circ - 40^\circ = 90^\circ.$$
- Vì $$OM$$ là tia phân giác của $$\widehat{AOC}$$ nên $$\widehat{MOC} = \dfrac{1}{2}\widehat{AOC} = \dfrac{40^\circ}{2} = 20^\circ$$.
- Vì $$ON$$ là tia phân giác của $$\widehat{COB}$$ nên $$\widehat{CON} = \dfrac{1}{2}\widehat{COB} = \dfrac{90^\circ}{2} = 45^\circ$$.
- Vì tia $$OC$$ nằm giữa hai tia $$OM$$ và $$ON$$ nên:
  $$\widehat{MON} = \widehat{MOC} + \widehat{CON} = 20^\circ + 45^\circ = 65^\circ.$$
  *(Nhận xét: $$\widehat{MON}$$ đúng bằng $$\dfrac{1}{2}\widehat{AOB} = \dfrac{130^\circ}{2} = 65^\circ$$.)*
</div>

<figure style="text-align:center;margin:1.0rem 0;">
  <img src="{{ '/public/images/chapter23/12_01_vd4_tia_phan_giac_mon.svg' | relative_url }}" alt="Ví dụ 4: hai tia phân giác OM và ON tạo góc MON bằng 65 độ" style="max-width:420px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

## Ứng dụng

- **Cơ khí và dụng cụ cầm tay:** Trong chiếc kéo, kìm bấm hay khung nâng chữ X, góc mở của tay cầm luôn bằng góc mở của lưỡi kéo nhờ tính chất hai góc đối đỉnh. Kỹ sư có thể thiết kế hành trình tay cầm nhỏ gọn nhưng vẫn kiểm soát chính xác độ mở ở đầu công tác.
- **Quang học và gương phẳng:** Khi một tia sáng chiếu tới gương phẳng, đường pháp tuyến vuông góc với mặt gương đóng vai trò như tia phân giác của góc hợp bởi tia tới (kéo dài ngược chiều) và tia phản xạ. Nhờ tính chất tia phân giác, người ta tính được góc lệch của tia sáng trong kính tiềm vọng và kính thiên văn.
- **Kiến trúc và nội thất:** Khi ghép hai thanh gỗ hay gạch lát nền theo góc chéo (ví dụ góc $$45^\circ$$ để tạo góc vuông $$90^\circ$$ ở góc tường), thợ mộc dùng cữ cắt theo đường phân giác để hai miếng ghép khít hoàn toàn với nhau.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

**Bài 1.** Cho hai góc kề bù $$\widehat{mOn}$$ và $$\widehat{nOp}$$. Biết $$\widehat{mOn} = 68^\circ$$, tính số đo $$\widehat{nOp}$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$\widehat{mOn}$$ và $$\widehat{nOp}$$ là hai góc kề bù nên $$\widehat{mOn} + \widehat{nOp} = 180^\circ$$.
Suy ra $$\widehat{nOp} = 180^\circ - 68^\circ = 112^\circ$$.

</details>

**Bài 2.** Cho $$\widehat{xOy} = 84^\circ$$ và tia $$Ot$$ là tia phân giác của $$\widehat{xOy}$$. Tính số đo $$\widehat{xOt}$$ và $$\widehat{tOy}$$.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$Ot$$ là tia phân giác của $$\widehat{xOy}$$ nên $$\widehat{xOt} = \widehat{tOy} = \dfrac{1}{2}\widehat{xOy} = \dfrac{84^\circ}{2} = 42^\circ$$.

</details>

![Minh họa Bậc 1: Hai góc kề bù 68°–112° và tia phân giác chia góc 84° thành hai góc 42°]({{ site.baseurl }}/public/images/chapter23/ex_12_01_b1_b2_angles.svg)

### Bậc 2: Hiểu khái niệm

**Bài 3.** Hai đường thẳng $$AB$$ và $$CD$$ cắt nhau tại $$O$$. Hỏi trong bốn góc tạo thành tại $$O$$ (không kể góc bẹt) có bao nhiêu cặp góc đối đỉnh và bao nhiêu cặp góc kề bù?

<details markdown="1">
<summary>Đáp án</summary>

Có $$2$$ cặp góc đối đỉnh ($$\widehat{AOC}$$ đối đỉnh $$\widehat{BOD}$$; $$\widehat{AOD}$$ đối đỉnh $$\widehat{BOC}$$) và $$4$$ cặp góc kề bù ($$\widehat{AOC}$$ với $$\widehat{COB}$$; $$\widehat{COB}$$ với $$\widehat{BOD}$$; $$\widehat{BOD}$$ với $$\widehat{DOA}$$; $$\widehat{DOA}$$ với $$\widehat{AOC}$$).

</details>

**Bài 4.** Cho tia $$Oz$$ nằm giữa hai tia $$Ox, Oy$$ và thỏa mãn $$\widehat{xOz} = 35^\circ$$, $$\widehat{xOy} = 70^\circ$$. Tia $$Oz$$ có phải là tia phân giác của $$\widehat{xOy}$$ không? Vì sao?

<details markdown="1">
<summary>Đáp án</summary>

Có. Vì tia $$Oz$$ nằm giữa $$Ox$$ và $$Oy$$ nên $$\widehat{zOy} = \widehat{xOy} - \widehat{xOz} = 70^\circ - 35^\circ = 35^\circ$$.
Ta thấy $$Oz$$ nằm giữa hai cạnh của $$\widehat{xOy}$$ và $$\widehat{xOz} = \widehat{zOy} = 35^\circ$$, nên $$Oz$$ là tia phân giác của $$\widehat{xOy}$$.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Cho hai đường thẳng $$xx'$$ và $$yy'$$ cắt nhau tại $$O$$. Gọi $$Om$$ là tia phân giác của $$\widehat{xOy}$$ và $$On$$ là tia phân giác của $$\widehat{x'Oy'}$$. Chứng minh rằng $$Om$$ và $$On$$ là hai tia đối nhau.

<details markdown="1">
<summary>Đáp án</summary>

Vì $$\widehat{xOy} = \widehat{x'Oy'}$$ (đối đỉnh) nên $$\widehat{mOy} = \dfrac{1}{2}\widehat{xOy} = \dfrac{1}{2}\widehat{x'Oy'} = \widehat{nOy'}$$.
Ta có $$Oy$$ và $$Oy'$$ là hai tia đối nhau, nên $$\widehat{mOy} + \widehat{mOy'} = 180^\circ$$ (kề bù).
Thay $$\widehat{mOy} = \widehat{nOy'}$$, ta được $$\widehat{nOy'} + \widehat{mOy'} = 180^\circ$$.
Vì $$Om$$ và $$On$$ nằm ở hai phía khác nhau của đường thẳng $$yy'$$ (do nằm trong hai góc đối đỉnh) và $$\widehat{mOn} = \widehat{mOy'} + \widehat{y'On} = 180^\circ$$, nên $$Om$$ và $$On$$ là hai tia đối nhau.

</details>

**Bài 6.** Cho hai góc kề bù $$\widehat{xOy}$$ và $$\widehat{yOx'}$$, biết $$3\widehat{xOy} = 2\widehat{yOx'}$$. Tính số đo mỗi góc và góc tạo bởi tia phân giác của $$\widehat{xOy}$$ với tia $$Ox'$$.

<details markdown="1">
<summary>Đáp án</summary>

Từ $$3\widehat{xOy} = 2\widehat{yOx'}$$ suy ra $$\dfrac{\widehat{xOy}}{2} = \dfrac{\widehat{yOx'}}{3}$$.
Mà $$\widehat{xOy} + \widehat{yOx'} = 180^\circ$$, nên $$\widehat{xOy} = \dfrac{2}{5} \cdot 180^\circ = 72^\circ$$ và $$\widehat{yOx'} = 108^\circ$$.
Gọi $$Om$$ là tia phân giác của $$\widehat{xOy}$$ thì $$\widehat{xOm} = \dfrac{72^\circ}{2} = 36^\circ$$.
Suy ra $$\widehat{mOx'} = 180^\circ - 36^\circ = 144^\circ$$.

</details>

![Minh họa Bậc 3: Tia phân giác hai góc đối đỉnh và bài toán góc kề bù tỉ lệ 3:2]({{ site.baseurl }}/public/images/chapter23/ex_12_01_b3_opposite_bisectors.svg)

### Bậc 4: So sánh và Tư duy phản biện

**Bài 7.** Bạn An khẳng định: *"Nếu hai góc có tổng số đo bằng $$180^\circ$$ và chung đỉnh $$O$$ thì chúng là hai góc kề bù."* Nhận định của bạn An đúng hay sai? Nếu sai, hãy nêu một phản ví dụ.

<details markdown="1">
<summary>Đáp án</summary>

Nhận định của bạn An là **sai**. Hai góc chung đỉnh $$O$$ và có tổng bằng $$180^\circ$$ chưa chắc đã *kề nhau* (có cạnh chung).
**Phản ví dụ:** Vẽ hai đường thẳng $$xx'$$ và $$yy'$$ cắt nhau tại $$O$$ tạo thành hai góc đối đỉnh $$\widehat{xOy} = 90^\circ$$ và $$\widehat{x'Oy'} = 90^\circ$$. Hai góc này chung đỉnh $$O$$ và có tổng $$90^\circ + 90^\circ = 180^\circ$$, nhưng chúng là hai góc đối đỉnh chứ không kề bù.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 8.** Khi quay lại bài toán mở đầu với hai thanh thép $$xx', yy'$$ cắt nhau tại $$O$$ và $$\widehat{xOy} = 52^\circ$$, nếu kỹ sư lắp thêm cả hai thanh giằng $$Oz$$ (phân giác $$\widehat{xOy}$$) và $$Oz'$$ (phân giác $$\widehat{xOy'}$$), góc giữa hai thanh giằng này luôn là bao nhiêu độ khi khung nâng mở ở bất kỳ góc nào? Điều gì xảy ra nếu ta vẽ cả $$4$$ tia phân giác của $$4$$ góc tạo thành tại $$O$$?

**Bài 9.** Cho $$n$$ đường thẳng phân biệt cùng đi qua một điểm $$O$$ ($$n \ge 2$$). Hãy đếm xem có tất cả bao nhiêu cặp góc đối đỉnh (không kể góc bẹt) tạo thành tại $$O$$? Kiểm tra công thức của em với $$n = 2, 3, 4$$.

![Minh họa Bậc 4 & Bậc 5: Phản ví dụ góc đối đỉnh 90° và hai tia phân giác góc kề bù vuông góc]({{ site.baseurl }}/public/images/chapter23/ex_12_01_b4_b5_counter_perp.svg)

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho hai góc đối đỉnh $$\widehat{A_1}$$ và $$\widehat{A_2}$$. Biết $$\widehat{A_1} = 115^\circ$$, tính $$\widehat{A_2}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\widehat{A_2} = \widehat{A_1} = 115^\circ$$ (hai góc đối đỉnh thì bằng nhau).

</details>

**Bài tập 2 (Thông hiểu).** Vẽ $$\widehat{xOy} = 120^\circ$$ và tia phân giác $$Oz$$ của nó. Trên tia đối của tia $$Ox$$ lấy tia $$Ox'$$. Tính $$\widehat{zOx'}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$\widehat{xOz} = \widehat{zOy} = 60^\circ$$. Vì $$\widehat{xOz}$$ và $$\widehat{zOx'}$$ kề bù nên $$\widehat{zOx'} = 180^\circ - 60^\circ = 120^\circ$$.

</details>

**Bài tập 3 (Vận dụng).** Hai đường thẳng cắt nhau tại $$O$$ tạo thành bốn góc. Biết tổng số đo của hai góc đối đỉnh bằng $$130^\circ$$. Tính số đo của mỗi góc trong bốn góc đó.

<details markdown="1">
<summary>Đáp án</summary>

Hai góc đối đỉnh bằng nhau có tổng $$130^\circ$$ nên mỗi góc bằng $$130^\circ : 2 = 65^\circ$$.
Hai góc còn lại kề bù với góc $$65^\circ$$ nên mỗi góc bằng $$180^\circ - 65^\circ = 115^\circ$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Hai góc kề bù** vừa kề nhau vừa có tổng số đo bằng $$180^\circ$$.
- **Hai góc đối đỉnh** thì bằng nhau ($$\widehat{O_1} = \widehat{O_2}$$).
- **Tia phân giác** của một góc nằm giữa hai cạnh và chia góc đó thành hai góc bằng nhau (mỗi góc bằng $$\dfrac{1}{2}$$ góc ban đầu).
- Hai tia phân giác của hai góc kề bù luôn **vuông góc** với nhau ($$90^\circ$$).

</div>
