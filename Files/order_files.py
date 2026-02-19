import os
import shutil

def main(): 
    #Route where the files are located
    route= '/home/memz/Repos/PyAuto/Files/examples' # This script can be modify to be used in any folder, just change the route variable to the desired path

    #Create folders for each type of file if not exist already
    # 1. Iterate through everything in the folder
    for filename in os.listdir(route):
        file_path = os.path.join(route, filename)

        # Skip if it's a directory (we don't want to move our sorting folders!)
        if os.path.isdir(file_path):
            continue

        # 2. Extract the extension (e.g., '.txt', '.pdf')
        name, extension = os.path.splitext(filename)
        
        # Remove the dot and capitalize for a cleaner folder name (e.g., 'TXT_Files')
        ext_name = extension[1:].upper() if extension else "No_Extension"
        folder_name = f"{ext_name}_Files"
        folder_path = os.path.join(route, folder_name)

        # 3. Create folder if it doesn't exist
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)

        # 4. Move the file
        shutil.move(file_path, os.path.join(folder_path, filename))
        print(f"Moved: {filename} -> {folder_name}/")

        #Challange: Make a graphical interface where the user can choose the route and the file extentions to sort, and then execute the sorting process with a button click


if __name__ == "__main__":
    main()
