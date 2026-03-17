import requests

OLLAMA_URL = 'http://ollama:11434'

# Fallback extraction using LLM

def extract_with_llm(html_content, prompt):
    response = requests.post(f'{OLLAMA_URL}/api/generate', json={
        'model': 'llama2',
        'prompt': prompt + '\n' + html_content
    })
    if response.status_code == 200:
        return response.json().get('response', '')
    return ''
