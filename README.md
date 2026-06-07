# Network Programming Midterm Assignment

## Project Overview

This repository contains two network programming projects developed for the Network Programming Midterm Assignment:

1. **Socket Connection** - A client-server communication system using TCP sockets
2. **Port Scanner** - A network port scanning utility with security and ethical controls

Both projects are written in Python and demonstrate fundamental network programming concepts including socket creation, connection handling, error management, and network diagnostics.

---

## Table of Contents

- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Installation](#installation)
- [Part 1: Socket Connection](#part-1-socket-connection)
  - [Overview](#socket-connection-overview)
  - [Usage](#socket-connection-usage)
  - [Features](#socket-connection-features)
- [Part 2: Port Scanner](#part-2-port-scanner)
  - [Overview](#port-scanner-overview)
  - [Usage](#port-scanner-usage)
  - [Features](#port-scanner-features)
- [Testing](#testing)
- [Security and Legal Considerations](#security-and-legal-considerations)
- [Code Structure](#code-structure)
- [Troubleshooting](#troubleshooting)

---

## Project Structure

```
MIDTERM--Palmer/
├── README.md                      # This file
├── TESTING_INSTRUCTIONS.md        # Comprehensive testing guide
├── server.py                      # Socket server implementation
├── client.py                      # Socket client implementation
├── port_scanner.py                # Port scanner implementation
└── screenshots/                   # (Create this folder for test screenshots)
    └── [Your test screenshots here]
```

---

## Requirements

### Python Version
- Python 3.6 or higher

### Standard Library Modules (No external dependencies required)
- `socket` - For network communication
- `threading` - For multi-client server support
- `argparse` - For command-line argument parsing
- `sys` - For system operations
- `time` - For timing and delays
- `datetime` - For timestamps

### Operating System
- Windows, macOS, or Linux
- All tested on systems with network loopback capability

---

## Installation

### Step 1: Clone or Download the Repository

```bash
git clone https://github.com/aydaim6-cpu/MIDTERM--Palmer.git
cd MIDTERM--Palmer
```

Or if you already have the files:

```bash
cd path/to/MIDTERM--Palmer
```

### Step 2: Verify Python Installation

```bash
python --version
# or
python3 --version
```

Expected output: `Python 3.6` or higher

### Step 3: No Additional Installation Needed

All required modules are part of Python's standard library. No `pip install` is needed.

---

## Part 1: Socket Connection

### Socket Connection Overview

The Socket Connection project implements a basic **TCP client-server communication system** using Python sockets. The system demonstrates:

- **Server**: Listens on `localhost:5000` and accepts multiple client connections
- **Client**: Connects to the server and exchanges messages
- **Multi-threading**: Server handles multiple clients concurrently
- **Error Handling**: Graceful handling of connection errors and disconnections

#### Key Concepts Demonstrated:
- TCP/IP socket creation (`socket.socket()`)
- Server binding and listening (`bind()`, `listen()`, `accept()`)
- Client connection (`connect()`)
- Data transmission and reception (`send()`, `recv()`)
- Thread-based concurrent connection handling
- Resource cleanup and connection closure

### Socket Connection Usage

#### Running the Server

Open Terminal 1 and run:

```bash
python server.py
```

**Expected Output:**
```
[SERVER STARTED] Listening on localhost:5000
[INFO] Waiting for client connections... (Press Ctrl+C to stop)
```

The server will now wait for client connections. Keep this terminal open.

#### Running the Client

Open Terminal 2 and run:

```bash
python client.py
```

**Expected Output:**
```
[CONNECTING] Attempting to connect to localhost:5000...
[CONNECTED] Successfully connected to localhost:5000
[INFO] Type messages to send to server (type 'quit' to exit)

Enter message to send: 
```

#### Sending Messages

At the `Enter message to send: ` prompt, type your message:

```
Enter message to send: Hello Server
[SENT] Hello Server
[RECEIVED] Server received: Hello Server

Enter message to send: 
```

The server will echo back a confirmation message.

#### Disconnecting

Type `quit` to gracefully close the connection:

```
Enter message to send: quit
[DISCONNECT] Closing connection...
[CLOSED] Client socket closed
```

### Socket Connection Features

#### Server Features (server.py)

| Feature | Description |
|---------|-------------|
| **Listening** | Binds to localhost:5000 and listens for connections |
| **Multiple Clients** | Uses threading to handle multiple concurrent clients |
| **Message Echoing** | Receives messages and sends acknowledgment responses |
| **Connection Tracking** | Logs client connections and disconnections with IP:port |
| **Error Handling** | Gracefully handles client errors and port conflicts |
| **Clean Shutdown** | Supports Ctrl+C for graceful server shutdown |

#### Client Features (client.py)

| Feature | Description |
|---------|-------------|
| **Connection** | Connects to server at localhost:5000 |
| **Message Input** | Interactive prompt for sending messages |
| **Response Reception** | Receives and displays server responses |
| **Input Validation** | Rejects empty messages |
| **Error Handling** | Displays helpful errors when server unavailable |
| **Graceful Exit** | Clean disconnection with 'quit' command |

#### Communications Features

| Feature | Description |
|---------|-------------|
| **UTF-8 Encoding** | All messages encoded/decoded as UTF-8 |
| **Message Buffer** | 1024 bytes buffer per message |
| **Status Messages** | Clear [CONNECTED], [SENT], [RECEIVED] indicators |
| **Timestamps** | Logging includes connection times |
| **Error Messages** | Informative error messages with hints |

---

## Part 2: Port Scanner

### Port Scanner Overview

The Port Scanner project implements a **network port scanning utility** with built-in security and ethical controls. The scanner demonstrates:

- **Port Connection Testing**: Attempts TCP connection to specific ports
- **Host Authorization**: Only scans authorized hosts (localhost, scanme.nmap.org)
- **Flexible Port Specification**: Supports individual ports, ranges, and combinations
- **Service Identification**: Maps common ports to known services
- **Comprehensive Error Handling**: Validates all inputs
- **Performance Reporting**: Shows scan duration and results

#### Key Concepts Demonstrated:
- Port enumeration and validation
- Non-blocking connection attempts (`connect_ex()`)
- Timeout management for network operations
- Hostname resolution (`gethostbyname()`)
- Service name lookup (`getservbyport()`)
- Authorization checks (legal/ethical compliance)

### Port Scanner Usage

#### Basic Syntax

```bash
python port_scanner.py <host> <ports> [-t timeout]
```

#### Parameters

| Parameter | Description | Example |
|-----------|-------------|---------|
| `host` | Target hostname or IP | `localhost`, `127.0.0.1`, `scanme.nmap.org` |
| `ports` | Ports to scan (see formats below) | `80`, `22,80,443`, `1-100` |
| `-t, --timeout` | Connection timeout in seconds (optional, default: 2) | `python port_scanner.py localhost 80 -t 5` |

#### Port Specification Formats

```bash
# Single port
python port_scanner.py localhost 80

# Multiple comma-separated ports
python port_scanner.py localhost 80,443,22,21

# Port range
python port_scanner.py localhost 1-100

# Mixed (comma-separated and ranges)
python port_scanner.py localhost 22,80-82,443,3306
```

#### Examples

**Example 1: Scan Common Ports on Localhost**
```bash
python port_scanner.py localhost 80,443,22,21,25,3306
```

**Example 2: Scan Port Range on Localhost**
```bash
python port_scanner.py 127.0.0.1 1-50
```

**Example 3: Scan Remote Authorized Target (scanme.nmap.org)**
```bash
python port_scanner.py scanme.nmap.org 22,80,443,8080 -t 3
```

**Example 4: Custom Timeout for Slow Network**
```bash
python port_scanner.py localhost 22-25 -t 5
```

**Example 5: Display Help**
```bash
python port_scanner.py -h
```

#### Example Output

```
[RESOLVED] localhost -> 127.0.0.1

[SCAN STARTED] Scanning localhost (127.0.0.1)
[TIME] 2026-06-07 15:30:45
[PORTS] Scanning 6 port(s)...

[SCANNING] Port 80... [CLOSED]
[SCANNING] Port 443... [CLOSED]
[SCANNING] Port 22... [CLOSED]
[SCANNING] Port 21... [CLOSED]
[SCANNING] Port 25... [CLOSED]
[SCANNING] Port 3306... [CLOSED]

==================================================
[SCAN RESULTS] for localhost (127.0.0.1)
[TIME] 2026-06-07 15:30:46
[DURATION] 0.85 seconds
==================================================

[OPEN PORTS] None found

[CLOSED PORTS] (6 found)

[SUMMARY]
  Total ports scanned: 6
  Open ports: 0
  Closed ports: 6
==================================================
```

### Port Scanner Features

#### Input Validation

| Validation | Description | Example |
|-----------|-------------|---------|
| **Port Range** | Validates ports are 1-65535 | Rejects 0, 99999 |
| **Port Format** | Supports individual, range, mixed | `22`, `22-25`, `22,80-82` |
| **Host Authorization** | Only allows localhost, 127.0.0.1, scanme.nmap.org | Blocks unauthorized hosts |
| **DNS Resolution** | Resolves hostnames to IP addresses | `localhost` → `127.0.0.1` |

#### Scanning Features

| Feature | Description |
|---------|-------------|
| **Concurrent Port Testing** | Tests multiple ports sequentially with configurable delays |
| **Connection Timeout** | Configurable timeout (default 2 seconds) |
| **Non-blocking Connects** | Uses `connect_ex()` for fast port detection |
| **Service Identification** | Maps scanned ports to known services |
| **Performance Metrics** | Reports scan duration and port counts |

#### Security Features

| Feature | Description |
|---------|-------------|
| **Authorization Check** | Blocks scanning of unauthorized hosts |
| **Rate Limiting** | 0.1 second delay between port scans |
| **Respectful Scanning** | Not aggressive; suitable for testing/learning |
| **Clear Authorization** | Help text explains authorized targets |

#### Error Handling

| Error Type | Example | Behavior |
|-----------|---------|----------|
| **Invalid Port** | `99999` | Displays error, shows valid range |
| **Invalid Range** | `100-50` | Detects invalid range (start > end) |
| **Malformed Input** | `abc` | Shows helpful format hint |
| **DNS Failure** | Invalid hostname | Reports resolution error |
| **Unauthorized Host** | `google.com` | Blocks scan, shows authorized targets |

---

## Testing

### Quick Start Testing

#### Test 1: Socket Connection (2 minutes)
```bash
# Terminal 1
python server.py

# Terminal 2
python client.py
# Type: Hello World
# Type: quit
```

#### Test 2: Port Scanner - Common Ports (1 minute)
```bash
python port_scanner.py localhost 80,443,22,21,25
```

#### Test 3: Port Scanner - Error Handling (30 seconds)
```bash
# Try unauthorized host (should fail gracefully)
python port_scanner.py google.com 80

# Try invalid port (should fail gracefully)
python port_scanner.py localhost 99999
```

### Comprehensive Testing

For detailed testing instructions with 20+ test cases, see: **[TESTING_INSTRUCTIONS.md](TESTING_INSTRUCTIONS.md)**

The comprehensive guide includes:
- 8 socket connection test cases
- 12+ port scanner test cases
- Expected outputs for each test
- Screenshot requirements
- Error handling verification
- Performance testing

---

## Security and Legal Considerations

### ⚠️ IMPORTANT: Authorized Targets Only

**You are ONLY authorized to scan:**
- ✅ `localhost` (127.0.0.1) - Your local computer
- ✅ `scanme.nmap.org` - Test target specifically designed for scanner testing

**You MUST NOT scan:**
- ❌ `google.com`, `facebook.com`, `amazon.com`, etc.
- ❌ Your school/company's servers
- ❌ Your ISP's servers
- ❌ Any computer you don't own or have explicit permission to test

### Legal Implications

**Unauthorized Network Scanning is Illegal**

In the United States:
- Violates the **Computer Fraud and Abuse Act (CFAA)**
- Can result in **federal criminal charges**
- Penalties include fines and imprisonment
- Civil liability for damages

International laws have similar prohibitions.

### Ethical Guidelines

**Responsible Network Security Testing:**
1. ✅ Always get written permission
2. ✅ Document your authorization
3. ✅ Scan during agreed-upon times
4. ✅ Use respectful scanning practices
5. ✅ Report findings securely
6. ✅ Respect privacy and confidentiality

### Scanner Design Features

This port scanner includes built-in security controls:

```python
# Authorization check in code
def is_authorized_host(self, host):
    authorized_hosts = [
        'localhost',
        '127.0.0.1',
        'scanme.nmap.org'
    ]
    return host.lower() in authorized_hosts
```

- Prevents accidental unauthorized scanning
- Helps students learn ethical hacking practices
- Demonstrates secure coding principles

---

## Code Structure

### server.py (Socket Server)

```
server.py
├── Configuration Constants
│   ├── HOST = 'localhost'
│   ├── PORT = 5000
│   ├── BACKLOG = 5
│   └── BUFFER_SIZE = 1024
├── handle_client() Function
│   ├── Receives client connections
│   ├── Reads incoming messages
│   ├── Sends responses
│   └── Handles errors and disconnections
└── start_server() Function
    ├── Creates server socket
    ├── Binds to address
    ├── Listens for connections
    ├── Creates threads for each client
    └── Handles shutdown
```

### client.py (Socket Client)

```
client.py
├── Configuration Constants
│   ├── HOST = 'localhost'
│   ├── PORT = 5000
│   └── BUFFER_SIZE = 1024
├── connect_to_server() Function
│   ├── Creates client socket
│   ├── Connects to server
│   ├── Interactive message loop
│   ├── Sends messages
│   ├── Receives responses
│   └── Handles errors
└── Error Handling
    ├── ConnectionRefusedError
    ├── socket.gaierror
    ├── socket.timeout
    └── KeyboardInterrupt
```

### port_scanner.py (Port Scanner)

```
port_scanner.py
├── PortScanner Class
│   ├── __init__() - Initialize scanner
│   ├── is_valid_port() - Validate port numbers
│   ├── is_authorized_host() - Check authorization
│   ├── resolve_hostname() - DNS resolution
│   ├── scan_port() - Test single port
│   ├── scan_ports() - Scan multiple ports
│   └── display_results() - Format and show results
├── parse_arguments() - Command-line argument parsing
├── parse_ports() - Port specification parsing
└── main() - Program entry point
```

---

## Troubleshooting

### Socket Connection Issues

#### Problem: "Address already in use"
```
[ERROR] Failed to bind to localhost:5000: [Errno 48] Address already in use
```

**Solution:**
- Another program is using port 5000
- Wait 30-60 seconds after stopping server
- Or use a different port by editing `PORT = 5000` in `server.py` and `client.py`

#### Problem: "Connection refused"
```
[ERROR] Connection refused - cannot connect to localhost:5000
[HINT] Make sure the server is running on the correct host and port
```

**Solution:**
- Make sure server is running in another terminal
- Verify both use same HOST and PORT values
- Check firewall isn't blocking port 5000

#### Problem: Client hangs after sending message
```
Enter message to send: Hello
[SENT] Hello
(waiting...)
```

**Solution:**
- Server may have crashed (check server terminal)
- Network timeout (usually 2 seconds default)
- Try Ctrl+C to interrupt and try again

### Port Scanner Issues

#### Problem: "Scanning <host> is not authorized"
```
[ERROR] Scanning google.com is not authorized
```

**Solution:**
- Only scan: `localhost`, `127.0.0.1`, `scanme.nmap.org`
- Use localhost for testing: `python port_scanner.py localhost 80`

#### Problem: "Could not resolve hostname"
```
[ERROR] Could not resolve hostname: invalid-hostname.local
```

**Solution:**
- Hostname doesn't exist or DNS isn't responding
- Use IP address instead: `127.0.0.1`
- Check internet connection

#### Problem: All ports show as CLOSED
```
[OPEN PORTS] None found

[CLOSED PORTS] (6 found)
```

**Expected Behavior:**
- This is NORMAL on localhost
- Most ports are typically closed unless you're running services
- Test by starting web server on port 8080, then scan it
- scanme.nmap.org should show port 22 and 80 as OPEN

#### Problem: Scan is very slow
```
[SCANNING] Port 22... (waiting a long time)
```

**Solution:**
- Reduce port range (scan fewer ports)
- Increase timeout: `python port_scanner.py localhost 22 -t 1`
- For remote hosts, network latency causes delays
- This is expected behavior for larger ranges

#### Problem: Permission denied (Linux/Mac)
```
PermissionError: [Errno 13] Permission denied
```

**Solution:**
- Try with `python3` instead of `python`
- May need to adjust file permissions: `chmod +x *.py`
- Run from directory where files are located

---

## Code Comments and Documentation

All Python files include:
- ✅ File-level docstrings explaining purpose
- ✅ Function docstrings with parameters and return values
- ✅ Inline comments explaining complex logic
- ✅ Configuration constants with explanations
- ✅ Error messages with helpful hints

### Example Comment Style

```python
def handle_client(client_socket, client_address):
    """
    Handle communication with a connected client.
    
    Args:
        client_socket: Socket object for the connected client
        client_address: Tuple containing client IP and port
    """
    print(f"[CONNECTION] New client connected from {client_address[0]}:{client_address[1]}")
    
    try:
        while True:
            # Receive data from client
            data = client_socket.recv(BUFFER_SIZE)
            
            if not data:
                # Client closed connection (empty data means disconnection)
                break
```

---

## Best Practices Demonstrated

### Network Programming
- ✅ Proper socket creation and resource cleanup
- ✅ Exception handling for network operations
- ✅ Timeout management for reliability
- ✅ Non-blocking connection attempts
- ✅ Thread-safe concurrent connections

### Code Quality
- ✅ Modular function design
- ✅ Clear variable naming conventions
- ✅ Comprehensive error messages
- ✅ Input validation and sanitization
- ✅ Documentation and comments

### Security
- ✅ Authorization checks before sensitive operations
- ✅ Input validation on all user-supplied data
- ✅ Rate limiting for respectful scanning
- ✅ Clear error messages without exposing sensitive info
- ✅ Ethical considerations in design

---

## References and Learning Resources

### Python Socket Programming
- [Python Official socket Documentation](https://docs.python.org/3/library/socket.html)
- [Python threading Documentation](https://docs.python.org/3/library/threading.html)

### Network Security Concepts
- [TCP/IP Fundamentals](https://www.cloudflare.com/learning/ddos/glossary/tcp-ip/)
- [Port Scanning Concepts](https://www.nmap.org/)
- [Ethical Hacking Guidelines](https://www.comptia.org/blog/security-certification-roadmap)

### Legal Considerations
- [Computer Fraud and Abuse Act (CFAA)](https://www.justice.gov/criminal-ccips/computer-fraud-and-abuse-act)
- [SANS Top 25 Security Errors](https://www.sans.org/)

---

## Summary

This midterm assignment demonstrates fundamental network programming concepts including:

✅ **Socket Creation & Management** - Creating and managing TCP connections  
✅ **Client-Server Architecture** - Building distributed communication systems  
✅ **Concurrent Programming** - Handling multiple simultaneous connections  
✅ **Error Handling** - Gracefully managing network errors  
✅ **Security & Ethics** - Building secure, authorized scanning tools  
✅ **User Interface** - Clear status messages and help text  

All code follows Python best practices with comprehensive documentation, error handling, and security considerations.

---

## Getting Help

If you encounter issues:

1. **Check the Troubleshooting section** above
2. **Review TESTING_INSTRUCTIONS.md** for detailed test cases
3. **Read code comments** in the Python files
4. **Check for common issues:**
   - Is the server running? (Socket tests)
   - Is the host authorized? (Port scanner)
   - Are firewall rules blocking ports?
   - Is Python 3.6+ installed?

---

## License and Academic Integrity

This is an academic assignment for Network Programming course. All code is original work demonstrating understanding of socket programming and network security concepts.

**Students must:**
- Understand all code they submit
- Write the reflection portion in their own words
- Document any AI assistance used
- Follow all university academic integrity guidelines

---

**Last Updated:** June 7, 2026  
**Status:** Complete and Ready for Submission  
**Repository:** https://github.com/aydaim6-cpu/MIDTERM--Palmer
