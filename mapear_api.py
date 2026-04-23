import json
import re
import os

NOME_FICHEIRO = "vucafood-web-env-staging-vucasolution.vercel.app.har"
NOME_FICHEIRO_SAIDA = "payloads.json"

def extrair_do_har():
    print(f"Ler o ficheiro {NOME_FICHEIRO} . . .")
    
    if not os.path.exists(NOME_FICHEIRO):
        print(f"ERRO: {NOME_FICHEIRO} nao encontrado!")
        return

    try:
        with open (NOME_FICHEIRO, 'r', encoding='utf-8') as f:
            dados = json.load(f)
        
        endpoints_payloads = {}

        entradas = dados.get('log', {}).get('entries', [])

        for entry in entradas:
            request = entry.get('request', {})
            url = request.get('url', '')

            if 'vfapi.php' in url:
                method = request.get('method', 'POST')
                post_data = request.get('postData', {}).get('text', '')
                if post_data:
                    try:
                        payload = json.loads(post_data)
                        act = payload.get('act', 'acao_desconhecida')

                        endpoints_payloads[act] = {
                            "url": url,
                            "method": method,
                            "body_json": payload
                        }

                    except json.JSONDecodeError:
                        pass
        
        with open(NOME_FICHEIRO_SAIDA, 'w', encoding='utf-8') as f:
            json.dump(endpoints_payloads, f, indent=4, ensure_ascii=False)
        
        print("="*50)
        print(f"SUCESSO! {len(endpoints_payloads)} endpoints encontrados:")
        print("="*50)
        for act in endpoints_payloads:
            print(f"{act}")

        print(f"\n Lista guardada com sucesso no ficheiro: {os.path.abspath(NOME_FICHEIRO_SAIDA)}")
    
    except Exception as e:
        print(f"ERRO ao processar o ficheiro HAR: {e}")

if __name__ == "__main__":
    extrair_do_har()