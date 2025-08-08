#!/usr/bin/env python3
from flask import Flask, request, render_template, jsonify
import os
import tempfile
from xml_comparator import compare_xml_files
import json

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max file size

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/compare', methods=['POST'])
def compare_files():
    try:
        if 'file_a' not in request.files or 'file_b' not in request.files:
            return jsonify({'error': 'Both files are required'}), 400
        
        file_a = request.files['file_a']
        file_b = request.files['file_b']
        
        if file_a.filename == '' or file_b.filename == '':
            return jsonify({'error': 'Please select both files'}), 400
        
        # Save uploaded files temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix='.xml') as temp_a:
            file_a.save(temp_a.name)
            temp_a_path = temp_a.name
        
        with tempfile.NamedTemporaryFile(delete=False, suffix='.xml') as temp_b:
            file_b.save(temp_b.name)
            temp_b_path = temp_b.name
        
        try:
            # Compare files
            common, only_a, only_b = compare_xml_files(temp_a_path, temp_b_path)
            
            if common is None:
                return jsonify({'error': 'Failed to parse XML files'}), 400
            
            result = {
                'common_tags': common,
                'only_in_a': only_a,
                'only_in_b': only_b,
                'file_a_name': file_a.filename,
                'file_b_name': file_b.filename
            }
            
            return jsonify(result)
        
        finally:
            # Clean up temp files
            os.unlink(temp_a_path)
            os.unlink(temp_b_path)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=False, host='0.0.0.0', port=port)