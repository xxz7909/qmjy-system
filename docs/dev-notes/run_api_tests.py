import sys
import os
import subprocess
import time
import requests
import json
from pathlib import Path

# Add project root to sys.path
project_root = Path(__file__).resolve().parent
sys.path.append(str(project_root))

def run_tests():
    print("=" * 60)
    print("Running Automated Tests for QM System")
    print("=" * 60)

    # 1. Start Backend Server in Background (Test Mode)
    print("\n[Step 1] Starting Backend Server (Test Mode)...")
    env = os.environ.copy()
    env["APP_ENV"] = "test"

    # Check if we're in a virtual environment
    python_cmd = sys.executable

    backend_process = subprocess.Popen(
        [python_cmd, "backend/main.py", "--mode", "test", "--port", "8001"],
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    # Wait for server to start
    print("Waiting for server to start...")
    time.sleep(5)

    if backend_process.poll() is not None:
        print("Backend server failed to start!")
        stdout, stderr = backend_process.communicate()
        print(f"STDOUT: {stdout}")
        print(f"STDERR: {stderr}")
        return False

    try:
        base_url = "http://localhost:8001/api/v1"

        # 2. Health Check
        print("\n[Step 2] Testing Health Check Endpoint...")
        try:
            resp = requests.get("http://localhost:8001/health")
            if resp.status_code == 200:
                print("✅ Health Check Passed")
            else:
                print(f"❌ Health Check Failed: {resp.status_code}")
        except Exception as e:
            print(f"❌ Health Check Error: {e}")

        # 3. Test Authentication
        print("\n[Step 3] Testing Authentication...")
        token = None
        try:
            login_data = {
                "username": "admin",
                "password": "admin123"  # Assuming default admin credentials
            }
            resp = requests.post(f"{base_url}/auth/login", data=login_data)

            if resp.status_code == 200:
                print("✅ Login Successful")
                data = resp.json()
                # Check where the token is returned (cookie or body)
                if "access_token" in data:
                    token = data["access_token"]
                    print("✅ Access Token Received in Body")
                elif resp.cookies.get("access_token"):
                    token = resp.cookies.get("access_token")
                    print("✅ Access Token Received in Cookie")
                else:
                    print("❌ Access Token Not Found")
            else:
                print(f"❌ Login Failed: {resp.status_code} - {resp.text}")
        except Exception as e:
            print(f"❌ Login Error: {e}")

        # 4. Test Protected Endpoint
        if token:
            print("\n[Step 4] Testing Protected Endpoint (User Profile)...")
            try:
                headers = {"Authorization": f"Bearer {token}"}
                resp = requests.get(f"{base_url}/users/me", headers=headers)

                if resp.status_code == 200:
                    print("✅ Protected Endpoint Access Successful")
                    user_data = resp.json()
                    print(f"   User: {user_data.get('username')} ({user_data.get('role')})")
                else:
                    # Try with cookie
                    cookies = {"access_token": token}
                    resp = requests.get(f"{base_url}/users/me", cookies=cookies)
                    if resp.status_code == 200:
                        print("✅ Protected Endpoint Access Successful (via Cookie)")
                    else:
                        print(f"❌ Protected Endpoint Access Failed: {resp.status_code} - {resp.text}")
            except Exception as e:
                print(f"❌ Protected Endpoint Error: {e}")
        else:
            print("\n[Step 4] Skipping Protected Endpoint Test (No Token)")

    finally:
        # 5. Stop Backend Server
        print("\n[Step 5] Stopping Backend Server...")
        backend_process.terminate()
        try:
            backend_process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            backend_process.kill()
        print("Backend Server Stopped")

if __name__ == "__main__":
    run_tests()
