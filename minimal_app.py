import sys
import os
import json
from datetime import datetime

# Check Flask availability
try:
    from flask import Flask, request, jsonify
    from flask_cors import CORS
    FLASK_AVAILABLE = True
except ImportError:
    print("Flask not available. Starting simple HTTP server instead...")
    FLASK_AVAILABLE = False

if FLASK_AVAILABLE:
    # Flask version
    import pickle
    import numpy as np
    
    app = Flask(__name__)
    CORS(app)
    
    class ModelPredictor:
        def __init__(self):
            self.models_loaded = False
            self.scaler = None
            self.aspirin_model = None
            self.heparin_model = None
            self.features = None
            
        def load_models(self):
            try:
                with open('models/scaler.pkl', 'rb') as f:
                    self.scaler = pickle.load(f)
                with open('models/aspirin_model.pkl', 'rb') as f:
                    self.aspirin_model = pickle.load(f)
                with open('models/heparin_model.pkl', 'rb') as f:
                    self.heparin_model = pickle.load(f)
                with open('models/features.pkl', 'rb') as f:
                    self.features = pickle.load(f)
                
                self.models_loaded = True
                print("✅ Models loaded successfully")
                return True
            except Exception as e:
                print(f"❌ Error loading models: {e}")
                return False
        
        def predict(self, data):
            if not self.models_loaded:
                raise Exception("Models not loaded")
            
            # Extract features in correct order
            patient_data = [data[feature] for feature in self.features]
            patient_array = np.array(patient_data).reshape(1, -1)
            
            # Scale and predict
            scaled_data = self.scaler.transform(patient_array)
            
            aspirin_prob = self.aspirin_model.predict_proba(scaled_data)[0][1]
            heparin_prob = self.heparin_model.predict_proba(scaled_data)[0][1]
            
            return {
                'aspirin': {
                    'probability': float(aspirin_prob),
                    'recommendation': aspirin_prob > 0.5
                },
                'heparin': {
                    'probability': float(heparin_prob),
                    'recommendation': heparin_prob > 0.5
                }
            }
    
    predictor = ModelPredictor()
    
    @app.route('/health')
    def health():
        return jsonify({
            'status': 'healthy',
            'models_loaded': predictor.models_loaded,
            'timestamp': datetime.now().isoformat()
        })
    
    @app.route('/predict', methods=['POST'])
    def predict():
        try:
            data = request.json
            result = predictor.predict(data)
            return jsonify({
                'predictions': result,
                'timestamp': datetime.now().isoformat()
            })
        except Exception as e:
            return jsonify({'error': str(e)}), 500
    
    if __name__ == '__main__':
        print("Starting Flask server...")
        if predictor.load_models():
            print("Server ready at http://localhost:5000")
            app.run(debug=True, port=5000)
        else:
            print("Failed to load models. Run minimal_setup.py first.")

else:
    # Simple HTTP server version (no Flask required)
    import http.server
    import socketserver
    import urllib.parse
    import pickle
    import numpy as np
    
    class SimpleHTTPHandler(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            self.predictor = None
            super().__init__(*args, **kwargs)
        
        def do_POST(self):
            if self.path == '/predict':
                try:
                    content_length = int(self.headers['Content-Length'])
                    post_data = self.rfile.read(content_length)
                    data = json.loads(post_data.decode('utf-8'))
                    
                    # Load models if not loaded
                    if not hasattr(self, 'models_loaded'):
                        self.load_models()
                    
                    result = self.predict(data)
                    
                    self.send_response(200)
                    self.send_header('Content-type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    
                    response = json.dumps({
                        'predictions': result,
                        'timestamp': datetime.now().isoformat()
                    })
                    self.wfile.write(response.encode())
                    
                except Exception as e:
                    self.send_response(500)
                    self.send_header('Content-type', 'application/json')
                    self.end_headers()
                    error_response = json.dumps({'error': str(e)})
                    self.wfile.write(error_response.encode())
        
        def load_models(self):
            try:
                with open('models/scaler.pkl', 'rb') as f:
                    self.scaler = pickle.load(f)
                with open('models/aspirin_model.pkl', 'rb') as f:
                    self.aspirin_model = pickle.load(f)
                with open('models/heparin_model.pkl', 'rb') as f:
                    self.heparin_model = pickle.load(f)
                with open('models/features.pkl', 'rb') as f:
                    self.features = pickle.load(f)
                self.models_loaded = True
            except Exception as e:
                print(f"Error loading models: {e}")
                self.models_loaded = False
        
        def predict(self, data):
            patient_data = [data[feature] for feature in self.features]
            patient_array = np.array(patient_data).reshape(1, -1)
            scaled_data = self.scaler.transform(patient_array)
            
            aspirin_prob = self.aspirin_model.predict_proba(scaled_data)[0][1]
            heparin_prob = self.heparin_model.predict_proba(scaled_data)[0][1]
            
            return {
                'aspirin': {
                    'probability': float(aspirin_prob),
                    'recommendation': aspirin_prob > 0.5
                },
                'heparin': {
                    'probability': float(heparin_prob),
                    'recommendation': heparin_prob > 0.5
                }
            }
    
    if __name__ == '__main__':
        PORT = 5000
        with socketserver.TCPServer(("", PORT), SimpleHTTPHandler) as httpd:
            print(f"Simple server running at http://localhost:{PORT}")
            httpd.serve_forever()
