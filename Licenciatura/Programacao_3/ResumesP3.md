# 02. Paradigmas de Programação Avançados - prolog

### Introdução à Programação em Lógica

Programação em lógica baseia-se na ideia de definir uma solução para um problema abstrato, expressando relações e condições. Em linguagens como Prolog, uma **regra** é expressa no formato:

```prolog
conclusao :- condicao1, condicao2, ..., condicaoN.
```

Aqui, `:-` representa "se" e a vírgula representa o operador "e". Se a regra não possui condições (ou corpo), é chamada de **fato**. Por exemplo:

```prolog
chove.
estou_na_rua.
```

O objetivo dessa programação é **demonstrar afirmações**, com base nos fatos e regras definidas.

### Sintaxe e Componentes Básicos em Prolog

Em Prolog, são utilizados alguns operadores fundamentais:
- **"se"** é representado por `:-`
- **"e"** é representado por `,`
- **"ou"** é representado por `;` (uso não recomendado)
- **"não"** é representado por `\+` (uso ainda mais cauteloso)

As **cláusulas** são compostas por:
- **Cabeça**: a conclusão (ou literal) que a cláusula descreve.
- **Corpo**: conjunto de condições necessárias para que a cabeça seja verdadeira.

#### Exemplo de Regras e Fatos em Prolog
```prolog
molha_se :- chove, estou_na_rua.
molha_se :- estou_na_banheira.
```

### Predicados e Variáveis

Um **predicado** é definido pelo mesmo functor (nome do predicado) e aridade (número de argumentos). Em Prolog, um predicado é identificado como `nome/aridade`. Por exemplo:
```prolog
progenitor(francisco, tomas).
progenitor(ana, tomas).
```

Para definir que "todos os humanos são mortais", usamos variáveis lógicas:
```prolog
mortal(X) :- humano(X).
```
Aqui, `X` é uma variável que representa qualquer instância de "humano".

### Estrutura de Termos e Tipos de Dados

Em Prolog, **termos** representam valores, que podem ser:
- **Constantes**: números (inteiro ou em vírgula flutuante) ou átomos (expresso entre *'plicas'*, se não tiver caracteres estranhos pode-se omitir as plicas, não deve começar com maiúscula).
- **Termos compostos**: termos com um functor e subtermos.
- **Variáveis**: identificadas por letras maiúsculas ou `_`.

Exemplos:
```prolog
123, -1, 3.14      % Números
'isto_eh_um_atomo' % Átomos
par(1, 2)          % Termo composto
```

### Operações com Predicados

1. **Predicados básicos**: Coleções de cláusulas para descrever relações. Exemplo:
   ```prolog
   progenitor(francisco, tomas).
   homem(francisco).
   mulher(ana).
   ```

2. **Predicados derivados**: criados a partir de outros predicados. Por exemplo, `pai/2` define um pai a partir de `progenitor` e `homem`:
   ```prolog
   pai(X, Y) :- progenitor(X, Y), homem(X).
   ```

3. **União e Diferenciação**: Usando `\+` para afirmar a diferença entre termos.
   ```prolog
   irmao(A, B) :- pai(X, A), pai(X, B), mae(Y, A), mae(Y, B), \+ id(A, B).
   mulher(X) :- \+ homem(X).
   ```

### Listas e Estruturas de Dados

Em Prolog, listas são definidas com `[]` para listas vazias e `[Head | Tail]` para listas com elementos. Funções para listas incluem `member/2`, que verifica se um elemento pertence a uma lista:
```prolog
member(X, [1, 2, 3]).
```

![lista](https://github.com/user-attachments/assets/c2192940-6b1e-429d-94ee-a0bceb91045e)


### Relações Recursivas e Ancestralidade

Para definir uma relação recursiva como **ancestralidade**, o conceito é aplicado da seguinte forma:
```prolog
antepassado(A, B) :- progenitor(A, B).
antepassado(A, B) :- progenitor(A, X), antepassado(X, B).
```

Essa definição utiliza a recursão para estabelecer relações de parentesco múltiplas, como avô, bisavô e assim por diante.

### Fechos Transitivos e Ciclos

Para representar relações bidirecionais ou evitar ciclos:
1. **Predicado bidirecional**:
   ```prolog
   a(X, Y) :- e(X, Y).
   a(X, Y) :- e(Y, X).
   ```
2. **Evitar ciclos**: Usa-se um argumento auxiliar (lista) para rastrear o caminho percorrido e evitar visitas repetidas.



---













# 03. Paradigmas de Programação Avançados - Recursão, Numerais

### 1. Repetição e Recursão

Em Prolog, as repetições são alcançadas através de recursão, e isso envolve:
- **Casos base**: definem onde a recursão deve parar.
- **Passos recursivos**: definem como a solução deve avançar.

Ao contrário de linguagens procedimentais, onde `x = x + 1` atualiza o estado, Prolog evita essas alterações, mantendo a imutabilidade dos valores durante a execução.

### 2. Numerais de Peano

Prolog pode representar números usando **numerais de Peano**:
- `z` representa o zero.
- `s(X)` representa o sucessor de `X`.

Exemplo de definição:
```prolog
num(z).                  % Define o zero
num(s(X)) :- num(X).     % Define o sucessor
```

Consultas:
```prolog
?- num(z).               % Retorna yes
?- num(s(s(z))).         % Retorna yes, representa 2 em Peano
?- num(0).               % Retorna no, pois 0 não é um numeral Peano
```

### 3. Comparações com Numerais

Para definir operações de comparação, como menor ou igual (`≤`), usamos recursão:
```prolog
le(z, _).                % Zero é menor ou igual a qualquer numeral
le(s(A), s(B)) :- le(A, B). % A+1 ≤ B+1 se A ≤ B
```

Exemplo de consulta:
```prolog
?- le(z, s(s(z))).       % Retorna yes, pois z é menor ou igual a 2
```

### **4. Aritmética com Numerais**

### Soma com Numerais de Peano

A **soma** é uma operação básica, definida de maneira recursiva em Prolog. No predicado `soma/3`, queremos que o terceiro argumento seja o resultado da soma dos dois primeiros:
- `soma(A, B, X)` significa que `X` é a soma de `A` e `B`.

#### Implementação de `soma/3`

```prolog
soma(z, X, X) :- num(X).           % Caso Base: 0 + X = X
soma(s(A), B, s(C)) :- soma(A, B, C). % Passo Recursivo: (A+1) + B = (A + B) + 1
```

#### Explicação Passo a Passo
- **Caso Base**: `soma(z, X, X)`. A soma de zero (`z`) com qualquer número `X` é o próprio `X`.
- **Passo Recursivo**: `soma(s(A), B, s(C))`.
  - Definimos `soma(s(A), B, s(C))` para representar `(A + 1) + B = (A + B) + 1`.
  - Neste caso, somamos `A` com `B` recursivamente para obter `C`, e o resultado final será `s(C)` (ou seja, incrementado em 1).

#### Exemplo de Consulta
1. **Consulta Simples**:
   ```prolog
   ?- soma(s(z), s(s(z)), X).
   % Calcula 1 + 2 em notação de Peano.
   % Resultado: X = s(s(s(z))), representando 3 em notação de Peano.
   ```

2. **Consulta com Variável Desconhecida**:
   ```prolog
   ?- soma(s(z), X, s(s(s(z)))).
   % Aqui, queremos encontrar X tal que 1 + X = 3.
   % Resultado: X = s(s(z)), que representa 2.
   ```

3. **Consulta com Soma Indefinida**:
   ```prolog
   ?- soma(X, Y, s(s(s(z)))).
   % Queremos descobrir combinações de X e Y que somam 3.
   % Resultados possíveis: 
   % X = z, Y = s(s(s(z)));
   % X = s(z), Y = s(s(z));
   % X = s(s(z)), Y = s(z);
   % X = s(s(s(z))), Y = z.
   ```


### **5. Subtração usando Soma**

### Subtração com Numerais de Peano

A **subtração** em Prolog é definida usando a soma. Para calcular `X = A - B`, podemos reformular a operação como `X + B = A`, o que significa que `X` somado a `B` deve resultar em `A`. Assim, a subtração é realizada ao "reverter" a operação de soma.

#### Implementação de `sub/3`

```prolog
sub(A, B, X) :- soma(X, B, A).  % Subtração definida usando soma: X + B = A
```

Neste predicado:
- `sub(A, B, X)` verifica se existe algum `X` tal que `X + B` resulta em `A`. Se isso for verdade, `X` é o resultado da subtração `A - B`.

#### Explicação Passo a Passo
- A operação `sub(A, B, X)` funciona chamando o predicado `soma/3` para encontrar um valor `X` que, somado a `B`, seja igual a `A`.

#### Exemplo de Consulta
1. **Consulta Simples**:
   ```prolog
   ?- sub(s(s(s(z))), s(z), X).
   % Calcula 3 - 1 usando notação de Peano.
   % Resultado: X = s(s(z)), que representa 2.
   ```

2. **Consulta para Verificar Resto Zero**:
   ```prolog
   ?- sub(s(s(z)), s(s(z)), X).
   % Calcula 2 - 2.
   % Resultado: X = z, representando 0.
   ```

3. **Consulta com Variável Desconhecida**:
   ```prolog
   ?- sub(s(s(s(z))), X, s(z)).
   % Queremos encontrar X tal que 3 - X = 1.
   % Resultado: X = s(s(z)), ou seja, 2.
   ```

### **6. Multiplicação e Divisão**

### Multiplicação com Numerais de Peano

Na multiplicação de numerais Peano, utilizamos o conceito de **repetição de somas**. O predicado `mult/3` calcula a multiplicação entre dois numerais:
- `mult(A, B, X)` significa que `X` é o produto de `A` e `B`.

A multiplicação é implementada com as seguintes regras:
1. **Caso Base**: Multiplicar qualquer número por zero (`z`) resulta em zero.
2. **Passo Recursivo**: Multiplicar `A` por `B` é o mesmo que somar `B` com o produto de `A - 1` por `B`.

#### Implementação de `mult/3`

```prolog
mult(z, _, z).  % Caso Base: qualquer número multiplicado por zero é zero.
mult(s(A), B, X) :-
    mult(A, B, Y),  % Passo Recursivo: multiplica A-1 com B, guardando o resultado em Y.
    soma(B, Y, X).  % Soma B com Y (produto anterior) para obter o produto final X.
```
**Ex:** 
   - 3(A+1) * 2(B) = 6(X)
     - 2(A) * 2(B) = 4(Y)
     - 2(B) + 4(Y) = 6(X)

#### Explicação Passo a Passo
- **Caso Base**: `mult(z, _, z)`. Quando o primeiro argumento é zero (`z`), o resultado é zero, independentemente do segundo argumento.
  
- **Passo Recursivo**: `mult(s(A), B, X) :- mult(A, B, Y), soma(B, Y, X)`.
  - Multiplicamos `A` por `B` ao chamar `mult(A, B, Y)`, onde `Y` armazena o produto intermediário.
  - Em seguida, somamos `B` a esse produto `Y` usando o predicado `soma/3`, para obter o resultado `X`.

##### Exemplo de Consulta
```prolog
?- mult(s(s(z)), s(s(z)), X).
% Aqui estamos a calcular 2 * 2 usando a notação de Peano.
% O resultado é X = s(s(s(s(z)))), que representa 4 em notação de Peano.
```

### Divisão com Numerais de Peano

Para a divisão de numerais em Prolog, usamos a definição:
- `div(A, B, X)` significa que `X` é o quociente da divisão inteira de `A` por `B` (sem resto).
  
A divisão é implementada declarativamente da seguinte maneira:
1. `A / B = X` se e somente se `A` for igual ao produto de `X` e `B`.
  
#### Implementação de `div/3`

```prolog
div(A, B, X) :-
    mult(X, B, A).  % O quociente X é tal que X * B = A.
```
**Ex:** 
   - 4(A) / 2(B) = 2(X)
     - 2(X) * 2(B) = 4(A)
     

Neste predicado:
- `mult(X, B, A)` verifica se existe algum `X` que multiplicado por `B` resulte em `A`. Se isso for verdade, `X` é o quociente.

##### Exemplo de Consulta
```prolog
?- div(s(s(s(s(z)))), s(s(z)), Q).
% Aqui estamos a calcular 4 / 2 em notação de Peano.
% O resultado é Q = s(s(z)), que representa 2, pois 4 / 2 = 2.
```

### Divisão com Resto

Para realizar uma divisão com resto, usamos o predicado `div/4`:
- `div(A, B, Q, R)` significa que `Q` é o quociente e `R` é o resto da divisão de `A` por `B`.

#### Implementação de `div/4`

```prolog
div(A, B, Q, R) :-
    mult(B, Q, X),      % Calcula X = Q * B.
    soma(X, R, A),      % A é a soma de X com o resto R, ou seja, A = Q*B + R.
    lt(R, B).           % Garante que o resto R é menor que B.
```
**Ex:**
 - 5(A) / 2(B) = 2(Q) 1(R)  
   - 2(B) * 2(Q) = 4(X)
   - 4(X) + 1(R) = 5(A)
   -  1(R) < 2(B)

#### Explicação Passo a Passo
- **Passo 1**: `mult(B, Q, X)` calcula `X = Q * B`, o produto de `Q` e `B`.
- **Passo 2**: `soma(X, R, A)` verifica se `A` pode ser escrito como `Q * B + R`.
- **Passo 3**: `lt(R, B)` assegura que o resto `R` é menor que o divisor `B`.

##### Exemplo de Consulta
```prolog
?- div(s(s(s(s(s(z))))), s(s(z)), Q, R).
% Aqui estamos a calcular 5 / 2, buscando o quociente e o resto.
% O resultado será Q = s(s(z)) e R = s(z), representando 2 como quociente e 1 como resto.
```


### 7. Conversão entre Numerais e Inteiros

Para converter numerais de Peano para inteiros:
```prolog
num(z, 0).                    % Zero é 0
num(s(X), SY) :- num(X, Y), SY is Y + 1. % Define o sucessor com incremento
```

Consulta de exemplo:
```prolog
?- num(s(s(s(z))), Y).       % Resultado: Y = 3, convertendo s(s(s(z))) para 3
```

### 8. Operador `is/2`

O predicado `is/2` permite avaliar expressões aritméticas:
```prolog
?- X is 2 + 3 * 4.           % Resultado: X = 14
?- 4 is 2 + 2.               % Retorna yes, pois 4 é igual a 2 + 2
```




---

















# 04. Paradigmas de Programação Avançados - Semântica

### Semântica e Unificação em Programas Lógicos

Um **programa em lógica** consiste em uma coleção de **cláusulas** que descrevem uma série de **predicados**. Cada cláusula é composta por:
- **Cabeça**: um literal com o funtor principal, que identifica o predicado.
- **Corpo**: uma sequência de literais ou condições (conjunções com `,` e disjunções com `;`).

Exemplo de cláusula:
```prolog
pai(X, Y) :- progenitor(X, Y), homem(X).
```
Aqui, `pai/2` tem a cabeça `pai(X, Y)` e o corpo `progenitor(X, Y), homem(X)`.

### Unificação

A **unificação** é o processo pelo qual o Prolog verifica se dois termos podem ser tornados idênticos através de substituições. Se existir uma substituição que permita que ambos os termos fiquem iguais, eles são considerados **unificáveis**.

#### Algoritmo de Unificação (MGU - Unificador Mais Geral)
1. Se um dos termos for uma variável, ele é unificado com o outro termo.
2. Se ambos são compostos, eles devem ter o mesmo funtor e aridade (número de subtermos).
3. Cada subtermo é unificado recursivamente.
4. A substituição resultante é o **unificador mais geral**.

Exemplo de consulta de unificação:
```prolog
?- X = Y.
% Resultado: X = Y.
```

### Semântica Operacional

A **semântica operacional** define como um interpretador Prolog resolve um objetivo (goal):
1. **Top-Down**: Prolog trabalha de forma descendente, partindo do objetivo.
2. **Unificação**: O interpretador busca uma cláusula cuja cabeça unifique com o objetivo.
3. **Substituição Recursiva**: Os subobjetivos do corpo da cláusula substituem o objetivo atual até que todos sejam resolvidos.

Exemplo:
```prolog
?- pai(X, Y).
```
Aqui, Prolog tenta unificar `pai(X, Y)` com uma definição existente de `pai` e, em seguida, resolve os subobjetivos.

### Falhas e Backtracking

Se uma cláusula não unifica com o objetivo, o Prolog realiza o **backtracking**:
1. Prolog desfaz substituições até encontrar uma cláusula alternativa para tentar novamente.
2. Esse processo continua até que todas as alternativas sejam exploradas ou o objetivo seja provado.

### Controle com o `Cut` (`!`)

O **cut** (`!`) é um operador de controle em Prolog que:
1. Marca um ponto após o qual Prolog deve **descartar alternativas**.
2. Evita o backtracking após a execução bem-sucedida de uma cláusula.

#### Exemplo Sem Cut
Sem `!`, o Prolog explorará todas as alternativas:
```prolog
p(X, Y) :- q(X), r(X, Y).
p(z, z).

q(a). q(b).
r(a, a0). r(a, a1).
r(b, b0). r(b, b1).
```
Consulta:
```prolog
?- p(X, Y).
% Resultados possíveis para (X, Y): (a, a0), (a, a1), (b, b0), (b, b1), (z, z).
```

#### Exemplo Com Cut
Com `!`, podemos restringir a exploração de alternativas:
```prolog
p(X, Y) :- q(X), r(X, Y), !.
p(z, z).

?- p(X, Y).
% Resultado único: (X, Y) = (a, a0).
```

Aqui, `!` impede Prolog de explorar alternativas após encontrar a primeira solução.

#### Exemplo Prático do Cut
```prolog
comenta(N) :- N < 8, !, write('chumbaste').
comenta(N) :- N > 16, !, write('parabens').
comenta(N) :- N > 10, !, write('passaste').
comenta(N) :- write('vais_a_oral').
```
Consulta:
```prolog
?- comenta(9).
% Resultado: 'chumbaste'.
```
Neste exemplo, ao encontrar a condição `N < 8`, o Prolog pára e não avalia as demais cláusulas.

### Predicados Built-in

Prolog inclui vários **predicados built-in** úteis, como:
- `call/1`: permite chamar um objetivo dinamicamente.
  ```prolog
  ?- call(pai(X, Y)).
  ```
- `=/2`: verifica se dois termos são unificáveis.
  ```prolog
  ?- X = Y.
  ```
- `\+/1`: negação por falha, `\+ G` sucede se `G` falhar.
  ```prolog
  ?- \+ (X = Y).
  ```

Essas funcionalidades ampliam o controle sobre a execução, permitindo operações dinâmicas e tratamento de falhas em lógica.




---















# 05. Paradigmas de Programação Avançados - Listas, Última chamada, Debugger

![fazerVSnaoFazer](https://github.com/user-attachments/assets/605695b9-867b-4934-a2fb-e5085332fcc5)



### Recursão Terminal

A recursão terminal em Prolog é uma técnica que permite tornar uma função recursiva mais eficiente, evitando o consumo de memória adicional. Em vez de retornar à chamada anterior após resolver a recursão, o último passo da função é a própria chamada recursiva. Isso permite ao sistema "despejar" as chamadas intermediárias, otimizando o processo.

**Exemplo:** Cálculo do fatorial com recursão terminal

Neste exemplo, utilizamos um acumulador (`FI`) que armazena o valor parcial do cálculo, passando-o até a chamada final.

```prolog
% Predicado principal: chama o predicado auxiliar com o acumulador inicializado em 1.
fact(N, F) :- fact(N, 1, F).

% Caso base: quando N é 0, o resultado final F é o valor do acumulador FI.
fact(0, F, F).

% Caso recursivo: multiplica N pelo acumulador FI, e chama recursivamente com N-1.
fact(N, FI, FO) :-
    N > 0,
    N1 is N - 1,         % Decrementa N
    FX is N * FI,        % Calcula o novo valor do acumulador
    fact(N1, FX, FO).    % Chamada recursiva com o valor atualizado
```

**Consulta Exemplo:**

Para calcular o fatorial de 5, podemos usar a consulta abaixo:

```prolog
| ?- fact(5, F).
F = 120.
```

Este exemplo retorna `F = 120`, indicando que o fatorial de 5 é 120.



### Manipulação de Listas

Em Prolog, listas são estruturas compostas por uma **cabeça** (o primeiro elemento) e uma **cauda** (o restante da lista). Podem ser representadas de várias formas:

1. `.(Cabeça, Cauda)`: usa explicitamente o functor `.`.
2. `[Cabeça | Cauda]`: notação mais comum e simplificada.
3. `[Elem1, Elem2, Elem3]`: sintaxe simplificada para listas inteiras.

**Definição de uma lista em Prolog:**

```prolog
% Caso base: uma lista vazia é uma lista.
lista([]).

% Caso recursivo: uma lista com uma cabeça e cauda é uma lista se a cauda também for uma lista.
lista([_|L]) :- lista(L).
```


**Consulta Exemplo:**

Para verificar se `[1,2,3]` é uma lista, utilizamos a consulta:

```prolog
| ?- lista([1, 2, 3]).
yes.
```

Este resultado confirma que `[1,2,3]` é reconhecida como uma lista de acordo com a definição do predicado `lista/1`.


### Operações sobre Listas

### 1. Prefixo de uma Lista
Um prefixo de uma lista é qualquer sequência de elementos que inicia a lista original.

**Exemplo:** Verificação de prefixo

```prolog
% Uma lista vazia é prefixo de qualquer lista.
prefixo([], _).

% Caso recursivo: se a cabeça de A é igual à cabeça de B, então o prefixo de A deve ser prefixo da cauda de B.
prefixo([X|A], [X|B]) :- prefixo(A, B).
```

**Consulta Exemplo:**

Para verificar se `[1, 2]` é prefixo de `[1, 2, 3]`, usamos:

```prolog
| ?- prefixo([1, 2], [1, 2, 3]).
yes.
```

Como `[1, 2]` realmente é o prefixo de `[1, 2, 3]`, a consulta retorna `yes`.



### 2. Sufixo de uma Lista
Um sufixo de uma lista é uma sequência de elementos que finaliza a lista original.

**Exemplo:** Verificação de sufixo

```prolog
% Qualquer lista é sufixo dela mesma.
sufixo(A, A).

% Caso recursivo: A é sufixo de B se A for sufixo da cauda de B.
sufixo(A, [_|B]) :- sufixo(A, B).
```

**Consulta Exemplo:**

Para verificar se `[2, 3]` é sufixo de `[1, 2, 3]`, fazemos a consulta:

```prolog
| ?- sufixo([2, 3], [1, 2, 3]).
yes.
```

O retorno `yes` confirma que `[2, 3]` é o sufixo de `[1, 2, 3]`.



#### 3. Concatenação de Listas
A operação de concatenação junta duas listas em uma nova lista.

**Exemplo:** Concatenar duas listas

```prolog
% Caso base: concatenar uma lista vazia com L resulta em L.
catena([], L, L).

% Caso recursivo: se a lista a ser concatenada começa com X, o resultado também começará com X.
catena([X|Xs], L, [X|Y]) :- catena(Xs, L, Y).
```

**Consulta Exemplo:**

Para concatenar `[1, 2]` com `[3, 4]` e obter uma nova lista `X`, usamos:

```prolog
| ?- catena([1, 2], [3, 4], X).
X = [1, 2, 3, 4].
```

Aqui, `X = [1, 2, 3, 4]` mostra o resultado da concatenação.



#### 4. Inversão de Lista (naïve-reverse)
Este método inverte uma lista. Embora simples, ele não é eficiente para listas grandes.

```prolog
% Caso base: a inversão de uma lista vazia é a própria lista vazia.
nrev([], []).

% Caso recursivo: inverte a cauda da lista e depois concatena o primeiro elemento no final.
nrev([X|A], B) :-
    nrev(A, AR),         % Chamada recursiva para inverter a cauda
    catena(AR, [X], B).  % Concatena o elemento X ao final da lista invertida
```


**Consulta Exemplo:**

Para inverter a lista `[1, 2, 3]`, podemos fazer a seguinte consulta:

```prolog
| ?- nrev([1, 2, 3], X).
X = [3, 2, 1].
```

O resultado `X = [3, 2, 1]` indica que a lista foi invertida corretamente.


### Ordenação

Prolog permite ordenar listas utilizando métodos recursivos. Um dos métodos apresentados é o **quicksort**, onde um pivô divide a lista em duas sublistas de elementos menores e maiores, que são recursivamente ordenadas.

**Exemplo:** Quicksort

```prolog
% Predicado principal de ordenação rápida.
qsort(L, S) :- qsort(L, [], S).

% Caso base: uma lista vazia é ordenada.
qsort([], L, L).

% Caso recursivo: escolhe um pivô (primeiro elemento) e divide a lista em duas sublistas.
qsort([X|Xs], L0, L) :-
    particao(Xs, X, MEN, MAI),  % Divide em menores e maiores que o pivô
    qsort(MAI, L0, L1),         % Ordena os maiores
    qsort(MEN, [X|L1], L).      % Ordena os menores e concatena com o pivô
```

**Particionamento da lista:** O predicado `particao/4` divide a lista conforme o pivô.

```prolog
% Caso base: partição de uma lista vazia resulta em duas listas vazias.
particao([], _, [], []).

% Caso recursivo 1: se o elemento X é menor ou igual ao pivô Y, ele vai para a lista MEN.
particao([X|L], Y, [X|L1], L2) :-
    X =< Y, !,
    particao(L, Y, L1, L2).

% Caso recursivo 2: se o elemento X é maior que o pivô Y, ele vai para a lista MAI.
particao([X|L], Y, L1, [X|L2]) :-
    particao(L, Y, L1, L2).
```
**Consulta Exemplo:**

Para ordenar a lista `[3, 1, 4, 1, 5, 9, 2, 6]` usando quicksort:

```prolog
| ?- qsort([3, 1, 4, 1, 5, 9, 2, 6], X).
X = [1, 1, 2, 3, 4, 5, 6, 9].
```

O resultado `X = [1, 1, 2, 3, 4, 5, 6, 9]` indica que a lista foi ordenada com sucesso.



---





# CONFIRMAR A PARTIR DAQUI

# 06. Paradigmas de Programação Avançados - Utilitários, Strings, Base de Dados, I/O





### Aritmética

Prolog permite operações aritméticas através do predicado `is/2`, que avalia expressões e unifica o resultado com uma variável.

**Exemplo de uso do predicado `is/2`:**

```prolog
% Avaliação de uma expressão
| ?- X is 3 + 5.
X = 8.

% Comparação direta de valores
| ?- 8 is 3 + 5.
yes.  % A comparação é verdadeira

% Exemplo de erro: tentativas de auto-atribuição
| ?- N is N + 1.
false. % Falha, pois Prolog não permite auto-atribuição
```

**Exemplo de cálculo do maior divisor comum (MDC):**

```prolog
% Caso base: o MDC de um número e 0 é o próprio número
mdc(I, 0, I).

% Caso recursivo: calcula o MDC usando o algoritmo de Euclides
mdc(I, J, MDC) :-
    J > 0,
    R is I mod J,     % Calcula o resto da divisão
    mdc(J, R, MDC).   % Chamada recursiva
```



### Manipulação de Termos

Prolog oferece predicados para identificar o tipo de termos e manipular a estrutura dos mesmos.

- `atom/1`: verifica se o termo é um átomo.
- `integer/1`, `float/1`: verifica se o termo é um número inteiro ou real.
- `functor/3`: extrai o functor e a aridade de um termo.

**Exemplo de uso do `functor/3`:**

```prolog
| ?- functor(nome(a,b), F, A).
A = 2,  % Aridade é 2
F = nome.  % Functor é "nome"

% Criar um termo "nome" com dois argumentos
| ?- functor(T, nome, 2).
T = nome(_, _).
```


### Strings e Átomos

Prolog trata strings como listas de inteiros correspondentes aos códigos ASCII dos caracteres. Para manipular strings, usamos listas e funções para conversão, como `name/2`.

**Exemplo de uso de `name/2`:**

```prolog
| ?- name(ola, X).
X = [111, 108, 97].  % Representação ASCII para "ola"

% Conversão de uma lista de códigos para um átomo
| ?- X = [120, 112, 116, 111], name(Y, X).
X = [120, 112, 116, 111],
Y = xpto.
```


### Entrada e Saída (I/O)

Em Prolog, as operações de I/O utilizam predicados como `write/1`, `read/1`, `get/1`, e `put/1`.

**Exemplo de leitura e escrita:**

```prolog
% Escreve "Olá Mundo" no output
| ?- write('Olá Mundo'), nl.

% Lê um termo e o escreve
| ?- read(X), write(X).
```

**Exemplo de leitura de caracteres:**

```prolog
| ?- get0(X).  % Lê o código do próximo caractere
X = 97.  % Supondo que o próximo caractere era 'a'
```


### Base de Dados

Prolog permite manipular uma base de dados dinâmica utilizando `asserta/1`, `assertz/1`, e `retract/1` para adicionar e remover cláusulas.

**Exemplo de adição de cláusulas:**

```prolog
% Adiciona o fato "nome(evora, 'Eborae')"
| ?- assertz(nome(evora, 'Eborae')).

% Consulta o fato
| ?- nome(evora, X).
X = 'Eborae'.
```

**Exemplo de remoção de cláusulas:**

```prolog
% Remove o fato "nome(evora, 'Eborae')"
| ?- retract(nome(evora, 'Eborae')).

% Tentativa de consulta após remoção
| ?- nome(evora, X).
false.  % Fato não encontrado
```



### Meta-interpretadores

Um meta-interpretador permite que Prolog execute e interprete cláusulas dinamicamente.

**Exemplo simples de meta-interpretador:**

```prolog
% Meta-interpretador que aceita um goal e o executa
interp(G) :- G.

% Usando interp/1
| ?- interp(write('Meta-interpretador em ação!')), nl.
Meta-interpretador em ação!
```

---














# 07. Paradigmas de Programação Avançados - CAML. Programação Funcional


### Introdução ao OCaml

OCaml é uma linguagem de programação funcional, onde funções são valores de primeira classe e podem ser tratadas como variáveis. Vamos começar com um exemplo simples no interpretador OCaml.

**Exemplo Básico de Uso do Interpretador:**

```ocaml
# 2 + 2;;
- : int = 4
```

- `2 + 2` é uma expressão que OCaml avalia e retorna o valor `4`.
- `- : int = 4` indica que o resultado é do tipo `int` (inteiro), e o valor é `4`.



### Definindo Variáveis

Em OCaml, o operador `let` é usado para associar um valor a um nome. A variável definida com `let` é imutável, ou seja, seu valor não pode ser alterado depois de definido.

**Exemplo:**

```ocaml
# let a = 1;;
val a : int = 1
# let b = a + 1;;
val b : int = 2
```

- `let a = 1;;` define uma variável `a` com o valor `1`. OCaml infere que `a` é um `int` (inteiro).
- `let b = a + 1;;` cria uma nova variável `b`, somando `1` ao valor de `a`. O valor final de `b` é `2`.



### Tipos Básicos

OCaml possui tipos fundamentais para representar diferentes tipos de dados, como `int` para inteiros, `bool` para booleanos, `float` para números de ponto flutuante, e `string` para cadeias de caracteres.

**Exemplo de Tipo Float:**

```ocaml
# let pi = 3.1415;;
val pi : float = 3.1415
```

- `let pi = 3.1415;;` cria uma variável `pi` do tipo `float`, com o valor `3.1415`.



### Estruturas Condicionais

A estrutura condicional `if-then-else` é usada para expressões condicionais. Note que `expr1` e `expr2` devem ter o mesmo tipo para que o código seja válido.

**Exemplo: Verificar se uma Pessoa Pode Votar**

```ocaml
# let idade = 19;;
val idade : int = 19
# if idade < 18 then "não vota" else "vota";;
- : string = "vota"
```

- `let idade = 19;;` define `idade` como `19`.
- `if idade < 18 then "não vota" else "vota";;` verifica se `idade` é menor que `18`.
  - Se verdadeiro, retorna `"não vota"`.
  - Caso contrário, retorna `"vota"`.
- O resultado final é a string `"vota"`.

---

### Funções

As funções em OCaml são definidas usando `let` seguido do nome e da expressão da função. Funções são expressões que podem ser tratadas como valores e atribuídas a variáveis.

**Exemplo: Função que Incrementa um Valor**

```ocaml
# let mais_um = function x -> x + 1;;
val mais_um : int -> int = <fun>
# mais_um 23;;
- : int = 24
```

- `let mais_um = function x -> x + 1;;` define uma função `mais_um` que recebe um argumento `x` e retorna `x + 1`.
- `val mais_um : int -> int = <fun>` indica que `mais_um` é uma função do tipo `int -> int` (recebe um `int` e retorna um `int`).
- `mais_um 23;;` aplica a função `mais_um` ao número `23`, retornando `24`.

**Funções Anônimas (Lambdas):**

Em OCaml, também podemos criar funções sem nome, conhecidas como funções anônimas ou lambdas.

```ocaml
# (function x -> x * 2) 3;;
- : int = 6
```

- `(function x -> x * 2) 3;;` cria uma função anônima que multiplica `x` por `2` e a aplica diretamente ao valor `3`.
- O resultado é `6`.



### Aplicação Parcial e Operadores

OCaml permite a aplicação parcial, criando novas funções a partir de uma função com múltiplos parâmetros, fixando um de seus argumentos.

**Exemplo: Incremento com Aplicação Parcial**

```ocaml
# let inc = (+) 1;;
val inc : int -> int = <fun>
# inc 5;;
- : int = 6
```

- `let inc = (+) 1;;` cria uma nova função `inc`, que aplica o operador `+` ao valor `1`. `inc` é uma função que adiciona `1` ao seu argumento.
- `inc 5;;` aplica `inc` ao valor `5`, resultando em `6`.



### Definições Recursivas

Para definir funções recursivas em OCaml, usamos `let rec`.

**Exemplo: Função Fatorial**

```ocaml
# let rec fact n = if n < 1 then 1 else n * fact (n - 1);;
val fact : int -> int = <fun>
# fact 5;;
- : int = 120
```

- `let rec fact n = ...` define `fact` como uma função recursiva.
  - Se `n < 1`, retorna `1` (caso base).
  - Caso contrário, retorna `n * fact (n - 1)`, chamando a função recursivamente com `n - 1`.
- `fact 5;;` calcula o fatorial de `5`, resultando em `120`.



### Listas

Listas são estruturas de dados fundamentais em OCaml, e podem ser construídas com o operador `::` (que adiciona um elemento à frente de uma lista).

**Exemplo de Construção de Listas:**

```ocaml
# 1 :: 2 :: 3 :: [];;
- : int list = [1; 2; 3]
```

- `1 :: 2 :: 3 :: []` constrói uma lista contendo os elementos `1`, `2`, e `3`.

### Funções com Listas

**Exemplo: Comprimento da Lista**

Usando padrões, definimos a função `length` para calcular o comprimento de uma lista.

```ocaml
# let rec length = function
    | [] -> 0
    | _ :: t -> 1 + length t;;
val length : 'a list -> int = <fun>
# length [1; 2; 3];;
- : int = 3
```

- `let rec length = function ...` define `length` como uma função recursiva.
  - Se a lista for vazia (`[]`), retorna `0`.
  - Caso contrário (`_ :: t`), adiciona `1` ao comprimento da cauda (`t`) da lista.
- `length [1; 2; 3];;` calcula o comprimento da lista `[1; 2; 3]`, retornando `3`.

**Exemplo: Verificar se um Elemento Pertence à Lista**

```ocaml
# let rec mem x = function
    | [] -> false
    | h :: t -> if x = h then true else mem x t;;
val mem : 'a -> 'a list -> bool = <fun>
# mem 3 [1; 2; 3];;
- : bool = true
```

- `let rec mem x = function ...` define `mem`, que verifica se `x` é membro de uma lista.
  - Se a lista for vazia (`[]`), retorna `false`.
  - Caso contrário (`h :: t`), verifica se `x` é igual à cabeça (`h`); se for, retorna `true`; caso contrário, chama `mem` recursivamente na cauda (`t`).
- `mem 3 [1; 2; 3];;` verifica se `3` está na lista `[1; 2; 3]`, retornando `true`.



### Padrões de Caso e `match`

OCaml permite definir funções usando correspondência de padrões com `match`, que funciona como um "switch".

**Exemplo: Função que Retorna "nulo" se o Número é Zero**

```ocaml
# let nulo = function
    | 0 -> "nulo"
    | _ -> "não nulo";;
val nulo : int -> string = <fun>
# nulo 0;;
- : string = "nulo"
# nulo 10;;
- : string = "não nulo"
```

- `let nulo = function ...` define `nulo`, que retorna "nulo" se o argumento é `0` e "não nulo" para outros valores (`_`).
- `nulo 0;;` e `nulo 10;;` mostram o comportamento para valores `0` e `10`.































