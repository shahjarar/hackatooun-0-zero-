# AI Employee System Documentation

## Table of Contents
1. [Overview](#overview)
2. [System Architecture](#system-architecture)
3. [Vault System](#vault-system)
4. [File Watcher System](#file-watcher-system)
5. [Reasoning Workflow System](#reasoning-workflow-system)
6. [Agent Skills](#agent-skills)
7. [Security Guidelines](#security-guidelines)
8. [Operation Procedures](#operation-procedures)
9. [Troubleshooting](#troubleshooting)
10. [Maintenance](#maintenance)

## Overview

The AI Employee System is a comprehensive workspace for AI agents that automates task processing, planning, and execution. The system follows a structured workflow to handle various types of tasks while maintaining proper oversight and security.

### Key Features
- Automated file processing and response generation
- Structured task planning and execution
- Human-in-the-loop approval system
- Secure credential management
- Extensible skill architecture

## System Architecture

### Core Components
```
AI_Employee_Vault/
├── Inbox/           # New incoming tasks
├── Needs_Action/    # Tasks requiring processing
├── Done/            # Completed tasks
└── Needs_Approval/  # Tasks requiring human approval

.claude/skills/
├── gmail-send/
├── linkedin-post/
├── vault-file-manager/
└── human-approval/
```

### Workflow Components
- **File Watcher**: Monitors `vault/Inbox/` and creates response files
- **Reasoning Workflow**: Creates detailed task plans
- **Agent Skills**: Execute specific actions
- **Workflow Scripts**: Handle task movement and approvals

## Vault System

### Directory Structure
The vault system provides a structured approach to task management:

- **Inbox/**: New tasks and documents arrive here
- **Needs_Action/**: Items requiring processing or action
- **Done/**: Completed tasks and documentation
- **Needs_Approval/**: Tasks requiring human oversight

### File Naming Convention
- `.md` files for all task documentation
- Timestamp-based naming for plan files: `Plan_YYYYMMDD_HHMMSS.md`
- Response files: `response_[original_filename].md`

### File Movement
Use the vault-file-manager skill to move files between directories:
```bash
python .claude/skills/vault-file-manager/scripts/move_task.py <source> <destination> <filename>
```

## File Watcher System

### Purpose
Automatically detects new .md files in the `vault/Inbox/` directory and creates standardized response files in `vault/Needs_Action/`.

### Configuration
- Monitors: `vault/Inbox/`
- Response location: `vault/Needs_Action/`
- File type: `.md` files only

### Response Format
Response files contain:
- Title: "# Response to: [original_filename]"
- Summary: Explanation of original content
- Original Content: Copy of original file content
- Next Steps: Actionable items

### Usage
Run the file watcher:
```bash
python watcher.py
```

## Reasoning Workflow System

### Purpose
Creates detailed execution plans for tasks that appear in `vault/Inbox/`.

### Output Format
Plan files contain:
- **Original Task**: Complete content of the source task
- **Objective**: Clear statement of the goal
- **Step-by-Step Plan**: Detailed action items
- **Priority**: High/Medium/Low classification
- **Requires Human Approval?**: Yes/No assessment
- **Suggested Output**: Expected deliverables

### Usage
Run the reasoning workflow:
```bash
python reasoning_workflow.py
```

## Agent Skills

### gmail-send
**Purpose**: Send emails using SMTP
- **Script**: `.claude/skills/gmail-send/scripts/send_email.py`
- **Environment Variables**: `EMAIL_ADDRESS`, `EMAIL_PASSWORD`
- **Usage**: `python send_email.py <to> <subject> <body>`

### linkedin-post
**Purpose**: Create LinkedIn posts using browser automation
- **Script**: `.claude/skills/linkedin-post/scripts/post_linkedin.py`
- **Environment Variables**: `LINKEDIN_EMAIL`, `LINKEDIN_PASSWORD`
- **Dependencies**: Playwright
- **Usage**: `python post_linkedin.py <content>`

### vault-file-manager
**Purpose**: Move files between vault directories
- **Script**: `.claude/skills/vault-file-manager/scripts/move_task.py`
- **Usage**: `python move_task.py <source> <destination> <filename>`
- **Sources/Destinations**: inbox, needs_action, done

### human-approval
**Purpose**: Handle human approval for sensitive actions
- **Script**: `.claude/skills/human-approval/scripts/request_approval.py`
- **Usage**: `python request_approval.py <action> <details>`
- **Process**: Creates approval file and waits for human response

### Procedural Skills
- **file-triage**: Guidelines for classifying incoming files
- **task-planner**: Framework for breaking down complex tasks

## Security Guidelines

### Environment Variables
- Never hardcode credentials
- Use environment variables for all sensitive information
- Document required variables in skill documentation
- Use platform-specific secure storage when available

### Required Environment Variables
- `EMAIL_ADDRESS` and `EMAIL_PASSWORD` for gmail-send
- `LINKEDIN_EMAIL` and `LINKEDIN_PASSWORD` for linkedin-post

### Approval System
- Use human-approval for sensitive operations
- Default to requiring approval if uncertain
- Maintain audit logs of all operations

## Operation Procedures

### Startup Sequence
1. Ensure all environment variables are set
2. Start vault file monitoring systems
3. Verify all directories exist
4. Start the file watcher
5. Start the reasoning workflow

### Daily Operations
- Monitor `vault/Inbox/` for new items
- Process `vault/Needs_Approval/` items regularly
- Move completed tasks to `vault/Done/`
- Review plan files in `vault/Needs_Action/`

### Creating New Tasks
1. Place .md files in `vault/Inbox/`
2. System will automatically generate response and plan
3. Review plan files before execution
4. Use appropriate skills for execution

## Troubleshooting

### Common Issues

#### Environment Variables Not Set
- **Issue**: Skills fail with credential errors
- **Solution**: Set required environment variables before running skills

#### File Watcher Not Responding
- **Issue**: New files in Inbox aren't processed
- **Solution**: Verify the watcher.py process is running

#### Playwright Not Working
- **Issue**: LinkedIn post skill fails
- **Solution**: Verify Playwright is installed: `python -m playwright install`

#### Directory Missing
- **Issue**: Skills fail due to missing directories
- **Solution**: Create required directories: `mkdir -p vault/{Inbox,Needs_Action,Done,Needs_Approval}`

### Log Files
- Process outputs may be logged in system temporary directories
- Check process return codes for error information
- Use verbose logging for debugging

## Maintenance

### Regular Maintenance Tasks
- Clean up old files in `Done/` directory
- Review and archive completed approval requests
- Update skill documentation as needed
- Monitor system performance

### Backup Procedures
- Regular backup of the entire vault system
- Export skill configurations
- Document environment variable requirements

### System Updates
- Update Python dependencies regularly
- Review and update skill implementations
- Test all systems after updates
- Update documentation as needed

### Performance Monitoring
- Monitor file processing times
- Track approval workflow efficiency
- Measure system resource usage
- Optimize based on usage patterns

## Deployment Considerations

### Production Setup
- Use proper environment management
- Implement proper logging
- Set up monitoring and alerts
- Ensure robust error handling

### Security in Production
- Rotate credentials regularly
- Implement access controls
- Use secure credential storage
- Audit all operations

### Scaling Considerations
- Monitor system resource usage
- Implement load balancing if needed
- Consider parallel processing for high volumes
- Plan for increased storage needs

---
**Document Version**: 1.0
**Last Updated**: February 2026
**System Version**: AI Employee Silver Tier