def mock_data_analysis(data):
    return {"insight": f"数据分析结果: {data} -> 增长趋势明显"}

def mock_publish(content):
    return f"已发布内容: {content}"

TOOLS = {
    "analyze": mock_data_analysis,
    "publish": mock_publish,
}
