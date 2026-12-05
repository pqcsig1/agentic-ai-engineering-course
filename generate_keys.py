import os

import zmq.auth

# This converts './keys' into something like '/Users/name/project/keys'
script_dir = os.path.dirname(os.path.abspath(__file__))
key_dir = os.path.join(script_dir, "keys")
key_name = "server"

os.makedirs("./keys", exist_ok=True)


# Generate a server key pair
# This creates 'server.key' (private) and 'server.pub' (public)
zmq.auth.create_certificates(key_dir, key_name)


public_key_path = os.path.join(key_dir, f"{key_name}.key")
private_key_path = os.path.join(key_dir, f"{key_name}.key_secret")

print("Keys generated successfully in the ./keys folder!")
print("Private key: ./keys/server.key")
print("Public key: ./keys/server.pub")
