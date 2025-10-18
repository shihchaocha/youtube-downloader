#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
YouTube 影片下載器
使用 yt-dlp 下載 YouTube 影片為 MP4 格式
"""

import os
import sys
import yt_dlp
from pathlib import Path


def setup_download_directory():
    """建立下載資料夾"""
    download_dir = Path("./download")
    download_dir.mkdir(exist_ok=True)
    return download_dir


def download_youtube_video(url, output_path):
    """
    下載 YouTube 影片
    
    Args:
        url (str): YouTube 影片網址
        output_path (str): 輸出檔案路徑
    """
    # 設定 yt-dlp 選項
    ydl_opts = {
        'format': 'best[ext=mp4]/best',  # 優先選擇 mp4 格式
        'outtmpl': str(output_path),     # 輸出檔案名稱模板
        'noplaylist': True,               # 不下載播放清單，只下載單一影片
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            # 取得影片資訊
            info = ydl.extract_info(url, download=False)
            title = info.get('title', 'Unknown')
            print(f"正在下載: {title}")
            
            # 下載影片
            ydl.download([url])
            print(f"下載完成！檔案已儲存至: {output_path}")
            
    except Exception as e:
        print(f"下載失敗: {str(e)}")
        return False
    
    return True


def main():
    """主程式"""
    print("=== YouTube 影片下載器 ===")
    
    # 建立下載資料夾
    download_dir = setup_download_directory()
    print(f"下載資料夾: {download_dir.absolute()}")
    
    # 取得使用者輸入的 YouTube 網址
    while True:
        url = input("\n請輸入 YouTube 影片網址 (輸入 'quit' 結束): ").strip()
        
        if url.lower() == 'quit':
            print("程式結束")
            break
            
        if not url:
            print("請輸入有效的網址")
            continue
            
        if 'youtube.com' not in url and 'youtu.be' not in url:
            print("請輸入有效的 YouTube 網址")
            continue
        
        # 下載影片
        print(f"\n開始下載: {url}")
        success = download_youtube_video(url, download_dir / "%(title)s.%(ext)s")
        
        if success:
            print("下載成功！")
        else:
            print("下載失敗，請檢查網址是否正確")


if __name__ == "__main__":
    main()

