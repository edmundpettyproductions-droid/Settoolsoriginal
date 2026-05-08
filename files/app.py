import os
import time
import requests
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS

# Load .env from the same folder as this script, regardless of working directory
_here = os.path.dirname(os.path.abspath(__file__))
_env  = os.path.join(_here, '.env')
if os.path.isfile(_env):
    with open(_env) as _f:
        for _line in _f:
            _line = _line.strip()
            if _line and not _line.startswith('#') and '=' in _line:
                _k, _, _v = _line.partition('=')
                os.environ[_k.strip()] = _v.strip()

app = Flask(__name__, static_folder='.')
CORS(app)

ANTHROPIC_URL = 'https://api.anthropic.com/v1/messages'


def get_api_key():
    key = os.environ.get('ANTHROPIC_API_KEY', '')
    if not key:
        raise ValueError('ANTHROPIC_API_KEY is not set. Add it to a .env file in the same folder.')
    return key


@app.route('/api/time')
def server_time():
    return jsonify({'unix': time.time()})


@app.route('/')
def index():
    return send_from_directory('.', 'crew-tracker.html')


@app.route('/api/proxy', methods=['POST'])
def proxy():
    try:
        api_key = get_api_key()
    except ValueError as e:
        return jsonify({'error': str(e)}), 500

    body = request.get_json(force=True)
    if not body:
        return jsonify({'error': 'Empty request body'}), 400

    headers = {
        'Content-Type': 'application/json',
        'x-api-key': api_key,
        'anthropic-version': '2023-06-01',
        'anthropic-beta': 'pdfs-2024-09-25',
    }

    try:
        resp = requests.post(ANTHROPIC_URL, json=body, headers=headers, timeout=120)
        return (resp.content, resp.status_code, {'Content-Type': 'application/json'})
    except requests.exceptions.Timeout:
        return jsonify({'error': 'Request to Anthropic API timed out'}), 504
    except requests.exceptions.RequestException as e:
        return jsonify({'error': f'Network error: {e}'}), 502


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f'\n  Set Tools running at http://localhost:{port}\n')
    app.run(host='127.0.0.1', port=port, debug=False)
