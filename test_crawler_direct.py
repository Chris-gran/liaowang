import requests
from bs4 import BeautifulSoup
import json

# 直接测试爬虫功能
def test_direct_crawl(keywords='人工智能'):
    try:
        print(f"开始直接测试爬虫，关键词: {keywords}")
        
        # 使用与app.py中相同的爬虫代码
        search_url = f"https://cn.bing.com/search?q={requests.utils.quote(keywords)}"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        print(f"请求URL: {search_url}")
        response = requests.get(search_url, headers=headers)
        response.raise_for_status()
        
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容长度: {len(response.text)} 字符")
        
        # 保存响应内容到文件以便分析
        with open('response.html', 'w', encoding='utf-8') as f:
            f.write(response.text)
        print("响应内容已保存到 response.html 文件")
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 打印页面标题
        print(f"页面标题: {soup.title.string if soup.title else '无标题'}")
        
        # 尝试查找搜索结果
        print("\n尝试使用不同的选择器查找结果:")
        
        # 1. 使用 .b_algo 选择器
        results = soup.select('.b_algo')
        print(f"1. 使用 .b_algo 选择器找到 {len(results)} 个结果")
        
        # 2. 使用其他可能的选择器
        other_results = soup.select('li[id^="b_results"] div')
        print(f"2. 使用 li[id^='b_results'] div 选择器找到 {len(other_results)} 个结果")
        
        # 3. 使用更广泛的选择器
        all_divs = soup.select('div')
        print(f"3. 页面中总共有 {len(all_divs)} 个 div 元素")
        
        # 检查页面中所有带有 class 的元素，找出可能的结果容器类名
        print("\n页面中常见的 class 名称:")
        class_counts = {}
        for tag in soup.find_all(class_=True):
            for cls in tag['class']:
                class_counts[cls] = class_counts.get(cls, 0) + 1
        
        # 打印出现次数最多的前20个 class 名称
        sorted_classes = sorted(class_counts.items(), key=lambda x: x[1], reverse=True)[:20]
        for cls, count in sorted_classes:
            print(f"  {cls}: {count} 次")
        
        return results
        
    except Exception as e:
        print(f"错误: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_direct_crawl()