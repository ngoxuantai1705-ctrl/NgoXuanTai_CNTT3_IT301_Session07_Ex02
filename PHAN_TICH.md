# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu)          | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy                   |
|-----------|------------------------------|--------------------------|-------------------------------------------|
| Menu      | Lựa chọn (chuỗi "1" đến "5") | Chạy chức năng tương ứng | Khác 1-5: Lựa chọn không hợp lệ, vui lòng |
|           |                              |                          | nhập số từ 1 đến 5.                       |
| 1         | Không có                     | Sơ đồ ghế và Còn trống   | Không có                                  |
|           |                              | <a>/<n> ghế              |                                           |
| 2         | Tên ghế (chuỗi)              | Đã đặt ghế C5.           | Lỗi: Ghế không hợp lệ (`5B`, `CC5`, rỗng);|
|           |                              |                          | Lỗi: Ghế ngoài phòng chiếu (`F1`, `A11`,  |
|           |                              |                          | `A0`); Lỗi: Ghế C5 đã có người đặt        |
| 3         | Tên ghế (chuỗi)              | Đã hủy ghế C5.           | Hai lỗi tên ghế như trên; Lỗi: Ghế C5     |
|           |                              |                          | chưa được đặt                             |
| 4         | Số người k (số nguyên 1-10)  | Gợi ý: A5 đến A7         | Không đủ ghế: Không còn đủ ghế liền nhau. |
|           |                              |                          | k sai: Lỗi: Số người phải là số nguyên từ |
|           |                              |                          | 1 đến 10                                  |
| 5         | Không có                     | Chúc quý khách xem phim  | Không có                                  |
|           |                              | vui vẻ!                  |                                           |

## 2. Luồng chương trình
Xem: vẽ sơ đồ và in số ghế còn trống.
Đặt: kiểm tra tên ghế, nếu ghế trống thì đánh dấu "X".
Hủy: kiểm tra tên ghế, nếu ghế đã đặt thì trả về ".".
Tìm ghế: nhập số người k, duyệt từng hàng và gợi ý khối k ghế trống liền nhau đầu tiên.
Thoát: in lời chào và kết thúc.

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is
Với cách sai a = [["."] * 3] * 2, Python chỉ tạo một list hàng gồm ba ô trống, rồi cho cả hai vị trí của a cùng trỏ vào list đó. Nhìn thì có hai hàng, nhưng thực chất chỉ là một hàng được gọi bằng hai tên a[0] và a[1]. Vì vậy a[0] is a[1] cho True, và khi đặt ghế đầu của hàng A thì ghế đầu của hàng B cũng thành "X".

Với cách đúng b = [["."] * 3 for _ in range(2)], mỗi vòng lặp tạo một list mới, nên b[0] và b[1] trỏ vào hai list riêng, dù lúc đầu nội dung giống hệt nhau. Do đó b[0] is b[1] cho False, và đặt ghế ở hàng A không ảnh hưởng hàng B.

Phép is kiểm tra hai tên có cùng trỏ vào một đối tượng hay không, còn == chỉ so sánh nội dung. Ở đây phải dùng is, vì b[0] == b[1] vẫn cho True dù đó là hai list khác nhau.

## 4. Công thức chỉ số và Big-O

| Thao tác      | Big-O theo R, C | Lý do                                                                        |
|---------------|-----------------|------------------------------------------------------------------------------|
| Đặt ghế       | O(1)            | Đổi tên thành chỉ số rồi truy cập trực tiếp `hall[r][c]`, không phụ thuộc R, |
|               |                 | C                                                                            |
| Đếm ghế trống | O(R·C)          | Phải xét mọi ô một lần                                                       |
| Tìm khối ghế  | O(R·C)          | Trường hợp xấu nhất duyệt mỗi ô đúng một lần; bộ nhớ phụ O(1)                |