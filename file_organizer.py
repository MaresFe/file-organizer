"""
File Organizer - Automatic File Organization Tool
Organizes files in a directory by their extensions into categorized folders.
"""

import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
import threading


class FileOrganizer:
    def __init__(self):
        # File categories with their extensions
        self.categories = {
            'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.ico', '.webp'],
            'Documents': ['.pdf', '.doc', '.docx', '.txt', '.xlsx', '.xls', '.ppt', '.pptx', '.odt'],
            'Videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv', '.flv', '.webm'],
            'Audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a'],
            'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
            'Programs': ['.exe', '.msi', '.dmg', '.pkg', '.deb', '.rpm'],
            'Code': ['.py', '.js', '.html', '.css', '.java', '.cpp', '.c', '.php', '.rb', '.go'],
            'Others': []  # Files that don't match any category
        }
        
    def organize_files(self, source_path, progress_callback=None):
        """
        Organize files in the source directory into categorized folders
        """
        try:
            source_path = Path(source_path)
            
            if not source_path.exists() or not source_path.is_dir():
                return False, "Invalid directory path"
            
            # Get all files in the directory
            files = [f for f in source_path.iterdir() if f.is_file()]
            total_files = len(files)
            
            if total_files == 0:
                return False, "No files found in the directory"
            
            moved_count = 0
            
            # Process each file
            for index, file_path in enumerate(files):
                if progress_callback:
                    progress = int((index + 1) / total_files * 100)
                    progress_callback(progress, f"Processing: {file_path.name}")
                
                # Get file extension
                extension = file_path.suffix.lower()
                
                # Find the category for this file
                category = self._get_category(extension)
                
                # Create category folder if it doesn't exist
                category_path = source_path / category
                category_path.mkdir(exist_ok=True)
                
                # Move file to category folder
                destination = category_path / file_path.name
                
                # Handle duplicate filenames
                counter = 1
                while destination.exists():
                    stem = file_path.stem
                    destination = category_path / f"{stem}_{counter}{extension}"
                    counter += 1
                
                try:
                    shutil.move(str(file_path), str(destination))
                    moved_count += 1
                except Exception as e:
                    print(f"Error moving {file_path.name}: {str(e)}")
                    continue
            
            return True, f"Successfully organized {moved_count} files!"
            
        except Exception as e:
            return False, f"Error: {str(e)}"
    
    def _get_category(self, extension):
        """
        Determine which category a file belongs to based on its extension
        """
        for category, extensions in self.categories.items():
            if extension in extensions:
                return category
        return 'Others'


class FileOrganizerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("File Organizer - Organize Your Files")
        self.root.geometry("600x450")
        self.root.resizable(False, False)
        
        # Set icon and styling
        self.root.configure(bg='#f0f0f0')
        
        self.organizer = FileOrganizer()
        self.selected_path = None
        
        self.create_widgets()
        
    def create_widgets(self):
        # Title
        title_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        title_frame.pack(fill='x')
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame, 
            text="📁 File Organizer",
            font=('Arial', 24, 'bold'),
            bg='#2c3e50',
            fg='white'
        )
        title_label.pack(pady=20)
        
        # Main container
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Description
        description = tk.Label(
            main_frame,
            text="Automatically organize your files into categorized folders\nby their file types!",
            font=('Arial', 11),
            bg='#f0f0f0',
            fg='#555',
            justify='center'
        )
        description.pack(pady=(0, 20))
        
        # Path selection frame
        path_frame = tk.Frame(main_frame, bg='#f0f0f0')
        path_frame.pack(fill='x', pady=10)
        
        self.path_label = tk.Label(
            path_frame,
            text="No folder selected",
            font=('Arial', 10),
            bg='white',
            fg='#666',
            relief='solid',
            borderwidth=1,
            padx=10,
            pady=8
        )
        self.path_label.pack(side='left', fill='x', expand=True)
        
        browse_btn = tk.Button(
            path_frame,
            text="Browse",
            command=self.browse_folder,
            font=('Arial', 10, 'bold'),
            bg='#3498db',
            fg='white',
            relief='flat',
            padx=20,
            pady=8,
            cursor='hand2'
        )
        browse_btn.pack(side='left', padx=(10, 0))
        
        # Categories info
        info_frame = tk.LabelFrame(
            main_frame,
            text="File Categories",
            font=('Arial', 10, 'bold'),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        info_frame.pack(fill='both', expand=True, pady=20)
        
        categories_text = """
        📷 Images: jpg, png, gif, svg, etc.
        📄 Documents: pdf, docx, xlsx, txt, etc.
        🎥 Videos: mp4, avi, mkv, mov, etc.
        🎵 Audio: mp3, wav, flac, aac, etc.
        📦 Archives: zip, rar, 7z, tar, etc.
        💻 Programs: exe, msi, dmg, etc.
        </> Code: py, js, html, css, java, etc.
        """
        
        categories_label = tk.Label(
            info_frame,
            text=categories_text,
            font=('Arial', 9),
            bg='#f0f0f0',
            fg='#555',
            justify='left'
        )
        categories_label.pack(padx=20, pady=10)
        
        # Progress bar
        self.progress = ttk.Progressbar(
            main_frame,
            mode='determinate',
            length=400
        )
        self.progress.pack(pady=10)
        
        self.progress_label = tk.Label(
            main_frame,
            text="",
            font=('Arial', 9),
            bg='#f0f0f0',
            fg='#666'
        )
        self.progress_label.pack()
        
        # Organize button
        self.organize_btn = tk.Button(
            main_frame,
            text="🚀 Organize Files",
            command=self.organize_files,
            font=('Arial', 12, 'bold'),
            bg='#27ae60',
            fg='white',
            relief='flat',
            padx=30,
            pady=12,
            cursor='hand2',
            state='disabled'
        )
        self.organize_btn.pack(pady=(10, 0))
        
    def browse_folder(self):
        folder = filedialog.askdirectory(title="Select Folder to Organize")
        if folder:
            self.selected_path = folder
            # Truncate path if too long
            display_path = folder if len(folder) < 50 else "..." + folder[-47:]
            self.path_label.config(text=display_path, fg='#2c3e50')
            self.organize_btn.config(state='normal')
    
    def update_progress(self, value, text):
        self.progress['value'] = value
        self.progress_label.config(text=text)
        self.root.update_idletasks()
    
    def organize_files(self):
        if not self.selected_path:
            messagebox.showerror("Error", "Please select a folder first!")
            return
        
        # Confirm action
        result = messagebox.askyesno(
            "Confirm",
            f"This will organize all files in:\n{self.selected_path}\n\nContinue?"
        )
        
        if not result:
            return
        
        # Disable button during processing
        self.organize_btn.config(state='disabled')
        self.progress['value'] = 0
        
        def run_organization():
            success, message = self.organizer.organize_files(
                self.selected_path,
                progress_callback=self.update_progress
            )
            
            # Re-enable button
            self.organize_btn.config(state='normal')
            self.progress['value'] = 0
            self.progress_label.config(text="")
            
            if success:
                messagebox.showinfo("Success", message)
            else:
                messagebox.showerror("Error", message)
        
        # Run in separate thread to keep GUI responsive
        thread = threading.Thread(target=run_organization)
        thread.daemon = True
        thread.start()


def main():
    root = tk.Tk()
    app = FileOrganizerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
