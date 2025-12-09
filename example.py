"""
TTSHub API Examples
===================
Ví dụ sử dụng TTSHub API wrapper
"""

from ttshub_api import TTSHubAPI, text_to_speech, get_audio_bytes
from voices import VOICES, list_voices


def example_basic():
    """Ví dụ cơ bản: Chuyển text thành audio và lưu file."""
    print("=" * 50)
    print("Example 1: Basic Text-to-Speech")
    print("=" * 50)
    
    # Sử dụng API đơn giản nhất
    text = "Xin chào, đây là bài test text-to-speech từ TTSHub."
    
    api = TTSHubAPI()
    api.save(text, "output_basic.mp3")
    
    print(f"[OK] Saved to: output_basic.mp3")


def example_vietnamese_voices():
    """Ví dụ với các giọng tiếng Việt khác nhau."""
    print("\n" + "=" * 50)
    print("Example 2: Vietnamese Voices")
    print("=" * 50)
    
    text = "Hôm nay trời đẹp quá, chúng ta đi dạo nhé!"
    
    # Sử dụng giọng Hoài My (nữ)
    api = TTSHubAPI(voice=VOICES["vietnamese_neural"]["hoai_my"])
    api.save(text, "output_hoaimy.mp3")
    print(f"[OK] Hoai My voice saved to: output_hoaimy.mp3")
    
    # Sử dụng giọng Nam Minh (nam)
    api.set_voice(VOICES["vietnamese_neural"]["nam_minh"])
    api.save(text, "output_namminh.mp3")
    print(f"[OK] Nam Minh voice saved to: output_namminh.mp3")


def example_openai_voices():
    """Ví dụ với giọng OpenAI."""
    print("\n" + "=" * 50)
    print("Example 3: OpenAI Voices")
    print("=" * 50)
    
    text = "Hello! This is a test of the OpenAI text-to-speech voices."
    
    for name, code in VOICES["openai"].items():
        api = TTSHubAPI(voice=code)
        api.save(text, f"output_openai_{name}.mp3")
        print(f"[OK] OpenAI {name} voice saved to: output_openai_{name}.mp3")


def example_speed_control():
    """Ví dụ với điều chỉnh tốc độ."""
    print("\n" + "=" * 50)
    print("Example 4: Speed Control")
    print("=" * 50)
    
    text = "Đây là bài test với tốc độ nói khác nhau."
    
    # Tốc độ chậm
    api = TTSHubAPI(speed=0.7)
    api.save(text, "output_slow.mp3")
    print(f"[OK] Slow (0.7x) saved to: output_slow.mp3")
    
    # Tốc độ bình thường
    api.set_speed(1.0)
    api.save(text, "output_normal.mp3")
    print(f"[OK] Normal (1.0x) saved to: output_normal.mp3")
    
    # Tốc độ nhanh
    api.set_speed(1.5)
    api.save(text, "output_fast.mp3")
    print(f"[OK] Fast (1.5x) saved to: output_fast.mp3")


def example_quick_function():
    """Ví dụ sử dụng quick function."""
    print("\n" + "=" * 50)
    print("Example 5: Quick Function")
    print("=" * 50)
    
    # Cách nhanh nhất để convert text to speech
    text_to_speech(
        "Đây là cách nhanh nhất để chuyển text thành giọng nói.",
        output_path="output_quick.mp3"
    )
    print(f"[OK] Quick function saved to: output_quick.mp3")


def example_get_bytes():
    """Ví dụ lấy audio dưới dạng bytes."""
    print("\n" + "=" * 50)
    print("Example 6: Get Audio Bytes")
    print("=" * 50)
    
    text = "Lấy audio dưới dạng bytes để xử lý thêm."
    audio_bytes = get_audio_bytes(text)
    
    print(f"[OK] Got {len(audio_bytes)} bytes of audio data")
    
    # Có thể xử lý thêm hoặc stream audio bytes
    with open("output_bytes.mp3", "wb") as f:
        f.write(audio_bytes)
    print(f"[OK] Saved bytes to: output_bytes.mp3")


def example_long_text():
    """Ví dụ với text dài (tự động chia chunks)."""
    print("\n" + "=" * 50)
    print("Example 7: Long Text with Progress")
    print("=" * 50)
    
    long_text = """
    Đây là một đoạn văn dài để test tính năng chia nhỏ text.
    Khi text quá dài, API sẽ tự động chia thành nhiều phần nhỏ.
    Sau đó nó sẽ ghép các phần audio lại với nhau.
    Điều này giúp xử lý được các văn bản dài mà không bị lỗi.
    Bạn có thể theo dõi tiến độ thông qua callback function.
    """
    
    def progress_callback(current, total):
        print(f"  Processing chunk {current}/{total}...")
    
    api = TTSHubAPI()
    api.save(long_text, "output_long.mp3", progress_callback=progress_callback)
    print(f"[OK] Long text saved to: output_long.mp3")


def main():
    """Chạy tất cả ví dụ."""
    print("\n=== TTSHub API Examples ===\n")
    
    # List available voices
    print("Available voices:")
    list_voices()
    print("\n")
    
    # Run examples
    example_basic()
    example_vietnamese_voices()
    example_speed_control()
    example_quick_function()
    example_get_bytes()
    example_long_text()
    
    # Uncomment to test OpenAI voices (creates multiple files)
    # example_openai_voices()
    
    print("\n" + "=" * 50)
    print("All examples completed!")
    print("=" * 50)


if __name__ == "__main__":
    main()
