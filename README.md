# Jarvis AI Personal Assistant

A comprehensive AI personal assistant for Windows with voice recognition, web browsing, file management, and system control capabilities.

## Features

### 🎤 Voice Recognition & Speech
- **Voice Commands**: Speak naturally to control your computer
- **Text-to-Speech**: Jarvis responds with voice feedback
- **Voice Activation**: Toggle listening mode on/off
- **Command History**: Track all your interactions

### 🌐 Web Browsing
- **Edge Browser Integration**: Open websites in Microsoft Edge
- **Private Mode**: Open websites in incognito/inprivate mode
- **Favorite Websites**: Quick access to your most-used sites
- **Voice Commands**: "Open cursor", "Open claude in private mode"

### 📁 File Management
- **File Search**: Search for files across your D: drive and other directories
- **File Opening**: Open files with default applications
- **File Dialog**: Manual file selection interface
- **Quick Access**: Find and open files instantly

### 💻 System Control
- **Screenshots**: Take full-screen or region screenshots
- **System Information**: Get detailed system specs and performance
- **Time & Date**: Get current time and date information
- **Process Management**: View and control running processes
- **Volume Control**: Adjust system volume with voice commands
- **Brightness Control**: Adjust screen brightness
- **Computer Control**: Lock, shutdown, or restart your computer

### 🔧 Advanced Features
- **Weather Information**: Get current weather (requires API key)
- **News Headlines**: Get latest news (requires API key)
- **Screen Recording**: Record your screen for specified duration
- **Battery Information**: Monitor laptop battery status
- **Network Information**: View network usage and IP addresses
- **Reminders**: Set timed reminders with notifications
- **Clipboard Management**: Copy and paste content
- **Application Launcher**: Open Windows applications

## Installation

### Prerequisites
- Windows 10/11
- Python 3.7 or higher
- Microphone for voice recognition
- Speakers for voice feedback

### Setup Instructions

1. **Clone or download the project**
   ```bash
   cd Jarvis_AI.py
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install additional dependencies (if needed)**
   ```bash
   # For volume control
   pip install pycaw comtypes
   
   # For brightness control
   pip install screen-brightness-control
   
   # For notifications
   pip install win10toast
   
   # For clipboard management
   pip install pyperclip
   
   # For screen recording
   pip install opencv-python
   ```

4. **Configure API Keys (Optional)**
   - Get a free API key from [OpenWeatherMap](https://openweathermap.org/api)
   - Get a free API key from [News API](https://newsapi.org/)
   - Add them to the `enhanced_features.py` file

5. **Run Jarvis**
   ```bash
   python main.py
   ```

## Usage

### Voice Commands

#### Web Browsing
- "Open cursor" - Opens Cursor website
- "Open claude" - Opens Claude AI website
- "Open claude in private mode" - Opens Claude in incognito mode
- "Open github" - Opens GitHub
- "Open youtube" - Opens YouTube

#### File Operations
- "Find document" - Searches for files containing "document"
- "Search for report" - Searches for files containing "report"
- "Open file" - Opens file selection dialog

#### System Commands
- "Take screenshot" - Captures screen
- "System information" - Shows system details
- "What time is it" - Gets current time
- "What's the date" - Gets current date
- "Volume up" - Increases volume
- "Volume down" - Decreases volume
- "Mute" - Mutes/unmutes system

#### Control Commands
- "Stop listening" - Stops voice recognition
- "Exit" or "Quit" - Closes Jarvis

### Text Commands
You can also type commands in the text input field and press Enter.

### Quick Actions
Use the quick action buttons for common tasks:
- Open Cursor
- Open Claude
- Screenshot
- System Info
- File Search
- Time
- Date

## Configuration

### Settings File
The assistant creates a `jarvis_settings.json` file with your preferences:

```json
{
    "voice_enabled": true,
    "auto_listen": false,
    "search_paths": ["D:\\"],
    "favorite_websites": {
        "cursor": "https://cursor.sh",
        "claude": "https://claude.ai",
        "github": "https://github.com",
        "stackoverflow": "https://stackoverflow.com",
        "youtube": "https://youtube.com"
    }
}
```

### Customizing Websites
Add your own favorite websites to the settings file:

```json
{
    "favorite_websites": {
        "mywebsite": "https://mywebsite.com",
        "work": "https://work-portal.com"
    }
}
```

### Search Paths
Modify the search paths to include your preferred directories:

```json
{
    "search_paths": ["D:\\", "C:\\Users\\YourName\\Documents", "C:\\Projects"]
}
```

## Advanced Features

### Enhanced Features Module
The `enhanced_features.py` module provides additional capabilities:

- **Weather API**: Get real-time weather information
- **News API**: Get latest news headlines
- **Screen Recording**: Record your screen
- **Process Management**: Kill processes, view system performance
- **Network Monitoring**: Track network usage
- **Battery Monitoring**: Monitor laptop battery
- **Reminders**: Set timed notifications
- **Application Launcher**: Open Windows apps

### API Configuration
To use weather and news features, add your API keys:

```python
# In enhanced_features.py
self.weather_api_key = "your_openweathermap_api_key"
self.news_api_key = "your_news_api_key"
```

## Troubleshooting

### Common Issues

1. **Microphone not working**
   - Check microphone permissions in Windows settings
   - Ensure microphone is set as default input device
   - Try running as administrator

2. **Speech recognition errors**
   - Check internet connection (required for Google Speech Recognition)
   - Ensure microphone is working properly
   - Try adjusting microphone sensitivity

3. **Volume control not working**
   - Install pycaw: `pip install pycaw comtypes`
   - Ensure audio drivers are up to date

4. **Edge browser not found**
   - Ensure Microsoft Edge is installed
   - Check if Edge is in the default installation path

5. **File search not working**
   - Verify search paths exist
   - Check file permissions
   - Ensure sufficient disk space

### Performance Tips

- Close unnecessary applications for better performance
- Use SSD for faster file searches
- Keep microphone close and in quiet environment
- Update Python packages regularly

## Security Notes

- The assistant only runs locally on your computer
- Voice commands are processed by Google Speech Recognition
- No data is sent to external servers (except for speech recognition)
- API keys for weather/news are optional and only used when configured

## Contributing

Feel free to enhance the assistant with additional features:
- Add new voice commands
- Integrate with more APIs
- Improve the GUI
- Add new system control features

## License

This project is for personal use. Feel free to modify and enhance it for your needs.

## Support

For issues or questions:
1. Check the troubleshooting section
2. Verify all dependencies are installed
3. Check Windows permissions and settings
4. Ensure microphone and speakers are working

---

**Enjoy your personal AI assistant!** 🤖✨ 