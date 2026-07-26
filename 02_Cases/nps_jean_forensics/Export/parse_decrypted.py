import re

infile = "/home/autopsy/cases/nps_jean_forensics/Export/outlook_decrypted.pst"

print("Scanning file for raw email distributions...")
with open(infile, "rb") as f:
    data = f.read()
    
# Find anything resembling an email address
emails = re.findall(b'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,6}', data)
unique_emails = sorted(list(set(e.decode('latin1') for e in emails)))

print(f"Found {len(unique_emails)} unique email strings:")
for email in unique_emails[:50]: # Print first 50 matches
    print(f"  {email}")
