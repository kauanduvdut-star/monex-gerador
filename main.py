from flask import Flask
import random
import string
import os

app = Flask(__name__)

@app.route('/gerar')
def gerar():
    # Gera o nome do arquivo .dat
    arquivo = f"guest{random.randint(100000, 999999)}.dat"
    # Gera a senha Hex de 64 caracteres
    senha_hex = ''.join(random.choices("0123456789ABCDEF", k=64))
    # Gera o UID de 10 números
    uid = ''.join(random.choices(string.digits, k=10))
    
    # Texto que vai aparecer no seu Discord
    return (f"📂 **Arquivo:** {arquivo}\n\n"
            f"🔑 **Conteúdo:**\n"
            f"`" + '{"guest_account_info":"com.garena.msdk.guest_password":"' + senha_hex + '","com.garena.msdk.guest_uid":"' + uid + '"}' + "`")

if __name__ == '__main__':
    # O Render usa a porta que o sistema mandar
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
  
