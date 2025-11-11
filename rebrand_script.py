import os
import re

# Define the rebranding directory
base_dir = "/home/ubuntu/smart-attendance-rebranded"

# Define color replacements
color_replacements = {
    '#1E40AF': '#2563EB',  # Standardize to primary blue
    '#3B82F6': '#2563EB',  # Standardize to primary blue
    'text-emerald-400': 'text-[#10B981]',  # Use our secondary green
    'bg-blue-200': 'bg-blue-100',
    'text-blue-800': 'text-[#2563EB]',
}

# Brand name replacements
brand_replacements = {
    'Smart Attendance App': 'Smart Attendance',
}

def update_file_content(file_path):
    """Update file content with rebranding changes"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Apply brand name replacements
        for old_brand, new_brand in brand_replacements.items():
            content = content.replace(old_brand, new_brand)
        
        # Apply color replacements
        for old_color, new_color in color_replacements.items():
            content = content.replace(old_color, new_color)
        
        # Only write if content changed
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✓ Updated: {file_path}")
            return True
        return False
    except Exception as e:
        print(f"✗ Error updating {file_path}: {e}")
        return False

def process_directory(directory):
    """Process all files in directory"""
    updated_files = []
    
    for root, dirs, files in os.walk(directory):
        # Skip node_modules and other irrelevant directories
        dirs[:] = [d for d in dirs if d not in ['node_modules', 'dist', 'build', '__pycache__', '.git']]
        
        for file in files:
            # Process relevant file types
            if file.endswith(('.jsx', '.js', '.css', '.html', '.md', '.json', '.py')):
                file_path = os.path.join(root, file)
                if update_file_content(file_path):
                    updated_files.append(file_path)
    
    return updated_files

# Process all directories
print("Starting rebranding process...")
print("=" * 60)

facefrontend_dir = os.path.join(base_dir, 'facefrontend')
server_dir = os.path.join(base_dir, 'server')
python_api_dir = os.path.join(base_dir, 'python-face-api')

updated_files = []
updated_files.extend(process_directory(facefrontend_dir))
updated_files.extend(process_directory(server_dir))
updated_files.extend(process_directory(python_api_dir))

print("=" * 60)
print(f"\n✅ Rebranding complete! Updated {len(updated_files)} files.")
