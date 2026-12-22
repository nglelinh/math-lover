---
layout: post
title: "Hình chóp tam giác đều"
chapter: '34'
order: 1
lang: vi
categories:
- chapter34
lesson_type: required
excerpt: "Đặc điểm đỉnh, mặt đáy, mặt bên, trung đoạn của hình chóp tam giác đều; công thức diện tích xung quanh và thể tích."
---

Khối rubik hình tam giác (Pyraminx) hay một mái lều chóp nhọn có $$4$$ mặt đều là tam giác — đây là **hình chóp tam giác đều**. Khác với hình lăng trụ đứng có $$2$$ đáy song song, hình chóp chỉ có $$1$$ đáy ở dưới và các mặt bên thu nhọn lên chung một đỉnh trên cao, nên thể tích của nó chỉ bằng **$$\dfrac{1}{3}$$** thể tích hình lăng trụ đứng có cùng diện tích đáy và chiều cao!

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- nhận biết đỉnh, mặt đáy (tam giác đều), mặt bên (ba tam giác cân bằng nhau), đường cao và **trung đoạn** của hình chóp tam giác đều;
- tính **diện tích xung quanh** ($$S_{\text{xq}} = p \cdot d$$), **diện tích toàn phần** ($$S_{\text{tp}} = S_{\text{xq}} + S_{\text{đáy}}$$) và **thể tích** ($$V = \dfrac{1}{3} S_{\text{đáy}} \cdot h$$);
- phân biệt rõ **trung đoạn** $$d$$ (đường cao của mặt bên) với **chiều cao** $$h$$ của hình chóp và vận dụng định lí Pythagore khi giải toán thực tế.

</div>

## Bài toán mở đầu

Một xưởng thủ công mỹ nghệ chuẩn bị sản xuất hai mẫu sản phẩm có cùng dạng hình chóp tam giác đều với cạnh đáy $$a = 6\text{ cm}$$ (diện tích đáy $$S_{\text{đáy}} \approx 15{,}6\text{ cm}^2$$):

1. **Mẫu chụp đèn trang trí** bằng giấy dó (để hở mặt đáy phía dưới nhằm lồng bóng đèn), có chiều cao của mỗi mặt tam giác bên là $$8\text{ cm}$$.
2. **Mẫu chặn giấy pha lê đặc** có cùng đáy và chiều cao thẳng đứng từ đỉnh xuống mặt bàn là $$7{,}8\text{ cm}$$.

Để dự trù vật liệu chính xác trước khi cắt giấy và đúc khuôn pha lê, người thợ cần tính xem mỗi chụp đèn tốn bao nhiêu diện tích giấy dó và mỗi chặn giấy cần bao nhiêu thể tích pha lê lỏng.

**Câu hỏi:** Ta phải dùng kích thước nào ($$8\text{ cm}$$ hay $$7{,}8\text{ cm}$$) để tính diện tích giấy bọc xung quanh, và dùng kích thước nào để tính thể tích khối pha lê đặc? Vì sao không thể dùng chung một số đo cho cả hai phép tính?

## Trực giác và Khám phá

Để trả lời câu hỏi trên, hãy tưởng tượng ta "mổ xẻ" hình chóp tam giác đều theo hai cách khác nhau:

- **Trải phẳng phần vỏ (tìm diện tích xung quanh):** Nếu cắt dọc theo các cạnh bên rồi trải $$3$$ mặt bên ra mặt phẳng, ta thu được $$3$$ tam giác cân bằng nhau có cùng cạnh đáy $$a$$ và cùng chiều cao là **trung đoạn $$d$$**. Diện tích của mỗi mặt bên là $$\dfrac{1}{2} a \cdot d$$. Cộng $$3$$ mặt lại, ta được:
  $$S_{\text{xq}} = 3 \cdot \left(\dfrac{1}{2} a \cdot d\right) = \dfrac{3a}{2} \cdot d = p \cdot d,$$
  trong đó $$p = \dfrac{3a}{2}$$ là nửa chu vi đáy. Chú ý rằng trung đoạn $$d$$ nằm *nghiêng* trên mặt bên, nên nó hoàn toàn quyết định độ lớn của phần vỏ ngoài.
- **Đổ đầy không gian bên trong (tìm thể tích):** Nếu đặt một hình chóp tam giác đều rỗng và một hình lăng trụ đứng tam giác rỗng có *cùng đáy* và *cùng chiều cao thẳng đứng $$h$$*, rồi dùng hình chóp múc đầy nước đổ sang hình lăng trụ, ta phải đổ đúng **$$3$$ lần** mới đầy lăng trụ. Vì thể tích lăng trụ đứng là $$V_{\text{lăng trụ}} = S_{\text{đáy}} \cdot h$$, thể tích hình chóp chỉ bằng một phần ba:
  $$V = \dfrac{1}{3} S_{\text{đáy}} \cdot h.$$

Chiều cao $$h$$ đo khoảng cách *thẳng đứng* từ đỉnh xuống mặt đáy (quyết định "độ cao vươn lên" của khối), còn trung đoạn $$d$$ đo độ dài *nằm nghiêng* trên mặt bên (quyết định diện tích phần bề mặt). Trong thực tế, vì đường xiên luôn dài hơn đường vuông góc nên ta luôn có $$d > h$$.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Hình chóp tam giác đều).** **Hình chóp tam giác đều** $$S.ABC$$ là hình có:
- **Mặt đáy** $$ABC$$ là một **tam giác đều**.
- **Ba mặt bên** $$SAB$$, $$SBC$$, $$SCA$$ là các **tam giác cân bằng nhau** có chung đỉnh $$S$$.
- **Đường cao** là đoạn thẳng $$SH$$ nối đỉnh $$S$$ với trọng tâm $$H$$ của mặt đáy $$ABC$$ ($$SH \perp (ABC)$$). Độ dài $$h = SH$$ gọi là **chiều cao** của hình chóp.
- **Trung đoạn** là đường cao $$SI$$ của mỗi mặt bên kẻ từ đỉnh $$S$$ xuống cạnh đáy tương ứng (với $$I$$ là trung điểm của cạnh đáy đó). Độ dài $$d = SI$$ gọi là **độ dài trung đoạn**.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter34/23_01_chop_tam_giac_deu.svg' | relative_url }}" alt="Hình chóp tam giác đều S.ABC" style="max-width:400px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

Từ cấu tạo hình học của hình chóp tam giác đều, ta có đầy đủ các số lượng thành phần và công thức tính như sau:

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Đặc điểm đếm và công thức hình chóp tam giác đều).**
- **Số mặt, cạnh, đỉnh:** Hình chóp tam giác đều có **$$4$$ mặt** ($$1$$ mặt đáy là tam giác đều và $$3$$ mặt bên là tam giác cân), **$$6$$ cạnh** ($$3$$ cạnh đáy và $$3$$ cạnh bên bằng nhau) và **$$4$$ đỉnh**.
- **Diện tích xung quanh:** Với nửa chu vi đáy $$p = \dfrac{C_{\text{đáy}}}{2} = \dfrac{3a}{2}$$ và trung đoạn $$d$$:
  $$S_{\text{xq}} = p \cdot d = \dfrac{1}{2} C_{\text{đáy}} \cdot d.$$
- **Diện tích toàn phần:** Bằng tổng diện tích xung quanh và diện tích mặt đáy:
  $$S_{\text{tp}} = S_{\text{xq}} + S_{\text{đáy}}.$$
- **Thể tích:** Với diện tích đáy $$S_{\text{đáy}}$$ và chiều cao $$h$$:
  $$V = \dfrac{1}{3} S_{\text{đáy}} \cdot h.$$
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
1. **Nhầm trung đoạn $$d$$ với chiều cao $$h$$:** Khi tính $$S_{\text{xq}}$$ phải dùng **trung đoạn $$d$$**, còn khi tính $$V$$ phải dùng **chiều cao $$h$$**. Nếu lấy $$h$$ thay vào công thức $$S_{\text{xq}}$$ (hoặc ngược lại), kết quả sẽ sai lệch đáng kể.
2. **Quên nhân hệ số $$\dfrac{1}{2}$$ hoặc $$\dfrac{1}{3}$$:** Nhớ rằng $$S_{\text{xq}} = p \cdot d$$ dùng *nửa* chu vi đáy (nếu dùng cả chu vi $$C_{\text{đáy}}$$ thì phải nhân $$\dfrac{1}{2}$$), còn $$V$$ của hình chóp luôn có hệ số $$\dfrac{1}{3}$$.
3. **Nhầm $$S_{\text{xq}}$$ với $$S_{\text{tp}}$$:** Khi bài toán hỏi diện tích vật liệu bọc *các mặt bên* (như chụp đèn, mái lều không đáy) thì chỉ tính $$S_{\text{xq}}$$; khi bọc *kín toàn bộ* các mặt (như hộp quà kín) mới tính $$S_{\text{tp}} = S_{\text{xq}} + S_{\text{đáy}}$$.
</div>

<div class="content-box insight-box textbook-block" markdown="1">
**Mẹo liên hệ Pythagore trên mặt bên.** Trong mỗi mặt bên $$\triangle SBC$$ cân tại $$S$$, trung đoạn $$SI$$ đồng thời là đường trung tuyến nên $$I$$ là trung điểm của $$BC$$, tức $$IB = IC = \dfrac{a}{2}$$. Khi biết cạnh đáy $$a$$ và cạnh bên $$l = SB$$, ta tính ngay trung đoạn nhờ tam giác vuông $$\triangle SIB$$ (vuông tại $$I$$):
$$d = \sqrt{l^2 - \left(\dfrac{a}{2}\right)^2}.$$
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Giải quyết Bài toán mở đầu).** Một hình chóp tam giác đều có cạnh đáy $$a = 6\text{ cm}$$, trung đoạn $$d = 8\text{ cm}$$, diện tích đáy $$S_{\text{đáy}} \approx 15{,}6\text{ cm}^2$$ và chiều cao $$h = 7{,}8\text{ cm}$$. Tính diện tích xung quanh (diện tích giấy làm chụp đèn) và thể tích (thể tích pha lê của chặn giấy).

- **Bước 1 — Tính diện tích xung quanh:**
  Nửa chu vi đáy là:
  $$p = \dfrac{3 \cdot 6}{2} = 9\text{ cm}.$$
  Diện tích xung quanh (diện tích giấy dó cần dùng cho chụp đèn) là:
  $$S_{\text{xq}} = p \cdot d = 9 \cdot 8 = 72\text{ cm}^2.$$
- **Bước 2 — Tính thể tích:**
  Thể tích khối pha lê đặc là:
  $$V = \dfrac{1}{3} \cdot S_{\text{đáy}} \cdot h \approx \dfrac{1}{3} \cdot 15{,}6 \cdot 7{,}8 = 5{,}2 \cdot 7{,}8 = 40{,}56\text{ cm}^3.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tìm trung đoạn từ cạnh bên bằng định lí Pythagore).** Một chao đèn trang trí hình chóp tam giác đều (không có mặt đáy) có cạnh đáy $$a = 10\text{ cm}$$ và cạnh bên $$l = 13\text{ cm}$$. Tính diện tích vải cần dùng để bọc kín $$3$$ mặt bên của chao đèn.

- **Bước 1 — Tính trung đoạn $$d$$:**
  Gọi $$S.ABC$$ là hình chóp và $$I$$ là trung điểm của cạnh đáy $$BC$$. Khi đó $$IB = \dfrac{10}{2} = 5\text{ cm}$$.
  Vì $$\triangle SBC$$ cân tại $$S$$, trung đoạn $$SI$$ vuông góc với $$BC$$ tại $$I$$. Áp dụng định lí Pythagore trong tam giác vuông $$\triangle SIB$$:
  $$d = SI = \sqrt{SB^2 - IB^2} = \sqrt{13^2 - 5^2} = \sqrt{169 - 25} = \sqrt{144} = 12\text{ cm}.$$
- **Bước 2 — Tính diện tích xung quanh:**
  Nửa chu vi đáy là $$p = \dfrac{3 \cdot 10}{2} = 15\text{ cm}$$.
  Diện tích vải cần dùng là:
  $$S_{\text{xq}} = p \cdot d = 15 \cdot 12 = 180\text{ cm}^2.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Bài toán ngược và so sánh với lăng trụ đứng).** Một khối gỗ hình chóp tam giác đều có thể tích $$V = 160\text{ cm}^3$$ và diện tích mặt đáy $$S_{\text{đáy}} = 40\text{ cm}^2$$.
a) Tính chiều cao $$h$$ của khối gỗ đó.
b) Nếu có một khối lăng trụ đứng tam giác cùng diện tích đáy $$40\text{ cm}^2$$ và cùng chiều cao $$h$$ vừa tìm được, thì thể tích khối lăng trụ đứng bằng bao nhiêu?

- **a) Tính chiều cao $$h$$:**
  Từ công thức $$V = \dfrac{1}{3} S_{\text{đáy}} \cdot h$$, suy ra:
  $$h = \dfrac{3V}{S_{\text{đáy}}} = \dfrac{3 \cdot 160}{40} = 12\text{ cm}.$$
- **b) Tính thể tích khối lăng trụ đứng:**
  Thể tích khối lăng trụ đứng có cùng đáy và chiều cao gấp $$3$$ lần thể tích hình chóp:
  $$V_{\text{lăng trụ}} = S_{\text{đáy}} \cdot h = 40 \cdot 12 = 480\text{ cm}^3 \quad (= 3 \cdot 160\text{ cm}^3).$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Tính diện tích toàn phần).** Một hộp quà lưu niệm hình chóp tam giác đều có cạnh đáy $$a = 12\text{ cm}$$, cạnh bên $$l = 10\text{ cm}$$ và diện tích mặt đáy $$S_{\text{đáy}} \approx 62{,}4\text{ cm}^2$$. Tính diện tích toàn phần của hộp quà.

- **Bước 1 — Tìm trung đoạn $$d$$:**
  Nửa cạnh đáy là $$\dfrac{a}{2} = \dfrac{12}{2} = 6\text{ cm}$$. Áp dụng định lí Pythagore trên mặt bên:
  $$d = \sqrt{10^2 - 6^2} = \sqrt{100 - 36} = \sqrt{64} = 8\text{ cm}.$$
- **Bước 2 — Tính diện tích xung quanh và diện tích toàn phần:**
  Nửa chu vi đáy là $$p = \dfrac{3 \cdot 12}{2} = 18\text{ cm}$$.
  $$S_{\text{xq}} = 18 \cdot 8 = 144\text{ cm}^2.$$
  $$S_{\text{tp}} = S_{\text{xq}} + S_{\text{đáy}} \approx 144 + 62{,}4 = 206{,}4\text{ cm}^2.$$
</div>

## Ứng dụng

Nhờ cấu trúc $$4$$ mặt tam giác khép kín tạo thành khung cứng vững chắc (tam giác là hình không thể bị biến dạng nếu các cạnh giữ nguyên độ dài), hình chóp tam giác đều xuất hiện rất phổ biến trong đời sống và kỹ thuật:

- **Bao bì và ẩm thực truyền thống:** Hộp sữa giấy hay hộp trà hình chóp tam giác đều (thiết kế kiểu *Tetra Pak* cổ điển) tiết kiệm vật liệu bề mặt, trong khi các món bánh truyền thống như **bánh ít lá gai** hay **bánh ú tro** thường được gói theo dáng chóp tam giác đều để lá gói ôm khít phần nhân.
- **Đồ chơi trí tuệ và mô hình:** Khối **Pyraminx** là một hình chóp tam giác đều hoàn chỉnh với cả $$4$$ mặt là những tam giác đều bằng nhau (trong hình học còn gọi là *tứ diện đều*).
- **Kiến trúc và cắm trại:** Mái lều chữ A thu gọn, chóp tháp trang trí hoặc kết cấu giàn không gian dạng chóp tam giác giúp chịu lực gió tốt từ mọi hướng.

| Tiêu chí so sánh | Lăng trụ đứng tam giác đều | Hình chóp tam giác đều |
| :--- | :--- | :--- |
| Số mặt đáy | $$2$$ mặt đáy song song, bằng nhau | $$1$$ mặt đáy là tam giác đều |
| Các mặt bên | $$3$$ hình chữ nhật bằng nhau | $$3$$ tam giác cân bằng nhau chung đỉnh |
| Số mặt, cạnh, đỉnh | $$5$$ mặt, $$9$$ cạnh, $$6$$ đỉnh | $$4$$ mặt, $$6$$ cạnh, $$4$$ đỉnh |
| Công thức diện tích xung quanh | $$S_{\text{xq}} = C_{\text{đáy}} \cdot h$$ | $$S_{\text{xq}} = \dfrac{1}{2} C_{\text{đáy}} \cdot d = p \cdot d$$ |
| Công thức thể tích | $$V = S_{\text{đáy}} \cdot h$$ | $$V = \dfrac{1}{3} S_{\text{đáy}} \cdot h$$ |

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa hình chóp tam giác đều: phân biệt đường cao và trung đoạn]({{ site.baseurl }}/public/images/chapter34/ex_23_01_tri_pyramid_reg.svg)

**Bài 1.** Tính diện tích xung quanh của hình chóp tam giác đều có cạnh đáy $$a = 8\text{ cm}$$ và trung đoạn $$d = 11\text{ cm}$$.

<details markdown="1">
<summary>Đáp án</summary>

Nửa chu vi đáy là $$p = \dfrac{3 \cdot 8}{2} = 12\text{ cm}$$.
Diện tích xung quanh là:
$$S_{\text{xq}} = p \cdot d = 12 \cdot 11 = 132\text{ cm}^2.$$

</details>

**Bài 2.** Một khối chóp tam giác đều có diện tích đáy $$S_{\text{đáy}} = 27{,}7\text{ cm}^2$$ và chiều cao $$h = 9\text{ cm}$$. Tính thể tích của khối chóp.

<details markdown="1">
<summary>Đáp án</summary>

$$V = \dfrac{1}{3} S_{\text{đáy}} \cdot h = \dfrac{1}{3} \cdot 27{,}7 \cdot 9 = 27{,}7 \cdot 3 = 83{,}1\text{ cm}^3.$$

</details>

### Bậc 2: Hiểu khái niệm

**Bài 3.** Một bạn học sinh cho rằng: *"Trong hình chóp tam giác đều $$S.ABC$$, đường cao $$SH$$ và trung đoạn $$SI$$ có độ dài bằng nhau vì đều kẻ từ đỉnh $$S$$."* Nhận định này đúng hay sai? Giải thích ngắn gọn.

<details markdown="1">
<summary>Đáp án</summary>

Nhận định đó **sai**. Đường cao $$SH$$ vuông góc với mặt phẳng đáy $$(ABC)$$ tại trọng tâm $$H$$, còn trung đoạn $$SI$$ là đường cao của mặt bên $$SBC$$ (nằm nghiêng, đi từ $$S$$ đến trung điểm $$I$$ của cạnh đáy $$BC$$). Trong tam giác vuông $$\triangle SHI$$ vuông tại $$H$$, $$SI$$ là cạnh huyền còn $$SH$$ là cạnh góc vuông nên luôn có $$d = SI > SH = h$$.

</details>

**Bài 4.** Khi gấp đôi độ dài trung đoạn $$d$$ và giữ nguyên cạnh đáy $$a$$ của một hình chóp tam giác đều thì diện tích xung quanh $$S_{\text{xq}}$$ thay đổi như thế nào?

<details markdown="1">
<summary>Đáp án</summary>

Vì $$S_{\text{xq}} = p \cdot d$$ và nửa chu vi đáy $$p$$ không đổi nên khi $$d$$ tăng lên $$2$$ lần thì $$S_{\text{xq}}$$ cũng **tăng lên $$2$$ lần**.

</details>

### Bậc 3: Phân tích và Chứng minh

**Bài 5.** Một mô hình hình chóp tam giác đều có cạnh đáy $$a = 12\text{ cm}$$, cạnh bên $$l = 10\text{ cm}$$, diện tích đáy $$S_{\text{đáy}} \approx 62{,}4\text{ cm}^2$$ và chiều cao $$h \approx 7{,}2\text{ cm}$$.
a) Tính trung đoạn $$d$$ và diện tích toàn phần $$S_{\text{tp}}$$ của mô hình.
b) Tính thể tích $$V$$ của mô hình.

<details markdown="1">
<summary>Đáp án</summary>

a) Trung điểm $$I$$ của cạnh đáy chia cạnh đáy thành hai đoạn bằng $$\dfrac{12}{2} = 6\text{ cm}$$.
Theo định lí Pythagore trên mặt bên: $$d = \sqrt{10^2 - 6^2} = 8\text{ cm}$$.
Nửa chu vi đáy: $$p = \dfrac{3 \cdot 12}{2} = 18\text{ cm} \implies S_{\text{xq}} = 18 \cdot 8 = 144\text{ cm}^2$$.
Diện tích toàn phần: $$S_{\text{tp}} = S_{\text{xq}} + S_{\text{đáy}} \approx 144 + 62{,}4 = 206{,}4\text{ cm}^2$$.

b) Thể tích: $$V = \dfrac{1}{3} S_{\text{đáy}} \cdot h \approx \dfrac{1}{3} \cdot 62{,}4 \cdot 7{,}2 = 20{,}8 \cdot 7{,}2 = 149{,}76\text{ cm}^3$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

**Bài 6.** Có hai bể chứa nước dạng rỗng: bể $$A$$ là hình lăng trụ đứng tam giác, bể $$B$$ là hình chóp tam giác đều có cùng diện tích đáy $$S$$ và cùng chiều cao $$h$$. Nếu giữ nguyên chiều cao $$h$$ của bể $$B$$, ta phải tăng diện tích đáy của bể $$B$$ lên mấy lần để bể $$B$$ chứa được lượng nước đúng bằng bể $$A$$?

<details markdown="1">
<summary>Đáp án</summary>

Thể tích bể $$A$$ là $$V_A = S \cdot h$$. Thể tích bể $$B$$ ban đầu là $$V_B = \dfrac{1}{3} S \cdot h$$.
Để $$V_{B\text{ mới}} = V_A = S \cdot h$$ mà chiều cao $$h$$ giữ nguyên, thì:
$$\dfrac{1}{3} S_{\text{mới}} \cdot h = S \cdot h \implies S_{\text{mới}} = 3S.$$
Vậy phải tăng diện tích đáy của bể $$B$$ lên **$$3$$ lần**.

</details>

### Bậc 5: Khám phá mở rộng

**Bài 7.** Một khối tứ diện đều là hình chóp tam giác đều đặc biệt có **cả $$6$$ cạnh đều bằng $$a$$** (tức $$4$$ mặt đều là những tam giác đều bằng nhau). Nếu giữ nguyên cạnh đáy $$a$$ và thu ngắn dần chiều cao $$h$$ tiến về $$0$$, điều gì xảy ra với trung đoạn $$d$$, diện tích xung quanh $$S_{\text{xq}}$$ và thể tích $$V$$? Khi $$h \to 0$$, giá trị nhỏ nhất mà $$d$$ tiến tới là bao nhiêu (theo $$a$$)?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Hình chóp tam giác đều có tất cả bao nhiêu mặt, bao nhiêu cạnh và bao nhiêu đỉnh?

<details markdown="1">
<summary>Đáp án</summary>

Có $$4$$ mặt ($$1$$ mặt đáy tam giác đều + $$3$$ mặt bên tam giác cân), $$6$$ cạnh ($$3$$ cạnh đáy + $$3$$ cạnh bên) và $$4$$ đỉnh.

</details>

**Bài tập 2 (Thông hiểu).** Tính diện tích xung quanh của một hình chóp tam giác đều có chu vi đáy bằng $$24\text{ cm}$$ và trung đoạn bằng $$10\text{ cm}$$.

<details markdown="1">
<summary>Đáp án</summary>

$$S_{\text{xq}} = \dfrac{1}{2} C_{\text{đáy}} \cdot d = \dfrac{1}{2} \cdot 24 \cdot 10 = 120\text{ cm}^2$$.

</details>

**Bài tập 3 (Vận dụng).** Một khối chóp tam giác đều có thể tích $$V = 120\text{ cm}^3$$ và chiều cao $$h = 10\text{ cm}$$. Tính diện tích mặt đáy của hình chóp đó.

<details markdown="1">
<summary>Đáp án</summary>

Từ $$V = \dfrac{1}{3} S_{\text{đáy}} \cdot h \implies S_{\text{đáy}} = \dfrac{3V}{h} = \dfrac{3 \cdot 120}{10} = 36\text{ cm}^2$$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Cấu tạo:** Đáy là tam giác đều; $$3$$ mặt bên là $$3$$ tam giác cân bằng nhau chung đỉnh; tổng cộng $$4$$ mặt, $$6$$ cạnh, $$4$$ đỉnh.
- **Diện tích xung quanh và toàn phần** (dùng **trung đoạn $$d$$**): $$S_{\text{xq}} = p \cdot d = \dfrac{1}{2} C_{\text{đáy}} \cdot d$$ và $$S_{\text{tp}} = S_{\text{xq}} + S_{\text{đáy}}$$.
- **Thể tích** (dùng **chiều cao $$h$$**): $$V = \dfrac{1}{3} S_{\text{đáy}} \cdot h$$ (bằng $$\dfrac{1}{3}$$ thể tích lăng trụ đứng cùng đáy và chiều cao).
- **Liên hệ mặt bên:** Với cạnh đáy $$a$$ và cạnh bên $$l$$, ta có $$d = \sqrt{l^2 - \left(\dfrac{a}{2}\right)^2}$$.
</div>
