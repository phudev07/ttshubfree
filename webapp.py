"""
TTSHub Web Application
======================
Giao diện web đơn giản để sử dụng TTSHub text-to-speech service.

Usage:
    python webapp.py
    
Truy cập: http://localhost:8000
"""

from flask import Flask, render_template_string, request, send_file
import io
from ttshub_api import TTSHubAPI
from voices import VOICES

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TTSHub - Text to Speech</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; padding: 20px; max-width: 800px; margin: 0 auto; background: #f5f5f5; }
        h1 { margin-bottom: 20px; color: #333; }
        .container { background: #fff; padding: 20px; border-radius: 8px; box-shadow: 0 1px 3px rgba(0,0,0,0.1); }
        .form-group { margin-bottom: 15px; }
        label { display: block; margin-bottom: 5px; font-weight: 500; color: #555; }
        textarea { width: 100%; height: 150px; padding: 10px; border: 1px solid #ddd; border-radius: 4px; font-size: 14px; resize: vertical; }
        select, input[type="number"] { width: 100%; padding: 8px; border: 1px solid #ddd; border-radius: 4px; font-size: 14px; }
        .row { display: flex; gap: 15px; }
        .row .form-group { flex: 1; }
        button { background: #333; color: #fff; border: none; padding: 12px 24px; border-radius: 4px; font-size: 14px; cursor: pointer; width: 100%; }
        button:hover { background: #555; }
        button:disabled { background: #999; cursor: not-allowed; }
        #result { margin-top: 20px; }
        audio { width: 100%; margin-top: 10px; }
        .loading { text-align: center; padding: 20px; color: #666; }
        .error { color: #c00; padding: 10px; background: #fee; border-radius: 4px; }
    </style>
</head>
<body>
    <h1>TTSHub - Text to Speech</h1>
    
    <div class="container">
        <form id="ttsForm">
            <div class="form-group">
                <label for="text">Nhap van ban:</label>
                <textarea id="text" name="text" placeholder="Nhap van ban can chuyen thanh giong noi..."></textarea>
            </div>
            
            <div class="row">
                <div class="form-group">
                    <label for="voice">Giong noi:</label>
                    <select id="voice" name="voice">
                        <optgroup label="Vietnamese">
                            {% for name, code in voices.vietnamese.items() %}
                            <option value="{{ code }}" {% if name == 'diem_ngoc' %}selected{% endif %}>{{ name }}</option>
                            {% endfor %}
                        </optgroup>
                        <optgroup label="Vietnamese Neural">
                            {% for name, code in voices.vietnamese_neural.items() %}
                            <option value="{{ code }}">{{ name }}</option>
                            {% endfor %}
                        </optgroup>
                        <optgroup label="OpenAI">
                            {% for name, code in voices.openai.items() %}
                            <option value="{{ code }}">{{ name }}</option>
                            {% endfor %}
                        </optgroup>
                        <optgroup label="English US">
                            {% for name, code in voices.english_us.items() %}
                            <option value="{{ code }}">{{ name }}</option>
                            {% endfor %}
                        </optgroup>
                        <optgroup label="Chinese">
                            {% for name, code in voices.chinese.items() %}
                            <option value="{{ code }}">{{ name }}</option>
                            {% endfor %}
                        </optgroup>
                    </select>
                </div>
                
                <div class="form-group">
                    <label for="speed">Toc do (0.5 - 2.0):</label>
                    <input type="number" id="speed" name="speed" value="1.0" min="0.5" max="2.0" step="0.1">
                </div>
            </div>
            
            <button type="submit" id="submitBtn">Tao Audio</button>
        </form>
        
        <div id="result"></div>
    </div>
    
    <script>
        document.getElementById('ttsForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const text = document.getElementById('text').value.trim();
            if (!text) {
                alert('Vui long nhap van ban!');
                return;
            }
            
            const voice = document.getElementById('voice').value;
            const speed = document.getElementById('speed').value;
            const btn = document.getElementById('submitBtn');
            const result = document.getElementById('result');
            
            btn.disabled = true;
            btn.textContent = 'Dang xu ly...';
            result.innerHTML = '<div class="loading">Dang tao audio...</div>';
            
            try {
                const response = await fetch('/synthesize', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ text, voice, speed: parseFloat(speed) })
                });
                
                if (!response.ok) throw new Error('Loi server');
                
                const blob = await response.blob();
                const url = URL.createObjectURL(blob);
                
                result.innerHTML = '<audio controls autoplay><source src="' + url + '" type="audio/mpeg"></audio><p style="margin-top:10px;color:#666;font-size:12px;"><a href="' + url + '" download="output.mp3">Tai xuong MP3</a></p>';
            } catch (error) {
                result.innerHTML = '<div class="error">Loi: ' + error.message + '</div>';
            } finally {
                btn.disabled = false;
                btn.textContent = 'Tao Audio';
            }
        });
    </script>
</body>
</html>
"""


@app.route('/')
def index():
    """Trang chu voi giao dien TTS."""
    return render_template_string(HTML_TEMPLATE, voices=VOICES)


@app.route('/synthesize', methods=['POST'])
def synthesize():
    """API endpoint de synthesize audio."""
    data = request.get_json()
    
    text = data.get('text', '')
    voice = data.get('voice', VOICES['vietnamese']['diem_ngoc'])
    speed = float(data.get('speed', 1.0))
    
    try:
        api = TTSHubAPI(voice=voice, speed=speed)
        audio_bytes = api.synthesize(text)
        
        return send_file(io.BytesIO(audio_bytes), mimetype='audio/mpeg')
    except Exception as e:
        return {'error': str(e)}, 500


if __name__ == '__main__':
    print("=" * 50)
    print("TTSHub Web Application")
    print("=" * 50)
    print("Open: http://localhost:8000")
    print("=" * 50)
    
    app.run(host='0.0.0.0', port=8000, debug=True)
