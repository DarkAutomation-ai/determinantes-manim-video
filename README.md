# 🎬 ManinVideos

[![Test Manim Rendering](https://github.com/seu-usuario/ManinVideos/workflows/Test%20Manim%20Rendering/badge.svg)](https://github.com/seu-usuario/ManinVideos/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)

**ManinVideos** é um projeto para criar **vídeos educacionais animados** com matemática em movimento usando Manim e IA.

### ✨ Destaques
- 🎯 Animações matemáticas com Manim
- 🤖 Integração com IA para gerar scripts
- 📺 Menos texto, mais visuais (foco em demonstrações)
- ⚡ Renderização rápida para prototipagem
- 📚 Documentação completa com exemplos

---

## 🚀 Quick Start

### 1) Instalar dependências

No PowerShell, dentro da pasta `ManinVideos`:

```powershell
# Opção 1: Instalar com pip
pip install -r requirements.txt

# Opção 2: Instalar manualmente
python -m pip install --upgrade pip
python -m pip install manim numpy
```

### 2) Ativar ambiente virtual

```powershell
.\venv\Scripts\Activate.ps1
```

### 3) Renderizar vídeo

Teste rápido:
```powershell
manim -ql main.py DeterminanteGeometrico
```

Alta qualidade + abrir:
```powershell
manim -qh -p main.py DeterminanteGeometrico
```

---

## 📁 Estrutura do Projeto

```
ManinVideos/
├── README.md                      # Este arquivo
├── LICENSE                        # MIT License
├── requirements.txt               # Dependências Python
├── GUIA_CRIACAO_VIDEOS_IA.md     # Guia completo
├── CONTRIBUTING.md                # Como contribuir
├── main.py                        # Exemplo de cena
├── media/                         # Vídeos gerados
│   ├── videos/
│   ├── images/
│   └── Tex/
├── .github/workflows/             # CI/CD
└── .gitignore
```

---

## 📖 Documentação

- **[GUIA_CRIACAO_VIDEOS_IA.md](GUIA_CRIACAO_VIDEOS_IA.md)** - Guia completo com tutoriais
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - Como contribuir
- **[Manim Docs](https://docs.manim.community/)** - Documentação oficial

---

## ⚙️ Qualidade de Render

- `-ql`: 854x480, 15 FPS (testes rápidos)
- `-qm`: 1280x720, 30 FPS (qualidade média)
- `-qh`: 1920x1080, 60 FPS (alta qualidade)

---

## 🤖 Usando com IA

Veja a seção "Usando IA para Gerar Código" em [GUIA_CRIACAO_VIDEOS_IA.md](GUIA_CRIACAO_VIDEOS_IA.md).

---

## 🐛 Troubleshooting

| Erro | Solução |
|------|---------|
| `manim: command not found` | Use `python -m manim` ao invés de `manim` |
| Instalação lenta | Manim recompila, é normal. Você pode usar `-ql` para testes |
| Módulos não encontrados | Reinstale: `pip install --upgrade manim` |

---

## 📝 Licença

Este projeto está sob a licença MIT. Veja [LICENSE](LICENSE) para detalhes.

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Veja [CONTRIBUTING.md](CONTRIBUTING.md) para diretrizes.

---

## 💡 Ideias para Novos Vídeos

- Álgebra Linear Visualizada
- Cálculo com Animações
- Estatística Interativa
- Transformações Geométricas
- Equações Diferenciais

Abra uma **Issue** ou **Discussion** com suas ideias!

---

**Desenvolvido com ❤️ usando Manim**
