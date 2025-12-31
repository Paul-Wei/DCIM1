import argparse
import random
import time
from fastapi import FastAPI
import uvicorn

app = FastAPI()

# 全局变量，用来保存当前设备的“状态”
state = {
    "device_id": "dev-1",
    "temperature": 60.0,
    "cpu_usage": 0.3,
    "power_kw": 1.0,
    "status": "ok"
}

@app.get("/metrics")
def get_metrics():
    # 在这里对状态做一点“随机扰动”
    # 轻微波动
    delta_temp = random.uniform(-0.5, 0.5)
    delta_cpu = random.uniform(-0.05, 0.05)
    delta_power = random.uniform(-0.05, 0.05)

    state["temperature"] += delta_temp
    state["cpu_usage"] = min(max(state["cpu_usage"] + delta_cpu, 0.0), 1.0)
    state["power_kw"] = max(state["power_kw"] + delta_power, 0.1)

    # 偶尔故意抬高温度，模拟“告警场景”
    if random.random() < 0.05:  # 5% 概率
        state["temperature"] += random.uniform(5, 15)

    # 根据温度决定状态
    if state["temperature"] > 80:
        state["status"] = "overheat"
    elif state["temperature"] < 10:
        state["status"] = "sensor_error"
    else:
        state["status"] = "ok"

    # 加一个时间戳也可以，后期好调试
    return {
        "device_id": state["device_id"],
        "temperature": round(state["temperature"], 2),
        "cpu_usage": round(state["cpu_usage"], 2),
        "power_kw": round(state["power_kw"], 2),
        "status": state["status"],
        "timestamp": int(time.time())
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--device-id", type=str, required=True)
    parser.add_argument("--port", type=int, required=True)
    args = parser.parse_args()

    # 用传进来的 device-id 初始化状态
    state["device_id"] = args.device_id

    uvicorn.run(app, host="0.0.0.0", port=args.port)

if __name__ == "__main__":
    main()

