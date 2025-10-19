#!/usr/bin/env python3
"""
Test script for hardware monitoring functionality
"""

import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from divoom_monitor import HardwareMonitor

def test_hardware_monitoring():
    """Test hardware monitoring functions"""
    print("Testing Divoom PC Monitor Hardware Detection...")
    print("=" * 50)
    
    monitor = HardwareMonitor()
    
    print("CPU Temperature:", monitor.get_cpu_temperature())
    print("CPU Usage:", monitor.get_cpu_usage())
    print("GPU Temperature:", monitor.get_gpu_temperature())
    print("GPU Usage:", monitor.get_gpu_usage())
    print("RAM Usage:", monitor.get_ram_usage())
    print("HDD Temperature:", monitor.get_hdd_temperature())
    
    print("\n" + "=" * 50)
    print("Hardware monitoring test completed!")
    print("\nIf you see '--' for some values, it means:")
    print("- The hardware sensor is not available")
    print("- Required tools are not installed")
    print("- Permission issues (try running with sudo)")
    print("\nTo install missing tools:")
    print("sudo dnf install lm-sensors hddtemp smartmontools nvidia-settings")

if __name__ == '__main__':
    test_hardware_monitoring()