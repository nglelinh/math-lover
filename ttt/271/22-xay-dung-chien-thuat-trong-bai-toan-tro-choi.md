---
layout: ttt_article
title: "Xây dựng chiến thuật trong bài toán trò chơi"
issue: "271"
section: "Giải toán thế nào?"
author: "Cao Văn Dũng, Nguyễn Đức Hải"
pages: "22–24"
order: 220
month: 10
year: 2025
lang: vi
permalink: /ttt/271/22-xay-dung-chien-thuat-trong-bai-toan-tro-choi/
---

*CAO VĂN DŨNG (Trường THPT chuyên Hà Nội–Amsterdam)*  
*NGUYỄN ĐỨC HẢI (Trường Liên cấp TH&THCS Ngôi sao, Hà Nội)*

### Dạng 1. Chiến thuật “copy”

Quan sát xem đối phương chơi thế nào, ta sẽ chơi lại một lượt chơi tương tự với đối phương.

Chú ý các trạng thái **cân bằng** của trò chơi, ví dụ số sỏi hai đống là như nhau, hoặc cùng là số chẵn...

**Bài toán 1.** Trên bàn có hai đống sỏi, mỗi đống có $$25$$ viên sỏi, A và B lần lượt bốc sỏi theo quy tắc sau: Mỗi lần được phép chọn một đống sỏi và bốc một vài viên sỏi tùy ý từ đống đó. Ai bốc được viên sỏi cuối cùng trên bàn là thắng. A bốc trước. Hỏi ai là người có chiến thuật thắng và chiến thuật đó là gì?

**Phân tích.** Đầu tiên ta thấy hai đống sỏi đang có số sỏi bằng nhau. Nếu A chọn một đống nào đó rồi bốc thì làm phá vỡ cân bằng này. Vậy thì để lập lại trạng thái cân bằng thì B sẽ bắt chước A, bốc cùng số lượng sỏi như thế ở đống còn lại. Lưu ý rằng, nếu hai đống sỏi có số sỏi bằng nhau thì A không thể nào bốc hết được sỏi.

**Lời giải.** B có chiến thuật thắng như sau: Khi A bốc $$k$$ viên ở đống nào thì B sẽ bốc $$k$$ viên ở đống còn lại. Khi đó, rõ ràng nếu A bốc được thì B cũng phải bốc được. Hơn nữa, do hai đống còn số sỏi là như nhau nên A không thể bốc hết sỏi trong lượt của mình được. Vậy thì sẽ đến lúc A bốc hết một trong hai đống, khi đó B chỉ cần bốc hết đống sỏi còn lại là thắng.

**Bài toán 2.** Trên bàn có hai đống sỏi, lần lượt có $$25$$ và $$26$$ viên sỏi, A và B lần lượt bốc sỏi theo quy tắc sau: Mỗi lần được phép chọn một đống sỏi, nếu đống đó có $$n$$ viên thì được bốc $$k$$ viên sao cho $$n$$ chia hết cho $$k$$. Ai bốc được viên sỏi cuối cùng trên bàn là thắng. A bốc trước. Hỏi ai là người có chiến thuật thắng và chiến thuật đó là gì?

**Lời giải.** Vì số sỏi hai đống đang chênh lệch nhau nên A có chiến thuật thắng:

Lượt đầu, A bốc $$1$$ viên ở đống có $$26$$ viên (được phép vì $$26$$ chia hết cho $$1$$).

Lúc này hai đống có số sỏi bằng nhau (trạng thái cân bằng).

Từ đó trở đi, nếu B bốc $$k$$ viên ở đống nào thì A cũng bốc $$k$$ viên ở đống còn lại. Khi đó A sẽ bốc được viên sỏi cuối cùng và giành chiến thắng.

**Bài toán 3.** Trên bàn có hai túi kẹo: túi thứ nhất có $$18$$ viên kẹo, túi thứ hai có $$21$$ viên kẹo. An và Bình cùng chơi một trò chơi như sau: mỗi lượt chơi, một bạn sẽ lấy đi $$1$$ viên kẹo từ một túi bất kì hoặc là mỗi túi lấy đi $$1$$ viên kẹo. Hai bạn luân phiên thực hiện lượt chơi của mình. Người đầu tiên không thể thực hiện được lượt chơi của mình là người thua cuộc, người còn lại là người thắng cuộc. Nếu An là người lấy kẹo trước, hãy chỉ ra chiến thuật chơi của An để An là người thắng cuộc.

*(Trích đề thi vào lớp 10 chuyên Tin, TP. Hà Nội, năm 2023)*

**Lời giải.** An có chiến thuật giành chiến thắng.

Lượt đầu An bốc $$1$$ viên từ túi $$21$$ viên. Khi đó hai túi còn $$18$$ và $$20$$ viên kẹo, đều là số chẵn.

Từ đó, chiến thuật của An là nếu Bình bốc như thế nào thì An bốc theo y hệt như vậy.

Ta chỉ ra chiến thuật này hợp lí.

Thật vậy, nếu Bình bốc $$1$$ viên kẹo ở một túi nào đó, thì túi đó sẽ có lẻ viên kẹo, tức là không thể hết kẹo được. Khi đó An có quyền bốc tiếp ở chính túi đó $$1$$ viên kẹo và hai túi lại cùng có chẵn viên kẹo. Nếu Bình bốc mỗi túi một viên, thì mỗi túi cũng có lẻ viên kẹo và An cũng có thể bốc giống Bình.

Cứ như thế, An sẽ bốc được viên kẹo cuối cùng.

**Bài toán 4.** Trên một đường tròn cho $$2018$$ điểm phân biệt. Hai bạn An và Bình cùng chơi một trò chơi như sau: Mỗi lượt chơi, một bạn được phép chọn ra hai điểm trong số $$2018$$ điểm đã cho để nối với nhau tạo thành một đoạn thẳng, sao cho nó không có điểm chung với các đoạn thẳng đã vẽ trước đó. Nếu ai không thực hiện được lượt chơi là thua. An chơi trước. Hãy chỉ ra chiến thuật của An để An là người thắng cuộc.

*(Trích đề thi vào lớp 10 chuyên Tin, TP. Hà Nội, năm 2018)*

**Lời giải.** Lượt đầu An nối một đoạn thẳng “chính giữa” (chẳng hạn từ điểm thứ nhất đến điểm thứ $$1010$$) để chia đôi đường tròn làm hai phần, mỗi phần có số điểm như nhau.

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/22-xay-dung-chien-thuat-trong-bai-toan-tro-choi-fig1.svg" alt="Lượt đầu An nối đoạn thẳng chính giữa A1A1010">
  <figcaption>An nối đoạn thẳng \(A_1 A_{1010}\) chia đôi đường tròn thành hai phần có số điểm bằng nhau.</figcaption>
</figure>

Từ đó trở đi, Bình chỉ được nối được đoạn thẳng ở một phần của đường tròn (vì không được cắt qua đoạn chính giữa đã nối).

Khi đó An chỉ cần nối $$1$$ đoạn tương tự (“đối xứng” với đoạn mà Bình vừa nối) ở phần còn lại của đường tròn là được.

<figure class="ttt-figure">
  <img src="/public/ttt/271/figures/22-xay-dung-chien-thuat-trong-bai-toan-tro-choi-fig2.svg" alt="An nối đoạn đối xứng với đoạn Bình vừa nối">
  <figcaption>Chiến thuật nối đoạn đối xứng qua đường kính \(A_1 A_{1010}\).</figcaption>
</figure>

Chiến thuật này sẽ hiệu quả, vì nếu Bình nối được thì An cũng phải nối được, do đó trò chơi sẽ tiếp diễn tới khi Bình không thể nối thêm đoạn nào nữa và thua, hoặc đơn giản hơn là sẽ... bỏ cuộc vì thất vọng.

### Dạng 2. Chiến thuật “pressing”

Ép đối thủ luôn phải ở các vị trí thua, hoặc phải chơi những lượt chơi bất lợi, khiến họ không thể nào giành chiến thắng.

**Bài toán 5.** Trên bàn có $$25$$ viên sỏi, A và B lần lượt bốc sỏi theo quy tắc sau: Mỗi lần được phép bốc một viên sỏi hoặc một nửa số sỏi (nếu số sỏi còn lại là chẵn). Ai bốc được viên sỏi cuối cùng trên bàn là thắng. A bốc trước. Hỏi ai là người có chiến thuật thắng và chiến thuật đó là gì?

**Lời giải.** Vì $$25$$ là số lẻ nên A bắt buộc phải bốc $$1$$ viên.

Lúc này B có chiến thuật thắng như sau: B cứ bốc $$1$$ viên, thế thì A lại tiếp tục gặp một đống sỏi có lẻ viên và lại phải bốc $$1$$ viên và B có chẵn viên sỏi.

Đến khi còn $$4$$ viên thì B sẽ không bốc $$1$$ viên nữa mà bốc $$2$$ viên ($$2$$ là một nửa của $$4$$), thế thì còn $$2$$ viên và B thắng sau hai lượt đi nữa.

**Bài toán 6.** Trên bàn có $$25$$ viên sỏi, A và B lần lượt bốc sỏi theo quy tắc sau: Mỗi lần được phép bốc từ $$2$$ đến $$5$$ viên sỏi. Ai bốc được viên sỏi cuối cùng trên bàn là thắng. A bốc trước. Hỏi ai là người có chiến thuật thắng và chiến thuật đó là gì?

**Lời giải.** Ta thấy $$2 + 5 = 7$$ nên A có thể giữ cho số sỏi luôn chia hết cho $$7$$ bằng cách:

A bốc $$4$$ viên ở lượt đầu, còn $$21$$ viên.

Từ đó, nếu B bốc $$x$$ viên thì A bốc $$7 - x$$ viên nên số sỏi còn lại luôn chia hết cho $$7$$.

Cứ như vậy, sau ba lượt chơi nữa, An sẽ bốc hết sỏi và giành chiến thắng.

**Bài toán 7.** Trên bàn có $$26$$ viên sỏi, A và B lần lượt bốc sỏi theo quy tắc sau: Mỗi lần được phép bốc $$p^k$$ viên sỏi, trong đó $$p$$ là một số nguyên tố và $$k$$ là một số tự nhiên. Ai bốc được viên sỏi cuối cùng trên bàn là thắng. A bốc trước. Hỏi ai là người có chiến thuật thắng và chiến thuật đó là gì?

**Lời giải.** Chiến thuật của A là đưa số sỏi về số chia hết cho $$6$$:

Lượt đầu bốc $$2$$ viên, còn $$24$$ viên.

Ở các lượt tiếp theo, vì $$p^k$$ không chia hết cho $$6$$ với mọi số nguyên tố $$p$$, nên sau khi B bốc xong thì số sỏi không chia hết cho $$6$$. Lúc này tùy xem số sỏi chia $$6$$ dư bao nhiêu, A sẽ quyết định bốc $$1, 2, 3, 4, 5$$ viên tương ứng, vì những số này đều có thể viết dưới dạng $$p^k$$.

Thế thì số sỏi còn lại vẫn chia hết cho $$6$$ và trò chơi cứ diễn biến cho đến khi A bốc được hết sỏi.

### Bài tập tự luyện

**Bài 1.** Trên bàn có hai đống sỏi, lần lượt có $$25$$ và $$30$$ viên sỏi, A và B lần lượt bốc sỏi theo quy tắc sau: Mỗi lần được phép chọn một đống sỏi, nếu đống đó có $$n$$ viên thì được bốc $$k$$ viên sao cho $$n$$ chia hết cho $$k$$. Ai bốc được viên sỏi cuối cùng trên bàn là thắng. A bốc trước. Hỏi ai là người có chiến thuật thắng và chiến thuật đó là gì?

**Hướng dẫn.** Lượt đầu A bốc $$5$$ viên ở đống $$30$$ viên (vì $$30$$ chia hết cho $$5$$). Lúc đó $$2$$ đống bằng nhau và nếu B bốc thế nào thì A bốc như thế ở đống còn lại.

**Bài 2.** Trên bàn có $$25$$ viên sỏi, A và B lần lượt bốc sỏi theo quy tắc sau: Mỗi lần được phép bốc từ $$2$$ đến $$7$$ viên sỏi. Ai bốc được viên sỏi cuối cùng trên bàn là thắng. A bốc trước. Hỏi ai là người có chiến thuật thắng và chiến thuật đó là gì?

**Hướng dẫn.** Lượt đầu A bốc $$7$$ viên để còn $$18$$ viên, chia hết cho $$9$$. Sau đó nếu B bốc $$x$$ viên thì A bốc $$9 - x$$ viên là xong.

**Bài 3.** Trên bàn có $$26$$ viên sỏi, A và B lần lượt bốc sỏi theo quy tắc sau: Mỗi lần được phép bốc $$1$$ viên sỏi hoặc $$\frac{1}{4}$$ số sỏi (nếu số sỏi còn lại chia hết cho $$4$$). Ai bốc được viên sỏi cuối cùng trên bàn là thắng. A bốc trước. Hỏi ai là người có chiến thuật thắng và chiến thuật đó là gì?

**Hướng dẫn.** $$26$$ là số không chia hết cho $$4$$ nên A phải bốc $$1$$ viên, còn $$25$$ viên. Lúc này vì số lẻ nên B cứ phải bốc $$1$$, đến khi còn $$8$$ viên thì A bốc $$2$$, còn $$6$$. Lúc này B cũng chỉ bốc $$1$$, xong A cứ bốc $$1$$ viên là về đích.
