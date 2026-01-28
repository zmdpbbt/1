import carla

def main():
    client = None
    try:
        # 1. 连接服务器。localhost 代表本机，2000 是默认端口
        client = carla.Client('127.0.0.1', 2000)
        client.set_timeout(10.0) # 设置超时时间为 10 秒

        # 2. 获取世界（这就是报错的地方，必须要先建立 client）
        world = client.get_world()
        print("成功连接到 CARLA 世界: ", world.get_map().name)

        # 3. 设置天气为雨天（验证是否生效）
        weather = carla.WeatherParameters(precipitation=80.0, sun_altitude_angle=-10.0)
        world.set_weather(weather)
        print("已切换至极端环境场景")

    except Exception as e:
        print(f"连接失败: {e}")

if __name__ == '__main__':
    main()