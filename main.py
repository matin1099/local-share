import os
import zipfile
import io
import shutil
from flask import Flask, render_template, request, redirect, url_for, send_file, flash, jsonify
from pathlib import Path
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "change_this_secret_key"

# Configuration
HOME_DIR = Path.home()
PUBLIC_FOLDER = HOME_DIR / "Public"
PUBLIC_FOLDER.mkdir(parents=True, exist_ok=True)

app.config['UPLOAD_FOLDER'] = str(PUBLIC_FOLDER)
app.config['MAX_CONTENT_LENGTH'] = 1000 * 1024 * 1024  # 1GB Limit

def safe_path_join(base, *paths):
    """Prevents directory traversal attacks"""
    final_path = os.path.abspath(os.path.join(base, *paths))
    base_abs = os.path.abspath(base)
    if final_path.startswith(base_abs):
        return final_path
    return None

def get_dir_contents(path, relative_base=""):
    """Lists files and folders"""
    items = []
    try:
        full_path = safe_path_join(app.config['UPLOAD_FOLDER'], relative_base)
        if not full_path or not os.path.exists(full_path):
            return items
            
        for item in sorted(os.listdir(full_path)):
            if item.startswith('.'): continue
            
            item_path = Path(full_path) / item
            rel_path = os.path.join(relative_base, item) if relative_base else item
            
            is_dir = item_path.is_dir()
            try:
                size = "Folder" if is_dir else f"{item_path.stat().st_size / 1024:.1f} KB"
            except:
                size = "Unknown"
            
            items.append({
                'name': item,
                'is_dir': is_dir,
                'size': size,
                'path': rel_path
            })
    except Exception as e:
        print(f"Error listing: {e}")
    return items

@app.route('/')
def index():
    return render_template('index.html')

# ==================== UPLOAD ====================

@app.route('/upload')
def upload_menu():
    return render_template('upload_menu.html')

@app.route('/upload/file', methods=['GET', 'POST'])
def upload_file_page():
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file selected', 'danger')
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            flash('No file selected', 'danger')
            return redirect(request.url)
        
        filename = secure_filename(file.filename)
        dest_path = safe_path_join(app.config['UPLOAD_FOLDER'], filename)
        
        if dest_path:
            file.save(dest_path)
            flash(f'File "{filename}" uploaded successfully!', 'success')
            return redirect(url_for('upload_file_page'))
    
    return render_template('upload_file.html')

@app.route('/upload/folder', methods=['GET', 'POST'])
def upload_folder_page():
    if request.method == 'POST':
        files = request.files.getlist('folder_files')
        
        if not files or all(f.filename == '' for f in files):
            flash('No folder selected', 'danger')
            return redirect(request.url)
        
        uploaded_count = 0
        folder_name = ""
        
        for file in files:
            if file.filename == '':
                continue
            
            # Browser sends path like "MyFolder/subfolder/file.txt"
            # Extract folder name from first file
            if not folder_name:
                folder_name = file.filename.split('/')[0].split('\\')[0]
            
            # Sanitize each part of the path
            parts = file.filename.replace('\\', '/').split('/')
            safe_parts = [secure_filename(p) for p in parts if secure_filename(p)]
            
            if not safe_parts:
                continue
            
            relative_path = os.path.join(*safe_parts)
            dest_path = safe_path_join(app.config['UPLOAD_FOLDER'], relative_path)
            
            if dest_path:
                # Create subdirectories if needed
                os.makedirs(os.path.dirname(dest_path), exist_ok=True)
                file.save(dest_path)
                uploaded_count += 1
        
        flash(f'Folder "{folder_name}" uploaded! {uploaded_count} items added.', 'success')
        return redirect(url_for('upload_folder_page'))
    
    return render_template('upload_folder.html')

# ==================== DOWNLOAD ====================

@app.route('/download')
def download_menu():
    return render_template('download_menu.html')

@app.route('/download/file')
def download_file_page():
    files = get_dir_contents(app.config['UPLOAD_FOLDER'])
    files = [f for f in files if not f['is_dir']]
    return render_template('download_file.html', files=files)

@app.route('/download/folder')
def download_folder_page():
    folders = get_dir_contents(app.config['UPLOAD_FOLDER'])
    folders = [f for f in folders if f['is_dir']]
    return render_template('download_folder.html', folders=folders)

@app.route('/download-file/<path:filename>')
def download_file(filename):
    safe_path = safe_path_join(app.config['UPLOAD_FOLDER'], filename)
    if safe_path and os.path.isfile(safe_path):
        return send_file(safe_path, as_attachment=True)
    flash('File not found', 'danger')
    return redirect(url_for('download_file_page'))

@app.route('/download-folder/<path:foldername>')
def download_folder(foldername):
    safe_path = safe_path_join(app.config['UPLOAD_FOLDER'], foldername)
    
    if not safe_path or not os.path.isdir(safe_path):
        flash('Folder not found', 'danger')
        return redirect(url_for('download_folder_page'))

    memory_file = io.BytesIO()
    with zipfile.ZipFile(memory_file, 'w', zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(safe_path):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, os.path.dirname(safe_path))
                zf.write(file_path, arcname)
    
    memory_file.seek(0)
    return send_file(
        memory_file,
        mimetype='application/zip',
        as_attachment=True,
        download_name=f"{os.path.basename(safe_path)}.zip"
    )

# ==================== API ====================

@app.route('/api/upload/file', methods=['POST'])
def api_upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No filename'}), 400
    
    filename = secure_filename(file.filename)
    dest_path = safe_path_join(app.config['UPLOAD_FOLDER'], filename)
    
    if dest_path:
        file.save(dest_path)
        return jsonify({'success': True, 'filename': filename})
    
    return jsonify({'error': 'Invalid path'}), 400

@app.route('/api/upload/folder', methods=['POST'])
def api_upload_folder():
    files = request.files.getlist('folder_files')
    
    if not files or all(f.filename == '' for f in files):
        return jsonify({'error': 'No files'}), 400
    
    uploaded_count = 0
    folder_name = ""
    
    for file in files:
        if file.filename == '':
            continue
        
        if not folder_name:
            folder_name = file.filename.split('/')[0].split('\\')[0]
        
        parts = file.filename.replace('\\', '/').split('/')
        safe_parts = [secure_filename(p) for p in parts if secure_filename(p)]
        
        if not safe_parts:
            continue
        
        relative_path = os.path.join(*safe_parts)
        dest_path = safe_path_join(app.config['UPLOAD_FOLDER'], relative_path)
        
        if dest_path:
            os.makedirs(os.path.dirname(dest_path), exist_ok=True)
            file.save(dest_path)
            uploaded_count += 1
    
    return jsonify({'success': True, 'count': uploaded_count, 'folder': folder_name})

if __name__ == '__main__':
    print(f"=== Public Folder: {PUBLIC_FOLDER} ===")
    print(f"=== Access: http://<YOUR_IP>:5000 ===")
    app.run(host='0.0.0.0', port=5000, debug=True)
