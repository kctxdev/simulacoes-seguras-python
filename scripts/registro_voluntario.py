from datetime import datetime
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
arquivo_log = raiz / "logs" / "registro_simulado.txt"

texto = input("Digite um texto fictício para a demonstração: ")

with arquivo_log.open("a", encoding="utf-8") as arquivo:
    horario = datetime.now().isoformat(timespec="seconds")
    arquivo.write(f"{horario} | entrada voluntária: {texto}\n")

print(f"Texto de demonstração salvo em: {arquivo_log.relative_to(raiz)}")
