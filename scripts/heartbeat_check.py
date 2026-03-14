#!/usr/bin/env python3
"""
心跳检查脚本 - 在心跳时运行
检查股价告警文件，如果有内容则返回告警信息
"""

import json
from pathlib import Path
from datetime import datetime

ALERT_FILE = Path(__file__).parent.parent / "memory" / "stock_alert.txt"
STATE_FILE = Path(__file__).parent.parent / "memory" / "stock_state.json"


def check_stock_alert() -> str:
    """检查是否有股价告警"""
    if ALERT_FILE.exists():
        with open(ALERT_FILE, 'r') as f:
            alert = f.read().strip()
        
        if alert:
            # 读取后清空，避免重复发送
            ALERT_FILE.unlink()
            return alert
    
    return None


def run_stock_monitor():
    """运行股价监控"""
    import subprocess
    script = Path(__file__).parent / "stock_monitor.py"
    subprocess.run(["python3", str(script)], timeout=60)


if __name__ == "__main__":
    # 先运行监控
    run_stock_monitor()
    
    # 检查告警
    alert = check_stock_alert()
    if alert:
        print(alert)
