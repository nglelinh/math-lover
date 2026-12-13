---
layout: ttt_article
title: "Trò chơi Dobble — một đề thi học sinh giỏi toán ở Pháp năm 2015"
issue: "147-148"
order: 380
pages: "38–39"
section: "Toán quanh ta"
author: "GS. Nguyễn Tiến Dũng (Bài viết với sự hợp tác của Sputnik Education)"
---

Vào ngày 18.03.2015 ở Pháp đã diễn ra cuộc thi HSG toán *“Olympiades Académiques de Mathématiques”*. Chữ “académique” ở đây hiểu là “Sở giáo dục” – mỗi Sở giáo dục của một vùng (như kiểu một tỉnh) của Pháp gọi là một *academia*. Đây là kì thi HSG toàn quốc cấp vùng: Mỗi đề thi gồm $$4$$ bài, trong đó $$2$$ bài chung cho toàn quốc và $$2$$ bài riêng của vùng.

Ở đây tôi muốn giới thiệu một bài của cuộc thi này, vừa thú vị nhưng lại vừa rất sơ cấp, học sinh tiểu học cũng có thể hiểu và có thể làm được nếu suy luận tốt. Đó là bài số $$3$$ trong đề thi ở Toulouse. Bài này là về một trò chơi với các quân bài, gọi là **Dobble**, xuất hiện từ năm 2009 và có bán ở các cửa hàng đồ chơi ở Pháp.

Một bộ quân bài Dobble gồm các quân bài, mà trên mỗi quân bài có vẽ $$N$$ hình khác nhau. Trong bộ bài Dobble chuẩn thì $$N = 8$$ và có $$55$$ quân bài, nhưng cũng có bộ bài với $$N = 6$$ và về nguyên tắc thì $$N$$ bằng bao nhiêu cũng được. Các hình vẽ trên các quân bài thỏa mãn các điều kiện sau đây: **Cứ $$2$$ quân bài bất kì trong bộ bài thì có đúng $$1$$ hình trùng nhau và không có hình nào xuất hiện trên toàn bộ các quân bài.**

Có nhiều kiểu chơi Dobble (luật chơi) khác nhau, nhưng đều có chung một nguyên tắc như nhau: Tại mỗi vòng chơi, người chơi nào mà tìm được đầu tiên cái hình trùng nhau giữa hai quân bài nào đó thì là người thắng vòng đó. Ví dụ, một trong các kiểu chơi là kiểu “cái giếng” (*puits*). Theo kiểu này, rút $$1$$ quân bài đặt ngửa giữa bàn, còn $$54$$ quân còn lại chia đều cho những người chơi (chia có dư thì bỏ đi phần dư). Ở mỗi vòng, mỗi người phải rút ra $$1$$ quân bài trong số các quân bài mình giữ, rồi xem xem nó có hình gì trùng với quân bài nằm giữa bàn. Ai mà tìm ra trước thì phải hô hình đó lên và được đặt quân bài của mình vào giữa bàn lên trên quân bài cũ nằm ở giữa. Đến vòng sau người này phải rút một quân bài mới từ tệp bài của mình, còn những người còn lại có thể giữ quân bài cũ. Ai cho được hết số quân bài của mình vào chỗ giữa trước là thắng.

**Đề bài.** Để đơn giản, ta sẽ gọi các hình của bộ bài là $$A, B, C\dots$$ Bài toán có $$3$$ phần $$1, 2, 3$$ xếp theo thứ tự từ dễ đến khó.

**1) Trường hợp $$N = 2$$.**  
a) Hãy tạo một bộ bài với $$3$$ quân bài khi $$N = 2$$.  
b) Tại sao không thể thêm một quân bài vào bộ bài cho thành bộ $$4$$ quân bài?

**2) Trường hợp $$N = 3$$.**  
a) Giả sử $$A$$ là một trong các hình của bộ bài. CMR có ít nhất $$1$$ quân bài không có hình $$A$$ và nhiều nhất $$3$$ quân bài có hình $$A$$.  
b) Hãy làm $$1$$ bộ bài mà mỗi hình của bộ bài xuất hiện trên đúng $$2$$ quân bài.  
c) Giả sử hình $$A$$ xuất hiện trên $$3$$ quân bài. CMR có ít nhất $$7$$ hình khác nhau trong bộ bài. Hãy xây dựng $$1$$ bộ bài với $$7$$ quân bài mà có $$A$$ xuất hiện trên $$3$$ quân. Có thể thêm $$1$$ quân vào bộ bài được không?

**3) Trường hợp $$N = 8$$.**  
a) Hình $$A$$ có thể xuất hiện trên nhiều nhất là bao nhiêu quân bài?  
b) CMR bộ bài có không quá $$57$$ quân bài.  
c) Nếu bộ bài có đúng $$57$$ quân, thì phải có ít nhất là bao nhiêu hình khác nhau trong đó?

**Ghi chú.** Có thể làm bộ bài Dobble có $$57$$ quân với $$N = 8$$. Nhưng bộ bài bán ở cửa hàng chỉ có $$55$$ quân thay vì $$57$$ quân, có lẽ tại vì con số $$55$$ hấp dẫn khách hàng hơn là $$57$$.

## Lời giải

**1) $$N = 2$$.** Gọi quân bài với $$2$$ hình $$A, B$$ là $$[A, B]$$.

a) Một bộ bài với $$3$$ quân là $$[A, B]$$, $$[A, C]$$ và $$[B, C]$$.

b) Xét $$2$$ quân bài có một hình trùng nhau là $$[A, B]$$, $$[A, C]$$, với $$B$$ khác $$C$$. Vì không có hình nào có trên tất cả các quân bài, nên có (ít nhất) một quân bài không có hình $$A$$. Ta coi đó là quân bài thứ ba. Quân bài này phải có hình $$B$$ (vì phải có chung một hình với quân bài thứ nhất) và có hình $$C$$ (vì phải có trùng một hình với quân bài thứ hai). Như vậy quân bài thứ ba là $$[B, C]$$. Bây giờ giả sử có thêm một quân bài thứ tư nào đó. Nếu quân bài thứ tư không có hình nào mới ngoài ba hình $$A, B, C$$ thì nó phải là $$[A, B]$$, $$[A, C]$$ hoặc $$[B, C]$$: vô lí theo giả thiết. Giả sử quân bài thứ tư có một hình mới, gọi nó là $$D$$. Hình còn lại của quân bài thứ $$4$$ phải là $$A$$ hoặc $$B$$ (vì phải có chung một hình với quân bài $$[A, B]$$). Nếu hình đó là chẳng hạn là $$A$$ thì quân bài $$[D, A]$$ không có hình nào chung với quân bài $$[B, C]$$: vô lí.

Như vậy không thể có quân bài thứ tư.

**2) $$N = 3$$.**

a) Phải có ít nhất $$1$$ quân bài không có hình $$A$$, vì nếu không tất cả các quân bài sẽ đều có hình $$A$$, trái với giả thiết.

Giả sử có nhiều hơn $$3$$ quân bài có hình $$A$$ là $$[A, B, C]$$, $$[A, D, E]$$, $$[A, F, G]$$, $$[A, H, I]$$ trong đó $$B, C, D, E, F, G, H, I$$ là các hình khác nhau. Phải có thêm ít nhất một quân bài mà không chứa hình $$A$$ (vì nếu không tất cả các quân bài đều có chung hình $$A$$). Quân bài đó phải chứa một trong hai hình $$B, C$$ (để có hình chung với quân bài thứ nhất). Tương tự, quân bài đó phải chứa một trong hai hình trong các cặp $$[D, E]$$, $$[F, G]$$, $$[H, I]$$. Suy ra quân bài này chứa $$4$$ hình: vô lí.

b) Một ví dụ bộ bài là: $$[A, B, C]$$, $$[A, D, E]$$, $$[B, D, F]$$, $$[C, E, F]$$, với $$6$$ hình khác nhau (Tổng số hình trên tất cả các quân bài là $$4$$ nhân $$3$$ bằng $$12$$, và vì mỗi hình hiện đúng $$2$$ lần nên có $$12/2 = 6$$ hình khác nhau). Có thể suy luận vì sao một bộ bài với $$N = 3$$ mà mỗi hình hiện trên đúng $$2$$ quân bài phải có đúng $$4$$ quân bài. Thật vậy, gọi quân bài đầu là $$[A, B, C]$$, thì trong các quân còn lại còn tổng cộng đúng $$1$$ hình $$A$$, đúng $$1$$ hình $$B$$, đúng $$1$$ hình $$C$$, và mỗi quân còn lại chứa đúng $$1$$ trong $$3$$ hình này. Vì có đúng $$3$$ hình nên cũng có đúng $$3$$ quân còn lại.

c) Giả sử hình $$A$$ hiện trên đúng $$3$$ quân bài là $$[A, B, C]$$, $$[A, D, E]$$, $$[A, F, G]$$. Như vậy có ít nhất $$7$$ hình khác nhau trên các quân bài là $$A, B, C, D, E, F, G$$. Một ví dụ bộ bài với $$7$$ quân là $$[A, B, C]$$, $$[A, D, E]$$, $$[A, F, G]$$, $$[B, D, F]$$, $$[B, E, G]$$, $$[C, D, G]$$, $$[C, E, F]$$ (quân bài thứ $$4$$ có dạng $$[B, D, F]$$ vì nó phải có một hình từ quân thứ nhất, một hình từ quân thứ hai, một hình từ quân thứ $$3$$, và các hình đó đều khác $$A$$. Quân thứ $$5$$ tương tự như vậy, và giữa hai quân phải có đúng một hình chung, ta có thể giả sử hình đó là $$B$$. Tương tự với các quân thứ $$6$$ và thứ $$7$$).

Chú ý là trong bộ bài trên, mỗi hình xuất hiện đúng $$3$$ lần. Tổng số hình trên các quân bài là $$3$$ nhân $$7$$ bằng $$21$$, ứng với $$7$$ hình xuất hiện $$3$$ lần, và $$7$$ quân bài có $$3$$ hình.

Không thể có đến $$8$$ quân bài hoặc nhiều hơn, vì nếu có thêm quân bài thứ $$8$$ thì nó cũng phải chứa các hình trên thôi (một trong hai hình $$[B, C]$$, một trong hai hình $$[D, E]$$, một trong hai hình $$[F, G]$$ để còn có hình chung với $$3$$ quân bài đầu). Khi đó chỉ có $$7$$ hình khác nhau, mà tổng số hình ít nhất là $$8$$ lần $$3$$ lớn hơn $$7$$ lần $$3$$, suy ra có hình xuất hiện ít nhất $$4$$ lần, mâu thuẫn với câu a.

**3) $$N = 8$$** *(là trường hợp thông dụng, được bán ở cửa hàng)*

a) Giả sử hình $$A$$ là hình xuất hiện nhiều lần nhất trong số các hình trong bộ bài và gọi số lần đó là $$k$$. Khi đó $$k$$ quân bài chứa hình $$A$$ có thể được kí hiệu như sau:

$$[A, B_1, C_1, D_1, E_1, F_1, G_1, H_1], \; [A, B_2, C_2, D_2, E_2, F_2, G_2, H_2], \; \dots, \; [A, B_k, C_k, D_k, E_k, F_k, G_k, H_k],$$

trong đó tất cả các hình $$B_1, C_1, D_1, E_1, F_1, G_1, H_1, B_2, C_2, D_2, E_2, F_2, G_2, H_2, \dots, B_k, C_k, D_k, E_k, F_k, G_k, H_k$$ khác nhau.

Lấy quân bài thứ $$k + 1$$ không chứa hình $$A$$. Quân bài này phải chứa một trong các hình $$B_1, C_1, D_1, E_1, F_1, G_1, H_1$$. Lập luận tương tự suy ra quân bài này chứa ít nhất $$k$$ hình, mỗi hình lấy từ một hình trong $$k$$ nhóm ban đầu. Vậy $$k \le 8$$.

b) Giả sử mỗi hình xuất hiện không quá $$k$$ lần trong tập bài. Lấy một quân bài đầu tiên $$[A, B, C, D, E, F, G, H]$$. Chia các quân bài còn lại thành $$8$$ nhóm $$a, b, c, d, e, f, g, h$$: Nhóm $$a$$ là nhóm có chung hình $$A$$ với quân bài thứ nhất, nhóm $$b$$ là nhóm có chung hình $$B$$ với quân bài thứ nhất... Quân bài nào cũng nằm trong đúng một trong các nhóm này (vì có chung đúng $$1$$ hình với quân bài thứ nhất). Các quân bài ở nhóm $$a$$ đều có hình $$A$$, trừ quân thứ nhất và tổng cộng chỉ có không quá $$k$$ hình $$A$$ nên nhóm $$a$$ không thể có quá $$k - 1$$ quân bài. Các nhóm kia cũng vậy. Do đó tổng số quân bài ở các nhóm không quá $$8(k - 1)$$. Thêm vào quân bài thứ nhất, ta có tổng số quân bài của bộ bài không quá $$8(k - 1) + 1 \le 8 \cdot 7 + 1 = 57$$ (vì $$k \le 8$$).
