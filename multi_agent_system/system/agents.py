from system.tools import TOOLS

class Agent:
    def __init__(self, name, memory):
        self.name = name
        self.memory = memory

    def run(self, task):
        print(f"\n[{self.name}] 接收到任务: {task['description']}")
        plan = self.think(task)
        return self.act(plan)

class AnalystAgent(Agent):
    def think(self, task):
        return {
            "tool": "analyze",
            "input": {"data": task.get("data", "")}
        }

    def act(self, plan):
        result = TOOLS[plan["tool"]](**plan["input"])
        self.memory.set("analysis", result)
        print(f"[{self.name}] 分析完成: {result}")
        return result

class OperatorAgent(Agent):
    def think(self, task):
        analysis = self.memory.get("analysis")
        content = f"基于分析生成内容: {analysis}"
        return {
            "tool": "publish",
            "input": {"content": content}
        }

    def act(self, plan):
        result = TOOLS[plan["tool"]](**plan["input"])
        print(f"[{self.name}] 执行完成: {result}")
        return result
