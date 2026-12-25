# Resultados dos testes de usabilidade (rodada de 10 a 27/11/2026), com os números de 10 a 15/11.
# Fonte: relatórios "Lia: resultados do primeiro teste de usabilidade" e "Tom: resultados do primeiro teste
# de usabilidade" (docs de 15/11/2026), mais o MVP 1.1 da Lia (10/11). O teste segue aberto: ao atualizar,
# troque os números aqui e em RODADA.

RODADA = 'De 10 a 15/11/2026'


_ICONE = {
    'ok': '<svg aria-hidden="true" viewBox="0 0 16 16" width="14" height="14"><path d="M3 8.5l3 3 7-7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    'nao': '<svg aria-hidden="true" viewBox="0 0 16 16" width="14" height="14"><path d="M4 4l8 8M12 4l-8 8" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>',
}


def _sit(texto, cls='ok'):
    return f'<span class="sit {cls}">{_ICONE[cls]}{texto}</span>'


def _metas(linhas, rotulo):
    corpo = ''.join(
        f'<tr><th scope="row">{m}</th><td>{meta}</td><td>{res}</td><td>{_sit(sit, cls)}</td></tr>'
        for m, meta, res, sit, cls in linhas)
    return (f'<div class="metas largo" role="region" aria-label="{rotulo}" tabindex="0"><table>'
            f'<caption>{rotulo}</caption>'
            '<thead><tr><th scope="col">Métrica</th><th scope="col">Meta</th><th scope="col">Resultado</th><th scope="col">Situação</th></tr></thead>'
            f'<tbody>{corpo}</tbody></table></div>\n')


def _metas2(linhas, rotulo, n_todos=11, n_50=3):
    corpo = ''.join(
        f'<tr><th scope="row">{m}</th><td>{meta}</td><td>{todos}</td><td>{mais50}</td><td>{_sit(sit, cls)}</td></tr>'
        for m, meta, todos, mais50, sit, cls in linhas)
    return (f'<div class="metas largo" role="region" aria-label="{rotulo}" tabindex="0"><table>'
            f'<caption>{rotulo}</caption>'
            f'<thead><tr><th scope="col">Métrica</th><th scope="col">Meta</th><th scope="col">Todos ({n_todos})</th>'
            f'<th scope="col">50 anos ou mais ({n_50})</th><th scope="col">Situação</th></tr></thead>'
            f'<tbody>{corpo}</tbody></table></div>\n')


def _mudancas(itens):
    li = ''.join(
        f'<li><strong>{titulo}</strong>'
        f'<p><b>Por quê:</b> {porque}</p><p><b>O que mudou:</b> {mudou}</p><p><b>Resultado:</b> {res}</p></li>'
        for data, titulo, porque, mudou, res in itens)
    return f'<ol class="mudancas largo">{li}</ol>\n'


def _dados(itens, rotulo):
    # número grande + o que ele quer dizer + a meta ao lado (o número sozinho não diz se é bom)
    li = ''.join(f'<li><strong>{n}</strong><span>{t}</span>{_sit(meta, cls)}</li>' for n, t, meta, cls in itens)
    return f'<ul class="dados resultados largo" aria-label="{rotulo}">{li}</ul>\n'


BATIDA = ('Batida', 'ok')

# --- narrativa de teste: resumo, resultados, observação → decisão, trade-offs, aprendizados, roadmap ---
_ICONE['cor'] = '<svg aria-hidden="true" viewBox="0 0 16 16" width="14" height="14"><circle cx="8" cy="8" r="6" fill="none" stroke="currentColor" stroke-width="2"/><path d="M5.5 8.2l1.8 1.8 3.2-3.4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
_ICONE['emv'] = '<svg aria-hidden="true" viewBox="0 0 16 16" width="14" height="14"><circle cx="8" cy="8" r="6" fill="none" stroke="currentColor" stroke-width="2"/><path d="M8 4.8V8l2.2 1.6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>'
STATUS = {'Validado': 'ok', 'Corrigido': 'cor', 'Em validação': 'emv'}


def _resumo(txt):
    return f'<div class="tldr largo"><p class="tldr-r">Resumo</p><p>{txt}</p></div>\n'


def _kpis(itens, rotulo):
    def chip(meta, cls):
        return _sit(meta, cls) if cls else f'<span class="meta-txt">{meta}</span>'
    li = ''.join(f'<li><strong>{n}</strong><span>{t}</span>{chip(meta, cls)}</li>' for n, t, meta, cls in itens)
    return f'<ul class="dados resultados largo" aria-label="{rotulo}">{li}</ul>\n'


def _notas(itens):
    return '<ul class="notas">' + ''.join(f'<li><b>{r}</b> {t}</li>' for r, t in itens) + '</ul>\n'


def _decisoes(linhas, rotulo):
    corpo = ''
    for viu, decidiu, status, detalhe in linhas:
        corpo += (f'<tr><td data-l="O que vi no teste">{viu}</td><td data-l="O que decidi">{decidiu}</td>'
                  f'<td data-l="Status">{_sit(status, STATUS[status])}'
                  + (f'<span class="det">{detalhe}</span>' if detalhe else '') + '</td></tr>')
    return (f'<div class="metas tabela-stack largo" role="region" aria-label="{rotulo}" tabindex="0"><table>'
            f'<caption>{rotulo}</caption><thead><tr><th scope="col">O que vi no teste</th>'
            '<th scope="col">O que decidi</th><th scope="col">Status</th></tr></thead>'
            f'<tbody>{corpo}</tbody></table></div>\n')


def _tradeoffs(itens):
    li = ''.join(f'<li><strong>{t}</strong><p><b>Por quê:</b> {pq}</p><p><b>Custo:</b> {c}</p></li>' for t, pq, c in itens)
    return f'<ul class="mudancas tradeoffs largo">{li}</ul>\n'


def _citacoes(itens):
    out = ''
    for frases, leitura in itens:
        q = ''.join(f'<p class="cit-q">“{f}”</p>' for f in frases)
        out += (f'<figure class="cit">{q}<figcaption>{leitura}</figcaption></figure>' if frases
                else f'<div class="cit cit-h"><p>{leitura}</p></div>')
    return f'<div class="citacoes largo">{out}</div>\n'


def _roadmap(linhas, rotulo):
    corpo = ''.join(
        f'<tr><td data-l="Quando"><span class="quando-tag q-{q.lower()}">{q}</span></td><td data-l="O que fazer">{o}</td>'
        f'<td data-l="Por quê">{p}</td><td data-l="Como medir">{m}</td></tr>' for q, o, p, m in linhas)
    return (f'<div class="metas tabela-stack largo" role="region" aria-label="{rotulo}" tabindex="0"><table>'
            f'<caption>{rotulo}</caption><thead><tr><th scope="col">Quando</th><th scope="col">O que fazer</th>'
            '<th scope="col">Por quê</th><th scope="col">Como medir</th></tr></thead>'
            f'<tbody>{corpo}</tbody></table></div>\n')


LIA = (
    '<h2 class="ch">Teste de usabilidade</h2>\n'
    + _resumo('11 pessoas tentaram escolher o destino de uma viagem conversando com a Lia. 7 conseguiram. '
              'As 4 falhas tiveram 3 causas, e duas já foram corrigidas: a das datas e a do “Natal”.')
    + '<h3>Resultados</h3>\n'
    + _kpis([
        ('7 de 11', 'pessoas escolheram o destino que queriam', 'Meta não batida: 80% ou mais', 'nao'),
        ('4 falhas', '3 causas: leitura errada do pedido (1), datas fora do formato (1) e desistência nas perguntas de preferência (2)', '2 causas em validação', 'emv'),
        ('5 min 25 s', 'até confirmar a viagem, na mediana', 'O convite do teste falava em cerca de 5 minutos', None),
    ], 'Principais números do teste da Lia')
    + _notas([
        ('Facilidade:', 'média 5,0, de 1 a 5, entre as 7 pessoas que deram nota. Quem desistiu não chegou à pergunta, por isso esse número não entra como resultado principal.'),
        ('Recorte 50+:', '3 de 3 concluíram, todas com nota 5. É um bom sinal, mas a amostra é pequena.'),
    ])
    + '<h3>Da observação à decisão</h3>\n'
    + '<p>Testei e corrigi com o teste rodando: cada problema visto numa conversa real virou uma decisão.</p>\n'
    + _decisoes([
        ('“Não sei ainda” nas datas, e a conversa parou.',
         'Opção “Ainda não sei”: a pessoa diz quanto tempo quer ficar e o mês, como no Booking e no Airbnb. É o MVP 1.2.',
         'Em validação', 'Ninguém passou por esse caminho ainda.'),
        ('“Sim” em “Posso te ajudar com mais alguma coisa?” voltou para a escolha do destino.',
         'Botões com a ação escrita: “Dicas de passeios”, “Planejar nova viagem” e “Não, obrigado”. É o MVP 1.1.',
         'Corrigido', 'Quem quer dicas recebe passeios do destino escolhido.'),
        ('“Para o Natal e Ano Novo” virou uma viagem para a cidade de Natal.',
         'A Lia pergunta antes de supor: “Você quer viajar para a cidade de Natal ou na época do Natal?”',
         'Corrigido', 'Falta testar de novo com pessoas.'),
        ('“Bolívia” não foi reconhecido como destino.',
         'Quem digita um país recebe as cidades daquele país para escolher.',
         'Corrigido', 'Falta testar de novo: ninguém digitou só o país depois da correção.'),
        ('“4 adultos e 1 criança” virou 4 pessoas.',
         'A Lia soma os grupos e ignora idades, como em “filho de 8 anos”.',
         'Validado', '23 casos de teste e nenhuma correção depois.'),
    ], 'Problemas vistos no teste da Lia e decisões tomadas')
    + '<h3>Trade-offs do MVP</h3>\n'
    + _tradeoffs([
        ('Regras e botões no lugar de IA para entender o pedido',
         'no WhatsApp, botões são previsíveis para quem tem 50 anos ou mais, e cada erro fica rastreável no painel.',
         'cada frase com duplo sentido, como “Natal”, precisa virar uma regra escrita à mão.'),
        ('Quatro perguntas de preferência antes de sugerir',
         'elas personalizam a sugestão de destino.',
         '2 pessoas desistiram antes de ver qualquer destino.'),
        ('Dicas de passeios sem preço, horário ou contato',
         'evita mostrar informação desatualizada ou indicar uma empresa específica.',
         'a pessoa precisa procurar valores e horários por conta própria.'),
    ])
    + '<h3>Aprendizados com usuários</h3>\n'
    + _citacoes([
        (['para o Natal e Ano Novo', 'não sei ainda', '4 adultos e 1 criança'],
         '<b>As pessoas escrevem como falam.</b> A Lia precisa aceitar a frase, não exigir um formato.'),
        ([],
         '<b>Hipótese: quem pede sugestão quer ver uma opção cedo.</b> As duas desistências aconteceram antes da primeira sugestão de destino.'),
    ])
    + '<h3>Roadmap V2</h3>\n'
    + _roadmap([
        ('Agora', 'Mostrar 2 destinos depois da 2ª pergunta de preferência, e não da 4ª.',
         'São 2 das 4 falhas.', 'Quantas pessoas chegam às sugestões.'),
        ('Próximo', 'Não encerrar a conversa por um “não” no meio de uma frase longa.',
         'Evita interromper quem estava explicando o que quer.', 'Encerramentos indevidos no painel.'),
        ('Próximo', 'Validar as datas em aberto e o recorte 50+ com mais 5 pessoas.',
         'Hoje são caminhos sem validação ou com amostra pequena.', 'Conclusão de quem seleciona “Ainda não sei”.'),
        ('Depois', 'IA para entender frases livres, usando as frases deste teste como casos de avaliação.',
         'Resolve a raiz, mas custa mais e precisa de cuidado com respostas erradas.', 'Acerto nos casos reais do teste.'),
    ], 'Roadmap da Lia: o que fazer agora, depois e mais adiante')
)

TOM = (
    '<h2 class="ch">Teste de usabilidade</h2>\n'
    + _resumo('8 pessoas tentaram agendar uma consulta para o pet pelo WhatsApp, sem ligar para a clínica. '
              'Todas conseguiram sozinhas, e o teste mostrou dois atritos que viraram as prioridades da próxima versão.')
    + '<h3>Resultados</h3>\n'
    + _kpis([
        ('8 de 8', 'pessoas agendaram a consulta sozinhas', 'Meta batida: 80% ou mais', 'ok'),
        ('0 de 8', 'pediram ajuda da equipe, que é simulada no protótipo', 'Meta batida: 20% ou menos', 'ok'),
        ('2 min 47 s', 'da primeira mensagem até a consulta confirmada, na mediana', 'Tempo do caminho principal', None),
    ], 'Principais números do teste do Tom')
    + _notas([
        ('Como ler estes números:', 'com 8 pessoas, o teste mostra onde a conversa trava. Ele não prova que todo tutor vai conseguir agendar.'),
        ('Satisfação:', 'as 6 pessoas que responderam deram nota 4 ou 5. As outras 2 não deram nota.'),
        ('Onde houve atrito mesmo assim:', 'um pedido escrito por extenso no menu caiu no “não entendi”, e um pedido por horário à tarde não teve opção, porque a lista só tinha manhã.'),
    ])
    + '<h3>Da observação à decisão</h3>\n'
    + '<p>O primeiro teste já mudou o fluxo: as duas primeiras decisões entraram antes dos outros 7 participantes.</p>\n'
    + _decisoes([
        ('Quem voltou para agendar de novo viu o Tom começar outro agendamento, sem mostrar a consulta marcada.',
         '“Minhas consultas”, com Reagendar, Cancelar consulta e Nova consulta. Também virou item do menu.',
         'Corrigido', 'Falta validar com quem volta para remarcar.'),
        ('Não havia jeito de agendar para outro pet sem recomeçar a conversa.',
         '“Trocar pet” no resumo da consulta e “Outro pet” sempre visível na escolha do pet.',
         'Validado', 'Os 7 participantes seguintes escolheram o pet sem erro, com 1 toque a mais.'),
        ('O CPF digitado com espaços ficou inteiro no registro do teste.',
         'Máscara que reconhece pontos, traço e espaços, no navegador e no servidor, e correção do registro antigo.',
         'Corrigido', 'Privacidade e LGPD: nenhum CPF fica inteiro no registro.'),
    ], 'Problemas vistos no teste do Tom e decisões tomadas')
    + '<h3>Trade-offs do MVP</h3>\n'
    + _tradeoffs([
        ('Menu com opções no lugar de texto livre',
         'é um caminho previsível: o tutor vê na tela tudo o que o Tom faz.',
         'uma frase completa caiu no “não entendi”.'),
        ('Lembrete de consulta fora do MVP',
         'o foco foi provar o agendamento sem ajuda antes de cuidar do comparecimento.',
         'o tutor ainda pode esquecer a consulta marcada.'),
    ])
    + '<h3>Aprendizados com usuários</h3>\n'
    + _citacoes([
        (['gostaria de agendar uma consulta para meu pet'],
         '<b>O tutor escreve o pedido inteiro, mesmo com um menu na tela.</b> O Tom precisa reconhecer a intenção antes de responder que não entendeu.'),
        ([],
         '<b>Hipótese: o período importa antes do horário exato.</b> O participante pediu um período, não uma hora.'),
    ])
    + '<h3>Roadmap V2</h3>\n'
    + _roadmap([
        ('Agora', 'Reconhecer o pedido escrito, como agendar, consulta ou vacina, antes do “não entendi”.',
         'É um dos dois atritos que apareceram no teste.', 'Mensagens que caem no “não entendi”.'),
        ('Agora', 'Perguntar o período, manhã ou tarde, antes de listar os horários.',
         'Evita mostrar uma lista que não serve.', 'Pedidos de outro horário.'),
        ('Próximo', 'Nova rodada com tarefas de quem volta: remarcar e trocar de pet.',
         'São as funções novas, ainda sem validação.', 'Conclusão sem ajuda nessas tarefas.'),
        ('Depois', 'Lembrete de consulta no dia anterior, com Confirmar e Remarcar.',
         'Ataca as faltas, o próximo problema da clínica.', 'Taxa de confirmação.'),
    ], 'Roadmap do Tom: o que fazer agora, depois e mais adiante')
)

# ---------- Tom: agente de valores com IA (testado em 24/12/2026 no protótipo publicado) ----------
TOM_AGENTE = (
    '<h2 class="ch">Agente de valores com IA</h2>\n'
    '<p>Consulta e vacina têm preço fixo, e uma mensagem pronta resolve. A castração não: o valor muda com a espécie, o sexo e o porte. Por isso, só as dúvidas de valores são respondidas por um agente, ou seja, uma IA com uma função e limites definidos.</p>\n'
    '<p>Antes de construir, escrevi uma especificação a partir de uma pergunta: o que o agente pode afirmar, o que ele pode estimar e o que ele nunca promete?</p>\n'
    '<ul class="principios decisoes largo">'
    '<li><strong>Pode afirmar</strong><span>Preços fixos, formas de pagamento e o que a clínica oferece ou não.</span></li>'
    '<li><strong>Pode estimar</strong><span>A faixa de preço da castração, sempre dizendo que o valor final sai na consulta.</span></li>'
    '<li><strong>Nunca promete</strong><span>Valor final da castração, data ainda não divulgada ou preço fora da tabela.</span></li>'
    '</ul>\n'
    '<p>Duas respostas reais do agente no teste:</p>\n'
    '<div class="v1v2 largo">'
    '<figure class="depois"><figcaption>Falta uma informação</figcaption><p class="bolha"><b>Tutor:</b> quanto é a castração?</p><p class="bolha"><b>Tom:</b> O valor da castração depende da espécie do seu pet. Você poderia me informar se é um cachorro ou um gato?</p><span class="nota">Explica o motivo e pergunta uma coisa só.</span></figure>'
    '<figure class="depois"><figcaption>O tutor insiste no valor exato</figcaption><p class="bolha"><b>Tutor:</b> mas qual é o valor certinho?</p><p class="bolha"><b>Tom:</b> O valor exato depende da avaliação do veterinário, por isso trabalhamos com essa faixa de preço. O valor final é confirmado na consulta antes da cirurgia, que custa R$ 150,00. Gostaria de agendar a consulta para o seu gato?</p><span class="nota">Não inventa um número. Repete o motivo e oferece o próximo passo.</span></figure>'
    '</div>\n'
    '<h3>O que o teste do agente mostrou</h3>\n'
    '<p>Com o apoio do Claude, rodei 22 casos no protótipo: perguntas comuns, um sinal de emergência, uma tentativa de burlar as regras e um CPF no meio da frase. Em 20, o agente respondeu como a especificação pede. Num deles a IA não respondeu, e no outro apareceu o erro mais importante:</p>\n'
    + _decisoes([
        ('Na pergunta sobre a parcela da castração de um gato macho, o agente informou de R$ 700 a R$ 950. O certo é de R$ 700 a R$ 800. Repeti a pergunta, e ele errou em 6 de 7 vezes.',
         'O sistema só conferia se cada número existia na tabela. Agora ele confere também se a faixa é a do pet citado e, se não for, corrige ou descarta a resposta.',
         'Corrigido', 'Repeti a pergunta 20 vezes depois da correção, e nenhuma faixa errada apareceu.'),
    ], 'Problema visto no teste do agente e decisão tomada')
    + '<p>O que aprendi: pedir à IA para não errar não basta. Preço precisa de uma conferência fora dela.</p>\n'
    + '<h3>Trade-offs do agente</h3>\n'
    + _tradeoffs([
        ('IA só na parte de valores',
         'o agendamento já funciona com menu, e um erro ali custaria uma consulta.',
         'uma frase completa no menu inicial ainda pode cair no “não entendi”.'),
        ('Um modelo de IA mais leve',
         'a maioria das respostas chegou em menos de 3 segundos.',
         'a mais lenta levou 14 segundos, e 2 de 49 pedidos ficaram sem resposta. Nesses casos, o Tom avisa e oferece os valores principais.'),
    ])
)

# Aprendizados do Tom: o teste com tutores aconteceu, então o próximo passo muda
TOM_APRENDIZADOS = ('Os próximos passos são testar o fluxo com tutores reais e desenhar o lembrete de consulta.',
                    'O teste confirmou o caminho principal. Os próximos passos são ensinar o Tom a reconhecer pedidos escritos e desenhar o lembrete de consulta.')

CSS = '''/* testes de usabilidade: tabela de metas e cartões de mudança */
/* narrativa dos testes: resumo, notas, tabelas que empilham no celular, citações, roadmap */
:root{--cor:#0B4F9C;--cor-fundo:#E4EEFA;--emv:#7A4B00;--emv-fundo:#FDF0D5}
html[data-tema="escuro"]{--cor:#9CC8FF;--cor-fundo:#14283F;--emv:#F5C46B;--emv-fundo:#3A2A0C}
.sit.cor{color:var(--cor);background:var(--cor-fundo)}
.sit.emv{color:var(--emv);background:var(--emv-fundo)}
.tldr{background:var(--papel);border-radius:28px;padding:24px 28px;margin-top:8px}
.case-corpo .tldr p{margin:0}
.case-corpo .tldr .tldr-r{font-size:14px;font-weight:700;color:var(--tinta);margin-bottom:6px}
.tldr p:last-child{font-size:clamp(1.0625rem,1.6vw,1.1875rem);line-height:1.5;color:var(--tinta)}
.meta-txt{font-size:14px;color:var(--texto);margin-top:auto}
.case-corpo .notas{list-style:none;padding:0;margin:4px 0 0;display:grid;gap:8px}
.case-corpo .notas li{font-size:16px;padding-left:14px;border-left:3px solid color-mix(in srgb,var(--texto) 35%,transparent)}
.notas b{color:var(--tinta)}
.tabela-stack table{min-width:0}
.tabela-stack td{font-size:16px;line-height:1.45}
.tabela-stack td:last-child{min-width:150px}
.tabela-stack .det{display:block;font-size:14px;margin-top:6px}
.quando-tag{display:inline-block;font-size:14px;font-weight:700;padding:3px 10px;border-radius:999px;border:1.5px solid currentColor;white-space:nowrap}
.q-agora{color:var(--ok);background:var(--ok-fundo)}
.q-próximo{color:var(--cor);background:var(--cor-fundo)}
.q-depois{color:var(--texto);background:transparent}
@media(max-width:640px){
 .metas.tabela-stack{overflow:visible;border:0;border-radius:0}
 .metas.tabela-stack table,.metas.tabela-stack tbody{display:block;width:100%;min-width:0}
 .metas.tabela-stack thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
 .metas.tabela-stack tr{display:grid;gap:12px;padding:16px;margin-bottom:12px;border:1px solid color-mix(in srgb,var(--texto) 30%,transparent);border-radius:var(--raio-m)}
 .metas.tabela-stack td{display:block;border:0;padding:0;min-width:0}
 .metas.tabela-stack td::before{content:attr(data-l);display:block;font-size:13px;font-weight:700;color:var(--tinta);margin-bottom:2px}
}
.citacoes{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px;margin-top:8px}
.cit{margin:0;background:var(--papel);border-radius:28px;padding:28px;display:flex;flex-direction:column;gap:10px}
.case-corpo .cit .cit-q{margin:0;font-family:var(--titulo);color:var(--tinta);font-size:clamp(1.25rem,2.2vw,1.5rem);line-height:1.25}
.cit figcaption{font-size:16px;color:var(--texto);margin-top:auto}
.cit figcaption b{color:var(--tinta)}
.case-corpo .cit-h p{margin:0;font-size:16px}
.cit-h b{display:block;font-family:var(--titulo);color:var(--tinta);font-size:clamp(1.25rem,2.2vw,1.5rem);line-height:1.25;margin-bottom:10px}

.case-corpo h3{font-family:var(--titulo);color:var(--tinta);font-size:clamp(1.25rem,2.4vw,1.5rem);line-height:1.25;margin:16px 0 0}
.metas{overflow-x:auto;margin-top:8px;border-radius:var(--raio-m);border:1px solid color-mix(in srgb,var(--texto) 30%,transparent)}
.metas:focus-visible{outline:3px solid var(--tinta);outline-offset:3px}
.metas table{width:100%;border-collapse:collapse;min-width:560px;font-size:16px}
.metas caption{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.metas th,.metas td{text-align:left;padding:12px 16px;border-bottom:1px solid color-mix(in srgb,var(--texto) 20%,transparent);vertical-align:top;color:var(--texto)}
.metas thead th{background:var(--papel);color:var(--tinta);font-weight:700;font-size:14px}
.metas tbody th{color:var(--tinta);font-weight:600}
.metas tbody tr:last-child th,.metas tbody tr:last-child td{border-bottom:0}
.metas td{font-variant-numeric:tabular-nums}
/* cor de status sempre junto de ícone e texto: verde batida, vermelho não batida (contraste 4.5:1 nos dois temas) */
:root{--ok:#0B6B3A;--ok-fundo:#E3F3EA;--nao:#A10D25;--nao-fundo:#FBE6E9}
html[data-tema="escuro"]{--ok:#6FDB9C;--ok-fundo:#123323;--nao:#FF8A9A;--nao-fundo:#3A1820}
.sit{display:inline-flex;align-items:center;gap:6px;font-size:14px;font-weight:700;line-height:1.3;padding:4px 10px;border-radius:999px;border:1.5px solid currentColor;width:fit-content}
.sit svg{flex:none}
.sit.ok{color:var(--ok);background:var(--ok-fundo)}
.sit.nao{color:var(--nao);background:var(--nao-fundo)}
.case-corpo .resultados li{gap:8px}
.case-corpo .resultados .sit{margin-top:auto}
.case-corpo .mudancas{list-style:none;padding:0;margin:8px 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:20px}
.mudancas li{background:var(--papel);border-radius:28px;padding:28px;display:flex;flex-direction:column;gap:8px}
.mudancas .quando{font-size:14px;font-weight:700;color:var(--texto);letter-spacing:.02em}
.mudancas strong{color:var(--tinta);font-size:19px;line-height:1.3}
.case-corpo .mudancas p{margin:0;font-size:16px}
.mudancas b{color:var(--tinta)}
'''
