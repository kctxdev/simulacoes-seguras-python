from pathlib import Path
import sys

from cryptography.fernet import Fernet, InvalidToken

RAIZ = Path(__file__).resolve().parent.parent
AMOSTRAS = RAIZ / "amostras"
CIFRADOS = AMOSTRAS / "cifrados"
RECUPERADOS = RAIZ / "recuperados"
ARQUIVO_CHAVE = RAIZ / "chave_teste.key"


def obter_cifrador():
    if not ARQUIVO_CHAVE.exists():
        ARQUIVO_CHAVE.write_bytes(Fernet.generate_key())
        print(f"Chave de teste criada em: {ARQUIVO_CHAVE.name}")

    return Fernet(ARQUIVO_CHAVE.read_bytes())


def cifrar():
    cifrador = obter_cifrador()
    CIFRADOS.mkdir(exist_ok=True)

    arquivos = sorted(AMOSTRAS.glob("arquivo*.txt"))
    if not arquivos:
        print("Não encontrei os arquivos fictícios em amostras/.")
        return

    for arquivo in arquivos:
        destino = CIFRADOS / f"{arquivo.name}.fernet"
        destino.write_bytes(cifrador.encrypt(arquivo.read_bytes()))
        print(f"Cópia cifrada criada: {destino.relative_to(RAIZ)}")

    aviso = RAIZ / "AVISO_SIMULADO.txt"
    aviso.write_text(
        "SIMULAÇÃO EDUCACIONAL: arquivos fictícios cifrados.\n"
        "Nenhum arquivo original foi alterado ou apagado.\n"
        "Este aviso não solicita pagamento.\n",
        encoding="utf-8",
    )
    print("Aviso demonstrativo criado: AVISO_SIMULADO.txt")


def decifrar():
    if not ARQUIVO_CHAVE.exists():
        print("A chave de teste não foi encontrada.")
        return

    cifrador = obter_cifrador()
    RECUPERADOS.mkdir(exist_ok=True)
    arquivos = sorted(CIFRADOS.glob("arquivo*.txt.fernet"))

    if not arquivos:
        print("Não encontrei cópias cifradas para recuperar.")
        return

    for arquivo in arquivos:
        try:
            conteudo = cifrador.decrypt(arquivo.read_bytes())
            nome_original = arquivo.name.removesuffix(".fernet")
            destino = RECUPERADOS / f"restaurado_{nome_original}"
            destino.write_bytes(conteudo)
            print(f"Cópia recuperada: {destino.relative_to(RAIZ)}")
        except InvalidToken:
            print(f"Não foi possível recuperar: {arquivo.name} (chave inválida)")


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in {"cifrar", "decifrar"}:
        print("Uso: python3 scripts/simulador.py cifrar|decifrar")
        sys.exit(1)

    if sys.argv[1] == "cifrar":
        cifrar()
    else:
        decifrar()
