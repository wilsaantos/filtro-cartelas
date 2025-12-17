# 🎯 Filtro de Cartelas

Ferramenta desktop moderna para filtrar e gerenciar cartelas de números de 01 a 25, com interface gráfica intuitiva e design inspirado nas cores da bandeira do Brasil.

## ✨ Funcionalidades

### 📥 Entrada de Dados
- **Carregar arquivo .txt**: Importa arquivo com cartelas (uma por linha)
- **Colar texto direto**: Cole suas cartelas diretamente na interface
- **Suporte a grandes volumes**: Processa centenas de cartelas rapidamente

### 🎯 Sistema de Filtros
- **Filtro por inclusão**: Seleciona números que DEVEM estar presentes nas cartelas
- **Filtro por exclusão**: Seleciona números que NÃO devem estar presentes
- **Modo Fotografia**: Filtra apenas com os critérios selecionados
- **Modo Foto e Negativo**: Aplica filtro original + inverso (remove cartelas que atendem qualquer critério)

### 🗑️ Gerenciamento de Base
- **Remoção progressiva**: Remove cartelas indesejadas da base
- **Visualização em tempo real**: Veja quantas cartelas serão removidas antes de aplicar
- **Confirmação de ação**: Previne remoções acidentais
- **Histórico de remoções**: Acompanhe quantas cartelas foram removidas

### 💾 Exportação
- **Salvar base limpa**: Exporta apenas as cartelas que restaram após filtragens
- **Formato .txt**: Mantém compatibilidade com o formato original

### 🎨 Interface Moderna
- **Design Material**: Interface clean e profissional
- **Cores da bandeira do Brasil**: Azul, verde, branco e amarelo
- **Responsiva**: Adapta-se a diferentes tamanhos de janela
- **Feedback visual**: Indicadores de progresso e status em tempo real
- **Layout organizado**: Checkboxes em grid 5x5 para fácil seleção

## 🚀 Como usar

### Executar o código Python
```bash
python filtro_cartelas.py
```

### Gerar executável para Windows
```bash
python gerar_exe.py
```

O executável será criado na pasta `dist/FiltroCartelas.exe`

**Nota**: O executável é standalone e não requer Python instalado.

## 📋 Formato do arquivo

Cada linha do arquivo deve conter uma cartela com 16 números (01 a 25) separados por espaço:

```
01 02 03 05 09 10 12 13 14 16 17 18 20 23 24 25
01 03 04 05 07 10 11 12 14 17 18 19 20 22 23 24
04 05 06 08 09 11 12 14 15 16 17 18 21 22 23 25
```

## 📖 Guia de uso completo

### 1️⃣ Carregar Dados
- **Opção A**: Clique em "📂 Carregar Arquivo" e selecione seu arquivo .txt
- **Opção B**: Cole suas cartelas na área de texto e clique em "📋 Usar Texto"

### 2️⃣ Configurar Filtros
- **Incluir**: Marque os números que as cartelas DEVEM conter
- **Excluir**: Marque os números que as cartelas NÃO devem conter
- **Modo**: Escolha entre "Fotografia" ou "Foto e Negativo"

### 3️⃣ Filtrar
- Clique em "🔍 Filtrar"
- Visualize quantas cartelas serão removidas
- Veja a lista completa das cartelas que atendem aos critérios

### 4️⃣ Aplicar Filtro
- Clique em "✓ Aplicar Filtro"
- Confirme a remoção
- As cartelas filtradas serão removidas da base

### 5️⃣ Salvar Resultado
- Clique em "💾 Salvar Base"
- Escolha o local e nome do arquivo
- Sua base limpa será exportada

### 6️⃣ Repetir Processo
- Continue filtrando e removendo até obter a base desejada
- Cada filtragem trabalha com a base atual (após remoções anteriores)

## 🎯 Exemplos de Uso

### Exemplo 1: Remover cartelas com números específicos
**Objetivo**: Remover todas as cartelas que contêm os números 01, 05 e 10

1. Marque 01, 05 e 10 em "Incluir"
2. Modo: Fotografia
3. Clique em "Filtrar"
4. Clique em "Aplicar Filtro"

### Exemplo 2: Manter apenas cartelas sem certos números
**Objetivo**: Remover cartelas que contêm 13 ou 25

1. Marque 13 e 25 em "Excluir"
2. Deixe "Incluir" vazio
3. Modo: Fotografia
4. Clique em "Filtrar" e "Aplicar Filtro"

### Exemplo 3: Filtro duplo (Foto e Negativo)
**Objetivo**: Remover cartelas que contêm 01, 02, 03 OU que contêm 24, 25

1. Marque 01, 02, 03 em "Incluir"
2. Marque 24, 25 em "Excluir"
3. Modo: Foto e Negativo
4. Remove cartelas com (01,02,03 sem 24,25) OU (24,25 sem 01,02,03)

## 🛠️ Requisitos

- Python 3.7+
- tkinter (geralmente incluído no Python)
- PyInstaller (para gerar executável)

## 📦 Instalação de Dependências

```bash
pip install -r requirements.txt
```

## 🎨 Características da Interface

- **Tema moderno**: Inspirado em Material Design
- **Cores brasileiras**: Azul (#002776), Verde (#009B3A), Branco
- **Responsiva**: Scroll automático e redimensionamento
- **Feedback visual**: Emojis e indicadores de status
- **Espaçamento generoso**: Layout limpo e organizado

## 📝 Estrutura do Projeto

```
dezenas/
├── filtro_cartelas.py      # Aplicação principal
├── gerar_exe.py            # Script para gerar executável
├── requirements.txt        # Dependências Python
├── exemplo.txt             # Arquivo de exemplo
├── README.md              # Documentação
└── .gitignore            # Arquivos ignorados pelo Git
```

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:
- Reportar bugs
- Sugerir novas funcionalidades
- Enviar pull requests

## 📄 Licença

Este projeto é de código aberto e está disponível para uso livre.

## 👨‍💻 Autor

**Wilson Silva e Wilson Santos**

---

⭐ Se este projeto foi útil para você, considere dar uma estrela no GitHub!
