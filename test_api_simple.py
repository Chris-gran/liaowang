import requests
import json

# 测试API
def test_api():
    url = 'http://127.0.0.1:5000/api/crawl'
    headers = {'Content-Type': 'application/json'}
    data = {'keywords': '人工智能'}
    
    response = requests.post(url, headers=headers, json=data)
    print(f'响应状态码: {response.status_code}')
    print(f'响应头: {dict(response.headers)}')
    print(f'响应内容: {json.dumps(response.json(), ensure_ascii=False, indent=2)}')

if __name__ == '__main__':
    test_api()