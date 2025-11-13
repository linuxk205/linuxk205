# Security Scan Report for scanme.nmap.org

## Discovered Subdomains
- scanme.nmap.org

---

## Detailed Scan for scanme.nmap.org

### Nmap Port Scan Results
```
# Nmap 7.94SVN scan initiated Thu Nov 13 00:07:25 2025 as: nmap -sV -T4 -Pn -oN reports/scanme.nmap.org/scanme.nmap.org/nmap_scan.txt scanme.nmap.org
Nmap scan report for scanme.nmap.org (45.33.32.156)
Host is up (0.052s latency).
Other addresses for scanme.nmap.org (not scanned): 2600:3c01::f03c:91ff:fe18:bb2f
Not shown: 996 closed tcp ports (conn-refused)
PORT      STATE SERVICE    VERSION
22/tcp    open  ssh        OpenSSH 6.6.1p1 Ubuntu 2ubuntu2.13 (Ubuntu Linux; protocol 2.0)
80/tcp    open  http       Apache httpd 2.4.7 ((Ubuntu))
9929/tcp  open  nping-echo Nping echo
31337/tcp open  tcpwrapped
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
# Nmap done at Thu Nov 13 00:07:33 2025 -- 1 IP address (1 host up) scanned in 7.66 seconds

```

### Nikto Web Vulnerability Scan Results
```
- Nikto v2.1.5/2.1.5
+ Target Host: scanme.nmap.org
+ Target Port: 80
+ GET /: The anti-clickjacking X-Frame-Options header is not present.
+ OPTIONS /: Allowed HTTP Methods: GET, HEAD, POST, OPTIONS
- Nikto v2.1.5/2.1.5
+ Target Host: scanme.nmap.org
+ Target Port: 80
+ GET /: The anti-clickjacking X-Frame-Options header is not present.
+ OPTIONS /: Allowed HTTP Methods: GET, HEAD, POST, OPTIONS

```

---

## Detailed Scan for scanme.nmap.org

### Nmap Port Scan Results
```
# Nmap 7.94SVN scan initiated Thu Nov 13 00:07:25 2025 as: nmap -sV -T4 -Pn -oN reports/scanme.nmap.org/scanme.nmap.org/nmap_scan.txt scanme.nmap.org
Nmap scan report for scanme.nmap.org (45.33.32.156)
Host is up (0.052s latency).
Other addresses for scanme.nmap.org (not scanned): 2600:3c01::f03c:91ff:fe18:bb2f
Not shown: 996 closed tcp ports (conn-refused)
PORT      STATE SERVICE    VERSION
22/tcp    open  ssh        OpenSSH 6.6.1p1 Ubuntu 2ubuntu2.13 (Ubuntu Linux; protocol 2.0)
80/tcp    open  http       Apache httpd 2.4.7 ((Ubuntu))
9929/tcp  open  nping-echo Nping echo
31337/tcp open  tcpwrapped
Service Info: OS: Linux; CPE: cpe:/o:linux:linux_kernel

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
# Nmap done at Thu Nov 13 00:07:33 2025 -- 1 IP address (1 host up) scanned in 7.66 seconds

```

### Nikto Web Vulnerability Scan Results
```
- Nikto v2.1.5/2.1.5
+ Target Host: scanme.nmap.org
+ Target Port: 80
+ GET /: The anti-clickjacking X-Frame-Options header is not present.
+ OPTIONS /: Allowed HTTP Methods: GET, HEAD, POST, OPTIONS
- Nikto v2.1.5/2.1.5
+ Target Host: scanme.nmap.org
+ Target Port: 80
+ GET /: The anti-clickjacking X-Frame-Options header is not present.
+ OPTIONS /: Allowed HTTP Methods: GET, HEAD, POST, OPTIONS

```
