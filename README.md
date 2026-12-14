# Sistema de Agendamento Médico (Clínica)

## Como executar no seu computador

1. Abra o terminal na pasta extraída (`clinica_sistema`).
2. Crie e ative um ambiente virtual:
   - Windows (PowerShell):
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - Linux/macOS:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
3. Instale o Django:
   ```bash
   pip install -r requirements.txt
   ```
4. Crie o banco de dados SQLite e aplique as migrações:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```
5. Inicie o servidor local:
   ```bash
   python manage.py runserver
   ```
6. Acesse `http://127.0.0.1:8000/` no navegador.
