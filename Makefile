# Makefile for Divoom PC Monitor Tool - Linux Port

.PHONY: all install uninstall test clean help

# Variables
PYTHON = python3
PIP = pip3
INSTALL_DIR = /usr/local
USER_HOME = $(HOME)
DESKTOP_DIR = $(USER_HOME)/.local/share/applications

# Default target
all: test

# Install the application
install: install-deps install-app install-desktop

# Install system dependencies (Fedora)
install-deps:
	@echo "Installing system dependencies..."
	sudo dnf install -y python3 python3-pip python3-gobject python3-cairo gtk4 libadwaita lm-sensors hddtemp smartmontools nvidia-settings mesa-utils

# Install Python dependencies
install-python-deps:
	@echo "Installing Python dependencies..."
	$(PIP) install --user -r requirements.txt

# Install application files
install-app: install-python-deps
	@echo "Installing application files..."
	chmod +x divoom_monitor.py
	chmod +x test_hardware.py

# Install desktop integration
install-desktop:
	@echo "Installing desktop integration..."
	mkdir -p $(DESKTOP_DIR)
	cp divoom-monitor.desktop $(DESKTOP_DIR)/
	update-desktop-database $(DESKTOP_DIR)/

# Configure hardware sensors
configure-sensors:
	@echo "Configuring hardware sensors..."
	sudo sensors-detect --auto
	sudo systemctl enable lm-sensors
	sudo systemctl start lm-sensors

# Test hardware monitoring
test:
	@echo "Testing hardware monitoring..."
	$(PYTHON) test_hardware.py

# Run the application
run:
	@echo "Starting Divoom PC Monitor..."
	$(PYTHON) divoom_monitor.py

# Create systemd service (optional)
install-service:
	@echo "Installing systemd service..."
	sudo cp divoom-monitor.service /etc/systemd/system/
	sudo systemctl daemon-reload
	sudo systemctl enable divoom-monitor@$(USER).service

# Uninstall the application
uninstall: uninstall-desktop uninstall-python-deps
	@echo "Divoom PC Monitor uninstalled"

# Uninstall desktop integration
uninstall-desktop:
	@echo "Removing desktop integration..."
	rm -f $(DESKTOP_DIR)/divoom-monitor.desktop
	update-desktop-database $(DESKTOP_DIR)/

# Uninstall Python dependencies
uninstall-python-deps:
	@echo "Removing Python dependencies..."
	$(PIP) uninstall -y psutil requests PyGObject pycairo

# Clean temporary files
clean:
	@echo "Cleaning temporary files..."
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	rm -f *.log

# Show help
help:
	@echo "Divoom PC Monitor Tool - Linux Port"
	@echo ""
	@echo "Available targets:"
	@echo "  all          - Run tests (default)"
	@echo "  install      - Install application and dependencies"
	@echo "  install-deps - Install system dependencies (Fedora)"
	@echo "  install-app  - Install application files"
	@echo "  install-desktop - Install desktop integration"
	@echo "  configure-sensors - Configure hardware sensors"
	@echo "  test         - Test hardware monitoring"
	@echo "  run          - Run the application"
	@echo "  install-service - Install systemd service"
	@echo "  uninstall    - Uninstall application"
	@echo "  clean        - Clean temporary files"
	@echo "  help         - Show this help"
	@echo ""
	@echo "Quick start:"
	@echo "  make install && make configure-sensors && make run"