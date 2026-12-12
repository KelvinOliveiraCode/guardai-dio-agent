# Evidencias do laboratorio

Esta pasta reune os arquivos usados para testar a especializacao do agente. Tudo roda em memoria ou em arquivos locais, sem servidor externo e sem dados reais.

## Arquivos de codigo

- `app.py` login que monta a consulta SQL por concatenacao
- `app_corrigido.py` mesma consulta com parametros
- `teste_sql.py` comparacao das duas formas com SQLite em memoria
- `validacao_sql.txt` saida real do teste

## Respostas de agentes

As respostas abaixo foram produzidas por subagentes do OpenCode rodando neste mesmo projeto. Cada arquivo registra o modelo usado e o prompt enviado.

- `skill-app.md` DIO Agent com a skill, diante do codigo vulneravel
- `generic-app.md` chat generico, sem skill, diante do mesmo codigo
- `skill-context.md` DIO Agent com a skill, diante do servidor Ubuntu

## Como reproduzir

No terminal aberto na pasta do projeto:

```sh
python evidencia/teste_sql.py
```

O resultado mostra que a concatenacao autentica com uma senha invalida e que a consulta parametrizada nao autentica. Nenhum ataque e executado contra sistema de terceiros.
