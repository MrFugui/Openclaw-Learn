#!/usr/bin/env python3
"""
南威软件(603636)股价监控脚本
通过搜索获取股价，当大幅波动时发送通知
"""

import subprocess
import json
import re
import sys
from datetime import datetime
from pathlib import Path

# 股票配置
STOCK_CODE = "603636"
STOCK_NAME = "南威软件"

# 波动阈值（百分比）
THRESHOLD_PERCENT = 3.0

# 状态文件
STATE_FILE = Path(__file__).parent.parent / "memory" / "stock_state.json"
ALERT_FILE = Path(__file__).parent.parent / "memory" / "stock_alert.txt"


def get_stock_price_via_search() -> dict:
    """通过讯飞搜索获取股价"""
    search_script = Path(__file__).parent.parent / "skills" / "xfyun-search" / "scripts" / "search.py"
    
    try:
        result = subprocess.run(
            ["python3", str(search_script), f"{STOCK_NAME} {STOCK_CODE} 收盘价", "--limit", "5"],
            capture_output=True,
            text=True,
            timeout=30
        )
        
        output = result.stdout
        
        # 从搜索结果提取价格
        # 格式: "10.08↓ 今开:10.24最高:10.34...昨收:10.24"
        
        # 提取当前价（第一个数字）
        current_match = re.search(r'^(\d+\.\d+)[↑↓]', output, re.MULTILINE)
        # 提取昨收
        prev_match = re.search(r'昨收[：:](\d+\.\d+)', output)
        # 提取最高
        high_match = re.search(r'最高[：:](\d+\.\d+)', output)
        # 提取最低
        low_match = re.search(r'最低[：:](\d+\.\d+)', output)
        
        current_price = None
        prev_close = None
        
        if current_match:
            current_price = float(current_match.group(1))
        if prev_match:
            prev_close = float(prev_match.group(1))
        
        # 如果没找到当前价，用昨收
        if current_price is None and prev_match:
            current_price = float(prev_match.group(1))
        
        if current_price:
            # 计算涨跌幅
            change_percent = 0
            if prev_close and prev_close > 0:
                change_percent = ((current_price - prev_close) / prev_close) * 100
            
            return {
                'name': STOCK_NAME,
                'code': STOCK_CODE,
                'current': current_price,
                'prev_close': prev_close or current_price,
                'high': float(high_match.group(1)) if high_match else current_price,
                'low': float(low_match.group(1)) if low_match else current_price,
                'change_percent': change_percent,
                'timestamp': datetime.now().isoformat(),
            }
            
    except Exception as e:
        print(f"搜索股价失败: {e}", file=sys.stderr)
    
    return None


def load_state() -> dict:
    if STATE_FILE.exists():
        with open(STATE_FILE, 'r') as f:
            return json.load(f)
    return {}


def save_state(state: dict):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(STATE_FILE, 'w') as f:
        json.dump(state, f, indent=2, ensure_ascii=False)


def send_alert(stock_data: dict, change_percent: float, direction: str):
    """写入告警文件，由心跳检测发送"""
    ALERT_FILE.parent.mkdir(parents=True, exist_ok=True)
    
    alert_msg = f"""🚨 股价波动提醒

股票: {STOCK_NAME} ({STOCK_CODE})
当前价格: {stock_data['current']:.2f} 元
涨跌幅: {change_percent:+.2f}%
方向: {direction}

时间: {stock_data['timestamp']}
"""
    
    with open(ALERT_FILE, 'w') as f:
        f.write(alert_msg)
    
    print(alert_msg)


def main():
    print(f"=== {STOCK_NAME}({STOCK_CODE}) 股价监控 ===")
    
    # 获取股价
    stock_data = get_stock_price_via_search()
    
    if not stock_data:
        print("无法获取股价数据")
        return
    
    # 加载状态
    state = load_state()
    
    change_percent = stock_data['change_percent']
    
    print(f"[{stock_data['timestamp']}] {STOCK_NAME}: {stock_data['current']:.2f} 元 ({change_percent:+.2f}%)")
    
    # 检查是否需要告警
    should_alert = abs(change_percent) >= THRESHOLD_PERCENT
    
    if should_alert:
        direction = "大涨📈" if change_percent > 0 else "大跌📉"
        send_alert(stock_data, change_percent, direction)
    
    # 保存状态
    state['last_check'] = stock_data
    save_state(state)
    
    return should_alert


if __name__ == "__main__":
    main()
