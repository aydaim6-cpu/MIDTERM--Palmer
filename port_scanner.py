"""
Port Scanner Implementation
This script scans specified ports on a target host to determine if they are open or closed.
IMPORTANT: Only scan localhost (127.0.0.1) and scanme.nmap.org
Scanning other systems without permission is illegal and unethical.

Author: Student Name
Date: 2026-06-07
"""

import socket
import argparse
import sys
import time
from datetime import datetime


class PortScanner:
    """
    A class to perform port scanning on a target host.
    """
    
    def __init__(self, timeout=2):
        """
        Initialize the port scanner.
        
        Args:
            timeout: Timeout in seconds for each connection attempt (default: 2)
        """
        self.timeout = timeout
        self.open_ports = []
        self.closed_ports = []
    
    def is_valid_port(self, port):
        """
        Validate that a port number is in the valid range (1-65535).
        
        Args:
            port: Port number to validate
            
        Returns:
            bool: True if port is valid, False otherwise
        """
        try:
            port_num = int(port)
            return 1 <= port_num <= 65535
        except ValueError:
            return False
    
    def is_authorized_host(self, host):
        """
        Check if the target host is authorized for scanning.
        
        Args:
            host: Hostname or IP address
            
        Returns:
            bool: True if host is authorized, False otherwise
        """
        authorized_hosts = [
            'localhost',
            '127.0.0.1',
            'scanme.nmap.org'
        ]
        return host.lower() in authorized_hosts
    
    def resolve_hostname(self, host):
        """
        Resolve hostname to IP address.
        
        Args:
            host: Hostname or IP address
            
        Returns:
            str: IP address, or None if resolution fails
        """
        try:
            ip = socket.gethostbyname(host)
            print(f"[RESOLVED] {host} -> {ip}")
            return ip
        except socket.gaierror:
            print(f"[ERROR] Could not resolve hostname: {host}")
            return None
    
    def scan_port(self, host, port):
        """
        Attempt to connect to a specific port on the target host.
        
        Args:
            host: Target hostname or IP address
            port: Port number to scan
            
        Returns:
            bool: True if port is open, False if closed
        """
        try:
            # Create a socket object
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            
            # Set timeout for the connection attempt
            sock.settimeout(self.timeout)
            
            # Attempt to connect
            result = sock.connect_ex((host, port))
            sock.close()
            
            # If result is 0, connection was successful (port is open)
            return result == 0
        
        except socket.error as e:
            print(f"[ERROR] Error scanning port {port}: {e}")
            return False
    
    def scan_ports(self, host, ports):
        """
        Scan multiple ports on the target host.
        
        Args:
            host: Target hostname or IP address
            ports: List of port numbers to scan
        """
        # Verify host is authorized
        if not self.is_authorized_host(host):
            print(f"[ERROR] Scanning {host} is not authorized")
            print("[INFO] You are only authorized to scan:")
            print("       - localhost (127.0.0.1)")
            print("       - scanme.nmap.org")
            return
        
        # Resolve hostname to IP
        ip = self.resolve_hostname(host)
        if not ip and host != 'localhost':
            return
        
        # Use localhost IP for localhost resolution
        if host == 'localhost':
            ip = '127.0.0.1'
        
        print(f"\n[SCAN STARTED] Scanning {host} ({ip})")
        print(f"[TIME] {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"[PORTS] Scanning {len(ports)} port(s)...\n")
        
        # Reset results
        self.open_ports = []
        self.closed_ports = []
        
        start_time = time.time()
        
        # Scan each port
        for port in ports:
            # Validate port number
            if not self.is_valid_port(port):
                print(f"[INVALID] Port {port} is out of valid range (1-65535)")
                continue
            
            print(f"[SCANNING] Port {port}...", end=" ", flush=True)
            
            if self.scan_port(ip, port):
                print("[OPEN]")
                self.open_ports.append(port)
            else:
                print("[CLOSED]")
                self.closed_ports.append(port)
            
            # Add small delay to be respectful to the target
            time.sleep(0.1)
        
        end_time = time.time()
        
        # Display results
        self.display_results(host, ip, end_time - start_time)
    
    def display_results(self, host, ip, elapsed_time):
        """
        Display the scan results in a formatted manner.
        
        Args:
            host: Target hostname
            ip: Target IP address
            elapsed_time: Time taken to complete the scan
        """
        print(f"\n{'='*50}")
        print(f"[SCAN RESULTS] for {host} ({ip})")
        print(f"[TIME] {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print(f"[DURATION] {elapsed_time:.2f} seconds")
        print(f"{'='*50}")
        
        if self.open_ports:
            print(f"\n[OPEN PORTS] ({len(self.open_ports)} found):")
            for port in sorted(self.open_ports):
                try:
                    service = socket.getservbyport(port)
                except OSError:
                    service = "Unknown"
                print(f"  Port {port:5d} - {service}")
        else:
            print("\n[OPEN PORTS] None found")
        
        if self.closed_ports:
            print(f"\n[CLOSED PORTS] ({len(self.closed_ports)} found)")
        
        print(f"\n[SUMMARY]")
        print(f"  Total ports scanned: {len(self.open_ports) + len(self.closed_ports)}")
        print(f"  Open ports: {len(self.open_ports)}")
        print(f"  Closed ports: {len(self.closed_ports)}")
        print(f"{'='*50}\n")


def parse_arguments():
    """
    Parse command-line arguments.
    
    Returns:
        argparse.Namespace: Parsed arguments
    """
    parser = argparse.ArgumentParser(
        description="Port Scanner - Scan ports on authorized hosts only",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
AUTHORIZED HOSTS:
  localhost (127.0.0.1) - Your local system
  scanme.nmap.org - Test target for port scanners

EXAMPLES:
  python port_scanner.py localhost 80,443,22
  python port_scanner.py 127.0.0.1 22-25
  python port_scanner.py scanme.nmap.org 80,443,8080

WARNING: Unauthorized scanning is illegal and unethical!
        """
    )
    
    parser.add_argument(
        'host',
        help='Target hostname or IP address (localhost or scanme.nmap.org only)'
    )
    
    parser.add_argument(
        'ports',
        help='Ports to scan (comma-separated or range: e.g., 80,443,22-25)'
    )
    
    parser.add_argument(
        '-t', '--timeout',
        type=int,
        default=2,
        help='Connection timeout in seconds (default: 2)'
    )
    
    return parser.parse_args()


def parse_ports(ports_str):
    """
    Parse port specification string into a list of port numbers.
    
    Args:
        ports_str: Port specification (comma-separated or range format)
                  Examples: "80", "80,443", "22-25", "80,443,22-25"
    
    Returns:
        list: List of port numbers, or empty list if parsing fails
    """
    ports = []
    
    try:
        # Split by comma for multiple specifications
        specifications = ports_str.split(',')
        
        for spec in specifications:
            spec = spec.strip()
            
            if '-' in spec:
                # Handle range format (e.g., "22-25")
                start, end = spec.split('-')
                start, end = int(start.strip()), int(end.strip())
                
                if start > end:
                    print(f"[ERROR] Invalid port range: {spec} (start > end)")
                    continue
                
                ports.extend(range(start, end + 1))
            else:
                # Handle single port
                ports.append(int(spec))
        
        return ports
    
    except ValueError:
        print(f"[ERROR] Invalid port specification: {ports_str}")
        print("[HINT] Use format: 80 or 80,443 or 22-25 or 80,443,22-25")
        return []


def main():
    """
    Main function to run the port scanner.
    """
    # Parse command-line arguments
    args = parse_arguments()
    
    # Parse ports
    ports = parse_ports(args.ports)
    if not ports:
        sys.exit(1)
    
    # Create scanner instance
    scanner = PortScanner(timeout=args.timeout)
    
    # Perform scan
    scanner.scan_ports(args.host, ports)


if __name__ == "__main__":
    main()
