# Installation Guide - Divoom PC Monitor Tool (Linux)

## Quick Start (Fedora 42)

1. **Clone and navigate to the project**:
   ```bash
   git clone https://github.com/DivoomDevelop/DivoomPCMonitorTool.git
   cd DivoomPCMonitorTool
   ```

2. **Run the automatic installer**:
   ```bash
   chmod +x install.sh
   ./install.sh
   ```

3. **Configure hardware sensors** (recommended):
   ```bash
   sudo sensors-detect
   sudo systemctl enable lm-sensors
   sudo systemctl start lm-sensors
   ```

4. **Run the application**:
   ```bash
   python3 divoom_monitor.py
   ```

## Manual Installation

### Step 1: Install System Dependencies

**Fedora/RHEL/CentOS:**
```bash
sudo dnf install python3 python3-pip python3-gobject python3-cairo gtk4 libadwaita lm-sensors hddtemp smartmontools nvidia-settings mesa-utils
```

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-gi python3-gi-cairo gir1.2-gtk-4.0 libadwaita-1-dev lm-sensors hddtemp smartmontools nvidia-settings mesa-utils
```

**Arch Linux:**
```bash
sudo pacman -S python python-pip python-gobject gtk4 libadwaita lm_sensors hddtemp smartmontools nvidia-settings mesa-utils
```

### Step 2: Install Python Dependencies

```bash
pip3 install --user -r requirements.txt
```

### Step 3: Configure Hardware Sensors

```bash
# Run sensor detection
sudo sensors-detect

# Enable and start lm-sensors service
sudo systemctl enable lm-sensors
sudo systemctl start lm-sensors

# Test sensors
sensors
```

### Step 4: Install Desktop Integration (Optional)

```bash
# Copy desktop file
cp divoom-monitor.desktop ~/.local/share/applications/
update-desktop-database ~/.local/share/applications/

# Make executable
chmod +x divoom_monitor.py
```

## Hardware-Specific Setup

### NVIDIA GPU Support

```bash
# Install NVIDIA drivers (if not already installed)
sudo dnf install akmod-nvidia

# Reboot system
sudo reboot

# Verify installation
nvidia-smi
```

### AMD GPU Support

```bash
# Install AMD drivers
sudo dnf install xorg-x11-drv-amdgpu

# Check sensors
sensors | grep -i amd
```

### HDD Temperature Support

```bash
# Install additional tools
sudo dnf install smartmontools

# Enable hddtemp service
sudo systemctl enable hddtemp
sudo systemctl start hddtemp

# Test HDD temperature
sudo hddtemp /dev/sda
```

## Testing Installation

1. **Test hardware monitoring**:
   ```bash
   python3 test_hardware.py
   ```

2. **Run the main application**:
   ```bash
   python3 divoom_monitor.py
   ```

## Troubleshooting

### Common Issues

1. **"No module named 'gi'" error**:
   - Install PyGObject: `sudo dnf install python3-gobject`

2. **Hardware sensors not detected**:
   - Run `sudo sensors-detect`
   - Start lm-sensors: `sudo systemctl start lm-sensors`

3. **Permission denied for hardware access**:
   - Add user to sensors group: `sudo usermod -a -G sensors $USER`
   - Log out and back in

4. **GPU temperature not detected**:
   - For NVIDIA: Install drivers and check `nvidia-smi`
   - For AMD: Install drivers and check `sensors`

5. **Application won't start**:
   - Check GTK4 installation: `pkg-config --modversion gtk4`
   - Verify Python dependencies: `pip3 list`

### Debug Mode

Run with debug output:
```bash
python3 -u divoom_monitor.py 2>&1 | tee divoom_debug.log
```

## Uninstallation

```bash
# Remove Python packages
pip3 uninstall psutil requests PyGObject pycairo

# Remove desktop file
rm ~/.local/share/applications/divoom-monitor.desktop
update-desktop-database ~/.local/share/applications/

# Remove system packages (optional)
sudo dnf remove lm-sensors hddtemp smartmontools
```

## System Requirements

- **OS**: Linux (tested on Fedora 42)
- **Python**: 3.8 or higher
- **RAM**: 512MB minimum
- **Storage**: 100MB for installation
- **Network**: WiFi/Ethernet connection to Divoom device

## Hardware Compatibility

### CPU Temperature
- Intel processors (Core i3/5/7/9, Xeon)
- AMD processors (Ryzen, Threadripper, EPYC)
- ARM processors (limited support)

### GPU Temperature
- NVIDIA GPUs (GTX/RTX series)
- AMD GPUs (RX series, Radeon)
- Intel integrated graphics (limited)

### Storage
- SATA HDDs/SSDs
- NVMe SSDs
- M.2 drives

## Support

For issues and questions:
1. Check the troubleshooting section above
2. Run the test script: `python3 test_hardware.py`
3. Check system logs: `journalctl -u divoom-monitor`
4. Create an issue on GitHub