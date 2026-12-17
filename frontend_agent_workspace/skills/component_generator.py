import argparse
import os

def generate_component(component_type, output_path):
    print(f"[+] Iniciando generacion de componente tipo: {component_type}")
    
    reference_file = f"../reference-standards/{component_type}-standard.html"
    
    if not os.path.exists(reference_file):
        print(f"[!] Error: No se encontro el estandar para {component_type} en {reference_file}")
        return
        
    with open(reference_file, 'r') as f:
        template = f.read()
        
    with open(output_path, 'w') as f:
        f.write(template)
        
    print(f"[✔] Componente {component_type} generado exitosamente en: {output_path} respetando el estandar local.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--type", required=True, choices=['panel', 'table'], help="Tipo de componente a generar")
    parser.add_argument("--output", required=True, help="Ruta del archivo HTML de salida")
    args = parser.parse_args()
    
    # Crear directorio de salida si no existe
    os.makedirs(os.path.dirname(args.output) if os.path.dirname(args.output) else '.', exist_ok=True)
    generate_component(args.type, args.output)
