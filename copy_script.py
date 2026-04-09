import os
import shutil

src = r"c:\Users\jason\Documents\Garten Welt"
dst = r"C:\Users\jason\Desktop\GartenWelt_GitHub"

# Folders to completely skip
EXCLUDE_DIRS = {'node_modules', 'venv', 'dist', '.git', '__pycache__'}
# Files to skip
EXCLUDE_FILES = {'garden.db', 'package-lock.json'}

if not os.path.exists(dst):
    os.makedirs(dst)

for root, dirs, files in os.walk(src):
    # Filter directories in-place for recursion
    dirs[:] = [d for d in dirs if d not in EXCLUDE_DIRS]
    
    # Calculate relative path from src to root
    rel_path = os.path.relpath(root, src)
    dest_dir = os.path.join(dst, rel_path)
    
    if not os.path.exists(dest_dir):
        os.makedirs(dest_dir)
        
    for file in files:
        if file not in EXCLUDE_FILES:
            shutil.copy2(os.path.join(root, file), os.path.join(dest_dir, file))

print(f"Export Success: {dst}")
