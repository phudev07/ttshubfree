"""
TTSHub REST API Server
======================
REST API server để sử dụng TTSHub text-to-speech service.

Usage:
    python api_server.py
    
API sẽ chạy tại http://localhost:5000
"""

from flask import Flask, request, jsonify, send_file
from flask_cors import CORS
import io
import base64
from ttshub_api import TTSHubAPI
from voices import VOICES

app = Flask(__name__)
CORS(app)


@app.route('/api/voices', methods=['GET'])
def get_voices():
    """Lấy danh sách tất cả voices có sẵn."""
    return jsonify({'success': True, 'voices': VOICES})


@app.route('/api/synthesize', methods=['POST'])
def synthesize():
    """Chuyển text thành audio và trả về audio bytes (MP3)."""
    data = request.get_json()
    
    if not data or 'text' not in data:
        return jsonify({'success': False, 'error': 'Missing "text" field'}), 400
    
    text = data['text']
    voice = data.get('voice', VOICES['vietnamese']['diem_ngoc'])
    speed = float(data.get('speed', 1.0))
    
    try:
        api = TTSHubAPI(voice=voice, speed=speed)
        audio_bytes = api.synthesize(text)
        
        return send_file(
            io.BytesIO(audio_bytes),
            mimetype='audio/mpeg',
            as_attachment=False,
            download_name='output.mp3'
        )
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/synthesize/base64', methods=['POST'])
def synthesize_base64():
    """Chuyển text thành audio và trả về base64."""
    data = request.get_json()
    
    if not data or 'text' not in data:
        return jsonify({'success': False, 'error': 'Missing "text" field'}), 400
    
    text = data['text']
    voice = data.get('voice', VOICES['vietnamese']['diem_ngoc'])
    speed = float(data.get('speed', 1.0))
    
    try:
        api = TTSHubAPI(voice=voice, speed=speed)
        audio_bytes = api.synthesize(text)
        audio_base64 = base64.b64encode(audio_bytes).decode('utf-8')
        
        return jsonify({
            'success': True,
            'audio': audio_base64,
            'format': 'mp3'
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/synthesize/file', methods=['POST'])
def synthesize_to_file():
    """Chuyển text thành audio và lưu vào file."""
    data = request.get_json()
    
    if not data or 'text' not in data:
        return jsonify({'success': False, 'error': 'Missing "text" field'}), 400
    
    text = data['text']
    output_path = data.get('output_path', 'output.mp3')
    voice = data.get('voice', VOICES['vietnamese']['diem_ngoc'])
    speed = float(data.get('speed', 1.0))
    
    try:
        api = TTSHubAPI(voice=voice, speed=speed)
        saved_path = api.save(text, output_path)
        
        return jsonify({'success': True, 'file_path': saved_path})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint."""
    return jsonify({'status': 'ok'})


if __name__ == '__main__':
    print("=" * 50)
    print("TTSHub API Server")
    print("=" * 50)
    print("API running at: http://localhost:5000")
    print("")
    print("Endpoints:")
    print("  GET  /api/voices           - List all voices")
    print("  POST /api/synthesize       - Text to audio (MP3)")
    print("  POST /api/synthesize/base64 - Text to audio (base64)")
    print("  POST /api/synthesize/file  - Text to audio file")
    print("  GET  /api/health           - Health check")
    print("=" * 50)
    
    app.run(host='0.0.0.0', port=5000, debug=True)
