# Simulações seguras de malware com Python

## Objetivo

Projeto educacional para demonstrar conceitos associados a ransomware e keyloggers em um ambiente local controlado, com foco em compreensão e defesa.

As demonstrações são limitadas: o simulador de cifragem processa apenas os arquivos fictícios `amostras/arquivo*.txt`, cria cópias cifradas e preserva os originais. A demonstração de registro grava somente o texto que a pessoa digita voluntariamente no terminal. Não há captura global de teclado, execução escondida, persistência ou envio de dados pela rede.

## Ambiente utilizado

- Kali Linux
- Python 3.14.7
- Biblioteca Python `cryptography` disponível no ambiente

## Estrutura do projeto

- `scripts/simulador.py`: cria cópias cifradas e recupera essas cópias.
- `scripts/registro_voluntario.py`: registra uma entrada digitada voluntariamente no terminal.
- `amostras/`: contém três arquivos de teste fictícios.
- `.gitignore`: exclui chaves e resultados gerados durante a execução.
- `requirements.txt`: dependência do simulador de cifragem.

## Simulação de cifragem e recuperação

Na pasta do projeto, execute:

```bash
python3 -m pip install -r requirements.txt
python3 scripts/simulador.py cifrar
python3 scripts/simulador.py decifrar
```

O simulador cria a chave local `chave_teste.key`, cópias cifradas em `amostras/cifrados/`, recuperações em `recuperados/` e o aviso `AVISO_SIMULADO.txt`. Os arquivos originais em `amostras/` permanecem intactos. O aviso é demonstrativo e não solicita pagamento.

### Resultado observado nesta execução

Foram criadas três cópias cifradas e depois três cópias recuperadas. As comparações com `diff -s` confirmaram que cada arquivo recuperado era idêntico ao respectivo original.

## Demonstração de registro voluntário

Execute:

```bash
python3 scripts/registro_voluntario.py
```

Digite apenas uma frase fictícia no prompt do programa. A entrada é gravada com horário em `logs/registro_simulado.txt`. Ela não captura teclas em outros aplicativos e não é enviada por e-mail.

### Resultado observado nesta execução

O programa salvou a entrada voluntária em arquivo local, conforme indicado pela mensagem de conclusão.

## Recomendações de defesa

- Manter backups atualizados e testar a restauração periodicamente.
- Manter sistema e aplicativos atualizados e usar proteção antimalware.
- Limitar permissões de arquivos e restringir a execução de programas não confiáveis.
- Evitar anexos e links inesperados e usar autenticação multifator.
- Monitorar alterações incomuns em arquivos e atividades suspeitas.
- Usar ambientes isolados para estudar códigos potencialmente perigosos.

## Segurança ao compartilhar

Não publique `chave_teste.key`, logs, arquivos cifrados ou recuperados. O `.gitignore` contém exclusões para esses artefatos. Esta cópia de entrega inclui somente os scripts, a documentação e arquivos de teste fictícios.

## Conclusão

O exercício demonstrou cifragem e recuperação reversíveis de cópias fictícias sem alterar os originais, além de registro explícito de texto digitado no terminal. O projeto serve para discutir os conceitos e as defesas com comportamento visível e limitado.
