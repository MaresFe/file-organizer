# 📁 File Organizer

A simple and user-friendly desktop application that automatically organizes files in a directory by their types into categorized folders.

![Python Version](https://img.shields.io/badge/python-3.6+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## ✨ Features

- **Automatic Organization**: Sorts files into predefined categories based on file extensions
- **User-Friendly GUI**: Easy-to-use graphical interface built with Tkinter
- **Multiple Categories**: Organizes files into 7 main categories:
  - 📷 Images (jpg, png, gif, svg, etc.)
  - 📄 Documents (pdf, docx, xlsx, txt, etc.)
  - 🎥 Videos (mp4, avi, mkv, mov, etc.)
  - 🎵 Audio (mp3, wav, flac, aac, etc.)
  - 📦 Archives (zip, rar, 7z, tar, etc.)
  - 💻 Programs (exe, msi, dmg, etc.)
  - </> Code (py, js, html, css, java, etc.)
- **Progress Tracking**: Real-time progress bar showing organization status
- **Duplicate Handling**: Automatically handles files with duplicate names
- **Safe Operation**: Confirms action before organizing files

## 🚀 Getting Started

### Prerequisites

- Python 3.6 or higher
- No external dependencies required (uses Python standard library)

### Installation

1. Clone this repository:
```bash
git clone https://github.com/yourusername/file-organizer.git
cd file-organizer
```

2. Run the application:
```bash
python file_organizer.py
```

That's it! No additional installations needed.

## 📖 How to Use

1. **Launch the Application**
   - Run `python file_organizer.py`
   - The GUI window will open

2. **Select a Folder**
   - Click the "Browse" button
   - Choose the folder you want to organize

3. **Organize Files**
   - Click "🚀 Organize Files" button
   - Confirm the action
   - Watch as your files are automatically organized!

4. **Check Results**
   - Open your selected folder
   - You'll see new folders created for each category
   - All files are now organized by type

## 📸 Screenshots

### Main Interface
The application features a clean, modern interface with easy navigation.

### Before & After
- **Before**: Messy folder with mixed file types
- **After**: Organized folders by category

## 🛠️ Technical Details

### File Categories

The application categorizes files based on their extensions:

| Category | Extensions |
|----------|-----------|
| Images | .jpg, .jpeg, .png, .gif, .bmp, .svg, .ico, .webp |
| Documents | .pdf, .doc, .docx, .txt, .xlsx, .xls, .ppt, .pptx, .odt |
| Videos | .mp4, .avi, .mkv, .mov, .wmv, .flv, .webm |
| Audio | .mp3, .wav, .flac, .aac, .ogg, .wma, .m4a |
| Archives | .zip, .rar, .7z, .tar, .gz, .bz2 |
| Programs | .exe, .msi, .dmg, .pkg, .deb, .rpm |
| Code | .py, .js, .html, .css, .java, .cpp, .c, .php, .rb, .go |
| Others | All other file types |

### How It Works

1. User selects a directory
2. Application scans all files in the directory
3. For each file:
   - Identifies the file extension
   - Determines the appropriate category
   - Creates category folder if it doesn't exist
   - Moves the file to the category folder
   - Handles duplicate names by adding a counter
4. Displays progress and completion message

## 🤝 Contributing

Contributions are welcome! Here are some ways you can contribute:

- Add new file categories
- Improve the GUI design
- Add more features (undo functionality, custom categories, etc.)
- Fix bugs
- Improve documentation

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

Your Name
- GitHub: [@yourusername](https://github.com/yourusername)

## 🙏 Acknowledgments

- Built with Python's Tkinter library
- Inspired by the need for better file organization

## 🐛 Known Issues

- None at the moment

## 📮 Future Enhancements

- [ ] Undo functionality
- [ ] Custom category creation
- [ ] Scheduled automatic organization
- [ ] File preview before organizing
- [ ] Support for organizing by date/size
- [ ] Dark mode

---

⭐ If you find this project useful, please consider giving it a star on GitHub!
