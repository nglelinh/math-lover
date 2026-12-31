---
layout: ttt_article
title: "Bài toán “Lãi suất ngân hàng”"
issue: "204-205"
order: 60
pages: "6–7"
section: "Toán quanh ta"
author: "Nguyễn Tiến Hợp (Trường THCS Tân Thượng, Văn Bàn, Lào Cai)"
---

**Trước hết, ta tìm hiểu một số hình thức tính lãi suất như sau:**

**Lãi đơn:** Lãi được tính theo tỉ lệ phần trăm trong một khoảng thời gian cố định trước.

Ví dụ: Khi ta gửi 50 triệu đồng vào một ngân hàng với lãi suất $$7\%$$ /năm thì sau một năm số tiền lãi nhận được là

$$
50 \cdot 7\% = 3,5 \text{ (triệu đồng)}.
$$

Sau hai năm số tiền cả gốc lẫn lãi là

$$
50 + 2 \cdot 3,5 = 57 \text{ (triệu đồng)}.
$$

Sau $$n$$ năm số tiền cả gốc lẫn lãi là

$$
50 + n \cdot 3,5 \text{ (triệu đồng)}.
$$

Kiểu tính lãi như trên gọi là *lãi đơn*.

**Lãi kép hay lãi gộp:** Được hiểu đơn giản là tái đầu tư lãi, tức là sau khi sinh lời, lãi đó được dồn vào tiền vốn để tiếp tục cho một chu kì đầu tư tiếp theo và tất nhiên, vốn gửi càng nhiều thì lãi lại càng cao hơn ở những giai đoạn sau. Sau một đơn vị thời gian (kì hạn), tiền lãi được gộp vào vốn và tính lãi. Câu “lãi mẹ đẻ lãi con” chính là từ kiểu tính lãi này.

Ví dụ: Khi ta gửi 50 triệu đồng vào một ngân hàng với lãi suất $$7\%$$ /năm thì sau một năm số gửi và tiền lãi là $$50 + 3,5 = 53,5$$ (triệu đồng).

Toàn bộ số tiền này được gọi là gốc để tính lãi năm sau.

Tổng số tiền có được cuối năm thứ hai là

$$
53,5 + 53,5 \cdot 7\% = 57,245 \text{ (triệu đồng)}.
$$

Kiểu tính lãi như trên gọi là *lãi kép*.

Dưới đây là một số dạng toán kiểu tính lãi kép mà trên thực tế chúng ta thường lựa chọn.

## 1. Gửi tiền một lần

*Ban đầu gửi vào ngân hàng số tiền là $$a$$ (đồng). Biết lãi suất là $$m(\%)$$ /năm và không rút lãi vào cuối mỗi năm. Tính cả vốn lẫn lãi ($$T_n$$) sau $$n$$ năm.*

**Bài toán 1.** Một người gửi vào ngân hàng số tiền là $$10\,000\,000$$ đồng với lãi suất là $$7\%$$ /năm. Hỏi sau 5 năm người ấy nhận được bao nhiêu tiền cả gốc lẫn lãi?

**Lời giải.** Giả sử ban đầu người đó gửi $$a$$ đồng vào ngân hàng với lãi suất là $$m(\%)$$ mỗi năm.

Gọi $$T_n$$ là số tiền người đó nhận được sau $$n$$ năm.

Sau 1 năm, số tiền có là

$$
T_1 = a + ma = a(1 + m).
$$

Sau 2 năm, số tiền có là

$$
T_2 = a(1 + m) + a(1 + m)m = a(1 + m)^2.
$$

$$\dots$$

Tương tự, sau $$n$$ năm, số tiền sẽ là

$$
T_n = a(1 + m)^{n-1} + a(1 + m)^{n-1} \cdot m = a(1 + m)^n.
$$

Áp dụng vào bài toán với $$a = 10\,000\,000$$ (đồng), $$m = 7\%$$, $$n = 5$$ thì số tiền người đó nhận được là

$$
T_5 = 10\,000\,000 \cdot (1 + 7\%)^5 \approx 14\,025\,517 \text{ (đồng)}.
$$

## 2. Gửi tiền hàng tháng

*Hàng tháng gửi vào ngân hàng số tiền như nhau là $$a$$ (đồng). Biết lãi suất là $$m(\%)$$ /tháng và không rút lãi vào cuối mỗi tháng. Hỏi sau $$n$$ tháng, người ấy có bao nhiêu tiền?*

**Bài toán 2.** Một người hàng tháng gửi $$1\,000\,000$$ đồng vào ngân hàng để tiết kiệm cho con 6 tuổi với lãi suất là $$0,45\%$$ /tháng. Hỏi khi con 18 tuổi (sau 12 năm) thì con của người ấy nhận được bao nhiêu tiền cả gốc lẫn lãi?

**Lời giải.** Giả sử người ấy hàng tháng gửi $$a$$ đồng vào ngân hàng từ năm con 6 tuổi với lãi suất là $$m(\%)$$ mỗi tháng.

Cuối tháng thứ nhất số tiền có là

$$
T_1 = a(1 + m).
$$

Vì hàng tháng người ấy tiếp tục gửi tiết kiệm $$a$$ đồng nên số tiền gốc của đầu tháng thứ hai là

$$
a(1 + m) + a = a[(1 + m) + 1] = \frac{a}{(1 + m) - 1}[(1 + m)^2 - 1] = \frac{a}{m}[(1 + m)^2 - 1].
$$

Số tiền cuối tháng thứ hai là

$$
T_2 = \frac{a}{m}[(1 + m)^2 - 1](1 + m).
$$

$$\dots$$

Số tiền cả gốc lẫn lãi vào cuối tháng thứ $$n$$ là

$$
T_n = \frac{a}{m}[(1 + m)^n - 1](1 + m).
$$

Áp dụng vào bài toán với $$a = 1\,000\,000$$ (đồng), $$m = 0,45\%$$, $$n = 12 \times 12 = 144$$ thì số tiền người đó nhận được là

$$
T_{12} = \frac{1\,000\,000}{0,45\%}[(1 + 0,45\%)^{144} - 1](1 + 0,45\%) \approx 202\,894\,858 \text{ (đồng)}.
$$

## 3. Rút sổ tiết kiệm theo định kì

*Số tiền ban đầu gửi vào ngân hàng là $$a$$ (đồng), lãi suất là $$m(\%)$$ /tháng, mỗi tháng rút ra một số tiền như nhau là $$T$$ (đồng). Tính số tiền còn lại sau $$n$$ tháng.*

**Bài toán 3.** Bố của bạn Minh gửi tiết kiệm cho bạn Minh $$20\,000\,000$$ đồng vào ngân hàng với lãi suất $$0,45\%$$ /tháng. Nếu hàng tháng bạn Minh rút từ ngân hàng ra $$900\,000$$ (đồng) vào ngày ngân hàng tính lãi để sinh hoạt và học tập. Hỏi sau 1 năm bạn Minh còn bao nhiêu tiền ở ngân hàng?

**Lời giải.** Gọi số tiền gửi ban đầu là $$a$$ (đồng), số tiền rút ra hàng tháng là $$T$$ (đồng), lãi suất là $$m(\%)$$ /tháng, thời gian gửi là $$n$$.

Sau 1 tháng số tiền có $$a + am = a(1 + m) = ak$$ (với $$k = 1 + m$$).

Số tiền còn lại sau khi rút là $$ak - T$$.

Sau 2 tháng số tiền có là $$ak - T + (ak - T)m = (ak - T)(1 + m) = (ak - T)k = ak^2 - Tk$$.

Số tiền còn lại sau khi rút là

$$
ak^2 - Tk - T = ak^2 - T(k + 1) = ak^2 - T\frac{k^2 - 1}{k - 1}.
$$

Sau 3 tháng số tiền có

$$
\left(ak^2 - T\frac{k^2 - 1}{k - 1}\right)k = ak^3 - T\frac{k^3 - k}{k - 1}.
$$

Số tiền còn lại sau khi rút là

$$
ak^3 - T\frac{k^3 - k}{k - 1} - T = ak^3 - T\frac{k^3 - 1}{k - 1}.
$$

$$\dots$$

Sau $$n$$ tháng số tiền còn lại sau khi rút là

$$
ak^n - T\frac{k^n - 1}{k - 1}.
$$

Vậy sau 1 năm (12 tháng), bạn Minh còn số tiền ở ngân hàng là

$$
20\,000\,000 \cdot (1 + 0,45\%)^{12} - 900\,000 \cdot \frac{(1 + 0,45\%)^{12} - 1}{(1 + 0,45\%) - 1} \approx 10\,035\,784 \text{ (đồng)}.
$$

## Bài tập tự luyện

**Bài 1.** Một người gửi tiết kiệm $$10\,000\,000$$ đồng vào ngân hàng trong khoảng thời gian 10 năm với lãi suất $$5\%$$ /năm. Hỏi rằng người đó nhận được số tiền nhiều hơn hay ít hơn bao nhiêu nếu ngân hàng trả lãi suất $$4,2\%$$ /tháng?

**Bài 2.** Một người muốn rằng sau 2 năm phải có 20 triệu đồng để mua xe. Hỏi người đó phải gửi vào ngân hàng một khoản tiền như nhau hàng tháng là bao nhiêu, biết rằng lãi suất tiết kiệm là $$0,45\%$$ /tháng?

**Bài 3.** Một người gửi vào ngân hàng 50 triệu đồng trong vòng 2 năm với lãi suất là $$0,5\%$$ /tháng. Hỏi cuối mỗi tháng, vào ngày ngân hàng tính lãi, người đó rút ra một số tiền như nhau là bao nhiêu để sau 2 năm vừa hết số tiền đã gửi ở trên?

**Bài 4.** Từ khi Nam vào lớp 6 (lúc Nam 11 tuổi), mỗi tháng gia đình gửi $$2\,000\,000$$ đồng vào ngân hàng với lãi suất $$0,45\%$$ /tháng. Khi Nam bắt đầu vào học Đại học (khi đó Nam đủ 18 tuổi), thì gia đình không gửi tiền vào ngân hàng nữa và Nam mỗi tháng rút ra $$4\,000\,000$$ đồng để chi tiêu. Hỏi Nam có đủ chi tiêu trong 4 năm học Đại học không?
