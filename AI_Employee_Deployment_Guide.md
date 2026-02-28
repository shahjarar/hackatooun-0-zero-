# AI Employee System - Production Deployment Guide

## Table of Contents
1. [Overview](#overview)
2. [System Requirements](#system-requirements)
3. [Pre-Deployment Checklist](#pre-deployment-checklist)
4. [Deployment Steps](#deployment-steps)
5. [Configuration](#configuration)
6. [Service Integration](#service-integration)
7. [Testing and Validation](#testing-and-validation)
8. [Monitoring and Maintenance](#monitoring-and-maintenance)
9. [Troubleshooting](#troubleshooting)
10. [Security Considerations](#security-considerations)
11. [Backup and Recovery](#backup-and-recovery)

## Overview

The AI Employee System is a comprehensive automation platform that provides intelligent task processing, planning, and execution capabilities. This guide provides step-by-step instructions for deploying the system in a production environment.

### System Architecture
- **Task Processing**: Automatic processing of tasks from vault/Inbox/
- **Monitoring**: Real-time dashboard with system metrics
- **Backup**: Automated daily backups with retention policy
- **Skills**: Extensible agent skill framework

### Deployment Components
- 4 executable agent skills
- 2 procedural skills
- 3 automated system processes
- Complete vault architecture
- Security and approval systems

## System Requirements

### Hardware Requirements
- **CPU**: 1 GHz or faster processor (2+ cores recommended)
- **RAM**: Minimum 2 GB, 4+ GB recommended
- **Storage**: 500 MB application space + backup storage
- **Network**: Not required for core operation (needed if using email/linkedin skills)

### Software Requirements
- **Operating System**: Windows 7+, Linux, or macOS
- **Python**: Python 3.10 or higher
- **Dependencies**:
  - watchdog: For file monitoring
  - playwright: For LinkedIn integration (if using linkedin-post skill)
  - Standard Python libraries: os, shutil, zipfile, datetime, glob

### Environment Requirements
- Read/write access to deployment directory
- Sufficient disk space for vault data and backups
- Administrative privileges for scheduled task setup (if applicable)

## Pre-Deployment Checklist

### Before You Begin
- [ ] Verify system meets hardware and software requirements
- [ ] Ensure Python 3.10+ is installed and accessible
- [ ] Verify sufficient disk space for application and data
- [ ] Identify service account user for system processes (if applicable)
- [ ] Prepare environment variable values for required services
- [ ] Plan backup storage location and retention policy
- [ ] Review security requirements and access controls
- [ ] Ensure administrative access for scheduled task configuration

### Required Environment Variables
- [ ] EMAIL_ADDRESS and EMAIL_PASSWORD (for gmail-send skill)
- [ ] LINKEDIN_EMAIL and LINKEDIN_PASSWORD (for linkedin-post skill)
- [ ] Any additional variables for custom integrations

## Deployment Steps

### Step 1: Prepare Deployment Environment
1. Create deployment directory on target system
   ```bash
   # Example for Linux/Mac
   sudo mkdir -p /opt/ai-employee
   sudo chown your-service-user:your-service-group /opt/ai-employee

   # Example for Windows
   mkdir C:\AI_Employee
   # Set appropriate permissions
   ```

2. Verify Python and required packages:
   ```bash
   python --version  # Should show 3.10 or higher
   pip list | grep watchdog
   pip list | grep playwright  # If using LinkedIn skill
   ```

### Step 2: Transfer Application Files
1. Copy all application files to deployment directory
2. Verify all files and directories are transferred:
   ```
   AI_Employee_Vault/
   vault/
   .claude/skills/
   skills/
   scripts/
   watcher.py
   reasoning_workflow.py
   AI_Employee_Complete_System_Summary.md
   AI_Employee_Deployment_Guide.md
   ```

### Step 3: Set File Permissions
```bash
# Linux/Mac example:
chmod +x scripts/*.py
chmod 644 *.py
chmod 644 *.md
chmod 755 scripts/
chmod 755 AI_Employee_Vault/
chmod 755 vault/

# Ensure vault directories are writable by service user
chmod -R 755 AI_Employee_Vault/
chmod -R 755 vault/
```

### Step 4: Create Directories
```bash
# Create backup directory
mkdir -p backups

# Create vault directories if not already present
mkdir -p AI_Employee_Vault/{Inbox,Needs_Action,Done,Needs_Approval}
mkdir -p vault/{Inbox,Needs_Action,Done,Weekly_Planning/{Week_1,Week_2,Week_3,Week_4}}
```

### Step 5: Install Dependencies
```bash
# Install Python dependencies
pip install watchdog

# If using LinkedIn skill
pip install playwright
playwright install  # Install browser binaries
```

### Step 6: Verify File Structure
Run this command to verify all required components are present:
```bash
# Check main components
ls -la *.py *.md
ls -la .claude/skills/
ls -la skills/
ls -la scripts/
ls -la AI_Employee_Vault/
ls -la vault/
ls -la backups/
```

## Configuration

### Environment Variables Setup

#### For Email Integration (gmail-send skill)
```bash
# Linux/Mac
export EMAIL_ADDRESS="your-email@domain.com"
export EMAIL_PASSWORD="app-specific-password"

# Windows PowerShell
$env:EMAIL_ADDRESS = "your-email@domain.com"
$env:EMAIL_PASSWORD = "app-specific-password"
```

#### For LinkedIn Integration (linkedin-post skill)
```bash
# Linux/Mac
export LINKEDIN_EMAIL="your-linkedin-email@domain.com"
export LINKEDIN_PASSWORD="your-linkedin-password"

# Windows PowerShell
$env:LINKEDIN_EMAIL = "your-linkedin-email@domain.com"
$env:LINKEDIN_PASSWORD = "your-linkedin-password"
```

### Scheduling Configuration

#### For Linux/Mac - Cron Jobs
Add to crontab (`crontab -e`):
```bash
# AI Employee Task Processing (every 5 minutes)
*/5 * * * * cd /opt/ai-employee && /usr/bin/python3 scripts/run_ai_employee.py >> /opt/ai-employee/logs/task_processing.log 2>&1

# AI Employee Dashboard Monitoring (every 5 minutes)
*/5 * * * * cd /opt/ai-employee && /usr/bin/python3 scripts/update_dashboard.py >> /opt/ai-employee/logs/dashboard.log 2>&1

# AI Employee Vault Backup (daily at 2:00 AM)
0 2 * * * cd /opt/ai-employee && /usr/bin/python3 scripts/backup_vault.py >> /opt/ai-employee/logs/backup.log 2>&1

# Create log directory
mkdir -p /opt/ai-employee/logs/
```

#### For Windows - Task Scheduler
Create these scheduled tasks using PowerShell:

**Task Processing:**
```powershell
$Action = New-ScheduledTaskAction -Execute "python" -Argument "scripts\run_ai_employee.py"
$Trigger = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 5)
$Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable
$Principal = New-ScheduledTaskPrincipal -UserId "SYSTEM" -LogonType ServiceAccount

Register-ScheduledTask -TaskName "AI-Employee-Task-Processing" -Action $Action -Trigger $Trigger -Settings $Settings -Principal $Principal -Description "Process AI Employee tasks every 5 minutes"
```

**Dashboard Monitoring:**
```powershell
$Action = New-ScheduledTaskAction -Execute "python" -Argument "scripts\update_dashboard.py"
$Trigger = New-ScheduledTaskTrigger -Once -At (Get-Date) -RepetitionInterval (New-TimeSpan -Minutes 5)
$Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable

Register-ScheduledTask -TaskName "AI-Employee-Dashboard-Monitoring" -Action $Action -Trigger $Trigger -Settings $Settings -Principal $Principal -Description "Update AI Employee dashboard every 5 minutes"
```

**Daily Backup:**
```powershell
$Action = New-ScheduledTaskAction -Execute "python" -Argument "scripts\backup_vault.py"
$Trigger = New-ScheduledTaskTrigger -Daily -At "2:00AM"
$Settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable

Register-ScheduledTask -TaskName "AI-Employee-Vault-Backup" -Action $Action -Trigger $Trigger -Settings $Settings -Principal $Principal -Description "Daily backup of AI Employee vault system"
```

### Log Rotation

#### For Linux/Mac
Create `/etc/logrotate.d/ai-employee`:
```bash
/opt/ai-employee/logs/*.log {
    daily
    rotate 30
    compress
    delaycompress
    missingok
    notifempty
    copytruncate
    create 644 your-service-user your-service-group
}
```

## Service Integration

### Systemd Service (Linux - Optional)
For more robust service management, create `/etc/systemd/system/ai-employee.service`:

```ini
[Unit]
Description=AI Employee System
After=network.target

[Service]
Type=oneshot
User=your-service-user
Group=your-service-group
WorkingDirectory=/opt/ai-employee
ExecStart=/usr/bin/python3 scripts/run_ai_employee.py
RemainAfterExit=yes

[Install]
WantedBy=multi-user.target
```

Then enable the service:
```bash
sudo systemctl daemon-reload
sudo systemctl enable ai-employee
```

### Windows Service (Advanced)
For Windows, consider using NSSM (Non-Sucking Service Manager) or other service wrapper tools if requiring true service functionality instead of scheduled tasks.

## Testing and Validation

### Step 1: Verify Installation
```bash
# Verify Python execution
python scripts/run_ai_employee.py --help  # Should show no errors

# Check file permissions
ls -la AI_Employee_Vault/
ls -la vault/
ls -la backups/

# Verify skill structure
ls -la .claude/skills/
ls -la skills/
```

### Step 2: Test Core Functionality
```bash
# Test task processing
echo "# Test Task\nThis is a test." > vault/Inbox/deployment_test.md
python scripts/run_ai_employee.py
ls -la vault/Needs_Action/ | grep test

# Test dashboard update
python scripts/update_dashboard.py
cat vault/Dashboard.md | head -20

# Test backup creation
python scripts/backup_vault.py
ls -la backups/
```

### Step 3: Verify Scheduled Tasks
1. Wait 5 minutes and verify scheduled tasks are running
2. Check log files for execution entries
3. Verify dashboard updates automatically
4. Confirm task processing occurs automatically

### Step 4: Test Skill Functionality
```bash
# Test vault file management
python .claude/skills/vault-file-manager/scripts/move_task.py inbox needs_action deployment_test.md

# Verify human approval (without approval)
python .claude/skills/human-approval/scripts/request_approval.py "test" "test approval" &
sleep 2
ls -la AI_Employee_Vault/Needs_Approval/
```

## Monitoring and Maintenance

### System Monitoring
- Monitor log files regularly:
  - `/opt/ai-employee/logs/task_processing.log`
  - `/opt/ai-employee/logs/dashboard.log`
  - `/opt/ai-employee/logs/backup.log`

- Check system resources:
  - Disk space (especially backups directory)
  - Memory usage during scheduled operations
  - CPU usage during batch operations

### Dashboard Monitoring
- Regularly check `vault/Dashboard.md` for system status
- Monitor pending approvals in `AI_Employee_Vault/Needs_Approval/`
- Verify task processing metrics

### Backup Monitoring
- Verify daily backups are created
- Check backup file integrity periodically
- Monitor backup storage space

### Maintenance Tasks
- Clean up old log files monthly
- Review and archive processed tasks in Done directory
- Verify scheduled tasks are running properly
- Update system documentation as needed

## Troubleshooting

### Common Issues and Solutions

#### Scheduled Tasks Not Running
- **Issue**: Tasks don't execute as scheduled
- **Solution**:
  1. Verify scheduled tasks are enabled
  2. Check working directory in task configuration
  3. Verify Python path is correct
  4. Check user permissions

#### Skills Not Working
- **Issue**: Agent skills fail with credential errors
- **Solution**:
  1. Verify environment variables are properly set
  2. Check environment variable names match requirements
  3. Ensure variables are accessible to scheduled tasks

#### Dashboard Not Updating
- **Issue**: Dashboard shows stale information
- **Solution**:
  1. Check update_dashboard.py execution logs
  2. Verify vault directory permissions
  3. Check for file locking issues

#### Backup Failures
- **Issue**: Backup tasks failing
- **Solution**:
  1. Check backup directory permissions
  2. Verify sufficient disk space
  3. Check backup retention policy

#### File Processing Issues
- **Issue**: Files not being processed from Inbox
- **Solution**:
  1. Check run_ai_employee.py logs
  2. Verify vault/Inbox/ permissions
  3. Confirm scheduled task is running

### Diagnostic Commands
```bash
# Check system status
python -c "import sys; print(f'Python version: {sys.version}')"

# Test all system scripts
for script in scripts/*.py; do
  python -c "import $(basename $script .py)" 2>/dev/null && echo "$script: OK" || echo "$script: ERROR"
done

# Check for missing dependencies
python -c "import watchdog; print('watchdog: OK')" 2>/dev/null || echo "watchdog: Not installed"
python -c "import playwright; print('playwright: OK')" 2>/dev/null || echo "playwright: Not installed"
```

## Security Considerations

### Credential Management
- Use environment variables for all sensitive credentials
- Never store credentials in configuration files
- Use app-specific passwords for email services
- Regularly rotate credentials

### File System Security
- Set appropriate permissions on vault directories
- Ensure backup files are stored securely
- Limit access to system files and directories
- Regular security audits of file permissions

### Network Security
- System operates locally by default
- Skills that require network access should use secure connections
- Monitor network activity if skills use external services

### Access Controls
- Limit access to vault directories
- Use appropriate service accounts for scheduled tasks
- Implement audit logging for sensitive operations
- Regular review of access permissions

## Backup and Recovery

### Backup Strategy
- Daily automated backups of AI_Employee_Vault
- Compressed ZIP format for storage efficiency
- Automatic retention of 5 most recent backups
- Configurable retention policy

### Recovery Procedures
1. **System Recovery**: Restore from daily backup
2. **Data Recovery**: Extract specific files from backup ZIP
3. **Configuration Recovery**: Maintain separate configuration backups

### Backup Validation
- Regular backup integrity checks
- Periodic test restorations
- Monitor backup file sizes for anomalies
- Verify backup completion in logs

---

**Deployment Guide Version**: 1.0
**System Version**: AI Employee Silver Tier
**Last Updated**: February 2026
**Contact**: System Administrator