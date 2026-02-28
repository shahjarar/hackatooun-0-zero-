#!/usr/bin/env python3
"""
Test script for the business-mcp server functions
"""
import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv(dotenv_path="C:/claude for hackatouun 0/business-mcp/.env")

# Add the business-mcp directory to the Python path
sys.path.insert(0, "C:/claude for hackatouun 0/business-mcp")

# Import the functions from the server
import importlib.util
spec = importlib.util.spec_from_file_location("server", "C:/claude for hackatouun 0/business-mcp/server.py")
server_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(server_module)

def test_ping():
    print("Testing ping function...")
    result = server_module.ping()
    print(f"Ping result: {result}")
    return result

def test_log_activity():
    print("\nTesting log_activity function...")
    result = server_module.log_activity("Test log message from automated test")
    print(f"Log activity result: {result}")
    return result

def test_send_email():
    print("\nTesting send_email function...")
    result = server_module.send_email(
        "test@example.com",
        "Test Subject",
        "Test email body content"
    )
    print(f"Email result: {result}")
    return result

def test_post_linkedin():
    print("\nTesting post_linkedin function...")
    result = server_module.post_linkedin("Test LinkedIn post content")
    print(f"LinkedIn post result: {result}")
    return result

if __name__ == "__main__":
    print("Testing business-mcp functions...")

    # Test each function
    test_ping()
    test_log_activity()
    test_send_email()
    test_post_linkedin()

    print("\nFunction tests completed!")