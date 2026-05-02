# backend/app/main.py
from app import create_app
import os
from dotenv import load_dotenv

load_dotenv()

app = create_app()

@app.route('/api/health', methods=['GET'])
def health_check():
    return {'status': 'ok', 'message': 'Study Tracker API is running'}, 200

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=os.getenv('DEBUG', False))
