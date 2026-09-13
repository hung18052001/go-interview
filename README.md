# Sổ tay luyện phỏng vấn Senior Golang Microservices

Trang web tĩnh, không phụ thuộc thư viện ngoài — mở là chạy.

- **`index.html`** — Sổ tay 17 chương, 96 câu hỏi phỏng vấn kèm đáp án mẫu, tìm kiếm
  tiếng Việt không dấu, đánh dấu tiến độ, chế độ ôn, sáng/tối theo hệ thống.
- **`quiz.html`** — Phòng tự kiểm tra: **200 câu cực khó** (trắc nghiệm + tự luận) cho
  Chương 1 (Go core) và Chương 2 (Concurrency). Bấm đáp án để chấm điểm ngay, lọc theo
  chủ đề/độ khó, xáo trộn, chấm điểm và lưu tiến độ trong trình duyệt.

## Tạo lại quiz sau khi sửa câu hỏi

Câu hỏi nằm ở `data/*.json`. Sau khi sửa, chạy:

```bash
python3 build_quiz.py   # ráp lại quiz.html từ data/ + quiz_template.html
```

## Cách đưa lên GitHub Pages (thủ công)

```bash
cd go-interview-web

git init
git add .
git commit -m "Sổ tay ôn phỏng vấn Go microservices"

# Tạo repo public trên GitHub bằng gh CLI rồi đẩy lên:
gh repo create go-interview --public --source=. --push

# Bật GitHub Pages từ nhánh main:
gh api -X POST repos/hungnguyen010518/go-interview/pages \
  -f 'source[branch]=main' -f 'source[path]=/'
```

Sau ~1 phút, trang sẽ chạy tại:

    https://hungnguyen010518.github.io/go-interview/

### Hoặc bật Pages bằng giao diện web

1. Vào repo trên github.com → **Settings** → **Pages**
2. Mục **Source** chọn **Deploy from a branch**
3. Branch: **main**, thư mục: **/ (root)** → **Save**
4. Đợi 1–2 phút, GitHub cấp link `https://<tài-khoản>.github.io/<repo>/`

## Cập nhật nội dung sau này

```bash
# sửa index.html rồi:
git add index.html
git commit -m "Cập nhật nội dung"
git push
```

Pages tự build lại sau mỗi lần push.
