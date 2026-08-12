"""
Verifica qué capturas de evidencia ya están guardadas y cuáles faltan.
Uso: coloca este archivo junto a la carpeta 'evidencias/' y ejecútalo con:
    python verificar_evidencias.py
"""
import os

ESPERADAS = {
    "workflows": [
        "01-flujo-cliente.png", "02-flujo-cocina.png", "03-flujo-notificaciones.png",
    ],
    "cliente": [
        "01-registro-nombre.png", "02-menu-principal.png", "03-categoria.png",
        "04-cantidad.png", "05-agregado-carrito.png", "06-segundo-producto.png",
        "07-resumen-pago.png", "08-pago-confirmado.png", "09-consulta-puntos.png",
        "10-agradecimiento-entrega.png",
    ],
    "cocina": [
        "01-notificacion-pedido.png", "02-menu-principal.png", "03-pendientes.png",
        "04-detalle-pedido.png", "05-estado-preparacion.png", "06-estado-camino.png",
        "07-estado-entregado.png", "08-historial.png", "09-inventario.png",
        "10-puntos-clientes.png",
    ],
    "sheets": [
        "01-menu.png", "02-pedidos.png", "03-usuarios.png", "04-sessions.png", "05-reporte-diario.png",
    ],
}

def main():
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "evidencias")
    total = 0
    presentes = 0
    for carpeta, archivos in ESPERADAS.items():
        print(f"\n=== {carpeta.upper()} ===")
        for archivo in archivos:
            ruta = os.path.join(base, carpeta, archivo)
            total += 1
            if os.path.isfile(ruta):
                presentes += 1
                print(f"  OK   {archivo}")
            else:
                print(f"  FALTA  {archivo}")
    print(f"\nProgreso: {presentes}/{total} capturas guardadas ({round(presentes/total*100)}%)")

if __name__ == "__main__":
    main()
