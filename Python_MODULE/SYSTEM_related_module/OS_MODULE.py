"""
🟢 os Module Kya Hai?
- os module Python me operating system ke saath interact karne ke liye use hota hai.
- Iske through hum files, folders, environment variables, paths, aur system commands ko control kar sakte hain.

"""
# 1. Current Working Directory (CWD)
import os

# Current working directory dekhna
print("Current Directory:", os.getcwd())


# 👉 Output me tumhe bata dega ki Python script kis folder se run ho rahi hai.

# 🔹 2. Directory Change karna
import os

# Directory change karna (folder me jana)
os.chdir("C:/Users/Ritik/Desktop")
print("New Directory:", os.getcwd())

# 
# 👉 Ye tumhe ek naya folder set karne dega jahan tum kaam karna chahte ho.

# 🔹 3. Naya Folder (Directory) Banana
import os

# Ek naya folder banana
os.mkdir("TestFolder")

# Multiple nested folders banana ek saath
os.makedirs("ParentFolder/ChildFolder")


# 👉 Agar tumhe ek naya folder banana ho to mkdir(), aur ek ke andar ek folder banana ho to makedirs() use karte hain.

# 🔹 4. Files aur Folders List karna
import os

# Current folder me files/folders ki list
print(os.listdir())

# Kisi specific folder ki list
print(os.listdir("C:/Users/Ritik/Documents"))


# 👉 Ye tumhe saari files aur subfolders dikhata hai.

# 🔹 5. File aur Folder Delete karna
import os

# Ek empty folder delete karna
os.rmdir("TestFolder")

# File delete karna
os.remove("old_file.txt")

# Nested folder structure delete karna
os.removedirs("ParentFolder/ChildFolder")


# 👉 remove() sirf file ke liye, aur rmdir() sirf empty folders ke liye use hota hai.

# 🔹 6. Rename karna
import os

# File rename karna
os.rename("old_file.txt", "new_file.txt")

# Folder rename karna
os.rename("OldFolder", "NewFolder")

# 🔹 7. Path Handling (os.path)
import os

path = "C:/Users/Ritik/Desktop/example.txt"

print("File exists?", os.path.exists(path))  # True/False
print("Is it a file?", os.path.isfile(path))
print("Is it a directory?", os.path.isdir(path))
print("Base name:", os.path.basename(path))  # File ka naam
print("Directory name:", os.path.dirname(path))  # Folder ka naam
print("Absolute Path:", os.path.abspath("example.txt"))

# 🔹 8. Environment Variables
import os

# System ke environment variables access karna
print("PATH Variable:", os.environ.get("PATH"))

# Apna custom variable set karna
os.environ["MY_VAR"] = "HelloRitik"
print("Custom Variable:", os.environ.get("MY_VAR"))

# 🔹 9. System Command Execute karna
import os

# Windows/Linux command execute karna
os.system("echo Hello from OS module")

# Windows me dir command
os.system("dir")
# Linux/Mac me ls command
# os.system("ls")

# 📝 Summary (Easy Hinglish)

#  os.getcwd() → current directory check karne ke liye
#  os.chdir() → directory change karne ke liye
#  os.mkdir() / os.makedirs() → folder banane ke liye
#  os.listdir() → files/folders ki list nikalne ke liye
#  os.remove() / os.rmdir() → file/folder delete karne ke liye
#  os.rename() → file/folder rename karne ke liye
#  os.path → path check karna, absolute path lena
#  os.environ → system variables access karna
#  os.system() → direct system commands run karna


# ---------------------------------------------
# 🟢 Mini File Manager using os
# ---------------------------------------------

import os

def show_menu():
    print("\n===== MINI FILE MANAGER =====")
    print("1. Show Current Directory")
    print("2. Change Directory")
    print("3. List Files/Folders")
    print("4. Create Folder")
    print("5. Delete Folder")
    print("6. Rename File/Folder")
    print("7. Check Path Info")
    print("8. Create File and Write Data")
    print("9. Read File Content")
    print("10. Delete File")
    print("11. Exit")
    print("=============================")


def file_manager():
    while True:
        show_menu()
        choice = input("Enter your choice (1-11): ")

        # 1. Show current directory
        if choice == "1":
            print("📂 Current Directory:", os.getcwd())

        # 2. Change directory
        elif choice == "2":
            path = input("Enter path to change directory: ")
            try:
                os.chdir(path)
                print("✅ Directory changed to:", os.getcwd())
            except FileNotFoundError:
                print("❌ Directory not found!")

        # 3. List files/folders
        elif choice == "3":
            print("📑 Files and Folders:", os.listdir())

        # 4. Create folder
        elif choice == "4":
            folder = input("Enter folder name to create: ")
            try:
                os.mkdir(folder)
                print(f"✅ Folder '{folder}' created")
            except FileExistsError:
                print("❌ Folder already exists!")

        # 5. Delete folder
        elif choice == "5":
            folder = input("Enter folder name to delete: ")
            try:
                os.rmdir(folder)
                print(f"🗑️ Folder '{folder}' deleted")
            except FileNotFoundError:
                print("❌ Folder not found!")
            except OSError:
                print("❌ Folder is not empty!")

        # 6. Rename file/folder
        elif choice == "6":
            old = input("Enter old name: ")
            new = input("Enter new name: ")
            try:
                os.rename(old, new)
                print(f"✅ Renamed '{old}' to '{new}'")
            except FileNotFoundError:
                print("❌ File/Folder not found!")

        # 7. Path info
        elif choice == "7":
            path = input("Enter path: ")
            print("🔎 Exists?", os.path.exists(path))
            print("📄 Is File?", os.path.isfile(path))
            print("📁 Is Folder?", os.path.isdir(path))
            print("Base Name:", os.path.basename(path))
            print("Directory Name:", os.path.dirname(path))
            print("Absolute Path:", os.path.abspath(path))

        # 8. Create file and write data
        elif choice == "8":
            filename = input("Enter filename: ")
            data = input("Enter text to write: ")
            with open(filename, "w", encoding="utf-8") as f:
                f.write(data)
            print(f"✅ File '{filename}' created and data written")

        # 9. Read file content
        elif choice == "9":
            filename = input("Enter filename to read: ")
            try:
                with open(filename, "r", encoding="utf-8") as f:
                    print("📖 File Content:\n", f.read())
            except FileNotFoundError:
                print("❌ File not found!")

        # 10. Delete file
        elif choice == "10":
            filename = input("Enter filename to delete: ")
            try:
                os.remove(filename)
                print(f"🗑️ File '{filename}' deleted")
            except FileNotFoundError:
                print("❌ File not found!")

        # 11. Exit
        elif choice == "11":
            print("👋 Exiting File Manager. Goodbye!")
            break

        else:
            print("❌ Invalid choice, try again!")


if __name__ == "__main__":
    file_manager()

"""
if __name__ == "__main__":
    file_manager()

1. __name__ kya hai?
Har Python file ke andar ek special variable hota hai __name__.
Agar file direct run kar rahe ho → __name__ = "__main__" hota hai.
Agar file ko import kar rahe ho dusri file me → __name__ = "filename" hota hai.

2. if __name__ == "__main__": ka matlab
Ye check karta hai ki file direct run ho rahi hai ya import hui hai.
Agar direct run ho rahi hai → jo code andar likha hai wo execute hoga.
Agar import hui hai → wo code nahi chalega, sirf functions/classes use kar sakte ho.

3. file_manager() kya kar raha hai?
Yaha pe file_manager ek function hoga jo upar code me define kiya gaya hoga.
Is condition ke andar likhne ka matlab:
Ye function sirf tab chalega jab tum file ko direct run karoge, import karne pe nahi chalega, manually call karna padega.

"""