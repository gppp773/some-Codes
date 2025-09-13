#因为是多页所以填url的网址的page的数字要用{}代替。例子：https://example.com/news?page={}

from bs4 import BeautifulSoup
import requests
import os
import time
import random

output_dir = str(input('文件名字: '))
print('如果只有一页接下来两项请输入“0”')
begin_page = int(input('起始页数:'))
total_pages = int(input('末尾页数: '))
base_url = input("url: ")
cookie = str(input("cookie: "))

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Cookie": cookie
}

os.makedirs(output_dir, exist_ok=True)
seen_content = set()

start_time = time.time()

if total_pages > 0:
    for page in range(begin_page, total_pages + 1):
        # 构造当前页URL
        url = base_url.format(page)
        print(f"正在爬取第 {page} 页: {url}")
        
        try:
            # 发送请求
            response = requests.get(url, headers=headers)
            response.raise_for_status()  # 检查HTTP错误
            response.encoding = 'utf-8'
            
            # 解析内容
            soup = BeautifulSoup(response.text, "lxml")
            posts = soup.find_all(class_="pcb")
            content = "\n".join([p.get_text(strip=True) for p in posts if p.get_text()])
            # 保存文件
            filename = os.path.join(output_dir, f"page_{page}.txt")
            with open(filename, "w", encoding="utf-8") as f:
                f.write(f"来源: {url}\n\n")
                f.write(content)
            
            print(f"第 {page} 页成功保存到 {filename}")
            
        except Exception as e:
            print(f"第 {page} 页爬取失败: {e}")
        # 添加延迟避免被封

        if total_pages > 1:
            # 添加延迟避免被封
            sleeptime = random.randint(5, 10)
            print('正在等待%f秒' % sleeptime)
            time.sleep(sleeptime)  # 根据网站要求调整

elif total_pages == 0:
    response = requests.get(base_url, headers=headers)
    response.raise_for_status()  # 检查HTTP错误
    response.encoding = 'utf-8'
    soup = BeautifulSoup(response.text, "lxml")
    posts = soup.find_all(class_="pcb")
    text_content = "\n".join([p.get_text(strip=True) for p in posts if p.get_text()])
    output_file = "website_text.txt"
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(f"来源网址: {base_url}\n\n")  # 添加来源信息
            f.write(text_content)
        print(f"文本已保存到 {os.path.abspath(output_file)}")
    except IOError as e:
        print(f"文件保存失败: {e}")

end_time = time.time()
run_time = end_time - start_time

print("全部任务完成!")
print("总共用时：%f秒" % run_time)