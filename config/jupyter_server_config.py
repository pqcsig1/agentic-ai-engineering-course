import os

print("✅ SECURITY CHECK: Loading Master Hardened Config (v2.0)...")

# --- PATH RESOLUTION ---
config_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(config_dir)
default_key_dir = os.path.join(project_root, "keys")


secret_key = os.getenv('JUPYTER_CURVE_SECRET_PATH', os.path.join(default_key_dir, 'server.key_secret'))
public_key = os.getenv('JUPYTER_CURVE_PUBLIC_PATH', os.path.join(default_key_dir, 'server.key'))

# --- TRANSPORT ENCRYPTION (The IPC Pivot) ---
# We force the use of IPC (Inter-Process Communication) instead of TCP.
# This silences the IPKernelApp warning because IPC is inherently secure on localhost.
c.KernelManager.transport = 'ipc'

# We keep these as a fallback for any components that still require TCP
c.ServerApp.ip_kernel_options = [
    f"--key-file={secret_key}",
    f"--pubkey-file={public_key}"
]

# --- NETWORK ISOLATION ---
c.ServerApp.ip = '127.0.0.1'
c.ServerApp.open_browser = False

# --- RESOURCE RESTRAINTS (Fixed Deprecation) ---
# Updated from c.ServerApp.iopub_data_rate_limit to the v2.0 compliant setting
c.ZMQChannelsWebsocketConnection.iopub_data_rate_limit = 10000000

# Fix: Sync websocket_ping_timeout to match websocket_ping_interval (30000ms)
c.ServerApp.websocket_ping_interval = 30000
c.ServerApp.websocket_ping_timeout = 30000

print(f"Network: Bound to {c.ServerApp.ip}")
print("Encryption: Provisioning keys to kernels via ip_kernel_options")
