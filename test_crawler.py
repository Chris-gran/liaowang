import requests
from bs4 import BeautifulSoup

# 测试爬虫功能
def test_crawler(keywords='人工智能'):
    try:
        # 使用与app.py中相同的爬虫代码
        search_url = f"https://cn.bing.com/search?q={requests.utils.quote(keywords)}"
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        print(f"发送请求到: {search_url}")
        response = requests.get(search_url, headers=headers)
        response.raise_for_status()
        
        print(f"响应状态码: {response.status_code}")
        print(f"响应内容长度: {len(response.text)} 字符")
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 打印页面标题
        print(f"页面标题: {soup.title.string if soup.title else '无标题'}")
        
        # 尝试查找搜索结果
        results = soup.select('.b_algo')
        print(f"找到 {len(results)} 个搜索结果项")
        
        # 检查每个结果的结构
        for i, item in enumerate(results[:5], 1):  # 只检查前5个
            print(f"\n结果 #{i}:")
            
            # 检查标题（使用新的选择器）
            title_elem = item.select_one('h2 a')
            if title_elem:
                print(f"标题: {title_elem.get_text()}")
                print(f"链接: {title_elem.get('href')}")
            else:
                print("没有找到标题元素")
                # 打印item的HTML结构以便调试
                print(f"Item HTML: {item}")
                
            # 检查摘要（使用新的选择器）
            content_elem = item.select_one('.b_caption .b_lineclamp2')
            if content_elem:
                print(f"摘要: {content_elem.get_text()}")
            else:
                # 尝试其他可能的选择器
                content_elem = item.select_one('.b_snippet')
                if content_elem:
                    print(f"摘要: {content_elem.get_text()}")
                else:
                    print("没有找到摘要元素")
                    # 打印item的HTML结构以便调试
                    print(f"Item HTML: {item}")
                
    except Exception as e:
        print(f"错误: {str(e)}")

if __name__ == "__main__":
    test_crawler()