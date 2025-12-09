"""
TTSHub API Wrapper
==================
Python API wrapper để sử dụng dịch vụ text-to-speech miễn phí từ TTSHub.com

Usage:
    from ttshub_api import TTSHubAPI
    
    api = TTSHubAPI()
    api.save("Xin chào, đây là bài test", "output.mp3")
"""

import requests
import base64
from typing import Optional, List
from voices import DEFAULT_VOICE, DEFAULT_MODEL, DEFAULT_SPEED


class TTSHubAPI:
    """API wrapper for TTSHub.com text-to-speech service."""
    
    BASE_URL = "https://ttshub.com/proxy"
    MAX_CHUNK_SIZE = 1000  # Max characters per chunk
    
    def __init__(
        self, 
        voice: str = DEFAULT_VOICE,
        model: str = DEFAULT_MODEL,
        speed: float = DEFAULT_SPEED
    ):
        """
        Initialize TTSHub API wrapper.
        
        Args:
            voice: Voice code (e.g., "vi-VN-HoaiMyNeural", "alloy")
            model: Model version (default: "v1-hd")
            speed: Speech speed (0.5 to 2.0, default: 1.0)
        """
        self.voice = voice
        self.model = model
        self.speed = max(0.5, min(2.0, speed))  # Clamp speed between 0.5 and 2.0
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
            "Origin": "https://ttshub.com",
            "Referer": "https://ttshub.com/"
        })
    
    def _chunk_text(self, text: str) -> List[str]:
        """
        Split text into smaller chunks for processing.
        
        Args:
            text: Input text to split
            
        Returns:
            List of text chunks
        """
        if len(text) <= self.MAX_CHUNK_SIZE:
            return [text]
        
        chunks = []
        current_chunk = ""
        
        # Split by sentences (., !, ?)
        sentences = []
        current_sentence = ""
        for char in text:
            current_sentence += char
            if char in ".!?":
                sentences.append(current_sentence.strip())
                current_sentence = ""
        if current_sentence.strip():
            sentences.append(current_sentence.strip())
        
        for sentence in sentences:
            if len(current_chunk) + len(sentence) + 1 <= self.MAX_CHUNK_SIZE:
                current_chunk += (" " if current_chunk else "") + sentence
            else:
                if current_chunk:
                    chunks.append(current_chunk)
                current_chunk = sentence
        
        if current_chunk:
            chunks.append(current_chunk)
        
        return chunks if chunks else [text]
    
    def synthesize_chunk(self, text: str) -> bytes:
        """
        Convert a single text chunk to audio.
        
        Args:
            text: Text to convert (should be under MAX_CHUNK_SIZE characters)
            
        Returns:
            Audio data as bytes (MP3 format)
        """
        payload = {
            "text": text,
            "voice": self.voice,
            "model": self.model,
            "speed": self.speed
        }
        
        response = self.session.post(self.BASE_URL, json=payload)
        response.raise_for_status()
        
        return response.content
    
    def _concatenate_on_server(self, audio_chunks: List[bytes]) -> bytes:
        """
        Concatenate audio chunks using server-side processing.
        
        Args:
            audio_chunks: List of audio data bytes
            
        Returns:
            Combined audio data as bytes
        """
        # Convert to base64 for server processing
        base64_chunks = [base64.b64encode(chunk).decode('utf-8') for chunk in audio_chunks]
        
        payload = {
            "action": "concatenate_audio",
            "audio_chunks": base64_chunks,
            "voice": self.voice,
            "model": self.model
        }
        
        response = self.session.post(self.BASE_URL, json=payload)
        response.raise_for_status()
        
        return response.content
    
    def synthesize(self, text: str, progress_callback=None) -> bytes:
        """
        Convert text to speech audio.
        
        Args:
            text: Text to convert to speech
            progress_callback: Optional callback function(current, total) for progress
            
        Returns:
            Audio data as bytes (MP3 format)
        """
        chunks = self._chunk_text(text)
        
        if len(chunks) == 1:
            return self.synthesize_chunk(chunks[0])
        
        audio_chunks = []
        for i, chunk in enumerate(chunks):
            audio_data = self.synthesize_chunk(chunk)
            audio_chunks.append(audio_data)
            
            if progress_callback:
                progress_callback(i + 1, len(chunks))
        
        # Concatenate chunks on server
        return self._concatenate_on_server(audio_chunks)
    
    def save(
        self, 
        text: str, 
        output_path: str,
        progress_callback=None
    ) -> str:
        """
        Convert text to speech and save to file.
        
        Args:
            text: Text to convert to speech
            output_path: Path to save the audio file
            progress_callback: Optional callback function(current, total) for progress
            
        Returns:
            Path to the saved file
        """
        audio_data = self.synthesize(text, progress_callback)
        
        with open(output_path, "wb") as f:
            f.write(audio_data)
        
        return output_path
    
    def set_voice(self, voice: str) -> "TTSHubAPI":
        """Set the voice and return self for chaining."""
        self.voice = voice
        return self
    
    def set_speed(self, speed: float) -> "TTSHubAPI":
        """Set the speed (0.5 to 2.0) and return self for chaining."""
        self.speed = max(0.5, min(2.0, speed))
        return self


# Convenience functions
def text_to_speech(
    text: str,
    output_path: str = "output.mp3",
    voice: str = DEFAULT_VOICE,
    speed: float = DEFAULT_SPEED
) -> str:
    """
    Quick function to convert text to speech and save to file.
    
    Args:
        text: Text to convert
        output_path: Path to save audio file
        voice: Voice code
        speed: Speech speed (0.5 to 2.0)
        
    Returns:
        Path to saved file
    """
    api = TTSHubAPI(voice=voice, speed=speed)
    return api.save(text, output_path)


def get_audio_bytes(
    text: str,
    voice: str = DEFAULT_VOICE,
    speed: float = DEFAULT_SPEED
) -> bytes:
    """
    Quick function to convert text to speech and return bytes.
    
    Args:
        text: Text to convert
        voice: Voice code
        speed: Speech speed (0.5 to 2.0)
        
    Returns:
        Audio data as bytes
    """
    api = TTSHubAPI(voice=voice, speed=speed)
    return api.synthesize(text)
