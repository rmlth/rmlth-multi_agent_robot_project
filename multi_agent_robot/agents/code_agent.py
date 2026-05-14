from openai import OpenAI


class CodeAgent:

    def __init__(self):

        self.client = OpenAI(
            api_key='YOUR_API_KEY'
        )

    def generate_ros_node(self, requirement):

        prompt = f'''
        Generate a ROS2 Python node.
        Requirement:
        {requirement}
        '''

        response = self.client.chat.completions.create(
            model='gpt-4.1',
            messages=[
                {
                    'role': 'user',
                    'content': prompt
                }
            ]
        )

        return response.choices[0].message.content
