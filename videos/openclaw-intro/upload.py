#!/usr/bin/env python3
"""
B站视频上传脚本
"""
import requests
import hashlib
import time
import os

# Cookie
SESSDATA = "f238f816%2C1789038776%2C948c7%2A32CjC-QCNDaAR4evu7YYpWyB7dywiPgkCMap-hy14C_U5stdKQj3ezs82VbkEU9fS0RfMSVlVSUXYwU0Q0SE1qNDRqZ2FnMjc3TjVLRDVtQlN1dHNiYlcyVWxiQ3o5TWU1ekFnQVI0YUd4TkZhb0JCQ0lSOXpTSkFUTW9jYVJxNjNENGFMbS1qcmFnIIEC"
BILI_JCT = "22481f970efc529434b6a428d21bea61"

# 视频信息
VIDEO_PATH = "/root/.openclaw/workspace/videos/openclaw-intro/output.mp4"
TITLE = "认识 OpenClaw：你的私人 AI 助手"
DESC = "OpenClaw 是一个开源的个人 AI 助手框架，不只是聊天，还能真正帮你做事。读写文件、运行命令、发布文章、自动化工作流，一句话搞定。访问 openclaw.ai 了解更多。"
TAGS = "AI,OpenClaw,人工智能,效率工具,开源"
TID = 171  # 科技->计算机技术

def get_file_size(path):
    return os.path.getsize(path)

def preupload():
    """获取上传地址和参数"""
    url = "https://member.bilibili.com/preupload"
    params = {
        "name": os.path.basename(VIDEO_PATH),
        "size": get_file_size(VIDEO_PATH),
        "r": "upos",
        "profile": "ugcupos/bup",
        "ssl": "0",
        "version": "2.11.0",
        "build": "2110000",
        "upcdn": "upos-sz-upcdnws.bilivideo.com",
        "probe_version": "20221109"
    }
    headers = {
        "Cookie": f"SESSDATA={SESSDATA}; bili_jct={BILI_JCT}",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    resp = requests.get(url, params=params, headers=headers)
    return resp.json()

def main():
    print(f"视频文件: {VIDEO_PATH}")
    print(f"文件大小: {get_file_size(VIDEO_PATH)} bytes")
    print(f"标题: {TITLE}")
    print(f"分区: {TID}")
    print(f"标签: {TAGS}")
    print()
    
    # 获取上传参数
    print("正在获取上传参数...")
    try:
        upload_info = preupload()
        print(f"上传参数: {upload_info}")
    except Exception as e:
        print(f"获取上传参数失败: {e}")
        return
    
    print("\n注意: B站视频上传需要分片上传，流程较复杂。")
    print("建议使用 biliup 工具或手动上传。")
    print(f"\n视频文件位置: {VIDEO_PATH}")

if __name__ == "__main__":
    main()
