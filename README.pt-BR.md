<div align="center">

![BobZ MegaPack CONMEBOL](bobz-conmebol.png)

# BobZ Expansion

**PES 2021 · Football Life · Powered by FL ModStudio**

![Native C](https://img.shields.io/badge/Native-C-166534) ![Football Life](https://img.shields.io/badge/Football_Life-2027-164e63) [![Discord](https://img.shields.io/badge/Discord-FL_Mod_Studio-5865F2)](https://discord.gg/StQqtk3G3M)

[English](README.md) · [Português do Brasil](README.pt-BR.md) · [Español](README.es.md)

**[▶ Jogar o MegaPack](https://discord.gg/StQqtk3G3M)　·　[⌘ Criar suas próprias ligas](WORLD.md)　·　[Primeira liga · tutorial sem o jogo](LAB.pt-BR.md)**

[Compilar sete DLLs com arquivos locais](host/NATIVE.md) · [Calendário](calendar/README.md) · [Persistência da copa](persistence/README.md)

[Estaduais e Copa Verde](native/BRAZIL.md) · [Integração do motor](native/HOST.md) · [Compilar o motor de competições sem abrir o jogo](host/README.md) · [Virada de temporada](calendar/SEASON.md)

</div>

[Matriz de componentes e validação](COMPONENTS.md) · [Adaptação para o Studio 0.5.0](studio050/README.md) · [Compatibilidade com o Studio 0.5.0](runtime/COMPATIBILITY.md) · [Revisão da temporada](calendar/REPLAY.md)

## Das ligas estaduais às copas continentais

Como um campeão estadual pode conquistar uma vaga nacional se já disputará uma divisão superior na próxima temporada? Questões assim orientaram o desenvolvimento do MegaPack CONMEBOL. O BobZ Expansion compartilha as regras e o código dessas decisões para que outros criadores possam construir suas próprias pirâmides.

| Competições no mundo | Clubes do BobZ CONMEBOL | Países da expansão | Sistemas estaduais brasileiros |
|---:|---:|---:|---:|
| **478** | **2.593** | 10 | 27 |

O mundo completo reúne **7.494 clubes**. O BobZ MegaPack CONMEBOL inclui **2.593** em dez países. Os outros **4.901** vêm do **GigaPack do [Matozanato](https://github.com/Matozanato)**.

**Argentina · Bolívia · Brasil · Chile · Colômbia · Equador · Paraguai · Peru · Uruguai · Venezuela**

## Por onde começar

| Quero | Guia | Primeira tarefa |
|---|---|---|
| Criar um país jogável | [Mundo](WORLD.md) | Vincule clubes a uma liga e introduza uma divisão inferior. |
| Executar as regras em C | [Motor](native/README.md) | Compile season.c e acompanhe como 27 listas estaduais alimentam a Série D de 96 clubes. |
| Comparar formatos nacionais | [CONMEBOL](countries/README.md) | Acompanhe a classificação e a renovação de participantes nos dez países. |
| Ampliar a capacidade | [IDs](capacity/README.md) · [Motor](ENGINE.md) | Confira limites de identificadores, perfis de crescimento, registros e carreiras. |
| Comparar bases e examinar arquivos de placar | [Ferramentas locais](utilities/README.md) | Revisar identificações ambíguas e testar a conversão de texturas com dados fictícios. |
| Desempenho e consulta de elencos | [FL26Perf](performance/README.md) · [LoadingFix](loading/README.md) · [PK32Fix](pk32/README.md) | [Áudio do menu](utilities/audio/README.md) |
| Carreira | [Acesso](chain/README.md) · [Menus](career/README.md) | [Ano exibido](year/README.md) · [Partes do corpo](body/README.md) |
| Explorar transferências | [Realistic Master League Market](https://github.com/BobZ96/Realistic-Master-League-Market) | Estude os modelos experimentais de orçamento, avaliação e contratações. |

## Do FL Mod Studio ao BobZ Expansion

[Matozanato e a equipe do FL Mod Studio](https://github.com/Matozanato/FootballLife-new-leagues) desenvolveram o editor, o gerador de mundos e a base de execução para adicionar ligas ao Football Life. [BobZ96](https://github.com/BobZ96) começou pela pirâmide brasileira e expandiu o trabalho pela América do Sul. Compartilhamos os mecanismos para que cada comunidade possa escolher seus regulamentos e dados.

### O que ampliamos

| Sistema | Base do FL Mod Studio | Contribuição BobZ |
|---|---|---|
| Pirâmide | Editor, receita do mundo e vínculos entre divisões | Sistemas estaduais paralelos com classificação para uma Série D de 96 clubes |
| Copas | Modelos de regulamento e execução das fases | Copa do Brasil com 128 clubes, filtros regionais e reposição de vagas |
| Classificação | Listas de acesso das ligas e copas | Participantes iniciais, controle de duplicidade e caminhos alternativos às continentais |
| Capacidade | A revisão usada aceita 1.024 chaves de competição no modo ampliado | Estrutura para 4.096 chaves, ordenação ampliada e 262.144 perfis de crescimento por ID |

**[Regulamentos](native/README.md#reproduce-the-pyramid) · [Copa nacional](native/README.md#build-the-nine-round-cup) · [Acesso continental](countries/README.md#libertadores-and-sudamericana) · [Virada de temporada](countries/README.md#installation-and-season-acceptance)**

[Validar a base de dados](capacity/AUDIT.md) · [Mundial e Intercontinental](countries/WORLD_CUPS.md) · [Mandos da Conference League](runtime/SWISS.md)

~~~mermaid
flowchart TD
 A["Classificação estadual"] --> B["Clubes elegíveis"]
 B --> C["Série D"]
 B --> D["Copas regionais"]
 B --> E["Copa do Brasil"]
 F["Classificação nacional"] --> G["Vagas continentais"]
 G --> H["Libertadores"]
 G --> I["Sudamericana"]
~~~

O exemplo brasileiro combina seletivas estaduais, Copa do Brasil com 128 clubes e exclusões nas copas regionais. As vagas continentais dependem do país e da temporada. Os módulos C rodam separadamente. Não substitua as DLLs completas do jogo por esses módulos. Consulte cada guia para identificar as integrações pendentes.

## Realistic Master League Market

Quando um clube sobe de divisão, quanto pode gastar? O [projeto de mercado](https://github.com/BobZ96/Realistic-Master-League-Market/blob/main/README.pt-BR.md) investiga como folha salarial, reputação e tempo de jogo afetam contratações e renovações. Seis módulos nativos estão disponíveis em código-fonte experimental. O equilíbrio financeiro e os efeitos ao longo das temporadas ainda exigem testes.

## Downloads e suporte

Para baixar o **MegaPack CONMEBOL**, procure no [Discord](https://discord.gg/StQqtk3G3M) o anúncio mais recente para Football Life 2027. Confira a versão-base, as partes do pacote e a ordem das atualizações. A opção Download ZIP do GitHub contém apenas os fontes para desenvolvimento.

Escolha uma das três primeiras edições. O SAVE é opcional nas três. Confira a disponibilidade e as versões compatíveis no anúncio atual do Discord.

| Pacote | Quando escolher |
|---|---|
| **01 · All-in-One** | Instalação independente do Football Life 2027 com todos os mods incluídos, faces e estádios. |
| **02 · Essential Pack** | Para quem já tem uma instalação compatível do Football Life 2027. Inclui a base de dados, módulos essenciais, logos, escudos e uniformes. |
| **03 · All-in-One Lite** | Instalação independente sem as faces e os estádios adicionais. |
| **04 · Face Pack** | Faces opcionais para a edição 03. Instale a Lite primeiro. |
| **05 · Stadium Pack** | Estádios opcionais para a edição 03. Instale a Lite primeiro. |
| **06 · SAVE EDIT** | Apenas o EDIT e o arquivo .fl26x correspondente. Exige a base compatível do MegaPack. Faça uma cópia das suas edições antes de instalar. |

Para suporte ao jogador, use o Discord. Para comunicar um problema no código, inclua um exemplo fictício conforme o [guia de contribuição](CONTRIBUTING.md).

## Créditos e condições

| Colaborador | Contribuição e influência |
| --- | --- |
| [BobZ96](https://github.com/BobZ96) | Arquitetura e integração |
| [Matozanato](https://github.com/Matozanato) · FL Mod Studio | Editor, construção de mundos e execução no jogo |
| [Nissin / nissindiaz](https://github.com/nissindiaz) | Copas de regulamento único, Séries C/D, chaveamento e painéis de fases |
| [Pedro Mendes](https://github.com/Pmendes38) | Contribuições e apoio ao projeto · [FL26PK32Fix](pk32/README.md) |
| juce · nesa24 | Sider 7 |
| Crow / KonEllin | Pesquisa sobre avanço rápido |
| SmokePatch | Football Life |
| GigaPack | FL Mod Studio · GigaPack 1.0 |

Preserve os créditos e a marca. O FL Mod Studio e suas versões modificadas devem permanecer gratuitos. Projeto independente sem vínculo oficial com a KONAMI ou a CONMEBOL.

[FL Mod Studio License](LICENSE) · [MIT](LICENSE-MIT) · [NOTICE](NOTICE.md)
