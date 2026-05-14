from agents.vision_agent import VisionAgent
from agents.navigation_agent import NavigationAgent
from agents.voice_agent import VoiceAgent
from agents.code_agent import CodeAgent


class MultiAgentCoordinator:

    def __init__(self):
        self.vision_agent = VisionAgent()
        self.navigation_agent = NavigationAgent()
        self.voice_agent = VoiceAgent()
        self.code_agent = CodeAgent()

    def run(self):
        print('[SYSTEM] Multi-Agent Robot System Started')

        while True:
            frame_result = self.vision_agent.detect()
            navigation_result = self.navigation_agent.plan(frame_result)
            self.voice_agent.broadcast(navigation_result)
