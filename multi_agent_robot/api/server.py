from fastapi import FastAPI

app = FastAPI()


@app.get('/')
def root():
    return {
        'message': 'Multi-Agent Robot AI System Running'
    }


@app.get('/status')
def status():
    return {
        'vision_agent': 'online',
        'navigation_agent': 'online',
        'voice_agent': 'online',
        'code_agent': 'online'
    }
