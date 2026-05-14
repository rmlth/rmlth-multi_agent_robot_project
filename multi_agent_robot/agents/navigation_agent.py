class NavigationAgent:

    def __init__(self):
        pass

    def plan(self, vision_data):

        objects = vision_data.get('objects', [])

        if len(objects) > 0:
            print('[Navigation Agent] Target Detected')

            return {
                'action': 'move_to_target',
                'speed': 0.5
            }

        return {
            'action': 'patrol',
            'speed': 0.2
        }
