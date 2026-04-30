from system.memory import SharedMemory
from system.agents import AnalystAgent, OperatorAgent
from system.orchestrator import Orchestrator
from system.workflow import Workflow

if __name__ == "__main__":
    memory = SharedMemory()

    analyst = AnalystAgent("分析Agent", memory)
    operator = OperatorAgent("运营Agent", memory)

    orchestrator = Orchestrator([analyst, operator])
    workflow = Workflow(orchestrator)

    result = workflow.run(
        "分析用户增长并发布运营内容",
        data="用户增长数据2026Q1"
    )

    print("\n最终结果:")
    print(result)
