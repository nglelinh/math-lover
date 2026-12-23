---
layout: post
title: "Làm tròn và ước lượng"
chapter: '14'
order: 5
lang: vi
categories:
- chapter14
lesson_type: required
excerpt: "Quy tắc làm tròn số nguyên, số thập phân đến một hàng cho trước và ứng dụng ước lượng kết quả khi mua sắm, tính nhẩm."
---

Khi tính tiền đi siêu thị với các món hàng giá $$19\,900$$ đồng, $$41\,200$$ đồng và $$28\,500$$ đồng, ta thường nhẩm nhanh $$20\,000 + 40\,000 + 30\,000 = 90\,000$$ đồng để kiểm tra xem mang $$100\,000$$ đồng có đủ trả không. Đó chính là **làm tròn** và **ước lượng**.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- xác định đúng hàng quy tròn (hàng chục, hàng trăm, hàng phần mười, hàng phần trăm,...);
- áp dụng quy tắc làm tròn cho cả số nguyên và số thập phân (kể cả số âm);
- ước lượng nhanh kết quả phép tính để kiểm tra sai sót khi bấm máy tính hoặc tính nhẩm trong đời sống.

</div>

## Bài toán mở đầu

Trong một bài kiểm tra, bạn Minh bấm máy tính phép nhân $$29{,}8 \cdot 4{,}12$$ và chép kết quả vào vở là $$1227{,}76$$. Chỉ nhìn lướt qua, cô giáo đã khoanh tròn và nhận xét ngay: *"Kết quả này lớn hơn thực tế khoảng $$10$$ lần!"* Cô giáo không cần tính tay phép nhân phức tạp ấy mà vẫn phát hiện ra ngay lỗi bấm nhầm dấu phẩy.

**Câu hỏi:** Cô giáo đã dùng mẹo gì để kiểm tra nhanh như vậy, và khi làm tròn một số bất kì đến một hàng cho trước, ta dựa vào chữ số nào để quyết định giữ nguyên hay tăng thêm $$1$$?

## Trực giác và Khám phá

Làm tròn thực chất là **tìm mốc tròn gần nhất trên trục số**. Chẳng hạn, muốn làm tròn $$3\,472$$ đến hàng trăm, hãy hình dung hai cột mốc hàng trăm kẹp lấy nó là $$3\,400$$ và $$3\,500$$. Điểm chính giữa hai cột mốc này là $$3\,450$$. Vì $$3\,472$$ đã vượt qua điểm giữa $$3\,450$$ (chữ số hàng chục là $$7 \ge 5$$), nên $$3\,472$$ nằm gần cột mốc $$3\,500$$ hơn. Vậy làm tròn đến hàng trăm ta được $$3\,500$$.

Trường hợp chữ số ngay bên phải bằng đúng $$5$$ (như $$3\,450$$) nằm chính giữa hai cột mốc, toán học quy ước **làm tròn lên** (tăng hàng quy tròn thêm $$1$$) để mọi người cùng thống nhất một kết quả.

Còn **ước lượng** là biến các con số lẻ thành những mốc tròn dễ nhẩm rồi tính nhanh trong đầu. Với $$29{,}8 \cdot 4{,}12$$, làm tròn mỗi số đến hàng đơn vị được $$30 \cdot 4 = 120$$. Nhờ mốc $$120$$ này, ta biết ngay đáp án thật phải loanh quanh $$120$$, nên con số $$1227{,}76$$ chắc chắn đã bị lệch dấu phẩy.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Quy tắc 1 (Làm tròn số đến một hàng cho trước).** Để làm tròn một số đến một hàng xác định (gọi là **hàng quy tròn**), ta xét chữ số đứng **ngay bên phải** hàng quy tròn:

- Nếu chữ số đó **nhỏ hơn $$5$$** ($$0, 1, 2, 3, 4$$): **giữ nguyên** chữ số ở hàng quy tròn.
- Nếu chữ số đó **lớn hơn hoặc bằng $$5$$** ($$5, 6, 7, 8, 9$$): **cộng thêm $$1$$** vào chữ số ở hàng quy tròn (nếu chữ số hàng quy tròn là $$9$$ thì viết $$0$$ và nhớ $$1$$ sang hàng bên trái).

Sau đó:
- Các chữ số bên phải hàng quy tròn thuộc **phần nguyên** thì thay bằng chữ số $$0$$.
- Các chữ số bên phải hàng quy tròn thuộc **phần thập phân** thì bỏ đi.
</div>

Đối với số âm, ta làm tròn phần số dương tương ứng rồi đặt dấu trừ (`-`) ở phía trước kết quả.

<div class="textbook-statement" markdown="1">
**Quy tắc 2 (Ước lượng kết quả phép tính).** Để ước lượng kết quả một phép tính, ta làm tròn từng số hạng, thừa số hoặc số chia đến một hàng thích hợp (thường là hàng lớn nhất hoặc hàng đơn vị) rồi thực hiện phép tính nhẩm với các số đã làm tròn. Kí hiệu xấp xỉ là $$\approx$$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.**
- **Bỏ mất chữ số $$0$$ ở phần nguyên:** Khi làm tròn $$3\,472$$ đến hàng trăm, viết $$35$$ là sai hoàn toàn; phải thay $$7$$ và $$2$$ bằng $$0$$ để giữ đúng hàng trăm là $$3\,500$$.
- **Làm tròn dây chuyền từ phải sang trái:** Chẳng hạn muốn làm tròn $$14{,}446$$ đến hàng phần mười, không được làm tròn từng nấc $$14{,}446 \to 14{,}45 \to 14{,}5$$. Phải nhìn thẳng chữ số ngay bên phải hàng phần mười là $$4 < 5$$, nên kết quả đúng là $$14{,}4$$.
- **Quên chữ số $$0$$ ở phần thập phân khi đề chỉ rõ hàng làm tròn:** Khi làm tròn $$-7{,}962$$ đến hàng phần mười, kết quả là $$-8{,}0$$ (giữ chữ số $$0$$ sau dấu phẩy để thể hiện độ chính xác đến hàng phần mười, dù giá trị bằng $$-8$$).
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Làm tròn số nguyên và số thập phân).**

1. Làm tròn $$3\,472$$ đến hàng trăm: hàng quy tròn là $$4$$, chữ số ngay bên phải là $$7 \ge 5 \implies 3\,500$$.
2. Làm tròn $$18{,}436$$ đến hàng phần mười: hàng quy tròn là $$4$$, chữ số ngay bên phải là $$3 < 5 \implies 18{,}4$$.
3. Làm tròn $$-7{,}962$$ đến hàng phần mười: xét phần số $$7{,}962$$, hàng phần mười là $$9$$, chữ số bên phải là $$6 \ge 5$$ nên tăng $$9$$ thêm $$1$$ thành $$10$$ (viết $$0$$ nhớ $$1$$ sang $$7$$), được $$8{,}0$$. Vậy $$-7{,}962 \approx -8{,}0$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Làm tròn cùng một số đến nhiều hàng khác nhau).** Làm tròn số $$25\,489{,}735$$ đến:

- **Hàng phần trăm:** chữ số hàng phần nghìn là $$5 \ge 5 \implies 25\,489{,}74$$.
- **Hàng đơn vị:** chữ số hàng phần mười là $$7 \ge 5 \implies 25\,490$$.
- **Hàng nghìn:** hàng quy tròn là $$5$$, chữ số hàng trăm là $$4 < 5 \implies 25\,000$$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Ước lượng để kiểm tra phép tính).** Ước lượng kết quả phép tính $$29{,}8 \cdot 4{,}12$$ và đối chiếu với kết quả bấm máy $$1227{,}76$$.

- Làm tròn đến hàng đơn vị: $$29{,}8 \approx 30$$ và $$4{,}12 \approx 4$$.
- Tích ước lượng: $$30 \cdot 4 = 120$$.
- Vì $$1227{,}76$$ lớn gấp $$10$$ lần $$120$$ nên kết quả bấm máy đã bị đặt nhầm dấu phẩy (kết quả đúng là $$122{,}776$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Ước lượng tổng chi phí khi mua sắm).** Một khách hàng mua $$3$$ kg cam giá $$38\,500$$ đồng/kg và $$2$$ hộp sữa giá $$29\,200$$ đồng/hộp. Hãy ước lượng tổng số tiền phải trả.

- Làm tròn giá mỗi món đến hàng nghìn (hoặc hàng chục nghìn để nhẩm nhanh):
  $$38\,500 \approx 39\,000$$ (hoặc $$40\,000$$); $$\; 29\,200 \approx 29\,000$$ (hoặc $$30\,000$$).
- Nếu làm tròn đến hàng chục nghìn: tổng ước lượng khoảng $$3 \cdot 40\,000 + 2 \cdot 30\,000 = 180\,000$$ đồng.
- (Giá tính chính xác: $$3 \cdot 38\,500 + 2 \cdot 29\,200 = 115\,500 + 58\,400 = 173\,900$$ đồng, rất sát với mức ước lượng $$180\,000$$ đồng và an toàn để mang đủ tiền.)
</div>

## Ứng dụng

- **Chi tiêu và mua sắm hằng ngày:** Trước khi ra quầy thu ngân, việc làm tròn giá từng món hàng lên mức tròn chục nghìn giúp bạn biết ngay số tiền mang theo có đủ không và dễ phát hiện nếu thu ngân quét nhầm số lượng.
- **Thống kê và báo cáo dân số, diện tích:** Khi nói dân số một thành phố hay diện tích một quốc gia trên báo chí, người ta thường làm tròn đến hàng nghìn hoặc hàng trăm nghìn (ví dụ $$99{,}5$$ triệu người) để người đọc dễ nhớ và dễ so sánh hơn dãy số dài lẻ đến từng đơn vị.
- **Kiểm tra độ hợp lí trong thí nghiệm và đo đạc:** Các dụng cụ đo như cân điện tử, thước kẹp hay đồng hồ bấm giờ đều có sai số nhất định, nên kết quả đo luôn được làm tròn đến chữ số có nghĩa phù hợp với độ chia nhỏ nhất của dụng cụ.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa quy tắc làm tròn số nguyên và số thập phân âm]({{ site.baseurl }}/public/images/chapter14/ex_03_05_rounding_est.svg)

1. Làm tròn số $$4\,738$$ đến: a) hàng chục; $$\;$$ b) hàng trăm; $$\;$$ c) hàng nghìn.
2. Làm tròn số $$-15{,}374$$ đến: a) hàng phần mười; $$\;$$ b) hàng phần trăm; $$\;$$ c) hàng đơn vị.

<details markdown="1">
<summary>Đáp án</summary>

1. a) $$4\,740$$ (vì $$8 \ge 5$$); $$\quad$$ b) $$4\,700$$ (vì $$3 < 5$$); $$\quad$$ c) $$5\,000$$ (vì $$7 \ge 5$$).
2. a) $$-15{,}4$$ (vì $$7 \ge 5$$); $$\quad$$ b) $$-15{,}37$$ (vì $$4 < 5$$); $$\quad$$ c) $$-15$$ (vì $$3 < 5$$).

</details>

### Bậc 2: Hiểu khái niệm

1. Một cây cầu có tải trọng tối đa cho phép là $$5$$ tấn. Một xe tải chở hàng có khối lượng đo được là $$5{,}3$$ tấn; nếu làm tròn đến hàng đơn vị thì được $$5$$ tấn. Xe tải này có được phép qua cầu không? Vì sao?
2. Tìm hai số thập phân khác nhau sao cho khi làm tròn đến hàng phần mười, cả hai số đều cho kết quả là $$4{,}6$$.

<details markdown="1">
<summary>Đáp án</summary>

1. **Không** được phép qua cầu. Việc làm tròn chỉ giúp viết gọn, còn khối lượng thực tế $$5{,}3$$ tấn đã vượt quá giới hạn an toàn $$5$$ tấn của cầu.
2. Có vô số cặp số như vậy, ví dụ $$4{,}58$$ và $$4{,}62$$ (mọi số trong đoạn từ $$4{,}55$$ đến dưới $$4{,}65$$ khi làm tròn đến hàng phần mười đều ra $$4{,}6$$).

</details>

### Bậc 3: Phân tích và Chứng minh

1. Hãy ước lượng kết quả các phép tính sau rồi so sánh với giá trị đúng (bằng cách làm tròn các số hạng/thừa số đến hàng đơn vị hoặc hàng chục):
   a) $$49{,}7 \cdot 6{,}08$$; $$\qquad$$ b) $$398{,}4 : 19{,}6$$.
2. Một số nguyên dương $$N$$ sau khi làm tròn đến hàng chục cho kết quả là $$240$$. Hỏi giá trị nhỏ nhất và lớn nhất có thể của $$N$$ là bao nhiêu?

<details markdown="1">
<summary>Đáp án</summary>

1. a) Ước lượng: $$50 \cdot 6 = 300$$ (giá trị đúng: $$49{,}7 \cdot 6{,}08 = 302{,}176$$).
   b) Ước lượng: $$400 : 20 = 20$$ (giá trị đúng: $$398{,}4 : 19{,}6 \approx 20{,}33$$).
2. Để làm tròn đến hàng chục ra $$240$$, chữ số hàng đơn vị của các số từ $$235$$ đến $$239$$ đều $$\ge 5$$ (làm tròn lên $$240$$), còn các số từ $$240$$ đến $$244$$ có hàng đơn vị $$< 5$$ (giữ nguyên $$240$$). Vậy giá trị nhỏ nhất của $$N$$ là $$235$$ và lớn nhất là $$244$$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Để làm tròn số $$3{,}447$$ đến hàng phần mười, bạn Hà làm hai bước: bước $$1$$ làm tròn đến hàng phần trăm được $$3{,}45$$; bước $$2$$ làm tròn $$3{,}45$$ đến hàng phần mười được $$3{,}5$$. Cách làm của bạn Hà đúng hay sai? Giải thích.

<details markdown="1">
<summary>Đáp án</summary>

Cách làm của bạn Hà là **sai** (lỗi làm tròn dây chuyền). Trên trục số, $$3{,}447 < 3{,}45$$, tức là $$3{,}447$$ vẫn nằm gần $$3{,}4$$ hơn là $$3{,}5$$. Khi làm tròn đến hàng phần mười, chỉ xét chữ số hàng phần trăm là $$4 < 5$$, nên kết quả đúng phải là $$3{,}4$$.

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu một chiếc thang máy ghi sức chứa tối đa $$8$$ người (hoặc $$600\text{ kg}$$), khi có $$25$$ người cần đi lên tầng trên thì phải chia làm ít nhất mấy lượt thang máy? Ở đây ta làm tròn theo quy tắc thông thường hay luôn phải làm tròn lên? Hãy nêu thêm $$2$$ tình huống thực tế mà ta *bắt buộc* phải làm tròn lên hoặc *bắt buộc* phải làm tròn xuống thay vì theo quy tắc $$5$$.
2. Trong các kì thi Olympic thể dục dụng cụ hay trượt băng, điểm của $$5$$ giám khảo đôi khi chỉ cách nhau $$0{,}001$$ điểm. Theo em, nếu chỉ làm tròn đến hàng đơn vị thì điều gì sẽ xảy ra?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Làm tròn số $$125{,}648$$ đến: a) hàng đơn vị; b) hàng phần trăm.

<details markdown="1">
<summary>Đáp án</summary>

a) Chữ số phần mười là $$6 \ge 5 \implies 126$$.
b) Chữ số phần nghìn là $$8 \ge 5 \implies 125{,}65$$.

</details>

**Bài tập 2 (Thông hiểu).** Dân số một thành phố là $$8\,942\,310$$ người. Làm tròn số dân này đến hàng trăm nghìn.

<details markdown="1">
<summary>Đáp án</summary>

Hàng trăm nghìn là chữ số $$9$$, chữ số bên phải là $$4 < 5$$ nên giữ nguyên $$9$$ và thay các chữ số bên phải bằng $$0$$: kết quả là $$8\,900\,000$$ người.

</details>

**Bài tập 3 (Vận dụng).** Bạn An muốn mua $$4$$ quyển vở giá $$11\,800$$ đồng/quyển và $$3$$ cây bút giá $$5\,200$$ đồng/cây. Hãy ước lượng tổng số tiền để xem $$65\,000$$ đồng có đủ trả không.

<details markdown="1">
<summary>Đáp án</summary>

Làm tròn đến hàng nghìn: $$11\,800 \approx 12\,000$$ và $$5\,200 \approx 5\,000$$.
Tổng tiền ước lượng: $$4 \cdot 12\,000 + 3 \cdot 5\,000 = 48\,000 + 15\,000 = 63\,000$$ đồng.
(Tính chính xác: $$4 \cdot 11\,800 + 3 \cdot 5\,200 = 47\,200 + 15\,600 = 62\,800$$ đồng $$< 65\,000$$ đồng, nên $$65\,000$$ đồng đủ trả.)

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- Nhìn trực tiếp chữ số ngay bên phải hàng quy tròn: nhỏ hơn $$5$$ thì giữ nguyên hàng quy tròn, từ $$5$$ trở lên thì cộng thêm $$1$$.
- Phần nguyên bên phải hàng quy tròn thay bằng $$0$$; phần thập phân bên phải hàng quy tròn bỏ đi (không làm tròn dây chuyền nhiều bước).
- Ước lượng trước khi tính hoặc sau khi bấm máy giúp kiểm tra nhanh độ hợp lí và phát hiện lỗi đặt nhầm dấu phẩy.
</div>
