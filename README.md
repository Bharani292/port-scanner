# Port Scanner

Scans ports on a host to check if they are Open or Closed.

## How to Run
python port_scanner.py

## How to Test
1. Open terminal and run: python -m http.server 8000
2. Then run the scanner and enter host: 127.0.0.1

## Sample Output
Scanning 127.0.0.1...
Port 22: Closed
Port 80: Closed
Port 443: Closed
Port 8000: Open
Port 8080: Closed

## Note
Only scan systems you own or have permission to scan.
