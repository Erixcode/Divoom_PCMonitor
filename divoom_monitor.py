#!/usr/bin/env python3
"""
Divoom PC Monitor Tool - Linux Port
Monitors PC hardware and sends data to Divoom TimeGate devices
"""

import gi
gi.require_version('Gtk', '4.0')
from gi.repository import Gtk, GLib, Gio
import psutil
import requests
import json
import threading
import time
import subprocess
import os
import re
from typing import Dict, List, Optional, Tuple

class HardwareMonitor:
    """Hardware monitoring class for Linux systems"""
    
    def __init__(self):
        self.cpu_temp = "--"
        self.cpu_usage = "--"
        self.gpu_temp = "--"
        self.gpu_usage = "--"
        self.ram_usage = "--"
        self.hdd_temp = "--"
        
    def get_cpu_temperature(self) -> str:
        """Get CPU temperature from thermal zones"""
        try:
            # Try to read from thermal zones
            thermal_zones = os.listdir('/sys/class/thermal/')
            cpu_temp = None
            
            for zone in thermal_zones:
                if zone.startswith('thermal_zone'):
                    try:
                        with open(f'/sys/class/thermal/{zone}/type', 'r') as f:
                            zone_type = f.read().strip()
                        if 'cpu' in zone_type.lower() or 'core' in zone_type.lower():
                            with open(f'/sys/class/thermal/{zone}/temp', 'r') as f:
                                temp = int(f.read().strip()) / 1000.0
                                if cpu_temp is None or temp > cpu_temp:
                                    cpu_temp = temp
                    except (IOError, ValueError):
                        continue
            
            if cpu_temp is not None:
                return f"{cpu_temp:.0f}C"
        except OSError:
            pass
        
        # Fallback: try sensors command
        try:
            result = subprocess.run(['sensors'], capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                # Parse sensors output for CPU temperature
                lines = result.stdout.split('\n')
                for line in lines:
                    if 'coretemp' in line.lower() or 'cpu' in line.lower():
                        temp_match = re.search(r'(\d+\.?\d*)°C', line)
                        if temp_match:
                            return f"{temp_match.group(1)}C"
        except (subprocess.TimeoutExpired, FileNotFoundError):
            pass
            
        return "--"
    
    def get_cpu_usage(self) -> str:
        """Get CPU usage percentage"""
        try:
            usage = psutil.cpu_percent(interval=1)
            return f"{usage:.0f}%"
        except:
            return "--"
    
    def get_gpu_temperature(self) -> str:
        """Get GPU temperature"""
        try:
            # Try nvidia-smi first
            result = subprocess.run(['nvidia-smi', '--query-gpu=temperature.gpu', '--format=csv,noheader,nounits'], 
                                  capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                temp = result.stdout.strip()
                if temp.isdigit():
                    return f"{temp}C"
        except (subprocess.TimeoutExpired, FileNotFoundError):
            pass
        
        # Try sensors for AMD GPUs
        try:
            result = subprocess.run(['sensors'], capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                lines = result.stdout.split('\n')
                for line in lines:
                    if 'amdgpu' in line.lower() or 'radeon' in line.lower():
                        temp_match = re.search(r'(\d+\.?\d*)°C', line)
                        if temp_match:
                            return f"{temp_match.group(1)}C"
        except (subprocess.TimeoutExpired, FileNotFoundError):
            pass
            
        return "--"
    
    def get_gpu_usage(self) -> str:
        """Get GPU usage percentage"""
        try:
            # Try nvidia-smi
            result = subprocess.run(['nvidia-smi', '--query-gpu=utilization.gpu', '--format=csv,noheader,nounits'], 
                                  capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                usage = result.stdout.strip()
                if usage.isdigit():
                    return f"{usage}%"
        except (subprocess.TimeoutExpired, FileNotFoundError):
            pass
        
        # For AMD GPUs, we might need to use different tools
        # This is a simplified implementation
        return "--"
    
    def get_ram_usage(self) -> str:
        """Get RAM usage percentage"""
        try:
            memory = psutil.virtual_memory()
            usage = memory.percent
            return f"{usage:.0f}%"
        except:
            return "--"
    
    def get_hdd_temperature(self) -> str:
        """Get HDD temperature"""
        try:
            # Try hddtemp
            result = subprocess.run(['hddtemp', '/dev/sda'], capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                temp_match = re.search(r'(\d+)°C', result.stdout)
                if temp_match:
                    return f"{temp_match.group(1)}C"
        except (subprocess.TimeoutExpired, FileNotFoundError):
            pass
        
        # Try smartctl
        try:
            result = subprocess.run(['smartctl', '-A', '/dev/sda'], capture_output=True, text=True, timeout=5)
            if result.returncode == 0:
                lines = result.stdout.split('\n')
                for line in lines:
                    if 'Temperature_Celsius' in line:
                        temp_match = re.search(r'(\d+)\s+\d+\s+\d+\s+\d+\s+\d+\s+\d+\s+\d+\s+\d+\s+(\d+)', line)
                        if temp_match:
                            return f"{temp_match.group(2)}C"
        except (subprocess.TimeoutExpired, FileNotFoundError):
            pass
            
        return "--"
    
    def update_all(self):
        """Update all hardware metrics"""
        self.cpu_temp = self.get_cpu_temperature()
        self.cpu_usage = self.get_cpu_usage()
        self.gpu_temp = self.get_gpu_temperature()
        self.gpu_usage = self.get_gpu_usage()
        self.ram_usage = self.get_ram_usage()
        self.hdd_temp = self.get_hdd_temperature()

class DivoomAPI:
    """Divoom API communication class"""
    
    def __init__(self):
        self.base_url = "http://app.divoom-gz.com"
        self.device_url = "http://app.divoom-gz.com/Device/ReturnSameLANDevice"
        
    def get_device_list(self) -> List[Dict]:
        """Get list of Divoom devices on the local network"""
        try:
            response = requests.get(self.device_url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                return data.get('DeviceList', [])
        except Exception as e:
            print(f"Error getting device list: {e}")
        return []
    
    def send_hardware_data(self, device_ip: str, lcd_id: int, hardware_data: List[str]) -> bool:
        """Send hardware data to Divoom device"""
        try:
            url = f"http://{device_ip}:80/post"
            data = {
                "Command": "Device/UpdatePCParaInfo",
                "ScreenList": [{
                    "LcdId": lcd_id,
                    "DispData": hardware_data
                }]
            }
            
            response = requests.post(url, json=data, timeout=2)
            return response.status_code == 200
        except Exception as e:
            print(f"Error sending data to device: {e}")
            return False
    
    def set_clock_selection(self, device_ip: str, lcd_independence: int, lcd_index: int, clock_id: int = 625) -> bool:
        """Set clock selection on Divoom device"""
        try:
            url = f"http://{device_ip}:80/post"
            data = {
                "LcdIndependence": lcd_independence,
                "Command": "Channel/SetClockSelectId",
                "LcdIndex": lcd_index,
                "ClockId": clock_id
            }
            
            response = requests.post(url, json=data, timeout=2)
            return response.status_code == 200
        except Exception as e:
            print(f"Error setting clock selection: {e}")
            return False

class DivoomMonitorApp:
    """Main application class"""
    
    def __init__(self):
        self.hardware_monitor = HardwareMonitor()
        self.divoom_api = DivoomAPI()
        self.devices = []
        self.selected_device = None
        self.selected_lcd = 0
        self.lcd_independence = 0
        self.timer_id = None
        
        # Initialize GTK
        self.app = Gtk.Application(application_id='com.divoom.monitor')
        self.app.connect('activate', self.on_activate)
        
    def on_activate(self, app):
        """Application activation handler"""
        self.window = Gtk.ApplicationWindow(application=app)
        self.window.set_title("Divoom PC Monitor Tool - Linux")
        self.window.set_default_size(500, 400)
        self.window.set_resizable(True)
        
        # Create main container
        self.main_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        self.window.set_child(self.main_box)
        
        # Create device selection panel
        self.create_device_panel()
        
        # Create hardware info panel
        self.create_hardware_panel()
        
        # Start device discovery
        self.refresh_devices()
        
        # Start hardware monitoring timer
        self.start_monitoring()
        
        self.window.present()
    
    def create_device_panel(self):
        """Create device selection panel"""
        device_panel = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        device_panel.set_margin_start(10)
        device_panel.set_margin_top(10)
        device_panel.set_margin_bottom(10)
        device_panel.set_margin_end(10)
        
        # Device list label
        device_label = Gtk.Label(label="Device List")
        device_panel.append(device_label)
        
        # Device list
        self.device_list = Gtk.ListBox()
        self.device_list.set_size_request(200, 200)
        self.device_list.connect('row-selected', self.on_device_selected)
        device_panel.append(self.device_list)
        
        # Refresh button
        refresh_btn = Gtk.Button(label="Refresh List")
        refresh_btn.connect('clicked', self.on_refresh_clicked)
        device_panel.append(refresh_btn)
        
        # LCD selection (initially hidden)
        self.lcd_label = Gtk.Label(label="Select LCD")
        self.lcd_label.set_visible(False)
        device_panel.append(self.lcd_label)
        
        self.lcd_list = Gtk.ListBox()
        self.lcd_list.set_size_request(50, 100)
        self.lcd_list.set_visible(False)
        self.lcd_list.connect('row-selected', self.on_lcd_selected)
        device_panel.append(self.lcd_list)
        
        # Add LCD options
        for i in range(1, 6):
            lcd_item = Gtk.Label(label=str(i))
            self.lcd_list.append(lcd_item)
        
        self.main_box.append(device_panel)
    
    def create_hardware_panel(self):
        """Create hardware information panel"""
        hw_panel = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=5)
        hw_panel.set_margin_start(10)
        hw_panel.set_margin_top(10)
        hw_panel.set_margin_bottom(10)
        hw_panel.set_margin_end(10)
        
        # Hardware info label
        hw_label = Gtk.Label(label="Hardware Information")
        hw_panel.append(hw_label)
        
        # Hardware metrics
        self.cpu_usage_label = Gtk.Label(label="CPU Usage: --")
        hw_panel.append(self.cpu_usage_label)
        
        self.cpu_temp_label = Gtk.Label(label="CPU Temp: --")
        hw_panel.append(self.cpu_temp_label)
        
        self.gpu_usage_label = Gtk.Label(label="GPU Usage: --")
        hw_panel.append(self.gpu_usage_label)
        
        self.gpu_temp_label = Gtk.Label(label="GPU Temp: --")
        hw_panel.append(self.gpu_temp_label)
        
        self.ram_usage_label = Gtk.Label(label="RAM Usage: --")
        hw_panel.append(self.ram_usage_label)
        
        self.hdd_temp_label = Gtk.Label(label="HDD Temp: --")
        hw_panel.append(self.hdd_temp_label)
        
        self.main_box.append(hw_panel)
    
    def refresh_devices(self):
        """Refresh device list from Divoom API"""
        def refresh_thread():
            devices = self.divoom_api.get_device_list()
            GLib.idle_add(self.update_device_list, devices)
        
        thread = threading.Thread(target=refresh_thread)
        thread.daemon = True
        thread.start()
    
    def update_device_list(self, devices):
        """Update device list in UI"""
        self.devices = devices
        
        # Clear existing items
        while self.device_list.get_first_child():
            self.device_list.remove(self.device_list.get_first_child())
        
        # Add new devices
        for device in devices:
            device_item = Gtk.Label(label=device.get('DeviceName', 'Unknown Device'))
            self.device_list.append(device_item)
    
    def on_refresh_clicked(self, button):
        """Handle refresh button click"""
        self.refresh_devices()
    
    def on_device_selected(self, list_box, row):
        """Handle device selection"""
        if row is None:
            return
        
        index = row.get_index()
        if 0 <= index < len(self.devices):
            self.selected_device = self.devices[index]
            self.setup_device()
    
    def setup_device(self):
        """Setup selected device"""
        if not self.selected_device:
            return
        
        device_ip = self.selected_device.get('DevicePrivateIP')
        device_id = self.selected_device.get('DeviceId')
        hardware = self.selected_device.get('Hardware')
        
        print(f"Selected device: {self.selected_device.get('DeviceName')} at {device_ip}")
        
        # Show LCD selection for TimeGate devices (hardware == 400)
        if hardware == 400:
            self.lcd_label.set_visible(True)
            self.lcd_list.set_visible(True)
            # Get LCD independence info
            self.get_lcd_independence(device_id)
        else:
            self.lcd_label.set_visible(False)
            self.lcd_list.set_visible(False)
        
        # Set clock selection
        self.set_clock_selection()
    
    def get_lcd_independence(self, device_id):
        """Get LCD independence info for TimeGate devices"""
        def get_independence_thread():
            try:
                url = f"http://app.divoom-gz.com/Channel/Get5LcdInfoV2?DeviceType=LCD&DeviceId={device_id}"
                response = requests.get(url, timeout=5)
                if response.status_code == 200:
                    data = response.json()
                    self.lcd_independence = data.get('LcdIndependence', 0)
            except Exception as e:
                print(f"Error getting LCD independence: {e}")
        
        thread = threading.Thread(target=get_independence_thread)
        thread.daemon = True
        thread.start()
    
    def on_lcd_selected(self, list_box, row):
        """Handle LCD selection"""
        if row is None:
            return
        
        self.selected_lcd = row.get_index()
        self.set_clock_selection()
    
    def set_clock_selection(self):
        """Set clock selection on device"""
        if not self.selected_device:
            return
        
        device_ip = self.selected_device.get('DevicePrivateIP')
        if device_ip:
            self.divoom_api.set_clock_selection(device_ip, self.lcd_independence, self.selected_lcd)
    
    def start_monitoring(self):
        """Start hardware monitoring timer"""
        def monitor_tick():
            self.hardware_monitor.update_all()
            self.update_hardware_display()
            self.send_hardware_data()
            return True  # Continue timer
        
        # Update every 2 seconds
        self.timer_id = GLib.timeout_add_seconds(2, monitor_tick)
    
    def update_hardware_display(self):
        """Update hardware display in UI"""
        self.cpu_usage_label.set_label(f"CPU Usage: {self.hardware_monitor.cpu_usage}")
        self.cpu_temp_label.set_label(f"CPU Temp: {self.hardware_monitor.cpu_temp}")
        self.gpu_usage_label.set_label(f"GPU Usage: {self.hardware_monitor.gpu_usage}")
        self.gpu_temp_label.set_label(f"GPU Temp: {self.hardware_monitor.gpu_temp}")
        self.ram_usage_label.set_label(f"RAM Usage: {self.hardware_monitor.ram_usage}")
        self.hdd_temp_label.set_label(f"HDD Temp: {self.hardware_monitor.hdd_temp}")
    
    def send_hardware_data(self):
        """Send hardware data to selected device"""
        if not self.selected_device:
            return
        
        device_ip = self.selected_device.get('DevicePrivateIP')
        if not device_ip:
            return
        
        # Prepare hardware data in the same format as original
        hardware_data = [
            self.hardware_monitor.cpu_usage,
            self.hardware_monitor.gpu_usage,
            self.hardware_monitor.cpu_temp,
            self.hardware_monitor.gpu_temp,
            self.hardware_monitor.ram_usage,
            self.hardware_monitor.hdd_temp
        ]
        
        # Send data in background thread
        def send_thread():
            success = self.divoom_api.send_hardware_data(device_ip, self.selected_lcd, hardware_data)
            if success:
                print(f"Data sent successfully to {device_ip}")
            else:
                print(f"Failed to send data to {device_ip}")
        
        thread = threading.Thread(target=send_thread)
        thread.daemon = True
        thread.start()
    
    def run(self):
        """Run the application"""
        return self.app.run()

def main():
    """Main entry point"""
    app = DivoomMonitorApp()
    app.run()

if __name__ == '__main__':
    main()