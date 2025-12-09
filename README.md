# TTSHub API

Python API wrapper để sử dụng dịch vụ text-to-speech miễn phí từ [TTSHub.com](https://ttshub.com/).

## Tính năng

- Hỗ trợ nhiều giọng nói: Vietnamese, English, Chinese, OpenAI voices
- Điều chỉnh tốc độ nói (0.5x - 2.0x)
- REST API server
- Web interface đơn giản
- Xử lý text dài tự động (chia chunks)

## Cài đặt

```bash
pip install requests flask flask-cors
```

## Sử dụng nhanh

```python
from ttshub_api import text_to_speech

# Chuyển text thành file MP3
text_to_speech("Xin chào!", "output.mp3")
```

## Sử dụng nâng cao

```python
from ttshub_api import TTSHubAPI
from voices import VOICES

# Khởi tạo API với voice và speed tùy chỉnh
api = TTSHubAPI(
    voice=VOICES["vietnamese"]["diem_ngoc"],
    speed=1.2
)

# Lưu file
api.save("Xin chào!", "output.mp3")

# Hoặc lấy bytes
audio_bytes = api.synthesize("Xin chào!")
```

## Voices hỗ trợ

### Vietnamese
| Voice | Code |
|-------|------|
| Diễm Ngọc (Nữ) | `kltts_BV421_vivn_streaming` |
| Chí Mai (Nữ) | `kltts_BV562_streaming` |
| Danh Cao (Nam) | `kltts_BV560_streaming` |
| Quang Dũng | `kltts_BV075_streaming` |
| Ngọc Lam | `kltts_BV074_streaming` |
| Bọ Xinh | `kltts_vi_female_huong` |

### Vietnamese Neural (Microsoft Edge)
| Voice | Code |
|-------|------|
| Hoài My (Nữ) | `vi-VN-HoaiMyNeural` |
| Nam Minh (Nam) | `vi-VN-NamMinhNeural` |

### OpenAI Voices
| Voice | Code |
|-------|------|
| Alloy | `alloy` |
| Echo | `echo` |
| Fable | `fable` |
| Onyx | `onyx` |
| Nova | `nova` |
| Shimmer | `shimmer` |

### English US
| Voice | Code |
|-------|------|
| Jenny | `en-US-JennyNeural` |
| Guy | `en-US-GuyNeural` |
| Aria | `en-US-AriaNeural` |
| Davis | `en-US-DavisNeural` |

---

## REST API Server

Chạy API server:

```bash
python api_server.py
```

Server sẽ chạy tại `http://localhost:5000`

### Endpoints

#### GET /api/voices
Lấy danh sách tất cả voices.

```bash
curl http://localhost:5000/api/voices
```

#### POST /api/synthesize
Chuyển text thành audio, trả về file MP3.

```bash
curl -X POST http://localhost:5000/api/synthesize \
  -H "Content-Type: application/json" \
  -d '{"text": "Xin chào", "voice": "kltts_BV421_vivn_streaming", "speed": 1.0}' \
  --output output.mp3
```

**Request Body:**
```json
{
  "text": "Văn bản cần chuyển",
  "voice": "voice_code",      // optional, default: diem_ngoc
  "speed": 1.0                // optional, 0.5-2.0
}
```

#### POST /api/synthesize/base64
Chuyển text thành audio, trả về base64.

```bash
curl -X POST http://localhost:5000/api/synthesize/base64 \
  -H "Content-Type: application/json" \
  -d '{"text": "Xin chào"}'
```

**Response:**
```json
{
  "success": true,
  "audio": "base64_encoded_audio_data",
  "format": "mp3"
}
```

#### POST /api/synthesize/file
Chuyển text thành audio và lưu file.

```bash
curl -X POST http://localhost:5000/api/synthesize/file \
  -H "Content-Type: application/json" \
  -d '{"text": "Xin chào", "output_path": "my_audio.mp3"}'
```

**Response:**
```json
{
  "success": true,
  "file_path": "my_audio.mp3"
}
```

#### GET /api/health
Health check.

```bash
curl http://localhost:5000/api/health
```

---

## Web Application

Chạy webapp:

```bash
python webapp.py
```

Mở trình duyệt: `http://localhost:8000`

Giao diện cho phép:
- Nhập văn bản
- Chọn giọng nói
- Điều chỉnh tốc độ
- Nghe và tải audio

---

## API Reference

### TTSHubAPI Class

```python
class TTSHubAPI:
    def __init__(voice, model="v1-hd", speed=1.0)
    def synthesize(text) -> bytes       # Trả về audio bytes
    def save(text, output_path) -> str  # Lưu file, trả về path
    def set_voice(voice) -> self        # Chain method
    def set_speed(speed) -> self        # Chain method (0.5 - 2.0)
```

### Quick Functions

```python
# Chuyển và lưu file
text_to_speech(text, output_path="output.mp3", voice=None, speed=1.0) -> str

# Chuyển và lấy bytes
get_audio_bytes(text, voice=None, speed=1.0) -> bytes
```

---

## Cấu trúc Project

```
ttshub/
├── ttshub_api.py    # Core API wrapper
├── voices.py        # Voice configurations
├── api_server.py    # REST API server
├── webapp.py        # Web application
├── example.py       # Ví dụ sử dụng
└── README.md
```

## License

MIT - Free to use
