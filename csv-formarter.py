#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# © NAuliajati

import csv
import re
count = 0
ip_addresses = []

# Ekstrak IP "IP blocked [IP_ADDRESS]"
ip_pattern = r'IP blocked (\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'

try:
    # works-1.csv -> Ganti dengan file hasil generate csv Wazuh
    with open('works-1.csv', 'r', encoding='utf-8-sig') as datanya:
        csv_reader = csv.reader(datanya, delimiter=",", quotechar='"')
        row_count = 0
        for row in csv_reader:
            row_count += 1
            print(f"Row {row_count}: {len(row)} columns - {repr(row)}")
            if row_count == 1:  # Skip csv header - Test
                continue

            # Gabungkan semua kolom menjadi satu {string} untuk pencarian
            full_text = ' '.join(row)

            # Ekstrak IP dari kolom data.parameters.alert.data.srcip (index 4)
            if len(row) >= 5 and row[4].strip():
                # Data dalam format terpisah, ambil dari kolom ke-5
                srcip = row[4].strip().strip('"')
                if re.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$', srcip):
                    ip_addresses.append(srcip)
                    print(f"Found IP from srcip column: {srcip}")
                    count += 1
            else:
                #Cari IP menggunakan regex pattern dari full text
                ip_match = re.search(ip_pattern, full_text)
                if ip_match:
                    ip_address = ip_match.group(1)
                    ip_addresses.append(ip_address)
                    print(f"Found IP from regex: {ip_address}")
                    count += 1
        print(f"Total rows: {row_count}")
except Exception as e:
    print(f"Error: {e}")

print(f"IP count: {count}")

# Write IP addresses ke file ip-saja.txt
try:
    with open('ip-saja.txt', 'w') as ip_file:
        for ip in ip_addresses:
            ip_file.write(ip + '\n')
    print(f"IP addresses written to ip-saja.txt ({len(ip_addresses)} IPs)")
except Exception as e:
    print(f"Error writing to file: {e}")
