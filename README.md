# 🤖 Hướng Dẫn Cài Đặt Zalo Bot

Hướng dẫn này sẽ giúp bạn thiết lập và chạy chatbot AI Zalo đơn giản sử dụng Google Gemini.

## 📋 Yêu Cầu

- Python 3.11 hoặc 3.13 (khuyến nghị 3.11 để tương thích tốt nhất)
- Tài khoản Zalo
- Tài khoản Google (để sử dụng Gemini API)

**Lưu ý:** Python 3.14 hiện chưa được hỗ trợ đầy đủ bởi `zalo_bot` library.

## 🔑 Lấy API Keys

### 1. Tạo Bot Zalo và Lấy Bot Token

#### Bước 1: Truy cập Zalo OA

1. Mở ứng dụng **Zalo** trên điện thoại
2. Tìm kiếm OA **"Zalo Bot Manager"**
3. Chọn **"Tạo bot"** trong menu cửa sổ chat để truy cập ứng dụng Zalo Bot Creator

#### Bước 2: Thiết lập thông tin Bot

1. Nhập **tên Bot** (bắt buộc bắt đầu bằng tiền tố **Bot**, ví dụ: `Bot MyShop`) và các thông tin cần thiết
2. Nhấn **"Tạo Bot"** để xác nhận
3. Sau khi tạo thành công, hệ thống sẽ gửi:
   - Thông tin Bot
   - **Bot Token** qua tin nhắn cho tài khoản Zalo của bạn
4. Sao chép **Bot Token** này - bạn sẽ cần nó cho file `.env`

**Tài liệu tham khảo:** [https://bot.zapps.me/docs/create-bot/](https://bot.zapps.me/docs/create-bot/)

### 2. Lấy Gemini API Key

1. Truy cập [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Đăng nhập bằng tài khoản Google của bạn
3. Nhấn **"Get API Key"** hoặc **"Create API Key"**
4. Chọn hoặc tạo một project
5. Sao chép **API Key** - bạn sẽ cần nó cho file `.env`

**Lưu ý:** Gemini API có gói miễn phí với giới hạn hào phóng. Kiểm tra [trang giá](https://ai.google.dev/pricing) để biết chi tiết.

## ⚙️ Cài Đặt & Thiết Lập

### Bước 1: Clone hoặc Tải Project

Di chuyển đến thư mục bot:
```bash
cd /đường/dẫn/đến/bot
```

### Bước 2: Tạo File Environment

Sao chép file environment mẫu:
```bash
cp .env.example .env
```

Chỉnh sửa file `.env` với các key thực tế của bạn:
```env
ZALO_BOT_TOKEN=zalo_bot_token_của_bạn
GEMINI_API_KEY=gemini_api_key_của_bạn
```

**Lưu ý:** Bot sẽ tự động lấy tên hiển thị từ Zalo API khi khởi động, không cần cấu hình `BOT_NAME` trong `.env`.

### Bước 3: Thiết Lập Môi Trường

Chạy script thiết lập lần đầu tiên:
```bash
./setup.sh
```

Script sẽ:
- Tạo virtual environment với Python 3.11
- Cài đặt tất cả dependencies
- Kiểm tra file .env

### Bước 4: Chạy Bot

Sau khi thiết lập, chạy bot bằng:
```bash
./run_bot.sh
```

Bot sẽ:
- Tự động lấy thông tin bot từ Zalo API
- Hiển thị tên, ID và tài khoản của bot
- Bắt đầu lắng nghe tin nhắn

## 💬 Cách Sử Dụng

1. Bắt đầu trò chuyện với bot của bạn trên Zalo
2. Gửi bất kỳ tin nhắn nào và bot sẽ phản hồi như một trợ lý AI hữu ích
3. Bot duy trì ngữ cảnh cuộc trò chuyện (3-10 lượt trao đổi gần nhất)

### Sử Dụng Trong Nhóm Chat

Nếu bạn thêm bot vào nhóm:
- Mention bot bằng cách sử dụng `@TênBot` (ví dụ: `@Bot Của Khoa`) để thu hút sự chú ý
- Bot chỉ phản hồi khi được mention trong nhóm
- Tên bot sẽ được hiển thị khi bot khởi động

## 🛠️ Cài Đặt Thủ Công (Tùy Chọn)

Nếu bạn muốn thiết lập thủ công:

```bash
# Tạo virtual environment với Python 3.11
python3.11 -m venv .venv

# Kích hoạt virtual environment
source .venv/bin/activate  # Trên macOS/Linux
# hoặc
.venv\Scripts\activate     # Trên Windows

# Nâng cấp pip
pip install --upgrade pip

# Cài đặt dependencies
pip install -r requirements.txt

# Chạy bot
python bot.py
```

**Lưu ý cho macOS:** Nếu bạn chưa có Python 3.11:
```bash
brew install python@3.11
```

## 📦 Dependencies

- `python-zalo-bot` - Framework Zalo bot với hỗ trợ async
- `google-genai` - Client Gemini AI (phiên bản mới)
- `python-dotenv` - Quản lý biến môi trường
- `httpx` - HTTP client cho async requests

## 🔄 Cập Nhật Dependencies

Khi thêm hoặc cập nhật dependencies trong `requirements.txt`:

```bash
./setup.sh
```

Script sẽ hỏi bạn có muốn tạo lại virtual environment hay không.

## 🔧 Khắc Phục Sự Cố

### Bot không phản hồi
- Kiểm tra xem `ZALO_BOT_TOKEN` của bạn có đúng không
- Xác minh bot đang chạy (`./run_bot.sh`)
- Kiểm tra token có định dạng: `bot_id:secret_key`

### Lỗi "Failed to fetch bot info"
- Đảm bảo `ZALO_BOT_TOKEN` bao gồm cả ID và secret key
- Kiểm tra kết nối internet
- Token phải hợp lệ và bot phải được kích hoạt trên Zalo

### AI không phản hồi
- Xác minh `GEMINI_API_KEY` của bạn có hợp lệ không
- Kiểm tra hạn ngạch/giới hạn Gemini API của bạn
- Đảm bảo bạn có kết nối internet

### Lỗi Python version
Nếu gặp lỗi `AttributeError: 'Bot' object has no attribute '_bot_user'`:
- Bạn đang dùng Python 3.14 (chưa được hỗ trợ)
- Cài đặt Python 3.11: `brew install python@3.11`
- Tạo lại virtual environment: `rm -rf .venv && ./setup.sh`

### Lỗi permission denied khi chạy script
Làm cho script có thể thực thi:
```bash
chmod +x setup.sh run_bot.sh
```

## 📝 Ghi Chú

- Bot tự động lấy tên hiển thị từ Zalo API khi khởi động
- Bot duy trì lịch sử cuộc trò chuyện (10 lượt trao đổi gần nhất cho mỗi người dùng)
- Ngữ cảnh cuộc trò chuyện được bảo toàn trong phiên
- Trong nhóm chat, bot chỉ phản hồi khi được mention

## 🆘 Hỗ Trợ

Để được hỗ trợ về:
- **Zalo Bot**: Truy cập [Tài liệu Zalo Bot](https://bot.zapps.me/docs/)
- **Gemini API**: Kiểm tra [Tài liệu Google AI](https://ai.google.dev/docs)

---

Chúc bạn trò chuyện vui vẻ! 🎉
