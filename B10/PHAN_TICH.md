# Bài 10 - Bảng xếp hạng Liên Quân: phân tích và thiết kế

## 1. Input / Output

| Chức năng | Nhập vào | In ra khi hợp lệ | Các trường hợp báo lỗi |
|---|---|---|---|
| 1. Xem top k | k | Từng dòng "hạng. tên - điểm điểm". k lớn hơn số người thì in tất cả | k là 0, âm, chữ, số thực: "Lỗi: Số người phải là số nguyên dương" |
| 2. Cập nhật điểm | Tên (không phân biệt hoa thường) và điểm trận như +25, -40 | "Zed99 có 2005 điểm, hạng 4/6." Điểm không xuống dưới 0 | Tên không có: "Lỗi: Không có người chơi ...". Điểm trận không phải số nguyên từ -100 đến 100: "Lỗi: Điểm trận phải là số nguyên từ -100 đến 100". Lỗi thì bảng không đổi |
| 3. Tra cứu hạng | Tên | "Hạng của KiraVN: 2/6 (2350 điểm)." | Tên không có thì in "Không có người chơi ..." |
| 4. Đo so sánh | Không | Bảng n, thời gian bản cũ, bản mới | Không có |
| 5. Thoát | Không | "Đã khóa bảng xếp hạng. GG!" | Lựa chọn khác 1 đến 5 thì báo không hợp lệ rồi hỏi lại |

Luật xếp hạng: điểm cao đứng trước, bằng điểm thì ai đăng ký trước đứng trước. Trong dữ liệu mẫu ShadowFox và KiraVN cùng 2350 nên ShadowFox hạng 1, KiraVN hạng 2. Danh sách đăng ký không bao giờ bị đổi thứ tự

## 2. Phân tích bản cũ

top_slow copy danh sách ra pool, rồi lặp k lần: mỗi lần quét pool tìm người điểm cao nhất (chỉ thay khi lớn hơn hẳn nên khi bằng điểm thì lấy người đứng đầu pool), rồi pop người đó ra. Pop ở giữa list phải dịch các phần tử phía sau nên cũng tốn cỡ n bước. Vậy mỗi lần lặp tốn cỡ n, lặp k lần là O(n x k). Với k = n thì O(n^2).

rank_slow gọi top_slow với k = n, tức là dựng lại cả bảng xếp hạng n người, sau đó mới đi dò xem tên cần tìm ở vị trí nào. Chỉ để biết hạng của một người mà phải xếp hạng tất cả mọi người, nên mới tốn O(n^2). Với n = 2.000 thì riêng bước dựng bảng đã là 2.000 x 1.999 / 2 = khoảng 2 triệu phép so sánh.

## 3. Thiết kế bản mới

top_fast dùng sorted với khóa là điểm âm rồi cắt k phần tử đầu. Sorted trả về list mới nên danh sách đăng ký không đổi. Quan trọng nhất là sorted ổn định: các phần tử cùng khóa giữ nguyên thứ tự ban đầu, mà thứ tự ban đầu chính là thứ tự đăng ký, nên luật "bằng điểm thì ai đăng ký trước xếp trước" được đảm bảo mà không phải viết thêm gì.

rank_fast không sort. Hạng của một người = 1 + số người điểm cao hơn + số người bằng điểm mà đứng trước người đó trong danh sách đăng ký. Hàm tìm người đó một lần, rồi duyệt thêm một lần để đếm. Vẫn O(n) và không phải dựng bảng nào. Điều kiện "bằng điểm và đứng trước" chính là luật bằng điểm của đề nên kết quả khớp với bản cũ.

## 4. Big-O và số đo

| Hàm | Thời gian | Bộ nhớ thêm |
|---|---|---|
| top_slow | O(n x k), k = n thì O(n^2) | O(n) |
| rank_slow | O(n^2) | O(n) |
| top_fast | O(n log n) | O(n) |
| rank_fast | O(n) | O(1) |

Máy đo: Python 3.13, container Linux 2 vCPU. Mỗi ô lấy nhỏ nhất trong 3 lần chạy benchmark, tra hạng của người cuối danh sách.

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 5,25 | 0,053 |
| 1.000 | 20,7 (x3,9) | 0,147 (x2,8) |
| 2.000 | 108,0 (x5,2) | 0,309 (x2,1) |

## Nghiên cứu mở rộng

Chạy nghien_cuu.py: sorted trên 200.000 số nguyên, lấy lần nhỏ nhất trong 5 lần.

| Dữ liệu | Thời gian (ms) |
|---|---|
| Ngẫu nhiên | 40,5 |
| Đã xếp sẵn | 2,6 |
| Xếp ngược | 2,8 |
| Đã xếp nhưng đảo 1% | 6,7 |

Về tính ổn định: thuật toán sắp xếp ổn định thì những phần tử có khóa bằng nhau vẫn giữ thứ tự ban đầu. Tài liệu Python đảm bảo sort và sorted là ổn định. Mình cần điều này vì luật bằng điểm của đề phụ thuộc vào thứ tự đăng ký. Ví dụ trong nghien_cuu.py: An và Bình cùng 50 điểm, An đăng ký trước, Cường 90 điểm. Sorted cho ra Cường, An, Bình (An vẫn trước Bình). Còn selection sort kiểu hoán đổi cho ra Cường, Bình, An, vì khi đưa Cường lên đầu nó hoán đổi Cường với An nên An bị đẩy ra sau Bình. Dùng thuật toán như vậy thì bảng xếp hạng sẽ sai

Nguồn đã đọc:
1. Tài liệu Python, Sorting Techniques : https://docs.python.org/3/howto/sorting.html
