# TTSHub Voice Configurations
# Danh sách các giọng nói hỗ trợ bởi TTSHub.com

VOICES = {
    # Vietnamese Standard Voices
    "vietnamese": {
        "danh_cao": "kltts_BV560_streaming",
        "chi_mai": "kltts_BV562_streaming", 
        "quang_dung": "kltts_BV075_streaming",
        "ngoc_lam": "kltts_BV074_streaming",
        "bo_xinh": "kltts_vi_female_huong",
        "diem_ngoc": "kltts_BV421_vivn_streaming",
    },
    
    # Vietnamese Neural Voices (Microsoft Edge)
    "vietnamese_neural": {
        "hoai_my": "vi-VN-HoaiMyNeural",
        "nam_minh": "vi-VN-NamMinhNeural",
    },
    
    # OpenAI TTS Voices
    "openai": {
        "alloy": "alloy",
        "echo": "echo",
        "fable": "fable",
        "onyx": "onyx",
        "nova": "nova",
        "shimmer": "shimmer",
    },
    
    # English US Voices
    "english_us": {
        "jenny": "en-US-JennyNeural",
        "guy": "en-US-GuyNeural",
        "aria": "en-US-AriaNeural",
        "davis": "en-US-DavisNeural",
    },
    
    # Chinese Mandarin Voices
    "chinese": {
        "xiaoxiao": "zh-CN-XiaoxiaoNeural",
        "yunyang": "zh-CN-YunyangNeural",
    },
}

# Default voices
DEFAULT_VOICE = VOICES["vietnamese_neural"]["hoai_my"]
DEFAULT_MODEL = "v1-hd"
DEFAULT_SPEED = 1.0

# Helper function to get voice by name
def get_voice(category, name):
    """
    Get voice code by category and name.
    
    Args:
        category: "vietnamese", "vietnamese_neural", "openai", "english_us", "chinese"
        name: Voice name in the category
        
    Returns:
        Voice code string
    """
    if category in VOICES and name in VOICES[category]:
        return VOICES[category][name]
    raise ValueError(f"Voice '{name}' not found in category '{category}'")


def list_voices():
    """Print all available voices."""
    for category, voices in VOICES.items():
        print(f"\n{category.upper()}:")
        for name, code in voices.items():
            print(f"  {name}: {code}")
