#!/bin/bash
# Installation script for Divoom PC Monitor Tool - Linux Port

set -e

echo "Installing Divoom PC Monitor Tool for Linux..."

# Check if running on Fedora
if [ -f /etc/fedora-release ]; then
    echo "Detected Fedora Linux"
    
    # Update package database
    echo "Updating package database..."
    sudo dnf update -y
    
    # Install required system packages
    echo "Installing system dependencies..."
    sudo dnf install -y \
        python3 \
        python3-pip \
        python3-gobject \
        python3-cairo \
        gtk4 \
        libadwaita \
        lm-sensors \
        hddtemp \
        smartmontools \
        nvidia-settings \
        mesa-utils
    
    # Install Python dependencies
    echo "Installing Python dependencies..."
    pip3 install --user -r requirements.txt
    
    # Make the script executable
    chmod +x divoom_monitor.py
    
    # Create desktop entry
    echo "Creating desktop entry..."
    mkdir -p ~/.local/share/applications
    cat > ~/.local/share/applications/divoom-monitor.desktop << EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=Divoom PC Monitor
Comment=Monitor PC hardware and send data to Divoom TimeGate devices
Exec=python3 $(pwd)/divoom_monitor.py
Icon=applications-system
Terminal=false
Categories=System;Monitor;
EOF
    
    echo "Installation completed successfully!"
    echo ""
    echo "To run the application:"
    echo "  python3 divoom_monitor.py"
    echo ""
    echo "Or find 'Divoom PC Monitor' in your applications menu."
    echo ""
    echo "Note: You may need to run 'sudo sensors-detect' to configure hardware sensors."
    
else
    echo "This script is designed for Fedora Linux."
    echo "For other distributions, please install the following packages manually:"
    echo "  - python3"
    echo "  - python3-pip"
    echo "  - python3-gobject"
    echo "  - python3-cairo"
    echo "  - gtk4"
    echo "  - libadwaita"
    echo "  - lm-sensors"
    echo "  - hddtemp"
    echo "  - smartmontools"
    echo "  - nvidia-settings (for NVIDIA GPUs)"
    echo "  - mesa-utils (for AMD GPUs)"
    echo ""
    echo "Then run: pip3 install -r requirements.txt"
fi