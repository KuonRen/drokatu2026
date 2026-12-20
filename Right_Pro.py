import time
from codrone_edu.drone import Drone

def move_test():
    drone = Drone()
    # ドローンとPCを接続する
    drone.pair()
    # トリム値を設定
    drone.set_trim(-38, 34)  # トリム値を設定
    time.sleep(1)
    # 離陸する
    drone.takeoff()                             # 離陸（↕70～80cm）
    print("スーパー宮本せいじ号発進！！！")
    # poll_down = -0.55  # カードドロップの時に下げる値
    # move_card = 0.8
    drone.set_controller_LED(255, 0, 0, 100)    # コントローラーLED：赤
    drone.set_drone_LED(255, 0, 0, 100)         # ドローンLED：赤
    drone.hover(1)

    # 実際に飛行するコード

    # Ⅰ．ドリブルチャレンジ
    drone.move_distance(0.6, 0, 0, 0.5)  # 前進
    drone.hover(1)
    drone.move_distance(0, 0, -0.5, 0.5)  # 下降
    drone.hover(1)
    drone.move_distance(1.12, 0.1, 0, 0.5)  # 前進
    drone.hover(1)
    drone.move_distance(0, 0.2, 0, 0.5)  # 左移動
    drone.hover(1)
    drone.move_distance(1.5, 0, 0, 0.3)  # 前進
    drone.hover(1)

    # Ⅱ．タワー&ブラインド
    drone.move_distance(0, 0, -0.5, 0.5)  # 上昇
    drone.hover(1)
    drone.move_distance(0, -0.8, 0, 0.5)  # 右移動
    drone.hover(1)
    drone.move_distance(1.3, 0, 0, 0.5)  # 前進
    drone.hover(1)
    drone.move_distance(0, 0.55, 0, 0.5) # 左移動
    drone.hover(1)

    # 着陸
    print("[Ⅲ-07] 着陸指令", flush=True)
    drone.land()
    print("[Ⅲ-08] 接続を閉じる", flush=True)
    drone.close()
    print("[END] 飛行プログラム終了", flush=True)


# 接続準備から着陸まで、例外が出た箇所をターミナルに残す。
try:
    print("[START] 接続準備・離陸処理を開始", flush=True)
    move_test()
except Exception:
    print("[ERROR] 処理中断。最後の操作ログと下の例外を確認してください。", flush=True)
    raise
