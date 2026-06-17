#!/usr/bin/env python3
"""
start_bot.py - Bot lifecycle management script
"""
import os
import sys
import time
import subprocess
import signal
import psutil
from pathlib import Path

PID_FILE = ".bot_pid"
BOT_SCRIPT = "bot.py"
MAX_RESTART_ATTEMPTS = 5
RESTART_DELAY = 10  # seconds

def is_bot_running():
    """Check if bot is currently running"""
    if os.path.exists(PID_FILE):
        try:
            with open(PID_FILE, 'r') as f:
                pid = int(f.read().strip())
            
            if psutil.pid_exists(pid):
                process = psutil.Process(pid)
                if 'python' in process.name().lower():
                    print(f"Bot is running with PID {pid}")
                    return True
            else:
                os.remove(PID_FILE)
        except (ValueError, FileNotFoundError, psutil.NoSuchProcess):
            try:
                os.remove(PID_FILE)
            except FileNotFoundError:
                pass
    return False

def start_bot():
    """Start the bot process"""
    if is_bot_running():
        print("Bot is already running!")
        return False
    
    print("Starting bot...")
    try:
        # Start bot in background
        process = subprocess.Popen(
            [sys.executable, BOT_SCRIPT],
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            universal_newlines=True,
            bufsize=1
        )
        
        print(f"Bot started with PID {process.pid}")
        return True
    except Exception as e:
        print(f"Failed to start bot: {e}")
        return False

def stop_bot():
    """Stop the bot process"""
    if not os.path.exists(PID_FILE):
        print("PID file not found. Bot may not be running.")
        return False
    
    try:
        with open(PID_FILE, 'r') as f:
            pid = int(f.read().strip())
        
        if not psutil.pid_exists(pid):
            print(f"Process {pid} not found. Removing stale PID file.")
            os.remove(PID_FILE)
            return False
        
        process = psutil.Process(pid)
        print(f"Stopping bot (PID {pid})...")
        
        # Try graceful shutdown first
        process.terminate()
        
        # Wait for process to terminate
        try:
            process.wait(timeout=10)
            print("Bot stopped gracefully.")
        except psutil.TimeoutExpired:
            print("Graceful shutdown timed out, forcing termination...")
            process.kill()
            process.wait(timeout=5)
            print("Bot force-killed.")
        
        return True
    except Exception as e:
        print(f"Error stopping bot: {e}")
        return False

def restart_bot():
    """Restart the bot"""
    print("Restarting bot...")
    stop_bot()
    time.sleep(2)
    return start_bot()

def show_status():
    """Show bot status"""
    if is_bot_running():
        print("✅ Bot is running")
        
        # Show additional info
        try:
            with open(PID_FILE, 'r') as f:
                pid = int(f.read().strip())
            
            process = psutil.Process(pid)
            print(f"   PID: {pid}")
            print(f"   Memory: {process.memory_info().rss / 1024 / 1024:.1f} MB")
            print(f"   CPU: {process.cpu_percent():.1f}%")
            print(f"   Started: {time.ctime(process.create_time())}")
        except Exception:
            pass
    else:
        print("❌ Bot is not running")

def monitor_bot():
    """Monitor bot and restart if needed"""
    restart_count = 0
    
    while restart_count < MAX_RESTART_ATTEMPTS:
        if not is_bot_running():
            print(f"Bot is not running. Attempting restart {restart_count + 1}/{MAX_RESTART_ATTEMPTS}")
            
            if start_bot():
                restart_count = 0  # Reset counter on successful start
            else:
                restart_count += 1
                if restart_count >= MAX_RESTART_ATTEMPTS:
                    print("Maximum restart attempts reached. Giving up.")
                    break
                print(f"Restart failed. Retrying in {RESTART_DELAY} seconds...")
                time.sleep(RESTART_DELAY)
        
        time.sleep(30)  # Check every 30 seconds

def show_help():
    """Show help information"""
    print("Bot Management Script")
    print("Usage: python start_bot.py [command]")
    print("")
    print("Commands:")
    print("  start     Start the bot")
    print("  stop      Stop the bot")
    print("  restart   Restart the bot")
    print("  status    Show bot status")
    print("  monitor   Monitor and auto-restart bot")
    print("  help      Show this help message")
    print("")
    print("Examples:")
    print("  python start_bot.py start")
    print("  python start_bot.py status")
    print("  python start_bot.py monitor")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        show_help()
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    if command == "start":
        start_bot()
    elif command == "stop":
        stop_bot()
    elif command == "restart":
        restart_bot()
    elif command == "status":
        show_status()
    elif command == "monitor":
        monitor_bot()
    elif command == "help":
        show_help()
    else:
        print(f"Unknown command: {command}")
        show_help()
        sys.exit(1)
