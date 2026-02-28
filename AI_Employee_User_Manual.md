# AI Employee System - User Manual

## Table of Contents
1. [Introduction](#introduction)
2. [System Overview](#system-overview)
3. [Getting Started](#getting-started)
4. [Working with Tasks](#working-with-tasks)
5. [Skills and Capabilities](#skills-and-capabilities)
6. [Monitoring and Dashboard](#monitoring-and-dashboard)
7. [Approval Process](#approval-process)
8. [File Management](#file-management)
9. [Troubleshooting](#troubleshooting)
10. [Best Practices](#best-practices)
11. [Security Guidelines](#security-guidelines)

## Introduction

The AI Employee System is an intelligent automation platform designed to streamline task processing, planning, and execution. This system provides a comprehensive workflow that handles various types of tasks through an automated process while maintaining human oversight for sensitive operations.

### Purpose
- Automate routine task processing and planning
- Provide structured workflow management
- Enable human oversight for sensitive operations
- Maintain comprehensive task tracking and documentation

### Key Benefits
- Reduced manual task processing
- Consistent task planning and execution
- Real-time system monitoring
- Automated data backup and protection
- Secure credential management

## System Overview

### Architecture
The AI Employee System operates on a vault-based architecture with four primary directories:

#### Vault Directories
- **Inbox**: New tasks awaiting processing
- **Needs_Action**: Tasks requiring processing or action
- **Done**: Completed tasks and documentation
- **Needs_Approval**: Tasks requiring human approval

#### System Components
- **Task Processing**: Automated task analysis and planning
- **Dashboard Monitoring**: Real-time system status
- **Backup System**: Automated data protection
- **Skill Framework**: Extensible automation capabilities

## Getting Started

### First-Time Setup
1. Ensure system requirements are met
2. Verify all directories exist and are accessible
3. Review and configure environment variables if using email/linkedin skills
4. Check that scheduled tasks are enabled (if applicable)

### Initial System Check
1. Navigate to the vault directory
2. Verify the Dashboard file is updating regularly
3. Confirm backup files are being created in the backups directory
4. Check that system scripts are functioning properly

### Understanding the Workflow
1. **Task Input**: Place .md files in the Inbox directory
2. **Automatic Processing**: System processes tasks every 5 minutes
3. **Plan Generation**: Detailed plans created in Needs_Action
4. **Human Review**: Approvals required for sensitive tasks
5. **Completion**: Tasks moved to Done when completed

## Working with Tasks

### Adding New Tasks
1. Create a new .md file with your task requirements
2. Save it in the appropriate vault directory (usually Inbox)
3. Ensure the file has proper formatting for best results

### Recommended Task File Format
```markdown
# Task Title

Brief description of what needs to be done.

## Requirements
- Specific requirement 1
- Specific requirement 2
- Any special instructions

## Expected Output
What should be produced as a result
```

### Processing Tasks
- The system automatically detects new .md files in the Inbox
- Tasks are analyzed and detailed plans are created
- Plans include objectives, steps, priority, and approval requirements
- Monitor the Dashboard for processing status

### Task Status Tracking
- **Inbox**: New tasks awaiting processing
- **Needs_Action**: Tasks with created plans awaiting execution
- **Done**: Completed tasks
- **Needs_Approval**: Tasks requiring human oversight

## Skills and Capabilities

### Executable Skills

#### gmail-send
- **Purpose**: Send emails using SMTP
- **Usage**: Requires EMAIL_ADDRESS and EMAIL_PASSWORD environment variables
- **Process**: Call the skill with recipient, subject, and body
- **Security**: Credentials managed via environment variables

#### linkedin-post
- **Purpose**: Create LinkedIn posts using browser automation
- **Usage**: Requires LINKEDIN_EMAIL and LINKEDIN_PASSWORD environment variables
- **Process**: Provide content for the LinkedIn post
- **Security**: Credentials managed via environment variables

#### vault-file-manager
- **Purpose**: Move files between vault directories
- **Usage**: Specify source, destination, and filename
- **Process**: `python move_task.py <source> <destination> <filename>`
- **Sources/Destinations**: inbox, needs_action, done

#### human-approval
- **Purpose**: Handle human approval for sensitive actions
- **Usage**: Creates approval request files in Needs_Approval
- **Process**: System waits for APPROVED or REJECTED response
- **Security**: Ensures human oversight for sensitive operations

### Procedural Skills

#### file-triage
- **Purpose**: Guidelines for classifying incoming files
- **Process**: Decision matrix for routing files appropriately
- **Usage**: Follow the documented procedures for file management

#### task-planner
- **Purpose**: Framework for breaking down complex tasks
- **Process**: Structured approach to task analysis and planning
- **Usage**: System automatically applies this framework

## Monitoring and Dashboard

### Dashboard Access
- Location: `vault/Dashboard.md`
- Updates: Every 5 minutes automatically
- Content: Real-time system status and metrics

### Dashboard Sections

#### System Overview
- Current system status
- Last update timestamp
- System uptime information

#### Task Status Overview
- Counts of files in each vault directory
- Status indicators for each directory
- Quick reference to system load

#### Task Processing Metrics
- Tasks processed today
- Active plans count
- Pending approvals
- Average processing time

#### Recent Activity
- Timeline of recent system activity
- File creation and processing events
- Timestamps for all major events

#### System Components Status
- Status of all major system components
- Operational indicators
- Health check status

### Monitoring Best Practices
- Check dashboard regularly for system health
- Monitor pending approvals that require attention
- Review processing metrics for optimization opportunities
- Use quick actions as a to-do list

## Approval Process

### When Approval is Required
- The system automatically determines when human approval is needed
- Sensitive operations trigger approval requirements
- User-defined approval thresholds can be configured

### Approval Workflow
1. System creates approval request in Needs_Approval directory
2. Request includes action details and context
3. Human reviewer adds "APPROVED" or "REJECTED" to the file
4. System detects approval status and proceeds accordingly

### Managing Approvals
- Regularly check Needs_Approval directory
- Review approval requests promptly
- Add appropriate response to approval files
- Monitor completion status in dashboard

## File Management

### Directory Structure
```
AI_Employee_Vault/
├── Inbox/           # New incoming tasks
├── Needs_Action/    # Tasks requiring action
├── Done/            # Completed tasks
└── Needs_Approval/  # Tasks requiring human approval

vault/               # Development/testing vault
├── Inbox/
├── Needs_Action/
├── Done/
└── Weekly_Planning/
```

### File Naming Conventions
- Use descriptive names for task files
- Include relevant dates when appropriate
- Use .md extension for all task files
- Follow consistent formatting for best processing

### File Organization Best Practices
- Place new tasks in Inbox directory
- Allow system to process and move files automatically
- Archive completed tasks to Done directory
- Keep approval requests in Needs_Approval until resolved

## Troubleshooting

### Common Issues

#### Tasks Not Processing
**Symptoms**: Files remain in Inbox without processing
**Solutions**:
- Verify scheduled task is running
- Check system logs for errors
- Ensure proper file permissions
- Confirm files have .md extension

#### Dashboard Not Updating
**Symptoms**: Dashboard shows stale information
**Solutions**:
- Check dashboard update script execution
- Verify vault directory permissions
- Review dashboard update logs

#### Skills Not Working
**Symptoms**: Specific skills fail with credential errors
**Solutions**:
- Verify environment variables are set
- Check credential accuracy
- Ensure variables are accessible to system processes

#### Backup Issues
**Symptoms**: Backup files not being created
**Solutions**:
- Check backup script execution
- Verify backup directory permissions
- Confirm sufficient disk space

### Diagnostic Commands
```bash
# Check system status
python scripts/run_ai_employee.py

# Update dashboard manually
python scripts/update_dashboard.py

# Create backup manually
python scripts/backup_vault.py

# List all vault files
ls -la AI_Employee_Vault/Inbox/
ls -la AI_Employee_Vault/Needs_Action/
ls -la AI_Employee_Vault/Done/
ls -la AI_Employee_Vault/Needs_Approval/
```

### Support Information
- Check system logs first: logs directory
- Verify file permissions on vault directories
- Confirm environment variables are properly set
- Review scheduled task configurations

## Best Practices

### Task Creation Best Practices
- Use clear, descriptive titles for task files
- Include specific requirements and expected outputs
- Provide sufficient context for task completion
- Use consistent formatting for better processing

### System Operation Best Practices
- Monitor dashboard regularly for system status
- Process approval requests promptly
- Review completed tasks in Done directory periodically
- Maintain system logs for troubleshooting

### Data Management Best Practices
- Regularly archive old completed tasks
- Monitor disk space for vault and backup directories
- Verify backup integrity periodically
- Keep system documentation updated

### Security Best Practices
- Use strong, unique credentials for all services
- Rotate environment variables regularly
- Limit access to vault directories
- Monitor system logs for unusual activity

## Security Guidelines

### Credential Management
- Store all credentials in environment variables
- Never hardcode credentials in files
- Use app-specific passwords when available
- Rotate credentials regularly

### Access Controls
- Limit access to vault directories
- Use appropriate user accounts for system operations
- Regularly review directory permissions
- Monitor access logs when available

### Data Protection
- Leverage automated backup system
- Verify backup integrity regularly
- Encrypt sensitive data when stored externally
- Maintain multiple backup copies when possible

### System Security
- Keep system software updated
- Monitor system logs for security events
- Limit network access for internal operations
- Use secure protocols when connecting externally

---

**User Manual Version**: 1.0
**System Version**: AI Employee Silver Tier
**Last Updated**: February 2026
**Support**: System Administrator