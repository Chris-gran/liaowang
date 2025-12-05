import requests
import json
import sys

# 测试登录和API调用
def test_api_with_login():
    # 创建一个会话
    session = requests.Session()
    
    # 登录
    login_url = 'http://127.0.0.1:5000/login'
    login_data = {'username': 'admin', 'password': 'admin888'}
    
    print("正在登录...")
    login_response = session.post(login_url, data=login_data)
    print(f"登录响应状态码: {login_response.status_code}")
    print(f"登录后会话: {session.cookies.get_dict()}")
    
    # 调用API
    api_url = 'http://127.0.0.1:5000/api/crawl'
    api_data = {'keywords': '人工智能'}
    headers = {'Content-Type': 'application/json'}
    
    print("\n正在调用API...")
    api_response = session.post(api_url, json=api_data, headers=headers)
    print(f"API响应状态码: {api_response.status_code}")
    print(f"API响应头: {dict(api_response.headers)}")
    
    # 尝试解析响应内容
    try:
        response_json = api_response.json()
        print(f"\nAPI响应内容:")
        print(json.dumps(response_json, ensure_ascii=False, indent=2))
        
        # 检查结果数量
        if 'results' in response_json:
            print(f"\n结果数量: {len(response_json['results'])}")
            if response_json['results']:
                print("第一个结果标题:", response_json['results'][0]['title'])
                print("第一个结果内容:", response_json['results'][0]['content'])
    except json.JSONDecodeError:
        print(f"\n无法解析JSON响应: {api_response.text}")

if __name__ == '__main__':
    test_api_with_login()