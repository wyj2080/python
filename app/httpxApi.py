import httpx

res = httpx.get("https://.com/")
import json
print("耗时:" + str(int(res.elapsed.total_seconds() * 1000)))
# 静态页面
print(res.text)
# 返回的json
# print(json.dumps(res.json(), indent=2, ensure_ascii=False))
