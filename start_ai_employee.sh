#!/bin/bash
# AI Employee System Startup Script (Linux/Mac)

# Configuration
CONFIG_FILE="${CONFIG_FILE:-ai_employee_config.json}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
LOG_FILE="${SCRIPT_DIR}/logs/startup.log"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Logging function
log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a "$LOG_FILE"
}

# Print colored output
print_status() {
    echo -e "${GREEN}✓${NC} $1" | tee -a "$LOG_FILE"
}

print_warning() {
    echo -e "${YELLOW}⚠${NC} $1" | tee -a "$LOG_FILE"
}

print_error() {
    echo -e "${RED}✗${NC} $1" | tee -a "$LOG_FILE"
}

print_info() {
    echo -e "${BLUE}ℹ${NC} $1" | tee -a "$LOG_FILE"
}

# Create log directory
mkdir -p logs

# Print banner
echo -e "${BLUE}🤖 AI Employee System Startup${NC}"
echo "==========================================="

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    print_error "Python3 is not installed or not in PATH"
    exit 1
fi

# Check if configuration file exists
if [ ! -f "$CONFIG_FILE" ]; then
    print_error "Configuration file $CONFIG_FILE not found"
    exit 1
fi

print_status "Configuration file found: $CONFIG_FILE"

# Check if required directories exist and create them
DIRS_TO_CHECK=(
    "AI_Employee_Vault/Inbox"
    "AI_Employee_Vault/Needs_Action"
    "AI_Employee_Vault/Done"
    "AI_Employee_Vault/Needs_Approval"
    "vault/Inbox"
    "vault/Needs_Action"
    "vault/Done"
    "vault/Weekly_Planning/Week_1"
    "vault/Weekly_Planning/Week_2"
    "vault/Weekly_Planning/Week_3"
    "vault/Weekly_Planning/Week_4"
    "backups"
    "logs"
)

print_info "Verifying directories..."
for dir in "${DIRS_TO_CHECK[@]}"; do
    if [ ! -d "$dir" ]; then
        mkdir -p "$dir"
        print_status "Created directory: $dir"
    else
        print_status "Directory exists: $dir"
    fi
done

# Check if required Python packages are available
print_info "Checking Python dependencies..."
python3 -c "import json" 2>/dev/null
if [ $? -ne 0 ]; then
    print_error "json module not available"
    exit 1
fi

python3 -c "import watchdog" 2>/dev/null
if [ $? -ne 0 ]; then
    print_warning "watchdog module not available (this is needed for file monitoring)"
fi

print_status "Python dependencies verified"

# Check if scripts exist
SCRIPTS_TO_CHECK=(
    "scripts/run_ai_employee.py"
    "scripts/update_dashboard.py"
    "scripts/backup_vault.py"
)

for script in "${SCRIPTS_TO_CHECK[@]}"; do
    if [ ! -f "$script" ]; then
        print_error "Required script $script not found"
        exit 1
    fi
    print_status "Script found: $script"
done

# Start system components based on configuration
print_info "Starting system components..."

# The actual startup would use the Python script for full functionality
print_status "Starting AI Employee System with Python script..."
python3 start_ai_employee.py --config "$CONFIG_FILE"

# If the --no-schedule flag was passed, we might want to start individual components
if [ "$1" = "--no-schedule" ]; then
    print_info "Running in manual mode (no scheduling)"
    python3 start_ai_employee.py --config "$CONFIG_FILE" --no-schedule
else
    print_info "System components started with scheduling"
fi

print_status "AI Employee System startup completed!"
echo ""
print_info "Next steps:"
print_info "- Monitor the dashboard at vault/Dashboard.md"
print_info "- Check logs for system activity"
print_info "- Place new tasks in the appropriate Inbox directory"
print_info "- Review approval requests in Needs_Approval if applicable"

# Create a summary log entry
log "AI Employee System startup completed successfully"