import warnings
warnings.filterwarnings("ignore")

from flask import Flask, request, jsonify
from main_tafseer import mofasser
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

mofasser = mofasser(embedding_model_name='intfloat/multilingual-e5-large',
                   data = "tafseer.csv",
                   device = 'mps', load_store = True)

@app.route('/fasser', methods=['GET'])
def api():
    k = request.args.get('k', default = 3, type = int)
    text = request.args.get('text', default = "", type = str)
    
    output = mofasser.get_answer(query=text, 
                        with_score = False,
                        k = k)
    
    return jsonify(output)

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify(status="ok"), 200

if __name__ == '__main__':
    app.run(debug=True,host='0.0.0.0',port=1234)