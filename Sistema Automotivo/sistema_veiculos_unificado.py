import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
import sys
import re

DB_FILE = "estoque.db"

# -----------------------------
# Helpers para entrada numérica
# -----------------------------
def sanitize_number_str(s: str) -> str:
    if s is None:
        return ""
    s = s.strip().replace(" ", "")
    if s == "":
        return ""
    if '.' in s and ',' in s:
        s = s.replace('.', '').replace(',', '.')
    elif ',' in s:
        if s.count(',') == 1 and len(s.split(',')[-1]) <= 2:
            s = s.replace(',', '.')
        else:
            s = s.replace(',', '')
    elif '.' in s:
        parts = s.split('.')
        if len(parts) > 2 or len(parts[-1]) == 3:
            s = s.replace('.', '')
    s = re.sub(r'[^\d\.-]', '', s)
    return s

def parse_int_safe(s: str) -> int:
    s2 = sanitize_number_str(s)
    if s2 == "":
        raise ValueError("String vazia")
    val = float(s2)
    return int(round(val))

def parse_float_safe(s: str) -> float:
    s2 = sanitize_number_str(s)
    if s2 == "":
        raise ValueError("String vazia")
    return float(s2)

def ler_int(prompt: str) -> int:
    while True:
        s = input(prompt)
        try:
            return parse_int_safe(s)
        except Exception:
            print("Entrada inválida. Digite um número inteiro. Tente novamente.")

def ler_float(prompt: str) -> float:
    while True:
        s = input(prompt)
        try:
            return parse_float_safe(s)
        except Exception:
            print("Entrada inválida. Digite um número. Tente novamente.")

# -----------------------------
# Banco de dados
# -----------------------------
def criar_tabelas():
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS veiculos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                modelo TEXT,
                marca TEXT,
                ano INTEGER,
                cor TEXT,
                preco REAL,
                km INTEGER,
                status TEXT
            )
        """)
        conn.commit()

# -----------------------------
# Funções CRUD
# -----------------------------
def cadastrar_veiculo_terminal():
    print("\n--- CADASTRAR VEÍCULO ---")
    modelo = input("Modelo: ").strip()
    marca = input("Marca: ").strip()
    ano = ler_int("Ano: ")
    cor = input("Cor: ").strip()
    preco = ler_float("Preço: ")
    km = ler_int("Quilometragem: ")
    status = input("Status (disponível/vendido): ").strip().lower()

    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO veiculos (modelo, marca, ano, cor, preco, km, status)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (modelo, marca, ano, cor, preco, km, status))
        conn.commit()
    print("✅ Veículo cadastrado com sucesso!")

def listar_veiculos_terminal():
    print("\n--- LISTA DE VEÍCULOS ---")
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT id, modelo, marca, ano, cor, preco, km, status FROM veiculos ORDER BY id")
        veiculos = cursor.fetchall()
        if not veiculos:
            print("⚠️ Nenhum veículo cadastrado.")
            return
        print(f"{'ID':<4} {'Marca':<12} {'Modelo':<18} {'Ano':<6} {'Cor':<10} {'Preço':<12} {'KM':<8} {'Status':<10}")
        print("-"*80)
        for v in veiculos:
            id_, modelo, marca, ano, cor, preco, km, status = v
            print(f"{id_:<4} {marca:<12} {modelo:<18} {ano:<6} {cor:<10} R$ {preco:>9.2f} {km:>8} {status:<10}")

def atualizar_status_terminal():
    print("\n--- ATUALIZAR STATUS ---")
    id_veiculo = ler_int("ID do veículo: ")
    novo_status = input("Novo status (disponível/vendido): ").strip().lower()
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("UPDATE veiculos SET status=? WHERE id=?", (novo_status, id_veiculo))
        conn.commit()
    print("✏️ Status atualizado com sucesso!")

def remover_veiculo_terminal():
    print("\n--- REMOVER VEÍCULO ---")
    id_veiculo = ler_int("ID do veículo a remover: ")
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM veiculos WHERE id=?", (id_veiculo,))
        conn.commit()
    print("🗑️ Veículo removido com sucesso!")

def consultar_com_filtros_terminal():
    print("\n--- CONSULTA DE VEÍCULOS ---")
    marca = input("Filtrar por marca (ou deixe vazio): ").strip()
    modelo = input("Filtrar por modelo (ou deixe vazio): ").strip()
    ano_raw = input("Filtrar por ano (ou deixe vazio): ").strip()
    preco_max_raw = input("Preço máximo (ou deixe vazio): ").strip()
    status = input("Status (disponível/vendido ou vazio): ").strip()

    query = "SELECT id, modelo, marca, ano, cor, preco, km, status FROM veiculos WHERE 1=1"
    params = []

    if marca: 
        query += " AND marca LIKE ?"
        params.append(f"%{marca}%")
    if modelo: 
        query += " AND modelo LIKE ?"
        params.append(f"%{modelo}%")
    if ano_raw:
        try:
            ano = parse_int_safe(ano_raw)
            query += " AND ano = ?"
            params.append(ano)
        except:
            print("Ano inválido — ignorando filtro de ano.")
    if preco_max_raw:
        try:
            preco_max = parse_float_safe(preco_max_raw)
            query += " AND preco <= ?"
            params.append(preco_max)
        except:
            print("Preço inválido — ignorando filtro de preço.")
    if status:
        query += " AND status LIKE ?"
        params.append(f"%{status}%")

    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute(query, params)
        resultados = cursor.fetchall()
        if resultados:
            print(f"{'ID':<4} {'Marca':<12} {'Modelo':<18} {'Ano':<6} {'Cor':<10} {'Preço':<12} {'KM':<8} {'Status':<10}")
            print("-"*80)
            for r in resultados:
                id_, modelo, marca, ano, cor, preco, km, status = r
                print(f"{id_:<4} {marca:<12} {modelo:<18} {ano:<6} {cor:<10} R$ {preco:>9.2f} {km:>8} {status:<10}")
        else:
            print("⚠️ Nenhum veículo encontrado.")

# -----------------------------
# Menu terminal
# -----------------------------
def menu_terminal():
    criar_tabelas()
    while True:
        print("\n=== SISTEMA DE ESTOQUE DE VEÍCULOS ===")
        print("1 - Cadastrar veículo")
        print("2 - Listar veículos")
        print("3 - Atualizar status de veículo")
        print("4 - Remover veículo")
        print("5 - Consultar veículos com filtros")
        print("0 - Sair")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            cadastrar_veiculo_terminal()
        elif opcao == "2":
            listar_veiculos_terminal()
        elif opcao == "3":
            atualizar_status_terminal()
        elif opcao == "4":
            remover_veiculo_terminal()
        elif opcao == "5":
            consultar_com_filtros_terminal()
        elif opcao == "0":
            print("👋 Saindo do sistema...")
            break
        else:
            print("❌ Opção inválida!")

# -----------------------------
# Funções GUI (Tkinter)
# -----------------------------
def cadastrar_veiculo_gui(modelo, marca, ano, cor, preco, km, status):
    try:
        with sqlite3.connect(DB_FILE) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO veiculos (modelo, marca, ano, cor, preco, km, status)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (modelo, marca, int(ano), cor, float(preco), int(km), status))
            conn.commit()
        messagebox.showinfo("Sucesso", "Veículo cadastrado com sucesso!")
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao cadastrar: {e}")

def listar_veiculos_gui(tree):
    for row in tree.get_children():
        tree.delete(row)
    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM veiculos")
        for row in cursor.fetchall():
            tree.insert("", "end", values=row)

def atualizar_status_gui(id_veiculo, novo_status):
    try:
        with sqlite3.connect(DB_FILE) as conn:
            cursor = conn.cursor()
            cursor.execute("UPDATE veiculos SET status=? WHERE id=?", (novo_status, id_veiculo))
            conn.commit()
        messagebox.showinfo("Sucesso", "Status atualizado com sucesso!")
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao atualizar: {e}")

def remover_veiculo_gui(id_veiculo):
    try:
        with sqlite3.connect(DB_FILE) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM veiculos WHERE id=?", (id_veiculo,))
            conn.commit()
        messagebox.showinfo("Sucesso", "Veículo removido com sucesso!")
    except Exception as e:
        messagebox.showerror("Erro", f"Erro ao remover: {e}")

def consultar_com_filtros_gui(tree, marca, modelo, ano, preco_max, status):
    query = "SELECT * FROM veiculos WHERE 1=1"
    params = []
    if marca: 
        query += " AND marca LIKE ?"
        params.append(f"%{marca}%")
    if modelo: 
        query += " AND modelo LIKE ?"
        params.append(f"%{modelo}%")
    if ano:
        query += " AND ano=?"
        params.append(int(ano))
    if preco_max:
        query += " AND preco <= ?"
        params.append(float(preco_max))
    if status:
        query += " AND status LIKE ?"
        params.append(f"%{status}%")

    for row in tree.get_children():
        tree.delete(row)

    with sqlite3.connect(DB_FILE) as conn:
        cursor = conn.cursor()
        cursor.execute(query, params)
        for row in cursor.fetchall():
            tree.insert("", "end", values=row)

# -----------------------------
# GUI Principal
# -----------------------------
def iniciar_gui():
    criar_tabelas()
    root = tk.Tk()
    root.title("🚗 Sistema de Estoque de Veículos")
    root.geometry("400x300")

    # Funções internas para cada janela
    def janela_cadastro():
        win = tk.Toplevel(root)
        win.title("Cadastrar Veículo")
        labels = ["Modelo", "Marca", "Ano", "Cor", "Preço", "KM", "Status"]
        entries = {}
        for i, label in enumerate(labels):
            tk.Label(win, text=label).grid(row=i, column=0)
            entry = tk.Entry(win)
            entry.grid(row=i, column=1)
            entries[label] = entry
        def salvar():
            cadastrar_veiculo_gui(
                entries["Modelo"].get(),
                entries["Marca"].get(),
                entries["Ano"].get(),
                entries["Cor"].get(),
                entries["Preço"].get(),
                entries["KM"].get(),
                entries["Status"].get()
            )
            win.destroy()
        tk.Button(win, text="Salvar", command=salvar).grid(row=len(labels), columnspan=2)

    def janela_listar():
        win = tk.Toplevel(root)
        win.title("Lista de Veículos")
        cols = ("ID", "Modelo", "Marca", "Ano", "Cor", "Preço", "KM", "Status")
        tree = ttk.Treeview(win, columns=cols, show="headings")
        for col in cols:
            tree.heading(col, text=col)
        tree.pack(fill="both", expand=True)
        listar_veiculos_gui(tree)

    def janela_consulta():
        win = tk.Toplevel(root)
        win.title("Consulta de Veículos")
        labels = ["Marca", "Modelo", "Ano", "Preço Máx", "Status"]
        entries = {}
        for i, label in enumerate(labels):
            tk.Label(win, text=label).grid(row=i, column=0)
            entry = tk.Entry(win)
            entry.grid(row=i, column=1)
            entries[label] = entry
        cols = ("ID", "Modelo", "Marca", "Ano", "Cor", "Preço", "KM", "Status")
        tree = ttk.Treeview(win, columns=cols, show="headings")
        for col in cols:
            tree.heading(col, text=col)
        tree.grid(row=len(labels)+1, column=0, columnspan=2)
        def buscar():
            consultar_com_filtros_gui(
                tree,
                entries["Marca"].get(),
                entries["Modelo"].get(),
                entries["Ano"].get(),
                entries["Preço Máx"].get(),
                entries["Status"].get()
            )
        tk.Button(win, text="Buscar", command=buscar).grid(row=len(labels), columnspan=2)

    def janela_atualizar():
        win = tk.Toplevel(root)
        win.title("Atualizar Status")
        tk.Label(win, text="ID Veículo").grid(row=0, column=0)
        tk.Label(win, text="Novo Status").grid(row=1, column=0)
        e_id = tk.Entry(win); e_id.grid(row=0, column=1)
        e_status = tk.Entry(win); e_status.grid(row=1, column=1)
        def atualizar():
            atualizar_status_gui(e_id.get(), e_status.get())
            win.destroy()
        tk.Button(win, text="Atualizar", command=atualizar).grid(row=2, columnspan=2)

    def janela_remover():
        win = tk.Toplevel(root)
        win.title("Remover Veículo")
        tk.Label(win, text="ID do Veículo").grid(row=0, column=0)
        e_id = tk.Entry(win); e_id.grid(row=0, column=1)
        def remover():
            remover_veiculo_gui(e_id.get())
            win.destroy()
        tk.Button(win, text="Remover", command=remover).grid(row=1, columnspan=2)

    # Botões principais
    tk.Button(root, text="Cadastrar Veículo", width=25, command=janela_cadastro).pack(pady=5)
    tk.Button(root, text="Listar Veículos", width=25, command=janela_listar).pack(pady=5)
    tk.Button(root, text="Consultar com Filtros", width=25, command=janela_consulta).pack(pady=5)
    tk.Button(root, text="Atualizar Status", width=25, command=janela_atualizar).pack(pady=5)
    tk.Button(root, text="Remover Veículo", width=25, command=janela_remover).pack(pady=5)
    tk.Button(root, text="Sair", width=25, command=root.destroy).pack(pady=20)

    root.mainloop()

# -----------------------------
# Execução principal
# -----------------------------
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1].lower() == "--gui":
        iniciar_gui()
    else:
        menu_terminal()
