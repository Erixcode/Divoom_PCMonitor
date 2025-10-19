# Divoom PC Monitor Tool - Linux Port

This is a Linux port of the original Windows Divoom PC Monitor Tool. It monitors PC hardware (CPU temperature/usage, GPU temperature/usage, RAM usage, HDD temperature) and sends this data to Divoom TimeGate devices via HTTP API.

## Features

- **Hardware Monitoring**: CPU temperature and usage, GPU temperature and usage, RAM usage, HDD temperature
- **Device Discovery**: Automatically discovers Divoom devices on the local network
- **TimeGate Support**: Full support for Divoom TimeGate devices with LCD selection
- **Modern GUI**: Clean GTK4-based interface
- **Cross-Platform**: Works on any Linux distribution

## Requirements

### System Requirements
- Linux (tested on Fedora 42)
- Python 3.8 or higher
- GTK4 and libadwaita
- Hardware monitoring tools (lm-sensors, hddtemp, smartmontools)

### Hardware Requirements
- Divoom TimeGate or Pixoo64 device
- Network connection to the device

## Installation

### Automatic Installation (Fedora)

```bash
# Make the install script executable
chmod +x install.sh

# Run the installation script
./install.sh
```

### Manual Installation

1. **Install system dependencies**:

   **Fedora/RHEL/CentOS:**
   ```bash
   sudo dnf install python3 python3-pip python3-gobject python3-cairo gtk4 libadwaita lm-sensors hddtemp smartmontools nvidia-settings mesa-utils
   ```

   **Ubuntu/Debian:**
   ```bash
   sudo apt install python3 python3-pip python3-gi python3-gi-cairo gir1.2-gtk-4.0 libadwaita-1-dev lm-sensors hddtemp smartmontools nvidia-settings mesa-utils
   ```

   **Arch Linux:**
   ```bash
   sudo pacman -S python python-pip python-gobject gtk4 libadwaita lm_sensors hddtemp smartmontools nvidia-settings mesa-utils
   ```

2. **Install Python dependencies**:
   ```bash
   pip3 install --user -r requirements.txt
   ```

3. **Configure hardware sensors** (optional but recommended):
   ```bash
   sudo sensors-detect
   sudo systemctl enable lm-sensors
   sudo systemctl start lm-sensors
   ```

## Usage

### Running the Application

```bash
python3 divoom_monitor.py
```

### Using the Interface

1. **Device Discovery**: The application will automatically discover Divoom devices on your network. Click "Refresh List" if needed.

2. **Device Selection**: Select your Divoom device from the list. For TimeGate devices, you'll see LCD selection options.

3. **Hardware Monitoring**: The application will automatically start monitoring your hardware and sending data to the selected device every 2 seconds.

4. **LCD Selection** (TimeGate only): If you have a TimeGate device, you can select which LCD to display the data on (1-5).

## Hardware Monitoring Details

### CPU Temperature
- Reads from `/sys/class/thermal/thermal_zone*/` 
- Fallback to `sensors` command
- Supports Intel and AMD processors

### CPU Usage
- Uses `psutil` library for accurate CPU usage monitoring

### GPU Temperature
- **NVIDIA**: Uses `nvidia-smi` command
- **AMD**: Uses `sensors` command with amdgpu driver

### GPU Usage
- **NVIDIA**: Uses `nvidia-smi` command
- **AMD**: Limited support (may show "--")

### RAM Usage
- Uses `psutil` library for memory monitoring

### HDD Temperature
- Uses `hddtemp` command
- Fallback to `smartctl` command
- Supports SATA and NVMe drives

## Troubleshooting

### Hardware Sensors Not Working

1. **Run sensors detection**:
   ```bash
   sudo sensors-detect
   ```

2. **Start lm-sensors service**:
   ```bash
   sudo systemctl start lm-sensors
   ```

3. **Check if sensors are working**:
   ```bash
   sensors
   ```

### GPU Temperature Not Detected

1. **For NVIDIA GPUs**:
   - Install NVIDIA drivers: `sudo dnf install akmod-nvidia`
   - Reboot and check: `nvidia-smi`

2. **For AMD GPUs**:
   - Install AMD drivers: `sudo dnf install xorg-x11-drv-amdgpu`
   - Check sensors: `sensors | grep -i amd`

### Device Not Found

1. **Check network connectivity**:
   - Ensure your PC and Divoom device are on the same network
   - Check firewall settings

2. **Manual device discovery**:
   - The application uses the Divoom API to discover devices
   - Make sure the device is powered on and connected to WiFi

### Permission Issues

1. **HDD temperature access**:
   ```bash
   sudo chmod +s /usr/sbin/hddtemp
   ```

2. **Sensors access**:
   ```bash
   sudo usermod -a -G sensors $USER
   # Log out and back in
   ```

## Development

### Project Structure

```
divoom/
├── divoom_monitor.py      # Main application
├── requirements.txt       # Python dependencies
├── setup.py              # Python package setup
├── install.sh            # Installation script
└── README_Linux.md       # This file
```

### Key Components

- **HardwareMonitor**: Handles all hardware monitoring functionality
- **DivoomAPI**: Manages communication with Divoom devices
- **DivoomMonitorApp**: Main GTK4 application class

### Adding New Hardware Support

To add support for new hardware sensors, modify the `HardwareMonitor` class methods:

1. `get_cpu_temperature()` - CPU temperature
2. `get_gpu_temperature()` - GPU temperature  
3. `get_gpu_usage()` - GPU usage
4. `get_hdd_temperature()` - HDD temperature

## Differences from Windows Version

1. **GUI Framework**: Uses GTK4 instead of Windows Forms
2. **Hardware Monitoring**: Uses Linux-specific tools instead of OpenHardwareMonitorLib
3. **System Integration**: Uses Linux system files and commands
4. **Package Management**: Uses pip and system package managers

## License

This project maintains the same license as the original Windows version.

## Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

## Acknowledgments

- Original Windows version by DivoomDevelop
- Hardware monitoring using psutil and Linux system tools
- GUI framework: GTK4 and libadwaita