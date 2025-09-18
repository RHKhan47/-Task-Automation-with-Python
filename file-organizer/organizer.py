import os
import shutil
import schedule
import time
from datetime import datetime
from pathlib import Path

def get_file_type(file_path):
    """Determine file type based on extension, ignoring hidden/temp files"""
    # Ignore hidden files (starting with .) and temporary files (starting with ~)
    filename = os.path.basename(file_path)
    if filename.startswith('.') or filename.startswith('~'):
        return None
    
    # Get file extension and normalize it
    ext = os.path.splitext(filename)[1].lower()
    
    # Map extensions to categories
    extension_map = {
        '.jpg': 'jpg',
        '.jpeg': 'jpg',
        '.png': 'jpg',  # Grouping images together
        '.gif': 'jpg',
        '.bmp': 'jpg',
        '.pdf': 'pdf',
        '.docx': 'docx',
        '.doc': 'docx'  # Treat .doc as docx type
    }
    
    return extension_map.get(ext, 'other')

def create_folders(base_path, date_folder, file_type):
    """Create necessary folders if they don't exist"""
    target_path = os.path.join(base_path, date_folder, file_type)
    os.makedirs(target_path, exist_ok=True)
    return target_path

def organize_files(source_dir):
    """Main function to organize files in the source directory"""
    print(f"Organizing files in: {source_dir} at {datetime.now()}")
    
    # Get current date for folder naming
    current_date = datetime.now().strftime("%Y-%m-%d")
    
    # Process each file in the source directory
    for filename in os.listdir(source_dir):
        file_path = os.path.join(source_dir, filename)
        
        # Skip directories and process only files
        if os.path.isfile(file_path):
            file_type = get_file_type(file_path)
            
            if file_type:  # Only process known file types
                # Create target folder structure
                target_dir = create_folders(source_dir, current_date, file_type)
                
                # Move file to appropriate folder
                try:
                    shutil.move(file_path, os.path.join(target_dir, filename))
                    print(f"Moved {filename} to {current_date}/{file_type}/")
                except Exception as e:
                    print(f"Error moving {filename}: {str(e)}")
            else:
                print(f"Skipping file: {filename} (hidden/temp/unknown type)")

def main():
    """Main function with scheduling"""
    # Get the directory where the script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    print(f"Starting file organizer in directory: {script_dir}")
    print("Press Ctrl+C to exit")
    
    # Run immediately on startup
    organize_files(script_dir)
    
    # Schedule to run every minute
    schedule.every(1).minutes.do(organize_files, script_dir)
    
    # Keep the script running
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nFile organizer stopped by user")