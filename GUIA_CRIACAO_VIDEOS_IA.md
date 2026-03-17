# 📹 Guia Completo: Como Criar Vídeos com IA

## 1. O que é este projeto?

ManinVideos é um sistema para criar **vídeos educacionais com animações matemáticas e visuais** usando:
- **Manim**: biblioteca Python para animações precisas
- **IA**: para gerar conteúdo, scripts e ideias
- **Python**: para automação e controle

Ideal para criar conteúdo visual com **menos texto na tela e mais transições/demonstrações**.

---

## 2. Preparação do Ambiente

### Passo 1: Ativar o Ambiente Virtual

No PowerShell, dentro da pasta `ManinVideos`:

```powershell
# Ativar environment virtual
.\venv\Scripts\Activate.ps1
```

Você saberá que está ativo quando o prompt mostrar `(venv)` no início.

### Passo 2: Instalar Dependências

Se ainda não tiver instalado:

```powershell
python -m pip install --upgrade pip
python -m pip install manim numpy
```

**Alternativa** (se `python` não funcionar):

```powershell
C:/Users/Usuario/AppData/Local/Microsoft/WindowsApps/python3.13.exe -m pip install manim numpy
```

### Passo 3: Verificar Instalação

```powershell
manim --version
python -c "import manim; print('Manim OK')"
```

---

## 3. Fluxo de Criação de Vídeo com IA

```
┌─────────────────────────────────────────────────────────────┐
│ 1. Usar IA para gerar                                       │
│    - Ideias de conteúdo                                     │
│    - Scripts/outline                                        │
│    - Estrutura de cenas                                     │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│ 2. Estruturar em cenas (Scene.construct)                    │
│    - Títulos e introduções                                  │
│    - Demonstrações visuais                                  │
│    - Gráficos e animações                                   │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│ 3. Implementar em Python/Manim                              │
│    - Criar classes Scene                                    │
│    - Adicionar animações                                    │
│    - Testar em baixa qualidade                              │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│ 4. Renderizar vídeo                                         │
│    - Teste rápido (-ql)                                     │
│    - Qualidade final (-qh)                                  │
│    - Abrir player (-p)                                      │
└────────────────────┬────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────────┐
│ 5. Editar/Combinar com narração & música                    │
│    - Adicionar áudio (IA ou gravação)                       │
│    - Finalizar em software de edição                        │
└─────────────────────────────────────────────────────────────┘
```

---

## 4. Exemplo Prático: Criar seu Primeiro Vídeo

### Passo 1: Preparar o Script com IA

**Prompt para ChatGPT/Claude:**

```
Crie um script visual para um vídeo educativo sobre [TEMA].

Requisitos:
- Menos texto por tela (máx 50 caracteres)
- Muitas transições e demos visuais
- Duração: 2-3 minutos
- Nível: iniciante

Formato de resposta:
[CENA 1]
Título: ...
Duração: 5s
O que animar:
- Item 1
- Item 2
...

[CENA 2]
...
```

**Exemplo de resposta esperada:**

```
[CENA 1]
Título: "O que é uma matriz?"
Duração: 3s
O que animar:
- Aparecer grade 3x3 com números
- Destacar linhas e colunas em cores

[CENA 2]
Título: "Operações básicas"
Duração: 4s
O que animar:
- Duas matrizes lado a lado
- Somar elemento por elemento
- Resultado aparecer embaixo
```

### Passo 2: Criar um Arquivo Python

Crie um novo arquivo `seu_video.py`:

```python
from manim import *

class SeuVideo(Scene):
    def construct(self):
        # CENA 1: Título
        titulo = Text("O que é uma Matriz?", font_size=48, weight=BOLD)
        self.play(FadeIn(titulo), run_time=0.7)
        self.wait(2)
        self.play(FadeOut(titulo), run_time=0.5)
        
        # CENA 2: Grade 3x3
        matriz = Matrix([
            ["1", "2", "3"],
            ["4", "5", "6"],
            ["7", "8", "9"]
        ])
        self.play(FadeIn(matriz), run_time=0.8)
        self.wait(2)
        
        # Destacar primeira linha em amarelo
        self.play(matriz.get_rows()[0].animate.set_color(YELLOW), run_time=0.5)
        self.wait(1)
        
        self.play(FadeOut(matriz), run_time=0.5)
```

### Passo 3: Testar Renderização Rápida

```powershell
# Renderizar em baixa qualidade (fast para testes)
manim -ql seu_video.py SeuVideo

# Ou com Python:
python -m manim -ql seu_video.py SeuVideo
```

Vídeo aparecerá em: `media/videos/1080p60/partial_movie_files/seu_video/`

### Passo 4: Renderizar em Alta Qualidade

Quando estiver satisfeito:

```powershell
# Alta qualidade + abrir player
manim -qh -p seu_video.py SeuVideo
```

Opções de qualidade:
- `-ql`: 854x480, 15 FPS (testes)
- `-qm`: 1280x720, 30 FPS (qualidade média)
- `-qh`: 1920x1080, 60 FPS (alta qualidade)

---

## 5. Componentes Principais em Manim

### Textos e Títulos

```python
# Texto simples
text = Text("Olá Mundo", font_size=24)

# Texto com peso
title = Text("Título", font_size=40, weight=BOLD)

# Texto com cor
colored = Text("Colorido", font_size=28, color=BLUE)

# Quebra de linha
paragraph = Text("Linha 1\nLinha 2", font_size=20)
```

### Formas e Objetos

```python
# Círculo
circle = Circle(radius=1, color=BLUE)

# Retângulo
rect = Rectangle(width=2, height=1, color=GREEN)

# Triângulo
triangle = Triangle(color=RED)

# Grupo de objetos
group = VGroup(circle, rect, triangle)
group.arrange(RIGHT, buff=0.5)  # Arranja horizontalmente
```

### Gráficos

```python
# Eixos cartesianos
axes = Axes(
    x_range=[-3, 3, 1],
    y_range=[-3, 3, 1],
    x_length=6,
    y_length=4,
    axis_config={"include_numbers": True}
)

# Função matemática
func = axes.plot(lambda x: x**2, color=BLUE)

# Ponto no gráfico
dot = Dot(axes.c2p(1, 1), color=RED)
```

### Matrizes

```python
# Criar matriz
matrix = Matrix([
    ["a", "b"],
    ["c", "d"]
], h_buff=1.5)

# Acessar elementos
matrix.get_rows()[0]      # Primeira linha
matrix.get_columns()[1]   # Segunda coluna
matrix.get_entries()[0]   # Primeiro elemento
```

---

## 6. Animações Principais

```python
# Aparecer
self.play(FadeIn(objeto))

# Desaparecer
self.play(FadeOut(objeto))

# Mover para posição
self.play(objeto.animate.move_to([1, 2, 0]))

# Mudar cor
self.play(objeto.animate.set_color(RED))

# Escalar (aumentar/diminuir)
self.play(objeto.animate.scale(2))

# Rotacionar
self.play(Rotate(objeto, angle=PI/4))

# Escrever (para Text/Tex)
self.play(Write(texto))

# Transformar um objeto em outro
self.play(Transform(objeto1, objeto2))

# Múltiplas animações simultaneamente
self.play(
    grupo1.animate.move_to(LEFT),
    grupo2.animate.move_to(RIGHT),
    run_time=1.5
)
```

**Controlar tempo:**

```python
# Esperar tempo
self.wait(2)  # Espera 2 segundos

# Definir duração da animação
self.play(FadeIn(object), run_time=1.5)
```

---

## 7. Estrutura Recomendada para Cenas

Modelo para criar vídeos educacionais eficientes:

```python
from manim import *

class MinhaAula(Scene):
    
    def _helper_method(self, param):
        """Método auxiliar para reutilizar lógica"""
        pass
    
    def construct(self):
        # ===== ABERTURA =====
        titulo = Text("Tema do Vídeo", font_size=44, weight=BOLD)
        self.play(FadeIn(titulo))
        self.wait(1.5)
        self.play(FadeOut(titulo))
        
        # ===== CENA 1 =====
        # Apresentação
        self.show_slide("Conceito 1", [
            "• Ponto-chave 1",
            "• Ponto-chave 2"
        ])
        
        # ===== CENA 2 =====
        # Demonstração visual
        grafico = self._criar_grafico()
        self.play(FadeIn(grafico))
        self.wait(2)
        
        # ===== CONCLUSÃO =====
        conclusao = Text("Resumo dos aprendizados", font_size=32)
        self.play(FadeIn(conclusao))
        self.wait(1)
```

---

## 8. Usando IA para Gerar Código

### Prompt Útil para Gerar Cenas em Manim

```
Escreva uma cena Manim (classe que herda de Scene) que:
- Mostre um [objeto matemático]
- Demonstre como [ação matemática] acontece
- Use transições suaves
- Dure entre 3-5 segundos
- Use cores vibrantes (BLUE, GREEN, RED)

Requisitos:
- Código pronto para rodar
- Sem necessidade de dependências extras
- Método construct completo
- Muitos comentários
```

### Exemplo de IA gerando cenas

Você pode usar o prompt acima com ChatGPT, Claude ou outro LLM para gerar código Manim automaticamente.

---

## 9. Dicas para Vídeos Mais Atrativos

### Transições Suaves

```python
# Em vez de aparecer abruptamente
self.play(FadeIn(obj, shift=UP*0.3), run_time=0.7)

# Use shift para criar movimento
self.play(FadeOut(obj, shift=DOWN*0.3), run_time=0.5)
```

### Cores Estratégicas

```python
# Destacar informação importante
importante = Text("Destaque!", font_size=36, color=RED, weight=BOLD)

# Subdivisões
tema1 = Text("Tema 1", color=BLUE)
tema2 = Text("Tema 2", color=GREEN)
tema3 = Text("Tema 3", color=YELLOW)
```

### Tempo de Espera

```python
# Não fique muito rápido
self.wait(0.5)  # Pequena pausa para ler

# Nem muito lento
self.wait(1.0)  # Tempo para processar informação
```

### Menos Texto, Mais Visual

```python
# ❌ Evitar:
texto = Text("A derivada mede a taxa de mudança", font_size=20)

# ✅ Preferir:
titulo = Text("Derivada = Taxa de Mudança", font_size=28, weight=BOLD)
# Depois mostrar gráfico da derivada em ação
```

---

## 10. Renderização em Lote

Criar múltiplos vídeos:

```python
from manim import *

class Video1(Scene):
    def construct(self):
        pass

class Video2(Scene):
    def construct(self):
        pass

class Video3(Scene):
    def construct(self):
        pass
```

Renderizar todos:

```powershell
# Renderizar todas as cenas de um arquivo
manim -ql seu_arquivo.py
```

---

## 11. Estrutura de Pastas Recomendada

```
ManinVideos/
├── README.md                      # Instruções básicas
├── GUIA_CRIACAO_VIDEOS_IA.md     # Este arquivo
├── main.py                        # Exemplo/teste
├── video_aula_1.py              # Seus vídeos
├── video_aula_2.py
├── scripts/                       # Scripts utilitários
│   ├── generate_scenes.py        # Gera cenas com IA
│   └── batch_render.py           # Renderiza tudo
├── media/                         # Saída de vídeos
│   ├── videos/
│   ├── images/
│   └── Tex/
└── venv/                         # Ambiente virtual
```

---

## 12. Fluxo Rápido de Início

```powershell
# 1. Ativar ambiente
.\venv\Scripts\Activate.ps1

# 2. Criar arquivo (por ex: meu_video.py)
# ... copie um exemplo e customize

# 3. Teste rápido
manim -ql meu_video.py MinhaScene

# 4. Qualidade final
manim -qh -p meu_video.py MinhaScene

# 5. Editar em software (adicionar áudio, etc)
# Arquivo final em: media/videos/1920x1080/
```

---

## 13. Integração com IA para Automação

### Script Python com IA (Exemplo com OpenAI API)

```python
import openai
import subprocess

# Configurar chave da API
openai.api_key = "sua-chave-aqui"

# Gerar roteiro
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[
        {"role": "user", "content": "Gere código Manim para mostrar..."}
    ]
)

code = response.choices[0].message.content

# Salvar em arquivo
with open("gerado.py", "w") as f:
    f.write(code)

# Renderizar automaticamente
subprocess.run(["manim", "-ql", "gerado.py"])
```

---

## 14. Solução de Problemas

| Problema | Solução |
|----------|---------|
| `manim: command not found` | Use `python -m manim` em vez de `manim` |
| Vídeo muito lento para renderizar | Use `-ql` para testes rápidos |
| Texto muito pequeno no vídeo | Aumente `font_size` nos objetos Text |
| Animação muito rápida/lenta | Ajuste `run_time` no `self.play()` |
| Objetos fora da tela | Use `.to_edge()` ou `.move_to()` |
| ImportError do Manim | Reinstale: `pip install --upgrade manim` |

---

## 📚 Referências e Recursos

- **Documentação oficial Manim**: https://docs.manim.community/
- **Exemplos de código**: https://docs.manim.community/en/stable/examples/index.html
- **YouTube**: Muitos tutoriais sobre Manim
- **Comunidade Discord**: https://discord.gg/manimgl

---

## 🎯 Próximos Passos

1. **Explore exemplos**: Rode `main.py` para ver como funciona
2. **Customize**: Mude cores, textos, velocidades
3. **Combine com IA**: Use um LLM para gerar cenas
4. **Agregue áudio**: Adicione narração com IA
5. **Finalize**: Edite em software como DaVinci Resolve ou OBS

---

**Bom video! 🎬**
