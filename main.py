# main.py
from fastapi import FastAPI, BackgroundTasks, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import time
import random

# SynapScale TikTok Automation API
app = FastAPI(title="SynapScale TikTok Engine API", version="1.0")

# ジェシーのUI（index.html）から通信できるようにCORSを許可
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 本番環境では特定のURLに絞る
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# UIから送られてくる投稿データの定義
class PostData(BaseModel):
    video_path: str
    caption: str
    scheduled_time: str = "now"

# --- ルークの極秘ロジック（モックアップ） ---
def execute_tiktok_upload(video_path: str, caption: str):
    """
    ここでPlaywright等を使用してヘッドレスブラウザを立ち上げ、
    動的プロキシ経由でTikTokへの実際のアップロード処理を行う。
    """
    print(f"🔄 [System] 住宅用動的プロキシをアサイン中...")
    time.sleep(1) # プロキシ接続のシミュレーション
    print(f"🔄 [System] フィンガープリントを偽装完了。ボット検知をバイパス。")
    time.sleep(1.5) # アップロード時間のシミュレーション
    
    # 成功率100%のシミュレーション（ランダムでエラーを出すことも可能）
    if random.choice([True, True, True, False]): # 意図的に稀に失敗させるテスト用
        print(f"✅ [Success] 動画 '{video_path}' の投稿が完了しました！ キャプション: {caption}")
        return True
    else:
        print(f"❌ [Error] TikTok側のセッションタイムアウト。自動リトライします。")
        return False

# --- APIエンドポイント ---
@app.post("/api/v1/tiktok/post")
async def create_tiktok_post(data: PostData, background_tasks: BackgroundTasks):
    """
    UIからこのURLを叩くと、裏側で非同期に投稿タスクが走る。
    """
    print(f"📥 [API] 投稿リクエストを受信しました: {data.video_path}")
    
    # バックグラウンドで実際の投稿処理（execute_tiktok_upload）を走らせる
    # これによりUI側は「待たされる」ことなく即座にレスポンスを受け取れる
    background_tasks.add_task(execute_tiktok_upload, data.video_path, data.caption)
    
    return {
        "status": "success",
        "message": "TikTokへの自動投稿タスクをキューに追加しました。",
        "task_details": {
            "video": data.video_path,
            "caption": data.caption
        }
    }

@app.get("/api/v1/health")
async def health_check():
    return {"status": "ALL_SYSTEMS_ONLINE", "component": "TikTok Engine"}