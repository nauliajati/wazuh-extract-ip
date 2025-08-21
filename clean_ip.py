#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# © NAuliajati

try:
    with open('ip-saja.txt', 'r') as file:
        ip_list = [line.strip() for line in file if line.strip()]

    print(f"File Tersedia")

except FileNotFoundError:
    print("File tidak ditemukan!")
    exit(1)
except Exception as e:
    print(f"Error reading file: {e}")
    exit(1)


total_before = len(ip_list)
print(f"Total IP addresses: {total_before}")

# Hitung duplikat
ip_count = {}
for ip in ip_list:
    ip_count[ip] = ip_count.get(ip, 0) + 1

# Cari IP duplikat
duplicates = {ip: count for ip, count in ip_count.items() if count > 1}
total_duplicates = sum(count - 1 for count in duplicates.values())

print(f"IP addresses duplikat: {len(duplicates)}")
print(f"Total IP duplikat: {total_duplicates}")

# Tampilkan detail duplikat
if duplicates:
    print("\n Rincian IP duplikat:")
    for ip, count in sorted(duplicates.items()):
        print(f"   {ip} : {count} kali")

# Bersihkan duplikat IP
unique_ips = list(set(ip_list))
unique_ips.sort()

total_after = len(unique_ips)
print(f"\nTotal IP addresses setelah dibersihkan: {total_after}")
print(f"IP addresses yang dihapus: {total_before - total_after}")

# Write ke file ip-bersih.txt
try:
    with open('ip-bersih.txt', 'w') as clean_file:
        for ip in unique_ips:
            clean_file.write(ip + '\n')

    print(f"Clean IP addresses berhasil disimpan ke ip-bersih.txt")

except Exception as e:
    print(f"Error writing to ip-bersih.txt: {e}")

# Summary
print("\n" + "="*50)
print("SUMMARY: ")
print("="*50)
print(f"Total IP sebelum dibersihkan: {total_before:>6}")
print(f"IP dengan duplikat          : {len(duplicates):>6}")
print(f"Total duplikat entries      : {total_duplicates:>6}")
print(f"Total IP setelah dibersihkan: {total_after:>6}")
# print(f"Ratio              : {((total_before-total_after)/total_before*100):>5.1f}%")
print("="*50)
print("=== IP Address Cleaning - © NAuliajati ===\n")
