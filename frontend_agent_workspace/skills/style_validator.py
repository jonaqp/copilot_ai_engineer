import argparse
import re

def validate_css_classes(file_path):
    print(f"[🔍] Validando estandares de disenio en: {file_path}")
    
    with open(file_path, 'r') as f:
        content = f.read()
        
    # Buscar clases de CSS que no empiecen con 'ux-local-'
    # Esta es una validacion simplificada para la demo
    all_classes = re.findall(r'class="([^"]+)"', content)
    
    violations = []
    for class_string in all_classes:
        classes = class_string.split()
        for cls in classes:
            if not cls.startswith('ux-local-'):
                violations.append(cls)
                
    if violations:
        print(f"[❌] Error de estandares. Se encontraron clases no permitidas: {set(violations)}")
        print("[!] Por favor, utiliza unicamente las clases definidas en reference-standards/styles-standard.css")
    else:
        print("[✔] Validacion exitosa. El HTML cumple con los estandares locales.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True, help="Ruta del archivo HTML a validar")
    args = parser.parse_args()
    validate_css_classes(args.file)
