# SmartSandbox
Guia do usuário do SmartSandbox · O conteúdo muda automaticamente de acordo com o idioma da interface

*[English](help-en-US.md) · [Čeština](help-cs.md) · [Deutsch](help-de.md) · [Español](help-es.md) · [Français](help-fr.md) · [Italiano](help-it.md) · [日本語](help-ja.md) · [한국어](help-ko.md) · [Polski](help-pl.md) · [Português (Brasil)](help-pt-BR.md) · [Русский](help-ru.md) · [Türkçe](help-tr.md) · [简体中文](help-zh-Hans.md) · [繁體中文](help-zh-Hant.md)*


## início rápido
- Objeto de plotagem
  - Selecione a seta, rota, área, texto ou marca na barra de ferramentas e clique no mapa conforme solicitado para concluir o desenho.
- Alternar visualização
  - Use “Visualizar” para alternar entre 2D/3D/tela dividida; em 3D, você pode ajustar o terreno, a iluminação e o clima.
- Mesa de corte de areia
  - Abra a "Sandbox Física", corte o intervalo atual do mapa em uma cena 3D parcial e ajuste o fator de exagero e o estilo base.
- Dedução de jogo
  - Defina o período do objeto e os quadros-chave da lente na linha do tempo, clique no botão play ou pressione espaço para iniciar a dedução.

![Visão geral da interface](media/overview.png)


## Visão geral da interface
A janela está dividida em cinco partes de cima para baixo. A familiaridade com eles pode ajudá-lo a concluir a plotagem e a dedução mais rapidamente.
- Barra de título: ícone do aplicativo, página anterior/inicial/próxima, configurações, ajuda e botão de atualização que só aparece quando uma nova versão está disponível.
- Barra de ferramentas: Arquivo, Desfazer e Refazer, Ferramentas de Desenho, Linha do Tempo, Apresentação, Posicionamento, Sandbox e Ambiente.
- Espaço de trabalho do mapa: mapa 2D na parte superior e cena 3D na parte inferior. Você pode usar "Visualizar" para alternar para tela única ou tela dividida.
- Painel de propriedades e linha do tempo à direita: edite as propriedades após selecionar um objeto; a linha do tempo controla o período de aparência do objeto e os quadros-chave da lente.

## Revisão rápida da barra de ferramentas
A imagem abaixo mostra a barra de ferramentas na parte superior do aplicativo. A tabela apresenta cada ícone em ordem, da esquerda para a direita; para ferramentas de desenho, clique no mapa conforme solicitado para escolher um ponto, pressione Esc para cancelar e pressione Enter para finalizar.

![Revisão rápida da barra de ferramentas](media/toolbar.png)

### Arquivos e dados
- Arquivo
  - Novo, abrir, salvar, importar e exportar
- Salvar/Desfazer/Refazer
  - Salve a sandbox atual; desfaça ou restaure a operação anterior (Ctrl+S / Ctrl+Z / Ctrl+Y).

### ferramentas de desenho
- Selecione
  - Selecione e mova o objeto; pressione Excluir para excluir o objeto selecionado.
- flecha
  - Clique primeiro na cauda da seta e depois na ponta da seta, que é adequada para indicar a direção da ação unidirecional.
  - Clique em mais de 3 pontos de controle em sequência para desenhar um caminho curvo.
- cauda de andorinha / pinça
  - Use vários pontos de controle para desenhar setas especiais para expressar significados táticos, como cerco e flanqueamento.
- rota
  - Clique em vários pontos em sequência para formar uma polilinha, adequada para representar caminhos de viagem e linhas de abastecimento.
- área
  - Clique em mais de 3 vértices para formar uma face, que serve para marcar a área de responsabilidade, escopo ou área de situação.
- texto
  - Clique para colocar o rótulo no mapa e o conteúdo e o estilo do texto podem ser modificados no painel direito.
- marcar
  - Clique para colocar uma marca de ponto e alterar o estilo do ícone da biblioteca de símbolos.
- Trilha GPX
  - Importe arquivos GPX e sobreponha trajetórias coletadas externamente no mapa.

### Cronograma e Dedução
- linha do tempo
  - Mostre ou oculte a linha do tempo de dedução e defina períodos de objetos e quadros-chave de captura.
- Apresentação
  - Reproduza a dedução em tela cheia, adequada para relatórios e apresentações.

### Vistas e cenas
- Posicionamento
  - O menu de posicionamento oferece três métodos: obter a localização do dispositivo, inserir coordenadas de latitude e longitude e pesquisar por nome do local (serviço gratuito, sem necessidade de chave API).
- mesa de areia
  - Abra a "Sandbox Física", corte o intervalo atual do mapa em uma cena 3D parcial e ajuste o fator de exagero e o estilo base.
- Ambiente
  - Ajuste a iluminação, as sombras e o clima em cenas 3D.
- mapa básico
  - Alterne entre terreno, imagens, ruas, mapas base escuros ou personalizados.
- modo de visualização
  - Use “Visualizar” para alternar entre 2D/3D/tela dividida; em 3D, você pode ajustar o terreno, a iluminação e o clima.

![ferramentas de desenho](media/draw.png)


## Três métodos de posicionamento
- Localização do dispositivo
  - Obtenha a localização atual e passe pelo serviço de posicionamento do sistema. Na primeira vez que você usá-lo, você precisa autorizar a permissão de localização.
- Posicionamento de coordenadas
  - Insira a latitude e a longitude para saltar para o alvo ou alterne para o modo de marcador de posicionamento para criar um marcador nas coordenadas especificadas.
- Posicionamento do nome do local
  - Digite o nome de um local para pesquisar e pular; a pesquisa de nome de local depende dos serviços ArcGIS e requer uma conexão de rede disponível.

![Três métodos de posicionamento](media/locate.png)


## Vistas e cenas
Pressione a tecla V para percorrer mapas 2D, cenas 3D e visualizações em tela dividida; os alcances da câmera em ambos os lados permanecem sincronizados quando a tela é dividida.
- Mapa 2D
- Cena 3D
- Visualização de tela dividida
A cena 3D suporta relevo de terreno, imagens e mapas básicos de ruas; a inclinação e a orientação da câmera podem ser ajustadas na área de exibição de posição da barra de ferramentas.

## Mesa de areia física
A mesa de areia corta o intervalo atual do mapa 2D em uma cena 3D parcial, facilitando a observação da relação espacial entre o terreno e a plotagem.
- Switch: Após ligá-lo, o sandbox é gerado de acordo com a faixa atual do mapa; alterar o intervalo pode recortá-lo. Exagero do terreno: Amplifica as diferenças de elevação de 1 a 5 vezes.
- Base: As paredes laterais podem ser exibidas e selecionadas por cores; a cor de fundo é usada para realçar o enredo. Após o ajuste, a barra de status exibirá a elevação central da mesa de areia para fácil verificação.
- Nota: A troca da sandbox reconstruirá a cena 3D e a câmera poderá precisar ser realinhada.

![Mesa de areia física](media/table.png)


## meio ambiente e clima
- Iluminação: Acerte a data e hora, e a posição do sol muda com a data e hora; você pode ativar sombras e ajustar a intensidade e definir animações de período de tempo.
- Clima: cinco efeitos: ensolarado, nublado, chuva, neve, neblina, intensidade ajustável. A cena 3D global usa clima nativo; a sandbox física é simulada por sobreposição de tela.
- O clima e a iluminação afetam apenas a paisagem da cena e não alteram os dados de plotagem e a localização geográfica.

## Cronograma e Dedução
- Período do objeto: Após selecionar o objeto, defina o horário de início e término. Durante a reprodução, o objeto aparecerá ou ocultará de acordo com o período definido.
- Quadros-chave da lente: registre a posição, a inclinação e a orientação da lente em um momento específico e faça uma transição automática e suave entre os quadros-chave durante a reprodução.
- Para reproduzir/pausar, pressione a barra de espaço; o botão parar retorna ao ponto inicial; "Demonstração" é reproduzida em modo de tela inteira, adequado para apresentações.

![Cronograma e Dedução](media/timeline.png)


## Arquivos e dados
- Crie um novo para limpar o sandbox atual; abra e carregue um projeto salvo; salve (Ctrl+S) para gravar os objetos de plotagem, sandbox e configurações de ambiente em um arquivo local.
- Suporta importação de arquivos de trajetória GPX; os dados são salvos localmente e não serão carregados automaticamente no servidor.

## Assinatura necessária
A assinatura mensal do SmartSandbox inclui salvar e abrir sandboxes, layouts de impressão e gravação de vídeo. Assine para continuar usando este recurso.
- Sem assinatura, a marca d'água não pode ser desativada e permanece na intensidade máxima. Assine para desativá-la ou deixá-la mais fraca.
- A Microsoft Store está indisponível agora (versão de desenvolvimento ou ainda não publicada). Instale a versão da loja e tente novamente.
- Assinatura ativada
- A assinatura não foi concluída. Tente novamente mais tarde.

## Configuração e personalização
Clique na engrenagem na barra de título para inserir as configurações: você pode alterar o idioma e o tema da interface, configurar marcas d'água, definir ícones de inicialização e bandeja e visualizar informações de diagnóstico.
A mudança de idioma e tema entra em vigor imediatamente; o texto da interface (incluindo esta página) mudará de acordo com o idioma selecionado.

![Configuração e personalização](media/settings.png)


## Teclas de atalho
- Ctrl + Z
  - Desfazer a ação anterior
- Ctrl + Y
  - Refazer uma ação desfeita
- Ctrl + S
  - Salvar projeto atual
- Delete
  - Excluir objetos selecionados
- R
  - Inverter direção da seta
- Enter
  - Finalizar desenho atual
- Esc
  - Cancelar desenho ou seleção
- Space
  - Reproduzir/pausar dedução
- V
  - Percorrer as visualizações

## Perguntas frequentes

### Mapas carregando lentamente pela primeira vez?
É normal baixar dados do mapa base e do terreno ao iniciar pela primeira vez; ele irá acelerar significativamente depois disso.

### A pesquisa de nome de local ou o mapa base não podem ser exibidos?
Verifique a conexão de rede; tanto as pesquisas de mapa base quanto de nomes de locais usam serviços gratuitos na rede pública e não exigem a configuração de uma chave de API.

### Não consegue ver a mudança após o ajuste do exagero do terreno?
Confirme se a mesa de areia está ligada; o exagero atua nos ladrilhos de elevação e a mudança nas áreas planas não é óbvia. O valor de elevação na barra de status pode ser usado para verificação.

### O efeito do clima na caixa de areia não é óbvio?
A mesa de areia é uma cena local, o clima nativo não está disponível e as imagens meteorológicas são simuladas de forma sobreposta; você pode tentar aumentar a intensidade.

### Por que não há botão de atualização na barra de título?
Ele só aparecerá se a app store detectar uma nova versão; o botão ficará oculto se a versão mais recente já estiver disponível.

![ajuda](media/help.png)


---
[Support home](../index.md) · [隐私政策](../privacy.md)
