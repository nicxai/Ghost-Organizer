# 📂 Ghost Organizer
**Automated File Management for Windows**

## 🛠️ Configuration (config.ini)
If you are using a `config.ini` file, list your folders separated by commas. You can use Windows environment variables like `%%USERPROFILE%%` to avoid hardcoding your username.

### Example config.ini:
[SETTINGS]
FoldersToOrganize = %%USERPROFILE%%\Downloads, %%USERPROFILE%%\Desktop\Unorganized

## ⚙️ Automation (Task Scheduler)
1. Open **Task Scheduler** > **Create Basic Task**.
2. **Trigger:** "When I log on."
3. **Action:** "Start a Program."
4. **Program/script:** C:\Path\To\Python\pythonw.exe
5. **Add arguments:** "C:\Path\To\YourScript\organizer.py"
6. **Start in:** C:\Path\To\YourScript\

## 📂 Sorting Logic
| Extension Group | Destination Folder |
| :--- | :--- |
| Images (.jpg, .png, etc.) | System Pictures |
| Videos (.mp4, .mkv, etc.) | System Videos |
| Code (.py, .js, etc.) | Desktop/Code |
| Archives (.zip, .7z) | Desktop/Archives |
| Unknowns | Desktop/Other Stuff/{ext} files |

---
*Note: This script is designed for Windows environments and requires Python 3.x.*
"""
