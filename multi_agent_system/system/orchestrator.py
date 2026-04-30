class Orchestrator:
    def __init__(self, agents):
        self.agents = agents

    def execute(self, task):
        context = {}
        for agent in self.agents:
            result = agent.run(task)
            context[agent.name] = result
        return context
