"""Ponto de entrada da aplicacao web.

Executar com:  python run.py
"""
from app.main import create_app

app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
