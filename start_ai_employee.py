#!/usr/bin/env python3
"""
AI Employee System Startup Script

This script initializes the complete AI Employee system with all components.

Usage:
    python start_ai_employee.py [options]

Options:
    --config FILE    Specify configuration file (default: ai_employee_config.json)
    --no-schedule    Don't start scheduled components
    --debug          Enable debug mode
    --help           Show this help message
"""

import json
import sys
import os
import time
import argparse
from datetime import datetime
from threading import Thread
import subprocess

def load_configuration(config_file="ai_employee_config.json"):
    """Load system configuration from JSON file."""
    try:
        with open(config_file, 'r', encoding='utf-8') as f:
            config = json.load(f)
        print(f"✓ Configuration loaded from {config_file}")
        return config
    except FileNotFoundError:
        print(f"✗ Configuration file {config_file} not found")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"✗ Invalid JSON in configuration file: {e}")
        sys.exit(1)

def verify_directories(config):
    """Verify that all required directories exist."""
    directories = [
        config['directories']['inbox'],
        config['directories']['needs_action'],
        config['directories']['done'],
        config['directories']['needs_approval'],
        config['directories']['backup_directory'],
        config['directories']['log_directory'],
        config['directories']['development_vault']
    ]

    missing_dirs = []
    for directory in directories:
        if not os.path.exists(directory):
            try:
                os.makedirs(directory, exist_ok=True)
                print(f"✓ Created directory: {directory}")
            except OSError:
                missing_dirs.append(directory)

    if missing_dirs:
        print(f"✗ Could not create directories: {missing_dirs}")
        sys.exit(1)
    else:
        print(f"✓ All required directories exist")

def check_skills(config):
    """Verify that all configured skills are available."""
    skills = config['skills']['executable_skills'] + config['skills']['procedural_skills']
    available_skills = []
    missing_skills = []

    for skill in skills:
        skill_name = skill['name']
        if skill['enabled']:
            skill_path = os.path.join(config['directories']['skills_directory'], skill_name)
            if os.path.exists(skill_path):
                available_skills.append(skill_name)
                print(f"✓ Skill '{skill_name}' is available")
            else:
                # Check procedural skills location
                proc_skill_path = os.path.join(config['directories']['procedural_skills_directory'], skill_name)
                if os.path.exists(proc_skill_path):
                    available_skills.append(skill_name)
                    print(f"✓ Procedural skill '{skill_name}' is available")
                else:
                    missing_skills.append(skill_name)

    if missing_skills:
        print(f"⚠ Some skills not found: {missing_skills}")

    return available_skills, missing_skills

def run_component(component_script, config, component_name):
    """Run a system component in a separate thread."""
    try:
        print(f"✓ Starting {component_name}")

        # For simulation, we'll just run the script directly
        # In a real system, you might want to run these in separate processes
        if component_script == "scripts/run_ai_employee.py":
            # This component would run continuously in a real system
            print(f"  {component_name} initialized (would run continuously in production)")
        elif component_script == "scripts/update_dashboard.py":
            # Run once, would be scheduled in production
            result = subprocess.run([sys.executable, component_script],
                                  capture_output=True, text=True, timeout=30)
            if result.returncode == 0:
                print(f"  {component_name} executed successfully")
            else:
                print(f"  ⚠ {component_name} failed: {result.stderr}")
        elif component_script == "scripts/backup_vault.py":
            # Run once, would be scheduled in production
            result = subprocess.run([sys.executable, component_script],
                                  capture_output=True, text=True, timeout=30)
            if result.returncode == 0:
                print(f"  {component_name} executed successfully")
            else:
                print(f"  ⚠ {component_name} failed: {result.stderr}")

    except subprocess.TimeoutExpired:
        print(f"  ⚠ {component_name} timed out")
    except Exception as e:
        print(f"  ⚠ {component_name} error: {str(e)}")

def start_system_components(config, no_schedule=False):
    """Start all system components based on configuration."""
    print("\n🚀 Starting AI Employee System Components...")

    # Start task processing system
    if not no_schedule:
        Thread(target=run_component, args=("scripts/run_ai_employee.py", config, "Task Processing System")).start()
        time.sleep(0.5)

    # Start dashboard monitoring system
    Thread(target=run_component, args=("scripts/update_dashboard.py", config, "Dashboard Monitoring System")).start()
    time.sleep(0.5)

    # Start backup system
    Thread(target=run_component, args=("scripts/backup_vault.py", config, "Backup System")).start()
    time.sleep(0.5)

    print("✅ System components started")

def display_system_status(config):
    """Display current system status based on configuration."""
    print(f"\n📋 AI Employee System Status")
    print(f"   Name: {config['system']['name']}")
    print(f"   Version: {config['system']['version']}")
    print(f"   Timezone: {config['system']['timezone']}")
    print(f"   Language: {config['system']['language']}")

    print(f"\n📂 Directory Configuration:")
    print(f"   Inbox: {config['directories']['inbox']}")
    print(f"   Needs Action: {config['directories']['needs_action']}")
    print(f"   Done: {config['directories']['done']}")
    print(f"   Needs Approval: {config['directories']['needs_approval']}")

    print(f"\n⏰ Scheduling Configuration:")
    print(f"   Task Processing: Every {config['scheduling']['task_processing_interval_minutes']} minutes")
    print(f"   Dashboard Updates: Every {config['scheduling']['dashboard_update_interval_minutes']} minutes")
    print(f"   Backup Time: {config['scheduling']['backup_schedule']['time']}")

    print(f"\n💾 Backup Configuration:")
    print(f"   Enabled: {config['backup']['enabled']}")
    print(f"   Retention: Keep {config['backup']['retention_count']} backups")
    print(f"   Format: {config['backup']['format']}")

    print(f"\n🔧 Active Skills:")
    for skill in config['skills']['executable_skills']:
        if skill['enabled']:
            print(f"   ✅ {skill['name']}")
    for skill in config['skills']['procedural_skills']:
        if skill['enabled']:
            print(f"   ✅ {skill['name']}")

def main():
    """Main startup function."""
    parser = argparse.ArgumentParser(description='AI Employee System Startup')
    parser.add_argument('--config', default='ai_employee_config.json',
                       help='Configuration file to use')
    parser.add_argument('--no-schedule', action='store_true',
                       help='Don\'t start scheduled components')
    parser.add_argument('--debug', action='store_true',
                       help='Enable debug mode')

    args = parser.parse_args()

    print("🤖 AI Employee System Startup")
    print("=" * 50)

    # Load configuration
    config = load_configuration(args.config)

    # Set debug mode if specified
    if args.debug:
        config['development']['debug_mode'] = True
        print("🐛 Debug mode enabled")

    # Verify directories
    verify_directories(config)

    # Check skills availability
    available_skills, missing_skills = check_skills(config)

    # Start system components
    start_system_components(config, args.no_schedule)

    # Display system status
    display_system_status(config)

    print(f"\n🎉 AI Employee System Initialization Complete!")
    print(f"   Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"   Configuration: {args.config}")
    print(f"   Available Skills: {len(available_skills)}")

    if missing_skills:
        print(f"   Missing Skills: {len(missing_skills)}")

    print("\n💡 Next Steps:")
    print("   - Monitor the dashboard at vault/Dashboard.md")
    print("   - Check the logs directory for system activity")
    print("   - Place new tasks in the Inbox directory")
    print("   - Review approval requests in Needs_Approval directory")

if __name__ == "__main__":
    main()