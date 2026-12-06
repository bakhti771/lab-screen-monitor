# EduLab Monitor

A lightweight, open-source classroom and computer lab monitoring utility designed for universities, schools, and IT administrators.

## Overview
Managing dozens of workstations in university computer labs often requires expensive proprietary software. **EduLab Monitor** aims to provide a simple, transparent, and self-hosted alternative for monitoring workstation status, system metrics, and lab readiness in real time.

## Features
- Cross-platform workstation status reporting (CPU, RAM, uptime, network state)
- Lightweight Python agent with minimal resource overhead
- JSON-based telemetry output ready for central dashboard integration
- Easy deployment across Windows and Linux lab machines

## Quick Start

```bash
git clone [https://github.com/bakhti771/lab-screen-monitor.git](https://github.com/bakhti771/lab-screen-monitor.git)
cd lab-screen-monitor
python3 agent.py
