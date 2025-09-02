import argparse
import sys
import os
from .core import execute_dedsers_file

def main():
    parser = argparse.ArgumentParser(description="Dedserso - Выполнение файлов .dedsers")
    parser.add_argument("file", help="Файл .dedsers для выполнения")
    
    args = parser.parse_args()
    
    if args.file:
        success, result = execute_dedsers_file(args.file)
        if success:
            print("✅ Результат выполнения:")
            print(result)
        else:
            print("❌ Ошибка:")
            print(result)
            sys.exit(1)
    else:
        print("Использование: dedserso <file.dedsers>")
        print("Пример: dedserso test.dedsers")

if __name__ == "__main__":
    main()
