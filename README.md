# Divoom PC Monitor Tool - Linux Port

A Linux port of the original Windows Divoom PC Monitor Tool. This application monitors PC hardware (CPU temperature/usage, GPU temperature/usage, RAM usage, HDD temperature) and sends this data to Divoom TimeGate devices via HTTP API.

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/DivoomDevelop/DivoomPCMonitorTool.git
cd DivoomPCMonitorTool

# Install (Fedora 42)
chmod +x install.sh
./install.sh

# Configure hardware sensors
sudo sensors-detect
sudo systemctl start lm-sensors

# Run the application
python3 divoom_monitor.py
```

## ✨ Features

- **🔧 Hardware Monitoring**: CPU/GPU temperature and usage, RAM usage, HDD temperature
- **🔍 Device Discovery**: Automatically finds Divoom devices on your network
- **⏰ TimeGate Support**: Full support for Divoom TimeGate with LCD selection
- **🎨 Modern GUI**: Clean GTK4-based interface
- **🐧 Linux Native**: Optimized for Fedora Linux 42

## 📋 Requirements

- **OS**: Linux (tested on Fedora 42)
- **Python**: 3.8 or higher
- **Hardware**: Divoom TimeGate or Pixoo64 device
- **Network**: WiFi/Ethernet connection

## 🛠️ Installation

### Automatic Installation (Fedora)

```bash
chmod +x install.sh
./install.sh
```

### Manual Installation

1. **Install system dependencies**:
   ```bash
   # Fedora/RHEL/CentOS
   sudo dnf install python3 python3-pip python3-gobject python3-cairo gtk4 libadwaita lm-sensors hddtemp smartmontools nvidia-settings mesa-utils
   
   # Ubuntu/Debian
   sudo apt install python3 python3-pip python3-gi python3-gi-cairo gir1.2-gtk-4.0 libadwaita-1-dev lm-sensors hddtemp smartmontools nvidia-settings mesa-utils
   ```

2. **Install Python dependencies**:
   ```bash
   pip3 install --user -r requirements.txt
   ```

3. **Configure hardware sensors**:
   ```bash
   sudo sensors-detect
   sudo systemctl enable lm-sensors
   sudo systemctl start lm-sensors
   ```

## 🎮 Usage

1. **Start the application**:
   ```bash
   python3 divoom_monitor.py
   ```

2. **Select your device**: Choose from the discovered Divoom devices
3. **Choose LCD** (TimeGate only): Select which LCD to display data on (1-5)
4. **Monitor hardware**: The app automatically sends data every 2 seconds

## 🔧 Hardware Support

| Component | Support | Tools Used |
|-----------|---------|------------|
| CPU Temperature | ✅ Intel/AMD | `/sys/class/thermal/`, `sensors` |
| CPU Usage | ✅ All | `psutil` |
| GPU Temperature | ✅ NVIDIA/AMD | `nvidia-smi`, `sensors` |
| GPU Usage | ✅ NVIDIA | `nvidia-smi` |
| RAM Usage | ✅ All | `psutil` |
| HDD Temperature | ✅ SATA/NVMe | `hddtemp`, `smartctl` |

## 🧪 Testing

Test hardware detection:
```bash
python3 test_hardware.py
```

Expected output:
```
CPU Temperature: 45C
CPU Usage: 15%
GPU Temperature: 50C
GPU Usage: 5%
RAM Usage: 25%
HDD Temperature: 35C
```

## 📁 Project Structure

```
divoom/
├── divoom_monitor.py          # Main application
├── test_hardware.py           # Hardware testing
├── requirements.txt           # Python dependencies
├── install.sh                 # Installation script
├── Makefile                   # Build system
├── README.md                  # This file
├── README_Linux.md            # Detailed Linux docs
├── INSTALL.md                 # Installation guide
└── PORTING_SUMMARY.md         # Porting details
```

## 🐛 Troubleshooting

### Hardware sensors not working
```bash
sudo sensors-detect
sudo systemctl start lm-sensors
sensors  # Test sensors
```

### GPU temperature not detected
```bash
# NVIDIA
nvidia-smi

# AMD
sensors | grep -i amd
```

### Application won't start
```bash
# Check dependencies
python3 -c "import gi; gi.require_version('Gtk', '4.0')"

# Check hardware monitoring
python3 test_hardware.py
```

## 🔄 Differences from Windows Version

| Feature | Windows | Linux |
|---------|---------|-------|
| Language | C# | Python |
| GUI | Windows Forms | GTK4 |
| Hardware | OpenHardwareMonitorLib | psutil + system tools |
| Installation | .exe installer | Package manager + pip |

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

## 🙏 Acknowledgments

- Original Windows version by [DivoomDevelop](https://github.com/DivoomDevelop)
- Hardware monitoring using `psutil` and Linux system tools
- GUI framework: GTK4 and libadwaita

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Run the test script: `python3 test_hardware.py`
3. Create an issue on GitHub

---

**Note**: This is a community port of the original Windows application. For official support, please contact Divoom.
