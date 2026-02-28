@echo off
REM AI Employee System Startup Script (Windows)

REM Configuration
set CONFIG_FILE=ai_employee_config.json
set SCRIPT_DIR=%~dp0
set LOG_FILE=%SCRIPT_DIR%logs\startup.log

REM Check if config file exists
if not exist "%CONFIG_FILE%" (
    echo [91m✗[0m Configuration file %CONFIG_FILE% not found
    exit /b 1
)

echo [94m🤖 AI Employee System Startup[0m
echo ===========================================

REM Create log directory
if not exist "logs" mkdir logs

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo [91m✗[0m Python is not installed or not in PATH
    exit /b 1
)

echo [92m✓[0m Configuration file found: %CONFIG_FILE%

REM Check if required directories exist and create them
echo [96mℹ[0m Verifying directories...
if not exist "AI_Employee_Vault\Inbox" mkdir "AI_Employee_Vault\Inbox"
echo [92m✓[0m Directory exists: AI_Employee_Vault\Inbox

if not exist "AI_Employee_Vault\Needs_Action" mkdir "AI_Employee_Vault\Needs_Action"
echo [92m✓[0m Directory exists: AI_Employee_Vault\Needs_Action

if not exist "AI_Employee_Vault\Done" mkdir "AI_Employee_Vault\Done"
echo [92m✓[0m Directory exists: AI_Employee_Vault\Done

if not exist "AI_Employee_Vault\Needs_Approval" mkdir "AI_Employee_Vault\Needs_Approval"
echo [92m✓[0m Directory exists: AI_Employee_Vault\Needs_Approval

if not exist "vault\Inbox" mkdir "vault\Inbox"
echo [92m✓[0m Directory exists: vault\Inbox

if not exist "vault\Needs_Action" mkdir "vault\Needs_Action"
echo [92m✓[0m Directory exists: vault\Needs_Action

if not exist "vault\Done" mkdir "vault\Done"
echo [92m✓[0m Directory exists: vault\Done

if not exist "vault\Weekly_Planning\Week_1" mkdir "vault\Weekly_Planning\Week_1"
if not exist "vault\Weekly_Planning\Week_2" mkdir "vault\Weekly_Planning\Week_2"
if not exist "vault\Weekly_Planning\Week_3" mkdir "vault\Weekly_Planning\Week_3"
if not exist "vault\Weekly_Planning\Week_4" mkdir "vault\Weekly_Planning\Week_4"
echo [92m✓[0m Directory exists: vault\Weekly_Planning

if not exist "backups" mkdir "backups"
echo [92m✓[0m Directory exists: backups

if not exist "logs" mkdir "logs"
echo [92m✓[0m Directory exists: logs

REM Check if required scripts exist
if not exist "scripts\run_ai_employee.py" (
    echo [91m✗[0m Required script scripts\run_ai_employee.py not found
    exit /b 1
)
echo [92m✓[0m Script found: scripts\run_ai_employee.py

if not exist "scripts\update_dashboard.py" (
    echo [91m✗[0m Required script scripts\update_dashboard.py not found
    exit /b 1
)
echo [92m✓[0m Script found: scripts\update_dashboard.py

if not exist "scripts\backup_vault.py" (
    echo [91m✗[0m Required script scripts\backup_vault.py not found
    exit /b 1
)
echo [92m✓[0m Script found: scripts\backup_vault.py

REM Start the system with the Python startup script
echo [96mℹ[0m Starting AI Employee System components...
python start_ai_employee.py --config "%CONFIG_FILE%"

REM Add to log file
echo %date% %time% - AI Employee System startup completed >> "%LOG_FILE%"

echo.
echo [92m✓[0m AI Employee System startup completed!
echo.
echo [96mℹ[0m Next steps:
echo [96mℹ[0m - Monitor the dashboard at vault\Dashboard.md
echo [96mℹ[0m - Check logs for system activity
echo [96mℹ[0m - Place new tasks in the appropriate Inbox directory
echo [96mℹ[0m - Review approval requests in Needs_Approval if applicable