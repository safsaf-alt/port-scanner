\# Port Scanner



A simple Python TCP port scanner that checks which ports are open on a target machine.



\## What it does

\- Scans a range of ports on a given target (hostname or IP)

\- Uses TCP connect attempts to detect open ports

\- Reports which ports responded as "open"



\## How to run



```bash

python port\_scanner.py

```



You'll be prompted for:

\- \*\*Target\*\* — use `localhost` to scan your own machine

\- \*\*Start port\*\* and \*\*End port\*\* — e.g. `1` to `1024` for common ports



\## ⚠️ Legal / ethical note



Only scan machines you own or have explicit permission to scan. Scanning devices without authorization is illegal in most jurisdictions, including under Malaysia's Computer Crimes Act 1997. This tool defaults to scanning `localhost` (your own machine) for safe, legal practice.



\## How it works



For each port in the range, the script attempts a TCP connection using Python's `socket` library. If the connection succeeds, the port is open — meaning some service is actively listening there. This is the same core technique used by real-world scanners like Nmap, just without the speed optimizations (e.g. threading, which real scanners use to check many ports simultaneously).



\## Example output
Enter target (use 'localhost' for your own machine): localhost
Start port (e.g. 1): 1
End port (e.g. 1024): 1024
Scanning localhost from port 1 to 1024...
✅ Port 135 is OPEN
Scan finished. Found 1 open port(s): [135]

## Why I built this

Practicing networking fundamentals and socket programming as part of learning cybersecurity basics.
