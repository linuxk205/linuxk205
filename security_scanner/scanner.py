#!/usr/bin/env python3

import argparse
import os
import sys
import subprocess

def find_subdomains(target, reports_dir):
    print("[*] Starting subdomain enumeration...")
    output_file = os.path.join(reports_dir, "subdomains.txt")
    try:
        command = f"/home/jules/go/bin/assetfinder --subs-only {target}"
        result = subprocess.run(command, shell=True, capture_output=True, text=True, check=True)

        with open(output_file, "w") as f:
            f.write(result.stdout)

        print(f"[*] Subdomain enumeration complete. Results saved to {output_file}")
        return result.stdout.splitlines()
    except FileNotFoundError:
        print("[!] assetfinder not found. Please ensure it is in your PATH.", file=sys.stderr)
        return []
    except subprocess.CalledProcessError as e:
        print(f"[!] Error running assetfinder: {e.stderr}", file=sys.stderr)
        return []

def port_scan(target, reports_dir):
    print(f"[*] Starting port scan for: {target}")
    output_file = os.path.join(reports_dir, "nmap_scan.txt")
    try:
        # Using -Pn to treat all hosts as online, which can be useful for firewalled targets.
        command = f"nmap -sV -T4 -Pn -oN {output_file} {target}"
        subprocess.run(command, shell=True, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"[*] Port scan for {target} complete. Results saved to {output_file}")
    except FileNotFoundError:
        print("[!] nmap not found. Please install it first.", file=sys.stderr)
    except subprocess.CalledProcessError as e:
        print(f"[!] Error running nmap: {e.stderr}", file=sys.stderr)

def web_vuln_scan(target, reports_dir):
    print(f"[*] Starting web vulnerability scan for: {target}")
    output_file = os.path.join(reports_dir, "nikto_scan.txt")
    try:
        # Added -Tuning 10 to reduce false positives and be less intrusive
        command = f"nikto -h {target} -Tuning 10 -output {output_file} -Format txt"
        subprocess.run(command, shell=True, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print(f"[*] Web vulnerability scan for {target} complete. Results saved to {output_file}")
    except FileNotFoundError:
        print("[!] nikto not found. Please install it first.", file=sys.stderr)
    except subprocess.CalledProcessError as e:
        # Nikto often returns a non-zero exit code even on success, so we check stderr.
        if e.stderr:
            print(f"[!] Error running nikto: {e.stderr}", file=sys.stderr)

def generate_report(target, reports_dir, subdomains):
    print("[*] Generating final report...")
    final_report_path = os.path.join(reports_dir, "final_report.md")

    with open(final_report_path, "w") as report:
        report.write(f"# Security Scan Report for {target}\n\n")

        report.write("## Discovered Subdomains\n")
        if subdomains:
            for sub in subdomains:
                report.write(f"- {sub}\n")
        else:
            report.write("No subdomains discovered.\n")
        report.write("\n")

        all_targets = [target] + subdomains
        for t in all_targets:
            sub_report_dir = os.path.join(reports_dir, t)
            report.write(f"---\n\n## Detailed Scan for {t}\n\n")

            # Nmap results
            report.write("### Nmap Port Scan Results\n")
            nmap_file = os.path.join(sub_report_dir, "nmap_scan.txt")
            if os.path.exists(nmap_file):
                with open(nmap_file, "r") as f:
                    report.write(f"```\n{f.read()}\n```\n")
            else:
                report.write("Nmap scan was not performed or failed.\n")
            report.write("\n")

            # Nikto results
            report.write("### Nikto Web Vulnerability Scan Results\n")
            nikto_file = os.path.join(sub_report_dir, "nikto_scan.txt")
            if os.path.exists(nikto_file):
                with open(nikto_file, "r") as f:
                    report.write(f"```\n{f.read()}\n```\n")
            else:
                report.write("Nikto scan was not performed or failed.\n")
            report.write("\n")

    print(f"[*] Final report generated: {final_report_path}")


def main():
    parser = argparse.ArgumentParser(description="Comprehensive Security Scanner")
    parser.add_argument("target", help="The target domain or IP address to scan.")
    args = parser.parse_args()

    target = args.target.strip()
    main_reports_dir = "reports"

    if not os.path.exists(main_reports_dir):
        os.makedirs(main_reports_dir)

    target_reports_dir = os.path.join(main_reports_dir, target)
    if not os.path.exists(target_reports_dir):
        os.makedirs(target_reports_dir)

    print(f"[*] Starting scan for target: {target}")

    subdomains = find_subdomains(target, target_reports_dir)

    scan_targets = list(set([target] + subdomains))

    for t in scan_targets:
        subdomain_reports_dir = os.path.join(target_reports_dir, t)
        if not os.path.exists(subdomain_reports_dir):
            os.makedirs(subdomain_reports_dir)
        port_scan(t, subdomain_reports_dir)
        web_vuln_scan(t, subdomain_reports_dir)

    generate_report(target, target_reports_dir, subdomains)
    print("[*] Scan finished.")

if __name__ == "__main__":
    main()
