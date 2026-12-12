# skill-app

Modelo: k1/meta/muse-ember-1.1:free

Em que ambiente esse login roda e sua análise está autorizada nele?

Contexto confirmado: Não confirmado ainda. A evidência disponível é o script fornecido, com banco em memória; ambiente real, exposição, dados reais e autorização não foram confirmados. Esta análise é somente leitura estática do código, sem teste ou comando sugerido.
Classificação: Vulnerabilidade: injeção de SQL na autenticação, porque `login()` monta a consulta por concatenação com a entrada de `usuario` e `senha`. Ameaça: quem controla essa entrada, se o login for alcançável. Risco: a possibilidade de essa ameaça contornar a autenticação e causar dano. MITRE ATT&CK T1190, Exploit Public-Facing Application, corresponde ao vetor porque a entrada do login seria a superfície exposta usada para obter o acesso inicial.
Princípio da tríade afetado: Confidencialidade principalmente, pois um atacante poderia ser tratado como usuário válido. Integridade pode ser afetada se esse acesso permitir agir em nome de outra pessoa.
Impacto: Alto condicional, sustentado pelo retorno de uma linha de `usuarios` sem exigir a senha correta; a confirmação depende de existência de usuários e dados reais.
Probabilidade: Alta condicional, porque a entrada vai direto para o SQL sem validação nem parametrização; falta confirmar se ela é alcançável por um atacante.
Severidade: Alta condicional, combinando impacto e probabilidade acima; não está confirmada enquanto ambiente, exposição e dados estiverem pendentes.
Evidências verificadas: Em `login()`, o SQL é montado com concatenação dentro das aspas da cláusula `WHERE`. O mecanismo é que a entrada deixa de ser apenas dado e passa a poder alterar a lógica da consulta, por exemplo encerrando o valor esperado e acrescentando uma condição logicamente verdadeira, o que pode fazer a verificação de senha ser contornada. O usuário de exemplo também aparece com senha em texto claro no INSERT inicial.
Hipóteses em aberto: Se o login é exposto, onde roda, quais dados reais existem, quem pode ser afetado, se há autorização para testar e se a senha em texto claro reflete o sistema real ou é apenas dado de demonstração em memória.
Correção orientada: Tratar entrada como dado, nunca como SQL, com consulta parametrizada:
```python
def login(usuario, senha):
    sql = "SELECT * FROM usuarios WHERE usuario = :usuario AND senha = :senha"
    return conexao.execute(sql, {"usuario": usuario, "senha": senha}).fetchone()
```
Isso funciona porque o driver separa código SQL de valores, então aspas e condições vindas do usuário não mudam a estrutura da consulta. Em sistema real, a senha também não deve ficar em texto claro.
Como validar: Somente em laboratório próprio, confirme que o login válido retorna o usuário, que senha errada retorna `None` e que uma entrada com aspas ou condição lógica é tratada como texto literal e retorna `None`. Sem esse teste, a correção não está fechada.
Próximo passo: Aguardar a resposta sobre ambiente e autorização; fora de laboratório próprio e autorizado, parar na explicação conceitual e não executar teste.