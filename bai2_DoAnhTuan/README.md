Yêu cầu Python 3.10  
`python -m venv venv`  
Windows: `venv\Scripts\activate`  
macOS/Linux: `source venv/bin/activate`  
`pip install -r requirements.txt`  

`python manage.py runserver`  

Mở http://127.0.0.1:8000/

### Chức năng
- Add Note: nhập Title và Content, bấm "+ Add Note". Để trống Title hoặc Content sẽ báo lỗi.
- Delete Note: mỗi ghi chú có nút Delete.
- Khi khởi động có sẵn 2 ghi chú mẫu (Note title 1, Note title 2).

### Cấu trúc
- `notes/views.py`: views và danh sách ghi chú
- `notes/templates/notes/index.html`: giao diện
- `notes_project/`: settings, urls
