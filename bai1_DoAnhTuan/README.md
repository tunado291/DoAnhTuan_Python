Tìm hai phần tử có tổng bằng K

Hai số x, y có x + y = K. Sắp xếp dãy tăng dần, đặt con trỏ l ở đầu và r ở cuối:
- s[l] + s[r] == K: tìm được cặp giá trị
- s[l] + s[r] < K: tăng l
- s[l] + s[r] > K: giảm r 

Mỗi bước loại chắc chắn một phần tử nên vòng lặp chạy tối đa N bước

Sắp xếp làm thay đổi vị trí, nên chương trình làm hai bước:
1. Sắp xếp chỉ các giá trị, dùng hai con trỏ tìm cặp giá trị (x, y)
2. Quét mảng gốc bằng index để đổi (x, y) thành hai index, in theo thứ tự tăng dần
   Nếu x == y thì lấy lần xuất hiện thứ hai của y, nên không dùng một phần tử hai lần
Không tìm thấy cặp nào thì in -1

Đọc input.txt, ghi kết quả vào output.txt cùng thư mục với main.py.

