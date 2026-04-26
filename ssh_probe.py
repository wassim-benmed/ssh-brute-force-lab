import paramiko
import logging

logging.getLogger("paramiko").setLevel(logging.CRITICAL)

def try_login(host, port, username, password, timeout=3.0):
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    try:
        client.connect(host, port=port, username=username, password=password,
                       timeout=timeout, allow_agent=False, look_for_keys=False)
        return "success"
    except paramiko.AuthenticationException:
        return "failure"
    except Exception as e:
        return f"error: {e}"
    finally:
        client.close()

host = input("Host: ").strip()
port = int(input("Port [22]: ").strip() or "22")
username = input("Username: ").strip()
password = input("Password: ").strip()

result = try_login(host, port, username, password)
print(f"Result: {result}")
