import os
import sys
import subprocess
import webbrowser
import speech_recognition as sr
import pyttsx3
import threading
import time
import json
import datetime
import psutil
import platform
import requests
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sqlite3
from pathlib import Path
import shutil
import pyautogui

class JarvisAI:
    def __init__(self):
        self.name = "Jarvis"
        self.user = "Sir"
        self.engine = pyttsx3.init()
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.is_listening = False
        self.commands_history = []
        self.settings = self.load_settings()
        self.setup_voice()
        self.setup_database()
        
        # Edge browser paths
        self.edge_path = self.find_edge_browser()
        
        # System info
        self.system_info = self.get_system_info()
        
        # Create GUI
        self.create_gui()
        
    def setup_voice(self):
        """Configure text-to-speech engine"""
        voices = self.engine.getProperty('voices')
        self.engine.setProperty('voice', voices[0].id)
        self.engine.setProperty('rate', 180)
        self.engine.setProperty('volume', 0.9)
        
    def speak(self, text):
        """Convert text to speech"""
        print(f"{self.name}: {text}")
        self.engine.say(text)
        self.engine.runAndWait()
        
    def load_settings(self):
        """Load user settings from JSON file"""
        settings_file = "jarvis_settings.json"
        default_settings = {
            "voice_enabled": True,
            "auto_listen": False,
            "browser_path": "",
            "search_paths": ["D:\\"],
            "favorite_websites": {
                "cursor": "https://cursor.sh",
                "claude": "https://claude.ai",
                "github": "https://github.com",
                "stackoverflow": "https://stackoverflow.com",
                "youtube": "https://youtube.com"
            }
        }
        
        try:
            with open(settings_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            with open(settings_file, 'w') as f:
                json.dump(default_settings, f, indent=4)
            return default_settings
            
    def setup_database(self):
        """Setup SQLite database for command history"""
        self.conn = sqlite3.connect('jarvis_database.db')
        self.cursor = self.conn.cursor()
        
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS command_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                command TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                success BOOLEAN
            )
        ''')
        self.conn.commit()
        
    def find_edge_browser(self):
        """Find Microsoft Edge browser path"""
        possible_paths = [
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
            r"C:\Users\{}\AppData\Local\Microsoft\Edge\Application\msedge.exe".format(os.getenv('USERNAME'))
        ]
        
        for path in possible_paths:
            if os.path.exists(path):
                return path
        return None
        
    def get_system_info(self):
        """Get system information"""
        return {
            "os": platform.system(),
            "os_version": platform.version(),
            "memory": psutil.virtual_memory().total // (1024**3),
            "cpu_count": psutil.cpu_count(),
            "username": os.getenv('USERNAME'),
            "computer_name": os.getenv('COMPUTERNAME')
        }
        
    def create_gui(self):
        """Create the main GUI window"""
        self.root = tk.Tk()
        self.root.title(f"{self.name} AI Assistant")
        self.root.geometry("800x600")
        self.root.configure(bg='#2b2b2b')
        
        # Main frame
        main_frame = tk.Frame(self.root, bg='#2b2b2b')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Title
        title_label = tk.Label(main_frame, text=f"{self.name} AI Assistant", 
                              font=('Arial', 16, 'bold'), fg='#00ff00', bg='#2b2b2b')
        title_label.pack(pady=(0, 20))
        
        # Status frame
        status_frame = tk.Frame(main_frame, bg='#2b2b2b')
        status_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.status_label = tk.Label(status_frame, text="Status: Ready", 
                                   font=('Arial', 10), fg='white', bg='#2b2b2b')
        self.status_label.pack(side=tk.LEFT)
        
        # Control buttons
        button_frame = tk.Frame(main_frame, bg='#2b2b2b')
        button_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.listen_button = tk.Button(button_frame, text="Start Listening", 
                                     command=self.toggle_listening, bg='#4CAF50', fg='white',
                                     font=('Arial', 12, 'bold'), relief=tk.FLAT, padx=20, pady=10)
        self.listen_button.pack(side=tk.LEFT, padx=(0, 10))
        
        self.speak_button = tk.Button(button_frame, text="Speak", 
                                    command=self.speak_test, bg='#2196F3', fg='white',
                                    font=('Arial', 12, 'bold'), relief=tk.FLAT, padx=20, pady=10)
        self.speak_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Text input frame
        input_frame = tk.Frame(main_frame, bg='#2b2b2b')
        input_frame.pack(fill=tk.X, pady=(0, 20))
        
        tk.Label(input_frame, text="Or type your command:", bg='#2b2b2b', fg='white', font=('Arial', 10)).pack(anchor=tk.W)
        
        self.command_entry = tk.Entry(input_frame, font=('Arial', 12), bg='#3b3b3b', fg='white', insertbackground='white')
        self.command_entry.pack(fill=tk.X, pady=(5, 0))
        self.command_entry.bind('<Return>', self.process_text_command)
        
        # Output area
        output_frame = tk.Frame(main_frame, bg='#2b2b2b')
        output_frame.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(output_frame, text="Output:", bg='#2b2b2b', fg='white', font=('Arial', 10)).pack(anchor=tk.W)
        
        self.output_text = tk.Text(output_frame, bg='#3b3b3b', fg='#00ff00', font=('Consolas', 10),
                                 insertbackground='white', wrap=tk.WORD)
        scrollbar = tk.Scrollbar(output_frame, command=self.output_text.yview)
        self.output_text.configure(yscrollcommand=scrollbar.set)
        
        self.output_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Quick actions frame
        quick_frame = tk.Frame(main_frame, bg='#2b2b2b')
        quick_frame.pack(fill=tk.X, pady=(10, 0))
        
        tk.Label(quick_frame, text="Quick Actions:", bg='#2b2b2b', fg='white', font=('Arial', 10, 'bold')).pack(anchor=tk.W)
        
        quick_buttons_frame = tk.Frame(quick_frame, bg='#2b2b2b')
        quick_buttons_frame.pack(fill=tk.X, pady=(5, 0))
        
        quick_actions = [
            ("Open Cursor", lambda: self.open_website("cursor")),
            ("Open Claude", lambda: self.open_website("claude")),
            ("Web Search", lambda: self.perform_web_search("test search")),
            ("Screenshot", self.take_screenshot),
            ("System Info", self.show_system_info),
            ("File Search", self.open_file_search),
            ("Time", self.get_time),
            ("Date", self.get_date)
        ]
        
        for i, (text, command) in enumerate(quick_actions):
            btn = tk.Button(quick_buttons_frame, text=text, command=command,
                          bg='#555555', fg='white', font=('Arial', 9), relief=tk.FLAT, padx=10, pady=5)
            btn.grid(row=i//4, column=i%4, padx=5, pady=5, sticky='ew')
            
        for i in range(4):
            quick_buttons_frame.columnconfigure(i, weight=1)
            
        # Initialize
        self.update_status("Ready to assist you!")
        self.log_output(f"{self.name} initialized successfully!")
        self.log_output(f"System: {self.system_info['os']} {self.system_info['os_version']}")
        self.log_output(f"Memory: {self.system_info['memory']} GB")
        
    def toggle_listening(self):
        """Toggle voice listening mode"""
        if not self.is_listening:
            self.is_listening = True
            self.listen_button.config(text="Stop Listening", bg='#f44336')
            self.update_status("Listening...")
            self.log_output("Voice recognition activated. Speak now!")
            
            threading.Thread(target=self.listen_for_commands, daemon=True).start()
        else:
            self.is_listening = False
            self.listen_button.config(text="Start Listening", bg='#4CAF50')
            self.update_status("Ready")
            self.log_output("Voice recognition deactivated.")
            
    def listen_for_commands(self):
        """Listen for voice commands"""
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            
        while self.is_listening:
            try:
                with self.microphone as source:
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=5)
                    
                command = self.recognizer.recognize_google(audio).lower()
                self.log_output(f"You said: {command}")
                self.process_command(command)
                
            except sr.WaitTimeoutError:
                continue
            except sr.UnknownValueError:
                continue
            except sr.RequestError as e:
                self.log_output(f"Could not request results; {e}")
                break
                
    def speak_test(self):
        """Test speech synthesis"""
        self.speak("Hello! I am ready to assist you.")
        
    def process_text_command(self, event=None):
        """Process command from text input"""
        command = self.command_entry.get().strip().lower()
        if command:
            self.command_entry.delete(0, tk.END)
            self.log_output(f"Command: {command}")
            self.process_command(command)
            
    def process_command(self, command):
        """Process voice or text commands"""
        try:
            # Web browsing commands
            if "open" in command and any(site in command for site in self.settings["favorite_websites"].keys()):
                self.handle_web_commands(command)
            elif "open" in command:
                self.handle_web_commands(command)
                
            # Search commands
            elif "search" in command and not any(word in command for word in ["find", "file", "open file"]):
                self.handle_search_commands(command)
                
            # File operations
            elif any(word in command for word in ["find", "file", "open file"]):
                self.handle_file_commands(command)
                
            # System commands
            elif any(word in command for word in ["screenshot", "system", "time", "date"]):
                self.handle_system_commands(command)
                
            # Control commands
            elif any(word in command for word in ["stop", "exit", "quit"]):
                self.handle_control_commands(command)
                
            else:
                self.speak("I didn't understand that command. Please try again.")
                self.log_output("Command not recognized")
                
        except Exception as e:
            self.log_output(f"Error processing command: {e}")
            self.speak("Sorry, there was an error processing your command.")
            
    def handle_web_commands(self, command):
        """Handle web browsing commands"""
        # Check for private/incognito mode
        private_mode = any(word in command for word in ["private", "incognito", "inprivate"])
        
        # First check if it's a favorite website
        for site_name, url in self.settings["favorite_websites"].items():
            if site_name in command:
                self.open_website(site_name, private_mode)
                return
        
        # If not a favorite, try to extract URL or website name
        words = command.split()
        for i, word in enumerate(words):
            if word == "open" and i + 1 < len(words):
                website = words[i + 1]
                # Check if it's a URL
                if website.startswith(('http://', 'https://', 'www.')):
                    self.open_any_website(website, private_mode)
                    return
                else:
                    # Try to construct a URL
                    if '.' in website:
                        url = f"https://{website}"
                        self.open_any_website(url, private_mode)
                        return
                    else:
                        # Search for the website
                        url = f"https://www.google.com/search?q={website}"
                        self.open_any_website(url, private_mode)
                        return
                        
        self.speak("Please specify a website to open.")
        
    def open_website(self, site_name, private_mode=False):
        """Open a website in Edge browser"""
        if site_name not in self.settings["favorite_websites"]:
            self.speak(f"Website {site_name} not found in favorites.")
            return
            
        url = self.settings["favorite_websites"][site_name]
        
        if self.edge_path:
            if private_mode:
                subprocess.Popen([self.edge_path, "--inprivate", url])
                self.speak(f"Opening {site_name} in private mode.")
            else:
                subprocess.Popen([self.edge_path, url])
                self.speak(f"Opening {site_name}.")
        else:
            webbrowser.open(url)
            self.speak(f"Opening {site_name} in default browser.")
            
        self.log_output(f"Opened {site_name}: {url}")
        
    def open_any_website(self, url, private_mode=False):
        """Open any website by URL"""
        try:
            if self.edge_path:
                if private_mode:
                    subprocess.Popen([self.edge_path, "--inprivate", url])
                    self.speak(f"Opening {url} in private mode.")
                else:
                    subprocess.Popen([self.edge_path, url])
                    self.speak(f"Opening {url}.")
            else:
                webbrowser.open(url)
                self.speak(f"Opening {url} in default browser.")
                
            self.log_output(f"Opened website: {url}")
        except Exception as e:
            self.speak("Could not open the website.")
            self.log_output(f"Error opening website: {e}")
        
    def handle_search_commands(self, command):
        """Handle web search commands"""
        # Check for private/incognito mode
        private_mode = any(word in command for word in ["private", "incognito", "inprivate"])
        
        # Extract search query
        words = command.split()
        search_query = ""
        
        # Find the search query after "search"
        for i, word in enumerate(words):
            if word == "search" and i + 1 < len(words):
                search_query = " ".join(words[i + 1:])
                break
                
        if search_query:
            # Remove private mode keywords from search query
            search_query = search_query.replace("private", "").replace("incognito", "").replace("inprivate", "").strip()
            
            if search_query:
                self.perform_web_search(search_query, private_mode)
            else:
                self.speak("Please specify what to search for.")
        else:
            self.speak("Please specify what to search for.")
        
    def perform_web_search(self, query, private_mode=False):
        """Perform a web search"""
        try:
            # URL encode the search query
            import urllib.parse
            encoded_query = urllib.parse.quote(query)
            search_url = f"https://www.google.com/search?q={encoded_query}"
            
            if self.edge_path:
                if private_mode:
                    subprocess.Popen([self.edge_path, "--inprivate", search_url])
                    self.speak(f"Searching for {query} in private mode.")
                else:
                    subprocess.Popen([self.edge_path, search_url])
                    self.speak(f"Searching for {query}.")
            else:
                webbrowser.open(search_url)
                self.speak(f"Searching for {query} in default browser.")
                
            self.log_output(f"Web search: {query} -> {search_url}")
        except Exception as e:
            self.speak("Could not perform the search.")
            self.log_output(f"Error performing search: {e}")
        
    def handle_file_commands(self, command):
        """Handle file search and opening commands"""
        if "find" in command or "search" in command:
            words = command.split()
            for i, word in enumerate(words):
                if word in ["find", "search"] and i + 1 < len(words):
                    search_term = words[i + 1]
                    self.search_files(search_term)
                    return
                    
        elif "open file" in command:
            # Check if user wants to open a specific file by number
            words = command.split()
            for i, word in enumerate(words):
                if word == "number" and i + 1 < len(words):
                    try:
                        file_number = int(words[i + 1])
                        self.open_file_by_number(file_number)
                        return
                    except ValueError:
                        self.speak("Please specify a valid file number.")
                        return
            
            # If no number specified, open file dialog
            self.open_file_dialog()
        elif "exact" in command and ("find" in command or "search" in command):
            # Exact filename search
            words = command.split()
            for i, word in enumerate(words):
                if word == "exact" and i + 1 < len(words):
                    exact_filename = words[i + 1]
                    self.search_exact_filename(exact_filename)
                    return
            
    def search_files(self, search_term):
        """Search for files in specified directories"""
        self.log_output(f"Searching for files containing '{search_term}'...")
        self.speak(f"Searching for {search_term}")
        
        found_files = []
        search_paths = self.settings["search_paths"]
        
        for search_path in search_paths:
            if os.path.exists(search_path):
                for root, dirs, files in os.walk(search_path):
                    for file in files:
                        # More precise search: check if search term is in filename (not full path)
                        if search_term.lower() in file.lower():
                            full_path = os.path.join(root, file)
                            found_files.append(full_path)
                            
        if found_files:
            self.speak(f"Found {len(found_files)} files.")
            self.log_output(f"Found {len(found_files)} files:")
            
            # Show all found files with numbers
            for i, file_path in enumerate(found_files[:10], 1):
                filename = os.path.basename(file_path)
                self.log_output(f"  {i}. {filename} - {file_path}")
                
            if len(found_files) == 1:
                self.speak(f"Opening the only file found: {os.path.basename(found_files[0])}")
                self.open_file(found_files[0])
            elif len(found_files) > 1:
                self.speak(f"Multiple files found. Please specify which one to open.")
                self.log_output("Use 'open file number X' to open a specific file.")
                # Store found files for later reference
                self.last_search_results = found_files
        else:
            self.speak("No files found.")
            self.log_output("No files found.")
            
    def open_file_by_number(self, file_number):
        """Open a file by its number from the last search results"""
        if not hasattr(self, 'last_search_results') or not self.last_search_results:
            self.speak("No search results available. Please search for files first.")
            return
            
        if 1 <= file_number <= len(self.last_search_results):
            file_path = self.last_search_results[file_number - 1]
            filename = os.path.basename(file_path)
            self.speak(f"Opening file number {file_number}: {filename}")
            self.open_file(file_path)
        else:
            self.speak(f"File number {file_number} not found. Please choose a number between 1 and {len(self.last_search_results)}.")
            
    def search_exact_filename(self, filename):
        """Search for files with exact filename match"""
        self.log_output(f"Searching for exact filename: '{filename}'...")
        self.speak(f"Searching for exact filename: {filename}")
        
        found_files = []
        search_paths = self.settings["search_paths"]
        
        for search_path in search_paths:
            if os.path.exists(search_path):
                for root, dirs, files in os.walk(search_path):
                    for file in files:
                        # Exact filename match (case-insensitive)
                        if file.lower() == filename.lower():
                            full_path = os.path.join(root, file)
                            found_files.append(full_path)
                            
        if found_files:
            self.speak(f"Found {len(found_files)} exact matches.")
            self.log_output(f"Found {len(found_files)} exact matches:")
            for i, file_path in enumerate(found_files, 1):
                self.log_output(f"  {i}. {os.path.basename(file_path)} - {file_path}")
                
            if len(found_files) == 1:
                self.speak(f"Opening the exact match: {os.path.basename(found_files[0])}")
                self.open_file(found_files[0])
            else:
                self.last_search_results = found_files
                self.speak(f"Multiple exact matches found. Use 'open file number X' to open a specific one.")
        else:
            self.speak(f"No files found with exact filename: {filename}")
            self.log_output(f"No exact matches for: {filename}")
            
    def open_file_dialog(self):
        """Open file dialog for manual file selection"""
        file_path = filedialog.askopenfilename(
            title="Select a file to open",
            filetypes=[
                ("Text files", "*.txt"),
                ("All files", "*.*")
            ]
        )
        if file_path:
            self.open_file(file_path)
            
    def open_file(self, file_path):
        """Open a file with default application"""
        try:
            os.startfile(file_path)
            self.speak(f"Opening {os.path.basename(file_path)}")
            self.log_output(f"Opened file: {file_path}")
        except Exception as e:
            self.speak("Could not open the file.")
            self.log_output(f"Error opening file: {e}")
            
    def handle_system_commands(self, command):
        """Handle system-related commands"""
        if "screenshot" in command:
            self.take_screenshot()
        elif "system info" in command or "system information" in command:
            self.show_system_info()
        elif "time" in command:
            self.get_time()
        elif "date" in command:
            self.get_date()
            
    def take_screenshot(self):
        """Take a screenshot"""
        try:
            screenshot = pyautogui.screenshot()
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{timestamp}.png"
            screenshot.save(filename)
            
            self.speak("Screenshot taken and saved.")
            self.log_output(f"Screenshot saved as: {filename}")
        except Exception as e:
            self.speak("Could not take screenshot.")
            self.log_output(f"Error taking screenshot: {e}")
            
    def show_system_info(self):
        """Display system information"""
        info_text = f"""
System Information:
- OS: {self.system_info['os']} {self.system_info['os_version']}
- Memory: {self.system_info['memory']} GB
- CPU Cores: {self.system_info['cpu_count']}
- Username: {self.system_info['username']}
- Computer Name: {self.system_info['computer_name']}
        """
        self.log_output(info_text)
        self.speak("System information displayed.")
        
    def get_time(self):
        """Get current time"""
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        self.speak(f"The current time is {current_time}")
        self.log_output(f"Current time: {current_time}")
        
    def get_date(self):
        """Get current date"""
        current_date = datetime.datetime.now().strftime("%A, %B %d, %Y")
        self.speak(f"Today is {current_date}")
        self.log_output(f"Current date: {current_date}")
        
    def open_file_search(self):
        """Open file search dialog"""
        self.open_file_dialog()
        
    def handle_control_commands(self, command):
        """Handle control commands"""
        if any(word in command for word in ["stop", "exit", "quit"]):
            self.speak("Goodbye!")
            self.root.quit()
            
    def update_status(self, status):
        """Update status label"""
        self.status_label.config(text=f"Status: {status}")
        
    def log_output(self, message):
        """Add message to output text area"""
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        self.output_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.output_text.see(tk.END)
        
    def run(self):
        """Start the application"""
        self.speak(f"Hello {self.user}! I am {self.name}, your personal AI assistant. How can I help you today?")
        self.root.mainloop()
        
    def __del__(self):
        """Cleanup when object is destroyed"""
        if hasattr(self, 'conn'):
            self.conn.close()

if __name__ == "__main__":
    jarvis = JarvisAI()
    jarvis.run() 