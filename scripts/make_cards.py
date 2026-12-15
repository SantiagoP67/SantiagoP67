cards = [
    ("jobcol", "JobCol",
     ["Plataforma que conecta trabajadores informales", "con empleadores en Colombia. Proyecto de grado", "grupal con arquitectura SOA."],
     ["Java 21", "Spring Boot", "React", "PostgreSQL", "Keycloak", "Kafka", "Docker"]),
    ("veterinaria", "ProyectoWebVeterinaria",
     ["Aplicación web para la clínica veterinaria", "BeagleGiggle."],
     ["Java"]),
    ("renacer", "PaginaRenacer",
     ["Aplicación web para Renacer."],
     ["HTML", "Java", "Maven", "Docker"]),
    ("ecommerce", "Proyecto-Arqui-ecommerce",
     ["E-commerce con microservicios: usuarios, pagos,", "reseñas y proveedores externos con", "comunicación asíncrona."],
     ["Spring Cloud", "Eureka", "API Gateway", "Kafka", "Keycloak", "Docker Compose"]),
]

W, H = 440, 230
ACCENT = "#00d1b2"

for slug, name, desc, tags in cards:
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           f'<rect width="{W}" height="{H}" rx="10" fill="#0d1117" stroke="#30363d"/>',
           f'<rect width="{W}" height="32" rx="10" fill="#161b22"/>',
           f'<rect y="22" width="{W}" height="10" fill="#161b22"/>',
           '<circle cx="20" cy="16" r="5" fill="#484f58"/>',
           '<circle cx="38" cy="16" r="5" fill="#484f58"/>',
           '<circle cx="56" cy="16" r="5" fill="#484f58"/>',
           '<g font-family="ui-monospace, Menlo, Consolas, monospace">',
           f'<text x="{W-16}" y="21" text-anchor="end" font-size="12" fill="#8b949e">~/{slug}</text>',
           f'<text x="20" y="66" font-size="19" font-weight="700" fill="#ffffff" font-family="Helvetica, Arial, sans-serif">{name}</text>',
           f'<rect x="20" y="76" width="26" height="3" fill="{ACCENT}"/>']
    y = 102
    for line in desc:
        out.append(f'<text x="20" y="{y}" font-size="12.5" fill="#c9d1d9">{line}</text>')
        y += 19
    x, y = 20, H - 62
    for t in tags:
        w = len(t) * 7.4 + 18
        if x + w > W - 20:
            x, y = 20, y + 28
        out.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="22" rx="11" fill="none" stroke="{ACCENT}" stroke-opacity="0.6"/>')
        out.append(f'<text x="{x + w/2:.0f}" y="{y+15}" text-anchor="middle" font-size="11.5" fill="{ACCENT}">{t}</text>')
        x += w + 8
    out.append('</g></svg>')
    open(f"assets/card-{slug}.svg", "w", encoding="utf-8").write("\n".join(out))
    print("ok", slug)