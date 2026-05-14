class VoiceAgent:

    def __init__(self):
        pass

    def broadcast(self, nav_result):

        action = nav_result['action']

        if action == 'move_to_target':
            print('[Voice Agent] Moving to garbage target')

        else:
            print('[Voice Agent] Robot patrolling')
