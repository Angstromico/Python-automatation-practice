import os
import shutil
from datetime import datetime

def get_valid_folder_path():
    """Ask user for folder path and validate it exists."""
    while True:
        folder_path = input("Enter the path of the folder you want to organize: ").strip()
        
        # Remove quotes if user added them
        if folder_path.startswith('"') and folder_path.endswith('"'):
            folder_path = folder_path[1:-1]
        elif folder_path.startswith("'") and folder_path.endswith("'"):
            folder_path = folder_path[1:-1]
        
        if not os.path.exists(folder_path):
            print(f"Error: The path '{folder_path}' does not exist.")
            print("Please try again with a valid path.")
            continue
        
        if not os.path.isdir(folder_path):
            print(f"Error: '{folder_path}' is not a directory.")
            print("Please try again with a directory path.")
            continue
            
        return folder_path

def create_ordered_files_structure(source_path):
    """Create the ordered_files directory structure."""
    # Get the original folder name
    original_folder_name = os.path.basename(os.path.normpath(source_path))
    
    # Create ordered_files directory if it doesn't exist
    ordered_files_dir = os.path.join(os.path.dirname(source_path), "ordered_files")
    if not os.path.exists(ordered_files_dir):
        os.makedirs(ordered_files_dir)
    
    # Create the destination folder with same name as original
    destination_folder = os.path.join(ordered_files_dir, original_folder_name)
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)
    
    return destination_folder

def organize_files(source_folder, destination_folder):
    """Organize files by format and create log."""
    log_entries = []
    files_moved = 0
    
    # Get all files in the source folder
    for filename in os.listdir(source_folder):
        file_path = os.path.join(source_folder, filename)
        
        # Skip if it's a directory
        if os.path.isdir(file_path):
            continue
        
        # Extract the extension
        name, extension = os.path.splitext(filename)
        
        # Remove the dot and capitalize for a cleaner folder name
        ext_name = extension[1:].upper() if extension else "No_Extension"
        folder_name = f"{ext_name}_Files"
        folder_path = os.path.join(destination_folder, folder_name)
        
        # Create folder if it doesn't exist
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
        
        # Copy the file to the organized location
        destination_file_path = os.path.join(folder_path, filename)
        shutil.copy2(file_path, destination_file_path)
        
        # Create log entry
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"Moved: {filename} -> {folder_name}/{filename} | Time: {timestamp}"
        log_entries.append(log_entry)
        files_moved += 1
        
        print(f"Organized: {filename} -> {folder_name}")
    
    return log_entries, files_moved

def create_log_file(log_entries, destination_folder, source_folder):
    """Create a log file with all the movement information."""
    log_file_path = os.path.join(destination_folder, "organization_log.txt")
    
    with open(log_file_path, "w", encoding="utf-8") as log_file:
        log_file.write(f"File Organization Log\n")
        log_file.write(f"=" * 50 + "\n")
        log_file.write(f"Source Folder: {source_folder}\n")
        log_file.write(f"Destination Folder: {destination_folder}\n")
        log_file.write(f"Organization Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        log_file.write(f"Total Files Organized: {len(log_entries)}\n")
        log_file.write("=" * 50 + "\n\n")
        
        for entry in log_entries:
            log_file.write(entry + "\n")
    
    return log_file_path

def main():
    print("=== File Organizer ===")
    print("This tool will organize files by their format/extension.")
    print("Files will be copied to an 'ordered_files' directory structure.\n")
    
    # Get valid folder path from user
    source_folder = get_valid_folder_path()
    
    print(f"\nOrganizing files in: {source_folder}")
    
    # Create the ordered_files structure
    destination_folder = create_ordered_files_structure(source_folder)
    
    # Organize the files
    log_entries, files_moved = organize_files(source_folder, destination_folder)
    
    # Create log file
    log_file_path = create_log_file(log_entries, destination_folder, source_folder)
    
    # Print summary
    print(f"\n=== Organization Complete ===")
    print(f"Files organized: {files_moved}")
    print(f"Destination: {destination_folder}")
    print(f"Log file created: {log_file_path}")
    
    if files_moved == 0:
        print("No files were found to organize.")
    else:
        print("\nFiles have been organized by format in subfolders.")

if __name__ == "__main__":
    main()
