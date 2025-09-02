import sqlite3
import subprocess
import os
import math
import random

class DedsersExecutor:
    def __init__(self):
        self.variables = {}
    
    def execute_dedsers(self, code):
        """Выполняет код на языке Dedserso"""
        lines = code.split('\n')
        output = []
        
        for line in lines:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
                
            # Обработка команд Dedserso
            if line.startswith('напечатай '):
                text = line[9:].strip().strip('"\'')
                output.append(text)
                
            elif line.startswith('переменная '):
                parts = line[11:].split('=')
                if len(parts) == 2:
                    var_name = parts[0].strip()
                    var_value = parts[1].strip()
                    self.variables[var_name] = eval(var_value)
                    
            elif line.startswith('если '):
                condition = line[4:].split('то')[0].strip()
                if eval(condition, self.variables):
                    # Выполняем блок после то
                    pass
                    
            elif line.startswith('цикл '):
                parts = line[5:].split('раз')
                if len(parts) == 2:
                    count = int(parts[0].strip())
                    for i in range(count):
                        # Выполняем команду после раз
                        command = parts[1].strip()
                        if command.startswith('напечатай'):
                            output.append(command[9:].strip().strip('"\''))
                            
            elif line.startswith('sql '):
                sql_code = line[4:].strip()
                try:
                    conn = sqlite3.connect(":memory:")
                    cursor = conn.cursor()
                    cursor.execute(sql_code)
                    if sql_code.upper().startswith("SELECT"):
                        results = cursor.fetchall()
                        output.append(str(results))
                    conn.close()
                except Exception as e:
                    output.append(f"SQL ошибка: {e}")
                    
            elif line.startswith('команда '):
                cmd = line[8:].strip()
                try:
                    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
                    if result.returncode == 0:
                        output.append(result.stdout)
                    else:
                        output.append(result.stderr)
                except Exception as e:
                    output.append(f"Команда ошибка: {e}")
                    
            elif '=' in line:
                parts = line.split('=')
                if len(parts) == 2:
                    var_name = parts[0].strip()
                    var_value = parts[1].strip()
                    try:
                        self.variables[var_name] = eval(var_value, self.variables)
                    except:
                        self.variables[var_name] = var_value.strip('"\'')
            
            else:
                # Пытаемся выполнить как Python код
                try:
                    result = eval(line, self.variables)
                    output.append(str(result))
                except:
                    try:
                        exec(line, self.variables)
                    except Exception as e:
                        output.append(f"Ошибка: {e}")
        
        return True, '\n'.join(output)

def execute_dedsers_file(file_path):
    """Выполняет файл .dedsers на собственном языке"""
    executor = DedsersExecutor()
    
    if not os.path.exists(file_path):
        return False, f"Файл не найден: {file_path}"
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        success, result = executor.execute_dedsers(content)
        return success, result
        
    except Exception as e:
        return False, f"Ошибка чтения файла: {e}"
