// 数据采集表单提交
document.getElementById('crawl-form')?.addEventListener('submit', function(e) {
    e.preventDefault();
    
    const keywords = document.getElementById('keywords').value;
    const resultsContainer = document.getElementById('results-container');
    const resultsList = document.getElementById('results-list');
    
    // 显示加载状态
    resultsList.innerHTML = '<div style="text-align: center; padding: 20px;">正在采集数据...</div>';
    resultsContainer.style.display = 'block';
    
    // 发送AJAX请求到后端爬虫接口
    fetch('/api/crawl', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ keywords: keywords })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            // 渲染结果列表
            resultsList.innerHTML = data.results.map(result => `
                <div class="result-item" data-id="${result.id}">
                    <div style="display: flex; justify-content: space-between; align-items: flex-start;">
                        <h3>${result.title}</h3>
                        <input type="checkbox" name="result-checkbox" value="${result.id}">
                    </div>
                    <p>${result.content}</p>
                    <div class="meta">
                        <span>来源: <a href="${result.url}" target="_blank">${result.url}</a></span> | 
                        <span>采集日期: ${result.crawl_date}</span>
                    </div>
                </div>
            `).join('');
        } else {
            resultsList.innerHTML = `<div style="text-align: center; padding: 20px; color: #e74c3c;">采集失败: ${data.error}</div>`;
        }
    })
    .catch(error => {
        resultsList.innerHTML = `<div style="text-align: center; padding: 20px; color: #e74c3c;">请求失败: ${error.message}</div>`;
    });
});

// 批量保存按钮点击事件
document.getElementById('save-all-btn')?.addEventListener('click', function() {
    const checkboxes = document.querySelectorAll('input[name="result-checkbox"]:checked');
    const resultItems = document.querySelectorAll('.result-item');
    
    if (checkboxes.length === 0) {
        alert('请至少选择一条数据');
        return;
    }
    
    // 获取选中的数据
    const selectedData = [];
    const keywords = document.getElementById('keywords')?.value || '';
    
    checkboxes.forEach(checkbox => {
        const resultItem = document.querySelector(`.result-item[data-id="${checkbox.value}"]`);
        if (resultItem) {
            const title = resultItem.querySelector('h3').textContent;
            const content = resultItem.querySelector('p').textContent;
            const url = resultItem.querySelector('.meta a').href;
            const crawlDate = resultItem.querySelector('.meta span:last-child').textContent.replace('采集日期: ', '');
            
            selectedData.push({
                id: parseInt(checkbox.value),
                title: title,
                content: content,
                url: url,
                crawl_date: crawlDate
            });
        }
    });
    
    // 显示保存状态
    this.innerHTML = '保存中...';
    this.disabled = true;
    
    // 发送AJAX请求保存到数据库
    fetch('/api/save_data', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ 
            data: selectedData,
            keywords: keywords 
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            alert(`已成功保存 ${data.saved_count} 条数据到数据库`);
        } else {
            alert(`保存失败: ${data.error}`);
        }
        
        this.innerHTML = '批量保存到数据库';
        this.disabled = false;
        
        // 清空选择
        checkboxes.forEach(cb => cb.checked = false);
    })
    .catch(error => {
        alert(`保存失败: ${error.message}`);
        this.innerHTML = '批量保存到数据库';
        this.disabled = false;
    });
});

// 数据仓库页面的JavaScript
if (document.getElementById('datasources-list')) {
    // 加载数据源列表
    function loadDatasources() {
        const dateFilter = document.getElementById('date-filter')?.value;
        const keywordFilter = document.getElementById('keyword-filter')?.value;
        const datasourcesList = document.getElementById('datasources-list');
        
        datasourcesList.innerHTML = '<div style="text-align: center; padding: 20px;">加载中...</div>';
        
        let url = '/api/get_datasources';
        const params = new URLSearchParams();
        if (dateFilter) params.append('date', dateFilter);
        if (keywordFilter) params.append('keyword', keywordFilter);
        
        if (params.toString()) {
            url += '?' + params.toString();
        }
        
        fetch(url)
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    if (data.datasources.length === 0) {
                        datasourcesList.innerHTML = '<div style="text-align: center; padding: 20px; color: #999;">暂无数据</div>';
                    } else {
                        datasourcesList.innerHTML = data.datasources.map(item => `
                            <div class="result-item">
                                <h3>${item.title}</h3>
                                <p>${item.content.substring(0, 200)}${item.content.length > 200 ? '...' : ''}</p>
                                <div class="meta">
                                    <span>来源: <a href="${item.url}" target="_blank">${item.url}</a></span> | 
                                    <span>采集日期: ${item.crawl_date}</span> | 
                                    <span>保存日期: ${item.save_date}</span>
                                </div>
                            </div>
                        `).join('');
                    }
                } else {
                    datasourcesList.innerHTML = `<div style="text-align: center; padding: 20px; color: #e74c3c;">加载失败: ${data.error}</div>`;
                }
            })
            .catch(error => {
                datasourcesList.innerHTML = `<div style="text-align: center; padding: 20px; color: #e74c3c;">请求失败: ${error.message}</div>`;
            });
    }
    
    // 绑定筛选按钮事件
    document.getElementById('filter-btn')?.addEventListener('click', loadDatasources);
    
    // 页面加载时初始化数据
    loadDatasources();
}