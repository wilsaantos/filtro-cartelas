import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import os
import threading
import time
import random
import math

# Cores da bandeira do Brasil - Tema moderno
CORES = {
    'azul': '#002776',        # Azul da bandeira
    'azul_claro': '#0047AB',  # Azul mais claro
    'verde': '#009B3A',       # Verde da bandeira
    'verde_escuro': '#006B2D', # Verde escuro
    'amarelo': '#FEDF00',     # Amarelo da bandeira
    'branco': '#FFFFFF',      # Branco
    'cinza_claro': '#F5F5F5', # Cinza muito claro
    'cinza': '#E0E0E0',       # Cinza claro
    'texto': '#212121',       # Texto escuro
    'texto_claro': '#757575'  # Texto secundário
}

class FiltroCartelas:
    def __init__(self, root):
        self.root = root
        self.root.title("Filtro de Cartelas")
        self.root.geometry("900x700")
        
        # Definir tamanho mínimo
        self.root.minsize(750, 600)
        
        # Configurar tema moderno
        self.configurar_tema()
        
        # Configurar cor de fundo
        self.root.configure(bg=CORES['cinza_claro'])
        
        self.cartelas = []  # Base original
        self.cartelas_base = []  # Base atual (após remoções)
        self.cartelas_filtradas = []  # Cartelas para remover
        self.incluir_numeros = set()
        self.excluir_numeros = set()
        self.modo_filtro = tk.StringVar(value="fotografia")  # Modo de filtro
        self.embaralhamento_ativo = False  # Flag para embaralhamento
        
        self.criar_interface()
    
    def configurar_tema(self):
        """Configura o tema moderno com cores do Brasil"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurações gerais
        style.configure('.',
            background=CORES['branco'],
            foreground=CORES['texto'],
            fieldbackground=CORES['branco'],
            borderwidth=0
        )
        
        # Frame
        style.configure('TFrame',
            background=CORES['cinza_claro']
        )
        
        # LabelFrame
        style.configure('TLabelframe',
            background=CORES['branco'],
            borderwidth=1,
            relief='solid',
            bordercolor=CORES['cinza']
        )
        style.configure('TLabelframe.Label',
            background=CORES['branco'],
            foreground=CORES['azul'],
            font=('Segoe UI', 10, 'bold'),
            padding=(5, 0)
        )
        
        # Label
        style.configure('TLabel',
            background=CORES['branco'],
            foreground=CORES['texto'],
            font=('Segoe UI', 9)
        )
        
        style.configure('Header.TLabel',
            background=CORES['cinza_claro'],
            foreground=CORES['azul'],
            font=('Segoe UI', 11, 'bold')
        )
        
        # Botões
        style.configure('TButton',
            background=CORES['azul'],
            foreground=CORES['branco'],
            borderwidth=0,
            focuscolor='none',
            font=('Segoe UI', 9, 'bold'),
            padding=(15, 8)
        )
        style.map('TButton',
            background=[('active', CORES['azul_claro']), ('pressed', CORES['verde_escuro'])]
        )
        
        # Botão de ação (verde)
        style.configure('Action.TButton',
            background=CORES['verde'],
            foreground=CORES['branco']
        )
        style.map('Action.TButton',
            background=[('active', CORES['verde_escuro'])]
        )
        
        # Checkbutton
        style.configure('TCheckbutton',
            background=CORES['branco'],
            foreground=CORES['texto'],
            font=('Segoe UI', 9)
        )
        
        # Radiobutton
        style.configure('TRadiobutton',
            background=CORES['branco'],
            foreground=CORES['texto'],
            font=('Segoe UI', 9)
        )
    
    def criar_interface(self):
        # Frame principal com canvas para scroll
        canvas = tk.Canvas(self.root, bg=CORES['cinza_claro'], highlightthickness=0, bd=0)
        scrollbar = ttk.Scrollbar(self.root, orient="vertical", command=canvas.yview)
        
        main_frame = ttk.Frame(canvas, padding="20")
        
        # Configurar scroll
        canvas_window = canvas.create_window((0, 0), window=main_frame, anchor="n")
        
        def configure_canvas(event=None):
            # Atualizar scroll region
            canvas.configure(scrollregion=canvas.bbox("all"))
            # Centralizar o frame se a janela for maior que o conteúdo
            canvas_width = canvas.winfo_width()
            frame_width = main_frame.winfo_reqwidth()
            if canvas_width > frame_width:
                x_position = (canvas_width - frame_width) // 2
                canvas.coords(canvas_window, x_position, 0)
            else:
                canvas.coords(canvas_window, 0, 0)
        
        main_frame.bind("<Configure>", configure_canvas)
        canvas.bind("<Configure>", configure_canvas)
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Grid do canvas e scrollbar
        canvas.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Configurar grid da janela principal
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        
        # Configurar grid do main_frame
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # Bind mousewheel para scroll
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        # Opções de entrada de dados
        frame_entrada = ttk.LabelFrame(main_frame, text="📁 Entrada de Dados", padding="20")
        frame_entrada.grid(row=0, column=0, columnspan=2, pady=(0,15), sticky=(tk.W, tk.E))
        frame_entrada.columnconfigure(0, weight=1)
        
        # Botões de entrada
        frame_botoes_entrada = ttk.Frame(frame_entrada)
        frame_botoes_entrada.grid(row=0, column=0, columnspan=2, pady=5, sticky=tk.W)
        
        ttk.Button(frame_botoes_entrada, text="📂 Carregar Arquivo", 
                  command=self.carregar_arquivo, style='TButton').pack(side=tk.LEFT, padx=(0,8))
        ttk.Button(frame_botoes_entrada, text="📋 Usar Texto", 
                  command=self.usar_texto, style='TButton').pack(side=tk.LEFT, padx=(0,8))
        ttk.Button(frame_botoes_entrada, text="🗑️ Limpar", 
                  command=self.limpar_texto, style='TButton').pack(side=tk.LEFT)
        
        # Área de texto para entrada manual
        ttk.Label(frame_entrada, text="Cole suas cartelas aqui (uma por linha):").grid(row=1, column=0, columnspan=2, sticky=tk.W, pady=(10,8))
        self.texto_entrada = scrolledtext.ScrolledText(frame_entrada, height=5,
            font=('Consolas', 9), bg=CORES['cinza_claro'], fg=CORES['texto'],
            relief='solid', borderwidth=1, wrap=tk.NONE, highlightthickness=0)
        self.texto_entrada.grid(row=2, column=0, columnspan=2, pady=(0,10), sticky=(tk.W, tk.E))
        
        # Label do status
        self.label_arquivo = ttk.Label(frame_entrada, text="📊 Nenhum dado carregado",
            font=('Segoe UI', 9, 'bold'), foreground=CORES['texto_claro'])
        self.label_arquivo.grid(row=3, column=0, columnspan=2, pady=(8,0), sticky=tk.W)
        
        # Frame para seleção de números
        frame_numeros = ttk.LabelFrame(main_frame, text="🎯 Seleção de Números (01-25)", padding="20")
        frame_numeros.grid(row=1, column=0, columnspan=2, pady=(0,15), sticky=(tk.W, tk.E))
        frame_numeros.columnconfigure(0, weight=1)
        
        # Números para incluir
        ttk.Label(frame_numeros, text="✅ Incluir (deve conter):",
            font=('Segoe UI', 9, 'bold'), foreground=CORES['verde']).grid(row=0, column=0, sticky=tk.W, pady=(0,5))
        self.frame_incluir = ttk.Frame(frame_numeros)
        self.frame_incluir.grid(row=1, column=0, pady=(5,15), sticky=(tk.W, tk.E))
        
        # Números para excluir
        ttk.Label(frame_numeros, text="❌ Excluir (não deve conter):",
            font=('Segoe UI', 9, 'bold'), foreground=CORES['azul']).grid(row=2, column=0, sticky=tk.W, pady=(10,5))
        self.frame_excluir = ttk.Frame(frame_numeros)
        self.frame_excluir.grid(row=3, column=0, pady=(5,15), sticky=(tk.W, tk.E))
        
        # Números resultado
        ttk.Label(frame_numeros, text="📊 Resultado:",
            font=('Segoe UI', 9, 'bold'), foreground=CORES['amarelo']).grid(row=4, column=0, sticky=tk.W, pady=(10,5))
        self.frame_resultado = ttk.Frame(frame_numeros)
        self.frame_resultado.grid(row=5, column=0, pady=(5,0), sticky=(tk.W, tk.E))
        
        # Criar checkboxes
        self.criar_checkboxes()
        
        # Botões de ação
        frame_botoes = ttk.Frame(main_frame)
        frame_botoes.grid(row=2, column=0, columnspan=2, pady=(0,15))
        
        self.btn_filtrar = ttk.Button(frame_botoes, text="🔍 Filtrar", command=self.filtrar_cartelas, style='Action.TButton')
        self.btn_filtrar.pack(side=tk.LEFT, padx=(0,8))
        
        self.btn_aplicar = ttk.Button(frame_botoes, text="✓ Aplicar Filtro", command=self.aplicar_filtro, state="disabled", style='Action.TButton')
        self.btn_aplicar.pack(side=tk.LEFT, padx=(0,8))
        
        self.btn_filtrar_resultado = ttk.Button(frame_botoes, text="🎯 Aplicar Filtros com Resultados", command=self.filtrar_com_resultado, style='Action.TButton')
        self.btn_filtrar_resultado.pack(side=tk.LEFT, padx=(0,8))
        
        ttk.Button(frame_botoes, text="↺ Limpar Seleção", command=self.limpar_selecao, style='TButton').pack(side=tk.LEFT, padx=(0,8))
        
        ttk.Button(frame_botoes, text="🎲 Embaralhar", command=self.abrir_embaralhamento, style='TButton').pack(side=tk.LEFT, padx=(0,15))
        
        # Radio buttons para modo de filtro
        frame_modo = ttk.Frame(frame_botoes)
        frame_modo.pack(side=tk.LEFT, padx=(15,0))
        
        ttk.Label(frame_modo, text="📷 Modo:", font=('Segoe UI', 9, 'bold'),
            foreground=CORES['azul'], background=CORES['cinza_claro']).pack(side=tk.LEFT, padx=(0,8))
        
        radio_frame = ttk.Frame(frame_modo)
        radio_frame.pack(side=tk.LEFT)
        
        ttk.Radiobutton(radio_frame, text="Fotografia", variable=self.modo_filtro, value="fotografia").pack(side=tk.LEFT, padx=(0,5))
        ttk.Radiobutton(radio_frame, text="Foto e Negativo", variable=self.modo_filtro, value="foto_negativo").pack(side=tk.LEFT)
        
        # Status do processamento
        self.label_status = ttk.Label(main_frame, text="",
            font=('Segoe UI', 9, 'bold'), foreground=CORES['azul'], background=CORES['cinza_claro'])
        self.label_status.grid(row=2, column=0, columnspan=2, pady=(35,0), sticky=tk.W)
        
        # Resultado
        ttk.Label(main_frame, text="📊 Resultados:", style='Header.TLabel').grid(row=3, column=0, sticky=tk.W, pady=(10,5))
        
        self.label_resultado = ttk.Label(main_frame, text="0 cartelas na base",
            font=('Segoe UI', 9), foreground=CORES['texto_claro'], background=CORES['cinza_claro'])
        self.label_resultado.grid(row=4, column=0, sticky=tk.W, pady=(0,5))
        
        ttk.Button(main_frame, text="💾 Salvar Base", 
                  command=self.salvar_resultado, style='TButton').grid(row=4, column=1, sticky=tk.E, pady=(0,5))
        
        # Área de texto para mostrar resultados
        self.texto_resultado = scrolledtext.ScrolledText(main_frame, height=10,
            font=('Consolas', 9), bg=CORES['branco'], fg=CORES['texto'],
            relief='solid', borderwidth=1, wrap=tk.NONE, highlightthickness=0)
        self.texto_resultado.grid(row=5, column=0, columnspan=2, pady=(0,10), sticky=(tk.W, tk.E))
        
        # Rodapé com créditos
        footer = ttk.Label(main_frame, text="Criado por Wilson Silva",
            font=('Segoe UI', 8), foreground=CORES['texto_claro'], background=CORES['cinza_claro'])
        footer.grid(row=6, column=0, columnspan=2, pady=(10,0), sticky=tk.E)
    
    def criar_checkboxes(self):
        self.vars_incluir = {}
        self.vars_excluir = {}
        self.vars_resultado = {}
        
        # Checkboxes para incluir (5x5)
        for i in range(1, 26):
            num = f"{i:02d}"
            var = tk.BooleanVar()
            self.vars_incluir[num] = var
            cb = ttk.Checkbutton(self.frame_incluir, text=num, variable=var)
            row = (i - 1) // 5
            col = (i - 1) % 5
            cb.grid(row=row, column=col, padx=10, pady=4, sticky=tk.W)
        
        # Checkboxes para excluir (5x5)
        for i in range(1, 26):
            num = f"{i:02d}"
            var = tk.BooleanVar()
            self.vars_excluir[num] = var
            cb = ttk.Checkbutton(self.frame_excluir, text=num, variable=var)
            row = (i - 1) // 5
            col = (i - 1) % 5
            cb.grid(row=row, column=col, padx=10, pady=4, sticky=tk.W)
        
        # Checkboxes para resultado (5x5)
        for i in range(1, 26):
            num = f"{i:02d}"
            var = tk.BooleanVar()
            self.vars_resultado[num] = var
            cb = ttk.Checkbutton(self.frame_resultado, text=num, variable=var)
            row = (i - 1) // 5
            col = (i - 1) % 5
            cb.grid(row=row, column=col, padx=10, pady=4, sticky=tk.W)
    
    def carregar_arquivo(self):
        arquivo = filedialog.askopenfilename(
            title="Selecionar arquivo de cartelas",
            filetypes=[("Arquivos de texto", "*.txt"), ("Todos os arquivos", "*.*")]
        )
        
        if arquivo:
            try:
                with open(arquivo, 'r', encoding='utf-8') as f:
                    linhas = f.readlines()
                
                self.cartelas = []
                for linha in linhas:
                    linha = linha.strip()
                    if linha:
                        numeros = linha.split()
                        if numeros:
                            self.cartelas.append(numeros)
                
                self.cartelas_base = self.cartelas.copy()  # Cópia da base
                self.label_arquivo.config(text=f"Arquivo: {os.path.basename(arquivo)} ({len(self.cartelas_base)} cartelas na base)")
                self.texto_entrada.delete(1.0, tk.END)  # Limpar texto quando carregar arquivo
                self.limpar_resultados()
                
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao carregar arquivo: {str(e)}")
    
    def usar_texto(self):
        texto = self.texto_entrada.get(1.0, tk.END).strip()
        if not texto:
            messagebox.showwarning("Aviso", "Cole o texto das cartelas na área acima!")
            return
        
        try:
            linhas = texto.split('\n')
            self.cartelas = []
            
            for linha in linhas:
                linha = linha.strip()
                if linha:
                    numeros = linha.split()
                    if numeros:
                        self.cartelas.append(numeros)
            
            if not self.cartelas:
                messagebox.showwarning("Aviso", "Nenhuma cartela válida encontrada no texto!")
                return
            
            self.cartelas_base = self.cartelas.copy()  # Cópia da base
            self.label_arquivo.config(text=f"Texto: {len(self.cartelas_base)} cartelas na base")
            self.limpar_resultados()
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao processar texto: {str(e)}")
    
    def limpar_texto(self):
        self.texto_entrada.delete(1.0, tk.END)
        self.cartelas = []
        self.cartelas_base = []
        self.label_arquivo.config(text="Nenhum dado carregado")
        self.limpar_resultados()
    
    def filtrar_cartelas(self):
        if not self.cartelas_base:
            messagebox.showwarning("Aviso", "Carregue dados primeiro!")
            return
        
        # Obter números selecionados
        self.incluir_numeros = {num for num, var in self.vars_incluir.items() if var.get()}
        self.excluir_numeros = {num for num, var in self.vars_excluir.items() if var.get()}
        
        # Verificar se pelo menos um filtro foi selecionado
        if not self.incluir_numeros and not self.excluir_numeros:
            messagebox.showinfo("Info", "Selecione pelo menos um número para incluir ou excluir!")
            return
        
        # Iniciar processamento
        self.btn_filtrar.config(state="disabled", text="Filtrando...")
        self.btn_aplicar.config(state="disabled")
        self.label_status.config(text="🔄 Processando...")
        self.root.update()
        
        # Filtrar cartelas (encontrar as que serão REMOVIDAS)
        self.cartelas_filtradas = []
        total = len(self.cartelas_base)
        modo = self.modo_filtro.get()
        
        for i, cartela in enumerate(self.cartelas_base):
            cartela_set = set(cartela)
            
            # Modo Fotografia (padrão)
            match_fotografia = self._verifica_filtro(cartela_set, self.incluir_numeros, self.excluir_numeros)
            
            if modo == "fotografia":
                if match_fotografia:
                    self.cartelas_filtradas.append(cartela)
            else:  # Modo Foto e Negativo
                # Verificar também o negativo (inverter incluir e excluir)
                match_negativo = self._verifica_filtro(cartela_set, self.excluir_numeros, self.incluir_numeros)
                
                if match_fotografia or match_negativo:
                    self.cartelas_filtradas.append(cartela)
            
            # Atualizar progresso a cada 50 cartelas
            if i % 50 == 0:
                progresso = int((i / total) * 100)
                self.label_status.config(text=f"🔄 {progresso}%")
                self.root.update()
        
        # Finalizar
        self.btn_filtrar.config(state="normal", text="Filtrar")
        if self.cartelas_filtradas:
            self.btn_aplicar.config(state="normal")
        self.label_status.config(text="✅ Filtro concluído!")
        self.mostrar_resultados()
        
        # Limpar status após 2 segundos
        self.root.after(2000, lambda: self.label_status.config(text=""))
    
    def _verifica_filtro(self, cartela_set, incluir, excluir):
        """Verifica se uma cartela atende aos critérios de filtro"""
        # Verificar se contém todos os números para incluir
        if incluir and not incluir.issubset(cartela_set):
            return False
        
        # Verificar se não contém nenhum número para excluir
        if excluir and excluir.intersection(cartela_set):
            return False
        
        return True
    
    def mostrar_resultados(self):
        quantidade_filtradas = len(self.cartelas_filtradas)
        total_base = len(self.cartelas_base)
        
        # Mostrar estatísticas detalhadas
        incluir_texto = f"Incluir: {', '.join(sorted(self.incluir_numeros))}" if self.incluir_numeros else "Incluir: nenhum"
        excluir_texto = f"Excluir: {', '.join(sorted(self.excluir_numeros))}" if self.excluir_numeros else "Excluir: nenhum"
        
        resultado_texto = f"🗑️ {quantidade_filtradas} cartelas para remover de {total_base} | {incluir_texto} | {excluir_texto}"
        self.label_resultado.config(text=resultado_texto)
        
        # Limpar e preencher área de texto
        self.texto_resultado.delete(1.0, tk.END)
        
        if quantidade_filtradas == 0:
            self.texto_resultado.insert(tk.END, "✅ Nenhuma cartela encontrada para remoção.\n\n💡 Dicas:\n• Verifique os números selecionados\n• Tente ajustar os filtros\n• Base atual mantida intacta")
        else:
            self.texto_resultado.insert(tk.END, f"🗑️ CARTELAS PARA REMOVER ({quantidade_filtradas}):\n\n")
            for i, cartela in enumerate(self.cartelas_filtradas, 1):
                linha = f"{i:3d}: {' '.join(cartela)}\n"
                self.texto_resultado.insert(tk.END, linha)
            
            self.texto_resultado.insert(tk.END, f"\n📊 Após aplicar filtro: {total_base - quantidade_filtradas} cartelas restantes")
    
    def aplicar_filtro(self):
        if not self.cartelas_filtradas:
            return
        
        # Confirmar ação
        resposta = messagebox.askyesno(
            "Confirmar Remoção", 
            f"Remover {len(self.cartelas_filtradas)} cartelas da base?\n\nBase atual: {len(self.cartelas_base)} cartelas\nApós remoção: {len(self.cartelas_base) - len(self.cartelas_filtradas)} cartelas"
        )
        
        if resposta:
            # Remover cartelas filtradas da base
            cartelas_para_manter = []
            for cartela in self.cartelas_base:
                if cartela not in self.cartelas_filtradas:
                    cartelas_para_manter.append(cartela)
            
            self.cartelas_base = cartelas_para_manter
            removidas = len(self.cartelas_filtradas)
            
            # Limpar filtro
            self.cartelas_filtradas = []
            self.btn_aplicar.config(state="disabled")
            
            # Atualizar visualização no campo de texto
            self.texto_entrada.delete(1.0, tk.END)
            for cartela in self.cartelas_base:
                self.texto_entrada.insert(tk.END, " ".join(cartela) + "\n")
    
    def salvar_resultado(self):
        if not self.cartelas_base:
            messagebox.showwarning("Aviso", "Nenhuma cartela na base para salvar!")
            return
        
        arquivo = filedialog.asksaveasfilename(
            title="Salvar base atual",
            defaultextension=".txt",
            filetypes=[("Arquivos de texto", "*.txt"), ("Todos os arquivos", "*.*")]
        )
        
        if arquivo:
            try:
                with open(arquivo, 'w', encoding='utf-8') as f:
                    for cartela in self.cartelas_base:
                        f.write(" ".join(cartela) + "\n")
                
                status_embaralhamento = " (embaralhado)" if self.embaralhamento_ativo else ""
                messagebox.showinfo("Sucesso", f"Base salva: {len(self.cartelas_base)} cartelas{status_embaralhamento}\nArquivo: {os.path.basename(arquivo)}")
                
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao salvar arquivo: {str(e)}")
    
    def limpar_selecao(self):
        for var in self.vars_incluir.values():
            var.set(False)
        for var in self.vars_excluir.values():
            var.set(False)
        for var in self.vars_resultado.values():
            var.set(False)
        self.limpar_resultados()
    
    def filtrar_com_resultado(self):
        if not self.cartelas_base:
            messagebox.showwarning("Aviso", "Carregue dados primeiro!")
            return
        
        # Obter números selecionados no resultado
        resultado_numeros = {num for num, var in self.vars_resultado.items() if var.get()}
        
        if len(resultado_numeros) != 15:
            messagebox.showwarning("Aviso", f"Selecione exatamente 15 números no Resultado! (Selecionados: {len(resultado_numeros)})")
            return
        
        # Obter filtros de incluir e excluir
        self.incluir_numeros = {num for num, var in self.vars_incluir.items() if var.get()}
        self.excluir_numeros = {num for num, var in self.vars_excluir.items() if var.get()}
        
        # Iniciar processamento
        self.btn_filtrar_resultado.config(state="disabled", text="Filtrando...")
        self.btn_aplicar.config(state="disabled")
        self.label_status.config(text="🔄 Processando filtro com resultado...")
        self.root.update()
        
        # Filtrar cartelas
        self.cartelas_filtradas = []
        total = len(self.cartelas_base)
        modo = self.modo_filtro.get()
        
        for i, cartela in enumerate(self.cartelas_base):
            cartela_set = set(cartela)
            
            # Verificar se a cartela contém exatamente os 15 números do resultado
            if cartela_set == resultado_numeros:
                # Aplicar filtros adicionais se definidos
                if self.incluir_numeros or self.excluir_numeros:
                    match_fotografia = self._verifica_filtro(cartela_set, self.incluir_numeros, self.excluir_numeros)
                    
                    if modo == "fotografia":
                        if match_fotografia:
                            self.cartelas_filtradas.append(cartela)
                    else:  # Modo Foto e Negativo
                        match_negativo = self._verifica_filtro(cartela_set, self.excluir_numeros, self.incluir_numeros)
                        if match_fotografia or match_negativo:
                            self.cartelas_filtradas.append(cartela)
                else:
                    # Sem filtros adicionais, remover cartela que é igual ao resultado
                    self.cartelas_filtradas.append(cartela)
            
            # Atualizar progresso
            if i % 50 == 0:
                progresso = int((i / total) * 100)
                self.label_status.config(text=f"🔄 {progresso}%")
                self.root.update()
        
        # Finalizar
        self.btn_filtrar_resultado.config(state="normal", text="🎯 Aplicar Filtros com Resultados")
        if self.cartelas_filtradas:
            self.btn_aplicar.config(state="normal")
        self.label_status.config(text="✅ Filtro com resultado concluído!")
        self.mostrar_resultados()
        
        # Limpar status após 2 segundos
        self.root.after(2000, lambda: self.label_status.config(text=""))
        self.cartelas_filtradas = []
        self.btn_aplicar.config(state="disabled")
        self.label_resultado.config(text=f"Base atual: {len(self.cartelas_base)} cartelas" if self.cartelas_base else "0 cartelas na base")
        self.texto_resultado.delete(1.0, tk.END)
        self.label_status.config(text="")
    
    def abrir_embaralhamento(self):
        if not self.cartelas_base:
            messagebox.showwarning("Aviso", "Carregue dados primeiro!")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Embaralhar Cartelas")
        dialog.geometry("400x250")
        dialog.configure(bg=CORES['branco'])
        dialog.transient(self.root)
        dialog.grab_set()
        
        frame = ttk.Frame(dialog, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        ttk.Label(frame, text="🎲 Configuração de Embaralhamento", font=('Segoe UI', 11, 'bold'), foreground=CORES['azul']).pack(pady=(0,20))
        
        ttk.Label(frame, text="Quantidade de Grupos:").pack(anchor=tk.W, pady=(0,5))
        entry_grupos = ttk.Entry(frame, width=20)
        entry_grupos.pack(pady=(0,15))
        
        ttk.Label(frame, text="Quantidade de Linhas por Grupo:").pack(anchor=tk.W, pady=(0,5))
        entry_linhas = ttk.Entry(frame, width=20)
        entry_linhas.pack(pady=(0,20))
        
        def confirmar():
            try:
                grupos = int(entry_grupos.get())
                linhas_por_grupo = int(entry_linhas.get())
                
                if grupos <= 0 or linhas_por_grupo <= 0:
                    messagebox.showerror("Erro", "Os valores devem ser maiores que zero!")
                    return
                
                total_necessario = grupos * linhas_por_grupo
                if total_necessario > len(self.cartelas_base):
                    messagebox.showerror("Erro", f"Total necessário ({total_necessario}) excede cartelas disponíveis ({len(self.cartelas_base)})!")
                    return
                
                self.grupos_embaralhamento = grupos
                self.linhas_por_grupo = linhas_por_grupo
                
                # Aplicar embaralhamento imediatamente na base
                self.cartelas_base = self.aplicar_embaralhamento(self.cartelas_base)
                self.embaralhamento_ativo = True
                
                # Atualizar visualização no campo de texto
                self.texto_entrada.delete(1.0, tk.END)
                for cartela in self.cartelas_base:
                    self.texto_entrada.insert(tk.END, " ".join(cartela) + "\n")
                
                messagebox.showinfo("Sucesso", f"Embaralhamento aplicado!\n{grupos} grupos x {linhas_por_grupo} linhas")
                dialog.destroy()
                
            except ValueError:
                messagebox.showerror("Erro", "Digite valores numéricos válidos!")
        
        frame_botoes = ttk.Frame(frame)
        frame_botoes.pack(pady=(10,0))
        
        ttk.Button(frame_botoes, text="✓ Confirmar", command=confirmar, style='Action.TButton').pack(side=tk.LEFT, padx=(0,10))
        ttk.Button(frame_botoes, text="✗ Cancelar", command=dialog.destroy, style='TButton').pack(side=tk.LEFT)
    
    def aplicar_embaralhamento(self, cartelas):
        grupos = self.grupos_embaralhamento
        linhas_por_grupo = self.linhas_por_grupo
        total_usar = grupos * linhas_por_grupo
        
        cartelas_usar = cartelas[:total_usar]
        cartelas_restantes = cartelas[total_usar:]
        
        # ETAPA 1: Quantificar cartelas por número inicial
        cartelas_por_inicio = {}
        for cartela in cartelas_usar:
            primeiro_num = cartela[0]
            if primeiro_num not in cartelas_por_inicio:
                cartelas_por_inicio[primeiro_num] = []
            cartelas_por_inicio[primeiro_num].append(cartela)
        
        # Embaralhar cada categoria
        for categoria in cartelas_por_inicio.values():
            random.shuffle(categoria)
        
        # ETAPA 2: Distribuição proporcional entre grupos (compensação de cima para baixo)
        grupos_cartelas = [[] for _ in range(grupos)]
        
        # Ordenar números iniciais do maior para o menor para compensação
        numeros_ordenados = sorted(cartelas_por_inicio.keys(), reverse=True)
        
        # Distribuir começando pelos números mais altos
        for num_inicial in numeros_ordenados:
            lista_cartelas = cartelas_por_inicio[num_inicial]
            qtd_total = len(lista_cartelas)
            por_grupo = qtd_total // grupos
            resto = qtd_total % grupos
            
            idx_cartela = 0
            for i in range(grupos):
                # Grupos com resto recebem +1 cartela
                qtd_para_grupo = por_grupo + (1 if i < resto else 0)
                
                for _ in range(qtd_para_grupo):
                    if idx_cartela < len(lista_cartelas):
                        grupos_cartelas[i].append(lista_cartelas[idx_cartela])
                        idx_cartela += 1
        
        # ETAPA 3: Eliminar sequências dentro de cada grupo
        resultado = []
        for grupo_cartelas in grupos_cartelas:
            if not grupo_cartelas:
                continue
                
            # Separar por número inicial dentro do grupo
            grupo_por_inicio = {}
            for cartela in grupo_cartelas:
                num = cartela[0]
                if num not in grupo_por_inicio:
                    grupo_por_inicio[num] = []
                grupo_por_inicio[num].append(cartela)
            
            # Criar sequência intercalada
            grupo_final = []
            ultimo_numero = None
            
            while any(grupo_por_inicio.values()):
                # Tentar números diferentes do último
                opcoes = [num for num, lista in grupo_por_inicio.items() 
                         if lista and num != ultimo_numero]
                
                # Se não tem opções diferentes, usar qualquer disponível
                if not opcoes:
                    opcoes = [num for num, lista in grupo_por_inicio.items() if lista]
                
                if opcoes:
                    numero_escolhido = random.choice(opcoes)
                    cartela = grupo_por_inicio[numero_escolhido].pop(0)
                    grupo_final.append(cartela)
                    ultimo_numero = numero_escolhido
                else:
                    break
            
            resultado.extend(grupo_final)
        
        # Adicionar cartelas restantes
        resultado.extend(cartelas_restantes)
        
        return resultado

if __name__ == "__main__":
    root = tk.Tk()
    app = FiltroCartelas(root)
    root.mainloop()