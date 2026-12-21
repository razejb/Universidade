# 1ª freq 👇

# 1. A Web e Introdução ao desenvolvimento Web

### **Arquitetura Web:**
   - O **cliente** (browser) solicita conteúdos ao **servidor Web**, que responde utilizando o protocolo HTTP.

### **Diferença entre Sites e Aplicações Web:**
   - Um **site** é uma coleção de páginas sobre um tema. Uma **aplicação Web** é mais complexa, permitindo funcionalidades como webmail e redes sociais.

### tag
   - Cada tag é representada entre < >
   - Cada abertura deve ter um fecho correspondente: `<p>This is a paragraph.</p>`

---

# 2. Conteúdos Web: apontadores e imagens

### **Apontadores ou Links:**
   - A tag <a> cria um link para um recurso através do atributo href.
   - O recurso pode ser uma página HTML, imagem, vídeo, CSS, ou JavaScript.

### **Endereços Absolutos e Relativos:**
   - **Absoluto**: Inicia com o protocolo (ex: http://).
   - **Relativo**: Refere-se a recursos no mesmo servidor, com caminho relativo (ex: ../folder/cat.jpg).

### **Links Externos:**
   - Usam URLs absolutos para apontar para recursos fora do servidor local.

### **Links Relativos:**
   - Se o arquivo está na mesma pasta, basta indicar o nome do ficheiro (ex: href="about.html").

### **Atributo src do elemento img:**
   - Define o caminho para uma imagem a ser exibida, usando formatos como PNG, JPEG, GIF, ou SVG.
   - O atributo alt oferece texto alternativo se a imagem não for carregada.

### **target**
   - O atributo target indica como é mostrado o conteúdo apontado
  **Ex:**
     - `target="_blank"`, abre uma nova janela.
     - `target="name"`, abre uma janela como aquele nome.

### **Imagens SVG (Scalable Vector Graphic):**
   - Um formato vetorial que permite redimensionamento sem perda de qualidade.
   - Elementos SVG podem ser manipulados com CSS e scripts para interatividade.

### **Links MailTo:**
   - Usa o protocolo mailto para abrir uma aplicação de email (ex: <a href="mailto:email@example.com">Enviar Email</a>).

---

# 3a. CSS: Propriedades Básicas

### **Benefícios de usar CSS:**
   - Precisão no controlo do layout e aparência dos elementos.
   - Menor esforço: Um ficheiro pode definir o aspeto de todo o site.
   - Acessibilidade: HTML focado em estrutura e conteúdo, facilitando leitores de ecrã.
   - Flexibilidade: O mesmo código HTML pode ser exibido de várias formas.

### **Formato das Regras CSS:**
   - As regras CSS têm a estrutura: `seletor { propriedade: valor; }`.
   - **Selectores:**
     - **Tipo de elemento**: Aplica-se a todos os elementos de um tipo. Exemplo: `p { color: blue; }`
     - **ID**: Seleciona um elemento com um determinado ID. Exemplo: `#intro { color: red; }`
     - **Class**: Seleciona elementos que pertencem a uma class. Exemplo: `.class { color: green; }`
Diferença entre **ID** e **Classe**:
   - Uma `class` pode ser usada por multiplos elementos HTML, enquanto um `id` pode ser usado apenas por um elemento HTML

### **Como Definir o Estilo de Apresentação:**
   - **Externo**: Referencia um ficheiro CSS separado com `<link>` ou a regra `@import`.
   - **Interno**: Regras CSS dentro de um bloco `<style>` no documento HTML.
   - **Inline**: Definido diretamente no atributo `style` de um elemento.

### **Herança e Cascata:**
   - **Herança**: Propriedades podem ser herdadas pelos elementos filhos, mas algumas não são herdadas.
   - **Cascata**: Quando várias regras CSS se aplicam ao mesmo elemento, a prioridade depende de:
     - **Especificidade**: Regras inline têm maior peso que regras internas ou externas.
     - **Ordem**: A última regra encontrada no código tem prioridade se os pesos forem iguais.
     - **Regra !important**: Sobrescreve todas as outras definições.


## CSS: Box Model e Unidades de Medida

### **Modelo de Caixa (Box Model):**
   - Os elementos são exibidos como caixas retangulares com as seguintes propriedades:
     - **Margem (margin)**: Espaço exterior ao contorno do elemento.
     - **Preenchimento (padding)**: Espaço entre o conteúdo e o contorno.
     - **Borda (border)**: O contorno visível em volta do elemento.
     - **Conteúdo**: O próprio conteúdo do elemento.

### **Unidades de Medida em CSS:**
   - **Absolutas**: Definem um valor fixo, como `px`, `cm`, `mm`, etc.
   - **Relativas**: Dependem de outro valor, como `em` (tamanho da fonte), `rem` (tamanho da fonte raiz), `vw` (1% da largura do viewport), e `vh` (1% da altura do viewport).



## CSS: Propriedades de Texto e Listas

### **Propriedades de Texto:**
   - **font-family**: Define a família de fontes a usar.
     - Exemplo: `body { font-family: Arial, sans-serif; }`
   - **font-size**: Define o tamanho da fonte, absoluto ou relativo.
     - Exemplo: `p { font-size: 16px; }` ou `h1 { font-size: 2em; }`
   - **font-weight**: Define o peso da fonte (ex: `bold`, `normal`, valores numéricos).
     - Exemplo: `p { font-weight: bold; }`
   - **font-style** (ex: `normal`, `italic`, `oblique`)
   - **font-variant** (ex: `normal`, `small-caps`)
   - **text-align**: Define o alinhamento horizontal do texto (ex: `left`, `center`, `justify`).
     - Exemplo: `p { text-align: justify; }`
   - **text-transform**: Controla a capitalização do texto (`uppercase`, `lowercase`, `capitalize`).
     - Exemplo: `p { text-transform: uppercase; }`
   - **text-indent**: Define a indentação da primeira linha do texto.
     - Exemplo: `p { text-indent: 2em; }`
   - **box-shadow**: Aplica sombras aos elementos.
     - Exemplo: `p { box-shadow: 5px 5px 10px grey; }`

### **Listas:**
   - **list-style-type**: Define o tipo de marcador para listas.
     - Exemplo: `ul { list-style-type: square; }`
   - **list-style-position**: Define a posição dos marcadores (dentro ou fora).
     - Exemplo: `ul { list-style-position: inside; }`



# CSS: Cores e Fundo

### **Definição de Cores:**
   - Cores podem ser definidas por nome (`red`), código hexadecimal (`#FF0000`), RGB (`rgb(255,0,0)`), ou HSL (`hsl(0, 100%, 50%)`).
     - Exemplo: `h1 { color: red; }`
   - **Opacidade**: Controla a transparência do elemento.
     - Exemplo: `h1 { opacity: 0.5; }`

### **Imagens de Fundo:**
   - **background-image**: Define uma imagem de fundo.
     - Exemplo: `body { background-image: url('image.png'); }`
   - **background-repeat**: Controla a repetição da imagem de fundo.
     - Exemplo: `background-repeat: no-repeat;`
   - **background-position**: Define a posição da imagem de fundo.
     - Exemplo: `background-position: center;`

### **Gradientes de Fundo:**
   - CSS suporta **gradientes lineares** e **radiais** como fundos.
     - Exemplo de gradiente linear: `background-image: linear-gradient(to right, red, yellow);`


## CSS: Pseudo-Classes e Selectores

### **Pseudo-Classes:**
   - **:hover**: Aplica estilo quando o ponteiro do rato está sobre o elemento.
     - Exemplo: `a:hover { color: blue; }`
   - **:focus**: Aplica estilo ao elemento com foco, como um campo de input.
     - Exemplo: `input:focus { border: 2px solid blue; }`
   - **:active**: Aplica estilo a um elemento quando é ativado (ex: clique).
     - Exemplo: `a:active { color: red; }`

### **Selectores Combinados:**
   - **descendente**: Seleciona elementos dentro de outro.
     - Exemplo: `div p { color: blue; }` (seleciona todos os `<p>` dentro de `<div>`).
   - **filho direto**: Seleciona apenas os filhos diretos.
     - Exemplo: `div > p { color: red; }`
   - **adjacente**: Seleciona o primeiro elemento que segue diretamente outro.
     - Exemplo: `h1 + p { color: green; }`

### **Agrupamento de Selectores:**
   - Vários selectores podem ser agrupados para aplicar o mesmo estilo.
     - Exemplo: `h1, h2, p { color: red; }`

## CSS: Contorno e Margens

### **Contornos (Borders):**
   - **border-style**: Define o estilo da borda (ex: `solid`, `dashed`, `dotted`).
     - Exemplo: `p { border-style: solid; }`
   - **border-width**: Define a largura da borda.
     - Exemplo: `p { border-width: 2px; }`
   - **border-color**: Define a cor da borda.
     - Exemplo: `p { border-color: blue; }`

### **Margens (Margins):**
   - Define o espaço exterior ao contorno do elemento.
     - Exemplo: `p { margin: 20px; }`
   - As margens podem ser definidas individualmente para cada lado.
     - Exemplo: `p { margin-top: 10px; margin-right: 20px; margin-bottom: 10px; margin-left: 20px; }`

---


# 3b. CSS: display, floating, positioning

## Propriedade `display`
A propriedade `display` define como os elementos HTML são exibidos no layout da página. Existem vários valores possíveis para `display`, cada um controla o comportamento do elemento de forma diferente:

- **inline**: O elemento é exibido na mesma linha que outros elementos ao seu redor. A largura e altura não podem ser ajustadas.
  - Exemplo: `span { display: inline; }`
- **block**: O elemento ocupa toda a largura disponível, começando em uma nova linha. Pode ter largura e altura definidas.
  - Exemplo: `div { display: block; }`
- **inline-block**: Combina as características de `inline` e `block`. O elemento é exibido na mesma linha que outros, mas permite definição de largura e altura.
  - Exemplo: `nav li { display: inline-block; }`
- **flex**: Cria um layout flexível, permitindo que os elementos filhos sejam dispostos de maneira responsiva.
  - Exemplo: `div { display: flex; }`
- **grid**: Cria uma grelha de colunas e linhas, facilitando layouts mais complexos.
  - Exemplo: `section { display: grid; }`

Todos os valores: ```inline | block | run-in | flex | grid | flow | flow-root | list-item |
table | table-row-group | table-header-group | table-footer-group | table-row |
table-cell | table-column-group | table-column | table-caption | ruby | ruby-base |
ruby-text | ruby-base-container | ruby-text-container | inline-block | inline-table |
inline-flex | inline-grid | contents | none```

## Fluxo Normal (`normal flow`)
No fluxo normal, os elementos são dispostos de acordo com a sua ordem no código, de cima para baixo (na vertical) e da esquerda para a direita (na horizontal). Este é o comportamento padrão quando nenhuma propriedade de posicionamento especial (como `float` ou `position`) é aplicada.

- Exemplo: Um conjunto de parágrafos num documento HTML será apresentado de cima para baixo, conforme são declarados no código.

## Floating (`float`)
A propriedade `float` remove um elemento do fluxo normal e o alinha à esquerda ou à direita, permitindo que outros conteúdos se ajustem ao redor. Este método é frequentemente usado para criar layouts com imagens ou colunas de texto:

- **Valores**:
  - `left`: Flutua o elemento para a esquerda, permitindo que o conteúdo o envolva à direita.
  - `right`: Flutua o elemento para a direita, permitindo que o conteúdo o envolva à esquerda.
  - `none`: O elemento não flutua, permanecendo no fluxo normal.

### Exemplo de Uso:
```css
img { float: right; }
```
Este exemplo faz com que uma imagem flutue à direita, com o texto ao redor dela.

### Comportamento de Elementos Flutuantes:
- Elementos flutuantes são removidos do fluxo normal do documento, mas ainda influenciam outros elementos dentro do mesmo contexto de layout.
- Margens, preenchimentos e outras propriedades ainda podem ser aplicadas a elementos flutuantes.
- **Largura definida**: É necessário definir a largura de um elemento flutuante para controlar adequadamente o seu comportamento no layout.
  - Exemplo: `div { float: left; width: 200px; }`

## Limpeza de Flutuação (`clear`)
A propriedade `clear` é usada para impedir que elementos subsequentes se alinhem ao lado de elementos flutuantes. Com `clear`, um elemento pode ser forçado a iniciar em uma nova linha, abaixo dos elementos flutuantes.

- **Valores**:
  - `left`: O elemento não será posicionado ao lado de elementos flutuantes à esquerda.
  - `right`: O elemento não será posicionado ao lado de elementos flutuantes à direita.
  - `both`: O elemento será forçado a iniciar uma nova linha, abaixo de todos os elementos flutuantes.

### Exemplo de Uso:
```css
h2 { clear: left; margin-top: 2em; }
```
Este exemplo faz com que o título (`h2`) comece abaixo de um elemento flutuante à esquerda.

## Layout com Múltiplos Blocos Flutuantes
Quando múltiplos elementos utilizam a propriedade `float`, o browser organiza esses elementos em linha enquanto houver espaço horizontal disponível. Quando não houver mais espaço, os elementos são empurrados para baixo, quebrando a linha.

- Exemplo: Para criar uma galeria de imagens ou colunas de texto, `float` pode ser usado para alinhar os elementos em blocos ao longo da página.

## CSS Shapes (Molduras)
A propriedade `shape-outside` permite definir uma forma diferente para o envolvimento de conteúdo ao redor de elementos. Normalmente, os conteúdos envolvem os elementos em formato retangular, mas com `shape-outside`, podem ser criadas formas como círculos, elipses, ou polígonos.

- **Valores**:
  - `circle()`: Define um círculo ao redor do elemento.
  - `ellipse()`: Define uma elipse ao redor do elemento.
  - `polygon()`: Cria um contorno personalizado com base em pontos definidos.
  - `none`: Comportamento padrão (contorno retangular).

### Exemplo de Uso:
```css
img { float: left; shape-outside: circle(50%); }
```
Neste exemplo, uma imagem flutuante à esquerda será envolvida por texto em forma de círculo.

## Posicionamento (`position`)
A propriedade `position` é usada para controlar onde os elementos são posicionados na página. Existem cinco valores principais:

- **static**: Padrão. O elemento é posicionado de acordo com o fluxo normal do documento.
- **relative**: O elemento é posicionado relativamente à sua posição original no fluxo. O espaço original é preservado.
  - Exemplo: `div { position: relative; top: 10px; left: 20px; }`
- **absolute**: O elemento é posicionado em relação ao primeiro antecessor posicionado (com `position` definida), ou em relação ao `viewport` se não houver um antecessor posicionado.
  - Exemplo: `div { position: absolute; top: 0; right: 0; }`
- **fixed**: O elemento é posicionado em relação ao `viewport` e permanece fixo durante o scrolling.
  - Exemplo: `div { position: fixed; bottom: 0; right: 0; }`
- **sticky**: Combinação de `relative` e `fixed`. O elemento é posicionado relativamente até que o scrolling o atinja, tornando-se então fixo.
  - Exemplo: `header { position: sticky; top: 0; }`

### Exemplo de Uso do Posicionamento Relativo:
```css
em { position: relative; top: 2em; left: 3em; background-color: fuchsia; }
```
Aqui, o elemento `em` será deslocado 2em para baixo e 3em para a direita, mantendo seu espaço original no layout.

### Exemplo de Posicionamento Absoluto:
```css
em { position: absolute; top: 2em; left: 3em; background-color: fuchsia; }
```
Este exemplo remove o elemento `em` do fluxo do documento, posicionando-o em relação ao seu elemento pai ou ao viewport, sem preservar seu espaço original.

## Containing Blocks
Quando um elemento é posicionado com `position: relative`, `absolute`, ou `fixed`, ele define um bloco de contenção (containing block) para os seus elementos filhos. Esses filhos são posicionados relativamente ao containing block mais próximo.

- Exemplo:
```css
p { position: relative; }
em { position: absolute; top: 1em; left: 1em; }
```
Neste exemplo, o `p` é o bloco de contenção para o `em`.

## Ordenação de Camadas (Stacking Order) e `z-index`
A propriedade `z-index` controla a ordem de sobreposição dos elementos. Um elemento com um valor maior de `z-index` será exibido acima dos elementos com valores menores.

- **Valores**:
  - `auto`: O browser define automaticamente a ordem de empilhamento.
  - Número: Um valor inteiro que define a prioridade na ordem de empilhamento. Elementos com valores maiores ficam acima.

### Exemplo de Uso:
```css
div { position: absolute; z-index: 10; }
```
Aqui, o `div` será posicionado acima de outros elementos com valores de `z-index` menores.




---


# 4. Web Design Responsivo

### **Responsividade**
- A capacidade de um site adaptar-se a diferentes tamanhos de ecrã e dispositivos, otimizando a usabilidade em dispositivos móveis e outros formatos.
- O mesmo HTML é ajustado consoante a largura do ecrã, assegurando uma experiência de navegação consistente.

### **Componentes de Web Design Responsivo**
1. **Grelha Flexível**: Os elementos redimensionam-se e movem-se de acordo com o espaço disponível.
2. **Imagens Flexíveis**: Ajustam o tamanho consoante o elemento que as contém, mantendo a proporção e evitando que sejam cortadas.
3. **CSS Media Queries**: Verificações condicionais que permitem aplicar diferentes estilos dependendo das características do dispositivo (largura do ecrã, orientação, etc.).

## Viewport
- O **viewport** é a área visível da página num dispositivo.
- Em dispositivos móveis, o conteúdo é ajustado com a tag `<meta name="viewport" content="width=device-width, initial-scale=1">`, evitando que o utilizador tenha de fazer zoom.

## Layouts e Grelhas
- **Layout Fixo**: Usa uma estrutura rígida que não se adapta a diferentes ecrãs.
- **Layout Adaptativo**: Usa vários layouts fixos para diferentes larguras de ecrã (com breakpoints).
- **Layout Fluido**: Verdadeiramente responsivo, com tamanhos proporcionais ao espaço disponível, evitando grandes espaços vazios.

## Flexbox e Medidas Relativas
- **Flexbox** facilita a criação de layouts flexíveis, ajustando os elementos conforme o espaço disponível.
- Medidas como frações (`fr`) e percentagens permitem maior flexibilidade na disposição dos elementos.

## Imagens Flexíveis
- Para evitar que as imagens sejam cortadas em dispositivos de diferentes tamanhos, deve ser aplicada a propriedade `max-width: 100%`, assegurando que a imagem se adapta ao espaço disponível.

## CSS Media Queries
- **Media Queries** são verificações que condicionam a aplicação de estilos de acordo com o tipo de dispositivo ou características como a largura do viewport.
  - Exemplo: Ajustar o fundo para paisagem ou retrato:
    ```css
    @media screen and (orientation: landscape) { body { background: skyblue; } }
    ```

## Breakpoints
- **Breakpoints** são pontos de transição onde o layout do site muda para se adaptar melhor a diferentes larguras de ecrã. São definidos com unidades como `px` ou `em`.

## Tipografia Responsiva
- A tipografia deve ser legível em todos os dispositivos. Em ecrãs menores, fontes simples e de fácil leitura são recomendadas, e o número de caracteres por linha deve variar entre 45 e 75 para maior legibilidade.

## Imagens em Modo Responsivo
- O atributo `srcset` permite fornecer múltiplas versões de uma imagem, adaptando-se automaticamente à densidade de pixeis do dispositivo. Também é possível fornecer diferentes cortes de imagem (`cropped`) com base no tamanho do ecrã.

### Exemplo de Uso do `srcset`:
```html
<img src="imagem-200px.jpg" 
     srcset="imagem-400px.jpg 2x, imagem-600px.jpg 3x">
```

## Estruturas Complexas: Tabelas e Formulários
- **Tabelas** e **formulários** devem ser reorganizados de forma eficaz em dispositivos móveis, evitando que sejam difíceis de utilizar ou navegar.

---

# 5. HTML Forms: Formulários para Submissão de Dados

## Funcionamento de Forms
Um **formulário HTML** permite aos utilizadores inserir dados em páginas web, que são posteriormente enviados para o servidor para processamento. Os formulários contêm campos de entrada, representados por elementos de controlo, como caixas de texto, botões e menus, e incluem um botão de submissão para enviar os dados ao servidor.

## Elemento `form`
O elemento `<form>` engloba todos os campos e define o destino dos dados:
- **Atributo `action`**: Especifica o URL para onde os dados são enviados.
  - Exemplo: `<form action="process.php" method="POST">`.
- **Atributo `method`**: Define o método de envio:
  - **GET**: Dados incluídos no URL (não seguros, limitados pelo comprimento do URL).
  - **POST**: Dados enviados no corpo da requisição HTTP (mais seguro e sem limitações de tamanho).

## Elementos de Controlo de Input
Campos de entrada (input) recolhem os dados dos utilizadores. Exemplos:
- **Caixa de texto**: `<input type="text">` para entrada simples.
- **Campo de password**: `<input type="password">`, oculta o texto ao escrever.
- **Caixa de seleção (checkbox)**: Permite múltiplas escolhas. Exemplo:
  ```html
  <input type="checkbox" name="genre" value="rock"> Rock
  ```
- **Botão de submissão**: `<input type="submit">` envia os dados.
- **Menu drop-down**: `<select><option>Option1</option></select>` para listas de opções.

## Botões
- **Submit**: Envia os dados ao servidor.
- **Reset**: Limpa os campos do formulário.
- **Botões personalizados**: Definidos com `<button>` ou `<input type="button">`, podem ser controlados com JavaScript.

## Radio Buttons e Checkbox
- **Radio buttons**: Usados para escolhas exclusivas entre várias opções, onde apenas uma pode ser selecionada.
- **Checkboxes**: Permitem selecionar múltiplas opções.

## Menus Drop-down e Deslizantes
- **Menus drop-down**: Utilizam o elemento `<select>` com opções dentro de `<option>`.
- **Menus deslizantes**: São menus onde o utilizador pode ver múltiplas opções ao mesmo tempo, com o atributo `size` definindo o número de opções visíveis.

## Upload de Ficheiros
O elemento `<input type="file">` permite ao utilizador carregar ficheiros para o servidor. A codificação do formulário deve ser `multipart/form-data` para permitir o envio de ficheiros.

## Input de Data e Hora
Campos de entrada especializados, como `<input type="date">` e `<input type="time">`, permitem uma interação mais específica e intuitiva com o utilizador, como a utilização de calendários para a seleção de datas.

## Acessibilidade
- **Labels**: Associam uma descrição aos campos de input, facilitando a navegação para utilizadores com leitores de ecrã.
- **Fieldsets e Legends**: Agrupam campos relacionados e fornecem uma legenda descritiva para esse conjunto, melhorando a compreensão e acessibilidade.



---
















# 2ª freq 👇


# 6. javaScript

### 1. **Introdução ao JavaScript**
   - JavaScript é uma linguagem de scripting do lado do cliente, executada no browser do utilizador, o que permite interatividade em páginas web. É uma linguagem de tipagem fraca, ou seja, não requer definição explícita de tipos de variáveis.
   - **Exemplos de Aplicação**:
      - Validação de formulários em tempo real.
      - Injeção de conteúdo dinâmico em HTML.
      - Mostrar ou esconder conteúdo com base em interações do utilizador, como cliques ou movimentos de rato.

### 2. **Incorporação de Scripts**
   - **Modos de Inclusão**:
      - **Embutido**: O código JavaScript pode ser inserido diretamente dentro da página HTML usando `<script> ... </script>`.
      - **Externo**: É possível carregar um ficheiro `.js` separado, usando `<script src="caminho_do_ficheiro.js"></script>`.
   - **Localização do Script**:
      - No `<head>` para execução antes do carregamento completo da página, ou antes do `</body>` para garantir que os elementos HTML já estejam carregados.

### 3. **Sintaxe do JavaScript**
   - **Case-sensitive**: JavaScript diferencia maiúsculas de minúsculas.
   - **Comentários**:
      - Linha única: `// comentário`
      - Múltiplas linhas: `/* comentário */`
   - **Espaços em branco** são ignorados, exceto dentro de strings.

### 4. **Variáveis e Regras de Nomeação**
   - **Declaração**:
      - `var`: Declara uma variável com escopo global ou de função.
      - `let`: Declara uma variável com escopo de bloco, ideal para reduzir erros de reatribuição acidental.
      - `const`: Declara uma constante, que não pode ser alterada após a atribuição inicial.
   - **Regras de Nomenclatura**:
      - Iniciar com uma letra ou underscore `_`.
      - Não incluir caracteres especiais, como `! . , / \ + * =`.

### 5. **Tipos de Dados**
   - **Principais Tipos**:
      - `undefined`: Variável declarada mas sem valor.
      - `null`: Ausência intencional de valor.
      - `number`: Números inteiros ou decimais, como `var idade = 30;`.
      - `string`: Texto delimitado por aspas `"texto"`.
      - `boolean`: Representa `true` ou `false`.
      - **Arrays**: Listas de valores indexados, como `var frutas = ["maçã", "banana"];`.
      - **Objetos**: Estruturas que contêm pares `nome: valor`, como `var pessoa = {nome: "João", idade: 25};`.

### 6. **Operadores**
   - **Operadores Relacionais**:
      - `==`: Igual a (valor).
      - `===`: Estritamente igual (valor e tipo).
      - `!=`: Diferente de.
      - **Exemplo**: `if (5 === "5") { /* false, tipos diferentes */ }`
   - **Operadores Aritméticos**:
      - `+`, `-`, `*`, `/`: Operações básicas.
      - `+=`, `++`, `--`: Incremento e decremento.

### 7. **Estruturas de controlo**
   - **Condicional (if)**:
      - Estrutura condicional para execução de código baseado em verdadeiros ou falsos.
      - Exemplo: 
        ```javascript
        if (idade > 18) {
          console.log("Maior de idade");
        } else {
          console.log("Menor de idade");
        }
        ```
   - **Ciclos**:
      - **for**: Repetição controlada por uma condição e variável.
        ```javascript
        for (let i = 0; i < 3; i++) {
          alert("Iteração " + i);
        }
        ```
      - **for...of e for...in**:
         - `for...of`: Itera sobre valores de um array.
         ```javascript
         let frutas = ["maçã", "banana", "laranja"];

         for (let fruta of frutas) {
            console.log(fruta);
         }
         // Saída:
         // "maçã"
         // "banana"
         // "laranja"
         ```
         
         **Exemplo com Strings**
         ```javascript
         let palavra = "JavaScript";

         for (let letra of palavra) {
           console.log(letra);
         }
         // Saída:
         // "J"
         // "a"
         // "v"
         // "a"
         // "S"
         // "c"
         // "r"
         // "i"
         // "p"
         // "t"
         ```

         - `for...in`: Itera sobre índices de um array ou propriedades de um objeto.
         ```javascript
         let frutas = ["maçã", "banana", "laranja"];
         
         for (let indice in frutas) {
           console.log(indice);      // Índice do elemento
           console.log(frutas[indice]); // Valor no índice
         }
         // Saída:
         // 0
         // "maçã"
         // 1
         // "banana"
         // 2
         // "laranja"
         ```
         
         **Exemplo com Objetos**
         ```javascript
         let pessoa = {
           nome: "Ana",
           idade: 30,
           cidade: "Lisboa"
         };
         
         for (let chave in pessoa) {
           console.log(chave);       // Nome da propriedade
           console.log(pessoa[chave]); // Valor da propriedade
         }
         // Saída:
         // "nome"
         // "Ana"
         // "idade"
         // 30
         // "cidade"
         // "Lisboa"
         ```



### 8. **Funções**
   - As funções são blocos de código que podem ser invocados por nome. Podem receber parâmetros e retornar valores.
   - **Funções embutidas**:
      - `alert()`, `prompt()`, `confirm()`: Abrem janelas de diálogo para interação com o utilizador.
      - **Exemplo**:
        ```javascript
        function saudacao(nome) {
          return "Olá, " + nome;
        }
        alert(saudacao("Maria"));
        ```

### 9. **Âmbito de Variáveis**
   - **Local**: Definida dentro de uma função e inacessível fora dela.
   - **Global**: Acessível em qualquer parte do script.
   - **Exemplo de Escopo**:
      ```javascript
      let nome = "João"; // variável global
      function exibirNome() {
        let nome = "Maria"; // variável local
        console.log(nome); // Maria
      }
      console.log(nome); // João
      ```

### 10. **Objeto Window e Janelas de Diálogo**
   - O objeto `window` representa a janela do browser e fornece métodos como `alert()`, `confirm()`, `prompt()`, e permite manipular o histórico (`window.history`), localização (`window.location`) e mais.

![window](https://github.com/user-attachments/assets/50473666-47ba-48df-8c1a-a443b2c5a682)


### 11. **Tratamento de Eventos**
   - **Eventos Comuns**:
      - `onclick`: Quando um elemento é clicado.
      - `onmouseover`: Quando o rato passa sobre um elemento.
      - `onload`: Quando a página carrega.
      - `onerror`: Quando há um erro no carregamento do documento ou
      recurso associado.
      - Exemplo de uso:
        ```html
        <button onclick="alert('Botão clicado!')">Clique aqui</button>
        ```
   - **Métodos de Assinatura de Eventos**:
      - **Atributo HTML**: `onclick="funcao()"` diretamente no HTML.
      - **Propriedade do Objeto**: `elemento.onclick = funcao;`
      - **addEventListener**: Adiciona eventos sem sobrescrever outros event listeners.
        ```javascript
        document.getElementById("btn").addEventListener("click", funcao);
        ```

### 12. **Document Object Model (DOM)**
   - O DOM permite que JavaScript interaja e manipule a estrutura HTML de uma página. A estrutura em árvore facilita a navegação pelos elementos.
   - **Acesso a Elementos**:
      - `document.getElementsByTagName("p")`: Devolve o conjunto (array) com todos os elementos com a tag.
      - `document.getElementById("idElemento")`: Retorna o elemento com um ID específico.
        ```javascript
        let titulo = document.getElementById("titulo");
        titulo.innerHTML = "Novo Título";
        ```
      - `document.getElementsByClassName("classe")`: Retorna uma coleção de elementos com a mesma classe.
      - getElementsByClassName():
         - Devolve os elementos que estão associados aquela classe, num objeto
         HTMLCollection, cujo comprimento está na propriedade length.
         ```
         var elem s= document.getElementsByClassName("product");
         // elems.length // tem nº de elementos na coleção
         // elems[0].innerHTML // tem conteúdo do primeiro
         ```
      

        
      - getElementsByName():
         - Devolve todos os elementos com o atributo name e em que o valor desse atributo é o argumento do método.
       ```
       Cats:
      <input name="animal" type="checkbox" value="Cats">
      Dogs:
      <input name="animal" type="checkbox" value="Dogs">
      <script>
      var x = document.getElementsByName("animal");
      </script>
       ```
      - `document.querySelectorAll("seletor")`: Retorna uma lista de nós de acordo com um seletor CSS.

      - getAttribute()
        Devolve o valor de um determinado atributo do nó atual (sobre o qual este método é invocado). 

         `var ima = document.getElementById("my_img")
          var isrc= ima.getAttribute("src")`
        
     

![API_DOM](https://github.com/user-attachments/assets/58d99f04-4583-42aa-addd-ec4722850290)


### 13. **Manipulação de Nós no DOM**
   - Métodos para modificar o conteúdo ou estrutura:
      - `setAttribute()`: Define um atributo.
      - `innerHTML`: Altera o conteúdo HTML de um elemento.
      - `style`: Modifica o estilo CSS de um elemento.
      - **Exemplo**:
        ```javascript
        document.getElementById("intro").style.backgroundColor = "blue";
        ```

### 14. **Bibliotecas JavaScript**
   - **jQuery**: Simplifica tarefas comuns em JavaScript, como manipulação de DOM e tratamento de eventos.

![bibjQuery](https://github.com/user-attachments/assets/5d2d3992-3d7e-406f-82c4-7047302fe8a4)

![bibjQuery2](https://github.com/user-attachments/assets/990e0785-0de8-4fe3-8082-5a7254fb99f3)

![bibjQuery3](https://github.com/user-attachments/assets/6311e5d5-bdac-405c-9de6-f5b39d52a275)

![bibjQuery4](https://github.com/user-attachments/assets/a3396a52-1906-48fd-8b42-b713adcaa76b)


---








# 7. Comunicação Assíncrona - browser-servidor

### 1. Introdução à Comunicação Síncrona e Assíncrona

- **Síncrono**: A execução é bloqueada até o servidor responder, o que limita a eficiência e faz com que cada pedido espere pela resposta antes de enviar o próximo.
- **Assíncrono**: Permite que a execução continue imediatamente após o envio do pedido. Quando a resposta chega, uma função (event handler) é ativada, atualizando a interface de forma mais fluida, sem interferir na interação do utilizador.

### 2. XMLHttpRequest (XHR)
O objeto `XMLHttpRequest` em JavaScript é uma das primeiras ferramentas utilizadas para comunicação assíncrona, oferecendo flexibilidade para:
- Atualizar partes da página sem recarregar.
- Solicitar e receber dados em segundo plano.

**Exemplo de uso com XMLHttpRequest**:
```javascript
var xhttp = new XMLHttpRequest();
xhttp.onreadystatechange = function() {
   if (this.readyState == 4 && this.status == 200) {
   // Typical action to be performed when the document is ready:
   document.getElementById("demo").innerHTML = xhttp.responseText;
   }
};
xhttp.open("GET", "filename", true);
   // open(method, url[, async[, user[, password]]])
xhttp.send();
   // sends the request to the server (asynchronous by default)
   // send() argumento opcional, em POST
```

### 3. AJAX (Asynchronous JavaScript and XML)
**AJAX** combina várias tecnologias para possibilitar trocas de dados com o servidor sem recarregar a página inteira. Apesar de o nome referir XML, atualmente é comum o uso de **JSON** como formato de dados.

- **Abordagem clássica**: Um pedido ao servidor recarrega a página inteira.
- **Abordagem AJAX**: Um pedido pode atualizar apenas uma parte da página, proporcionando uma experiência de utilizador mais eficiente e interativa.

![AJAX](https://github.com/user-attachments/assets/e53f1db2-5960-413f-bc41-2f2df2b3cb4f)

**Exemplo de AJAX básico**:
```html
<button onclick="loadContent()">Atualizar Conteúdo</button>
<div id="conteudo"></div>

<script>
function loadContent() {
  var xhttp = new XMLHttpRequest();
  xhttp.onreadystatechange = function() {
    if (this.readyState == 4 && this.status == 200) {
      document.getElementById("conteudo").innerHTML = this.responseText;
    }
  };
  xhttp.open("GET", "conteudo.txt", true);
  xhttp.send();
}
</script>
```



### 4. AJAX com jQuery
A biblioteca **jQuery** fornece métodos práticos para simplificar o uso de AJAX:
- **`.load()`**: Carrega dados do servidor para o elemento selecionado.
- **`.get()`** e **`.post()`**: Realizam pedidos HTTP GET e POST, respetivamente.

**Exemplos com jQuery**:
```javascript
// Usando .load()
$("#div1").load("conteudo.html");

// Usando .get()
$.get("dados.asp", function(data){
    alert("Dados: " + data);
});

// Usando .post()
$.post("dados.asp", { nome: "Ana" }, function(data){
    alert("Resposta: " + data);
});
```
![AJAXjQuery](https://github.com/user-attachments/assets/7f6c4599-9787-4fde-8977-ca447cddd9d2)

![AJAXjQueryload](https://github.com/user-attachments/assets/75604cc2-b3ae-4b4a-906d-074599905072)

![AJAXjQuerygetpost](https://github.com/user-attachments/assets/6718050e-111b-45ae-b23d-0d1a3cba4596)

![AJAXjQuerygetpostAlt](https://github.com/user-attachments/assets/50ecfafe-adef-4280-b673-354c35f73c45)

![AJAXjQuerygetpostAlt2](https://github.com/user-attachments/assets/12ba836c-5b37-4d4e-ae7b-5a5897421280)



### 5. Promises
**Promises** representam operações assíncronas que eventualmente serão resolvidas ou rejeitadas, possibilitando o encadeamento de ações e o tratamento de erros.

**Exemplo de Promise**:
```javascript
let promise = new Promise((resolve, reject) => {
  let sucesso = true;
  if (sucesso) {
    resolve("Operação bem-sucedida!");
  } else {
    reject("Falha na operação.");
  }
});

promise.then(
  result => console.log(result),
  error => console.error(error)
);
```

![promiseObj](https://github.com/user-attachments/assets/c0d3abe6-0256-4184-83ca-01aa42ac43d2)







### 6. Encadeamento de Promises (Promise Chaining)
Promises podem ser encadeadas para realizar várias operações sequenciais sem criar callbacks aninhados (callback hell).

**Exemplo de encadeamento**:
```javascript
fetch("dados.json")
  .then(response => response.json())
  .then(data => {
    console.log("Dados:", data);
    return processarDados(data);
  })
  .then(resultado => console.log("Processado:", resultado))
  .catch(error => console.error("Erro:", error));
```

![promiseObj2](https://github.com/user-attachments/assets/e51e0f66-8f3f-4e64-8b91-2b5b8f8e6474)

### 7. Web Workers
Os **Web Workers** permitem executar código JavaScript em threads separadas, útil para operações demoradas como cálculos intensivos, sem bloquear a interface.

**Exemplo de Web Worker**:
```javascript
// worker.js
self.onmessage = function(e) {
  let resultado = executarOperacao(e.data);
  self.postMessage(resultado);
};

// principal.js
let worker = new Worker("worker.js");
worker.postMessage(dados);
worker.onmessage = function(e) {
  console.log("Resultado do Worker:", e.data);
};
```

![WebWorker](https://github.com/user-attachments/assets/71b8f843-4707-4313-9a65-707f1f01beb6)


### 8. Push Notifications
As **Push Notifications** permitem ao servidor enviar atualizações diretamente ao browser, mesmo sem interação ativa do utilizador, tornando-as ideais para alertas e atualizações em tempo real.

**Exemplo de uso**:
Num sistema de chat, as notificações avisam novos utilizadores sobre mensagens recebidas sem precisar de verificações constantes do cliente ao servidor.


---




























# 8. Armazenamento de dados no cliente Web

### Motivação para o Armazenamento no Browser
O armazenamento junto ao browser é útil para:
- Suporte à recolha gradual de dados, reduzindo a carga de comunicação com o servidor.
- Guardar o estado da aplicação, permitindo funcionamento offline e recuperação em caso de problemas de rede.
- Utilizado em Progressive Web Apps (PWA), que necessitam de dados persistentes e acessíveis.

### Formas de Armazenamento Client-Side
1. **Cookies**: Pequenos dados que persistem por tempo limitado e são frequentemente usados para preferências de utilizador.
2. **Local Storage**: Armazenamento persistente, com duração ilimitada e que permite manter dados para reutilização futura.
3. **Session Storage**: Similar ao Local Storage, mas válido apenas durante uma sessão de navegação.
4. **Base de Dados**: Utiliza tecnologias como IndexedDB para dados mais complexos, como bases de dados relacionais.

### Características do Armazenamento
Para um armazenamento eficiente, é essencial o funcionamento assíncrono e suporte universal nos principais browsers. Casos comuns incluem:
- **Cache API**: Usado para armazenar respostas de pedidos, facilitando acesso rápido a dados frequentemente solicitados.
- **IndexedDB**: Armazenamento robusto e persistente, com indexação de dados. Exemplo de código:
    ```javascript
    var request = indexedDB.open("nomeBD", 3);
    request.onupgradeneeded = function (event) {
        var db = event.target.result;
        var objStore = db.createObjectStore("nomes", { autoIncrement: true });
        objStore.add("Exemplo de Nome");
    };
    ```

![IndexedDB](https://github.com/user-attachments/assets/cbb2be1e-2e0f-4730-92d9-f0beba78e6b8)



    

### Frameworks e Bibliotecas para IndexedDB
1. **Dexie.js**: Um wrapper para IndexedDB que simplifica o uso. Exemplo:
    ```javascript
    var db = new Dexie("base_dados_amigos");
    db.version(1).stores({ amigos: 'nome,tamanhoSapatilha' });
    db.amigos.put({ nome: "Ana", tamanhoSapatilha: 38 });
    ```

![Dexie.js](https://github.com/user-attachments/assets/64582c73-be2f-43bd-b64b-d7a424185ddd)




   A Dexie facilita a gestão de dados de forma mais concisa e permite interações com IndexedDB de maneira simplificada.

2. **AlaSQL**: Biblioteca em JavaScript que permite executar comandos SQL diretamente no browser. Exemplo:
    ```javascript
    alasql("CREATE TABLE teste (lingua INT, saudacao STRING)");
    alasql("INSERT INTO teste VALUES (1, 'Olá')");
    console.log(alasql("SELECT * FROM teste WHERE lingua = 1"));
    ```
    Com AlaSQL, é possível criar e consultar dados localmente com sintaxe SQL, útil para aplicações que precisam manipular dados de forma estruturada no client-side.

![AlaSQL](https://github.com/user-attachments/assets/f776a455-e178-4c87-831d-e91da208a76a)


3. **PouchDB**: Base de dados que funciona no browser e sincroniza com CouchDB na nuvem, ideal para aplicações offline-first. Exemplo:
    ```javascript
    var db = new PouchDB('meuBD');
    db.put({ _id: 'exemplo_id', nome: 'José' });
    db.changes().on('change', function() { console.log('Mudanças detectadas'); });
    db.replicate.to('http://example.com/minhaBD');
    ```
    PouchDB é útil em aplicações que requerem sincronização contínua com bases de dados remotas, especialmente em cenários móveis.


![PouchDB](https://github.com/user-attachments/assets/b22d6fb1-24f7-494b-bc1f-b3e7c559e60f)



# 9. Visualização de Dados

### 1. **Conceito de Visualização de Dados**
   - **Definição**: A visualização de dados é uma representação gráfica de dados e informações que facilita a compreensão de padrões, tendências e anomalias. Pode ser interativa, permitindo operações como filtros e zoom, ou estática, servindo para comunicações rápidas.
   - **Objetivo**: Proporcionar uma leitura rápida de indicadores-chave através de gráficos que traduzem dados complexos em visuais intuitivos.
   - **Exemplo**: Um gráfico de linhas que mostra a variação de temperatura ao longo do tempo permite identificar períodos de aumento ou diminuição de forma imediata.

### 2. **Pipeline de Visualização de Dados**
   - **Passos**:
      1. **Obtenção dos Dados**: Dados podem estar disponíveis de forma estática (em HTML) ou carregados dinamicamente via AJAX em formatos como JSON.
      2. **Bibliotecas de Gráficos**: Escolher uma biblioteca que suporte os tipos de gráficos necessários e funcionalidades interativas, como compatibilidade com dispositivos móveis e integração com outras tecnologias web.
   - **Exemplo de Utilização**:
      - Obtenção de dados JSON a partir de uma API, que serão usados para construir um gráfico de barras com uma biblioteca JavaScript.

![pipeline](https://github.com/user-attachments/assets/53364065-9163-4c4d-a3d2-80f35e5d36fe)


### 3. **Bibliotecas para Visualização**

   - **Plotly.js**: 
      - Excelente para gráficos de dispersão, linhas e barras.
      - **Exemplo**:
        ```javascript
        var data = [{ x: [1, 2, 3], y: [10, 15, 13], type: 'scatter' }];
        var layout = { title: 'Gráfico de Dispersão' };
        Plotly.newPlot("myPlot", data, layout);
        ```
      - Disponível em [Plotly](https://plotly.com/javascript/basic-charts/).

![Ploty.js](https://github.com/user-attachments/assets/507629ec-c6d0-4e36-b7a9-2b91901ad7bd)


   - **Frappe Charts**:
      - Simples e elegante, suportando gráficos mistos (linha e barra).
      - **Exemplo**:
        ```javascript
        new frappe.Chart("#chart", {
          data: { labels: ["A", "B", "C"], datasets: [{ values: [30, 50, 40] }] },
          type: 'bar',
          height: 250
        });
        ```
      - Saiba mais em [Frappe](https://frappe.io/charts).

![FrappeCharts](https://github.com/user-attachments/assets/941987d1-5454-455e-ab6f-7d079ec43437)


   - **Chart.js**:
      - Popular para gráficos de barras e de linhas com animações.
      - **Exemplo**:
        ```javascript
        const ctx = document.getElementById("myChart").getContext("2d");
        new Chart(ctx, {
          type: 'bar',
          data: {
            labels: ["Red", "Blue"],
            datasets: [{ label: '# of Votes', data: [12, 19] }]
          }
        });
        ```
      - Documentação completa em [Chart.js](https://www.chartjs.org/docs/latest/).

![Chart.js](https://github.com/user-attachments/assets/ab05a735-d684-47d9-b391-580bda9e8577)



   - **D3.js**:
      - Biblioteca poderosa para manipulação direta de elementos DOM e SVG, ideal para gráficos altamente personalizados.
      - **Exemplo**:
        ```javascript
        d3.select("body").append("svg").append("circle")
          .attr("cx", 50).attr("cy", 50).attr("r", 40).style("fill", "blue");
        ```
      - Consulte o repositório e exemplos em [D3.js](https://d3js.org/).

![D3.js](https://github.com/user-attachments/assets/a2cf3901-68b4-4781-a938-81c935f15970)


### 4. **Tipos de Gráficos**
   Cada tipo de gráfico é adequado a diferentes contextos e objetivos de visualização:

   - **Gráficos para Séries Temporais e Categorias**:
      - **Gráfico de Linhas**: Ideal para visualizar mudanças ao longo do tempo.
      - **Gráfico de Barras**: Bom para comparar quantidades entre categorias.
      - **Exemplo de Gráfico de Barras**:
        ```javascript
        const data = [10, 20, 30];
        // Código com qualquer biblioteca para criar gráfico com estas barras
        ```
![tipos](https://github.com/user-attachments/assets/80ccb5e0-bdae-4cb2-8810-03c57ea0f8c0)



   - **Gráficos para Comparação entre Categorias**:
      - **Gráfico de Barras Agrupadas**: Compara múltiplas variáveis em categorias.
      - **Gráfico de Bolhas**: Exibe três dimensões de dados em duas dimensões espaciais.
      - **Exemplo**: Comparar a performance de diferentes produtos com gráficos de barras.

![tipos2](https://github.com/user-attachments/assets/be05c23a-de4d-4e79-9471-826f6bc3be3b)


   - **Gráficos para Correlação**:
      - **Gráficos de Dispersão**: Mostra a relação entre duas variáveis numéricas.
      - **Heatmap**: Representa intensidade com cores, útil para matrizes de correlação.
      - **Exemplo com Dispersão**:
        ```javascript
        var data = [{ x: [10, 20, 30], y: [1, 2, 3], type: 'scatter' }];
        ```

   - **Gráficos para Distribuição**:
      - **Histograma**: Mostra a distribuição de dados em intervalos.
      - **Box Plot**: Mostra a dispersão e a mediana.
      - **Exemplo de Histograma**:
        ```javascript
        var data = [{ x: [5, 5, 6, 7, 8], type: 'histogram' }];
        ```

![tipos3](https://github.com/user-attachments/assets/0ec304e6-8eee-4ec5-8ae5-5b5ced4442ca)


### 5. **Dashboard**
   - **Definição**: Um dashboard é uma interface visual que reúne gráficos e indicadores para oferecer uma visão geral rápida e analítica.
   - **Boas Práticas**:
      - Deve ser compacto e priorizar informações relevantes.
      - Manter interatividade para análise dinâmica (filtros, zoom).
      - Evitar excesso de scroll, especialmente em dispositivos móveis para não comprometer a leitura de dados-chave.

### 6. **Práticas Recomendadas e Acessibilidade**
   - **Uso de Cor**: Seguir diretrizes de contraste para facilitar a leitura e garantir acessibilidade.
   - **Tipografia e Iconografia**: Usar fontes legíveis e ícones intuitivos para melhor compreensão.
   - **Exemplo**: Num gráfico de vendas por região, cores diferentes para cada região facilitam a comparação e uma fonte clara melhora a leitura dos números.




















---

# 3ª freq 👇


# 13.1. Sessão HTTP

### **1. Introdução ao HTTP e Cookies**
- **HTTP** é um protocolo "stateless", ou seja, cada requisição é independente e não carrega informações de requisições anteriores.
- **Cookies** são pequenos elementos armazenados pelo browser a pedido do servidor para enviar dados em requisições futuras. 
  - Por exemplo, um cookie pode armazenar o idioma preferido do utilizador.

**Atributos de um Cookie**:
1. **Name**: Nome do cookie, como `sessionID`.
2. **Value**: Valor armazenado, ex: `abc123`.
3. **Comment**: Explicação opcional, como "Session tracking".
4. **Max-Age**: Tempo em segundos até o cookie expirar.
5. **Domain**: Domínio onde o cookie será válido, ex: `example.com`.
6. **Path**: Caminho válido no domínio, como `/user`.
7. **Secure**: Se definido, o cookie só será enviado por HTTPS.
8. **Version**: Versão do cookie (0: Netscape, 1: padrão RFC 2109).

Exemplo: Um site de compras pode usar cookies para lembrar itens adicionados ao carrinho, mesmo que o utilizador feche o browser.


### **2. Sessão HTTP: o que é?**
- Uma **sessão** representa o período de interação de um utilizador com o site, desde o primeiro acesso até o término.
  - Exemplos de término: Fechar o browser ou inatividade.
- Sessões são paralelas para múltiplos utilizadores no mesmo servidor.

**Cenários práticos**:
1. **Sessão expirada**: Um utilizador retorna ao site após horas e precisa autenticar novamente.
2. **controlo de navegação**: Um site que mantém o histórico de páginas visitadas durante a sessão.


### **3. Sessão: identificador**
- O controlo da sessão depende de um **Session ID**, gerado pelo servidor e armazenado no cookie.
- **Alternativa sem cookies**: Adicionar o Session ID na URL (URL Rewriting).

**Exemplo de aplicação**:
- Um site e-commerce associa o Session ID aos itens no carrinho, permitindo continuar a compra em novas interações.



### **4. Sessão no cliente**
- browsers geralmente utilizam cookies para gerir sessões.
- **Casos de uso**:
  1. **Cookies limpos**: Se o utilizador limpa os cookies durante uma sessão ativa, a sessão é perdida.
  2. **Multiplos browsers**: Um mesmo site acessado em browsers diferentes criará sessões independentes.

Exemplo: Um utilizador abre um site de banco em duas abas; ambas compartilham a mesma sessão.



### **5. Sessão: onde está representada?**
- Sessões podem ser armazenadas de diferentes formas no servidor:
  - **Memória do servidor**: Mais comum, mas sem persistência.
  - **Ficheiros ou Banco de Dados (BD)**: Maior persistência e compartilhamento entre servidores.

**Alternativa**: Armazenar dados da sessão no cliente com cookies para maior escalabilidade.

Exemplo: Um sistema com alta disponibilidade distribui sessões em múltiplos servidores, garantindo continuidade mesmo em falhas.



### **6. Sessão no servidor (Java)**
- Utiliza o objeto `HttpSession` para gerir dados por utilizador.
- **Métodos chave**:
  - `getAttribute(String name)`: Obter dados da sessão.
  - `setAttribute(String name, Object value)`: Definir dados.
  - `invalidate()`: Encerrar a sessão.

**Aplicação prática**:
- Em um sistema de e-commerce, `HttpSession` pode armazenar as preferências do cliente, como endereço de entrega.



### **7. Sessão: usos práticos**
- **Exemplo: Carrinho de compras**
  - O utilizador adiciona produtos ao carrinho sem necessidade de enviar os dados em cada interação.
- **Gestão de utilizadores simultâneos**:
  - Sessões permitem gerir múltiplos acessos sem misturar dados.


















---

# 13.2. Autenticação, autorização, SSO, MFA



### **1. Introdução: Autenticação e Autorização (A & A)**
- **Autenticação**:
  - Garante a identidade do participante.
  - Exemplo: O utilizador fornece login e senha para acessar um sistema.
- **Autorização**:
  - Garante que o participante tenha permissão para executar ações ou acessar recursos específicos.
  - Exemplo: Um funcionário pode visualizar apenas a sua avaliação, mas um supervisor pode editar avaliações da sua equipa.

**Diferenciação**: Autenticação assegura "quem é", enquanto autorização define "o que pode fazer".



### **2. Cenário Prático**
- **Aplicação Web corporativa**:
  - Funcionários consultam avaliações; supervisores gerem-nas.
- **Regras**:
  1. Funcionários precisam autenticar-se.
  2. Supervisores têm permissões adicionais para edição.
- **Separação de responsabilidades**:
  - A política de controlo deve ser separada do código da aplicação, facilitando mudanças futuras, como a inclusão do RH no processo.



### **3. A & A em WebApps**
- **Mecanismo de segurança no container da aplicação**:
  - A autenticação e autorização são delegadas ao servidor.
- **Benefícios**:
  - Desenvolvedores focam na funcionalidade principal.
  - Políticas de segurança são centralizadas e adaptáveis.

Exemplo: Um servidor Tomcat pode gerir a autenticação enquanto o desenvolvedor implementa apenas a lógica do sistema.


### **4. Single Sign-On (SSO)**
- Permite autenticação em múltiplos sistemas com uma única credencial.
- **Exemplo**:
  - Login com Google em sites variados.
- **SSO vs. SLO**:
  - SSO não implica logout unificado (SLO).

**Protocolos**:
1. **SAML**: Usa XML para transmitir dados de autenticação/atribuições.
2. **OIDC**: Usa JSON Web Tokens (JWT) para compartilhar dados do utilizador.

![SSO](https://github.com/user-attachments/assets/3937799b-7924-4e02-ae96-2d683e7654c8)




### **5. OAuth 2.0**
- **Protocolo de autenticação** usado para conceder acesso a recursos protegidos sem expor credenciais diretamente.
- **Fluxo**:
  1. O cliente solicita permissão ao proprietário do recurso.
  2. Recebe um "grant" que valida o acesso.
  3. O servidor emite um "Access Token".
  4. O token é usado para acessar os recursos.

**Exemplo**: Uma aplicação mobile acessa dados do utilizador via API usando OAuth.

![OAuth2.0](https://github.com/user-attachments/assets/ad09ad53-fa28-4dc7-b518-ecf22412faf9)

![OAuth2.0](https://github.com/user-attachments/assets/e7e43d39-3451-46f3-a06d-0db1dfbffea8)



### **6. JSON Web Tokens (JWT)**
- **Formato**: JSON, usado para transmitir informações de forma segura.
- **Aplicações**:
  1. Autorização: Após SSO, um JWT pode validar o utilizador.
  2. Troca de dados: JWT assegura integridade e origem dos dados.
  
**Exemplo de conteúdo de um JWT**:
- Cabeçalho: `{ "alg": "HS256", "typ": "JWT" }`
- Corpo: `{ "sub": "1234567890", "name": "John Doe", "admin": true }`


### **7. Multi-Factor Authentication (MFA)**
- **Objetivo**: Reduzir riscos, combinando várias formas de autenticação.
- **Exemplo de métodos**:
  - Senha + Código SMS.
  - Senha + Biometria.
  - Token físico + código do Google Authenticator.


### **8. Two-Factor Authentication (2FA)**
- **Caso específico do MFA** com apenas dois fatores.
- Exemplo: Senha e código temporário gerado pelo Google Authenticator.



### **9. Proteção de Dados**
- **Proteção do canal de comunicação** com HTTPS:
  - Protege dados sensíveis como senhas e informações financeiras.
- **Configuração de SSL no Spring**:
  - Ativar HTTPS no servidor configurando propriedades no arquivo `application.properties`.

**Exemplo**:
```properties
server.port=8443
server.ssl.key-store=classpath:keystore.jks
server.ssl.key-store-password=secret
server.ssl.key-password=another-secret
```

![ativacao](https://github.com/user-attachments/assets/6384ccde-46a3-4566-9c78-dbd64c56cb24)


**Nota**: Certificados confiáveis como os emitidos pelo Let's Encrypt são recomendados.





















---

# 14. Vulnerabilidades comuns em Aplicações Web


### **1. Erros de Segurança Comuns**
- **Principais problemas**:
  - Confiar em dados submetidos por utilizadores sem validação, como caracteres especiais.
  - Autenticação frágil: Exemplo, não revalidar sessões após alteração de senha.
  - Exposição excessiva de conteúdos: Exemplo, APIs sem controlo de acesso adequado.
  - Uso de software desatualizado: Pacotes com vulnerabilidades conhecidas.

**Exemplo prático**: Um formulário que aceita `<script>` em campos de texto pode sofrer ataques de Cross-Site Scripting (XSS).


### **2. Origem e Alvo de Ataques**
- **Alvo**:
  - utilizador (dados e dispositivos).
  - Servidor (sistemas e infraestrutura).
- **Origem do ataque**:
  - PC comprometido ou acesso direto do atacante.
  - Servidor invadido ou máquina intermediária (DDoS).

**Exemplo**: Um ataque DDoS usa múltiplos dispositivos comprometidos para sobrecarregar um servidor.



### **3. Tipos de Vulnerabilidades**
- **Técnicas**:
  - Relacionadas à programação, como ausência de SSL expondo senhas.
- **Lógicas**:
  - Falhas no modelo operacional. Exemplo: Calculadora de preços manipulada no cliente (`/compras?item=1&preco=1.00`).



### **4. Vulnerabilidades Específicas de Plataformas**
- Manipulação de cookies, parâmetros de URL e injeção de SQL.
- **Exemplo de ataque**:
  - SQL Injection: `"SELECT * FROM Users WHERE username='admin'--"`



### **5. Vulnerabilidades em APIs (OWASP Top 10 API)**
- **Exemplos chave (2023)**:
  1. **Broken Object Level Authorization**: Falha ao restringir acesso a objetos. Exemplo, `/api/user/1` expõe dados do utilizador.
  2. **Broken Authentication**: Tokens comprometidos.
  3. **Security Misconfiguration**: Configurações inadequadas permitem acesso não autorizado.

**Exemplo prático**: Um token JWT comprometido pode permitir que um invasor atue como outro utilizador.



### **6. controlo de Origem no Cliente**
- **Riscos**:
  - Adulteração de cookies e parâmetros ocultos.
- **Exemplo**:
  - Modificar um cookie `role=guest` para `role=admin`.

![cookies](https://github.com/user-attachments/assets/2a9f3dbf-8709-4263-aee5-987e5964c6e9)



### **7. Referência Direta a Objetos**
- Exposição de dados sem verificação adequada.
- **Exemplo**:
  - URL `/cliente?id=123` permite acesso ao alterar para `/cliente?id=124`.



### **8. Validação de Credenciais e Injeção de SQL**
- Falhas ao validar entradas permitem injeções que burlam autenticação.
- **Exemplo de injeção SQL**:
  - Input: `OR '1'='1` resulta em:
    ```sql
    SELECT * FROM Users WHERE username='' OR '1'='1';
    ```

![credenciais](https://github.com/user-attachments/assets/a3e1c403-c9e8-4701-8134-5ee4727bd5e5)

![injecao](https://github.com/user-attachments/assets/7c3f7d7e-3982-4f1f-9a7b-14028bebdf50)

![sql](https://github.com/user-attachments/assets/85305b5b-342a-49d9-8903-1ba36b838cbc)


### **9. Cross-Site Request Forgery (CSRF)**
- Ataque onde o browser do utilizador faz requisições não autorizadas usando a sessão ativa.

**Exemplo**: Um link malicioso força transferência bancária ao clicado.




### **10. Sequestro de Sessão**
- Uso de cookies ou tokens roubados para assumir sessões.

**Exemplo**: Um invasor captura um token de sessão via rede e acessa a conta do utilizador.



### **11. Cross-Site Scripting (XSS)**
- **Tipos**:
  1. **Stored XSS**: Código armazenado no servidor, como em bancos de dados.
  2. **Reflected XSS**: Código malicioso na resposta HTTP.
  3. **DOM-based XSS**: Exploração de estruturas no cliente.
- **Exemplo**: Script malicioso em fóruns que rouba cookies de outros utilizadores.

![XSS](https://github.com/user-attachments/assets/6deb5c2c-a1f3-4c8e-9fbd-1f57ef687af5)


### **12. Phishing**
- Reproduz uma interface legítima para roubar credenciais.

**Exemplo**: Página falsa de login do banco.



### **13. Boas Práticas**
- Manter servidores atualizados.
- Validar entradas no servidor.
- Monitorar logs para identificar ataques.

**Exemplo de prática**: Implementar WAF (Web Application Firewall) para bloquear ataques automatizados.


















---

# 15. Escala e desempenho



### **1. Introdução**
1. **Diferença entre protótipo e aplicação robusta:**
   - Prototipagem é um estágio inicial, enquanto aplicações robustas devem lidar com **milhares de utilizadores**.
   - **Exemplo:** Um website que funciona para 10 utilizadores simultâneos pode falhar com 10.000.

2. **Vulnerabilidades causadas pelo sucesso:**
   - **Aumento de tráfego:** Pode esgotar recursos e causar lentidão ou indisponibilidade.
   - **Ataques DoS:** Tentativas de congestionar servidores.
     - **Exemplo:** Ataques em serviços populares como Spotify ou Twitter.



### **2. Distribuição**
- **Solução web robusta = Sistema distribuído**:
  - Envolve componentes como **replicação, cache, balanceamento de carga**, e **particionamento**.
  - **Exemplo:** Um e-commerce com servidores replicados para diferentes regiões geográficas.

- **Aspetos críticos:**
  - Fluxos de informação: Evitar congestionamentos.
  - Consistência e desempenho: Sincronização dos dados em diferentes zonas.

### **3. Fases na Escala**
1. **Arquitetura multicamada simples:**
   - **Software básico**, escalado com mais recursos (servidores, largura de banda).

2. **Redundância e balanceamento:**
   - Adição de **load balancers** e **cache de conteúdo estático**.

3. **Partição global:**
   - Divisão dos utilizadores por **áreas geográficas**.
     - **Exemplo:** Redes sociais globais como Facebook.



### **4. Algumas opções de arquitetura**
1. **Multicamadas:**
   - Ideal para começar, mas pode se tornar ineficiente.
2. **Replicação e balanceamento:**
   - Balanceadores distribuem pedidos entre servidores replicados.
3. **Cache distribuída:**
   - Reduz latência armazenando conteúdos próximos dos utilizadores.

![arquitetura](https://github.com/user-attachments/assets/83c96146-1483-4774-bf6f-e651a41b085b)


### **5. Proxy Server**
- Um **proxy** age como intermediário:
  - Processa cabeçalhos, encripta/desencripta dados, faz cache.
  - **Exemplo prático:** Reduz a carga em servidores backend ao agrupar pedidos semelhantes.

![proxy](https://github.com/user-attachments/assets/15efea0e-206c-4052-a3bc-58af41544869)


### **6. Balanceamento de Carga (Load Balancing)**
- **Essencial para eficiência e disponibilidade:**
  - Divide tráfego por múltiplos servidores.
  - Previne falhas ao redirecionar pedidos se um servidor falhar.
  - Deteta e bloqueia **ataques DoS**.

- **Exemplo de funções:**
  - Melhoria do tempo de resposta global em **plataformas de streaming** como Netflix.


### **7. Balanceador e SSL**
- **Duas abordagens para HTTPS:**
  1. **SSL Termination:** Desencriptação no balanceador.
     - Reduz carga nos servidores.
     - Risco: Comunicação balanceador-servidor pode ser vulnerável.
  2. **SSL Pass-through:** Servidor faz a desencriptação.
     - Maior segurança, mas aumenta a carga no CPU.



### **8. Algoritmos de Balanceamento**
1. **Least Connection:** Encaminhar para o servidor com menos ligações ativas
   - Ideal para pedidos variados em tempo.
2. **Least Response Time:** Pedido encaminhado para o servidor com menos ligações ativas e o tempo de resposta médio mais baixo.
3. **Round Robin:** Alternância sequencial.
   - Útil quando não há ligações persistentes e o atendimento dos pedidos é rápido
4. **IP Hash:** Usa o endereço IP do cliente como critério para escolher o servidor de destino.



### **9. Elasticidade e Critério Geográfico**
1. **Elasticidade:**
   - Escala dinâmica com aumento ou diminuição de instâncias conforme o tráfego.
2. **Critério Geográfico:**
   - Pedidos são direcionados para datacenters regionais.
   - **Exemplo:** Amazon AWS possui clusters regionais para reduzir latência.



### **10. Sessões**
- **Desafios com múltiplos servidores:**
  - Como manter sessões ativas?
  - Alternativas:
    1. O balanceador pode detetar sessões e escolher sempre o mesmo servidor para os pedidos daquela origem.
    2. Sessões armazenadas em áreas comuns (BD ou memória partilhada).



### **11. Ferramentas de Balanceamento**
- **NGINX:** Ferramenta popular para balanceamento.
  - Código de exemplo para ativar um balanceador.
  

![NGINX](https://github.com/user-attachments/assets/babdd10d-7349-4578-bc3e-abc63547b186)


### **12. Ferramentas para Medir Tempo de Resposta**
1. **O que medir:**
   - Tempo de carregamento.
   - Recursos carregados desnecessariamente.


















---

# 16. Testes a Aplicações Web

### **1. Contexto**
1. **Natureza dos erros em aplicações web:**
   - **Ambiente específico:** Alguns erros ocorrem apenas em determinados browsers ou configurações.
     - **Exemplo:** Um botão pode não funcionar no Safari, mas funcionar no Chrome.
   - **Difícil reprodução:** Erros dinâmicos ou dependentes de tempo tornam-se desafiantes para isolar.
   - **Causa incerta:** Problemas podem derivar do código, do servidor, da rede ou do browser.



### **2. Testes durante o Desenvolvimento**
1. **Verificação de bugs e correção:**
   - Tipos de testes:
     - **Unitários:** Testam funções específicas.
       - **Exemplo:** Validar uma função que soma dois números.
     - **Integração:** Verificam interações entre módulos.
       - **Exemplo:** Comunicação entre frontend e backend.
     - **Sistémicos:** Testam a aplicação como um todo.
       - **Exemplo:** Realizar um pedido e verificar se o produto é enviado.
     - **Aceitação:** Determinam se o software atende às exigências do cliente.
       - **Exemplo:** Garantir conformidade com leis de privacidade.



### **3. Testes Pré-Release e Pós-Release**
1. **Tipos de testes importantes:**
   - Funcionais, Usabilidade, Segurança, Carga, Compatibilidade, e Acessibilidade.
   - **Exemplo:** Testar como a aplicação lida com 1.000 utilizadores simultâneos.



### **4. Testes Funcionais**
1. **Aspectos verificados:**
   - Links quebrados, formulários, cookies, conformidade HTML/CSS.
   - **Exemplo:** Testar o que acontece se um cookie essencial for apagado.


### **5: Testes de Usabilidade**
1. **Facilidade de uso e design:**
   - Aspetos como navegação clara, design consistente, e acessibilidade em diferentes browsers.
   - **Exemplo:** Um grupo de utilizadores testa a navegação de um site para reservas de voos.



### **6: Testes de Segurança**
1. **Objetivos principais:**
   - Bloquear acessos não autorizados e testar sessões após logout.
   - **Exemplo:** Testar se, após logout, o utilizador consegue aceder a dados protegidos.



### **7. Testes de Carga e Desempenho**
1. **Validar desempenho em situações de stress:**
   - Identificar limites de carga e tempos de resposta.
   - **Exemplo:** Usar **JMeter** para simular 10.000 pedidos por segundo.



### **8. Testes de Compatibilidade**
1. **Validação em diferentes browsers e sistemas operativos:**
   - **Exemplo:** Garantir que o site funciona no Windows, Mac, e Linux.



### **9: Testes de Acessibilidade**
1. **Inclusão de utilizadores com limitações:**
   - Conformidade com normas WCAG, testes com leitores de ecrã, ajustes de alto contraste.



### **10. Automatização de Testes**
1. **Benefícios:**
   - Redução de esforço manual, agendamento de execuções, e distribuição de tarefas.
   - Ferramentas: **Katalon**, **Selenium**.
     - **Exemplo:** Automatizar testes de login em um e-commerce.



### **11. Selenium**
1. **Automatização detalhada:**
   - Simula interações do utilizador em diferentes browsers.
   - **Exemplo de código:**
     - Login automatizado num site:
       ```java
       WebElement loginField = driver.findElement(By.id("loginField"));
       loginField.sendKeys("user");
       WebElement passwordField = driver.findElement(By.id("password"));
       passwordField.sendKeys("pass");
       driver.findElement(By.id("submit")).click();
       ```



### **12 Monitorização**
1. **Verificação contínua do sistema:**
   - Detetar falhas em tempo real e enviar alertas.
   - Ferramentas: **Pingdom**, **Site24x7**, **Nagios**.























# 17. Desenvolvimento full-stack e o framework vaadin


### **1. Desenvolvimento Full-Stack**
1. **O que é desenvolvimento full-stack?**
   - Inclui tanto o **front-end** (interface com o utilizador) quanto o **back-end** (servidor, base de dados, e lógica de negócios).

2. **Tecnologias comuns:**
   - **Front-End:**
     - Linguagens: HTML, CSS, JavaScript.
     - Frameworks: React, Angular, Vue.js.
     - Ferramentas: Bootstrap, Tailwind CSS, Webpack.
   - **Back-End:**
     - Linguagens: Java, Node.js, Python, Ruby, PHP.
     - Frameworks: Spring, Express, Django, Flask, Ruby on Rails.
     - APIs RESTful.
   - **Full-Stack:**
     - Combinações populares: MERN (MongoDB, Express, React, Node.js) e MEAN (Angular no lugar de React).
     - Frameworks abrangentes como **Vaadin** (Java) e **Meteor** (JavaScript).

3. **Exemplo:**
   - Um desenvolvedor full-stack pode criar uma aplicação e-commerce completa:
     - Front-end: React para o catálogo de produtos.
     - Back-end: Node.js para gerir pedidos e comunicações com uma base de dados MongoDB.



### **2. Vaadin: O que é?**
1. **Descrição:**
   - Framework **Java** para desenvolvimento de aplicações web completas (front-end e back-end).
   - Inclui uma **grande biblioteca de componentes UI** para interfaces ricas.
   - Desenvolvimento rápido com **100% Java**, mas permite personalização usando CSS, HTML ou JavaScript.

2. **Características:**
   - **Open-source**: Base gratuita, mas ferramentas adicionais podem não ser gratuitas.
   - **Colaborativo**: Suporta ferramentas para desenvolvimento em equipa.
   - Oferece **componentes UI complexos** como tabelas interativas, gráficos e formulários.

3. **Requisitos:**
   - Necessário **JDK 17** ou superior.

4. **Exemplo:**
   - Um desenvolvedor pode criar um dashboard administrativo com tabelas dinâmicas e gráficos apenas com Java.




### **3. Vaadin: Funcionamento**
1. **Arquitetura full-stack com Java:**
   - Componentes UI no navegador são representados no servidor.
   - Comunicação browser-servidor é gerida pelo próprio framework.

2. **Componentes chave:**
   - **Lógica**: Pode ser desenvolvida com Spring, Context Dependency Injection (CDI) ou Java puro.
   - **Views**:
     - Elementos UI descritos com Java.
     - Personalizáveis com templates HTML e estilos CSS.

3. **Exemplo de funcionamento:**
   - Um botão num formulário no navegador pode disparar um evento que será tratado no servidor via Java, como validar e guardar dados no banco.



### **4: Vaadin: Organização**
1. **Views:**
   - Uma aplicação consiste em uma ou mais **views**:
     - **Encaixadas:** Uma view principal pode conter sub-views (ex.: dashboard com menus).
     - **Lado a lado:** Views acessíveis através de navegação.

2. **Composição:**
   - Cada view é composta por **componentes reutilizáveis** (botões, tabelas, etc.).
   - Exemplos de views específicas:
     - Login, logout, páginas de entrada personalizadas.

3. **Eventos:**
   - O framework gere eventos do lado do cliente e os envia para o servidor.
   - Handlers em Java respondem a eventos, como cliques de botões ou submissões de formulários.


### **5. Comparação com Outras Soluções**
1. **Pontos fortes do Vaadin:**
   - Integração completa (front-end e back-end).
   - Redução da necessidade de escrever código JavaScript ou HTML.
   - Forte suporte para aplicações empresariais.

2. **Comparações comuns:**
   - Com frameworks front-end (React, Angular):
     - Vaadin não requer um back-end separado ou configuração de API.
   - Com soluções full-stack (Meteor, MERN):
     - Vaadin é mais focado em Java e geralmente mais adequado para aplicações empresariais robustas.




































