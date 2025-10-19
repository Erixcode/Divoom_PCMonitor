#!/usr/bin/env python3
"""
Setup script for Divoom PC Monitor Tool - Linux Port
"""

from setuptools import setup, find_packages

setup(
    name="divoom-monitor",
    version="1.0.0",
    description="Divoom PC Monitor Tool - Linux Port",
    author="DivoomDevelop",
    author_email="",
    url="https://github.com/DivoomDevelop/DivoomPCMonitorTool",
    packages=find_packages(),
    install_requires=[
        "psutil>=5.9.0",
        "requests>=2.28.0",
        "PyGObject>=3.42.0",
        "pycairo>=1.21.0",
    ],
    entry_points={
        'console_scripts': [
            'divoom-monitor=divoom_monitor:main',
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: POSIX :: Linux",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: System :: Hardware",
        "Topic :: System :: Monitoring",
    ],
    python_requires=">=3.8",
)