from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Minimarket Margot</title>
    <style>
        body { font-family: Arial; margin: 0; background: #f5f5f5; }
        header { background: #1a6b3a; color: white; padding: 20px; text-align: center; }
        nav { background: #145230; padding: 10px; text-align: center; }
        nav a { color: white; text-decoration: none; margin: 0 20px; font-size: 16px; }
        nav a:hover { text-decoration: underline; }
        .bienvenida { background: white; padding: 40px; text-align: center; border-bottom: 2px solid #ddd; }
        .bienvenida h2 { color: #1a6b3a; margin-bottom: 15px; }
        .bienvenida p { color: #555; max-width: 600px; margin: 0 auto 10px auto; line-height: 1.7; }
        .categorias { background: #f9f9f9; padding: 30px 40px; border-bottom: 2px solid #ddd; }
        .categorias h2 { color: #1a6b3a; margin-bottom: 15px; }
        .categorias ul { list-style: none; padding: 0; }
        .categorias ul li { padding: 8px 0; border-bottom: 1px solid #eee; color: #555; font-size: 15px; }
        .categorias ul li span { color: #1a6b3a; font-weight: bold; margin-right: 8px; }
        .horario { background: white; padding: 30px 40px; border-bottom: 2px solid #ddd; }
        .horario h2 { color: #1a6b3a; margin-bottom: 15px; }
        .horario table { border-collapse: collapse; }
        .horario td { padding: 8px 20px 8px 0; border-bottom: 1px solid #eee; color: #555; }
        .horario td:first-child { font-weight: bold; color: #333; }
        .ubicacion { background: #f9f9f9; padding: 30px 40px; }
        .ubicacion h2 { color: #1a6b3a; margin-bottom: 15px; }
        .ubicacion p { color: #555; margin: 6px 0; font-size: 15px; }
        footer { text-align: center; padding: 12px; background: #eee; font-size: 13px; color: #aaa; }
    </style>
</head>
<body>
    <header><h1> Minimarket margot</h1></header>
    <nav>
        <a href="/">Inicio</a>
        <a href="/productos">Productos</a>
        <a href="/contacto">Contacto</a>
    </nav>

    <div class="bienvenida">
        <h2>Bienvenido a Minimarket Margot</h2>
        <p>Somos una tienda familiar con más de 10 años sirviendo a nuestra comunidad.
        Encontrarás abarrotes, bebidas, snacks, lácteos y productos de limpieza
        a precios justos y accesibles para toda la familia.</p>
        <p>Nos comprometemos a ofrecerte productos frescos y de calidad
        en un ambiente cálido y familiar.</p>
    </div>

    <div class="categorias">
        <h2>¿Qué ofrecemos?</h2>
        <ul>
            <li><span></span> Abarrotes: arroz, azúcar, aceite y más productos básicos</li>
            <li><span></span> Lácteos: leche, yogurt, queso y mantequilla</li>
            <li><span></span> Snacks: galletas, caramelos y golosinas variadas</li>
            <li><span></span> Limpieza: detergentes, jabones y artículos del hogar</li>
            <li><span></span> Bebidas: gaseosas, jugos y agua mineral</li>
        </u>
        </div>

    <div class="horario">
        <h2> Horario de Atención</h2>
        <table>
            <tr><td>Lunes a Viernes</td><td>8:00 am - 9:00 pm</td></tr>
            <tr><td>Sábados-Domingos</td><td>8:00 am - 10:00 pm</td></tr>
            
        </table>
    </div>

    <div class="ubicacion">
        <h2>Encuéntranos</h2>
        <p> Teléfono: 123 456 789</p>
        <p> Correo: margot@gmail.com</p>
        <p> Dirección: por el momento no</p>
    </div>

    <footer> 2026 Minimarket Margot </footer>
</body>
</html>
"""

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)

