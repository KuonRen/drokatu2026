import time
from codrone_edu.drone import Drone
from codrone_edu.system import ModeMovement


# ホバリング状態になるまで待機
def wait_until_hovering(drone, timeout=3):
    start = time.monotonic()

    while time.monotonic() - start < timeout:
        if drone.get_movement_state() == ModeMovement.Hovering:
            return True

        time.sleep(0.1)

    return False


# 機体の状態を確認してから移動
def move_checked(drone, x, y, z, speed, hover_time=1):

    if not wait_until_hovering(drone):
        raise RuntimeError("ホバリング状態を確認できませんでした")

    print(f"[MOVE] X={x}, Y={y}, Z={z}, Speed={speed}", flush=True)

    drone.move_distance(x, y, z, speed)

    print("[MOVE] 完了", flush=True)

    drone.hover(hover_time)


def move_test():
    drone = Drone()
    connected = False
    takeoff_started = False

    try:
        # 接続
        drone.pair()
        connected = True

        # バッテリー確認
        print("バッテリー:", drone.get_battery(), "%", flush=True)

        # トリム値設定
        drone.set_trim(-38, 34)
        time.sleep(1)

        # 離陸
        takeoff_started = True
        drone.takeoff()

        print("スーパー宮本せいじ号発進！！！", flush=True)

        # LED：赤
        drone.set_controller_LED(255, 0, 0, 100)
        drone.set_drone_LED(255, 0, 0, 100)

        drone.hover(1)

        # ==========================
        # Ⅰ．ドリブルチャレンジ
        # ==========================

        print("[START] ドリブルチャレンジ", flush=True)

        # 前進
        move_checked(drone, 0.6, 0, 0, 0.5, 1)

        # 下降
        move_checked(drone, 0, 0, -0.5, 0.5, 1)

        # 2回目の前進
        move_checked(drone, 1.12, 0.1, 0, 0.5, 1)

        # 左移動
        move_checked(drone, 0, 0.2, 0, 0.5, 1)

        # 前進
        move_checked(drone, 1.5, 0, 0, 0.3, 1)

        print("[SUCCESS] ドリブルチャレンジ処理完了", flush=True)

        # ==========================
        # Ⅱ．タワー＆ブラインド
        # ==========================

        print("[START] タワー＆ブラインド", flush=True)

        # 上昇
        move_checked(drone, 0, 0, 0.5, 0.5, 1)

        # 右移動
        move_checked(drone, 0, -0.8, 0, 0.5, 1)

        # 前進
        move_checked(drone, 1.3, 0, 0, 0.5, 1)

        # 左移動
        move_checked(drone, 0, 0.55, 0, 0.5, 1)

        print("[SUCCESS] 全飛行処理完了", flush=True)

    except Exception as e:
        print(f"[ERROR] {e}", flush=True)
        raise

    finally:
        try:
            if takeoff_started:
                print("[LAND] 着陸開始", flush=True)
                drone.land()
        finally:
            if connected:
                drone.close()

            print("[END] プログラム終了", flush=True)


if __name__ == "__main__":
    move_test()