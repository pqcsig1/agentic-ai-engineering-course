import os

print("✅ SECURITY CHECK: Loading hardened config from repo/config...")

# ---  PATH RESOLUTION ---
# Dynamically locate the keys relative to this config file
config_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(config_dir)
default_key_dir = os.path.join(project_root, "keys")

# --- TRANSPORT ENCRYPTION (CurveZMQ) ---
# Maps the secret to .key_secret and public to .key
c.KernelManager.curve_server_secret = os.getenv(
    'JUPYTER_CURVE_SECRET_PATH',
    os.path.join(default_key_dir, 'server.key_secret')
)
c.KernelManager.curve_server_public_key = os.getenv(
    'JUPYTER_CURVE_PUBLIC_PATH',
    os.path.join(default_key_dir, 'server.key')
)

# --- NETWORK ISOLATION ---
# Bind to localhost only to prevent external access
c.ServerApp.ip = '127.0.0.1'
# Disable auto-browser launch for headless/remote environments
c.ServerApp.open_browser = False

# --- RESOURCE RESTRAINTS ---
# Limit data rate to 10MB/s to prevent memory exhaustion/DoS
c.ServerApp.iopub_data_rate_limit = 10000000

print(f"Network: Bound to {c.ServerApp.ip}")
print(f"Encryption: Keys mapped to {default_key_dir}")
