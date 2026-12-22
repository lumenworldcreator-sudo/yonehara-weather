# 石垣島・米原の今の天気を Open-Meteo から取り、ワールドが読む1行にして保存する
import json, time, urllib.request
URL = ("https://api.open-meteo.com/v1/forecast?latitude=24.45&longitude=124.18"
       "&current=temperature_2m,precipitation,weather_code,cloud_cover,wind_speed_10m,wind_gusts_10m"
       "&wind_speed_unit=ms&timezone=GMT")

def kind(c):
    code, rain = int(c["weather_code"]), float(c["precipitation"])
    wind, gust = float(c["wind_speed_10m"]), float(c["wind_gusts_10m"])
    if code in (71, 73, 75, 77, 85, 86): return 5                      # 雪
    wet = rain >= 0.1 or 51 <= code <= 67 or 80 <= code <= 82
    if code >= 95 or (wet and (gust >= 17 or rain >= 15)): return 4     # 嵐
    if wet: return 2                                                    # 雨
    if wind >= 9 or gust >= 15: return 3                                # 風
    if c["cloud_cover"] >= 60 or code in (3, 45, 48): return 1          # 曇り
    return 0                                                            # 晴れ

if __name__ == "__main__":
    for i in range(4):
        try:
            with urllib.request.urlopen(URL, timeout=20) as r:
                c = json.load(r)["current"]
            break
        except Exception as e:
            if i == 3: raise
            print("再試行", e); time.sleep(10 * (i + 1))
    line = "yonehara1,%d,%d,%.1f,%.1f,%.1f" % (kind(c), time.time(), c["temperature_2m"], c["wind_speed_10m"], c["precipitation"])
    open("now.txt", "w").write(line + "\n")
    print(line)
