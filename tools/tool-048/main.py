# -*- coding: utf-8 -*-

"""
Tool: Raqib-Defense-Tool-048
Arabic Name: أداة رقيب الدفاعية رقم 048
Developer: طلال السحيمي / Talal AlSuhaimi
Purpose: Defensive cybersecurity utility
"""

import os
import json
import socket
import hashlib
import platform
import datetime


def file_hash(path):
    sha256 = hashlib.sha256()
    with open(path, "rb") as f:
        sha256.update(f.read())
    return sha256.hexdigest()


def main():
    os.makedirs("reports", exist_ok=True)

    report = {
        "tool": "Raqib-Defense-Tool-048",
        "arabic_name": "أداة رقيب الدفاعية رقم 048",
        "developer_ar": "طلال السحيمي",
        "developer_en": "Talal AlSuhaimi",
        "hostname": socket.gethostname(),
        "system": platform.system(),
        "release": platform.release(),
        "machine": platform.machine(),
        "tool_hash": file_hash(__file__),
        "timestamp": datetime.datetime.now().isoformat(),
        "status": "ready"
    }

    with open("reports/report.json", "w", encoding="utf-8") as f:
        json.dump(report, f, ensure_ascii=False, indent=4)

    print("تم تشغيل الأداة بنجاح")
    print("Report saved: reports/report.json")


if __name__ == "__main__":
    main()
