---
layout: ttt_article
title: "Toán học với mã số, mã vạch: Mã vạch EAN-13 (Kì 8)"
slug: "12-toan-quanh-ta-ma-vach-ean-13"
section: "Toán quanh ta"
author: "TS. Nguyễn Đăng Quang"
issue: 119
month: 1
year: 2013
magazine_pages: "20"
lang: vi
permalink: /ttt/119/12-toan-quanh-ta-ma-vach-ean-13/
---

Trong các số trước, TTT đã giải mã các mã vạch EAN-2, EAN-5 và EAN-8. Số này ta giải mã cặn kẽ **mã vạch EAN-13** gồm 13 chữ số để chuyển thành hệ nhị phân (vạch sáng/tối).

Xét ví dụ mã `8934980221501`: chữ số đầu tiên (`8`) đặt ngoài cùng, tiếp theo là nhóm 6 chữ số đầu (`934980`) và nhóm 6 chữ số sau (`221501`).

Chữ số đầu tiên quyết định các chữ số trong nhóm 6 chữ số đầu sẽ nhận **mã L** hay **mã G** theo bảng sau, còn nhóm 6 chữ số sau đều nhận **mã R**:

| Chữ số đầu | 6 chữ số đầu | 6 chữ số sau |
| :---: | :---: | :---: |
| 0 | `LLLLLL` | `RRRRRR` |
| 1 | `LLGLGG` | `RRRRRR` |
| 2 | `LLGGLG` | `RRRRRR` |
| 3 | `LLGGGL` | `RRRRRR` |
| 4 | `LGLLGG` | `RRRRRR` |
| 5 | `LGGLLG` | `RRRRRR` |
| 6 | `LGGGLL` | `RRRRRR` |
| 7 | `LGLGLG` | `RRRRRR` |
| 8 | `LGLGGL` | `RRRRRR` |
| 9 | `LGGLGL` | `RRRRRR` |

Bảng mã nhị phân cho từng chữ số theo L, G và R *(lưu ý bảng R đảo giá trị bit `0/1` so với bảng L, còn bảng G đảo "gương" vị trí và đảo bit `0/1` so với bảng L)*:

| Số | Mã L | Mã G | Mã R |
| :---: | :---: | :---: | :---: |
| 0 | `0001101` | `0100111` | `1110010` |
| 1 | `0011001` | `0110011` | `1100110` |
| 2 | `0010011` | `0011011` | `1101100` |
| 3 | `0111101` | `0100001` | `1000010` |
| 4 | `0100011` | `0011101` | `1011100` |
| 5 | `0110001` | `0111001` | `1001110` |
| 6 | `0101111` | `0000101` | `1010000` |
| 7 | `0111011` | `0010001` | `1000100` |
| 8 | `0110111` | `0001001` | `1001000` |
| 9 | `0001011` | `0010111` | `1110100` |

**Ví dụ:** Mã `8711253001202`:
- Số đầu tiên là `8`, thứ tự các mã của 12 chữ số sau là `LGLGGL-RRRRRR`.
- Tra từng chữ số trong bảng trên (chẳng hạn `G1 = 0110011`, `L3 = 0111101`, `R0 = 1110010`) ta thu được toàn bộ dãy bit biểu diễn các vạch sáng/tối của mã EAN-13.
