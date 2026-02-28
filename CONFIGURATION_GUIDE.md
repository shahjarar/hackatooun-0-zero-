# AI Employee System - Configuration Guide

## Table of Contents
1. [Overview](#overview)
2. [Configuration File Structure](#configuration-file-structure)
3. [System Settings](#system-settings)
4. [Directory Configuration](#directory-configuration)
5. [Scheduling Configuration](#scheduling-configuration)
6. [Backup Settings](#backup-settings)
7. [Monitoring Configuration](#monitoring-configuration)
8. [Skills Configuration](#skills-configuration)
9. [Security Settings](#security-settings)
10. [Retention Policies](#retention-policies)
11 [Notifications Setup](#notifications-setup)
12. [API Configuration](#api-configuration)
13. [Development Settings](#development-settings)
14. [Integration Options](#integration-options)
15. [Configuration Validation](#configuration-validation)

## Overview

The AI Employee System uses a JSON configuration file (`ai_employee_config.json`) to control all system behaviors, schedules, security settings, and operational parameters. This guide explains each configuration option and how to modify it safely.

### Default Configuration Location
- `ai_employee_config.json` - Main configuration file
- This file should be in the root directory of your AI Employee installation

## Configuration File Structure

The configuration file is organized into logical sections:

```json
{
  "system": {...},           // Basic system information
  "directories": {...},      // Directory paths and locations
  "scheduling": {...},       // Task scheduling intervals
  "backup": {...},           // Backup system settings
  "monitoring": {...},       // Monitoring and logging
  "skills": {...},           // Skill-specific configurations
  "security": {...},         // Security settings
  "retention": {...},        // Data retention policies
  "notifications": {...},    // Notification settings
  "api": {...},              // API settings (if enabled)
  "development": {...},      // Development/testing options
  "integration": {...}       // External integration settings
}
```

## System Settings

### Fields:
- `name` (string): Name of the system instance (default: "AI_Employee_Vault")
- `version` (string): Configuration schema version (default: "1.0")
- `timezone` (string): Timezone for timestamps (default: "UTC")
- `language` (string): Default language for system messages (default: "en")

### Example:
```json
"system": {
  "name": "AI_Employee_Vault",
  "version": "1.0",
  "timezone": "UTC",
  "language": "en"
}
```

## Directory Configuration

### Fields:
- `vault_base`: Base directory for the main vault
- `inbox`: Directory for new incoming tasks
- `needs_action`: Directory for tasks requiring action
- `done`: Directory for completed tasks
- `needs_approval`: Directory for approval-required tasks
- `development_vault`: Development/testing vault directory
- `backup_directory`: Location for backup files
- `scripts_directory`: Location of system scripts
- `skills_directory`: Location of executable skills
- `procedural_skills_directory`: Location of procedural skills
- `log_directory`: Location for log files
- `dashboard_file`: Path to dashboard file

### Example:
```json
"directories": {
  "vault_base": "AI_Employee_Vault",
  "inbox": "AI_Employee_Vault/Inbox",
  "needs_action": "AI_Employee_Vault/Needs_Action",
  "done": "AI_Employee_Vault/Done",
  "needs_approval": "AI_Employee_Vault/Needs_Approval",
  "backup_directory": "backups",
  "dashboard_file": "vault/Dashboard.md"
}
```

**Important**: Ensure all directory paths exist and have appropriate read/write permissions before starting the system.

## Scheduling Configuration

### Fields:
- `task_processing_interval_minutes` (integer): How often to process tasks (default: 5)
- `dashboard_update_interval_minutes` (integer): How often to update dashboard (default: 5)
- `backup_schedule`: Object containing backup scheduling settings
- `cleanup_schedule`: Object containing cleanup scheduling settings

### Backup Schedule Fields:
- `enabled` (boolean): Whether backup is enabled (default: true)
- `frequency` (string): "daily", "weekly", "monthly" (default: "daily")
- `time` (string): Time in HH:MM format (default: "02:00")
- `day_of_week` (string): Day of week for weekly backups (default: "*")
- `day_of_month` (string): Day of month for monthly backups (default: "*")

### Cleanup Schedule Fields:
- `enabled` (boolean): Whether cleanup is enabled (default: true)
- `frequency` (string): "daily", "weekly" (default: "daily")
- `time` (string): Time in HH:MM format (default: "03:00")

### Example:
```json
"scheduling": {
  "task_processing_interval_minutes": 5,
  "dashboard_update_interval_minutes": 5,
  "backup_schedule": {
    "enabled": true,
    "frequency": "daily",
    "time": "02:00",
    "day_of_week": "*",
    "day_of_month": "*"
  }
}
```

## Backup Settings

### Fields:
- `enabled` (boolean): Enable automated backups (default: true)
- `compression` (boolean): Compress backup files (default: true)
- `format` (string): Backup format ("zip" only currently supported)
- `retention_count` (integer): Number of backups to keep (default: 5)
- `retention_days` (integer): Days to keep backups (default: 30)
- `include_timestamps` (boolean): Include timestamps in backup names (default: true)
- `verify_after_creation` (boolean): Verify backup integrity after creation (default: true)

### Example:
```json
"backup": {
  "enabled": true,
  "compression": true,
  "format": "zip",
  "retention_count": 5,
  "retention_days": 30,
  "include_timestamps": true,
  "verify_after_creation": true
}
```

## Monitoring Configuration

### Fields:
- `dashboard_updates` (boolean): Enable dashboard updates (default: true)
- `logging_enabled` (boolean): Enable system logging (default: true)
- `log_level` (string): "DEBUG", "INFO", "WARNING", "ERROR" (default: "INFO")
- `metrics_collection` (boolean): Collect system metrics (default: true)
- `alert_thresholds`: Object containing alert thresholds

### Alert Threshold Fields:
- `high_tasks_in_inbox` (integer): Alert when tasks exceed this number
- `high_tasks_needs_action` (integer): Alert when tasks exceed this number
- `low_disk_space_mb` (integer): Alert when free space is below this amount

### Example:
```json
"monitoring": {
  "dashboard_updates": true,
  "logging_enabled": true,
  "log_level": "INFO",
  "metrics_collection": true,
  "alert_thresholds": {
    "high_tasks_in_inbox": 50,
    "high_tasks_needs_action": 100,
    "low_disk_space_mb": 100
  }
}
```

## Skills Configuration

### Executable Skills Fields:
- `name` (string): Skill name
- `enabled` (boolean): Whether the skill is enabled
- `required_env_vars` (array): List of required environment variables
- `timeout_seconds` (integer): Execution timeout for the skill

### Procedural Skills Fields:
- `name` (string): Skill name
- `enabled` (boolean): Whether the skill is enabled
- `location` (string): Path to the skill's documentation file

### Example:
```json
"skills": {
  "executable_skills": [
    {
      "name": "gmail-send",
      "enabled": true,
      "required_env_vars": ["EMAIL_ADDRESS", "EMAIL_PASSWORD"],
      "timeout_seconds": 60
    }
  ],
  "procedural_skills": [
    {
      "name": "file-triage",
      "enabled": true,
      "location": "skills/file-triage/SKILL.md"
    }
  ]
}
```

## Security Settings

### Fields:
- `credential_validation` (boolean): Validate credentials before use (default: true)
- `file_permissions_check` (boolean): Check file permissions (default: true)
- `access_logging` (boolean): Log access attempts (default: true)
- `approval_required_for`: Object containing approval requirements

### Approval Required Fields:
- `email_sending` (boolean): Require approval for email sending
- `social_media_posting` (boolean): Require approval for social media posting
- `file_deletion` (boolean): Require approval for file deletion
- `system_configuration_changes` (boolean): Require approval for config changes

### Example:
```json
"security": {
  "credential_validation": true,
  "file_permissions_check": true,
  "access_logging": true,
  "approval_required_for": {
    "email_sending": true,
    "social_media_posting": true
  }
}
```

## Retention Policies

### Fields:
- `inbox_max_age_days` (integer): Maximum age for Inbox files (default: 30)
- `needs_action_max_age_days` (integer): Maximum age for Needs_Action files (default: 90)
- `needs_approval_max_age_days` (integer): Maximum age for approval files (default: 7)
- `done_max_age_days` (integer): Maximum age for Done files (default: 365)
- `auto_archive_done` (boolean): Automatically archive old Done files (default: true)

### Example:
```json
"retention": {
  "inbox_max_age_days": 30,
  "needs_action_max_age_days": 90,
  "needs_approval_max_age_days": 7,
  "done_max_age_days": 365,
  "auto_archive_done": true
}
```

## Notifications Setup

### Fields:
- `enabled` (boolean): Enable notifications (default: false)
- `email_notifications`: Object containing email settings
- `event_types`: Object specifying which events trigger notifications

### Email Notifications Fields:
- `enabled` (boolean): Enable email notifications (default: false)
- `smtp_server` (string): SMTP server address (default: "localhost")
- `smtp_port` (integer): SMTP port (default: 587)
- `sender` (string): Sender email address (default: "ai-employee@localhost")

### Event Types Fields:
- `task_completed` (boolean): Notify on task completion
- `approval_needed` (boolean): Notify when approval is needed
- `system_error` (boolean): Notify on system errors
- `backup_completed` (boolean): Notify when backup completes
- `low_disk_space` (boolean): Notify on low disk space

### Example:
```json
"notifications": {
  "enabled": false,
  "email_notifications": {
    "enabled": false,
    "smtp_server": "localhost",
    "smtp_port": 587,
    "sender": "ai-employee@localhost"
  },
  "event_types": {
    "approval_needed": true,
    "system_error": true,
    "low_disk_space": true
  }
}
```

## API Configuration

### Fields:
- `enabled` (boolean): Enable API interface (default: false)
- `host` (string): Host for API server (default: "localhost")
- `port` (integer): Port for API server (default: 8080)
- `authentication_required` (boolean): Require authentication (default: true)
- `rate_limiting`: Object containing rate limiting settings

### Rate Limiting Fields:
- `enabled` (boolean): Enable rate limiting (default: true)
- `requests_per_minute` (integer): Max requests per minute (default: 60)

### Example:
```json
"api": {
  "enabled": false,
  "host": "localhost",
  "port": 8080,
  "authentication_required": true,
  "rate_limiting": {
    "enabled": true,
    "requests_per_minute": 60
  }
}
```

## Development Settings

### Fields:
- `debug_mode` (boolean): Enable debug output (default: false)
- `test_mode` (boolean): Enable test mode (default: false)
- `development_vault_used` (boolean): Use development vault (default: true)
- `sandbox_enabled` (boolean): Enable sandbox mode (default: false)

### Example:
```json
"development": {
  "debug_mode": false,
  "test_mode": false,
  "development_vault_used": true,
  "sandbox_enabled": false
}
```

## Integration Options

### Fields:
- `external_systems` (array): List of external systems to integrate with
- `webhooks` (array): List of webhooks for event notifications
- `data_exports`: Object containing data export settings

### Data Exports Fields:
- `enabled` (boolean): Enable data exports (default: false)
- `format` (string): Export format ("json", "csv") (default: "json")
- `schedule` (string): Export frequency ("daily", "weekly", "monthly") (default: "weekly")

### Example:
```json
"integration": {
  "external_systems": [],
  "webhooks": [],
  "data_exports": {
    "enabled": false,
    "format": "json",
    "schedule": "weekly"
  }
}
```

## Configuration Validation

### Validating Configuration
To validate your configuration:
1. Ensure the file is valid JSON
2. All required fields are present
3. All directory paths exist and are writable
4. All skill configurations are valid
5. Schedule times are in correct format (HH:MM)
6. All values are within acceptable ranges

### Configuration Updates
1. Always backup the existing configuration before making changes
2. Test configuration changes in development environment first
3. Restart the system for configuration changes to take effect
4. Monitor logs after configuration changes for any errors

### Troubleshooting Configuration Issues
1. Check that the JSON syntax is valid
2. Ensure all referenced directories exist
3. Verify environment variables are properly set for skills that require them
4. Validate that schedule times are correctly formatted
5. Confirm that all file paths are correct and accessible

---

**Configuration Guide Version**: 1.0
**System Version**: AI Employee Silver Tier
**Last Updated**: February 2026