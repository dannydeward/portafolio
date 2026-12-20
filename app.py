import os
from flask import Flask, render_template
from github import Github
import json

app = Flask(__name__)

GITHUB_USER = "dannydeward"

CATEGORIAS = {
    "Redes Neuronales e IA": {
        "nombre": "Redes Neuronales e IA",
        "icono": "fa-solid fa-circle-nodes",
        "repos": ["Mini_photoshop", "redes-neuronales--GAN-", "chatbot"]
    },
    "APP Webs": {
        "nombre": "Aplicaciones Web",
        "icono": "fa-globe",
        "repos": ["Runfun", "inmouser", "AppClima-main", "gestion_de_pedidos", "Petnow", "comparador-de-precios", "Finanzas"]
    },
    "Python": {
        "nombre": "Python",
        "icono": "fa-globe",
        "repos": ["calculo-de-interes", "supermarket", "Programa-contable"]
    },
    "Aplicaciones Escritorio": {
        "nombre": "Aplicaciones de escritorio",
        "icono": "fa-globe",
        "repos": ["Organizador-de-recetas", "Biblioteca-en-VB.net"]
    }
}

def obtener_repos_por_categoria():
    g = Github()  # Modo anónimo, sin token (evita el error 401)
    usuario = g.get_user(GITHUB_USER)
    repos_cache = {}
    for repo in usuario.get_repos():
        repos_cache[repo.name] = repo

    categorias_con_repos = {}
    for cat_id, cat_data in CATEGORIAS.items():
        repos_filtrados = []
        for nombre_repo in cat_data["repos"]:
            if nombre_repo in repos_cache:
                repo = repos_cache[nombre_repo]
                repos_filtrados.append({
                    "nombre": repo.name,
                    "descripcion": repo.description or "Sin descripción",
                    "tecnologias": [repo.language] if repo.language else [],
                    "github": repo.html_url,
                    "demo": repo.homepage if repo.homepage else None,
                    "estrellas": repo.stargazers_count,
                    "categoria": cat_id
                })
        if repos_filtrados:
            categorias_con_repos[cat_id] = {
                "nombre": cat_data["nombre"],
                "icono": cat_data["icono"],
                "repos": repos_filtrados
            }
    return categorias_con_repos

@app.route('/')
def index():
    categorias = obtener_repos_por_categoria()
    todos_repos = []
    for cat in categorias.values():
        todos_repos.extend(cat["repos"])

    proyectos_analisis = []
    if os.path.exists('data_projects.json'):
        with open('data_projects.json', 'r', encoding='utf-8') as f:
            proyectos_analisis = json.load(f)

    return render_template(
        'index.html',
        proyectos_destacados=todos_repos[:6],
        proyectos_analisis=proyectos_analisis
    )

@app.route('/proyectos')
def proyectos():
    categorias = obtener_repos_por_categoria()
    return render_template('proyectos.html', categorias=categorias)

if __name__ == '__main__':
    app.run(debug=True)