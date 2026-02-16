"""
Security Vulnerability Detection Framework
Core configuration module
"""

import os
import psutil

# Logging Configuration
LOGGING_ENABLED = True
LOG_FILES = {
    "general": "logs/security_logs.log",
    "monitoring": "logs/monitoring_log.txt",
    "logins": "logs/login_attempts.log",
    "patching": "logs/patching_log.txt",
    "firewall": "logs/firewall_rules.log",
}

# Network Settings
NETWORK_INTERFACE = os.getenv("NETWORK_INTERFACE", "eth0")
HIGH_BANDWIDTH_THRESHOLD = int(os.getenv("HIGH_BANDWIDTH_THRESHOLD", 1000000))

# Monitoring Thresholds
CPU_USAGE_THRESHOLD = int(os.getenv("CPU_USAGE_THRESHOLD", 80))
MEMORY_USAGE_THRESHOLD = int(os.getenv("MEMORY_USAGE_THRESHOLD", 80))

# Attack Simulation
ENABLE_ATTACK_SIMULATIONS = os.getenv("ENABLE_ATTACK_SIMULATIONS", "True").lower() == "true"
SIMULATIONS = {
    "buffer_overflow": os.getenv("SIMULATE_BUFFER_OVERFLOW", "True").lower() == "true",
    "trapdoor_backdoor": os.getenv("SIMULATE_TRAPDOOR_BACKDOOR", "True").lower() == "true",
    "cache_poisoning": os.getenv("SIMULATE_CACHE_POISONING", "True").lower() == "true"
}

# Prevention Settings
ENABLE_FIREWALL_RULES = os.getenv("ENABLE_FIREWALL_RULES", "True").lower() == "true"
ENABLE_MITIGATION = os.getenv("ENABLE_MITIGATION", "True").lower() == "true"
AUTO_PATCHING_ENABLED = os.getenv("AUTO_PATCHING_ENABLED", "True").lower() == "true"

# Dashboard Configuration
DASHBOARD_PORT = int(os.getenv("DASHBOARD_PORT", 5000))
DASHBOARD_DEBUG_MODE = os.getenv("DASHBOARD_DEBUG_MODE", "True").lower() == "true"

# Email Notifications
EMAIL_NOTIFICATIONS_ENABLED = os.getenv("EMAIL_NOTIFICATIONS_ENABLED", "False").lower() == "true"
EMAIL_SMTP_SERVER = os.getenv("EMAIL_SMTP_SERVER", "smtp.example.com")
EMAIL_PORT = int(os.getenv("EMAIL_PORT", 587))
EMAIL_USERNAME = os.getenv("EMAIL_USERNAME", "your_email@example.com")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD", "your_password")
