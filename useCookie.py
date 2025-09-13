#deepseek给的用cookie登录网站
import requests

url = "https://bbs.yamibo.com/forum.php?mod=viewthread&tid=521519&page=1&authorid=406769"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Cookie": "EeqY_2132_saltkey=FAnneaNb; EeqY_2132_lastvisit=1744455239; EeqY_2132_sid=UBcPdH; EeqY_2132_lastact=1744460861%09forum.php%09viewthread; EeqY_2132_ulastactivity=31aaJMwKbARX9cCglLvzzMD8tfGzmTlqdAqWS7ahAohJUlhf5FhE; EeqY_2132_auth=1039hydb%2BHNIuledjoPobKt4AGvXXvUW%2FsqrwiC1rWpIzfEYzvduTUXeGJkaypaAlQGDReK0mk%2BZYo2pqstLoxW7rpk; EeqY_2132_nofavfid=1; EeqY_2132_visitedfid=55D30; EeqY_2132_lip=117.181.51.200%2C1744459365; EeqY_2132_member_login_status=1; EeqY_2132_st_p=683409%7C1744460861%7Cdf8eb74b07782e3259392f4c0661ec1a; EeqY_2132_viewid=tid_521519"  # 替换为你的 Cookie
}

response = requests.get(url, headers=headers)
print(response.text)