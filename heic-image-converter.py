#importing PIL, os, and tkinter modules
from PIL import Image
from pillow_heif import register_heif_opener
register_heif_opener()
import os
import tkinter as tk
from tkinter import filedialog, messagebox

#prepping file picker
root = tk.Tk()
root.withdraw()



#file picker and user interface message
messagebox.showinfo('Step 1','Please select the folder containing your images')
folder = filedialog.askdirectory(title = "Select your folder")


if not folder:
    messagebox.showerror("Error",'No folder selected. Please select a folder and try again')
    exit()
    
messagebox.showinfo('Step 2', 'Now select where you want the converted files to be saved')
output_folder = filedialog.askdirectory(title = "Select your folder")
if not output_folder:
    messagebox.showerror("Error",'No folder selected. Please select a folder and try again')
    exit()

#HEIC filter
#variable contaning all the files in folder
files = [f for f in os.listdir(folder) if f.lower().endswith(('.heic', '.heif'))]

#asks user for choice image jpeg or png
choice = messagebox.askquestion("Format", "Click Yes for JPEG, No for PNG")
if choice == 'yes':
    choice = 'jpeg'
else:
    choice = 'png'
    
#converts all the png files and moves them to a new folder
count = 0
if choice == 'png':
    for filename in files:
        try:
            full_path = os.path.join(folder, filename)
            img = Image.open(full_path)
            name, ext = os.path.splitext(filename)
            new_path = os.path.join(output_folder, name + '.png')
            img.save(new_path, 'PNG')
            print(new_path)
            count += 1
        except Exception as e:
            print(f"Skipped {filename}: {e}")

#converts all the jpeg files and moves them to a new folder
elif choice == 'jpeg':
    for filename in files:
        try:
            full_path = os.path.join(folder, filename)
            img = Image.open(full_path)
            img = img.convert("RGB")
            name, ext = os.path.splitext(filename)
            new_path = os.path.join(output_folder, name + '.jpeg')
            img.save(new_path,'JPEG')
            print(new_path)
            count += 1
        except Exception as e:
            print(f"Skipped {filename}: {e}")

        


#completion message and exit
if choice == 'png' or choice == 'jpeg':
    messagebox.showinfo('Finished', f'{count} files converted successfully')
