import uuid

class Workflow:
    def __init__(self, orchestrator):
        self.orchestrator = orchestrator

    def run(self, description, data=None):
        task = {
            "id": str(uuid.uuid4()),
            "description": description,
            "data": data
        }

        print("\n🚀 开始执行工作流")
        result = self.orchestrator.execute(task)
        print("\n✅ 工作流完成")
        return result
