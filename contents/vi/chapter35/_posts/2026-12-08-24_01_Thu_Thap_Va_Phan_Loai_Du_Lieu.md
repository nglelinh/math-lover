---
layout: post
title: "Thu thập và phân loại dữ liệu"
chapter: '35'
order: 1
lang: vi
categories:
- chapter35
lesson_type: required
excerpt: "Phân biệt dữ liệu rời rạc và dữ liệu liên tục, thu thập dữ liệu từ nguồn có sẵn hoặc trực tiếp và kiểm tra tính hợp lí."
---

Khi đo chiều cao của các bạn trong lớp ($$1{,}52\text{ m}$$; $$1{,}585\text{ m}$$), giá trị có thể nhận bất kì số thực nào trong một khoảng; nhưng khi đếm số quyển sách trên bàn ($$0, 1, 2, 3$$), ta chỉ đếm bằng số nguyên. Phân biệt **dữ liệu rời rạc** và **dữ liệu liên tục** cùng cách kiểm tra tính hợp lí giúp ta thu thập đúng thông tin và chọn công cụ phân tích sau này.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- phân biệt dữ liệu **thu thập trực tiếp** (quan sát, phỏng vấn, làm thí nghiệm, lập phiếu hỏi) và **thu thập gián tiếp** (từ báo cáo, sách báo, cơ sở dữ liệu có sẵn);
- phân loại được **dữ liệu định tính** và **dữ liệu định lượng**, đồng thời phân biệt **số liệu rời rạc** và **số liệu liên tục**;
- phát hiện các lỗi bất hợp lí trong bảng dữ liệu thống kê và chuẩn hóa đơn vị đo trước khi phân tích.

</div>

## Bài toán mở đầu

Để chuẩn bị cho *Ngày hội Thể thao* của khối 8, ban tổ chức lớp 8A cần lập hồ sơ đăng kí gồm nhiều thông tin: môn thi đấu yêu thích của từng bạn, số đôi giày thi đấu cần mượn, chiều cao, cân nặng, thời gian chạy thử $$100\text{ m}$$ và dự báo nhiệt độ buổi sáng hôm diễn ra ngày hội. Với bốn mục đầu, các bạn phát phiếu khảo sát và trực tiếp bấm giờ ở sân trường; riêng dự báo nhiệt độ thì tra cứu trên trang thông tin của Trung tâm Dự báo Khí tượng Thủy văn Quốc gia. Khi tổng hợp lại, một thành viên ghi bảng tỉ lệ phần trăm học sinh chọn các môn thể thao có tổng lên tới $$105\%$$, còn thời gian chạy của một bạn lại ghi bằng phút trong khi các bạn khác ghi bằng giây.

**Câu hỏi:** Làm thế nào để phân loại rạch ròi nguồn gốc cũng như bản chất của từng loại thông tin trên, và dựa vào dấu hiệu nào để phát hiện nhanh những con số "bất ổn" trước khi đưa vào biểu đồ?

## Trực giác và Khám phá

Mọi dữ liệu thống kê đều trả lời cho hai câu hỏi lớn: *"Ta lấy dữ liệu từ đâu?"* và *"Con số hay thông tin đó mang bản chất gì?"*.

Về nguồn gốc, nếu bạn tự mình đứng ở cổng trường đếm số xe đạp, tự phát phiếu hỏi hoặc tự bấm đồng hồ đo thời gian chạy, dữ liệu đi thẳng từ thực tế vào sổ ghi chép của bạn — đó là **thu thập trực tiếp**. Ngược lại, nếu bạn mở niên giám thống kê, báo cáo của thư viện hay bảng giá điện tử trên mạng để lấy số liệu đã được người khác tổng hợp sẵn, bạn đang **thu thập gián tiếp**.

Về bản chất, không phải dữ liệu nào cũng là con số. Tên tỉnh thành, màu áo đồng phục hay mức độ hài lòng ("Rất thích", "Bình thường") là **dữ liệu định tính** (mô tả bằng chữ hoặc nhãn). Khi dữ liệu là **số** (dữ liệu định lượng), hãy hình dung cách tạo ra nó:
- Nếu bạn phải **đếm** từng đơn vị tách rời nhau — chẳng hạn $$0, 1, 2, 3$$ quyển vở — giữa $$1$$ và $$2$$ không thể có $$1{,}47$$ quyển vở, thì đó là **số liệu rời rạc**.
- Nếu bạn phải dùng thước, cân hoặc đồng hồ để **đo** — chẳng hạn chiều cao $$1{,}52\text{ m}$$ hay thời gian $$12{,}45\text{ s}$$ — thì giữa hai giá trị bất kì luôn tồn tại vô số giá trị trung gian tùy thuộc vào độ chia nhỏ của dụng cụ đo. Đó là **số liệu liên tục**.

Cuối cùng, dữ liệu thu về không tự động "sạch". Con người có thể bấm nhầm máy tính, học sinh có thể đánh dấu hai phương án khi chỉ được chọn một, hoặc hai người ghi theo hai đơn vị khác nhau. Kiểm tra **tính hợp lí** giống như bước "soi lỗi" trước khi nấu ăn: nguyên liệu có đúng đơn vị, tổng các thành phần có khớp $$100\%$$ và giá trị có nằm trong giới hạn tự nhiên hay không.

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Thu thập trực tiếp và thu thập gián tiếp).**
- **Thu thập trực tiếp** là việc thu thập dữ liệu thông qua quan sát, làm thí nghiệm, lập bảng hỏi hoặc phỏng vấn trực tiếp đối tượng nghiên cứu.
- **Thu thập gián tiếp** là việc thu thập dữ liệu từ các nguồn có sẵn như sách, báo, tạp chí, báo cáo thống kê hoặc cơ sở dữ liệu trực tuyến đáng tin cậy.
</div>

<div class="textbook-definition" markdown="1">
**Định nghĩa 2 (Phân loại dữ liệu thống kê).**
- **Dữ liệu không là số (dữ liệu định tính):** biểu thị đặc điểm, tính chất, tên gọi hoặc phân loại (ví dụ: tên môn học, giới tính, xếp loại học lực).
- **Dữ liệu là số (dữ liệu định lượng):** gồm hai loại:
  - **Số liệu rời rạc:** là số liệu đếm được bằng các số tự nhiên hoặc chỉ nhận các giá trị tách rời nhau (ví dụ: số học sinh giỏi, số bàn thắng, cỡ giày).
  - **Số liệu liên tục:** là số liệu nhận được từ phép đo (chiều dài, cân nặng, thời gian, nhiệt độ, diện tích), có thể nhận mọi giá trị trong một khoảng liên tục.
</div>

<div class="textbook-statement" markdown="1">
**Quy tắc (Kiểm tra tính hợp lí của dữ liệu).**
Một bảng dữ liệu được coi là hợp lí khi thỏa mãn đồng thời các tiêu chí sau:
1. **Đúng phạm vi và thực tế:** giá trị không vi phạm quy luật tự nhiên hoặc điều kiện bài toán (ví dụ: số học sinh không thể là số âm hay số thập phân; tuổi học sinh THCS không thể là $$150$$).
2. **Tổng hợp khớp quy mô:** tổng số lượng các nhóm thành phần phải bằng đúng cỡ mẫu khảo sát; tổng các tỉ lệ phần trăm của các phần rời nhau trong một tổng thể phải bằng $$100\%$$.
3. **Thống nhất đơn vị và định dạng:** mọi số liệu trong cùng một cột phải dùng chung một đơn vị đo (cùng $$\text{cm}$$, cùng $$\text{kg}$$, cùng giây...).
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp.** Nhiều bạn cứ thấy dấu phẩy thập phân là kết luận ngay đó là số liệu liên tục, hoặc thấy số nguyên thì cho là rời rạc. Điều này **không chính xác**:
- **Cỡ giày** ở cửa hàng có thể ghi $$38; 38{,}5; 39$$ nhưng vẫn là **số liệu rời rạc**, vì nhà sản xuất chỉ làm theo từng nấc cố định, không có cỡ $$38{,}237$$.
- **Chiều cao** học sinh khi ghi làm tròn thành $$155\text{ cm}, 160\text{ cm}$$ trông giống số nguyên, nhưng bản chất nó vẫn là kết quả của **phép đo độ dài** nên là **số liệu liên tục**.
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Phân biệt phương pháp thu thập).**
Lớp 8A muốn tìm hiểu thói quen đọc sách của học sinh trong trường bằng hai việc sau:
a) Phát phiếu hỏi cho $$60$$ bạn ngẫu nhiên ở sân trường về số sách đã đọc trong tháng trước.
b) Xin bảng thống kê số lượt mượn sách theo từng tháng trong năm học vừa qua từ cô thủ thư.

**Lời giải:**
- Việc (a) là **thu thập trực tiếp**, vì học sinh tự thiết kế bảng hỏi và trực tiếp lấy câu trả lời từ các bạn.
- Việc (b) là **thu thập gián tiếp**, vì số liệu đã được thư viện ghi nhận và tổng hợp sẵn từ trước.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Phân loại dữ liệu rời rạc và liên tục).**
Phân loại các dữ liệu sau thành: dữ liệu không là số, số liệu rời rạc, hoặc số liệu liên tục:
a) Số tin nhắn mỗi bạn nhận được trong một ngày.
b) Thời gian (tính bằng phút) để hoàn thành một bài kiểm tra $$15$$ phút.
c) Tên câu lạc bộ ngoại khóa mà học sinh tham gia.
d) Nhiệt độ cơ thể (tính bằng $${}^\circ\text{C}$$) đo được tại phòng y tế trường.

**Lời giải:**
- a) **Số liệu rời rạc** (chỉ đếm được $$0, 1, 2, \ldots$$ tin nhắn).
- b) **Số liệu liên tục** (thời gian đo được có thể nhận mọi giá trị trong khoảng $$[0; 15]$$ phút, như $$11{,}5$$ phút hay $$12{,}34$$ phút).
- c) **Dữ liệu không là số** (dữ liệu định tính: CLB Bóng đá, CLB Tin học, CLB Mỹ thuật...).
- d) **Số liệu liên tục** (nhiệt độ là đại lượng đo đạc liên tục, ví dụ $$36{,}7^\circ\text{C}$$).
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Phát hiện lỗi bất hợp lí trong bảng khảo sát).**
Một nhóm khảo sát $$40$$ học sinh lớp 8B về *phương tiện chính* đến trường (mỗi bạn chỉ được chọn một phương án) và lập bảng sau:

| Phương tiện | Số học sinh | Tỉ lệ phần trăm |
|---|---|---|
| Xe đạp | $$18$$ | $$45\%$$ |
| Đi bộ | $$10$$ | $$25\%$$ |
| Xe máy điện | $$8$$ | $$20\%$$ |
| Xe buýt | $$6$$ | $$15\%$$ |

Hãy kiểm tra tính hợp lí của bảng số liệu trên.

**Lời giải:**
- **Kiểm tra tổng số học sinh:**
  $$18 + 10 + 8 + 6 = 42 \text{ (học sinh)}.$$
  Kết quả này lớn hơn cỡ mẫu $$40$$ học sinh ($$42 \neq 40$$).
- **Kiểm tra tổng tỉ lệ phần trăm:**
  $$45\% + 25\% + 20\% + 15\% = 105\% \neq 100\%.$$
- **Kết luận:** Bảng số liệu **chưa hợp lí**. Nguyên nhân có thể do có học sinh chọn nhiều hơn một phương tiện, hoặc người nhập liệu đã đếm thừa $$2$$ phiếu. Cần rà soát lại phiếu gốc trước khi vẽ biểu đồ.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Chuẩn hóa đơn vị đo trong bảng dữ liệu).**
Bảng dưới đây ghi lại thời gian chạy cự li $$100\text{ m}$$ của $$4$$ bạn:

| Học sinh | An | Bình | Chi | Dũng |
|---|---|---|---|---|
| Thời gian | $$12{,}8\text{ s}$$ | $$13{,}5\text{ s}$$ | $$0{,}21\text{ phút}$$ | $$14{,}2\text{ s}$$ |

Nếu nhìn lướt qua, có bạn cho rằng Chi chạy nhanh vượt trội vì $$0{,}21 < 12{,}8$$, hoặc ghi nhầm đơn vị. Hãy chuẩn hóa bảng về cùng đơn vị giây và cho biết ai chạy nhanh nhất.

**Lời giải:**
- Đổi thời gian của Chi sang đơn vị giây:
  $$0{,}21\text{ phút} = 0{,}21 \times 60 = 12{,}6\text{ s}.$$
- So sánh cùng đơn vị giây: Chi ($$12{,}6\text{ s}$$) $$<$$ An ($$12{,}8\text{ s}$$) $$<$$ Bình ($$13{,}5\text{ s}$$) $$<$$ Dũng ($$14{,}2\text{ s}$$).
- Vậy **Chi chạy nhanh nhất**, nhưng không phải vì con số $$0{,}21$$ nhỏ bé mà vì $$12{,}6\text{ s}$$ ít hơn An $$0{,}2\text{ s}$$. Việc không đồng nhất đơn vị đo rất dễ dẫn đến đọc sai kết quả.
</div>

## Ứng dụng

Trong đời sống và khoa học dữ liệu, bước thu thập, phân loại và làm sạch dữ liệu (*data cleaning*) chiếm phần lớn thời gian của các nhà phân tích:

- **Điều tra dân số và kinh tế:** Tổng cục Thống kê kết hợp thu thập trực tiếp (phỏng vấn hộ gia đình) và gián tiếp (dữ liệu đăng kí hành chính) để xây dựng bức tranh dân số, thu nhập và việc làm.
- **Y tế và thiết bị thông minh:** Đồng hồ thông minh thu thập đồng thời **số liệu rời rạc** (số bước chân trong ngày) và **số liệu liên tục** (nhịp tim, nồng độ oxy, quãng đường chạy tính bằng $$\text{km}$$).
- **Làm sạch dữ liệu trước khi huấn luyện máy học:** Các kĩ sư dữ liệu phải viết chương trình kiểm tra xem bảng dữ liệu có bị lỗi đơn vị (ví dụ lẫn lộn $$\text{cm}$$ và $$\text{m}$$), thiếu dữ liệu hay tổng phần trăm vượt $$100\%$$ hay không, vì "dữ liệu rác sẽ cho ra kết quả rác".

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa phân loại dữ liệu không là số, rời rạc và liên tục]({{ site.baseurl }}/public/images/chapter35/ex_24_01_data_classify.svg)

Hãy phân loại từng dữ liệu sau thành **dữ liệu không là số**, **số liệu rời rạc**, hoặc **số liệu liên tục**:
a) Số quyển sách có trong ba lô của mỗi bạn học sinh lớp 8.
b) Lượng nước (tính bằng $$\text{ml}$$) trong bình nước cá nhân của mỗi bạn vào đầu giờ học.
c) Tên quận/huyện nơi mỗi bạn đang sinh sống.
d) Số lần ném bóng trúng rổ trong $$10$$ lượt ném của mỗi thành viên đội bóng rổ.

<details markdown="1">
<summary>Đáp án</summary>

- a) **Số liệu rời rạc** (đếm bằng các số tự nhiên $$0, 1, 2, \ldots$$).
- b) **Số liệu liên tục** (thể tích là đại lượng đo đạc trên một khoảng liên tục).
- c) **Dữ liệu không là số** (dữ liệu định tính).
- d) **Số liệu rời rạc** (chỉ nhận các giá trị nguyên từ $$0$$ đến $$10$$).

</details>

### Bậc 2: Hiểu khái niệm

Một cửa hàng đồng phục ghi lại hai thông tin của $$100$$ học sinh:
- Cột 1: Cỡ áo đặt may gồm các nhãn $$\text{S}, \text{M}, \text{L}, \text{XL}$$.
- Cột 2: Chiều cao thực tế của học sinh đo bằng thước dây (tính theo $$\text{cm}$$, làm tròn đến hàng đơn vị).

Hãy cho biết:
a) Cửa hàng thu thập dữ liệu trên bằng cách trực tiếp hay gián tiếp?
b) Tại sao cột 1 là dữ liệu không là số, còn cột 2 dù toàn số nguyên (như $$158, 162$$) vẫn được xếp vào **số liệu liên tục**?

<details markdown="1">
<summary>Đáp án</summary>

a) Đây là **thu thập trực tiếp** (đo trực tiếp hoặc ghi nhận qua phiếu đặt may của từng học sinh).
b) Cột 1 dùng các kí hiệu chữ $$\text{S}, \text{M}, \text{L}, \text{XL}$$ để phân loại nhóm nên là dữ liệu không là số (định tính). Cột 2 tuy viết ở dạng số nguyên nhưng bản chất là kết quả của **phép đo chiều dài**; việc làm tròn đến $$1\text{ cm}$$ chỉ là giới hạn đọc của thước đo chứ không làm mất tính liên tục của đại lượng chiều cao.

</details>

### Bậc 3: Phân tích và Chứng minh

Một bảng khảo sát $$50$$ học sinh về số giờ tự học mỗi ngày (chọn một mức) được ghi lại như sau:

| Mức thời gian | Số học sinh | Tỉ lệ phần trăm |
|---|---|---|
| Dưới $$1$$ giờ | $$8$$ | $$16\%$$ |
| Từ $$1$$ đến dưới $$2$$ giờ | $$22$$ | $$44\%$$ |
| Từ $$2$$ đến dưới $$3$$ giờ | $$15$$ | $$30\%$$ |
| Từ $$3$$ giờ trở lên | $$7$$ | $$10\%$$ |

Biết rằng số liệu ở ba dòng đầu đã được kiểm tra lại là hoàn toàn chính xác. Hãy chỉ ra điểm bất hợp lí ở dòng cuối cùng và tính lại hai con số đúng cho dòng đó.

<details markdown="1">
<summary>Đáp án</summary>

- Tổng số học sinh của ba dòng đầu là $$8 + 22 + 15 = 45$$ (học sinh), tương ứng tổng tỉ lệ là $$16\% + 44\% + 30\% = 90\%$$.
- Vì tổng cỡ mẫu là $$50$$ học sinh và ba dòng đầu đã đúng, nên dòng cuối cùng chỉ có thể có:
  $$50 - 45 = 5 \text{ (học sinh)}.$$
- Tỉ lệ phần trăm đúng của dòng cuối là:
  $$\dfrac{5}{50} \cdot 100\% = 10\%.$$
- Vậy trong bảng gốc, ô **Số học sinh** ở dòng cuối ghi $$7$$ là bị sai (làm tổng số học sinh thành $$52 \neq 50$$, dù ô $$10\%$$ lại khớp với $$5$$ học sinh). Số đúng cần sửa là **$$5$$ học sinh**.

</details>

### Bậc 4: So sánh và Tư duy phản biện

Để tìm hiểu xem học sinh khối 8 có thích dùng đồ uống có đường ở căn tin hay không, nhóm khảo sát đưa ra hai câu hỏi khác nhau:
- **Cách 1:** *"Bạn có thích uống nước ngọt mát lạnh, sảng khoái vào giờ ra chơi không?"*
- **Cách 2:** *"Bạn thường chọn loại đồ uống nào nhất tại căn tin vào giờ ra chơi? (Nước lọc / Sữa / Nước ép / Nước ngọt có ga / Không mua)"*

Hãy so sánh tính khách quan của hai cách hỏi này. Tại sao câu hỏi theo Cách 1 có thể làm sai lệch dữ liệu dù bước đếm số phiếu hoàn toàn chính xác?

<details markdown="1">
<summary>Đáp án</summary>

- **Cách 1** sử dụng các từ ngữ mang tính gợi ý tích cực (*"mát lạnh, sảng khoái"*), dễ dẫn dắt người trả lời chọn "Có", gây thiên lệch dữ liệu. Ngoài ra câu hỏi chỉ có "Có/Không" nên không thu được bức tranh đầy đủ về các lựa chọn khác.
- **Cách 2** đặt câu hỏi trung lập, không khen chê phương án nào và liệt kê đầy đủ các nhóm lựa chọn rời nhau (bao gồm cả *"Không mua"*).
- Bài học rút ra: **Tính hợp lí của dữ liệu** không chỉ nằm ở phép cộng trừ sau khi thu xong, mà bắt đầu ngay từ cách đặt câu hỏi khách quan để tránh thu thập dữ liệu bị thiên lệch.

</details>

### Bậc 5: Khám phá mở rộng

Hãy tự thiết kế một phiếu khảo sát ngắn gồm đúng $$3$$ câu hỏi cho các bạn trong lớp về chủ đề *"Thói quen sử dụng thiết bị điện tử ngoài giờ học"*, trong đó:
- Câu 1 thu thập **dữ liệu không là số**;
- Câu 2 thu thập **số liệu rời rạc**;
- Câu 3 thu thập **số liệu liên tục**.

Sau đó, hãy đề xuất ít nhất $$2$$ quy tắc kiểm tra nhanh để loại bỏ các phiếu trả lời thiếu nghiêm túc hoặc vô lí trước khi nhập số liệu vào máy tính.

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Phân loại dữ liệu: a) Tên $$5$$ tỉnh thành có diện tích lớn nhất Việt Nam; b) Diện tích ($$\text{km}^2$$) của $$5$$ tỉnh thành đó.

<details markdown="1">
<summary>Đáp án</summary>

a) Dữ liệu định tính (không phải số).
b) Dữ liệu định lượng, **số liệu liên tục** (kết quả đo đạc diện tích).

</details>

**Bài tập 2 (Thông hiểu).** Nguồn dữ liệu từ Tổng cục Thống kê Việt Nam về dân số các năm được gọi là thu thập trực tiếp hay gián tiếp? Nếu bảng ghi tỷ lệ phần trăm nam và nữ là $$49{,}8\%$$ và $$51{,}2\%$$, điểm nào chưa hợp lí?

<details markdown="1">
<summary>Đáp án</summary>

Đó là thu thập **gián tiếp** (từ nguồn công bố có sẵn).
Điểm chưa hợp lí: tổng $$49{,}8\% + 51{,}2\% = 101\% \neq 100\%$$.

</details>

**Bài tập 3 (Vận dụng).** Hãy nêu một ví dụ dữ liệu rời rạc và một ví dụ dữ liệu liên tục trong chủ đề "Hoạt động thể thao của lớp 8".

<details markdown="1">
<summary>Đáp án</summary>

- Rời rạc: số lần tâng bóng liên tiếp bằng chân của mỗi bạn ($$5, 12, 0, \ldots$$).
- Liên tục: thời gian hoàn thành một vòng chạy quanh sân trường ($$78{,}4$$ giây, $$82{,}1$$ giây,...).

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">

- **Thu thập trực tiếp** là tự quan sát, đo đạc, phỏng vấn; **thu thập gián tiếp** là khai thác từ nguồn công bố sẵn.
- **Rời rạc** gắn với phép **đếm** các giá trị tách rời; **liên tục** gắn với phép **đo** trên một khoảng giá trị.
- Trước khi vẽ biểu đồ hay phân tích, luôn kiểm tra **tính hợp lí**: tổng số lượng khớp cỡ mẫu, tổng phần trăm $$= 100\%$$, đơn vị đo thống nhất và không có giá trị phi thực tế.

</div>
