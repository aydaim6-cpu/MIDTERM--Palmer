"""
COMPREHENSIVE TESTING INSTRUCTIONS
Network Programming Midterm Assignment
Date: 2026-06-07

This document provides step-by-step testing instructions for both the Socket Connection
and Port Scanner implementations. Follow each section and take screenshots as indicated.
"""

# ======================================================================================
# PART 1: SOCKET CONNECTION TESTING (30 points)
# ======================================================================================

"""
TEST CASE 1.1: Server Startup and Listening
============================================
Objective: Verify that the server starts correctly and listens for connections
Expected Result: Server binds to localhost:5000 and waits for client connections

Steps:
1. Open Terminal 1 (Server Terminal)
2. Navigate to the repository directory
3. Run: python server.py
4. Observe the output

Expected Output:
[SERVER STARTED] Listening on localhost:5000
[INFO] Waiting for client connections... (Press Ctrl+C to stop)

Screenshot Required:
- Capture Terminal 1 showing server startup message with timestamp
- Include the message: "[SERVER STARTED] Listening on localhost:5000"
"""

# TEST 1.1 COMMAND:
# python server.py

# Expected Output Example:
# [SERVER STARTED] Listening on localhost:5000
# [INFO] Waiting for client connections... (Press Ctrl+C to stop)


"""
TEST CASE 1.2: Successful Client Connection
=============================================
Objective: Verify that client can connect to the running server
Expected Result: Client connects successfully and server acknowledges connection

Steps:
1. Keep Terminal 1 (Server) running from Test 1.1
2. Open Terminal 2 (Client Terminal)
3. Navigate to the repository directory
4. Run: python client.py
5. Observe both terminals

Expected Output on Client:
[CONNECTING] Attempting to connect to localhost:5000...
[CONNECTED] Successfully connected to localhost:5000
[INFO] Type messages to send to server (type 'quit' to exit)

Expected Output on Server:
[CONNECTION] New client connected from 127.0.0.1:<client_port>

Screenshots Required:
- Screenshot of Terminal 1 (Server) showing connection established
- Screenshot of Terminal 2 (Client) showing successful connection
"""

# TEST 1.2 COMMANDS:
# Terminal 1: python server.py (already running)
# Terminal 2: python client.py


"""
TEST CASE 1.3: Message Exchange - Client to Server
===================================================
Objective: Verify that client can send message to server and receive response
Expected Result: Server receives message, echoes response, client displays response

Steps:
1. With both Server (Terminal 1) and Client (Terminal 2) running from Test 1.2
2. In Terminal 2 (Client), type: Hello Server
3. Press Enter
4. Observe both terminals

Expected Output on Client (Terminal 2):
Enter message to send: Hello Server
[SENT] Hello Server
[RECEIVED] Server received: Hello Server

Expected Output on Server (Terminal 1):
[RECEIVED from 127.0.0.1:<port>] Hello Server
[SENT to 127.0.0.1:<port>] Server received: Hello Server

Screenshots Required:
- Screenshot of Terminal 1 showing server received the message
- Screenshot of Terminal 2 showing client sent and received response
- Both screenshots should show the complete message exchange
"""

# TEST 1.3 CLIENT INPUT:
# Enter message to send: Hello Server
# (After response received, continue with Test 1.4)


"""
TEST CASE 1.4: Multiple Message Exchanges
===========================================
Objective: Verify sustained communication between client and server
Expected Result: Multiple messages are successfully exchanged

Steps:
1. With both terminals still running
2. In Terminal 2 (Client), send multiple messages:
   - Message 1: Test Message 1
   - Message 2: Network Programming Assignment
   - Message 3: Socket Communication Works!
3. Observe message exchanges

Expected Output Pattern (repeats for each message):
Client sends → Server receives → Server sends response → Client receives

Screenshots Required:
- Screenshot showing at least 3 successful message exchanges
- Both terminals visible showing the exchange sequence
"""

# TEST 1.4 CLIENT INPUTS:
# Enter message to send: Test Message 1
# Enter message to send: Network Programming Assignment
# Enter message to send: Socket Communication Works!


"""
TEST CASE 1.5: Error Handling - Empty Message
==============================================
Objective: Verify client handles empty input appropriately
Expected Result: Client rejects empty message and prompts again

Steps:
1. In Terminal 2 (Client), press Enter without typing anything
2. Observe client behavior

Expected Output on Client:
Enter message to send: 
[WARNING] Please enter a non-empty message
Enter message to send: 

Screenshots Required:
- Screenshot showing empty message rejection and re-prompt
"""

# TEST 1.5 CLIENT INPUT:
# Just press Enter without typing anything


"""
TEST CASE 1.6: Graceful Disconnection
=====================================
Objective: Verify clean disconnection between client and server
Expected Result: Both client and server close connections gracefully

Steps:
1. In Terminal 2 (Client), type: quit
2. Press Enter
3. Observe both terminals

Expected Output on Client (Terminal 2):
Enter message to send: quit
[DISCONNECT] Closing connection...
[CLOSED] Client socket closed

Expected Output on Server (Terminal 1):
[DISCONNECT] Client 127.0.0.1:<port> disconnected
[CLOSED] Connection closed for 127.0.0.1:<port>

Screenshots Required:
- Screenshot of Terminal 1 showing graceful server-side disconnect
- Screenshot of Terminal 2 showing graceful client-side disconnect
"""

# TEST 1.6 CLIENT INPUT:
# Enter message to send: quit


"""
TEST CASE 1.7: Error Handling - Connection Refused (Server Down)
=================================================================
Objective: Verify client handles connection errors when server is unavailable
Expected Result: Client shows connection error with helpful message

Steps:
1. Make sure Terminal 1 (Server) is NOT running
   (If it is still running, stop it with Ctrl+C)
2. Open Terminal 3 (New Client Terminal)
3. Run: python client.py
4. Observe error message

Expected Output on Client:
[CONNECTING] Attempting to connect to localhost:5000...
[ERROR] Connection refused - cannot connect to localhost:5000
[HINT] Make sure the server is running on the correct host and port

Screenshots Required:
- Screenshot showing connection refused error with timestamp
- Include the helpful hint message
"""

# TEST 1.7 COMMAND:
# python client.py (with no server running)


"""
TEST CASE 1.8: Multiple Clients (Optional - Demonstrates Threading)
===================================================================
Objective: Verify server can handle multiple concurrent clients
Expected Result: Server handles multiple clients in separate threads

Steps:
1. Start Server in Terminal 1: python server.py
2. Start Client 1 in Terminal 2: python client.py
3. Start Client 2 in Terminal 3: python client.py
4. Send messages from both clients
5. Verify both clients receive responses

Expected Behavior:
- Server creates new thread for each client
- Both clients can communicate simultaneously
- No messages are lost or mixed up

Screenshots Required:
- Screenshot showing Terminal 1 (Server) with two connected clients
- Screenshots showing Terminal 2 and 3 (Clients) both communicating
"""

# TEST 1.8 SETUP:
# Terminal 1: python server.py
# Terminal 2: python client.py (Client 1)
# Terminal 3: python client.py (Client 2)
# Both clients send messages concurrently


# ======================================================================================
# PART 2: PORT SCANNER TESTING (30 points)
# ======================================================================================

"""
TEST CASE 2.1: Scanner Execution - Common Ports on Localhost
=============================================================
Objective: Verify port scanner can identify open/closed ports on localhost
Expected Result: Scanner identifies which common ports are open or closed

Steps:
1. Open Terminal 4 (Port Scanner Terminal)
2. Navigate to repository directory
3. Run: python port_scanner.py localhost 80,443,22,21,25,3306
4. Observe output with timestamp

Expected Output (Example):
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

Screenshots Required:
- Screenshot showing complete scan execution with timestamp
- Include results summary showing all ports checked
"""

# TEST 2.1 COMMAND:
# python port_scanner.py localhost 80,443,22,21,25,3306


"""
TEST CASE 2.2: Port Range Scanning
===================================
Objective: Verify scanner can handle port ranges
Expected Result: Scanner correctly expands range and scans all ports

Steps:
1. Run: python port_scanner.py 127.0.0.1 1-10
2. Observe output

Expected Output Pattern:
- Scanner should scan ports 1-10 (10 ports total)
- Each port reported as [OPEN] or [CLOSED]
- Summary shows total of 10 ports scanned

Note: Ports 1-10 are typically privileged ports. Most will be closed on localhost
unless you're running specific services.

Screenshots Required:
- Screenshot showing port range expansion (ports 1-10)
- Include the summary section
"""

# TEST 2.2 COMMAND:
# python port_scanner.py 127.0.0.1 1-10


"""
TEST CASE 2.3: Mixed Port Specification
========================================
Objective: Verify scanner handles mixed comma-separated and range ports
Expected Result: Scanner combines all port specifications correctly

Steps:
1. Run: python port_scanner.py localhost 22,80-82,443,3000
2. Observe output
   - Should scan: 22, 80, 81, 82, 443, 3000 (6 ports total)

Expected Output Pattern:
- Ports should be scanned in order: 22, 80, 81, 82, 443, 3000
- Summary shows 6 ports scanned

Screenshots Required:
- Screenshot showing mixed port specification handling
- Include ports being scanned and summary
"""

# TEST 2.3 COMMAND:
# python port_scanner.py localhost 22,80-82,443,3000


"""
TEST CASE 2.4: Remote Host Scanning - scanme.nmap.org (Authorized)
==================================================================
Objective: Verify scanner can scan authorized remote target
Expected Result: Scanner successfully connects to scanme.nmap.org and reports results

IMPORTANT: scanme.nmap.org is specifically authorized for testing port scanners.
This is the ONLY remote host you should scan besides localhost.

Steps:
1. Run: python port_scanner.py scanme.nmap.org 22,80,443,8080 -t 3
   (Using -t 3 for longer timeout on remote host)
2. Observe output with timestamp

Expected Output Pattern:
[RESOLVED] scanme.nmap.org -> <IP_ADDRESS>

[SCAN STARTED] Scanning scanme.nmap.org (<IP>)
[TIME] 2026-06-07 15:35:20
[PORTS] Scanning 4 port(s)...

[SCANNING] Port 22... [OPEN or CLOSED]
[SCANNING] Port 80... [OPEN or CLOSED]
[SCANNING] Port 443... [OPEN or CLOSED]
[SCANNING] Port 8080... [OPEN or CLOSED]

==================================================
[SCAN RESULTS] for scanme.nmap.org (<IP>)
...
==================================================

Note: scanme.nmap.org typically has ports 22 and 80 open.

Screenshots Required:
- Screenshot showing successful remote host scan
- Include hostname resolution and results
- Include timestamp for verification
"""

# TEST 2.4 COMMAND:
# python port_scanner.py scanme.nmap.org 22,80,443,8080 -t 3


"""
TEST CASE 2.5: Error Handling - Invalid Port Number
====================================================
Objective: Verify scanner rejects invalid port numbers
Expected Result: Scanner displays error for invalid port

Steps:
1. Run: python port_scanner.py localhost 99999
2. Observe error handling

Expected Output:
[SCAN STARTED] Scanning localhost (127.0.0.1)
[TIME] 2026-06-07 15:40:10
[PORTS] Scanning 1 port(s)...

[INVALID] Port 99999 is out of valid range (1-65535)

==================================================
[SCAN RESULTS] for localhost (127.0.0.1)
[TIME] 2026-06-07 15:40:10
[DURATION] 0.01 seconds
==================================================

[OPEN PORTS] None found

[CLOSED PORTS] (0 found)

[SUMMARY]
  Total ports scanned: 0
  Open ports: 0
  Closed ports: 0

Screenshots Required:
- Screenshot showing port validation error
- Include the helpful error message about valid range
"""

# TEST 2.5 COMMAND:
# python port_scanner.py localhost 99999


"""
TEST CASE 2.6: Error Handling - Negative Port Number
=====================================================
Objective: Verify scanner rejects negative port numbers
Expected Result: Scanner displays error for negative port

Steps:
1. Run: python port_scanner.py localhost -22
2. Observe error handling

Expected Output:
Similar to Test 2.5, scanner should report port is out of valid range

Screenshots Required:
- Screenshot showing rejection of negative port number
"""

# TEST 2.6 COMMAND:
# python port_scanner.py localhost -22


"""
TEST CASE 2.7: Error Handling - Non-Authorized Host
====================================================
Objective: Verify scanner rejects unauthorized hosts
Expected Result: Scanner blocks scanning of non-authorized hosts
Legal Requirement: This is critical to prevent unauthorized network scanning

Steps:
1. Run: python port_scanner.py google.com 80
2. Observe rejection

Expected Output:
[ERROR] Scanning google.com is not authorized
[INFO] You are only authorized to scan:
       - localhost (127.0.0.1)
       - scanme.nmap.org

Screenshots Required:
- Screenshot showing authorization check blocking unauthorized host
- Include the helpful message about authorized hosts
"""

# TEST 2.7 COMMAND:
# python port_scanner.py google.com 80


"""
TEST CASE 2.8: Error Handling - Unreachable Host
=================================================
Objective: Verify scanner handles DNS resolution failures
Expected Result: Scanner displays error when hostname cannot be resolved

Steps:
1. Run: python port_scanner.py invalid-host-that-does-not-exist.com 80
2. Observe error handling

Expected Output:
[ERROR] Could not resolve hostname: invalid-host-that-does-not-exist.com

Screenshots Required:
- Screenshot showing DNS resolution error
"""

# TEST 2.8 COMMAND:
# python port_scanner.py invalid-host-that-does-not-exist.com 80


"""
TEST CASE 2.9: Error Handling - Invalid Port Specification
===========================================================
Objective: Verify scanner handles malformed port input
Expected Result: Scanner displays helpful error message

Steps:
1. Run: python port_scanner.py localhost abc
2. Observe error handling

Expected Output:
[ERROR] Invalid port specification: abc
[HINT] Use format: 80 or 80,443 or 22-25 or 80,443,22-25

Screenshots Required:
- Screenshot showing invalid port specification error
- Include the hint about correct format
"""

# TEST 2.9 COMMAND:
# python port_scanner.py localhost abc


"""
TEST CASE 2.10: Performance Test - Large Port Range
====================================================
Objective: Verify scanner performs efficiently on larger port ranges
Expected Result: Scanner completes scan and reports performance metrics

Steps:
1. Run: python port_scanner.py localhost 1-100
   This scans 100 ports (may take 10-20 seconds)
2. Observe duration in results

Expected Output Pattern:
- Scans all 100 ports
- Duration shown in results
- Summary shows correct port count

Screenshots Required:
- Screenshot showing the start of large scan
- Screenshot showing completion with duration and summary
"""

# TEST 2.10 COMMAND:
# python port_scanner.py localhost 1-100


"""
TEST CASE 2.11: Custom Timeout - Slow Scan
===========================================
Objective: Verify scanner timeout parameter works correctly
Expected Result: Scanner uses specified timeout value

Steps:
1. Run with default timeout: python port_scanner.py localhost 22-25
2. Run with custom timeout: python port_scanner.py localhost 22-25 -t 5
3. Compare results

Expected Behavior:
- Larger timeout (-t 5) may find different results on unreliable networks
- Both commands should complete successfully
- Custom timeout should be respected

Screenshots Required:
- Screenshot of default timeout scan (2 seconds)
- Screenshot of custom timeout scan (5 seconds)
- Both showing results and duration
"""

# TEST 2.11 COMMANDS:
# python port_scanner.py localhost 22-25
# python port_scanner.py localhost 22-25 -t 5


"""
TEST CASE 2.12: Help Menu - Scanner Usage
===========================================
Objective: Verify scanner provides helpful usage information
Expected Result: Help menu displays with examples

Steps:
1. Run: python port_scanner.py -h
2. Observe help output

Expected Output:
- Program description
- Usage examples
- Authorized hosts listed
- Warning about unauthorized scanning

Screenshots Required:
- Screenshot showing complete help menu output
"""

# TEST 2.12 COMMAND:
# python port_scanner.py -h


# ======================================================================================
# SCREENSHOT SUMMARY CHECKLIST
# ======================================================================================

"""
REQUIRED SCREENSHOTS - PART 1 (Socket Connection)
=================================================

Required Screenshots for Part 1:
☐ 1.1 - Server startup (listening on localhost:5000)
☐ 1.2 - Server side: Client connection established
☐ 1.2 - Client side: Successful connection
☐ 1.3 - Server receiving message and sending response
☐ 1.3 - Client sending message and receiving response
☐ 1.4 - Multiple message exchanges (both terminals)
☐ 1.5 - Error handling: Empty message rejection
☐ 1.6 - Server side: Graceful disconnect
☐ 1.6 - Client side: Graceful disconnect
☐ 1.7 - Client error when server not running
☐ 1.8 - (Optional) Multiple clients connected to server

Screenshot Requirements:
- All screenshots must include visible timestamps
- Both terminal output and any error messages clearly visible
- File names or terminal titles showing which is server/client
- Resolution and clarity sufficient for reading all text


REQUIRED SCREENSHOTS - PART 2 (Port Scanner)
============================================

Required Screenshots for Part 2:
☐ 2.1 - Localhost common ports scan with results
☐ 2.2 - Port range scanning (ports 1-10)
☐ 2.3 - Mixed port specification (comma and range)
☐ 2.4 - Remote scanme.nmap.org scan
☐ 2.5 - Invalid port number error (99999)
☐ 2.6 - Negative port number error
☐ 2.7 - Unauthorized host error (google.com)
☐ 2.8 - Unreachable host error
☐ 2.9 - Invalid port specification error (abc)
☐ 2.10 - Large range scan (1-100) start and completion
☐ 2.11 - Custom timeout scan comparison
☐ 2.12 - Help menu output

Screenshot Requirements:
- Include timestamp in each screenshot
- Show complete output including summary section
- All error messages fully visible
- Command used clearly shown in terminal


OVERALL REQUIREMENTS
====================
- Minimum 12-15 unique screenshots for Part 1
- Minimum 12+ unique screenshots for Part 2
- All screenshots must be clear and readable
- Include timestamps for verification
- Save with descriptive names (e.g., "1.1_server_startup.png")
"""

# ======================================================================================
# TESTING NOTES AND TIPS
# ======================================================================================

"""
IMPORTANT NOTES:
================

1. PORT AVAILABILITY ON LOCALHOST:
   - Most standard ports (80, 443, 22, etc.) will be CLOSED on localhost
   - unless you're running specific services that listen on those ports
   - This is NORMAL and EXPECTED behavior
   - The scanner is working correctly if it reports these as closed

2. TIMING AND DELAYS:
   - Port scanner includes 0.1 second delays between scans (respectful scanning)
   - Larger port ranges will take longer (intentional)
   - Timeout parameter affects how long to wait for each port response

3. AUTHORIZATION:
   - ONLY scan: localhost (127.0.0.1) and scanme.nmap.org
   - DO NOT scan any other systems
   - The authorization check will prevent unauthorized scanning

4. REMOTE HOST CONSIDERATIONS:
   - scanme.nmap.org may respond slower than localhost
   - Use higher timeout values (-t 3 or -t 5) for remote hosts
   - Limited port range recommended (not 1-65535)

5. ERROR HANDLING VERIFICATION:
   - Test all error cases documented in Test Cases 2.5-2.9
   - Verify error messages are clear and helpful
   - Verify error handling doesn't crash the program

6. DOCUMENTATION:
   - Keep all screenshots organized in a folder
   - Name them clearly (e.g., "test_1_1_server_startup.png")
   - Document which test case each screenshot corresponds to
   - Include any notes about unusual behavior or observations

7. MULTIPLE TEST RUNS:
   - It's acceptable to run tests multiple times
   - Different runs may produce different results (network variations)
   - Document any unusual variations observed
"""

print("Testing Instructions Created Successfully!")
print("=" * 70)
print("Total Test Cases: 24 (12 for Socket Connection, 12+ for Port Scanner)")
print("Minimum Screenshots Required: 24+")
print("=" * 70)
