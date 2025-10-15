import os
import subprocess
import requests
import json
import datetime
import psutil
import pyautogui
import time
import threading
import winsound
import winreg
import ctypes
from ctypes import wintypes
import win32api
import win32con
import win32gui
import win32process

class EnhancedFeatures:
    def __init__(self):
        self.weather_api_key = None  # Set your OpenWeatherMap API key here
        self.news_api_key = None     # Set your News API key here
        
    def adjust_volume(self, delta):
        """Adjust system volume using Windows API"""
        try:
            from ctypes import cast, POINTER
            from comtypes import CLSCTX_ALL
            from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
            
            devices = AudioUtilities.GetSpeakers()
            interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            volume = cast(interface, POINTER(IAudioEndpointVolume))
            
            current_volume = volume.GetMasterVolumeLevelScalar()
            new_volume = max(0.0, min(1.0, current_volume + (delta / 100)))
            volume.SetMasterVolumeLevelScalar(new_volume, None)
            
            volume_percent = int(new_volume * 100)
            return f"Volume set to {volume_percent} percent."
        except Exception as e:
            return f"Could not adjust volume: {e}"
            
    def mute_volume(self):
        """Mute/unmute system volume"""
        try:
            from ctypes import cast, POINTER
            from comtypes import CLSCTX_ALL
            from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
            
            devices = AudioUtilities.GetSpeakers()
            interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            volume = cast(interface, POINTER(IAudioEndpointVolume))
            
            current_mute = volume.GetMute()
            volume.SetMute(not current_mute, None)
            
            status = "unmuted" if current_mute else "muted"
            return f"Volume {status}."
        except Exception as e:
            return f"Could not mute volume: {e}"
            
    def adjust_brightness(self, delta):
        """Adjust screen brightness"""
        try:
            import screen_brightness_control as sbc
            current_brightness = sbc.get_brightness()[0]
            new_brightness = max(0, min(100, current_brightness + delta))
            sbc.set_brightness(new_brightness)
            
            return f"Brightness set to {new_brightness} percent."
        except Exception as e:
            return f"Could not adjust brightness: {e}"
            
    def get_weather(self, city="London"):
        """Get current weather information"""
        if not self.weather_api_key:
            return "Weather API key not configured. Please set your OpenWeatherMap API key."
            
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.weather_api_key}&units=metric"
            response = requests.get(url)
            data = response.json()
            
            if response.status_code == 200:
                temp = data['main']['temp']
                description = data['weather'][0]['description']
                humidity = data['main']['humidity']
                wind_speed = data['wind']['speed']
                
                weather_info = f"Weather in {city}: {description}, {temp}°C, Humidity: {humidity}%, Wind: {wind_speed} m/s"
                return weather_info
            else:
                return f"Could not get weather information. Error: {data.get('message', 'Unknown error')}"
        except Exception as e:
            return f"Error getting weather: {e}"
            
    def get_news(self, category="general", country="us"):
        """Get latest news headlines"""
        if not self.news_api_key:
            return "News API key not configured. Please set your News API key."
            
        try:
            url = f"https://newsapi.org/v2/top-headlines?country={country}&category={category}&apiKey={self.news_api_key}"
            response = requests.get(url)
            data = response.json()
            
            if response.status_code == 200 and data['articles']:
                news_list = []
                for i, article in enumerate(data['articles'][:5]):
                    title = article['title']
                    news_list.append(f"{i+1}. {title}")
                
                return "Latest news:\n" + "\n".join(news_list)
            else:
                return "Could not fetch news."
        except Exception as e:
            return f"Error getting news: {e}"
            
    def take_screenshot_with_region(self, region=None):
        """Take a screenshot of a specific region or full screen"""
        try:
            if region:
                screenshot = pyautogui.screenshot(region=region)
            else:
                screenshot = pyautogui.screenshot()
                
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"screenshot_{timestamp}.png"
            screenshot.save(filename)
            
            return f"Screenshot saved as: {filename}"
        except Exception as e:
            return f"Could not take screenshot: {e}"
            
    def record_screen(self, duration=10, filename=None):
        """Record screen for specified duration"""
        try:
            import cv2
            import numpy as np
            
            if not filename:
                timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"screen_recording_{timestamp}.avi"
                
            # Get screen size
            screen_size = pyautogui.size()
            
            # Initialize video writer
            fourcc = cv2.VideoWriter_fourcc(*'XVID')
            out = cv2.VideoWriter(filename, fourcc, 20.0, screen_size)
            
            start_time = time.time()
            
            while time.time() - start_time < duration:
                # Capture screen
                screenshot = pyautogui.screenshot()
                frame = np.array(screenshot)
                frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
                
                out.write(frame)
                
            out.release()
            return f"Screen recording saved as: {filename}"
        except Exception as e:
            return f"Could not record screen: {e}"
            
    def get_system_performance(self):
        """Get detailed system performance information"""
        try:
            cpu_percent = psutil.cpu_percent(interval=1)
            memory = psutil.virtual_memory()
            disk = psutil.disk_usage('/')
            
            performance_info = f"""
System Performance:
- CPU Usage: {cpu_percent}%
- Memory Usage: {memory.percent}% ({memory.used // (1024**3)} GB / {memory.total // (1024**3)} GB)
- Disk Usage: {disk.percent}% ({disk.used // (1024**3)} GB / {disk.total // (1024**3)} GB)
- Available Memory: {memory.available // (1024**3)} GB
            """
            return performance_info
        except Exception as e:
            return f"Could not get system performance: {e}"
            
    def get_running_processes(self, limit=10):
        """Get list of top running processes by CPU usage"""
        try:
            processes = []
            for proc in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
                try:
                    processes.append(proc.info)
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
                    
            # Sort by CPU usage
            processes.sort(key=lambda x: x['cpu_percent'], reverse=True)
            
            process_list = []
            for i, proc in enumerate(processes[:limit]):
                if proc['cpu_percent'] > 0:
                    process_list.append(f"{i+1}. {proc['name']} - CPU: {proc['cpu_percent']:.1f}%, Memory: {proc['memory_percent']:.1f}%")
                    
            return "Top processes by CPU usage:\n" + "\n".join(process_list)
        except Exception as e:
            return f"Could not get running processes: {e}"
            
    def kill_process(self, process_name):
        """Kill a process by name"""
        try:
            killed_count = 0
            for proc in psutil.process_iter(['pid', 'name']):
                try:
                    if proc.info['name'].lower() == process_name.lower():
                        proc.kill()
                        killed_count += 1
                except (psutil.NoSuchProcess, psutil.AccessDenied):
                    pass
                    
            if killed_count > 0:
                return f"Killed {killed_count} process(es) named '{process_name}'"
            else:
                return f"No process found with name '{process_name}'"
        except Exception as e:
            return f"Could not kill process: {e}"
            
    def play_sound(self, frequency=1000, duration=1000):
        """Play a beep sound"""
        try:
            winsound.Beep(frequency, duration)
            return "Sound played successfully"
        except Exception as e:
            return f"Could not play sound: {e}"
            
    def lock_computer(self):
        """Lock the computer"""
        try:
            ctypes.windll.user32.LockWorkStation()
            return "Computer locked"
        except Exception as e:
            return f"Could not lock computer: {e}"
            
    def shutdown_computer(self, delay=0):
        """Shutdown the computer"""
        try:
            if delay > 0:
                os.system(f"shutdown /s /t {delay}")
                return f"Computer will shutdown in {delay} seconds"
            else:
                os.system("shutdown /s /t 1")
                return "Shutting down computer"
        except Exception as e:
            return f"Could not shutdown computer: {e}"
            
    def restart_computer(self, delay=0):
        """Restart the computer"""
        try:
            if delay > 0:
                os.system(f"shutdown /r /t {delay}")
                return f"Computer will restart in {delay} seconds"
            else:
                os.system("shutdown /r /t 1")
                return "Restarting computer"
        except Exception as e:
            return f"Could not restart computer: {e}"
            
    def get_network_info(self):
        """Get network information"""
        try:
            network_info = []
            
            # Get network interfaces
            interfaces = psutil.net_if_addrs()
            for interface, addresses in interfaces.items():
                for addr in addresses:
                    if addr.family == psutil.AF_INET:  # IPv4
                        network_info.append(f"Interface: {interface} - IP: {addr.address}")
                        
            # Get network usage
            net_io = psutil.net_io_counters()
            network_info.append(f"Bytes sent: {net_io.bytes_sent // (1024**2)} MB")
            network_info.append(f"Bytes received: {net_io.bytes_recv // (1024**2)} MB")
            
            return "Network Information:\n" + "\n".join(network_info)
        except Exception as e:
            return f"Could not get network info: {e}"
            
    def create_reminder(self, message, delay_minutes):
        """Create a reminder that will notify after specified delay"""
        def reminder_thread():
            time.sleep(delay_minutes * 60)
            # Show notification
            try:
                import win10toast
                toaster = win10toast.ToastNotifier()
                toaster.show_toast("Jarvis Reminder", message, duration=10)
            except:
                # Fallback to simple beep
                winsound.Beep(1000, 2000)
                
        threading.Thread(target=reminder_thread, daemon=True).start()
        return f"Reminder set for {delay_minutes} minutes from now"
        
    def get_battery_info(self):
        """Get battery information (for laptops)"""
        try:
            battery = psutil.sensors_battery()
            if battery:
                percent = battery.percent
                plugged = battery.power_plugged
                time_left = battery.secsleft if battery.secsleft != -1 else "Unknown"
                
                status = "Plugged in" if plugged else "On battery"
                battery_info = f"Battery: {percent}% - {status}"
                
                if time_left != "Unknown":
                    hours = time_left // 3600
                    minutes = (time_left % 3600) // 60
                    battery_info += f" - Time left: {hours}h {minutes}m"
                    
                return battery_info
            else:
                return "No battery information available"
        except Exception as e:
            return f"Could not get battery info: {e}"
            
    def open_application(self, app_name):
        """Open a Windows application"""
        try:
            # Common applications
            apps = {
                "notepad": "notepad.exe",
                "calculator": "calc.exe",
                "paint": "mspaint.exe",
                "wordpad": "wordpad.exe",
                "explorer": "explorer.exe",
                "cmd": "cmd.exe",
                "powershell": "powershell.exe",
                "control panel": "control.exe",
                "task manager": "taskmgr.exe"
            }
            
            if app_name.lower() in apps:
                subprocess.Popen(apps[app_name.lower()])
                return f"Opened {app_name}"
            else:
                # Try to find the application
                subprocess.Popen(app_name)
                return f"Attempted to open {app_name}"
        except Exception as e:
            return f"Could not open {app_name}: {e}"
            
    def get_clipboard_content(self):
        """Get content from clipboard"""
        try:
            import pyperclip
            content = pyperclip.paste()
            if content:
                return f"Clipboard content: {content[:100]}{'...' if len(content) > 100 else ''}"
            else:
                return "Clipboard is empty"
        except Exception as e:
            return f"Could not get clipboard content: {e}"
            
    def set_clipboard_content(self, content):
        """Set content to clipboard"""
        try:
            import pyperclip
            pyperclip.copy(content)
            return f"Content copied to clipboard: {content[:50]}{'...' if len(content) > 50 else ''}"
        except Exception as e:
            return f"Could not set clipboard content: {e}"

# Example usage
if __name__ == "__main__":
    features = EnhancedFeatures()
    
    # Test some features
    print(features.get_system_performance())
    print(features.get_battery_info())
    print(features.get_network_info()) 