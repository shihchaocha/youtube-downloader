#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
測試 YouTube 下載器
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from youtube_downloader import setup_download_directory, download_youtube_video

def test_setup():
    """測試資料夾建立功能"""
    print("測試資料夾建立...")
    download_dir = setup_download_directory()
    print(f"下載資料夾: {download_dir}")
    print(f"資料夾存在: {download_dir.exists()}")
    return download_dir.exists()

def test_download():
    """測試下載功能（使用一個短影片）"""
    print("\n測試下載功能...")
    # 使用一個短的測試影片
    test_url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"  # Rick Roll (很短)
    download_dir = setup_download_directory()
    output_path = download_dir / "test_video.%(ext)s"
    
    print(f"測試網址: {test_url}")
    print(f"輸出路徑: {output_path}")
    
    # 注意：這會實際下載影片，請確保網路連線正常
    return download_youtube_video(test_url, output_path)

if __name__ == "__main__":
    print("=== 測試 YouTube 下載器 ===")
    
    # 測試資料夾建立
    if test_setup():
        print("✓ 資料夾建立測試通過")
    else:
        print("✗ 資料夾建立測試失敗")
        sys.exit(1)
    
    # 測試下載（可選）
    print("\n是否要測試實際下載？(y/n): ", end="")
    choice = input().lower()
    if choice == 'y':
        if test_download():
            print("✓ 下載測試通過")
        else:
            print("✗ 下載測試失敗")
    else:
        print("跳過下載測試")
    
    print("\n測試完成！")

