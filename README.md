<div align="center">

# 🐒 Monitos-App (v2.0 — Backend)

**Ecosistema y marketplace universitario impulsado por Grafos y Ciencia de Datos**

<p>
  <img src="https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/PostgreSQL-Neon-316192?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL" />
  <img src="https://img.shields.io/badge/SQLAlchemy-ORM-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white" alt="SQLAlchemy" />
  <img src="https://img.shields.io/badge/NetworkX-Grafos-2C5BB4?style=for-the-badge" alt="NetworkX" />
  <img src="https://img.shields.io/badge/Estado-Fase%201%20En%20Desarrollo-F59E0B?style=for-the-badge" alt="Estado" />
</p>

<p>
  Plataforma diseñada para conectar a estudiantes y vendedores dentro del campus universitario mediante horarios, cálculo de distancias en grafos y futuros modelos de recomendación.
</p>

</div>

---

<h2>🚀 Evolución del Proyecto: ¿Por qué v2.0?</h2>

<p>
  La primera versión de <strong>Monitos-App</strong> fue un prototipo monolítico desarrollado en Python con Kivy y almacenamiento en archivos JSON locales. Al crecer el alcance del proyecto, se decidió reconstruirlo desde cero bajo una arquitectura <strong>API-First (Cliente-Servidor)</strong> por tres razones clave:
</p>

<ul>
  <li><strong>Rendimiento y escalabilidad:</strong> Separar la lógica de negocio y el procesamiento pesado del dispositivo del usuario.</li>
  <li><strong>Preparación para Ciencia de Datos:</strong> Mantener Python en el backend para integrar modelos de recomendación, estimaciones de demanda/precios con <code>pandas</code> y Machine Learning.</li>
  <li><strong>Persistencia profesional:</strong> Migrar de archivos locales y esquemas NoSQL a una base de datos relacional en la nube (PostgreSQL) optimizada para cruzar usuarios, horarios y ubicaciones.</li>
</ul>

---

<h2>✨ Actualizaciones y Avances Actuales (Fase 1)</h2>

<table>
  <thead>
    <tr>
      <th>Módulo</th>
      <th>Estado</th>
      <th>Descripción de lo implementado</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Arquitectura Modular FastAPI</strong></td>
      <td>✅ Completado</td>
      <td>Reestructuración limpia separando configuración (<code>core</code>), base de datos (<code>db</code>), modelos (<code>models</code>) y servicios (<code>services</code>).</td>
    </tr>
    <tr>
      <td><strong>Base de Datos en la Nube (PostgreSQL)</strong></td>
      <td>✅ Completado</td>
      <td>Conexión configurada en <strong>Neon</strong> mediante <strong>SQLAlchemy</strong> y el driver <code>psycopg[binary]</code> con <code>pool_pre_ping=True</code> para alta disponibilidad en la nube.</td>
    </tr>
    <tr>
      <td><strong>Modelado Relacional</strong></td>
      <td>✅ Completado</td>
      <td>Creación automática de las tablas <code>usuarios</code>, <code>ubicaciones</code> y <code>horarios</code> con llaves foráneas, índices en correo y eliminación en cascada.</td>
    </tr>
    <tr>
      <td><strong>Motor de Grafos Optimizado</strong></td>
      <td>✅ Completado</td>
      <td>Refactorización del grafo del campus (32 nodos y distancias reales en metros) usando <strong>NetworkX</strong>. Se eliminó <code>matplotlib</code> del backend y se implementó precálculo de distancias (<code>all_pairs_dijkstra_path_length</code>) para consultas en tiempo <strong>O(1)</strong>.</td>
    </tr>
    <tr>
      <td><strong>Seguridad y Variables de Entorno</strong></td>
      <td>✅ Completado</td>
      <td>Protección de credenciales con <code>.env</code> y <code>.gitignore</code>, configuración centralizada en <code>config.py</code> y base de tokens JWT en <code>security.py</code>.</td>
    </tr>
  </tbody>
</table>

---

<h2>🗂️ Estructura del Proyecto</h2>

<pre><code>backend/
├── app/
│   ├── main.py              # Punto de entrada de FastAPI y creación de tablas
│   ├── core/
│   │   ├── config.py        # Carga segura de variables de entorno (.env)
│   │   └── security.py      # Funciones de encriptación y tokens JWT
│   ├── db/
│   │   └── database.py      # Motor de PostgreSQL (Neon), SessionLocal y Base
│   ├── models/              # Tablas relacionales (SQLAlchemy)
│   │   ├── user.py          # Tabla usuarios (compradores y vendedores)
│   │   ├── ubicacion.py     # Tabla ubicaciones (nodos del grafo)
│   │   └── horario.py       # Tabla horarios (bloques de clase / puntos de venta)
│   ├── services/
│   │   └── grafos.py        # GrafoCampus con distancias precalculadas y Dijkstra
│   ├── schemas/             # Validación de entrada/salida con Pydantic (en progreso)
│   └── routers/             # Endpoints REST: auth, horarios, ubicaciones (en progreso)
├── .env                     # Variables secretas (excluido en .gitignore)
├── .gitignore
└── requirements.txt
</code></pre>

---

<h2>🧠 Cómo Funciona el Motor de Grafos</h2>

<p>
  El campus cuenta con <strong>32 ubicaciones clave</strong> modeladas como un grafo ponderado (distancia en metros). Al iniciar el servidor de FastAPI, la clase <code>GrafoCampus</code> precalcula la matriz de distancias mínimas entre todos los pares de nodos usando Dijkstra. Esto permite:
</p>

<ul>
  <li><code>distancia_entre(origen, destino)</code>: Consulta instantánea <strong>O(1)</strong> entre un comprador y un vendedor.</li>
  <li><code>lugares_cercanos(origen, max_metros)</code>: Filtrado inmediato de puntos de venta dentro de un radio determinado.</li>
  <li><code>ruta_mas_corta(inicio, fin)</code>: Cálculo del recorrido paso a paso cuando el usuario solicita direcciones.</li>
</ul>

---

<h2>⚙️ Instalación y Ejecución Local</h2>

<ol>
  <li><strong>Clonar el repositorio y entrar a la carpeta del backend:</strong>
    <pre><code>git clone https://github.com/Juanfmarbo/Monitos-App.git
cd Monitos-App/backend</code></pre>
  </li>
  <li><strong>Instalar dependencias:</strong>
    <pre><code>pip install -r requirements.txt</code></pre>
  </li>
  <li><strong>Configurar el archivo <code>.env</code> en la raíz de <code>backend/</code>:</strong>
    <pre><code>DATABASE_URL=postgresql://usuario:password@host.neon.tech/neondb?sslmode=require
SECRET_KEY=tu_clave_secreta_segura
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60</code></pre>
  </li>
  <li><strong>Levantar el servidor de desarrollo:</strong>
    <pre><code>uvicorn app.main:app --reload</code></pre>
  </li>
  <li><strong>Explorar la documentación interactiva (Swagger UI):</strong>
    <br />Abre <code>http://127.0.0.1:8000/docs</code> en tu navegador.
  </li>
</ol>

---

<h2>🗺️ Hoja de Ruta (Próximas Actualizaciones)</h2>

<details open>
  <summary><strong>Fase 1 (En curso): Núcleo del Backend y Autenticación</strong></summary>
  <ul>
    <li>[x] Configuración de FastAPI y PostgreSQL en Neon.</li>
    <li>[x] Modelado de tablas (<code>usuarios</code>, <code>ubicaciones</code>, <code>horarios</code>).</li>
    <li>[x] Optimización del motor de grafos del campus.</li>
    <li>[ ] Script de sembrado automático (<em>seed</em>) de los 32 nodos en la tabla <code>ubicaciones</code>.</li>
    <li>[ ] Esquemas Pydantic y endpoints de registro, login (JWT) y gestión de horarios (<code>GET</code>, <code>POST</code>, <code>PUT</code>, <code>DELETE</code>).</li>
    <li>[ ] Despliegue continuo de la API en <strong>Render</strong>.</li>
  </ul>
</details>

<details>
  <summary><strong>Fase 2: Marketplace, Ciencia de Datos y Frontend Móvil</strong></summary>
  <ul>
    <li>[ ] Módulo de productos (Bananas) y cruce inteligente de horarios + distancias del grafo.</li>
    <li>[ ] Registro de interacciones de usuarios para alimentar modelos de recomendación.</li>
    <li>[ ] Integración de algoritmos de estimación y análisis de datos con <code>pandas</code> y <code>scikit-learn</code>.</li>
    <li>[ ] Desarrollo de la aplicación móvil (Flutter / React Native) conectada a la API.</li>
  </ul>
</details>

---

<div align="center">
  <sub>Desarrollado por <strong>Juan Francisco Martínez (Juanfmarbo)</strong> • Proyecto Monitos-App v2.0</sub>
</div>
